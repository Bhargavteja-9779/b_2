### T1_dataset_summary. Genotype-phenotype panels analysed

| Panel   | Species                          |   Genotyped lines (n) |   Markers (GRM) |   Markers (ML) |   Traits analysed | Held-out-group schemes   |   Tasks (GBLUP) |   Median n_train |   Median n_cal |   Median n_test | Source                                               |
|:--------|:---------------------------------|----------------------:|----------------:|---------------:|------------------:|:-------------------------|----------------:|-----------------:|---------------:|----------------:|:-----------------------------------------------------|
| bean    | Phaseolus vulgaris (common bean) |                   444 |           16690 |           1855 |                 5 | cluster                  |             350 |              216 |            117 |              60 | EasyGeSe (Zenodo 10.5281/zenodo.15348871, CC-BY-4.0) |
| lentil  | Lens culinaris (lentil)          |                   324 |           23590 |           1966 |                 5 | cluster                  |             350 |              158 |             85 |              60 | EasyGeSe (Zenodo 10.5281/zenodo.15348871, CC-BY-4.0) |
| rice    | Oryza sativa (rice)              |                   352 |           27174 |           1941 |                 5 | cluster                  |             350 |              169 |             91 |              60 | EasyGeSe (Zenodo 10.5281/zenodo.15348871, CC-BY-4.0) |
| soybean | Glycine max (soybean)            |                   346 |           20526 |           1866 |                 2 | cluster                  |             140 |              169 |             94 |              60 | EasyGeSe (Zenodo 10.5281/zenodo.15348871, CC-BY-4.0) |
| wheat   | Triticum aestivum (wheat)        |                   371 |           12546 |            483 |                 5 | cluster                  |             350 |              181 |             97 |              60 | EasyGeSe (Zenodo 10.5281/zenodo.15348871, CC-BY-4.0) |
| pine    | Pinus taeda (loblolly pine)      |                   926 |            4424 |           1475 |                 5 | cluster                  |             350 |              428 |            230 |              60 | EasyGeSe (Zenodo 10.5281/zenodo.15348871, CC-BY-4.0) |
| maize   | Zea mays (maize)                 |                  4421 |           18337 |           1834 |                 3 | cluster, tester          |             192 |             2500 |           1346 |              60 | EasyGeSe (Zenodo 10.5281/zenodo.15348871, CC-BY-4.0) |
| soynam  | Glycine max (soybean NAM)        |                  5143 |            4312 |           1438 |                 4 | cluster, family          |             288 |             3252 |           1751 |              60 | CRAN SoyNAM 1.6.2 (GPL-3)                            |

### T2_main_results_gblup. Selection of lines above the training-set 80th percentile; GBLUP; nominal FDR alpha = 0.2

| Regime                           | Method                                         |   Units | FDR [95% CI]         | Power [95% CI]       |   Mean no. selected |   P(no selection) |   FDR given >=1 selection |   Units with FDR > alpha |   Guarantee bound alpha(1-pi1) |
|:---------------------------------|:-----------------------------------------------|--------:|:---------------------|:---------------------|--------------------:|------------------:|--------------------------:|-------------------------:|-------------------------------:|
| Exchangeable (random split)      | Truncation selection (top 1-q)                 |      34 | 0.504 [0.420, 0.589] | 0.503 [0.412, 0.595] |                12   |              0    |                     0.504 |                     1    |                          0.159 |
| Covariate shift (held-out group) | Truncation selection (top 1-q)                 |     234 | 0.617 [0.573, 0.667] | 0.441 [0.375, 0.494] |                11.5 |              0    |                     0.617 |                     0.91 |                          0.159 |
| Exchangeable (random split)      | Threshold on prediction (mu > c)               |      34 | 0.291 [0.237, 0.343] | 0.296 [0.156, 0.443] |                 5.4 |              0.2  |                     0.411 |                     0.82 |                          0.159 |
| Covariate shift (held-out group) | Threshold on prediction (mu > c)               |     234 | 0.272 [0.171, 0.348] | 0.217 [0.127, 0.297] |                 5.7 |              0.41 |                     0.49  |                     0.55 |                          0.159 |
| Exchangeable (random split)      | Gaussian plug-in, homoscedastic                |      34 | 0.084 [0.032, 0.138] | 0.135 [0.034, 0.251] |                 2.1 |              0.59 |                     0.203 |                     0.18 |                          0.159 |
| Covariate shift (held-out group) | Gaussian plug-in, homoscedastic                |     234 | 0.080 [0.024, 0.143] | 0.082 [0.023, 0.170] |                 2.5 |              0.74 |                     0.313 |                     0.14 |                          0.159 |
| Exchangeable (random split)      | Gaussian plug-in, PEV-shaped                   |      34 | 0.085 [0.036, 0.137] | 0.137 [0.035, 0.253] |                 2.1 |              0.58 |                     0.229 |                     0.15 |                          0.159 |
| Covariate shift (held-out group) | Gaussian plug-in, PEV-shaped                   |     234 | 0.076 [0.021, 0.141] | 0.078 [0.021, 0.164] |                 2.4 |              0.75 |                     0.317 |                     0.15 |                          0.159 |
| Exchangeable (random split)      | Lower-conformal-bound rule (no BH), raw        |      34 | 0.072 [0.034, 0.110] | 0.096 [0.024, 0.177] |                 1.4 |              0.57 |                     0.238 |                     0.06 |                          0.159 |
| Covariate shift (held-out group) | Lower-conformal-bound rule (no BH), raw        |     234 | 0.068 [0.025, 0.120] | 0.061 [0.018, 0.126] |                 1.7 |              0.73 |                     0.282 |                     0.14 |                          0.159 |
| Exchangeable (random split)      | Clipped conformal p <= alpha (no BH), raw      |      34 | 0.600 [0.560, 0.644] | 0.678 [0.559, 0.793] |                20.2 |              0    |                     0.6   |                     1    |                          0.159 |
| Covariate shift (held-out group) | Clipped conformal p <= alpha (no BH), raw      |     234 | 0.576 [0.488, 0.637] | 0.545 [0.443, 0.616] |                19   |              0.1  |                     0.656 |                     0.91 |                          0.159 |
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

