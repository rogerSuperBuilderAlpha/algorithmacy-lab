"""Cells for spare_voter_rule: k-of-m threshold hubs, none of which was run before the hypotheses were committed."""

SPARE_RULES = [(2, 1), (6, 1), (6, 2), (6, 3), (6, 4), (6, 5)]   # k < m
CONTROL_RULES = [(3, 3), (6, 6)]                                  # k = m (the "all yes" hub)
PS = (0.05, 0.15)
QS = (0.02, 0.25)


def cells():
    return [(m, k, p, q) for (m, k) in SPARE_RULES + CONTROL_RULES for p in PS for q in QS]


def h0(p, m):
    return 2.0 ** (-m) * (1 - 2 * p) + p


def control_predict(m, p, q):
    """The conjunctive-hub laws from two_noises_conjunctive and conjunctive_cause_law (k = m)."""
    import math
    a = (1 - q) ** m
    vp = (1 - p) * a * math.log2((1 - p) / h0(p, m))
    vh = (1 - p) * a * math.log2(a * 2 ** m)
    d = 2 ** m * h0(p, m) * (a + q ** m)
    return dict(effect=min(vp, vh), cause=min(vp, vh) / d)
