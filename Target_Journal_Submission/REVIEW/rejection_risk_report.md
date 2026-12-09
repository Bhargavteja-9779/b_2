# Rejection-risk report (Phase 41)

*Assessment by the authoring agent after ten adversarial self-review rounds. Likelihood and impact are qualitative judgements, not measured probabilities. Nothing here is a prediction of acceptance; peer review is outside anyone's control, and the 72-day figure below is a statement about the journal's typical timeline, not a promise.*

**Target:** *Frontiers in Plant Science* (Plant Breeding section). **Manuscript type:** Original Research, methodological benchmark on real data.

## A. Scientific and editorial risks

| # | Risk | Likelihood | Impact | What was done | Residual |
|---|---|---|---|---|---|
| A1 | **Novelty / overlap with Kumar et al. (2026)**, published in the same journal: split-conformal intervals and conformal-p-value FDR control for genomic prediction on *simulated* sesame panels. A reviewer may call the study an incremental extension. | Medium | High | The positioning is explicit (Introduction, Discussion, cover letter): real panels (8 panels, 7 species), relatedness shift, six baselines/remedies, PEV normalisation, group-aware calibration, oracle ceilings, negative results. Repeated prior-art searches (round 6 and a later re-search) found no other genomic conformal-selection study; two arXiv preprints (Qin et al. 2025; Choi 2026) were found and cited, but only their abstracts were read. | Medium. The contribution is an empirical benchmark, not a new method; some reviewers will weigh that lightly. |
| A2 | **The central contrast is unexplained.** The pooled average hides a contrast between six small panels (conservative, mostly empty lists) and two large panels (FDR above the bound under shift). The calibration-size test (round 10) refuted calibration size as the sole cause, and shift diagnostics, prevalence, power and heritability did not identify another. A reviewer may ask "so what is the mechanism?" | High | Medium–High | The manuscript says plainly that the cause is not identified, lists the confounded candidates (species, marker density, population structure, kind of shift) and limits its recommendation to "our data suggest … needs confirmation on further large data sets". | Medium–High. Only new data (a third large panel, or a simulation with known structure) could settle it. |
| A3 | **Two failed pre-specified hypotheses (H2, H3) and one supported (H1).** Reviewers sometimes read negative results as "no finding". | Medium | Medium | Reported as pre-specified, with the post hoc analyses labelled; the negative results are given reasons that were then tested (PEV spread small; prevalence unchanged; no overlap for weighting). | Low–Medium |
| A4 | **Practical relevance: power is low** (0.18 random, 0.19 shift; empty lists 58% / 63%). A reviewer may say the rule is too timid to use. | Medium–High | Medium | Stated as the main limitation; truncation selection's cost is quantified (per list 6.0 vs 1.1 false advances under random splits, 7.0 vs 3.4 under shift); oracle ceilings show that no fixed list length meets the target; the cross-fitted rule is reported as exploratory. | Medium |
| A5 | **Post hoc analyses and forking paths** (small/large grouping, calibration-size experiment, oracle ceilings, cross-fit, leave-one-panel-out). | Medium | Medium | Every post hoc analysis is labelled "post hoc" in Methods, Results, captions and Limitation (vii); primary tests C1–C6 are the pre-specified ones with Holm correction; claim registry blocks unsupported claims. | Medium |
| A6 | **Statistical dependence and few clusters.** Units share genotypes and traits; random-split estimates rest on 3–4 traits per large panel; eight panels only. The Wilcoxon p-value for C2 (0.001) and its bootstrap interval (includes 0) disagree. | Medium | Medium | Panel-clustered and group-clustered bootstrap intervals are primary; the discrepancy is explained in the text; a t-interval over panel means and leave-one-panel-out analyses are given; the permutation test over eight panels is reported (p = 0.22). | Medium |
| A7 | **Ground truth is an observed line mean** (with measurement error), not the genetic value. | Low | Low–Medium | Limitation (i). | Low |
| A8 | **Reviewers unfamiliar with conformal selection** may find the exposition dense. | Medium | Low–Medium | Introduction and Methods define the null, the p-value, the BH step and the bound; Figure 1 gives the workflow. | Low–Medium |
| A9 | **Prior-art search is not exhaustive** (web search, Crossref, OpenAlex, arXiv; paywalled pages not read). | Low–Medium | Medium | Search logs and the literature matrix are in `supplementary/S2`; the manuscript says "to our knowledge" and "absence from our literature search is not proof of absence". | Low–Medium |

## B. Journal and process risks (not controllable by the authoring agent)

