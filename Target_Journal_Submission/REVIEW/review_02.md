# Review round 2 — Reviewer 2: quantitative geneticist / plant breeder

*Adversarial self-review by a simulated reviewer; not external peer review.*

**Materials examined:** Methods (panels, splits, ground truth), Results 3.1/3.6, `results/task_diagnostics.csv` (REML heritability, accuracy, PEV), Supplementary Tables on panels and sensitivity.

| # | Severity | Concern | Resolution | Status |
|---|---|---|---|---|
| 2.1 | Major | "Truth" is the observed phenotype (a line mean), not the genetic value; false discoveries partly reflect measurement error and G×E. | Stated in Limitation (i); the quantity measured is the error a breeder meets in the next trial. The benchmark-quantile sensitivity (Supplementary Table S7) shows the pattern does not hinge on q = 0.8. Cannot be removed with public data lacking replicated plot data. | Accepted (limitation stated) |
| 2.2 | Major | Is the "relatedness shift" real? k-means clusters of PCs, families and testers could be trivial. | Results 3.1 quantifies it: accuracy r 0.56 → 0.42 (GBLUP), mean maximal relationship to training 0.56 (calibration) → 0.34 (candidates), PEV of candidates +21% vs calibration (+0.5% under random splits). | Verified (no change) |
| 2.3 | Major | Which trait property drives usability? A breeder needs to know when conformal selection will return anything. | New analysis (`review_checks.py`): under random splits power correlates with the REML heritability estimate (Spearman ρ = 0.76, 34 units; empty-list probability ρ = −0.65), under shift weakly (ρ = 0.14, 229 units). Added to Results 3.6 (claim R6f), flagged as descriptive because units share panels. | Fixed (new analysis) |
| 2.4 | Major | The text said "power increased with calibration-set size" while the numbers quoted next to it (lentil 0.31 at n_cal = 85; SoyNAM 0.10 at 1,751) said the opposite. | Found by reading the Results line by line; the claim registry had not caught it because the sentence was not registered. Rewritten: power varied from 0.03 (rice) to 0.44 (maize) and was only loosely related to calibration size (ρ = 0.43, descriptive); registered as claim R6e. | Fixed (error removed) |
| 2.5 | Moderate | Marker sub-sampling by stride (≤ 40,000 markers for G; 2,000 for XGBoost/MLP) may depress ML accuracy (G is built from 4,312–27,174 markers depending on the panel, Table 1). | Disclosed in Methods; GBLUP (the primary model) is unaffected by the ML-input cap. XGBoost/MLP are not the focus (Limitation v). | Accepted |
| 2.6 | Moderate | Duplicate genotypes / clones (maize hybrids, SoyNAM RILs) can leak between calibration and candidates. | Single-linkage duplicate groups at r ≥ 0.98 are kept inside one role (Methods); audit table (Supplementary Table S20) lists groups per panel; a threshold of 0.95 was re-run (Supplementary Table S23, conclusions unchanged). | Verified |
| 2.7 | Moderate | α = 0.2 and q = 0.8 are a narrow operating point for a breeder (typical selection intensities 5–20%). | α ∈ {0.05, 0.1, 0.2, 0.3} and q ∈ {0.7, 0.8, 0.9} reported (Supplementary Tables S6/S7). Stated as a limitation (viii). | Accepted |
| 2.8 | Minor | No evidence on genetic gain. | Limitation (ix): the study measures realised error rates, not gain. | Accepted |

**Reviewer verdict:** substantive error found (2.4); one new analysis (2.3) that is useful for breeders; no change of the primary conclusions.
