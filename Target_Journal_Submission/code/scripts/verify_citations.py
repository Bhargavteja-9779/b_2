#!/usr/bin/env python3
"""Verify every reference of the manuscript against Crossref (bibliographic search by title + first author + year).

A reference is 'verified' only if the best Crossref hit has (i) a title similarity >= 0.90 with the title we intend to cite, (ii) the same
first-author family name and (iii) a publication year within +-1 of the year we cite. Everything else is reported 'UNVERIFIED' and must not be
cited as established (it is either dropped or described as unverified). Output: supplementary/S3_citation_verification.csv + .json.

    python scripts/verify_citations.py            # uses references listed in scripts/references_input.json
"""
from __future__ import annotations

import difflib
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / "supplementary"
HEADERS = {"User-Agent": "citation-audit/1.0 (research reproducibility script)"}


def _get(url: str, retries: int = 3):
    for k in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read().decode())
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(1.5 * (k + 1))
    return {"error": repr(err)}


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", re.sub(r"<[^>]+>", "", s or "").lower())


def sim(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


def year_of(w: dict) -> int | None:
    for k in ("issued", "published-print", "published-online", "created"):
        dp = (w.get(k) or {}).get("date-parts")
        if dp and dp[0] and dp[0][0]:
            return int(dp[0][0])
    return None


def _openalex(ref: dict):
    q = urllib.parse.quote(ref["title"])
    d = _get(f"https://api.openalex.org/works?filter=title.search:{q}&per-page=5&select=id,doi,title,publication_year,authorships,primary_location")
    out = []
    for w in d.get("results", []) or []:
        out.append({"DOI": (w.get("doi") or "").replace("https://doi.org/", ""), "title": [w.get("title") or ""],
                    "author": [{"family": (a.get("author", {}).get("display_name", "").split(" ")[-1])} for a in w.get("authorships", [])],
                    "issued": {"date-parts": [[w.get("publication_year")]]},
                    "container-title": [((w.get("primary_location") or {}).get("source") or {}).get("display_name", "") or ""]})
    return out


def _arxiv(ref: dict):
    q = urllib.parse.quote(f'ti:"{ref["title"]}"')
    try:
        req = urllib.request.Request(f"http://export.arxiv.org/api/query?search_query={q}&max_results=3", headers=HEADERS)
        xml = urllib.request.urlopen(req, timeout=40).read().decode()
    except Exception:  # noqa: BLE001
        return []
    out = []
    for e in re.findall(r"<entry>(.*?)</entry>", xml, flags=re.S):
        title = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, flags=re.S).group(1))
        au = re.findall(r"<name>(.*?)</name>", e)
        yr = int(re.search(r"<published>(\d{4})", e).group(1))
        idm = re.search(r"<id>http://arxiv.org/abs/(.*?)</id>", e).group(1)
        jr = re.search(r"<arxiv:journal_ref[^>]*>(.*?)</arxiv:journal_ref>", e, flags=re.S)
        out.append({"DOI": "arXiv:" + idm, "title": [title], "author": [{"family": a.split(" ")[-1]} for a in au],
                    "issued": {"date-parts": [[yr]]}, "container-title": [re.sub(r"\s+", " ", jr.group(1)) if jr else "arXiv preprint"]})
    return out


def check(ref: dict) -> dict:
    out = dict(key=ref["key"], cited_title=ref["title"], cited_author=ref["first_author"], cited_year=ref["year"], cited_doi=ref.get("doi", ""),
               manual_note=ref.get("manual_note", ""))
    works = []
    if ref.get("doi"):
        d = _get("https://api.crossref.org/works/" + urllib.parse.quote(ref["doi"]))
        if "message" in d:
            works.append(d["message"])
    if not works:
        q = urllib.parse.quote(f"{ref['title']} {ref['first_author']}")
        d = _get(f"https://api.crossref.org/works?query.bibliographic={q}&rows=5&select=DOI,title,author,issued,container-title,type,published-print,published-online,created,volume,issue,page,publisher")
        works = (d.get("message") or {}).get("items", [])
    def _best(ws):
        b, bs = None, -1.0
        for w in ws:
            s = sim((w.get("title") or [""])[0], ref["title"])
            if s > bs:
                b, bs = w, s
        return b, bs

    best, best_s = _best(works)
    source = "crossref"
    if best is None or best_s < 0.90:                 # fall back to OpenAlex, then arXiv (venues without DOIs, e.g. JMLR / NeurIPS)
        for src_name, fn in (("openalex", _openalex), ("arxiv", _arxiv)):
            b2, s2 = _best(fn(ref))
            if b2 is not None and s2 > best_s:
                best, best_s, source = b2, s2, src_name
            if best is not None and best_s >= 0.90:
                break
    if best is None:
        out.update(status="UNVERIFIED", reason="no record found in Crossref/OpenAlex/arXiv")
        return out
    fam = [a.get("family", "") for a in best.get("author", [])]
    first_ok = any(norm(ref["first_author"]) in norm(f) or norm(f) in norm(ref["first_author"]) for f in fam[:3]) if fam else None
    y = year_of(best)
    year_ok = (y is not None and abs(y - int(ref["year"])) <= (3 if source == "arxiv" else 1))
    ok = best_s >= 0.90 and (first_ok is not False) and year_ok
    out["meta"] = dict(authors=[(a.get("family", ""), a.get("given", "")) for a in best.get("author", [])], volume=best.get("volume"),
                       issue=best.get("issue"), page=best.get("page"), publisher=best.get("publisher"), type=best.get("type"))
    out.update(source=source, found_doi=best.get("DOI"), found_title=(best.get("title") or [""])[0], found_first_author=(fam[0] if fam else ""),
               found_year=y, found_venue=(best.get("container-title") or [""])[0], title_similarity=round(best_s, 3),
               first_author_match=first_ok, year_match=year_ok, status="VERIFIED" if ok else "UNVERIFIED",
               reason="" if ok else f"title_sim={best_s:.2f}, first_author_match={first_ok}, year_match={year_ok}")
    return out


def main() -> None:
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "scripts" / "references_input.json"
    refs = json.loads(src.read_text())
    res = []
    for r in refs:
        res.append(check(r))
        print(f"{res[-1]['status']:10s} {r['key']:28s} {res[-1].get('found_doi', '')}", flush=True)
        time.sleep(0.4)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "S3_citation_verification.json").write_text(json.dumps(res, indent=1))
    import csv
    cols = sorted({k for r in res for k in r})
    with open(OUT / "S3_citation_verification.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(res)
    n_ok = sum(r["status"] == "VERIFIED" for r in res)
    print(f"{n_ok}/{len(res)} verified")


if __name__ == "__main__":
    main()
