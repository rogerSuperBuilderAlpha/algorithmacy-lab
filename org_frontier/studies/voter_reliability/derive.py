"""Derivation of the hub network whose voters have their own flip probabilities eps_j (no PyPhi call): TPM builder, effect and cause sides,
per-cut values, derived partition list, closed-form weakest cut, the full-definition effect argmax, and the vectors of eps_j used by the study.

Network: hub S (node 0), n voters; S' = rule on the voters read through independent flips of probability eta (P(x; eta));
voter_j' = S flipped with probability ev[j], independently. Formulas are those of hypotheses.md.
"""

import math
import random
from functools import lru_cache
from itertools import combinations, product

import numpy as np

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import table_of
from org_frontier.studies.voter_reliability.cuts import Num, enumerate_cuts

TOL = 1e-9
TIE = 1e-12


def noisy_tpm(w, q, eta, ev):
    """State-by-node TPM: hub column as input_tpm (eta); voter j column ev[j] or 1 - ev[j] by the hub bit (ev = 0: input_tpm exactly)."""
    n = len(w)
    tpm = input_tpm(table_of(w, q), n, eta)
    for k in range(tpm.shape[0]):
        for j in range(n):
            tpm[k, j + 1] = (1 - ev[j]) if (k & 1) else ev[j]
    return tpm


def theta(e):
    return e / (1 - e)


def lam(ev):
    p = 1.0
    for e in ev:
        p *= theta(e)
    return 1 - math.log2(1 + p)


def homog_partner(ev):
    """The homogeneous vector with the same product of theta_j."""
    p = 1.0
    for e in ev:
        p *= theta(e)
    th = p ** (1 / len(ev))
    return (th / (1 + th),) * len(ev)


def G_lam(p, f, lm):
    q = 1 - p
    t1 = p * (math.log2(p / f) + lm) if p > 0 else 0.0
    t0 = q * (math.log2(q / (1 - f)) + lm) if q > 0 else 0.0
    return t1 - t0


def tval(w, q, x):
    return int(sum(a * b for a, b in zip(w, x)) >= q)


@lru_cache(maxsize=None)
def num(w, q, eta):
    return Num(w, q, eta)


def a_star(w, q, x, eta, lm):
    h = num(tuple(w), q, eta)
    return 1 if G_lam(h.pS1[x], h.f, lm) > 0 else 0


@lru_cache(maxsize=None)
def _p_grid(w, q, x):
    """P(x; eta) on the grid eta = 1e-6 + k 1e-4 (k = 0..4999, capped below 1/2)."""
    etas = [min(1e-6 + k * 1e-4, 0.5 - 1e-9) for k in range(5000)]
    return etas, [Num(w, q, e).pS1[x] for e in etas], Num(w, q, 0.25).f


def eta_star(w, q, x, lm):
    """First eta in (0, 0.5) where the effect hub value of voters x switches (scan of the 1e-4 grid, bisect to 1e-13); None if none."""
    etas, ps, f = _p_grid(tuple(w), q, x)
    a0 = 1 if G_lam(ps[0], f, lm) > 0 else 0
    for k in range(1, len(etas)):
        if (1 if G_lam(ps[k], f, lm) > 0 else 0) != a0:
            lo, hi = etas[k - 1], etas[k]
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (m, hi) if a_star(w, q, x, m, lm) == a0 else (lo, m)
            return hi
    return None


def effect_argmax(w, q, x, s0, eta, ev):
    """The next state maximizing p log2(p / U), straight from the definitions (p = P_a V(v | s0), U = f_a [V(v | 0) + V(v | 1)] / 2): no shortcut."""
    n = len(w)
    h = num(tuple(w), q, eta)
    P = h.pS1[x]
    best, bs = -math.inf, None
    for a in (0, 1):
        pa, fa = (P, h.f) if a == 1 else (1 - P, 1 - h.f)
        for v in product((0, 1), repeat=n):
            v_s0 = v_0 = v_1 = 1.0
            for j in range(n):
                v_s0 *= (1 - ev[j]) if v[j] == s0 else ev[j]
                v_0 *= (1 - ev[j]) if v[j] == 0 else ev[j]
                v_1 *= (1 - ev[j]) if v[j] == 1 else ev[j]
            p = pa * v_s0
            u = fa * 0.5 * (v_0 + v_1)
            ii = p * math.log2(p / u)
            if ii > best:
                best, bs = ii, (a,) + v
    return bs, best


