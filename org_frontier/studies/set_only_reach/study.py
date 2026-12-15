"""set_only_reach: where in (p, q, eta) are the two three-voter set-only tables reachable with the right sigma, and why sigma = 0 stops table X at eta = 0.2581.

Model as in #1517-#1538: hub S (node 0) reads three voters through table t with input noise eta; voters copy S, flipped with probability q; S's output is flipped with probability p; state 0,0,0,0.
Closed form of the region (hypotheses.md): with P1 = p + (1 - 2p) tau0(eta), F = p + (1 - 2p) 3/8, c = log2(2 / (1 + (q/(1-q))^3)), h0(x, F) = x log2(x/F) - (1-x) log2((1-x)/(1-F)):
sigma = 1 iff h0(P1, F) + c (2 P1 - 1) > 0, i.e. iff c < c* = h0(P1, F) / (1 - 2 P1).
--quick checks the prediction table, the formula identities and three PyPhi points; --compute --jobs 2 evaluates every point (sia and every SET_UNI/BI partition) and scores H1-H7; --table prints the prediction table; --formulas prints the grid scans.
"""
import argparse
import json
import math
import os
import sys
from decimal import Decimal as D
from decimal import getcontext
from importlib.metadata import version
from itertools import combinations
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.direction import Direction  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402

getcontext().prec = 50
LN2 = D(2).ln()
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed
TIE = D("1e-9")
POS = 1e-9
XB, YB = "01101000", "10010001"
RULES = {"R3_" + XB: (3, tuple(int(c) for c in XB)), "R3_" + YB: (3, tuple(int(c) for c in YB))}
XN, YN = "R3_" + XB, "R3_" + YB


_E = {}

def lg(x):
    return x.ln() / LN2


def hf(x, f_big, c):
    """h(x) = ii(1) - ii(0) divided by s, for hub output probability x of a 1, grand-mean output probability F, and c."""
    return x * (lg(x / f_big) + c) - (1 - x) * (lg((1 - x) / (1 - f_big)) + c)


def agg(name, p, q, e):
    t, n = table(name), nvot(name)
    T = tfun(t, n, e, p)
    f = D(sum(t)) / D(2**n)
    big_f = f * (1 - p) + (1 - f) * p
    c = lg(D(2) / (1 + (q / (1 - q)) ** n))
    return T[0], big_f, c


def theta(big_f, c):
    """The one root of h in (0, 1/2): the hub's output probability above which the effect state is 1."""
    lo, hi = D("1e-30"), D("0.5")
    for _ in range(200):
        mid = (lo + hi) / 2
        if hf(mid, big_f, c) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def sigma_pred(pt):
    p1, big_f, c = agg(*pt)
    return 1 if p1 > theta(big_f, c) else 0


def table(name):
    return RULES[name][1]


def nvot(name):
    return RULES[name][0]


def is_sym(name):
    n, t = RULES[name]
    return all(t[x] == t[y] for x in range(2**n) for y in range(2**n) if bin(x).count("1") == bin(y).count("1"))


def pkey(pt):
    return "%s_%s_%s_%s" % (pt[0], pt[1], pt[2], pt[3])


def edges(n):
    """(E_hi, E_lo): the largest and smallest numbers of cut edges among PyPhi's SET_UNI/BI partitions of each class (K, M)."""
    if n not in _E:
        hi, lo = {}, {}
        for pt in system_partitions(tuple(range(n + 1)), node_labels=None, partition_scheme="SET_UNI/BI"):
            m = np.array(pt._cut_matrix)
            k = tuple(i - 1 for i in range(1, n + 1) if m[i, 0])
            mm = tuple(i - 1 for i in range(1, n + 1) if m[0, i])
            tot = int(m.sum())
            hi[(k, mm)] = max(hi.get((k, mm), 0), tot)
            lo[(k, mm)] = min(lo.get((k, mm), 10**9), tot)
        _E[n] = (hi, lo)
    return _E[n]


def tfun(t, n, e, p):
    out = {}
    for x in range(2**n):
        s = D(0)
        for y in range(2**n):
            if t[y]:
                pr = D(1)
                for i in range(n):
                    pr *= e if ((x >> i) & 1) != ((y >> i) & 1) else 1 - e
                s += pr
        out[x] = s * (1 - p) + (1 - s) * p
    return out


