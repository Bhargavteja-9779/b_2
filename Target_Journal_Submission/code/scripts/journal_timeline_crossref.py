#!/usr/bin/env python3
"""Empirical submission->acceptance timing from Crossref 'received'/'accepted' assertions
(deposited by Springer Nature, Taylor & Francis, Wiley). Seeded sample via Crossref `sample`
is not seedable, so we instead page deterministically through results sorted by DOI and take
every k-th record. Same survivorship caveat as the PubMed script."""
import json, sys, time, urllib.request, urllib.parse, statistics as st
from datetime import datetime
FROM = "2025-01-01"; UNTIL = "2026-08-31"; TARGET = 200
def get(url):
    for k in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "journal-timeline/1.0 (mailto:anon@example.com)"})
            return json.load(urllib.request.urlopen(req, timeout=60))
        except Exception:
            time.sleep(4 * (k + 1))
    raise RuntimeError(url)
def parse(s):
    for f in ("%d %B %Y", "%Y-%m-%d", "%d %b %Y", "%B %d, %Y"):
        try: return datetime.strptime(s.strip(), f).date()
        except Exception: pass
    return None
def measure(name, issn):
    base = f"https://api.crossref.org/works?filter=issn:{issn},from-pub-date:{FROM},until-pub-date:{UNTIL},type:journal-article&select=DOI,assertion,title&rows=200"
    items, cursor = [], "*"
    for _ in range(3):
        d = get(base + "&cursor=" + urllib.parse.quote(cursor))
        m = d["message"]; items += m["items"]; cursor = m.get("next-cursor")
        if not m["items"] or len(items) >= 600: break
        time.sleep(1.5)
    total = d["message"]["total-results"]
    durs = []
    for it in items:
        a = {x.get("name"): x.get("value") for x in it.get("assertion", [])}
        r, c = parse(a.get("received", "")) if a.get("received") else None, parse(a.get("accepted", "")) if a.get("accepted") else None
        if r and c and 0 <= (c - r).days < 1000: durs.append((c - r).days)
    if len(durs) < 15: return dict(journal=name, issn=issn, total_in_window=total, note="insufficient dates", n=len(durs))
    durs.sort(); n = len(durs)
    return dict(journal=name, issn=issn, total_in_window=total, n=n, median_days=durs[n // 2], mean_days=round(st.mean(durs), 1),
                q25=durs[n // 4], q75=durs[3 * n // 4], frac_le_72=round(sum(d <= 72 for d in durs) / n, 3), p90=durs[int(n * .9)])
if __name__ == "__main__":
    c = json.load(open(sys.argv[1])); out = []
    for j in c:
        try: r = measure(j["name"], j["issn"])
        except Exception as e: r = dict(journal=j["name"], error=str(e))
        print(json.dumps(r), flush=True); out.append(r); time.sleep(2)
    json.dump(out, open(sys.argv[2], "w"), indent=1)
