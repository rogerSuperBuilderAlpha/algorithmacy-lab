"""When a one-person outgoing cut is free.

In the two already-studied regimes (all-on with k = m, and all-off with
k = 1), a one-person outgoing cut has a confirmed forward-looking cost,
imported below for the control check. After the official mixed_effect_any_quota
rows were in hand, those rows were used to read off a candidate: outside
those two regimes the same cut is free. Those already-run rows, and the
rates used there, are not official cases here. This study tests the
candidate on a fresh official grid. It does not claim a backward-looking
formula for a people-outgoing cut at every quota.
"""
from org_frontier.studies.asymmetric_cut_value import laws as people_eff

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the official grids
# of hub_cut_any_quota, hub_cause_beyond_two, general_hub_cause,
# hub_cause_three_links, mixed_effect_any_quota, asymmetric_hub_cut,
# asymmetric_noise_law, spare_cut_value, asymmetric_cut_value,
# asymmetric_cut_cause, asymmetric_both_families_cut, or
# asymmetric_large_hub, or in the post-hoc reading of those rows.
SETTINGS = (
    (0.19, 0.19, 0.13, 0.13),
    (0.35, 0.35, 0.23, 0.23),
    (0.11, 0.21, 0.16, 0.16),
    (0.21, 0.11, 0.16, 0.16),
    (0.19, 0.19, 0.05, 0.29),
    (0.19, 0.19, 0.29, 0.05),
    (0.11, 0.21, 0.05, 0.29),
    (0.21, 0.11, 0.29, 0.05),
)

S = 1
FREE_BAR = 1e-9


def known_cause_regime(k, m, state):
    return (state == "on" and k == m) or (state == "off" and k == 1)


def predict_effect(m, p10, p01, q10, q01, s, state):
    return people_eff.predict(m, p10, p01, q10, q01, s, state)


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            for k in range(1, m + 1):
                for state in ("on", "off"):
                    out.append((m, k, state, p10, p01, q10, q01))
    return out
