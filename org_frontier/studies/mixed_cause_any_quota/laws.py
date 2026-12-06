"""A mixed cut's backward-looking cost is the two costs added together, at every quota.

After unofficial checks on already-published rates, those checks were
used to write down a candidate: the backward-looking cost of a mixed
cut (one hub-to-people link together with a one-person outgoing cut)
equals the sum of the two separate backward-looking costs, at every
quota and in both starting states. Those unofficial checks, and the
rates used there, are not official cases here. This study tests the
candidate on a fresh official grid. It does not claim a closed-form
formula for the people-outgoing piece of the mixed cut.
"""
MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the official grids
# listed in people_effect_free or people_cause_mid, or in the unofficial
# mixed-cause checks from which the candidate was read, or in
# people_cause_any_quota.
SETTINGS = (
    (0.20, 0.20, 0.14, 0.14),
    (0.37, 0.37, 0.25, 0.25),
    (0.09, 0.23, 0.15, 0.15),
    (0.23, 0.09, 0.15, 0.15),
    (0.20, 0.20, 0.08, 0.26),
    (0.20, 0.20, 0.26, 0.08),
    (0.09, 0.23, 0.08, 0.26),
    (0.23, 0.09, 0.26, 0.08),
)

E = 1
S = 1
BAR = 1e-9


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            for k in range(1, m + 1):
                for state in ("on", "off"):
                    out.append((m, k, state, p10, p01, q10, q01))
    return out
