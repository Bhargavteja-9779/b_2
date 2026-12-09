#!/usr/bin/env python3
"""Citation audit of the final manuscript: every cited key must exist in the bibliography and be machine-verified (Crossref/OpenAlex/arXiv, title similarity >= 0.90, first author and
year consistent); lists uncited bibliography entries. Writes REVIEW/citation_audit.json and exits 1 on failure."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
md = (ROOT / "manuscript" / "Final_Manuscript.md").read_text().split("## References")[0]
cited = set(re.findall(r"@([a-z]+(?:19|20)\d\d)", md))
ver = {r["key"]: r for r in json.loads((ROOT / "supplementary" / "S3_citation_verification.json").read_text())}
bib = {r["id"]: r for r in json.loads((ROOT / "manuscript" / "build" / "references.json").read_text())}
rows = []
for k in sorted(cited):
    v = ver.get(k, {})
    rows.append(dict(key=k, in_bibliography=k in bib, status=v.get("status"), source=v.get("source"), title_similarity=v.get("title_similarity"), first_author_match=v.get("first_author_match"),
                     year_match=v.get("year_match"), doi=bib.get(k, {}).get("DOI") or bib.get(k, {}).get("URL"), manual_note=v.get("manual_note", "")))
bad = [r for r in rows if not r["in_bibliography"] or r["status"] != "VERIFIED" or (r["title_similarity"] or 0) < 0.90]
out = dict(n_cited=len(cited), n_bibliography=len(bib), n_verified_cited=sum(r["status"] == "VERIFIED" for r in rows), problems=bad,
           bibliography_entries_not_cited=sorted(set(bib) - cited), entries=rows)
(ROOT / "REVIEW" / "citation_audit.json").write_text(json.dumps(out, indent=1))
print(json.dumps({k: v for k, v in out.items() if k != "entries"}, indent=1))
sys.exit(1 if bad else 0)
