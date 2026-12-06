#!/usr/bin/env python3
"""Print a page map of a paper's local text, for locators and word counts. Run with -I.

  python3 -I tools/pages.py KEY            one line per PDF page: words, first lines
  python3 -I tools/pages.py KEY N [N ...]  print the text of PDF pages N

Pages in the .txt are separated by form feeds (pdftotext and ocrmypdf both write them). The last lines give
the total word count and the word count before the reference list, when a line reading References, Notes or
Bibliography is found.
"""
import glob
import os
import re
import sys

STORE = os.path.expanduser("~/iit-playground/dxd_animation_local/pdfs/model_search")


def main(argv):
    if not argv:
        sys.exit(__doc__)
    paths = sorted(glob.glob(os.path.join(STORE, argv[0], argv[0] + ".txt")))
    if not paths:
        sys.exit("no text for " + argv[0])
    pages = open(paths[0], encoding="utf-8", errors="replace").read().split("\f")
    if len(argv) > 1:
        for n in argv[1:]:
            print(f"===== PDF page {n} =====\n{pages[int(n) - 1]}")
        return
    total, before_refs, seen = 0, None, 0
    for i, p in enumerate(pages, 1):
        lines = [" ".join(ln.split()) for ln in p.splitlines() if ln.strip()]
        words = len(p.split())
        for ln in p.splitlines():
            if before_refs is None and re.fullmatch(r"\s*(references|notes|bibliography|references and notes)\s*", ln, re.I) and i > len(pages) // 2:
                before_refs = total + len(p[:p.find(ln)].split())
        total += words
        if words:
            seen += 1
            print(f"PDF p.{i:>2} | {words:>5} words | {' / '.join(lines[:2])[:110]}")
    print(f"total words: {total} on {seen} pages")
    print(f"words before the reference list: {before_refs if before_refs is not None else 'heading not found; count by hand'}")


if __name__ == "__main__":
    main(sys.argv[1:])
