"""Post-hoc (after results.json; not pre-registered): every step of R3 whole Φ between eps = 0.400 and 0.499 at eta = 0.05, 0.12, 0.45.

Run from the repo root: python org_frontier/studies/r3r4_formula_test/posthoc.py --write
Grid step 0.001. A step is a neighbouring pair whose whole-Φ ratio is above 1.15 or below 1/1.15; each is bisected to 1e-6
around the geometric mean of its two grid values. R4 was equal to R3 at every pre-registered point, so only R3 is scanned.
"""
import argparse
import json
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from org_frontier.studies.maj3_other_rules.run import RULES, whole  # noqa: E402
from org_frontier.studies.r3r4_formula_test.run import formula  # noqa: E402

HERE = Path(__file__).parent
ETAS = (0.05, 0.12, 0.45)
GRID = [round(0.400 + 0.001 * i, 3) for i in range(100)]
TOL = 1e-6
RATIO = 1.15
W, Q = RULES["R3"]


def _w(a):
    return whole(W, Q, *a)


def bisect(eta, lo, hi, flo, fhi):
    mid = (flo * fhi) ** 0.5
    lo_high = flo > mid
    while hi - lo > TOL:
        m = (lo + hi) / 2
        if (whole(W, Q, eta, m) > mid) == lo_high:
            lo = m
        else:
            hi = m
    return lo, hi


def _b(a):
    return bisect(*a)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    out = {}
    with Pool(8) as pool:
        for eta in ETAS:
            vals = pool.map(_w, [(eta, e) for e in GRID])
            jobs, meta = [], []
            for i in range(len(GRID) - 1):
                r = vals[i + 1] / vals[i]
                if r > RATIO or r < 1 / RATIO:
                    jobs.append((eta, GRID[i], GRID[i + 1], vals[i], vals[i + 1]))
                    meta.append(dict(pair=[GRID[i], GRID[i + 1]], values=[vals[i], vals[i + 1]], ratio=r))
            for m, br in zip(meta, pool.map(_b, jobs)):
                m["bracket"] = list(br)
            out[str(eta)] = dict(formula=formula(eta), grid_values=dict(zip(map(str, GRID), vals)), steps=meta)
            print(eta, "formula", round(formula(eta), 7), [(round(m["bracket"][0], 7), round(m["ratio"], 3)) for m in meta], flush=True)
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
