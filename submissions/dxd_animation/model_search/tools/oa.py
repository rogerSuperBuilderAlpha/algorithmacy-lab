#!/usr/bin/env python3
"""OpenAlex helper for the model-paper search (run of 2026-12-06). Standard library only; run with -I.

Every query is saved in full and logged, so the lead can test recall on the raw returns.

  python3 -I tools/oa.py q CHANNEL QID 'FILTER' [N]   run a works query, sorted by citations (N <= 200, default 50)
  python3 -I tools/oa.py show CHANNEL QID I [I ...]   print the saved abstracts of rows I of that query
  python3 -I tools/oa.py id DOI                        print the OpenAlex work id of a DOI
  python3 -I tools/oa.py source 'Journal name'         print matching OpenAlex source ids
  python3 -I tools/oa.py rec CHANNEL DOI [DOI ...]     fetch single records (citations, type, venue, abstract)

FILTER is an OpenAlex filter string, for example
  'title.search:jazz,abstract.search:lessons OR implications,cited_by_count:>150,type:article|review'
  'cites:W2100000000,cited_by_count:>150'            works that cite W...
  'cited_by:W2100000000'                             works that W... cites (its reference list)
  'primary_location.source.id:S123456,title_and_abstract.search:"lessons from"'

Output of q: RAW/CHANNEL/QID.tsv (doi, year, cites, type, venue, title, abstract) and one line in
RAW/CHANNEL/_log.tsv (date, qid, filter, total, returned), where RAW is
~/iit-playground/dxd_animation_local/model_search/raw. It prints only a compact numbered list.
"""
import datetime
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Raw returns hold publishers' abstracts, so they stay outside the public repository.
RAW = os.path.expanduser("~/iit-playground/dxd_animation_local/model_search/raw")
UA = {"User-Agent": "lit-search/1.0"}
API = "https://api.openalex.org/"
SELECT = "id,doi,display_name,publication_year,cited_by_count,type,primary_location,abstract_inverted_index"


def get(url):
    # Without a key OpenAlex charges a small daily budget shared by the whole IP address (found 6 Dec 2026).
    # If OPENALEX_API_KEY is set in the environment it is sent as a header; it is never printed or saved.
    headers = dict(UA)
    if os.environ.get("OPENALEX_API_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["OPENALEX_API_KEY"]
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            body = e.read()[:300].decode("utf-8", "replace")
            if e.code == 429 and "budget" in body.lower():
                sys.exit("OpenAlex daily budget used up (resets at midnight UTC). Stop querying and report this.")
            if e.code in (429, 500, 502, 503, 504) and attempt < 4:
                time.sleep(3 * (attempt + 1))
                continue
            sys.exit(f"HTTP {e.code} from OpenAlex: {body}")
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt < 4:
                time.sleep(3 * (attempt + 1))
                continue
            sys.exit(f"network error: {e}")


def abstract_of(inv):
    if not inv:
        return ""
    words = sorted((pos, w) for w, positions in inv.items() for pos in positions)
    return " ".join(w for _, w in words)


def clean(s):
    return " ".join(str(s or "").split())


def cmd_q(channel, qid, flt, n=50):
    n = max(1, min(int(n), 200))
    url = API + "works?" + urllib.parse.urlencode(
        {"filter": flt, "sort": "cited_by_count:desc", "per-page": n, "select": SELECT})
    data = get(url)
    time.sleep(0.4)
    rows = []
    for w in data.get("results", []):
        src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name")
        rows.append([clean((w.get("doi") or "").replace("https://doi.org/", "")) or clean(w.get("id")),
                     str(w.get("publication_year") or ""), str(w.get("cited_by_count") or 0),
                     clean(w.get("type")), clean(src), clean(w.get("display_name")),
                     clean(abstract_of(w.get("abstract_inverted_index")))])
    d = os.path.join(RAW, channel)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, qid + ".tsv"), "w", encoding="utf-8") as f:
        f.write("doi\tyear\tcites\ttype\tvenue\ttitle\tabstract\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    total = data.get("meta", {}).get("count", 0)
    with open(os.path.join(d, "_log.tsv"), "a", encoding="utf-8") as f:
        f.write("\t".join([datetime.date.today().isoformat(), qid, clean(flt), str(total), str(len(rows))]) + "\n")
    print(f"{channel}/{qid}: total {total}, saved {len(rows)}")
    for i, r in enumerate(rows, 1):
        mark = "" if r[6] else " [no abstract]"
        print(f"{i:>3} | {r[2]:>5} | {r[1]} | {r[4][:26]:<26} | {r[5][:105]}{mark}")


def cmd_show(channel, qid, idxs):
    with open(os.path.join(RAW, channel, qid + ".tsv"), encoding="utf-8") as f:
        rows = [line.rstrip("\n").split("\t") for line in f][1:]
    for i in idxs:
        r = rows[int(i) - 1]
        print(f"--- {i} | {r[0]} | {r[1]} | cites {r[2]} | {r[3]} | {r[4]}\n{r[5]}\nABSTRACT: {r[6] or '(none in OpenAlex)'}\n")


def cmd_id(doi):
    doi = doi.replace("https://doi.org/", "")
    w = get(API + "works/https://doi.org/" + urllib.parse.quote(doi, safe="/") + "?select=id,display_name,cited_by_count,publication_year")
    print(w["id"].rsplit("/", 1)[-1], "|", w.get("publication_year"), "|", w.get("cited_by_count"), "|", clean(w.get("display_name")))


def cmd_rec(channel, dois):
    """Single-record lookups. These still answer when the daily budget for list queries is spent."""
    d = os.path.join(RAW, channel)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "_rec.tsv"), "a", encoding="utf-8") as f:
        for doi in dois:
            doi = doi.replace("https://doi.org/", "").lower()
            try:
                w = get(API + "works/https://doi.org/" + urllib.parse.quote(doi, safe="/") + "?select=" + SELECT)
            except SystemExit as e:
                print(f"--- {doi}: no OpenAlex record ({str(e)[:60]})")
                continue
            time.sleep(0.3)
            src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name")
            ab = clean(abstract_of(w.get("abstract_inverted_index")))
            f.write("\t".join([doi, str(w.get("publication_year") or ""), str(w.get("cited_by_count") or 0),
                               clean(w.get("type")), clean(src), clean(w.get("display_name")), ab]) + "\n")
            print(f"--- {doi} | {w.get('publication_year')} | OpenAlex cites {w.get('cited_by_count')} | {w.get('type')} | {clean(src)}\n"
                  f"{clean(w.get('display_name'))}\nABSTRACT: {ab or '(none in OpenAlex)'}\n")


def cmd_source(name):
    data = get(API + "sources?" + urllib.parse.urlencode({"search": name, "per-page": 5, "select": "id,display_name,works_count,type"}))
    for s in data.get("results", []):
        print(s["id"].rsplit("/", 1)[-1], "|", s.get("type"), "|", s.get("works_count"), "|", clean(s.get("display_name")))


def main(argv):
    if len(argv) >= 4 and argv[0] == "q":
        cmd_q(argv[1], argv[2], argv[3], argv[4] if len(argv) > 4 else 50)
    elif len(argv) >= 4 and argv[0] == "show":
        cmd_show(argv[1], argv[2], argv[3:])
    elif len(argv) == 2 and argv[0] == "id":
        cmd_id(argv[1])
    elif len(argv) >= 3 and argv[0] == "rec":
        cmd_rec(argv[1], argv[2:])
    elif len(argv) == 2 and argv[0] == "source":
        cmd_source(argv[1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
