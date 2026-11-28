"""Post-hoc (not a scored hypothesis): bisect the OR4 and OR5 switch inside the one 0.0001 step found by run.py.

Run from the repo root:  python org_frontier/studies/or_switch_fine4/posthoc.py --write
The switch is the x where the quiet state stops having at least the target state's Phi (two-state call, as in run.py).
"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from org_frontier.studies.or_switch_fine4.run import build, phi_state

HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 1e-6
BRACKET = {4: (0.3208, 0.3209), 5: (0.2916, 0.2917)}
S2, S3 = 0.4090622, 0.357990


def quiet_wins(n, x):
    _, net = build(n, x)
    q = phi_state(net, n, (0,) * (n + 1))
    t = phi_state(net, n, (0,) + (1,) * n)
    return q >= t


def main():
    out = {}
    for n, (lo, hi) in BRACKET.items():
        assert quiet_wins(n, lo) and not quiet_wins(n, hi)
        while hi - lo > TOL:
            m = (lo + hi) / 2
            if quiet_wins(n, m):
                lo = m
            else:
                hi = m
        out[str(n)] = dict(lo=lo, hi=hi)
        print(f"OR{n} switch in ({lo:.7f}, {hi:.7f}]")
    sw = {2: S2, 3: S3, 4: out["4"]["hi"], 5: out["5"]["hi"]}
    steps = {f"{n}->{n + 1}": 1 / sw[n + 1] - 1 / sw[n] for n in (2, 3, 4)}
    ratios = {"3to4_over_2to3": steps["3->4"] / steps["2->3"], "4to5_over_3to4": steps["4->5"] / steps["3->4"]}
    print("steps of 1/x", steps)
    print("ratios", ratios)
    if "--write" in sys.argv:
        with open(os.path.join(HERE, "results", "posthoc.json"), "w") as f:
            json.dump(dict(bisect=out, steps=steps, ratios=ratios, tol=TOL), f, indent=1)


if __name__ == "__main__":
    main()
