# Final audit (Phases 34–35, 42) and submission decision

*Written after the last rebuild of manuscript, supplement and cover letter (2026-12-09). Evidence files are named so each line can be re-checked.*

## 1. Decision

**READY FOR SUBMISSION — conditional on author-side items; acceptance is not guaranteed and no acceptance time is promised.**

*Why "ready":* the experiments the claims rest on have all been run and archived; every number in the text is generated from result files and is checked by a claim registry (66 of 66 claims supported); the claims were narrowed twice by the review rounds (round 1–9 and, decisively, the calibration-size test of round 10, which refuted the draft's explanation of the main contrast and led to its removal); audits of consistency, citations, leakage, reproducibility and file formats pass. Nothing further that the available data can answer is needed to support the claims *as now worded*.

*Why "conditional":* five things only the human author can supply or verify (Section 6). The package is not submittable until the placeholders are filled and the author has re-checked results, references and journal facts.

## 2. What was audited and what the audit found

| Area | Evidence | Result |
|---|---|---|
| Claim–evidence | `claim_evidence_registry.json` (build aborts on any unsupported claim) | 66 claims, 0 unsupported |
| Consistency | `code/scripts/audit_consistency.py` → `consistency_audit.json` (numbers, figure and table numbering, supplementary references, placeholders, e-mail absent, abstract/keyword/word limits) | 21 of 21 PASS |
| Citations | `code/scripts/citation_audit.py` → `citation_audit.json`; `supplementary/S3_citation_verification.*` | 36 of 36 cited keys present and machine-verified in Crossref/OpenAlex/arXiv; 0 problems; 6 verified entries uncited and not in the reference list. Attribution-sensitive sentences were also read by hand; the two preprints (Choi 2026, Qin et al. 2025) were read at abstract level only and are worded accordingly. |
| Leakage | `code/scripts/leakage_check.py` → `results/leakage_check.json` | 2,370 main-run tasks, 0 violations; maximum cross-role genomic correlation 0.979 (< 0.98 threshold) |
| Tests | `REVIEW/pytest_full.log` (re-run after the last code change: 21 passed) | REML, BLUP/PEV, BH, FDR control under exchangeability, splits, oracle, cross-fit |
| Reproducibility | `REVIEW/reproducibility_check.json` | Two independent quick runs bit-identical (SHA-256 `a120ba82…a163a71`); statistics regenerate from committed tables (7,330 numbers; headline ≤ 2.1e-9; 26 tie-sensitive secondary numbers differ, max 0.0034); exact versions in `code/requirements-lock.txt` |
| DOCX | `REVIEW/docx_audit.json` (document re-opened after build) | 8 tables with 8 captions, 10 figures with 10 captions, no problems; PDF 28 pages; cover letter and supplement re-opened and checked |
| Limits of the target | abstract 338 words (limit 350; single structured paragraph, no citations); 7 keywords (5–8); main text within 12,000 words; Introduction without subheadings; Generative-AI, Ethics, Data and Supplementary statements present | pass |
| Privacy | consistency audit (no e-mail in the manuscript); a search of the package found no personal e-mail or name in the manuscript, supplement, cover letter or code (the only hits are third-party author fields in the downloaded SoyNAM R package, which is not shipped); document properties of the DOCX files carry no author | pass |
| Review rounds | `review_01.md` … `review_10.md` (statistician, quantitative geneticist, conformal theorist, ML methodologist, reproducibility, novelty/prior art, writing/overclaiming, journal editor, integrity/citations, skeptical "so what?" reviewer) | 10 rounds, each with fixes or explicit documentation; none was a repeat |
| Risk | `rejection_risk_report.md` | principal exposures: unexplained contrast resting on two panels (A2), incremental relative to Kumar et al. (A1), 72-day cap median-level only (B1), AI-assisted authorship and placeholders (B4, B5) |

## 3. Results as reported (so that the audit can be read against them)

* H1 (validity under exchangeable splits): **supported** — FDR 0.12 against a bound of 0.16; truncation selection 0.50.
* H2 (inflation under relatedness shift, pooled): **not supported** — FDR 0.17; C2 = −0.033, bootstrap interval includes 0.
* H3 (PEV normalisation helps): **not supported** — C3 = +0.004.
* Post hoc: six small panels conservative under shift (FDR 0.10; 76% empty lists); maize and SoyNAM above the bound (FDR 0.25; excess +0.095 [+0.037, +0.159]); shrinking their calibration sets to 115–150 lines left the excess positive (+0.066, +0.042), so **calibration size is not the sole explanation and the cause is unidentified**; group-aware calibration lowers FDR (−0.08) at a similar cost in power; weighting, PEV normalisation and targeted labelling do not help; power is low (0.18 / 0.19), no fixed list length meets the target.

## 4. Deviations, additions and disclosures (all reported in the manuscript or supplement)

1. Design additions made after the two-panel quick test and before any full-mode result (truncation baseline, no-BH baselines, group-aware calibration, conditional FDR): `REVIEW/00_working_notes.md`, `supplementary/S1`.
2. Post hoc analyses, each labelled: small/large grouping, calibration-size experiment, oracle ceilings, leave-one-panel-out, panel-level association, prevalence check, cross-fitted rule.
3. The draft explanation "small calibration sets hide the inflation" was **refuted by round 10** and removed from abstract, Results, Discussion, Conclusions, Limitations and cover letter.
4. The calibration-size re-run for 300 lines was interrupted by a container restart at 300 of 339 tasks and resumed from cached per-task files (two tasks recomputed); both log parts are kept. The two re-runs used six random-split and three group-held-out replicates per unit instead of twelve and four (Methods, Figure 4 caption).
5. A preliminary look at the 100-line run was taken while the 300-line run was still running; the calibration-size text was rewritten only after both runs were complete.
6. Known limitations that cannot be removed with the present data: two large panels only; panel size confounded with species, markers and kind of shift; ground truth is an observed line mean; the 0.95 duplicate-threshold re-run covers the six small panels only.

## 5. Not verified by this audit

* Clarivate JCR (impact factor, quartile) and the current APC — publisher page and aggregators only.
* The journal's current turnaround. The measured median submission-to-acceptance is 61 days (n = 220; IQR 44–90); about 37% of the sampled papers exceeded 72 days. This is a typical value, not a guarantee, and a first-decision time is not an acceptance time.
* Full texts of the two arXiv preprints; whether the submission system's formatting rules differ from the guidelines read on 2026-12-09.
* Bitwise reproducibility on a different CPU/BLAS stack (last decimals may differ).

## 6. Items the submitting author must complete before submission

1. Author names, affiliations, ORCID and the corresponding e-mail (placeholders in the manuscript and cover letter).
2. Funding statement, competing-interest confirmation and author-contributions text.
3. Repository URL and archived DOI (placeholder in the Data availability statement); upload the repository and `results/raw_results.csv.gz`.
4. A personal read-through and re-run of the code and results, and a check of every reference against the sources, because the author — not the AI agent — carries responsibility for the content; confirm the cover-letter sentence on verification only once it is true.
5. Confirm JCR quartile, APC and current turnaround on the publisher's and Clarivate's pages.

## 7. Package map

`journal_selection/` (selection, comparison of 55 journals, verification) · `manuscript/` (`Final_Manuscript.docx/.pdf/.md`, `cover_letter.docx`, build scripts) · `supplementary/` (Supplementary_Material.docx, notes S1–S4) · `code/` (src, tests, experiments, scripts, run_all.py, requirements, lock file, README) · `results/` (raw_results.csv, metrics.json, statistics.json, diagnostics, logs; `results_robust/` for the robustness and calibration-size runs) · `figures/` (PNG at 300 dpi and PDF) · `tables/` · `REVIEW/` · `SUBMISSION_MANIFEST.md`.
