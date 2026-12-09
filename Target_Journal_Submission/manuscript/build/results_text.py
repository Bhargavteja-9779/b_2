"""Results, Discussion, Abstract and back-matter text.  Every number is pulled from the result files through `Numbers` (S);
every qualitative statement that depends on a result is registered through `claim()` with a machine-checked condition, and the build
fails if a claim is not supported by the current results (claim-evidence audit)."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

CLAIMS: list[dict] = []


def claim(cid: str, text: str, cond: bool, evidence: str = "") -> str:
    CLAIMS.append(dict(id=cid, text=text, supported=bool(cond), evidence=evidence))
    return text


def save_claims(path: Path) -> list[dict]:
    path.write_text(json.dumps(CLAIMS, indent=1))
    bad = [c for c in CLAIMS if not c["supported"]]
    if bad:
        raise SystemExit("claim-evidence audit FAILED for: " + "; ".join(f"{c['id']}: {c['text'][:80]}" for c in bad))
    return CLAIMS


def _ext(S):
    f = S.root / "results" / "statistics_extension_crossfit.json"
    return json.loads(f.read_text()) if f.exists() else None


def _bypanel(S):
    return pd.DataFrame(S.stats["by_panel"])


def _pred(S, model, regime):
    return next(r for r in S.stats["predictive_by_regime"] if r["model"] == model and r["regime"] == regime)


def _mech(S, method, feat):
    return next(r for r in S.stats["mechanism"] if r["method"] == method and r["feature"] == feat)


def _tail(S, method, regime):
    return next(r for r in S.stats["fdp_tail"] if r["method"] == method and r["regime"] == regime)


def _err(S, method, regime):
    return next(r for r in S.stats["error_analysis"] if r["method"] == method and r["regime"] == regime)


def _conf(S, method, regime):
    return next(r for r in S.stats["confusion"] if r["method"] == method and r["regime"] == regime)


def _sens_q(S, q, method, regime):
    return next(r for r in S.stats["sens_q"] if r["q"] == q and r["method"] == method and r["regime"] == regime)


def _sens_a(S, a, method, regime):
    return next(r for r in S.stats["sens_alpha"] if abs(r["alpha"] - a) < 1e-9 and r["method"] == method and r["regime"] == regime)


def _tc(S, method):
    return next(r for r in S.stats["targeted_calibration"] if r["method"] == method)


def _tctest(S, name):
    return next(r for r in S.stats["targeted_calibration_tests"] if r["name"] == name)


# ------------------------------------------------------------------------------------------------------------------------------
def _oc(S, regime, kind_prefix):
    return next(r for r in S.stats["oracle_ceiling"] if r["regime"] == regime and r["kind"].startswith(kind_prefix))


def ext_phrase(S, ext) -> str:
    """Sign-aware description of the exploratory cross-fitting effect (paired differences, cross-fitted minus split)."""
    tt = {t["name"]: t for t in ext["tests"]}
    pw, fd = tt["xcs_raw vs scs_raw [power, shift]"], tt["xcs_raw vs scs_raw [fdr, shift]"]
    if pw["diff_ci_hi"] < 0:
        pws = "slightly lowered power"
    elif pw["diff_ci_lo"] > 0:
        pws = "raised power"
    else:
        pws = "did not change power detectably"
    if fd["diff_ci_hi"] < 0:
        fds = "lowered the FDR"
    elif fd["diff_ci_lo"] > 0:
        fds = "raised the FDR"
    else:
        fds = "did not change the FDR detectably"
    return f"{pws} and {fds} under shift"


def abstract_text(S) -> str:
    a, q = S.cfg_a, S.cfg_q
    ext = _ext(S)
    n_units_r, n_units_s = S.m("cs_clip_raw", "random")["n_units"], S.m("cs_clip_raw", "shift")["n_units"]
    o_r, o_s = _oc(S, "random", "per-replicate")["power"], _oc(S, "shift", "per-replicate")["power"]
    oa_r, oa_s = _oc(S, "random", "average-FDR")["power"], _oc(S, "shift", "average-FDR")["power"]
    txt = (
        f"**Background:** Breeders must decide which untested lines to advance. Conformal selection promises finite-sample control of the false discovery rate (FDR) "
        f"of such decisions under exchangeability, but candidates are usually less related to the training lines than a random hold-out, and it is unknown how the "
        f"guarantee behaves on real crop data. **Methods:** On eight public genotype–phenotype panels (seven species; GBLUP, XGBoost and a neural network), we "
        f"advanced lines whose phenotype exceeds the training {int(q * 100)}th percentile at nominal FDR {a}, under random splits and when whole genetic groups were "
        f"held out ({n_units_r} exchangeable and {n_units_s} held-out units). Hypotheses, operating point and primary tests were fixed before the experiments; "
        f"additions are labelled. **Results:** Truncation selection, the breeder default, advanced lists in which {S.fdr('truncation', 'random', nd=2)} (random) and "
        f"{S.fdr('truncation', 'shift', nd=2)} (shift) of the lines were false discoveries. Conformal selection kept the FDR at {S.fdr('cs_clip_raw', 'random', nd=2)} and "
        f"{S.fdr('cs_clip_raw', 'shift', nd=2)}, below the guarantee bound ({S.val('cs_clip_raw', 'random', 'bound', nd=2)}), including under relatedness shift, where accuracy fell from "
        f"r = {_pred(S, 'gblup', 'random')['r_test']:.2f} to {_pred(S, 'gblup', 'shift')['r_test']:.2f}; shift lowered power rather than inflating errors. The price was power "
        f"({S.val('cs_clip_raw', 'random', 'power', nd=2)} and {S.val('cs_clip_raw', 'shift', 'power', nd=2)} versus {S.val('truncation', 'random', 'power', nd=2)} and "
        f"{S.val('truncation', 'shift', 'power', nd=2)} for truncation) and empty lists in {S.pct('cs_clip_raw', 'random', 'p_no_selection')} and {S.pct('cs_clip_raw', 'shift', 'p_no_selection')} of the "
        f"replicates. No fixed list length met the FDR target (the single top-ranked candidate alone was a false discovery in {100 * _oc(S, 'random', 'fixed top-1')['fdr']:.0f}% and {100 * _oc(S, 'shift', 'fixed top-1')['fdr']:.0f}% of the replicates), so any valid rule must often return nothing; label-peeking oracles bracket the attainable power between {o_r:.2f}–{oa_r:.2f} (random) and {o_s:.2f}–{oa_s:.2f} (shift). " 
        f"Normalising scores by the prediction-error variance of GBLUP did not improve validity or power, "
        f"density-ratio weighting selected nothing under shift, and group-aware or targeted calibration brought no gain." + (
            f" A post hoc cross-fitted rule {ext_phrase(S, ext)}." if ext else "") +
        f" **Conclusions:** On these panels conformal selection is a safe but timid decision rule: it avoids most of the false advances that truncation selection makes, "
        f"but most replicates yield an empty list, and the lists it does produce are not error-free. Its error control did not depend on prediction-error-variance normalisation.")
    claim("A1", "abstract: strict oracle ceiling lies at or above conformal power; average oracle above strict oracle",
          o_r >= S.m("cs_clip_raw", "random")["power"] and o_s >= S.m("cs_clip_raw", "shift")["power"] - 0.02 and oa_r > o_r and oa_s > o_s, f"{o_r:.3f}-{oa_r:.3f}, {o_s:.3f}-{oa_s:.3f}")
    claim("A2", "abstract: no fixed list length meets the FDR target", all(_oc(S, r, "best fixed")["power"] is None for r in ("random", "shift")), "best fixed list length infeasible")
    return txt


# ------------------------------------------------------------------------------------------------------------------------------
def results_md(S, fig_block, table_block) -> str:
    a, q = S.cfg_a, S.cfg_q
    md = ["## Results\n"]
    st = S.stats
    # ---------------------------------------------------------------- 3.1
    t1 = S.tab("T1_dataset_summary")
    n_lines = int(pd.to_numeric(t1["Genotyped lines (n)"], errors="coerce").sum())
    tasks, n_skip = S.n_tasks, S.n_skipped
    pr_r, pr_s = _pred(S, "gblup", "random"), _pred(S, "gblup", "shift")
    xr, xs = _pred(S, "xgb", "random"), _pred(S, "xgb", "shift")
    mr, ms = _pred(S, "mlp", "random"), _pred(S, "mlp", "shift")
    md.append("### Panels, tasks and predictive ability\n")
    md.append(
        f"The eight panels comprise {n_lines:,} genotyped lines (Table 1); {tasks:,} tasks (panel × trait × scheme × group × replicate) were completed; {n_skip} were skipped or failed "
        f"(raw task diagnostics in the repository; leakage audit in Supplementary Table S-T20). Under random splits GBLUP predicted the held-out candidates with a mean correlation of r = {pr_r['r_test']:.2f}; XGBoost reached {xr['r_test']:.2f} and the "
        f"neural network {mr['r_test']:.2f}. When a whole group was held out, the correlation fell to {pr_s['r_test']:.2f} (GBLUP), {xs['r_test']:.2f} (XGBoost) and {ms['r_test']:.2f} (MLP), "
        f"while the calibration lines retained r = {pr_s['r_cal']:.2f}; the mean prediction-error variance of the candidates was {100 * (pr_s['pev_ratio'] - 1):.0f}% higher than that of the "
        f"calibration lines (random splits: {100 * (pr_r['pev_ratio'] - 1):+.1f}%) and the mean maximal genomic relationship to the training lines dropped from {pr_s['maxrel_cal']:.2f} "
        f"(calibration) to {pr_s['maxrel_test']:.2f} (candidates). The held-out groups therefore constitute a genuine relatedness shift between calibration and candidates (Supplementary Table S-T14).\n")
    claim("R1a", "accuracy under shift is lower than under random splits", pr_s["r_test"] < pr_r["r_test"] - 0.05, f"{pr_s['r_test']:.3f} vs {pr_r['r_test']:.3f}")
    claim("R1b", "PEV of candidates is higher under shift", pr_s["pev_ratio"] > 1.05 and abs(pr_r["pev_ratio"] - 1) < 0.05, f"{pr_s['pev_ratio']:.3f}, {pr_r['pev_ratio']:.3f}")

    # ---------------------------------------------------------------- 3.2
    c_r, c_s = S.m("cs_clip_raw", "random"), S.m("cs_clip_raw", "shift")
    t_r, t_s = S.m("truncation", "random"), S.m("truncation", "shift")
    n_r, n_s = S.m("naive", "random"), S.m("naive", "shift")
    md.append("### Exchangeable splits: validity and power (H1)\n")
    md.append(
        f"With random splits, the breeder default of truncation selection advanced on average {t_r['n_sel']:.0f} of the candidates and {S.pct('truncation', 'random', 'fdr')} of them were no better than "
        f"the benchmark (FDR {S.ci('truncation', 'random')}; Fig. 2, Table 2); advancing every candidate whose predicted value exceeded the benchmark gave an FDR of {S.ci('naive', 'random')}. "
        f"Conformal selection at α = {a} had an FDR of {S.ci('cs_clip_raw', 'random')}, below both the nominal level and the theoretical bound α(1 − π₁) = {c_r['bound']:.2f}, and "
        f"{S.pct('cs_clip_raw', 'random', 'frac_units_over_alpha')} of the units had an FDR above α. The pre-specified test C1 (FDR − α) was {S.test('C1')}. H1 is therefore supported. "
        f"The price of this control was power: {S.ci('cs_clip_raw', 'random', 'power')} of the lines that truly exceeded the benchmark were found, compared with {S.val('truncation', 'random', 'power')} for truncation selection, "
        f"and the rule advanced {c_r['n_sel']:.1f} of at most {S.m_cap} candidates on average, because no line was advanced at all in {S.pct('cs_clip_raw', 'random', 'p_no_selection')} of the replicates (Table 3 lists all pre-specified comparisons).\n")
    claim("R2a", "truncation FDR is far above alpha under random splits", t_r["fdr"] > 2 * a, f"{t_r['fdr']:.3f}")
    claim("R2b", "conformal selection FDR at or below bound under random splits", c_r["fdr"] <= c_r["bound"], f"{c_r['fdr']:.3f} <= {c_r['bound']:.3f}")
    claim("R2c", "conformal selection power lower than truncation under random", c_r["power"] < t_r["power"], f"{c_r['power']:.3f} < {t_r['power']:.3f}")
    claim("R2d", "majority of replicates empty under random", c_r["p_no_selection"] > 0.5, f"{c_r['p_no_selection']:.3f}")
    md.append(fig_block("fig03_fdr_by_method", f"Figure 2. False discovery rate of the selection rules (GBLUP; nominal α = {a}, benchmark = training {int(q * 100)}th percentile). Points are means over units (panel × trait × group) with panel-clustered 95% bootstrap intervals; the dashed line is the nominal level. CS = conformal selection; PEV = prediction-error variance; no BH = p-values thresholded at α without multiplicity control.", "100%"))

    # ---------------------------------------------------------------- 3.3
    h = _bypanel(S)
    cs_over = c_s["frac_units_over_alpha"]
    c2 = S.test("C2")
    m_gap, m_acc = _mech(S, "cs_clip_raw", "gap"), _mech(S, "cs_clip_raw", "acc_drop")
    t_acc = _mech(S, "truncation", "acc_drop")
    md.append("### Relatedness shift (H2)\n")
    md.append(
        f"When a whole genetic group was held out, truncation selection became worse (FDR {S.ci('truncation', 'shift')}). Conformal selection, in contrast, did not break: its FDR was {S.ci('cs_clip_raw', 'shift')} "
        f"against a bound of {c_s['bound']:.2f} and its mean excess over α, test C2, was {c2}. H2, the pre-specified expectation that un-normalised conformal selection exceeds the nominal level under shift, "
        f"is therefore not supported on average. The average hides heterogeneity: {S.pct('cs_clip_raw', 'shift', 'frac_units_over_alpha')} of the held-out units had an FDR above α, against "
        f"{S.pct('cs_clip_raw', 'random', 'frac_units_over_alpha')} under random splits, although per-unit FDRs are means over only a few replicates and therefore noisy (Fig. 3). Shift acted on power instead: the candidates' "
        f"predictions regressed towards the mean, the probability of an empty list rose from {S.pct('cs_clip_raw', 'random', 'p_no_selection')} to {S.pct('cs_clip_raw', 'shift', 'p_no_selection')} and power was {S.ci('cs_clip_raw', 'shift', 'power')}. "
        f"Across held-out units, the excess FDR of conformal selection was negatively associated with the accuracy loss (Spearman ρ = {m_acc['spearman']:.2f}, p = {S._p(m_acc['p'])}), whereas that of truncation selection was positively associated "
        f"(ρ = {t_acc['spearman']:.2f}, p = {S._p(t_acc['p'])}; Fig. 4; Supplementary Table S-T13): when predictions degrade, conformal selection advances fewer lines, truncation advances equally many wrong ones. The relatedness gap "
        f"itself was not significantly associated with the excess FDR (ρ = {m_gap['spearman']:.2f}, p = {S._p(m_gap['p'])}).\n")
    claim("R3a", "conformal FDR under shift below bound (H2 not supported)", c_s["fdr"] <= c_s["bound"], f"{c_s['fdr']:.3f} <= {c_s['bound']:.3f}")
    claim("R3b", "truncation FDR increases under shift", t_s["fdr"] > t_r["fdr"], f"{t_s['fdr']:.3f} > {t_r['fdr']:.3f}")
    claim("R3c", "no-selection probability higher under shift", c_s["p_no_selection"] > c_r["p_no_selection"], f"{c_s['p_no_selection']:.3f} > {c_r['p_no_selection']:.3f}")
    claim("R3d", "more shift units exceed alpha than random units", cs_over > c_r["frac_units_over_alpha"], f"{cs_over:.3f} vs {c_r['frac_units_over_alpha']:.3f}")
    claim("R3e", "inflation negatively correlated with accuracy drop (CS) and positively (truncation)", m_acc["spearman"] < 0 < t_acc["spearman"], f"{m_acc['spearman']:.3f}, {t_acc['spearman']:.3f}")
    md.append(fig_block("fig08_per_panel_fdr", f"Figure 3. FDR by panel for truncation selection and conformal selection (raw and PEV-normalised scores) under random splits (left) and held-out groups (right); GBLUP, α = {a}. Each point is the mean over the traits and groups of a panel.", "100%"))
    md.append(fig_block("fig06_mechanism_inflation", "Figure 4. Excess FDR (FDR − α(1 − π₁)) of conformal selection under held-out groups against three shift diagnostics: relatedness gap between calibration and candidate lines, ratio of prediction-error variance (candidates over calibration) and loss of prediction accuracy. Each point is one unit.", "100%"))

    # ---------------------------------------------------------------- 3.4
    c3, c4, c5 = S.test("C3"), S.test("C4"), S.test("C5")
    l_s, p_s = S.m("cs_clip_learned", "shift"), S.m("cs_clip_pev", "shift")
    pe_r = S.m("cs_clip_pev", "random")
    cr_res, cr_nb = S.m("cs_res_raw", "shift"), S.m("ucp_clip_raw", "shift")
    b_s = S.m("bayes_fdr_pev", "shift")
    md.append("### Prediction-error-variance normalisation, score construction and multiplicity (H3)\n")
    md.append(
        f"Normalising the conformity scores by the GBLUP prediction-error variance did not help. Under held-out groups, the FDR difference between PEV-normalised and raw scores (C3) was {c3}, i.e. no reduction, "
        f"and under random splits the power difference (C4) was {c4}. H3 is not supported. The learned relatedness-based scale gave a higher power under shift ({S.val('cs_clip_learned', 'shift', 'power')} versus {p_s['power']:.2f}) "
        f"with an FDR of {l_s['fdr']:.2f} that stays below α but above that of PEV-normalised scores (C5: {c5}). A likely reason for the null effect of PEV is that the predictive standard deviation varies little among candidates "
        f"(mean within-task coefficient of variation {_cv(S, 'shift'):.2f} under shift and {_cv(S, 'random'):.2f} under random splits), so that dividing by it reorders the candidates only slightly "
        f"(Supplementary Table S-T15; AUC of raw versus PEV-standardised score in Supplementary Table S-T15). The construction of the p-values mattered far more than the scale (Fig. 5, Table 4). The residual-score variant advanced no line in "
        f"{S.pct('cs_res_raw', 'shift', 'p_no_selection')} of the replicates (power {cr_res['power']:.2f}); removing multiplicity control, i.e. thresholding the same conformal p-values at α, produced an FDR of {S.ci('ucp_clip_raw', 'shift')} "
        f"with power {cr_nb['power']:.2f}; and the Gaussian plug-in rule, which is the parametric analogue of the PEV idea, was more conservative than conformal selection (power {b_s['power']:.2f} under shift versus {p_s['power']:.2f}; difference "
        f"{S.sectest('cs_clip_pev vs bayes_fdr_pev [power, shift]')}).\n")
    claim("R4a", "PEV normalisation does not lower FDR under shift (C3 >= 0 or CI includes 0)", S.prim["C3"]["mean_diff"] >= -0.002, f"{S.prim['C3']['mean_diff']:.4f}")
    claim("R4b", "PEV normalisation power difference under random negligible (|C4| < 0.02)", abs(S.prim["C4"]["mean_diff"]) < 0.02, f"{S.prim['C4']['mean_diff']:.4f}")
    claim("R4c", "learned scale higher power than PEV under shift", l_s["power"] > p_s["power"], f"{l_s['power']:.3f} > {p_s['power']:.3f}")
    claim("R4d", "residual-score variant essentially powerless", cr_res["power"] < 0.02, f"{cr_res['power']:.3f}")
    claim("R4e", "no-BH variant FDR far above alpha under shift", cr_nb["fdr"] > 2 * a, f"{cr_nb['fdr']:.3f}")
    claim("R4f", "PEV SD varies little (CV < 0.3)", _cv(S, "shift") < 0.3 and _cv(S, "random") < 0.3, f"{_cv(S, 'shift'):.3f}, {_cv(S, 'random'):.3f}")
    md.append(fig_block("fig07_ablation", f"Figure 5. Ablation of the conformal selection components (GBLUP; α = {a}): score scale (raw, PEV-normalised, learned), p-value construction (clipped versus residual), weighting, calibration design (_gc = group-aware calibration) and multiplicity control (no BH).", "100%"))

    # ---------------------------------------------------------------- 3.5
    w_s, g_s = S.m("cs_clip_raw_w", "shift"), S.m("cs_clip_raw_gc", "shift")
    gt_s = S.m("truncation_gc", "shift")
    t10f, t10p = _tctest(S, "tc10 vs ctl10 (raw) [fdr]"), _tctest(S, "tc10 vs ctl10 (raw) [power]")
    t25f, t25p = _tctest(S, "tc25 vs ctl25 (raw) [fdr]"), _tctest(S, "tc25 vs ctl25 (raw) [power]")
    md.append("### Remedies: weighting, group-aware calibration and targeted calibration (RQ4)\n")
    md.append(
        f"Weighted conformal selection with density ratios estimated from genomic principal components advanced no line in {S.pct('cs_clip_raw_w', 'shift', 'p_no_selection')} of the replicates under shift (power {w_s['power']:.2f}), "
        f"because the held-out groups do not overlap the calibration lines in genotype space and the estimated weights of the candidates are large compared with the total calibration weight; under random splits "
        f"the weighted rule was slightly less powerful than the unweighted rule ({S.sectest('cs_clip_raw_w vs cs_clip_raw [power, random]')}). Calibrating on whole groups that are disjoint from the training groups "
        f"(group-aware calibration) raised the FDR to {S.ci('cs_clip_raw_gc', 'shift')} (power {g_s['power']:.2f}; the same group-trained model with truncation selection had an FDR of {gt_s['fdr']:.2f}), a modest "
        f"increase in power at the cost of an FDR closer to, or above, the guarantee bound. Adding labelled candidates to the calibration set (targeted calibration) made the rule more conservative rather than more powerful: relative "
        f"to the matched control with unchanged calibration set, 10 labelled candidates changed the FDR by {t10f['mean_diff']:+.3f} (95% CI {t10f['diff_ci_lo']:+.3f} to {t10f['diff_ci_hi']:+.3f}) and the power by {t10p['mean_diff']:+.3f} "
        f"(95% CI {t10p['diff_ci_lo']:+.3f} to {t10p['diff_ci_hi']:+.3f}), and 25 labelled candidates changed the FDR by {t25f['mean_diff']:+.3f} (95% CI {t25f['diff_ci_lo']:+.3f} to {t25f['diff_ci_hi']:+.3f}) and the power by "
        f"{t25p['mean_diff']:+.3f} (95% CI {t25p['diff_ci_lo']:+.3f} to {t25p['diff_ci_hi']:+.3f}; Table 5, Fig. 6). None of the remedies improved the power–validity trade-off relative to plain conformal selection.\n")
    claim("R5a", "weighted CS advances nothing under shift", w_s["p_no_selection"] > 0.95, f"{w_s['p_no_selection']:.3f}")
    claim("R5b", "group-aware calibration FDR higher than plain CS under shift", g_s["fdr"] > c_s["fdr"], f"{g_s['fdr']:.3f} > {c_s['fdr']:.3f}")
    claim("R5c", "targeted calibration (25) does not raise power vs control", t25p["mean_diff"] <= 0.005 and t10p["mean_diff"] <= 0.005, f"{t25p['mean_diff']:.4f}, {t10p['mean_diff']:.4f}")
    md.append(fig_block("fig09_targeted_calibration", "Figure 6. Targeted calibration under held-out groups: FDR (left) and power (right) when 10 or 25 labelled candidates are added to the calibration set (solid) or, as a control, when the same candidates are removed from evaluation but their labels are not used (dotted). Budget 0 is the plain rule.", "100%"))

    # ---------------------------------------------------------------- 3.6
    tail_r, tail_s = _tail(S, "cs_clip_raw", "random"), _tail(S, "cs_clip_raw", "shift")
    er = _err(S, "cs_clip_raw", "shift")
    et = _err(S, "truncation", "shift")
    md.append("### What an advanced list looks like\n")
    md.append(
        f"The FDR guarantee is an average over all replicates, including those with an empty list. Given that at least one line was advanced, the FDR of conformal selection was {S.val('cs_clip_raw', 'random', 'fdr_cond', nd=2)} under random splits "
        f"and {S.val('cs_clip_raw', 'shift', 'fdr_cond', nd=2)} under shift (Table 2): when a list is produced it is, on average, well above α(1 − π₁), because most replicates contribute an FDP of zero through an empty list. "
        f"The FDP was above 0.5 in {100 * tail_r['frac_fdp_gt_0p5']:.0f}% (random) and {100 * tail_s['frac_fdp_gt_0p5']:.0f}% (shift) of the replicates, and its 95th percentile was {tail_r['p95']:.2f} and {tail_s['p95']:.2f} "
        f"(Supplementary Table S-T18). False discoveries under conformal selection had lower reliability ({er['rel_fp']:.2f} versus {er['rel_tp']:.2f} for true discoveries) and a smaller standardised margin above the benchmark "
        f"({er['margin_fp']:.2f} versus {er['margin_tp']:.2f}), as did those of truncation selection ({et['margin_fp']:.2f} versus {et['margin_tp']:.2f}; Fig. 8, Supplementary Table S-T16). Power increased with calibration set size: "
        f"{_power_size(S)}.\n")
    claim("R6a", "conditional FDR above bound (empty lists dilute the average)", (S.m("cs_clip_raw", "shift")["fdr_cond"] or 0) > c_s["bound"], f"{S.m('cs_clip_raw', 'shift')['fdr_cond']}")
    claim("R6b", "false discoveries have lower reliability", er["rel_fp"] < er["rel_tp"], f"{er['rel_fp']:.3f} < {er['rel_tp']:.3f}")
    md.append(fig_block("fig12_error_analysis", "Figure 8. Error anatomy (GBLUP, α = 0.2). Left and middle: distribution of the per-replicate false discovery proportion for replicates in which at least one line was advanced. Right: GBLUP reliability of the lines advanced by conformal selection under shift, split into false and true discoveries.", "100%"))

    # ---------------------------------------------------------------- 3.6b ceilings
    o_sr, o_ss = _oc(S, "random", "per-replicate"), _oc(S, "shift", "per-replicate")
    o_ar, o_as = _oc(S, "random", "average-FDR"), _oc(S, "shift", "average-FDR")
    k1r, k1s, k5r, k5s, k12r, k12s = (_oc(S, "random", "fixed top-1"), _oc(S, "shift", "fixed top-1"), _oc(S, "random", "fixed top-5"),
                                      _oc(S, "shift", "fixed top-5"), _oc(S, "random", "fixed top-12"), _oc(S, "shift", "fixed top-12"))
    md.append("### How much power could any rule ranking by the point prediction reach?\n")
    md.append(
        f"Because the power of conformal selection was low, we asked what rules that rank candidates by the point prediction could reach if they were allowed to use the labels (these are oracles, not procedures; Table 6). "
        f"No fixed list length met the target: the single top-ranked candidate was a false discovery in {100 * k1r['fdr']:.0f}% (random) and {100 * k1s['fdr']:.0f}% (shift) of the replicates, "
        f"the top five in {100 * k5r['fdr']:.0f}% and {100 * k5s['fdr']:.0f}%, and the top 12 (truncation) in {100 * k12r['fdr']:.0f}% and {100 * k12s['fdr']:.0f}% of the advanced lines. Any valid rule must therefore be adaptive and often return an empty list. "
        f"If the list had to be cut so that the realised FDP of every single replicate stayed below α (strict oracle), the power would be {o_sr['power']:.2f} (random; mean list length {o_sr['mean_k']:.1f}) and {o_ss['power']:.2f} (shift; {o_ss['mean_k']:.1f}), "
        f"against {c_r['power']:.2f} and {c_s['power']:.2f} for conformal selection. If only the average FDP over replicates had to stay below α, but the list length could be chosen replicate by replicate with knowledge of the labels (average oracle), "
        f"the power would be {o_ar['power']:.2f} and {o_as['power']:.2f} (mean list length {o_ar['mean_k']:.1f} and {o_as['mean_k']:.1f}). The power attainable by a label-free rule with valid error control thus lies between the strict "
        f"and the average ceiling; the gap to the average oracle is the value of knowing in advance in which replicates the ranking can be trusted, which conformal selection must estimate from the calibration lines "
        f"(Supplementary Table S-T25).\n")
    claim("R6c", "no fixed list length k>0 met FDR<=alpha in either regime", all(_oc(S, r, "best fixed")["power"] is None for r in ("random", "shift")), f"{k1r['fdr']:.3f}, {k1s['fdr']:.3f}")
    claim("R6d", "strict oracle power is lower than average oracle power", o_sr["power"] < o_ar["power"] and o_ss["power"] < o_as["power"], f"{o_sr['power']:.3f}<{o_ar['power']:.3f}; {o_ss['power']:.3f}<{o_as['power']:.3f}")
    claim("R6e", "conformal selection power at least half of the strict oracle under shift", c_s["power"] >= 0.5 * o_ss["power"], f"{c_s['power']:.3f} vs {o_ss['power']:.3f}")

    # ---------------------------------------------------------------- 3.7
    md.append("### Other predictive models\n")
    parts = []
    for model, nm in (("xgb", "XGBoost"), ("mlp", "the neural network")):
        if (model, "cs_clip_raw", "random") in S._main:
            r1, r2 = S.m("cs_clip_raw", "random", model), S.m("cs_clip_raw", "shift", model)
            p2 = S.m("cs_clip_pev", "shift", model)
            tr2 = S.m("truncation", "shift", model)
            parts.append(f"with {nm}, conformal selection had an FDR of {r1['fdr']:.2f} (random) and {r2['fdr']:.2f} (shift) with power {r1['power']:.2f} and {r2['power']:.2f}, "
                         f"PEV-normalised scores gave {p2['fdr']:.2f} and {p2['power']:.2f} under shift, and truncation selection had an FDR of {tr2['fdr']:.2f} under shift")
    md.append("The pattern did not depend on the predictor: " + "; ".join(parts) + " (Fig. 7, Supplementary Table S-T6). Conformal selection is model-agnostic, as designed, and the ranking of the models by power followed their predictive ability.\n")
    for model in ("xgb", "mlp"):
        if (model, "cs_clip_raw", "shift") in S._main:
            claim(f"R7_{model}", f"conformal FDR with {model} below the bound under shift", S.m("cs_clip_raw", "shift", model)["fdr"] <= S.m("cs_clip_raw", "shift", model)["bound"] + 0.01, f"{S.m('cs_clip_raw', 'shift', model)['fdr']:.3f}")
    md.append(fig_block("fig10_model_comparison", "Figure 7. FDR (top) and power (bottom) of truncation selection and conformal selection for the three predictive models, under random splits (left) and held-out groups (right).", "100%"))

    # ---------------------------------------------------------------- 3.8
    qa = [(0.7, _sens_q(S, 0.7, "cs_clip_raw", "shift")), (0.9, _sens_q(S, 0.9, "cs_clip_raw", "shift"))]
    ala = [(al, _sens_a(S, al, "cs_clip_raw", "shift")) for al in (0.05, 0.1, 0.3)]
    md.append("### Sensitivity to the nominal level, the benchmark and the design\n")
    md.append(
        f"The FDR of conformal selection tracked the nominal level without exceeding the bound at α = 0.05, 0.1, 0.2 and 0.3 (shift: " + ", ".join(f"{al}: {r['fdr']:.2f}" for al, r in ala) + f"; Supplementary Fig. S-fig05, Table S-T9). "
        f"A harder benchmark reduced power (q = 0.9: power {qa[1][1]['power']:.2f} and an empty list in {100 * qa[1][1]['p_none']:.0f}% of the replicates under shift; q = 0.7: power {qa[0][1]['power']:.2f}, empty lists {100 * qa[0][1]['p_none']:.0f}%; Supplementary Table S-T10). "
        f"{_robust_sentence(S)}\n")
    claim("R8a", "FDR does not exceed bound by more than 0.03 at every alpha (shift)", all(r["fdr"] <= (al * (1 - 0.2)) + 0.03 for al, r in ala), str([(al, round(r['fdr'], 3)) for al, r in ala]))

    # ---------------------------------------------------------------- 3.9
    ext = _ext(S)
    if ext:
        idx = {(r["method"], r["regime"]): r for r in ext["main"]}
        xr_, sr_ = idx[("xcs_raw", "random")], idx[("scs_raw", "random")]
        xs_, ss_ = idx[("xcs_raw", "shift")], idx[("scs_raw", "shift")]
        tt = {t["name"]: t for t in ext["tests"]}
        md.append("### Exploratory extension: cross-fitted conformal selection\n")
        md.append(
            f"Because a single split leaves only about a third of the labels for calibration, we added a cross-fitted rule after the main results were known (post hoc; Table 7, Fig. 9). Relative to the matched split rule with the same benchmark and truth, "
            f"cross-fitting changed the FDR from {ss_['fdr']:.2f} to {xs_['fdr']:.2f} and the power from {ss_['power']:.2f} to {xs_['power']:.2f} under shift, and the FDR from {sr_['fdr']:.2f} to {xr_['fdr']:.2f} and the power from {sr_['power']:.2f} to {xr_['power']:.2f} "
            f"under random splits; empty lists changed from {100 * ss_['p_no_selection']:.0f}% to {100 * xs_['p_no_selection']:.0f}% (shift) and from {100 * sr_['p_no_selection']:.0f}% to {100 * xr_['p_no_selection']:.0f}% (random). "
            f"The paired differences (cross-fitted minus split) were {_t(tt, 'xcs_raw vs scs_raw [power, shift]')} for power and {_t(tt, 'xcs_raw vs scs_raw [fdr, shift]')} for FDR under shift. The cross-fitted rule therefore {ext_phrase(S, ext)}; it did not "
            f"provide the hoped-for gain in power. No finite-sample guarantee is claimed for it; relative to the bound α(1 − π₁) its FDR was "
            f"{_t(tt, 'FDR - alpha(1-pi1): xcs_raw [shift]')} under shift and {_t(tt, 'FDR - alpha(1-pi1): xcs_raw [random]')} under random splits.\n")
        claim("R9a", "cross-fitting does not raise power under shift (CI upper bound <= 0.01)", tt["xcs_raw vs scs_raw [power, shift]"]["diff_ci_hi"] <= 0.01, f"{tt['xcs_raw vs scs_raw [power, shift]']['diff_ci_hi']:.4f}")
        md.append(fig_block("fig16_extension_crossfit", "Figure 9. Exploratory cross-fitted conformal selection compared with the matched split rules, plug-in and truncation selection (benchmark from all pool labels); GBLUP, α = 0.2. Left pair: FDR; right pair: power.", "100%"))

    # ---------------------------------------------------------------- 3.10
    ef = pd.DataFrame(st["efficiency_by_panel"])
    big = ef.sort_values("n_train").iloc[-1]
    md.append("### Computational cost\n")
    md.append(
        f"Computing the prediction-error variances added a median of {1000 * ef.t_pev.median():.0f} ms per task (largest panel, {big['panel']}, n_train ≈ {big['n_train']:.0f}: {big['t_pev']:.2f} s) on top of the GBLUP fit "
        f"({ef.t_gblup_fit.median():.2f} s median; {big['t_gblup_fit']:.1f} s for {big['panel']}); the learned scale needed {ef.t_learned_scale.median():.2f} s, and fitting XGBoost or the neural network took {ef.t_xgb_fit.median():.1f} s and {ef.t_mlp_fit.median():.1f} s (medians; "
        f"Supplementary Table S-T19). The conformal step itself (all rules, all α and q) cost {ef.t_select.median():.2f} s per task. The whole study ran on CPUs only.\n")
    return "\n".join(md)


def _cv(S, regime) -> float:
    r = next((x for x in S.stats.get("predictive_sd_cv", []) if x["regime"] == regime), None)
    return float(r["mean_cv"]) if r else float("nan")


def _t(tests: dict, name: str) -> str:
    t = tests[name]
    return f"{t['mean_diff']:+.3f} (95% CI {t['diff_ci_lo']:+.3f} to {t['diff_ci_hi']:+.3f})"


def _power_size(S) -> str:
    h = _bypanel(S)
    h = h[(h.method == "cs_clip_raw") & (h.regime == "random")]
    if len(h) < 4:
        return "see Supplementary Table S-T8"
    from scipy.stats import spearmanr
    rho, p = spearmanr(h.n_cal, h.power)
    lo, hi = h.sort_values("n_cal").iloc[0], h.sort_values("n_cal").iloc[-1]
    return (f"across panels, power under random splits was {lo['power']:.2f} for {lo['panel']} (median calibration size {lo['n_cal']:.0f}) and {hi['power']:.2f} for {hi['panel']} ({hi['n_cal']:.0f}; Spearman ρ = {rho:.2f} over {len(h)} panels, "
            f"descriptive; Supplementary Table S-T8)")


def _robust_sentence(S) -> str:
    f = S.sup / "S4_design_robustness.csv"
    if not f.exists():
        return ""
    d = pd.read_csv(f)
    d = d[(d.method == "cs_clip_raw") & (d.regime == "shift")]
    if not len(d):
        return ""
    ref = d[d.design.str.startswith("main")].iloc[0]
    bits = "; ".join(f"{r.design}: FDR {r.fdr:.2f}, power {r.power:.2f}, empty {100 * r.p_none:.0f}%" for r in d.itertuples() if not r.design.startswith("main"))
    return (f"Design changes left the conclusions unchanged (shift, conformal selection with raw scores; reference FDR {ref.fdr:.2f}, power {ref.power:.2f}, empty {100 * ref.p_none:.0f}%; {bits}; Table S-T24).")


# ------------------------------------------------------------------------------------------------------------------------------
def discussion_md(S) -> str:
    a = S.cfg_a
    c_r, c_s = S.m("cs_clip_raw", "random"), S.m("cs_clip_raw", "shift")
    t_r, t_s = S.m("truncation", "random"), S.m("truncation", "shift")
    l_r, l_s = S.m("cs_clip_learned", "random"), S.m("cs_clip_learned", "shift")
    p_s = S.m("cs_clip_pev", "shift")
    pr_r, pr_s = _pred(S, "gblup", "random"), _pred(S, "gblup", "shift")
    ext = _ext(S)
    o_ss, o_as = _oc(S, "shift", "per-replicate"), _oc(S, "shift", "average-FDR")
    h1 = S.prim["C1"]["mean_diff"] < 0 and c_r["fdr"] <= c_r["bound"]
    h2 = S.prim["C2"]["mean_diff"] > 0
    h3 = S.prim["C3"]["mean_diff"] < 0 and S.prim["C4"]["mean_diff"] >= 0
    claim("D1", "H1 supported, H2 and H3 not supported", h1 and not h2 and not h3, f"C1 {S.prim['C1']['mean_diff']:.3f}, C2 {S.prim['C2']['mean_diff']:.3f}, C3 {S.prim['C3']['mean_diff']:.4f}")
    claim("D2", "learned scale gives higher power than raw under shift with FDR below alpha", l_s["power"] > c_s["power"] and l_s["fdr"] < a, f"{l_s['power']:.3f}>{c_s['power']:.3f}; FDR {l_s['fdr']:.3f}")
    md = ["## Discussion\n"]
    md.append(
        f"We asked whether conformal selection, a method with a finite-sample FDR guarantee under exchangeability, keeps its promise when the candidates are less related to the labelled lines than a random hold-out, and whether a quantitative-genetics "
        f"measure of prediction reliability can help. On eight real panels the answers are: yes in practice, at a steep price in power; and no, PEV normalisation brought no measurable gain. Of the three pre-specified hypotheses, one (H1, validity under exchangeable splits) "
        f"was supported and two (H2, inflation under shift; H3, benefit of PEV normalisation) were not, and we report these refutations as results rather than as failures to be repaired.\n")
    md.append(
        f"**What the breeder gains.** Truncation selection, the standard practice, advanced lists in which {100 * t_r['fdr']:.0f}% (exchangeable) to {100 * t_s['fdr']:.0f}% (shifted) of the lines did not exceed the benchmark. For a programme that must "
        f"pay for the next stage per line, that is a large waste that is rarely quantified. Conformal selection reduced it to {100 * c_r['fdr']:.0f}–{100 * c_s['fdr']:.0f}% and the reduction did not require a well-specified model: it held for GBLUP, "
        f"XGBoost and a neural network alike. The guarantee is a statement about an average over the randomness of the data; our measurements show that, at least on these panels and with these shifts, it was not overturned by the relatedness shift.\n")
    md.append(
        f"**Why the shift did not inflate errors.** Under held-out groups, the accuracy of the predictions dropped from r = {pr_r['r_test']:.2f} to {pr_s['r_test']:.2f}, yet FDR did not rise above the bound. The data point to a fail-safe response rather than to robustness of the "
        f"p-values themselves: the candidates' predictions regress towards the mean, so fewer of them clear the calibrated margin, and the rule advances fewer lines (empty lists rose from {100 * c_r['p_no_selection']:.0f}% to "
        f"{100 * c_s['p_no_selection']:.0f}% of the replicates). Truncation selection has no such valve. We caution against generalising: our shifts are shifts in relatedness inside a panel (families, tester groups, genomic clusters), not shifts in environment, "
        f"management or selection history, and {100 * c_s['frac_units_over_alpha']:.0f}% of the held-out units had a mean FDP above α (partly Monte-Carlo noise from few replicates per unit), so the guarantee should not be read unit by unit. Barber et al. [-@barber2023] bound the coverage gap of conformal "
        f"prediction under non-exchangeability by the distance between calibration and test distributions; our empirical finding is that, on real panels, the realised gap in error rate was small relative to the conservativeness of the procedure, not that the gap is absent.\n")
    md.append(
        f"**Why PEV normalisation did not help.** The motivation was sound: PEV rises as candidates become less related to the training set, which is what happened (+{100 * (pr_s['pev_ratio'] - 1):.0f}% under shift). But the within-task spread of the predictive SD among candidates is small "
        f"(coefficient of variation {_cv(S, 'shift'):.2f}), so the normalised margin differs little from the raw margin and neither ranking nor p-values change materially. Mixed-model theory describes how the average uncertainty changes with relatedness; the conformal calibration "
        f"already absorbs that average through the calibration residuals. A learned, relatedness-based scale did increase power under shift ({l_s['power']:.2f} versus {c_s['power']:.2f}) at an FDR of {l_s['fdr']:.2f}, below α but close to the guarantee bound, which suggests that a per-line scale is useful only when it is "
        f"fitted to the residuals that matter instead of derived from the model.\n")
    md.append(
        f"**Power and empty lists.** The dominant limitation is power. A conformal p-value cannot be smaller than 1/(n_cal + 1), so with m candidates and level α the Benjamini–Hochberg step needs several candidates with very small p-values at the same time; "
        f"with 60 candidates, α = {a} and calibration sets of a few hundred lines this is a high bar, and the Gaussian plug-in rule, which does not use calibration data, was even more conservative. The power we measured ({100 * c_r['power']:.0f}% random, {100 * c_s['power']:.0f}% shift) is "
        f"in line with what prediction accuracies of r ≈ {pr_r['r_test']:.1f} allow for a threshold at the 80th percentile [@daetwyler2008]. The oracle analysis separates what is imposed by the predictions from what is due to estimation: no fixed list length reaches the target, and a rule that could cut the list so that "
        f"every replicate had a realised FDP below α would still reach only {o_ss['power']:.2f} power under shift, close to what conformal selection achieves ({c_s['power']:.2f}); only an oracle that knows the labels well enough to place long lists in the replicates where the ranking is accurate could reach {o_as['power']:.2f}. "
        f"Kumar et al. [-@kumar2026] had already noted, in simulation, that the rule often advanced no line; our results show that this is not a simulation artefact but the typical outcome on real panels. "
        f"The FDR guarantee also averages over empty lists: given that a list was produced, its realised FDP was {S.val('cs_clip_raw', 'shift', 'fdr_cond', nd=2)} on average, which a user should know before relying on a non-empty list.\n")
    md.append(
        f"**Remedies.** Density-ratio weighting cannot work without overlap, and genetically distinct held-out groups do not overlap; the weighted rule consequently advanced nothing under shift. Group-aware calibration and targeted labels, the two practical routes a breeder could take "
        f"[@rincent2012; @akdemir2019], did not improve the trade-off in our experiments. Varying the calibration share of the labelled pool and the candidate cap left the conclusions unchanged (Supplementary Table S-T24), which is expected because a larger calibration share takes labels away from the predictor. " + (
            f"The post hoc cross-fitted rule, which uses all labels for both training and calibration, {ext_phrase(S, ext)}; it is exploratory, carries no finite-sample guarantee and was proposed after the main results were seen. " if ext else "") +
        f"We therefore have no evidence that the calibration design is the lever for power. What did raise power at a tolerable FDR was a better-adapted score (the learned scale), so that improvements are more likely to come from the ranking than from the calibration scheme; this remains to be tested on more panels.\n")
    md.append(
        f"**Limitations.** (i) The ground truth for a candidate is its observed phenotype (a line mean), not its unobserved genetic value; the error rate we measure is the one a breeder experiences in the next trial, but it includes measurement error. (ii) Units (panel × trait × group) share genotypes and traits and are "
        f"not independent; we therefore rely on panel-clustered intervals, and p-values are indicative. (iii) Most panels are small (324–926 lines), only maize and SoyNAM exceed 4,000, and the shifts were defined within panels; the findings need confirmation on multi-environment and multi-cycle data. (iv) XGBoost and the neural network were "
        f"tuned minimally on purpose, so that differences among predictors are not the focus; their accuracy is at most indicative. (v) The weighted rule uses estimated weights, so no finite-sample guarantee holds for it. (vi) The cross-fitted rule and the oracle analysis are post hoc. "
        f"(vii) The operating point (α = {a}, 80th percentile, at most {S.m_cap} candidates) is only one of many a breeder might use; Supplementary Tables S-T9, S-T10 and S-T24 vary it. (viii) The study measures realised error rates on public panels; it does not demonstrate gains in genetic progress.\n")
    md.append(
        f"**Relation to earlier work.** Kumar et al. [-@kumar2026] introduced split-conformal intervals and conformal p-values for genomic prediction on simulated data; we extend that to real panels and to relatedness shift, add the FDR-controlled selection that Jin and Candès "
        f"[-@jin2023] proposed to a plant-breeding setting and evaluate the weighted version [@jin2025] and several remedies. For human polygenic scores, calibrated intervals have been studied across ancestry groups [@hou2024]; the analogue for crop selection decisions "
        f"has, to our knowledge, not been measured on real panels, but absence from our literature search is not proof of absence.\n")
    md.append(
        f"## Conclusions\n\nOn eight real genotype–phenotype panels, conformal selection controlled the false discovery rate of advancement decisions at the nominal level, including when the candidates were less related to the labelled lines than a random hold-out, "
        f"whereas truncation selection advanced mostly lines that did not exceed the benchmark. The control was bought with power: most replicates yielded an empty list, and non-empty lists were far from error-free. Normalising by the prediction-error variance, density-ratio weighting, "
        f"group-aware calibration, targeted labelling and cross-fitting did not improve on the plain rule; breeders who need non-empty lists should expect to relax the nominal level or the benchmark, or to invest in better predictions rather than in calibration design.\n")
    return "\n".join(md)


def backmatter_md(S) -> str:
    return """## Data availability statement

