"""Derivation for the hub network with per-voter flip probabilities eps_j (copied from #1523, general n; no PyPhi call): branches A and B, the two-branch rule,
the condition A - K, roots, and the fresh five-voter vectors of this study (hypotheses.md).
"""

import math
import random
from functools import lru_cache
from itertools import combinations, permutations, product

import numpy as np

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import table_of
from org_frontier.studies.crossover_tol_sweep.cuts import Num, enumerate_cuts

TOL = 1e-9
TIE = 1e-12


def noisy_tpm(w, q, eta, ev):
    """State-by-node TPM: hub column as input_tpm (eta); voter column j is ev[j] or 1 - ev[j] by the hub bit (ev = 0: input_tpm exactly)."""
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
    return dict(h=h, f=f, P=P, a=a, pa=pa, fa=fa, V0=V0, lam=lm, eff=(a,) + (s0,) * n, ii_e=V0 * pa * (math.log2(pa / fa) + lm), D=D, c0s=c0s,
                tie=len(c0s) == 2, ystar=ystar, q0=q0, pi_y=pi_y, pi=pi, N=N, n=n, s0=s0, x=x, ev=tuple(ev), ii_c=pi * math.log2(2 ** N * pi),
                w=tuple(w), q=q, eta=eta)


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
    """The part (a node set) cut outward: every entry from a node of the part to a node outside it is severed."""
    N = n + 1
    m = [[0] * N for _ in range(N)]
    for a in part:
        for b in range(N):
            if b not in part:
                m[a][b] = 1
    return tuple(tuple(r) for r in m)


def family(sp, c0):
    """Branch A, #1511's closed form: (Phi_A, tied cut set, tied J sets (0-based voters), normalized value)."""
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


def gbar1(w, q, x, eta, M):
    """Closed form of the effect-side probability of S' = 1 when the voters in M are severed from the hub (fair coins):
    sum over z of t(z) 2^-m prod_{j not in M} eta^[z_j != x_j] (1 - eta)^[z_j == x_j]."""
    n = len(w)
    Ms = set(M)
    tot = 0.0
    for z in product((0, 1), repeat=n):
        if not tval(w, q, z):
            continue
        pr = 1.0
        for j in range(n):
            if j not in Ms:
                pr *= eta if z[j] != x[j] else 1 - eta
        tot += pr
    return tot / 2 ** len(M)


def gbar(sp, M):
    g1 = gbar1(sp["w"], sp["q"], sp["x"], sp["eta"], M)
    return g1 if sp["a"] == 1 else 1 - g1


def branch_B(sp):
    """Branch B (hub-to-voter links kept): (phi_B, tied cut set, tied M sets, normalized value, beta = normalized value / V0, all (normalized, M)), None if no M has phi_e < 0."""
    n = sp["n"]
    res = []
    for m in range(1, n + 1):
        for M in combinations(range(n), m):
            phe = sp["V0"] * sp["pa"] * math.log2(sp["pa"] / gbar(sp, M))
            if phe < 0:
                res.append((phe / (m * (n + 1 - m)), phe, M))
    if not res:
        return None
    best = min(r[0] for r in res)
    tied = [r for r in res if r[0] - best <= TIE]
    cutset = {out_cut_matrix(n, tuple(j + 1 for j in r[2])) for r in tied}
    return max(r[1] for r in tied), cutset, sorted(r[2] for r in tied), best, best / sp["V0"], res


def predict(sp, c0):
    """The two-branch rule: the branch with the smaller normalized value wins; a tie within 1e-12 keeps both and Phi is the larger phi."""
    pa_, sa, ja, va = family(sp, c0)
    bb = branch_B(sp)
    out = dict(phiA=pa_, valA=va, jsets=ja, phiB=None, valB=None, msets=None, beta=None)
    if bb is None:
        out.update(win="A", phi=pa_, cutset=sa)
        return out
    pb, sb, mb, vb, beta, _ = bb
    out.update(phiB=pb, valB=vb, msets=mb, beta=beta)
    if va < vb - TIE:
        out.update(win="A", phi=pa_, cutset=sa)
    elif vb < va - TIE:
        out.update(win="B", phi=pb, cutset=sb)
    else:
        out.update(win="AB", phi=max(pa_, pb), cutset=sa | sb)
    return out


def classify(cm):
    """'A' (no voter-to-hub input severed), 'B' (no hub-to-voter link severed) or 'mixed'."""
    mask, jm = mask_J(cm)
    if mask == 0:
        return "A"
    if jm == 0:
        return "B"
    return "mixed"


