"""Exploratory extension run (post-hoc, clearly separated from the pre-registered main run): cross-fitted conformal selection.

Uses exactly the same tasks and splits as the main run (same seeds): pool = proper-training + calibration lines, candidates = test set.
Because every pool line calibrates, the benchmark here is c_pool = q-quantile of ALL pool labels (the main run uses the training labels only);
the matched split baselines ``scs_*`` use the same c_pool and the same truth, so paired comparisons are like-for-like.
Methods written (GBLUP only): xcs_raw / xcs_pev (K-fold cross-fitted), scs_raw / scs_pev (split, as in the main run), xtrunc (truncation by the
full-pool model), xbayes (plug-in Gaussian with cross-fitted residual SD and PEV shape).
"""
from __future__ import annotations

import gzip
import json
import os
import time
from pathlib import Path

import numpy as np

from ..config import resolve, task_seed
from ..evaluation.metrics import selection_metrics
from ..models.blup import KernelBLUP
from ..preprocessing.splits import make_split
from ..selection.conformal import bayes_fdr_select, bh_select, clipped_pvalues, truncation_select
from ..selection.crossfit import assign_folds, crossfit_clipped_pvalues
from .runner import _task_path, build_tasks, get_ctx


def run_ext_task(cfg: dict, panel: str, trait: str, scheme: str, group: str, rep: int) -> dict:
    ecfg = cfg["extensions"]["crossfit"]
    K = int(ecfg["folds"])
    seed = task_seed(cfg["seed"], panel, trait, scheme, group, rep)
    rng = np.random.default_rng(seed)                       # identical stream to run_task -> identical split
    ctx = get_ctx(cfg, panel)
    sp_cfg, sel_cfg = cfg["split"], cfg["selection"]
    y_full = ctx.Y[trait].values.astype(float)
    idx_t = np.where(~np.isnan(y_full))[0]
    labels = None if scheme == "random" else ctx.groups[scheme][idx_t]
    sp = make_split(len(idx_t), ctx.dup[idx_t], scheme, labels, None if scheme == "random" else group, rng,
                    sp_cfg["test_frac_random"], sp_cfg["cal_frac"], sp_cfg["m_cap"])
    gtr, gcal, gte = idx_t[sp.train], idx_t[sp.cal], idx_t[sp.test]
    base = dict(panel=panel, trait=trait, scheme=scheme, group=sp.group, rep=rep)
    if len(gtr) < 30 or len(gcal) < 20 or len(gte) < 10:
        return dict(skipped=True, **base)
    G = ctx.G
    pool = np.r_[gtr, gcal]
    ypool, yte = y_full[pool], y_full[gte]
    ks = np.asarray(G[gte, gte], dtype=np.float64)
    t0 = time.perf_counter()

    # ---- K cross-fitted GBLUPs on the pool (fold-wise margins for calibration lines and for the candidates)
    folds = assign_folds(ctx.dup[pool], K, np.random.default_rng(task_seed(seed, "xfold")))
    cal_mu, cal_sd, te_mu, te_sd, cal_y = [], [], [], [], []
    ok_folds = 0
    for k in range(K):
        fit, hold = pool[folds != k], pool[folds == k]
        if len(fit) < 30 or len(hold) < 5:
            continue
        m = KernelBLUP().fit(np.asarray(G[np.ix_(fit, fit)], dtype=np.float64), y_full[fit])
        Kh, Ks = np.asarray(G[np.ix_(hold, fit)], dtype=np.float64), np.asarray(G[np.ix_(gte, fit)], dtype=np.float64)
        kh = np.asarray(G[hold, hold], dtype=np.float64)
        cal_mu.append(m.predict(Kh)), cal_sd.append(m.predictive_sd(m.pev(Kh, kh)))
        te_mu.append(m.predict(Ks)), te_sd.append(m.predictive_sd(m.pev(Ks, ks)))
        cal_y.append(y_full[hold])
        ok_folds += 1
    if ok_folds < 2:
        return dict(skipped=True, **base)
    # ---- full-pool model for truncation / plug-in baselines and the matched split baseline (T1 = gtr, C = gcal as in the main run)
    full = KernelBLUP().fit(np.asarray(G[np.ix_(pool, pool)], dtype=np.float64), ypool)
    mu_full = full.predict(np.asarray(G[np.ix_(gte, pool)], dtype=np.float64))
    t1 = KernelBLUP().fit(np.asarray(G[np.ix_(gtr, gtr)], dtype=np.float64), y_full[gtr])
    Kc, Ks1 = np.asarray(G[np.ix_(gcal, gtr)], dtype=np.float64), np.asarray(G[np.ix_(gte, gtr)], dtype=np.float64)
    mu_c1, mu_t1 = t1.predict(Kc), t1.predict(Ks1)
    sd_c1, sd_t1 = t1.predictive_sd(t1.pev(Kc, np.asarray(G[gcal, gcal], dtype=np.float64))), t1.predictive_sd(t1.pev(Ks1, ks))
    ycal = y_full[gcal]
    cres = np.concatenate([y - mu for y, mu in zip(cal_y, cal_mu)])
    res_sd = float(np.std(cres, ddof=1))
    n_pool = int(sum(len(y) for y in cal_y))

    rows = []
    for q in sel_cfg["quantiles"]:
        c = float(np.quantile(ypool, q))
        truth = yte > c
        for alpha in sel_cfg["alphas"]:
            for sname in ("raw", "pev"):
                nm = [((c - mu) / (1.0 if sname == "raw" else sd))[y <= c] for mu, sd, y in zip(cal_mu, cal_sd, cal_y)]
                tm = [(c - mu) / (1.0 if sname == "raw" else sd) for mu, sd in zip(te_mu, te_sd)]
                p = crossfit_clipped_pvalues(nm, n_pool, tm)
                rows.append(dict(**base, model="gblup", method=f"xcs_{sname}", alpha=alpha, q=q, m=len(gte), **selection_metrics(bh_select(p, alpha), truth)))
                s_c, s_t = (np.ones_like(mu_c1), np.ones_like(mu_t1)) if sname == "raw" else (sd_c1, sd_t1)
                nm1 = ((c - mu_c1) / s_c)[ycal <= c]
                p1 = clipped_pvalues(nm1, len(ycal), (c - mu_t1) / s_t)
                rows.append(dict(**base, model="gblup", method=f"scs_{sname}", alpha=alpha, q=q, m=len(gte), **selection_metrics(bh_select(p1, alpha), truth)))
            shape = np.mean(np.vstack(te_sd), axis=0)
            rows.append(dict(**base, model="gblup", method="xbayes", alpha=alpha, q=q, m=len(gte),
                             **selection_metrics(bayes_fdr_select(mu_full, res_sd * shape / np.sqrt(np.mean(np.concatenate(cal_sd) ** 2)), c, alpha), truth)))
        rows.append(dict(**base, model="gblup", method="xtrunc", alpha=np.nan, q=q, m=len(gte), **selection_metrics(truncation_select(mu_full, 1.0 - q), truth)))
    diag = dict(**base, kind="task", n_pool=int(len(pool)), n_cal_split=int(len(gcal)), n_null_cal_cross=int(sum((y <= np.quantile(ypool, sel_cfg["main_q"])).sum() for y in cal_y)),
                folds=ok_folds, seconds=time.perf_counter() - t0)
    return dict(skipped=False, rows=rows, diag=[diag])


