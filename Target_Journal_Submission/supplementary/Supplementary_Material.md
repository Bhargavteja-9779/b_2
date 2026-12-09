---
title: "Supplementary Material: Conformal selection for advancing breeding candidates on real genomic panels"
---

## Supplementary Notes

### Supplementary Note 1. Topic selection, novelty assessment and pre-registration

### S1. Topic selection, stress test, novelty map and pre-specified analysis plan

*Written on 2026-12-09 **before any experiment was run** (git history of this file is the time stamp).*

#### 1. Selected topic
**Reliability-normalised conformal selection for genomic breeding under relatedness shift**: do FDR-controlled "advance / discard" decisions
(Jin & Candès, 2023, conformal selection) keep their error guarantee on *real* crop panels when selection candidates are less related to the
labelled lines than a random hold-out would be, and does normalising conformity scores by the GBLUP prediction-error variance (the standard
quantitative-genetics measure of GEBV reliability) reduce the violation and/or raise power?

Journal-first logic: Frontiers in Plant Science (median submission→acceptance ≈ 61 d, measured; see journal_selection/) publishes genomic-prediction/AI-breeding work (Plant Breeding section; Research Topic on AI for next-generation breeding).

#### 2. Candidate directions screened (15; abbreviated reasons)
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

#### 3. Skeptical-editor stress test (answers)
* *Too incremental / desk reject?* Real risk: Kumar et al. (2026) in this journal did conformal p-values on simulated data. Our differences: (i) real panels with real relatedness structure, (ii) relatedness-shift is the primary factor, (iii) a quantitative-genetics normaliser, (iv) weighted/targeted calibration, (v) power analysis incl. "no-selection" events. Frontiers' review criterion is soundness rather than perceived impact, but the incremental-vs-Kumar risk is **moderate** and is stated openly.
* *Already solved?* Plain calibration, yes; FDR-controlled advancement under relatedness shift on real data, not found in searches (OpenAlex, PubMed, arXiv, web) – cannot claim "first".
* *Merely combining known techniques?* Partly (conformal selection + GBLUP PEV). The scientific content is the **hypothesis test** of whether PEV mediates the shift, and the quantification.
* *Could a simpler method do it?* Plug-in Gaussian + BH on PEV (parametric) is included as a baseline; naive top-k is the breeder default.
* *Dataset too small?* Panels N = 324–5,174; small panels cannot show power (stated); large panels (maize N=4,421; SoyNAM N≈5,000) can.
* *Leakage?* Duplicate-genotype groups kept in one split; genotype-only preprocessing; groups held out by label-free structure; c computed from proper-training labels only.
* *Could the effect vanish under statistics?* Pre-specified paired Wilcoxon over units + bootstrap CIs; negative results will be reported.

#### 4. Novelty map (verified references only; DOIs checked in the citation audit)
* Vovk et al. 2005; Lei et al. 2018; Barber et al. 2021 → split/jackknife+ conformal intervals (no selection, exchangeability assumed).
* Jin & Candès 2023 (JMLR), Jin & Candès 2025 (Biometrika) → conformal selection with FDR control; weighted version for covariate shift; generic, no genomics.
* Kumar, Bharteey & Swami 2026 (Front. Plant Sci.) → split-conformal intervals + conformal p-values for sesame, **simulated** data; "rule often advanced no lines"; unseen environment coverage 0.73.
* Hou et al. 2024; Xu et al. 2025 (Nat. Genet.) and 2025–26 preprints → conformal/calibrated intervals for **human polygenic scores**, group-conditional coverage across ancestry; no FDR-controlled selection in crops.
* Farag et al. 2025 (Comput. Electron. Agric.) → conformal UQ for crop-production decision support, not genomic.
* Proposed → real multi-species panels; relatedness-shift stress test; PEV-normalised conformal selection; weighted/targeted calibration; power & zero-selection analysis.

#### 5. Research questions → experiments
* RQ1 validity/power under exchangeable splits → Exp1 (main), Exp2 (baselines)
* RQ2 inflation under relatedness shift → Exp4 (robustness), Exp5 (generalisation across panels)
* RQ3 does PEV normalisation help (vs raw, learned) → Exp3 (ablation)
* RQ4 do weighting / small targeted calibration restore validity → Exp7 (sensitivity)
* RQ5 cost and error anatomy → Exp6 (efficiency), Exp8 (error analysis)

#### 6. Pre-specified hypotheses and decision rules (fixed before results)
* H1: under random splits all conformal rules have mean FDP ≤ α·(1−π₁) + MC tolerance; naive top-k exceeds α.
* H2: under group-held-out splits, un-normalised conformal selection exceeds α on average.
* H3: PEV-normalised selection has lower mean (FDP−α) than raw under group shift, and ≥ power under random splits.
* Primary operating point: α = 0.2, threshold quantile q = 0.8, calibration fraction 0.35 of the labelled pool, candidate pool capped at m = 60, GBLUP as primary model; secondary α ∈ {0.05, 0.1, 0.3}, q ∈ {0.7, 0.9}.
* Primary inference: unit = dataset × trait × (random | held-out group) ; paired two-sided Wilcoxon signed-rank on unit-level mean FDP differences, Holm correction across the pre-listed comparisons; bootstrap (units resampled) 95 % CIs. No post-hoc operating-point switching.
* Seeds fixed in configuration (`seed = 20261209`); per-task seeds derived deterministically from task keys.


### Supplementary Note 2. Literature matrix and novelty defence

### S2. Literature matrix, prior-art defence and gap statement

Only references whose existence, first author, year and venue were machine-verified against Crossref / OpenAlex / arXiv
(`code/scripts/verify_citations.py` → `S3_citation_verification.csv`) appear here. The cells describe what each work *does*, in
our reading of its abstract/main claim; they are not quotations. Searches covered OpenAlex, PubMed, arXiv and the web (2026-12-09);
**absence of a hit is not proof of absence**, so no "first" claim is made.

| Key | Work (year, venue) | Setting / data | What it provides | Selection with FDR? | Relatedness / covariate shift? | Real crop panels? | Relevance to this study |
|---|---|---|---|---|---|---|---|
| vovk2005 | Vovk, Gammerman, Shafer, *Algorithmic Learning in a Random World* (2nd ed. 2022, Springer) | Theory | Conformal prediction; finite-sample marginal validity under exchangeability | No | No (exchangeability assumed) | No | Foundation of the guarantee we test |
| lei2018 | Lei et al. (2018) JASA | Regression | Distribution-free split-conformal intervals | No | No | No | Split calibration design |
| barber2021 | Barber et al. (2021) Ann. Stat. | Regression | Jackknife+ intervals, 1−2α guarantee | No | No | No | Alternative to split calibration (not used: cost, selection p-values need a hold-out) |
| barber2023 | Barber et al. (2023) Ann. Stat. | Theory | Conformal prediction beyond exchangeability: coverage gap bounded by weighted total-variation | No | Yes (bounds) | No | Explains why violations are expected, sizes them in principle |
| tibshirani2019 | Tibshirani et al. (2019) NeurIPS | Theory | Weighted conformal prediction under covariate shift with known likelihood ratio | No | Yes | No | Weighting idea; weights unknown in breeding |
| angelopoulos2023 | Angelopoulos & Bates (2023) Found. Trends ML | Tutorial | Conformal prediction overview | – | – | – | Background |
| bates2023 | Bates et al. (2023) Ann. Stat. | Outlier detection | Conformal p-values are PRDS → BH controls FDR | Yes (outliers) | No | No | Statistical basis for BH on conformal p-values |
| jin2023 | Jin & Candès (2023) JMLR 24(244) | Generic regression/classification | **Conformal selection**: finite-sample FDR control for "Y > c" decisions via conformal p-values + BH | **Yes** | No (exchangeability) | No (drug-discovery style examples) | The method we evaluate |
| jin2025 | Jin & Candès (2025) Biometrika | Generic | Weighted conformal p-values, FDR control under covariate shift with *known/estimated* density ratio | **Yes** | **Yes** | No | Weighted variant evaluated as a competing remedy |
| bao2024 | Bao et al. (2024) Biometrika | Generic | Selective conformal inference with FCR control (intervals for selected units) | Related (FCR) | No | No | Different error criterion (coverage of selected units) |
| bh1995 / bhy2001 | Benjamini & Hochberg (1995); Benjamini & Yekutieli (2001) | Theory | FDR procedure; validity under independence/PRDS | – | – | – | Multiplicity step |
| meuwissen2001 | Meuwissen et al. (2001) Genetics | Simulated livestock | Genomic selection | No | – | No | Context |
| vanraden2008 | VanRaden (2008) J. Dairy Sci. | Dairy cattle | Genomic relationship matrix; GBLUP | No | – | No | The GRM we use |
| henderson1975 | Henderson (1975) Biometrics | Theory | BLUP under selection | – | – | – | BLUP/PEV theory |
| laloe1993 | Laloë (1993) Genet. Sel. Evol. | Theory | PEV / precision of BLUP | – | – | – | PEV and reliability definitions |
| endelman2011 | Endelman (2011) Plant Genome | Crops | rrBLUP / kernel mixed models | No | – | Yes | Mixed-model implementation reference |
| gianola2006 / jacquin2016 | Gianola et al. (2006); Jacquin et al. (2016) | Livestock / rice | Kernel (RKHS/GBLUP) unified view | No | – | rice | Kernel interpretation of GBLUP |
| daetwyler2008 | Daetwyler et al. (2008) PLoS ONE | Theory | Expected accuracy from N, h², effective loci | No | – | – | Why small panels have low accuracy/power |
| habier2007 | Habier et al. (2007) Genetics | Cattle | Accuracy depends on relationship to the training set | No | Yes (relatedness) | No | Mechanism for shift |
| pszczola2012 | Pszczola et al. (2012) J. Dairy Sci. | Cattle | Reliability of DGV varies with relationship to the reference population | No | Yes | No | PEV/reliability tracks relatedness |
| clark2012 | Clark et al. (2012) Genet. Sel. Evol. | Livestock | Information on relatives drives accuracy | No | Yes | No | Mechanism |
| scutari2016 | Scutari et al. (2016) PLoS Genet. | Crops/livestock | Genetic distance predicts GP accuracy | No | Yes | Yes | Mechanism; our "relatedness gap" diagnostic |
| rincent2012 | Rincent et al. (2012) Genetics | Maize | Training/calibration-set optimisation (CDmean, PEV-based) | No | Yes | Yes | PEV used to design training sets (not to calibrate selection errors) |
| akdemir2019 / isidro2015 | Akdemir & Isidro-Sánchez (2019); Isidro et al. (2015) | Crops | Training-set optimisation under structure | No | Yes | Yes | Alternative remedy: collect better labels (our "targeted calibration" is the conformal analogue) |
| crossa2017 / heslot2012 | Crossa et al. (2017); Heslot et al. (2012) | Crops | GP methods/benchmarks | No | – | Yes | Context |
| montesinos2021 / azodi2019 | Montesinos-López et al. (2021); Azodi et al. (2019) | Crops | Deep vs linear GP; benchmark | No | – | Yes | Justifies GBLUP as primary, XGBoost/MLP as secondary |
| chen2016 | Chen & Guestrin (2016) KDD | Generic | XGBoost | – | – | – | Secondary model |
| hou2024 | Hou et al. (2024) Nat. Genet. | Human PGS | Calibrated prediction intervals across ancestry/context | No | Yes (ancestry) | No (human) | Human analogue of interval calibration under shift |
| kumar2026 | Kumar et al. (2026) Front. Plant Sci. | **Simulated** sesame | Split-conformal intervals for GBLUP/MLP/CNN/transformer; conformal p-values with BH; unseen-subpopulation/environment coverage | Yes (simulated) | Yes (simulated) | **No (simulated)** | **Closest prior art** (same journal, 2026) |
| xavier2018 | Xavier et al. (2018) G3 | Soybean NAM | SoyNAM data | – | – | Yes | Data source |

#### Gap statement
1. Generic validity of split-conformal intervals for genomic prediction has been shown on *simulated* data in the target journal (Kumar et al., 2026). We do **not** claim that.
2. Conformal selection with FDR control (Jin & Candès) is generic; weighted versions need density ratios. We found no study that stress-tests it on *real* multi-species crop panels under *genomic relatedness shift* with measured FDP/power, nor one that normalises conformity scores by the BLUP prediction-error variance (a quantitative-genetics reliability) — **but absence in our searches is not proof**.
3. The testable scientific question is therefore empirical: (a) how large is the FDR violation under realistic shift, (b) does PEV normalisation help (pre-registered hypothesis H3), (c) which cheap remedies (group-aware calibration, weighting, targeted labels) work, and (d) what is the price in power / "no selection" events.

#### Risks for novelty (stated openly)
* **Moderate** incremental risk relative to Kumar et al. (2026) and to the generic Jin & Candès framework; the contribution is an empirical stress test plus a domain-specific normaliser and remedies — not a new inference theory.
* If H3 is rejected (PEV normalisation does not help), the paper is a **negative-result / benchmarking** paper and is written that way.


### Supplementary Note 3. Citation verification

Every reference in the manuscript was looked up in Crossref, OpenAlex or arXiv by title and first author before it was cited; status VERIFIED means that DOI/identifier, first author, year and title agree with the record.

Table: Citation verification log.

