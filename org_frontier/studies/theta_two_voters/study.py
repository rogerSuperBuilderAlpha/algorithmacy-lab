"""theta_two_voters: (1) a proof that the hub's threshold sits closer to F, as a share of the distance to 1/2, when p is smaller (so eta_sup = 0.2580725 of #1543 is a proved supremum);
(2) an exact scan of all 16 two-voter tables for set-only points (none exist) and PyPhi on every non-dummy two-voter class with f < 1/2.

Model as in #1517-#1543: hub S (node 0) reads n voters through table t with input noise eta; voters copy S, flipped with probability q; S's output is flipped with probability p; state 0...0.
With F = p + (1 - 2p) f and v = 1 - 2F = (1 - 2p)(1 - 2f), the threshold theta (sigma = 1 iff P1 > theta, for P1 in [F, 1/2)) sits at 1 - r(v, c) of the way from F to 1/2, where r solves
N(r, v) = 1 - r (1 + c ln 2) + sum_{k>=1} v^(2k) [1/(2k+1) + r^(2k+1) / (2k (2k+1)) - r / (2k)] = 0 (hypotheses.md).
--quick checks the prediction table, the proof's identities and exact scan and three PyPhi points; --compute --jobs 2 evaluates every point (sia and every SET_UNI/BI partition) and scores H1-H8; --table prints the prediction table; --formulas prints the checks without PyPhi.
"""
import argparse
import json
import math
import os
import sys
from decimal import Decimal as D
from decimal import getcontext
from fractions import Fraction
from importlib.metadata import version
from itertools import combinations, product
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
# the four non-dummy two-voter tables with f < 1/2 (one 1 among four entries); the bit string is t(x) for x = 0..3 with voter i = bit i of x
TWO = ("0001", "1000", "0100", "0010")
RULES = {"R2_" + b: (2, tuple(int(c) for c in b)) for b in TWO}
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


# ---------------------------------------------------------------- part 1: the threshold's position, as a share of the way from F to 1/2
def c_of(q, n=3):
    return lg(D(2) / (1 + (q / (1 - q)) ** n))


def nser(r, v, c, k_max=120):
    """N(r, v): h(1/2 - r v/2; 1/2 - v/2, c) = v N / ln 2, written as a series in v^2 (hypotheses.md)."""
    tot = 1 - r * (1 + c * LN2)
    vv, vp = v * v, D(1)
    for k in range(1, k_max + 1):
        vp *= vv
        tot += vp * (D(1) / (2 * k + 1) + r ** (2 * k + 1) / (2 * k * (2 * k + 1)) - r / (2 * k))
    return tot


def rho_series(v, c):
    """1 - r, r the root of N(., v) in (0, 1), found by bisection."""
    lo, hi = D(0), D(1)
    for _ in range(130):
        mid = (lo + hi) / 2
        if nser(mid, v, c) > 0:
            lo = mid
        else:
            hi = mid
    return 1 - (lo + hi) / 2


def f_big(p, f):
    return p + (1 - 2 * p) * f


def rho_root(p, q, f=D(3) / 8, n=3):
    """(theta - F)/(1/2 - F) with theta the root of h in (0, 1/2) found by bisection on h itself (the study code of #1543)."""
    fb = f_big(p, f)
    th = theta(fb, c_of(q, n))
    return (th - fb) / (D(1) / 2 - fb)


def rho_series_pq(p, q, f=D(3) / 8, n=3):
    return rho_series(1 - 2 * f_big(p, f), c_of(q, n))


def check_identity():
    """The identity h(x; F, c) ln 2 / v = N(r, v) on a lattice, and N strictly falling in r, strictly rising in v (r < 1)."""
    ok = tot = 0
    mono = mtot = 0
    maxdiff = D(0)
    vs = [D(x) for x in ("0.01", "0.05", "0.1", "0.25", "0.5")]
    cs = [D(x) for x in ("0.01", "0.1", "0.3", "0.6", "0.9", "0.99")]
    rs = [D(x) for x in ("0.05", "0.2", "0.5", "0.8", "0.95")]
    for v in vs:
        for c in cs:
            for r in rs:
                fb = (1 - v) / 2
                x = D(1) / 2 - r * v / 2
                lhs = hf(x, fb, c) * LN2 / v
                d = abs(lhs - nser(r, v, c))
                maxdiff = max(maxdiff, d)
                tot += 1
                ok += d < D("1e-30")
                mtot += 1
                mono += nser(r + D("0.01"), v, c) < nser(r, v, c) and nser(r, v + D("0.01"), c) > nser(r, v, c)
    return dict(ok=ok, tot=tot, mono=mono, mtot=mtot, maxdiff=maxdiff)


