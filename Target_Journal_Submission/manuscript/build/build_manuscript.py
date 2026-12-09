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
import supp_map  # noqa: E402


def fig_block(name: str, caption: str, width: str = "100%") -> str:
    f = ROOT / "figures" / f"{name}.png"
    assert f.exists(), f"missing figure {f}"
    return f"![{caption}]({f}){{width={width}}}\n"


def table_block(name: str, caption: str, cols: list[str] | None = None, max_rows: int | None = None, float_fmt: str = "g", where: dict | None = None) -> str:
    import pandas as pd
    f = ROOT / "tables" / f"{name}.csv"
    assert f.exists(), f"missing table {f}"
    df = pd.read_csv(f)
    for col, vals in (where or {}).items():
        df = df[df[col].isin(vals)]
        assert len(df), f"row filter {col}={vals} removed every row of {name}"
    if cols:
        df = df[cols]
    if max_rows:
        df = df.head(max_rows)
    # display-only shortening (filters above use the original CSV labels)
    rg = {"Exchangeable (random split)": "Random split", "Covariate shift (held-out group)": "Held-out group"}
    for c in ("Regime",):
        if c in df.columns:
            df[c] = df[c].replace(rg)
    if "Stratum" in df.columns:
        df["Stratum"] = (df["Stratum"].astype(str).str.replace("large (median n_cal >= 1000)", "Large panels", regex=False)
                         .str.replace("small (median n_cal < 250)", "Small panels", regex=False)
                         .str.replace("/ random", "/ random split", regex=False).str.replace("/ shift", "/ held-out group", regex=False))
    df = df.rename(columns={"Guarantee bound alpha(1-pi1)": "Bound α(1−π₁)", "FDR given >=1 selection": "FDR if ≥1 selected", "Mean no. selected": "Mean no. selected",
                            "P(no selection)": "P(empty list)", "Rule (uses the labels; not a valid procedure)": "Rule (uses labels)"})
    for c in df.columns:
        if df[c].dtype.kind == "f":
            dec = 1 if str(c).startswith("Mean ") else 3
            df[c] = df[c].map(lambda v, d=dec: "" if v != v else f"{v:.{d}f}")
    df = df.fillna("")
    return f"Table: {caption}\n\n" + df.to_markdown(index=False) + "\n"


def tables_md() -> str:
    out = ["## Tables\n"]
    for k in results_text.TABS:
        stem, cap, cols, where = results_text.TABLES[k]
        if (ROOT / "tables" / f"{stem}.csv").exists():
            out.append(table_block(stem, results_text.TC(k) + " " + cap, cols, where=where))
        else:
            raise SystemExit(f"main-text table {k} ({stem}) is missing")
    return "\n".join(out)


def main() -> None:
    subprocess.run([sys.executable, str(ROOT / "code" / "scripts" / "review_checks.py")], check=True, capture_output=True)  # per-list yield, robustness of the size effect
    S = Numbers(ROOT)
    meta = (HERE / "sections" / "front_matter.md").read_text()
    intro = (HERE / "sections" / "introduction.md").read_text()
    methods = (HERE / "sections" / "methods.md").read_text()
    results = results_text.results_md(S, fig_block, table_block)
    discussion = results_text.discussion_md(S)
    back = results_text.backmatter_md(S)
    abstract = results_text.abstract_text(S)
    claims = results_text.save_claims(ROOT / "REVIEW" / "claim_evidence_registry.json")
    nwords = len(re.sub(r"\*\*[^*]+\*\*", "", abstract).split())
    assert nwords <= 350, f"abstract has {nwords} words (limit 350)"
    methods = methods.replace("{{FIG1}}", fig_block("fig01_workflow", "Figure 1. Study workflow. Steps 1–3 prepare the data, the splits and the predictor, steps 4–6 (shaded) constitute conformal selection, and steps 7–8 evaluate it against the baselines. PEV = prediction-error variance; FDP = false discovery proportion; BH = Benjamini–Hochberg procedure.", "100%"))
    md = (meta.replace("{{ABSTRACT}}", abstract) + "\n" + intro + "\n" + methods + "\n" + results + "\n" + discussion + "\n" + back
          + "\n\n## References\n\n::: {#refs}\n:::\n\n" + tables_md())
    print(f"{len(claims)} claims supported; abstract {nwords} words")
    md = supp_map.resolve_refs(md)
    md = tidy_typography(md)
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
    fit_tables(docx)
    print("built", docx)
    pdf = subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(MS), str(docx)], capture_output=True, text=True)
    print("pdf:", "ok" if (MS / "Final_Manuscript.pdf").exists() else "FAILED " + pdf.stderr[-300:])
    audit_docx(docx, md)


