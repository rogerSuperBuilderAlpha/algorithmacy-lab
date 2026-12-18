"""Predict the tie set of weakest cuts just below the input-noise onset from the rule alone (no PyPhi, no cut list).

State 0...0, n voters (N = n+1 nodes). P0(x) = P(S'=0 | actual voters x), p0 = P0(0...0).
For a set M of voters whose inputs to S are severed (no S -> voter connection severed):
    g(M)  = mean over x_M in {0,1}^M of P0(x_M, 0 elsewhere)        (cut probability of the specified state)
    L(M)  = log2(p0 / g(M));   phi(M) = (p0 / Z) L(M),  Z = (1-f) 2^n
The largest severed count among cuts with that M is |M| n (each voter in M its own part, cut outward), so the normalized
value is (p0/Z) L(M) / (|M| n) and the weakest cuts are the M that minimize L(M)/|M|.
"""

import math
from itertools import product

from org_frontier.studies.cut_tie_structure.cuts import Num


def voters_of(mask, n):
    return [i for i in range(n) if (mask >> i) & 1]


def out_cut(mask, n):
    """Each voter in mask cut off from all other nodes (node 0 = S, voter i = node i+1)."""
    N = n + 1
    m = [[0] * N for _ in range(N)]
    for i in voters_of(mask, n):
        for j in range(N):
            if j != i + 1:
                m[i + 1][j] = 1
    return tuple(tuple(r) for r in m)


def group_cut(mask, n):
    """The group of voters in mask as one part, cut outward (|M| (N-|M|) connections)."""
    N = n + 1
    inside = {i + 1 for i in voters_of(mask, n)}
    m = [[0] * N for _ in range(N)]
    for a in inside:
        for b in range(N):
            if b not in inside:
                m[a][b] = 1
    return tuple(tuple(r) for r in m)


def predict(w, q, eta, tol=1e-12):
    h = Num(w, q, eta)
    n = h.n
    zero = (0,) * n
    p0 = 1 - h.pS1[zero]
    ratios = {}
    for mask in range(1, 2 ** n):
        idx = voters_of(mask, n)
        tot = 0.0
        for vals in product((0, 1), repeat=len(idx)):
            x = [0] * n
            for i, b in zip(idx, vals):
                x[i] = b
            tot += 1 - h.pS1[tuple(x)]
        g = tot / 2 ** len(idx)
        ratios[mask] = math.log2(p0 / g) / len(idx)
    best = min(ratios.values())
    tied = sorted(m for m, r in ratios.items() if r - best <= tol)
    return dict(masks=tied, cuts=[out_cut(m, n) for m in tied], best_ratio=best, n=n)
