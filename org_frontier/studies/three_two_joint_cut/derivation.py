"""Table-only prediction of where the all-on state of (3,2,1,1,1) q=5 jumps from a joint cut of the three light voters to the full split.

No PyPhi / sia calls. Uses g_of and step from weighted_step_test/derivation.py.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from org_frontier.studies.weighted_step_test.derivation import g_of, step  # noqa: E402

W, Q = (3, 2, 1, 1, 1), 5
# Party-index bits 0 and 1 are the weight-3 and weight-2 parties (uncut).
# The 8 configs with those two on are the inputs S still hears after the
# joint cut of the three weight-1 parties (P3, P4, P5).
HEAVY_MED_ON = (3, 7, 11, 15, 19, 23, 27, 31)


def _g(eta):
    return g_of(W, Q, eta)


def g_marg(eta):
    """Mean of g over the 8 party states with the weight-3 and weight-2 parties on."""
    g = _g(eta)
    return sum(g[x] for x in HEAVY_MED_ON) / 8


def ratio_joint(eta):
    """Uncut/cut forward-probability ratio for the joint cut of the three light voters, all-on."""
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
    "A10": dict(eta=0.10, window=(0.48152, 0.48352)),
    "A15": dict(eta=0.15, window=(0.47603, 0.47753)),
    "A20": dict(eta=0.20, window=(0.47274, 0.47474)),
    "A30": dict(eta=0.30, window=(0.47268, 0.47368)),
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
            f"pred={p['eps']:.16f} ones={p['ones_class']:.16f} "
            f"window=({p['window'][0]:.5f}, {p['window'][1]:.5f}]"
        )