_FDR and power are means over units (panel x trait x held-out group; replicates averaged inside units); CIs are panel-clustered bootstrap percentile intervals._

### T3_primary_comparisons. Pre-specified primary comparisons (Holm over six)

| Comparison                                |   Units | Mean difference         |   Median difference |   Rank-biserial r | Wilcoxon p   | Holm-adjusted p   |
|:------------------------------------------|--------:|:------------------------|--------------------:|------------------:|:-------------|:------------------|
| C1 FDR(CS raw) - alpha, random            |      34 | -0.079 [-0.115, -0.043] |              -0.067 |             -0.94 | <0.001       | <0.001            |
| C2 FDR(CS raw) - alpha, shift             |     234 | -0.033 [-0.110, 0.028]  |              -0.137 |             -0.26 | <0.001       | 0.001             |
| C3 FDR(CS PEV) vs FDR(CS raw), shift      |     234 | 0.004 [0.001, 0.009]    |               0     |              0.47 | <0.001       | 0.001             |
| C4 power(CS PEV) vs power(CS raw), random |      34 | 0.000 [-0.004, 0.004]   |               0     |              0.01 | 0.903        | 0.903             |
| C5 FDR(CS PEV) vs FDR(CS learned), shift  |     234 | -0.040 [-0.088, -0.010] |               0     |             -0.48 | <0.001       | <0.001            |
| C6 FDR(CS PEV) vs FDR(truncation), shift  |     234 | -0.446 [-0.551, -0.369] |              -0.479 |             -0.91 | <0.001       | <0.001            |

_Units are not independent (shared genotypes and traits); p-values are indicative, CIs are panel-clustered._

### T4_secondary_comparisons. Secondary comparisons (exploratory, not multiplicity-adjusted)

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

### T5_ablation. Ablation: score, p-value construction, weighting, calibration design and multiplicity control (GBLUP)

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

### T6_main_results_xgb. Main results with XGBoost as the predictive model

