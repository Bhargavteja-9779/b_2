# Review round 7 — Reviewer 7: scientific-writing / over-claiming reviewer

*Adversarial self-review by a simulated reviewer; not external peer review.*

**Method.** Full read of the compiled manuscript (`manuscript/Final_Manuscript.md`), plus an automated scan of the body text for assertion words (prove, demonstrate, always, novel, first, guarantee, significant, robust, optimal, confirm, show that, …). Each hit and each Discussion sentence was compared with the registered evidence (`REVIEW/claim_evidence_registry.json`).

| # | Severity | Finding | Resolution | Status |
|---|---|---|---|---|
| 7.1 | Major | Discussion, "Power and empty lists": "The power we measured … is in line with what prediction accuracies of r ≈ 0.6 allow for a threshold at the 80th percentile (Daetwyler et al.)". No computation or table supports this; the citation was decoration. | Sentence and citation removed; replaced by a statement tied to the oracle table (power of truncation selection and conformal selection side by side). | Fixed (unsupported claim removed) |
| 7.2 | Major | Abstract conclusion "Conformal selection avoids most of the false advances of truncation selection": under shift the per-list reduction is 52%, i.e. about half, not "most". | Replaced by the measured per-list counts (false advances per list: 3.4 versus 7.0 under shift, 1.1 versus 6.0 under random splits), generated from `REVIEW/review_checks.json`; claims A5/R6g. | Fixed |
| 7.3 | Major | "the large panels show that … the gap can reach the nominal level" implied a causal role of calibration–candidate distance (Barber et al.) that the design cannot establish (panel size, species and shift type are confounded; prevalence mechanism checked in round 3.2). | Reworded to "consistent with", the confound restated in the same paragraph. | Fixed |
| 7.4 | Major | "this is not a simulation artefact but the typical outcome on real panels" — an empty list occurred in 58% (random) to 63% (shift) of replicates on average, and in 76% (shift) in the small panels, but in 35–47% in the large panels. "Typical" is not defensible. | Replaced by the measured share for the small panels and "frequent outcome". | Fixed |
| 7.5 | Moderate | Conclusion "the guarantee could not be trusted once calibration data were plentiful" and the recommendation to calibrate on groups resembling deployment rested on two panels. | Reworded to "the FDR bound was not maintained in the two panels with plentiful calibration data"; the recommendation now starts "Our data suggest" and states that it rests on two large panels. | Fixed |
| 7.6 | Moderate | Rhetorical overstatement in the Introduction ("exactly the guarantee a breeder would like"). | "the kind of guarantee a breeder would want". | Fixed |
| 7.7 | Moderate | The abstract's list of negatives ("did not help") can be read as proof of no effect; the intervals are narrow around zero but come from small panels. | The PEV result is reported with its interval (C3 +0.004, CI +0.001 to +0.009) and a mechanistic reason (predictive SD varies little among candidates, CV 0.05); no claim beyond this setting is made. | Verified |
| 7.8 | Moderate | A sentence in Results said "power increased with calibration-set size" next to numbers showing the opposite (see round 2.4). | Rewritten and registered. | Fixed |
| 7.9 | Minor | Typography/format: "p = <0.001", "−0.00", mixed hyphen/minus. | Normalised for the whole manuscript at build time. | Fixed |
| 7.10 | Minor | Results paragraphs 3.3 and 3.5 are long. | Left as is for Frontiers' single-column format; each Results subsection starts with its question and ends with its answer. | Accepted |

**Reviewer verdict:** seven sentences were tightened or removed; none changed a number. Words remaining in the scan (e.g. "guarantee", "robust") occur in the technical sense or in negations ("no finite-sample guarantee is claimed").