| key              | cited_author     |   cited_year | found_doi                          | found_venue                                                                | status   | source   | manual_note                                                                                |
|:-----------------|:-----------------|-------------:|:-----------------------------------|:---------------------------------------------------------------------------|:---------|:---------|:-------------------------------------------------------------------------------------------|
| jin2023          | Jin              |         2023 | 10.48550/arxiv.2210.01408          | arXiv                                                                      | VERIFIED | openalex | Journal venue checked on the JMLR volume-24 index (https://www.jmlr.org/papers/v24/22-1176 |
| jin2025          | Jin              |         2025 | 10.1093/biomet/asaf066             | Biometrika                                                                 | VERIFIED | crossref |                                                                                            |
| vovk2005         | Vovk             |         2022 | 10.1007/978-3-031-06649-8          |                                                                            | VERIFIED | crossref |                                                                                            |
| lei2018          | Lei              |         2018 | 10.1080/01621459.2017.1307116      | Journal of the American Statistical Association                            | VERIFIED | crossref |                                                                                            |
| barber2021       | Barber           |         2021 | 10.1214/20-aos1965                 | The Annals of Statistics                                                   | VERIFIED | crossref |                                                                                            |
| barber2023       | Barber           |         2023 | 10.1214/23-aos2276                 | The Annals of Statistics                                                   | VERIFIED | crossref |                                                                                            |
| bates2023        | Bates            |         2023 | 10.1214/22-aos2244                 | The Annals of Statistics                                                   | VERIFIED | crossref |                                                                                            |
| angelopoulos2023 | Angelopoulos     |         2023 | 10.1561/9781638281597              |                                                                            | VERIFIED | crossref |                                                                                            |
| bh1995           | Benjamini        |         1995 | 10.1111/j.2517-6161.1995.tb02031.x | Journal of the Royal Statistical Society Series B: Statistical Methodology | VERIFIED | crossref |                                                                                            |
| bhy2001          | Benjamini        |         2001 | 10.1214/aos/1013699998             | The Annals of Statistics                                                   | VERIFIED | crossref |                                                                                            |
| meuwissen2001    | Meuwissen        |         2001 | 10.1093/genetics/157.4.1819        | Genetics                                                                   | VERIFIED | crossref |                                                                                            |
| vanraden2008     | VanRaden         |         2008 | 10.3168/jds.2007-0980              | Journal of Dairy Science                                                   | VERIFIED | crossref |                                                                                            |
| henderson1975    | Henderson        |         1975 | 10.2307/2529430                    | Biometrics                                                                 | VERIFIED | crossref |                                                                                            |
| habier2007       | Habier           |         2007 | 10.1534/genetics.107.081190        | Genetics                                                                   | VERIFIED | crossref |                                                                                            |
| pszczola2012     | Pszczola         |         2012 | 10.3168/jds.2011-4338              | Journal of Dairy Science                                                   | VERIFIED | crossref |                                                                                            |
| clark2012        | Clark            |         2012 | 10.1186/1297-9686-44-4             | Genetics Selection Evolution                                               | VERIFIED | crossref |                                                                                            |
| rincent2012      | Rincent          |         2012 | 10.1534/genetics.112.141473        | Genetics                                                                   | VERIFIED | crossref |                                                                                            |
| endelman2011     | Endelman         |         2011 | 10.3835/plantgenome2011.08.0024    | The Plant Genome                                                           | VERIFIED | crossref |                                                                                            |
| crossa2017       | Crossa           |         2017 | 10.1016/j.tplants.2017.08.011      | Trends in Plant Science                                                    | VERIFIED | crossref |                                                                                            |
| heslot2012       | Heslot           |         2012 | 10.2135/cropsci2011.06.0297        | Crop Science                                                               | VERIFIED | crossref |                                                                                            |
| montesinos2021   | Montesinos-López |         2021 | 10.1186/s12864-020-07319-x         | BMC Genomics                                                               | VERIFIED | crossref |                                                                                            |
| azodi2019        | Azodi            |         2019 | 10.1534/g3.119.400498              | G3 Genes|Genomes|Genetics                                                  | VERIFIED | crossref |                                                                                            |
| chen2016         | Chen             |         2016 | 10.1145/2939672.2939785            | ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD)         | VERIFIED | openalex |                                                                                            |
| hou2024          | Hou              |         2024 | 10.1038/s41588-024-01792-w         | Nature Genetics                                                            | VERIFIED | crossref |                                                                                            |
| kumar2026        | Kumar            |         2026 | 10.3389/fpls.2026.2021142          | Frontiers in Plant Science                                                 | VERIFIED | crossref |                                                                                            |
| wilcoxon1945     | Wilcoxon         |         1945 | 10.2307/3001968                    | Biometrics Bulletin                                                        | VERIFIED | crossref |                                                                                            |
| laloe1993        | Laloë            |         1993 | 10.1186/1297-9686-25-6-557         | Genetics Selection Evolution                                               | VERIFIED | crossref |                                                                                            |
| xavier2018       | Xavier           |         2018 | 10.1534/g3.117.300300              | G3 Genes|Genomes|Genetics                                                  | VERIFIED | crossref |                                                                                            |
| efron1979        | Efron            |         1979 | 10.1214/aos/1176344552             | The Annals of Statistics                                                   | VERIFIED | crossref |                                                                                            |
| tibshirani2019   | Tibshirani       |         2019 | 10.48550/arxiv.1904.06019          | neural information processing systems                                      | VERIFIED | openalex |                                                                                            |
| akdemir2019      | Akdemir          |         2019 | 10.1038/s41598-018-38081-6         | Scientific Reports                                                         | VERIFIED | crossref |                                                                                            |
| jacquin2016      | Jacquin          |         2016 | 10.3389/fgene.2016.00145           | Frontiers in Genetics                                                      | VERIFIED | crossref |                                                                                            |
| gianola2006      | Gianola          |         2006 | 10.1534/genetics.105.049510        | Genetics                                                                   | VERIFIED | crossref |                                                                                            |
| daetwyler2008    | Daetwyler        |         2008 | 10.1371/journal.pone.0003395       | PLoS ONE                                                                   | VERIFIED | crossref |                                                                                            |
| holm1979         | Holm             |         1979 |                                    | Scandinavian Journal of Statistics                                         | VERIFIED | openalex | Scandinavian Journal of Statistics 6(2):65-70; indexed by OpenAlex (no Crossref DOI).      |
| rubin1981        | Rubin            |         1981 | 10.1214/aos/1176345338             | The Annals of Statistics                                                   | VERIFIED | crossref |                                                                                            |
| scutari2016      | Scutari          |         2016 | 10.1371/journal.pgen.1006288       | PLOS Genetics                                                              | VERIFIED | crossref |                                                                                            |
| bao2024          | Bao              |         2024 | 10.1093/biomet/asae010             | Biometrika                                                                 | VERIFIED | crossref |                                                                                            |
| isidro2015       | Isidro           |         2015 | 10.1007/s00122-014-2418-4          | Theoretical and Applied Genetics                                           | VERIFIED | crossref |                                                                                            |
| choi2026         | Choi             |         2026 | 10.48550/arxiv.2606.22336          | arXiv                                                                      | VERIFIED | openalex | arXiv:2606.22336 (v2, 22 Nov 2026; v1 of 21 Jun 2026 was titled 'Null-Calibrated Conformal |
| qin2025          | Qin              |         2025 | 10.48550/arxiv.2502.16513          | arXiv                                                                      | VERIFIED | openalex | arXiv:2502.16513 (submitted 23 Feb 2025; authors Jing Qin, Yukun Liu, Moming Li, Chiung-Yu |
| quesada2025      | Quesada-Traver   |         2025 | 10.1186/s12864-025-12129-0         | BMC Genomics                                                               | VERIFIED | crossref | BMC Genomics 2025 (PMC12551357); data resource paper for the EasyGeSe collection used here |

## Supplementary Tables

Table: Table S1. Secondary paired comparisons (exploratory, uncorrected p-values), including FDR relative to the guarantee bound α(1 − π₁).

| Comparison                                     |   Units | Mean difference         |   Rank-biserial r | Wilcoxon p (uncorrected)   |
|:-----------------------------------------------|--------:|:------------------------|------------------:|:---------------------------|
| cs_res_pev vs cs_res_raw [fdr, random]         |      34 | 0.000 [0.000, 0.000]    |              0    | 1.000                      |
| cs_res_pev vs cs_res_raw [power, random]       |      34 | 0.000 [0.000, 0.000]    |              1    | 0.317                      |
| cs_res_pev vs cs_res_raw [fdr, shift]          |     234 | -0.000 [-0.000, 0.000]  |             -0.2  | 0.686                      |
| cs_res_pev vs cs_res_raw [power, shift]        |     229 | -0.000 [-0.001, 0.000]  |             -0.5  | 0.208                      |
| cs_clip_pev_w vs cs_clip_raw_w [fdr, random]   |      34 | -0.001 [-0.008, 0.005]  |              0.05 | 0.811                      |
| cs_clip_pev_w vs cs_clip_raw_w [power, random] |      34 | -0.000 [-0.005, 0.004]  |             -0.19 | 0.616                      |
| cs_clip_pev_w vs cs_clip_raw_w [fdr, shift]    |     234 | -0.000 [-0.002, 0.001]  |             -0.25 | 0.779                      |
| cs_clip_pev_w vs cs_clip_raw_w [power, shift]  |     229 | 0.001 [-0.001, 0.005]   |             -0.33 | 0.917                      |
| cs_clip_raw_w vs cs_clip_raw [fdr, random]     |      34 | -0.024 [-0.049, -0.001] |             -0.54 | 0.006                      |
| cs_clip_raw_w vs cs_clip_raw [power, random]   |      34 | -0.038 [-0.070, -0.015] |             -0.89 | <0.001                     |
| cs_clip_raw_w vs cs_clip_raw [fdr, shift]      |     234 | -0.120 [-0.190, -0.069] |             -0.86 | <0.001                     |
| cs_clip_raw_w vs cs_clip_raw [power, shift]    |     229 | -0.156 [-0.252, -0.078] |             -0.89 | <0.001                     |
| bayes_fdr_pev vs bayes_fdr_res [fdr, random]   |      34 | 0.002 [-0.005, 0.011]   |             -0.03 | 0.943                      |
| bayes_fdr_pev vs bayes_fdr_res [power, random] |      34 | 0.001 [-0.001, 0.003]   |              0.44 | 0.076                      |
| bayes_fdr_pev vs bayes_fdr_res [fdr, shift]    |     234 | -0.004 [-0.009, 0.001]  |             -0.34 | 0.044                      |
| bayes_fdr_pev vs bayes_fdr_res [power, shift]  |     229 | -0.004 [-0.009, -0.001] |             -0.61 | <0.001                     |
| cs_clip_pev vs bayes_fdr_pev [fdr, random]     |      34 | 0.036 [0.004, 0.072]    |              0.5  | 0.011                      |
| cs_clip_pev vs bayes_fdr_pev [power, random]   |      34 | 0.040 [0.014, 0.068]    |              0.69 | <0.001                     |
| cs_clip_pev vs bayes_fdr_pev [fdr, shift]      |     234 | 0.095 [0.050, 0.136]    |              0.8  | <0.001                     |
| cs_clip_pev vs bayes_fdr_pev [power, shift]    |     229 | 0.119 [0.082, 0.171]    |              0.9  | <0.001                     |
| FDR - alpha(1-pi1): cs_clip_raw [random]       |      34 | -0.038 [-0.074, -0.003] |             -0.56 | 0.004                      |
| FDR - alpha(1-pi1): cs_clip_raw [shift]        |     234 | 0.008 [-0.070, 0.069]   |             -0.08 | 0.296                      |
| FDR - alpha(1-pi1): cs_clip_pev [random]       |      34 | -0.038 [-0.074, -0.002] |             -0.54 | 0.005                      |
| FDR - alpha(1-pi1): cs_clip_pev [shift]        |     234 | 0.012 [-0.065, 0.071]   |             -0.05 | 0.519                      |
| FDR - alpha(1-pi1): cs_clip_learned [random]   |      34 | -0.037 [-0.077, 0.008]  |             -0.54 | 0.005                      |
| FDR - alpha(1-pi1): cs_clip_learned [shift]    |     234 | 0.052 [-0.020, 0.117]   |              0.18 | 0.015                      |
| FDR - alpha(1-pi1): bayes_fdr_pev [random]     |      34 | -0.074 [-0.123, -0.023] |             -0.73 | <0.001                     |
| FDR - alpha(1-pi1): bayes_fdr_pev [shift]      |     234 | -0.083 [-0.138, -0.019] |             -0.58 | <0.001                     |
| FDR - alpha(1-pi1): truncation [random]        |      34 | 0.345 [0.260, 0.430]    |              1    | <0.001                     |
| FDR - alpha(1-pi1): truncation [shift]         |     234 | 0.457 [0.416, 0.506]    |              0.99 | <0.001                     |

Table: Table S2. Ablation of conformal selection components (GBLUP; α = 0.2): all variants, including units with FDR above α.

| Regime                           | Method                                         |   Units | FDR [95% CI]         | Power [95% CI]       |   Mean no. selected |   P(no selection) |   FDR given >=1 selection |   Units with FDR > alpha |   Guarantee bound alpha(1-pi1) |
|:---------------------------------|:-----------------------------------------------|--------:|:---------------------|:---------------------|--------------------:|------------------:|--------------------------:|-------------------------:|-------------------------------:|
| Exchangeable (random split)      | Conformal selection, raw                       |      34 | 0.121 [0.085, 0.157] | 0.177 [0.080, 0.286] |                 3.4 |              0.58 |                     0.384 |                     0.03 |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, raw                       |     234 | 0.167 [0.090, 0.228] | 0.192 [0.124, 0.278] |                 7.1 |              0.63 |                     0.474 |                     0.33 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, PEV-normalised (proposed) |      34 | 0.122 [0.085, 0.157] | 0.177 [0.077, 0.288] |                 3.4 |              0.58 |                     0.379 |                     0.03 |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, PEV-normalised (proposed) |     234 | 0.171 [0.094, 0.231] | 0.197 [0.128, 0.284] |                 7.3 |              0.62 |                     0.479 |                     0.34 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, learned scale             |      34 | 0.123 [0.082, 0.167] | 0.176 [0.075, 0.289] |                 3.4 |              0.59 |                     0.394 |                     0.09 |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, learned scale             |     234 | 0.211 [0.140, 0.276] | 0.250 [0.159, 0.364] |                10.5 |              0.59 |                     0.553 |                     0.42 |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, raw                         |      34 | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.003] |                 0   |              0.99 |                     0     |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, raw                         |     234 | 0.003 [0.000, 0.010] | 0.010 [0.000, 0.035] |                 0.5 |              0.98 |                     0.21  |                     0    |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, PEV-normalised              |      34 | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.003] |                 0   |              0.99 |                     0     |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, PEV-normalised              |     234 | 0.003 [0.000, 0.010] | 0.010 [0.000, 0.035] |                 0.5 |              0.98 |                     0.209 |                     0    |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, learned scale               |      34 | 0.000 [0.000, 0.002] | 0.001 [0.000, 0.002] |                 0   |              0.99 |                     0.167 |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, learned scale               |     234 | 0.000 [0.000, 0.000] | 0.003 [0.000, 0.008] |                 0.1 |              0.99 |                     0.003 |                     0    |                          0.159 |
| Exchangeable (random split)      | Weighted CS, raw                               |      34 | 0.097 [0.060, 0.138] | 0.138 [0.054, 0.242] |                 2.5 |              0.64 |                     0.354 |                     0.03 |                          0.159 |
| Covariate shift (held-out group) | Weighted CS, raw                               |     234 | 0.047 [0.000, 0.105] | 0.036 [0.000, 0.073] |                 0.8 |              0.89 |                     0.444 |                     0.09 |                          0.159 |
| Exchangeable (random split)      | Weighted CS, PEV-normalised                    |      34 | 0.096 [0.058, 0.137] | 0.138 [0.051, 0.242] |                 2.5 |              0.65 |                     0.356 |                     0.03 |                          0.159 |
| Covariate shift (held-out group) | Weighted CS, PEV-normalised                    |     234 | 0.046 [0.000, 0.105] | 0.036 [0.000, 0.074] |                 0.8 |              0.89 |                     0.452 |                     0.09 |                          0.159 |
| Covariate shift (held-out group) | CS raw, group-aware calibration                |     234 | 0.178 [0.152, 0.206] | 0.178 [0.132, 0.234] |                 6.6 |              0.62 |                     0.507 |                     0.41 |                          0.159 |
| Covariate shift (held-out group) | CS PEV, group-aware calibration                |     234 | 0.183 [0.159, 0.211] | 0.178 [0.131, 0.233] |                 6.5 |              0.62 |                     0.521 |                     0.41 |                          0.159 |
| Covariate shift (held-out group) | Truncation, group-trained model                |     234 | 0.636 [0.595, 0.684] | 0.411 [0.347, 0.461] |                11.5 |              0    |                     0.636 |                     0.93 |                          0.159 |
| Exchangeable (random split)      | Clipped conformal p <= alpha (no BH), raw      |      34 | 0.600 [0.560, 0.644] | 0.678 [0.559, 0.793] |                20.2 |              0    |                     0.6   |                     1    |                          0.159 |
| Covariate shift (held-out group) | Clipped conformal p <= alpha (no BH), raw      |     234 | 0.576 [0.488, 0.637] | 0.545 [0.443, 0.616] |                19   |              0.1  |                     0.656 |                     0.91 |                          0.159 |
| Exchangeable (random split)      | Clipped conformal p <= alpha (no BH), PEV      |      34 | 0.599 [0.558, 0.644] | 0.678 [0.558, 0.795] |                20.2 |              0    |                     0.599 |                     1    |                          0.159 |
| Covariate shift (held-out group) | Clipped conformal p <= alpha (no BH), PEV      |     234 | 0.595 [0.521, 0.648] | 0.564 [0.473, 0.629] |                19.7 |              0.09 |                     0.663 |                     0.93 |                          0.159 |
| Exchangeable (random split)      | Lower-conformal-bound rule (no BH), raw        |      34 | 0.072 [0.034, 0.110] | 0.096 [0.024, 0.177] |                 1.4 |              0.57 |                     0.238 |                     0.06 |                          0.159 |
| Covariate shift (held-out group) | Lower-conformal-bound rule (no BH), raw        |     234 | 0.068 [0.025, 0.120] | 0.061 [0.018, 0.126] |                 1.7 |              0.73 |                     0.282 |                     0.14 |                          0.159 |

Table: Table S3. Main results for the XGBoost and neural-network (MLP) predictors (α = 0.2; q = 0.8).

