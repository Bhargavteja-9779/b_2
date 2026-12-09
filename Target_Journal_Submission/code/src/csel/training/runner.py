"""Per-task experiment pipeline and resumable parallel driver.

One *task* = (panel, trait, scheme, group, replicate).  Every task:
 1. builds a leakage-aware split (proper-train T1 / calibration C / candidates S);
 2. fits GBLUP (REML), XGBoost and an MLP on T1 only;
 3. derives scales (raw, PEV, learned) and selection rules for every (model, quantile q, level alpha);
 4. evaluates false-discovery proportion (FDP) and power against the realised phenotypes of S.
Results are written per task (JSON) so that an interrupted run resumes without recomputation.
"""
from __future__ import annotations

import gzip
import json
import os
import time
from pathlib import Path

import numpy as np

from ..config import get_device, per_dataset, resolve, task_seed
from ..evaluation.metrics import predictive_ability, ranking_metrics, selection_metrics
from ..models.blup import KernelBLUP
from ..models.difficulty import LearnedScale, relatedness_features
from ..models.ml import fit_predict_mlp, fit_predict_xgb
from ..preprocessing.splits import eligible_groups, make_split
from ..selection.conformal import (bayes_fdr_select, bh_select, clipped_pvalues, naive_select, residual_pvalues,
                                   truncation_select)
from ..selection.weights import density_ratio_weights
from .context import Context, build_context

_CTX: dict[str, Context] = {}


def get_ctx(cfg: dict, name: str) -> Context:
    if name not in _CTX:
        _CTX[name] = build_context(cfg, name)
    return _CTX[name]


# ------------------------------------------------------------------------------------------------ selection rules
def _scores(mu_c, y_c, mu_t, s_c, s_t, c):
    """Return (clipped null margins, residual cal scores, test margins) for one scale."""
    null = y_c <= c
    m_cal = (c - mu_c) / s_c
    m_te = (c - mu_t) / s_t
    return m_cal[null], (y_c - mu_c) / s_c, m_te, null


def selection_rules(c, alpha, q, mu_c, y_c, mu_t, scales, w=None):
    """Compute every selection rule for one (model, c, alpha).  ``scales`` maps name -> (s_cal, s_test).
    Uncontrolled baselines: ``naive`` (mu > c) and ``truncation`` (top 1-q fraction by prediction)."""
    out: dict[str, np.ndarray] = {"naive": naive_select(mu_t, c), "truncation": truncation_select(mu_t, 1.0 - q)}
    res_sd = float(np.std(y_c - mu_c, ddof=1))
    out["bayes_fdr_res"] = bayes_fdr_select(mu_t, np.full_like(mu_t, res_sd), c, alpha)
    s_c, s_t = scales["pev"]
    shape = s_t / np.sqrt(np.mean(s_c ** 2))
    out["bayes_fdr_pev"] = bayes_fdr_select(mu_t, res_sd * shape, c, alpha)
    for sname, (sc, st) in scales.items():
        nm, rs, mt, null = _scores(mu_c, y_c, mu_t, sc, st, c)
        out[f"cs_clip_{sname}"] = bh_select(clipped_pvalues(nm, len(y_c), mt), alpha)
        p_res = residual_pvalues(rs, mt)
        out[f"cs_res_{sname}"] = bh_select(p_res, alpha)
        if sname in ("raw", "pev"):      # per-candidate level alpha WITHOUT multiplicity control (lower-conformal-bound rule)
            out[f"ucp_res_{sname}"] = p_res <= alpha
            out[f"ucp_clip_{sname}"] = clipped_pvalues(nm, len(y_c), mt) <= alpha
        if w is not None and sname in ("raw", "pev"):
            w_c, w_t = w
            out[f"cs_clip_{sname}_w"] = bh_select(
                clipped_pvalues(nm, len(y_c), mt, w_null=w_c[null], w_cal_total=w_c.sum(), w_test=w_t), alpha)
    return out


