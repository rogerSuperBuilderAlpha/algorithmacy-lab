"""Predictions for a three-link hub-to-people cut at every quota.

The quota-general backward-looking formula of general_hub_cause says
that cutting e of the hub's outgoing links costs the forward-looking
cost divided by

    D = 2^m * h * ((1 - q10)^m + q01^m)
    r = 2^{-m} * sum_{j=0}^{m-k} C(m, j)
    h = r (1 - p10) + (1 - r) p01

with the four rates flipped and k replaced by m+1-k in the all-off
state. That candidate was read off earlier official rows and then
confirmed on a fresh official grid at e = 1 and e = 2. This study
tests the same formula at e = 3, and the claim that a three-link
cut costs three times a one-link cut, on a fresh official grid.
Those earlier rows and rates are not official cases here. The
formula is written out in this file so the official runner does
not depend on general_hub_cause being present on the branch.
"""
from math import comb

from org_frontier.studies.asymmetric_hub_cut import laws as hub_laws

MS = (3, 4, 5)
# Fresh official 4-tuples. None of these was used in the official
# grids of general_hub_cause, hub_cause_beyond_two, hub_cut_any_quota,
# asymmetric_hub_cut, asymmetric_noise_law, spare_cut_value,
# asymmetric_cut_value, asymmetric_cut_cause,
# asymmetric_both_families_cut, or asymmetric_large_hub.
SETTINGS = (
    (0.17, 0.17, 0.11, 0.11),
    (0.33, 0.33, 0.25, 0.25),
    (0.09, 0.22, 0.14, 0.14),
    (0.22, 0.09, 0.14, 0.14),
    (0.17, 0.17, 0.07, 0.26),
    (0.17, 0.17, 0.26, 0.07),
    (0.09, 0.22, 0.07, 0.26),
    (0.22, 0.09, 0.26, 0.07),
)


def known_cause_regime(k, m, state):
    return (state == "on" and k == m) or (state == "off" and k == 1)


def effective_rates(m, k, p10, p01, q10, q01, state):
    if state == "off":
        return m + 1 - k, p01, p10, q01, q10
    return k, p10, p01, q10, q01


def r_weight(m, k):
    return (2.0 ** (-m)) * sum(comb(m, j) for j in range(0, m - k + 1))


def D(m, k, p10, p01, q10, q01, state):
    ke, p10, p01, q10, q01 = effective_rates(m, k, p10, p01, q10, q01, state)
    r = r_weight(m, ke)
    h = r * (1.0 - p10) + (1.0 - r) * p01
    return (2 ** m) * h * (((1.0 - q10) ** m) + (q01 ** m))


def old_D(m, k, p10, p01, q10, q01, state):
    ke, p10, p01, q10, q01 = effective_rates(m, k, p10, p01, q10, q01, state)
    return hub_laws.D_on(m, p10, p01, q10, q01)


def predict_effect(m, p10, p01, q10, q01, e, state):
    return hub_laws.predict_effect(m, p10, p01, q10, q01, e, state)


def predict_cause(m, k, p10, p01, q10, q01, e, state):
    return predict_effect(m, p10, p01, q10, q01, e, state) / D(m, k, p10, p01, q10, q01, state)


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            for k in range(1, m + 1):
                out.append((m, k, "on", p10, p01, q10, q01))
                out.append((m, k, "off", p10, p01, q10, q01))
    return out
