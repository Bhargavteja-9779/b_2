### T1_dataset_summary. Genotype-phenotype panels analysed

| Panel   | Species                          |   Genotyped lines (n) |   Markers (GRM) |   Markers (ML) |   Traits analysed | Held-out-group schemes   |   Tasks (GBLUP) |   Median n_train |   Median n_cal |   Median n_test | Source                                               |
|:--------|:---------------------------------|----------------------:|----------------:|---------------:|------------------:|:-------------------------|----------------:|-----------------:|---------------:|----------------:|:-----------------------------------------------------|
| bean    | Phaseolus vulgaris (common bean) |                   444 |           16690 |           1855 |                 5 | cluster                  |             350 |              216 |            117 |              60 | EasyGeSe (Zenodo 10.5281/zenodo.15348871, CC-BY-4.0) |
| lentil  | Lens culinaris (lentil)          |                   324 |           23590 |           1966 |                 5 | cluster                  |             350 |              158 |             85 |              60 | EasyGeSe (Zenodo 10.5281/zenodo.15348871, CC-BY-4.0) |
| rice    | Oryza sativa (rice)              |                   352 |           27174 |           1941 |                 5 | cluster                  |             350 |              169 |             91 |              60 | EasyGeSe (Zenodo 10.5281/zenodo.15348871, CC-BY-4.0) |
| soybean | Glycine max (soybean)            |                   346 |           20526 |           1866 |                 2 | cluster                  |             140 |              169 |             94 |              60 | EasyGeSe (Zenodo 10.5281/zenodo.15348871, CC-BY-4.0) |
| wheat   | Triticum aestivum (wheat)        |                   371 |           12546 |            483 |                 5 | cluster                  |             350 |              181 |             97 |              60 | EasyGeSe (Zenodo 10.5281/zenodo.15348871, CC-BY-4.0) |
| pine    | Pinus taeda (loblolly pine)      |                   926 |            4424 |           1475 |                 5 | cluster                  |             350 |              428 |            230 |              60 | EasyGeSe (Zenodo 10.5281/zenodo.15348871, CC-BY-4.0) |

### T2_main_results_gblup. Selection of lines above the training-set 80th percentile; GBLUP; nominal FDR alpha = 0.2

| Regime                           | Method                                         |   Units | FDR [95% CI]         | Power [95% CI]       |   Mean no. selected |   P(no selection) | FDR given >=1 selection   |   Units with FDR > alpha |   Guarantee bound alpha(1-pi1) |
|:---------------------------------|:-----------------------------------------------|--------:|:---------------------|:---------------------|--------------------:|------------------:|:--------------------------|-------------------------:|-------------------------------:|
| Exchangeable (random split)      | Truncation selection (top 1-q)                 |      27 | 0.511 [0.414, 0.614] | 0.497 [0.384, 0.603] |                12   |              0    |                           |                     1    |                          0.159 |
| Covariate shift (held-out group) | Truncation selection (top 1-q)                 |     135 | 0.630 [0.563, 0.700] | 0.403 [0.337, 0.468] |                11.1 |              0    |                           |                     0.92 |                          0.159 |
| Exchangeable (random split)      | Threshold on prediction (mu > c)               |      27 | 0.294 [0.234, 0.354] | 0.285 [0.109, 0.454] |                 5.3 |              0.22 |                           |                     0.85 |                          0.159 |
| Covariate shift (held-out group) | Threshold on prediction (mu > c)               |     135 | 0.185 [0.130, 0.241] | 0.151 [0.078, 0.220] |                 4.3 |              0.54 |                           |                     0.4  |                          0.159 |
| Exchangeable (random split)      | Gaussian plug-in, homoscedastic                |      27 | 0.083 [0.018, 0.149] | 0.131 [0.015, 0.257] |                 2   |              0.6  |                           |                     0.22 |                          0.159 |
| Covariate shift (held-out group) | Gaussian plug-in, homoscedastic                |     135 | 0.030 [0.011, 0.050] | 0.040 [0.009, 0.077] |                 1.2 |              0.85 |                           |                     0.03 |                          0.159 |
| Exchangeable (random split)      | Gaussian plug-in, PEV-shaped                   |      27 | 0.085 [0.024, 0.149] | 0.132 [0.015, 0.259] |                 2.1 |              0.59 |                           |                     0.19 |                          0.159 |
| Covariate shift (held-out group) | Gaussian plug-in, PEV-shaped                   |     135 | 0.027 [0.009, 0.048] | 0.035 [0.007, 0.069] |                 1.1 |              0.86 |                           |                     0.04 |                          0.159 |
| Exchangeable (random split)      | Lower-conformal-bound rule (no BH), raw        |      27 | 0.072 [0.027, 0.118] | 0.093 [0.010, 0.186] |                 1.4 |              0.58 |                           |                     0.04 |                          0.159 |
| Covariate shift (held-out group) | Lower-conformal-bound rule (no BH), raw        |     135 | 0.031 [0.013, 0.051] | 0.028 [0.008, 0.051] |                 0.8 |              0.84 |                           |                     0.04 |                          0.159 |
| Exchangeable (random split)      | Clipped conformal p <= alpha (no BH), raw      |      27 | 0.601 [0.555, 0.654] | 0.667 [0.522, 0.803] |                20   |              0    |                           |                     1    |                          0.159 |
| Covariate shift (held-out group) | Clipped conformal p <= alpha (no BH), raw      |     135 | 0.521 [0.431, 0.599] | 0.478 [0.378, 0.566] |                17   |              0.16 |                           |                     0.89 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, raw                       |      27 | 0.109 [0.071, 0.148] | 0.159 [0.051, 0.269] |                 3.1 |              0.65 |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, raw                       |     135 | 0.103 [0.062, 0.145] | 0.163 [0.094, 0.234] |                 6.7 |              0.76 |                           |                     0.23 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, PEV-normalised (proposed) |      27 | 0.113 [0.073, 0.153] | 0.160 [0.048, 0.273] |                 3.1 |              0.64 |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, PEV-normalised (proposed) |     135 | 0.108 [0.066, 0.152] | 0.172 [0.099, 0.247] |                 7.1 |              0.75 |                           |                     0.24 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, learned scale             |      27 | 0.110 [0.069, 0.158] | 0.157 [0.043, 0.273] |                 3   |              0.65 |                           |                     0.07 |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, learned scale             |     135 | 0.167 [0.102, 0.252] | 0.237 [0.139, 0.335] |                10.8 |              0.7  |                           |                     0.36 |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, raw                         |      27 | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.003] |                 0   |              1    |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, raw                         |     135 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |                 0   |              1    |                           |                     0    |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, PEV-normalised              |      27 | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.004] |                 0   |              1    |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, PEV-normalised              |     135 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |                 0   |              1    |                           |                     0    |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, learned scale               |      27 | 0.001 [0.000, 0.002] | 0.000 [0.000, 0.001] |                 0   |              1    |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, learned scale               |     135 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |                 0   |              1    |                           |                     0    |                          0.159 |

