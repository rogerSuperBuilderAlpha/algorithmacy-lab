"""Cause value at single-node cuts of a k-of-m threshold hub, read off the cause repertoire by hand (all-ones present state).

Cause repertoire over pasts (hub h', people x'), uniform prior: pi(h', x') = L_h(x') * L_p(h') / D, where
L_h(x') = 1 - p if sum(x') >= k else p; L_p(h') = a if h' else q^m (a = (1 - q)^m);
D = 2^m * h * (a + q^m), h = r(1 - 2p) + p, r = P(Bin(m, 1/2) >= k).
Specified past state s* = (hub on, first k people on, the rest off): pi* = (1 - p) * a / D.
Cut of a node's outgoing links = that input replaced by an unconstrained (uniform) one; cause value = pi* * log2(pi* / pi_cut(s*)):
  person j <= k : pi_cut = a / (2D)                      -> value pi* * log2(2(1 - p)) = g(p) a / D
  person j > k  : pi_cut = pi*                           -> value 0
  hub           : pi_cut = (1 - p) / (2 * 2^m * h)       -> value pi* * log2(2a / (a + q^m))
  all people    : pi_cut = a / (2^m * (a + q^m))         -> value pi* * log2((1 - p) / h)
"""
import math
from math import comb

PS, QS = (0.05, 0.15), (0.10, 0.25, 0.40)
RULES = [(3, 2), (4, 2), (4, 3), (5, 3), (5, 4), (3, 3), (4, 4), (4, 1)]


def r_of(m, k):
    return sum(comb(m, j) for j in range(k, m + 1)) / 2 ** m


def values(m, k, p, q):
    a = (1 - q) ** m
    h = r_of(m, k) * (1 - 2 * p) + p
    d = 2 ** m * h * (a + q ** m)
    pi = (1 - p) * a / d
    return dict(pi=pi, on=pi * math.log2(2 * (1 - p)), off=0.0, hub=pi * math.log2(2 * a / (a + q ** m)),
                people=pi * math.log2((1 - p) / h), h=h, D=d)


def cells():
    return [(m, k, p, q) for (m, k) in RULES for p in PS for q in QS]
