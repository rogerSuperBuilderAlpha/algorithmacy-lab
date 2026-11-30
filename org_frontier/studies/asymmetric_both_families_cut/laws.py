"""Closed form for a mixed cut of e hub-to-people links and s people-outgoing links, under even or uneven rates.

In the all-on state with a hub that needs everyone, that mixed cut has

    effect = (hub-to-people effect of e) + (people-outgoing effect of s)
    cause  = effect / D

with the two summands and D taken from asymmetric_hub_cut and
asymmetric_cut_value / asymmetric_noise_law. When the rates are even,
this is cause_effect_link_cuts.value for all-on, k = m, Eh = the first
e people, S = the first s people, on the matching side. The 0/1 swap
sends the k = 1 all-off network to the same formula with the four
rates flipped. People-to-people cells do not change the value.
"""
from org_frontier.studies.asymmetric_cut_value import laws as people_eff
from org_frontier.studies.asymmetric_hub_cut import laws as hub_laws
from org_frontier.studies.asymmetric_noise_law import laws as asymm_phi
from org_frontier.studies.cause_effect_link_cuts import laws as linklaws

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the exploratory probes,
# or in the official grids of asymmetric_cut_value, asymmetric_cut_cause,
# asymmetric_hub_cut, asymmetric_noise_law, spare_cut_value, or
# cause_effect_link_cuts.
SETTINGS = (
    (0.12, 0.12, 0.17, 0.17),
    (0.28, 0.28, 0.19, 0.19),
    (0.07, 0.25, 0.16, 0.16),
    (0.25, 0.07, 0.16, 0.16),
    (0.12, 0.12, 0.08, 0.29),
    (0.12, 0.12, 0.29, 0.08),
    (0.07, 0.25, 0.08, 0.29),
    (0.25, 0.07, 0.29, 0.08),
)

PAIRS = ((1, 1), (2, 1), (1, 2))


def is_symmetric(p10, p01, q10, q01):
    return p10 == p01 and q10 == q01


def D(m, p10, p01, q10, q01, state):
    if state == "on":
        return hub_laws.D_on(m, p10, p01, q10, q01)
    if state == "off":
        return hub_laws.D_on(m, p01, p10, q01, q10)
    raise ValueError(state)


def pairs_for(m):
    return tuple((e, s) for e, s in PAIRS if e <= m and s <= m)


def predict_effect(m, p10, p01, q10, q01, e, s, state):
    return (
        hub_laws.predict_effect(m, p10, p01, q10, q01, e, state)
        + people_eff.predict(m, p10, p01, q10, q01, s, state)
    )


def predict_cause(m, p10, p01, q10, q01, e, s, state):
    return predict_effect(m, p10, p01, q10, q01, e, s, state) / D(m, p10, p01, q10, q01, state)


def old_linklaw(m, p, q, e, s, side):
    return linklaws.value(m, m, p, q, tuple(range(1, e + 1)), tuple(range(1, s + 1)), side)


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