_FDR and power are means over units (panel x trait x held-out group; replicates averaged inside units); CIs are panel-clustered bootstrap percentile intervals._

### T3_primary_comparisons. Pre-specified primary comparisons (Holm over six)

| Comparison                                |   Units | Mean difference         |   Median difference |   Rank-biserial r | Wilcoxon p   | Holm-adjusted p   |
|:------------------------------------------|--------:|:------------------------|--------------------:|------------------:|:-------------|:------------------|
| C1 FDR(CS raw) - alpha, random            |      27 | -0.091 [-0.129, -0.052] |              -0.078 |             -1    | <0.001       | <0.001            |
| C2 FDR(CS raw) - alpha, shift             |     135 | -0.097 [-0.138, -0.055] |              -0.2   |             -0.64 | <0.001       | <0.001            |
| C3 FDR(CS PEV) vs FDR(CS raw), shift      |     135 | 0.006 [0.001, 0.012]    |               0     |              0.49 | 0.003        | 0.006             |
| C4 power(CS PEV) vs power(CS raw), random |      27 | 0.001 [-0.005, 0.006]   |               0     |              0.07 | 0.852        | 0.852             |
| C5 FDR(CS PEV) vs FDR(CS learned), shift  |     135 | -0.059 [-0.116, -0.016] |               0     |             -0.69 | <0.001       | <0.001            |
| C6 FDR(CS PEV) vs FDR(truncation), shift  |     135 | -0.521 [-0.614, -0.441] |              -0.615 |             -0.94 | <0.001       | <0.001            |

_Units are not independent (shared genotypes and traits); p-values are indicative, CIs are panel-clustered._

### T4_secondary_comparisons. Secondary comparisons (exploratory, not multiplicity-adjusted)

| Comparison                                     |   Units | Mean difference         |   Rank-biserial r | Wilcoxon p (uncorrected)   |
|:-----------------------------------------------|--------:|:------------------------|------------------:|:---------------------------|
| cs_res_pev vs cs_res_raw [fdr, random]         |      27 | 0.000 [0.000, 0.000]    |              0    | 1.000                      |
| cs_res_pev vs cs_res_raw [power, random]       |      27 | 0.000 [0.000, 0.000]    |              1    | 0.317                      |
| cs_res_pev vs cs_res_raw [fdr, shift]          |     135 | 0.000 [0.000, 0.000]    |              0    | 1.000                      |
| cs_res_pev vs cs_res_raw [power, shift]        |     130 | -0.000 [-0.000, 0.000]  |             -1    | 0.317                      |
| cs_clip_pev_w vs cs_clip_raw_w [fdr, random]   |      27 | 0.000 [-0.008, 0.007]   |              0.15 | 0.776                      |
| cs_clip_pev_w vs cs_clip_raw_w [power, random] |      27 | -0.000 [-0.006, 0.006]  |             -0.17 | 0.650                      |
| cs_clip_pev_w vs cs_clip_raw_w [fdr, shift]    |     135 | 0.000 [0.000, 0.000]    |              0    | 1.000                      |
| cs_clip_pev_w vs cs_clip_raw_w [power, shift]  |     130 | 0.000 [0.000, 0.000]    |              0    | 1.000                      |
| cs_clip_raw_w vs cs_clip_raw [fdr, random]     |      27 | -0.032 [-0.061, -0.009] |             -0.67 | 0.002                      |
| cs_clip_raw_w vs cs_clip_raw [power, random]   |      27 | -0.046 [-0.082, -0.019] |             -0.92 | <0.001                     |
| cs_clip_raw_w vs cs_clip_raw [fdr, shift]      |     135 | -0.103 [-0.145, -0.062] |             -1    | <0.001                     |
| cs_clip_raw_w vs cs_clip_raw [power, shift]    |     130 | -0.163 [-0.234, -0.094] |             -1    | <0.001                     |
| bayes_fdr_pev vs bayes_fdr_res [fdr, random]   |      27 | 0.002 [-0.006, 0.013]   |             -0.03 | 0.910                      |
| bayes_fdr_pev vs bayes_fdr_res [power, random] |      27 | 0.002 [-0.000, 0.004]   |              0.52 | 0.041                      |
| bayes_fdr_pev vs bayes_fdr_res [fdr, shift]    |     135 | -0.002 [-0.006, 0.001]  |             -0.5  | 0.063                      |
| bayes_fdr_pev vs bayes_fdr_res [power, shift]  |     130 | -0.005 [-0.011, 0.000]  |             -0.74 | 0.001                      |
| cs_clip_pev vs bayes_fdr_pev [fdr, random]     |      27 | 0.029 [-0.009, 0.072]   |              0.37 | 0.095                      |
| cs_clip_pev vs bayes_fdr_pev [power, random]   |      27 | 0.027 [0.002, 0.051]    |              0.57 | 0.009                      |
| cs_clip_pev vs bayes_fdr_pev [fdr, shift]      |     135 | 0.081 [0.038, 0.133]    |              0.84 | <0.001                     |
| cs_clip_pev vs bayes_fdr_pev [power, shift]    |     130 | 0.137 [0.075, 0.207]    |              0.88 | <0.001                     |

### T5_ablation. Ablation: score, p-value construction, weighting, calibration design and multiplicity control (GBLUP)

