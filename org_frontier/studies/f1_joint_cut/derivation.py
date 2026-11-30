"""Table-only prediction of where the all-on state of (2,2,1,1) q=4 jumps from a joint cut of the two light voters to the full split.

No PyPhi / sia calls. Uses g_of and step from weighted_step_test/derivation.py.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from org_frontier.studies.weighted_step_test.derivation import g_of, step

W, Q = (2, 2, 1, 1), 4
# Party-index bits 0 and 1 are the two weight-2 parties (uncut). The 4 configs
# with those two on are the inputs S still hears after the joint cut of P3 and P4.
P1_P2_ON = (3, 7, 11, 15)


def _g(eta):
    return g_of(W, Q, eta)


def g_marg(eta):
    """Mean of g over the 4 party states with both weight-2 parties on."""
    g = _g(eta)
    return sum(g[x] for x in P1_P2_ON) / 4


def ratio_joint(eta):
    """Uncut/cut forward-probability ratio for the joint cut of the two light voters, all-on."""
    return _g(eta)[15] / g_marg(eta)


def predict_allon(eta):
    """ε* where the 3-part joint cut and the 5-part full partition have equal normalized scores.

    Closed form: 2(1 − ε) = ratio_joint(η)^{1/2}, i.e. ε* = 1 − (1/2) ratio^{1/2}.
    Raw-score jump factor at the crossing is 2 (norms 1/8 vs 1/16).
    """
    ratio = ratio_joint(eta)
    eps = 1 - 0.5 * (ratio ** (1 / 2))
    return {
        "state": "11111",
        "eta": eta,
        "eps": eps,
        "ratio": ratio,
        "ones_class": step(W, Q, eta, "ones"),
        "zeros_class": step(W, Q, eta, "zeros"),
        "g_all": float(_g(eta)[15]),
        "g_marg": g_marg(eta),
        "jump": 2.0,
    }


CASES = {
    "A10": dict(eta=0.10, window=(0.47035, 0.47235)),
    "A15": dict(eta=0.15, window=(0.46205, 0.46405)),
    "A20": dict(eta=0.20, window=(0.45740, 0.45940)),
    "A30": dict(eta=0.30, window=(0.45830, 0.46030)),
}


def predict_case(name):
    c = CASES[name]
    p = predict_allon(c["eta"])
    p.update(case=name, st=(1, 1, 1, 1, 1), window=c["window"])
    return p


if __name__ == "__main__":
    for name in ("A10", "A15", "A20", "A30"):
        p = predict_case(name)
        print(
            f"{p['case']} 11111 eta={p['eta']} "
            f"pred={p['eps']:.16f} ones={p['ones_class']:.10f} "
            f"window=({p['window'][0]:.5f}, {p['window'][1]:.5f}]"
        )
