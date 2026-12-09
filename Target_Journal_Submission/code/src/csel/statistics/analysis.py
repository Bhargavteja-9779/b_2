"""Statistical analysis, following the protocol fixed before the experiments (S1 pre-registration).

Unit of analysis  : dataset x trait x held-out group (or x 'random' for exchangeable splits); unit value = mean over replicates.
Uncertainty       : two-stage cluster bootstrap (panels -> units) for means; units share genotypes/traits so they are not
                    independent, hence CIs are panel-clustered and p-values are reported as indicative.
Paired comparisons: Wilcoxon signed-rank on unit-level differences (two-sided); effect size = matched-pairs rank-biserial r;
                    Holm correction over the pre-listed primary family.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr, wilcoxon

UNIT = ["panel", "trait", "scheme", "group"]
CORE = ["truncation", "naive", "bayes_fdr_res", "bayes_fdr_pev", "ucp_res_raw", "ucp_clip_raw", "ucp_clip_pev", "cs_clip_raw",
        "cs_clip_pev", "cs_clip_learned", "cs_res_raw", "cs_res_pev", "cs_res_learned", "cs_clip_raw_w", "cs_clip_pev_w",
        "truncation_gc", "cs_clip_raw_gc", "cs_clip_pev_gc"]
LABEL = {
    "truncation": "Truncation selection (top 1-q)", "naive": "Threshold on prediction (mu > c)",
    "bayes_fdr_res": "Gaussian plug-in, homoscedastic", "bayes_fdr_pev": "Gaussian plug-in, PEV-shaped",
    "cs_clip_raw": "Conformal selection, raw", "cs_clip_pev": "Conformal selection, PEV-normalised (proposed)",
    "cs_clip_learned": "Conformal selection, learned scale", "cs_res_raw": "Residual-score CS, raw",
    "cs_res_pev": "Residual-score CS, PEV-normalised", "cs_res_learned": "Residual-score CS, learned scale",
    "cs_clip_raw_w": "Weighted CS, raw", "cs_clip_pev_w": "Weighted CS, PEV-normalised",
    "ucp_res_raw": "Lower-conformal-bound rule (no BH), raw", "ucp_res_pev": "Lower-conformal-bound rule (no BH), PEV",
    "ucp_clip_raw": "Clipped conformal p <= alpha (no BH), raw", "ucp_clip_pev": "Clipped conformal p <= alpha (no BH), PEV",
    "truncation_gc": "Truncation, group-trained model", "cs_clip_raw_gc": "CS raw, group-aware calibration",
    "cs_clip_pev_gc": "CS PEV, group-aware calibration",
}


def regime_of(scheme: str) -> str:
    return "random" if scheme == "random" else "shift"


# ------------------------------------------------------------------------------------------------ units
def unit_table(rows: pd.DataFrame, model: str, alpha: float, q: float) -> pd.DataFrame:
    d = rows[(rows.model == model) & (rows.q == q) & ((rows.alpha == alpha) | rows.alpha.isna())].copy()
    d["pi1"] = d.n_pos / d.m
    d["fdp_sel"] = d.fdp.where(d.n_sel > 0)           # FDP given at least one selection (NaN otherwise -> skipped by mean)
    d["none"] = (d.n_sel == 0).astype(float)
    g = d.groupby(UNIT + ["method"], as_index=False)
    u = g.agg(fdr=("fdp", "mean"), power=("power", "mean"), n_sel=("n_sel", "mean"), fdr_cond=("fdp_sel", "mean"),
              p_none=("none", "mean"), pi1=("pi1", "mean"), reps=("fdp", "size"), m=("m", "mean"))
    u["regime"] = u.scheme.map(regime_of)
    u["alpha"] = alpha
    u["bound"] = alpha * (1.0 - u.pi1)
    return u


def boot_mean(u: pd.DataFrame, col: str, B: int, seed: int = 1) -> tuple[float, float, float]:
    """Mean over units with a two-stage (panel -> unit) cluster-bootstrap 95 % CI."""
    u = u.dropna(subset=[col])
    if len(u) == 0:
        return (np.nan, np.nan, np.nan)
    rng = np.random.default_rng(seed)
    panels = {k: v[col].values for k, v in u.groupby("panel")}
    keys = list(panels)
    est = float(u[col].mean())
    means = np.empty(B)
    for b in range(B):
        pick = rng.integers(0, len(keys), len(keys))
        vals = np.concatenate([rng.choice(panels[keys[i]], size=len(panels[keys[i]]), replace=True) for i in pick])
        means[b] = vals.mean()
    lo, hi = np.percentile(means, [2.5, 97.5])
    return est, float(lo), float(hi)


def holm(pvals: list[float]) -> list[float]:
    m = len(pvals)
    order = np.argsort(pvals)
    adj = np.empty(m)
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (m - rank) * pvals[i])
        adj[i] = min(1.0, run)
    return adj.tolist()


def paired_test(a: pd.DataFrame, b: pd.DataFrame, col: str, B: int) -> dict:
    """a, b: unit tables of two methods; paired on UNIT keys."""
    m = a.merge(b, on=UNIT, suffixes=("_a", "_b"))
    m = m.dropna(subset=[f"{col}_a", f"{col}_b"])
    d = (m[f"{col}_a"] - m[f"{col}_b"]).values
    out = dict(n_units=int(len(d)), mean_diff=float(np.mean(d)) if len(d) else np.nan)
    if len(d) == 0:
        return out
    tmp = m[["panel"]].copy()
    tmp["d"] = d
    est, lo, hi = boot_mean(tmp, "d", B)
    out.update(diff_ci_lo=lo, diff_ci_hi=hi, median_diff=float(np.median(d)))
    if np.allclose(d, 0):
        out.update(p_wilcoxon=1.0, rank_biserial=0.0)
    else:
        w = wilcoxon(d, zero_method="wilcox", alternative="two-sided")
        r = np.abs(d)
        ranks = pd.Series(r).rank().values
        pos, neg = ranks[d > 0].sum(), ranks[d < 0].sum()
        out.update(p_wilcoxon=float(w.pvalue), rank_biserial=float((pos - neg) / (pos + neg)),
                   frac_a_lower=float(np.mean(d < 0)), frac_a_higher=float(np.mean(d > 0)))
    return out


# ------------------------------------------------------------------------------------------------ main analysis
def run_statistics(rows: pd.DataFrame, task: pd.DataFrame, ranking: pd.DataFrame, cands: pd.DataFrame, cfg: dict) -> dict:
    B = cfg["stats"]["bootstrap"]
    a0, q0 = cfg["selection"]["main_alpha"], cfg["selection"]["main_q"]
    res: dict = dict(config=dict(main_alpha=a0, main_q=q0, bootstrap=B))

    # ---- primary / secondary operating tables for every model
    tables = {}
    for model in rows.model.unique():
        u = unit_table(rows, model, a0, q0)
        tables[model] = u
        recs = []
        for meth in [m for m in CORE if m in set(u.method)]:
            for reg in ("random", "shift"):
                s = u[(u.method == meth) & (u.regime == reg)]
                if not len(s):
                    continue
                f = boot_mean(s, "fdr", B)
                p = boot_mean(s, "power", B)
                recs.append(dict(model=model, method=meth, regime=reg, n_units=len(s), fdr=f[0], fdr_lo=f[1], fdr_hi=f[2],
                                 power=p[0], power_lo=p[1], power_hi=p[2], n_sel=float(s.n_sel.mean()),
                                 p_no_selection=float(s.p_none.mean()), fdr_cond=float(s.fdr_cond.mean()), mean_pi1=float(s.pi1.mean()),
                                 bound=float(s.bound.mean()), frac_units_over_alpha=float((s.fdr > a0).mean())))
        res[f"main_{model}"] = recs
    main = tables["gblup"]

    # ---- pre-specified primary comparisons (GBLUP, alpha=0.2, q=0.8), Holm over the family of six
    def sub(meth, reg):
        return main[(main.method == meth) & (main.regime == reg)]

    fam = []
    for reg, meth, label in [("random", "cs_clip_raw", "C1 FDR(CS raw) - alpha, random"),
                             ("shift", "cs_clip_raw", "C2 FDR(CS raw) - alpha, shift")]:
        s = sub(meth, reg)
        zero = s.assign(fdr=s.fdr - a0)
        t = paired_test(zero.assign(fdr=zero.fdr), zero.assign(fdr=0.0), "fdr", B) if len(s) else {}
        t.update(name=label)
        fam.append(t)
    for reg, col, label, a, b in [("shift", "fdr", "C3 FDR(CS PEV) vs FDR(CS raw), shift", "cs_clip_pev", "cs_clip_raw"),
                                  ("random", "power", "C4 power(CS PEV) vs power(CS raw), random", "cs_clip_pev", "cs_clip_raw"),
                                  ("shift", "fdr", "C5 FDR(CS PEV) vs FDR(CS learned), shift", "cs_clip_pev", "cs_clip_learned"),
                                  ("shift", "fdr", "C6 FDR(CS PEV) vs FDR(truncation), shift", "cs_clip_pev", "truncation")]:
        t = paired_test(sub(a, reg), sub(b, reg), col, B)
        t.update(name=label)
        fam.append(t)
    ps = [t.get("p_wilcoxon", 1.0) for t in fam]
    for t, adj in zip(fam, holm(ps)):
        t["p_holm"] = adj
    res["primary_comparisons"] = fam

    # ---- secondary comparisons (shift and random), not part of the Holm family
    sec = []
    for a, b in [("cs_res_pev", "cs_res_raw"), ("cs_clip_pev_w", "cs_clip_raw_w"), ("cs_clip_raw_w", "cs_clip_raw"),
                 ("bayes_fdr_pev", "bayes_fdr_res"), ("cs_clip_pev", "bayes_fdr_pev")]:
        for reg in ("random", "shift"):
            for col in ("fdr", "power"):
                t = paired_test(sub(a, reg), sub(b, reg), col, B)
                t.update(name=f"{a} vs {b} [{col}, {reg}]")
                sec.append(t)
    # FDR relative to the exact theoretical bound alpha*(1 - pi1) (the quantity the guarantee actually bounds)
    for meth in ("cs_clip_raw", "cs_clip_pev", "cs_clip_learned", "bayes_fdr_pev", "truncation"):
        for reg in ("random", "shift"):
            s = sub(meth, reg)
            if len(s):
                t = paired_test(s, s.assign(fdr=s.bound), "fdr", B)
                t.update(name=f"FDR - alpha(1-pi1): {meth} [{reg}]")
                sec.append(t)
    res["secondary_comparisons"] = sec

    # ---- by scheme and by panel (GBLUP)
    by_scheme, by_panel = [], []
    for (reg_scheme, meth), s in main[main.method.isin(["truncation", "cs_clip_raw", "cs_clip_pev", "cs_clip_learned"])].groupby(["scheme", "method"]):
        by_scheme.append(dict(scheme=reg_scheme, method=meth, n_units=len(s), fdr=float(s.fdr.mean()), power=float(s.power.mean()),
                              p_none=float(s.p_none.mean()), pi1=float(s.pi1.mean())))
    for (p, reg, meth), s in main[main.method.isin(["truncation", "cs_clip_raw", "cs_clip_pev"])].groupby(["panel", "regime", "method"]):
        by_panel.append(dict(panel=p, regime=reg, method=meth, n_units=len(s), fdr=float(s.fdr.mean()), power=float(s.power.mean()),
                             p_none=float(s.p_none.mean()), pi1=float(s.pi1.mean())))
    res["by_scheme"], res["by_panel"] = by_scheme, by_panel

    # ---- sensitivity: alpha and q curves; targeted-calibration budgets
    sens_alpha, sens_q = [], []
    for a in cfg["selection"]["alphas"]:
        u = unit_table(rows, "gblup", a, q0)
        for meth in ["truncation", "bayes_fdr_pev", "cs_clip_raw", "cs_clip_pev", "cs_clip_learned", "cs_res_pev"]:
            for reg in ("random", "shift"):
                s = u[(u.method == meth) & (u.regime == reg)]
                if len(s):
                    sens_alpha.append(dict(alpha=a, method=meth, regime=reg, fdr=float(s.fdr.mean()), power=float(s.power.mean()),
                                           p_none=float(s.p_none.mean()), n_units=len(s)))
    for q in cfg["selection"]["quantiles"]:
        u = unit_table(rows, "gblup", a0, q)
        for meth in ["truncation", "cs_clip_raw", "cs_clip_pev"]:
            for reg in ("random", "shift"):
                s = u[(u.method == meth) & (u.regime == reg)]
                if len(s):
                    f = boot_mean(s, "fdr", B)
                    sens_q.append(dict(q=q, method=meth, regime=reg, fdr=f[0], fdr_lo=f[1], fdr_hi=f[2], power=float(s.power.mean()),
                                       pi1=float(s.pi1.mean()), p_none=float(s.p_none.mean())))
    res["sens_alpha"], res["sens_q"] = sens_alpha, sens_q
    tc = []
    for meth in [m for m in set(main.method) if "_tc" in m or "_ctl" in m]:
        s = main[(main.method == meth) & (main.regime == "shift")]
        if len(s):
            f = boot_mean(s, "fdr", B)
            tc.append(dict(method=meth, n_units=len(s), fdr=f[0], fdr_lo=f[1], fdr_hi=f[2], power=float(s.power.mean()),
                           p_none=float(s.p_none.mean()), m=float(s.m.mean())))
    res["targeted_calibration"] = sorted(tc, key=lambda r: r["method"])
    tc_tests = []
    for b in cfg["selection"]["tc_budgets"]:
        for sname in ("raw", "pev"):
            a_, b_ = main[main.method == f"cs_clip_{sname}_tc{b}"], main[main.method == f"cs_clip_{sname}_ctl{b}"]
            for col in ("fdr", "power"):
                t = paired_test(a_[a_.regime == "shift"], b_[b_.regime == "shift"], col, B)
                t.update(name=f"tc{b} vs ctl{b} ({sname}) [{col}]")
                tc_tests.append(t)
    res["targeted_calibration_tests"] = tc_tests

    # ---- mechanism: does FDR inflation track the relatedness gap / reliability ratio?
    tk = task[task.model == "gblup"].copy()
    tk["gap"] = tk.maxrel_cal - tk.maxrel_test
    gk = tk.groupby(UNIT, as_index=False).agg(gap=("gap", "mean"), pev_ratio=("pev_ratio", "mean"), rel_ratio=("rel_test", "mean"),
                                              rel_cal=("rel_cal", "mean"), r_cal=("r_cal", "mean"), r_test=("r_test", "mean"),
                                              h2_hat=("h2_hat", "mean"), pi1=("pi1_main", "mean"))
    gk["acc_drop"] = gk.r_cal - gk.r_test
    mech = []
    for meth in ("cs_clip_raw", "cs_clip_pev", "truncation"):
        s = main[(main.method == meth) & (main.regime == "shift")].merge(gk, on=UNIT, suffixes=("", "_t"))
        s["inflation"] = s.fdr - s.bound
        for feat in ("gap", "pev_ratio", "acc_drop", "h2_hat"):
            ok = s[[feat, "inflation"]].dropna()
            if len(ok) >= 8:
                rho, p = spearmanr(ok[feat], ok["inflation"])
                mech.append(dict(method=meth, feature=feat, n=len(ok), spearman=float(rho), p=float(p)))
    res["mechanism"] = mech
    res["mechanism_units"] = gk.to_dict("records")

    # ---- ranking quality of the scores (AUC / AP)
    rk = ranking.groupby(["model", "score", "q"], as_index=False).agg(auc=("auc", "mean"), ap=("ap", "mean"), n=("auc", "size"))
    rk["regime"] = "all"
    res["ranking"] = rk.to_dict("records")
    rr = ranking.assign(regime=ranking.scheme.map(regime_of)).groupby(["model", "score", "q", "regime"], as_index=False).agg(
        auc=("auc", "mean"), ap=("ap", "mean"), n=("auc", "size"))
    res["ranking_by_regime"] = rr.to_dict("records")

    # ---- predictive ability and diagnostics by regime
    td = task.assign(regime=task.scheme.map(regime_of)).groupby(["model", "regime"], as_index=False).agg(
        r_cal=("r_cal", "mean"), r_test=("r_test", "mean"), rel_cal=("rel_cal", "mean"), rel_test=("rel_test", "mean"),
        pev_ratio=("pev_ratio", "mean"), maxrel_cal=("maxrel_cal", "mean"), maxrel_test=("maxrel_test", "mean"),
        h2_hat=("h2_hat", "mean"), n_tasks=("r_cal", "size"))
    res["predictive_by_regime"] = td.to_dict("records")

    # ---- efficiency
    tcols = [c for c in task.columns if c.startswith("t_")]
    eff = task[task.model == "gblup"].groupby("panel", as_index=False).agg(
        n_train=("n_train", "median"), **{c: (c, "median") for c in tcols})
    res["efficiency_by_panel"] = eff.to_dict("records")

    # ---- error analysis from candidate-level records (GBLUP, alpha=main, q=main)
    if len(cands):
        cg = cands[cands.model == "gblup"].copy()
        cg["regime"] = cg.scheme.map(regime_of)
        err = []
        for reg in ("random", "shift"):
            for meth in ("truncation", "cs_clip_raw", "cs_clip_pev"):
                s = cg[(cg.regime == reg) & (cg[f"sel_{meth}"])]
                if not len(s):
                    continue
                fp, tp = s[~s.above], s[s.above]
                err.append(dict(regime=reg, method=meth, n_adv=len(s), n_fp=len(fp), n_tp=len(tp),
                                rel_fp=float(fp.rel.mean()) if len(fp) else np.nan, rel_tp=float(tp.rel.mean()) if len(tp) else np.nan,
                                sd_fp=float(fp.sd.mean()) if len(fp) else np.nan, sd_tp=float(tp.sd.mean()) if len(tp) else np.nan,
                                margin_fp=float(((fp.mu - fp.c) / fp.sd).mean()) if len(fp) else np.nan,
                                margin_tp=float(((tp.mu - tp.c) / tp.sd).mean()) if len(tp) else np.nan))
        res["error_analysis"] = err
        conf = []
        for reg in ("random", "shift"):
            for meth in ("truncation", "cs_clip_raw", "cs_clip_pev"):
                s = cg[cg.regime == reg]
                sel = s[f"sel_{meth}"]
                conf.append(dict(regime=reg, method=meth, TP=int((sel & s.above).sum()), FP=int((sel & ~s.above).sum()),
                                 FN=int((~sel & s.above).sum()), TN=int((~sel & ~s.above).sum())))
        res["confusion"] = conf
    fdp = rows[(rows.model == "gblup") & (rows.q == q0) & (rows.alpha == a0) & rows.method.isin(["cs_clip_raw", "cs_clip_pev"])].copy()
    fdp["regime"] = fdp.scheme.map(regime_of)
    res["fdp_tail"] = [dict(method=m, regime=r, frac_fdp_gt_0p5=float((s.fdp > 0.5).mean()), frac_fdp_eq_1=float((s.fdp >= 0.999).mean()),
                            p95=float(s.fdp.quantile(0.95)), frac_no_selection=float((s.n_sel == 0).mean()), n=len(s))
                      for (m, r), s in fdp.groupby(["method", "regime"])]
    res["_units"] = {m: t for m, t in tables.items()}
    return res


EXT_LABEL = {"xcs_raw": "Cross-fitted CS, raw", "xcs_pev": "Cross-fitted CS, PEV-normalised", "scs_raw": "Split CS, raw (matched)",
             "scs_pev": "Split CS, PEV-normalised (matched)", "xbayes": "Gaussian plug-in (cross-fitted)", "xtrunc": "Truncation (full-pool model)"}
LABEL.update(EXT_LABEL)


def run_ext_statistics(rows_ext: pd.DataFrame, cfg: dict) -> dict:
    """Exploratory cross-fit extension: same unit-level analysis as the main run (GBLUP, primary alpha and q)."""
    B = cfg["stats"]["bootstrap"]
    a0, q0 = cfg["selection"]["main_alpha"], cfg["selection"]["main_q"]
    u = unit_table(rows_ext, "gblup", a0, q0)
    out: dict = dict(config=dict(alpha=a0, q=q0, folds=cfg["extensions"]["crossfit"]["folds"]))
    recs = []
    for meth in ("xtrunc", "xbayes", "scs_raw", "scs_pev", "xcs_raw", "xcs_pev"):
        for reg in ("random", "shift"):
            s = u[(u.method == meth) & (u.regime == reg)]
            if not len(s):
                continue
            f, p = boot_mean(s, "fdr", B), boot_mean(s, "power", B)
            recs.append(dict(method=meth, regime=reg, n_units=len(s), fdr=f[0], fdr_lo=f[1], fdr_hi=f[2], power=p[0], power_lo=p[1], power_hi=p[2],
                             n_sel=float(s.n_sel.mean()), p_no_selection=float(s.p_none.mean()), fdr_cond=float(s.fdr_cond.mean()),
                             bound=float(s.bound.mean()), frac_units_over_alpha=float((s.fdr > a0).mean())))
    out["main"] = recs
    tests = []
    for a, b in (("xcs_raw", "scs_raw"), ("xcs_pev", "scs_pev"), ("xcs_pev", "xcs_raw")):
        for reg in ("random", "shift"):
            for col in ("fdr", "power", "p_none"):
                sa, sb = u[(u.method == a) & (u.regime == reg)], u[(u.method == b) & (u.regime == reg)]
                tt = paired_test(sa, sb, col, B)
                tt.update(name=f"{a} vs {b} [{col}, {reg}]")
                tests.append(tt)
    for meth in ("xcs_raw", "xcs_pev"):
        for reg in ("random", "shift"):
            s = u[(u.method == meth) & (u.regime == reg)]
            if len(s):
                tt = paired_test(s, s.assign(fdr=s.bound), "fdr", B)
                tt.update(name=f"FDR - alpha(1-pi1): {meth} [{reg}]")
                tests.append(tt)
    out["tests"] = tests
    # alpha sensitivity of the cross-fitted rule
    sa = []
    for a in cfg["selection"]["alphas"]:
        ua = unit_table(rows_ext, "gblup", a, q0)
        for meth in ("scs_raw", "xcs_raw", "xcs_pev"):
            for reg in ("random", "shift"):
                s = ua[(ua.method == meth) & (ua.regime == reg)]
                if len(s):
                    sa.append(dict(alpha=a, method=meth, regime=reg, fdr=float(s.fdr.mean()), power=float(s.power.mean()), p_none=float(s.p_none.mean()),
                                   bound=float(s.bound.mean()), n_units=len(s)))
    out["sens_alpha"] = sa
    out["_unit"] = u
    return out


def save_statistics(res: dict, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    units = res.pop("_units")
    for m, t in units.items():
        t.to_csv(out_dir / f"unit_table_{m}.csv", index=False)

    def _clean(o):
        if isinstance(o, dict):
            return {k: _clean(v) for k, v in o.items()}
        if isinstance(o, list):
            return [_clean(v) for v in o]
        if isinstance(o, (np.floating, float)):
            return None if (o != o) else float(o)
        if isinstance(o, (np.integer,)):
            return int(o)
        return o

    (out_dir / "statistics.json").write_text(json.dumps(_clean(res), indent=1))
    res["_units"] = units
