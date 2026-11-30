"""Predictions for the hub-to-people cause formula outside the two known regimes.

The earlier cause formula of asymmetric_hub_cut is already confirmed in two
regimes: all-on with k = m, and all-off with k = 1. After those studies
landed, a post-hoc look at the official hub_cut_any_quota rows found that
the same formula missed in every other official cell, and that a two-link
cause value was twice the one-link cause value in every official cell,
including those other cells. Those rows and rates are disclosed in
hypotheses.md and are not official cases here. This study tests both
claims on a fresh official grid. It does not offer a replacement cause
formula for the other cells.
"""
from org_frontier.studies.asymmetric_hub_cut import laws as hub_laws
from org_frontier.studies.cause_effect_link_cuts import laws as linklaws

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the official grids of
# hub_cut_any_quota, asymmetric_hub_cut, asymmetric_noise_law,
# spare_cut_value, asymmetric_cut_value, asymmetric_cut_cause,
# asymmetric_both_families_cut, or asymmetric_large_hub, or in the
# post-hoc look at the already-landed hub_cut_any_quota rows that
# motivated this study.
SETTINGS = (
    (0.14, 0.14, 0.18, 0.18),
    (0.31, 0.31, 0.23, 0.23),
    (0.07, 0.26, 0.13, 0.13),
    (0.26, 0.07, 0.13, 0.13),
    (0.14, 0.14, 0.06, 0.30),
    (0.14, 0.14, 0.30, 0.06),
    (0.07, 0.26, 0.06, 0.30),
    (0.26, 0.07, 0.30, 0.06),
)

# Official bar for "the earlier formula misses": |got - pred| must be
# strictly greater than this in every cell outside the two known regimes.
MISS_BAR = 1e-3


def is_symmetric(p10, p01, q10, q01):
    return p10 == p01 and q10 == q01


def predict_effect(m, p10, p01, q10, q01, e, state):
    return hub_laws.predict_effect(m, p10, p01, q10, q01, e, state)


def predict_cause(m, p10, p01, q10, q01, e, state):
    return hub_laws.predict_cause(m, p10, p01, q10, q01, e, state)


def old_linklaw_cause(m, p, q, e):
    return linklaws.value(m, m, p, q, tuple(range(1, e + 1)), (), "cause")


def known_cause_regime(k, m, state):
    return (state == "on" and k == m) or (state == "off" and k == 1)


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            for k in range(1, m + 1):
                out.append((m, k, "on", p10, p01, q10, q01))
                out.append((m, k, "off", p10, p01, q10, q01))
    return out