| Regime                           | Method                                         |   Units | FDR [95% CI]         | Power [95% CI]       |   Mean no. selected |   P(no selection) |   FDR given >=1 selection |   Units with FDR > alpha |   Guarantee bound alpha(1-pi1) |
|:---------------------------------|:-----------------------------------------------|--------:|:---------------------|:---------------------|--------------------:|------------------:|--------------------------:|-------------------------:|-------------------------------:|
| Exchangeable (random split)      | Truncation selection (top 1-q)                 |      34 | 0.503 [0.422, 0.589] | 0.502 [0.410, 0.589] |                12   |              0    |                     0.503 |                     1    |                          0.159 |
| Covariate shift (held-out group) | Truncation selection (top 1-q)                 |     234 | 0.627 [0.573, 0.696] | 0.419 [0.324, 0.486] |                11.5 |              0    |                     0.627 |                     0.93 |                          0.159 |
| Exchangeable (random split)      | Threshold on prediction (mu > c)               |      34 | 0.261 [0.212, 0.311] | 0.275 [0.134, 0.415] |                 4.9 |              0.25 |                     0.399 |                     0.71 |                          0.159 |
| Covariate shift (held-out group) | Threshold on prediction (mu > c)               |     234 | 0.214 [0.143, 0.282] | 0.151 [0.086, 0.201] |                 4   |              0.48 |                     0.436 |                     0.41 |                          0.159 |
| Exchangeable (random split)      | Gaussian plug-in, homoscedastic                |      34 | 0.063 [0.024, 0.106] | 0.107 [0.030, 0.196] |                 1.6 |              0.63 |                     0.21  |                     0.06 |                          0.159 |
| Covariate shift (held-out group) | Gaussian plug-in, homoscedastic                |     234 | 0.030 [0.011, 0.049] | 0.034 [0.012, 0.051] |                 0.9 |              0.84 |                     0.242 |                     0.04 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, raw                       |      34 | 0.138 [0.103, 0.176] | 0.193 [0.097, 0.294] |                 3.8 |              0.54 |                     0.4   |                     0.18 |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, raw                       |     234 | 0.127 [0.084, 0.170] | 0.166 [0.116, 0.219] |                 6.7 |              0.69 |                     0.462 |                     0.26 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, PEV-normalised (proposed) |      34 | 0.135 [0.099, 0.173] | 0.192 [0.095, 0.298] |                 3.7 |              0.54 |                     0.386 |                     0.18 |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, PEV-normalised (proposed) |     234 | 0.129 [0.086, 0.174] | 0.171 [0.119, 0.227] |                 7   |              0.69 |                     0.454 |                     0.27 |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, raw                         |      34 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] |                 0   |              1    |                     0     |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, raw                         |     234 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] |                 0   |              1    |                     0     |                     0    |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, PEV-normalised              |      34 | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.002] |                 0   |              1    |                     0     |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, PEV-normalised              |     234 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] |                 0   |              1    |                     0     |                     0    |                          0.159 |

### T6_main_results_mlp. Main results with MLP as the predictive model

| Regime                           | Method                                         |   Units | FDR [95% CI]         | Power [95% CI]       |   Mean no. selected |   P(no selection) |   FDR given >=1 selection |   Units with FDR > alpha |   Guarantee bound alpha(1-pi1) |
|:---------------------------------|:-----------------------------------------------|--------:|:---------------------|:---------------------|--------------------:|------------------:|--------------------------:|-------------------------:|-------------------------------:|
| Exchangeable (random split)      | Truncation selection (top 1-q)                 |      34 | 0.530 [0.439, 0.617] | 0.477 [0.383, 0.577] |                12   |              0    |                     0.53  |                     1    |                          0.159 |
| Covariate shift (held-out group) | Truncation selection (top 1-q)                 |     234 | 0.661 [0.614, 0.722] | 0.369 [0.287, 0.423] |                11.5 |              0    |                     0.661 |                     0.94 |                          0.159 |
| Exchangeable (random split)      | Threshold on prediction (mu > c)               |      34 | 0.392 [0.310, 0.482] | 0.283 [0.160, 0.420] |                 5.7 |              0.08 |                     0.441 |                     1    |                          0.159 |
| Covariate shift (held-out group) | Threshold on prediction (mu > c)               |     234 | 0.408 [0.309, 0.499] | 0.237 [0.163, 0.301] |                 8.3 |              0.28 |                     0.593 |                     0.74 |                          0.159 |
| Exchangeable (random split)      | Gaussian plug-in, homoscedastic                |      34 | 0.160 [0.083, 0.253] | 0.123 [0.037, 0.222] |                 2.2 |              0.52 |                     0.391 |                     0.29 |                          0.159 |
| Covariate shift (held-out group) | Gaussian plug-in, homoscedastic                |     234 | 0.207 [0.114, 0.345] | 0.143 [0.067, 0.240] |                 6.4 |              0.64 |                     0.564 |                     0.35 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, raw                       |      34 | 0.133 [0.091, 0.182] | 0.163 [0.065, 0.279] |                 3.2 |              0.6  |                     0.437 |                     0.24 |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, raw                       |     234 | 0.249 [0.182, 0.340] | 0.204 [0.137, 0.286] |                 9   |              0.57 |                     0.598 |                     0.46 |                          0.159 |
| Exchangeable (random split)      | Conformal selection, PEV-normalised (proposed) |      34 | 0.133 [0.090, 0.183] | 0.164 [0.065, 0.280] |                 3.2 |              0.61 |                     0.437 |                     0.21 |                          0.159 |
| Covariate shift (held-out group) | Conformal selection, PEV-normalised (proposed) |     234 | 0.250 [0.182, 0.342] | 0.205 [0.137, 0.288] |                 9.1 |              0.57 |                     0.603 |                     0.48 |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, raw                         |      34 | 0.002 [0.000, 0.005] | 0.001 [0.000, 0.002] |                 0   |              0.99 |                     0.33  |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, raw                         |     234 | 0.118 [0.029, 0.258] | 0.065 [0.016, 0.144] |                 3.5 |              0.84 |                     0.741 |                     0.19 |                          0.159 |
| Exchangeable (random split)      | Residual-score CS, PEV-normalised              |      34 | 0.003 [0.000, 0.009] | 0.001 [0.000, 0.003] |                 0   |              0.99 |                     0.35  |                     0    |                          0.159 |
| Covariate shift (held-out group) | Residual-score CS, PEV-normalised              |     234 | 0.119 [0.029, 0.259] | 0.066 [0.016, 0.145] |                 3.6 |              0.84 |                     0.743 |                     0.19 |                          0.159 |