# ------------------------------------------------------------------------------------------------ one task
def run_task(cfg: dict, panel: str, trait: str, scheme: str, group: str, rep: int) -> dict:
    t_start = time.perf_counter()
    seed = task_seed(cfg["seed"], panel, trait, scheme, group, rep)
    rng = np.random.default_rng(seed)
    ctx = get_ctx(cfg, panel)
    sp_cfg, sel_cfg, mod_cfg = cfg["split"], cfg["selection"], cfg["models"]
    y_full = ctx.Y[trait].values.astype(float)
    idx_t = np.where(~np.isnan(y_full))[0]
    labels = None if scheme == "random" else ctx.groups[scheme][idx_t]
    sp = make_split(len(idx_t), ctx.dup[idx_t], scheme, labels, None if scheme == "random" else group, rng,
                    sp_cfg["test_frac_random"], sp_cfg["cal_frac"], sp_cfg["m_cap"])
    gtr, gcal, gte = idx_t[sp.train], idx_t[sp.cal], idx_t[sp.test]
    base = dict(panel=panel, trait=trait, scheme=scheme, group=sp.group, rep=rep)
    if len(gtr) < 30 or len(gcal) < 20 or len(gte) < 10:
        return dict(skipped=True, **base, n_train=len(gtr), n_cal=len(gcal), n_test=len(gte))
    assert not (set(gtr) & set(gcal)) and not (set(gtr) & set(gte)) and not (set(gcal) & set(gte)), 'split roles overlap'
    ytr, ycal, yte = y_full[gtr], y_full[gcal], y_full[gte]
    G = ctx.G
    timing = {}

    # ---- GBLUP + PEV + learned scale
    t0 = time.perf_counter()
    K_tt = np.asarray(G[np.ix_(gtr, gtr)], dtype=np.float64)
    K_ct = np.asarray(G[np.ix_(gcal, gtr)], dtype=np.float64)
    K_st = np.asarray(G[np.ix_(gte, gtr)], dtype=np.float64)
    kc, ks = np.asarray(G[gcal, gcal], dtype=np.float64), np.asarray(G[gte, gte], dtype=np.float64)
    blup = KernelBLUP().fit(K_tt, ytr)
    mu_c_g, mu_t_g = blup.predict(K_ct), blup.predict(K_st)
    timing["t_gblup_fit"] = time.perf_counter() - t0
    t0 = time.perf_counter()
    pev_c, pev_t = blup.pev(K_ct, kc), blup.pev(K_st, ks)
    sd_c, sd_t = blup.predictive_sd(pev_c), blup.predictive_sd(pev_t)
    rel_c, rel_t = blup.reliability(pev_c, kc), blup.reliability(pev_t, ks)
    timing["t_pev"] = time.perf_counter() - t0
    t0 = time.perf_counter()
    feats_tr = relatedness_features(K_tt, np.arange(len(gtr)), ctx.pcs[gtr])
    ls = LearnedScale(seed).fit(feats_tr, np.abs(blup.loo_residuals(ytr)))
    s_cal_l = ls.scale(relatedness_features(K_ct, None, ctx.pcs[gcal]))
    s_te_l = ls.scale(relatedness_features(K_st, None, ctx.pcs[gte]))
    timing["t_learned_scale"] = time.perf_counter() - t0

    # ---- ML models
    preds = {"gblup": (mu_c_g, mu_t_g)}
    info = {}
    Xtr, Xc, Xs = ctx.Xml[gtr], ctx.Xml[gcal], ctx.Xml[gte]
    if "xgb" in mod_cfg["use"]:
        t0 = time.perf_counter()
        (pc, pt), info["xgb"] = fit_predict_xgb(Xtr, ytr, [Xc, Xs], mod_cfg["xgb"], mod_cfg["inner_val_frac"], seed)
        preds["xgb"] = (pc, pt)
        timing["t_xgb_fit"] = time.perf_counter() - t0
    if "mlp" in mod_cfg["use"]:
        t0 = time.perf_counter()
        (pc, pt), info["mlp"] = fit_predict_mlp(Xtr, ytr, [Xc, Xs], mod_cfg["mlp"], mod_cfg["inner_val_frac"], seed,
                                                get_device() if cfg["runtime"].get("use_accelerator", False) else "cpu")
        preds["mlp"] = (pc, pt)
        timing["t_mlp_fit"] = time.perf_counter() - t0

    # ---- covariate-shift weights (features only) and targeted-calibration partition
    w = density_ratio_weights(ctx.pcs[gcal], ctx.pcs[gte], tuple(sel_cfg["weight_clip"]))
    tc_sets = {}
    if scheme != "random":
        for b in sel_cfg["tc_budgets"]:
            if b < len(gte) - 10:
                tc_sets[b] = np.random.default_rng(task_seed(seed, "tc", b)).permutation(len(gte))

    # ---- group-aware calibration: calibrate on whole pool groups that are disjoint from the training groups (GBLUP only)
    gc = None
    if scheme != "random":
        pool = np.r_[gtr, gcal]
        pool_lab = ctx.groups[scheme][pool]
        ug = np.unique(pool_lab)
        if len(ug) >= 3:
            order_g = np.random.default_rng(task_seed(seed, "gc")).permutation(ug)
            cal_g, cnt = [], 0
            for g_ in order_g:
                if cnt >= sp_cfg["cal_frac"] * len(pool) or len(cal_g) >= len(ug) - 1:
                    break
                cal_g.append(g_)
                cnt += int((pool_lab == g_).sum())
            in_cal = np.isin(pool_lab, cal_g)
            t1g, cg_ = pool[~in_cal], pool[in_cal]
            if len(t1g) >= 30 and len(cg_) >= 20:
                t0 = time.perf_counter()
                blup_g = KernelBLUP().fit(np.asarray(G[np.ix_(t1g, t1g)], dtype=np.float64), y_full[t1g])
                Kc_g = np.asarray(G[np.ix_(cg_, t1g)], dtype=np.float64)
                Ks_g = np.asarray(G[np.ix_(gte, t1g)], dtype=np.float64)
                kcg = np.asarray(G[cg_, cg_], dtype=np.float64)
                pevc_g, pevs_g = blup_g.pev(Kc_g, kcg), blup_g.pev(Ks_g, ks)
                gc = dict(y_c=y_full[cg_], mu_c=blup_g.predict(Kc_g), mu_t=blup_g.predict(Ks_g),
                          s_c=blup_g.predictive_sd(pevc_g), s_t=blup_g.predictive_sd(pevs_g), n_train=len(t1g), n_cal=len(cg_),
                          r_test=predictive_ability(blup_g.predict(Ks_g), yte))
                timing["t_group_cal"] = time.perf_counter() - t0

    rows, diag = [], []
    t_sel0 = time.perf_counter()
    alphas, quants = sel_cfg["alphas"], sel_cfg["quantiles"]
    for model, (mu_c, mu_t) in preds.items():
        for q in quants:
            c = float(np.quantile(ytr, q))              # benchmark from proper-training labels ONLY
            truth = yte > c
            scales = {"raw": (np.ones_like(mu_c), np.ones_like(mu_t)), "pev": (sd_c, sd_t)}
            if model == "gblup":
                scales["learned"] = (s_cal_l, s_te_l)
            for alpha in alphas:
                rules = selection_rules(c, alpha, q, mu_c, ycal, mu_t, scales, w=w)
                for meth, sel in rules.items():
                    if meth in ("naive", "truncation") and alpha != alphas[0]:
                        continue
                    rows.append(dict(**base, model=model, method=meth, alpha=(np.nan if meth in ("naive", "truncation") else alpha),
                                     q=q, m=len(gte), **selection_metrics(sel, truth)))
                # targeted calibration (group schemes): label b candidates, add to calibration, evaluate the remainder
                for b, perm in tc_sets.items():
                    lab, rem = perm[:b], perm[b:]
                    mu_cx, y_cx = np.r_[mu_c, mu_t[lab]], np.r_[ycal, yte[lab]]
                    truth_r = truth[rem]
                    for sname in ("raw", "pev"):
                        sc, st = scales[sname]
                        sc_x = np.r_[sc, st[lab]]
                        nm0, _, mt0, _ = _scores(mu_c, ycal, mu_t[rem], sc, st[rem], c)
                        sel_ctl = bh_select(clipped_pvalues(nm0, len(ycal), mt0), alpha)
                        nm1, _, mt1, _ = _scores(mu_cx, y_cx, mu_t[rem], sc_x, st[rem], c)
                        sel_tc = bh_select(clipped_pvalues(nm1, len(y_cx), mt1), alpha)
                        for tag, s_ in ((f"cs_clip_{sname}_ctl{b}", sel_ctl), (f"cs_clip_{sname}_tc{b}", sel_tc)):
                            rows.append(dict(**base, model=model, method=tag, alpha=alpha, q=q, m=len(rem),
                                             **selection_metrics(s_, truth_r)))
            if gc is not None and model == "gblup":
                for alpha in alphas:
                    for sname in ("raw", "pev"):
                        sc_ = np.ones_like(gc["mu_c"]) if sname == "raw" else gc["s_c"]
                        st_ = np.ones_like(gc["mu_t"]) if sname == "raw" else gc["s_t"]
                        nm_, _, mt_, _ = _scores(gc["mu_c"], gc["y_c"], gc["mu_t"], sc_, st_, c)
                        sel_ = bh_select(clipped_pvalues(nm_, len(gc["y_c"]), mt_), alpha)
                        rows.append(dict(**base, model=model, method=f"cs_clip_{sname}_gc", alpha=alpha, q=q, m=len(gte),
                                         **selection_metrics(sel_, truth)))
                rows.append(dict(**base, model=model, method="truncation_gc", alpha=np.nan, q=q, m=len(gte),
                                 **selection_metrics(truncation_select(gc["mu_t"], 1.0 - q), truth)))
            # ranking quality of the score that drives selection
            rk = {"raw": ranking_metrics(mu_t, truth), "pev": ranking_metrics((mu_t - c) / sd_t, truth)}
            if model == "gblup":
                rk["learned"] = ranking_metrics((mu_t - c) / s_te_l, truth)
            for sname, r in rk.items():
                diag.append(dict(**base, model=model, q=q, kind="ranking", score=sname, **r))
            if model in ("gblup", "xgb", "mlp") and q == sel_cfg["main_q"]:
                main_rules = selection_rules(c, sel_cfg["main_alpha"], q, mu_c, ycal, mu_t, scales, w=w)
                cand = dict(**base, model=model)
                for i in range(len(gte)):
                    rows_c = dict(cand, line=str(ctx.ids[gte[i]]), y=float(yte[i]), mu=float(mu_t[i]), sd=float(sd_t[i]),
                                  rel=float(rel_t[i]), c=float(c), above=bool(truth[i]),
                                  **{f"sel_{k}": bool(main_rules[k][i]) for k in ("naive", "truncation", "cs_clip_raw", "cs_clip_pev")})
                    diag.append(dict(rows_c, kind="candidate"))

    timing["t_select"] = time.perf_counter() - t_sel0
    # ---- task-level diagnostics
    maxrel_c = float(np.mean(K_ct.max(axis=1)))
    maxrel_t = float(np.mean(K_st.max(axis=1)))
    for model, (mu_c, mu_t) in preds.items():
        diag.append(dict(**base, model=model, kind="task", n_train=len(gtr), n_cal=len(gcal), n_test=len(gte),
                         r_cal=predictive_ability(mu_c, ycal), r_test=predictive_ability(mu_t, yte),
                         rmse_cal=float(np.sqrt(np.mean((ycal - mu_c) ** 2))), rmse_test=float(np.sqrt(np.mean((yte - mu_t) ** 2))),
                         rel_cal=float(rel_c.mean()), rel_test=float(rel_t.mean()), pev_ratio=float(pev_t.mean() / pev_c.mean()),
                         maxrel_cal=maxrel_c, maxrel_test=maxrel_t, sg2=blup.sg2, se2=blup.se2,
                         h2_hat=blup.sg2 / (blup.sg2 + blup.se2), pi1_main=float((yte > np.quantile(ytr, sel_cfg["main_q"])).mean()),
                         gc_n_train=(gc["n_train"] if gc else np.nan), gc_n_cal=(gc["n_cal"] if gc else np.nan),
                         gc_r_test=(gc["r_test"] if gc else np.nan), w_max=float(w[1].max()), w_mean_test=float(w[1].mean()), **timing,
                         t_total=time.perf_counter() - t_start, **{f"info_{k}": json.dumps(v) for k, v in info.items()}))
    return dict(skipped=False, rows=rows, diag=diag)


