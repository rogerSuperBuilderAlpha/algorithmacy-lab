"""Closed form for a cut of e hub-to-people links, under even or uneven rates.

In the all-on state with a hub that needs everyone, cutting e of the
hub's outgoing links to people has

    P = (1 - p10) * (1 - q10)^m
    q_cut = ((1 - q10) + q01) / 2
    Lh = log2((1 - q10) / q_cut)
    D = 2^m * h * (a + q01^m)
      a = (1 - q10)^m
      r = 2^{-m}
      h = r (1 - p10) + (1 - r) p01
    effect = P * e * Lh
    cause  = (P / D) * e * Lh

When the rates are even, Lh = log2(2(1-q)), and the effect value is
cause_effect_link_cuts.value for all-on, k = m, Eh = the first e people,
S = (), side = effect. The 0/1 swap sends the k = 1 all-off network to
the same formula with the four rates flipped.
"""
import math

from org_frontier.studies.asymmetric_noise_law import laws as asymm_phi
from org_frontier.studies.cause_effect_link_cuts import laws as linklaws

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the exploratory probes,
# or in the official grids of asymmetric_cut_value, asymmetric_cut_cause,
# asymmetric_noise_law, spare_cut_value, or cause_effect_link_cuts.
SETTINGS = (
    (0.16, 0.16, 0.14, 0.14),
    (0.30, 0.30, 0.20, 0.20),
    (0.09, 0.21, 0.18, 0.18),
    (0.21, 0.09, 0.18, 0.18),
    (0.16, 0.16, 0.06, 0.27),
    (0.16, 0.16, 0.27, 0.06),
    (0.09, 0.21, 0.06, 0.27),
    (0.21, 0.09, 0.27, 0.06),
)


def is_symmetric(p10, p01, q10, q01):
    return p10 == p01 and q10 == q01


def q_cut(q10, q01):
    return 0.5 * ((1.0 - q10) + q01)


def D_on(m, p10, p01, q10, q01):
    a = (1.0 - q10) ** m
    r = 2.0 ** (-m)
    h = r * (1.0 - p10) + (1.0 - r) * p01
    return (2 ** m) * h * (a + (q01 ** m))


def Lh(q10, q01):
    return math.log2((1.0 - q10) / q_cut(q10, q01))


def predict_effect_on(m, p10, p01, q10, q01, e):
    P = (1.0 - p10) * ((1.0 - q10) ** m)
    return P * e * Lh(q10, q01)


def predict_cause_on(m, p10, p01, q10, q01, e):
    return predict_effect_on(m, p10, p01, q10, q01, e) / D_on(m, p10, p01, q10, q01)


def predict_effect_off(m, p10, p01, q10, q01, e):
    return predict_effect_on(m, p01, p10, q01, q10, e)


def predict_cause_off(m, p10, p01, q10, q01, e):
    return predict_cause_on(m, p01, p10, q01, q10, e)


def predict_effect(m, p10, p01, q10, q01, e, state):
    if state == "on":
        return predict_effect_on(m, p10, p01, q10, q01, e)
    if state == "off":
        return predict_effect_off(m, p10, p01, q10, q01, e)
    raise ValueError(state)


def predict_cause(m, p10, p01, q10, q01, e, state):
    if state == "on":
        return predict_cause_on(m, p10, p01, q10, q01, e)
    if state == "off":
        return predict_cause_off(m, p10, p01, q10, q01, e)
    raise ValueError(state)


def old_linklaw_effect(m, p, q, e):
    return linklaws.value(m, m, p, q, tuple(range(1, e + 1)), (), "effect")


def old_linklaw_cause(m, p, q, e):
    return linklaws.value(m, m, p, q, tuple(range(1, e + 1)), (), "cause")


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
