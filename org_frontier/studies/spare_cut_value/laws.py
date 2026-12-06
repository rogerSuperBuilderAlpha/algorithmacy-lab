"""Effect value of a non-free cut of s people's outgoing links on a k-of-m threshold hub.

Setting: hub of m people, k-of-m rule, commit noise p, each person copies the hub (people noise q).
The two twin cases where a one-person outgoing cut is not free: all-on and k = m, and all-off and k = 1.
`spare_person_cut` (PR #1210) showed those cuts have positive effect, but did not register a formula for the value.
`cause_effect_link_cuts` already gives the effect value of any set of hub<->people links in the all-on state.

Derivation (no PyPhi). A cut of s people's outgoing links, in the all-on state with k = m, is the people->hub link set S of size s (the people-to-people cells in the named cut do not change the score, because people do not listen to each other). The link-cut effect rule then says:
  a = (1-q)^m, P = (1-p) a, rho = 2^{-s}, lam = rho(1-2p)+p,
  effect = P log2((1-p)/lam).
For s = 1 this is P log2(2(1-p)). The 0/1 swap sends the k = 1 all-off network to the same formula at the same (p, q). When p and q are equal in both directions, that is the same number in both twins.

This is exactly `cause_effect_link_cuts.value` for the all-on k = m network, Eh = (), S = the first s people, side = effect.
"""
import math
from org_frontier.studies.cause_effect_link_cuts import laws as linklaws
from org_frontier.studies.system_phi_closed_form import laws as closed

MS = (2, 3, 4, 5)
# Fresh official settings; none of these (p, q) pairs were used in the exploratory probes,
# in spare_person_cut, or in cause_effect_link_cuts.
PS = (0.09, 0.18, 0.28, 0.38)
QS = (0.11, 0.16, 0.24, 0.33)
STATES = ("on", "off")


def effect(m, p, q, s):
    a = (1.0 - q) ** m
    P = (1.0 - p) * a
    rho = 2.0 ** (-s)
    lam = rho * (1.0 - 2.0 * p) + p
    return P * math.log2((1.0 - p) / lam)


def linklaw_effect(m, p, q, s):
    return linklaws.value(m, m, p, q, Eh=(), S=tuple(range(1, s + 1)), side="effect")


def system_phi(m, p, q):
    return closed.predict(m, p, q)["phi"]


def cells():
    """Official (p, q, m, k, state) twin rows."""
    out = []
    for p in PS:
        for q in QS:
            for m in MS:
                out.append((p, q, m, m, "on"))
                out.append((p, q, m, 1, "off"))
    return out


def predictions():
    out = {}
    for p in PS:
        rec = {}
        for q in QS:
            rec[f"{q}"] = {
                str(m): dict(s1=effect(m, p, q, 1), s2=effect(m, p, q, 2) if m >= 3 else None, whole=system_phi(m, p, q))
                for m in MS
            }
        out[f"{p}"] = rec
    return out