# ------------------------------------------------------------------------------------------------ task list / driver
def build_tasks(cfg: dict, only: list[str] | None = None) -> list[tuple]:
    sp = cfg["split"]
    tasks = []
    for name in cfg["data"]["datasets"]:
        if only and name not in only:
            continue
        ctx = get_ctx(cfg, name)
        traits = list(ctx.Y.columns)
        schemes = ["random", "cluster"] + [s for s in ctx.groups if s not in ("cluster",)]
        for tr in traits:
            for scheme in schemes:
                if scheme == "random":
                    for r in range(per_dataset(sp["reps_random"], name)):
                        tasks.append((name, tr, "random", "random", r))
                else:
                    elig = eligible_groups(ctx.groups[scheme], per_dataset(sp["min_group"], name))
                    rng = np.random.default_rng(task_seed(cfg["seed"], name, scheme, "groups"))
                    chosen = sorted(rng.permutation(elig)[: per_dataset(sp["max_groups"], name)].tolist())
                    for g in chosen:
                        for r in range(per_dataset(sp["reps_group"], name)):
                            tasks.append((name, tr, scheme, g, r))
    return tasks


def _task_path(raw_dir: Path, t: tuple) -> Path:
    return raw_dir / t[0] / ("__".join(str(x) for x in t).replace("/", "-") + ".json.gz")


