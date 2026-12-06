"""Table-only predictions for the early offset of states 01111 and 10000.

No PyPhi / sia calls. Uses g_of from the transition table (same helper as
weighted_step_test). For this rule, the mean of g over the 16 party
configurations is exactly 7/16 at every η.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from org_frontier.studies.weighted_step_test.derivation import g_of

W, Q = (3, 1, 1, 1), 4
# 16 * mean_x g(x) = 7, 16 * (1 - mean g) = 9, for every η of this rule.
SUM_G = 7
SUM_ONE_MINUS_G = 9


def _g(eta):
    return g_of(W, Q, eta)


def ones_class(eta):
    g = _g(eta)
    gn, gm1 = g[15], g[13]  # all on, all minus a weight-1 party
    return gm1 / (gn + gm1)


def zeros_class(eta):
    g = _g(eta)
    top, gm = 1 - g[0], 1 - g[2]  # 1-g(off), 1-g(one weight-1 party)
    return gm / (top + gm)


def _ratio_ones(g):
    gn, gm1 = g[15], g[13]
    return gn / (0.5 * (gn + gm1))


def _ratio_zeros(g):
    goff, gw1 = g[0], g[2]
    return (1 - goff) / (1 - 0.5 * (goff + gw1))


def _power4(eps):
    return (1 - eps) ** 4, eps ** 4


# --- state 01111 (source off, every voter on); specified state is 10000 ---

def sel_01111(eta, eps):
    """Cause and effect selectivity for state 01111 at (η, ε)."""
    g = _g(eta)
    a, b = _power4(eps)
    sel_e = g[15] * a
    sel_c = (1 - g[0]) * a / (SUM_ONE_MINUS_G * (a + b))
    return sel_c, sel_e


def predict_01111(eta, iters=200):
    """ε* for state 01111. Cause-limited (early) when sel_c < sel_e near the ones-class place; otherwise ones-class."""
    g = _g(eta)
    ratio = _ratio_ones(g)
    e_ones = ones_class(eta)

    def r(eps):
        sc, se = sel_01111(eta, eps)
        return se / sc

    def f(eps):
        rr = r(eps)
        target = ratio ** (rr if rr >= 1 else 1)
        return 2 * (1 - eps) - target

    lo, hi = 0.45, 0.499999999999
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    eps = 0.5 * (lo + hi)
    sc, se = sel_01111(eta, eps)
    phi_full = 4 * math.log2(2 * (1 - eps)) * min(sc, se)
    phi_out = se * math.log2(ratio)
    return {
        "state": "01111",
        "eta": eta,
        "eps": eps,
        "ones_class": e_ones,
        "offset": e_ones - eps,
        "cause_limited": r(eps) > 1,
        "sel_c": sc,
        "sel_e": se,
        "phi_full": phi_full,
        "phi_out": phi_out,
    }


# --- state 10000 (source on, every voter off); specified state is 01111 ---

def sel_10000(eta, eps):
    g = _g(eta)
    a, b = _power4(eps)
    sel_e = (1 - g[0]) * a
    sel_c = g[15] * a / (SUM_G * (a + b))
    return sel_c, sel_e


def predict_10000(eta, iters=200):
    """ε* for state 10000. Early when the full split is effect-limited and the single-voter cut is cause-limited; otherwise ones-class."""
    g = _g(eta)
    ratio_ones = _ratio_ones(g)
    ratio_zeros = _ratio_zeros(g)
    e_ones = ones_class(eta)

    def sc(eps):
        return sel_10000(eta, eps)[0]

    def se(eps):
        return sel_10000(eta, eps)[1]

    def f(eps):
        phi_full = 4 * math.log2(2 * (1 - eps)) * min(sc(eps), se(eps))
        phi_out = min(sc(eps) * math.log2(ratio_ones), se(eps) * math.log2(ratio_zeros))
        return phi_full - 4 * phi_out

    lo, hi = 0.45, 0.499999999999
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    eps = 0.5 * (lo + hi)
    scv, sev = sel_10000(eta, eps)
    phi_full = 4 * math.log2(2 * (1 - eps)) * min(scv, sev)
    phi_out = min(scv * math.log2(ratio_ones), sev * math.log2(ratio_zeros))
    return {
        "state": "10000",
        "eta": eta,
        "eps": eps,
        "ones_class": e_ones,
        "offset": e_ones - eps,
        "full_effect_limited": sev <= scv,
        "sel_c": scv,
        "sel_e": sev,
        "phi_full": phi_full,
        "phi_out": phi_out,
    }


# Locked predictions for the pre-registered cases (η = 0.10 and 0.20).
CASES = {
    "A10": dict(state="01111", st=(0, 1, 1, 1, 1), eta=0.10, window=(0.4975, 0.4983)),
    "A20": dict(state="01111", st=(0, 1, 1, 1, 1), eta=0.20, window=(0.4934, 0.4943)),
    "B10": dict(state="10000", st=(1, 0, 0, 0, 0), eta=0.10, window=(0.4975, 0.4983)),
    "B20": dict(state="10000", st=(1, 0, 0, 0, 0), eta=0.20, window=(0.4934, 0.4943)),
}


def predict_case(name):
    c = CASES[name]
    fn = predict_01111 if c["state"] == "01111" else predict_10000
    p = fn(c["eta"])
    p.update(case=name, st=c["st"], window=c["window"])
    return p


if __name__ == "__main__":
    for name in ("A10", "A20", "B10", "B20"):
        p = predict_case(name)
        print(
            f"{p['case']} {p['state']} eta={p['eta']} "
            f"pred={p['eps']:.16f} ones={p['ones_class']:.16f} offset={p['offset']:.4e}"
        )