def model(name, p, q, e):
    t, n = table(name), nvot(name)
    T = tfun(t, n, e, p)
    p1 = T[0]
    f = D(sum(t)) / D(2**n)
    big_f = f * (1 - p) + (1 - f) * p
    g0, g1 = 1 - q, q
    s = g0**n
    c = lg(D(2) / (1 + (q / (1 - q)) ** n))
    ii1 = s * p1 * (lg(p1 / big_f) + c) if p1 > 0 else D(0)
    ii0 = s * (1 - p1) * (lg((1 - p1) / (1 - big_f)) + c)
    sig = 1 if ii1 > ii0 else 0
    tmin = min(T.values())
    xs = min(x for x in T if T[x] == tmin)
    pic = (1 - T[xs]) * s / ((g0**n + g1**n) * D(2**n) * (1 - big_f))
    rho = 1 / (D(2**n) * (1 - big_f) * (g0**n + g1**n))

    def avg(k, base):
        vals = []
        for sub in range(2 ** len(k)):
            x = base
            for idx, v in enumerate(k):
                x = (x & ~(1 << v)) | (((sub >> idx) & 1) << v)
            vals.append(T[x])
        return sum(vals) / len(vals)

    hi, lo = edges(n)
    cuts = {}
    for (k, mm) in hi:
        m = len(mm)
        pk, tk = avg(k, 0), avg(k, xs)
        if sig == 1:
            fe = s * p1 * lg(p1 / pk * (2 * g0) ** m)
        else:
            fe = s * (1 - p1) * lg((1 - p1) / (1 - pk) * (2 * g0) ** m)
        fc = pic * lg((1 - T[xs]) / (1 - tk) * (2 * g0) ** m)
        cuts[(k, mm)] = (min(fc, fe), fc, fe, hi[(k, mm)], lo[(k, mm)])
    return dict(n=n, sig=sig, xs=xs, rho=rho, cuts=cuts, T=T)


def choose(cuts, keys, mode):
    best = None
    for k in keys:
        phi, _, _, e_hi, e_lo = cuts[k]
        e = e_hi if (mode == "max" or phi > 0) else e_lo
        nv = phi / e
        if best is None or nv < best[0] - abs(best[0]) * TIE - D("1e-40") or (abs(nv - best[0]) <= abs(best[0]) * TIE + D("1e-40") and phi > best[1]):
            best = (nv, phi, k)
    return best


def tpm_of(t, n, e, p, q):
    tpm = input_tpm(tuple(t), n, e)
    tpm[:, 1:] = tpm[:, 1:] * (1 - q) + (1 - tpm[:, 1:]) * q
    tpm[:, 0] = (1 - p) * tpm[:, 0] + p * (1 - tpm[:, 0])
    return tpm


def cm_numeric(tpm):
    nn = tpm.shape[1]
    cm = np.zeros((nn, nn), dtype=int)
    for j in range(nn):
        for i in range(nn):
            if any(abs(tpm[s, j] - tpm[s ^ (1 << i), j]) > 1e-12 for s in range(2**nn)):
                cm[i, j] = 1
    return cm


def evaluate(pt):
    name, p, q, e = pt
    f = CACHE / (pkey(pt) + ".json")
    if f.exists():
        return json.loads(f.read_text())
    n = nvot(name)
    tpm = tpm_of(table(name), n, float(e), float(p), float(q))
    sub = pyphi.Subsystem(pyphi.Network(tpm, cm=cm_numeric(tpm)), (0,) * (n + 1), nodes=tuple(range(n + 1)))
    r = new_big_phi.sia(sub)
    ss = new_big_phi.system_intrinsic_information(sub)
    d = dict(eff_state=[int(v) for v in ss[Direction.EFFECT].state], cause_state=[int(v) for v in ss[Direction.CAUSE].state])
    if r.cause is None or r.effect is None:
        d.update(null=True, sia_phi=float(r.phi), parts=[])
    else:
        mt = np.array(r.partition._cut_matrix)
        d.update(null=False, sia_phi=float(r.phi), sia_k=[i - 1 for i in range(1, n + 1) if mt[i, 0]], sia_m=[i - 1 for i in range(1, n + 1) if mt[0, i]], sia_edges=int(mt.sum()))
        parts = []
        for pt_ in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="SET_UNI/BI"):
            mm = np.array(pt_._cut_matrix)
            s = new_big_phi.evaluate_partition(pt_, sub, ss)
            parts.append([[i - 1 for i in range(1, n + 1) if mm[i, 0]], [i - 1 for i in range(1, n + 1) if mm[0, i]], int(mm.sum()),
                          float(s.cause.phi), float(s.effect.phi), float(s.phi), float(s.normalized_phi)])
        d["parts"] = parts
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def tie_min(parts):
    """m_tie: among partitions with phi/E within relative 1e-9 of the smallest, the largest phi. Also the exact plain-float key minimum."""
    nvs = [x[5] / x[2] for x in parts]
    mn = min(nvs)
    near = [i for i, v in enumerate(nvs) if v <= mn + abs(mn) * 1e-9 + 1e-30]
    best = max(near, key=lambda i: parts[i][5])
    exact = min(range(len(parts)), key=lambda i: (parts[i][6], -parts[i][5]))
    return best, near, exact


def avg_k(T, k, base):
    vals = []
    for sub in range(2 ** len(k)):
        x = base
        for idx, v in enumerate(k):
            x = (x & ~(1 << v)) | (((sub >> idx) & 1) << v)
        vals.append(T[x])
    return sum(vals) / len(vals)


