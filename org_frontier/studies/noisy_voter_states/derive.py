"""Derivation of the noisy-voter hub network (no PyPhi call): TPM builder, effect and cause sides, per-cut values, derived partition list and closed-form weakest cut.

Network: hub S (node 0), n voters; S' = rule on the voters read through independent flips of probability eta (P(x; eta));
voter_j' = S flipped with probability eps, independently (eps = 0 is the #1502 network). Formulas are those of hypotheses.md.
"""

import math
from functools import lru_cache
from itertools import combinations, product

import numpy as np

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import table_of
from org_frontier.studies.noisy_voter_states.cuts import Num, enumerate_cuts

TOL = 1e-9
TIE = 1e-12


def noisy_tpm(w, q, eta, eps):
    """State-by-node TPM: hub column as input_tpm (eta); voter columns eps or 1 - eps by the hub bit (eps = 0: input_tpm exactly)."""
    n = len(w)
    tpm = input_tpm(table_of(w, q), n, eta)
    for k in range(tpm.shape[0]):
        tpm[k, 1:] = (1 - eps) if (k & 1) else eps
    return tpm


def theta(eps):
    return eps / (1 - eps)


def lam(eps, n):
    return 1 - math.log2(1 + theta(eps) ** n)


def G_lam(p, f, lm):
    """G_lambda(p) of hypotheses.md; lm = 1 is #1502's G."""
    q = 1 - p
    t1 = p * (math.log2(p / f) + lm) if p > 0 else 0.0
    t0 = q * (math.log2(q / (1 - f)) + lm) if q > 0 else 0.0
    return t1 - t0


def tval(w, q, x):
    return int(sum(a * b for a, b in zip(w, x)) >= q)


@lru_cache(maxsize=None)
def num(w, q, eta):
    return Num(w, q, eta)


def a_star(w, q, x, eta, eps):
    h = num(tuple(w), q, eta)
    return 1 if G_lam(h.pS1[x], h.f, lam(eps, len(w))) > 0 else 0


def eta_star(w, q, x, eps):
    """First eta in (0, 0.5) where the effect hub value of voters x switches (scan from 1e-6 in 1e-4 steps, bisect to 1e-13); None if none."""
    a0 = a_star(w, q, x, 1e-6, eps)
    prev, k = 1e-6, 1
    while prev < 0.5 - 1e-4:
        cur = min(1e-6 + k * 1e-4, 0.5 - 1e-9)
        if a_star(w, q, x, cur, eps) != a0:
            lo, hi = prev, cur
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (m, hi) if a_star(w, q, x, m, eps) == a0 else (lo, m)
            return hi
        prev, k = cur, k + 1
    return None


def specs(w, q, eta, eps, s0, x):
    """Derived specified states, ii_e, ii_c and the quantities used by the cut formulas, for the state (s0, x)."""
    n = len(w)
    N = n + 1
    h = num(tuple(w), q, eta)
    f = h.f
    P = h.pS1[x]
    lm = lam(eps, n)
    a = 1 if G_lam(P, f, lm) > 0 else 0
    pa, fa = (P, f) if a == 1 else (1 - P, 1 - f)
    V0 = (1 - eps) ** n
    k = sum(x)
    mu = min(k, n - k)
    ystar = (1,) * n if s0 == 1 else (0,) * n
    q0 = h.pS1[ystar] if s0 == 1 else 1 - h.pS1[ystar]
    fs = f if s0 == 1 else 1 - f
    pi_y = q0 / (2 ** n * fs)
    pi = pi_y / (1 + theta(eps) ** (n - 2 * mu))
    c0s = (1,) if 2 * k > n else (0,) if 2 * k < n else (0, 1)
    return dict(h=h, f=f, P=P, a=a, pa=pa, fa=fa, V0=V0, lam=lm, eff=(a,) + (s0,) * n, ii_e=V0 * pa * (math.log2(pa / fa) + lm),
                k=k, mu=mu, tie=2 * k == n, ystar=ystar, q0=q0, pi_y=pi_y, pi=pi, c0s=c0s, N=N, n=n, s0=s0, x=x, eps=eps,
                ii_c=pi * math.log2(2 ** N * pi), pmax=q0 * eps ** mu * (1 - eps) ** (n - mu), pi0=pi_y / 2 if 2 * k == n else pi_y)