| Regime                           | Method                                         |   Units | FDR [95% CI]         | Power [95% CI]       |   Mean no. selected |   P(no selection) | FDR given >=1 selection   |   Units with FDR > alpha |   Guarantee bound alpha(1-pi1) |
|:---------------------------------|:-----------------------------------------------|--------:|:---------------------|:---------------------|--------------------:|------------------:|:--------------------------|-------------------------:|-------------------------------:|
| Exchangeable (random split)      | Conformal selection, raw                       |      27 | 0.109 [0.071, 0.148] | 0.159 [0.051, 0.269] |                 3.1 |              0.65 |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, raw                       |     135 | 0.103 [0.062, 0.145] | 0.163 [0.094, 0.234] |                 6.7 |              0.76 |                           |                     0.23 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, PEV-normalised (proposed) |      27 | 0.113 [0.073, 0.153] | 0.160 [0.048, 0.273] |                 3.1 |              0.64 |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, PEV-normalised (proposed) |     135 | 0.108 [0.066, 0.152] | 0.172 [0.099, 0.247] |                 7.1 |              0.75 |                           |                     0.24 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, learned scale             |      27 | 0.110 [0.069, 0.158] | 0.157 [0.043, 0.273] |                 3   |              0.65 |                           |                     0.07 |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, learned scale             |     135 | 0.167 [0.102, 0.252] | 0.237 [0.139, 0.335] |                10.8 |              0.7  |                           |                     0.36 |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, raw                         |      27 | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.003] |                 0   |              1    |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, raw                         |     135 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |                 0   |              1    |                           |                     0    |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, PEV-normalised              |      27 | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.004] |                 0   |              1    |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, PEV-normalised              |     135 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |                 0   |              1    |                           |                     0    |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, learned scale               |      27 | 0.001 [0.000, 0.002] | 0.000 [0.000, 0.001] |                 0   |              1    |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, learned scale               |     135 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |                 0   |              1    |                           |                     0    |                          0.159 |
| Exchangeable (random split)      | Weighted CS, raw                               |      27 | 0.077 [0.044, 0.111] | 0.113 [0.028, 0.207] |                 2.1 |              0.72 |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Weighted CS, raw                               |     135 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |                 0   |              1    |                           |                     0    |                          0.159 |
| Exchangeable (random split)      | Weighted CS, PEV-normalised                    |      27 | 0.077 [0.040, 0.116] | 0.113 [0.025, 0.208] |                 2   |              0.72 |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Weighted CS, PEV-normalised                    |     135 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |                 0   |              1    |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | CS raw, group-aware calibration                |     135 | 0.180 [0.146, 0.216] | 0.198 [0.144, 0.248] |                 8.2 |              0.66 |                           |                     0.44 |                          0.159 |
| Covariate shift (held-out group) | CS PEV, group-aware calibration                |     135 | 0.185 [0.153, 0.219] | 0.196 [0.143, 0.245] |                 7.9 |              0.66 |                           |                     0.44 |                          0.159 |
| Covariate shift (held-out group) | Truncation, group-trained model                |     135 | 0.654 [0.595, 0.714] | 0.362 [0.312, 0.409] |                11.1 |              0    |                           |                     0.95 |                          0.159 |
| Exchangeable (random split)      | Clipped conformal p <= alpha (no BH), raw      |      27 | 0.601 [0.555, 0.654] | 0.667 [0.522, 0.803] |                20   |              0    |                           |                     1    |                          0.159 |
| Covariate shift (held-out group) | Clipped conformal p <= alpha (no BH), raw      |     135 | 0.521 [0.431, 0.599] | 0.478 [0.378, 0.566] |                17   |              0.16 |                           |                     0.89 |                          0.159 |
| Exchangeable (random split)      | Clipped conformal p <= alpha (no BH), PEV      |      27 | 0.601 [0.553, 0.654] | 0.668 [0.519, 0.807] |                19.9 |              0    |                           |                     1    |                          0.159 |
| Covariate shift (held-out group) | Clipped conformal p <= alpha (no BH), PEV      |     135 | 0.552 [0.473, 0.622] | 0.507 [0.407, 0.593] |                18   |              0.14 |                           |                     0.92 |                          0.159 |
| Exchangeable (random split)      | Lower-conformal-bound rule (no BH), raw        |      27 | 0.072 [0.027, 0.118] | 0.093 [0.010, 0.186] |                 1.4 |              0.58 |                           |                     0.04 |                          0.159 |
| Covariate shift (held-out group) | Lower-conformal-bound rule (no BH), raw        |     135 | 0.031 [0.013, 0.051] | 0.028 [0.008, 0.051] |                 0.8 |              0.84 |                           |                     0.04 |                          0.159 |

### T6_main_results_xgb. Main results with XGBoost as the predictive model

| Regime                           | Method                                         |   Units | FDR [95% CI]         | Power [95% CI]       |   Mean no. selected |   P(no selection) | FDR given >=1 selection   |   Units with FDR > alpha |   Guarantee bound alpha(1-pi1) |
|:---------------------------------|:-----------------------------------------------|--------:|:---------------------|:---------------------|--------------------:|------------------:|:--------------------------|-------------------------:|-------------------------------:|
| Exchangeable (random split)      | Truncation selection (top 1-q)                 |      27 | 0.525 [0.430, 0.626] | 0.481 [0.371, 0.585] |                12   |              0    |                           |                     1    |                          0.159 |
| Covariate shift (held-out group) | Truncation selection (top 1-q)                 |     135 | 0.661 [0.594, 0.733] | 0.354 [0.277, 0.424] |                11.1 |              0    |                           |                     0.94 |                          0.159 |
| Exchangeable (random split)      | Threshold on prediction (mu > c)               |      27 | 0.252 [0.194, 0.309] | 0.247 [0.077, 0.412] |                 4.4 |              0.31 |                           |                     0.67 |                          0.159 |
| Covariate shift (held-out group) | Threshold on prediction (mu > c)               |     135 | 0.182 [0.132, 0.236] | 0.112 [0.052, 0.167] |                 3.4 |              0.58 |                           |                     0.35 |                          0.159 |
| Exchangeable (random split)      | Gaussian plug-in, homoscedastic                |      27 | 0.059 [0.012, 0.111] | 0.095 [0.006, 0.195] |                 1.5 |              0.67 |                           |                     0.04 |                          0.159 |
| Covariate shift (held-out group) | Gaussian plug-in, homoscedastic                |     135 | 0.019 [0.006, 0.038] | 0.016 [0.005, 0.028] |                 0.5 |              0.91 |                           |                     0.01 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, raw                       |      27 | 0.123 [0.088, 0.156] | 0.156 [0.055, 0.258] |                 3.2 |              0.64 |                           |                     0.07 |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, raw                       |     135 | 0.120 [0.065, 0.189] | 0.151 [0.086, 0.223] |                 6.6 |              0.76 |                           |                     0.24 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, PEV-normalised (proposed) |      27 | 0.119 [0.084, 0.155] | 0.152 [0.050, 0.256] |                 3   |              0.64 |                           |                     0.07 |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, PEV-normalised (proposed) |     135 | 0.123 [0.067, 0.197] | 0.158 [0.088, 0.237] |                 7   |              0.75 |                           |                     0.25 |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, raw                         |      27 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] |                 0   |              1    |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, raw                         |     135 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |                 0   |              1    |                           |                     0    |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, PEV-normalised              |      27 | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.003] |                 0   |              1    |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, PEV-normalised              |     135 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |                 0   |              1    |                           |                     0    |                          0.159 |

