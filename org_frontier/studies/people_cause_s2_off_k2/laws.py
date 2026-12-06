"""The two-person formula at quota two, when everyone is off, uses the flipped mixture weights.

After the official people_cause_s2_off quota-2 rows were in hand, those
rows were used to write down a candidate: when everyone is off and the
quota is 2, the backward-looking cost of a two-person outgoing cut has
the same shape as the usual formula, but with the two mixture weights
swapped, and with the four rates flipped as in the earlier all-off
formulas. The usual weights are 2^{-s} and 1 - 2^{-s}; at this quota-2
all-off case they are 1 - 2^{-s} and 2^{-s}. The result is then divided
by the general D from general_hub_cause at quota 2, in the all-off
state. For s = 2 those weights are 3/4 and 1/4 instead of 1/4 and 3/4.
For s = 1 the two versions agree. Those official people_cause_s2_off
rows, and the rates used there, are not official cases here. This study
tests the candidate on a fresh official all-off grid at quota 2. It does
not claim a formula for other quotas, or for the all-on state, and it
does not claim that the forward-looking formula flips.
"""
import math

from org_frontier.studies.asymmetric_cut_value import laws as people_eff
from org_frontier.studies.general_hub_cause import laws as hub

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the official grids
# listed in people_cause_s2_off, people_cause_s2_k1, people_cause_s2,
# mixed_cause_s2, people_cause_any_quota, people_cause_mid, or
# people_effect_free, or in the official people_cause_s2_off rows from
# which the candidate was read.
SETTINGS = (
    (0.13, 0.13, 0.10, 0.10),
    (0.41, 0.41, 0.22, 0.22),
    (0.10, 0.26, 0.14, 0.14),
    (0.26, 0.10, 0.14, 0.14),
    (0.13, 0.13, 0.07, 0.29),
    (0.13, 0.13, 0.29, 0.07),
    (0.10, 0.26, 0.07, 0.29),
    (0.26, 0.10, 0.29, 0.07),
)

S = 2
K = 2
BAR = 1e-9


def predict(m, k, p10, p01, q10, q01, s=2):
    """Flipped-weight candidate at quota 2, all-off."""
    P = (1.0 - p01) * ((1.0 - q01) ** m)
    rho = 1.0 - (2.0 ** (-s))
    lam = rho * (1.0 - p01) + (1.0 - rho) * p10
    return (P / hub.D(m, k, p10, p01, q10, q01, "off")) * math.log2((1.0 - p01) / lam)


def predict_old(m, k, p10, p01, q10, q01, s=2):
    """The unflipped usual formula at quota 2, all-off."""
    return people_eff.predict(m, p10, p01, q10, q01, s, "off") / hub.D(
        m, k, p10, p01, q10, q01, "off"
    )


def predict_s1(m, p10, p01, q10, q01):
    return people_eff.predict(m, p10, p01, q10, q01, 1, "off") / hub.D(
        m, 2, p10, p01, q10, q01, "off"
    )


def predict_s1_flip(m, p10, p01, q10, q01):
    return predict(m, 2, p10, p01, q10, q01, 1)


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            out.append((m, K, p10, p01, q10, q01))
    return out
