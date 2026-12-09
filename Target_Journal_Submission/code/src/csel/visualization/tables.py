"""Manuscript and supplementary tables, generated exclusively from the machine-readable results.

Every table is written both as CSV (tables/*.csv) and appended to tables/tables.md (human-readable, also read by the DOCX builder).
No number is typed by hand: cells are formatted from results/statistics.json and the tidy result tables."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from ..config import per_dataset, resolve
from ..statistics.analysis import LABEL, regime_of

REGIME = {"random": "Exchangeable (random split)", "shift": "Covariate shift (held-out group)"}


def _f(x, nd=3):
    return "" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x:.{nd}f}"


def _ci(v, lo, hi, nd=3):
    if v is None or lo is None or hi is None:
        return _f(v, nd)
    return f"{v:.{nd}f} [{lo:.{nd}f}, {hi:.{nd}f}]"


def _p(p):
    if p is None or (isinstance(p, float) and np.isnan(p)):
        return ""
    return "<0.001" if p < 0.001 else f"{p:.3f}"


class _Writer:
    def __init__(self, cfg):
        self.dir = resolve(cfg, "tables")
        self.dir.mkdir(parents=True, exist_ok=True)
        self.md = []

    def add(self, name: str, title: str, df: pd.DataFrame, note: str = "") -> None:
        df.to_csv(self.dir / f"{name}.csv", index=False)
        self.md.append(f"### {name}. {title}\n\n{df.to_markdown(index=False) if len(df) else '(no rows)'}\n" + (f"\n_{note}_\n" if note else ""))

    def close(self):
        (self.dir / "tables.md").write_text("\n".join(self.md))


def _main_table(stats: dict, key: str, methods: list[str]) -> pd.DataFrame:
    rows = []
    idx = {(r["method"], r["regime"]): r for r in stats.get(key, [])}
    for m in methods:
        for reg in ("random", "shift"):
            r = idx.get((m, reg))
            if r is None:
                continue
            rows.append({"Regime": REGIME[reg], "Method": LABEL.get(m, m), "Units": r["n_units"],
                         "FDR [95% CI]": _ci(r["fdr"], r["fdr_lo"], r["fdr_hi"]),
                         "Power [95% CI]": _ci(r["power"], r["power_lo"], r["power_hi"]),
                         "Mean no. selected": _f(r["n_sel"], 1), "P(no selection)": _f(r["p_no_selection"], 2),
                         "FDR given >=1 selection": _f(r.get("fdr_cond"), 3),
                         "Units with FDR > alpha": _f(r["frac_units_over_alpha"], 2),
                         "Guarantee bound alpha(1-pi1)": _f(r["bound"], 3)})
    return pd.DataFrame(rows)


def make_tables(cfg: dict, tabs: dict, stats: dict) -> None:
    w = _Writer(cfg)
    a0, q0 = cfg["selection"]["main_alpha"], cfg["selection"]["main_q"]
    rows, task = tabs["rows"], tabs["task"]

    # ---- T1 dataset summary
    cache = resolve(cfg, "cache")
    recs = []
    for name in cfg["data"]["datasets"]:
        sub = rows[rows.panel == name]
        if not len(sub):
            continue
        meta = {}
        for f in cache.glob(f"{name}_*/meta.json"):
            m = json.loads(f.read_text())
            if m.get("n") is not None:
                meta = m
        tk = task[(task.panel == name) & (task.model == "gblup")]
        recs.append({"Panel": name, "Species": meta.get("species", ""), "Genotyped lines (n)": meta.get("n", ""),
                     "Markers (GRM)": meta.get("n_markers_grm", ""), "Markers (ML)": meta.get("n_markers_ml", ""),
                     "Traits analysed": sub.trait.nunique(), "Held-out-group schemes": ", ".join(sorted(s for s in sub.scheme.unique() if s != "random")),
                     "Tasks (GBLUP)": len(tk), "Median n_train": _f(tk.n_train.median(), 0), "Median n_cal": _f(tk.n_cal.median(), 0),
                     "Median n_test": _f(tk.n_test.median(), 0), "Source": meta.get("source", "")})
    w.add("T1_dataset_summary", "Genotype-phenotype panels analysed", pd.DataFrame(recs))

    # ---- T2 main results, GBLUP
    main_methods = ["truncation", "naive", "bayes_fdr_res", "bayes_fdr_pev", "ucp_res_raw", "ucp_clip_raw", "cs_clip_raw",
                    "cs_clip_pev", "cs_clip_learned", "cs_res_raw", "cs_res_pev", "cs_res_learned"]
    w.add("T2_main_results_gblup", f"Selection of lines above the training-set {int(q0*100)}th percentile; GBLUP; nominal FDR alpha = {a0}",
          _main_table(stats, "main_gblup", main_methods),
          "FDR and power are means over units (panel x trait x held-out group; replicates averaged inside units); CIs are panel-clustered bootstrap percentile intervals.")

    # ---- T3 primary tests
    pr = []
    for t in stats.get("primary_comparisons", []):
        pr.append({"Comparison": t["name"], "Units": t.get("n_units"), "Mean difference": _ci(t.get("mean_diff"), t.get("diff_ci_lo"), t.get("diff_ci_hi")),
                   "Median difference": _f(t.get("median_diff")), "Rank-biserial r": _f(t.get("rank_biserial"), 2),
                   "Wilcoxon p": _p(t.get("p_wilcoxon")), "Holm-adjusted p": _p(t.get("p_holm"))})
    w.add("T3_primary_comparisons", "Pre-specified primary comparisons (Holm over six)", pd.DataFrame(pr),
          "Units are not independent (shared genotypes and traits); p-values are indicative, CIs are panel-clustered.")
    sec = []
    for t in stats.get("secondary_comparisons", []):
        sec.append({"Comparison": t["name"], "Units": t.get("n_units"), "Mean difference": _ci(t.get("mean_diff"), t.get("diff_ci_lo"), t.get("diff_ci_hi")),
                    "Rank-biserial r": _f(t.get("rank_biserial"), 2), "Wilcoxon p (uncorrected)": _p(t.get("p_wilcoxon"))})
    w.add("T4_secondary_comparisons", "Secondary comparisons (exploratory, not multiplicity-adjusted)", pd.DataFrame(sec))

    # ---- T5 ablation of the conformal ingredients
    abl = ["cs_clip_raw", "cs_clip_pev", "cs_clip_learned", "cs_res_raw", "cs_res_pev", "cs_res_learned", "cs_clip_raw_w", "cs_clip_pev_w",
           "cs_clip_raw_gc", "cs_clip_pev_gc", "truncation_gc", "ucp_clip_raw", "ucp_clip_pev", "ucp_res_raw"]
    w.add("T5_ablation", "Ablation: score, p-value construction, weighting, calibration design and multiplicity control (GBLUP)",
          _main_table(stats, "main_gblup", abl))

    # ---- T6 other models
    for key, nm in (("main_xgb", "XGBoost"), ("main_mlp", "MLP")):
        t = _main_table(stats, key, ["truncation", "naive", "bayes_fdr_res", "cs_clip_raw", "cs_clip_pev", "cs_res_raw", "cs_res_pev"])
        if len(t):
            w.add(f"T6_main_results_{key[5:]}", f"Main results with {nm} as the predictive model", t)

    # ---- T7/T8 robustness by scheme and panel
    bs = pd.DataFrame(stats.get("by_scheme", []))
    if len(bs):
        bs["Method"] = bs.method.map(lambda m: LABEL.get(m, m))
        w.add("T7_by_scheme", "FDR and power by split scheme (GBLUP)",
              bs.rename(columns={"scheme": "Scheme", "n_units": "Units", "fdr": "FDR", "power": "Power", "p_none": "P(no selection)", "pi1": "Positive fraction"})
                [["Scheme", "Method", "Units", "FDR", "Power", "P(no selection)", "Positive fraction"]].round(3))
    bp = pd.DataFrame(stats.get("by_panel", []))
    if len(bp):
        bp["Method"] = bp.method.map(lambda m: LABEL.get(m, m))
        w.add("T8_by_panel", "FDR and power by panel and regime (GBLUP)",
              bp.rename(columns={"panel": "Panel", "regime": "Regime", "n_units": "Units", "fdr": "FDR", "power": "Power", "p_none": "P(no selection)", "pi1": "Positive fraction",
                                 "n_cal": "Median n_cal", "n_train": "Median n_train"})
                [["Panel", "Median n_train", "Median n_cal", "Regime", "Method", "Units", "FDR", "Power", "P(no selection)", "Positive fraction"]].round(3))

    # ---- T9 sensitivity
    sa = pd.DataFrame(stats.get("sens_alpha", []))
    if len(sa):
        sa["Method"] = sa.method.map(lambda m: LABEL.get(m, m))
        w.add("T9_sensitivity_alpha", "Sensitivity to the nominal FDR level alpha (GBLUP)",
              sa.rename(columns={"alpha": "alpha", "regime": "Regime", "fdr": "FDR", "power": "Power", "p_none": "P(no selection)", "n_units": "Units"})
                [["alpha", "Regime", "Method", "Units", "FDR", "Power", "P(no selection)"]].round(3))
    sq = pd.DataFrame(stats.get("sens_q", []))
    if len(sq):
        sq["Method"] = sq.method.map(lambda m: LABEL.get(m, m))
        sq["FDR [95% CI]"] = [_ci(a, b, c) for a, b, c in zip(sq.fdr, sq.fdr_lo, sq.fdr_hi)]
        w.add("T10_sensitivity_q", "Sensitivity to the benchmark quantile q (GBLUP, alpha = %s)" % a0,
              sq.rename(columns={"q": "q", "regime": "Regime", "power": "Power", "pi1": "Positive fraction", "p_none": "P(no selection)"})
                [["q", "Regime", "Method", "FDR [95% CI]", "Power", "Positive fraction", "P(no selection)"]].round(3))

    # ---- T11 targeted calibration
    tc = pd.DataFrame(stats.get("targeted_calibration", []))
    if len(tc):
        tc["FDR [95% CI]"] = [_ci(a, b, c) for a, b, c in zip(tc.fdr, tc.fdr_lo, tc.fdr_hi)]
        def _tc_label(m):
            import re as _re
            g = _re.fullmatch(r"cs_clip_(pev|raw)_(tc|ctl)(\d+)", m)
            if not g:
                return LABEL.get(m, m)
            sc = "PEV-normalised" if g.group(1) == "pev" else "raw"
            kind = "targeted labels" if g.group(2) == "tc" else "matched control labels"
            return f"Conformal selection, {sc}, +{g.group(3)} {kind}"
        tc["Method"] = tc.method.map(_tc_label)
        w.add("T11_targeted_calibration", "Targeted calibration: labelled target-population candidates added to the calibration set vs matched random-control labels",
              tc.rename(columns={"n_units": "Units", "power": "Power", "p_none": "P(no selection)", "m": "Mean test size"})
                [["Method", "Units", "FDR [95% CI]", "Power", "P(no selection)", "Mean test size"]].round(3))
    tt = []
    for t in stats.get("targeted_calibration_tests", []):
        tt.append({"Comparison": t["name"], "Units": t.get("n_units"), "Mean difference": _ci(t.get("mean_diff"), t.get("diff_ci_lo"), t.get("diff_ci_hi")),
                   "Wilcoxon p (uncorrected)": _p(t.get("p_wilcoxon"))})
    if tt:
        w.add("T12_targeted_calibration_tests", "Targeted vs control calibration (paired by unit)", pd.DataFrame(tt))

    # ---- T13 mechanism
    me = pd.DataFrame(stats.get("mechanism", []))
    if len(me):
        me["Method"] = me.method.map(lambda m: LABEL.get(m, m))
        w.add("T13_mechanism", "Spearman correlation between FDR inflation (FDR - alpha(1-pi1)) and unit-level shift diagnostics (shift regime)",
              me.rename(columns={"feature": "Diagnostic", "n": "Units", "spearman": "Spearman rho", "p": "p (uncorrected)"})
                [["Method", "Diagnostic", "Units", "Spearman rho", "p (uncorrected)"]].round(3))

    # ---- T14 predictive ability
    pb = pd.DataFrame(stats.get("predictive_by_regime", []))
    if len(pb):
        w.add("T14_predictive_diagnostics", "Predictive ability and uncertainty diagnostics by regime",
              pb.rename(columns={"model": "Model", "regime": "Regime", "r_cal": "r (calibration)", "r_test": "r (test)", "rel_cal": "Mean reliability (cal)",
                                 "rel_test": "Mean reliability (test)", "pev_ratio": "PEV ratio test/cal", "h2_hat": "REML h2", "n_tasks": "Tasks"})
                [["Model", "Regime", "Tasks", "r (calibration)", "r (test)", "Mean reliability (cal)", "Mean reliability (test)", "PEV ratio test/cal", "REML h2"]].round(3))
    rk = pd.DataFrame(stats.get("ranking_by_regime", []))
    if len(rk):
        rk = rk[rk.q == q0]
        w.add("T15_ranking_quality", f"Ranking quality of the selection scores for the event Y > c (q = {q0})",
              rk.rename(columns={"model": "Model", "score": "Score", "regime": "Regime", "auc": "AUC", "ap": "Average precision", "n": "Tasks"})
                [["Model", "Score", "Regime", "Tasks", "AUC", "Average precision"]].round(3))

    # ---- T16 error analysis
    ea = pd.DataFrame(stats.get("error_analysis", []))
    if len(ea):
        ea["Method"] = ea.method.map(lambda m: LABEL.get(m, m))
        w.add("T16_error_analysis", "Properties of false vs true discoveries (GBLUP; candidate-level records)",
              ea.rename(columns={"regime": "Regime", "n_adv": "Selected", "n_fp": "False", "n_tp": "True", "rel_fp": "Reliability FP", "rel_tp": "Reliability TP",
                                 "sd_fp": "Pred. SD FP", "sd_tp": "Pred. SD TP", "margin_fp": "Std. margin FP", "margin_tp": "Std. margin TP"})
                [["Regime", "Method", "Selected", "False", "True", "Reliability FP", "Reliability TP", "Pred. SD FP", "Pred. SD TP", "Std. margin FP", "Std. margin TP"]].round(3))
    cf = pd.DataFrame(stats.get("confusion", []))
    if len(cf):
        cf["Method"] = cf.method.map(lambda m: LABEL.get(m, m))
        w.add("T17_confusion", "Pooled confusion counts (candidate level, GBLUP)", cf.rename(columns={"regime": "Regime"})[["Regime", "Method", "TP", "FP", "FN", "TN"]])
    ft = pd.DataFrame(stats.get("fdp_tail", []))
    if len(ft):
        ft["Method"] = ft.method.map(lambda m: LABEL.get(m, m))
        w.add("T18_fdp_tail", "Distribution tail of the false discovery proportion per replicate",
              ft.rename(columns={"regime": "Regime", "frac_fdp_gt_0p5": "P(FDP>0.5)", "frac_fdp_eq_1": "P(FDP=1)", "p95": "95th pct FDP",
                                 "frac_no_selection": "P(no selection)", "n": "Replicates"})
                [["Regime", "Method", "Replicates", "P(FDP>0.5)", "P(FDP=1)", "95th pct FDP", "P(no selection)"]].round(3))

    oc = pd.DataFrame(stats.get("oracle_ceiling", []))
    if len(oc):
        oc["Regime"] = oc.regime.map({"random": "Exchangeable (random split)", "shift": "Covariate shift (held-out group)"})
        short = lambda k: ("Average-FDR oracle" if k.startswith("average-FDR") else "Strict oracle prefix" if k.startswith("per-replicate")
                           else "Best fixed length meeting FDR <= alpha" if k.startswith("best fixed") else k.replace("fixed ", "Fixed ").replace(" list", ""))
        oc["kind"] = oc.kind.map(short)
        oc = oc.rename(columns={"kind": "Rule (uses the labels; not a valid procedure)", "power": "Power", "fdr": "FDR", "mean_k": "Mean list length", "n_units": "Units"})
        w.add("T25_oracle_ceiling", "Ceilings for rules that rank candidates by the point prediction (GBLUP, alpha = 0.2, q = 0.8)",
              oc[["Regime", "Rule (uses the labels; not a valid procedure)", "Units", "FDR", "Power", "Mean list length"]].round(3).fillna("none"))

    stt = pd.DataFrame(stats.get("stratified", []))
    if len(stt):
        stt["Method"] = stt.method.map(lambda m: LABEL.get(m, m))
        stt["FDR [95% CI]"] = stt.apply(lambda r: f"{r.fdr:.3f} [{r.fdr_lo:.3f}, {r.fdr_hi:.3f}]", axis=1)
        stt["Excess FDR [95% CI]"] = stt.apply(lambda r: f"{r.excess:+.3f} [{r.excess_lo:+.3f}, {r.excess_hi:+.3f}]", axis=1)
        cols = {"kind": "Stratification", "stratum": "Stratum", "n_units": "Units", "power": "Power", "p_none": "P(no selection)", "frac_over_alpha": "Units with FDR > alpha"}
        w.add("T26_stratified_excess_fdr", "Post hoc stratified analysis: FDR and excess FDR (FDR - alpha(1-pi1)) by panel size class and by panel x scheme (group-clustered bootstrap)",
              stt.rename(columns=cols)[["Stratification", "Stratum", "Method", "Units", "FDR [95% CI]", "Excess FDR [95% CI]", "Power", "P(no selection)", "Units with FDR > alpha"]].round(3))
    rb = pd.DataFrame(stats.get("remedy_effects_by_class", []))
    if len(rb):
        rb["Difference [95% CI]"] = rb.apply(lambda r: f"{r.mean_diff:+.3f} [{r.lo:+.3f}, {r.hi:+.3f}]", axis=1)
        w.add("T27_remedy_effects_by_class", "Post hoc: paired effects of remedies (minus plain CS raw) on FDR and power under held-out groups, by panel size class",
              rb.rename(columns={"stratum": "Panel class", "comparison": "Comparison", "metric": "Metric", "n_units": "Units"})[["Panel class", "Comparison", "Metric", "Units", "Difference [95% CI]"]])

    # ---- T19 efficiency
    ef = pd.DataFrame(stats.get("efficiency_by_panel", []))
    if len(ef):
        keep = {"panel": "Panel", "n_train": "n_train", "t_gblup_fit": "GBLUP fit (s)", "t_pev": "PEV (s)", "t_learned_scale": "Learned scale (s)",
                "t_xgb_fit": "XGBoost fit (s)", "t_mlp_fit": "MLP fit (s)", "t_select": "All selection rules (s)", "t_total": "Task total (s)"}
        w.add("T19_efficiency", "Median wall-clock cost per task (CPU)", ef[[c for c in keep if c in ef.columns]].rename(columns=keep).round(3))

    # ---- T20 leakage / split audit
    tk = task[task.model == "gblup"]
    aud = tk.groupby(["panel", "scheme"], as_index=False).agg(
        tasks=("n_train", "size"), n_train=("n_train", "median"), n_cal=("n_cal", "median"), n_test=("n_test", "median"))
    meta_rows = []
    for name in cfg["data"]["datasets"]:
        for f in cache.glob(f"{name}_*/meta.json"):
            m = json.loads(f.read_text())
            if m.get("n") is not None:
                meta_rows.append({"panel": name, "dup_groups": m.get("n_dup_groups"), "lines_in_dup_groups": m.get("n_lines_in_dup_groups")})
    if meta_rows:
        aud = aud.merge(pd.DataFrame(meta_rows).drop_duplicates("panel"), on="panel", how="left")
    w.add("T20_leakage_audit", "Split audit: sizes of training / calibration / test sets and near-duplicate genotype groups (kept inside one split)",
          aud.rename(columns={"panel": "Panel", "scheme": "Scheme", "tasks": "Tasks", "dup_groups": "Duplicate-genotype groups",
                              "lines_in_dup_groups": "Lines in multi-line groups"}).round(1),
          "Disjointness of train/calibration/test indices and the use of training labels only for the benchmark c are asserted in code (tests/test_splits.py, runner assertions).")

    # ---- T21 hyper-parameters / protocol
    hp = [("Seed", cfg["seed"]), ("Nominal FDR levels", cfg["selection"]["alphas"]), ("Benchmark quantiles q", cfg["selection"]["quantiles"]),
          ("Primary operating point (alpha, q)", f"({a0}, {q0})"), ("Calibration fraction of the non-test pool", cfg["split"]["cal_frac"]),
          ("Random-split test fraction", cfg["split"]["test_frac_random"]), ("Test-set cap m", cfg["split"]["m_cap"]),
          ("k-means clusters (label-free)", cfg["split"]["n_clusters"]), ("Duplicate-genotype correlation threshold", cfg["data"]["dup_corr_threshold"]),
          ("Weight clipping range", cfg["selection"]["weight_clip"]), ("Targeted-calibration budgets", cfg["selection"]["tc_budgets"]),
          ("XGBoost", cfg["models"]["xgb"]), ("MLP", cfg["models"]["mlp"]), ("Bootstrap resamples", cfg["stats"]["bootstrap"]),
          ("Replicates (random)", cfg["split"]["reps_random"]), ("Replicates (held-out group)", cfg["split"]["reps_group"])]
    w.add("T21_protocol_hyperparameters", "Experimental protocol and hyper-parameters (from config/default.yaml)",
          pd.DataFrame([{"Setting": k, "Value": str(v)} for k, v in hp]))
    # ---- exploratory cross-fit extension (only if it was run)
    ef = resolve(cfg, "results") / "statistics_extension_crossfit.json"
    if ef.exists():
        ext = json.loads(ef.read_text())
        eidx = {(r["method"], r["regime"]): r for r in ext["main"]}
        rows_e = []
        for m in ("xtrunc", "xbayes", "scs_raw", "scs_pev", "xcs_raw", "xcs_pev"):
            for reg in ("random", "shift"):
                r = eidx.get((m, reg))
                if r:
                    rows_e.append({"Regime": REGIME[reg], "Method": LABEL.get(m, m), "Units": r["n_units"], "FDR [95% CI]": _ci(r["fdr"], r["fdr_lo"], r["fdr_hi"]),
                                   "Power [95% CI]": _ci(r["power"], r["power_lo"], r["power_hi"]), "Mean no. selected": _f(r["n_sel"], 1),
                                   "P(no selection)": _f(r["p_no_selection"], 2), "FDR given >=1 selection": _f(r.get("fdr_cond"), 3),
                                   "Guarantee bound alpha(1-pi1)": _f(r["bound"], 3)})
        w.add("T22_extension_crossfit", "Exploratory (post hoc) cross-fitted conformal selection vs matched split rules (GBLUP; benchmark from all pool labels)", pd.DataFrame(rows_e),
              "Not pre-registered; no finite-sample guarantee is claimed for the cross-fitted rules.")
        tt = [{"Comparison": t["name"], "Units": t.get("n_units"), "Mean difference": _ci(t.get("mean_diff"), t.get("diff_ci_lo"), t.get("diff_ci_hi")),
               "Wilcoxon p (uncorrected)": _p(t.get("p_wilcoxon"))} for t in ext["tests"]]
        w.add("T23_extension_crossfit_tests", "Paired comparisons for the exploratory extension (exploratory, uncorrected)", pd.DataFrame(tt))
    # ---- design robustness (only if the supplementary summary exists)
    rb = resolve(cfg, "supplementary") / "S4_design_robustness.csv"
    if rb.exists():
        d = pd.read_csv(rb)
        d["Method"] = d.method.map(lambda m: LABEL.get(m, m))
        w.add("T24_design_robustness", "Design robustness: FDR, power and P(no selection) at alpha = %s, q = %s (GBLUP; six small panels, 3 traits)" % (a0, q0),
              d.rename(columns={"design": "Design", "regime": "Regime", "units": "Units", "fdr": "FDR", "power": "Power", "p_none": "P(no selection)", "bound": "Bound alpha(1-pi1)"})
                [["Design", "Regime", "Method", "Units", "FDR", "Power", "P(no selection)", "Bound alpha(1-pi1)"]])
    w.close()