def all_k(n):
    return [k for s in range(1, n + 1) for k in combinations(range(n), s)]


def push(t, n, e, j):
    """Delta_j(eta): change in the hub's reading when voter j reads 1 instead of 0, the other voters read as 0 through noise eta. Table and eta only."""
    tot = D(0)
    for y in range(2**n):
        if (y >> j) & 1:
            continue
        w = D(1)
        for i in range(n):
            if i != j:
                w *= e if (y >> i) & 1 else 1 - e
        tot += (t[y | (1 << j)] - t[y]) * w
    return tot


def predict2(pt):
    """All predictions for one point: sign by all cuts, sign by single-voter pushes, the negative-point winner, the family-F winner, the cause-only winner, the full sign-aware winner."""
    name, p, q, e = pt
    m = model(*pt)
    n, T, xs, cuts = m["n"], m["T"], m["xs"], m["cuts"]
    sig = sigma_pred(pt)
    sgn = 1 if sig == 1 else -1
    gains = {k: sgn * (avg_k(T, k, 0) - T[0]) for k in all_k(n)}
    neg_all = any(g > 0 for g in gains.values())
    pushes = [sgn * push(table(name), n, e, j) for j in range(n)]
    neg_push = any(x > 0 for x in pushes)
    full = choose(cuts, list(cuts), "sa")
    fam = [(k, ()) for k in all_k(n)] + [((), tuple(range(n)))]
    famw = choose(cuts, fam, "sa")
    ps = T[0] if sig == 1 else 1 - T[0]
    negw = min(all_k(n), key=lambda k: lg(ps / (avg_k(T, k, 0) if sig == 1 else 1 - avg_k(T, k, 0))) / (len(k) * (n + 1 - len(k))))
    s = (1 - q) ** n
    negphi = s * ps * lg(ps / (avg_k(T, negw, 0) if sig == 1 else 1 - avg_k(T, negw, 0)))
    cand = [(lg((1 - T[xs]) / (1 - avg_k(T, k, xs))) / len(k), (k, ())) for k in all_k(n)] + [(lg(2 * (1 - q)), ((), tuple(range(n))))]
    causew = min(cand, key=lambda x: x[0])[1]
    return dict(sig=sig, m=m, neg_all=neg_all, neg_push=neg_push, pushes=pushes, full=full, famw=famw, negw=(negw, ()), negphi=negphi, causew=causew)


def subsets(n):
    return [K for s in range(1, n + 1) for K in combinations(range(n), s)]


def delta_s(name, e, S):
    """Delta_S = mixed difference of the table over S, the voters outside S read from 0 through noise eta (exact decimals)."""
    t, n = table(name), nvot(name)
    tot = D(0)
    for y in range(2**n):
        if not t[y]:
            continue
        w = D(1)
        for i in range(n):
            if i not in S:
                w *= e if (y >> i) & 1 else 1 - e
        sg = 1
        for i in S:
            sg *= 1 if (y >> i) & 1 else -1
        tot += sg * w
    return tot


def gains(pt):
    """G_K = s (T_K(0) - T(0)) directly and through s (1 - 2p) sum over S in K of u^|S| Delta_S; for triples also through the three numbers A, B, c."""
    name, p, q, e = pt
    m = model(*pt)
    n, T = m["n"], m["T"]
    sig = sigma_pred(pt)
    s = 1 if sig == 1 else -1
    u = D("0.5") - e
    ds = {S: delta_s(name, e, S) for S in subsets(n)}
    direct, expand, tri = {}, {}, {}
    for K in subsets(n):
        direct[K] = s * (avg_k(T, K, 0) - T[0])
        expand[K] = s * (1 - 2 * p) * sum(u ** len(S) * ds[S] for r in range(1, len(K) + 1) for S in combinations(K, r))
        if len(K) == 3:
            a = -s * sum(ds[(j,)] for j in K)
            b = s * sum(ds[S] for S in combinations(K, 2))
            c = s * ds[K]
            tri[K] = (a, b, c, (1 - 2 * p) * u * (u * u * c + u * b - a))
    return dict(sig=sig, s=s, u=u, ds=ds, direct=direct, expand=expand, tri=tri, n=n)


def setstr(K):
    return "".join(map(str, K))


def flips(g):
    return [K for K in g["direct"] if g["direct"][K] > D("1e-9")]


def shape(pt):
    """Formula facts for one point."""
    g = gains(pt)
    n = g["n"]
    fl = flips(g)
    singles = [K for K in fl if len(K) == 1]
    inter = any(g["s"] * g["ds"][S] > D("1e-12") for S in g["ds"] if len(S) > 1)
    away = all(g["s"] * g["ds"][(j,)] < D("-1e-6") for j in range(n)) and not inter
    p1, big_f, c = agg(*pt)
    gap = big_f < p1 < theta(big_f, c)
    trf = [K for K in g["tri"] if g["tri"][K][3] > D("1e-9")]
    return dict(g=g, n=n, fl=fl, singles=singles, set_only=(not singles) and bool(fl), inter=inter, away=away, gap=gap, trf=trf)


