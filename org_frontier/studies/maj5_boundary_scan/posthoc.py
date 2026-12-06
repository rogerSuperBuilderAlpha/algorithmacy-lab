"""Post-hoc (after results.json; not pre-registered): does the MAJ5 step sit on eps* = 0.5 - eta(1 - 2 eta)/(n - 1) with n = 5, as MAJ3 does with n = 3?

Run from the repo root: python org_frontier/studies/maj5_boundary_scan/posthoc.py --write   (reads results/results.json, no Phi computed)
MAJ3: 0.5 - 0.25 * 0.5 / 2 = 0.4375 (= 0.5 - 0.5 eta + eta^2 at eta = 0.25, bisected in maj3_boundary_test). MAJ5: 0.5 - 0.25 * 0.5 / 4 = 0.46875.
"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).parent


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    res = json.loads((HERE / "results" / "results.json").read_text())
    lo, hi = res["bracket"]
    eta = 0.25
    out = {}
    for n in (3, 5):
        val = 0.5 - eta * (1 - 2 * eta) / (n - 1)
        out[f"n={n}"] = dict(formula=val, in_bracket=(lo <= val <= hi) if n == 5 else None)
    out["maj5_bracket"] = [lo, hi]
    out["maj5_step_ratio_on_grid"] = res["steps"][0][3] / res["steps"][0][2]
    print(out)
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
