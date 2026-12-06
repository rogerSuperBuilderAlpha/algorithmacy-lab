#!/usr/bin/env python3
"""Check every quotation in a reading note against the local text of the paper. Run with -I.

  python3 -I tools/qc.py KEY [KEY ...]     check reads/KEY.md against the .txt files in the local store
  python3 -I tools/qc.py --all             check every note in reads/

It reuses the library's matcher (library/tools/quote_check.py): a quotation counts as found after
whitespace, hyphenation, quote-mark and diacritic normalisation. Every double-quoted string of 12 or more
characters in the note is checked. Measurement only; it writes nothing. Exit status 1 on any not-found.
"""
import glob
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "library", "tools"))
import quote_check as qc  # noqa: E402

STORE = os.path.expanduser("~/iit-playground/dxd_animation_local/pdfs/model_search")


def check(key):
    note = os.path.join(HERE, "reads", key + ".md")
    paths = sorted(glob.glob(os.path.join(STORE, key, "*.txt")))
    if not os.path.exists(note) or not paths:
        print(f"{key}: missing note or text")
        return 1
    body = qc.norm("\n".join(open(p, encoding="utf-8", errors="ignore").read() for p in paths))
    nospace = body.replace(" ", "")
    bad = 0
    quotes = qc.QUOTE.findall(open(note, encoding="utf-8").read())
    for q in quotes:
        v = qc.verdict(q, body, nospace)
        if v != "found":
            bad += v == "not-found"
            print(f"  {v:<14} {q[:90]}")
    print(f"{key}: {len(quotes)} quotations, {bad} not found")
    return bad


if __name__ == "__main__":
    args = sys.argv[1:]
    keys = [os.path.basename(p)[:-3] for p in sorted(glob.glob(os.path.join(HERE, "reads", "*.md")))] if args == ["--all"] else args
    if not keys:
        sys.exit(__doc__)
    sys.exit(1 if sum(check(k) for k in keys) else 0)