def _worker(cfg, t, raw_dir):
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    p = _task_path(raw_dir, t)
    if p.exists():
        return str(p), "cached"
    try:
        res = run_task(cfg, *t)
    except Exception as e:  # keep the failure visible, do not hide it
        res = dict(skipped=True, error=repr(e), panel=t[0], trait=t[1], scheme=t[2], group=t[3], rep=t[4])
    p.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(p, "wt") as fh:
        json.dump(res, fh)
    return str(p), ("error" if res.get("error") else "skipped" if res.get("skipped") else "done")


def run_all_tasks(cfg: dict, only: list[str] | None = None) -> dict:
    from joblib import Parallel, delayed

    raw_dir = resolve(cfg, "results") / "raw_tasks"
    tasks = build_tasks(cfg, only)
    for name in {t[0] for t in tasks}:     # build contexts once in the parent (cached on disk)
        get_ctx(cfg, name)
    n_jobs = cfg["runtime"]["n_jobs"]
    t0 = time.time()
    status = {"done": 0, "cached": 0, "skipped": 0, "error": 0}
    gen = Parallel(n_jobs=n_jobs, backend="loky", return_as="generator_unordered", batch_size=1)(
        delayed(_worker)(cfg, t, raw_dir) for t in tasks)
    for i, (_, st) in enumerate(gen, 1):
        status[st] += 1
        if i % 50 == 0 or i == len(tasks):
            print(f"[tasks] {i}/{len(tasks)}  {status}  {time.time() - t0:.0f}s", flush=True)
    return dict(n_tasks=len(tasks), seconds=time.time() - t0, **status)
