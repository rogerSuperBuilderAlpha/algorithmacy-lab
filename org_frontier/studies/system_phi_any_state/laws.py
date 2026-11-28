"""System phi of a threshold hub in ANY present state, predicted from first principles (no PyPhi).

Node 0 = hub, nodes 1..m = people. Hub next = 1 iff at least k people are on now, then flipped with probability p.
Person j next = hub now, flipped with probability q. Present state x = (hub, people...).
IIT 4.0 analyses the system at the states IT specifies, not at the present state:
  effect state e* = argmax_e  P(e|x) log2( P(e|x) / Pu(e) ),   P(e|x) = P(next = e | now = x), Pu = same with every input a fair coin.
  cause  state c* = argmax_c  r(c) log2( r(c) 2^n ),           r(c) = P(x|c) / D, D = sum_c P(x|c).
If either of these two numbers is <= 0, the system gets phi = 0 (PyPhi's NO_CAUSE / NO_EFFECT short circuit).
A cut replaces the output of each cut link by a fair coin for that link only:
  hub->j cut  : person j's factor becomes 1/2;     j->hub cut : the hub factor is averaged over a fair bit in place of person j's bit.
Link-set values (the rule of cause_effect_link_cuts, now at the specified states):
  effect value = P(e*|x) log2( P(e*|x) / Pcut(e*|x) );   cause value = r(c*) log2( P(x|c*) / Pcut(x|c*) ).
Cut phi = min(cause, effect); score = phi / N (N = cut cells of the system cut); reported cut = smallest score, ties (1e-9) to the larger phi.
Values can be negative when the specified state is unlikely under the uncut system; the rule above is applied as is.
"""
import math
from itertools import product

from pyphi import combinatorics  # enumeration order of set partitions only; no phi is computed with PyPhi in this file
from pyphi.direction import Direction

TIE = 1e-9


def hub_prob(x0, people, k, p):
    """P(hub next = x0 | people bits now)."""
    on = 1 if sum(people) >= k else 0
    return (1 - p) if x0 == on else p


def person_prob(xj, hub, q):
    return (1 - q) if xj == hub else q


def lik(x, c, m, k, p, q, Eh=(), S=()):
    """P(next = x | now = c) with hub->j cut for j in Eh and j->hub cut for j in S (fair coin replaces that output)."""
    people = list(c[1:])
    if S:
        tot = 0.0
        for bits in product((0, 1), repeat=len(S)):
            pe = people[:]
            for j, b in zip(S, bits):
                pe[j - 1] = b
            tot += hub_prob(x[0], pe, k, p)
        hf = tot / 2 ** len(S)
    else:
        hf = hub_prob(x[0], people, k, p)
    f = hf
    for j in range(1, m + 1):
        f *= 0.5 if j in Eh else person_prob(x[j], c[0], q)
    return f


def specified(m, k, p, q, x):
    """Returns (c*, e*, II_c, II_e, margin_c, margin_e); margins = gap between best and second best II (0 means a tie)."""
    n = m + 1
    states = list(product((0, 1), repeat=n))
    D = sum(lik(x, c, m, k, p, q) for c in states)
    iic = {c: (lik(x, c, m, k, p, q) / D) * math.log2(lik(x, c, m, k, p, q) / D * 2 ** n) for c in states}
    pu = {}
    for e in states:
        pu[e] = sum(lik(e, c, m, k, p, q) for c in states) / 2 ** n
    iie = {}
    for e in states:
        pe = lik(e, x, m, k, p, q)
        iie[e] = pe * math.log2(pe / pu[e])
    sc, se = sorted(states, key=lambda s: -iic[s]), sorted(states, key=lambda s: -iie[s])
    return sc[0], se[0], iic[sc[0]], iie[se[0]], iic[sc[0]] - iic[sc[1]], iie[se[0]] - iie[se[1]], D


def link_values(m, k, p, q, x, c_star, e_star, D, Eh, S):
    P = lik(x, c_star, m, k, p, q)
    r = P / D
    cv = r * math.log2(P / lik(x, c_star, m, k, p, q, Eh, S))
    Pe = lik(e_star, x, m, k, p, q)
    ev = Pe * math.log2(Pe / lik(e_star, x, m, k, p, q, Eh, S))
    return cv, ev


