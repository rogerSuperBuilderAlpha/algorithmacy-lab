"""When everyone is off, a three-person outgoing cut is free at quota four or more, and uses weights 1/8, 1/2, and 7/8 at quotas one, two, and three.

After unofficial checks on already-published people_cause_s2_off rates,
those checks were used to write down a candidate: when everyone is off,
a three-person outgoing cut is free exactly when the quota is at least
4, and is not free when the quota is 1, 2, or 3. At those three
non-free quotas, the backward-looking cost has the same shape as the
usual two-person formulas, with the four rates flipped as in the
earlier all-off formulas, then divided by the general D from
general_hub_cause, but with mixture weight 1/8 at quota 1 (the usual
2^{-s} weight), 1/2 at quota 2, and 7/8 at quota 3 (the flipped
1-2^{-s} weight). Those unofficial checks, and the rates used there,
are not official cases here. This study tests the candidate on a fresh
official all-off grid, at every quota, for a three-person outgoing cut.
It does not claim a formula for a two-person cut, or for the all-on
state, and it does not claim that the forward-looking formula flips.
"""
import math

from org_frontier.studies.asymmetric_cut_value import laws as people_eff
from org_frontier.studies.general_hub_cause import laws as hub

MS = (3, 4, 5)
# Fresh official 4-tuples. None of these was used in the official grids
# listed in people_cause_s2_off, people_cause_s2_off_k2, people_cause_s2_k1,
# people_cause_s2, mixed_cause_s2, people_cause_any_quota, people_cause_mid,
# or people_effect_free, or in the unofficial s=3 checks from which the
# candidate was read.
SETTINGS = (
    (0.15, 0.15, 0.11, 0.11),
    (0.43, 0.43, 0.24, 0.24),
    (0.09, 0.27, 0.15, 0.15),
    (0.27, 0.09, 0.15, 0.15),
    (0.15, 0.15, 0.06, 0.28),
    (0.15, 0.15, 0.28, 0.06),
    (0.09, 0.27, 0.06, 0.28),
    (0.27, 0.09, 0.28, 0.06),
)

S = 3
BAR = 1e-9

# Mixture weights for the non-free all-off quotas, s = 3.
RHO = {1: 0.125, 2: 0.5, 3: 0.875}


def is_free(k):
    return k >= 4


def predict(m, k, p10, p01, q10, q01, s=3):
    """Backward-looking candidate at a non-free all-off quota."""
    rho = RHO[k]
    P = (1.0 - p01) * ((1.0 - q01) ** m)
    lam = rho * (1.0 - p01) + (1.0 - rho) * p10
    return (P / hub.D(m, k, p10, p01, q10, q01, "off")) * math.log2((1.0 - p01) / lam)


def predict_usual(m, k, p10, p01, q10, q01, s=3):
    """Usual unflipped weight 2^{-s}, divided by the same D."""
    return people_eff.predict(m, p10, p01, q10, q01, s, "off") / hub.D(
        m, k, p10, p01, q10, q01, "off"
    )


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            for k in range(1, m + 1):
                out.append((m, k, p10, p01, q10, q01))
    return out
