"""Single source of truth for supplementary numbering (tables, figures, notes)."""
SUPP_TABLES = [  # (source tables, caption)
    (["T4_secondary_comparisons"], "Secondary paired comparisons (exploratory, uncorrected p-values), including FDR relative to the guarantee bound α(1 − π₁)."),
    (["T5_ablation"], "Ablation of conformal selection components (GBLUP; α = 0.2): all variants, including units with FDR above α."),
    (["T6_main_results_xgb", "T6_main_results_mlp"], "Main results for the XGBoost and neural-network (MLP) predictors (α = 0.2; q = 0.8)."),
    (["T7_by_scheme"], "Results by held-out-group scheme (GBLUP)."),
    (["T8_by_panel"], "Results by panel (GBLUP), with median calibration and training set sizes."),
    (["T9_sensitivity_alpha"], "Sensitivity to the nominal level α (GBLUP; q = 0.8)."),
    (["T10_sensitivity_q"], "Sensitivity to the benchmark quantile q (GBLUP; α = 0.2)."),
    (["T12_targeted_calibration_tests"], "Targeted calibration: paired comparisons of added-label rules with matched controls."),
    (["T13_mechanism"], "Spearman associations between excess FDR (FDR − α(1 − π₁)) and shift diagnostics across held-out units."),
    (["T14_predictive_diagnostics"], "Predictive ability and shift diagnostics by model and regime."),
    (["T15_ranking_quality"], "Ranking quality (AUC and average precision) of raw, PEV-normalised and learned scores."),
    (["T16_error_analysis"], "Anatomy of false and true discoveries (reliability, predictive SD, standardised margin)."),
    (["T17_confusion"], "Confusion counts of advancement decisions pooled over candidates (GBLUP; α = 0.2; q = 0.8)."),
    (["T18_fdp_tail"], "Distribution of the false discovery proportion (tail behaviour) of conformal selection."),
    (["T25_oracle_ceiling"], "Ceilings for label-peeking rules that rank candidates by the point prediction (not valid procedures; GBLUP, α = 0.2)."),
    (["T26_stratified_excess_fdr"], "Post hoc stratified analysis (all methods): FDR and excess FDR over the guarantee bound by panel size class and by panel × scheme."),
    (["T28_calibration_size"], "Calibration-size experiment in the two large panels (post hoc; GBLUP). design: ncal100, ncal300 and main = calibration fraction 0.03, 0.08 and 0.35 of the labelled pool; method: cs_clip_raw = conformal selection with raw scores, cs_clip_pev = PEV-normalised, cs_clip_raw_gc = with group-aware calibration; n_cal = median calibration lines; fdr, excess (= FDR − α(1 − π₁)), power and p_none (share of empty lists) with 95% bootstrap intervals (_lo, _hi) clustered on held-out groups (random splits: on traits); fdr_cond = FDR given a non-empty list."),
    (["T29_calibration_size_paired"], "Calibration-size experiment (conformal selection, raw scores): paired differences d_x = x(larger design) − x(smaller design) for the same panel, trait and held-out group, with 95% bootstrap intervals (_lo, _hi) clustered on held-out groups; random-split rows rest on three or four clusters and are imprecise."),
    (["T27_remedy_effects_by_class"], "Post hoc paired effects of remedies relative to plain conformal selection under held-out groups, by panel size class."),
    (["T19_efficiency"], "Computational cost by panel (median seconds per task)."),
    (["T20_leakage_audit"], "Leakage audit: duplicate-genotype groups, role disjointness and benchmark provenance by panel."),
    (["T21_protocol_hyperparameters"], "Protocol and hyper-parameters (fixed in advance)."),
    (["T23_extension_crossfit_tests"], "Paired comparisons for the exploratory cross-fitted rule (exploratory, uncorrected)."),
    (["T24_design_robustness"], "Design robustness: calibration fraction, candidate cap and duplicate-correlation threshold."),
]
SUPP_FIGS = [  # (file stem, caption)
    ("fig02_datasets_pcs", "Genomic principal-component maps of the panels with the held-out groups."),
    ("fig04_fdr_power_tradeoff", "FDR–power trade-off of the selection rules."),
    ("fig05_fdr_power_vs_alpha", "FDR and power as a function of the nominal level α."),
    ("fig11_computational_cost", "Computational cost of the pipeline components."),
    ("fig13_roc_pr_pooled", "Ranking quality of the scores (pooled ROC and precision–recall curves)."),
    ("fig14_confusion", "Confusion matrices of advancement decisions."),
    ("fig08_per_panel_fdr", "FDR by panel for truncation selection and conformal selection."),
    ("fig15_no_selection_rate", "Probability of an empty advancement list by panel and regime."),
]
SUPP_FIG_EXTRA = [("supplementary/figS1_mlp_training_curves", "Training and validation loss of the neural network (one split per panel).")]
NOTES = {"S1": 1, "S2": 2, "S3": 3}


def table_index(tnum: int) -> int:
    """Supplementary table number for a source table number T{tnum} (1-based)."""
    for i, (srcs, _) in enumerate(SUPP_TABLES, 1):
        if any(s.startswith(f"T{tnum}_") for s in srcs):
            return i
    raise KeyError(f"T{tnum} is not a supplementary table")


def fig_index(num: int) -> int:
    for i, (stem, _) in enumerate(SUPP_FIGS, 1):
        if stem.startswith(f"fig{num:02d}_"):
            return i
    raise KeyError(f"fig{num:02d} is not a supplementary figure")


def resolve_refs(md: str) -> str:
    import re
    md = re.sub(r"Supplementary Table S-T(\d+)", lambda m: f"Supplementary Table S{table_index(int(m.group(1)))}", md)
    md = re.sub(r"Table S-T(\d+)", lambda m: f"Table S{table_index(int(m.group(1)))}", md)
    md = re.sub(r"Supplementary Fig\. S-fig(\d+)", lambda m: f"Supplementary Fig. S{fig_index(int(m.group(1)))}", md)
    md = re.sub(r"\bS-T(\d+)\b", lambda m: f"S{table_index(int(m.group(1)))}", md)  # lists such as "Supplementary Tables S-T9, S-T10 and S-T24"
    md = re.sub(r"\bS-fig(\d+)\b", lambda m: f"S{fig_index(int(m.group(1)))}", md)
    md = re.sub(r"Supplementary (S[123])\b", lambda m: f"Supplementary Note {NOTES[m.group(1)]}", md)
    return md