PG = [D(k) / D(200) for k in range(1, 100)]  # 0.005 ... 0.495
QG = [D(x) for x in ("0.0005", "0.001", "0.002", "0.005", "0.01", "0.02", "0.05", "0.1", "0.2", "0.3", "0.4", "0.45", "0.49", "0.499")]
RHO_SUP = LN2 / (1 + LN2)


def rho_x(e):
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
SQ5, SQ33 = D(5).sqrt(), D(33).sqrt()
WINY = ((7 - SQ33) / 4, (3 - SQ5) / 2)


def qofc(c):
    if c >= 1:
        return D(0)
    r = (D(2) ** (1 - c) - 1) ** (D(1) / 3)
    return r / (1 + r)


def q_env_y(e):
    """The largest q* for Y at eta, the p -> 1/2 limit: the c at which c ln2 / (1 + c ln2) = rho_Y(eta)."""
    rho = rho_y(e)
    return qofc(rho / ((1 - rho) * LN2))


def part1():
    """The checks of H2 to H5 (formulas only)."""
    idn = check_identity()
    rt = {(p, q): rho_root(p, q) for p in PG for q in QG}
    rs = {k: rho_series_pq(*k) for k in rt}
    agree = all(abs(rt[k] - rs[k]) < D("1e-30") for k in rt)
    inc_p = all(rs[(PG[i], q)] < rs[(PG[i + 1], q)] for q in QG for i in range(len(PG) - 1))
    dec_q = all(rs[(p, QG[i])] > rs[(p, QG[i + 1])] for p in PG for i in range(len(QG) - 1))
    below = all(v < RHO_SUP for v in rs.values())
    gen = True
    for f in (D(1) / 8, D(1) / 4, D(3) / 8, D("0.45")):
        for q in (D("0.01"), D("0.2")):
            vals = [rho_series_pq(D(k) / 20, q, f) for k in range(1, 10)]
            gen = gen and all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))
    near = D("0.499999")
    lim_err = max(abs(rho_series_pq(near, q) - c_of(q) * LN2 / (1 + c_of(q) * LN2)) for q in (D("0.001"), D("0.05"), D("0.2"), D("0.4")))
    corner = rho_series_pq(near, D("1e-9"))
    reach = [(e, rho_x(e) < corner) for e in (D("0.2"), D("0.25"), D("0.258"), D("0.25807"), D("0.258072"))]
    beyond = [(e, rho_x(e) < RHO_SUP) for e in (D("0.258073"), D("0.2581"), D("0.26"), D("0.3"))]
    lo, hi = WINY
    es = [lo + (hi - lo) * k / 200 for k in range(1, 201)]
    ps = [D("0.0001")] + PG
    qs = {(p, e): qofc(cstar_y(p, e)) for p in ps for e in es}
    env_ok = all(qs[(p, e)] < q_env_y(e) for p in ps for e in es)
    env_near = max(abs(qofc(cstar_y(near, e)) - q_env_y(e)) for e in es[::20])
    return dict(identity=idn, n=len(rt), agree=agree, inc_p=inc_p, dec_q=dec_q, below=below, general=gen, lim_err=lim_err, reach=reach, beyond=beyond, env_ok=env_ok, env_near=env_near,
                env_hi=q_env_y(hi), env_lo=q_env_y(lo), rho_max=max(rs.values()), eta_sup=ETA_SUP)


def tau_y(e):
    return 1 - 3 * e + 4 * e * e - e ** 3


def cstar_y(p, e):
    """c* for table Y (#1543): sigma = 1 iff c(q) < c*."""
    t = tau_y(e)
    x = p + (1 - 2 * p) * t
    fb = f_big(p, D(3) / 8)
    return (x * lg(x / fb) - (1 - x) * lg((1 - x) / (1 - fb))) / (1 - 2 * x)


