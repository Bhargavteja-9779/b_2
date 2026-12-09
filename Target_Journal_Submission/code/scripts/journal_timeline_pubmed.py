#!/usr/bin/env python3
"""Empirical submission->acceptance timing of candidate journals from PubMed article-history dates.

For each journal we draw a seeded random sample of PubMed records published in a window,
parse <History> 'received' and 'accepted' dates, and report median / IQR of (accepted - received).
Caveat (stated in the manuscript's journal_verification.md): only *published* papers are observed
(survivorship), and PubMed history dates are publisher-deposited.
"""
import json, random, re, sys, time, urllib.parse, urllib.request, statistics as st
import xml.etree.ElementTree as ET
from datetime import date

EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
SEED, N_SAMPLE = 20261209, 220
WINDOW = "2025/01/01:2026/08/31[dp]"
EXCL = ' NOT (editorial[pt] OR comment[pt] OR news[pt] OR "published erratum"[pt] OR retraction of publication[pt] OR review[pt])'

def call(endpoint, params, tries=5):
    url = EU + endpoint + "?" + urllib.parse.urlencode(params)
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "journal-timeline/1.0"}), timeout=60) as r:
                return r.read()
        except Exception as e:
            time.sleep(1.5 * (k + 1))
    raise RuntimeError("failed " + url)

def pm_date(el):
    try:
        return date(int(el.findtext("Year")), int(el.findtext("Month")), int(el.findtext("Day")))
    except Exception:
        return None

def measure(name, issns):
    q = "(" + " OR ".join(f"{i}[IS]" for i in issns) + ") AND " + WINDOW + EXCL
    js = json.loads(call("esearch.fcgi", {"db": "pubmed", "term": q, "retmax": 9000, "retmode": "json"}))
    ids = js["esearchresult"]["idlist"]; total = int(js["esearchresult"]["count"])
    random.Random(SEED).shuffle(ids)
    ids = ids[:N_SAMPLE]
    durs = []; n_with = 0
    for i in range(0, len(ids), 100):
        xml = call("efetch.fcgi", {"db": "pubmed", "id": ",".join(ids[i:i+100]), "retmode": "xml"})
        root = ET.fromstring(xml)
        for art in root.iter("PubmedArticle"):
            rec = acc = None
            for d in art.iter("PubMedPubDate"):
                s = d.get("PubStatus")
                if s == "received": rec = pm_date(d)
                if s == "accepted": acc = pm_date(d)
            if rec and acc:
                n_with += 1
                dd = (acc - rec).days
                if 0 <= dd < 1000: durs.append(dd)
        time.sleep(0.4)
    if len(durs) < 15:
        return dict(journal=name, issns=issns, pubmed_records_in_window=total, sampled=len(ids), with_dates=n_with, note="insufficient history dates")
    durs.sort(); q1, q2, q3 = [durs[int(len(durs) * f)] for f in (0.25, 0.5, 0.75)]
    return dict(journal=name, issns=issns, pubmed_records_in_window=total, sampled=len(ids), with_dates=n_with,
                n=len(durs), median_days=q2, mean_days=round(st.mean(durs), 1), q25=q1, q75=q3,
                frac_le_72=round(sum(d <= 72 for d in durs) / len(durs), 3), p90=durs[int(len(durs) * 0.9)])

if __name__ == "__main__":
    cands = json.load(open(sys.argv[1]))
    out = []
    for c in cands:
        try:
            r = measure(c["name"], c["issns"])
        except Exception as e:
            r = dict(journal=c["name"], error=str(e))
        print(json.dumps(r), flush=True); out.append(r)
        time.sleep(0.5)
    json.dump(out, open(sys.argv[2], "w"), indent=1)
