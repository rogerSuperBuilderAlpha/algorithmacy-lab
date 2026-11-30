"""Table-only prediction of the all-off zeros-class place for F1 and (2,2,2,1,1).

No PyPhi / sia calls. Uses g_of and step from weighted_step_test/derivation.py.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from org_frontier.studies.weighted_step_test.derivation import g_of, step

# two-light joint configs with uncut heavies off, for the table comparison only
F1_TWO_LIGHT = (0, 4, 8, 12)
G_TWO_LIGHT = (0, 8, 16, 24)

CASES = {
    "F15": dict(w=(2, 2, 1, 1), q=4, eta=0.15, n=4, window=(0.49202, 0.49402), st=(0, 0, 0, 0, 0), jump=4, two_light=F1_TWO_LIGHT),
    "F30": dict(w=(2, 2, 1, 1), q=4, eta=0.30, n=4, window=(0.48412, 0.48612), st=(0, 0, 0, 0, 0), jump=4, two_light=F1_TWO_LIGHT),
    "G20": dict(w=(2, 2, 2, 1, 1), q=4, eta=0.20, n=5, window=(0.48607, 0.48707), st=(0, 0, 0, 0, 0, 0), jump=5, two_light=G_TWO_LIGHT),
    "G30": dict(w=(2, 2, 2, 1, 1), q=4, eta=0.30, n=5, window=(0.48057, 0.48257), st=(0, 0, 0, 0, 0, 0), jump=5, two_light=G_TWO_LIGHT),
}


def two_light_place(w, q, eta, configs, k=2):
    g = g_of(w, q, eta)
    g0 = float(g[0])
    gm = sum(g[x] for x in configs) / len(configs)
    r = (1 - g0) / (1 - gm)
    return 1 - 0.5 * (r ** (1 / k)), r


def predict_case(name):
    c = CASES[name]
    w, q, eta = c["w"], c["q"], c["eta"]
    zeros = step(w, q, eta, "zeros")
    ones = step(w, q, eta, "ones")
    joint_eps, joint_r = two_light_place(w, q, eta, c["two_light"])
    return dict(
        case=name,
        w=c["w"],
        q=c["q"],
        n=c["n"],
        eta=eta,
        st=c["st"],
        window=c["window"],
        jump=c["jump"],
        eps=zeros,
        zeros_class=zeros,
        ones_class=ones,
        two_light_eps=joint_eps,
        two_light_r=joint_r,
    )


if __name__ == "__main__":
    for name in ("F15", "F30", "G20", "G30"):
        p = predict_case(name)
        print(
            f"{p['case']} all-off eta={p['eta']} "
            f"pred={p['eps']:.16f} ones={p['ones_class']:.10f} "
            f"joint={p['two_light_eps']:.10f} "
            f"window=({p['window'][0]:.5f}, {p['window'][1]:.5f}]"
        )
