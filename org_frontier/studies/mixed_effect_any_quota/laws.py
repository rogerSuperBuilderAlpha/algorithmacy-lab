"""Measured additivity of a mixed cut's forward-looking cost at every quota.

In the two already-studied regimes, a mixed cut of e hub-to-people links
and s people-outgoing links has forward-looking cost equal to the sum of
the two separate forward-looking costs. Those summands have confirmed
formulas in those regimes, imported below for the control checks. This
study tests whether the measured mixed cost still equals the sum of the
two measured one-family costs at every quota, on a fresh official grid.
Earlier official rows, and the rates used there, are not official cases.
This study does not claim a backward-looking formula for a mixed or
people-outgoing cut at every quota.
"""
from org_frontier.studies.asymmetric_cut_value import laws as people_eff
from org_frontier.studies.asymmetric_hub_cut import laws as hub_laws

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the official grids
# of hub_cut_any_quota, hub_cause_beyond_two, general_hub_cause,
# hub_cause_three_links, asymmetric_hub_cut, asymmetric_noise_law,
# spare_cut_value, asymmetric_cut_value, asymmetric_cut_cause,
# asymmetric_both_families_cut, or asymmetric_large_hub.
SETTINGS = (
    (0.18, 0.18, 0.12, 0.12),
    (0.34, 0.34, 0.22, 0.22),
    (0.10, 0.23, 0.13, 0.13),
    (0.23, 0.10, 0.13, 0.13),
    (0.18, 0.18, 0.09, 0.28),
    (0.18, 0.18, 0.28, 0.09),
    (0.10, 0.23, 0.09, 0.28),
    (0.23, 0.10, 0.28, 0.09),
)

E = 1
S = 1


def known_cause_regime(k, m, state):
    return (state == "on" and k == m) or (state == "off" and k == 1)


def predict_hub_effect(m, p10, p01, q10, q01, e, state):
    return hub_laws.predict_effect(m, p10, p01, q10, q01, e, state)


def predict_people_effect(m, p10, p01, q10, q01, s, state):
    return people_eff.predict(m, p10, p01, q10, q01, s, state)


def predict_mixed_effect(m, p10, p01, q10, q01, e, s, state):
    return (
        predict_hub_effect(m, p10, p01, q10, q01, e, state)
        + predict_people_effect(m, p10, p01, q10, q01, s, state)
    )


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            for k in range(1, m + 1):
                for state in ("on", "off"):
                    out.append((m, k, state, p10, p01, q10, q01))
    return out