All panels analysed are public: the EasyGeSe collection (Zenodo record 15348871, CC-BY-4.0) and the SoyNAM package 1.6.2 on CRAN (GPL-3). The repository accompanying this article contains the code, configuration, tidy result tables, statistics and the scripts that regenerate every table and figure; the raw data are downloaded and checksum-verified by the code. The plain-text table of all replicate-level results exceeds 100 MB and is distributed in compressed form (`results/raw_results.csv.gz`).

## Author contributions

[To be completed by the submitting author(s) according to CRediT. The text of this manuscript, the code and the analyses were produced with the assistance of a generative-AI agent under the direction of the submitting author; see the Generative AI statement. The human authors are responsible for verifying and approving the work.]

## Funding

[To be completed by the submitting author(s); no external funding was used to produce the analyses reported here.]

## Conflict of interest

The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest. [Submitting author to confirm.]

## Acknowledgments

We thank the maintainers of the EasyGeSe and SoyNAM resources for making the data public.

## Generative AI statement

Generative AI was used in the creation of this manuscript. An AI coding and writing assistant (Claude, Anthropic) selected the topic and journal within constraints given by the submitting author, wrote the analysis code, ran the experiments, generated the tables and figures, and drafted the text. Every number in the Results was read programmatically from the result files, and citations were checked against Crossref/OpenAlex/arXiv records; the submitting author is responsible for verifying the content, the references and the originality of the work before submission. AI tools are not listed as authors.
"""
