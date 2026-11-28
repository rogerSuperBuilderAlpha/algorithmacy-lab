"""Cause and effect value at the cut of ANY set of links of a threshold hub (node 0 = hub, nodes 1..m = people), all-ones state.

Links: hub->j (j = 1..m) and j->hub. A cut link's source output is replaced by a fair coin for that one link.
Rule (the same likelihood ratio as cause_mixed_cuts and effect_group_cuts, now per link):
  P = (1-p) a, a = (1-q)^m.
  Let Eh = set of j whose hub->j link is cut (size e), S = set of j whose j->hub link is cut (size s, t of them among the first k).
  People factor: (1/2)^e (1-q)^(m-e).
  Hub factor, cause side:  lam_c = rho_c (1-2p) + p, rho_c = P(Bin(s, 1/2) >= t).
  Hub factor, effect side: lam_e = rho_e (1-2p) + p, rho_e = P(Bin(s, 1/2) >= max(0, k-(m-s))).
  P_E = lam * people factor.
  Cause value = (P/D) log2(P / P_E^cause); effect value = P log2(P / P_E^effect); D = 2^m h (a + q^m), h = r(1-2p)+p, r = P(Bin(m,1/2) >= k).
"""
import math
from itertools import product
from math import comb

PS, QS = (0.07, 0.20), (0.10, 0.35)
RULES = [(3, 1), (3, 2), (3, 3), (4, 2), (4, 3)]


def r_of(m, k):
    return sum(comb(m, j) for j in range(k, m + 1)) / 2 ** m


def dee(m, k, p, q):
    a = (1 - q) ** m
    return 2 ** m * (r_of(m, k) * (1 - 2 * p) + p) * (a + q ** m)


def likelihoods(m, k, p, q, Eh, S, side):
    """(uncut, cut) probability of the present state; Eh = people whose hub->j link is cut, S = people whose j->hub link is cut."""
    a = (1 - q) ** m
    s, e = len(S), len(Eh)
    need = sum(1 for j in S if j <= k) if side == "cause" else max(0, k - (m - s))
    rho = sum(comb(s, i) for i in range(need, s + 1)) / 2 ** s if s > 0 else 1.0
    lam = rho * (1 - 2 * p) + p
    return (1 - p) * a, lam * 0.5 ** e * (1 - q) ** (m - e)


def value(m, k, p, q, Eh, S, side):
    full, cut = likelihoods(m, k, p, q, Eh, S, side)
    w = full / dee(m, k, p, q) if side == "cause" else full
    return w * math.log2(full / cut)


def link_sets(m):
    out = []
    for bits in product((0, 1), repeat=2 * m):
        if any(bits):
            Eh = tuple(j + 1 for j in range(m) if bits[j])
            S = tuple(j + 1 for j in range(m) if bits[m + j])
            out.append((Eh, S))
    return out


def key(Eh, S):
    return "h" + "".join(map(str, Eh)) + "_p" + "".join(map(str, S))


def cells():
    return [(m, k, p, q) for (m, k) in RULES for p in PS for q in QS]
