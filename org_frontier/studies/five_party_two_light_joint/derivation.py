"""Table-only prediction of where the all-on state of (2,2,2,1,1) q=4 jumps from a joint cut of the two light voters to the full split.

No PyPhi / sia calls. Uses g_of and step from weighted_step_test/derivation.py.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from org_frontier.studies.weighted_step_test.derivation import g_of, step

W, Q = (2, 2, 2, 1, 1), 4
# Party-index bits 0, 1, 2 are the three weight-2 parties (uncut). The 4 configs
# with those three on are the inputs S still hears after the joint cut of P4 and P5.
HEAVY_ON = (7, 15, 23, 31)


def _g(eta):
    return g_of(W, Q, eta)


def g_marg(eta):
    """Mean of g over the 4 party states with all three weight-2 parties on."""
    g = _g(eta)
    return sum(g[x] for x in HEAVY_ON) / 4


def ratio_joint(eta):
    """Uncut/cut forward-probability ratio for the joint cut of the two light voters, all-on."""
    return _g(eta)[31] / g_marg(eta)


def predict_allon(eta):
    """ε* where the 3-part joint cut and the 6-part full partition have equal normalized scores.

    Closed form: 2(1 − ε) = ratio_joint(η)^{1/2}, i.e. ε* = 1 − (1/2) ratio^{1/2}.
    Raw-score jump factor at the crossing is 5/2 (norms 1/10 vs 1/25).
    """
    ratio = ratio_joint(eta)
    eps = 1 - 0.5 * (ratio ** (1 / 2))
    return {
        "state": "111111",
        "eta": eta,
        "eps": eps,
        "ratio": ratio,
        "ones_class": step(W, Q, eta, "ones"),
        "zeros_class": step(W, Q, eta, "zeros"),
        "g_all": float(_g(eta)[31]),
        "g_marg": g_marg(eta),
        "jump": 5 / 2,
    }


CASES = {
    "B10": dict(eta=0.10, window=(0.49561, 0.49671)),
    "B15": dict(eta=0.15, window=(0.49214, 0.49374)),
    "B20": dict(eta=0.20, window=(0.48893, 0.49093)),
    "B30": dict(eta=0.30, window=(0.48554, 0.48754)),
}


def predict_case(name):
    c = CASES[name]
    p = predict_allon(c["eta"])
    p.update(case=name, st=(1, 1, 1, 1, 1, 1), window=c["window"])
    return p


if __name__ == "__main__":
    for name in ("B10", "B15", "B20", "B30"):
        p = predict_case(name)
        print(
            f"{p['case']} 111111 eta={p['eta']} "
            f"pred={p['eps']:.16f} ones={p['ones_class']:.10f} "
            f"window=({p['window'][0]:.5f}, {p['window'][1]:.5f}]"
        )
