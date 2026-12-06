"""Closed form for the system phi of an all-yes threshold hub (k = m) and where the reported cut switches sides.

Node 0 = hub, nodes 1..m = people, all-ones state, commit noise p, people noise q.
  a = (1-q)^m, P = (1-p) a, r = 2^-m (all m people must be on), h = r(1-2p)+p, D = 2^m h (a + q^m).
Two candidate cuts carry the whole answer (all link sets of one family, with every one of the m*m cells that the cut can also remove):
  hub->people family  : cause = (P/D) m Lh,  effect = P m Lh,   Lh = log2(2(1-q))
  people->hub family  : cause = (P/D) Ls,    effect = P Ls,     Ls = log2((1-p)/lam),  lam = 2^-m (1-2p) + p
Each family's phi is min(cause, effect) = P min(1, 1/D) x (m Lh or Ls); both are scored over N = m*m cells.
System phi = P min(1, 1/D) min(m Lh, Ls). The hub->people family is reported iff m Lh < Ls, else the people->hub family.
Switch point: m log2(2(1-q*)) = Ls  =>  q* = 1 - 2^(Ls/m - 1).
Cause binds iff D > 1, effect iff D < 1.
"""
import math

MS = (2, 3, 4, 5)
PS = (0.05, 0.20)
OFFSETS = (-0.03, 0.03)
FIXED_Q = (0.05, 0.45)
ZERO_RULES = [(2, 1), (5, 3), (5, 4)]


def parts(m, p, q):
    a = (1 - q) ** m
    P = (1 - p) * a
    h = 2.0 ** -m * (1 - 2 * p) + p
    D = 2 ** m * h * (a + q ** m)
    Lh = math.log2(2 * (1 - q))
    lam = 2.0 ** -m * (1 - 2 * p) + p
    Ls = math.log2((1 - p) / lam)
    return a, P, D, Lh, Ls


def q_star(m, p):
    Ls = parts(m, p, 0.1)[4]
    return 1 - 2 ** (Ls / m - 1)


def predict(m, p, q):
    a, P, D, Lh, Ls = parts(m, p, q)
    w = P * min(1.0, 1.0 / D)
    hub = w * m * Lh
    ppl = w * Ls
    return dict(phi=min(hub, ppl), score=min(hub, ppl) / (m * m), N=m * m, family="hub->people" if hub < ppl else "people->hub",
                binding="cause" if D > 1 else "effect", D=D, hub_family=hub, people_family=ppl,
                cause=(P / D) * (m * Lh if hub < ppl else Ls), effect=P * (m * Lh if hub < ppl else Ls))


def cells():
    out = []
    for m in MS:
        for p in PS:
            qs = round(q_star(m, p), 6)
            qlist = sorted({FIXED_Q[0], round(qs + OFFSETS[0], 4), round(qs + OFFSETS[1], 4), FIXED_Q[1]})
            for q in qlist:
                out.append((m, m, p, q))
    for (m, k) in ZERO_RULES:
        out.append((m, k, 0.05, 0.10))
    return out
