"""POST HOC (not pre-registered), written after seeing the main run.

(a) List every partition tied at the minimum normalized φ in the two A-copy systems (8 nodes), with parts and raw φ.
(b) For 'isolate a set of listeners' partitions (each chosen listener alone, everything else together), report raw φ, normalization factor
    (normalized/raw), and how many of the cut links are real connections of the network.
Run from the repo root: python org_frontier/studies/a_copy_listener_cuts/post_hoc.py [--write] [--procs N]
"""
import argparse
import itertools
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from pyphi import new_big_phi  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.studies.a_copy_listener_cuts import run as r  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=6)
    a = ap.parse_args()
    out = {}
    for rule in ("AND", "OR"):
        sub, labels, n = r.build(rule, True)
        real = np.asarray(sub.cm)
        plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
        with Pool(a.procs, initializer=r.init, initargs=(rule, True)) as pool:
            rows = pool.map(r.ev, plist, chunksize=64)
        mn = min(x[0] for x in rows)
        tied = [i for i, x in enumerate(rows) if abs(x[0] - mn) < PHI_EPS]
        listing = []
        for i in tied:
            parts, links = r.describe(plist[i], labels, n)
            cm = plist[i].cut_matrix(n)
            listing.append(dict(parts=parts, raw=rows[i][1], normalized=rows[i][0], n_cut_links=int(cm.sum()), n_cut_real=int((cm * real).sum())))
        listing.sort(key=lambda d: (d["raw"], d["parts"]))
        out[rule] = listing
        for d in listing:
            print(f"{rule} tied: raw={d['raw']:.9f} norm={d['normalized']:.9f} cut links={d['n_cut_links']} real={d['n_cut_real']} parts={d['parts']}", flush=True)
        # isolate-a-set partitions
        lst = [labels.index(f"E{i}") for i in (1, 2, 3, 4)]
        want = {}
        for size in range(1, 5):
            for S in itertools.combinations(lst, size):
                want[frozenset([frozenset([s]) for s in S] + [frozenset(set(range(n)) - set(S))])] = S
        iso = []
        for i, p in enumerate(plist):
            key = frozenset(frozenset(q) for q in p.parts)
            if key in want:
                cm = p.cut_matrix(n)
                iso.append(dict(isolated=[labels[s] for s in want[key]], raw=rows[i][1], normalized=rows[i][0], norm_factor=rows[i][0] / rows[i][1] if rows[i][1] > 0 else None,
                                n_cut_links=int(cm.sum()), n_cut_real=int((cm * real).sum())))
        iso.sort(key=lambda d: (len(d["isolated"]), d["isolated"]))
        out[rule + "_isolate"] = iso
        for d in iso:
            print(f"{rule} isolate {d['isolated']}: raw={d['raw']:.9f} normalized={d['normalized']:.9f} cut links={d['n_cut_links']} real={d['n_cut_real']}", flush=True)
    if a.write:
        d = Path(__file__).with_name("results")
        d.mkdir(exist_ok=True)
        (d / "post_hoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
