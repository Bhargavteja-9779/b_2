#!/usr/bin/env python3
"""Merge measured acceptance timelines (PubMed/Crossref) with OpenAlex journal metadata -> journal_comparison.md/.csv.
OpenAlex 2-year mean citedness is a *proxy*; it is NOT the Clarivate JIF."""
import json, glob, os, time, urllib.request, csv
ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "journal_selection")
def oa(issn):
    url = f"https://api.openalex.org/sources?filter=issn:{issn}&select=display_name,host_organization_name,issn_l,is_in_doaj,apc_usd,summary_stats,works_count"
    for k in range(4):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "jcomp/1.0 (mailto:anon@example.com)"}), timeout=40))["results"]
            return r[0] if r else {}
        except Exception: time.sleep(2)
    return {}
rows = []
for f in sorted(glob.glob(os.path.join(ROOT, "pubmed_timeline_raw_part*.json"))) + [os.path.join(ROOT, "crossref_timeline_raw.json")]:
    if not os.path.exists(f): continue
    src = "PubMed history" if "pubmed" in f else "Crossref assertions"
    for r in json.load(open(f)):
        if "median_days" not in r: continue
        issn = (r.get("issns") or [r.get("issn")])[0]
        m = oa(issn); time.sleep(0.3)
        rows.append(dict(journal=r["journal"], issn=issn, publisher=m.get("host_organization_name", ""), source=src, n=r["n"],
                         median_days=r["median_days"], q25=r["q25"], q75=r["q75"], frac_le_72=r["frac_le_72"],
                         oa_2yr_mean_citedness=round((m.get("summary_stats") or {}).get("2yr_mean_citedness", float("nan")), 2),
                         oa_apc_usd=m.get("apc_usd", "")))
rows.sort(key=lambda x: x["median_days"])
with open(os.path.join(ROOT, "journal_comparison.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(f"{len(rows)} journals"); 
for r in rows: print(f"{r['median_days']:>4} {r['frac_le_72']:.2f} {r['oa_2yr_mean_citedness']:>5}  {r['journal'][:55]:55s} {r['publisher'][:30]}")
