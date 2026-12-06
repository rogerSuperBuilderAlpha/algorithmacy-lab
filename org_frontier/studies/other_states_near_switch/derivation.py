"""Table-only predictions for all-off and for state 11110 of (3,1,1,1) q=4, near the early-offset switches.

No PyPhi / sia calls. All-off reuses the already-committed joint_cut_00000 solver.
State 11110 uses the ones-class ratio written for this state's party pattern.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from org_frontier.studies.early_offset_formula.derivation import ones_class  # noqa: E402
from org_frontier.studies.joint_cut_00000.derivation import predict_00000  # noqa: E402
from org_frontier.studies.weighted_step_test.derivation import g_of  # noqa: E402

W, Q = (3, 1, 1, 1), 4
# Party pattern of 11110: heavy and two lights on, one light off. Party-index bits
# (P1, P2, P3, P4) = (1,1,1,0) = 7. A remaining light is bit 1 or 2 (symmetric).
PARTY_11110 = 7
CUT_BIT = 1


def predict_11110(eta):
    """ε* for state 11110 from the ones-class ratio at this party pattern.

    r = g(1110) / mean(g(1110), g(1100)), and 2(1 − ε) = r, same crossing as
    the all-on ones-class formula, but using this state's party configuration.
    """
    g = g_of(W, Q, eta)
    gx = g[PARTY_11110]
    gy = g[PARTY_11110 ^ (1 << CUT_BIT)]
    ratio = gx / (0.5 * (gx + gy))
    eps = 1 - 0.5 * ratio
    return {
        "state": "11110",
        "eta": eta,
        "eps": eps,
        "ratio": ratio,
        "ones_class": ones_class(eta),
        "g_state": float(gx),
        "g_cut": float(gy),
        "jump": 4,
    }


CASES = {
    "Z17": dict(kind="00000", st=(0, 0, 0, 0, 0), eta=0.17, window=(0.48455, 0.48655)),
    "Z206": dict(kind="00000", st=(0, 0, 0, 0, 0), eta=0.206, window=(0.48374, 0.48574)),
    "L17": dict(kind="11110", st=(1, 1, 1, 1, 0), eta=0.17, window=(0.47395, 0.47595)),
    "L18": dict(kind="11110", st=(1, 1, 1, 1, 0), eta=0.18, window=(0.47350, 0.47550)),
}


def predict_case(name):
    c = CASES[name]
    if c["kind"] == "00000":
        p = predict_00000(c["eta"])
    else:
        p = predict_11110(c["eta"])
    p.update(case=name, st=c["st"], window=c["window"], kind=c["kind"])
    return p


if __name__ == "__main__":
    for name in ("Z17", "Z206", "L17", "L18"):
        p = predict_case(name)
        extra = (
            f"zeros={p['zeros_class']:.10f} ones={p['ones_class']:.10f}"
            if p["kind"] == "00000"
            else f"ones={p['ones_class']:.10f}"
        )
        print(
            f"{p['case']} {p['state']} eta={p['eta']} "
            f"pred={p['eps']:.16f} {extra} "
            f"window=({p['window'][0]:.5f}, {p['window'][1]:.5f}]"
        )