def specs(w, q, eta, ev, s0, x):
    """Derived specified states, ii_e, ii_c and the quantities used by the cut formulas, for the state (s0, x)."""
    n = len(w)
    N = n + 1
    h = num(tuple(w), q, eta)
    f = h.f
    P = h.pS1[x]
    lm = lam(ev)
    a = 1 if G_lam(P, f, lm) > 0 else 0
    pa, fa = (P, f) if a == 1 else (1 - P, 1 - f)
    V0 = 1.0
    for e in ev:
        V0 *= 1 - e
    wj = [math.log((1 - e) / e) for e in ev]
    W1 = sum(wj[j] for j in range(n) if x[j] == 1)
    W0 = sum(wj[j] for j in range(n) if x[j] == 0)
    D = abs(W1 - W0)
    c0s = (0, 1) if D < 1e-12 else ((1,) if W1 > W0 else (0,))
    ystar = (1,) * n if s0 == 1 else (0,) * n
    q0 = h.pS1[ystar] if s0 == 1 else 1 - h.pS1[ystar]
    fs = f if s0 == 1 else 1 - f
    pi_y = q0 / (2 ** n * fs)
    pi = pi_y / (1 + math.exp(-D))
    pmax = q0 * max(math.prod((1 - ev[j]) if x[j] == c else ev[j] for j in range(n)) for c in (0, 1))
    return dict(h=h, f=f, P=P, a=a, pa=pa, fa=fa, V0=V0, lam=lm, eff=(a,) + (s0,) * n, ii_e=V0 * pa * (math.log2(pa / fa) + lm), D=D, c0s=c0s,
                tie=len(c0s) == 2, ystar=ystar, q0=q0, pi_y=pi_y, pi=pi, N=N, n=n, s0=s0, x=x, ev=tuple(ev), ii_c=pi * math.log2(2 ** N * pi), pmax=pmax,
                pi0=pi_y / (1 + math.exp(-D)))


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


def t_of(sp, c0):
    """t_j: log2(2 eps_j) if voter j disagrees with the specified cause (x_j != c0), log2(2 (1 - eps_j)) if it agrees."""
    return [math.log2(2 * e) if sp["x"][j] != c0 else math.log2(2 * (1 - e)) for j, e in enumerate(sp["ev"])]


def cut_phis(sp, c0, mask, jm):
    """(phi_c, phi_e) of the cut with voters-to-S severed = mask and S-to-voters severed = jm, for the cause state (c0, ystar)."""
    n, h = sp["n"], sp["h"]
    gc = h.p_s1(sp["ystar"], mask)
    gc = gc if sp["s0"] == 1 else 1 - gc
    ge = h.p_s1(sp["x"], mask)
    ge = ge if sp["a"] == 1 else 1 - ge
    t = t_of(sp, c0)
    s = se = 0.0
    for j in range(n):
        if (jm >> j) & 1:
            s += t[j]
            se += math.log2(2 * (1 - sp["ev"][j]))
    phc = sp["pi"] * (math.log2(sp["q0"] / gc) + s)
    phe = sp["V0"] * sp["pa"] * (math.log2(sp["pa"] / ge) + se)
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
    """Closed form of hypotheses.md: for each k the J of the k smallest t_j; returns (Phi, tied set of cuts, tied J sets (0-based voters), normalized phi)."""
    n = sp["n"]
    t = t_of(sp, c0)
    order = sorted(range(n), key=lambda j: t[j])
    cand = []
    for k in range(1, n + 1):
        tk = t[order[k - 1]]
        tolt = TIE * (n - k + 1) * k / sp["pi"]
        base = [j for j in range(n) if t[j] < tk - tolt]
        grp = [j for j in range(n) if abs(t[j] - tk) <= tolt]
        for extra in combinations(grp, k - len(base)):
            J = tuple(sorted(base + list(extra)))
            phc = sp["pi"] * sum(t[j] for j in J)
            phe = sp["V0"] * sp["pa"] * sum(math.log2(2 * (1 - sp["ev"][j])) for j in J)
            phi = min(phc, phe)
            cand.append((phi / ((n - k + 1) * k), phi, J))
    best = min(c[0] for c in cand)
    tied = [c for c in cand if c[0] - best <= TIE]
    cutset = {out_cut_matrix(n, (0,) + tuple(j + 1 for j in range(n) if j not in c[2])) for c in tied}
    return max(c[1] for c in tied), cutset, sorted({c[2] for c in tied}), best