### T6_main_results_mlp. Main results with MLP as the predictive model

| Regime                           | Method                                         |   Units | FDR [95% CI]         | Power [95% CI]       |   Mean no. selected |   P(no selection) | FDR given >=1 selection   |   Units with FDR > alpha |   Guarantee bound alpha(1-pi1) |
|:---------------------------------|:-----------------------------------------------|--------:|:---------------------|:---------------------|--------------------:|------------------:|:--------------------------|-------------------------:|-------------------------------:|
| Exchangeable (random split)      | Truncation selection (top 1-q)                 |      27 | 0.537 [0.432, 0.647] | 0.470 [0.350, 0.585] |                12   |              0    |                           |                     1    |                          0.159 |
| Covariate shift (held-out group) | Truncation selection (top 1-q)                 |     135 | 0.689 [0.619, 0.761] | 0.317 [0.238, 0.388] |                11.1 |              0    |                           |                     0.97 |                          0.159 |
| Exchangeable (random split)      | Threshold on prediction (mu > c)               |      27 | 0.388 [0.297, 0.496] | 0.270 [0.119, 0.425] |                 5.5 |              0.11 |                           |                     1    |                          0.159 |
| Covariate shift (held-out group) | Threshold on prediction (mu > c)               |     135 | 0.386 [0.273, 0.526] | 0.206 [0.117, 0.294] |                 8.7 |              0.36 |                           |                     0.7  |                          0.159 |
| Exchangeable (random split)      | Gaussian plug-in, homoscedastic                |      27 | 0.172 [0.076, 0.285] | 0.115 [0.020, 0.219] |                 2.1 |              0.54 |                           |                     0.33 |                          0.159 |
| Covariate shift (held-out group) | Gaussian plug-in, homoscedastic                |     135 | 0.260 [0.102, 0.436] | 0.161 [0.058, 0.274] |                 8.2 |              0.63 |                           |                     0.41 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, raw                       |      27 | 0.112 [0.075, 0.153] | 0.141 [0.035, 0.255] |                 2.9 |              0.68 |                           |                     0.07 |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, raw                       |     135 | 0.271 [0.159, 0.400] | 0.211 [0.135, 0.292] |                10   |              0.6  |                           |                     0.49 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, PEV-normalised (proposed) |      27 | 0.113 [0.072, 0.154] | 0.142 [0.036, 0.255] |                 2.9 |              0.68 |                           |                     0.04 |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, PEV-normalised (proposed) |     135 | 0.272 [0.158, 0.402] | 0.212 [0.136, 0.292] |                10.1 |              0.6  |                           |                     0.52 |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, raw                         |      27 | 0.002 [0.000, 0.007] | 0.001 [0.000, 0.002] |                 0   |              1    |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, raw                         |     135 | 0.199 [0.066, 0.340] | 0.106 [0.031, 0.197] |                 5.7 |              0.74 |                           |                     0.32 |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, PEV-normalised              |      27 | 0.003 [0.000, 0.012] | 0.001 [0.000, 0.003] |                 0   |              0.99 |                           |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, PEV-normalised              |     135 | 0.200 [0.067, 0.341] | 0.107 [0.031, 0.198] |                 5.8 |              0.74 |                           |                     0.33 |                          0.159 |

### T7_by_scheme. FDR and power by split scheme (GBLUP)

| Scheme   | Method                                         |   Units |   FDR |   Power |   P(no selection) |   Positive fraction |
|:---------|:-----------------------------------------------|--------:|------:|--------:|------------------:|--------------------:|
| cluster  | Conformal selection, learned scale             |     135 | 0.167 |   0.237 |             0.695 |               0.207 |
| cluster  | Conformal selection, PEV-normalised (proposed) |     135 | 0.108 |   0.172 |             0.753 |               0.207 |
| cluster  | Conformal selection, raw                       |     135 | 0.103 |   0.163 |             0.758 |               0.207 |
| cluster  | Truncation selection (top 1-q)                 |     135 | 0.63  |   0.403 |             0     |               0.207 |
| random   | Conformal selection, learned scale             |      27 | 0.11  |   0.157 |             0.648 |               0.203 |
| random   | Conformal selection, PEV-normalised (proposed) |      27 | 0.113 |   0.16  |             0.636 |               0.203 |
| random   | Conformal selection, raw                       |      27 | 0.109 |   0.159 |             0.647 |               0.203 |
| random   | Truncation selection (top 1-q)                 |      27 | 0.511 |   0.497 |             0     |               0.203 |

### T8_by_panel. FDR and power by panel and regime (GBLUP)