### T7_by_scheme. FDR and power by split scheme (GBLUP)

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

### T8_by_panel. FDR and power by panel and regime (GBLUP)

| Panel   |   Median n_train |   Median n_cal | Regime   | Method                                         |   Units |   FDR |   Power |   P(no selection) |   Positive fraction |
|:--------|-----------------:|---------------:|:---------|:-----------------------------------------------|--------:|------:|--------:|------------------:|--------------------:|
| bean    |            216   |          117   | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.086 |   0.13  |             0.673 |               0.205 |
| bean    |            216   |          117   | random   | Conformal selection, raw                       |       5 | 0.082 |   0.131 |             0.68  |               0.205 |
| bean    |            216   |          117   | random   | Truncation selection (top 1-q)                 |       5 | 0.504 |   0.491 |             0     |               0.205 |
| bean    |            216   |          117   | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.11  |   0.16  |             0.665 |               0.211 |
| bean    |            216   |          117   | shift    | Conformal selection, raw                       |      25 | 0.109 |   0.16  |             0.66  |               0.211 |
| bean    |            216   |          117   | shift    | Truncation selection (top 1-q)                 |      25 | 0.539 |   0.459 |             0     |               0.211 |
| lentil  |            158   |           85   | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.164 |   0.322 |             0.413 |               0.203 |
| lentil  |            158   |           85   | random   | Conformal selection, raw                       |       5 | 0.164 |   0.315 |             0.447 |               0.203 |
| lentil  |            158   |           85   | random   | Truncation selection (top 1-q)                 |       5 | 0.364 |   0.652 |             0     |               0.203 |
| lentil  |            158   |           85   | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.104 |   0.271 |             0.74  |               0.208 |
| lentil  |            158   |           85   | shift    | Conformal selection, raw                       |      25 | 0.099 |   0.259 |             0.745 |               0.208 |
| lentil  |            158   |           85   | shift    | Truncation selection (top 1-q)                 |      25 | 0.696 |   0.333 |             0     |               0.208 |
| maize   |           2500   |         1346   | random   | Conformal selection, PEV-normalised (proposed) |       3 | 0.168 |   0.433 |             0.222 |               0.202 |
| maize   |           2500   |         1346   | random   | Conformal selection, raw                       |       3 | 0.173 |   0.438 |             0.194 |               0.202 |
| maize   |           2500   |         1346   | random   | Truncation selection (top 1-q)                 |       3 | 0.38  |   0.626 |             0     |               0.202 |
| maize   |           2500   |         1346   | shift    | Conformal selection, PEV-normalised (proposed) |      39 | 0.294 |   0.364 |             0.462 |               0.196 |
| maize   |           2500   |         1346   | shift    | Conformal selection, raw                       |      39 | 0.294 |   0.36  |             0.468 |               0.196 |
| maize   |           2500   |         1346   | shift    | Truncation selection (top 1-q)                 |      39 | 0.598 |   0.541 |             0     |               0.196 |
| pine    |            428   |          230   | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.164 |   0.324 |             0.3   |               0.197 |
| pine    |            428   |          230   | random   | Conformal selection, raw                       |       5 | 0.152 |   0.319 |             0.32  |               0.197 |
| pine    |            428   |          230   | random   | Truncation selection (top 1-q)                 |       5 | 0.378 |   0.654 |             0     |               0.197 |
| pine    |            428   |          230   | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.072 |   0.186 |             0.76  |               0.21  |
| pine    |            428   |          230   | shift    | Conformal selection, raw                       |      25 | 0.065 |   0.177 |             0.76  |               0.21  |
| pine    |            428   |          230   | shift    | Truncation selection (top 1-q)                 |      25 | 0.555 |   0.524 |             0     |               0.21  |
| rice    |            169   |           91   | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.09  |   0.034 |             0.847 |               0.206 |
| rice    |            169   |           91   | random   | Conformal selection, raw                       |       5 | 0.089 |   0.033 |             0.847 |               0.206 |
| rice    |            169   |           91   | random   | Truncation selection (top 1-q)                 |       5 | 0.636 |   0.359 |             0     |               0.206 |
| rice    |            169   |           91   | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.181 |   0.227 |             0.69  |               0.207 |
| rice    |            169   |           91   | shift    | Conformal selection, raw                       |      25 | 0.169 |   0.204 |             0.71  |               0.207 |
| rice    |            169   |           91   | shift    | Truncation selection (top 1-q)                 |      25 | 0.628 |   0.381 |             0     |               0.207 |
| soybean |            169   |           94.5 | random   | Conformal selection, PEV-normalised (proposed) |       2 | 0.141 |   0.047 |             0.767 |               0.209 |
| soybean |            169   |           94.5 | random   | Conformal selection, raw                       |       2 | 0.128 |   0.05  |             0.783 |               0.209 |
| soybean |            169   |           94.5 | random   | Truncation selection (top 1-q)                 |       2 | 0.671 |   0.329 |             0     |               0.209 |
| soybean |            169   |           94.5 | shift    | Conformal selection, PEV-normalised (proposed) |      10 | 0.016 |   0.012 |             0.975 |               0.197 |
| soybean |            169   |           94.5 | shift    | Conformal selection, raw                       |      10 | 0.016 |   0.012 |             0.975 |               0.197 |
| soybean |            169   |           94.5 | shift    | Truncation selection (top 1-q)                 |      10 | 0.719 |   0.314 |             0     |               0.197 |
| soynam  |           3252.5 |         1751   | random   | Conformal selection, PEV-normalised (proposed) |       4 | 0.143 |   0.1   |             0.479 |               0.203 |
| soynam  |           3252.5 |         1751   | random   | Conformal selection, raw                       |       4 | 0.163 |   0.1   |             0.458 |               0.203 |
| soynam  |           3252.5 |         1751   | random   | Truncation selection (top 1-q)                 |       4 | 0.55  |   0.45  |             0     |               0.203 |
| soynam  |           3252.5 |         1751   | shift    | Conformal selection, PEV-normalised (proposed) |      60 | 0.233 |   0.143 |             0.442 |               0.202 |
| soynam  |           3252.5 |         1751   | shift    | Conformal selection, raw                       |      60 | 0.23  |   0.145 |             0.442 |               0.202 |
| soynam  |           3252.5 |         1751   | shift    | Truncation selection (top 1-q)                 |      60 | 0.6   |   0.459 |             0     |               0.202 |
| wheat   |            181   |           97   | random   | Conformal selection, PEV-normalised (proposed) |       5 | 0.051 |   0.033 |             0.893 |               0.203 |
| wheat   |            181   |           97   | random   | Conformal selection, raw                       |       5 | 0.051 |   0.039 |             0.887 |               0.203 |
| wheat   |            181   |           97   | random   | Truncation selection (top 1-q)                 |       5 | 0.607 |   0.396 |             0     |               0.203 |
| wheat   |            181   |           97   | shift    | Conformal selection, PEV-normalised (proposed) |      25 | 0.111 |   0.096 |             0.82  |               0.202 |
| wheat   |            181   |           97   | shift    | Conformal selection, raw                       |      25 | 0.106 |   0.09  |             0.83  |               0.202 |
| wheat   |            181   |           97   | shift    | Truncation selection (top 1-q)                 |      25 | 0.694 |   0.343 |             0     |               0.202 |

