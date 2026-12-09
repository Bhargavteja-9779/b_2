# csel — conformal selection of breeding candidates on real genomic panels

Reproducible code for the study *"Conformal selection for advancing breeding candidates on real genomic panels: error control, power and
relatedness shift"* (manuscript in `../manuscript/`).

Everything reported in the manuscript is produced by `run_all.py`; no number is typed by hand. All settings are in
`config/default.yaml` and were fixed **before** the experiments were run (see `../supplementary/S1_topic_selection_novelty_and_preregistration.md`).

## Install

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt          # CPU only; tested with Python 3.13, numpy 2.x, torch (CPU), xgboost 2.x
```

## Run

```bash
python run_all.py --mode quick           # pipeline check on 2 small panels (about 1 minute; NOT a scientific result)
python run_all.py --mode full            # the complete study (hours on 4 CPU cores; resumable, see below)
python run_all.py --mode full --skip-run # re-do statistics/tables/figures from existing raw task files
python run_all.py --mode full --from-tables  # same, from the committed tidy tables (raw_results.csv.gz etc.), e.g. in a fresh clone (see "Determinism" below)
python run_all.py --mode full --only bean wheat   # restrict to some panels
python run_all.py --mode full --ext      # + exploratory post hoc cross-fitted conformal selection (needs the main run first)
python run_all.py --mode full --config config/robust_cal20.yaml --no-viz --jobs 1   # design-robustness runs (cal20, cal50, mcap30, mcap120, dup095)
python experiments/robustness_summary.py                # supplementary robustness table from the runs above
python scripts/review_checks.py          # per-list yield, leave-one-panel-out, panel-level size association, heritability association (REVIEW/review_checks.json)
python scripts/prevalence_check.py       # share of positives in calibration vs candidate lines (re-derives the splits; no model fitted)
python scripts/leakage_check.py          # independent leakage audit of all main-run splits
python run_all.py --mode full --config config/robust_ncal100.yaml --no-viz --jobs 4   # calibration-size runs (and robust_ncal300.yaml; maize and SoyNAM, GBLUP only)
python experiments/calibration_size_summary.py   # calibration-size experiment (after the two robust_ncal runs; tables/T28, T29, figures/fig18)
python scripts/make_manifest.py          # SUBMISSION_MANIFEST.md (required-file checklist with hashes)
python -m pytest tests -q                # unit and validity tests (REML, PEV, BH, FDR control under exchangeability, splits, cross-fit, oracle ceilings)
python experiments/mlp_training_curves.py          # supplementary figure (MLP convergence)
python ../manuscript/build/build_manuscript.py     # manuscript (md/docx/pdf), claim-evidence audit; also build_supplement.py, build_cover_letter.py
```

* **Data** are downloaded automatically and checksum-verified (EasyGeSe on Zenodo, doi:10.5281/zenodo.15348871, CC-BY-4.0, MD5 from
  `config/easygese_md5.json`; SoyNAM 1.6.2 from CRAN, GPL-3, SHA-256 in the config). Nothing is shipped in this repository.
* **Resumable**: each task (panel × trait × split scheme × group × replicate) is written to `../results/raw_tasks/<panel>/*.json.gz`;
  an interrupted run continues where it stopped. Delete the folder to recompute from scratch.
* **Determinism**: a global seed (`seed` in the config) and per-task seeds derived by hashing the task key (`csel.config.task_seed`);
  results do not depend on the number of workers. Different BLAS/CPU back-ends can change the last decimals. Two independent quick-mode runs gave bit-identical
  raw results (`../REVIEW/reproducibility_check.json`). Exact package versions of the reported run: `requirements-lock.txt`.
  `--from-tables` reproduces every headline number (primary tests, main tables, stratified analysis, oracle ceilings) to at most 2e-9; only 26 of 7,330 numbers in
  `statistics.json` change by more than 1e-12, all of them tie-sensitive rank statistics of secondary comparisons or correlation p-values (largest difference 0.0034).
* **Hardware**: CPU only by default. `runtime.use_accelerator: true` lets the MLP use CUDA/MPS when detected (`csel.config.get_device`).

## Layout

| Path | Content |
|---|---|
| `config/default.yaml`, `config/quick.yaml` | all hyper-parameters, split design, operating points, seeds |
| `src/csel/data` | checksum-verified download, panel loaders (trait eligibility rules, SoyNAM line means) |
| `src/csel/preprocessing` | genotype harmonisation/imputation, GRM, PCs, duplicate-genotype groups, k-means groups, leakage-aware splits |
| `src/csel/models` | kernel BLUP with exact REML, PEV, reliability, LOO residuals (`blup.py`); XGBoost/MLP (`ml.py`); learned difficulty scale |
| `src/csel/selection` | conformal p-values (clipped / residual, weighted), BH, Gaussian plug-in, truncation and threshold baselines |
| `src/csel/training` | per-panel cached context, per-task pipeline (`runner.py`), tidy-table collection |
| `src/csel/statistics` | unit-level aggregation, cluster bootstrap, Wilcoxon + Holm, mechanism analysis, oracle ceilings |
| `src/csel/visualization` | tables and figures generated from the result files |
| `tests/` | unit tests and an end-to-end validity test on a simulated structured panel |
| `experiments/` | supplementary experiments (MLP convergence, design-robustness summary) |
| `scripts/` | journal-timeline measurement and citation verification (Crossref/OpenAlex/arXiv) |
| `../results/` | `raw_results.csv`, `metrics.json`, `statistics.json`, diagnostics, per-task raw files, `experiment_logs/` |
| `../figures/`, `../tables/` | all figures (PNG 300 dpi + PDF) and tables (CSV + `tables.md`) |

## What is computed (one paragraph)

For each panel, trait and split (random, or a whole genetically defined group held out) the data are divided into proper-training lines,
a calibration set and a candidate set of at most 60 lines. A predictor (GBLUP with REML, XGBoost or an MLP) is fitted on the proper-training
lines only; the benchmark *c* is a quantile (q = 0.8 by default) of the **training** labels. The null for candidate *j* is *Y_j ≤ c*.
Conformal p-values are formed from calibration lines with *Y ≤ c* (clipped scores) and Benjamini–Hochberg is applied at level α. Scores can be
raw, normalised by the GBLUP prediction-error SD (PEV), or by a learned relatedness-based scale. Baselines: truncation selection, threshold
on the prediction, Gaussian plug-in Bayes-FDR, un-corrected conformal p-values, weighted conformal selection, group-aware calibration and
targeted calibration. The realised false-discovery proportion and power are measured on the candidates' observed phenotypes.

## Limitations to keep in mind

* Ground truth is the *observed* phenotype (line mean) — it contains measurement error; the "true" status of a candidate is therefore *Y > c*, as in
  the conformal-selection definition, not its unobserved genetic value.
* Units (panel × trait × group) share genotypes and traits and are not independent; p-values are indicative and CIs are panel-clustered.
* Weighted conformal selection with estimated density ratios has no finite-sample guarantee in our implementation.