| Panel   | Regime   | Method                                         |   Units |   FDR |   Power |   P(no selection) |   Positive fraction |
|:--------|:---------|:-----------------------------------------------|--------:|------:|--------:|------------------:|--------------------:|
| bean    | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.086 |   0.13  |             0.673 |               0.205 |
| bean    | random   | Conformal selection, raw                       |       5 | 0.082 |   0.131 |             0.68  |               0.205 |
| bean    | random   | Truncation selection (top 1-q)                 |       5 | 0.504 |   0.491 |             0     |               0.205 |
| bean    | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.11  |   0.16  |             0.665 |               0.211 |
| bean    | shift    | Conformal selection, raw                       |      25 | 0.109 |   0.16  |             0.66  |               0.211 |
| bean    | shift    | Truncation selection (top 1-q)                 |      25 | 0.539 |   0.459 |             0     |               0.211 |
| lentil  | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.164 |   0.322 |             0.413 |               0.203 |
| lentil  | random   | Conformal selection, raw                       |       5 | 0.164 |   0.315 |             0.447 |               0.203 |
| lentil  | random   | Truncation selection (top 1-q)                 |       5 | 0.364 |   0.652 |             0     |               0.203 |
| lentil  | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.104 |   0.271 |             0.74  |               0.208 |
| lentil  | shift    | Conformal selection, raw                       |      25 | 0.099 |   0.259 |             0.745 |               0.208 |
| lentil  | shift    | Truncation selection (top 1-q)                 |      25 | 0.696 |   0.333 |             0     |               0.208 |
| pine    | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.164 |   0.324 |             0.3   |               0.197 |
| pine    | random   | Conformal selection, raw                       |       5 | 0.152 |   0.319 |             0.32  |               0.197 |
| pine    | random   | Truncation selection (top 1-q)                 |       5 | 0.378 |   0.654 |             0     |               0.197 |
| pine    | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.072 |   0.186 |             0.76  |               0.21  |
| pine    | shift    | Conformal selection, raw                       |      25 | 0.065 |   0.177 |             0.76  |               0.21  |
| pine    | shift    | Truncation selection (top 1-q)                 |      25 | 0.555 |   0.524 |             0     |               0.21  |
| rice    | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.09  |   0.034 |             0.847 |               0.206 |
| rice    | random   | Conformal selection, raw                       |       5 | 0.089 |   0.033 |             0.847 |               0.206 |
| rice    | random   | Truncation selection (top 1-q)                 |       5 | 0.636 |   0.359 |             0     |               0.206 |
| rice    | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.181 |   0.227 |             0.69  |               0.207 |
| rice    | shift    | Conformal selection, raw                       |      25 | 0.169 |   0.204 |             0.71  |               0.207 |
| rice    | shift    | Truncation selection (top 1-q)                 |      25 | 0.628 |   0.381 |             0     |               0.207 |
| soybean | random   | Conformal selection, PEV-normalised (proposed) |       2 | 0.141 |   0.047 |             0.767 |               0.209 |
| soybean | random   | Conformal selection, raw                       |       2 | 0.128 |   0.05  |             0.783 |               0.209 |
| soybean | random   | Truncation selection (top 1-q)                 |       2 | 0.671 |   0.329 |             0     |               0.209 |
| soybean | shift    | Conformal selection, PEV-normalised (proposed) |      10 | 0.016 |   0.012 |             0.975 |               0.197 |
| soybean | shift    | Conformal selection, raw                       |      10 | 0.016 |   0.012 |             0.975 |               0.197 |
| soybean | shift    | Truncation selection (top 1-q)                 |      10 | 0.719 |   0.314 |             0     |               0.197 |
| wheat   | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.051 |   0.033 |             0.893 |               0.203 |
| wheat   | random   | Conformal selection, raw                       |       5 | 0.051 |   0.039 |             0.887 |               0.203 |
| wheat   | random   | Truncation selection (top 1-q)                 |       5 | 0.607 |   0.396 |             0     |               0.203 |
| wheat   | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.111 |   0.096 |             0.82  |               0.202 |
| wheat   | shift    | Conformal selection, raw                       |      25 | 0.106 |   0.09  |             0.83  |               0.202 |
| wheat   | shift    | Truncation selection (top 1-q)                 |      25 | 0.694 |   0.343 |             0     |               0.202 |

### T9_sensitivity_alpha. Sensitivity to the nominal FDR level alpha (GBLUP)

