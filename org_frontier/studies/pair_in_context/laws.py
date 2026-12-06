"""Closed-form law for a two-party hub (hub + one person), alone or inside a bigger all-on hub, and its comparison with the hub's three-party law. No PyPhi call here.

Setting: all-on present state, hub commit noise p, people noise q (each person copies the hub with noise q; the hub fires iff all of its people were on, with noise p).
Derivation (see hypotheses.md): PyPhi's backward (cause) table weights every background person's past state by the likelihood of the whole present state. With b background persons held on,
the weight of "all background persons were on" is w = 1/(1 + 2p(2^b - 1)), independent of q, so the hub's cause-side probability given the person was on is
    c_b = p + (1 - 2p) w = p + (1 - 2p)/(1 + 2p(2^b - 1))          (b = 0: c = 1 - p, the stand-alone pair)
and the repertoire normaliser is c_b + p. The pair's cause values (specified past state: hub on, person on) are
    W_b = c_b (1 - q)/(c_b + p),  hub->person family: W_b * Lh,  Lh = log2(2(1 - q));  person->hub family: W_b * Ls_b,  Ls_b = log2(2 c_b/(c_b + p)).
The effect values are P*Lh and P*Ls with P = (1-p)(1-q), Ls = log2(2(1-p)) (never smaller than the cause values; the cause side binds).
phi_pair = W_b min(Lh, Ls_b); when Lh == Ls_b exactly (a tie of the two families) PyPhi reports the cut of both links and phi is doubled (its tie rule: minimum of (normalised phi, -phi)).
Reported cut matrix strings: '0100' (hub->person) if Lh < Ls_b, '0010' (person->hub) if Ls_b < Lh, '0110' at an exact tie.
"""
import math

from org_frontier.studies.system_phi_closed_form import laws as closed

PS = (0.05, 0.11, 0.20, 0.30, 0.40)
QS = (0.03, 0.08, 0.12, 0.18, 0.25, 0.35, 0.45)
TIE_RTOL = 1e-12


def c_b(p, b):
    return p + (1 - 2 * p) / (1 + 2 * p * (2 ** b - 1))


def pair(p, q, b):
    c = c_b(p, b)
    W = c * (1 - q) / (c + p)
    Lh = math.log2(2 * (1 - q))
    Ls = math.log2(2 * c / (c + p))
    tie = abs(Lh - Ls) <= TIE_RTOL
    phi = W * min(Lh, Ls) * (2 if tie else 1)
    cut = "0110" if tie else ("0100" if Lh < Ls else "0010")
    return dict(phi=phi, cut=cut, tie=tie, c=c, W=W, Lh=Lh, Ls=Ls)


def tie_q(p, b=1):
    """The q at which the two families tie for a pair with b background persons: 1 - q = c/(c + p)."""
    c = c_b(p, b)
    return p / (c + p)


def cells():
    out = [(p, q) for p in PS for q in QS]
    out += [(p, p) for p in (0.05, 0.10, 0.20, 0.30)]
    for p in (0.10, 0.20):
        t = tie_q(p, 1)
        out += [(p, t), (p, round(t + 0.001, 6))]
    return out


def predictions():
    out = {}
    for p, q in cells():
        s, x1, x2 = pair(p, q, 0), pair(p, q, 1), pair(p, q, 2)
        t = closed.predict(2, p, q)["phi"]
        out[f"{p!r},{q!r}"] = dict(standalone=s, ctx1=x1, ctx2=x2, triad=t, triad_above_best_pair=t > x1["phi"])
    return out
