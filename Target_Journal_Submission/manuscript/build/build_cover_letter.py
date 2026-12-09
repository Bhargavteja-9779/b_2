#!/usr/bin/env python3
"""Cover letter (DOCX) with numbers read from the result files; author details are placeholders for the submitting author."""
from __future__ import annotations

import sys
from pathlib import Path

import docx
from docx.shared import Pt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from numbers_api import Numbers  # noqa: E402
from results_text import _sc, _rem, _ncal_cl  # noqa: E402


def main() -> None:
    S = Numbers(ROOT)
    a = S.cfg_a
    d = docx.Document()
    st = d.styles["Normal"]
    st.font.name, st.font.size = "Times New Roman", Pt(11.5)
    d.add_paragraph("[Date]")
    d.add_paragraph("The Editors\nFrontiers in Plant Science — Plant Breeding section\nFrontiers Media S.A.")
    d.add_paragraph("Re: Original Research submission — “Conformal selection for advancing breeding candidates on real genomic panels: error control, power and relatedness shift”")
    d.add_paragraph("Dear Editors,")
    d.add_paragraph(
        "Breeding programmes decide, every cycle, which untested lines to advance to the next and more expensive trial stage. Such lists are produced almost "
        "universally by truncation selection on genomic predictions, which gives no statement about how many of the advanced lines are actually no better "
        "than the benchmark. Conformal selection offers a finite-sample bound on the false discovery rate (FDR) of exactly this kind of decision, but the bound "
        "assumes that candidates and calibration lines are exchangeable, which is rarely true in breeding, where candidates are less related to the labelled lines. "
        "To our knowledge it has not been measured on real crop panels, and the only crop-genomics study of conformal selection we are aware of, by Kumar et al. "
        "(2026) in your journal, used simulated data.")
    lg, sm = _sc(S, "large", "shift", "cs_clip_raw"), _sc(S, "small", "shift", "cs_clip_raw")
    lgr = _sc(S, "large", "random", "cs_clip_raw")
    gl = _rem(S, "large", "cs_clip_raw_gc minus cs_clip_raw", "fdr")
    d.add_paragraph(
        f"We evaluated conformal selection on eight public genotype–phenotype panels (seven species; GBLUP, XGBoost and a neural network) with random splits and with whole "
        f"genetic groups held out, using a protocol fixed before the experiments (duplicate-genotype-aware splitting, panel-clustered statistics, Holm-corrected primary tests). "
        f"Truncation selection advanced lists in which {S.pct('truncation', 'random', 'fdr')} (random splits) to {S.pct('truncation', 'shift', 'fdr')} (held-out groups) of the lines did not "
        f"exceed the benchmark. Conformal selection kept the FDR at {S.val('cs_clip_raw', 'random', 'fdr')} under random splits (bound {S.val('cs_clip_raw', 'random', 'bound')} at a nominal level of {a}), "
        f"but power was low ({S.val('cs_clip_raw', 'random', 'power')} and {S.val('cs_clip_raw', 'shift', 'power')}) and the list was empty in {S.pct('cs_clip_raw', 'random', 'p_no_selection')} and "
        f"{S.pct('cs_clip_raw', 'shift', 'p_no_selection')} of the replicates.")
    d.add_paragraph(
        f"Two of our three pre-specified hypotheses were not supported on average over all panels: relatedness shift did not inflate the FDR above the nominal level "
        f"(pooled FDR {S.val('cs_clip_raw', 'shift', 'fdr')}), and normalising scores by the GBLUP prediction-error variance brought no gain. A post hoc split of the panels, which we label "
        f"as such, shows that the average hid a contrast: in the six small panels (about 100–230 calibration lines) the rule was conservative under shift (FDR {sm['fdr']:.2f}, empty lists in {100 * sm['p_none']:.0f}% of the replicates), "
        f"whereas in maize and SoyNAM (more than 1,300 calibration lines) the FDR rose from {lgr['fdr']:.2f} under random splits to {lg['fdr']:.2f} under held-out groups, above the guarantee bound "
        f"(excess {lg['excess']:+.3f}, 95% interval {lg['excess_lo']:+.3f} to {lg['excess_hi']:+.3f}). Calibrating on held-out-group-like data reduced the FDR in those panels by {abs(gl['mean_diff']):.2f} at a similar loss of power. "
        f"{_ncal_cl(S)}Because the contrast rests on two large panels that also differ from the others in species and in the type of shift, we present it as a hypothesis-generating finding and report the failures of weighting, "
        f"variance normalisation and targeted labelling alongside it, because they bear directly on what breeders should do with conformal methods.")
    d.add_paragraph(
        "We believe the manuscript suits the Plant Breeding section: it addresses a methodological question in genomic selection with real data from several crops, "
        "reports an honest benchmark including negative findings, and ships a complete, reproducible code package (single command, fixed seeds, checksum-verified public data).")
    d.add_paragraph(
        "The manuscript has not been published and is not under consideration elsewhere. All analyses use public data (EasyGeSe, SoyNAM) under open licences. "
        "In accordance with the journal policy, we disclose that the analysis code, the experiments and the first draft of the text were produced with the assistance of a "
        "generative-AI agent under the direction of the submitting author; the author(s) have verified the results and references and take full responsibility for the content. "
        "Suggested reviewers can be provided on request. [Submitting author to confirm the statements above before submission.]")
    d.add_paragraph("Sincerely,\n[Corresponding author name, affiliation, e-mail]")
    out = ROOT / "manuscript" / "cover_letter.docx"
    d.core_properties.author = ""
    d.core_properties.last_modified_by = ""
    d.core_properties.title = "Cover letter"
    d.save(out)
    print("saved", out)


if __name__ == "__main__":
    main()
