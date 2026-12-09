# Journal comparison (55 journals measured; machine-generated table + notes)

**Constraint set by the requester:** maximum 72 days *submission → final acceptance*; Q1 in JCR; high impact; reputable (non-MDPI); OUP/Elsevier/Springer/Frontiers etc. all allowed.

**Method.** Publisher pages for OUP, ScienceDirect and Springer returned HTTP 403 / login redirects from the execution container, so the official
"median days" tables could not be read. Instead, actual submission→acceptance durations were **measured from article-level metadata** of papers
published 2025-01-01 … 2026-08-31: PubMed `History` received/accepted dates (seeded random sample of ≤220 research records per journal; reviews, editorials,
comments excluded) and Crossref `received`/`accepted` assertions (Springer Nature, Taylor & Francis, Wiley deposit them). Scripts:
`code/scripts/journal_timeline_pubmed.py`, `journal_timeline_crossref.py`, `journal_comparison_build.py`; raw outputs in this folder.
Elsevier, IOP and SAGE do not expose accepted dates in Crossref/PubMed for the engineering journals, so for those **acceptance time is unverified**
(third-party aggregators claim ≈107–117 days for *Journal of Energy Storage*; these are secondary and not used for selection).

**Caveats (important).** (i) Survivorship: only *published* papers are observed. (ii) A median is not a guarantee: for the selected journal 37 % of sampled papers took longer than 72 days.
(iii) OpenAlex "2-year mean citedness" is a *proxy* computed from OpenAlex citation links; it is **not** the Clarivate Journal Impact Factor and is shown only so that all rows are comparable.

