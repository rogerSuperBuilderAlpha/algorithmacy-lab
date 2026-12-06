"""A mixed cut with a two-person outgoing piece still adds backward, at every quota.

After unofficial checks on already-published mixed_cause_any_quota
rates, those checks were used to write down a candidate: the
backward-looking cost of a mixed cut of one hub-to-people link
together with a two-person outgoing cut equals the sum of the two
separate backward-looking costs, at every quota, in both the all-on
and all-off states. Those unofficial checks, and the rates used
there, are not official cases here. This study tests the candidate
on a fresh official grid. It does not claim a closed-form formula
for the two-person outgoing piece of the mixed cut.
"""
MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the official grids
# listed in people_effect_free, people_cause_mid, people_cause_any_quota,
# or mixed_cause_any_quota, or in the unofficial s=2 mixed-cause checks
# from which the candidate was read.
SETTINGS = (
    (0.16, 0.16, 0.10, 0.10),
    (0.33, 0.33, 0.21, 0.21),
    (0.12, 0.22, 0.11, 0.11),
    (0.22, 0.12, 0.11, 0.11),
    (0.18, 0.18, 0.07, 0.25),
    (0.18, 0.18, 0.25, 0.07),
    (0.12, 0.22, 0.07, 0.25),
    (0.22, 0.12, 0.25, 0.07),
)

E = 1
S = 2
BAR = 1e-9


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            for k in range(1, m + 1):
                for state in ("on", "off"):
                    out.append((m, k, state, p10, p01, q10, q01))
    return out