### T9_sensitivity_alpha. Sensitivity to the nominal FDR level alpha (GBLUP)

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

### T10_sensitivity_q. Sensitivity to the benchmark quantile q (GBLUP, alpha = 0.2)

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

### T11_targeted_calibration. Targeted calibration: labelled target-population candidates added to the calibration set vs matched random-control labels

| Method                                                          |   Units | FDR [95% CI]         |   Power |   P(no selection) |   Mean test size |
|:----------------------------------------------------------------|--------:|:---------------------|--------:|------------------:|-----------------:|
| Conformal selection, PEV-normalised, +10 matched control labels |     234 | 0.162 [0.091, 0.219] |   0.197 |             0.645 |           47.513 |
| Conformal selection, PEV-normalised, +25 matched control labels |     227 | 0.179 [0.102, 0.234] |   0.221 |             0.615 |           33.273 |
| Conformal selection, PEV-normalised, +10 targeted labels        |     234 | 0.154 [0.083, 0.212] |   0.186 |             0.653 |           47.513 |
| Conformal selection, PEV-normalised, +25 targeted labels        |     227 | 0.166 [0.085, 0.226] |   0.201 |             0.629 |           33.273 |
| Conformal selection, raw, +10 matched control labels            |     234 | 0.161 [0.087, 0.221] |   0.194 |             0.643 |           47.513 |
| Conformal selection, raw, +25 matched control labels            |     227 | 0.177 [0.099, 0.233] |   0.22  |             0.611 |           33.273 |
| Conformal selection, raw, +10 targeted labels                   |     234 | 0.159 [0.085, 0.220] |   0.186 |             0.644 |           47.513 |
| Conformal selection, raw, +25 targeted labels                   |     227 | 0.165 [0.082, 0.224] |   0.201 |             0.627 |           33.273 |

