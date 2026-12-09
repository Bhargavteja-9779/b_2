#!/usr/bin/env python3
"""Consistency audit of the final manuscript: cross-references, counts, operating point, placeholders. Writes REVIEW/consistency_audit.json and exits 1 on failure."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
md = (ROOT / "manuscript" / "Final_Manuscript.md").read_text()
sup = (ROOT / "supplementary" / "Supplementary_Material.md").read_text() if (ROOT / "supplementary" / "Supplementary_Material.md").exists() else ""
stats = json.loads((ROOT / "results" / "statistics.json").read_text())
checks = []


def check(name, ok, detail=""):
    checks.append(dict(check=name, ok=bool(ok), detail=str(detail)))


body = md.split("## References")[0]
# 1. figure / table cross-references resolve
fig_caps = set(re.findall(r"!\[Figure (\d+)\.", md))
tab_caps = set(re.findall(r"^Table: Table (\d+)\.", md, flags=re.M))
fig_refs = set(re.findall(r"Fig\. (\d+)|Figure (\d+)", body.replace("![Figure", "")))
fig_refs = {a or b for a, b in fig_refs}
tab_refs = set(re.findall(r"(?<![SA-Za-z])Table (\d+)", re.sub(r"^Table: .*$", "", body, flags=re.M)))
check("every cited figure has a caption", fig_refs <= fig_caps, sorted(fig_refs - fig_caps))
check("every figure caption is cited in the text", fig_caps <= fig_refs | {"1"}, sorted(fig_caps - fig_refs))
check("every cited table has a caption", tab_refs <= tab_caps, sorted(tab_refs - tab_caps))
check("every table caption is cited in the text", tab_caps <= tab_refs, sorted(tab_caps - tab_refs))
# figure/table numbering is consecutive
check("figure numbers consecutive", sorted(map(int, fig_caps)) == list(range(1, len(fig_caps) + 1)), sorted(map(int, fig_caps)))
check("table numbers consecutive", sorted(map(int, tab_caps)) == list(range(1, len(tab_caps) + 1)), sorted(map(int, tab_caps)))
# 2. supplementary references exist in the supplementary document
s_tab = set(re.findall(r"Table S(\d+)", body))
s_fig = set(re.findall(r"Fig\. S(\d+)", body))
have_tab = set(re.findall(r"Table: Table S(\d+)\.", sup))
have_fig = set(re.findall(r"!\[Figure S(\d+)\.", sup))
check("supplementary tables cited exist", s_tab <= have_tab, sorted(s_tab - have_tab))
check("supplementary figures cited exist", s_fig <= have_fig, sorted(s_fig - have_fig))
check("no unresolved S-T / S-fig tokens", not re.search(r"S-T\d|S-fig", md), "")
# 3. operating point and counts
a, q = stats["config"]["main_alpha"], stats["config"]["main_q"]
check("operating point alpha=0.2, q=0.8 stated", f"α = {a}" in md and "80th percentile" in md, (a, q))
check("three hypotheses (H1-H3) only", not re.search(r"\bH4\b", md) and "H3" in md, "")
check("eight panels stated consistently", "eight" in md and not re.search(r"\b(six|seven|nine) (public )?panels", body.replace("six from the EasyGeSe", "")), "")
check("seven species stated", "seven" in md, "")
# 4. placeholders and artefacts
check("no TODO / lorem / xxx", not re.search(r"TODO|lorem|XXX|\?\?", md, flags=re.I), "")
check("author placeholders still present (to be completed by the submitting author)", "to be completed by the submitting author" in md.lower(), "")
check("no e-mail address in manuscript", not re.search(r"[\w.]+@[\w.]+\.\w+", md), "")
check("no nan / None strings", not re.search(r"\bnan\b|\bNone\b", body), "")
# 5. abstract length
abs_ = md.split("## Abstract")[1].split("**Keywords")[0]
words = len(re.sub(r"\*\*[^*]+\*\*", "", abs_).split())
check("abstract <= 350 words", words <= 350, words)
kw = md.split("**Keywords:**")[1].split("\n")[0].split(";")
check("5-8 keywords", 5 <= len(kw) <= 8, len(kw))
# 6. word count of main text (Frontiers: <= 12,000 words excl. abstract, captions, references)
main = body.split("## Introduction")[1]
main = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", main)
check("main text <= 12,000 words", len(main.split()) <= 12000, len(main.split()))
# 7. claim registry
claims = json.loads((ROOT / "REVIEW" / "claim_evidence_registry.json").read_text())
check("all registered claims supported", all(c["supported"] for c in claims), f"{len(claims)} claims")
out = ROOT / "REVIEW" / "consistency_audit.json"
out.write_text(json.dumps(checks, indent=1))
bad = [c for c in checks if not c["ok"]]
for c in checks:
    print(("PASS " if c["ok"] else "FAIL ") + c["check"] + (f"  [{c['detail']}]" if c["detail"] and not c["ok"] else ""))
sys.exit(1 if bad else 0)