| Model   | Regime                           | Method                                         |   Units | FDR [95% CI]         | Power [95% CI]       |   Mean no. selected |   P(no selection) |   FDR given >=1 selection |   Units with FDR > alpha |   Guarantee bound alpha(1-pi1) |
|:--------|:---------------------------------|:-----------------------------------------------|--------:|:---------------------|:---------------------|--------------------:|------------------:|--------------------------:|-------------------------:|-------------------------------:|
| XGBoost | Exchangeable (random split)      | Truncation selection (top 1-q)                 |      34 | 0.503 [0.422, 0.589] | 0.502 [0.410, 0.589] |                12   |              0    |                     0.503 |                     1    |                          0.159 |
| XGBoost | Covariate shift (held-out group) | Truncation selection (top 1-q)                 |     234 | 0.627 [0.573, 0.696] | 0.419 [0.324, 0.486] |                11.5 |              0    |                     0.627 |                     0.93 |                          0.159 |
| XGBoost | Exchangeable (random split)      | Threshold on prediction (mu > c)               |      34 | 0.261 [0.212, 0.311] | 0.275 [0.134, 0.415] |                 4.9 |              0.25 |                     0.399 |                     0.71 |                          0.159 |
| XGBoost | Covariate shift (held-out group) | Threshold on prediction (mu > c)               |     234 | 0.214 [0.143, 0.282] | 0.151 [0.086, 0.201] |                 4   |              0.48 |                     0.436 |                     0.41 |                          0.159 |
| XGBoost | Exchangeable (random split)      | Gaussian plug-in, homoscedastic                |      34 | 0.063 [0.024, 0.106] | 0.107 [0.030, 0.196] |                 1.6 |              0.63 |                     0.21  |                     0.06 |                          0.159 |
| XGBoost | Covariate shift (held-out group) | Gaussian plug-in, homoscedastic                |     234 | 0.030 [0.011, 0.049] | 0.034 [0.012, 0.051] |                 0.9 |              0.84 |                     0.242 |                     0.04 |                          0.159 |
| XGBoost | Exchangeable (random split)      | Conformal selection, raw                       |      34 | 0.138 [0.103, 0.176] | 0.193 [0.097, 0.294] |                 3.8 |              0.54 |                     0.4   |                     0.18 |                          0.159 |
| XGBoost | Covariate shift (held-out group) | Conformal selection, raw                       |     234 | 0.127 [0.084, 0.170] | 0.166 [0.116, 0.219] |                 6.7 |              0.69 |                     0.462 |                     0.26 |                          0.159 |
| XGBoost | Exchangeable (random split)      | Conformal selection, PEV-normalised (proposed) |      34 | 0.135 [0.099, 0.173] | 0.192 [0.095, 0.298] |                 3.7 |              0.54 |                     0.386 |                     0.18 |                          0.159 |
| XGBoost | Covariate shift (held-out group) | Conformal selection, PEV-normalised (proposed) |     234 | 0.129 [0.086, 0.174] | 0.171 [0.119, 0.227] |                 7   |              0.69 |                     0.454 |                     0.27 |                          0.159 |
| XGBoost | Exchangeable (random split)      | Residual-score CS, raw                         |      34 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] |                 0   |              1    |                     0     |                     0    |                          0.159 |
| XGBoost | Covariate shift (held-out group) | Residual-score CS, raw                         |     234 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] |                 0   |              1    |                     0     |                     0    |                          0.159 |
| XGBoost | Exchangeable (random split)      | Residual-score CS, PEV-normalised              |      34 | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.002] |                 0   |              1    |                     0     |                     0    |                          0.159 |
| XGBoost | Covariate shift (held-out group) | Residual-score CS, PEV-normalised              |     234 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] |                 0   |              1    |                     0     |                     0    |                          0.159 |
| MLP     | Exchangeable (random split)      | Truncation selection (top 1-q)                 |      34 | 0.530 [0.439, 0.617] | 0.477 [0.383, 0.577] |                12   |              0    |                     0.53  |                     1    |                          0.159 |
| MLP     | Covariate shift (held-out group) | Truncation selection (top 1-q)                 |     234 | 0.661 [0.614, 0.722] | 0.369 [0.287, 0.423] |                11.5 |              0    |                     0.661 |                     0.94 |                          0.159 |
| MLP     | Exchangeable (random split)      | Threshold on prediction (mu > c)               |      34 | 0.392 [0.310, 0.482] | 0.283 [0.160, 0.420] |                 5.7 |              0.08 |                     0.441 |                     1    |                          0.159 |
| MLP     | Covariate shift (held-out group) | Threshold on prediction (mu > c)               |     234 | 0.408 [0.309, 0.499] | 0.237 [0.163, 0.301] |                 8.3 |              0.28 |                     0.593 |                     0.74 |                          0.159 |
| MLP     | Exchangeable (random split)      | Gaussian plug-in, homoscedastic                |      34 | 0.160 [0.083, 0.253] | 0.123 [0.037, 0.222] |                 2.2 |              0.52 |                     0.391 |                     0.29 |                          0.159 |
| MLP     | Covariate shift (held-out group) | Gaussian plug-in, homoscedastic                |     234 | 0.207 [0.114, 0.345] | 0.143 [0.067, 0.240] |                 6.4 |              0.64 |                     0.564 |                     0.35 |                          0.159 |
| MLP     | Exchangeable (random split)      | Conformal selection, raw                       |      34 | 0.133 [0.091, 0.182] | 0.163 [0.065, 0.279] |                 3.2 |              0.6  |                     0.437 |                     0.24 |                          0.159 |
| MLP     | Covariate shift (held-out group) | Conformal selection, raw                       |     234 | 0.249 [0.182, 0.340] | 0.204 [0.137, 0.286] |                 9   |              0.57 |                     0.598 |                     0.46 |                          0.159 |
| MLP     | Exchangeable (random split)      | Conformal selection, PEV-normalised (proposed) |      34 | 0.133 [0.090, 0.183] | 0.164 [0.065, 0.280] |                 3.2 |              0.61 |                     0.437 |                     0.21 |                          0.159 |
| MLP     | Covariate shift (held-out group) | Conformal selection, PEV-normalised (proposed) |     234 | 0.250 [0.182, 0.342] | 0.205 [0.137, 0.288] |                 9.1 |              0.57 |                     0.603 |                     0.48 |                          0.159 |
| MLP     | Exchangeable (random split)      | Residual-score CS, raw                         |      34 | 0.002 [0.000, 0.005] | 0.001 [0.000, 0.002] |                 0   |              0.99 |                     0.33  |                     0    |                          0.159 |
| MLP     | Covariate shift (held-out group) | Residual-score CS, raw                         |     234 | 0.118 [0.029, 0.258] | 0.065 [0.016, 0.144] |                 3.5 |              0.84 |                     0.741 |                     0.19 |                          0.159 |
| MLP     | Exchangeable (random split)      | Residual-score CS, PEV-normalised              |      34 | 0.003 [0.000, 0.009] | 0.001 [0.000, 0.003] |                 0   |              0.99 |                     0.35  |                     0    |                          0.159 |
| MLP     | Covariate shift (held-out group) | Residual-score CS, PEV-normalised              |     234 | 0.119 [0.029, 0.259] | 0.066 [0.016, 0.145] |                 3.6 |              0.84 |                     0.743 |                     0.19 |                          0.159 |

Table: Table S4. Results by held-out-group scheme (GBLUP).

| Scheme   | Method                                         |   Units |   FDR |   Power |   P(no selection) |   Positive fraction |
|:---------|:-----------------------------------------------|--------:|------:|--------:|------------------:|--------------------:|
| cluster  | Conformal selection, learned scale             |     170 | 0.199 |   0.25  |             0.629 |               0.205 |
| cluster  | Conformal selection, PEV-normalised (proposed) |     170 | 0.149 |   0.192 |             0.673 |               0.205 |
| cluster  | Conformal selection, raw                       |     170 | 0.144 |   0.185 |             0.677 |               0.205 |
| cluster  | Truncation selection (top 1-q)                 |     170 | 0.622 |   0.418 |             0     |               0.205 |
| family   | Conformal selection, learned scale             |      40 | 0.223 |   0.155 |             0.456 |               0.206 |
| family   | Conformal selection, PEV-normalised (proposed) |      40 | 0.235 |   0.148 |             0.462 |               0.206 |
| family   | Conformal selection, raw                       |      40 | 0.232 |   0.151 |             0.462 |               0.206 |
| family   | Truncation selection (top 1-q)                 |      40 | 0.595 |   0.489 |             0     |               0.206 |
| random   | Conformal selection, learned scale             |      34 | 0.123 |   0.176 |             0.588 |               0.203 |
| random   | Conformal selection, PEV-normalised (proposed) |      34 | 0.122 |   0.177 |             0.581 |               0.203 |
| random   | Conformal selection, raw                       |      34 | 0.121 |   0.177 |             0.585 |               0.203 |
| random   | Truncation selection (top 1-q)                 |      34 | 0.504 |   0.503 |             0     |               0.203 |
| tester   | Conformal selection, learned scale             |      24 | 0.279 |   0.402 |             0.521 |               0.188 |
| tester   | Conformal selection, PEV-normalised (proposed) |      24 | 0.223 |   0.309 |             0.552 |               0.188 |
| tester   | Conformal selection, raw                       |      24 | 0.224 |   0.305 |             0.562 |               0.188 |
| tester   | Truncation selection (top 1-q)                 |      24 | 0.618 |   0.524 |             0     |               0.188 |

Table: Table S5. Results by panel (GBLUP), with median calibration and training set sizes.

| Panel   |   Median n_train |   Median n_cal | Regime   | Method                                         |   Units |   FDR |   Power |   P(no selection) |   Positive fraction |
|:--------|-----------------:|---------------:|:---------|:-----------------------------------------------|--------:|------:|--------:|------------------:|--------------------:|
| bean    |              216 |          117   | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.086 |   0.13  |             0.673 |               0.205 |
| bean    |              216 |          117   | random   | Conformal selection, raw                       |       5 | 0.082 |   0.131 |             0.68  |               0.205 |
| bean    |              216 |          117   | random   | Truncation selection (top 1-q)                 |       5 | 0.504 |   0.491 |             0     |               0.205 |
| bean    |              216 |          117   | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.11  |   0.16  |             0.665 |               0.211 |
| bean    |              216 |          117   | shift    | Conformal selection, raw                       |      25 | 0.109 |   0.16  |             0.66  |               0.211 |
| bean    |              216 |          117   | shift    | Truncation selection (top 1-q)                 |      25 | 0.539 |   0.459 |             0     |               0.211 |
| lentil  |              158 |           85   | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.164 |   0.322 |             0.413 |               0.203 |
| lentil  |              158 |           85   | random   | Conformal selection, raw                       |       5 | 0.164 |   0.315 |             0.447 |               0.203 |
| lentil  |              158 |           85   | random   | Truncation selection (top 1-q)                 |       5 | 0.364 |   0.652 |             0     |               0.203 |
| lentil  |              158 |           85   | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.104 |   0.271 |             0.74  |               0.208 |
| lentil  |              158 |           85   | shift    | Conformal selection, raw                       |      25 | 0.099 |   0.259 |             0.745 |               0.208 |
| lentil  |              158 |           85   | shift    | Truncation selection (top 1-q)                 |      25 | 0.696 |   0.333 |             0     |               0.208 |
| maize   |             2500 |         1350   | random   | Conformal selection, PEV-normalised (proposed) |       3 | 0.168 |   0.433 |             0.222 |               0.202 |
| maize   |             2500 |         1350   | random   | Conformal selection, raw                       |       3 | 0.173 |   0.438 |             0.194 |               0.202 |
| maize   |             2500 |         1350   | random   | Truncation selection (top 1-q)                 |       3 | 0.38  |   0.626 |             0     |               0.202 |
| maize   |             2500 |         1350   | shift    | Conformal selection, PEV-normalised (proposed) |      39 | 0.294 |   0.364 |             0.462 |               0.196 |
| maize   |             2500 |         1350   | shift    | Conformal selection, raw                       |      39 | 0.294 |   0.36  |             0.468 |               0.196 |
| maize   |             2500 |         1350   | shift    | Truncation selection (top 1-q)                 |      39 | 0.598 |   0.541 |             0     |               0.196 |
| pine    |              428 |          230   | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.164 |   0.324 |             0.3   |               0.197 |
| pine    |              428 |          230   | random   | Conformal selection, raw                       |       5 | 0.152 |   0.319 |             0.32  |               0.197 |
| pine    |              428 |          230   | random   | Truncation selection (top 1-q)                 |       5 | 0.378 |   0.654 |             0     |               0.197 |
| pine    |              428 |          230   | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.072 |   0.186 |             0.76  |               0.21  |
| pine    |              428 |          230   | shift    | Conformal selection, raw                       |      25 | 0.065 |   0.177 |             0.76  |               0.21  |
| pine    |              428 |          230   | shift    | Truncation selection (top 1-q)                 |      25 | 0.555 |   0.524 |             0     |               0.21  |
| rice    |              169 |           91   | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.09  |   0.034 |             0.847 |               0.206 |
| rice    |              169 |           91   | random   | Conformal selection, raw                       |       5 | 0.089 |   0.033 |             0.847 |               0.206 |
| rice    |              169 |           91   | random   | Truncation selection (top 1-q)                 |       5 | 0.636 |   0.359 |             0     |               0.206 |
| rice    |              169 |           91   | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.181 |   0.227 |             0.69  |               0.207 |
| rice    |              169 |           91   | shift    | Conformal selection, raw                       |      25 | 0.169 |   0.204 |             0.71  |               0.207 |
| rice    |              169 |           91   | shift    | Truncation selection (top 1-q)                 |      25 | 0.628 |   0.381 |             0     |               0.207 |
| soybean |              169 |           94.5 | random   | Conformal selection, PEV-normalised (proposed) |       2 | 0.141 |   0.047 |             0.767 |               0.209 |
| soybean |              169 |           94.5 | random   | Conformal selection, raw                       |       2 | 0.128 |   0.05  |             0.783 |               0.209 |
| soybean |              169 |           94.5 | random   | Truncation selection (top 1-q)                 |       2 | 0.671 |   0.329 |             0     |               0.209 |
| soybean |              169 |           94.5 | shift    | Conformal selection, PEV-normalised (proposed) |      10 | 0.016 |   0.012 |             0.975 |               0.197 |
| soybean |              169 |           94.5 | shift    | Conformal selection, raw                       |      10 | 0.016 |   0.012 |             0.975 |               0.197 |
| soybean |              169 |           94.5 | shift    | Truncation selection (top 1-q)                 |      10 | 0.719 |   0.314 |             0     |               0.197 |
| soynam  |             3250 |         1750   | random   | Conformal selection, PEV-normalised (proposed) |       4 | 0.143 |   0.1   |             0.479 |               0.203 |
| soynam  |             3250 |         1750   | random   | Conformal selection, raw                       |       4 | 0.163 |   0.1   |             0.458 |               0.203 |
| soynam  |             3250 |         1750   | random   | Truncation selection (top 1-q)                 |       4 | 0.55  |   0.45  |             0     |               0.203 |
| soynam  |             3250 |         1750   | shift    | Conformal selection, PEV-normalised (proposed) |      60 | 0.233 |   0.143 |             0.442 |               0.202 |
| soynam  |             3250 |         1750   | shift    | Conformal selection, raw                       |      60 | 0.23  |   0.145 |             0.442 |               0.202 |
| soynam  |             3250 |         1750   | shift    | Truncation selection (top 1-q)                 |      60 | 0.6   |   0.459 |             0     |               0.202 |
| wheat   |              181 |           97   | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.051 |   0.033 |             0.893 |               0.203 |
| wheat   |              181 |           97   | random   | Conformal selection, raw                       |       5 | 0.051 |   0.039 |             0.887 |               0.203 |
| wheat   |              181 |           97   | random   | Truncation selection (top 1-q)                 |       5 | 0.607 |   0.396 |             0     |               0.203 |
| wheat   |              181 |           97   | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.111 |   0.096 |             0.82  |               0.202 |
| wheat   |              181 |           97   | shift    | Conformal selection, raw                       |      25 | 0.106 |   0.09  |             0.83  |               0.202 |
| wheat   |              181 |           97   | shift    | Truncation selection (top 1-q)                 |      25 | 0.694 |   0.343 |             0     |               0.202 |

Table: Table S6. Sensitivity to the nominal level α (GBLUP; q = 0.8).

|   alpha | Regime   | Method                                         |   Units |   FDR |   Power |   P(no selection) |
|--------:|:---------|:-----------------------------------------------|--------:|------:|--------:|------------------:|
|    0.05 | random   | Truncation selection (top 1-q)                 |      34 | 0.504 |   0.503 |             0     |
|    0.05 | shift    | Truncation selection (top 1-q)                 |     234 | 0.617 |   0.441 |             0     |
|    0.05 | random   | Gaussian plug-in, PEV-shaped                   |      34 | 0.012 |   0.03  |             0.838 |
|    0.05 | shift    | Gaussian plug-in, PEV-shaped                   |     234 | 0.013 |   0.021 |             0.933 |
|    0.05 | random   | Conformal selection, raw                       |      34 | 0.012 |   0.02  |             0.929 |
|    0.05 | shift    | Conformal selection, raw                       |     234 | 0.047 |   0.06  |             0.853 |
|    0.05 | random   | Conformal selection, PEV-normalised (proposed) |      34 | 0.012 |   0.019 |             0.927 |
|    0.05 | shift    | Conformal selection, PEV-normalised (proposed) |     234 | 0.046 |   0.059 |             0.856 |
|    0.05 | random   | Conformal selection, learned scale             |      34 | 0.013 |   0.019 |             0.931 |
|    0.05 | shift    | Conformal selection, learned scale             |     234 | 0.048 |   0.059 |             0.862 |
|    0.05 | random   | Residual-score CS, PEV-normalised              |      34 | 0     |   0     |             1     |
|    0.05 | shift    | Residual-score CS, PEV-normalised              |     234 | 0     |   0.002 |             0.994 |
|    0.1  | random   | Truncation selection (top 1-q)                 |      34 | 0.504 |   0.503 |             0     |
|    0.1  | shift    | Truncation selection (top 1-q)                 |     234 | 0.617 |   0.441 |             0     |
|    0.1  | random   | Gaussian plug-in, PEV-shaped                   |      34 | 0.031 |   0.061 |             0.738 |
|    0.1  | shift    | Gaussian plug-in, PEV-shaped                   |     234 | 0.032 |   0.038 |             0.878 |
|    0.1  | random   | Conformal selection, raw                       |      34 | 0.039 |   0.071 |             0.804 |
|    0.1  | shift    | Conformal selection, raw                       |     234 | 0.086 |   0.111 |             0.767 |
|    0.1  | random   | Conformal selection, PEV-normalised (proposed) |      34 | 0.039 |   0.072 |             0.8   |
|    0.1  | shift    | Conformal selection, PEV-normalised (proposed) |     234 | 0.086 |   0.113 |             0.768 |
|    0.1  | random   | Conformal selection, learned scale             |      34 | 0.036 |   0.072 |             0.809 |
|    0.1  | shift    | Conformal selection, learned scale             |     234 | 0.101 |   0.124 |             0.764 |
|    0.1  | random   | Residual-score CS, PEV-normalised              |      34 | 0     |   0     |             0.998 |
|    0.1  | shift    | Residual-score CS, PEV-normalised              |     234 | 0.001 |   0.005 |             0.984 |
|    0.2  | random   | Truncation selection (top 1-q)                 |      34 | 0.504 |   0.503 |             0     |
|    0.2  | shift    | Truncation selection (top 1-q)                 |     234 | 0.617 |   0.441 |             0     |
|    0.2  | random   | Gaussian plug-in, PEV-shaped                   |      34 | 0.085 |   0.137 |             0.585 |
|    0.2  | shift    | Gaussian plug-in, PEV-shaped                   |     234 | 0.076 |   0.078 |             0.752 |
|    0.2  | random   | Conformal selection, raw                       |      34 | 0.121 |   0.177 |             0.585 |
|    0.2  | shift    | Conformal selection, raw                       |     234 | 0.167 |   0.192 |             0.629 |
|    0.2  | random   | Conformal selection, PEV-normalised (proposed) |      34 | 0.122 |   0.177 |             0.581 |
|    0.2  | shift    | Conformal selection, PEV-normalised (proposed) |     234 | 0.171 |   0.197 |             0.624 |
|    0.2  | random   | Conformal selection, learned scale             |      34 | 0.123 |   0.176 |             0.588 |
|    0.2  | shift    | Conformal selection, learned scale             |     234 | 0.211 |   0.25  |             0.588 |
|    0.2  | random   | Residual-score CS, PEV-normalised              |      34 | 0     |   0.001 |             0.992 |
|    0.2  | shift    | Residual-score CS, PEV-normalised              |     234 | 0.003 |   0.01  |             0.976 |
|    0.3  | random   | Truncation selection (top 1-q)                 |      34 | 0.504 |   0.503 |             0     |
|    0.3  | shift    | Truncation selection (top 1-q)                 |     234 | 0.617 |   0.441 |             0     |
|    0.3  | random   | Gaussian plug-in, PEV-shaped                   |      34 | 0.167 |   0.232 |             0.443 |
|    0.3  | shift    | Gaussian plug-in, PEV-shaped                   |     234 | 0.139 |   0.142 |             0.629 |
|    0.3  | random   | Conformal selection, raw                       |      34 | 0.245 |   0.298 |             0.396 |
|    0.3  | shift    | Conformal selection, raw                       |     234 | 0.244 |   0.277 |             0.532 |
|    0.3  | random   | Conformal selection, PEV-normalised (proposed) |      34 | 0.238 |   0.3   |             0.403 |
|    0.3  | shift    | Conformal selection, PEV-normalised (proposed) |     234 | 0.246 |   0.288 |             0.534 |
|    0.3  | random   | Conformal selection, learned scale             |      34 | 0.228 |   0.295 |             0.412 |
|    0.3  | shift    | Conformal selection, learned scale             |     234 | 0.341 |   0.381 |             0.434 |
|    0.3  | random   | Residual-score CS, PEV-normalised              |      34 | 0.002 |   0.003 |             0.98  |
|    0.3  | shift    | Residual-score CS, PEV-normalised              |     234 | 0.005 |   0.016 |             0.969 |

