"""The two-person people-outgoing formula misses when the quota is one.

After unofficial checks on already-published people_cause_mid rates,
those checks were used to write down a candidate: when everyone is on,
the backward-looking cost of a two-person outgoing cut equals the
already-confirmed forward-looking two-person people-outgoing formula
divided by the general D from general_hub_cause, except when the
quota is 1, where that formula misses. At k = m that general D equals
the earlier D, so the candidate agrees with the already-confirmed
backward-looking two-person formula. Those unofficial checks, and the
rates used there, are not official cases here. This study tests the
candidate, and the predicted miss at quota 1, on a fresh official
all-on grid. It does not claim a replacement formula for the quota-1
cases.
"""
from org_frontier.studies.asymmetric_cut_value import laws as people_eff
from org_frontier.studies.asymmetric_cut_cause import laws as people_cau
from org_frontier.studies.general_hub_cause import laws as hub

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the official grids
# listed in people_effect_free, people_cause_mid, or people_cause_any_quota,
# or in the unofficial s=2 checks from which the candidate was read.
SETTINGS = (
    (0.22, 0.22, 0.12, 0.12),
    (0.38, 0.38, 0.22, 0.22),
    (0.10, 0.22, 0.13, 0.13),
    (0.22, 0.10, 0.13, 0.13),
    (0.22, 0.22, 0.07, 0.28),
    (0.22, 0.22, 0.28, 0.07),
    (0.10, 0.22, 0.07, 0.28),
    (0.22, 0.10, 0.28, 0.07),
)

S = 2
BAR = 1e-9


def predict(m, k, p10, p01, q10, q01, s=2):
    return people_eff.predict(m, p10, p01, q10, q01, s, "on") / hub.D(
        m, k, p10, p01, q10, q01, "on"
    )


def predict_known(m, p10, p01, q10, q01, s=2):
    return people_cau.predict(m, p10, p01, q10, q01, s, "on")


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            for k in range(1, m + 1):
                out.append((m, k, p10, p01, q10, q01))
    return out
