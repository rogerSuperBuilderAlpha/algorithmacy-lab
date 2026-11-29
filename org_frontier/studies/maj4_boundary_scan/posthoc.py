"""Post-hoc (after results.json; not pre-registered): the MAJ4 up-steps with the divisor D = eta(1 - 2 eta) / (0.5 - eps) each implies.

Run from the repo root: python org_frontier/studies/maj4_boundary_scan/posthoc.py --write   (reads results/results.json, no Phi computed)
Compare (D from the known brackets): MAJ3 D = 2 by its formula, MAJ5 D = 4.0 at eta = 0.25 (see maj5_formula_test/results/posthoc.json); the (n - 1) divisor would give 3 for n = 4. No formula is claimed for MAJ4.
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
    rows = {}
    for eta, e in res["etas"].items():
        for u in e["ups"]:
            mid = sum(u["bracket"]) / 2
            D = float(eta) * (1 - 2 * float(eta)) / (0.5 - mid)
            rows.setdefault(eta, []).append(dict(bracket=u["bracket"], ratio=u["ratio"], D=D, one_minus_2eps=1 - 2 * mid, half_minus_eps=0.5 - mid))
            print(eta, [round(x, 7) for x in u["bracket"]], "ratio", round(u["ratio"], 3), "D", round(D, 4), "0.5-eps", round(0.5 - mid, 6))
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(rows, indent=1) + "\n")


if __name__ == "__main__":
    main()