def part1_ok(a):
    i = a["identity"]
    h2 = i["ok"] == i["tot"] and i["mono"] == i["mtot"]
    h3 = a["agree"] and a["inc_p"] and a["dec_q"] and a["general"]
    h4 = a["below"] and a["lim_err"] < D("1e-5") and all(x[1] for x in a["reach"]) and all(x[1] is False or x[0] < ETA_SUP for x in a["beyond"]) and abs(ETA_SUP - D("0.2580725")) < D("1e-7")
    h4 = h4 and all(not (rho_x(e) < RHO_SUP) for e, _ in a["beyond"] if e > ETA_SUP)
    h5 = a["env_ok"] and a["env_near"] < D("1e-6") and abs(a["env_hi"] - D("0.4898567")) < D("1e-6") and abs(a["env_lo"] - D("0.3207224")) < D("1e-6")
    return bool(h2), bool(h3), bool(h4), bool(h5)


# ---------------------------------------------------------------- part 2: two voters
def two_tables():
    return list(product((0, 1), repeat=4))


def deltas2(t, e):
    t00, t10, t01, t11 = t
    return (1 - e) * (t10 - t00) + e * (t11 - t01), (1 - e) * (t01 - t00) + e * (t11 - t10), t11 - t10 - t01 + t00


def exact2():
    """All 16 two-voter tables, both signs s, eta = k/400 for k = 1..200 (exact rationals): set-only points (singles <= 0, pair gain > 0), the largest pair gain
    among points whose two singles are both <= 0, and the all-away tables (both singles < 0, interaction <= 0 at every eta)."""
    n_pts = n_so = 0
    best = None
    aw = {}
    for t in two_tables():
        for s in (1, -1):
            allaway = True
            for k in range(1, 201):
                e = Fraction(k, 400)
                u = Fraction(1, 2) - e
                d0, d1, d01 = deltas2(t, e)
                a, b, d = s * d0, s * d1, s * d01
                g = u * (a + b) + u * u * d
                n_pts += 1
                if a <= 0 and b <= 0:
                    best = g if best is None else max(best, g)
                    if g > 0:
                        n_so += 1
                allaway = allaway and a < 0 and b < 0 and d <= 0
            if allaway:
                aw[(("".join(map(str, t))), s)] = True
    return dict(points=n_pts, set_only=n_so, best=best, allaway=sorted(aw))


def kname2(b):
    return "R2_" + b


def pts2():
    cells = [(D(p), D(q)) for p, q in (("0.05", "0.3"), ("0.2", "0.12"), ("0.33", "0.36"), ("0.02", "0.46"))]
    etas = [D(k) / 100 for k in range(5, 50, 5)]
    return [(kname2(b), p, q, e) for b in TWO for (p, q) in cells for e in etas]


def points():
    return pts2()


QUICK_POINTS = (("R2_0001", D("0.2"), D("0.12"), D("0.25")), ("R2_1000", D("0.05"), D("0.3"), D("0.15")), ("R2_0100", D("0.33"), D("0.36"), D("0.35")))


def setnames(fl):
    return " ".join(setstr(K) for K in fl) or "-"


def row(pt):
    f = shape(pt)
    g = f["g"]
    d = predict2(pt)
    neg = d["full"][1] < 0
    return [pt[0][3:], str(pt[1]), str(pt[2]), str(pt[3]), str(g["sig"]), "".join("+" if g["s"] * g["ds"][(j,)] > 0 else "-" for j in range(2)), "yes" if f["inter"] else "no", setnames(f["fl"]),
            "yes" if f["set_only"] else "no", "yes" if f["away"] else "no", "%.6e" % d["full"][1], "-" if neg else "+"]


HEADER = ["rule", "p", "q", "eta", "sigma", "singles toward sigma", "pair interaction toward sigma", "voter sets that move the reading toward sigma", "set-only", "all-away", "Phi_sa", "sign"]


