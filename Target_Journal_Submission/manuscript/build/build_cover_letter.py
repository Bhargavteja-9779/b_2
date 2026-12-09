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
    d.add_paragraph(
        f"We evaluated conformal selection on eight public genotype–phenotype panels (seven species; GBLUP, XGBoost and a neural network) with random splits and with whole "
        f"genetic groups held out, using a pre-specified protocol with duplicate-genotype-aware splitting and panel-clustered statistics. Truncation selection advanced lists in which "
        f"{S.pct('truncation', 'random', 'fdr')} (random splits) to {S.pct('truncation', 'shift', 'fdr')} (held-out groups) of the lines did not exceed the benchmark; conformal selection "
        f"kept the FDR at {S.val('cs_clip_raw', 'random', 'fdr')} and {S.val('cs_clip_raw', 'shift', 'fdr')} at a nominal level of {a}, including under relatedness shift, but at the price of power "
        f"({S.val('cs_clip_raw', 'random', 'power')} and {S.val('cs_clip_raw', 'shift', 'power')}) and of empty lists in {S.pct('cs_clip_raw', 'random', 'p_no_selection')} and "
        f"{S.pct('cs_clip_raw', 'shift', 'p_no_selection')} of the replicates. Two of our three pre-specified hypotheses were not supported: relatedness shift did not inflate the FDR on average, and "
        f"normalising the scores by the GBLUP prediction-error variance brought no gain. We report these negative results, together with the failure of weighting, "
        f"group-aware calibration and targeted labelling to improve the trade-off, because they bear directly on what breeders should do with conformal methods.")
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
    d.save(out)
    print("saved", out)


if __name__ == "__main__":
    main()