|   alpha | Regime   | Method                                         |   Units |   FDR |   Power |   P(no selection) |
|--------:|:---------|:-----------------------------------------------|--------:|------:|--------:|------------------:|
|    0.05 | random   | Truncation selection (top 1-q)                 |      27 | 0.511 |   0.497 |             0     |
|    0.05 | shift    | Truncation selection (top 1-q)                 |     135 | 0.63  |   0.403 |             0     |
|    0.05 | random   | Gaussian plug-in, PEV-shaped                   |      27 | 0.013 |   0.026 |             0.852 |
|    0.05 | shift    | Gaussian plug-in, PEV-shaped                   |     135 | 0     |   0.002 |             0.984 |
|    0.05 | random   | Conformal selection, raw                       |      27 | 0.003 |   0.01  |             0.981 |
|    0.05 | shift    | Conformal selection, raw                       |     135 | 0.018 |   0.036 |             0.94  |
|    0.05 | random   | Conformal selection, PEV-normalised (proposed) |      27 | 0.003 |   0.01  |             0.983 |
|    0.05 | shift    | Conformal selection, PEV-normalised (proposed) |     135 | 0.018 |   0.035 |             0.942 |
|    0.05 | random   | Conformal selection, learned scale             |      27 | 0.003 |   0.009 |             0.981 |
|    0.05 | shift    | Conformal selection, learned scale             |     135 | 0.029 |   0.04  |             0.94  |
|    0.05 | random   | Residual-score CS, PEV-normalised              |      27 | 0     |   0     |             1     |
|    0.05 | shift    | Residual-score CS, PEV-normalised              |     135 | 0     |   0     |             1     |
|    0.1  | random   | Truncation selection (top 1-q)                 |      27 | 0.511 |   0.497 |             0     |
|    0.1  | shift    | Truncation selection (top 1-q)                 |     135 | 0.63  |   0.403 |             0     |
|    0.1  | random   | Gaussian plug-in, PEV-shaped                   |      27 | 0.035 |   0.056 |             0.744 |
|    0.1  | shift    | Gaussian plug-in, PEV-shaped                   |     135 | 0.004 |   0.008 |             0.948 |
|    0.1  | random   | Conformal selection, raw                       |      27 | 0.031 |   0.055 |             0.874 |
|    0.1  | shift    | Conformal selection, raw                       |     135 | 0.042 |   0.087 |             0.872 |
|    0.1  | random   | Conformal selection, PEV-normalised (proposed) |      27 | 0.032 |   0.055 |             0.874 |
|    0.1  | shift    | Conformal selection, PEV-normalised (proposed) |     135 | 0.044 |   0.09  |             0.869 |
|    0.1  | random   | Conformal selection, learned scale             |      27 | 0.028 |   0.054 |             0.883 |
|    0.1  | shift    | Conformal selection, learned scale             |     135 | 0.073 |   0.114 |             0.844 |
|    0.1  | random   | Residual-score CS, PEV-normalised              |      27 | 0     |   0     |             1     |
|    0.1  | shift    | Residual-score CS, PEV-normalised              |     135 | 0     |   0     |             1     |
|    0.2  | random   | Truncation selection (top 1-q)                 |      27 | 0.511 |   0.497 |             0     |
|    0.2  | shift    | Truncation selection (top 1-q)                 |     135 | 0.63  |   0.403 |             0     |
|    0.2  | random   | Gaussian plug-in, PEV-shaped                   |      27 | 0.085 |   0.132 |             0.591 |
|    0.2  | shift    | Gaussian plug-in, PEV-shaped                   |     135 | 0.027 |   0.035 |             0.858 |
|    0.2  | random   | Conformal selection, raw                       |      27 | 0.109 |   0.159 |             0.647 |
|    0.2  | shift    | Conformal selection, raw                       |     135 | 0.103 |   0.163 |             0.758 |
|    0.2  | random   | Conformal selection, PEV-normalised (proposed) |      27 | 0.113 |   0.16  |             0.636 |
|    0.2  | shift    | Conformal selection, PEV-normalised (proposed) |     135 | 0.108 |   0.172 |             0.753 |
|    0.2  | random   | Conformal selection, learned scale             |      27 | 0.11  |   0.157 |             0.648 |
|    0.2  | shift    | Conformal selection, learned scale             |     135 | 0.167 |   0.237 |             0.695 |
|    0.2  | random   | Residual-score CS, PEV-normalised              |      27 | 0     |   0.001 |             0.996 |
|    0.2  | shift    | Residual-score CS, PEV-normalised              |     135 | 0     |   0     |             1     |
|    0.3  | random   | Truncation selection (top 1-q)                 |      27 | 0.511 |   0.497 |             0     |
|    0.3  | shift    | Truncation selection (top 1-q)                 |     135 | 0.63  |   0.403 |             0     |
|    0.3  | random   | Gaussian plug-in, PEV-shaped                   |      27 | 0.162 |   0.224 |             0.478 |
|    0.3  | shift    | Gaussian plug-in, PEV-shaped                   |     135 | 0.065 |   0.082 |             0.774 |
|    0.3  | random   | Conformal selection, raw                       |      27 | 0.229 |   0.283 |             0.44  |
|    0.3  | shift    | Conformal selection, raw                       |     135 | 0.173 |   0.252 |             0.656 |
|    0.3  | random   | Conformal selection, PEV-normalised (proposed) |      27 | 0.223 |   0.285 |             0.446 |
|    0.3  | shift    | Conformal selection, PEV-normalised (proposed) |     135 | 0.182 |   0.269 |             0.653 |
|    0.3  | random   | Conformal selection, learned scale             |      27 | 0.224 |   0.277 |             0.444 |
|    0.3  | shift    | Conformal selection, learned scale             |     135 | 0.297 |   0.378 |             0.532 |
|    0.3  | random   | Residual-score CS, PEV-normalised              |      27 | 0.002 |   0.003 |             0.981 |
|    0.3  | shift    | Residual-score CS, PEV-normalised              |     135 | 0     |   0     |             1     |

### T10_sensitivity_q. Sensitivity to the benchmark quantile q (GBLUP, alpha = 0.2)

|   q | Regime   | Method                                         | FDR [95% CI]         |   Power |   Positive fraction |   P(no selection) |
|----:|:---------|:-----------------------------------------------|:---------------------|--------:|--------------------:|------------------:|
| 0.7 | random   | Truncation selection (top 1-q)                 | 0.430 [0.342, 0.524] |   0.58  |               0.299 |             0     |
| 0.7 | shift    | Truncation selection (top 1-q)                 | 0.548 [0.478, 0.626] |   0.491 |               0.3   |             0     |
| 0.7 | random   | Conformal selection, raw                       | 0.147 [0.113, 0.180] |   0.273 |               0.299 |             0.46  |
| 0.7 | shift    | Conformal selection, raw                       | 0.115 [0.081, 0.147] |   0.222 |               0.3   |             0.67  |
| 0.7 | random   | Conformal selection, PEV-normalised (proposed) | 0.147 [0.113, 0.179] |   0.275 |               0.299 |             0.456 |
| 0.7 | shift    | Conformal selection, PEV-normalised (proposed) | 0.113 [0.075, 0.147] |   0.223 |               0.3   |             0.681 |
| 0.8 | random   | Truncation selection (top 1-q)                 | 0.511 [0.414, 0.614] |   0.497 |               0.203 |             0     |
| 0.8 | shift    | Truncation selection (top 1-q)                 | 0.630 [0.563, 0.700] |   0.403 |               0.207 |             0     |
| 0.8 | random   | Conformal selection, raw                       | 0.109 [0.071, 0.148] |   0.159 |               0.203 |             0.647 |
| 0.8 | shift    | Conformal selection, raw                       | 0.103 [0.062, 0.145] |   0.163 |               0.207 |             0.758 |
| 0.8 | random   | Conformal selection, PEV-normalised (proposed) | 0.113 [0.073, 0.153] |   0.16  |               0.203 |             0.636 |
| 0.8 | shift    | Conformal selection, PEV-normalised (proposed) | 0.108 [0.066, 0.152] |   0.172 |               0.207 |             0.753 |
| 0.9 | random   | Truncation selection (top 1-q)                 | 0.631 [0.528, 0.741] |   0.374 |               0.103 |             0     |
| 0.9 | shift    | Truncation selection (top 1-q)                 | 0.751 [0.681, 0.817] |   0.268 |               0.114 |             0     |
| 0.9 | random   | Conformal selection, raw                       | 0.081 [0.044, 0.120] |   0.086 |               0.103 |             0.815 |
| 0.9 | shift    | Conformal selection, raw                       | 0.095 [0.054, 0.141] |   0.127 |               0.114 |             0.831 |
| 0.9 | random   | Conformal selection, PEV-normalised (proposed) | 0.082 [0.042, 0.125] |   0.087 |               0.103 |             0.811 |
| 0.9 | shift    | Conformal selection, PEV-normalised (proposed) | 0.108 [0.063, 0.160] |   0.14  |               0.114 |             0.816 |

### T11_targeted_calibration. Targeted calibration: labelled target-population candidates added to the calibration set vs matched random-control labels

