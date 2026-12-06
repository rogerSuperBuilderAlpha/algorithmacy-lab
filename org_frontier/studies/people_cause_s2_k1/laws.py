"""The two-person formula at quota one uses the flipped mixture weights.

After unofficial checks on already-published people_cause_mid rates,
and after the official people_cause_s2 quota-1 rows were in hand, those
rows were used to write down a candidate: when everyone is on and the
quota is 1, the backward-looking cost of a two-person outgoing cut has
the same shape as the usual formula, but with the two mixture weights
swapped. The usual weights are 2^{-s} and 1 - 2^{-s}; at quota 1 they
are 1 - 2^{-s} and 2^{-s}. The result is then divided by the general D
from general_hub_cause at quota 1. For s = 2 those weights are 3/4 and
1/4 instead of 1/4 and 3/4. For s = 1 the two versions agree, so the
already-confirmed one-person quota-1 formula is recovered. Those
unofficial checks, the official people_cause_s2 rows, and the rates
used there, are not official cases here. This study tests the candidate
on a fresh official all-on grid at quota 1. It does not claim a formula
for other quotas, or for the all-off state.
"""
import math

from org_frontier.studies.asymmetric_cut_value import laws as people_eff
from org_frontier.studies.general_hub_cause import laws as hub

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the official grids
# listed in people_cause_s2, people_cause_any_quota, people_cause_mid,
# people_effect_free, or mixed_cause_s2, or in the unofficial s=2 checks
# from which the candidate was read.
SETTINGS = (
    (0.18, 0.18, 0.11, 0.11),
    (0.39, 0.39, 0.23, 0.23),
    (0.09, 0.23, 0.12, 0.12),
    (0.23, 0.09, 0.12, 0.12),
    (0.18, 0.18, 0.06, 0.26),
    (0.18, 0.18, 0.26, 0.06),
    (0.09, 0.23, 0.06, 0.26),
    (0.23, 0.09, 0.26, 0.06),
)

S = 2
K = 1
BAR = 1e-9


def predict(m, k, p10, p01, q10, q01, s=2):
    """Flipped-weight candidate at quota 1, all-on."""
    P = (1.0 - p10) * ((1.0 - q10) ** m)
    rho = 1.0 - (2.0 ** (-s))
    lam = rho * (1.0 - p10) + (1.0 - rho) * p01
    return (P / hub.D(m, k, p10, p01, q10, q01, "on")) * math.log2((1.0 - p10) / lam)


def predict_old(m, k, p10, p01, q10, q01, s=2):
    """The unflipped formula that missed at quota 1 in people_cause_s2."""
    return people_eff.predict(m, p10, p01, q10, q01, s, "on") / hub.D(
        m, k, p10, p01, q10, q01, "on"
    )


def predict_s1(m, p10, p01, q10, q01):
    """Already-confirmed one-person backward formula at quota 1, all-on."""
    return people_eff.predict(m, p10, p01, q10, q01, 1, "on") / hub.D(
        m, 1, p10, p01, q10, q01, "on"
    )


def predict_s1_flip(m, p10, p01, q10, q01):
    return predict(m, 1, p10, p01, q10, q01, 1)


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            out.append((m, K, p10, p01, q10, q01))
    return out