| # | Risk | What is known | Residual |
|---|---|---|---|
| B1 | **72-day limit is a median-level statement only.** | Measured from PubMed history dates of 220 randomly sampled 2025-01…2026-08 research articles of the journal: median submission-to-acceptance **61 days** (IQR 44–90; 62.7% within 72 days, so about **37% take longer**). Frontiers' portfolio-wide figure (73 d average in 2022) is a secondary source. A first-decision time is *not* an acceptance time; the journal publishes no decision-time table that could be read. Revisions that need new experiments would lengthen the process. | **High** — the cap cannot be guaranteed. |
| B2 | **Impact factor and quartile are not verified in Clarivate JCR.** | The journal's own page shows "5.9 Impact Factor"; an aggregator lists Q1 in Plant Sciences; another reports 5.76. JCR could not be accessed. | The author must confirm in JCR before relying on it. |
| B3 | **APC not confirmed.** | DOAJ lists "up to CHF 3,150"; a third-party directory USD 2,950; Original Research is fee-bearing. | The author must confirm the current fee and any institutional agreement. |
| B4 | **Generative-AI involvement.** | The code, experiments and first draft were produced by an AI agent under the author's direction. The manuscript carries a Generative-AI statement and the cover letter a disclosure. Journals may scrutinise such submissions, and the human author alone is accountable for the content. | **High procedural importance:** the author must re-run, read and verify everything (results, references, code) before submitting. |
| B5 | **Placeholders that only the author can fill.** | Author names, affiliations, ORCID, corresponding e-mail, funding, competing-interest confirmation, author contributions, repository URL and archived DOI. The submission cannot proceed without them. | Blocking until completed. |
| B6 | **Formatting rules of the submission system** (figure upload format, table placement, reference style) may differ from the DOCX/PDF produced. | Guidelines were read from the journal's site on 2026-12-09; the DOCX has A4 pages, 2.54 cm margins, captions for all 8 tables and 10 figures, 300 dpi figures; references are rendered author–date through a citation processor, and the author should confirm the style requested in the submission system. | Low |
| B7 | **Scope/desk-reject risk.** | The Plant Breeding section covers genomic selection; a methods benchmark on public panels with a frontiers-style research topic on AI for plant breeding is in scope, but section editors decide. | Low–Medium |

## C. Reproducibility and integrity risks

| # | Risk | Evidence / mitigation | Residual |
|---|---|---|---|
| C1 | A number in the text that does not match the data. | All numbers in the text come from `statistics.json`/tables through `results_text.py`; the claim registry (66 claims) aborts the build if one is unsupported; a consistency audit (21 checks) and a citation audit (36 of 36 cited keys machine-verified) pass. | Low |
| C2 | Results not reproducible. | Two independent quick runs are bit-identical; statistics regenerate from the committed tables (7,330 numbers; headline results ≤ 2.1e-9; 26 secondary tie-sensitive numbers differ, max 0.0034); exact package versions in `requirements-lock.txt`; 21 tests pass. | Low–Medium: different BLAS/CPU back-ends can change last decimals. Genotype-context building from raw downloads was not re-run inside the determinism check. |
| C3 | Data leakage. | Duplicate-genotype-aware splits; an independent audit of all 2,370 main-run tasks found 0 violations (maximum cross-role genomic correlation 0.979 < 0.98); a re-run at a stricter threshold (0.95) covers the six small panels only (Limitation x). | Low |
| C4 | The calibration-size re-runs: one was interrupted by a container restart and resumed from cached per-task files (disclosed in `REVIEW/review_10.md`), and used fewer replicates per unit than the main run (disclosed in Methods and the Figure 4 caption). | Pure per-task seeds make the resumed output equal to an uninterrupted run. | Low |

## D. What would reduce the main residual risks (not done; outside the data and time available)

1. A **third large panel** (or a simulation with known population structure and a controllable shift) to test whether the inflation in maize and SoyNAM replicates and what drives it (A2).
2. A **human biometrician or statistician review** of the clustered intervals and of the Holm-corrected tests (A6).
3. **Verification of JCR quartile, APC and current turnaround** on the publisher's and Clarivate's own pages (B1–B3).
4. A **line-by-line author check** of every number and citation (B4).

## E. Bottom line

The manuscript's claims are narrower than the first draft's, and every one of them is backed by a registered, machine-checked value. The principal scientific exposure is **A2** (an unexplained contrast resting on two panels) together with **A1** (incremental relative to Kumar et al.); the principal process exposures are **B1**, **B4** and **B5**. No statement here, or in the package, claims or implies guaranteed acceptance, zero risk, or an acceptance time within 72 days.