| Method            |   Units | FDR [95% CI]         |   Power |   P(no selection) |   Mean test size |
|:------------------|--------:|:---------------------|--------:|------------------:|-----------------:|
| cs_clip_pev_ctl10 |     135 | 0.104 [0.065, 0.149] |   0.168 |             0.765 |           45.689 |
| cs_clip_pev_ctl25 |     128 | 0.118 [0.072, 0.164] |   0.193 |             0.725 |           31.938 |
| cs_clip_pev_tc10  |     135 | 0.094 [0.061, 0.129] |   0.15  |             0.776 |           45.689 |
| cs_clip_pev_tc25  |     128 | 0.097 [0.062, 0.131] |   0.158 |             0.752 |           31.938 |
| cs_clip_raw_ctl10 |     135 | 0.101 [0.060, 0.146] |   0.163 |             0.765 |           45.689 |
| cs_clip_raw_ctl25 |     128 | 0.115 [0.069, 0.162] |   0.186 |             0.723 |           31.938 |
| cs_clip_raw_tc10  |     135 | 0.097 [0.061, 0.136] |   0.149 |             0.767 |           45.689 |
| cs_clip_raw_tc25  |     128 | 0.095 [0.059, 0.132] |   0.155 |             0.748 |           31.938 |

### T12_targeted_calibration_tests. Targeted vs control calibration (paired by unit)

| Comparison                  |   Units | Mean difference         | Wilcoxon p (uncorrected)   |
|:----------------------------|--------:|:------------------------|:---------------------------|
| tc10 vs ctl10 (raw) [fdr]   |     135 | -0.004 [-0.014, 0.007]  | 0.110                      |
| tc10 vs ctl10 (raw) [power] |     130 | -0.014 [-0.029, -0.002] | <0.001                     |
| tc10 vs ctl10 (pev) [fdr]   |     135 | -0.010 [-0.024, 0.003]  | 0.005                      |
| tc10 vs ctl10 (pev) [power] |     130 | -0.018 [-0.034, -0.004] | <0.001                     |
| tc25 vs ctl25 (raw) [fdr]   |     128 | -0.019 [-0.034, -0.006] | <0.001                     |
| tc25 vs ctl25 (raw) [power] |     122 | -0.031 [-0.060, -0.008] | <0.001                     |
| tc25 vs ctl25 (pev) [fdr]   |     128 | -0.020 [-0.037, -0.006] | <0.001                     |
| tc25 vs ctl25 (pev) [power] |     122 | -0.035 [-0.067, -0.010] | <0.001                     |

### T13_mechanism. Spearman correlation between FDR inflation (FDR - alpha(1-pi1)) and unit-level shift diagnostics (shift regime)

| Method                                         | Diagnostic   |   Units |   Spearman rho |   p (uncorrected) |
|:-----------------------------------------------|:-------------|--------:|---------------:|------------------:|
| Conformal selection, raw                       | gap          |     135 |         -0.138 |             0.111 |
| Conformal selection, raw                       | pev_ratio    |     135 |          0.007 |             0.937 |
| Conformal selection, raw                       | acc_drop     |     135 |         -0.344 |             0     |
| Conformal selection, raw                       | h2_hat       |     135 |         -0.223 |             0.009 |
| Conformal selection, PEV-normalised (proposed) | gap          |     135 |         -0.139 |             0.108 |
| Conformal selection, PEV-normalised (proposed) | pev_ratio    |     135 |          0.027 |             0.759 |
| Conformal selection, PEV-normalised (proposed) | acc_drop     |     135 |         -0.354 |             0     |
| Conformal selection, PEV-normalised (proposed) | h2_hat       |     135 |         -0.224 |             0.009 |
| Truncation selection (top 1-q)                 | gap          |     135 |          0.131 |             0.13  |
| Truncation selection (top 1-q)                 | pev_ratio    |     135 |         -0.01  |             0.908 |
| Truncation selection (top 1-q)                 | acc_drop     |     135 |          0.397 |             0     |
| Truncation selection (top 1-q)                 | h2_hat       |     135 |          0.035 |             0.686 |

### T14_predictive_diagnostics. Predictive ability and uncertainty diagnostics by regime

| Model   | Regime   |   Tasks |   r (calibration) |   r (test) |   Mean reliability (cal) |   Mean reliability (test) |   PEV ratio test/cal |   REML h2 |
|:--------|:---------|--------:|------------------:|-----------:|-------------------------:|--------------------------:|---------------------:|----------:|
| gblup   | random   |     810 |             0.558 |      0.555 |                    0.476 |                     0.475 |                1.006 |     0.644 |
| gblup   | shift    |    1080 |             0.567 |      0.373 |                    0.495 |                     0.399 |                1.243 |     0.647 |
| mlp     | random   |     810 |             0.433 |      0.449 |                    0.476 |                     0.475 |                1.006 |     0.644 |
| mlp     | shift    |    1080 |             0.3   |      0.184 |                    0.495 |                     0.399 |                1.243 |     0.647 |
| xgb     | random   |     810 |             0.537 |      0.537 |                    0.476 |                     0.475 |                1.006 |     0.644 |
| xgb     | shift    |    1080 |             0.548 |      0.314 |                    0.495 |                     0.399 |                1.243 |     0.647 |

### T15_ranking_quality. Ranking quality of the selection scores for the event Y > c (q = 0.8)

| Model   | Score   | Regime   |   Tasks |   AUC |   Average precision |
|:--------|:--------|:---------|--------:|------:|--------------------:|
| gblup   | learned | random   |     810 | 0.768 |               0.538 |
| gblup   | learned | shift    |    1080 | 0.681 |               0.426 |
| gblup   | pev     | random   |     810 | 0.78  |               0.55  |
| gblup   | pev     | shift    |    1080 | 0.711 |               0.443 |
| gblup   | raw     | random   |     810 | 0.779 |               0.549 |
| gblup   | raw     | shift    |    1080 | 0.709 |               0.446 |
| mlp     | pev     | random   |     810 | 0.759 |               0.518 |
| mlp     | pev     | shift    |    1080 | 0.63  |               0.377 |
| mlp     | raw     | random   |     810 | 0.757 |               0.517 |
| mlp     | raw     | shift    |    1080 | 0.629 |               0.379 |
| xgb     | pev     | random   |     810 | 0.768 |               0.53  |
| xgb     | pev     | shift    |    1080 | 0.668 |               0.413 |
| xgb     | raw     | random   |     810 | 0.767 |               0.529 |
| xgb     | raw     | shift    |    1080 | 0.665 |               0.413 |

