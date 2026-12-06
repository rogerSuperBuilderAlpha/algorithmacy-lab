"""Predictions for the effect value of a cut of s people's outgoing links on a k-of-m threshold hub. No PyPhi call here.

Setting: hub of m people, k-of-m rule (hub next = 1 iff at least k people are on now, commit noise p); each person copies the hub (people noise q). Uniform present state (all on, or all off).

Derivation (no PyPhi). A cut of s people's outgoing links leaves those s people's next-state inputs unconstrained and leaves the other m - s people as they are.
- All-on: the remaining m - s people are on. The hub still meets "at least k on" with certainty (before noise) iff m - s >= k, i.e. s <= m - k. Then the hub's next-state chances are unchanged by the cut, so the effect value of the cut is 0.
- All-off: the remaining people are off, so the hub can be moved only by the unconstrained s people. They can meet the threshold only if s >= k. If s < k, even every unconstrained person on would not fire the hub (before noise), so the cut leaves the hub's next-state chances unchanged and the effect value is 0.
This is a 0/1 mirror: swapping 0 and 1 sends the k-hub in the all-off state to the (m - k + 1)-hub in the all-on state, and "s < k" to "s <= m - (m - k + 1)".

When a free cut exists (s = 1 is free: all-on with k < m, or all-off with k > 1), system phi is 0, because that cut costs nothing on the effect side. When s = 1 is not free (all-on and k = m, or all-off and k = 1), system phi is the closed form of `system_phi_closed_form` (the two cases are twins). In those two cases the one-person cut is not free, so its effect value is positive (not the system's phi, which is the cheaper family cut).

The named cut is: for each of the first s people, every outgoing cell of that person in the cut matrix, including people-to-people cells (the same counting as `system_phi_closed_form` and `family_ties_r_ge2`).
"""
from org_frontier.studies.system_phi_closed_form import laws as closed

MS = (2, 3, 4, 5)
PS = (0.06, 0.17, 0.26, 0.35)  # fresh; not the exploratory (0.10, 0.08) or the high-noise probes
QS = (0.07, 0.14, 0.23, 0.34)
STATES = ("on", "off")


def cells():
    return [(p, q) for p in PS for q in QS]


def free(m, k, state, s):
    """True iff a cut of s people's outgoing links has predicted effect phi 0."""
    if state == "on":
        return s <= m - k
    return s < k


def system_phi(m, k, state, p, q):
    if (state == "on" and k == m) or (state == "off" and k == 1):
        return closed.predict(m, p, q)["phi"]
    return 0.0


def predicted_cut_effect(m, k, state, s, p, q):
    """0 if the cut is free; None if not free (positive, no closed form registered here)."""
    return 0.0 if free(m, k, state, s) else None


def predictions():
    out = {}
    for p, q in cells():
        rec = {}
        for m in MS:
            rec[str(m)] = dict(whole=closed.predict(m, p, q)["phi"])
        out[f"{p!r},{q!r}"] = rec
    return out
