"""The named-cut cost formulas at a hub with six people.

The formulas in asymmetric_noise_law, asymmetric_cut_value,
asymmetric_cut_cause, asymmetric_hub_cut, and
asymmetric_both_families_cut were confirmed at m = 2, 3, 4, and 5.
This module applies the same formulas at m = 6, under even or uneven
rates, in the all-on k = m case and the all-off k = 1 twin (the rate
flip). People-to-people cells do not change the people-outgoing or
mixed-cut values.
"""
from org_frontier.studies.asymmetric_both_families_cut import laws as both
from org_frontier.studies.asymmetric_cut_value import laws as people_eff
from org_frontier.studies.asymmetric_hub_cut import laws as hub_laws
from org_frontier.studies.asymmetric_noise_law import laws as asymm_phi
from org_frontier.studies.cause_effect_link_cuts import laws as linklaws

MS = (6,)
# Fresh official 4-tuples. None of these was used in the exploratory
# m = 6 probe, or in the official grids of asymmetric_noise_law,
# spare_cut_value, asymmetric_cut_value, asymmetric_cut_cause,
# asymmetric_hub_cut, or asymmetric_both_families_cut.
SETTINGS = (
    (0.11, 0.11, 0.15, 0.15),
    (0.27, 0.27, 0.22, 0.22),
    (0.06, 0.24, 0.14, 0.14),
    (0.24, 0.06, 0.14, 0.14),
    (0.11, 0.11, 0.07, 0.28),
    (0.11, 0.11, 0.28, 0.07),
    (0.06, 0.24, 0.07, 0.28),
    (0.24, 0.06, 0.28, 0.07),
)


def is_symmetric(p10, p01, q10, q01):
    return p10 == p01 and q10 == q01


def D(m, p10, p01, q10, q01, state):
    if state == "on":
        return hub_laws.D_on(m, p10, p01, q10, q01)
    if state == "off":
        return hub_laws.D_on(m, p01, p10, q01, q10)
    raise ValueError(state)


def system_phi(m, p10, p01, q10, q01, state):
    if state == "on":
        return asymm_phi.predict_km_on(m, p10, p01, q10, q01)["phi"]
    if state == "off":
        return asymm_phi.predict_k1_off(m, p10, p01, q10, q01)["phi"]
    raise ValueError(state)


def people_effect(m, p10, p01, q10, q01, s, state):
    return people_eff.predict(m, p10, p01, q10, q01, s, state)


def people_cause(m, p10, p01, q10, q01, s, state):
    return people_effect(m, p10, p01, q10, q01, s, state) / D(m, p10, p01, q10, q01, state)


def hub_effect(m, p10, p01, q10, q01, e, state):
    return hub_laws.predict_effect(m, p10, p01, q10, q01, e, state)


def hub_cause(m, p10, p01, q10, q01, e, state):
    return hub_laws.predict_cause(m, p10, p01, q10, q01, e, state)


def mixed_effect(m, p10, p01, q10, q01, e, s, state):
    return both.predict_effect(m, p10, p01, q10, q01, e, s, state)


def mixed_cause(m, p10, p01, q10, q01, e, s, state):
    return both.predict_cause(m, p10, p01, q10, q01, e, s, state)


def old_linklaw(m, p, q, e, s, side):
    return linklaws.value(m, m, p, q, tuple(range(1, e + 1)) if e else (), tuple(range(1, s + 1)) if s else (), side)


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            out.append((m, m, "on", p10, p01, q10, q01))
            out.append((m, 1, "off", p10, p01, q10, q01))
    return out