### T16_error_analysis. Properties of false vs true discoveries (GBLUP; candidate-level records)

| Regime   | Method                                         |   Selected |   False |   True |   Reliability FP |   Reliability TP |   Pred. SD FP |   Pred. SD TP |   Std. margin FP |   Std. margin TP |
|:---------|:-----------------------------------------------|-----------:|--------:|-------:|-----------------:|-----------------:|--------------:|--------------:|-----------------:|-----------------:|
| random   | Truncation selection (top 1-q)                 |       9720 |    4965 |   4755 |            0.45  |            0.513 |        16.21  |        10.683 |           -0.14  |            0.252 |
| random   | Conformal selection, raw                       |       2527 |     868 |   1659 |            0.514 |            0.554 |         7.426 |         4.444 |            0.209 |            0.662 |
| random   | Conformal selection, PEV-normalised (proposed) |       2527 |     864 |   1663 |            0.515 |            0.557 |         7.618 |         4.343 |            0.22  |            0.685 |
| shift    | Truncation selection (top 1-q)                 |      12008 |    7461 |   4547 |            0.382 |            0.421 |        14.906 |        12.687 |           -0.617 |           -0.019 |
| shift    | Conformal selection, raw                       |       7207 |    3254 |   3953 |            0.416 |            0.443 |         9.32  |         6.986 |           -0.119 |            0.23  |
| shift    | Conformal selection, PEV-normalised (proposed) |       7694 |    3571 |   4123 |            0.412 |            0.44  |         9.336 |         7.138 |           -0.16  |            0.198 |

### T17_confusion. Pooled confusion counts (candidate level, GBLUP)

| Regime   | Method                                         |   TP |   FP |   FN |    TN |
|:---------|:-----------------------------------------------|-----:|-----:|-----:|------:|
| random   | Truncation selection (top 1-q)                 | 4755 | 4965 | 5123 | 33757 |
| random   | Conformal selection, raw                       | 1659 |  868 | 8219 | 37854 |
| random   | Conformal selection, PEV-normalised (proposed) | 1663 |  864 | 8215 | 37858 |
| shift    | Truncation selection (top 1-q)                 | 4547 | 7461 | 8183 | 39953 |
| shift    | Conformal selection, raw                       | 3953 | 3254 | 8777 | 44160 |
| shift    | Conformal selection, PEV-normalised (proposed) | 4123 | 3571 | 8607 | 43843 |

### T18_fdp_tail. Distribution tail of the false discovery proportion per replicate

| Regime   | Method                                         |   Replicates |   P(FDP>0.5) |   P(FDP=1) |   95th pct FDP |   P(no selection) |
|:---------|:-----------------------------------------------|-------------:|-------------:|-----------:|---------------:|------------------:|
| random   | Conformal selection, PEV-normalised (proposed) |          810 |        0.058 |      0.002 |          0.545 |             0.636 |
| shift    | Conformal selection, PEV-normalised (proposed) |         1080 |        0.086 |      0.004 |          0.667 |             0.753 |
| random   | Conformal selection, raw                       |          810 |        0.051 |      0.001 |          0.514 |             0.647 |
| shift    | Conformal selection, raw                       |         1080 |        0.081 |      0.004 |          0.65  |             0.758 |

### T19_efficiency. Median wall-clock cost per task (CPU)

| Panel   |   n_train |   GBLUP fit (s) |   PEV (s) |   Learned scale (s) |   XGBoost fit (s) |   MLP fit (s) |   All selection rules (s) |   Task total (s) |
|:--------|----------:|----------------:|----------:|--------------------:|------------------:|--------------:|--------------------------:|-----------------:|
| bean    |       216 |           0.008 |     0.001 |               0.07  |             0.708 |         0.267 |                     0.078 |            1.229 |
| lentil  |       158 |           0.005 |     0     |               0.057 |             0.61  |         0.239 |                     0.07  |            1.023 |
| pine    |       428 |           0.048 |     0.007 |               0.197 |             2.585 |         0.802 |                     0.151 |            3.967 |
| rice    |       169 |           0.005 |     0     |               0.057 |             0.244 |         0.231 |                     0.07  |            0.644 |
| soybean |       169 |           0.004 |     0     |               0.057 |             0.226 |         0.194 |                     0.069 |            0.593 |
| wheat   |       181 |           0.006 |     0     |               0.085 |             0.464 |         0.308 |                     0.099 |            1.006 |

### T20_leakage_audit. Split audit: sizes of training / calibration / test sets and near-duplicate genotype groups (kept inside one split)

| Panel   | Scheme   |   Tasks |   n_train |   n_cal |   n_test |   Duplicate-genotype groups |   Lines in multi-line groups |
|:--------|:---------|--------:|----------:|--------:|---------:|----------------------------:|-----------------------------:|
| bean    | cluster  |     200 |       229 |     123 |       60 |                         444 |                            0 |
| bean    | random   |     150 |       216 |     117 |       60 |                         444 |                            0 |
| lentil  | cluster  |     200 |       177 |      95 |       52 |                         303 |                           40 |
| lentil  | random   |     150 |       158 |      85 |       60 |                         303 |                           40 |
| pine    | cluster  |     200 |       445 |     240 |       60 |                         926 |                            0 |
| pine    | random   |     150 |       420 |     226 |       60 |                         926 |                            0 |
| rice    | cluster  |     200 |       176 |      94 |       60 |                         352 |                            0 |
| rice    | random   |     150 |       166 |      90 |       60 |                         352 |                            0 |
| soybean | cluster  |      80 |       183 |      98 |       60 |                         293 |                           74 |
| soybean | random   |      60 |       169 |      91 |       60 |                         293 |                           74 |
| wheat   | cluster  |     200 |       185 |     100 |       60 |                         369 |                            4 |
| wheat   | random   |     150 |       181 |      97 |       60 |                         369 |                            4 |

_Disjointness of train/calibration/test indices and the use of training labels only for the benchmark c are asserted in code (tests/test_splits.py, runner assertions)._

### T21_protocol_hyperparameters. Experimental protocol and hyper-parameters (from config/default.yaml)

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
