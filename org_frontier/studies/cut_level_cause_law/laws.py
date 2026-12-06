"""Cut-level cause formula: the cause value at the cut of person 1's outgoing links, for k-of-m threshold hubs, all-ones state.

cause(person-1 cut) = g(p) * a / D, with a = (1 - q)^m, g(p) = (1 - p)(1 + log2(1 - p)),
D = 2^m * h * (a + q^m), h = r(1 - 2p) + p, r = P(at least k of m fair coins are heads).
This is the formula of spare_cause_law, now read as a statement about one cut rather than about the reported value.
"""
from org_frontier.studies.spare_cause_law.laws import predict_cause, r_of  # noqa: F401

PS, QS = (0.06, 0.18), (0.12, 0.30)
SPARE = [(3, 2), (4, 2), (4, 3), (5, 2), (5, 4)]
ALLYES = [(3, 3), (4, 4), (5, 5)]
ANY = [(3, 1), (5, 1)]


def cells():
    return [(m, k, p, q) for rules in (SPARE, ALLYES, ANY) for (m, k) in rules for p in PS for q in QS]


def group(m, k):
    if k == m:
        return "allyes"
    if k == 1:
        return "any"
    return "spare_hi" if r_of(m, k) > 0.5 else ("spare_eq" if r_of(m, k) == 0.5 else "spare_lo")
