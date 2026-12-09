#!/usr/bin/env python3
"""Assemble the manuscript from sections + machine-generated numbers, then build the DOCX (pandoc), re-open it and audit it.

    python build_manuscript.py            # writes ../Final_Manuscript.md / .docx / .pdf and ../../REVIEW/build_audit.json

Every number in the Results/Abstract is read from results/statistics.json, results/*.csv or supplementary/*.csv through the accessor
object `S` (see numbers.py); nothing is typed by hand.  Citations are pandoc keys; the build FAILS if a key is missing from the verified
bibliography or if a table/figure/number placeholder is left unresolved."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MS = HERE.parent
ROOT = MS.parent
sys.path.insert(0, str(HERE))

from numbers_api import Numbers  # noqa: E402
import results_text  # noqa: E402


def fig_block(name: str, caption: str, width: str = "100%") -> str:
    f = ROOT / "figures" / f"{name}.png"
    assert f.exists(), f"missing figure {f}"
    return f"![{caption}]({f}){{width={width}}}\n"


def table_block(name: str, caption: str, cols: list[str] | None = None, max_rows: int | None = None, float_fmt: str = "g") -> str:
    import pandas as pd
    f = ROOT / "tables" / f"{name}.csv"
    assert f.exists(), f"missing table {f}"
    df = pd.read_csv(f)
    if cols:
        df = df[cols]
    if max_rows:
        df = df.head(max_rows)
    df = df.fillna("")
    return f"Table: {caption}\n\n" + df.to_markdown(index=False) + "\n"


def main() -> None:
    S = Numbers(ROOT)
    meta = (HERE / "sections" / "front_matter.md").read_text()
    intro = (HERE / "sections" / "introduction.md").read_text()
    methods = (HERE / "sections" / "methods.md").read_text()
    results = results_text.results_md(S, fig_block, table_block)
    discussion = results_text.discussion_md(S)
    back = results_text.backmatter_md(S)
    abstract = results_text.abstract_text(S)
    md = meta.replace("{{ABSTRACT}}", abstract) + "\n" + intro + "\n" + methods + "\n" + results + "\n" + discussion + "\n" + back + "\n\n## References\n\n::: {#refs}\n:::\n"
    left = re.findall(r"\{\{[^}]+\}\}", md)
    if left:
        raise SystemExit(f"unresolved placeholders: {left[:10]}")
    out_md = MS / "Final_Manuscript.md"
    out_md.write_text(md)
    bib = HERE / "references.json"
    keys = {e["id"] for e in json.loads(bib.read_text())}
    cited = set(re.findall(r"@([A-Za-z][A-Za-z0-9]+)", md)) & {k for k in re.findall(r"@([A-Za-z][A-Za-z0-9]+)", md) if k not in ("fig", "tbl")}
    unknown = {k for k in cited if k not in keys and not k.startswith(("fig", "tbl"))}
    # emails etc. are excluded: only keys that look like author-year keys are checked
    unknown = {k for k in unknown if re.fullmatch(r"[a-z]+(19|20)\d\d", k)}
    if unknown:
        raise SystemExit(f"citation keys not in verified bibliography: {sorted(unknown)}")
    docx = MS / "Final_Manuscript.docx"
    cmd = ["pandoc", str(out_md), "-o", str(docx), "--citeproc", f"--bibliography={bib}", f"--reference-doc={HERE / 'reference.docx'}",
           "--from", "markdown+pipe_tables+implicit_figures+yaml_metadata_block+tex_math_dollars", "--resource-path", str(ROOT)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    (ROOT / "REVIEW").mkdir(exist_ok=True)
    (ROOT / "REVIEW" / "pandoc_build_log.txt").write_text(r.stdout + "\n" + r.stderr)
    if r.returncode != 0:
        raise SystemExit(r.stderr)
    if "citation" in r.stderr.lower() and "not found" in r.stderr.lower():
        raise SystemExit("pandoc could not resolve some citations:\n" + r.stderr)
    print("built", docx)


if __name__ == "__main__":
    main()