def crossings(w, q, eta, s0, x, others, lo=0.02, hi=0.499, step=0.002):
    """eps_1 = e values where the normalized value of branch A equals that of branch B, for ev = (e,) + others; solved from the formulas alone."""

    def g(e):
        sp = specs(w, q, eta, (e,) + tuple(others), s0, x)
        c0 = sp["c0s"][0]
        bb = branch_B(sp)
        if bb is None or sp["tie"]:
            return None
        return family(sp, c0)[3] - bb[3]

    out = []
    e0 = lo
    g0 = g(e0)
    k = 1
    while lo + k * step <= hi:
        e1 = lo + k * step
        g1 = g(e1)
        if g0 is not None and g1 is not None and g0 * g1 < 0:
            a_, b_ = e0, e1
            ga = g0
            for _ in range(80):
                m_ = (a_ + b_) / 2
                gm = g(m_)
                if gm is None:
                    break
                if ga * gm <= 0:
                    b_ = m_
                else:
                    a_, ga = m_, gm
            es = (a_ + b_) / 2
            gs = g(es)
            if gs is not None and abs(gs) < 1e-10:
                out.append(es)
        e0, g0 = e1, g1
        k += 1
    return out


def old_vectors(n):
    """The vectors of #1511 (copied only to assert that none of the new vectors is among them)."""
    out = []
    for e in (0.05, 0.25):
        out.append((e,) * n)
    if n == 2:
        gr = [(0.02, 0.2), (0.2, 0.02), (0.1, 0.4), (0.4, 0.1), (0.01, 0.45), (0.3, 0.05)]
    elif n == 3:
        gr = sorted(set(permutations((0.02, 0.1, 0.4)))) + [(0.01, 0.2, 0.2), (0.2, 0.2, 0.01), (1e-6, 0.2, 0.4), (0.45, 0.45, 0.02)]
    else:
        gr = [(0.02, 0.05, 0.2, 0.4), (0.4, 0.2, 0.05, 0.02), (0.2, 0.02, 0.4, 0.05), (0.05, 0.4, 0.02, 0.2), (0.01, 0.01, 0.3, 0.3), (0.3, 0.3, 0.01, 0.01), (1e-6, 0.1, 0.3, 0.45)]
    out += gr
    if n >= 3:
        b = 1 / (1 + ((1 - 0.3) / 0.3) ** (n - 1))
        for d in (-1e-4, -1e-6, 1e-6, 1e-4):
            out.append((b + d,) + (0.3,) * (n - 1))
        ks = 4 * 0.4 ** 3 if n == 3 else 8 * 0.4 ** 4
        for d in (-1e-4, -1e-6, 0.0, 1e-6, 1e-4):
            out.append((ks + d, 0.4, 0.01) if n == 3 else (ks + d, 0.4, 0.4, 0.01))
    rng = random.Random(20261213)
    for _ in range({2: 6, 3: 12, 4: 6}[n]):
        out.append(tuple(round(math.exp(rng.uniform(math.log(0.005), math.log(0.45))), 6) for _ in range(n)))
    return out


def v1518(n):
    """[(group, eps vector)] of the new vectors for n voters; group is 'danger', 'two', 'mid' or 'random'."""
    out = []
    if n == 2:
        for a, b in [(0.001, 0.3), (0.01, 0.35), (0.005, 0.49), (0.02, 0.3), (0.0005, 0.4)]:
            out += [("danger", (a, b)), ("danger", (b, a))]
        out += [("mid", v) for v in [(0.15, 0.01), (0.01, 0.15), (0.25, 0.005), (0.005, 0.25)]]
    elif n == 3:
        for v in (0.3, 0.4, 0.49):
            for pair in [(0.001, 0.01), (0.01, 0.05), (0.02, 0.02)]:
                for p in range(3):
                    r = list(pair)
                    r.insert(p, v)
                    out.append(("danger", tuple(r)))
        out += [("two", v) for v in [(0.35, 0.4, 0.005), (0.3, 0.005, 0.45), (0.005, 0.3, 0.3), (0.45, 0.49, 0.001)]]
        out += [("mid", v) for v in [(0.2, 0.01, 0.01), (0.25, 0.02, 0.005), (0.15, 0.005, 0.03), (0.01, 0.22, 0.01), (0.01, 0.01, 0.28)]]
    else:
        for v in (0.3, 0.45):
            for trip in [(0.001, 0.01, 0.05), (0.02, 0.02, 0.02)]:
                for p in range(4):
                    r = list(trip)
                    r.insert(p, v)
                    out.append(("danger", tuple(r)))
        out += [("two", v) for v in [(0.3, 0.35, 0.005, 0.01), (0.4, 0.005, 0.45, 0.001), (0.005, 0.3, 0.001, 0.4)]]
        out += [("mid", v) for v in [(0.2, 0.01, 0.01, 0.01), (0.25, 0.005, 0.02, 0.01), (0.01, 0.01, 0.22, 0.005)]]
    rng = random.Random(20261214)
    for _ in range({2: 6, 3: 8, 4: 5}[n]):
        out.append(("random", tuple(round(math.exp(rng.uniform(math.log(0.003), math.log(0.49))), 6) for _ in range(n))))
    old = {tuple(v) for v in old_vectors(n)}
    assert not any(tuple(v) in old for _, v in out), "a #1518 vector is in #1511's lists"
    return out


