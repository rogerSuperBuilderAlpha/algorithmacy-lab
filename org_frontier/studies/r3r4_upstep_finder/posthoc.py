"""Post-hoc (after results.json; not pre-registered): list every up-step the finder found, with the divisor D = eta(1 - 2 eta) / (0.5 - eps) it implies.

Run from the repo root: python org_frontier/studies/r3r4_upstep_finder/posthoc.py --write   (reads results/results.json, no Phi computed)
For the first up-step (the formula's) D should equal 4 - 2 eta; for the second up-steps there is no formula yet.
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
    ctl = [(0.25, u) for u in res["control"]["up_steps"]]
    allu = ctl + [(float(eta), u) for eta, e in res["etas"].items() for u in e["ups"]]
    for eta, u in sorted(allu, key=lambda t: (t[0], t[1]["bracket"][0])):
        mid = sum(u["bracket"]) / 2
        D = eta * (1 - 2 * eta) / (0.5 - mid)
        rows.setdefault(str(eta), []).append(dict(bracket=u["bracket"], ratio=u["ratio"], D=D, four_minus_two_eta=4 - 2 * eta))
        print(eta, [round(x, 7) for x in u["bracket"]], "ratio", round(u["ratio"], 3), "D", round(D, 4), "4-2eta", round(4 - 2 * eta, 4))
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(rows, indent=1) + "\n")


if __name__ == "__main__":
    main()
