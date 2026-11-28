"""Predictions for a k-of-m threshold hub (hub says yes iff at least k of its m people said yes), commit noise p, people noise q.

r = P(at least k of m fair coins are heads); h = r(1 - 2p) + p; a = (1 - q)^m.
Conjunctive hub is k = m (r = 2^-m); "any yes" is k = 1.
"""
import math
from math import comb


def r_of(m, k):
    return sum(comb(m, j) for j in range(k, m + 1)) / 2 ** m


def h_of(p, m, k):
    return r_of(m, k) * (1 - 2 * p) + p


def qstar(p, m, k):
    return 1 - ((1 - p) / h_of(p, m, k)) ** (1 / m) / 2


def predict(m, k, p, q):
    a = (1 - q) ** m
    h = h_of(p, m, k)
    vp = (1 - p) * a * math.log2((1 - p) / h)
    vh = (1 - p) * a * math.log2(a * 2 ** m)
    d = 2 ** m * h * (a + q ** m)
    cp, ch = vp / d, vh / d
    cause, effect = min(cp, ch), min(vp, vh)
    return dict(V_P=vp, V_H=vh, D=d, C_P=cp, C_H=ch, cause=cause, effect=effect, system=min(cause, effect),
                effect_cut="P" if vp < vh else "H", cause_cut="P" if cp < ch else "H")


RULES = [(3, 1), (3, 2), (4, 1), (4, 2), (4, 3), (5, 1), (5, 2), (5, 3), (5, 4)]
PS = (0.05, 0.15)
QS = (0.02, 0.10, 0.25, 0.40)


def cells():
    grid = [(m, k, p, q) for (m, k) in RULES for p in PS for q in QS]
    cross = []
    for (m, k) in RULES:
        for p in PS:
            qs = qstar(p, m, k)
            if 0.03 < qs < 0.48:
                cross += [(m, k, p, round(qs - 0.01, 6)), (m, k, p, round(qs + 0.01, 6))]
    return grid, cross
