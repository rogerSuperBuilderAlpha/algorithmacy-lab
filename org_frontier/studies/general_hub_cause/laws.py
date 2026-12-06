"""A quota-general backward-looking formula for a hub-to-people cut.

In the two already-studied regimes (all-on with k = m, and all-off with
k = 1), the backward-looking cost is the forward-looking cost divided by

    D = 2^m * h * ((1 - q10)^m + q01^m)
    r = 2^{-m}
    h = r (1 - p10) + (1 - r) p01

with the four rates flipped in the all-off case. After the official
hub_cause_beyond_two and hub_cut_any_quota rows were in hand, those
rows were used to read off a candidate that keeps the same product form
and replaces only the mixture weight:

    r = 2^{-m} * sum_{j=0}^{m-k} C(m, j)

that is, the chance that m fair coins show at most m-k heads. For the
all-off state, the four rates are flipped and k is replaced by m+1-k,
which is the same 0/1 swap already used in the earlier studies. When
k = m this r is again 2^{-m}, so the earlier formula is recovered. Those
already-run rows, and the rates used there, are not official cases here.
This study tests the candidate on a fresh official grid.
"""
from math import comb

from org_frontier.studies.asymmetric_hub_cut import laws as hub_laws

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the official grids
# of hub_cut_any_quota, hub_cause_beyond_two, asymmetric_hub_cut,
# asymmetric_noise_law, spare_cut_value, asymmetric_cut_value,
# asymmetric_cut_cause, asymmetric_both_families_cut, or
# asymmetric_large_hub, or in the post-hoc derivation from those rows.
SETTINGS = (
    (0.12, 0.12, 0.16, 0.16),
    (0.32, 0.32, 0.24, 0.24),
    (0.08, 0.25, 0.15, 0.15),
    (0.25, 0.08, 0.15, 0.15),
    (0.15, 0.15, 0.08, 0.27),
    (0.15, 0.15, 0.27, 0.08),
    (0.08, 0.25, 0.08, 0.27),
    (0.25, 0.08, 0.27, 0.08),
)


def is_symmetric(p10, p01, q10, q01):
    return p10 == p01 and q10 == q01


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