def old_family(sp, c0):
    """#1506's closed form for equal eps_j: pi* [mu l + (n - r* - mu) h], r* minimizing the normalized value; returns (Phi, tie count)."""
    n = sp["n"]
    e = sp["ev"][0]
    mu = sum(1 for xj in sp["x"] if xj != c0)
    l_, hh = math.log2(2 * e), math.log2(2 * (1 - e))
    cand = []
    for r in range(0, n - mu + 1):
        phc = sp["pi"] * (mu * l_ + (n - r - mu) * hh)
        phe = sp["V0"] * sp["pa"] * ((n - r) * hh)
        phi = min(phc, phe)
        cand.append((phi / ((r + 1) * (n - r)), phi, r))
    best = min(c[0] for c in cand)
    tied = [c for c in cand if c[0] - best <= TIE]
    return max(c[1] for c in tied), sum(math.comb(n - mu, c[2]) for c in tied)


def targeting(sp, c0, J):
    """(T1, T2, T3) of hypotheses.md for a weakest cut that severs the hub links of the voters J (0-based set)."""
    n, ev, x = sp["n"], sp["ev"], sp["x"]
    D = [j for j in range(n) if x[j] != c0]
    A = [j for j in range(n) if x[j] == c0]
    JD = [j for j in J if j in D]
    JA = [j for j in J if j in A]
    t1 = bool(JD) and min(ev[j] for j in JD) <= min(ev[j] for j in D) + 1e-15
    t2 = (not JA) or all(j in J for j in D)
    out_d = [j for j in D if j not in J]
    out_a = [j for j in A if j not in J]
    t3 = all(ev[j] <= ev[i] + 1e-15 for j in JD for i in out_d) and all(ev[j] >= ev[i] - 1e-15 for j in JA for i in out_a)
    return t1, t2, t3


def vectors(n):
    """[(label group, delta or None, eps vector)] for n voters."""
    out = []
    for e in (0.05, 0.25):
        out.append(("hom", None, (e,) * n))
    if n == 2:
        gr = [(0.02, 0.2), (0.2, 0.02), (0.1, 0.4), (0.4, 0.1), (0.01, 0.45), (0.3, 0.05)]
    elif n == 3:
        base = (0.02, 0.1, 0.4)
        gr = sorted(set(__import__("itertools").permutations(base))) + [(0.01, 0.2, 0.2), (0.2, 0.2, 0.01), (1e-6, 0.2, 0.4), (0.45, 0.45, 0.02)]
    else:
        gr = [(0.02, 0.05, 0.2, 0.4), (0.4, 0.2, 0.05, 0.02), (0.2, 0.02, 0.4, 0.05), (0.05, 0.4, 0.02, 0.2), (0.01, 0.01, 0.3, 0.3), (0.3, 0.3, 0.01, 0.01), (1e-6, 0.1, 0.3, 0.45)]
    out += [("graded", None, v) for v in gr]
    if n >= 3:
        b = 1 / (1 + ((1 - 0.3) / 0.3) ** (n - 1))
        for d in (-1e-4, -1e-6, 1e-6, 1e-4):
            out.append(("cswitch", d, (b + d,) + (0.3,) * (n - 1)))
        if n == 3:
            ks = 4 * 0.4 ** 3
            for d in (-1e-4, -1e-6, 0.0, 1e-6, 1e-4):
                out.append(("kswitch", d, (ks + d, 0.4, 0.01)))
        else:
            ks = 8 * 0.4 ** 4
            for d in (-1e-4, -1e-6, 0.0, 1e-6, 1e-4):
                out.append(("kswitch", d, (ks + d, 0.4, 0.4, 0.01)))
    rng = random.Random(20261213)
    for _ in range({2: 6, 3: 12, 4: 6}[n]):
        out.append(("random", None, tuple(round(math.exp(rng.uniform(math.log(0.005), math.log(0.45))), 6) for _ in range(n))))
    return out
