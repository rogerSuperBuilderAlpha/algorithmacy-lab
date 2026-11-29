"""Predictions of the whole-hub laws (`system_phi_closed_form`) and the in-context law (`triad_in_context.laws.law`) for a hub against its own parts. No PyPhi call here.

For a hub of m people (all-on, k = m, commit noise p, people noise q), every subsystem with at least two nodes is either
  - hub-containing with r of the m people (1 <= r <= m): phi = in-context law (r, b = m - r)  (r = m is the whole hub: the stand-alone law, b = 0), or
  - people-only (hub held on as background): phi = 0 (checked in `triad_in_context` and `pair_in_context`).
The "main complex" of the network is the subsystem with the largest phi. Class of a subsystem = r for hub-containing subsystems, 0 for people-only.
"""
from org_frontier.studies.system_phi_closed_form import laws as closed
from org_frontier.studies.triad_in_context.laws import law

PS = (0.03, 0.09, 0.16, 0.22, 0.28, 0.34, 0.42)
QS = (0.04, 0.10, 0.14, 0.22, 0.30, 0.40)
MS = (3, 4)   # four-party and five-party hubs (the networks of 4 and 5 nodes)


def cells():
    return [(p, q) for p in PS for q in QS]


def class_phi(m, r, p, q):
    return closed.predict(m, p, q)["phi"] if r == m else law(r, m - r, p, q)["phi"]


def predictions():
    out = {}
    for p, q in cells():
        cell = {}
        for m in MS:
            phis = {str(r): class_phi(m, r, p, q) for r in range(1, m + 1)}
            ranked = sorted(phis.items(), key=lambda kv: -kv[1])
            cell[str(m)] = dict(phi=phis, main_complex_class=ranked[0][0], top_gap=ranked[0][1] - ranked[1][1],
                                whole_above_best_part=phis[str(m)] > max(v for k, v in phis.items() if k != str(m)),
                                whole_gap=abs(phis[str(m)] - max(v for k, v in phis.items() if k != str(m))),
                                whole_above_next=phis[str(m)] > phis[str(m - 1)], next_gap=abs(phis[str(m)] - phis[str(m - 1)]))
        out[f"{p!r},{q!r}"] = cell
    return out