Table: Table S7. Sensitivity to the benchmark quantile q (GBLUP; α = 0.2).

|   q | Regime   | Method                                         | FDR [95% CI]         |   Power |   Positive fraction |   P(no selection) |
|----:|:---------|:-----------------------------------------------|:---------------------|--------:|--------------------:|------------------:|
| 0.7 | random   | Truncation selection (top 1-q)                 | 0.427 [0.351, 0.505] |   0.582 |               0.299 |             0     |
| 0.7 | shift    | Truncation selection (top 1-q)                 | 0.527 [0.483, 0.585] |   0.523 |               0.301 |             0     |
| 0.7 | random   | Conformal selection, raw                       | 0.161 [0.127, 0.198] |   0.282 |               0.299 |             0.407 |
| 0.7 | shift    | Conformal selection, raw                       | 0.178 [0.104, 0.232] |   0.256 |               0.301 |             0.527 |
| 0.7 | random   | Conformal selection, PEV-normalised (proposed) | 0.163 [0.128, 0.201] |   0.284 |               0.299 |             0.403 |
| 0.7 | shift    | Conformal selection, PEV-normalised (proposed) | 0.175 [0.101, 0.228] |   0.257 |               0.301 |             0.537 |
| 0.8 | random   | Truncation selection (top 1-q)                 | 0.504 [0.420, 0.589] |   0.503 |               0.203 |             0     |
| 0.8 | shift    | Truncation selection (top 1-q)                 | 0.617 [0.573, 0.667] |   0.441 |               0.204 |             0     |
| 0.8 | random   | Conformal selection, raw                       | 0.121 [0.085, 0.157] |   0.177 |               0.203 |             0.585 |
| 0.8 | shift    | Conformal selection, raw                       | 0.167 [0.090, 0.228] |   0.192 |               0.204 |             0.629 |
| 0.8 | random   | Conformal selection, PEV-normalised (proposed) | 0.122 [0.085, 0.157] |   0.177 |               0.203 |             0.581 |
| 0.8 | shift    | Conformal selection, PEV-normalised (proposed) | 0.171 [0.094, 0.231] |   0.197 |               0.204 |             0.624 |
| 0.9 | random   | Truncation selection (top 1-q)                 | 0.623 [0.526, 0.720] |   0.382 |               0.102 |             0     |
| 0.9 | shift    | Truncation selection (top 1-q)                 | 0.736 [0.689, 0.786] |   0.302 |               0.111 |             0     |
| 0.9 | random   | Conformal selection, raw                       | 0.094 [0.056, 0.137] |   0.108 |               0.102 |             0.755 |
| 0.9 | shift    | Conformal selection, raw                       | 0.141 [0.080, 0.189] |   0.151 |               0.111 |             0.735 |
| 0.9 | random   | Conformal selection, PEV-normalised (proposed) | 0.092 [0.054, 0.136] |   0.111 |               0.102 |             0.75  |
| 0.9 | shift    | Conformal selection, PEV-normalised (proposed) | 0.149 [0.090, 0.195] |   0.159 |               0.111 |             0.727 |

Table: Table S8. Targeted calibration: paired comparisons of added-label rules with matched controls.

| Comparison                  |   Units | Mean difference         | Wilcoxon p (uncorrected)   |
|:----------------------------|--------:|:------------------------|:---------------------------|
| tc10 vs ctl10 (raw) [fdr]   |     234 | -0.002 [-0.010, 0.005]  | 0.136                      |
| tc10 vs ctl10 (raw) [power] |     229 | -0.009 [-0.021, -0.001] | <0.001                     |
| tc10 vs ctl10 (pev) [fdr]   |     234 | -0.007 [-0.018, 0.001]  | 0.001                      |
| tc10 vs ctl10 (pev) [power] |     229 | -0.011 [-0.025, -0.002] | <0.001                     |
| tc25 vs ctl25 (raw) [fdr]   |     227 | -0.012 [-0.025, -0.004] | <0.001                     |
| tc25 vs ctl25 (raw) [power] |     221 | -0.019 [-0.043, -0.004] | <0.001                     |
| tc25 vs ctl25 (pev) [fdr]   |     227 | -0.012 [-0.027, -0.003] | <0.001                     |
| tc25 vs ctl25 (pev) [power] |     221 | -0.020 [-0.047, -0.004] | <0.001                     |

Table: Table S9. Spearman associations between excess FDR (FDR − α(1 − π₁)) and shift diagnostics across held-out units.

| Method                                         | Diagnostic   |   Units |   Spearman rho |   p (uncorrected) |
|:-----------------------------------------------|:-------------|--------:|---------------:|------------------:|
| Conformal selection, raw                       | gap          |     234 |         -0.235 |             0     |
| Conformal selection, raw                       | pev_ratio    |     234 |         -0.019 |             0.775 |
| Conformal selection, raw                       | acc_drop     |     234 |         -0.258 |             0     |
| Conformal selection, raw                       | h2_hat       |     234 |         -0.044 |             0.502 |
| Conformal selection, PEV-normalised (proposed) | gap          |     234 |         -0.229 |             0     |
| Conformal selection, PEV-normalised (proposed) | pev_ratio    |     234 |         -0.004 |             0.949 |
| Conformal selection, PEV-normalised (proposed) | acc_drop     |     234 |         -0.265 |             0     |
| Conformal selection, PEV-normalised (proposed) | h2_hat       |     234 |         -0.048 |             0.467 |
| Truncation selection (top 1-q)                 | gap          |     234 |          0.1   |             0.126 |
| Truncation selection (top 1-q)                 | pev_ratio    |     234 |         -0.036 |             0.584 |
| Truncation selection (top 1-q)                 | acc_drop     |     234 |          0.382 |             0     |
| Truncation selection (top 1-q)                 | h2_hat       |     234 |         -0.07  |             0.286 |

Table: Table S10. Predictive ability and shift diagnostics by model and regime.

| Model   | Regime   |   Tasks |   r (calibration) |   r (test) |   Mean reliability (cal) |   Mean reliability (test) |   PEV ratio test/cal |   REML h2 |
|:--------|:---------|--------:|------------------:|-----------:|-------------------------:|--------------------------:|---------------------:|----------:|
| gblup   | random   |     894 |             0.562 |      0.56  |                    0.512 |                     0.511 |                 1    |     0.644 |
| gblup   | shift    |    1476 |             0.581 |      0.418 |                    0.603 |                     0.53  |                 1.21 |     0.663 |
| mlp     | random   |     894 |             0.45  |      0.463 |                    0.512 |                     0.511 |                 1    |     0.644 |
| mlp     | shift    |    1476 |             0.385 |      0.266 |                    0.603 |                     0.53  |                 1.21 |     0.663 |
| xgb     | random   |     894 |             0.555 |      0.554 |                    0.512 |                     0.511 |                 1    |     0.644 |
| xgb     | shift    |    1476 |             0.599 |      0.376 |                    0.603 |                     0.53  |                 1.21 |     0.663 |

Table: Table S11. Ranking quality (AUC and average precision) of raw, PEV-normalised and learned scores.

| Model   | Score   | Regime   |   Tasks |   AUC |   Average precision |
|:--------|:--------|:---------|--------:|------:|--------------------:|
| gblup   | learned | random   |     894 | 0.771 |               0.543 |
| gblup   | learned | shift    |    1476 | 0.705 |               0.442 |
| gblup   | pev     | random   |     894 | 0.783 |               0.553 |
| gblup   | pev     | shift    |    1476 | 0.727 |               0.456 |
| gblup   | raw     | random   |     894 | 0.782 |               0.553 |
| gblup   | raw     | shift    |    1476 | 0.726 |               0.458 |
| mlp     | pev     | random   |     894 | 0.762 |               0.523 |
| mlp     | pev     | shift    |    1476 | 0.662 |               0.399 |
| mlp     | raw     | random   |     894 | 0.761 |               0.522 |
| mlp     | raw     | shift    |    1476 | 0.661 |               0.4   |
| xgb     | pev     | random   |     894 | 0.777 |               0.541 |
| xgb     | pev     | shift    |    1476 | 0.699 |               0.437 |
| xgb     | raw     | random   |     894 | 0.775 |               0.54  |
| xgb     | raw     | shift    |    1476 | 0.697 |               0.438 |

Table: Table S12. Anatomy of false and true discoveries (reliability, predictive SD, standardised margin).

| Regime   | Method                                         |   Selected |   False |   True |   Reliability FP |   Reliability TP |   Pred. SD FP |   Pred. SD TP |   Std. margin FP |   Std. margin TP |
|:---------|:-----------------------------------------------|-----------:|--------:|-------:|-----------------:|-----------------:|--------------:|--------------:|-----------------:|-----------------:|
| random   | Truncation selection (top 1-q)                 |      10728 |    5446 |   5282 |            0.484 |            0.549 |         21.8  |         12.4  |           -0.142 |            0.262 |
| random   | Conformal selection, raw                       |       2903 |     978 |   1925 |            0.556 |            0.599 |          7.34 |          4.64 |            0.218 |            0.683 |
| random   | Conformal selection, PEV-normalised (proposed) |       2901 |     974 |   1927 |            0.557 |            0.602 |          7.17 |          4.55 |            0.227 |            0.703 |
| shift    | Truncation selection (top 1-q)                 |      16760 |   10308 |   6452 |            0.521 |            0.56  |         29.3  |         19.2  |           -0.512 |            0.1   |
| shift    | Conformal selection, raw                       |      10215 |    4782 |   5433 |            0.566 |            0.564 |         10    |          6.6  |           -0.003 |            0.46  |
| shift    | Conformal selection, PEV-normalised (proposed) |      10708 |    5103 |   5605 |            0.553 |            0.558 |          9.98 |          6.72 |           -0.039 |            0.429 |

Table: Table S13. Confusion counts of advancement decisions pooled over candidates (GBLUP; α = 0.2; q = 0.8).

| Regime   | Method                                         |   TP |    FP |    FN |    TN |
|:---------|:-----------------------------------------------|-----:|------:|------:|------:|
| random   | Truncation selection (top 1-q)                 | 5282 |  5446 |  5617 | 37295 |
| random   | Conformal selection, raw                       | 1925 |   978 |  8974 | 41763 |
| random   | Conformal selection, PEV-normalised (proposed) | 1927 |   974 |  8972 | 41767 |
| shift    | Truncation selection (top 1-q)                 | 6452 | 10308 | 11024 | 56120 |
| shift    | Conformal selection, raw                       | 5433 |  4782 | 12043 | 61646 |
| shift    | Conformal selection, PEV-normalised (proposed) | 5605 |  5103 | 11871 | 61325 |

Table: Table S14. Distribution of the false discovery proportion (tail behaviour) of conformal selection.

| Regime   | Method                                         |   Replicates |   P(FDP>0.5) |   P(FDP=1) |   95th pct FDP |   P(no selection) |
|:---------|:-----------------------------------------------|-------------:|-------------:|-----------:|---------------:|------------------:|
| random   | Conformal selection, PEV-normalised (proposed) |          894 |        0.057 |      0.002 |          0.545 |             0.611 |
| shift    | Conformal selection, PEV-normalised (proposed) |         1476 |        0.128 |      0.025 |          0.767 |             0.671 |
| random   | Conformal selection, raw                       |          894 |        0.051 |      0.002 |          0.526 |             0.619 |
| shift    | Conformal selection, raw                       |         1476 |        0.123 |      0.024 |          0.752 |             0.676 |

Table: Table S15. Ceilings for label-peeking rules that rank candidates by the point prediction (not valid procedures; GBLUP, α = 0.2).

| Regime                           | Rule (uses the labels; not a valid procedure)   |   Units | FDR   | Power   | Mean list length   |
|:---------------------------------|:------------------------------------------------|--------:|:------|:--------|:-------------------|
| Exchangeable (random split)      | Average-FDR oracle                              |      34 | 0.199 | 0.522   | 12.711             |
| Covariate shift (held-out group) | Average-FDR oracle                              |     234 | 0.2   | 0.469   | 14.808             |
| Exchangeable (random split)      | Strict oracle prefix                            |      34 | 0.072 | 0.27    | 4.066              |
| Covariate shift (held-out group) | Strict oracle prefix                            |     234 | 0.042 | 0.193   | 4.357              |
| Exchangeable (random split)      | Best fixed length meeting FDR <= alpha          |      34 | none  | none    | none               |
| Exchangeable (random split)      | Fixed top-1                                     |      34 | 0.318 | 0.06    | 1.0                |
| Exchangeable (random split)      | Fixed top-3                                     |      34 | 0.367 | 0.165   | 3.0                |
| Exchangeable (random split)      | Fixed top-5                                     |      34 | 0.401 | 0.258   | 5.0                |
| Exchangeable (random split)      | Fixed top-12                                    |      34 | 0.504 | 0.503   | 12.0               |
| Covariate shift (held-out group) | Best fixed length meeting FDR <= alpha          |     234 | none  | none    | none               |
| Covariate shift (held-out group) | Fixed top-1                                     |     234 | 0.499 | 0.056   | 1.0                |
| Covariate shift (held-out group) | Fixed top-3                                     |     234 | 0.532 | 0.152   | 3.0                |
| Covariate shift (held-out group) | Fixed top-5                                     |     234 | 0.564 | 0.231   | 5.0                |
| Covariate shift (held-out group) | Fixed top-12                                    |     234 | 0.619 | 0.461   | 12.0               |

Table: Table S16. Post hoc stratified analysis (all methods): FDR and excess FDR over the guarantee bound by panel size class and by panel × scheme.

