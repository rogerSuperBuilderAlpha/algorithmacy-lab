"""Naive weighted ratio law (copied from weighted_ratio_law/formulas.py, #1397, via heavy_and_any_cut; no PyPhi)."""

from itertools import product
from math import log2


def p_stay(w, q, eta, x):
    t = 0.0
    for o in product((0, 1), repeat=len(w)):
        p = 1.0
        for xi, oi in zip(x, o):
            p *= (1 - eta) if xi == oi else eta
        if sum(a * b for a, b in zip(w, o)) < q:
            t += p
    return t


def per_voter(w, q, eta):
    """A0 * log2(2 A0 / (A0 + A1_i)) / N for each voter i; N = number of input patterns short of q."""
    n = len(w)
    a0 = p_stay(w, q, eta, (0,) * n)
    N = sum(1 for x in product((0, 1), repeat=n) if sum(a * b for a, b in zip(w, x)) < q)
    out = []
    for i in range(n):
        x = [0] * n
        x[i] = 1
        a1 = p_stay(w, q, eta, tuple(x))
        out.append(a0 * log2(2 * a0 / (a0 + a1)) / N)
    return N, out


def predicted(w, q, eta):
    return min(per_voter(w, q, eta)[1])
