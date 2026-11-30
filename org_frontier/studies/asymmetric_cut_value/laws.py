"""Closed form for the non-free people-outgoing cut under uneven rates.

In the all-on state with a hub that needs everyone, a cut of s people's
outgoing links has effect

    P = (1 - p10) * (1 - q10)^m
    rho = 2^{-s}
    lam = rho * (1 - p10) + (1 - rho) * p01
    effect = P * log2((1 - p10) / lam)

For s = 1, lam is the midpoint ((1-p10) + p01) / 2. When p01 = p10 and
q01 = q10 this is spare_cut_value.effect. The 0/1 swap sends the k = 1
all-off network to the same formula with the four rates flipped.
"""
import math

from org_frontier.studies.spare_cut_value import laws as symmetric_cut
from org_frontier.studies.asymmetric_noise_law import laws as asymm_phi

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the exploratory probes,
# or in the official grids of asymmetric_noise_law or spare_cut_value.
SETTINGS = (
    (0.10, 0.10, 0.15, 0.15),  # symmetric
    (0.22, 0.22, 0.28, 0.28),  # symmetric, higher
    (0.06, 0.29, 0.15, 0.15),  # commit uneven, people even
    (0.29, 0.06, 0.15, 0.15),  # commit flipped
    (0.10, 0.10, 0.07, 0.31),  # people uneven, commit even
    (0.10, 0.10, 0.31, 0.07),  # people flipped
    (0.06, 0.29, 0.07, 0.31),  # both uneven
    (0.29, 0.06, 0.31, 0.07),  # both flipped
)


def is_symmetric(p10, p01, q10, q01):
    return p10 == p01 and q10 == q01


def predict_on(m, p10, p01, q10, q01, s):
    P = (1.0 - p10) * ((1.0 - q10) ** m)
    rho = 2.0 ** (-s)
    lam = rho * (1.0 - p10) + (1.0 - rho) * p01
    return P * math.log2((1.0 - p10) / lam)


def predict_off(m, p10, p01, q10, q01, s):
    return predict_on(m, p01, p10, q01, q10, s)


def predict(m, p10, p01, q10, q01, s, state):
    if state == "on":
        return predict_on(m, p10, p01, q10, q01, s)
    if state == "off":
        return predict_off(m, p10, p01, q10, q01, s)
    raise ValueError(state)


def old_symmetric(m, p, q, s):
    return symmetric_cut.effect(m, p, q, s)


def system_phi(m, p10, p01, q10, q01, state):
    if state == "on":
        return asymm_phi.predict_km_on(m, p10, p01, q10, q01)["phi"]
    if state == "off":
        return asymm_phi.predict_k1_off(m, p10, p01, q10, q01)["phi"]
    raise ValueError(state)


def cells():
    """Official (m, k, state, p10, p01, q10, q01) twin rows."""
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            out.append((m, m, "on", p10, p01, q10, q01))
            out.append((m, 1, "off", p10, p01, q10, q01))
    return out