def tidy_typography(md: str) -> str:
    """Typographic clean-up of machine-generated prose: 'p = <0.001' -> 'p < 0.001', '-0.00' -> '0.00', hyphen-minus before digits -> minus sign."""
    md = md.replace("p = <", "p < ")
    md = re.sub(r"(?<![\d.\w])-0\.00(?!\d)", "0.00", md)
    md = re.sub(r"(?<=[\s(\[])-(?=\d)", "\u2212", md)
    md = re.sub(r"(?<![\d.\w])[\u2212-]0\.000(?!\d)", "0.000", md)   # a negative value that rounds to zero at three decimals
    return md


def fit_tables(docx: Path) -> None:
    """Post-process pandoc tables: fixed layout, column widths from content (so numbers never break), repeated header rows, no row splitting."""
    import docx as dx
    from docx.shared import Inches
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    d = dx.Document(str(docx))
    sec = d.sections[0]
    avail = (sec.page_width - sec.left_margin - sec.right_margin) / 914400.0 if sec.page_width else 6.27  # inches
    ch = 0.060  # inches per character at 8 pt Times (average, conservative)
    pad = 0.14
    for t in d.tables:
        ncol = len(t.columns)
        nat, mn = [], []
        for ci in range(ncol):
            cells = [row.cells[ci].text for row in t.rows]
            longest_word = max((len(w) for c in cells for w in c.replace("\n", " ").split()), default=1)
            nat.append(min(max(len(c) for c in cells), 30))
            mn.append(min(longest_word, 16))
        nat_w = [n * ch + pad for n in nat]
        min_w = [m * ch + pad for m in mn]
        if sum(nat_w) <= avail:
            scale = avail / sum(nat_w)
            w = [x * scale for x in nat_w]
        else:
            spare = avail - sum(min_w)
            extra = [max(a - b, 0) for a, b in zip(nat_w, min_w)]
            tot = sum(extra) or 1
            w = [m + (spare * e / tot if spare > 0 else 0) for m, e in zip(min_w, extra)]
            if spare <= 0:
                sc = avail / sum(min_w)
                w = [m * sc for m in min_w]
        tblPr = t._tbl.tblPr
        for el in tblPr.findall(qn("w:tblLayout")):
            tblPr.remove(el)
        lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
        for el in tblPr.findall(qn("w:tblW")):
            tblPr.remove(el)
        tw = OxmlElement("w:tblW"); tw.set(qn("w:w"), str(int(sum(w) * 1440))); tw.set(qn("w:type"), "dxa"); tblPr.append(tw)
        grid = t._tbl.tblGrid
        for gc, wi in zip(grid.findall(qn("w:gridCol")), w):
            gc.set(qn("w:w"), str(int(wi * 1440)))
        for ri, row in enumerate(t.rows):
            trPr = row._tr.get_or_add_trPr()
            if ri == 0:
                h = OxmlElement("w:tblHeader"); trPr.append(h)
            cs = OxmlElement("w:cantSplit"); trPr.append(cs)
            for ci, c in enumerate(row.cells):
                c.width = Inches(w[ci])
    d.save(str(docx))


def audit_docx(docx: Path, md: str) -> None:
    """Re-open the DOCX and check structure: headings, tables, figures, captions, unresolved citation/placeholder artefacts."""
    import docx as dx
    d = dx.Document(str(docx))
    paras = [p.text for p in d.paragraphs]
    text = "\n".join(paras)
    heads = [p.text for p in d.paragraphs if p.style.name.startswith("Heading")]
    problems = []
    for pat in (r"\[@", r"\?\?", r"\{\{", r"nan\b", r"\bNone\b", r"@[a-z]+(19|20)\d\d"):
        if re.search(pat, text):
            problems.append(f"pattern {pat!r} found in DOCX text")
    n_img = len(d.inline_shapes)
    n_fig_caps = len(re.findall(r"^Figure \d+\.", text, flags=re.M))
    n_tab = len(d.tables)
    n_tab_caps = len(re.findall(r"^Table \d+\.", text, flags=re.M))
    rep = dict(headings=heads, n_paragraphs=len(paras), n_tables=n_tab, n_table_captions=n_tab_caps, n_inline_images=n_img, n_figure_captions=n_fig_caps,
               words=len(text.split()), problems=problems)
    (ROOT / "REVIEW" / "docx_audit.json").write_text(json.dumps(rep, indent=1))
    print(json.dumps({k: v for k, v in rep.items() if k != "headings"}))
    if problems or n_tab != n_tab_caps or n_img != n_fig_caps:
        raise SystemExit(f"DOCX audit failed: {rep}")


if __name__ == "__main__":
    main()
