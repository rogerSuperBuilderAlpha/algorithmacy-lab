"""Post-hoc (after results.json; not pre-registered): does the boundary formula hold at more eta values?

Run from the repo root: python org_frontier/studies/maj3_boundary_test/posthoc.py --write
At each eta the step in eps is found on a 0.005 grid from 0.400 to 0.495 and bisected to 1e-6, as in run.py.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from org_frontier.studies.maj3_boundary_test.run import bisect, formula, steps, whole  # noqa: E402

HERE = Path(__file__).parent
ETAS = (0.05, 0.10, 0.20, 0.35, 0.40)
GRID = [round(0.400 + 0.005 * i, 3) for i in range(20)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    out = {}
    for eta in ETAS:
        vals = [whole(eta, e) for e in GRID]
        st = steps(GRID, vals)
        entry = {"formula": formula(eta), "steps": st}
        if st:
            lo, hi = bisect(lambda e: whole(eta, e), st[0][0], st[0][1])
            entry.update(bracket=[lo, hi], mid=(lo + hi) / 2, diff=abs((lo + hi) / 2 - formula(eta)))
        out[str(eta)] = entry
        print(eta, entry.get("bracket"), formula(eta), [round(s[2], 3) for s in st], flush=True)
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
