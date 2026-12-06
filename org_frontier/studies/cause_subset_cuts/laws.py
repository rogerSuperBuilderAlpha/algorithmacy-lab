"""Cause value at the cut of any subset S of people's outgoing links (and at the hub's cut), threshold hub, all-ones state.

Notation as in cause_cut_repertoire: a = (1 - q)^m, h = r(1 - 2p) + p, D = 2^m * h * (a + q^m), pi* = (1 - p) * a / D.
S has s people, t of them among the first k (on in the specified past). rho = P(Bin(s, 1/2) >= t), lam = rho (1 - 2p) + p.
Derived by hand: cause value at the cut of S = pi* * log2((1 - p) / lam)   (t = 0 gives 0; s = 1, t = 1 gives g(p) a / D; S = all people gives Cut P).
Hub's cut (identified post hoc in cause_cut_repertoire, 48/48 there, not derived): pi* * log2(a * 2^m).
"""
import math
from itertools import combinations
from math import comb

PS, QS = (0.08, 0.20), (0.15, 0.33)
RULES = [(4, 1), (4, 2), (4, 3), (4, 4), (5, 2), (5, 3), (5, 4)]


def r_of(m, k):
    return sum(comb(m, j) for j in range(k, m + 1)) / 2 ** m


def base(m, k, p, q):
    a = (1 - q) ** m
    h = r_of(m, k) * (1 - 2 * p) + p
    d = 2 ** m * h * (a + q ** m)
    return a, h, d, (1 - p) * a / d


def subset_value(m, k, p, q, S):
    a, h, d, pi = base(m, k, p, q)
    s, t = len(S), sum(1 for j in S if j <= k)
    rho = sum(comb(s, i) for i in range(t, s + 1)) / 2 ** s
    lam = rho * (1 - 2 * p) + p
    return pi * math.log2((1 - p) / lam)


def hub_value(m, k, p, q):
    a, h, d, pi = base(m, k, p, q)
    return pi * math.log2(a * 2 ** m)


def subsets(m):
    return [S for s in range(1, m + 1) for S in combinations(range(1, m + 1), s)]


def cells():
    return [(m, k, p, q) for (m, k) in RULES for p in PS for q in QS]
