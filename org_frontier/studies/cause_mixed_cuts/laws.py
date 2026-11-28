"""Cause value at the cut of ANY set C of nodes of a threshold hub (node 0 = hub, nodes 1..m = people), all-ones state.

Derivation (by hand, after reading how PyPhi computes the partitioned cause value; see hypotheses.md):
  value(C) = pi* * log2( P(present | s*) / P_C(present | s*) ),
  s* = hub on + people 1..k on, pi* = (1-p) a / D, a = (1-q)^m, h = r(1-2p)+p, D = 2^m h (a + q^m),
  P = (1-p) a: hub is on with prob 1-p (people past state gives rule output 1), each of the m people is on with prob 1-q (hub past on).
  P_C: cutting a node replaces its outgoing links by a uniform average over that node's states:
    - hub in C: each person's input is a fair coin, so the people factor is 2^-m instead of a;
    - S = people in C (s of them, t of them among the first k): the hub's input from S is averaged,
      so the hub factor is lam = rho (1-2p) + p, rho = P(Bin(s, 1/2) >= t), instead of 1-p.
  So the ratio is  (a 2^m if hub in C else 1) * (1-p)/lam.
This is computed from the rule alone, with no PyPhi call.
"""
import math
from itertools import combinations
from math import comb

PS, QS = (0.06, 0.25), (0.12, 0.40)
RULES = [(3, 1), (3, 2), (3, 3), (4, 2), (4, 3), (5, 2), (5, 4)]


def r_of(m, k):
    return sum(comb(m, j) for j in range(k, m + 1)) / 2 ** m


def base(m, k, p, q):
    a = (1 - q) ** m
    h = r_of(m, k) * (1 - 2 * p) + p
    d = 2 ** m * h * (a + q ** m)
    return a, h, d, (1 - p) * a / d


def likelihoods(m, k, p, q, C):
    """(uncut, cut) probability of the present all-ones state given the past s*, from the rules by hand."""
    a = (1 - q) ** m
    S = [j for j in C if j >= 1]
    s, t = len(S), sum(1 for j in S if j <= k)
    rho = sum(comb(s, i) for i in range(t, s + 1)) / 2 ** s
    lam = rho * (1 - 2 * p) + p
    people = 2.0 ** -m if 0 in C else a
    return (1 - p) * a, lam * people


def cut_value(m, k, p, q, C):
    a, h, d, pi = base(m, k, p, q)
    full, cut = likelihoods(m, k, p, q, C)
    return pi * math.log2(full / cut)


def all_cuts(m):
    nodes = range(m + 1)
    return [C for s in range(1, m + 2) for C in combinations(nodes, s)]


def cells():
    return [(m, k, p, q) for (m, k) in RULES for p in PS for q in QS]
