"""Table-only prediction of where the all-on state of (3,1,1,1,1) q=4 jumps from a joint cut of three light voters to the full split.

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

W, Q = (3, 1, 1, 1, 1), 4
# Party-index bit 0 is the weight-3 party; bit 1 is the uncut weight-1 party (P2, row 2).
# The 8 configs with those two on are the inputs S still hears after the joint cut of P3,P4,P5.
P1_P2_ON = (3, 7, 11, 15, 19, 23, 27, 31)


def _g(eta):
    return g_of(W, Q, eta)


def g_marg(eta):
    """Mean of g over the 8 party states with the weight-3 party and P2 on."""
    g = _g(eta)
    return sum(g[x] for x in P1_P2_ON) / 8


def ratio_joint(eta):
    """Uncut/cut forward-probability ratio for the joint cut of three light voters, all-on."""
    return _g(eta)[31] / g_marg(eta)


def predict_allon(eta):
    """ε* where the 4-part joint cut and the 6-part full partition have equal normalized scores.

    Closed form: 2(1 − ε) = ratio_joint(η)^{1/3}, i.e. ε* = 1 − (1/2) ratio^{1/3}.
    Raw-score jump factor at the crossing is 5/3 (norms 1/15 vs 1/25).
    """
    ratio = ratio_joint(eta)
    eps = 1 - 0.5 * (ratio ** (1 / 3))
    return {
        "state": "111111",
        "eta": eta,
        "eps": eps,
        "ratio": ratio,
        "ones_class": step(W, Q, eta, "ones"),
        "zeros_class": step(W, Q, eta, "zeros"),
        "g_all": float(_g(eta)[31]),
        "g_marg": g_marg(eta),
        "jump": 5 / 3,
    }


CASES = {
    "A10": dict(eta=0.10, window=(0.48715, 0.48915)),
    "A15": dict(eta=0.15, window=(0.48417, 0.48617)),
    "A20": dict(eta=0.20, window=(0.48273, 0.48473)),
    "A30": dict(eta=0.30, window=(0.48417, 0.48517)),
}


def predict_case(name):
    c = CASES[name]
    p = predict_allon(c["eta"])
    p.update(case=name, st=(1, 1, 1, 1, 1, 1), window=c["window"])
    return p


if __name__ == "__main__":
    for name in ("A10", "A15", "A20", "A30"):
        p = predict_case(name)
        print(
            f"{p['case']} 111111 eta={p['eta']} "
            f"pred={p['eps']:.16f} ones={p['ones_class']:.10f} "
            f"window=({p['window'][0]:.5f}, {p['window'][1]:.5f}]"
        )
