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


MAIN_TABLES = [  # (file, caption, columns)
    ("T1_dataset_summary", "Table 1. Panels analysed. n_train, n_cal and n_test are medians over tasks of the training, calibration and candidate set sizes.",
     ["Panel", "Species", "Genotyped lines (n)", "Markers (GRM)", "Traits analysed", "Median n_train", "Median n_cal", "Median n_test"]),
    ("T2_main_results_gblup", "Table 2. Main results (GBLUP; α = 0.2; benchmark = training 80th percentile). FDR and power are means over units (panel × trait × group) with panel-clustered 95% bootstrap intervals; bound = α(1 − π₁).",
     ["Regime", "Method", "Units", "FDR [95% CI]", "Power [95% CI]", "Mean no. selected", "P(no selection)", "FDR given >=1 selection", "Guarantee bound alpha(1-pi1)"]),
    ("T3_primary_comparisons", "Table 3. Pre-specified primary comparisons (paired two-sided Wilcoxon signed-rank test on unit-level means; Holm correction over C1–C6; mean difference with panel-clustered 95% bootstrap interval).", None),
    ("T5_ablation", "Table 4. Ablation of conformal selection components (GBLUP; α = 0.2).",
     ["Regime", "Method", "Units", "FDR [95% CI]", "Power [95% CI]", "P(no selection)", "FDR given >=1 selection"]),
    ("T11_targeted_calibration", "Table 5. Targeted calibration under held-out groups: 10 or 25 labelled candidates added to the calibration set (tc) versus matched control (ctl).", None),
    ("T25_oracle_ceiling", "Table 6. Ceilings for rules that rank candidates by the point prediction and may use the labels (oracles; not valid procedures; GBLUP, α = 0.2, q = 0.8).", None),
    ("T22_extension_crossfit", "Table 7. Exploratory (post hoc) cross-fitted conformal selection versus matched split rules (GBLUP; α = 0.2).", None),
]


def tables_md() -> str:
    out = ["## Tables\n"]
    for name, cap, cols in MAIN_TABLES:
        if (ROOT / "tables" / f"{name}.csv").exists():
            out.append(table_block(name, cap, cols))
    return "\n".join(out)


def main() -> None:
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
    pdf = subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(MS), str(docx)], capture_output=True, text=True)
    print("pdf:", "ok" if (MS / "Final_Manuscript.pdf").exists() else "FAILED " + pdf.stderr[-300:])
    audit_docx(docx, md)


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
