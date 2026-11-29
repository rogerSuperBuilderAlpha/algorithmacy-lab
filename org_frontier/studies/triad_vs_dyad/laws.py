"""Predictions of the closed-form hub laws (`system_phi_closed_form`) for triads (hub + 2 people), dyads (hub + 1 person) and tetrads (hub + 3 people). No PyPhi call here.

All-on state, k = m (every person must be on), commit noise p, people noise q. System phi of a hub with m people is `system_phi_closed_form.laws.predict(m, p, q)['phi']`
= P min(1, 1/D) min(m Lh, Ls), Lh = log2(2(1-q)), Ls = log2((1-p)/lam): the cause and effect values that the likelihood-ratio rule gives to the link families.
The laws were checked for m = 2 to 5 (`system_phi_closed_form`: 32 all-on cells, largest difference 1.1e-15), never for m = 1; the dyad (m = 1) is therefore an extension: there D = 1, Lh = log2(2(1-q)), Ls = log2(2(1-p)),
phi = (1-p)(1-q) log2(2(1 - max(p, q))).
A dyad inside a triad: with the second person held on as background, the hub reads the one remaining person (flipped w.p. p) and the person reads the hub (flipped w.p. q): exactly the m = 1 hub.
A triad inside a tetrad (third person on as background) is likewise the m = 2 hub.
"""
import math

from org_frontier.studies.system_phi_closed_form import laws as closed

PS = (0.02, 0.08, 0.14, 0.25, 0.35)
QS = (0.02, 0.06, 0.10, 0.15, 0.20, 0.30, 0.40)


def cells():
    return [(p, q) for p in PS for q in QS]


def phi(m, p, q):
    return closed.predict(m, p, q)["phi"]


def dyad_formula(p, q):
    return (1 - p) * (1 - q) * math.log2(2 * (1 - max(p, q)))


def family(m, p, q):
    return closed.predict(m, p, q)["family"]


def predictions():
    out = {}
    for p, q in cells():
        t, d, r = phi(2, p, q), phi(1, p, q), phi(3, p, q)
        out[f"{p},{q}"] = dict(dyad=d, triad=t, tetrad=r, dyad_closed_check=dyad_formula(p, q), triad_above_dyad=t > d, tetrad_above_triad=r > t,
                               triad_family=family(2, p, q), tetrad_family=family(3, p, q), triad_over_dyad=t / d)
    return out
