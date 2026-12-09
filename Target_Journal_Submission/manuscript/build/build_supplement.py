#!/usr/bin/env python3
"""Assemble the Supplementary Material (notes, tables, figures) from the machine-generated tables and notes -> supplementary/Supplementary_Material.docx"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import supp_map  # noqa: E402

SUP = ROOT / "supplementary"


def demote(md: str, by: int = 2) -> str:
    return re.sub(r"^(#+) ", lambda m: "#" * (len(m.group(1)) + by) + " ", md, flags=re.M)


def main() -> None:
    out = ["---\ntitle: \"Supplementary Material: Conformal selection for advancing breeding candidates on real genomic panels\"\n---\n"]
    out.append("## Supplementary Notes\n")
    for i, (f, title) in enumerate([("S1_topic_selection_novelty_and_preregistration.md", "Topic selection, novelty assessment and pre-registration"),
                                    ("S2_literature_matrix_and_novelty_defence.md", "Literature matrix and novelty defence")], 1):
        out.append(f"### Supplementary Note {i}. {title}\n")
        out.append(demote((SUP / f).read_text(), 3 if False else 2) + "\n")
    v = pd.read_csv(SUP / "S3_citation_verification.csv")
    keep = [c for c in ("key", "cited_author", "cited_year", "found_doi", "found_venue", "status", "source", "manual_note") if c in v.columns]
    out.append("### Supplementary Note 3. Citation verification\n")
    out.append("Every reference in the manuscript was looked up in Crossref, OpenAlex or arXiv by title and first author before it was cited; status VERIFIED means that DOI/identifier, first author, year and title agree with the record.\n")
    out.append("Table: Citation verification log.\n\n" + v[keep].fillna("").astype(str).apply(lambda c: c.str.slice(0, 90)).to_markdown(index=False) + "\n")
    out.append("## Supplementary Tables\n")
    for i, (srcs, cap) in enumerate(supp_map.SUPP_TABLES, 1):
        frames = []
        for s in srcs:
            f = ROOT / "tables" / f"{s}.csv"
            if not f.exists():
                continue
            d = pd.read_csv(f)
            if len(srcs) > 1:
                d.insert(0, "Model", "XGBoost" if "xgb" in s else "MLP")
            frames.append(d)
        if not frames:
            print("missing source for supplementary table", i, srcs)
            continue
        d = pd.concat(frames).fillna("")
        for c in d.columns:
            if d[c].dtype == float:
                d[c] = d[c].map(lambda x: f"{x:.3g}")
        out.append(f"Table: Table S{i}. {cap}\n\n" + d.to_markdown(index=False) + "\n")
    out.append("## Supplementary Figures\n")
    k = 0
    for stem, cap in supp_map.SUPP_FIGS:
        f = ROOT / "figures" / f"{stem}.png"
        if f.exists():
            k += 1
            out.append(f"![Figure S{k}. {cap}]({f}){{width=100%}}\n")
    for stem, cap in supp_map.SUPP_FIG_EXTRA:
        f = ROOT / f"{stem}.png"
        if f.exists():
            k += 1
            out.append(f"![Figure S{k}. {cap}]({f}){{width=100%}}\n")
    md = "\n".join(out)
    md = supp_map.resolve_refs(md)
    (SUP / "Supplementary_Material.md").write_text(md)
    docx = SUP / "Supplementary_Material.docx"
    r = subprocess.run(["pandoc", str(SUP / "Supplementary_Material.md"), "-o", str(docx), f"--reference-doc={HERE / 'reference.docx'}",
                        "--from", "markdown+pipe_tables+implicit_figures+yaml_metadata_block", "--resource-path", str(ROOT)], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr)
    print("built", docx, "figures:", k)


if __name__ == "__main__":
    main()
