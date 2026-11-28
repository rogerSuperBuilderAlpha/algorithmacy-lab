"""Post-hoc (after results.json; not pre-registered): where are the steps of R3 and R4 away from the eps = 0.5 end, and is the boundary symmetric in eta?

Run from the repo root: python org_frontier/studies/maj3_other_rules/posthoc.py --write
For R3 and R4 at eta = 0.10, 0.15, ..., 0.40: whole Phi on eps = 0.400 ... 0.480 (step 0.005), the first step (ratio above 1.5 either way), then bisection to 1e-6.
Also records, for R1 and R2 at the three pre-registered eta, the values at 0.480, 0.485, 0.490, 0.495 (the end region).
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from org_frontier.studies.maj3_other_rules.run import RULES, is_step, whole  # noqa: E402

HERE = Path(__file__).parent
ETAS = [round(0.10 + 0.05 * i, 2) for i in range(7)]
GRID = [round(0.400 + 0.005 * i, 3) for i in range(17)]
TOL = 1e-6


def bisect(fn, lo, hi):
    flo, fhi = fn(lo), fn(hi)
    mid = (flo * fhi) ** 0.5
    lo_high = flo > mid
    while hi - lo > TOL:
        m = (lo + hi) / 2
        if (fn(m) > mid) == lo_high:
            lo = m
        else:
            hi = m
    return lo, hi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    out = {"steps": {}, "end_region": {}}
    for r in ("R3", "R4"):
        w, q = RULES[r]
        for eta in ETAS:
            vals = [whole(w, q, eta, e) for e in GRID]
            st = [(GRID[i], GRID[i + 1], vals[i], vals[i + 1]) for i in range(len(GRID) - 1) if is_step(vals[i], vals[i + 1])]
            entry = {"steps": st}
            if st:
                lo, hi = bisect(lambda e: whole(w, q, eta, e), st[0][0], st[0][1])
                entry.update(bracket=[lo, hi], ratio=st[0][3] / st[0][2] if st[0][2] > 0 else None)
            out["steps"][f"{r} eta={eta}"] = entry
            print(r, eta, entry.get("bracket"), entry.get("ratio"), flush=True)
    for r in ("R1", "R2"):
        w, q = RULES[r]
        for eta in (0.15, 0.25, 0.30):
            out["end_region"][f"{r} eta={eta}"] = {str(e): whole(w, q, eta, e) for e in (0.48, 0.485, 0.49, 0.495)}
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
