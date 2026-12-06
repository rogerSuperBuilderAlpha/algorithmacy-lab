"""A backward-looking formula for the all-on people-outgoing cut, at every quota.

After the official people_cause_mid all-on rows were in hand, those rows
were used to write down a candidate: when everyone is on, the
backward-looking cost of a one-person outgoing cut equals the
already-confirmed forward-looking people-outgoing formula divided by
the general D from general_hub_cause. At k = m that general D equals
the earlier D, so the candidate agrees with the already-confirmed
backward-looking formula. Those already-run rows, and the rates used
there, are not official cases here. This study tests the candidate on
a fresh official all-on grid. It does not claim a formula for a
two-person outgoing cut, or for the all-off state outside the
already-studied case.
"""
from org_frontier.studies.asymmetric_cut_value import laws as people_eff
from org_frontier.studies.asymmetric_cut_cause import laws as people_cau
from org_frontier.studies.general_hub_cause import laws as hub

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the official grids
# listed in people_effect_free or people_cause_mid, or in the official
# people_cause_mid rows from which the candidate was read.
SETTINGS = (
    (0.21, 0.21, 0.10, 0.10),
    (0.36, 0.36, 0.24, 0.24),
    (0.08, 0.24, 0.14, 0.14),
    (0.24, 0.08, 0.14, 0.14),
    (0.21, 0.21, 0.06, 0.27),
    (0.21, 0.21, 0.27, 0.06),
    (0.08, 0.24, 0.06, 0.27),
    (0.24, 0.08, 0.27, 0.06),
)

S = 1
BAR = 1e-9


def predict(m, k, p10, p01, q10, q01, s=1):
    return people_eff.predict(m, p10, p01, q10, q01, s, "on") / hub.D(
        m, k, p10, p01, q10, q01, "on"
    )


def predict_known(m, p10, p01, q10, q01, s=1):
    return people_cau.predict(m, p10, p01, q10, q01, s, "on")


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            for k in range(1, m + 1):
                out.append((m, k, p10, p01, q10, q01))
    return out
