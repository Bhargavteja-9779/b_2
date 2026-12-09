"""Build the CSL-JSON bibliography for pandoc from the machine-verified citation records (supplementary/S3_citation_verification.json).
Only entries with status VERIFIED are written; a manuscript that cites anything else fails the build (see build_manuscript.py)."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ver = json.loads((ROOT / "supplementary" / "S3_citation_verification.json").read_text())
MANUAL = {   # entries verified via OpenAlex/arXiv/JMLR page whose volume/pages are not in the records; values checked against the sources noted in S3
    "jin2023": dict(type="article-journal", **{"container-title": "Journal of Machine Learning Research"}, volume="24", issue="244", page="1-41",
                    author=[dict(family="Jin", given="Ying"), dict(family="Candès", given="Emmanuel J.")], URL="https://www.jmlr.org/papers/v24/22-1176.html"),
    "chen2016": dict(type="paper-conference", **{"container-title": "Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining"},
                     page="785-794", author=[dict(family="Chen", given="Tianqi"), dict(family="Guestrin", given="Carlos")], DOI="10.1145/2939672.2939785"),
    "tibshirani2019": dict(type="paper-conference", **{"container-title": "Advances in Neural Information Processing Systems 32 (NeurIPS 2019)"},
                           author=[dict(family="Tibshirani", given="Ryan J."), dict(family="Barber", given="Rina Foygel"), dict(family="Candès", given="Emmanuel J."),
                                   dict(family="Ramdas", given="Aaditya")], URL="https://arxiv.org/abs/1904.06019"),
    "choi2026": dict(type="article", **{"container-title": "arXiv preprint"}, author=[dict(family="Choi", given="Seungjin")], DOI="10.48550/arXiv.2606.22336", URL="https://arxiv.org/abs/2606.22336"),
    "qin2025": dict(type="article", **{"container-title": "arXiv preprint"}, author=[dict(family="Qin", given="Jing"), dict(family="Liu", given="Yukun"), dict(family="Li", given="Moming"), dict(family="Huang", given="Chiung-Yu")], DOI="10.48550/arXiv.2502.16513", URL="https://arxiv.org/abs/2502.16513"),
    "holm1979": dict(type="article-journal", **{"container-title": "Scandinavian Journal of Statistics"}, volume="6", issue="2", page="65-70",
                     author=[dict(family="Holm", given="Sture")]),
}
TYPE = {"journal-article": "article-journal", "book": "book", "proceedings-article": "paper-conference", "posted-content": "article"}
out = []
for r in ver:
    if r["status"] != "VERIFIED":
        continue
    k = r["key"]
    m = r.get("meta", {})
    clean = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip().replace(" -values", "-values")
    e = dict(id=k, type=TYPE.get(m.get("type"), "article-journal"), title=clean(r["found_title"]), issued={"date-parts": [[int(r["cited_year"])]]},
             **{"container-title": r.get("found_venue") or ""})
    e["author"] = [dict(family=a[0], given=a[1]) for a in m.get("authors", []) if a[0]]
    for f in ("volume", "issue", "page"):
        if m.get(f):
            e[f] = m[f]
    if r["source"] == "crossref" and r.get("found_doi"):
        e["DOI"] = r["found_doi"]
    if m.get("publisher") and e["type"] == "book":
        e["publisher"] = m["publisher"]
    if k in MANUAL:
        e.update(MANUAL[k])
        e["container-title"] = MANUAL[k].get("container-title", e["container-title"])
    out.append(e)
(ROOT / "manuscript" / "build" / "references.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(len(out), "entries")