def close(a, b, rel=1e-6, ab=1e-9):
    return abs(a - b) <= ab + rel * abs(b)


def fmt(x):
    return "%+.6e" % x


# ---------------------------------------------------------------- the region, in closed form
SQ5, SQ33 = D(5).sqrt(), D(33).sqrt()
WIN = {XN: ((3 - SQ5) / 4, D(1) / 3), YN: ((7 - SQ33) / 4, (3 - SQ5) / 2)}  # eta windows of #1538 (set-only for the sign s that goes with sigma below)
NEED = {XN: 0, YN: 1}  # sigma at which the window's sign s is the right one: X needs sigma = 0, Y needs sigma = 1
RHO_SUP = LN2 / (1 + LN2)


def tau0(name, e):
    """P(hub output 1 | all voters 0) with p = 0: the table applied through input noise eta."""
    return tfun(table(name), 3, e, D(0))[0]


def p1f(name, p, e):
    return p + (1 - 2 * p) * tau0(name, e), p + (1 - 2 * p) * D(3) / 8


def c_of(q):
    return lg(D(2) / (1 + (q / (1 - q)) ** 3))


def h0(x, f):
    return x * lg(x / f) - (1 - x) * lg((1 - x) / (1 - f))


def cstar(name, p, e):
    x, f = p1f(name, p, e)
    return h0(x, f) / (1 - 2 * x)


def qstar(name, p, e):
    """The q at which c(q) = c*: the hub reads 0 (X) below it, 1 (Y) above it. 0 when c* >= 1 (no q > 0 reaches it)."""
    c = cstar(name, p, e)
    if c >= 1:
        return D(0)
    r = (D(2) ** (1 - c) - 1) ** (D(1) / 3)
    return r / (1 + r)


def sigma_closed(name, p, q, e):
    return 1 if c_of(q) < cstar(name, p, e) else 0


def in_window(name, e):
    lo, hi = WIN[name]
    return lo < e <= hi


def in_region(name, p, q, e):
    return in_window(name, e) and sigma_pred((name, p, q, e)) == NEED[name]


def rho_theta(p, q):
    """Where the threshold theta sits between F and 1/2: (theta - F) / (1/2 - F)."""
    f = p + (1 - 2 * p) * D(3) / 8
    return (theta(f, c_of(q)) - f) / (D(1) / 2 - f)


def rho_x(e):
    """Where P1 sits between F and 1/2 for table X: 24 e (1 - e)^2 - 3 (the same for every p and q)."""
    return 24 * e * (1 - e) ** 2 - 3


def rho_y(e):
    return 5 - 24 * e + 32 * e * e - 8 * e ** 3