### T12_targeted_calibration_tests. Targeted vs control calibration (paired by unit)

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

### T13_mechanism. Spearman correlation between FDR inflation (FDR - alpha(1-pi1)) and unit-level shift diagnostics (shift regime)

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

### T14_predictive_diagnostics. Predictive ability and uncertainty diagnostics by regime

| Model   | Regime   |   Tasks |   r (calibration) |   r (test) |   Mean reliability (cal) |   Mean reliability (test) |   PEV ratio test/cal |   REML h2 |
|:--------|:---------|--------:|------------------:|-----------:|-------------------------:|--------------------------:|---------------------:|----------:|
| gblup   | random   |     894 |             0.562 |      0.56  |                    0.512 |                     0.511 |                1.005 |     0.644 |
| gblup   | shift    |    1476 |             0.581 |      0.418 |                    0.603 |                     0.53  |                1.211 |     0.663 |
| mlp     | random   |     894 |             0.45  |      0.463 |                    0.512 |                     0.511 |                1.005 |     0.644 |
| mlp     | shift    |    1476 |             0.385 |      0.266 |                    0.603 |                     0.53  |                1.211 |     0.663 |
| xgb     | random   |     894 |             0.555 |      0.554 |                    0.512 |                     0.511 |                1.005 |     0.644 |
| xgb     | shift    |    1476 |             0.599 |      0.376 |                    0.603 |                     0.53  |                1.211 |     0.663 |

### T15_ranking_quality. Ranking quality of the selection scores for the event Y > c (q = 0.8)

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

### T16_error_analysis. Properties of false vs true discoveries (GBLUP; candidate-level records)

| Regime   | Method                                         |   Selected |   False |   True |   Reliability FP |   Reliability TP |   Pred. SD FP |   Pred. SD TP |   Std. margin FP |   Std. margin TP |
|:---------|:-----------------------------------------------|-----------:|--------:|-------:|-----------------:|-----------------:|--------------:|--------------:|-----------------:|-----------------:|
| random   | Truncation selection (top 1-q)                 |      10728 |    5446 |   5282 |            0.484 |            0.549 |        21.839 |        12.351 |           -0.142 |            0.262 |
| random   | Conformal selection, raw                       |       2903 |     978 |   1925 |            0.556 |            0.599 |         7.343 |         4.638 |            0.218 |            0.683 |
| random   | Conformal selection, PEV-normalised (proposed) |       2901 |     974 |   1927 |            0.557 |            0.602 |         7.17  |         4.554 |            0.227 |            0.703 |
| shift    | Truncation selection (top 1-q)                 |      16760 |   10308 |   6452 |            0.521 |            0.56  |        29.347 |        19.193 |           -0.512 |            0.1   |
| shift    | Conformal selection, raw                       |      10215 |    4782 |   5433 |            0.566 |            0.564 |        10.018 |         6.6   |           -0.003 |            0.46  |
| shift    | Conformal selection, PEV-normalised (proposed) |      10708 |    5103 |   5605 |            0.553 |            0.558 |         9.977 |         6.725 |           -0.039 |            0.429 |

### T17_confusion. Pooled confusion counts (candidate level, GBLUP)