_CUTS = {}


def cuts(N):
    if N not in _CUTS:
        _CUTS[N] = enumerate_cuts(N)
    return _CUTS[N]


def mask_J(cm):
    N = len(cm)
    mask = sum(1 << (i - 1) for i in range(1, N) if cm[i][0])
    jm = sum(1 << (j - 1) for j in range(1, N) if cm[0][j])
    return mask, jm


def cut_phis(sp, c0, mask, jm):
    """(phi_c, phi_e) of the cut with voters-to-S severed = mask and S-to-voters severed = jm, for the cause state (c0, ystar)."""
    n, eps, h = sp["n"], sp["eps"], sp["h"]
    gc = h.p_s1(sp["ystar"], mask)
    gc = gc if sp["s0"] == 1 else 1 - gc
    ge = h.p_s1(sp["x"], mask)
    ge = ge if sp["a"] == 1 else 1 - ge
    hh = math.log2(2 * (1 - eps))
    s = 0.0
    nj = 0
    for j in range(n):
        if (jm >> j) & 1:
            nj += 1
            s += math.log2(2 * ((1 - eps) if sp["x"][j] == c0 else eps))
    phc = sp["pi"] * (math.log2(sp["q0"] / gc) + s)
    phe = sp["V0"] * sp["pa"] * (math.log2(sp["pa"] / ge) + nj * hh)
    return phc, phe


def derived_list(sp, c0):
    """[(cut matrix, nsev, phi_c, phi_e, phi)] over the derived partition list."""
    out = []
    for cm, nsev in cuts(sp["N"]).items():
        mask, jm = mask_J(cm)
        phc, phe = cut_phis(sp, c0, mask, jm)
        out.append((cm, nsev, phc, phe, min(phc, phe)))
    return out


def weakest(rows):
    """True minimum by (normalized phi, -phi): (Phi, tied set of cut matrices, normalized phi)."""
    best = min(r[4] / r[1] for r in rows)
    tied = [r for r in rows if r[4] / r[1] - best <= TIE]
    return max(r[4] for r in tied), {r[0] for r in tied}, best


def out_cut_matrix(n, part):
    """The part (node set containing S) cut outward: every entry from a node of the part to a node outside it is severed."""
    N = n + 1
    m = [[0] * N for _ in range(N)]
    for a in part:
        for b in range(N):
            if b not in part:
                m[a][b] = 1
    return tuple(tuple(r) for r in m)


def family(sp, c0):
    """Closed form of hypotheses.md: the cuts out(S u R), R a set of r majority voters; returns (Phi, tied set, r values, normalized phi)."""
    n, eps = sp["n"], sp["eps"]
    mu = sum(1 for xj in sp["x"] if xj != c0)
    l_, hh = math.log2(2 * eps), math.log2(2 * (1 - eps))
    cand = []
    for r in range(0, n - mu + 1):
        phc = sp["pi"] * (mu * l_ + (n - r - mu) * hh)
        phe = sp["V0"] * sp["pa"] * ((n - r) * hh)
        phi = min(phc, phe)
        cand.append((phi / ((r + 1) * (n - r)), phi, r))
    best = min(c[0] for c in cand)
    tied_r = [c for c in cand if c[0] - best <= TIE]
    maj = [j + 1 for j in range(n) if sp["x"][j] == c0]
    cutset = set()
    for c in tied_r:
        for R in combinations(maj, c[2]):
            cutset.add(out_cut_matrix(n, (0,) + tuple(R)))
    return max(c[1] for c in tied_r), cutset, [c[2] for c in tied_r], best


def mu_of(sp, c0):
    return sum(1 for xj in sp["x"] if xj != c0)