def pyphi_order(n):
    """Cut matrices (tuples of n*n bits) in the order PyPhi's SET_UNI/BI scheme yields them, first occurrence only."""
    seen, out = set(), []
    for partition in combinatorics.set_partitions(set(range(n)), nontrivial=True):
        for directions in product(Direction.all(), repeat=len(partition)):
            c = [[0] * n for _ in range(n)]
            for part, d in zip(partition, directions):
                non = [x for x in range(n) if x not in part]
                src, tgt = (non, list(part)) if d == Direction.CAUSE else (list(part), non)
                for a in src:
                    for b in tgt:
                        c[a][b] = 1
                if d == Direction.BIDIRECTIONAL:
                    for a in tgt:
                        for b in src:
                            c[a][b] = 1
            bits = tuple(v for row in c for v in row)
            if bits not in seen:
                seen.add(bits)
                out.append(bits)
    return out


def predict(m, k, p, q, x, order=None):
    """Prediction in two layers:
      full_min : the cut with the smallest score over ALL cuts (what a full search would report), ties to the larger phi.
      reported : PyPhi evaluates cuts in its enumeration order and STOPS at the first cut whose phi is not positive;
                 it then reports the smallest score among the cuts evaluated so far. (This is the rule predicted here.)"""
    n = m + 1
    c_star, e_star, iic, iie, mc, me, D = specified(m, k, p, q, x)
    out = dict(c_star="".join(map(str, c_star)), e_star="".join(map(str, e_star)), II_c=iic, II_e=iie, margin_c=mc, margin_e=me)
    if iic <= 0 or iie <= 0:
        out.update(phi=0.0, short_circuit=True, stopped=False)
        return out
    order = order or pyphi_order(n)
    rows = []
    stop = None
    for i, bits in enumerate(order):
        Eh = tuple(j for j in range(1, n) if bits[j])
        S = tuple(j for j in range(1, n) if bits[j * n])
        cv, ev = (0.0, 0.0) if not Eh and not S else link_values(m, k, p, q, x, c_star, e_star, D, Eh, S)
        phi = min(cv, ev)
        rows.append((phi / sum(bits), phi, bits, sum(bits), cv, ev))
        if stop is None and phi <= TIE:
            stop = i
    def pick(rs):
        low = min(r[0] for r in rs)
        near = [r for r in rs if r[0] - low <= TIE]
        top = max(r[1] for r in near)
        tied = [r for r in near if top - r[1] <= TIE]
        return low, top, tied
    flow, ftop, ftied = pick(rows)
    seen = rows if stop is None else rows[: stop + 1]
    low, top, tied = pick(seen)
    b = tied[0]
    out.update(phi=top, score=low, N=b[3], tied=["".join(map(str, r[2])) for r in tied], short_circuit=False,
               stopped=stop is not None, stop_index=stop, n_cuts=len(rows), cause=b[4], effect=b[5],
               full_min_phi=ftop, full_min_score=flow, full_min_tied=["".join(map(str, r[2])) for r in ftied])
    return out


# Grid (out of sample: none of these (p, q) pairs and none of the m = 4, 5 rules were looked at during development)
GRID = [  # (m, rules k, (p, q) pairs)
    (2, (1, 2), ((0.07, 0.20), (0.10, 0.25), (0.03, 0.30))),
    (3, (1, 2, 3), ((0.07, 0.20), (0.10, 0.25), (0.03, 0.30))),
    (4, (1, 2, 3, 4), ((0.07, 0.20), (0.03, 0.30))),
    (5, (3,), ((0.07, 0.20),)),
]
TIE_SPEC = 1e-9


def states(m):
    return list(product((0, 1), repeat=m + 1))


def cells():
    return [(m, k, p, q, x) for (m, ks, pqs) in GRID for k in ks for (p, q) in pqs for x in states(m)]


def cell_key(m, k, p, q, x):
    return f"{m},{k},{p},{q},{''.join(map(str, x))}"
