"""Effect value at the cut of ANY set C of nodes of a threshold hub (node 0 = hub, nodes 1..m = people), all-ones present state.

Rule (found by exploration in one cell, see hypotheses.md; tested here on a new grid):
  effect value(C) = P * log2(P / P_C), the effect state is all-ones, P = (1-p) a, a = (1-q)^m.
  P_C = lam * (2^-m if the hub is in C else a), where S = people in C (s of them),
        need = max(0, k - (m - s)), rho = P(Bin(s, 1/2) >= need), lam = rho (1-2p) + p.
  (Present people are all on, so only the cut people are averaged; they matter only when fewer than k uncut people are on.)
Cause side (cause_mixed_cuts): cause value(C) = (P / D) log2(P / P_C') with the cause-side lam. At the hub's cut the two sides share the same log-ratio,
so effect / cause = D = 2^m h (a + q^m), h = r (1-2p) + p, r = P(Bin(m, 1/2) >= k).
"""
import math
from itertools import combinations
from math import comb

PS, QS = (0.04, 0.18), (0.08, 0.30)
RULES = [(3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (4, 4), (5, 3)]


def r_of(m, k):
    return sum(comb(m, j) for j in range(k, m + 1)) / 2 ** m


def dee(m, k, p, q):
    a = (1 - q) ** m
    return 2 ** m * (r_of(m, k) * (1 - 2 * p) + p) * (a + q ** m)


def likelihoods(m, k, p, q, C):
    a = (1 - q) ** m
    s = sum(1 for j in C if j >= 1)
    need = max(0, k - (m - s))
    rho = sum(comb(s, i) for i in range(need, s + 1)) / 2 ** s if s > 0 else 1.0
    lam = rho * (1 - 2 * p) + p
    return (1 - p) * a, lam * (2.0 ** -m if 0 in C else a)


def effect_value(m, k, p, q, C):
    full, cut = likelihoods(m, k, p, q, C)
    return full * math.log2(full / cut)


def all_cuts(m):
    return [C for s in range(1, m + 2) for C in combinations(range(m + 1), s)]


def cells():
    return [(m, k, p, q) for (m, k) in RULES for p in PS for q in QS]


def hub_ratio(m, k, p, q):
    return dee(m, k, p, q)
