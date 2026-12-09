# Working notes (audit trail; written during the run, not post-hoc)

## 2026-12-09 — journal evidence
* Official publisher pages (OUP, ScienceDirect, Springer) return 403/login redirects from the container; official
  "median days" tables could NOT be read directly. Timelines were therefore measured from article-level
  received/accepted dates (PubMed history; Crossref assertions for Springer/T&F/Wiley). Script:
  code/scripts/journal_timeline_pubmed.py, journal_timeline_crossref.py; raw output: journal_selection/*raw*.json
* Measured median submission->acceptance (published articles, 2025-01..2026-08): OUP Bioinformatics 146 d, BiB 122 d,
  GigaScience 182 d, JAMIA 118 d; Elsevier CBM 150, AIiM 288, JBI 150, CMPB 155; Springer J Cheminf 132, CIS 149, J Big Data 213;
  Nature Portfolio SciRep 133, npjDM 160; Frontiers in Plant Science 61, Physiology 65, Microbiology 63, Cell&DevBio 64;
  other Frontiers 74-98. => only four Frontiers journals have median <=72 d.
* Frontiers in Plant Science: only Q1 (Plant Sciences) among the four. JIF reported 5.9 on journal's own About page per search snippet
  (aggregators: 5.76/5.9); Clarivate JCR itself NOT accessible -> JIF/quartile = "as reported by publisher/aggregators; not verified in JCR".

## 2026-12-09 — prior-art discovery (important)
* Kumar, Bharteey, Swami (2026) Front. Plant Sci., doi:10.3389/fpls.2026.2021142 (published 2026-11-30):
  split-conformal intervals for GBLUP/MLP/CNN/transformer on SIMULATED sesame panels; Gaussian plug-in; unseen subpop/env;
  conformal p-values (Jin&Candes) FDR control; "rule often advanced no lines".
  => Generic "conformal calibration for genomic prediction" is NOT novel. Any project must be positioned relative to this.

## 2026-12-09 — design additions made after the 2-panel quick pipeline test (logged for transparency; before any full-mode result)
The quick mode (wheat + bean, 2 traits, tiny replicates; a pipeline check, NOT a scientific result) showed that (a) the plain "naive
threshold" baseline is a weak straw man and (b) BH-controlled conformal selection frequently selects nothing in small panels.
Before launching the full run I therefore ADDED (no pre-registered primary comparison was changed or removed):
  * `truncation` baseline (breeder default: top 1-q fraction by predicted value), kept alongside the naive threshold rule;
  * `ucp_*` baselines: conformal p-values thresholded at alpha WITHOUT BH (per-candidate level; tests whether multiplicity control matters);
  * `*_gc` variants: group-aware calibration (calibration lines = whole pool groups disjoint from the training groups; GBLUP only), a
    competing remedy for the shift problem; `truncation_gc` is the matching group-trained model baseline;
  * `fdr_cond` (FDR given >=1 selection) as a secondary column in the unit table.
The primary comparisons C1-C6, alpha=0.2, q=0.8, calibration fraction 0.35 and m_cap=60 are unchanged from S1.
Full run is executed in two parts (small EasyGeSe panels first; maize + SoyNAM after their large downloads finish); tasks are resumable.
