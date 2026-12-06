#!/usr/bin/env python3
"""Merge the searchers' rows into the long list and run the recall test. Standard library only; run with -I.

  python3 -I tools/merge.py            print the recall test and the merged long list; write LONGLIST.tsv
  python3 -I tools/merge.py --quiet    the same, without printing the list

Reads rows/<channel>.tsv (what each searcher kept), excluded_dois.tsv, and the raw returns in
~/iit-playground/dxd_animation_local/model_search/raw/<channel>/. A row is one paper; rows found by more than
one channel are merged and their channels listed. Nothing is scored here: the lead screens the list by hand.
"""
import csv
import glob
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.expanduser("~/iit-playground/dxd_animation_local/model_search/raw")
TEST_SET = {  # SPEC section 4: the five controls the blind channels must return
    "10.1287/orsc.9.5.605": "1 jazz -> organizational learning",
    "10.1177/0170840604042412": "2 theatre improvisation -> organizations",
    "10.1145/169059.169284": "3 stage magic -> interface design",
    "10.1109/mis.2004.74": "5 teamwork -> automation",
    "10.1518/001872007779598037": "6 playbook -> supervisory control",
}
OTHER_CONTROLS = {"10.1136/bmj.320.7237.781": "4", "10.1038/nrn2473": "7",
                  "10.1111/j.1460-9592.2006.02239.x": "8", "10.1145/168642.168647": "9"}
BLIND = ("A", "B1", "B2", "C", "E", "F", "B3", "E2", "G")  # channel D starts from controls 1 and 2


def norm(doi):
    return doi.strip().lower().replace("https://doi.org/", "")


def read_rows():
    merged = {}
    for path in sorted(glob.glob(os.path.join(HERE, "rows", "*.tsv"))):
        channel = os.path.basename(path)[:-4]
        with open(path, encoding="utf-8") as f:
            lines = [ln for ln in f if not ln.startswith("#") and ln.strip()]
        for r in csv.DictReader(lines, delimiter="\t", quoting=csv.QUOTE_NONE):
            doi = norm(r.get("doi") or "")
            if not doi:
                continue
            m = merged.setdefault(doi, dict(r, doi=doi, channels=[]))
            m["channels"].append(channel)
            if len((r.get("evidence") or "")) > len(m.get("evidence") or ""):
                m["evidence"] = r["evidence"]
    return merged


def raw_hits():
    found = {}
    for path in glob.glob(os.path.join(RAW, "*", "*.tsv")):
        channel = os.path.basename(os.path.dirname(path))
        if channel.startswith("_") or os.path.basename(path).startswith("_"):
            continue
        with open(path, encoding="utf-8") as f:
            for ln in f:
                doi = norm(ln.split("\t", 1)[0])
                if doi in TEST_SET or doi in OTHER_CONTROLS:
                    found.setdefault(doi, set()).add(channel + "/" + os.path.basename(path)[:-4])
    return found


def main(quiet):
    with open(os.path.join(HERE, "excluded_dois.tsv"), encoding="utf-8") as f:
        excluded = {norm(ln.split("\t")[1]) for ln in f.readlines()[1:] if "\t" in ln}
    merged = read_rows()
    found = raw_hits()

    print("RECALL TEST (raw returns of the blind channels)")
    hit = 0
    for doi, label in TEST_SET.items():
        where = sorted(w for w in found.get(doi, ()) if w.split("/")[0] in BLIND)
        kept = [c for c in merged.get(doi, {}).get("channels", []) if c in BLIND]
        hit += bool(where)
        print(f"  control {label:<42} returned by: {', '.join(where) or 'NONE'} | kept in rows by: {', '.join(kept) or 'none'}")
    print(f"  => {hit} of {len(TEST_SET)} test controls returned (rule: at least 4)")
    for doi, label in OTHER_CONTROLS.items():
        where = sorted(found.get(doi, ()))
        print(f"  (control {label}, not in the test set: {', '.join(where) or 'not returned'})")

    rows = sorted(merged.values(), key=lambda r: -int(r.get("cites") or 0))
    out = os.path.join(HERE, "LONGLIST.tsv")
    cols = ["doi", "year", "venue", "type", "cites", "title", "source_craft", "target_field",
            "channels", "M3", "M4", "M5", "flag", "evidence", "note"]
    with open(out, "w", encoding="utf-8") as f:
        f.write("n\t" + "\t".join(cols) + "\n")
        for i, r in enumerate(rows, 1):
            flag = []
            if r["doi"] in excluded:
                flag.append("EXCLUDED")
            if r["doi"] in TEST_SET or r["doi"] in OTHER_CONTROLS:
                flag.append("control")
            r["flag"] = ",".join(flag)
            r["channels"] = "+".join(sorted(set(r["channels"])))
            f.write(str(i) + "\t" + "\t".join(" ".join(str(r.get(c) or "").split()) for c in cols) + "\n")
    per = {}
    for r in rows:
        for c in r["channels"].split("+"):
            per[c] = per.get(c, 0) + 1
    print(f"\nLONG LIST: {len(rows)} papers ({', '.join(f'{c} {n}' for c, n in sorted(per.items()))}); written to LONGLIST.tsv")
    if not quiet:
        for i, r in enumerate(rows, 1):
            print(f"{i:>3} | {r.get('cites'):>5} | {r.get('year')} | {(r.get('venue') or '')[:24]:<24} | {(r.get('title') or '')[:80]}\n"
                  f"      {r.get('source_craft')} -> {r.get('target_field')} | M3{r.get('M3')} M4{r.get('M4')} M5{r.get('M5')} | {r['channels']} {r['flag']}\n"
                  f"      {(r.get('evidence') or '')[:230]}")


if __name__ == "__main__":
    main("--quiet" in sys.argv)
