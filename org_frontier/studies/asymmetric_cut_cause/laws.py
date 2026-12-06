"""Closed form for the cause-side value of the non-free people-outgoing cut, under even or uneven rates.

In the all-on state with a hub that needs everyone, a cut of s people's
outgoing links has cause value

    P = (1 - p10) * (1 - q10)^m
    D = 2^m * h * (a + q01^m)
      a = (1 - q10)^m
      r = 2^{-m}
      h = r (1 - p10) + (1 - r) p01
    rho = 2^{-s}
    lam = rho (1 - p10) + (1 - rho) p01
    cause = (P / D) * log2((1 - p10) / lam)

This is the effect value of asymmetric_cut_value, divided by D. When the
rates are even it is cause_effect_link_cuts.value for all-on, k = m,
Eh = (), S = the first s people, side = cause. The 0/1 swap sends the
k = 1 all-off network to the same formula with the four rates flipped.
"""
import math

from org_frontier.studies.asymmetric_cut_value import laws as effect_cut
from org_frontier.studies.asymmetric_noise_law import laws as asymm_phi
from org_frontier.studies.cause_effect_link_cuts import laws as linklaws

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the exploratory probes,
# or in the official grids of asymmetric_cut_value, asymmetric_noise_law,
# spare_cut_value, or cause_effect_link_cuts.
SETTINGS = (
    (0.14, 0.14, 0.12, 0.12),
    (0.26, 0.26, 0.21, 0.21),
    (0.08, 0.23, 0.12, 0.12),
    (0.23, 0.08, 0.12, 0.12),
    (0.14, 0.14, 0.05, 0.26),
    (0.14, 0.14, 0.26, 0.05),
    (0.08, 0.23, 0.05, 0.26),
    (0.23, 0.08, 0.26, 0.05),
)


def is_symmetric(p10, p01, q10, q01):
    return p10 == p01 and q10 == q01


def D_on(m, p10, p01, q10, q01):
    a = (1.0 - q10) ** m
    r = 2.0 ** (-m)
    h = r * (1.0 - p10) + (1.0 - r) * p01
    return (2 ** m) * h * (a + (q01 ** m))


def predict_on(m, p10, p01, q10, q01, s):
    P = (1.0 - p10) * ((1.0 - q10) ** m)
    rho = 2.0 ** (-s)
    lam = rho * (1.0 - p10) + (1.0 - rho) * p01
    return (P / D_on(m, p10, p01, q10, q01)) * math.log2((1.0 - p10) / lam)


def predict_off(m, p10, p01, q10, q01, s):
    return predict_on(m, p01, p10, q01, q10, s)


def predict(m, p10, p01, q10, q01, s, state):
    if state == "on":
        return predict_on(m, p10, p01, q10, q01, s)
    if state == "off":
        return predict_off(m, p10, p01, q10, q01, s)
    raise ValueError(state)


def effect_value(m, p10, p01, q10, q01, s, state):
    return effect_cut.predict(m, p10, p01, q10, q01, s, state)


def old_linklaw(m, p, q, s):
    return linklaws.value(m, m, p, q, (), tuple(range(1, s + 1)), "cause")


def system_phi(m, p10, p01, q10, q01, state):
    if state == "on":
        return asymm_phi.predict_km_on(m, p10, p01, q10, q01)["phi"]
    if state == "off":
        return asymm_phi.predict_k1_off(m, p10, p01, q10, q01)["phi"]
    raise ValueError(state)


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            out.append((m, m, "on", p10, p01, q10, q01))
            out.append((m, 1, "off", p10, p01, q10, q01))
    return out
