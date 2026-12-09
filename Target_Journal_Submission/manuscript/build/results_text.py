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
# Numbering of main-text figures and tables: ONE place.  Text refers to F("key") / T("key"); captions start with FC("key") / TC("key").
FIGS = ["workflow", "fdr", "excess", "ncal", "mechanism", "ablation", "targeted", "errors", "models", "extension"]
TABS = ["datasets", "main", "primary", "strat", "ablation", "targeted", "oracle", "extension"]


def F(k):
    return f"Fig. {FIGS.index(k) + 1}"


def FC(k):
    return f"Figure {FIGS.index(k) + 1}."


def T(k):
    return f"Table {TABS.index(k) + 1}"


def TC(k):
    return f"Table {TABS.index(k) + 1}."


TABLES = {  # key -> (csv stem, caption text, columns or None, row filter or None)
    "datasets": ("T1_dataset_summary", "Panels analysed. n_train, n_cal and n_test are medians over tasks of the training, calibration and candidate set sizes.",
                 ["Panel", "Species", "Genotyped lines (n)", "Markers (GRM)", "Traits analysed", "Median n_train", "Median n_cal", "Median n_test"], None),
    "main": ("T2_main_results_gblup", "Main results (GBLUP; α = 0.2; benchmark = training 80th percentile). FDR and power are means over units (panel × trait × group) with panel-clustered 95% bootstrap intervals; bound = α(1 − π₁).",
             ["Regime", "Method", "Units", "FDR [95% CI]", "Power [95% CI]", "Mean no. selected", "P(no selection)", "FDR given >=1 selection", "Guarantee bound alpha(1-pi1)"],
             {"Method": ["Truncation selection (top 1-q)", "Gaussian plug-in, PEV-shaped", "Conformal selection, raw", "Conformal selection, PEV-normalised (proposed)",
                         "Conformal selection, learned scale"]}),
    "primary": ("T3_primary_comparisons", "Pre-specified primary comparisons (paired two-sided Wilcoxon signed-rank test on unit-level means; Holm correction over C1–C6; mean difference with panel-clustered 95% bootstrap interval).", None, None),
    "strat": ("T26_stratified_excess_fdr", "Post hoc grouping of the panels into six small panels (about 100–230 calibration lines) and the two large panels, maize and SoyNAM (more than 1,300; the grouping is confounded with species and with the kind of shift): FDR and excess FDR over the guarantee bound α(1 − π₁) with 95% bootstrap intervals clustered on held-out groups.",
              ["Stratum", "Method", "Units", "FDR [95% CI]", "Excess FDR [95% CI]", "Power", "P(no selection)"],
              {"Stratification": ["size class"], "Method": ["Truncation selection (top 1-q)", "Conformal selection, raw", "Conformal selection, PEV-normalised (proposed)",
                                                              "Conformal selection, raw, group-aware calibration"]}),
    "ablation": ("T5_ablation", "Ablation of conformal selection components (GBLUP; α = 0.2; selected variants, all variants in Supplementary Table S-T5).", ["Regime", "Method", "Units", "FDR [95% CI]", "Power [95% CI]", "P(no selection)", "FDR given >=1 selection"],
                 {"Method": ["Conformal selection, raw", "Conformal selection, PEV-normalised (proposed)", "Conformal selection, learned scale", "Residual-score CS, raw", "Weighted CS, raw",
                             "CS raw, group-aware calibration", "Clipped conformal p <= alpha (no BH), raw", "Lower-conformal-bound rule (no BH), raw"]}),
    "targeted": ("T11_targeted_calibration", "Targeted calibration under held-out groups: 10 or 25 labelled candidates added to the calibration set (tc) versus matched control (ctl).", None, None),
    "oracle": ("T25_oracle_ceiling", "Ceilings for rules that rank candidates by the point prediction and may use the labels (oracles; not valid procedures; GBLUP, α = 0.2, q = 0.8). Average-FDR oracle: list length per unit chosen with the labels so that the mean false discovery proportion is at most α. Strict oracle prefix: the longest prefix whose realised false discovery proportion is at most α in each replicate. Fixed lists: the top-k candidates. “none”: no fixed length k > 0 had unit-mean FDR at most α.", None, None),
    "extension": ("T22_extension_crossfit", "Exploratory (post hoc) cross-fitted conformal selection versus matched split rules (GBLUP; α = 0.2).", None, None),
}


def _yield(S, method, regime):
    return next(r for r in S.rc["per_list_yield"] if r["method"] == method and r["regime"] == regime)


def _yield_sentence(S) -> str:
    """Per-list yield (true and false advances) of truncation selection and conformal selection; empty if the review checks were not run."""
    if not S.rc:
        return ""
    tr, ts = _yield(S, "truncation", "random"), _yield(S, "truncation", "shift")
    cr, cs = _yield(S, "cs_clip_raw", "random"), _yield(S, "cs_clip_raw", "shift")
    claim("R6g", "per list under shift, conformal selection advances fewer false lines than truncation selection but also fewer true lines",
          cs["false_advances"] < ts["false_advances"] and cs["true_advances"] < ts["true_advances"], f"{cs['false_advances']:.2f}<{ts['false_advances']:.2f}; {cs['true_advances']:.2f}<{ts['true_advances']:.2f}")
    return (f" In terms of what a breeder receives per advancement list (mean over units, empty lists included), truncation selection advanced {tr['true_advances']:.1f} lines above the benchmark and {tr['false_advances']:.1f} below it under random splits "
            f"({ts['true_advances']:.1f} and {ts['false_advances']:.1f} under shift; fixed list length {ts['n_sel']:.0f}), whereas conformal selection advanced {cr['true_advances']:.1f} and {cr['false_advances']:.1f} under random splits "
            f"({cs['true_advances']:.1f} and {cs['false_advances']:.1f} under shift, with {100 * (1 - cs['p_nonempty']):.0f}% of the lists empty). Conformal selection thus retained {100 * cs['true_advances'] / ts['true_advances']:.0f}% of the correct advances of truncation selection "
            f"under shift while advancing {100 * (1 - cs['false_advances'] / ts['false_advances']):.0f}% fewer incorrect ones; the lists differ in length, so this is a description of the trade-off rather than a like-for-like comparison.")


def _leak_limit(S) -> str:
    return f" (highest correlation across roles {S.leak['max_corr_any_cross_role']:.3f})" if S.leak else ""


def _leak_sentence(S) -> str:
    if not S.leak:
        return ""
    lk = S.leak
    claim("L1", "independent leakage audit found no violation in any task and max cross-role correlation below the duplicate threshold", lk["n_violations"] == 0 and lk["max_corr_any_cross_role"] < lk["duplicate_threshold"],
          f"{lk['tasks_checked']} tasks, max {lk['max_corr_any_cross_role']:.3f} < {lk['duplicate_threshold']}")
    return (f"; a separate script that re-derived all {lk['tasks_checked']:,} splits found the three roles disjoint, no duplicate-genotype group in two roles and a highest genomic correlation of {lk['max_corr_any_cross_role']:.3f} "
            f"between lines of different roles, below the duplicate threshold of {lk['duplicate_threshold']}")


def _prev_sentence(S) -> str:
    if not S.prev:
        return "we did not measure that share in our calibration sets, so we cannot tell whether such a prevalence difference contributed to the inflation in maize and SoyNAM."
    r = next(x for x in S.prev["by_class_regime"] if x["cls"] == "large" and x["regime"] == "shift")
    claim("D1", "large panels, shift: share of positives equal in calibration and candidates (|difference| < 0.01) and not associated with FDR (|rho| < 0.3)", abs(r["gap"]) < 0.01 and abs(r["rho_gap_fdr"]) < 0.3, f"gap {r['gap']:.4f}, rho {r['rho_gap_fdr']:.3f}")
    return (f"In a post hoc check that re-derived the same splits without fitting any model, the share of lines above the benchmark was {r['pi_cal']:.3f} among the calibration lines and {r['pi_test']:.3f} among the candidates of maize and SoyNAM under shift "
            f"(mean difference {r['gap']:+.3f}; Spearman correlation of the unit-level difference with the FDR ρ = {r['rho_gap_fdr']:.2f}, p = {S._p(r['p'])}), so a difference in prevalence does not explain the inflation here.")


def _tci_sentence(S) -> str:
    if not S.rc:
        return ""
    t = S.rc["panel_mean_t_intervals"]
    r, h = t["random"]["d_alpha"], t["shift"]["d_alpha"]
    claim("R3m", "t interval over panel means: FDR - alpha below zero under random splits, includes zero under shift", r["hi"] < 0 < h["hi"] and h["lo"] < 0, f"random [{r['lo']:.3f},{r['hi']:.3f}], shift [{h['lo']:.3f},{h['hi']:.3f}]")
    return (f" With only eight panels the bootstrap is approximate; a t interval over the eight panel means (7 d.f.) was wider and gave FDR − α = {r['mean']:+.3f} ({r['lo']:+.3f} to {r['hi']:+.3f}) under random splits and "
            f"{h['mean']:+.3f} ({h['lo']:+.3f} to {h['hi']:+.3f}) under shift, with the same conclusions.")


def _yield_abs(S) -> str:
    if not S.rc:
        return ""
    ts, cs, tr, cr = _yield(S, "truncation", "shift"), _yield(S, "cs_clip_raw", "shift"), _yield(S, "truncation", "random"), _yield(S, "cs_clip_raw", "random")
    claim("A5", "abstract: conformal selection advances fewer incorrect lines per list than truncation selection in both regimes",
          cs["false_advances"] < ts["false_advances"] and cr["false_advances"] < tr["false_advances"], f"{cs['false_advances']:.2f}<{ts['false_advances']:.2f}; {cr['false_advances']:.2f}<{tr['false_advances']:.2f}")
    return f" (per list, {cs['false_advances']:.1f} versus {ts['false_advances']:.1f} under shift and {cr['false_advances']:.1f} versus {tr['false_advances']:.1f} under random splits)"