| Regime   | Method                                         |   TP |    FP |    FN |    TN |
|:---------|:-----------------------------------------------|-----:|------:|------:|------:|
| random   | Truncation selection (top 1-q)                 | 5282 |  5446 |  5617 | 37295 |
| random   | Conformal selection, raw                       | 1925 |   978 |  8974 | 41763 |
| random   | Conformal selection, PEV-normalised (proposed) | 1927 |   974 |  8972 | 41767 |
| shift    | Truncation selection (top 1-q)                 | 6452 | 10308 | 11024 | 56120 |
| shift    | Conformal selection, raw                       | 5433 |  4782 | 12043 | 61646 |
| shift    | Conformal selection, PEV-normalised (proposed) | 5605 |  5103 | 11871 | 61325 |

### T18_fdp_tail. Distribution tail of the false discovery proportion per replicate

| Regime   | Method                                         |   Replicates |   P(FDP>0.5) |   P(FDP=1) |   95th pct FDP |   P(no selection) |
|:---------|:-----------------------------------------------|-------------:|-------------:|-----------:|---------------:|------------------:|
| random   | Conformal selection, PEV-normalised (proposed) |          894 |        0.057 |      0.002 |          0.545 |             0.611 |
| shift    | Conformal selection, PEV-normalised (proposed) |         1476 |        0.128 |      0.025 |          0.767 |             0.671 |
| random   | Conformal selection, raw                       |          894 |        0.051 |      0.002 |          0.526 |             0.619 |
| shift    | Conformal selection, raw                       |         1476 |        0.123 |      0.024 |          0.752 |             0.676 |

### T25_oracle_ceiling. Ceilings for rules that rank candidates by the point prediction (GBLUP, alpha = 0.2, q = 0.8)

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

### T26_stratified_excess_fdr. Post hoc stratified analysis: FDR and excess FDR (FDR - alpha(1-pi1)) by panel size class and by panel x scheme (group-clustered bootstrap)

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

### T27_remedy_effects_by_class. Post hoc: paired effects of remedies (minus plain CS raw) on FDR and power under held-out groups, by panel size class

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

### T19_efficiency. Median wall-clock cost per task (CPU)

| Panel   |   n_train |   GBLUP fit (s) |   PEV (s) |   Learned scale (s) |   XGBoost fit (s) |   MLP fit (s) |   All selection rules (s) |   Task total (s) |
|:--------|----------:|----------------:|----------:|--------------------:|------------------:|--------------:|--------------------------:|-----------------:|
| bean    |     216   |           0.008 |     0.001 |               0.07  |             0.708 |         0.267 |                     0.078 |            1.229 |
| lentil  |     158   |           0.005 |     0     |               0.057 |             0.61  |         0.239 |                     0.07  |            1.023 |
| maize   |    2500   |           2.609 |     0.278 |               0.493 |            10.106 |         3.819 |                     0.086 |           20.065 |
| pine    |     428   |           0.048 |     0.007 |               0.197 |             2.585 |         0.802 |                     0.151 |            3.967 |
| rice    |     169   |           0.005 |     0     |               0.057 |             0.244 |         0.231 |                     0.07  |            0.644 |
| soybean |     169   |           0.004 |     0     |               0.057 |             0.226 |         0.194 |                     0.069 |            0.593 |
| soynam  |    3252.5 |           4.629 |     0.507 |               0.65  |            14.63  |         5.342 |                     0.089 |           29.597 |
| wheat   |     181   |           0.006 |     0     |               0.085 |             0.464 |         0.308 |                     0.099 |            1.006 |

### T20_leakage_audit. Split audit: sizes of training / calibration / test sets and near-duplicate genotype groups (kept inside one split)

| Panel   | Scheme   |   Tasks |   n_train |   n_cal |   n_test |   Duplicate-genotype groups |   Lines in multi-line groups |
|:--------|:---------|--------:|----------:|--------:|---------:|----------------------------:|-----------------------------:|
| bean    | cluster  |     200 |     229   |     123 |       60 |                         444 |                            0 |
| bean    | random   |     150 |     216   |     117 |       60 |                         444 |                            0 |
| lentil  | cluster  |     200 |     177   |      95 |       52 |                         303 |                           40 |
| lentil  | random   |     150 |     158   |      85 |       60 |                         303 |                           40 |
| maize   | cluster  |      60 |    2436   |    1311 |       60 |                        4408 |                           23 |
| maize   | random   |      36 |    2155   |    1160 |       60 |                        4408 |                           23 |
| maize   | tester   |      96 |    2663.5 |    1434 |       60 |                        4408 |                           23 |
| pine    | cluster  |     200 |     445   |     240 |       60 |                         926 |                            0 |
| pine    | random   |     150 |     420   |     226 |       60 |                         926 |                            0 |
| rice    | cluster  |     200 |     176   |      94 |       60 |                         352 |                            0 |
| rice    | random   |     150 |     166   |      90 |       60 |                         352 |                            0 |
| soybean | cluster  |      80 |     183   |      98 |       60 |                         293 |                           74 |
| soybean | random   |      60 |     169   |      91 |       60 |                         293 |                           74 |
| soynam  | cluster  |      80 |    2613   |    1407 |       60 |                        5142 |                            2 |
| soynam  | family   |     160 |    3254.5 |    1752 |       60 |                        5142 |                            2 |
| soynam  | random   |      48 |    2507   |    1350 |       60 |                        5142 |                            2 |
| wheat   | cluster  |     200 |     185   |     100 |       60 |                         369 |                            4 |
| wheat   | random   |     150 |     181   |      97 |       60 |                         369 |                            4 |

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

