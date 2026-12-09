# S2. Literature matrix, prior-art defence and gap statement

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

## Gap statement
1. Generic validity of split-conformal intervals for genomic prediction has been shown on *simulated* data in the target journal (Kumar et al., 2026). We do **not** claim that.
2. Conformal selection with FDR control (Jin & Candès) is generic; weighted versions need density ratios. We found no study that stress-tests it on *real* multi-species crop panels under *genomic relatedness shift* with measured FDP/power, nor one that normalises conformity scores by the BLUP prediction-error variance (a quantitative-genetics reliability) — **but absence in our searches is not proof**.
3. The testable scientific question is therefore empirical: (a) how large is the FDR violation under realistic shift, (b) does PEV normalisation help (pre-registered hypothesis H3), (c) which cheap remedies (group-aware calibration, weighting, targeted labels) work, and (d) what is the price in power / "no selection" events.

## Risks for novelty (stated openly)
* **Moderate** incremental risk relative to Kumar et al. (2026) and to the generic Jin & Candès framework; the contribution is an empirical stress test plus a domain-specific normaliser and remedies — not a new inference theory.
* If H3 is rejected (PEV normalisation does not help), the paper is a **negative-result / benchmarking** paper and is written that way.