def parse_table():
    rows = {}
    for line in (HERE / "hypotheses.md").read_text(encoding="utf-8").split("\n"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("| ") and len(c) == len(HEADER) and c[0] in TWO:
            rows[("R2_" + c[0], D(c[1]), D(c[2]), D(c[3]))] = c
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
        if not (c[:10] == r[:10] and close(float(c[10]), float(r[10]), 2e-6, 1e-12) and c[11] == r[11]):
            bad.append(pkey(pt))
    return len(pts), bad


def analyse(pt, d):
    f = shape(pt)
    g = f["g"]
    pr = predict2(pt)
    fl = f["fl"]
    out = dict(rule=pt[0][3:], p=str(pt[1]), q=str(pt[2]), eta=str(pt[3]), null=d["null"], sia_phi=d["sia_phi"], phi_sa=float(pr["full"][1]), sig=g["sig"], set_only=f["set_only"], away=f["away"], flips=[setstr(K) for K in fl])
    out["h6"] = d["eff_state"] == [g["sig"], 0, 0]
    if d["null"]:
        return out
    parts = d["parts"]
    out["h6"] = out["h6"] and min(x[3] for x in parts) >= -1e-12
    best, near, exact = tie_min(parts)
    mtie = parts[best][5]
    out.update(m_tie=mtie, m_exact=parts[exact][5], neg=mtie < -POS, pos=mtie > POS)
    cls = {}
    for x in parts:
        if not x[1]:
            cls[tuple(x[0])] = x[4]
    out["h8a"] = all((cls[K] < -1e-9) == (g["direct"][K] > D("1e-9")) for K in g["direct"])
    out["h8_n"] = len(g["direct"])
    negs = sorted(K for K in cls if cls[K] < -1e-9)
    out["neg_classes"] = [setstr(K) for K in negs]
    meas_single = any(len(K) == 1 for K in negs)
    meas_pair = any(len(K) == 2 for K in negs)
    out["meas_single"] = meas_single
    out["meas_set_only"] = out["neg"] and not meas_single and meas_pair
    out["h7a"] = not out["meas_set_only"]
    out["h7b"] = out["neg"] == meas_single
    if f["away"] or pt[0] == "R2_0001":
        out["h8b"] = (out["pos"] and all(cls[K] > 1e-9 for K in cls)) if f["away"] else False
    out["sia_eq_min"] = close(d["sia_phi"], mtie)
    return out


def run_point(pt):
    return pkey(pt), evaluate(pt)


def score(res):
    nn = [r for r in res if not r["null"]]

    def cnt(k):
        s = [r for r in nn if k in r]
        return (sum(r[k] for r in s), len(s))
    return {"H6": (sum(r["h6"] for r in res), len(res)), "H7a": cnt("h7a"), "H7b": cnt("h7b"), "H8a": cnt("h8a"), "H8b": cnt("h8b")}


def part2_lines(ex):
    return ["two-voter exact scan: %d (table, sign, eta) points over all 16 tables, %d set-only; largest pair gain among points with both singles <= 0 is %s; all-away at every eta: %s" % (
        ex["points"], ex["set_only"], ex["best"], ", ".join("%s s=%+d" % x for x in ex["allaway"]))]


def part1_lines(a):
    i = a["identity"]
    return ["identity h ln2 / v = N(r, v) at %d/%d lattice points (largest difference %.1e); N falls in r and rises in v at %d/%d" % (i["ok"], i["tot"], i["maxdiff"], i["mono"], i["mtot"]),
            "rho_theta from the root of h equals 1 - r from the series at %d (p, q) grid points: %s; rising in p %s, falling in q %s, also for f = 1/8, 1/4, 3/8, 0.45: %s" % (a["n"], a["agree"], a["inc_p"], a["dec_q"], a["general"]),
            "largest rho_theta on the grid %.6f < ln2/(1 + ln2) = %.6f: %s; at p = 0.499999 within %.1e of c ln2/(1 + c ln2); eta_sup = %.7f" % (a["rho_max"], RHO_SUP, a["below"], a["lim_err"], ETA_SUP),
            "region reaches eta = 0.2, 0.25, 0.258, 0.25807, 0.258072 at p = 0.499999, q = 1e-9: %s; eta = 0.258073, 0.2581, 0.26, 0.3 are beyond: %s" % (
                all(x[1] for x in a["reach"]), all(not (rho_x(e) < RHO_SUP) for e, _ in a["beyond"])),
            "Y: q* below its p -> 1/2 limit at every grid point %s; limit at the window end %.7f, at the window start %.7f; within %.1e of it at p = 0.499999" % (a["env_ok"], a["env_hi"], a["env_lo"], a["env_near"])]


def fmt(x):
    return "%+.6e" % x


def quick():
    print("pyphi " + version("pyphi"))
    n, bad = check_h1()
    print("predictions equal the hypotheses.md table (%d points): %s" % (n, "PASS" if not bad else "FAIL %s" % bad[:3]))
    ok = not bad
    a = part1()
    for ln in part1_lines(a):
        print("  " + ln)
    h2, h3, h4, h5 = part1_ok(a)
    print("  formula checks H2 %s, H3 %s, H4 %s, H5 %s" % tuple("PASS" if x else "FAIL" for x in (h2, h3, h4, h5)))
    ex = exact2()
    for ln in part2_lines(ex):
        print("  " + ln)
    ok = ok and h2 and h3 and h4 and h5 and ex["set_only"] == 0 and ex["best"] == 0 and ex["allaway"] == [("0001", -1), ("1110", 1)]
    for pt in QUICK_POINTS:
        r = analyse(pt, evaluate(pt))
        print("  quick %s p=%s q=%s eta=%s sigma %d  negative classes: %s  set-only %s  all-away %s  all-cuts min %s  sia %s" % (
            r["rule"], pt[1], pt[2], pt[3], r["sig"], " ".join(r["neg_classes"]) or "-", "yes" if r["meas_set_only"] else "no", "yes" if r["away"] else "no", fmt(r["m_tie"]), fmt(r["sia_phi"])))
        ok = ok and not r["null"] and r["h6"] and r["h8a"] and r["h7a"] and r["h7b"]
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
    a = part1()
    h2, h3, h4, h5 = part1_ok(a)
    ex = exact2()
    h6ok = sc["H6"][0] == sc["H6"][1]
    v = {"H1": not bad, "H2": h2, "H3": h3, "H4": h4, "H5": h5, "H6": ex["set_only"] == 0 and ex["best"] == 0 and ex["allaway"] == [("0001", -1), ("1110", 1)],
         "H7": sc["H7a"][0] == sc["H7a"][1] and sc["H7b"][0] == sc["H7b"][1] and sc["H7a"][1] > 0, "H8": sc["H8a"][0] == sc["H8a"][1] and sc["H8b"][0] == sc["H8b"][1] and sc["H8b"][1] > 0 and h6ok}
    nn = [r for r in res if not r["null"]]
    print("H1: predictions equal the table at %d/%d points" % (n1 - len(bad), n1))
    print("points %d, null %d, negative %d, positive %d; set-only (measured) %d; all-away %d" % (len(res), len(res) - len(nn), sum(r["neg"] for r in nn), sum(r["pos"] for r in nn), sum(r["meas_set_only"] for r in nn), sum(r["away"] for r in res)))
    for ln in part1_lines(a) + part2_lines(ex):
        print(ln)
    print("")
    print("| rule | p | q | eta | sigma | negative classes | set-only | all-away | all-cuts min | sia |")
    print("|---|---:|---:|---:|---:|---|---|---|---:|---:|")
    for r in res:
        print("| %s | %s | %s | %s | %d | %s | %s | %s | %s | %s |" % (r["rule"], r["p"], r["q"], r["eta"], r["sig"], " ".join(r["neg_classes"]) or "-", "yes" if r["meas_set_only"] else "no", "yes" if r["away"] else "no", fmt(r["m_tie"]), fmt(r["sia_phi"])))
    print("")
    print("scores: " + json.dumps(sc))
    print("verdicts: " + ", ".join("%s %s" % (k, "SUPPORTED" if x else "REFUTED") for k, x in v.items()))
    print("tally: %d of %d supported" % (sum(v.values()), len(v)))
    fails = {k: [(r["rule"], r["p"], r["q"], r["eta"]) for r in nn if r.get(k) is False] for k in ("h7a", "h7b", "h8a", "h8b")}
    fails["h6"] = [(r["rule"], r["p"], r["q"], r["eta"]) for r in res if not r["h6"]]
    fails["sia_not_min"] = [(r["rule"], r["p"], r["q"], r["eta"], r["sia_phi"], r["m_tie"]) for r in nn if not r["sia_eq_min"]]
    print("failures: " + json.dumps({k: (len(x), x[:6]) for k, x in fails.items()}))
    (HERE / "results").mkdir(parents=True, exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(scores=sc, verdicts=v, points=res, failures=fails, h1_bad=bad, part1=a, exact2=ex), separators=(",", ":"), default=str))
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
        for ln in part1_lines(part1()) + part2_lines(exact2()):
            print(ln)
        sys.exit(0)
    sys.exit(quick() if a.quick else compute(a.jobs) if a.compute else table_md() if a.table else 2)