| Stratification   | Stratum                               | Method                                         |   Units | FDR [95% CI]         | Excess FDR [95% CI]     |   Power |   P(no selection) |   Units with FDR > alpha |
|:-----------------|:--------------------------------------|:-----------------------------------------------|--------:|:---------------------|:------------------------|--------:|------------------:|-------------------------:|
| size class       | large (median n_cal >= 1000) / random | Truncation selection (top 1-q)                 |       7 | 0.477 [0.373, 0.584] | +0.318 [+0.214, +0.423] |   0.525 |             0     |                    1     |
| size class       | large (median n_cal >= 1000) / shift  | Truncation selection (top 1-q)                 |      99 | 0.599 [0.555, 0.641] | +0.439 [+0.401, +0.475] |   0.492 |             0     |                    0.899 |
| size class       | small (median n_cal < 250) / random   | Truncation selection (top 1-q)                 |      27 | 0.511 [0.458, 0.565] | +0.351 [+0.299, +0.405] |   0.497 |             0     |                    1     |
| size class       | small (median n_cal < 250) / shift    | Truncation selection (top 1-q)                 |     135 | 0.630 [0.574, 0.684] | +0.471 [+0.423, +0.520] |   0.403 |             0     |                    0.919 |
| panel and scheme | bean / cluster                        | Truncation selection (top 1-q)                 |      25 | 0.539 [0.502, 0.589] | +0.381 [+0.347, +0.426] |   0.459 |             0     |                    0.88  |
| panel and scheme | bean / random                         | Truncation selection (top 1-q)                 |       5 | 0.504 [0.409, 0.600] | +0.345 [+0.251, +0.440] |   0.491 |             0     |                    1     |
| panel and scheme | lentil / cluster                      | Truncation selection (top 1-q)                 |      25 | 0.696 [0.440, 0.897] | +0.537 [+0.323, +0.705] |   0.333 |             0     |                    0.84  |
| panel and scheme | lentil / random                       | Truncation selection (top 1-q)                 |       5 | 0.364 [0.327, 0.422] | +0.205 [+0.167, +0.263] |   0.652 |             0     |                    1     |
| panel and scheme | maize / cluster                       | Truncation selection (top 1-q)                 |      15 | 0.567 [0.424, 0.690] | +0.408 [+0.291, +0.511] |   0.57  |             0     |                    0.867 |
| panel and scheme | maize / random                        | Truncation selection (top 1-q)                 |       3 | 0.380 [0.285, 0.556] | +0.220 [+0.124, +0.395] |   0.626 |             0     |                    1     |
| panel and scheme | maize / tester                        | Truncation selection (top 1-q)                 |      24 | 0.618 [0.493, 0.738] | +0.456 [+0.347, +0.561] |   0.524 |             0     |                    0.875 |
| panel and scheme | pine / cluster                        | Truncation selection (top 1-q)                 |      25 | 0.555 [0.488, 0.622] | +0.397 [+0.332, +0.456] |   0.524 |             0     |                    0.84  |
| panel and scheme | pine / random                         | Truncation selection (top 1-q)                 |       5 | 0.378 [0.343, 0.406] | +0.217 [+0.183, +0.245] |   0.654 |             0     |                    1     |
| panel and scheme | rice / cluster                        | Truncation selection (top 1-q)                 |      25 | 0.628 [0.575, 0.706] | +0.470 [+0.424, +0.541] |   0.381 |             0     |                    1     |
| panel and scheme | rice / random                         | Truncation selection (top 1-q)                 |       5 | 0.636 [0.536, 0.734] | +0.477 [+0.377, +0.574] |   0.359 |             0     |                    1     |
| panel and scheme | soybean / cluster                     | Truncation selection (top 1-q)                 |      10 | 0.719 [0.663, 0.774] | +0.558 [+0.513, +0.603] |   0.314 |             0     |                    1     |
| panel and scheme | soybean / random                      | Truncation selection (top 1-q)                 |       2 | 0.671 [0.658, 0.683] | +0.513 [+0.502, +0.523] |   0.329 |             0     |                    1     |
| panel and scheme | soynam / cluster                      | Truncation selection (top 1-q)                 |      20 | 0.609 [0.570, 0.643] | +0.448 [+0.411, +0.480] |   0.4   |             0     |                    1     |
| panel and scheme | soynam / family                       | Truncation selection (top 1-q)                 |      40 | 0.595 [0.540, 0.642] | +0.436 [+0.388, +0.478] |   0.489 |             0     |                    0.875 |
| panel and scheme | soynam / random                       | Truncation selection (top 1-q)                 |       4 | 0.550 [0.474, 0.681] | +0.391 [+0.317, +0.519] |   0.45  |             0     |                    1     |
| panel and scheme | wheat / cluster                       | Truncation selection (top 1-q)                 |      25 | 0.694 [0.641, 0.758] | +0.534 [+0.487, +0.590] |   0.343 |             0     |                    1     |
| panel and scheme | wheat / random                        | Truncation selection (top 1-q)                 |       5 | 0.607 [0.568, 0.647] | +0.448 [+0.407, +0.489] |   0.396 |             0     |                    1     |
| size class       | large (median n_cal >= 1000) / random | Gaussian plug-in, PEV-shaped                   |       7 | 0.087 [0.035, 0.143] | -0.072 [-0.125, -0.015] |   0.154 |             0.56  |                    0     |
| size class       | large (median n_cal >= 1000) / shift  | Gaussian plug-in, PEV-shaped                   |      99 | 0.142 [0.096, 0.197] | -0.018 [-0.066, +0.037] |   0.135 |             0.606 |                    0.293 |
| size class       | small (median n_cal < 250) / random   | Gaussian plug-in, PEV-shaped                   |      27 | 0.085 [0.052, 0.120] | -0.075 [-0.107, -0.039] |   0.132 |             0.591 |                    0.185 |
| size class       | small (median n_cal < 250) / shift    | Gaussian plug-in, PEV-shaped                   |     135 | 0.027 [0.014, 0.043] | -0.132 [-0.149, -0.112] |   0.035 |             0.858 |                    0.044 |
| panel and scheme | bean / cluster                        | Gaussian plug-in, PEV-shaped                   |      25 | 0.049 [0.015, 0.090] | -0.109 [-0.143, -0.066] |   0.055 |             0.695 |                    0.08  |
| panel and scheme | bean / random                         | Gaussian plug-in, PEV-shaped                   |       5 | 0.065 [0.007, 0.161] | -0.094 [-0.153, +0.002] |   0.078 |             0.6   |                    0.2   |
| panel and scheme | lentil / cluster                      | Gaussian plug-in, PEV-shaped                   |      25 | 0.012 [0.000, 0.037] | -0.146 [-0.191, -0.076] |   0.04  |             0.83  |                    0     |
| panel and scheme | lentil / random                       | Gaussian plug-in, PEV-shaped                   |       5 | 0.152 [0.096, 0.191] | -0.007 [-0.065, +0.034] |   0.328 |             0.173 |                    0.2   |
| panel and scheme | maize / cluster                       | Gaussian plug-in, PEV-shaped                   |      15 | 0.310 [0.119, 0.470] | +0.152 [-0.031, +0.301] |   0.334 |             0.317 |                    0.6   |
| panel and scheme | maize / random                        | Gaussian plug-in, PEV-shaped                   |       3 | 0.120 [0.042, 0.197] | -0.040 [-0.119, +0.039] |   0.328 |             0.278 |                    0     |
| panel and scheme | maize / tester                        | Gaussian plug-in, PEV-shaped                   |      24 | 0.191 [0.101, 0.301] | +0.028 [-0.061, +0.137] |   0.248 |             0.552 |                    0.417 |
| panel and scheme | pine / cluster                        | Gaussian plug-in, PEV-shaped                   |      25 | 0.041 [0.012, 0.077] | -0.117 [-0.155, -0.076] |   0.086 |             0.78  |                    0.08  |
| panel and scheme | pine / random                         | Gaussian plug-in, PEV-shaped                   |       5 | 0.185 [0.135, 0.229] | +0.025 [-0.024, +0.068] |   0.298 |             0.133 |                    0.6   |
| panel and scheme | rice / cluster                        | Gaussian plug-in, PEV-shaped                   |      25 | 0.005 [0.000, 0.014] | -0.154 [-0.165, -0.142] |   0.005 |             0.985 |                    0     |
| panel and scheme | rice / random                         | Gaussian plug-in, PEV-shaped                   |       5 | 0.000 [0.000, 0.000] | -0.159 [-0.160, -0.156] |   0.001 |             0.993 |                    0     |
| panel and scheme | soybean / cluster                     | Gaussian plug-in, PEV-shaped                   |      10 | 0.000 [0.000, 0.000] | -0.161 [-0.171, -0.150] |   0     |             1     |                    0     |
| panel and scheme | soybean / random                      | Gaussian plug-in, PEV-shaped                   |       2 | 0.069 [0.000, 0.138] | -0.089 [-0.157, -0.022] |   0.016 |             0.85  |                    0     |
| panel and scheme | soynam / cluster                      | Gaussian plug-in, PEV-shaped                   |      20 | 0.043 [0.025, 0.065] | -0.118 [-0.136, -0.096] |   0.038 |             0.7   |                    0.05  |
| panel and scheme | soynam / family                       | Gaussian plug-in, PEV-shaped                   |      40 | 0.100 [0.055, 0.143] | -0.059 [-0.107, -0.015] |   0.042 |             0.7   |                    0.225 |
| panel and scheme | soynam / random                       | Gaussian plug-in, PEV-shaped                   |       4 | 0.062 [0.010, 0.142] | -0.097 [-0.153, -0.014] |   0.024 |             0.771 |                    0     |
| panel and scheme | wheat / cluster                       | Gaussian plug-in, PEV-shaped                   |      25 | 0.039 [0.005, 0.083] | -0.120 [-0.155, -0.074] |   0.003 |             0.945 |                    0.08  |
| panel and scheme | wheat / random                        | Gaussian plug-in, PEV-shaped                   |       5 | 0.027 [0.000, 0.067] | -0.133 [-0.159, -0.094] |   0.002 |             0.953 |                    0     |
| size class       | large (median n_cal >= 1000) / random | Conformal selection, raw                       |       7 | 0.167 [0.128, 0.208] | +0.008 [-0.033, +0.050] |   0.245 |             0.345 |                    0.143 |
| size class       | large (median n_cal >= 1000) / shift  | Conformal selection, raw                       |      99 | 0.255 [0.197, 0.318] | +0.095 [+0.037, +0.159] |   0.23  |             0.452 |                    0.465 |
| size class       | small (median n_cal < 250) / random   | Conformal selection, raw                       |      27 | 0.109 [0.086, 0.131] | -0.050 [-0.073, -0.029] |   0.159 |             0.647 |                    0     |
| size class       | small (median n_cal < 250) / shift    | Conformal selection, raw                       |     135 | 0.103 [0.068, 0.139] | -0.056 [-0.096, -0.014] |   0.163 |             0.758 |                    0.23  |
| panel and scheme | bean / cluster                        | Conformal selection, raw                       |      25 | 0.109 [0.066, 0.154] | -0.048 [-0.093, +0.000] |   0.16  |             0.66  |                    0.24  |
| panel and scheme | bean / random                         | Conformal selection, raw                       |       5 | 0.082 [0.043, 0.121] | -0.077 [-0.116, -0.038] |   0.131 |             0.68  |                    0     |
| panel and scheme | lentil / cluster                      | Conformal selection, raw                       |      25 | 0.099 [0.002, 0.239] | -0.060 [-0.189, +0.126] |   0.259 |             0.745 |                    0.24  |
| panel and scheme | lentil / random                       | Conformal selection, raw                       |       5 | 0.164 [0.136, 0.188] | +0.005 [-0.025, +0.029] |   0.315 |             0.447 |                    0     |
| panel and scheme | maize / cluster                       | Conformal selection, raw                       |      15 | 0.405 [0.179, 0.605] | +0.247 [+0.037, +0.440] |   0.45  |             0.317 |                    0.6   |
| panel and scheme | maize / random                        | Conformal selection, raw                       |       3 | 0.173 [0.162, 0.184] | +0.013 [+0.001, +0.026] |   0.438 |             0.194 |                    0     |
| panel and scheme | maize / tester                        | Conformal selection, raw                       |      24 | 0.224 [0.116, 0.345] | +0.062 [-0.048, +0.181] |   0.305 |             0.562 |                    0.375 |
| panel and scheme | pine / cluster                        | Conformal selection, raw                       |      25 | 0.065 [0.019, 0.111] | -0.093 [-0.144, -0.041] |   0.177 |             0.76  |                    0.16  |
| panel and scheme | pine / random                         | Conformal selection, raw                       |       5 | 0.152 [0.113, 0.177] | -0.009 [-0.046, +0.016] |   0.319 |             0.32  |                    0     |
| panel and scheme | rice / cluster                        | Conformal selection, raw                       |      25 | 0.169 [0.081, 0.254] | +0.010 [-0.082, +0.104] |   0.204 |             0.71  |                    0.32  |
| panel and scheme | rice / random                         | Conformal selection, raw                       |       5 | 0.089 [0.039, 0.132] | -0.070 [-0.120, -0.025] |   0.033 |             0.847 |                    0     |
| panel and scheme | soybean / cluster                     | Conformal selection, raw                       |      10 | 0.016 [0.000, 0.038] | -0.145 [-0.168, -0.122] |   0.012 |             0.975 |                    0     |
| panel and scheme | soybean / random                      | Conformal selection, raw                       |       2 | 0.128 [0.087, 0.169] | -0.030 [-0.073, +0.013] |   0.05  |             0.783 |                    0     |
| panel and scheme | soynam / cluster                      | Conformal selection, raw                       |      20 | 0.224 [0.142, 0.285] | +0.063 [-0.020, +0.122] |   0.133 |             0.4   |                    0.55  |
| panel and scheme | soynam / family                       | Conformal selection, raw                       |      40 | 0.232 [0.147, 0.324] | +0.074 [-0.011, +0.162] |   0.151 |             0.462 |                    0.425 |
| panel and scheme | soynam / random                       | Conformal selection, raw                       |       4 | 0.163 [0.097, 0.230] | +0.004 [-0.065, +0.074] |   0.1   |             0.458 |                    0.25  |
| panel and scheme | wheat / cluster                       | Conformal selection, raw                       |      25 | 0.106 [0.039, 0.193] | -0.053 [-0.115, +0.032] |   0.09  |             0.83  |                    0.28  |
| panel and scheme | wheat / random                        | Conformal selection, raw                       |       5 | 0.051 [0.018, 0.096] | -0.109 [-0.140, -0.065] |   0.039 |             0.887 |                    0     |
| size class       | large (median n_cal >= 1000) / random | Conformal selection, PEV-normalised (proposed) |       7 | 0.153 [0.092, 0.208] | -0.006 [-0.069, +0.050] |   0.243 |             0.369 |                    0.143 |
| size class       | large (median n_cal >= 1000) / shift  | Conformal selection, PEV-normalised (proposed) |      99 | 0.257 [0.199, 0.320] | +0.097 [+0.039, +0.159] |   0.23  |             0.449 |                    0.475 |
| size class       | small (median n_cal < 250) / random   | Conformal selection, PEV-normalised (proposed) |      27 | 0.113 [0.090, 0.135] | -0.046 [-0.069, -0.024] |   0.16  |             0.636 |                    0     |
| size class       | small (median n_cal < 250) / shift    | Conformal selection, PEV-normalised (proposed) |     135 | 0.108 [0.072, 0.145] | -0.050 [-0.091, -0.008] |   0.172 |             0.753 |                    0.237 |
| panel and scheme | bean / cluster                        | Conformal selection, PEV-normalised (proposed) |      25 | 0.110 [0.066, 0.154] | -0.048 [-0.093, +0.000] |   0.16  |             0.665 |                    0.24  |
| panel and scheme | bean / random                         | Conformal selection, PEV-normalised (proposed) |       5 | 0.086 [0.042, 0.130] | -0.073 [-0.117, -0.029] |   0.13  |             0.673 |                    0     |
| panel and scheme | lentil / cluster                      | Conformal selection, PEV-normalised (proposed) |      25 | 0.104 [0.006, 0.242] | -0.054 [-0.185, +0.129] |   0.271 |             0.74  |                    0.24  |
| panel and scheme | lentil / random                       | Conformal selection, PEV-normalised (proposed) |       5 | 0.164 [0.139, 0.188] | +0.005 [-0.022, +0.029] |   0.322 |             0.413 |                    0     |
| panel and scheme | maize / cluster                       | Conformal selection, PEV-normalised (proposed) |      15 | 0.407 [0.180, 0.609] | +0.249 [+0.038, +0.444] |   0.451 |             0.317 |                    0.6   |
| panel and scheme | maize / random                        | Conformal selection, PEV-normalised (proposed) |       3 | 0.168 [0.134, 0.195] | +0.008 [-0.027, +0.038] |   0.433 |             0.222 |                    0     |
| panel and scheme | maize / tester                        | Conformal selection, PEV-normalised (proposed) |      24 | 0.223 [0.116, 0.342] | +0.060 [-0.047, +0.179] |   0.309 |             0.552 |                    0.375 |
| panel and scheme | pine / cluster                        | Conformal selection, PEV-normalised (proposed) |      25 | 0.072 [0.021, 0.123] | -0.086 [-0.141, -0.030] |   0.186 |             0.76  |                    0.16  |
| panel and scheme | pine / random                         | Conformal selection, PEV-normalised (proposed) |       5 | 0.164 [0.144, 0.181] | +0.004 [-0.016, +0.020] |   0.324 |             0.3   |                    0     |
| panel and scheme | rice / cluster                        | Conformal selection, PEV-normalised (proposed) |      25 | 0.181 [0.087, 0.272] | +0.022 [-0.078, +0.117] |   0.227 |             0.69  |                    0.36  |
| panel and scheme | rice / random                         | Conformal selection, PEV-normalised (proposed) |       5 | 0.090 [0.045, 0.132] | -0.069 [-0.115, -0.026] |   0.034 |             0.847 |                    0     |
| panel and scheme | soybean / cluster                     | Conformal selection, PEV-normalised (proposed) |      10 | 0.016 [0.000, 0.039] | -0.145 [-0.168, -0.122] |   0.012 |             0.975 |                    0     |
| panel and scheme | soybean / random                      | Conformal selection, PEV-normalised (proposed) |       2 | 0.141 [0.109, 0.172] | -0.018 [-0.051, +0.016] |   0.047 |             0.767 |                    0     |
| panel and scheme | soynam / cluster                      | Conformal selection, PEV-normalised (proposed) |      20 | 0.229 [0.146, 0.290] | +0.067 [-0.016, +0.127] |   0.133 |             0.4   |                    0.55  |
| panel and scheme | soynam / family                       | Conformal selection, PEV-normalised (proposed) |      40 | 0.235 [0.149, 0.327] | +0.076 [-0.009, +0.165] |   0.148 |             0.462 |                    0.45  |
| panel and scheme | soynam / random                       | Conformal selection, PEV-normalised (proposed) |       4 | 0.143 [0.048, 0.230] | -0.017 [-0.114, +0.074] |   0.1   |             0.479 |                    0.25  |
| panel and scheme | wheat / cluster                       | Conformal selection, PEV-normalised (proposed) |      25 | 0.111 [0.044, 0.196] | -0.049 [-0.111, +0.031] |   0.096 |             0.82  |                    0.28  |
| panel and scheme | wheat / random                        | Conformal selection, PEV-normalised (proposed) |       5 | 0.051 [0.018, 0.104] | -0.109 [-0.141, -0.057] |   0.033 |             0.893 |                    0     |
| size class       | large (median n_cal >= 1000) / random | Conformal selection, learned scale             |       7 | 0.170 [0.096, 0.251] | +0.010 [-0.065, +0.093] |   0.248 |             0.357 |                    0.143 |
| size class       | large (median n_cal >= 1000) / shift  | Conformal selection, learned scale             |      99 | 0.271 [0.208, 0.337] | +0.111 [+0.049, +0.178] |   0.266 |             0.442 |                    0.505 |
| size class       | small (median n_cal < 250) / random   | Conformal selection, learned scale             |      27 | 0.110 [0.087, 0.135] | -0.049 [-0.073, -0.025] |   0.157 |             0.648 |                    0.074 |
| size class       | small (median n_cal < 250) / shift    | Conformal selection, learned scale             |     135 | 0.167 [0.122, 0.214] | +0.009 [-0.041, +0.059] |   0.237 |             0.695 |                    0.356 |
| panel and scheme | bean / cluster                        | Conformal selection, learned scale             |      25 | 0.144 [0.087, 0.221] | -0.014 [-0.073, +0.065] |   0.191 |             0.66  |                    0.32  |
| panel and scheme | bean / random                         | Conformal selection, learned scale             |       5 | 0.067 [0.032, 0.101] | -0.092 [-0.127, -0.058] |   0.12  |             0.72  |                    0     |
| panel and scheme | lentil / cluster                      | Conformal selection, learned scale             |      25 | 0.124 [0.026, 0.254] | -0.035 [-0.165, +0.139] |   0.299 |             0.72  |                    0.28  |
| panel and scheme | lentil / random                       | Conformal selection, learned scale             |       5 | 0.172 [0.151, 0.193] | +0.013 [-0.010, +0.034] |   0.336 |             0.387 |                    0.2   |
| panel and scheme | maize / cluster                       | Conformal selection, learned scale             |      15 | 0.413 [0.218, 0.607] | +0.254 [+0.057, +0.441] |   0.52  |             0.35  |                    0.733 |
| panel and scheme | maize / random                        | Conformal selection, learned scale             |       3 | 0.161 [0.127, 0.179] | +0.001 [-0.034, +0.020] |   0.44  |             0.222 |                    0     |
| panel and scheme | maize / tester                        | Conformal selection, learned scale             |      24 | 0.279 [0.124, 0.451] | +0.116 [-0.039, +0.284] |   0.402 |             0.521 |                    0.5   |
| panel and scheme | pine / cluster                        | Conformal selection, learned scale             |      25 | 0.146 [0.095, 0.177] | -0.012 [-0.072, +0.025] |   0.265 |             0.705 |                    0.28  |
| panel and scheme | pine / random                         | Conformal selection, learned scale             |       5 | 0.163 [0.127, 0.189] | +0.003 [-0.032, +0.028] |   0.318 |             0.327 |                    0     |
| panel and scheme | rice / cluster                        | Conformal selection, learned scale             |      25 | 0.344 [0.258, 0.431] | +0.186 [+0.095, +0.273] |   0.402 |             0.495 |                    0.72  |
| panel and scheme | rice / random                         | Conformal selection, learned scale             |       5 | 0.060 [0.047, 0.071] | -0.099 [-0.112, -0.087] |   0.017 |             0.907 |                    0     |
| panel and scheme | soybean / cluster                     | Conformal selection, learned scale             |      10 | 0.088 [0.012, 0.167] | -0.072 [-0.151, +0.010] |   0.085 |             0.9   |                    0.2   |
| panel and scheme | soybean / random                      | Conformal selection, learned scale             |       2 | 0.182 [0.101, 0.264] | +0.024 [-0.059, +0.107] |   0.046 |             0.733 |                    0.5   |
| panel and scheme | soynam / cluster                      | Conformal selection, learned scale             |      20 | 0.252 [0.152, 0.353] | +0.091 [-0.009, +0.189] |   0.134 |             0.388 |                    0.5   |
| panel and scheme | soynam / family                       | Conformal selection, learned scale             |      40 | 0.223 [0.147, 0.299] | +0.065 [-0.010, +0.137] |   0.155 |             0.456 |                    0.425 |
| panel and scheme | soynam / random                       | Conformal selection, learned scale             |       4 | 0.176 [0.048, 0.315] | +0.017 [-0.114, +0.158] |   0.104 |             0.458 |                    0.25  |
| panel and scheme | wheat / cluster                       | Conformal selection, learned scale             |      25 | 0.110 [0.050, 0.172] | -0.050 [-0.111, +0.012] |   0.107 |             0.815 |                    0.24  |
| panel and scheme | wheat / random                        | Conformal selection, learned scale             |       5 | 0.061 [0.047, 0.081] | -0.099 [-0.113, -0.079] |   0.04  |             0.867 |                    0     |
| size class       | large (median n_cal >= 1000) / random | Weighted CS, raw                               |       7 | 0.176 [0.146, 0.213] | +0.016 [-0.015, +0.055] |   0.235 |             0.345 |                    0.143 |
| size class       | large (median n_cal >= 1000) / shift  | Weighted CS, raw                               |      99 | 0.110 [0.056, 0.167] | -0.050 [-0.105, +0.007] |   0.083 |             0.742 |                    0.212 |
| size class       | small (median n_cal < 250) / random   | Weighted CS, raw                               |      27 | 0.077 [0.059, 0.096] | -0.082 [-0.101, -0.064] |   0.113 |             0.719 |                    0     |
| size class       | small (median n_cal < 250) / shift    | Weighted CS, raw                               |     135 | 0.000 [0.000, 0.000] | -0.159 [-0.166, -0.150] |   0     |             1     |                    0     |
| panel and scheme | bean / cluster                        | Weighted CS, raw                               |      25 | 0.000 [0.000, 0.000] | -0.158 [-0.163, -0.154] |   0     |             1     |                    0     |
| panel and scheme | bean / random                         | Weighted CS, raw                               |       5 | 0.078 [0.042, 0.114] | -0.081 [-0.117, -0.045] |   0.098 |             0.713 |                    0     |
| panel and scheme | lentil / cluster                      | Weighted CS, raw                               |      25 | 0.000 [0.000, 0.000] | -0.158 [-0.191, -0.113] |   0     |             1     |                    0     |
| panel and scheme | lentil / random                       | Weighted CS, raw                               |       5 | 0.095 [0.070, 0.120] | -0.065 [-0.091, -0.039] |   0.19  |             0.613 |                    0     |
| panel and scheme | maize / cluster                       | Weighted CS, raw                               |      15 | 0.002 [0.000, 0.005] | -0.157 [-0.179, -0.124] |   0.017 |             0.983 |                    0     |
| panel and scheme | maize / random                        | Weighted CS, raw                               |       3 | 0.164 [0.155, 0.170] | +0.005 [-0.006, +0.012] |   0.425 |             0.194 |                    0     |
| panel and scheme | maize / tester                        | Weighted CS, raw                               |      24 | 0.047 [0.000, 0.128] | -0.116 [-0.172, -0.029] |   0.066 |             0.885 |                    0.125 |
| panel and scheme | pine / cluster                        | Weighted CS, raw                               |      25 | 0.000 [0.000, 0.000] | -0.158 [-0.170, -0.146] |   0     |             1     |                    0     |
| panel and scheme | pine / random                         | Weighted CS, raw                               |       5 | 0.144 [0.128, 0.161] | -0.016 [-0.032, +0.000] |   0.285 |             0.353 |                    0     |
| panel and scheme | rice / cluster                        | Weighted CS, raw                               |      25 | 0.000 [0.000, 0.000] | -0.159 [-0.166, -0.149] |   0     |             1     |                    0     |
| panel and scheme | rice / random                         | Weighted CS, raw                               |       5 | 0.054 [0.023, 0.085] | -0.104 [-0.137, -0.074] |   0.015 |             0.907 |                    0     |
| panel and scheme | soybean / cluster                     | Weighted CS, raw                               |      10 | 0.000 [0.000, 0.000] | -0.161 [-0.171, -0.150] |   0     |             1     |                    0     |
| panel and scheme | soybean / random                      | Weighted CS, raw                               |       2 | 0.030 [0.027, 0.033] | -0.128 [-0.130, -0.127] |   0.014 |             0.933 |                    0     |
| panel and scheme | soynam / cluster                      | Weighted CS, raw                               |      20 | 0.019 [0.000, 0.044] | -0.142 [-0.160, -0.120] |   0.005 |             0.938 |                    0.05  |
| panel and scheme | soynam / family                       | Weighted CS, raw                               |      40 | 0.235 [0.150, 0.332] | +0.076 [-0.007, +0.170] |   0.156 |             0.469 |                    0.425 |
| panel and scheme | soynam / random                       | Weighted CS, raw                               |       4 | 0.185 [0.129, 0.246] | +0.025 [-0.031, +0.088] |   0.093 |             0.458 |                    0.25  |
| panel and scheme | wheat / cluster                       | Weighted CS, raw                               |      25 | 0.000 [0.000, 0.000] | -0.160 [-0.168, -0.154] |   0     |             1     |                    0     |
| panel and scheme | wheat / random                        | Weighted CS, raw                               |       5 | 0.033 [0.013, 0.055] | -0.127 [-0.147, -0.106] |   0.018 |             0.92  |                    0     |
| size class       | large (median n_cal >= 1000) / shift  | CS raw, group-aware calibration                |      99 | 0.174 [0.126, 0.227] | +0.014 [-0.033, +0.067] |   0.153 |             0.566 |                    0.364 |
| size class       | small (median n_cal < 250) / shift    | CS raw, group-aware calibration                |     135 | 0.180 [0.146, 0.213] | +0.021 [-0.017, +0.058] |   0.198 |             0.658 |                    0.437 |
| panel and scheme | bean / cluster                        | CS raw, group-aware calibration                |      25 | 0.162 [0.127, 0.192] | +0.004 [-0.029, +0.037] |   0.166 |             0.62  |                    0.4   |
| panel and scheme | lentil / cluster                      | CS raw, group-aware calibration                |      25 | 0.138 [0.040, 0.261] | -0.020 [-0.149, +0.127] |   0.217 |             0.7   |                    0.28  |
| panel and scheme | maize / cluster                       | CS raw, group-aware calibration                |      15 | 0.190 [0.041, 0.405] | +0.031 [-0.123, +0.238] |   0.209 |             0.617 |                    0.4   |
| panel and scheme | maize / tester                        | CS raw, group-aware calibration                |      24 | 0.163 [0.066, 0.281] | +0.000 [-0.095, +0.117] |   0.221 |             0.615 |                    0.333 |
| panel and scheme | pine / cluster                        | CS raw, group-aware calibration                |      25 | 0.195 [0.139, 0.245] | +0.037 [-0.022, +0.086] |   0.264 |             0.565 |                    0.52  |
| panel and scheme | rice / cluster                        | CS raw, group-aware calibration                |      25 | 0.202 [0.136, 0.272] | +0.043 [-0.025, +0.121] |   0.218 |             0.67  |                    0.44  |
| panel and scheme | soybean / cluster                     | CS raw, group-aware calibration                |      10 | 0.224 [0.102, 0.326] | +0.063 [-0.063, +0.162] |   0.114 |             0.712 |                    0.7   |
| panel and scheme | soynam / cluster                      | CS raw, group-aware calibration                |      20 | 0.181 [0.102, 0.257] | +0.019 [-0.056, +0.095] |   0.071 |             0.55  |                    0.35  |
| panel and scheme | soynam / family                       | CS raw, group-aware calibration                |      40 | 0.172 [0.102, 0.245] | +0.013 [-0.056, +0.083] |   0.133 |             0.525 |                    0.375 |
| panel and scheme | wheat / cluster                       | CS raw, group-aware calibration                |      25 | 0.186 [0.108, 0.249] | +0.026 [-0.060, +0.092] |   0.16  |             0.715 |                    0.44  |
| size class       | large (median n_cal >= 1000) / shift  | Truncation, group-trained model                |      99 | 0.611 [0.564, 0.656] | +0.451 [+0.410, +0.491] |   0.476 |             0     |                    0.899 |
| size class       | small (median n_cal < 250) / shift    | Truncation, group-trained model                |     135 | 0.654 [0.599, 0.708] | +0.495 [+0.447, +0.543] |   0.362 |             0     |                    0.948 |
| panel and scheme | bean / cluster                        | Truncation, group-trained model                |      25 | 0.556 [0.518, 0.606] | +0.398 [+0.363, +0.444] |   0.442 |             0     |                    0.92  |
| panel and scheme | lentil / cluster                      | Truncation, group-trained model                |      25 | 0.695 [0.415, 0.916] | +0.536 [+0.305, +0.725] |   0.311 |             0     |                    0.88  |
| panel and scheme | maize / cluster                       | Truncation, group-trained model                |      15 | 0.637 [0.461, 0.775] | +0.479 [+0.333, +0.593] |   0.477 |             0     |                    0.867 |
| panel and scheme | maize / tester                        | Truncation, group-trained model                |      24 | 0.606 [0.468, 0.737] | +0.443 [+0.323, +0.559] |   0.534 |             0     |                    0.875 |
| panel and scheme | pine / cluster                        | Truncation, group-trained model                |      25 | 0.646 [0.567, 0.723] | +0.488 [+0.420, +0.553] |   0.386 |             0     |                    0.92  |
| panel and scheme | rice / cluster                        | Truncation, group-trained model                |      25 | 0.631 [0.563, 0.713] | +0.472 [+0.413, +0.547] |   0.377 |             0     |                    1     |
| panel and scheme | soybean / cluster                     | Truncation, group-trained model                |      10 | 0.727 [0.684, 0.776] | +0.566 [+0.532, +0.607] |   0.313 |             0     |                    1     |
| panel and scheme | soynam / cluster                      | Truncation, group-trained model                |      20 | 0.620 [0.572, 0.651] | +0.459 [+0.413, +0.488] |   0.388 |             0     |                    1     |
| panel and scheme | soynam / family                       | Truncation, group-trained model                |      40 | 0.600 [0.543, 0.651] | +0.441 [+0.390, +0.486] |   0.484 |             0     |                    0.875 |
| panel and scheme | wheat / cluster                       | Truncation, group-trained model                |      25 | 0.711 [0.665, 0.767] | +0.552 [+0.510, +0.598] |   0.304 |             0     |                    1     |