| Journal | Publisher (OpenAlex) | Source | n | Median days (IQR) | % ≤ 72 d | OpenAlex 2-yr proxy | Decision |
|---|---|---|---|---|---|---|---|
| Frontiers in Plant Science | Frontiers Media | PubMed | 220 | 61 (44–90) | 63% | 7.15 | **SELECTED** |
| Frontiers in Microbiology | Frontiers Media | PubMed | 220 | 63 (45–92) | 62% | 6.94 | Median OK; not Q1 per aggregator listings and/or weaker topic fit (see notes) |
| Frontiers in Cell and Developmental Biology | Frontiers Media | PubMed | 220 | 64 (44–104) | 57% | 5.79 | Median OK; not Q1 per aggregator listings and/or weaker topic fit (see notes) |
| Frontiers in Physiology | Frontiers Media | PubMed | 219 | 65 (47–99) | 57% | 5.31 | Median OK; not Q1 per aggregator listings and/or weaker topic fit (see notes) |
| Frontiers in Nutrition | Frontiers Media | PubMed | 220 | 74 (56–106) | 48% | 6.95 | Median 74–98 d > 72 d cap |
| Frontiers in Immunology | Frontiers Media | PubMed | 220 | 75 (52–118) | 48% | 7.92 | Median 74–98 d > 72 d cap |
| Frontiers in Pharmacology | Frontiers Media | PubMed | 220 | 76 (53–113) | 47% | 6.33 | Median 74–98 d > 72 d cap |
| Frontiers in Endocrinology | Frontiers Media | PubMed | 220 | 76 (53–118) | 46% | 6.86 | Median 74–98 d > 72 d cap |
| Frontiers in Medicine | Frontiers Media | PubMed | 220 | 77 (54–118) | 48% | 4.77 | Median 74–98 d > 72 d cap |
| Frontiers in Bioengineering and Biotechnology | Frontiers Media | PubMed | 220 | 77 (50–104) | 46% | 6.85 | Median 74–98 d > 72 d cap |
| Frontiers in Public Health | Frontiers Media | PubMed | 220 | 77 (52–107) | 47% | 6.19 | Median 74–98 d > 72 d cap |
| Frontiers in Genetics | Frontiers Media | PubMed | 220 | 78 (55–123) | 46% | 3.54 | Median 74–98 d > 72 d cap |
| Frontiers in Neuroscience | Frontiers Media | PubMed | 220 | 80 (57–112) | 43% | 5.02 | Median 74–98 d > 72 d cap |
| Biosensors and Bioelectronics (Elsevier) | Elsevier BV | PubMed | 220 | 82 (58–112) | 40% | 11.62 | Median ≫ 72 d cap |
| Frontiers in Neurology | Frontiers Media | PubMed | 220 | 83 (60–126) | 42% | 4.25 | Median 74–98 d > 72 d cap |
| Frontiers in Neuroinformatics | Frontiers Media | PubMed | 86 | 88 (64–113) | 34% | 4.32 | Median 74–98 d > 72 d cap |
| Frontiers in Digital Health | Frontiers Media | PubMed | 220 | 91 (61–131) | 34% | 8.92 | Median 74–98 d > 72 d cap |
| Frontiers in Oncology | Frontiers Media | PubMed | 220 | 91 (59–141) | 34% | 3.98 | Median 74–98 d > 72 d cap |
| Computational and Structural Biotechnology Journal | American Association for the | PubMed | 219 | 94 (67–123) | 29% | 6.47 | Median ≫ 72 d cap |
| J Chem Inf Model (ACS) | American Chemical Society | PubMed | 16 | 94 (67–113) | 50% | 7.7 | Median ≫ 72 d cap |
| Frontiers in Cardiovascular Medicine | Frontiers Media | PubMed | 220 | 98 (67–160) | 30% | 3.76 | Median 74–98 d > 72 d cap |
| JAMIA (OUP) | Oxford University Press | PubMed | 213 | 118 (85–159) | 17% | 10.92 | Median ≫ 72 d cap |
| Briefings in Bioinformatics (OUP) | Oxford University Press | PubMed | 220 | 122 (89–160) | 12% | 9.26 | Median ≫ 72 d cap |
| Foods / Food Chemistry (Elsevier) | Elsevier BV | PubMed | 220 | 125 (101–165) | 6% | 11.32 | Median ≫ 72 d cap |
| Bioinformatics Advances (OUP) | Oxford University Press | PubMed | 216 | 131 (100–163) | 12% | 2.57 | Median ≫ 72 d cap |
| Journal of Cheminformatics (Springer) | BioMed Central | PubMed | 219 | 132 (102–171) | 6% | 11.1 | Median ≫ 72 d cap |
| Scientific Reports (Nature Portfolio) | Nature Portfolio | PubMed | 218 | 133 (91–209) | 14% | 6.65 | Median ≫ 72 d cap |
| npj Computational Materials | Nature Portfolio | Crossref | 583 | 139 (103–188) | 6% | 15.55 | Median ≫ 72 d cap |
| Bioinformatics (OUP) | Oxford University Press | PubMed | 188 | 146 (104–206) | 11% | 7.6 | Median ≫ 72 d cap |
| Complex & Intelligent Systems (Springer) | Springer Science+Business Me | Crossref | 595 | 149 (109–218) | 6% | 6.91 | Median ≫ 72 d cap |
| Computers in Biology and Medicine (Elsevier) | Elsevier BV | PubMed | 220 | 150 (108–217) | 8% | 9.83 | Median ≫ 72 d cap |
| Journal of Biomedical Informatics (Elsevier) | Elsevier BV | PubMed | 220 | 150 (116–187) | 3% | 8.67 | Median ≫ 72 d cap |
| BMC Bioinformatics | BioMed Central | PubMed | 220 | 150 (105–222) | 10% | 6.98 | Median ≫ 72 d cap |
| Journal of Medical Internet Research (JMIR) | JMIR Publications | PubMed | 220 | 151 (81–214) | 21% | 12.92 | Median ≫ 72 d cap |
| Computer Methods and Programs in Biomedicine (Elsevier) | Elsevier BV | PubMed | 220 | 155 (114–215) | 4% | 7.96 | Median ≫ 72 d cap |
| NAR Genomics and Bioinformatics (OUP) | Oxford University Press | PubMed | 220 | 156 (119–202) | 6% | 4.25 | Median ≫ 72 d cap |
| npj Digital Medicine (Nature Portfolio) | Nature Portfolio | PubMed | 220 | 160 (113–228) | 9% | 28.09 | Median ≫ 72 d cap |
| Journal of Forecasting? Int J Forecasting skip -> Precision Agriculture (Springer) | Springer Science+Business Me | Crossref | 157 | 161 (120–217) | 8% | 10.06 | Median ≫ 72 d cap |
| Scientific Data (Nature Portfolio) | Nature Portfolio | PubMed | 220 | 162 (117–227) | 4% | 10.35 | Median ≫ 72 d cap |
| Patterns (Cell Press) | Elsevier BV | PubMed | 139 | 167 (127–209) | 3% | 17.18 | Median ≫ 72 d cap |
| Journal of Intelligent Manufacturing (Springer) | Springer Science+Business Me | Crossref | 408 | 167 (126–225) | 5% | 10.05 | Median ≫ 72 d cap |
| Structural Control and Health Monitoring (Wiley) | Wiley | Crossref | 363 | 180 (122–257) | 8% | 5.94 | Median ≫ 72 d cap |
| GigaScience (OUP) | University of Oxford | PubMed | 217 | 182 (132–232) | 9% | 7.56 | Median ≫ 72 d cap |
| JMIR Medical Informatics | JMIR Publications | PubMed | 220 | 187 (139–244) | 5% | 9.04 | Median ≫ 72 d cap |
| iScience (Cell Press) | Cell Press | PubMed | 219 | 188 (133–245) | 2% | 5.6 | Median ≫ 72 d cap |
| PLOS Computational Biology | Public Library of Science | PubMed | 212 | 203 (146–284) | 3% | 5.42 | Median ≫ 72 d cap |
| Journal of Big Data (Springer) | Springer Science+Business Me | Crossref | 467 | 213 (158–329) | 2% | 23.44 | Median ≫ 72 d cap |
| Communications Engineering (Nature) | Springer Science+Business Me | Crossref | 407 | 214 (165–303) | 2% | 9.03 | Median ≫ 72 d cap |
| Int J Production Research (T&F) | Taylor & Francis | Crossref | 578 | 216 (158–295) | 2% | 12.84 | Median ≫ 72 d cap |
| Communications Biology | Nature Portfolio | PubMed | 219 | 227 (175–303) | 0% | 7.18 | Median ≫ 72 d cap |
| Nature Communications | Nature Portfolio | Crossref | 578 | 234 (164–308) | 3% | 20.74 | Median ≫ 72 d cap |
| Wind Energy (Wiley) | Wiley | Crossref | 139 | 235 (166–323) | 0% | 4.21 | Median ≫ 72 d cap |
| Artificial Intelligence in Medicine (Elsevier) | Elsevier BV | PubMed | 220 | 288 (193–381) | 0% | 12.56 | Median ≫ 72 d cap |
| JMIR mHealth and uHealth | JMIR Publications | PubMed | 219 | 289 (217–376) | 3% | 9.71 | Median ≫ 72 d cap |
| Genome Biology | BioMed Central | PubMed | 218 | 289 (210–391) | 0% | 12.01 | Median ≫ 72 d cap |

## Notes on the decision
* **No OUP, Elsevier, Springer Nature, Wiley, T&F, Cell Press, ACS or JMIR journal in the sample has a median ≤ 72 days** (their medians are 94–289 days). OUP titles
  (Bioinformatics 146 d, Briefings in Bioinformatics 122 d, GigaScience 182 d, JAMIA 118 d) were examined first because the requester preferred OUP, and fail the cap clearly.
* Four Frontiers journals have measured medians ≤ 72 d: Plant Science (61), Microbiology (63), Cell & Developmental Biology (64), Physiology (65). Aggregator listings
  place Cell & Dev. Biol. in **Q2** (5.3, Q2); Microbiology and Physiology quartiles could not be confirmed as Q1. Frontiers in Plant Science is the only one listed as **Q1 (Plant Sciences)**.
* Other Frontiers journals (Immunology 75, Pharmacology 76, Medicine 77, Genetics 78, …) have medians just above the cap and so were rejected, even where JIF/quartile is higher.
* Rejected on scope even if fast: Frontiers in Microbiology/Physiology/Cell Dev. Biol. (no scientific fit with a plant-breeding ML study).
* IEEE Access was not assumed; it is outside the requested Q1 constraint (its JCR categories are generally Q2) and was not evaluated further.