def _worker_ext(cfg, t, raw_dir):
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    p = _task_path(raw_dir, t)
    if p.exists():
        return str(p), "cached"
    try:
        res = run_ext_task(cfg, *t)
    except Exception as e:  # visible, not hidden
        res = dict(skipped=True, error=repr(e), panel=t[0], trait=t[1], scheme=t[2], group=t[3], rep=t[4])
    p.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(p, "wt") as fh:
        json.dump(res, fh)
    return str(p), ("error" if res.get("error") else "skipped" if res.get("skipped") else "done")


def run_ext_tasks(cfg: dict, only: list[str] | None = None) -> dict:
    from joblib import Parallel, delayed
    raw_dir = resolve(cfg, "results") / "raw_ext"
    tasks = build_tasks(cfg, only)
    status = {"done": 0, "cached": 0, "skipped": 0, "error": 0}
    t0 = time.time()
    gen = Parallel(n_jobs=cfg["runtime"]["n_jobs"], backend="loky", return_as="generator_unordered", batch_size=1)(
        delayed(_worker_ext)(cfg, t, raw_dir) for t in tasks)
    for i, (_, st) in enumerate(gen, 1):
        status[st] += 1
        if i % 100 == 0 or i == len(tasks):
            print(f"[ext tasks] {i}/{len(tasks)}  {status}  {time.time() - t0:.0f}s", flush=True)
    return dict(n_tasks=len(tasks), seconds=time.time() - t0, **status)


def collect_ext(cfg: dict):
    import pandas as pd
    raw = resolve(cfg, "results") / "raw_ext"
    rows, diag = [], []
    for f in sorted(raw.rglob("*.json.gz")):
        with gzip.open(f, "rt") as fh:
            r = json.load(fh)
        if r.get("skipped"):
            continue
        rows += r["rows"]
        diag += r["diag"]
    df, dg = pd.DataFrame(rows), pd.DataFrame(diag)
    out = resolve(cfg, "results")
    df.to_csv(out / "raw_results_extension_crossfit.csv", index=False)
    return df, dg
