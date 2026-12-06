#!/usr/bin/env python3
"""Crossref helper for wave 1b of the model-paper search (6 Dec 2026). Standard library only; run with -I.

Wave 1 used OpenAlex list queries until its free daily budget ran out. Crossref has no such budget, but its
search is ranked by relevance and cannot filter on citations, so this tool fetches up to 100 results and
prints only those with enough Crossref citations. Crossref counts run lower than OpenAlex counts.

  python3 -I tools/cr.py q CHANNEL QID 'words' [--n 100] [--min 60] [--issn 0142-694X] [--container 'name'] [--bib]
  python3 -I tools/cr.py show CHANNEL QID I [I ...]     print the saved abstracts of rows I
  python3 -I tools/cr.py journal 'Journal name'         print matching ISSNs

q searches titles for the words (with --bib: titles, authors and venue together), journal articles and
proceedings papers only. It saves every returned row to RAW/CHANNEL/QID.tsv (doi, year, cites, type, venue,
title, abstract) and logs the query in RAW/CHANNEL/_log.tsv, where RAW is
~/iit-playground/dxd_animation_local/model_search/raw. Row numbers in the printed list are row numbers in the
saved file.
"""
import argparse
import datetime
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

RAW = os.path.expanduser("~/iit-playground/dxd_animation_local/model_search/raw")
UA = {"User-Agent": "lit-search/1.0"}
API = "https://api.crossref.org/"


def get(url):
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < 4:
                time.sleep(4 * (attempt + 1))
                continue
            sys.exit(f"HTTP {e.code} from Crossref: {e.read()[:300].decode('utf-8', 'replace')}")
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt < 4:
                time.sleep(4 * (attempt + 1))
                continue
            sys.exit(f"network error: {e}")


def clean(s):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", str(s or ""))).split())


def cmd_q(a):
    params = {("query.bibliographic" if a.bib else "query.title"): a.words, "rows": max(1, min(a.n, 100)),
              "select": "DOI,title,is-referenced-by-count,container-title,issued,type,abstract"}
    flt = ["type:journal-article", "type:proceedings-article"]
    if a.issn:
        flt.append("issn:" + a.issn)
    params["filter"] = ",".join(flt)
    if a.container:
        params["query.container-title"] = a.container
    msg = get(API + "works?" + urllib.parse.urlencode(params))["message"]
    time.sleep(1.0)
    rows = []
    for w in msg.get("items", []):
        year = ((w.get("issued") or {}).get("date-parts") or [[None]])[0][0]
        rows.append([clean(w.get("DOI")).lower(), str(year or ""), str(w.get("is-referenced-by-count") or 0),
                     clean(w.get("type")), clean((w.get("container-title") or [""])[0]),
                     clean((w.get("title") or [""])[0]), clean(w.get("abstract"))])
    d = os.path.join(RAW, a.channel)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, a.qid + ".tsv"), "w", encoding="utf-8") as f:
        f.write("doi\tyear\tcites\ttype\tvenue\ttitle\tabstract\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    what = "crossref " + ("bibliographic" if a.bib else "title") + ": " + a.words
    what += (" | issn " + a.issn if a.issn else "") + (" | container " + a.container if a.container else "")
    with open(os.path.join(d, "_log.tsv"), "a", encoding="utf-8") as f:
        f.write("\t".join([datetime.date.today().isoformat(), a.qid, what, str(msg.get("total-results", 0)), str(len(rows))]) + "\n")
    shown = [(i, r) for i, r in enumerate(rows, 1) if int(r[2]) >= a.min]
    print(f"{a.channel}/{a.qid}: fetched {len(rows)} by relevance; {len(shown)} have {a.min}+ Crossref citations")
    for i, r in sorted(shown, key=lambda x: -int(x[1][2])):
        mark = "" if r[6] else " [no abstract here]"
        print(f"{i:>3} | {r[2]:>5} | {r[1]} | {r[4][:26]:<26} | {r[5][:105]}{mark}")


def cmd_show(channel, qid, idxs):
    with open(os.path.join(RAW, channel, qid + ".tsv"), encoding="utf-8") as f:
        rows = [line.rstrip("\n").split("\t") for line in f][1:]
    for i in idxs:
        r = rows[int(i) - 1]
        print(f"--- {i} | {r[0]} | {r[1]} | Crossref cites {r[2]} | {r[3]} | {r[4]}\n{r[5]}\n"
              f"ABSTRACT: {r[6] or '(none in Crossref; use: python3 -I tools/oa.py rec CHANNEL ' + r[0] + ')'}\n")


def cmd_journal(name):
    msg = get(API + "journals?" + urllib.parse.urlencode({"query": name, "rows": 5}))["message"]
    for j in msg.get("items", []):
        print(",".join(j.get("ISSN") or []), "|", clean(j.get("title")), "|", (j.get("counts") or {}).get("total-dois"))


def main(argv):
    if argv and argv[0] == "q":
        p = argparse.ArgumentParser(prog="cr.py q")
        p.add_argument("channel"); p.add_argument("qid"); p.add_argument("words")
        p.add_argument("--n", type=int, default=100); p.add_argument("--min", type=int, default=60)
        p.add_argument("--issn"); p.add_argument("--container"); p.add_argument("--bib", action="store_true")
        cmd_q(p.parse_args(argv[1:]))
    elif len(argv) >= 4 and argv[0] == "show":
        cmd_show(argv[1], argv[2], argv[3:])
    elif len(argv) == 2 and argv[0] == "journal":
        cmd_journal(argv[1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
