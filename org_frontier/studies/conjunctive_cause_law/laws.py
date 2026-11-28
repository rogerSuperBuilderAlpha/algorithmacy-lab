"""Closed-form predictions for the conjunctive hub with commit noise p and people noise q (m = n - 1 people)."""
import math


def h0(p, m):
    return 2.0 ** (-m) * (1 - 2 * p) + p


def qstar(p, m):
    return 1 - ((1 - p) / h0(p, m)) ** (1 / m) / 2


def predict(n, p, q):
    m = n - 1
    a = (1 - q) ** m
    vp = (1 - p) * a * math.log2((1 - p) / h0(p, m))
    vh = (1 - p) * a * math.log2(a * 2 ** m)
    d = 2 ** m * h0(p, m) * (a + q ** m)
    cp, ch = vp / d, vh / d
    cause, effect = min(cp, ch), min(vp, vh)
    return dict(V_P=vp, V_H=vh, D=d, C_P=cp, C_H=ch, cause=cause, effect=effect, system=min(cause, effect),
                effect_cut="P" if vp < vh else "H", cause_cut="P" if cp < ch else "H")


def cells():
    grid = [(n, p, q) for n in (3, 4, 5) for p in (0.03, 0.15, 0.25) for q in (0.01, 0.15, 0.25, 0.35)]
    six = [(6, p, q) for p in (0.10, 0.15) for q in (0.05, 0.20, 0.30)]
    cross = []
    for n in (3, 4, 5):
        for p in (0.15, 0.25):
            qs = qstar(p, n - 1)
            cross += [(n, p, round(qs - 0.01, 6)), (n, p, round(qs + 0.01, 6))]
    return grid, six, cross
