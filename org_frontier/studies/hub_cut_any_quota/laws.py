"""The hub-to-people effect formula does not depend on the quota.

In the all-on state, cutting e of the hub's outgoing links to people
has the same effect value as asymmetric_hub_cut.predict_effect_on,
for every quota k from 1 through m. In the all-off state, it has the
same effect value as predict_effect_off (the rate flip), again for
every k. A two-link cut is twice a one-link cut. This holds under
even or uneven rates.

The cause-side formula of asymmetric_hub_cut is only claimed in the
two regimes where it was already confirmed: all-on with k = m, and
all-off with k = 1. Exploratory probes at other k found that the
whole-network score was zero and that the cause value did not match
that formula; those probes are disclosed in hypotheses.md and are
not official cases. This study does not claim a cause formula
outside those two regimes.
"""
from org_frontier.studies.asymmetric_hub_cut import laws as hub_laws
from org_frontier.studies.cause_effect_link_cuts import laws as linklaws

MS = (2, 3, 4, 5)
# Fresh official 4-tuples. None of these was used in the exploratory
# probes, or in the official grids of asymmetric_hub_cut,
# asymmetric_noise_law, spare_cut_value, asymmetric_cut_value,
# asymmetric_cut_cause, asymmetric_both_families_cut, or
# asymmetric_large_hub.
SETTINGS = (
    (0.13, 0.13, 0.16, 0.16),
    (0.29, 0.29, 0.21, 0.21),
    (0.05, 0.23, 0.15, 0.15),
    (0.23, 0.05, 0.15, 0.15),
    (0.13, 0.13, 0.09, 0.31),
    (0.13, 0.13, 0.31, 0.09),
    (0.05, 0.23, 0.09, 0.31),
    (0.23, 0.05, 0.31, 0.09),
)


def is_symmetric(p10, p01, q10, q01):
    return p10 == p01 and q10 == q01


def predict_effect(m, p10, p01, q10, q01, e, state):
    return hub_laws.predict_effect(m, p10, p01, q10, q01, e, state)


def predict_cause(m, p10, p01, q10, q01, e, state):
    return hub_laws.predict_cause(m, p10, p01, q10, q01, e, state)


def old_linklaw_effect(m, p, q, e):
    return linklaws.value(m, m, p, q, tuple(range(1, e + 1)), (), "effect")


def known_cause_regime(k, m, state):
    return (state == "on" and k == m) or (state == "off" and k == 1)


def cells():
    out = []
    for p10, p01, q10, q01 in SETTINGS:
        for m in MS:
            for k in range(1, m + 1):
                out.append((m, k, "on", p10, p01, q10, q01))
                out.append((m, k, "off", p10, p01, q10, q01))
    return out