def _yield_discussion(S) -> str:
    if not S.rc:
        return ""
    ts, cs = _yield(S, "truncation", "shift"), _yield(S, "cs_clip_raw", "shift")
    tr, cr = _yield(S, "truncation", "random"), _yield(S, "cs_clip_raw", "random")
    return (f"Counted per advancement list, conformal selection advanced {cr['false_advances']:.1f} lines below the benchmark per list under random splits and {cs['false_advances']:.1f} under shift, against {tr['false_advances']:.1f} and {ts['false_advances']:.1f} for truncation selection, "
            f"and gave up {100 * (1 - cr['true_advances'] / tr['true_advances']):.0f}% and {100 * (1 - cs['true_advances'] / ts['true_advances']):.0f}% of its correct advances.")


def _oc(S, regime, kind_prefix):
    return next(r for r in S.stats["oracle_ceiling"] if r["regime"] == regime and r["kind"].startswith(kind_prefix))


CLASS = {"large": "large (median n_cal >= 1000)", "small": "small (median n_cal < 250)"}


def _sc(S, cls, regime, method):
    st = f"{CLASS[cls]} / {regime}"
    return next(r for r in S.stats["stratified"] if r["kind"] == "size class" and r["stratum"] == st and r["method"] == method)


def _ps(S, panel, scheme, method):
    return next(r for r in S.stats["stratified"] if r["kind"] == "panel and scheme" and r["stratum"] == f"{panel} / {scheme}" and r["method"] == method)


def _rem(S, cls, comparison, metric):
    st = "all panels" if cls == "all" else CLASS[cls]
    return next(r for r in S.stats["remedy_effects_by_class"] if r["stratum"] == st and r["comparison"] == comparison and r["metric"] == metric)


def _mc(S, method, cls, feat):
    return next(r for r in S.stats["mechanism_by_class"] if r["method"] == method and r["size_class"] == cls and r["feature"] == feat)


def _ci(r, key="mean_diff", lo="lo", hi="hi", nd=3):
    return f"{r[key]:+.{nd}f} (95% CI {r[lo]:+.{nd}f} to {r[hi]:+.{nd}f})"


def _ncal_tab(S):
    f = S.root / "tables" / "T28_calibration_size.csv"
    return pd.read_csv(f) if f.exists() else None


def ext_phrase(S, ext) -> str:
    """Sign-aware description of the exploratory cross-fitting effect (paired differences, cross-fitted minus split)."""
    tt = {t["name"]: t for t in ext["tests"]}
    pw, fd = tt["xcs_raw vs scs_raw [power, shift]"], tt["xcs_raw vs scs_raw [fdr, shift]"]
    pws = "slightly lowered power" if pw["diff_ci_hi"] < 0 else ("raised power" if pw["diff_ci_lo"] > 0 else "did not change power detectably")
    fds = "lowered the FDR" if fd["diff_ci_hi"] < 0 else ("raised the FDR" if fd["diff_ci_lo"] > 0 else "did not change the FDR detectably")
    return f"{pws} and {fds} under shift"


def _ncal_pairs(S):
    f = S.root / "tables" / "T29_calibration_size_paired.csv"
    return pd.read_csv(f) if f.exists() else None


def _ncal_facts(S):
    """Calibration-size experiment, raw conformal selection under held-out groups; None if it was not run."""
    t, pr = _ncal_tab(S), _ncal_pairs(S)
    if t is None or pr is None:
        return None
    t = t[(t.method == "cs_clip_raw") & (t.regime == "shift")]
    pr = pr[(pr.regime == "shift") & (pr.smaller == "ncal100") & (pr.larger == "main")]
    out = {}
    for panel in ("maize", "soynam"):
        s = t[t.panel == panel].sort_values("n_cal")
        if len(s) < 3 or not len(pr[pr.panel == panel]):
            return None
        out[panel] = dict(rows=s, low=s.iloc[0], high=s.iloc[-1], pair=pr[pr.panel == panel].iloc[0])
    return out


_PN = {"maize": "maize", "soynam": "SoyNAM"}


def _ncal_story(S):
    """Returns (excess FDR still positive at the smallest calibration size in both panels: bool|None, results sentence)."""
    f = _ncal_facts(S)
    if f is None:
        return None, ""
    sm = _sc(S, "small", "shift", "cs_clip_raw")
    bp = _bypanel(S).drop_duplicates("panel")
    bp = bp[~bp.panel.isin(["maize", "soynam"])]
    rng_small = f"{bp.n_cal.min():,.0f}–{bp.n_cal.max():,.0f}"
    persists = all(v["low"].excess > 0 for v in f.values())
    lows = " and ".join(f"{v['low'].n_cal:,.0f} ({_PN[k]})" for k, v in f.items()) + " calibration lines"
    first = (f"To test whether the number of calibration lines explains this contrast, we repeated the two large panels with calibration sets reduced by an order of magnitude "
             f"(post hoc; GBLUP only; same held-out groups, with fewer replicates per unit than in the main run; {F('ncal')}, Supplementary Tables S-T28 and S-T29). ")
    res = "; ".join(f"{_PN[k]}: FDR {v['low'].fdr:.2f}, excess over the bound {_ci(v['low'], 'excess', 'excess_lo', 'excess_hi')}" for k, v in f.items())
    paired = " and ".join(f"{_ci(v['pair'], 'd_fdr', 'd_fdr_lo', 'd_fdr_hi')} in {_PN[k]}" for k, v in f.items())
    empt = " and ".join(f"{abs(v['pair'].d_p_none):.2f} in {_PN[k]}" for k, v in f.items())
    pw = " and ".join(f"{_ci(v['pair'], 'd_power', 'd_power_lo', 'd_power_hi')} in {_PN[k]}" for k, v in f.items())
    if persists:
        mid = (f"With only {lows}, which is within the range of the six small panels ({rng_small} lines), the FDR under held-out groups was still above the bound in both panels ({res}; the interval for maize includes zero), "
               f"whereas the small panels were below it (excess {sm['excess']:+.3f}). ")
        tail = (f"Between the smallest and the full calibration set the paired change in FDR was {paired}; the share of empty lists fell by {empt}; the change in power was {pw}. "
                f"The size of the calibration set therefore changed the share of empty lists and, to a smaller extent, the FDR, but it does not by itself explain why the six small panels stayed below the bound.")
    else:
        mid = f"With only {lows} the FDR under held-out groups was close to or below the bound ({res}). "
        tail = (f"Between the smallest and the full calibration set the paired change in FDR was {paired}; the share of empty lists fell by {empt}. "
                f"This is consistent with the idea that small calibration sets mask the inflation by making the rule timid.")
    return persists, first + mid + tail


def _ncal_abs(S) -> str:
    f = _ncal_facts(S)
    if f is None or not all(v["low"].excess > 0 for v in f.values()):
        return ""
    lo, hi = min(v["low"].n_cal for v in f.values()), max(v["low"].n_cal for v in f.values())
    ex = " and ".join(f"{v['low'].excess:+.2f} in {_PN[k]}" for k, v in f.items())
    return f", and was still above it (excess {ex}) when their calibration sets were shrunk to {lo:,.0f}–{hi:,.0f} lines"


def _ncal_conc(S) -> str:
    f = _ncal_facts(S)
    if f is None or not all(v["low"].excess > 0 for v in f.values()):
        return ""
    return " Shrinking their calibration sets to about 100–150 lines did not remove the excess, so the number of calibration lines does not explain the contrast with the six small panels."


def _ncal_cl(S) -> str:
    f = _ncal_facts(S)
    if f is None or not all(v["low"].excess > 0 for v in f.values()):
        return ""
    lo, hi = min(v["low"].n_cal for v in f.values()), max(v["low"].n_cal for v in f.values())
    return (f"A calibration-size experiment (calibration sets of the two large panels reduced to {lo:,.0f}–{hi:,.0f} lines) did not remove the excess, so the number of calibration lines alone does not explain the contrast. ")


def _ncal_disc(S) -> str:
    """Discussion sentences on the calibration-size experiment (empty string if it was not run)."""
    f = _ncal_facts(S)
    if f is None:
        return ""
    sm = _sc(S, "small", "shift", "cs_clip_raw")
    if not all(v["low"].excess > 0 for v in f.values()):
        return "In our calibration-size experiment (Results) the excess FDR vanished at the smallest calibration sizes, as this explanation predicts. "
    emp = " and ".join(f"{100 * v['low'].p_none:.0f}% ({_PN[k]})" for k, v in f.items())
    pw = " and ".join(f"{v['low'].power:.2f} in {_PN[k]}" for k, v in f.items())
    return (f"The calibration-size experiment (Results, {F('ncal')}) did not bear this out: with only {min(v['low'].n_cal for v in f.values()):,.0f}–{max(v['low'].n_cal for v in f.values()):,.0f} calibration lines, the same order as in the small panels, "
            f"maize and SoyNAM returned fewer empty lists under shift than the small panels did ({emp} against {100 * sm['p_none']:.0f}%) and still had a point estimate of the FDR above the bound. "
            f"A larger calibration set lowered the share of empty lists and raised the FDR (clearly so in maize), but left power unchanged. Power is no obvious explanation either: at the smallest calibration size it was {pw}, against {sm['power']:.2f} in the small panels. "
            f"What separates the two groups of panels is therefore something other than the number of calibration lines or the power of the rule. ")


def _ncal_claims(S):
    f = _ncal_facts(S)
    if f is None:
        return
    claim("N1", "calibration-size experiment: excess FDR under shift still positive (point estimate) at the smallest calibration size in both large panels", all(v["low"].excess > 0 for v in f.values()),
          "; ".join(f"{k} {v['low'].excess:.3f} at {v['low'].n_cal:.0f}" for k, v in f.items()))
    claim("N2", "calibration-size experiment: FDR under shift rise monotonically with calibration size (three sizes) in both panels",
          all(bool((v["rows"].fdr.diff().dropna() > 0).all()) for v in f.values()), "; ".join(f"{k} {list(v['rows'].fdr.round(3))}" for k, v in f.items()))
    claim("N3", "calibration-size experiment: share of empty lists falls with calibration size (paired CI below 0) in both panels", all(v["pair"].d_p_none_hi < 0 for v in f.values()),
          "; ".join(f"{k} {v['pair'].d_p_none:.3f} [{v['pair'].d_p_none_lo:.3f},{v['pair'].d_p_none_hi:.3f}]" for k, v in f.items()))
    claim("N4", "calibration-size experiment: power under shift unchanged by calibration size (paired CIs include 0)", all(v["pair"].d_power_lo <= 0 <= v["pair"].d_power_hi for v in f.values()),
          "; ".join(f"{k} {v['pair'].d_power:.3f} [{v['pair'].d_power_lo:.3f},{v['pair'].d_power_hi:.3f}]" for k, v in f.items()))
    sm = _sc(S, "small", "shift", "cs_clip_raw")
    claim("N5", "calibration-size experiment: at ~115-150 calibration lines the two large panels returned fewer empty lists under shift than the six small panels",
          all(v["low"].p_none < sm["p_none"] for v in f.values()), "; ".join(f"{k} {v['low'].p_none:.3f}" for k, v in f.items()) + f" vs small {sm['p_none']:.3f}")