Table: Table S17. Calibration-size experiment in the two large panels (post hoc; GBLUP). design: ncal100, ncal300 and main = calibration fraction 0.03, 0.08 and 0.35 of the labelled pool; method: cs_clip_raw = conformal selection with raw scores, cs_clip_pev = PEV-normalised, cs_clip_raw_gc = with group-aware calibration; n_cal = median calibration lines; fdr, excess (= FDR − α(1 − π₁)), power and p_none (share of empty lists) with 95% bootstrap intervals (_lo, _hi) clustered on held-out groups (random splits: on traits); fdr_cond = FDR given a non-empty list.

| design   | panel   | regime   | method         |   n_cal |   units |    fdr |   fdr_lo |   fdr_hi |   excess |   excess_lo |   excess_hi |   bound |   power |   p_none |   fdr_cond |
|:---------|:--------|:---------|:---------------|--------:|--------:|-------:|---------:|---------:|---------:|------------:|------------:|--------:|--------:|---------:|-----------:|
| ncal100  | maize   | random   | cs_clip_pev    |     115 |       3 | 0.164  |   0.0417 |    0.326 |   0.0035 |     -0.122  |      0.167  |   0.16  |   0.419 |    0.444 |      0.274 |
| ncal100  | maize   | random   | cs_clip_raw    |     115 |       3 | 0.178  |   0.0417 |    0.318 |   0.0179 |     -0.122  |      0.158  |   0.16  |   0.435 |    0.389 |      0.277 |
| ncal100  | maize   | random   | truncation     |     115 |       3 | 0.366  |   0.25   |    0.514 |   0.206  |      0.0906 |      0.35   |   0.16  |   0.65  |    0     |      0.366 |
| ncal100  | maize   | shift    | cs_clip_pev    |     115 |      39 | 0.227  |   0.133  |    0.318 |   0.066  |     -0.0254 |      0.156  |   0.161 |   0.363 |    0.573 |      0.55  |
| ncal100  | maize   | shift    | cs_clip_raw    |     115 |      39 | 0.227  |   0.132  |    0.316 |   0.0657 |     -0.0253 |      0.155  |   0.161 |   0.363 |    0.573 |      0.546 |
| ncal100  | maize   | shift    | cs_clip_raw_gc |     115 |      39 | 0.261  |   0.163  |    0.356 |   0.0998 |      0.0083 |      0.196  |   0.161 |   0.376 |    0.487 |      0.543 |
| ncal100  | maize   | shift    | truncation     |     115 |      39 | 0.591  |   0.491  |    0.682 |   0.429  |      0.343  |      0.508  |   0.161 |   0.549 |    0     |      0.591 |
| ncal100  | soynam  | random   | cs_clip_pev    |     150 |       4 | 0.0686 |   0      |    0.137 |  -0.0919 |     -0.163  |     -0.0209 |   0.16  |   0.065 |    0.833 |      0.496 |
| ncal100  | soynam  | random   | cs_clip_raw    |     150 |       4 | 0.0686 |   0      |    0.137 |  -0.0919 |     -0.163  |     -0.0209 |   0.16  |   0.065 |    0.833 |      0.496 |
| ncal100  | soynam  | random   | truncation     |     150 |       4 | 0.535  |   0.448  |    0.663 |   0.374  |      0.291  |      0.5    |   0.16  |   0.475 |    0     |      0.535 |
| ncal100  | soynam  | shift    | cs_clip_pev    |     150 |      60 | 0.195  |   0.155  |    0.241 |   0.0354 |     -0.0041 |      0.0785 |   0.16  |   0.144 |    0.611 |      0.516 |
| ncal100  | soynam  | shift    | cs_clip_raw    |     150 |      60 | 0.202  |   0.159  |    0.25  |   0.0417 |      0.0008 |      0.0887 |   0.16  |   0.131 |    0.606 |      0.525 |
| ncal100  | soynam  | shift    | cs_clip_raw_gc |     150 |      60 | 0.18   |   0.117  |    0.247 |   0.0205 |     -0.0426 |      0.0883 |   0.16  |   0.109 |    0.644 |      0.497 |
| ncal100  | soynam  | shift    | truncation     |     150 |      60 | 0.607  |   0.569  |    0.639 |   0.448  |      0.414  |      0.477  |   0.16  |   0.446 |    0     |      0.607 |
| ncal300  | maize   | random   | cs_clip_pev    |     308 |       3 | 0.0817 |   0.0417 |    0.105 |  -0.0785 |     -0.122  |     -0.055  |   0.16  |   0.359 |    0.389 |      0.168 |
| ncal300  | maize   | random   | cs_clip_raw    |     308 |       3 | 0.0819 |   0.0417 |    0.105 |  -0.0783 |     -0.122  |     -0.0545 |   0.16  |   0.358 |    0.444 |      0.184 |
| ncal300  | maize   | random   | truncation     |     308 |       3 | 0.366  |   0.25   |    0.528 |   0.206  |      0.09   |      0.364  |   0.16  |   0.649 |    0     |      0.366 |
| ncal300  | maize   | shift    | cs_clip_pev    |     308 |      39 | 0.261  |   0.15   |    0.368 |   0.0999 |     -0.009  |      0.208  |   0.161 |   0.371 |    0.487 |      0.525 |
| ncal300  | maize   | shift    | cs_clip_raw    |     308 |      39 | 0.253  |   0.134  |    0.361 |   0.0919 |     -0.0224 |      0.2    |   0.161 |   0.367 |    0.496 |      0.509 |
| ncal300  | maize   | shift    | cs_clip_raw_gc |     308 |      39 | 0.244  |   0.151  |    0.335 |   0.0834 |     -0.0025 |      0.174  |   0.161 |   0.342 |    0.504 |      0.536 |
| ncal300  | maize   | shift    | truncation     |     308 |      39 | 0.591  |   0.491  |    0.683 |   0.43   |      0.347  |      0.51   |   0.161 |   0.549 |    0     |      0.591 |
| ncal300  | soynam  | random   | cs_clip_pev    |     400 |       4 | 0.198  |   0.0643 |    0.3   |   0.0372 |     -0.0957 |      0.137  |   0.16  |   0.121 |    0.458 |      0.344 |
| ncal300  | soynam  | random   | cs_clip_raw    |     400 |       4 | 0.198  |   0.0643 |    0.3   |   0.0372 |     -0.0957 |      0.137  |   0.16  |   0.121 |    0.458 |      0.344 |
| ncal300  | soynam  | random   | truncation     |     400 |       4 | 0.549  |   0.486  |    0.646 |   0.388  |      0.328  |      0.483  |   0.16  |   0.458 |    0     |      0.549 |
| ncal300  | soynam  | shift    | cs_clip_pev    |     400 |      60 | 0.214  |   0.151  |    0.287 |   0.0543 |     -0.008  |      0.126  |   0.16  |   0.132 |    0.511 |      0.445 |
| ncal300  | soynam  | shift    | cs_clip_raw    |     400 |      60 | 0.222  |   0.159  |    0.298 |   0.0619 |     -0.0014 |      0.137  |   0.16  |   0.129 |    0.506 |      0.45  |
| ncal300  | soynam  | shift    | cs_clip_raw_gc |     400 |      60 | 0.208  |   0.133  |    0.286 |   0.0481 |     -0.0275 |      0.127  |   0.16  |   0.115 |    0.544 |      0.475 |
| ncal300  | soynam  | shift    | truncation     |     400 |      60 | 0.612  |   0.575  |    0.645 |   0.452  |      0.42   |      0.483  |   0.16  |   0.439 |    0     |      0.612 |
| main     | maize   | random   | cs_clip_pev    |    1350 |       3 | 0.168  |   0.134  |    0.195 |   0.0083 |     -0.0269 |      0.0379 |   0.16  |   0.433 |    0.222 |      0.257 |
| main     | maize   | random   | cs_clip_raw    |    1350 |       3 | 0.173  |   0.162  |    0.183 |   0.013  |      0.0009 |      0.026  |   0.16  |   0.438 |    0.194 |      0.248 |
| main     | maize   | random   | truncation     |    1350 |       3 | 0.38   |   0.285  |    0.556 |   0.22   |      0.124  |      0.395  |   0.16  |   0.626 |    0     |      0.38  |
| main     | maize   | shift    | cs_clip_pev    |    1350 |      39 | 0.294  |   0.176  |    0.411 |   0.133  |      0.0145 |      0.249  |   0.161 |   0.364 |    0.462 |      0.569 |
| main     | maize   | shift    | cs_clip_raw    |    1350 |      39 | 0.294  |   0.176  |    0.411 |   0.133  |      0.0149 |      0.249  |   0.161 |   0.36  |    0.468 |      0.572 |
| main     | maize   | shift    | cs_clip_raw_gc |    1350 |      39 | 0.173  |   0.0781 |    0.273 |   0.0123 |     -0.0778 |      0.115  |   0.161 |   0.216 |    0.615 |      0.48  |
| main     | maize   | shift    | truncation     |    1350 |      39 | 0.598  |   0.502  |    0.689 |   0.437  |      0.355  |      0.517  |   0.161 |   0.541 |    0     |      0.598 |
| main     | soynam  | random   | cs_clip_pev    |    1750 |       4 | 0.143  |   0.0474 |    0.23  |  -0.0167 |     -0.114  |      0.0737 |   0.159 |   0.1   |    0.479 |      0.218 |
| main     | soynam  | random   | cs_clip_raw    |    1750 |       4 | 0.164  |   0.097  |    0.23  |   0.0041 |     -0.0656 |      0.0737 |   0.159 |   0.1   |    0.458 |      0.343 |
| main     | soynam  | random   | truncation     |    1750 |       4 | 0.55   |   0.474  |    0.681 |   0.391  |      0.317  |      0.519  |   0.159 |   0.45  |    0     |      0.55  |
| main     | soynam  | shift    | cs_clip_pev    |    1750 |      60 | 0.233  |   0.171  |    0.3   |   0.0731 |      0.0122 |      0.141  |   0.16  |   0.143 |    0.442 |      0.449 |
| main     | soynam  | shift    | cs_clip_raw    |    1750 |      60 | 0.23   |   0.17   |    0.297 |   0.0701 |      0.0079 |      0.136  |   0.16  |   0.145 |    0.442 |      0.442 |
| main     | soynam  | shift    | cs_clip_raw_gc |    1750 |      60 | 0.175  |   0.121  |    0.229 |   0.0151 |     -0.0385 |      0.0696 |   0.16  |   0.112 |    0.533 |      0.39  |
| main     | soynam  | shift    | truncation     |    1750 |      60 | 0.6    |   0.56   |    0.634 |   0.44   |      0.405  |      0.47   |   0.16  |   0.459 |    0     |      0.6   |

