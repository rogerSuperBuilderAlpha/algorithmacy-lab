"""When the backward-looking one-person outgoing cost is also free.

In the two already-studied regimes, that cost is the forward-looking
cost divided by D. After unofficial checks on already-published rates,
those checks were used to read off a candidate: in the all-off state
with k > 1 the backward-looking cost is also free, and in the all-on
state with k < m it is not free. Those already-run rows, the unofficial
checks, and the rates used there, are not official cases here. This
study tests the candidate on a fresh official grid and does not claim
a closed-form cost for the all-on cases that are not free.
"""
from org_frontier.studies.asymmetric_cut_cause import laws as people_cau

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the official grids
# listed in people_effect_free, or in the unofficial mid-quota checks,
# or in mixed_effect_any_quota / general_hub_cause / hub_cause_* rates.
SETTINGS = (
    (0.13, 0.13, 0.11, 0.11),
    (0.28, 0.28, 0.20, 0.20),
    (0.07, 0.19, 0.15, 0.15),
    (0.19, 0.07, 0.15, 0.15),
    (0.13, 0.13, 0.06, 0.25),
    (0.13, 0.13, 0.25, 0.06),
    (0.07, 0.19, 0.06, 0.25),
    (0.19, 0.07, 0.25, 0.06),
)

S = 1
FREE_BAR = 1e-9


def known_cause_regime(k, m, state):
    return (state == "on" and k == m) or (state == "off" and k == 1)


def predict_cause(m, p10, p01, q10, q01, s, state):
    return people_cau.predict(m, p10, p01, q10, q01, s, state)


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            for k in range(1, m + 1):
                for state in ("on", "off"):
                    out.append((m, k, state, p10, p01, q10, q01))
    return out
