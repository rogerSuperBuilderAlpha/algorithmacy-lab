"""Expansion of G_n in delta = 1 - 2 eta for a weighted threshold rule (no PyPhi): the leading term delta P_d/ln2, the next term with the
f_s0 correction, and the closed forms built on them. Everything is read off the truth table of the rule."""

import math
from itertools import product

LN2 = math.log(2)


def table(w, q):
    n = len(w)
    return {y: int(sum(a * b for a, b in zip(w, y)) >= q) for y in product((0, 1), repeat=n)}


def chi(S, y):
    return -1 if sum(y[j] for j in S) % 2 else 1


def fhat(w, q):
    """Fourier coefficients of the rule: fhat[S] = 2^-n sum_y f(y) chi_S(y), S a sorted tuple of voter indices."""
    n = len(w)
    f = table(w, q)
    subsets = [tuple(j for j in range(n) if (m >> j) & 1) for m in range(1 << n)]
    return {S: sum(f[y] * chi(S, y) for y in f) / 2 ** n for S in subsets}


def pivots(w, q):
    """P_j for every voter j: the number of patterns of the other voters in which j is pivotal."""
    n = len(w)
    f = table(w, q)
    out = []
    for j in range(n):
        out.append(sum(f[y] != f[y[:j] + (1 - y[j],) + y[j + 1:]] for y in f if y[j] == 0))
    return out


def terms(w, q, s0, x, d, a):
    """Pieces of G_n = (delta P_d/ln2)(1 + c1 delta + O(delta^2)), c1 = c_pair + c_hub + c_log (see hypotheses.md):
    c_pair = E2/E1 (second-order Fourier terms containing d), c_hub = -I/(2^n f_s0), c_log = -P_d/(2^(n+1) f_a)."""
    n = len(w)
    fh = fhat(w, q)
    sign = 1 if a == 1 else -1
    f1 = fh[()]
    fa = f1 if a == 1 else 1 - f1
    fs = f1 if s0 == 1 else 1 - f1
    P = pivots(w, q)
    Pd = P[d]
    E = {1: 0.0, 2: 0.0}
    for S, c in fh.items():
        if len(S) in (1, 2) and d in S:
            E[len(S)] += sign * c * chi(S, x)
    assert abs(-E[1] * 2 ** n - Pd) < 1e-9, (E[1], Pd)
    c_pair = E[2] / E[1]
    c_hub = -sum(P) / (2 ** n * fs)
    c_log = -Pd / (2 ** (n + 1) * fa)
    return dict(Pd=Pd, c_pair=c_pair, c_hub=c_hub, c_log=c_log, c1=c_pair + c_hub + c_log, fa=fa, fs=fs, I=sum(P))


def G_lead(delta, Pd):
    return delta * Pd / LN2


def G_next(delta, Pd, c1):
    """L1 = L0 (1 + c1 delta)."""
    return delta * Pd / LN2 * (1 + c1 * delta)


# ---------------------------------------------------------------- truncated power series in delta (coefficient lists, index = power)
def smul(a, b, M):
    out = [0.0] * (M + 1)
    for i, ai in enumerate(a):
        if ai == 0.0:
            continue
        for j, bj in enumerate(b):
            if i + j <= M:
                out[i + j] += ai * bj
    return out


def sinv(a, M):
    out = [0.0] * (M + 1)
    out[0] = 1.0 / a[0]
    for k in range(1, M + 1):
        out[k] = -sum(a[j] * out[k - j] for j in range(1, min(k, len(a) - 1) + 1)) / a[0]
    return out


def slog1p(z, M):
    """log(1 + z) for a series z with z[0] = 0."""
    out = [0.0] * (M + 1)
    p = [1.0] + [0.0] * M
    for k in range(1, M + 1):
        p = smul(p, z, M)
        for i in range(M + 1):
            out[i] += (-1) ** (k + 1) * p[i] / k
    return out