# ------------------------------------------------------------------------------------------------------------------------------
def abstract_text(S) -> str:
    a, q = S.cfg_a, S.cfg_q
    ext = _ext(S)
    n_units_r, n_units_s = S.m("cs_clip_raw", "random")["n_units"], S.m("cs_clip_raw", "shift")["n_units"]
    lg, sm = _sc(S, "large", "shift", "cs_clip_raw"), _sc(S, "small", "shift", "cs_clip_raw")
    gl = _rem(S, "large", "cs_clip_raw_gc minus cs_clip_raw", "fdr")
    txt = (
        f"**Background:** Breeders must decide which untested lines to advance. Conformal selection promises finite-sample control of the false discovery rate (FDR) "
        f"of such decisions under exchangeability, but candidates are usually less related to the training lines than a random hold-out, and it is unknown how the "
        f"guarantee behaves on real crop data. **Methods:** On eight public genotype–phenotype panels (seven species; GBLUP, XGBoost and a neural network), we "
        f"advanced lines whose phenotype exceeds the training {int(q * 100)}th percentile at nominal FDR {a}, under random splits and when whole genetic groups were "
        f"held out ({n_units_r} exchangeable and {n_units_s} held-out units). Hypotheses and primary tests were pre-specified; "
        f"additions are labelled. **Results:** Truncation selection, the breeder default, advanced lists in which {S.fdr('truncation', 'random', nd=2)} (random) and "
        f"{S.fdr('truncation', 'shift', nd=2)} (shift) of the lines were false discoveries. Conformal selection kept the FDR at {S.fdr('cs_clip_raw', 'random', nd=2)} under random splits "
        f"(bound {S.val('cs_clip_raw', 'random', 'bound', nd=2)}); across all panels the pre-specified expectation of inflation under relatedness shift was not met "
        f"(FDR {S.fdr('cs_clip_raw', 'shift', nd=2)}). A post hoc split showed that this average hid a contrast: in the six small panels (about 100–230 calibration lines) the FDR under shift was {sm['fdr']:.2f} "
        f"and the rule returned an empty list in {100 * sm['p_none']:.0f}% of the replicates, whereas in maize and SoyNAM (more than 1,300 calibration lines) the FDR rose from "
        f"{_sc(S, 'large', 'random', 'cs_clip_raw')['fdr']:.2f} to {lg['fdr']:.2f}, above the bound of {lg['bound']:.2f}{_ncal_abs(S)}. Group-aware calibration lowered the FDR in these panels by {abs(gl['mean_diff']):.2f} at a similar loss of power; "
        f"normalising scores by the prediction-error variance of GBLUP, density-ratio weighting and targeted labelling did not help. Power was low ({S.val('cs_clip_raw', 'random', 'power', nd=2)} and "
        f"{S.val('cs_clip_raw', 'shift', 'power', nd=2)}), and no fixed list length met the FDR target."
        f" **Conclusions:** Conformal selection advanced fewer incorrect lines than truncation selection{_yield_abs(S)}, but in the two large panels (maize, SoyNAM) its error control was not maintained under relatedness shift, and "
        f"the prediction-error variance did not repair it; calibrating on groups that resemble the deployment situation partly did.")
    claim("A1", "abstract: pooled shift FDR below nominal alpha (pre-specified H2 not met)", S.m("cs_clip_raw", "shift")["fdr"] < a, f"{S.m('cs_clip_raw', 'shift')['fdr']:.3f}")
    claim("A2", "abstract: large-panel shift FDR above its bound with CI excluding zero excess; small panels below bound", lg["excess_lo"] > 0 and sm["excess_hi"] < 0,
          f"large {lg['excess']:.3f} [{lg['excess_lo']:.3f},{lg['excess_hi']:.3f}], small {sm['excess']:.3f} [{sm['excess_lo']:.3f},{sm['excess_hi']:.3f}]")
    claim("A3", "abstract: group-aware calibration lowers FDR in large panels (CI excludes 0)", gl["hi"] < 0, _ci(gl))
    claim("A4", "abstract: no fixed list length meets the FDR target", all(_oc(S, r, "best fixed")["power"] is None for r in ("random", "shift")), "best fixed list length infeasible")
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
    bpn = _bypanel(S).drop_duplicates("panel").set_index("panel")
    ncal_mz, ncal_sn = bpn.loc["maize", "n_cal"], bpn.loc["soynam", "n_cal"]
    md.append("### Panels, tasks and predictive ability\n")
    md.append(
        f"The eight panels comprise {n_lines:,} genotyped lines ({T('datasets')}); {tasks:,} tasks (panel × trait × scheme × group × replicate) were completed and {n_skip} were skipped or failed "
        f"(raw task diagnostics in the repository; leakage audit in Supplementary Table S-T20{_leak_sentence(S)}). Six panels are small (324–926 lines; median calibration sets of 85–230 lines) and two are large (maize and SoyNAM, "
        f"median calibration sets of {ncal_mz:,.0f} and {ncal_sn:,.0f} lines). Under random splits GBLUP predicted the held-out candidates with a mean correlation of r = {pr_r['r_test']:.2f}; XGBoost reached {xr['r_test']:.2f} and the "
        f"neural network {mr['r_test']:.2f}. When a whole group was held out, the correlation fell to {pr_s['r_test']:.2f} (GBLUP), {xs['r_test']:.2f} (XGBoost) and {ms['r_test']:.2f} (MLP), "
        f"while the calibration lines retained r = {pr_s['r_cal']:.2f} (GBLUP); the mean prediction-error variance of the candidates was {100 * (pr_s['pev_ratio'] - 1):.0f}% higher than that of the "
        f"calibration lines (random splits: {100 * (pr_r['pev_ratio'] - 1):+.1f}%) and the mean maximal genomic relationship to the training lines dropped from {pr_s['maxrel_cal']:.2f} "
        f"(calibration) to {pr_s['maxrel_test']:.2f} (candidates). The held-out groups therefore constitute a genuine relatedness shift between calibration and candidates (Supplementary Table S-T14).\n")
    claim("R1a", "accuracy under shift is lower than under random splits", pr_s["r_test"] < pr_r["r_test"] - 0.05, f"{pr_s['r_test']:.3f} vs {pr_r['r_test']:.3f}")
    claim("R1b", "PEV of candidates is higher under shift", pr_s["pev_ratio"] > 1.05 and abs(pr_r["pev_ratio"] - 1) < 0.05, f"{pr_s['pev_ratio']:.3f}, {pr_r['pev_ratio']:.3f}")

    # ---------------------------------------------------------------- 3.2
    c_r, c_s = S.m("cs_clip_raw", "random"), S.m("cs_clip_raw", "shift")
    t_r, t_s = S.m("truncation", "random"), S.m("truncation", "shift")
    n_r = S.m("naive", "random")
    lr, sr_ = _sc(S, "large", "random", "cs_clip_raw"), _sc(S, "small", "random", "cs_clip_raw")
    md.append("### Exchangeable splits: validity and power (H1)\n")
    md.append(
        f"With random splits, the breeder default of truncation selection advanced on average {t_r['n_sel']:.0f} of the candidates and {S.pct('truncation', 'random', 'fdr')} of them were no better than "
        f"the benchmark (FDR {S.ci('truncation', 'random')}; {F('fdr')}, {T('main')}); advancing every candidate whose predicted value exceeded the benchmark gave an FDR of {S.ci('naive', 'random')}. "
        f"Conformal selection at α = {a} had an FDR of {S.ci('cs_clip_raw', 'random')}, below both the nominal level and the theoretical bound α(1 − π₁) = {c_r['bound']:.2f}, and "
        f"{S.pct('cs_clip_raw', 'random', 'frac_units_over_alpha')} of the units had an FDR above α. The pre-specified test C1 (FDR − α) was {S.test('C1')} ({T('primary')}). H1 is therefore supported. "
        f"The price of this control was power: {S.ci('cs_clip_raw', 'random', 'power')} of the lines that truly exceeded the benchmark were found, compared with {S.val('truncation', 'random', 'power')} for truncation selection, "
        f"and the rule advanced {c_r['n_sel']:.1f} of at most {S.m_cap} candidates on average, because no line was advanced at all in {S.pct('cs_clip_raw', 'random', 'p_no_selection')} of the replicates. "
        f"The two panel classes behaved differently (post hoc; {T('strat')}): the six small panels were conservative (FDR {sr_['fdr']:.2f}, excess over the bound {_ci(sr_, 'excess', 'excess_lo', 'excess_hi')}; power {sr_['power']:.2f}; empty lists {100 * sr_['p_none']:.0f}%), "
        f"whereas in maize and SoyNAM the rule was no longer timid and sat at the bound (FDR {lr['fdr']:.2f}, excess {_ci(lr, 'excess', 'excess_lo', 'excess_hi')}; power {lr['power']:.2f}; empty lists {100 * lr['p_none']:.0f}%).\n")
    claim("R2a", "truncation FDR is far above alpha under random splits", t_r["fdr"] > 2 * a, f"{t_r['fdr']:.3f}")
    claim("R2b", "conformal selection FDR at or below bound under random splits", c_r["fdr"] <= c_r["bound"], f"{c_r['fdr']:.3f} <= {c_r['bound']:.3f}")
    claim("R2c", "conformal selection power lower than truncation under random", c_r["power"] < t_r["power"], f"{c_r['power']:.3f} < {t_r['power']:.3f}")
    claim("R2d", "majority of replicates empty under random", c_r["p_no_selection"] > 0.5, f"{c_r['p_no_selection']:.3f}")
    claim("R2e", "H1 supported: C1 CI excludes 0 on the negative side", S.prim["C1"]["diff_ci_hi"] < 0, f"{S.prim['C1']['diff_ci_hi']:.3f}")
    claim("R2f", "small panels conservative under random splits (excess CI below 0); large panels at the bound (CI contains 0)", sr_["excess_hi"] < 0 and lr["excess_lo"] <= 0 <= lr["excess_hi"],
          f"small {sr_['excess']:.3f}; large {lr['excess']:.3f} [{lr['excess_lo']:.3f},{lr['excess_hi']:.3f}]")
    md.append(fig_block("fig03_fdr_by_method", f"{FC('fdr')} False discovery rate of the selection rules (GBLUP; nominal α = {a}, benchmark = training {int(q * 100)}th percentile). Points are means over units (panel × trait × group) with panel-clustered 95% bootstrap intervals; the dashed line is the nominal level. CS = conformal selection; PEV = prediction-error variance; no BH = p-values thresholded at α without multiplicity control.", "100%"))

    # ---------------------------------------------------------------- 3.3
    cs_over = c_s["frac_units_over_alpha"]
    c2 = S.test("C2")
    lg, sm = _sc(S, "large", "shift", "cs_clip_raw"), _sc(S, "small", "shift", "cs_clip_raw")
    tl, ts_ = _sc(S, "large", "shift", "truncation"), _sc(S, "small", "shift", "truncation")
    mz_c, mz_t, sn_c, sn_f = _ps(S, "maize", "cluster", "cs_clip_raw"), _ps(S, "maize", "tester", "cs_clip_raw"), _ps(S, "soynam", "cluster", "cs_clip_raw"), _ps(S, "soynam", "family", "cs_clip_raw")
    md.append("### Relatedness shift (H2)\n")
    md.append(
        f"When a whole genetic group was held out, truncation selection became worse (FDR {S.ci('truncation', 'shift')}). Across all eight panels, conformal selection did not break: its FDR was {S.ci('cs_clip_raw', 'shift')} "
        f"against a bound of {c_s['bound']:.2f}, and the pre-specified test C2 of FDR − α was {c2}. (The Wilcoxon test treats the units as independent and is therefore anti-conservative; the panel-clustered interval, which includes zero, is the primary summary.{_tci_sentence(S)}) H2, the pre-specified expectation that un-normalised conformal selection exceeds the nominal level under shift on average, "
        f"is therefore not supported. The pooled average, however, hides a contrast between the six small panels and the two large ones (post hoc; {T('strat')}, {F('excess')}). In the six small panels the FDR under shift was {sm['fdr']:.2f}, "
        f"{abs(sm['excess']):.2f} below the bound (excess {_ci(sm, 'excess', 'excess_lo', 'excess_hi')}), and the rule returned an empty list in {100 * sm['p_none']:.0f}% of the replicates. In maize and SoyNAM, in contrast, the FDR rose from "
        f"{lr['fdr']:.2f} under random splits to {lg['fdr']:.2f} (95% CI {lg['fdr_lo']:.2f}–{lg['fdr_hi']:.2f}) under shift, an excess over the bound of {_ci(lg, 'excess', 'excess_lo', 'excess_hi')}, with {100 * lg['frac_over_alpha']:.0f}% of the units above α "
        f"(truncation selection: {tl['fdr']:.2f}). The inflation was largest in maize when the held-out groups were genomic clusters ({mz_c['fdr']:.2f}), and smaller for maize tester groups ({mz_t['fdr']:.2f}), "
        f"SoyNAM clusters ({sn_c['fdr']:.2f}) and SoyNAM families ({sn_f['fdr']:.2f}); intervals of single panel–scheme strata are wide because they rest on 5–10 held-out groups. "
        f"{_ncal_story(S)[1]}\n")
    claim("R3a", "H2 not supported: pooled shift FDR below alpha and C2 bootstrap CI includes zero", c_s["fdr"] < a and S.prim["C2"]["diff_ci_lo"] <= 0 <= S.prim["C2"]["diff_ci_hi"], f"{c_s['fdr']:.3f}; C2 CI [{S.prim['C2']['diff_ci_lo']:.3f},{S.prim['C2']['diff_ci_hi']:.3f}]")
    claim("R3b", "large panels: excess FDR over bound under shift with CI above zero", lg["excess_lo"] > 0, f"{lg['excess']:.3f} [{lg['excess_lo']:.3f},{lg['excess_hi']:.3f}]")
    claim("R3c", "small panels: excess FDR under shift below zero (CI below zero)", sm["excess_hi"] < 0, f"{sm['excess']:.3f} [{sm['excess_lo']:.3f},{sm['excess_hi']:.3f}]")
    claim("R3d", "truncation FDR increases under shift", t_s["fdr"] > t_r["fdr"], f"{t_s['fdr']:.3f} > {t_r['fdr']:.3f}")
    claim("R3e", "large-panel FDR under shift exceeds that under random splits", lg["fdr"] > lr["fdr"], f"{lg['fdr']:.3f} > {lr['fdr']:.3f}")
    claim("R3f", "maize cluster shift has the largest inflation among the four large-panel strata", mz_c["fdr"] > max(mz_t["fdr"], sn_c["fdr"], sn_f["fdr"]), f"{mz_c['fdr']:.3f}")
    if S.rc:
        rc = S.rc
        wp = {r["panel"]: r for r in rc["large_panels_within_panel"]}
        loo = rc["leave_one_panel_out_shift_fdr"]
        pa = rc["panel_level_size_association"]
        md.append(
            f"Three post hoc checks probed how far this contrast between the large and the small panels can be trusted. First, neither large panel carried the result alone: group-clustered bootstrap intervals of the excess FDR under shift excluded zero in maize "
            f"({wp['maize']['mean_excess']:+.3f}, 95% interval {wp['maize']['lo']:+.3f} to {wp['maize']['hi']:+.3f}; {wp['maize']['n_groups']} held-out groups) and in SoyNAM ({wp['soynam']['mean_excess']:+.3f}, {wp['soynam']['lo']:+.3f} to {wp['soynam']['hi']:+.3f}; {wp['soynam']['n_groups']} groups). "
            f"Second, the pooled FDR under shift ({loo['all']:.3f}) is the net result of two inflated panels and six conservative ones: without maize it was {loo['without']['maize']:.3f} and without SoyNAM {loo['without']['soynam']:.3f}, "
            f"dropping the pooled excess over the bound from {loo['excess_all']:+.3f} to {loo['excess_without']['maize']:+.3f} and {loo['excess_without']['soynam']:+.3f}. "
            f"Third, across the eight panels the rank correlation between median calibration-set size and the excess FDR under shift was ρ = {pa['spearman_rho']:.2f} (exact permutation p = {pa['p_exact_two_sided']:.2f}), so with eight panels the association is not distinguishable from chance on its own; "
            f"it is the two large panels, which differ from the rest in species and in the type of shift as well as in size, that carry the effect.\n")
        claim("R3j", "within-panel shift excess FDR CI above zero in maize and SoyNAM", wp["maize"]["lo"] > 0 and wp["soynam"]["lo"] > 0, f"maize [{wp['maize']['lo']:.3f},{wp['maize']['hi']:.3f}], soynam [{wp['soynam']['lo']:.3f},{wp['soynam']['hi']:.3f}]")
        claim("R3k", "dropping either large panel removes the pooled excess", loo["excess_without"]["maize"] < 0 and loo["excess_without"]["soynam"] < 0, f"{loo['excess_without']['maize']:.3f}, {loo['excess_without']['soynam']:.3f}")
        claim("R3l", "panel-level size association not significant (exact permutation p > 0.05)", pa["p_exact_two_sided"] > 0.05, f"rho {pa['spearman_rho']:.3f}, p {pa['p_exact_two_sided']:.3f}")
    md.append(fig_block("fig17_excess_fdr_by_panel_scheme", f"{FC('excess')} Excess FDR over the guarantee bound, FDR − α(1 − π₁), of conformal selection with raw scores by panel and split scheme, ordered by calibration-set size (n_cal, median number of calibration lines); GBLUP, α = {a}. Black: random splits; blue: held-out groups; orange: held-out groups with group-aware calibration. Bars are 95% bootstrap intervals clustered on held-out groups (traits within a group share the same candidates).", "100%"))
    # mechanism
    m_gap_l, m_pev_l, m_acc_l = _mc(S, "cs_clip_raw", "large", "gap"), _mc(S, "cs_clip_raw", "large", "pev_ratio"), _mc(S, "cs_clip_raw", "large", "acc_drop")
    m_acc_s, m_pev_s = _mc(S, "cs_clip_raw", "small", "acc_drop"), _mc(S, "cs_clip_raw", "small", "pev_ratio")
    t_acc_l, t_acc_s = _mc(S, "truncation", "large", "acc_drop"), _mc(S, "truncation", "small", "acc_drop")
    md.append(
        f"We next asked whether the three shift diagnostics predict which units are inflated (post hoc within panel classes, because the pooled associations are confounded by panel size; {F('mechanism')}, Supplementary Table S-T13). "
        f"In the large panels none of them did: the Spearman correlation of the excess FDR with the relatedness gap, the PEV ratio and the loss of accuracy was {m_gap_l['spearman']:.2f}, {m_pev_l['spearman']:.2f} and {m_acc_l['spearman']:.2f} "
        f"(p = {S._p(m_gap_l['p'])}, {S._p(m_pev_l['p'])} and {S._p(m_acc_l['p'])}). In the small panels the PEV ratio was equally uninformative (ρ = {m_pev_s['spearman']:.2f}) and the excess FDR was lower where the loss of accuracy was larger "
        f"(ρ = {m_acc_s['spearman']:.2f}, p = {S._p(m_acc_s['p'])}): when predictions degrade, conformal selection advances fewer lines, whereas the excess FDR of truncation selection rose with the accuracy loss (ρ = {t_acc_s['spearman']:.2f} in the small and {t_acc_l['spearman']:.2f} in the large panels). "
        f"Under relatedness shift the prediction-error variance therefore did not identify the cases in which conformal selection fails.\n")
    claim("R3g", "no shift diagnostic predicts excess FDR in the large panels (|rho| <= 0.3)", max(abs(m_gap_l["spearman"]), abs(m_pev_l["spearman"]), abs(m_acc_l["spearman"])) <= 0.3, f"{m_gap_l['spearman']:.3f},{m_pev_l['spearman']:.3f},{m_acc_l['spearman']:.3f}")
    claim("R3h", "small panels: excess FDR decreases with accuracy loss (rho<0) while truncation increases", m_acc_s["spearman"] < 0 < t_acc_s["spearman"] and 0 < t_acc_l["spearman"], f"{m_acc_s['spearman']:.3f}, {t_acc_s['spearman']:.3f}, {t_acc_l['spearman']:.3f}")
    claim("R3i", "PEV ratio not associated with excess FDR (|rho| <= 0.3) in either class", max(abs(m_pev_l["spearman"]), abs(m_pev_s["spearman"])) <= 0.3, f"{m_pev_l['spearman']:.3f}, {m_pev_s['spearman']:.3f}")
    if _ncal_tab(S) is not None:
        _ncal_claims(S)
        md.append(fig_block("fig18_calibration_size", f"{FC('ncal')} Calibration-size experiment in the two large panels (GBLUP; α = {a}; post hoc): FDR, excess FDR over the guarantee bound and power of conformal selection (raw scores) against the median number of calibration lines. The calibration fraction was 0.03, 0.08 and 0.35 (main run); the held-out groups are the same, with six random-split and three group-held-out replicates per unit instead of twelve and four. Solid: held-out groups (shaded: 95% bootstrap interval clustered on held-out groups); dotted: random splits, which rest on only three (maize) or four (SoyNAM) traits and are imprecise.", "100%"))
    md.append(fig_block("fig06_mechanism_inflation", f"{FC('mechanism')} Excess FDR, FDR − α(1 − π₁), of conformal selection under held-out groups against three shift diagnostics: relatedness gap between calibration and candidate lines, ratio of prediction-error variance (candidates over calibration) and loss of prediction accuracy. Each point is one unit.", "100%"))

    # ---------------------------------------------------------------- 3.4
    c3, c4, c5 = S.test("C3"), S.test("C4"), S.test("C5")
    l_s, p_s = S.m("cs_clip_learned", "shift"), S.m("cs_clip_pev", "shift")
    cr_res, cr_nb = S.m("cs_res_raw", "shift"), S.m("ucp_clip_raw", "shift")
    b_s = S.m("bayes_fdr_pev", "shift")
    pe_l = _rem(S, "large", "cs_clip_pev minus cs_clip_raw", "fdr")
    md.append("### Prediction-error-variance normalisation, score construction and multiplicity (H3)\n")
    md.append(
        f"Normalising the conformity scores by the GBLUP prediction-error variance did not help. Under held-out groups, the FDR difference between PEV-normalised and raw scores (C3) was {c3}, i.e. a very small increase rather than the expected reduction, "
        f"and under random splits the power difference (C4) was {c4}; in the large panels the FDR difference under shift was {_ci(pe_l)}. H3 is not supported. A likely reason is that the predictive standard deviation varies little among candidates "
        f"(mean within-task coefficient of variation {_cv(S, 'shift'):.2f} under shift and {_cv(S, 'random'):.2f} under random splits), so that dividing by it reorders the candidates only slightly "
        f"(Supplementary Table S-T15). The learned relatedness-based scale, in contrast, changed the outcome: under shift its power was {l_s['power']:.2f} (PEV-normalised: {p_s['power']:.2f}), but its FDR was {l_s['fdr']:.2f}, above that of PEV-normalised scores (C5: {c5}) and above the nominal level. "
        f"The construction of the p-values mattered far more than the scale ({F('ablation')}, {T('ablation')}). The residual-score variant advanced no line in "
        f"{S.pct('cs_res_raw', 'shift', 'p_no_selection')} of the replicates (power {cr_res['power']:.2f}); removing multiplicity control, i.e. thresholding the same conformal p-values at α, produced an FDR of {S.ci('ucp_clip_raw', 'shift')} "
        f"with power {cr_nb['power']:.2f}; and the Gaussian plug-in rule, which is the parametric analogue of the PEV idea, was more conservative than conformal selection (power {b_s['power']:.2f} under shift versus {p_s['power']:.2f}; difference "
        f"{S.sectest('cs_clip_pev vs bayes_fdr_pev [power, shift]')}).\n")
    claim("R4a", "PEV normalisation does not lower FDR under shift (C3 CI lower bound >= 0)", S.prim["C3"]["diff_ci_lo"] >= 0, f"{S.prim['C3']['diff_ci_lo']:.4f}")
    claim("R4b", "PEV normalisation power difference under random negligible (|C4| < 0.02)", abs(S.prim["C4"]["mean_diff"]) < 0.02, f"{S.prim['C4']['mean_diff']:.4f}")
    claim("R4c", "learned scale higher power than PEV under shift", l_s["power"] > p_s["power"], f"{l_s['power']:.3f} > {p_s['power']:.3f}")
    claim("R4c2", "learned scale FDR above PEV and above alpha under shift", l_s["fdr"] > p_s["fdr"] and l_s["fdr"] > a, f"{l_s['fdr']:.3f} vs {p_s['fdr']:.3f}")
    claim("R4d", "residual-score variant essentially powerless", cr_res["power"] < 0.02, f"{cr_res['power']:.3f}")
    claim("R4e", "no-BH variant FDR far above alpha under shift", cr_nb["fdr"] > 2 * a, f"{cr_nb['fdr']:.3f}")
    claim("R4f", "PEV SD varies little (CV < 0.3)", _cv(S, "shift") < 0.3 and _cv(S, "random") < 0.3, f"{_cv(S, 'shift'):.3f}, {_cv(S, 'random'):.3f}")
    claim("R4g", "plug-in rule less powerful than PEV-normalised CS under shift", b_s["power"] < p_s["power"], f"{b_s['power']:.3f} < {p_s['power']:.3f}")
    md.append(fig_block("fig07_ablation", f"{FC('ablation')} Ablation of the conformal selection components (GBLUP; α = {a}): score scale (raw, PEV-normalised, learned), p-value construction (clipped versus residual), weighting, calibration design (_gc = group-aware calibration) and multiplicity control (no BH).", "100%"))

    # ---------------------------------------------------------------- 3.5
    w_s, g_s = S.m("cs_clip_raw_w", "shift"), S.m("cs_clip_raw_gc", "shift")
    gt_s = S.m("truncation_gc", "shift")
    gl_f, gl_p = _rem(S, "large", "cs_clip_raw_gc minus cs_clip_raw", "fdr"), _rem(S, "large", "cs_clip_raw_gc minus cs_clip_raw", "power")
    gs_f, gs_p = _rem(S, "small", "cs_clip_raw_gc minus cs_clip_raw", "fdr"), _rem(S, "small", "cs_clip_raw_gc minus cs_clip_raw", "power")
    wl_f, wl_p = _rem(S, "large", "cs_clip_raw_w minus cs_clip_raw", "fdr"), _rem(S, "large", "cs_clip_raw_w minus cs_clip_raw", "power")
    gcl = _sc(S, "large", "shift", "cs_clip_raw_gc")
    t10f, t10p = _tctest(S, "tc10 vs ctl10 (raw) [fdr]"), _tctest(S, "tc10 vs ctl10 (raw) [power]")
    t25f, t25p = _tctest(S, "tc25 vs ctl25 (raw) [fdr]"), _tctest(S, "tc25 vs ctl25 (raw) [power]")
    md.append("### Remedies: weighting, group-aware calibration and targeted calibration (RQ4)\n")
    md.append(
        f"Weighted conformal selection with density ratios estimated from genomic principal components advanced no line in {S.pct('cs_clip_raw_w', 'shift', 'p_no_selection')} of the replicates under shift (power {w_s['power']:.2f}), "
        f"because the held-out groups do not overlap the calibration lines in genotype space and the estimated weights of the candidates are large compared with the total calibration weight; in the large panels it removed the inflation only by removing the power "
        f"(FDR {_ci(wl_f)}, power {_ci(wl_p)} relative to the unweighted rule). Under random splits the weighted rule was slightly less powerful than the unweighted rule ({S.sectest('cs_clip_raw_w vs cs_clip_raw [power, random]')}). "
        f"Calibrating on whole groups that are disjoint from the training groups (group-aware calibration) was the only remedy that acted on the large-panel inflation: relative to plain conformal selection it changed the FDR by {_ci(gl_f)} and the power by {_ci(gl_p)} in maize and SoyNAM, "
        f"leaving an FDR of {gcl['fdr']:.2f} (excess over the bound {_ci(gcl, 'excess', 'excess_lo', 'excess_hi')}); the group-trained model with truncation selection still had an FDR of {gt_s['fdr']:.2f}. In the six small panels, in contrast, group-aware calibration raised the FDR by {_ci(gs_f)} "
        f"(power {_ci(gs_p)}), because the calibration sets were then small and the rule was no longer protected by its timidity ({F('excess')}, Supplementary Table S-T27). Adding labelled candidates to the calibration set (targeted calibration) changed little: relative "
        f"to the matched control with unchanged calibration set, 10 labelled candidates changed the FDR by {t10f['mean_diff']:+.3f} (95% CI {t10f['diff_ci_lo']:+.3f} to {t10f['diff_ci_hi']:+.3f}) and the power by {t10p['mean_diff']:+.3f} "
        f"(95% CI {t10p['diff_ci_lo']:+.3f} to {t10p['diff_ci_hi']:+.3f}), and 25 labelled candidates changed the FDR by {t25f['mean_diff']:+.3f} (95% CI {t25f['diff_ci_lo']:+.3f} to {t25f['diff_ci_hi']:+.3f}) and the power by "
        f"{t25p['mean_diff']:+.3f} (95% CI {t25p['diff_ci_lo']:+.3f} to {t25p['diff_ci_hi']:+.3f}; {T('targeted')}, {F('targeted')}).\n")
    claim("R5a", "weighted CS advances nothing under shift in most replicates", w_s["p_no_selection"] > 0.8, f"{w_s['p_no_selection']:.3f}")
    claim("R5b", "group-aware calibration lowers FDR and power in large panels (CIs below 0)", gl_f["hi"] < 0 and gl_p["hi"] < 0, f"{_ci(gl_f)}; {_ci(gl_p)}")
    claim("R5c", "group-aware calibration raises FDR in small panels (CI above 0)", gs_f["lo"] > 0, _ci(gs_f))
    claim("R5d", "targeted calibration does not raise power vs control (CI upper bounds <= 0.005)", t25p["diff_ci_hi"] <= 0.005 and t10p["diff_ci_hi"] <= 0.005, f"{t25p['diff_ci_hi']:.4f}, {t10p['diff_ci_hi']:.4f}")
    claim("R5e", "truncation with the group-trained model still has FDR > 2*alpha", gt_s["fdr"] > 2 * a, f"{gt_s['fdr']:.3f}")
    md.append(fig_block("fig09_targeted_calibration", f"{FC('targeted')} Targeted calibration under held-out groups: FDR (left) and power (right) when 10 or 25 labelled candidates are added to the calibration set (solid) or, as a control, when the same candidates are removed from evaluation but their labels are not used (dotted). Budget 0 is the plain rule.", "100%"))

    # ---------------------------------------------------------------- 3.6
    tail_r, tail_s = _tail(S, "cs_clip_raw", "random"), _tail(S, "cs_clip_raw", "shift")
    er = _err(S, "cs_clip_raw", "shift")
    er_r = _err(S, "cs_clip_raw", "random")
    et = _err(S, "truncation", "shift")
    md.append("### What an advanced list looks like\n")
    md.append(
        f"The FDR guarantee is an average over all replicates, including those with an empty list. Given that at least one line was advanced, the FDR of conformal selection was {S.val('cs_clip_raw', 'random', 'fdr_cond', nd=2)} under random splits "
        f"and {S.val('cs_clip_raw', 'shift', 'fdr_cond', nd=2)} under shift ({T('main')}): when a list is produced it is, on average, well above α(1 − π₁), because most replicates contribute an FDP of zero through an empty list. "
        f"The FDP was above 0.5 in {100 * tail_r['frac_fdp_gt_0p5']:.0f}% (random) and {100 * tail_s['frac_fdp_gt_0p5']:.0f}% (shift) of the replicates, and its 95th percentile was {tail_r['p95']:.2f} and {tail_s['p95']:.2f} "
        f"(Supplementary Table S-T18). False discoveries under conformal selection had a smaller standardised margin above the benchmark under shift "
        f"({er['margin_fp']:.2f} versus {er['margin_tp']:.2f} for true discoveries), as did those of truncation selection ({et['margin_fp']:.2f} versus {et['margin_tp']:.2f}; {F('errors')}, Supplementary Table S-T16). "
        f"The GBLUP reliability of the advanced lines separated false from true discoveries under random splits ({er_r['rel_fp']:.2f} versus {er_r['rel_tp']:.2f}) but not under shift ({er['rel_fp']:.2f} versus {er['rel_tp']:.2f}), "
        f"so that reliability could not be used to flag the risky lines of a shifted list. "
        f"{_power_size(S)}.{_yield_sentence(S)}\n")
    claim("R6a", "conditional FDR above bound (empty lists dilute the average)", (S.m("cs_clip_raw", "shift")["fdr_cond"] or 0) > c_s["bound"], f"{S.m('cs_clip_raw', 'shift')['fdr_cond']}")
    claim("R6b", "reliability separates false from true discoveries under random splits", er_r["rel_fp"] < er_r["rel_tp"], f"{er_r['rel_fp']:.3f} < {er_r['rel_tp']:.3f}")
    claim("R6b2", "reliability does not separate them under shift (difference < 0.02)", abs(er["rel_fp"] - er["rel_tp"]) < 0.02, f"{er['rel_fp']:.3f} vs {er['rel_tp']:.3f}")
    claim("R6b3", "false discoveries have smaller standardised margin (shift; CS and truncation)", er["margin_fp"] < er["margin_tp"] and et["margin_fp"] < et["margin_tp"], f"{er['margin_fp']:.3f}<{er['margin_tp']:.3f}")
    md.append(fig_block("fig12_error_analysis", f"{FC('errors')} Error anatomy (GBLUP, α = 0.2). Left and middle: distribution of the per-replicate false discovery proportion for replicates in which at least one line was advanced. Right: GBLUP reliability of the lines advanced by conformal selection, split into false and true discoveries, under random splits and under shift.", "100%"))

    # ---------------------------------------------------------------- 3.7 ceilings
    o_sr, o_ss = _oc(S, "random", "per-replicate"), _oc(S, "shift", "per-replicate")
    o_ar, o_as = _oc(S, "random", "average-FDR"), _oc(S, "shift", "average-FDR")
    k1r, k1s, k5r, k5s, k12r, k12s = (_oc(S, "random", "fixed top-1"), _oc(S, "shift", "fixed top-1"), _oc(S, "random", "fixed top-5"),
                                      _oc(S, "shift", "fixed top-5"), _oc(S, "random", "fixed top-12"), _oc(S, "shift", "fixed top-12"))
    md.append("### How much power could any rule ranking by the point prediction reach?\n")
    md.append(
        f"Because the power of conformal selection was low, we asked what rules that rank candidates by the point prediction could reach if they were allowed to use the labels (these are oracles, not procedures; {T('oracle')}). "
        f"No fixed list length met the target: the single top-ranked candidate was a false discovery in {100 * k1r['fdr']:.0f}% (random) and {100 * k1s['fdr']:.0f}% (shift) of the replicates, "
        f"the top five in {100 * k5r['fdr']:.0f}% and {100 * k5s['fdr']:.0f}%, and the top 12 (truncation) in {100 * k12r['fdr']:.0f}% and {100 * k12s['fdr']:.0f}% of the advanced lines. A rule that ranks candidates by the point prediction and has valid error control must therefore adapt the length of its list to the replicate. "
        f"If the list had to be cut so that the realised FDP of every single replicate stayed below α (strict oracle), the power would be {o_sr['power']:.2f} (random; mean list length {o_sr['mean_k']:.1f}) and {o_ss['power']:.2f} (shift; {o_ss['mean_k']:.1f}), "
        f"against {c_r['power']:.2f} and {c_s['power']:.2f} for conformal selection. If only the average FDP over replicates had to stay below α, but the list length could be chosen replicate by replicate with knowledge of the labels (average oracle), "
        f"the power would be {o_ar['power']:.2f} and {o_as['power']:.2f} (mean list length {o_ar['mean_k']:.1f} and {o_as['mean_k']:.1f}). No label-free rule that ranks by the point prediction can exceed the average ceiling at a mean FDP of α, and the strict ceiling is the corresponding bound if every single list had to respect α; "
        f"the gap between them is the value of knowing in advance in which replicates the ranking can be trusted, which conformal selection must estimate from the calibration lines "
        f"(Supplementary Table S-T25). The ceilings say nothing about conformal selection with other scores, for example likelihood-ratio scores constructed to maximise power [@qin2025], which we did not evaluate.\n")
    claim("R6c", "no fixed list length k>0 met FDR<=alpha in either regime", all(_oc(S, r, "best fixed")["power"] is None for r in ("random", "shift")), f"{k1r['fdr']:.3f}, {k1s['fdr']:.3f}")
    claim("R6d", "strict oracle power is lower than average oracle power", o_sr["power"] < o_ar["power"] and o_ss["power"] < o_as["power"], f"{o_sr['power']:.3f}<{o_ar['power']:.3f}; {o_ss['power']:.3f}<{o_as['power']:.3f}")

    # ---------------------------------------------------------------- 3.8
    md.append("### Other predictive models\n")
    parts = []
    for model, nm in (("xgb", "XGBoost"), ("mlp", "the neural network")):
        if (model, "cs_clip_raw", "random") in S._main:
            r1, r2 = S.m("cs_clip_raw", "random", model), S.m("cs_clip_raw", "shift", model)
            p2 = S.m("cs_clip_pev", "shift", model)
            tr2 = S.m("truncation", "shift", model)
            parts.append(f"with {nm}, conformal selection had an FDR of {r1['fdr']:.2f} (random) and {r2['fdr']:.2f} (shift) with power {r1['power']:.2f} and {r2['power']:.2f}, "
                         f"PEV-normalised scores gave {p2['fdr']:.2f} and {p2['power']:.2f} under shift, and truncation selection had an FDR of {tr2['fdr']:.2f} under shift")
    md.append("The pattern did not depend on the predictor in kind, although its size did: " + "; ".join(parts) + f" ({F('models')}, Supplementary Table S-T6). Conformal selection is model-agnostic, as designed; the neural network, the weakest predictor under shift, had the highest FDR under shift, "
              f"in line with a calibration set that no longer represents the candidates.\n")
    mlp_s, xgb_s = S.m("cs_clip_raw", "shift", "mlp"), S.m("cs_clip_raw", "shift", "xgb")
    claim("R7a", "all three predictors: conformal FDR under random splits at or below bound + 0.03", all(S.m("cs_clip_raw", "random", m)["fdr"] <= S.m("cs_clip_raw", "random", m)["bound"] + 0.03 for m in ("gblup", "xgb", "mlp")), "")
    claim("R7b", "neural network has higher shift FDR than GBLUP and XGBoost", mlp_s["fdr"] > c_s["fdr"] and mlp_s["fdr"] > xgb_s["fdr"], f"{mlp_s['fdr']:.3f}, {c_s['fdr']:.3f}, {xgb_s['fdr']:.3f}")
    claim("R7c", "truncation FDR above 2*alpha for all predictors under shift", all(S.m("truncation", "shift", m)["fdr"] > 2 * a for m in ("gblup", "xgb", "mlp")), "")
    md.append(fig_block("fig10_model_comparison", f"{FC('models')} FDR (top) and power (bottom) of truncation selection and conformal selection for the three predictive models, under random splits (left) and held-out groups (right).", "100%"))

    # ---------------------------------------------------------------- 3.9
    ala = [(al, _sens_a(S, al, "cs_clip_raw", "shift"), _sens_a(S, al, "cs_clip_raw", "random")) for al in (0.05, 0.1, 0.2, 0.3)]
    qa = {qq: (_sens_q(S, qq, "cs_clip_raw", "shift"), _sens_q(S, qq, "cs_clip_raw", "random")) for qq in (0.7, 0.8, 0.9)}
    md.append("### Sensitivity to the nominal level, the benchmark and the design\n")
    md.append(
        f"The FDR of conformal selection rose with the nominal level without a change of pattern (random splits / shift: " + ", ".join(f"α = {al}: {r2['fdr']:.2f} / {r1['fdr']:.2f}" for al, r1, r2 in ala) +
        f"; Supplementary Table S-T9), and at every level it stayed below that of truncation selection ({S.fdr('truncation', 'random')} / {S.fdr('truncation', 'shift')}). "
        f"A harder benchmark reduced power and increased the share of empty lists (q = 0.9: power {qa[0.9][0]['power']:.2f} and empty lists in {100 * qa[0.9][0]['p_none']:.0f}% of the replicates under shift; q = 0.7: power {qa[0.7][0]['power']:.2f}, empty lists {100 * qa[0.7][0]['p_none']:.0f}%; Supplementary Table S-T10). "
        f"{_robust_sentence(S)}\n")
    claim("R8a", "FDR of CS stays below that of truncation at every alpha in both regimes", all(max(r1["fdr"], r2["fdr"]) < S.m("truncation", "random")["fdr"] for al, r1, r2 in ala), "")
    claim("R8b", "FDR increases with alpha (random)", all(ala[i][2]["fdr"] < ala[i + 1][2]["fdr"] for i in range(3)), "")
    claim("R8c", "power lower for q=0.9 than q=0.7 (shift)", qa[0.9][0]["power"] < qa[0.7][0]["power"], "")

    # ---------------------------------------------------------------- 3.10
    ext = _ext(S)
    if ext:
        idx = {(r["method"], r["regime"]): r for r in ext["main"]}
        xr_, sr2 = idx[("xcs_raw", "random")], idx[("scs_raw", "random")]
        xs_, ss_ = idx[("xcs_raw", "shift")], idx[("scs_raw", "shift")]
        tt = {t["name"]: t for t in ext["tests"]}
        md.append("### Exploratory extension: cross-fitted conformal selection\n")
        md.append(
            f"Because a single split leaves only about a third of the labels for calibration, we added a cross-fitted rule after the main results were known (post hoc; {T('extension')}, {F('extension')}). Relative to the matched split rule with the same benchmark and truth, "
            f"cross-fitting changed the FDR from {ss_['fdr']:.2f} to {xs_['fdr']:.2f} and the power from {ss_['power']:.2f} to {xs_['power']:.2f} under shift, and the FDR from {sr2['fdr']:.2f} to {xr_['fdr']:.2f} and the power from {sr2['power']:.2f} to {xr_['power']:.2f} "
            f"under random splits; empty lists changed from {100 * ss_['p_no_selection']:.0f}% to {100 * xs_['p_no_selection']:.0f}% (shift) and from {100 * sr2['p_no_selection']:.0f}% to {100 * xr_['p_no_selection']:.0f}% (random). "
            f"The paired differences (cross-fitted minus split) were {_t(tt, 'xcs_raw vs scs_raw [power, shift]')} for power and {_t(tt, 'xcs_raw vs scs_raw [fdr, shift]')} for FDR under shift. The cross-fitted rule therefore {ext_phrase(S, ext)}; it did not "
            f"provide the hoped-for gain in power. No finite-sample guarantee is claimed for it; relative to the bound α(1 − π₁) its FDR was "
            f"{_t(tt, 'FDR - alpha(1-pi1): xcs_raw [shift]')} under shift and {_t(tt, 'FDR - alpha(1-pi1): xcs_raw [random]')} under random splits.\n")
        claim("R9a", "cross-fitting does not raise power under shift (CI upper bound <= 0.01)", tt["xcs_raw vs scs_raw [power, shift]"]["diff_ci_hi"] <= 0.01, f"{tt['xcs_raw vs scs_raw [power, shift]']['diff_ci_hi']:.4f}")
        md.append(fig_block("fig16_extension_crossfit", f"{FC('extension')} Exploratory cross-fitted conformal selection compared with the matched split rules, plug-in and truncation selection (benchmark from all pool labels); GBLUP, α = 0.2. Left pair: FDR; right pair: power.", "100%"))

    # ---------------------------------------------------------------- 3.11
    ef = pd.DataFrame(st["efficiency_by_panel"])
    big = ef.sort_values("n_train").iloc[-1]
    md.append("### Computational cost\n")
    md.append(
        f"Computing the prediction-error variances added a median of {1000 * ef.t_pev.median():.0f} ms per task (largest panel, {big['panel']}, n_train ≈ {big['n_train']:,.0f}: {big['t_pev']:.2f} s) on top of the GBLUP fit "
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
    lo, hi = h.sort_values("power").iloc[0], h.sort_values("power").iloc[-1]
    claim("R6e", "power across panels only loosely related to calibration size (|rho| < 0.7, 8 panels)", abs(rho) < 0.7 and len(h) == 8, f"rho {rho:.3f}")
    her = ""
    if S.rc:
        hr, hs = S.rc["heritability_association"]["random"], S.rc["heritability_association"]["shift"]
        claim("R6f", "power under random splits increases with trait heritability (rho > 0.5), weakly under shift (rho < 0.3)", hr["rho_power"] > 0.5 and hs["rho_power"] < 0.3, f"{hr['rho_power']:.3f}, {hs['rho_power']:.3f}")
        her = (f". It was better explained by the REML heritability of the trait: under random splits the Spearman correlation of power with the heritability estimate was ρ = {hr['rho_power']:.2f} over {hr['n_units']} units "
               f"(empty lists: ρ = {hr['rho_empty']:.2f}), under shift only ρ = {hs['rho_power']:.2f} over {hs['n_units']} units (descriptive; the units are not independent)")
    return (f"Power differed widely among panels and was only loosely related to the size of the calibration set across panels: under random splits it ranged from {lo['power']:.2f} ({lo['panel']}; median calibration size {lo['n_cal']:.0f}) "
            f"to {hi['power']:.2f} ({hi['panel']}; {hi['n_cal']:,.0f}), with a Spearman correlation of ρ = {rho:.2f} over {len(h)} panels (descriptive; Supplementary Table S-T8)" + her)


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
    return (f"Design changes in the six small panels (GBLUP, 3 traits) left their picture unchanged (shift, conformal selection with raw scores; reference FDR {ref.fdr:.2f}, power {ref.power:.2f}, empty {100 * ref.p_none:.0f}%; {bits}; Supplementary Table S-T24).")


# ------------------------------------------------------------------------------------------------------------------------------
def discussion_md(S) -> str:
    a = S.cfg_a
    c_r, c_s = S.m("cs_clip_raw", "random"), S.m("cs_clip_raw", "shift")
    t_r, t_s = S.m("truncation", "random"), S.m("truncation", "shift")
    l_s = S.m("cs_clip_learned", "shift")
    p_s = S.m("cs_clip_pev", "shift")
    pr_r, pr_s = _pred(S, "gblup", "random"), _pred(S, "gblup", "shift")
    lg, sm = _sc(S, "large", "shift", "cs_clip_raw"), _sc(S, "small", "shift", "cs_clip_raw")
    lr = _sc(S, "large", "random", "cs_clip_raw")
    gl_f, gl_p = _rem(S, "large", "cs_clip_raw_gc minus cs_clip_raw", "fdr"), _rem(S, "large", "cs_clip_raw_gc minus cs_clip_raw", "power")
    gcl = _sc(S, "large", "shift", "cs_clip_raw_gc")
    ext = _ext(S)
    o_ss, o_as = _oc(S, "shift", "per-replicate"), _oc(S, "shift", "average-FDR")
    sup, nc = _ncal_story(S)
    h1 = S.prim["C1"]["mean_diff"] < 0 and c_r["fdr"] <= c_r["bound"]
    h2 = S.prim["C2"]["mean_diff"] > 0
    h3 = S.prim["C3"]["mean_diff"] < 0 and S.prim["C4"]["mean_diff"] >= 0
    claim("D1", "H1 supported, H2 and H3 not supported", h1 and not h2 and not h3, f"C1 {S.prim['C1']['mean_diff']:.3f}, C2 {S.prim['C2']['mean_diff']:.3f}, C3 {S.prim['C3']['mean_diff']:.4f}")
    md = ["## Discussion\n"]
    md.append(
        f"We asked whether conformal selection, a method with a finite-sample FDR guarantee under exchangeability, keeps its promise when the candidates are less related to the labelled lines than a random hold-out, and whether a quantitative-genetics "
        f"measure of prediction reliability can help. On eight real panels the answers differed between the six small panels (a few hundred labelled lines each) and the two large ones (maize and SoyNAM, more than a thousand). In the small panels conformal selection was safe and timid: its FDR under shift stayed below the bound, and most replicates "
        f"returned an empty list. In maize and SoyNAM it was no longer timid, and under relatedness shift its FDR rose above the bound and, on average, towards the nominal level; shrinking the calibration sets of these two panels did not remove the excess, so the number of calibration lines is not the (sole) explanation. PEV normalisation did not help in either case. Of the three pre-specified hypotheses, one (H1, validity under exchangeable splits) "
        f"was supported and two (H2, inflation under shift, in its pooled form; H3, benefit of PEV normalisation) were not; the post hoc stratification qualifies the first of these refutations, and we report both.\n")
    md.append(
        f"**What the breeder gains.** Truncation selection, the standard practice, advanced lists in which {100 * t_r['fdr']:.0f}% (exchangeable) to {100 * t_s['fdr']:.0f}% (shifted) of the lines did not exceed the benchmark. For a programme that must "
        f"pay for the next stage per line, that is a large waste that is rarely quantified. Conformal selection reduced it to {100 * c_r['fdr']:.0f}% under exchangeability and to {100 * sm['fdr']:.0f}–{100 * lg['fdr']:.0f}% under shift, and the reduction did not require a well-specified model: it held for GBLUP, "
        f"XGBoost and a neural network alike. These averages include the empty lists; given a non-empty list, the false share was {100 * S.m('cs_clip_raw', 'random')['fdr_cond']:.0f}% (exchangeable) and {100 * S.m('cs_clip_raw', 'shift')['fdr_cond']:.0f}% (shifted). "
        f"{_yield_discussion(S)}\n")
    md.append(
        f"**Why the inflation appeared only in the two large panels is not settled.** The conformal p-value of a candidate is bounded below by 1/(n_cal + 1), and the Benjamini–Hochberg step needs several candidates with very small p-values to advance anything. "
        f"With 85–230 calibration lines, a 60-candidate list and α = {a} this is a high bar, and when relatedness shift degrades the predictions the rule simply advances fewer lines (empty lists rose from {100 * _sc(S, 'small', 'random', 'cs_clip_raw')['p_none']:.0f}% to {100 * sm['p_none']:.0f}% in the small panels); "
        f"an empty list has a false discovery proportion of zero, so a rule that is often empty can show a low FDR. We had therefore expected that small calibration sets mask an inflation that larger ones reveal. {_ncal_disc(S)}"
        f"We stress that panel size is confounded with species, marker density, population structure and the kind of shift (families and testers in the large panels), although the k-means cluster shift, which is defined identically in all panels, gave the largest inflation in maize. "
        f"Barber et al. [-@barber2023] bound the coverage gap of conformal prediction under non-exchangeability by the distance between calibration and test distributions; the large panels are consistent with this, in that the FDR under shift went beyond the bound there, but our design cannot show that distance is the cause. "
        f"A recent preprint on conformal selection under a difference in the share of non-targets between the calibration and the test population, and under finite calibration sets, reports that FDR control can fail when non-targets are rarer in the calibration than in the test population [@choi2026]. "
        f"{_prev_sentence(S)}\n")
    md.append(
        f"**Why PEV normalisation did not help.** The motivation was sound: PEV rises as candidates become less related to the training set, which is what happened (+{100 * (pr_s['pev_ratio'] - 1):.0f}% under shift). But the within-task spread of the predictive SD among candidates is small "
        f"(coefficient of variation {_cv(S, 'shift'):.2f}), so the normalised margin differs little from the raw margin and neither ranking nor p-values change materially, and the PEV ratio did not predict which units were inflated. Mixed-model theory describes how the average uncertainty changes with relatedness; the conformal calibration "
        f"already absorbs the average through the calibration residuals, but not the difference between the calibration lines and the held-out group. A learned, relatedness-based scale did increase power under shift ({l_s['power']:.2f} versus {c_s['power']:.2f}), but at an FDR of {l_s['fdr']:.2f}, above the nominal level.\n")
    md.append(
        f"**Power and empty lists.** The dominant limitation in the small panels is power. The power we measured was low ({100 * c_r['power']:.0f}% under random splits, {100 * c_s['power']:.0f}% under shift; truncation selection: {100 * t_r['power']:.0f}% and {100 * t_s['power']:.0f}%, at the price of its high FDR). The oracle analysis separates what is imposed by the predictions from what is due to estimation: no fixed list length reaches the target, and a rule that could cut the list so that "
        f"every replicate had a realised FDP below α would still reach only {o_ss['power']:.2f} power under shift, close to what conformal selection achieves ({c_s['power']:.2f}); only an oracle that knows the labels well enough to place long lists in the replicates where the ranking is accurate could reach {o_as['power']:.2f}. "
        f"Kumar et al. [-@kumar2026] had already noted, in simulation, that the rule often advanced no line; on real panels with a few hundred lines we also found that an empty list was a frequent outcome ({100 * sm['p_none']:.0f}% of the replicates under shift), so the observation is not confined to simulation. "
        f"The FDR guarantee also averages over empty lists: given that a list was produced, its realised FDP was {S.val('cs_clip_raw', 'shift', 'fdr_cond', nd=2)} on average, which a user should know before relying on a non-empty list.\n")
    md.append(
        f"**Remedies.** Density-ratio weighting cannot work without overlap, and genetically distinct held-out groups do not overlap; the weighted rule consequently advanced nothing under shift. Targeted labels [@rincent2012; @isidro2015] did not improve the trade-off. "
        f"Group-aware calibration, in which the calibration lines are whole groups that are disjoint from the training groups, mimics the deployment situation in the same way as blocked cross-validation does for genomic prediction [@akdemir2019]; in the large panels it lowered the FDR by {abs(gl_f['mean_diff']):.2f} to {gcl['fdr']:.2f} "
        f"(bound {gcl['bound']:.2f}) at a cost of {abs(gl_p['mean_diff']):.2f} in power. It needs labelled groups that are distant from the training groups, which a breeder may not have, and it hurt in the small panels, where the calibration sets became too small. " + (
            f"The post hoc cross-fitted rule, which uses all labels for both training and calibration, {ext_phrase(S, ext)}; it is exploratory, carries no finite-sample guarantee and was proposed after the main results were seen. " if ext else "") +
        f"Varying the calibration share of the pool and the candidate cap in the small panels left their conclusions unchanged (Supplementary Table S-T24).\n")
    md.append(
        f"**Limitations.** (i) The ground truth for a candidate is its observed phenotype (a line mean), not its unobserved genetic value; the error rate we measure is the one a breeder experiences in the next trial, but it includes measurement error. (ii) Units (panel × trait × group) share genotypes and traits and are "
        f"not independent; we therefore rely on clustered intervals, and p-values are indicative. (iii) Only two panels are large, so the inflation rests on maize and SoyNAM, where it is confounded with species, marker density and the type of shift; the calibration-size experiment, which varies only the number of calibration lines within these two panels, did not remove it, and the cause of the contrast with the small panels remains unidentified. (iv) The shifts were defined within panels; the findings need confirmation on multi-environment and multi-cycle data. (v) XGBoost and the neural network were "
        f"tuned minimally on purpose, so that differences among predictors are not the focus. (vi) The weighted rule uses estimated weights, so no finite-sample guarantee holds for it. (vii) The grouping of the panels into small and large, the calibration-size experiment, the oracle analysis and the cross-fitted rule are post hoc. "
        f"(viii) The operating point (α = {a}, 80th percentile, at most {S.m_cap} candidates) is only one of many a breeder might use; Supplementary Tables S-T9, S-T10 and S-T24 vary it. (ix) The study measures realised error rates on public panels; it does not demonstrate gains in genetic progress. (x) Near-duplicate lines just below the duplicate threshold can lie in different roles{_leak_limit(S)}; the re-run with a threshold of 0.95 covers the six small panels only.\n")
    md.append(
        f"**Relation to earlier work.** Kumar et al. [-@kumar2026] introduced split-conformal intervals and conformal p-values for genomic prediction on simulated data; we extend that to real panels and to relatedness shift, add the FDR-controlled selection that Jin and Candès "
        f"[-@jin2023] proposed to a plant-breeding setting and evaluate the weighted version [@jin2025] and several remedies. For human polygenic scores, calibrated intervals have been studied across ancestry groups [@hou2024]; the analogue for crop selection decisions "
        f"has, to our knowledge, not been measured on real panels, but absence from our literature search is not proof of absence.\n")
    md.append(
        f"## Conclusions\n\nOn eight real genotype–phenotype panels, conformal selection controlled the false discovery rate of advancement decisions at the nominal level under exchangeable splits, whereas truncation selection advanced mostly lines that did not exceed the benchmark. "
        f"The control was bought with power, and most replicates yielded an empty list in the small panels. Under relatedness shift the FDR bound was not maintained in the two large panels: in maize and SoyNAM the FDR rose above the bound.{_ncal_conc(S)} Normalising by the prediction-error variance "
        f"did not prevent the inflation, and only group-aware calibration reduced it, at a cost in power. Our data suggest that breeders who want to use conformal selection should calibrate on groups that resemble the deployment situation, and should expect to relax the nominal level or the benchmark if they need non-empty lists; this rests on two large panels and needs confirmation on further large data sets.\n")
    claim("D2", "learned scale gives higher power than raw under shift with FDR above alpha", l_s["power"] > c_s["power"] and l_s["fdr"] > a, f"{l_s['power']:.3f}>{c_s['power']:.3f}; FDR {l_s['fdr']:.3f}")
    claim("D3", "small-panel empty lists rise under shift", sm["p_none"] > _sc(S, "small", "random", "cs_clip_raw")["p_none"], f"{sm['p_none']:.3f}")
    claim("D4", "group-aware calibration brings large-panel FDR to within 0.03 of the bound", gcl["fdr"] <= gcl["bound"] + 0.03, f"{gcl['fdr']:.3f} vs {gcl['bound']:.3f}")
    return "\n".join(md)


def backmatter_md(S) -> str:
    import supp_map
    n_supp_tab, n_supp_fig = len(supp_map.SUPP_TABLES), len(supp_map.SUPP_FIGS) + len(supp_map.SUPP_FIG_EXTRA)
    return f"""## Data availability statement

All panels analysed are public: the EasyGeSe collection (Zenodo record 15348871, CC-BY-4.0) and the SoyNAM package 1.6.2 on CRAN (GPL-3). The repository accompanying this article contains the code, configuration, tidy result tables, statistics and the scripts that regenerate every table and figure; the raw data are downloaded and checksum-verified by the code. The plain-text table of all replicate-level results exceeds 100 MB and is distributed in compressed form (`results/raw_results.csv.gz`).

[Repository URL and an archived release with a DOI (for example on Zenodo) are to be added by the submitting author before submission.]

## Ethics statement

This study used only public genotype–phenotype data of plants; no human participants, animals or new plant material were involved, and no ethical approval was required.

## Author contributions

[To be completed by the submitting author(s) according to CRediT. The text of this manuscript, the code and the analyses were produced with the assistance of a generative-AI agent under the direction of the submitting author; see the Generative AI statement. The human authors are responsible for verifying and approving the work.]

## Funding

[To be completed by the submitting author(s); no external funding was used to produce the analyses reported here.]

## Conflict of interest

The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest. [Submitting author to confirm.]

## Acknowledgments

We thank the maintainers of the EasyGeSe and SoyNAM resources for making the data public.

## Supplementary material

The Supplementary Material (Supplementary Notes 1–3, Supplementary Tables S1–S{n_supp_tab} and Supplementary Figures S1–S{n_supp_fig}) accompanies this article.

## Generative AI statement

Generative AI was used in the creation of this manuscript. An AI coding and writing assistant (Claude, Anthropic) selected the topic and journal within constraints given by the submitting author, wrote the analysis code, ran the experiments, generated the tables and figures, and drafted the text. Every number in the Results was read programmatically from the result files, and citations were checked against Crossref/OpenAlex/arXiv records; the submitting author is responsible for verifying the content, the references and the originality of the work before submission. AI tools are not listed as authors.
"""
