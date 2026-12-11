"""Compute every form row for ergodic_core_components (B4). Writes results/forms_n{3,4}.csv.

python org_frontier/studies/ergodic_core_components/run.py --jobs 4
"""

from __future__ import annotations

import argparse
import csv
import os
import sys
import time
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import forms  # noqa: E402

FIELDS = ["n", "spec", "med_indegree", "n_attractors", "basin_entropy",
          "has_complex", "core", "core_phi", "s_in_core"]
RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")


def _work(args):
    n, spec = args
    return forms.measure(n, spec)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    os.makedirs(RES, exist_ok=True)
    for n, specs in ((3, list(forms.n3_specs())), (4, forms.n4_specs())):
        t = time.time()
        with Pool(a.jobs) as p:
            rows = p.map(_work, [(n, s) for s in specs], chunksize=8)
        path = os.path.join(RES, f"forms_n{n}.csv")
        with open(path, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=FIELDS)
            w.writeheader()
            w.writerows(rows)
        print(f"n={n} forms={len(rows)} seconds={time.time() - t:.2f} jobs={a.jobs} -> {path}", flush=True)


if __name__ == "__main__":
    main()