def series(w, q, s0, x, d, a, M=5):
    """Taylor coefficients in delta = 1 - 2 eta of G_n = (2^n f_s0/q0) P_a(x) log2((1 + R)/2), from the Fourier expansion of the noisy rule.
    Returns the list g with G = sum_k g[k] delta^k (g[0] = 0, g[1] = P_d/ln2)."""
    n = len(w)
    fh = fhat(w, q)
    sign = 1 if a == 1 else -1
    xf = x[:d] + (1 - x[d],) + x[d + 1:]

    def poly(y, sg, s):
        out = [0.0] * (M + 1)
        for S, c in fh.items():
            if len(S) <= M:
                out[len(S)] += (sg if S else 1) * c * chi(S, y) if S else (c if s == 1 else 1 - c)
        return out
    Pa = poly(x, sign, a)
    Pf = poly(xf, sign, a)
    ys = (s0,) * n
    q0 = poly(ys, 1 if s0 == 1 else -1, s0)
    f1 = fh[()]
    fs = f1 if s0 == 1 else 1 - f1
    half_D = [(Pf[i] - Pa[i]) / 2 for i in range(M + 1)]
    z = smul(half_D, sinv(Pa, M), M)
    L = slog1p(z, M)
    u = [2 ** n * fs * v for v in sinv(q0, M)]
    return [v / LN2 for v in smul(smul(u, Pa, M), L, M)]


def at(g, delta):
    return sum(c * delta ** k for k, c in enumerate(g))


# ---------------------------------------------------------------- exact polynomial pieces and resummed forms
def polys(w, q, s0, x, d, a):
    """Exact polynomials in delta (coefficient lists, index = power, degree <= n) of P_a(x), P_a(x^d), q0 = P_s0(s0^n), and f_s0."""
    n = len(w)
    fh = fhat(w, q)
    sign = 1 if a == 1 else -1
    xf = x[:d] + (1 - x[d],) + x[d + 1:]

    def poly(y, sg, s):
        out = [0.0] * (n + 1)
        for S, c in fh.items():
            if S:
                out[len(S)] += sg * c * chi(S, y)
            else:
                out[0] += c if s == 1 else 1 - c
        return out
    f1 = fh[()]
    fs = f1 if s0 == 1 else 1 - f1
    return poly(x, sign, a), poly(xf, sign, a), poly((s0,) * n, 1 if s0 == 1 else -1, s0), fs


def peval(p, de):
    return sum(c * de ** k for k, c in enumerate(p))


def log_form(z, form):
    """ln(1 + z) or its Pade approximant: 'exact', 'p11' = 2z/(2 + z), 'p22' = z(6 + z)/(6 + 4z)."""
    if form == "exact":
        return math.log1p(z)
    if form == "p11":
        return 2 * z / (2 + z)
    if form == "p22":
        return z * (6 + z) / (6 + 4 * z)
    raise ValueError(form)


def G_form(pl, n, de, form):
    """G_n at delta with the logarithm replaced by the given form; everything else is the exact polynomial."""
    Pa, Pf, q0, fs = pl
    pa, pf, qq = peval(Pa, de), peval(Pf, de), peval(q0, de)
    z = (pf - pa) / (2 * pa)
    return (2 ** n * fs / qq) * pa * log_form(z, form) / LN2


def pade(a, L, M):
    """Pade [L/M] of the series sum a_k t^k: numerator and denominator coefficient lists (denominator b_0 = 1)."""
    import numpy as np
    A = np.array(a, dtype=float)
    if M > 0:
        mat = np.array([[A[L + i - j] if L + i - j >= 0 else 0.0 for j in range(1, M + 1)] for i in range(1, M + 1)])
        rhs = -np.array([A[L + i] for i in range(1, M + 1)])
        b = np.concatenate([[1.0], np.linalg.solve(mat, rhs)])
    else:
        b = np.array([1.0])
    p = [sum(b[j] * A[k - j] for j in range(0, min(k, M) + 1)) for k in range(L + 1)]
    return p, list(b)


def pade_root(gA, gB, L=4, M=4, lo=0.002, hi=0.7):
    """Smallest root in (lo, hi] of the numerator of the Pade [L/M] of (gB - gA)(delta)/delta, from the series coefficients g_1 ... g_{L+M+1}; None if there is none."""
    import numpy as np
    a = [gB[k] - gA[k] for k in range(1, L + M + 2)]
    p, b = pade(a, L, M)
    r = np.roots(p[::-1])
    real = sorted(float(z.real) for z in r if abs(z.imag) < 1e-9 and lo < z.real <= hi)
    return real[0] if real else None
