"""Table-only prediction of where state 00000 jumps from the joint cut of the three weight-1 parties to the full split.

No PyPhi / sia calls. Uses g_of from the transition table.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from org_frontier.studies.weighted_step_test.derivation import g_of, step

W, Q = (3, 1, 1, 1), 4
# 16 * mean g = 7, 16 * (1 - mean g) = 9, for every η of this rule (same identity as early_offset_formula).
SUM_ONE_MINUS_G = 9
# Party-index bit 0 is the weight-3 party (g[1] is that party alone). P1 off: even indices.
P1_OFF = (0, 2, 4, 6, 8, 10, 12, 14)


def _g(eta):
    return g_of(W, Q, eta)


def g_marg(eta):
    """Mean of g over the 8 party states with the weight-3 party off."""
    g = _g(eta)
    return sum(g[x] for x in P1_OFF) / 8


def ratio_joint(eta):
    """Uncut/cut forward-probability ratio for the joint cut of the three weight-1 parties, state 00000."""
    g = _g(eta)
    return (1 - g[0]) / (1 - g_marg(eta))


def predict_00000(eta):
    """ε* where the 4-part joint cut and the 5-part full partition have equal normalized scores.

    Closed form: 2(1 − ε) = ratio_joint(η)^{1/3}, i.e. ε* = 1 − (1/2) ratio^{1/3}.
    Raw-score jump factor at the crossing is 4/3 (norms 1/12 vs 1/16).
    """
    ratio = ratio_joint(eta)
    eps = 1 - 0.5 * (ratio ** (1 / 3))
    g = _g(eta)
    a, b = (1 - eps) ** 4, eps ** 4
    sel_c = (1 - g[0]) * a / (SUM_ONE_MINUS_G * (a + b))
    sel_e = (1 - g[0]) * a
    phi_joint = sel_c * math.log2(ratio)
    phi_full = sel_c * 4 * math.log2(2 * (1 - eps))
    return {
        "state": "00000",
        "eta": eta,
        "eps": eps,
        "ratio": ratio,
        "zeros_class": step(W, Q, eta, "zeros"),
        "ones_class": step(W, Q, eta, "ones"),
        "g_off": g[0],
        "g_marg": g_marg(eta),
        "sel_c": sel_c,
        "sel_e": sel_e,
        "phi_joint": phi_joint,
        "phi_full": phi_full,
        "jump": phi_full / phi_joint,
    }


# Locked cases. Windows are tight enough that the 4/3 jump is not washed out by the
# slow fall of Φ, and they contain the prediction but not (for C40) the ones-class place.
CASES = {
    "C10": dict(eta=0.10, window=(0.4877, 0.4907)),
    "C15": dict(eta=0.15, window=(0.4848, 0.4878)),
    "C20": dict(eta=0.20, window=(0.4833, 0.4863)),
    "C40": dict(eta=0.40, window=(0.4903, 0.4911)),
}


def predict_case(name):
    c = CASES[name]
    p = predict_00000(c["eta"])
    p.update(case=name, st=(0, 0, 0, 0, 0), window=c["window"])
    return p


if __name__ == "__main__":
    for name in ("C10", "C15", "C20", "C40"):
        p = predict_case(name)
        print(
            f"{p['case']} 00000 eta={p['eta']} "
            f"pred={p['eps']:.16f} zeros={p['zeros_class']:.10f} ones={p['ones_class']:.10f} "
            f"jump={p['jump']:.6f}"
        )