### T22_extension_crossfit. Exploratory (post hoc) cross-fitted conformal selection vs matched split rules (GBLUP; benchmark from all pool labels)

| Regime                           | Method                             |   Units | FDR [95% CI]         | Power [95% CI]       |   Mean no. selected |   P(no selection) |   FDR given >=1 selection |   Guarantee bound alpha(1-pi1) |
|:---------------------------------|:-----------------------------------|--------:|:---------------------|:---------------------|--------------------:|------------------:|--------------------------:|-------------------------------:|
| Exchangeable (random split)      | Truncation (full-pool model)       |      27 | 0.490 [0.400, 0.585] | 0.521 [0.417, 0.619] |                12   |              0    |                     0.49  |                          0.16  |
| Covariate shift (held-out group) | Truncation (full-pool model)       |     135 | 0.614 [0.547, 0.686] | 0.425 [0.357, 0.488] |                11.1 |              0    |                     0.614 |                          0.159 |
| Exchangeable (random split)      | Gaussian plug-in (cross-fitted)    |      27 | 0.102 [0.036, 0.174] | 0.148 [0.021, 0.284] |                 2.3 |              0.55 |                     0.29  |                          0.16  |
| Covariate shift (held-out group) | Gaussian plug-in (cross-fitted)    |     135 | 0.024 [0.007, 0.046] | 0.044 [0.008, 0.085] |                 1.4 |              0.85 |                     0.134 |                          0.159 |
| Exchangeable (random split)      | Split CS, raw (matched)            |      27 | 0.106 [0.066, 0.147] | 0.154 [0.047, 0.263] |                 3   |              0.65 |                     0.398 |                          0.16  |
| Covariate shift (held-out group) | Split CS, raw (matched)            |     135 | 0.102 [0.061, 0.145] | 0.160 [0.092, 0.230] |                 6.6 |              0.76 |                     0.466 |                          0.159 |
| Exchangeable (random split)      | Split CS, PEV-normalised (matched) |      27 | 0.110 [0.070, 0.152] | 0.155 [0.047, 0.266] |                 3   |              0.64 |                     0.404 |                          0.16  |
| Covariate shift (held-out group) | Split CS, PEV-normalised (matched) |     135 | 0.108 [0.066, 0.153] | 0.168 [0.097, 0.242] |                 7.1 |              0.76 |                     0.474 |                          0.159 |
| Exchangeable (random split)      | Cross-fitted CS, raw               |      27 | 0.087 [0.042, 0.133] | 0.141 [0.032, 0.255] |                 2.4 |              0.61 |                     0.333 |                          0.16  |
| Covariate shift (held-out group) | Cross-fitted CS, raw               |     135 | 0.070 [0.033, 0.109] | 0.133 [0.062, 0.205] |                 5.4 |              0.79 |                     0.334 |                          0.159 |
| Exchangeable (random split)      | Cross-fitted CS, PEV-normalised    |      27 | 0.088 [0.043, 0.134] | 0.141 [0.031, 0.256] |                 2.4 |              0.61 |                     0.335 |                          0.16  |
| Covariate shift (held-out group) | Cross-fitted CS, PEV-normalised    |     135 | 0.073 [0.036, 0.113] | 0.137 [0.064, 0.212] |                 5.7 |              0.79 |                     0.377 |                          0.159 |

_Not pre-registered; no finite-sample guarantee is claimed for the cross-fitted rules._

### T23_extension_crossfit_tests. Paired comparisons for the exploratory extension (exploratory, uncorrected)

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

### T24_design_robustness. Design robustness: FDR, power and P(no selection) at alpha = 0.2, q = 0.8 (GBLUP; six small panels, 3 traits)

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