Table: Table S18. Calibration-size experiment (conformal selection, raw scores): paired differences d_x = x(larger design) − x(smaller design) for the same panel, trait and held-out group, with 95% bootstrap intervals (_lo, _hi) clustered on held-out groups; random-split rows rest on three or four clusters and are imprecise.

| panel   | regime   | smaller   | larger   |   units |   d_fdr |   d_fdr_lo |   d_fdr_hi |   d_power |   d_power_lo |   d_power_hi |   d_p_none |   d_p_none_lo |   d_p_none_hi |
|:--------|:---------|:----------|:---------|--------:|--------:|-----------:|-----------:|----------:|-------------:|-------------:|-----------:|--------------:|--------------:|
| maize   | shift    | ncal100   | main     |      39 |  0.0674 |     0.0087 |     0.128  |   -0.0026 |      -0.0362 |       0.029  |    -0.105  |        -0.179 |       -0.0278 |
| maize   | random   | ncal100   | main     |       3 | -0.0054 |    -0.145  |     0.12   |    0.0026 |      -0.118  |       0.114  |    -0.194  |        -0.333 |        0      |
| soynam  | shift    | ncal100   | main     |      60 |  0.0281 |    -0.0262 |     0.079  |    0.0135 |      -0.0119 |       0.04   |    -0.164  |        -0.243 |       -0.0806 |
| soynam  | random   | ncal100   | main     |       4 |  0.0949 |     0.0819 |     0.108  |    0.035  |       0.0079 |       0.062  |    -0.375  |        -0.583 |       -0.208  |
| maize   | shift    | ncal300   | main     |      39 |  0.0413 |     0.0018 |     0.0991 |   -0.0061 |      -0.0326 |       0.0258 |    -0.0278 |        -0.113 |        0.0406 |
| maize   | random   | ncal300   | main     |       3 |  0.0908 |     0.0673 |     0.12   |    0.0796 |       0.0157 |       0.173  |    -0.25   |        -0.5   |        0      |
| soynam  | shift    | ncal300   | main     |      60 |  0.008  |    -0.0385 |     0.0563 |    0.0157 |      -0.0057 |       0.0354 |    -0.0639 |        -0.138 |        0.0125 |
| soynam  | random   | ncal300   | main     |       4 | -0.0342 |    -0.185  |     0.0812 |   -0.0214 |      -0.0828 |       0.0298 |     0      |        -0.25  |        0.25   |
| maize   | shift    | ncal100   | ncal300  |      39 |  0.0262 |    -0.0162 |     0.0684 |    0.0035 |      -0.0254 |       0.0348 |    -0.0769 |        -0.162 |        0.0002 |
| maize   | random   | ncal100   | ncal300  |       3 | -0.0962 |    -0.212  |     0      |   -0.077  |      -0.134  |      -0.0385 |     0.0556 |         0     |        0.167  |
| soynam  | shift    | ncal100   | ncal300  |      60 |  0.0201 |    -0.0399 |     0.0837 |   -0.0022 |      -0.0299 |       0.0273 |    -0.1    |        -0.178 |       -0.0278 |
| soynam  | random   | ncal100   | ncal300  |       4 |  0.129  |     0.0235 |     0.272  |    0.0563 |       0.0214 |       0.0912 |    -0.375  |        -0.458 |       -0.333  |

Table: Table S19. Post hoc paired effects of remedies relative to plain conformal selection under held-out groups, by panel size class.

| Panel class                  | Comparison                        | Metric   |   Units | Difference [95% CI]     |
|:-----------------------------|:----------------------------------|:---------|--------:|:------------------------|
| large (median n_cal >= 1000) | cs_clip_raw_gc minus cs_clip_raw  | fdr      |      99 | -0.081 [-0.130, -0.035] |
| large (median n_cal >= 1000) | cs_clip_raw_gc minus cs_clip_raw  | power    |      99 | -0.077 [-0.120, -0.040] |
| small (median n_cal < 250)   | cs_clip_raw_gc minus cs_clip_raw  | fdr      |     135 | +0.077 [+0.043, +0.113] |
| small (median n_cal < 250)   | cs_clip_raw_gc minus cs_clip_raw  | power    |     135 | +0.035 [-0.012, +0.077] |
| all panels                   | cs_clip_raw_gc minus cs_clip_raw  | fdr      |     234 | +0.010 [-0.026, +0.045] |
| all panels                   | cs_clip_raw_gc minus cs_clip_raw  | power    |     234 | -0.013 [-0.049, +0.019] |
| large (median n_cal >= 1000) | cs_clip_raw_w minus cs_clip_raw   | fdr      |      99 | -0.145 [-0.216, -0.082] |
| large (median n_cal >= 1000) | cs_clip_raw_w minus cs_clip_raw   | power    |      99 | -0.147 [-0.230, -0.078] |
| small (median n_cal < 250)   | cs_clip_raw_w minus cs_clip_raw   | fdr      |     135 | -0.103 [-0.139, -0.068] |
| small (median n_cal < 250)   | cs_clip_raw_w minus cs_clip_raw   | power    |     135 | -0.163 [-0.242, -0.097] |
| all panels                   | cs_clip_raw_w minus cs_clip_raw   | fdr      |     234 | -0.120 [-0.158, -0.086] |
| all panels                   | cs_clip_raw_w minus cs_clip_raw   | power    |     234 | -0.156 [-0.213, -0.106] |
| large (median n_cal >= 1000) | cs_clip_pev minus cs_clip_raw     | fdr      |      99 | +0.002 [-0.000, +0.004] |
| large (median n_cal >= 1000) | cs_clip_pev minus cs_clip_raw     | power    |      99 | +0.000 [-0.002, +0.003] |
| small (median n_cal < 250)   | cs_clip_pev minus cs_clip_raw     | fdr      |     135 | +0.006 [+0.002, +0.011] |
| small (median n_cal < 250)   | cs_clip_pev minus cs_clip_raw     | power    |     135 | +0.009 [+0.003, +0.017] |
| all panels                   | cs_clip_pev minus cs_clip_raw     | fdr      |     234 | +0.004 [+0.001, +0.007] |
| all panels                   | cs_clip_pev minus cs_clip_raw     | power    |     234 | +0.005 [+0.002, +0.010] |
| large (median n_cal >= 1000) | cs_clip_learned minus cs_clip_raw | fdr      |      99 | +0.016 [-0.010, +0.049] |
| large (median n_cal >= 1000) | cs_clip_learned minus cs_clip_raw | power    |      99 | +0.036 [+0.011, +0.068] |
| small (median n_cal < 250)   | cs_clip_learned minus cs_clip_raw | fdr      |     135 | +0.065 [+0.037, +0.095] |
| small (median n_cal < 250)   | cs_clip_learned minus cs_clip_raw | power    |     135 | +0.075 [+0.041, +0.112] |
| all panels                   | cs_clip_learned minus cs_clip_raw | fdr      |     234 | +0.044 [+0.023, +0.067] |
| all panels                   | cs_clip_learned minus cs_clip_raw | power    |     234 | +0.058 [+0.035, +0.084] |

Table: Table S20. Computational cost by panel (median seconds per task).

| Panel   |   n_train |   GBLUP fit (s) |   PEV (s) |   Learned scale (s) |   XGBoost fit (s) |   MLP fit (s) |   All selection rules (s) |   Task total (s) |
|:--------|----------:|----------------:|----------:|--------------------:|------------------:|--------------:|--------------------------:|-----------------:|
| bean    |       216 |           0.008 |     0.001 |               0.07  |             0.708 |         0.267 |                     0.078 |            1.23  |
| lentil  |       158 |           0.005 |     0     |               0.057 |             0.61  |         0.239 |                     0.07  |            1.02  |
| maize   |      2500 |           2.61  |     0.278 |               0.493 |            10.1   |         3.82  |                     0.086 |           20.1   |
| pine    |       428 |           0.048 |     0.007 |               0.197 |             2.58  |         0.802 |                     0.151 |            3.97  |
| rice    |       169 |           0.005 |     0     |               0.057 |             0.244 |         0.231 |                     0.07  |            0.644 |
| soybean |       169 |           0.004 |     0     |               0.057 |             0.226 |         0.194 |                     0.069 |            0.593 |
| soynam  |      3250 |           4.63  |     0.507 |               0.65  |            14.6   |         5.34  |                     0.089 |           29.6   |
| wheat   |       181 |           0.006 |     0     |               0.085 |             0.464 |         0.308 |                     0.099 |            1.01  |

Table: Table S21. Leakage audit: duplicate-genotype groups, role disjointness and benchmark provenance by panel.

| Panel   | Scheme   |   Tasks |   n_train |   n_cal |   n_test |   Duplicate-genotype groups |   Lines in multi-line groups |
|:--------|:---------|--------:|----------:|--------:|---------:|----------------------------:|-----------------------------:|
| bean    | cluster  |     200 |       229 |     123 |       60 |                         444 |                            0 |
| bean    | random   |     150 |       216 |     117 |       60 |                         444 |                            0 |
| lentil  | cluster  |     200 |       177 |      95 |       52 |                         303 |                           40 |
| lentil  | random   |     150 |       158 |      85 |       60 |                         303 |                           40 |
| maize   | cluster  |      60 |      2440 |    1310 |       60 |                        4408 |                           23 |
| maize   | random   |      36 |      2160 |    1160 |       60 |                        4408 |                           23 |
| maize   | tester   |      96 |      2660 |    1430 |       60 |                        4408 |                           23 |
| pine    | cluster  |     200 |       445 |     240 |       60 |                         926 |                            0 |
| pine    | random   |     150 |       420 |     226 |       60 |                         926 |                            0 |
| rice    | cluster  |     200 |       176 |      94 |       60 |                         352 |                            0 |
| rice    | random   |     150 |       166 |      90 |       60 |                         352 |                            0 |
| soybean | cluster  |      80 |       183 |      98 |       60 |                         293 |                           74 |
| soybean | random   |      60 |       169 |      91 |       60 |                         293 |                           74 |
| soynam  | cluster  |      80 |      2610 |    1410 |       60 |                        5142 |                            2 |
| soynam  | family   |     160 |      3250 |    1750 |       60 |                        5142 |                            2 |
| soynam  | random   |      48 |      2510 |    1350 |       60 |                        5142 |                            2 |
| wheat   | cluster  |     200 |       185 |     100 |       60 |                         369 |                            4 |
| wheat   | random   |     150 |       181 |      97 |       60 |                         369 |                            4 |

Table: Table S22. Protocol and hyper-parameters (fixed in advance).