def solve_rho(fun, target, lo, hi):
    for _ in range(120):
        mid = (lo + hi) / 2
        if fun(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


ETA_SUP = solve_rho(rho_x, RHO_SUP, D("0.2"), D(1) / 3)

PG = [D(k) / D(200) for k in range(1, 100)]  # 0.005 ... 0.495
QG = [D(x) for x in ("0.0005", "0.001", "0.002", "0.005", "0.01", "0.02", "0.05", "0.1", "0.2", "0.3", "0.4", "0.45", "0.49", "0.499")]


def scan_x():
    """Table X on the (p, q) grid: rho_theta(p, q), the largest eta of the region, and the checks of H5."""
    rt = {(p, q): rho_theta(p, q) for p in PG for q in QG}
    eta = {k: min(solve_rho(rho_x, v, D("0.19"), D(1) / 3), D(1) / 3) for k, v in rt.items()}
    inc_p = all(rt[(PG[i], q)] < rt[(PG[i + 1], q)] for q in QG for i in range(len(PG) - 1))
    dec_q = all(rt[(p, QG[i])] > rt[(p, QG[i + 1])] for p in PG for i in range(len(QG) - 1))
    mx = max(eta.items(), key=lambda kv: kv[1])
    # the closed form against the root-based sigma at a lattice
    agree = tot = 0
    for p in (D("0.05"), D("0.2"), D("0.4")):
        for q in (D("0.01"), D("0.1"), D("0.3"), D("0.45"), D("0.49")):
            for k in range(190, 340, 10):
                e = D(k) / 1000
                tot += 1
                agree += sigma_closed(XN, p, q, e) == sigma_pred((XN, p, q, e))
    return dict(n=len(rt), rho_max=max(rt.values()), rho_sup=RHO_SUP, below_sup=all(v < RHO_SUP for v in rt.values()), inc_p=inc_p, dec_q=dec_q, eta_max=mx[1], arg=(str(mx[0][0]), str(mx[0][1])),
                eta_sup=ETA_SUP, all_below=all(v < ETA_SUP for v in eta.values()), eta_min=min(eta.values()), agree=(agree, tot), eta_at_p0=eta[(PG[0], QG[0])])


def scan_y():
    """Table Y: q* over p and over eta in its window; the checks of H6."""
    lo, hi = WIN[YN]
    es = [lo + (hi - lo) * k / 200 for k in range(1, 201)]
    ps = [D("0.0001")] + [D(k) / 200 for k in range(1, 100)]
    qs = {(p, e): qstar(YN, p, e) for p in ps for e in es}
    inc_p = all(qs[(ps[i], e)] < qs[(ps[i + 1], e)] for e in es for i in range(len(ps) - 1))
    inc_e = all(qs[(p, es[i])] < qs[(p, es[i + 1])] for p in ps for i in range(len(es) - 1))
    mx = max(qs.values())
    agree = tot = 0
    for p in (D("0.01"), D("0.1"), D("0.3")):
        for q in (D("0.3"), D("0.4"), D("0.45"), D("0.48"), D("0.495")):
            for e in (D("0.32"), D("0.34"), D("0.36"), D("0.375"), D("0.38")):
                tot += 1
                agree += sigma_closed(YN, p, q, e) == sigma_pred((YN, p, q, e))
    return dict(n=len(qs), q_max=mx, all_below_half=mx < D("0.5"), all_positive=min(qs.values()) > 0, inc_p=inc_p, inc_eta=inc_e,
                q_at_lo=qs[(ps[0], es[0])], q_at_hi=qs[(ps[0], es[-1])], q_p03_hi=qs[(D("0.495"), es[-1])], agree=(agree, tot))


# ---------------------------------------------------------------- the points
RAW = (
    ("X", "0.05", "0.4379", "0.2", "X-in"),
    ("X", "0.05", "0.4933", "0.2", "X-out"),
    ("X", "0.05", "0.3763", "0.23", "X-in"),
    ("X", "0.05", "0.4591", "0.23", "X-out"),
    ("X", "0.05", "0.2799", "0.25", "X-in"),
    ("X", "0.05", "0.3421", "0.25", "X-out"),
    ("X", "0.05", "0.2132", "0.255", "X-in"),
    ("X", "0.05", "0.2606", "0.255", "X-out"),
    ("X", "0.05", "0.0524", "0.2575", "X-in"),
    ("X", "0.05", "0.064", "0.2575", "X-out"),
    ("X", "0.2", "0.4379", "0.2", "X-in"),
    ("X", "0.2", "0.4933", "0.2", "X-out"),
    ("X", "0.2", "0.3767", "0.23", "X-in"),
    ("X", "0.2", "0.4593", "0.23", "X-out"),
    ("X", "0.2", "0.2821", "0.25", "X-in"),
    ("X", "0.2", "0.3448", "0.25", "X-out"),
    ("X", "0.2", "0.2192", "0.255", "X-in"),
    ("X", "0.2", "0.268", "0.255", "X-out"),
    ("X", "0.2", "0.1219", "0.2575", "X-in"),
    ("X", "0.2", "0.149", "0.2575", "X-out"),
    ("X", "0.4", "0.4379", "0.2", "X-in"),
    ("X", "0.4", "0.4933", "0.2", "X-out"),
    ("X", "0.4", "0.3769", "0.23", "X-in"),
    ("X", "0.4", "0.4594", "0.23", "X-out"),
    ("X", "0.4", "0.2836", "0.25", "X-in"),
    ("X", "0.4", "0.3466", "0.25", "X-out"),
    ("X", "0.4", "0.2231", "0.255", "X-in"),
    ("X", "0.4", "0.2727", "0.255", "X-out"),
    ("X", "0.4", "0.1404", "0.2575", "X-in"),
    ("X", "0.4", "0.1716", "0.2575", "X-out"),
    ("X", "0.45", "0.1418", "0.2575", "X-in"),
    ("X", "0.45", "0.1733", "0.2575", "X-out"),
    ("X", "0.45", "0.0752", "0.258", "X-in"),
    ("X", "0.45", "0.092", "0.258", "X-out"),
    ("X", "0.05", "0.4448", "0.195", "Xlow-in"),
    ("X", "0.05", "0.4971", "0.195", "Xlow-out"),
    ("X", "0.4", "0.4448", "0.195", "Xlow-in"),
    ("X", "0.4", "0.4971", "0.195", "Xlow-out"),
    ("Y", "0.01", "0.3834", "0.32", "Y-in"),
    ("Y", "0.01", "0.3575", "0.32", "Y-out"),
    ("Y", "0.01", "0.4632", "0.35", "Y-in"),
    ("Y", "0.01", "0.455", "0.35", "Y-out"),
    ("Y", "0.01", "0.4832", "0.37", "Y-in"),
    ("Y", "0.01", "0.4794", "0.37", "Y-out"),
    ("Y", "0.01", "0.4897", "0.38", "Y-in"),
    ("Y", "0.01", "0.4875", "0.38", "Y-out"),
    ("Y", "0.1", "0.3841", "0.32", "Y-in"),
    ("Y", "0.1", "0.3583", "0.32", "Y-out"),
    ("Y", "0.1", "0.4632", "0.35", "Y-in"),
    ("Y", "0.1", "0.4551", "0.35", "Y-out"),
    ("Y", "0.1", "0.4832", "0.37", "Y-in"),
    ("Y", "0.1", "0.4794", "0.37", "Y-out"),
    ("Y", "0.1", "0.4898", "0.38", "Y-in"),
    ("Y", "0.1", "0.4875", "0.38", "Y-out"),
    ("Y", "0.3", "0.385", "0.32", "Y-in"),
    ("Y", "0.3", "0.3595", "0.32", "Y-out"),
    ("Y", "0.3", "0.4633", "0.35", "Y-in"),
    ("Y", "0.3", "0.4552", "0.35", "Y-out"),
    ("Y", "0.3", "0.4832", "0.37", "Y-in"),
    ("Y", "0.3", "0.4795", "0.37", "Y-out"),
    ("Y", "0.3", "0.4898", "0.38", "Y-in"),
    ("Y", "0.3", "0.4875", "0.38", "Y-out"),
    ("Y", "0.01", "0.3415", "0.3145", "Ylow-in"),
    ("Y", "0.01", "0.3062", "0.3145", "Ylow-out"),
    ("Y", "0.01", "0.4906", "0.3815", "Yhigh-in"),
    ("Y", "0.01", "0.4885", "0.3815", "Yhigh-out"),
    ("Y", "0.3", "0.3447", "0.3145", "Ylow-in"),
    ("Y", "0.3", "0.3102", "0.3145", "Ylow-out"),
    ("Y", "0.3", "0.4906", "0.3815", "Yhigh-in"),
    ("Y", "0.3", "0.4885", "0.3815", "Yhigh-out"),
    ("X", "0.45", "0.001", "0.26", "Xbeyond"),
    ("X", "0.45", "0.001", "0.28", "Xbeyond"),
    ("X", "0.45", "0.001", "0.3", "Xbeyond"),
    ("X", "0.45", "0.001", "0.33", "Xbeyond"),
    ("X", "0.2", "0.01", "0.26", "Xbeyond"),
    ("X", "0.2", "0.01", "0.28", "Xbeyond"),
    ("X", "0.2", "0.01", "0.3", "Xbeyond"),
    ("X", "0.2", "0.01", "0.33", "Xbeyond"),
    ("X", "0.05", "0.05", "0.26", "Xbeyond"),
    ("X", "0.05", "0.05", "0.28", "Xbeyond"),
    ("X", "0.05", "0.05", "0.3", "Xbeyond"),
    ("X", "0.05", "0.05", "0.33", "Xbeyond"),
)
NAMES = {"X": XN, "Y": YN}
PT_GROUP = {}
for _t, _p, _q, _e, _g in RAW:
    PT_GROUP[(NAMES[_t], D(_p), D(_q), D(_e))] = _g
QUICK_POINTS = ((XN, D("0.2"), D("0.2821"), D("0.25")), (XN, D("0.2"), D("0.3448"), D("0.25")), (YN, D("0.1"), D("0.4832"), D("0.37")), (XN, D("0.2"), D("0.01"), D("0.28")))


def points():
    return list(PT_GROUP)


def kind(pt):
    return PT_GROUP[pt]


def setnames(fl):
    return " ".join(setstr(K) for K in fl) or "-"


def row(pt):
    name, p, q, e = pt
    f = shape(pt)
    g = f["g"]
    d = predict2(pt)
    neg = d["full"][1] < 0
    cs = cstar(name, p, e)
    return [name[3:], kind(pt), str(p), str(q), str(e), "yes" if in_window(name, e) else "no", "%.6f" % c_of(q), "%.6f" % cs, "%.6f" % qstar(name, p, e), str(sigma_pred(pt)), str(sigma_closed(name, p, q, e)),
            "yes" if in_region(*pt) else "no", setnames(f["fl"]), "yes" if f["set_only"] else "no", "%.6e" % d["full"][1], "-" if neg else "+"]


HEADER = ["rule", "group", "p", "q", "eta", "in eta window", "c(q)", "c*", "q*", "sigma (root)", "sigma (c < c*)", "in region", "voter sets that move the reading toward sigma", "set-only", "Phi_sa", "sign"]


def parse_table():
    rows = {}
    for line in (HERE / "hypotheses.md").read_text(encoding="utf-8").split("\n"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("| ") and len(c) == len(HEADER) and c[0] in ("R3_" + XB, XB, YB):
            rows[(("R3_" + c[0]) if len(c[0]) == 8 else c[0], D(c[2]), D(c[3]), D(c[4]))] = c
    return rows


def check_h1():
    tab = parse_table()
    bad = []
    pts = points()
    for pt in pts:
        c = tab.get(pt)
        if c is None:
            bad.append(pkey(pt))
            continue
        r = row(pt)
        if not (c[:14] == r[:14] and close(float(c[14]), float(r[14]), 2e-6, 1e-12) and c[15] == r[15]):
            bad.append(pkey(pt))
    return len(pts), bad


def analyse(pt, d):
    name = pt[0]
    f = shape(pt)
    g = f["g"]
    pr = predict2(pt)
    fl = f["fl"]
    grp = kind(pt)
    reg = in_region(*pt)
    sc = sigma_closed(name, pt[1], pt[2], pt[3])
    out = dict(rule=name[3:], group=grp, p=str(pt[1]), q=str(pt[2]), eta=str(pt[3]), null=d["null"], sia_phi=d["sia_phi"], phi_sa=float(pr["full"][1]), sig=g["sig"], region=reg, set_only=f["set_only"], flips=[setstr(K) for K in fl])
    out["h2"] = d["eff_state"] == [g["sig"], 0, 0, 0] and sc == g["sig"]
    if d["null"]:
        return out
    parts = d["parts"]
    out["h2"] = out["h2"] and min(x[3] for x in parts) >= -1e-12
    best, near, exact = tie_min(parts)
    mtie = parts[best][5]
    out.update(m_tie=mtie, m_exact=parts[exact][5], neg=mtie < -POS, pos=mtie > POS)
    cls = {}
    for x in parts:
        if not x[1]:
            cls[tuple(x[0])] = x[4]
    out["h4"] = all((cls[K] < -1e-9) == (g["direct"][K] > D("1e-9")) for K in g["direct"])
    out["h4_n"] = len(g["direct"])
    negs = sorted(K for K in cls if cls[K] < -1e-9)
    out["neg_classes"] = [setstr(K) for K in negs]
    meas_single = any(len(K) == 1 for K in negs)
    meas_sets = any(len(K) > 1 for K in negs)
    out["meas_single"] = meas_single
    out["meas_set_only"] = out["neg"] and not meas_single and meas_sets
    if grp.endswith("-in"):
        out["h3a"] = out["meas_set_only"] and reg
    elif grp.endswith("-out"):
        out["h3b"] = (not reg) and (not out["meas_set_only"]) and meas_single and out["neg"]
    else:
        out["h3c"] = (not reg) and (not out["meas_set_only"]) and meas_single and out["neg"]
    if reg:
        want = [(0, 1, 2)] if name == XN else [(0, 1)]
        out["h7"] = negs == want
    out["sia_eq_min"] = close(d["sia_phi"], mtie)
    return out


def run_point(pt):
    return pkey(pt), evaluate(pt)


def scan_ok(sx, sy):
    h5 = sx["below_sup"] and sx["inc_p"] and sx["dec_q"] and sx["all_below"] and sx["agree"][0] == sx["agree"][1] and abs(sx["eta_max"] - sx["eta_sup"]) < D("1e-6") and abs(ETA_SUP - D("0.2580725")) < D("1e-7")
    h6 = (sy["all_below_half"] and sy["all_positive"] and sy["inc_p"] and sy["inc_eta"] and sy["agree"][0] == sy["agree"][1] and abs(sy["q_max"] - D("0.4898567")) < D("1e-6")
          and abs(sy["q_at_lo"] - D("0.3200587")) < D("1e-6") and abs(sy["q_at_hi"] - D("0.4898376")) < D("1e-6"))
    return bool(h5), bool(h6)


def score(res):
    nn = [r for r in res if not r["null"]]

    def cnt(k):
        s = [r for r in nn if k in r]
        return (sum(r[k] for r in s), len(s))
    return {"H2": (sum(r["h2"] for r in res), len(res)), "H3a": cnt("h3a"), "H3b": cnt("h3b"), "H3c": cnt("h3c"), "H4": cnt("h4"), "H7": cnt("h7")}


def scan_lines(sx, sy):
    return ["closed form against the root-based sigma at %d + %d lattice points: %d agree" % (sx["agree"][1], sy["agree"][1], sx["agree"][0] + sy["agree"][0]),
            "X: rho_sup = ln2/(1+ln2) = %.6f; eta_sup = %.7f; largest eta on the %d-point (p, q) grid = %.7f at p = %s, q = %s" % (RHO_SUP, ETA_SUP, sx["n"], sx["eta_max"], sx["arg"][0], sx["arg"][1]),
            "X: rho_theta below rho_sup at every grid point %s, increasing in p %s, decreasing in q %s; smallest region end on the grid %.5f" % (sx["below_sup"], sx["inc_p"], sx["dec_q"], sx["eta_min"]),
            "Y: q* over %d (p, eta) points: all in (0, 1/2) %s; largest %.7f; at the window ends (p = 0.0001): %.7f and %.7f; increasing in p %s and in eta %s" % (
                sy["n"], sy["all_below_half"] and sy["all_positive"], sy["q_max"], sy["q_at_lo"], sy["q_at_hi"], sy["inc_p"], sy["inc_eta"])]


def fmt(x):
    return "%+.6e" % x


def quick():
    print("pyphi " + version("pyphi"))
    n, bad = check_h1()
    print("predictions equal the hypotheses.md table (%d points): %s" % (n, "PASS" if not bad else "FAIL %s" % bad[:3]))
    ok = not bad
    sx, sy = scan_x(), scan_y()
    h5, h6 = scan_ok(sx, sy)
    for ln in scan_lines(sx, sy):
        print("  " + ln)
    print("  grid checks H5 %s, H6 %s" % ("PASS" if h5 else "FAIL", "PASS" if h6 else "FAIL"))
    ok = ok and h5 and h6
    for pt in QUICK_POINTS:
        r = analyse(pt, evaluate(pt))
        print("  quick %s p=%s q=%s eta=%s sigma %d  in region %s  negative classes: %s  set-only %s  all-cuts min %s  sia %s" % (
            r["rule"], pt[1], pt[2], pt[3], r["sig"], "yes" if r["region"] else "no", " ".join(r["neg_classes"]) or "-", "yes" if r["meas_set_only"] else "no", fmt(r["m_tie"]), fmt(r["sia_phi"])))
        ok = ok and not r["null"] and r["h2"] and r["h4"] and (r["meas_set_only"] == r["region"])
    print("QUICK OK" if ok else "QUICK FAILED")
    return 0 if ok else 1


def compute(jobs):
    print("pyphi " + version("pyphi"))
    pts = points()
    with Pool(jobs) as pool:
        for _ in pool.imap_unordered(run_point, pts):
            pass
    n1, bad = check_h1()
    res = [analyse(pt, evaluate(pt)) for pt in pts]
    sc = score(res)
    sx, sy = scan_x(), scan_y()
    h5, h6 = scan_ok(sx, sy)
    v = {"H1": not bad, "H2": sc["H2"][0] == sc["H2"][1], "H3": all(sc[k][0] == sc[k][1] and sc[k][1] > 0 for k in ("H3a", "H3b", "H3c")), "H4": sc["H4"][0] == sc["H4"][1], "H5": h5, "H6": h6, "H7": sc["H7"][0] == sc["H7"][1] and sc["H7"][1] > 0}
    nn = [r for r in res if not r["null"]]
    print("H1: predictions equal the table at %d/%d points" % (n1 - len(bad), n1))
    print("points %d, null %d, negative %d, positive %d; in region %d, set-only (measured) %d" % (len(res), len(res) - len(nn), sum(r["neg"] for r in nn), sum(r["pos"] for r in nn), sum(r["region"] for r in res), sum(r["meas_set_only"] for r in nn)))
    for ln in scan_lines(sx, sy):
        print(ln)
    print("")
    print("| rule | group | p | q | eta | sigma | in region | negative classes | set-only | all-cuts min | sia |")
    print("|---|---|---:|---:|---:|---:|---|---|---|---:|---:|")
    for r in res:
        print("| %s | %s | %s | %s | %s | %d | %s | %s | %s | %s | %s |" % (r["rule"], r["group"], r["p"], r["q"], r["eta"], r["sig"], "yes" if r["region"] else "no", " ".join(r["neg_classes"]) or "-", "yes" if r["meas_set_only"] else "no", fmt(r["m_tie"]), fmt(r["sia_phi"])))
    print("")
    print("scores: " + json.dumps(sc))
    print("verdicts: " + ", ".join("%s %s" % (k, "SUPPORTED" if x else "REFUTED") for k, x in v.items()))
    print("tally: %d of %d supported" % (sum(v.values()), len(v)))
    fails = {k: [(r["rule"], r["p"], r["q"], r["eta"]) for r in nn if r.get(k) is False] for k in ("h3a", "h3b", "h3c", "h4", "h7")}
    fails["h2"] = [(r["rule"], r["p"], r["q"], r["eta"]) for r in res if not r["h2"]]
    fails["sia_not_min"] = [(r["rule"], r["p"], r["q"], r["eta"], r["sia_phi"], r["m_tie"]) for r in nn if not r["sia_eq_min"]]
    print("failures: " + json.dumps({k: (len(x), x[:6]) for k, x in fails.items()}))
    (HERE / "results").mkdir(parents=True, exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(scores=sc, verdicts=v, points=res, failures=fails, h1_bad=bad, scan_x=sx, scan_y=sy), separators=(",", ":"), default=str))
    return 0


def table_md():
    print("| " + " | ".join(HEADER) + " |")
    print("|" + "---|" * len(HEADER))
    for pt in points():
        print("| " + " | ".join(row(pt)) + " |")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--formulas", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    if a.formulas:
        sx, sy = scan_x(), scan_y()
        for ln in scan_lines(sx, sy):
            print(ln)
        sys.exit(0)
    sys.exit(quick() if a.quick else compute(a.jobs) if a.compute else table_md() if a.table else 2)
