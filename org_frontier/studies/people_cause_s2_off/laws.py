"""When everyone is off, a two-person outgoing cut is free exactly when the quota is at least three.

After the official mixed_cause_s2 rows were in hand, the two-person
outgoing piece of those already-published mixed-cut rows was used to
write down a candidate: when everyone is off, a two-person outgoing
cut is free exactly when the quota is at least 3, and is not free when
the quota is 1 or 2. When the quota is 1, that non-free cost equals the
already-confirmed backward-looking two-person formula (the all-off,
hub-needs-one case). Those already-run rows, and the rates used there,
are not official cases here. This study tests the candidate on a fresh
official all-off grid, at every quota. It does not claim a closed-form
formula for the non-free quota-2 cases.
"""
from org_frontier.studies.asymmetric_cut_cause import laws as people_cau

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the official grids
# listed in mixed_cause_s2, people_cause_s2, people_cause_mid,
# people_cause_any_quota, or people_effect_free, or in the official
# mixed_cause_s2 rows from which the candidate was read.
SETTINGS = (
    (0.14, 0.14, 0.09, 0.09),
    (0.40, 0.40, 0.21, 0.21),
    (0.11, 0.25, 0.16, 0.16),
    (0.25, 0.11, 0.16, 0.16),
    (0.14, 0.14, 0.08, 0.30),
    (0.14, 0.14, 0.30, 0.08),
    (0.11, 0.25, 0.08, 0.30),
    (0.25, 0.11, 0.30, 0.08),
)

S = 2
BAR = 1e-9


def predict_known(m, p10, p01, q10, q01, s=2):
    return people_cau.predict(m, p10, p01, q10, q01, s, "off")


def is_free(k):
    return k >= 3


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            for k in range(1, m + 1):
                out.append((m, k, p10, p01, q10, q01))
    return out