| Setting                                   | Value                                                                                                                                |
|:------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------------------|
| Seed                                      | 20261209                                                                                                                             |
| Nominal FDR levels                        | [0.05, 0.1, 0.2, 0.3]                                                                                                                |
| Benchmark quantiles q                     | [0.7, 0.8, 0.9]                                                                                                                      |
| Primary operating point (alpha, q)        | (0.2, 0.8)                                                                                                                           |
| Calibration fraction of the non-test pool | 0.35                                                                                                                                 |
| Random-split test fraction                | 0.25                                                                                                                                 |
| Test-set cap m                            | 60                                                                                                                                   |
| k-means clusters (label-free)             | 5                                                                                                                                    |
| Duplicate-genotype correlation threshold  | 0.98                                                                                                                                 |
| Weight clipping range                     | [0.05, 20.0]                                                                                                                         |
| Targeted-calibration budgets              | [10, 25]                                                                                                                             |
| XGBoost                                   | {'n_estimators': 300, 'max_depth': 3, 'learning_rate': 0.05, 'subsample': 0.8, 'colsample_bytree': 0.5, 'early_stopping_rounds': 25} |
| MLP                                       | {'hidden': [256, 64], 'dropout': 0.2, 'weight_decay': 0.01, 'lr': 0.001, 'max_epochs': 150, 'patience': 15, 'batch_size': 64}        |
| Bootstrap resamples                       | 5000                                                                                                                                 |
| Replicates (random)                       | {'default': 30, 'maize': 12, 'soynam': 12}                                                                                           |
| Replicates (held-out group)               | {'default': 8, 'maize': 4, 'soynam': 4}                                                                                              |

Table: Table S23. Paired comparisons for the exploratory cross-fitted rule (exploratory, uncorrected).

| Comparison                           |   Units | Mean difference         | Wilcoxon p (uncorrected)   |
|:-------------------------------------|--------:|:------------------------|:---------------------------|
| xcs_raw vs scs_raw [fdr, random]     |      27 | -0.018 [-0.052, 0.013]  | 0.052                      |
| xcs_raw vs scs_raw [power, random]   |      27 | -0.013 [-0.034, 0.006]  | 0.058                      |
| xcs_raw vs scs_raw [p_none, random]  |      27 | -0.041 [-0.120, 0.044]  | 0.078                      |
| xcs_raw vs scs_raw [fdr, shift]      |     135 | -0.032 [-0.058, -0.011] | <0.001                     |
| xcs_raw vs scs_raw [power, shift]    |     130 | -0.027 [-0.049, -0.008] | <0.001                     |
| xcs_raw vs scs_raw [p_none, shift]   |     135 | 0.027 [-0.025, 0.075]   | 0.135                      |
| xcs_pev vs scs_pev [fdr, random]     |      27 | -0.022 [-0.054, 0.006]  | 0.065                      |
| xcs_pev vs scs_pev [power, random]   |      27 | -0.014 [-0.037, 0.007]  | 0.077                      |
| xcs_pev vs scs_pev [p_none, random]  |      27 | -0.032 [-0.115, 0.058]  | 0.269                      |
| xcs_pev vs scs_pev [fdr, shift]      |     135 | -0.035 [-0.060, -0.014] | <0.001                     |
| xcs_pev vs scs_pev [power, shift]    |     130 | -0.031 [-0.056, -0.010] | <0.001                     |
| xcs_pev vs scs_pev [p_none, shift]   |     135 | 0.034 [-0.019, 0.082]   | 0.055                      |
| xcs_pev vs xcs_raw [fdr, random]     |      27 | 0.001 [-0.006, 0.006]   | 0.653                      |
| xcs_pev vs xcs_raw [power, random]   |      27 | 0.001 [-0.004, 0.005]   | 0.629                      |
| xcs_pev vs xcs_raw [p_none, random]  |      27 | -0.004 [-0.019, 0.014]  | 0.521                      |
| xcs_pev vs xcs_raw [fdr, shift]      |     135 | 0.003 [-0.003, 0.008]   | 0.025                      |
| xcs_pev vs xcs_raw [power, shift]    |     130 | 0.004 [-0.000, 0.010]   | 0.016                      |
| xcs_pev vs xcs_raw [p_none, shift]   |     135 | 0.001 [-0.013, 0.011]   | 0.796                      |
| FDR - alpha(1-pi1): xcs_raw [random] |      27 | -0.072 [-0.117, -0.026] | <0.001                     |
| FDR - alpha(1-pi1): xcs_raw [shift]  |     135 | -0.088 [-0.129, -0.047] | <0.001                     |
| FDR - alpha(1-pi1): xcs_pev [random] |      27 | -0.071 [-0.116, -0.026] | <0.001                     |
| FDR - alpha(1-pi1): xcs_pev [shift]  |     135 | -0.085 [-0.126, -0.044] | <0.001                     |

Table: Table S24. Design robustness: calibration fraction, candidate cap and duplicate-correlation threshold.

| Design                          | Regime   | Method                                         |   Units |   FDR |   Power |   P(no selection) |   Bound alpha(1-pi1) |
|:--------------------------------|:---------|:-----------------------------------------------|--------:|------:|--------:|------------------:|---------------------:|
| main (cal 0.35, m 60, dup 0.98) | random   | Gaussian plug-in, PEV-shaped                   |      17 | 0.092 |   0.145 |             0.569 |                0.159 |
| main (cal 0.35, m 60, dup 0.98) | random   | Conformal selection, learned scale             |      17 | 0.118 |   0.16  |             0.639 |                0.159 |
| main (cal 0.35, m 60, dup 0.98) | random   | Conformal selection, PEV-normalised (proposed) |      17 | 0.121 |   0.162 |             0.625 |                0.159 |
| main (cal 0.35, m 60, dup 0.98) | random   | Conformal selection, raw                       |      17 | 0.118 |   0.161 |             0.633 |                0.159 |
| main (cal 0.35, m 60, dup 0.98) | random   | Truncation selection (top 1-q)                 |      17 | 0.524 |   0.481 |             0     |                0.159 |
| main (cal 0.35, m 60, dup 0.98) | random   | Clipped conformal p <= alpha (no BH), raw      |      17 | 0.609 |   0.649 |             0     |                0.159 |
| main (cal 0.35, m 60, dup 0.98) | shift    | Gaussian plug-in, PEV-shaped                   |      85 | 0.022 |   0.043 |             0.843 |                0.158 |
| main (cal 0.35, m 60, dup 0.98) | shift    | Conformal selection, learned scale             |      85 | 0.161 |   0.227 |             0.707 |                0.158 |
| main (cal 0.35, m 60, dup 0.98) | shift    | Conformal selection, PEV-normalised (proposed) |      85 | 0.096 |   0.158 |             0.769 |                0.158 |
| main (cal 0.35, m 60, dup 0.98) | shift    | Conformal selection, raw                       |      85 | 0.093 |   0.154 |             0.769 |                0.158 |
| main (cal 0.35, m 60, dup 0.98) | shift    | Truncation selection (top 1-q)                 |      85 | 0.639 |   0.389 |             0     |                0.158 |
| main (cal 0.35, m 60, dup 0.98) | shift    | Clipped conformal p <= alpha (no BH), raw      |      85 | 0.527 |   0.446 |             0.182 |                0.158 |
| cal_frac 0.20                   | random   | Gaussian plug-in, PEV-shaped                   |      17 | 0.121 |   0.168 |             0.524 |                0.159 |
| cal_frac 0.20                   | random   | Conformal selection, learned scale             |      17 | 0.14  |   0.193 |             0.606 |                0.159 |
| cal_frac 0.20                   | random   | Conformal selection, PEV-normalised (proposed) |      17 | 0.13  |   0.184 |             0.629 |                0.159 |
| cal_frac 0.20                   | random   | Conformal selection, raw                       |      17 | 0.134 |   0.185 |             0.629 |                0.159 |
| cal_frac 0.20                   | random   | Truncation selection (top 1-q)                 |      17 | 0.514 |   0.49  |             0     |                0.159 |
| cal_frac 0.20                   | random   | Clipped conformal p <= alpha (no BH), raw      |      17 | 0.6   |   0.654 |             0     |                0.159 |
| cal_frac 0.20                   | shift    | Gaussian plug-in, PEV-shaped                   |      85 | 0.023 |   0.051 |             0.832 |                0.158 |
| cal_frac 0.20                   | shift    | Conformal selection, learned scale             |      85 | 0.165 |   0.232 |             0.7   |                0.158 |
| cal_frac 0.20                   | shift    | Conformal selection, PEV-normalised (proposed) |      85 | 0.087 |   0.151 |             0.788 |                0.158 |
| cal_frac 0.20                   | shift    | Conformal selection, raw                       |      85 | 0.084 |   0.15  |             0.788 |                0.158 |
| cal_frac 0.20                   | shift    | Truncation selection (top 1-q)                 |      85 | 0.625 |   0.394 |             0     |                0.158 |
| cal_frac 0.20                   | shift    | Clipped conformal p <= alpha (no BH), raw      |      85 | 0.516 |   0.454 |             0.171 |                0.158 |
| cal_frac 0.50                   | random   | Gaussian plug-in, PEV-shaped                   |      17 | 0.094 |   0.136 |             0.582 |                0.159 |
| cal_frac 0.50                   | random   | Conformal selection, learned scale             |      17 | 0.127 |   0.164 |             0.582 |                0.159 |
| cal_frac 0.50                   | random   | Conformal selection, PEV-normalised (proposed) |      17 | 0.138 |   0.165 |             0.559 |                0.159 |
| cal_frac 0.50                   | random   | Conformal selection, raw                       |      17 | 0.149 |   0.166 |             0.553 |                0.159 |
| cal_frac 0.50                   | random   | Truncation selection (top 1-q)                 |      17 | 0.527 |   0.467 |             0     |                0.159 |
| cal_frac 0.50                   | random   | Clipped conformal p <= alpha (no BH), raw      |      17 | 0.607 |   0.639 |             0     |                0.159 |
| cal_frac 0.50                   | shift    | Gaussian plug-in, PEV-shaped                   |      85 | 0.019 |   0.042 |             0.859 |                0.158 |
| cal_frac 0.50                   | shift    | Conformal selection, learned scale             |      85 | 0.164 |   0.228 |             0.697 |                0.158 |
| cal_frac 0.50                   | shift    | Conformal selection, PEV-normalised (proposed) |      85 | 0.087 |   0.144 |             0.776 |                0.158 |
| cal_frac 0.50                   | shift    | Conformal selection, raw                       |      85 | 0.08  |   0.133 |             0.788 |                0.158 |
| cal_frac 0.50                   | shift    | Truncation selection (top 1-q)                 |      85 | 0.644 |   0.375 |             0     |                0.158 |
| cal_frac 0.50                   | shift    | Clipped conformal p <= alpha (no BH), raw      |      85 | 0.533 |   0.44  |             0.179 |                0.158 |
| m_cap 30                        | random   | Gaussian plug-in, PEV-shaped                   |      17 | 0.064 |   0.125 |             0.676 |                0.159 |
| m_cap 30                        | random   | Conformal selection, learned scale             |      17 | 0.138 |   0.172 |             0.641 |                0.159 |
| m_cap 30                        | random   | Conformal selection, PEV-normalised (proposed) |      17 | 0.152 |   0.181 |             0.594 |                0.159 |
| m_cap 30                        | random   | Conformal selection, raw                       |      17 | 0.142 |   0.18  |             0.6   |                0.159 |
| m_cap 30                        | random   | Truncation selection (top 1-q)                 |      17 | 0.531 |   0.469 |             0     |                0.159 |
| m_cap 30                        | random   | Clipped conformal p <= alpha (no BH), raw      |      17 | 0.619 |   0.644 |             0     |                0.159 |
| m_cap 30                        | shift    | Gaussian plug-in, PEV-shaped                   |      85 | 0.015 |   0.043 |             0.891 |                0.158 |
| m_cap 30                        | shift    | Conformal selection, learned scale             |      85 | 0.15  |   0.22  |             0.724 |                0.158 |
| m_cap 30                        | shift    | Conformal selection, PEV-normalised (proposed) |      85 | 0.084 |   0.152 |             0.794 |                0.158 |
| m_cap 30                        | shift    | Conformal selection, raw                       |      85 | 0.086 |   0.148 |             0.788 |                0.158 |
| m_cap 30                        | shift    | Truncation selection (top 1-q)                 |      85 | 0.635 |   0.383 |             0     |                0.158 |
| m_cap 30                        | shift    | Clipped conformal p <= alpha (no BH), raw      |      85 | 0.494 |   0.448 |             0.224 |                0.158 |
| m_cap 120                       | random   | Gaussian plug-in, PEV-shaped                   |      17 | 0.097 |   0.158 |             0.524 |                0.16  |
| m_cap 120                       | random   | Conformal selection, learned scale             |      17 | 0.11  |   0.158 |             0.635 |                0.16  |
| m_cap 120                       | random   | Conformal selection, PEV-normalised (proposed) |      17 | 0.13  |   0.161 |             0.588 |                0.16  |
| m_cap 120                       | random   | Conformal selection, raw                       |      17 | 0.135 |   0.161 |             0.588 |                0.16  |
| m_cap 120                       | random   | Truncation selection (top 1-q)                 |      17 | 0.525 |   0.478 |             0     |                0.16  |
| m_cap 120                       | random   | Clipped conformal p <= alpha (no BH), raw      |      17 | 0.619 |   0.647 |             0     |                0.16  |
| m_cap 120                       | shift    | Gaussian plug-in, PEV-shaped                   |      85 | 0.026 |   0.046 |             0.835 |                0.159 |
| m_cap 120                       | shift    | Conformal selection, learned scale             |      85 | 0.154 |   0.216 |             0.709 |                0.159 |
| m_cap 120                       | shift    | Conformal selection, PEV-normalised (proposed) |      85 | 0.075 |   0.14  |             0.803 |                0.159 |
| m_cap 120                       | shift    | Conformal selection, raw                       |      85 | 0.075 |   0.135 |             0.8   |                0.159 |
| m_cap 120                       | shift    | Truncation selection (top 1-q)                 |      85 | 0.637 |   0.388 |             0     |                0.159 |
| m_cap 120                       | shift    | Clipped conformal p <= alpha (no BH), raw      |      85 | 0.528 |   0.442 |             0.176 |                0.159 |
| dup threshold 0.95              | random   | Gaussian plug-in, PEV-shaped                   |      17 | 0.096 |   0.143 |             0.588 |                0.16  |
| dup threshold 0.95              | random   | Conformal selection, learned scale             |      17 | 0.109 |   0.142 |             0.688 |                0.16  |
| dup threshold 0.95              | random   | Conformal selection, PEV-normalised (proposed) |      17 | 0.12  |   0.162 |             0.635 |                0.16  |
| dup threshold 0.95              | random   | Conformal selection, raw                       |      17 | 0.115 |   0.157 |             0.653 |                0.16  |
| dup threshold 0.95              | random   | Truncation selection (top 1-q)                 |      17 | 0.531 |   0.478 |             0     |                0.16  |
| dup threshold 0.95              | random   | Clipped conformal p <= alpha (no BH), raw      |      17 | 0.615 |   0.647 |             0     |                0.16  |
| dup threshold 0.95              | shift    | Gaussian plug-in, PEV-shaped                   |      85 | 0.022 |   0.048 |             0.847 |                0.158 |
| dup threshold 0.95              | shift    | Conformal selection, learned scale             |      85 | 0.154 |   0.225 |             0.709 |                0.158 |
| dup threshold 0.95              | shift    | Conformal selection, PEV-normalised (proposed) |      85 | 0.084 |   0.148 |             0.779 |                0.158 |
| dup threshold 0.95              | shift    | Conformal selection, raw                       |      85 | 0.083 |   0.144 |             0.776 |                0.158 |
| dup threshold 0.95              | shift    | Truncation selection (top 1-q)                 |      85 | 0.636 |   0.379 |             0     |                0.158 |
| dup threshold 0.95              | shift    | Clipped conformal p <= alpha (no BH), raw      |      85 | 0.54  |   0.447 |             0.162 |                0.158 |

## Supplementary Figures

![Figure S1. Genomic principal-component maps of the panels with the held-out groups.](/home/user/b_2/Target_Journal_Submission/figures/fig02_datasets_pcs.png){width=100%}

![Figure S2. FDR–power trade-off of the selection rules.](/home/user/b_2/Target_Journal_Submission/figures/fig04_fdr_power_tradeoff.png){width=100%}

![Figure S3. FDR and power as a function of the nominal level α.](/home/user/b_2/Target_Journal_Submission/figures/fig05_fdr_power_vs_alpha.png){width=100%}

![Figure S4. Computational cost of the pipeline components.](/home/user/b_2/Target_Journal_Submission/figures/fig11_computational_cost.png){width=100%}

![Figure S5. Ranking quality of the scores (pooled ROC and precision–recall curves).](/home/user/b_2/Target_Journal_Submission/figures/fig13_roc_pr_pooled.png){width=100%}

![Figure S6. Confusion matrices of advancement decisions.](/home/user/b_2/Target_Journal_Submission/figures/fig14_confusion.png){width=100%}

![Figure S7. FDR by panel for truncation selection and conformal selection.](/home/user/b_2/Target_Journal_Submission/figures/fig08_per_panel_fdr.png){width=100%}

![Figure S8. Probability of an empty advancement list by panel and regime.](/home/user/b_2/Target_Journal_Submission/figures/fig15_no_selection_rate.png){width=100%}

![Figure S9. Training and validation loss of the neural network (one split per panel).](/home/user/b_2/Target_Journal_Submission/supplementary/figS1_mlp_training_curves.png){width=100%}
