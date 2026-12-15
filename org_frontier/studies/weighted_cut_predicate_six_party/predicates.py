"""Structural predicates and the closed form for weighted_cut_predicate_v2. Plain Python, no PyPhi.

P_v1: #1445's light-voter predicate (copied from light_voter_predicate/census.py).
P_v2: leading-order (low-noise) ranking of voter groups by loss per severed link (hypotheses.md).
closed_form: exact Phi(all-off) = Loss(I*), I* = argmin Loss(I)/|I| (ties -> larger Loss).
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import log2


def table(w, q):
    return tuple(int(sum(a * b for a, b in zip(w, x)) >= q) for x in product((0, 1), repeat=len(w)))


def swings(t, n):
    xs = list(product((0, 1), repeat=n))
    idx = {x: i for i, x in enumerate(xs)}
    return [sum(1 for x in xs if x[i] == 0 and t[idx[x[:i] + (1,) + x[i + 1:]]] != t[idx[x]]) for i in range(n)]


def canon(t, n):
    xs = list(product((0, 1), repeat=n))
    idx = {x: i for i, x in enumerate(xs)}
    best = None
    for p in permutations(range(n)):
        tt = tuple(t[idx[tuple(x[p[j]] for j in range(n))]] for x in xs)
        best = tt if best is None or tt < best else best
    return best


def minimal_winning(t, n):
    xs = list(product((0, 1), repeat=n))
    win = [frozenset(i for i in range(n) if x[i]) for j, x in enumerate(xs) if t[j]]
    return [c for c in win if not any(o < c for o in win)]


def p_v1(w, q):
    n = len(w)
    t = table(w, q)
    s = swings(t, n)
    L = {i for i in range(n) if s[i] == min(s)}
    if len(L) < 2 or len(L) == n:
        return False
    return max(len(c & L) for c in minimal_winning(t, n)) == 1


def _lead(w, q, x):
    n = len(w)
    off = [i for i in range(n) if not x[i]]
    s = sum(w[i] for i in range(n) if x[i])
    if s >= q:
        return (0, 1)
    for d in range(1, len(off) + 1):
        c = sum(1 for T in combinations(off, d) if s + sum(w[i] for i in T) >= q)
        if c:
            return (d, c)
    return (99, 0)


def _lo_score(w, q, I):
    n, k = len(w), len(I)
    if sum(w[i] for i in I) >= q:
        return None
    terms = []
    for xs in product((0, 1), repeat=k):
        x = [0] * n
        for i, v in zip(I, xs):
            x[i] = v
        terms.append(_lead(w, q, x))
    d0 = _lead(w, q, (0,) * n)
    D = min(t[0] for t in terms)
    while True:
        C = Fraction(sum(t[1] for t in terms if t[0] == D), 2 ** k) - (d0[1] if d0[0] == D else 0)
        if C > 0 or D > n:
            break
        D += 1
    return (-D, C / k)


def p_v2(w, q):
    """Return (flag, tie, I): flag if some group of >= 2 voters ranks strictly ahead of every single voter."""
    n = len(w)
    bs = bm = None
    for k in range(1, n + 1):
        for I in combinations(range(n), k):
            s = _lo_score(w, q, I)
            if s is None:
                continue
            if k == 1:
                bs = (s, I) if bs is None or s < bs[0] else bs
            elif bm is None or s < bm[0] or (s == bm[0] and len(I) > len(bm[1])):
                bm = (s, I)
    flag = bm is not None and bm[0] < bs[0]
    tie = bm is not None and bm[0] == bs[0]
    return flag, tie, (bm[1] if flag else bs[1])


def _p_off(w, q, eta, x):
    t = 0.0
    for o in product((0, 1), repeat=len(w)):
        p = 1.0
        for xi, oi in zip(x, o):
            p *= (1 - eta) if xi == oi else eta
        if sum(a * b for a, b in zip(w, o)) < q:
            t += p
    return t


def closed_form(w, q, eta):
    """(Phi, I*, naive): Phi = Loss(I*), I* minimizing Loss(I)/|I|; naive = min single-voter Loss (#1397)."""
    n = len(w)
    a0 = _p_off(w, q, eta, (0,) * n)
    N = sum(1 for x in product((0, 1), repeat=n) if sum(a * b for a, b in zip(w, x)) < q)
    cache = {}
    best, naive = None, None
    for k in range(1, n + 1):
        for I in combinations(range(n), k):
            vals = []
            for xs in product((0, 1), repeat=k):
                x = [0] * n
                for i, v in zip(I, xs):
                    x[i] = v
                x = tuple(x)
                if x not in cache:
                    cache[x] = _p_off(w, q, eta, x)
                vals.append(cache[x])
            loss = a0 * log2(a0 / (sum(vals) / len(vals))) / N
            key = (loss / k, -loss)
            if best is None or key < best[0]:
                best = (key, loss, I)
            if k == 1:
                naive = loss if naive is None else min(naive, loss)
    return best[1], best[2], naive


def predicted_cut(n, I):
    core = "S" + "".join(f"P{i + 1}" for i in range(n) if i not in I)
    return [sorted(set([core]))[0]] + [f"P{i + 1}" for i in I]
