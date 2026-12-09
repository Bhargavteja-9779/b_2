# Review round 1 — Reviewer 1: biostatistician (inference, clustering, multiplicity)

*Adversarial self-review by a simulated reviewer; not external peer review. Every "resolution" below points to a file or number that can be checked.*

**Materials examined:** Final_Manuscript (Methods "Statistical analysis", Results 3.2–3.3), `results/statistics.json`, `results/unit_table_gblup.csv`, `code/src/csel/statistics/analysis.py`.

| # | Severity | Concern | Resolution | Status |
|---|---|---|---|---|
| 1.1 | Major | The pre-specified test C2 reads "FDR − α = −0.033, 95% CI −0.110 to +0.028, Holm p = 0.001": a significant test next to an interval that contains zero is confusing and looks like a reporting error. | Cause: the Wilcoxon signed-rank test treats the 234 units as independent (anti-conservative), whereas the interval is clustered on panels. Results 3.3 now says so explicitly and names the interval as the primary summary. | Fixed (text) |
| 1.2 | Major | A bootstrap clustered on only eight panels is approximate; the intervals may be too narrow. | New check (`code/scripts/review_checks.py`, `REVIEW/review_checks.json`): t interval over the eight panel means (7 d.f.). FDR − α = −0.075 (−0.113 to −0.036) under random splits (H1 conclusion unchanged) and −0.064 (−0.140 to +0.012) under shift (conclusion unchanged: not above α). Reported in Results 3.3. | Fixed (new analysis) |
| 1.3 | Major | Unit-pooled means weight panels by their number of units (SoyNAM 60 and maize 39 held-out units against 10–25 elsewhere), so the pooled shift FDR (0.167) is dominated by the two large panels; the panel-mean value is 0.136. | The weighting is now disclosed and its consequence quantified: leave-one-panel-out pooled FDR (without maize 0.142, without SoyNAM 0.146) and pooled excess (+0.008 → −0.017 / −0.014) are in Results 3.3 (claims R3k, R3l). | Fixed (disclosed + quantified) |
| 1.4 | Major | The size-class stratification, panel × scheme strata, mechanism correlations, remedy effects by class and the oracle ceilings are many post hoc looks; no multiplicity control. | All are labelled post hoc in Methods ("Four groups of additions"), in each Results paragraph and in the Limitations; no p-value from them is used as evidence; intervals only. The abstract states that the size split is post hoc. No additional correction is claimed. | Accepted (limitation stated) |
| 1.5 | Major | With eight panels, is the size effect more than two panels' idiosyncrasy? | Panel-level association of calibration size and shift excess FDR: Spearman ρ = 0.50, exact permutation p = 0.22 (n = 8) — **not** distinguishable from chance; within-panel group-clustered bootstrap excludes zero in maize (+0.133) and in SoyNAM (+0.070). Both facts are now in Results 3.3; the Discussion calls the effect panel-specific and confounded. The decisive within-panel test is the calibration-size experiment (round 10). | Fixed (new analysis, claim softened) |
| 1.6 | Minor | Typography: "p = <0.001", "−0.00", hyphen-minus signs. | `tidy_typography()` in `build_manuscript.py`; audited in the DOCX. | Fixed |
| 1.7 | Minor | Power/FDR bootstrap B = 5,000 (two-stage) is only checked by a pilot. | Not re-examined; intervals are described as approximate. | Open (minor) |

**Reviewer verdict:** major revision of wording and reporting, no change of the primary conclusions. New analyses added: 1.2, 1.3, 1.5.
