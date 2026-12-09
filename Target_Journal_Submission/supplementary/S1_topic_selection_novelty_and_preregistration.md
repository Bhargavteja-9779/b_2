# S1. Topic selection, stress test, novelty map and pre-specified analysis plan

*Written on 2026-12-09 **before any experiment was run** (git history of this file is the time stamp).*

## 1. Selected topic
**Reliability-normalised conformal selection for genomic breeding under relatedness shift**: do FDR-controlled "advance / discard" decisions
(Jin & Candès, 2023, conformal selection) keep their error guarantee on *real* crop panels when selection candidates are less related to the
labelled lines than a random hold-out would be, and does normalising conformity scores by the GBLUP prediction-error variance (the standard
quantitative-genetics measure of GEBV reliability) reduce the violation and/or raise power?

Journal-first logic: Frontiers in Plant Science (median submission→acceptance ≈ 61 d, measured; see journal_selection/) publishes genomic-prediction/AI-breeding work (Plant Breeding section; Research Topic on AI for next-generation breeding).

## 2. Candidate directions screened (15; abbreviated reasons)
| # | Direction | Verdict |
|---|---|---|
| 1 | Conformal intervals for genomic prediction (plain split-conformal) | **Already published in the target journal (Kumar et al., 2026, simulated sesame)** – not novel alone |
| 2 | Conformal *selection* (FDR) with relatedness-shift on real panels + reliability-normalised scores | **Selected** |
| 3 | Deep vs linear GP benchmark | Saturated (Montesinos-López 2021; EasyGeSe 2025; Azodi 2019) |
| 4 | Plant-disease image classification cross-dataset shift | Heavy GPU data; saturated |
| 5 | Crop-yield forecasting with weather, temporal leakage | Data access/size infeasible on CPU here |
| 6 | NIR/hyperspectral calibration transfer | No suitable verified open dataset found quickly |
| 7 | Plant transcriptome stress classification, study-level leakage | Data curation heavy; weak baselines |
| 8 | Tabular foundation models for GP | Weights/licence uncertain; bioRxiv 2026 already exists |
| 9 | Optimised training-set design | Mature literature (CDmean etc.) |
| 10 | Multi-trait GP with deep nets | Saturated |
| 11 | Genotype imputation | Different data requirements |
| 12 | Phenotyping from images (leaf counting etc.) | GPU / images |
| 13 | Environment-covariate GxE prediction (G2F) | CyVerse data access unverified; very large |
| 14 | Wheat/rice/maize GP with Bayesian alphabet | Saturated |
| 15 | Hyperparameter-free GP via kernels | Incremental |

## 3. Skeptical-editor stress test (answers)
* *Too incremental / desk reject?* Real risk: Kumar et al. (2026) in this journal did conformal p-values on simulated data. Our differences: (i) real panels with real relatedness structure, (ii) relatedness-shift is the primary factor, (iii) a quantitative-genetics normaliser, (iv) weighted/targeted calibration, (v) power analysis incl. "no-selection" events. Frontiers' review criterion is soundness rather than perceived impact, but the incremental-vs-Kumar risk is **moderate** and is stated openly.
* *Already solved?* Plain calibration, yes; FDR-controlled advancement under relatedness shift on real data, not found in searches (OpenAlex, PubMed, arXiv, web) – cannot claim "first".
* *Merely combining known techniques?* Partly (conformal selection + GBLUP PEV). The scientific content is the **hypothesis test** of whether PEV mediates the shift, and the quantification.
* *Could a simpler method do it?* Plug-in Gaussian + BH on PEV (parametric) is included as a baseline; naive top-k is the breeder default.
* *Dataset too small?* Panels N = 324–5,174; small panels cannot show power (stated); large panels (maize N=4,421; SoyNAM N≈5,000) can.
* *Leakage?* Duplicate-genotype groups kept in one split; genotype-only preprocessing; groups held out by label-free structure; c computed from proper-training labels only.
* *Could the effect vanish under statistics?* Pre-specified paired Wilcoxon over units + bootstrap CIs; negative results will be reported.

## 4. Novelty map (verified references only; DOIs checked in the citation audit)
* Vovk et al. 2005; Lei et al. 2018; Barber et al. 2021 → split/jackknife+ conformal intervals (no selection, exchangeability assumed).
* Jin & Candès 2023 (JMLR), Jin & Candès 2025 (Biometrika) → conformal selection with FDR control; weighted version for covariate shift; generic, no genomics.
* Kumar, Bharteey & Swami 2026 (Front. Plant Sci.) → split-conformal intervals + conformal p-values for sesame, **simulated** data; "rule often advanced no lines"; unseen environment coverage 0.73.
* Hou et al. 2024; Xu et al. 2025 (Nat. Genet.) and 2025–26 preprints → conformal/calibrated intervals for **human polygenic scores**, group-conditional coverage across ancestry; no FDR-controlled selection in crops.
* Farag et al. 2025 (Comput. Electron. Agric.) → conformal UQ for crop-production decision support, not genomic.
* Proposed → real multi-species panels; relatedness-shift stress test; PEV-normalised conformal selection; weighted/targeted calibration; power & zero-selection analysis.

## 5. Research questions → experiments
* RQ1 validity/power under exchangeable splits → Exp1 (main), Exp2 (baselines)
* RQ2 inflation under relatedness shift → Exp4 (robustness), Exp5 (generalisation across panels)
* RQ3 does PEV normalisation help (vs raw, learned) → Exp3 (ablation)
* RQ4 do weighting / small targeted calibration restore validity → Exp7 (sensitivity)
* RQ5 cost and error anatomy → Exp6 (efficiency), Exp8 (error analysis)

## 6. Pre-specified hypotheses and decision rules (fixed before results)
* H1: under random splits all conformal rules have mean FDP ≤ α·(1−π₁) + MC tolerance; naive top-k exceeds α.
* H2: under group-held-out splits, un-normalised conformal selection exceeds α on average.
* H3: PEV-normalised selection has lower mean (FDP−α) than raw under group shift, and ≥ power under random splits.
* Primary operating point: α = 0.2, threshold quantile q = 0.8, calibration fraction 0.35 of the labelled pool, candidate pool capped at m = 60, GBLUP as primary model; secondary α ∈ {0.05, 0.1, 0.3}, q ∈ {0.7, 0.9}.
* Primary inference: unit = dataset × trait × (random | held-out group) ; paired two-sided Wilcoxon signed-rank on unit-level mean FDP differences, Holm correction across the pre-listed comparisons; bootstrap (units resampled) 95 % CIs. No post-hoc operating-point switching.
* Seeds fixed in configuration (`seed = 20261209`); per-task seeds derived deterministically from task keys.
