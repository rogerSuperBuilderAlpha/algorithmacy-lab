"""Predictions for a threshold hub that needs only k of its m people (k < m), in the two uniform states. No PyPhi call here.

Rule (as in `system_phi_from_links.run.build`): hub next = 1 iff at least k of the m people are on now (commit noise p); each person copies the hub (people noise q).
Statement tested: in a uniform state (everyone on, or everyone off) the hub is a positive-phi system only for the two extreme rules,
  - k = m with everyone on ("all must say yes"), and
  - k = 1 with everyone off ("any one yes" seen from the all-off side: the 0/1-relabelled twin of the first, exact because p and q are symmetric),
and then it has the closed-form phi of `system_phi_closed_form` (whole) and the in-context laws of `triad_in_context` (parts: hub plus r of the m people, the rest held in the same state).
Every other (k, state) has phi 0 for the whole network and for every subsystem.
"""
from org_frontier.studies.system_phi_closed_form import laws as closed
from org_frontier.studies.triad_in_context.laws import law

PS = (0.04, 0.14, 0.27, 0.38)
QS = (0.05, 0.09, 0.16, 0.26, 0.37)
MS_WHOLE = (2, 3, 4, 5)
MS_PARTS = (3, 4)
STATES = ("on", "off")


def cells():
    return [(p, q) for p in PS for q in QS]


def positive(m, k, state):
    return (state == "on" and k == m) or (state == "off" and k == 1)


def class_phi(m, r, p, q):
    return closed.predict(m, p, q)["phi"] if r == m else law(r, m - r, p, q)["phi"]


def predicted_phi(m, k, state, idx, p, q):
    """idx: node indices of the subsystem; node 0 is the hub."""
    if not positive(m, k, state) or 0 not in idx:
        return 0.0
    return class_phi(m, len(idx) - 1, p, q)


def predictions():
    out = {}
    for p, q in cells():
        out[f"{p!r},{q!r}"] = {str(m): dict(whole=closed.predict(m, p, q)["phi"], family=closed.predict(m, p, q)["family"]) for m in MS_WHOLE}
    return out
