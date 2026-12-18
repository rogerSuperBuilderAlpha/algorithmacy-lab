"""Closed forms for the hub-and-voters network from the states O = (0,0^n), A = (1,1^n), B = (1,0^n), C = (0,1^n). No PyPhi call.

Notation (hypotheses.md): P(x) = P(S'=1 | voters x), f = share of 1s in the rule's table, P_1 = P, P_0 = 1 - P, f_1 = f, f_0 = 1 - f.
State (s0, v^n):
  effect state (a*, s0^n), a* = 1 iff G(P(v^n)) > 0, G(p) = p[log2(p/f)+1] - (1-p)[log2((1-p)/(1-f))+1]
  ii_e = P_a [log2(P_a / f_a) + 1],  P_a = P_{a*}(v^n)
  cause state (v, y*), y* = 1^n if s0 = 1 else 0^n;  p_c = P_{s0}(y*);  Z = 2^n f_{s0};  ii_c = (p_c/Z) log2(p_c / (Z / 2^N))
Cuts out(M) (|M| n severed) and s(M) (|M| severed): phi_e(M) = P_a log2(P_a / g_e(M)),  phi_c(M) = (p_c/Z) log2(p_c / g_c(M)),
  g_e(M) = mean over x_M in {0,1}^M of P_a(x_M, v elsewhere),  g_c(M) = mean over y_M of P_{s0}(y_M, y* elsewhere),  phi(M) = min(phi_c, phi_e).
  normalized values: phi/(|M| n) for out(M), phi/|M| for s(M).
"""

import math
from itertools import product

from org_frontier.studies.disagreeing_voter_states.cuts import Num

STATES = {"O": (0, 0), "A": (1, 1), "B": (1, 0), "C": (0, 1)}  # name -> (hub value s0, common voter value v)


def G(p, f):
    q = 1 - p
    t1 = p * (math.log2(p / f) + 1) if p > 0 else 0.0
    t0 = q * (math.log2(q / (1 - f)) + 1) if q > 0 else 0.0  # q rounds to 0 for tiny eta: the term is 0
    return t1 - t0


def state_tuple(name, n):
    s0, v = STATES[name]
    return (s0,) + (v,) * n


def closed(w, q, eta, name):
    s0, v = STATES[name]
    n = len(w)
    N = n + 1
    h = Num(w, q, eta)
    f = h.f
    P = h.pS1[(v,) * n]
    a = 1 if G(P, f) > 0 else 0
    pe, fa = (P, f) if a == 1 else (1 - P, 1 - f)
    ystar = (1,) * n if s0 == 1 else (0,) * n
    pc = h.pS1[ystar] if s0 == 1 else 1 - h.pS1[ystar]
    Z = 2 ** n * (f if s0 == 1 else 1 - f)
    return dict(h=h, f=f, a=a, p_e=pe, f_a=fa, eff=(a,) + (s0,) * n, ii_e=pe * (math.log2(pe / fa) + 1),
                cause=(v,) + ystar, ystar=ystar, p_c=pc, Z=Z, ii_c=pc / Z * math.log2(pc / (Z / 2 ** N)))


def _mean_p(h, base, idx, sign):
    """mean over the voters in idx (values 0/1) of P_sign(x), x = base with those voters replaced."""
    tot = 0.0
    for vals in product((0, 1), repeat=len(idx)):
        x = list(base)
        for i, b in zip(idx, vals):
            x[i] = b
        p = h.pS1[tuple(x)]
        tot += p if sign == 1 else 1 - p
    return tot / 2 ** len(idx)


def out_cut(mask, n):
    N = n + 1
    m = [[0] * N for _ in range(N)]
    for i in range(n):
        if (mask >> i) & 1:
            for j in range(N):
                if j != i + 1:
                    m[i + 1][j] = 1
    return tuple(tuple(r) for r in m)


def s_cut(mask, n):
    N = n + 1
    m = [[0] * N for _ in range(N)]
    for i in range(n):
        if (mask >> i) & 1:
            m[i + 1][0] = 1
    return tuple(tuple(r) for r in m)


def group_cut(mask, n):
    """The voters of mask as one part, cut outward: |M| (N - |M|) severed."""
    N = n + 1
    m = [[0] * N for _ in range(N)]
    for i in range(n):
        if (mask >> i) & 1:
            for j in range(N):
                if not (1 <= j <= n and (mask >> (j - 1)) & 1):
                    m[i + 1][j] = 1
    return tuple(tuple(r) for r in m)


def predict_cut(w, q, eta, name, family="orig", tol=1e-12):
    """family 'orig' = out(M) and s(M) (as pre-registered); 'amended' = out(M) and group(M) (Amendment 1)."""
    s0, v = STATES[name]
    n = len(w)
    c = closed(w, q, eta, name)
    h = c["h"]
    rows = []
    for mask in range(1, 2 ** n):
        idx = [i for i in range(n) if (mask >> i) & 1]
        ge = _mean_p(h, (v,) * n, idx, c["a"])
        gc = _mean_p(h, c["ystar"], idx, s0)
        phe = c["p_e"] * math.log2(c["p_e"] / ge)
        phc = c["p_c"] / c["Z"] * math.log2(c["p_c"] / gc)
        rows.append(dict(mask=mask, k=len(idx), phi_c=phc, phi_e=phe, phi=min(phc, phe)))
    cands = []
    for r in rows:
        cands.append((r["phi"] / (r["k"] * n), r["phi"], out_cut(r["mask"], n), r["mask"], "out"))
        if family == "orig":
            cands.append((r["phi"] / r["k"], r["phi"], s_cut(r["mask"], n), r["mask"], "s"))
        else:
            cands.append((r["phi"] / (r["k"] * (n + 1 - r["k"])), r["phi"], group_cut(r["mask"], n), r["mask"], "g"))
    best = min(x[0] for x in cands)
    tied = [x for x in cands if x[0] - best <= tol]
    return dict(rows=rows, norm=best, phi=max(x[1] for x in tied), cuts=[x[2] for x in tied],
                labels=[(x[4], x[3]) for x in tied], closed=c)


def eta_star(w, q, name="O"):
    """First eta in (0, 0.5) where the specified effect state of 'name' switches (scan from 1e-6 in 1e-4 steps, bisect to 1e-13); None if none."""
    s0, v = STATES[name]
    n = len(w)

    def a_of(e):
        h = Num(w, q, e)
        return 1 if G(h.pS1[(v,) * n], h.f) > 0 else 0
    a0 = a_of(1e-6)
    prev, k = 1e-6, 1
    while prev < 0.5 - 1e-4:
        cur = min(1e-6 + k * 1e-4, 0.5 - 1e-9)
        if a_of(cur) != a0:
            lo, hi = prev, cur
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (m, hi) if a_of(m) == a0 else (lo, m)
            return hi
        prev, k = cur, k + 1
    return None