def vectors(n):
    """[(group, eps vector)] of the fresh vectors of this study; group is 'near', 'two' or 'random'. None is in #1511's or #1518's lists."""
    out = []
    if n == 2:
        for a, b in [(0.18, 0.001), (0.2, 0.002), (0.23, 0.0001), (0.26, 0.003), (0.33, 0.008)]:
            out += [("near", (a, b)), ("near", (b, a))]
    elif n == 3:
        for v in (0.18, 0.2, 0.21, 0.23):
            for pair in [(0.001, 0.002), (0.005, 0.03)]:
                for p in range(3):
                    r = list(pair)
                    r.insert(p, v)
                    out.append(("near", tuple(r)))
        out += [("two", (0.2, 0.21, 0.001)), ("two", (0.19, 0.002, 0.24))]
    else:
        for v in (0.18, 0.2, 0.21, 0.23):
            for trip in [(0.01, 0.01, 0.005), (0.001, 0.002, 0.003)]:
                for p in range(4):
                    r = list(trip)
                    r.insert(p, v)
                    out.append(("near", tuple(r)))
    rng = random.Random(20261215)
    for _ in range({2: 6, 3: 8, 4: 5}[n]):
        out.append(("random", tuple(round(math.exp(rng.uniform(math.log(0.003), math.log(0.49))), 6) for _ in range(n))))
    old = {tuple(v) for v in old_vectors(n)} | {tuple(v) for _, v in v1518(n)}
    assert not any(tuple(v) in old for _, v in out), "a fresh vector is in #1511's or #1518's lists"
    assert len({v for _, v in out}) == len(out)
    return out


def cond(sp, c0):
    """The condition of this study: A, K, kappa, tau, eps_D, the winner by the sign of A - K, and the implied Phi and cut set."""
    n = sp["n"]
    t = sorted(t_of(sp, c0))
    A = min(sum(t[:k]) / ((n - k + 1) * k) for k in range(1, n + 1))
    bb = branch_B(sp)
    beta = bb[4]
    kappa = beta / sp["pi_y"]
    K = kappa * sp["V0"] * (1 + math.exp(-sp["D"]))
    tau = TIE / sp["pi"]
    eD = min(sp["ev"][j] for j in range(n) if sp["x"][j] != c0)
    pa_, sa, _, _ = family(sp, c0)
    g = A - K
    if g > tau:
        win, phi, cs = "B", bb[0], bb[1]
    elif g < -tau:
        win, phi, cs = "A", pa_, sa
    else:
        win, phi, cs = "AB", max(pa_, bb[0]), sa | bb[1]
    return dict(A=A, K=K, kappa=kappa, beta=beta, tau=tau, g=g, eD=eD, win=win, phi=phi, cutset=cs, phiA=pa_, phiB=bb[0], msets=bb[2],
                suff_thr=0.5 * 2 ** (K + tau), nec=0.5 * 2 ** (n * (K + tau)))


def gfun(w, q, eta, s0, x, ev):
    sp = specs(w, q, eta, ev, s0, x)
    if sp["tie"]:
        return None
    return cond(sp, sp["c0s"][0])["g"]


def roots(fn, lo, hi, steps):
    """Roots of fn on [lo, hi] by a scan of steps intervals and bisection; kept only if |fn| < 1e-10 at the root."""
    out = []
    xs = [lo + (hi - lo) * k / steps for k in range(steps + 1)]
    g0 = fn(xs[0])
    for k in range(1, len(xs)):
        g1 = fn(xs[k])
        if g0 is not None and g1 is not None and g0 * g1 < 0:
            a_, b_, ga = xs[k - 1], xs[k], g0
            for _ in range(80):
                m_ = (a_ + b_) / 2
                gm = fn(m_)
                if gm is None:
                    break
                if ga * gm <= 0:
                    b_ = m_
                else:
                    a_, ga = m_, gm
            r = (a_ + b_) / 2
            gr = fn(r)
            if gr is not None and abs(gr) < 1e-10:
                out.append(r)
        g0 = g1
    return out


def e_roots(w, q, eta, s0, x, others):
    return roots(lambda e: gfun(w, q, eta, s0, x, (e,) + tuple(others)), 0.02, 0.499, 240)


def s_roots(w, q, eta, s0, x, e1):
    n = len(w)
    return roots(lambda s: gfun(w, q, eta, s0, x, (e1,) + (s,) * (n - 1)), 0.0005, 0.3, 240)


def vectors5():
    """[(group, eps vector)] of the 14 fresh five-voter vectors, in the order fixed in hypotheses.md."""
    out = []
    small = (0.002, 0.003, 0.004, 0.005)
    for p in (0, 2):
        for e in (0.2, 0.3, 0.45):
            r = list(small)
            r.insert(p, e)
            out.append(("danger", tuple(r)))
    for e in (0.2, 0.3, 0.45):
        out.append(("graded", (e, 0.01, 0.01, 0.02, 0.02)))
    out.append(("two", (0.3, 0.35, 0.005, 0.01, 0.002)))
    rng = random.Random(20261216)
    for _ in range(4):
        out.append(("random", tuple(round(math.exp(rng.uniform(math.log(0.003), math.log(0.49))), 6) for _ in range(5))))
    assert len({v for _, v in out}) == len(out) == 14
    return out
