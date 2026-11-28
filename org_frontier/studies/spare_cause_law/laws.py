"""Cause-side formula for a spare-voter threshold hub (k-of-m, 2 <= k < m) at the all-ones present state.

cause phi = g(p) * a / D, with a = (1 - q)^m, g(p) = (1 - p)(1 + log2(1 - p)),
D = 2^m * h * (a + q^m), h = r(1 - 2p) + p, r = P(at least k of m fair coins are heads).
"""
import math
from math import comb


def r_of(m, k):
    return sum(comb(m, j) for j in range(k, m + 1)) / 2 ** m


def predict_cause(m, k, p, q):
    a = (1 - q) ** m
    h = r_of(m, k) * (1 - 2 * p) + p
    d = 2 ** m * h * (a + q ** m)
    g = (1 - p) * (1 + math.log2(1 - p))
    return g * a / d


A_RULES = [(3, 2), (4, 2), (4, 3), (5, 2), (5, 3), (5, 4), (6, 3), (6, 5)]
A_P, A_Q = (0.03, 0.10, 0.25), (0.05, 0.15, 0.35)
B_RULES, B_P, B_Q = [(7, 2), (7, 4), (7, 6)], (0.10,), (0.15, 0.35)
C_RULES, C_P, C_Q = [(3, 1), (5, 1)], (0.03, 0.25), (0.05, 0.35)


def cells():
    a = [(m, k, p, q) for (m, k) in A_RULES for p in A_P for q in A_Q]
    b = [(m, k, p, q) for (m, k) in B_RULES for p in B_P for q in B_Q]
    c = [(m, k, p, q) for (m, k) in C_RULES for p in C_P for q in C_Q]
    return a, b, c
