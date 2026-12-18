"""weak_interactions: the exact condition under which an interaction pointing toward sigma is too weak to make Phi negative.

Model as in #1517-#1544: hub S (node 0) reads n voters through table t with input noise eta; voters copy S, flipped with probability q; S's output is flipped with probability p; state 0...0.
Let psi(theta_1..theta_n) = P(t(y) = 1) for independent y_i ~ Bernoulli(theta_i) (a multilinear polynomial) and u = 1/2 - eta. The gain of cutting the voters in K is
G_K = s (T_K(0) - T(0)) = s (1 - 2p) (psi(1/2 on K, eta elsewhere) - psi(eta, ..., eta)),  s = +1 if sigma = 1, -1 if sigma = 0.
Phi < 0 iff some G_K > 0, i.e. iff the corner (eta, ..., eta) is NOT the maximum (sigma = 1) / minimum (sigma = 0) of psi over the box [eta, 1/2]^n (hypotheses.md).
--quick checks the prediction table, the formula checks and three PyPhi points; --compute --jobs 2 evaluates every point (sia and every SET_UNI/BI partition) and scores H1-H7; --table prints the prediction table; --formulas prints the formula checks.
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
from itertools import combinations, permutations, product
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
_E = {}


def pc(x):
    return bin(x).count("1")


def bits_from(n, f):
    return "".join("1" if f(x) else "0" for x in range(2**n))


# the 26 three-voter classes with f < 1/2 and no dummy voter (the picks of #1538)
T3 = ("10000000", "01000000", "01100000", "11100000", "00010000", "10010000", "11010000", "01110000", "01101000", "00011000", "10011000", "01011000", "00010100", "10010100", "01010100", "00110100",
      "00010110", "00000001", "10000001", "01000001", "11000001", "01100001", "10010001", "01010001", "00011001", "00010101")
T2 = {"NOR2": "1000"}
T4 = {"NOR4": bits_from(4, lambda x: x == 0), "AND4": bits_from(4, lambda x: x == 15), "K3of4": bits_from(4, lambda x: pc(x) >= 3), "AORS": bits_from(4, lambda x: (x & 1) and (x >> 1) != 0),
      "AM1of4": bits_from(4, lambda x: pc(x) <= 1), "MIN1000": bits_from(4, lambda x: x == 1), "UNAN4": bits_from(4, lambda x: x in (0, 15)), "EX1of4": bits_from(4, lambda x: pc(x) == 1)}
T5 = {"K4of5": bits_from(5, lambda x: pc(x) >= 4), "ANDOR5": bits_from(5, lambda x: (x & 1) and (x >> 3) & 1 and (x >> 4) & 1 and ((x >> 1) & 1 or (x >> 2) & 1)), "NOR5": bits_from(5, lambda x: x == 0),
      "MIN10101": bits_from(5, lambda x: x == 21), "AM1of5": bits_from(5, lambda x: pc(x) <= 1)}


def kname(n, b):
    return "R%d_%s" % (n, b)


RULES = {}
LABEL = {}
for _b in T3:
    RULES[kname(3, _b)] = (3, tuple(int(c) for c in _b))
    LABEL[kname(3, _b)] = _b
for _d, _n in ((T2, 2), (T4, 4), (T5, 5)):
    for _lab, _b in _d.items():
        RULES[kname(_n, _b)] = (_n, tuple(int(c) for c in _b))
        LABEL[kname(_n, _b)] = _lab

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


# ---------------------------------------------------------------- unate categories, the box of the criterion
def directions(name):
    n, t = RULES[name]
    up, dn = [False] * n, [False] * n
    for j in range(n):
        for x in range(2**n):
            if not (x >> j) & 1:
                d = t[x | (1 << j)] - t[x]
                up[j] = up[j] or d > 0
                dn[j] = dn[j] or d < 0
    return up, dn


def category(name):
    up, dn = directions(name)
    if any(a and b for a, b in zip(up, dn)):
        return "non-unate"
    if all(up) and not any(dn):
        return "increasing"
    if all(dn) and not any(up):
        return "decreasing"
    return "mixed"


def psi(name, th):
    t, n = table(name), nvot(name)
    tot = D(0)
    for y in range(2**n):
        if t[y]:
            w = D(1)
            for i in range(n):
                w *= th[i] if (y >> i) & 1 else 1 - th[i]
            tot += w
    return tot


def vgain(name, p, e, s, K):
    """s (1 - 2p) (psi(1/2 on K, eta elsewhere) - psi(eta, ..., eta)): the gain of cutting the voters in K, read off the box."""
    n = nvot(name)
    half = D(1) / 2
    return s * (1 - 2 * p) * (psi(name, [half if i in K else e for i in range(n)]) - psi(name, [e] * n))


# ---------------------------------------------------------------- the points
CELLS = {2: [("0.05", "0.3"), ("0.2", "0.12"), ("0.02", "0.46")], 3: [("0.05", "0.3"), ("0.2", "0.12"), ("0.02", "0.46")], 4: [("0.05", "0.3"), ("0.2", "0.12"), ("0.33", "0.36"), ("0.02", "0.46")], 5: [("0.05", "0.3"), ("0.2", "0.12"), ("0.02", "0.46")]}
ETAS = {2: ["0.04", "0.1", "0.16", "0.22", "0.28", "0.34", "0.4", "0.46"], 3: ["0.04", "0.1", "0.16", "0.22", "0.28", "0.34", "0.4", "0.46"], 4: ["0.04", "0.1", "0.16", "0.22", "0.28", "0.34", "0.4"], 5: ["0.06", "0.16", "0.26", "0.36"]}


def points():
    pts = []
    for name, (n, _t) in RULES.items():
        pts += [(name, D(p), D(q), D(e)) for (p, q) in CELLS[n] for e in ETAS[n]]
    return pts


QUICK_POINTS = ((kname(3, "10000000"), D("0.05"), D("0.3"), D("0.28")), (kname(5, T5["K4of5"]), D("0.2"), D("0.12"), D("0.26")), (kname(4, T4["MIN1000"]), D("0.33"), D("0.36"), D("0.16")))


def setnames(fl):
    return " ".join(setstr(K) for K in fl) or "-"


def row(pt):
    f = shape(pt)
    g = f["g"]
    d = predict2(pt)
    neg = d["full"][1] < 0
    weak = f["inter"] and not f["fl"]
    return [pt[0], category(pt[0]), str(pt[1]), str(pt[2]), str(pt[3]), str(g["sig"]), "yes" if f["inter"] else "no", setnames(f["fl"]), "yes" if weak else "no", "neg" if f["fl"] else "pos", "%.6e" % d["full"][1], "-" if neg else "+"]


HEADER = ["rule", "category", "p", "q", "eta", "sigma", "some interaction toward sigma", "voter sets that move the reading toward sigma", "weak (interaction, no set moves)", "predicted sign", "Phi_sa", "sign"]


def parse_table():
    rows = {}
    for line in (HERE / "hypotheses.md").read_text(encoding="utf-8").split("\n"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("| ") and len(c) == len(HEADER) and c[0] in RULES:
            rows[(c[0], D(c[2]), D(c[3]), D(c[4]))] = c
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


# ---------------------------------------------------------------- formula checks
def nonempty(n):
    return [K for r in range(1, n + 1) for K in combinations(range(n), r)]


def minterm_check():
    """t = 1 only at y = a: Phi > 0 possible only for a = 0...0 (sigma = 1) and a = 1...1 (sigma = 0). Exact rationals, eta = k/100, k = 1..49, both signs, every subset K."""
    ok, tot = True, 0
    for n in (2, 3, 4, 5):
        for a in range(2**n):
            ab = [(a >> i) & 1 for i in range(n)]
            for s in (1, -1):
                for k in range(1, 50):
                    e = Fraction(k, 100)

                    def ps(th):
                        r = Fraction(1)
                        for i in range(n):
                            r *= th[i] if ab[i] else 1 - th[i]
                        return r
                    p0 = ps([e] * n)
                    flips = any(s * (ps([Fraction(1, 2) if i in K else e for i in range(n)]) - p0) > 0 for K in nonempty(n))
                    exp_pos = (a == 0 and s == 1) or (a == 2**n - 1 and s == -1)
                    tot += 1
                    ok = ok and ((not flips) == exp_pos)
    return ok, tot


def nor_check():
    """NOR on n voters, sigma = 1: G_K / (1 - 2p) = (1 - eta)^(n-k) (2^-k - (1 - eta)^k) < 0 for every K of size k (exact), and the largest ratio of the pair interaction to the singles' push for n = 2."""
    ok = True
    for n in (2, 3, 4, 5):
        t = tuple(1 if x == 0 else 0 for x in range(2**n))
        for k in range(1, 50):
            e = Fraction(k, 100)
            for K in nonempty(n):
                th = [Fraction(1, 2) if i in K else e for i in range(n)]
                pk = Fraction(1)
                for i in range(n):
                    pk *= 1 - th[i]
                diff = pk - (1 - e) ** n
                kk = len(K)
                ok = ok and diff == (1 - e) ** (n - kk) * (Fraction(1, 2) ** kk - (1 - e) ** kk) and diff < 0
    worst = max(((Fraction(1, 2) - Fraction(j, 1000)) / (2 * (1 - Fraction(j, 1000))) for j in range(1, 500)))
    return ok, worst


def scan_tables(n):
    """All labelled non-dummy tables with f < 1/2: counts by category, and for eta = 0.01 .. 0.49 the flips of each category for each sign (floats, tolerance 1e-12)."""
    sets = subsets(n)
    idx = {S: i for i, S in enumerate(sets)}
    N = 2 ** (2**n)
    tt = ((np.arange(N)[:, None] >> np.arange(2**n)[None, :]) & 1).astype(np.float64)
    f = tt.sum(1) / 2**n
    up = np.zeros((N, n), bool)
    dn = np.zeros((N, n), bool)
    for j in range(n):
        for x in range(2**n):
            if not (x >> j) & 1:
                d = tt[:, x | (1 << j)] - tt[:, x]
                up[:, j] |= d > 0
                dn[:, j] |= d < 0
    nd = (up | dn).all(1)
    sel = nd & (f < 0.5)
    nonu = (up & dn).any(1)
    inc = ~nonu & up.all(1) & ~dn.any(1)
    dec = ~nonu & dn.all(1) & ~up.any(1)
    mix = ~nonu & ~inc & ~dec
    cats = {"increasing": inc & sel, "decreasing": dec & sel, "mixed": mix & sel, "non-unate": nonu & sel}
    out = {"tables": {k: int(v.sum()) for k, v in cats.items()}, "pts": {}, "tau": {"inc_ok": True, "dec_ok": True}}
    for k in cats:
        for s in (1, -1):
            out["pts"][(k, s)] = [0, 0, 0, 0]  # points, flip points, interaction points, weak points
    for k in range(1, 50):
        eta = k / 100
        m = np.zeros((2**n, len(sets)))
        for y in range(2**n):
            for si, S in enumerate(sets):
                w, sg = 1.0, 1
                for i in range(n):
                    b = (y >> i) & 1
                    if i in S:
                        sg *= 1 if b else -1
                    else:
                        w *= eta if b else 1 - eta
                m[y, si] = sg * w
        Dm = tt @ m
        u = 0.5 - eta
        w0 = np.array([np.prod([eta if (y >> i) & 1 else 1 - eta for i in range(n)]) for y in range(2**n)])
        tau0 = tt @ w0
        out["tau"]["inc_ok"] = out["tau"]["inc_ok"] and bool((tau0[cats["increasing"]] < f[cats["increasing"]] - 1e-12).all())
        out["tau"]["dec_ok"] = out["tau"]["dec_ok"] and bool((tau0[cats["decreasing"]] > f[cats["decreasing"]] + 1e-12).all())
        for s in (1, -1):
            sD = s * Dm
            G = np.zeros_like(sD)
            for K in sets:
                tot = 0
                for r in range(1, len(K) + 1):
                    for S in combinations(K, r):
                        tot = tot + u ** len(S) * sD[:, idx[S]]
                G[:, idx[K]] = tot
            flip = (G > 1e-12).any(1)
            inter = np.stack([sD[:, idx[S]] > 1e-12 for S in sets if len(S) > 1], 1).any(1)
            for c, mask in cats.items():
                a = out["pts"][(c, s)]
                a[0] += int(mask.sum())
                a[1] += int((mask & flip).sum())
                a[2] += int((mask & inter).sum())
                a[3] += int((mask & inter & ~flip).sum())
    return out


def scan_ok(sc):
    t = sc["tables"]
    p = sc["pts"]
    ok = sc["tau"]["inc_ok"] and sc["tau"]["dec_ok"]
    ok = ok and p[("increasing", -1)][1] == 0 and p[("increasing", 1)][1] == p[("increasing", 1)][0]
    ok = ok and p[("decreasing", 1)][1] == 0 and p[("decreasing", -1)][1] == p[("decreasing", -1)][0]
    ok = ok and all(p[("mixed", s)][1] == p[("mixed", s)][0] for s in (1, -1))
    return bool(ok)


def part_formulas():
    mt = minterm_check()
    nr = nor_check()
    s3, s4 = scan_tables(3), scan_tables(4)
    return dict(minterm=mt, nor=nr, s3=s3, s4=s4, ok=bool(mt[0] and nr[0] and scan_ok(s3) and scan_ok(s4)))


def formula_lines(a):
    out = ["minterm tables t = 1 only at y = a, n = 2..5, every a, both signs, eta = k/100: Phi > 0 exactly for (a = 0...0, sigma = 1) and (a = 1...1, sigma = 0) at all %d (table, sign, eta) points: %s" % (a["minterm"][1], a["minterm"][0]),
           "NOR on n = 2..5 voters, sigma = 1: G_K / (1 - 2p) = (1 - eta)^(n-k) (2^-k - (1 - eta)^k) < 0 for every K (exact): %s; two voters: largest pair interaction / singles' push = %.6f (at eta = 0.001)" % (a["nor"][0], float(a["nor"][1]))]
    for n in (3, 4):
        s = a["s%d" % n]
        out.append("n = %d, all labelled non-dummy tables with f < 1/2: %s; tau0 < f at every eta for increasing tables %s and tau0 > f for decreasing %s" % (
            n, ", ".join("%d %s" % (v, k) for k, v in s["tables"].items()), s["tau"]["inc_ok"], s["tau"]["dec_ok"]))
        for c in ("increasing", "decreasing", "mixed", "non-unate"):
            out.append("  n = %d %s: sigma = 1: %d points, %d with a set moving the reading, %d with an interaction toward sigma, %d weak; sigma = 0: %d points, %d, %d, %d" % (
                (n, c) + tuple(s["pts"][(c, 1)]) + tuple(s["pts"][(c, -1)])))
    return out


# ---------------------------------------------------------------- PyPhi analysis
def analyse(pt, d):
    name = pt[0]
    f = shape(pt)
    g = f["g"]
    pr = predict2(pt)
    fl = f["fl"]
    cat = category(name)
    weak = f["inter"] and not fl
    out = dict(rule=name, label=LABEL[name], n=nvot(name), cat=cat, p=str(pt[1]), q=str(pt[2]), eta=str(pt[3]), null=d["null"], sia_phi=d["sia_phi"], phi_sa=float(pr["full"][1]), sig=g["sig"], inter=f["inter"],
               weak=weak, nflip=len(fl))
    n = nvot(name)
    mg = max(g["direct"].values())
    out["maxg"] = float(mg)
    out["gz"] = abs(mg) < D("1e-30")
    out["h2"] = all(abs(g["direct"][K] - vgain(name, pt[1], pt[3], g["s"], K)) <= D("1e-40") for K in g["direct"])
    out["h7"] = d["eff_state"] == [g["sig"]] + [0] * n
    if d["null"]:
        return out
    parts = d["parts"]
    out["h7"] = out["h7"] and min(x[3] for x in parts) >= -1e-12
    best, near, exact = tie_min(parts)
    mtie = parts[best][5]
    out.update(m_tie=mtie, m_exact=parts[exact][5], neg=mtie < -POS, pos=mtie > POS)
    cls = {}
    for x in parts:
        if not x[1]:
            cls[tuple(x[0])] = x[4]
    out["h3b"] = all((cls[K] < -1e-9) == (g["direct"][K] > D("1e-9")) for K in g["direct"])
    out["h3_n"] = len(g["direct"])
    out["h3a"] = out["neg"] == bool(fl)
    if cat == "increasing":
        out["h5"] = out["pos"] and g["sig"] == 0
    elif cat == "decreasing":
        out["h5"] = (out["pos"] and g["sig"] == 1) or (out["neg"] and g["sig"] == 0)
    elif cat == "mixed":
        out["h5"] = out["neg"]
    if f["inter"]:
        out["h6"] = out["pos"] if not fl else out["neg"]
    out["sia_eq_min"] = close(d["sia_phi"], mtie)
    return out


def run_point(pt):
    return pkey(pt), evaluate(pt)


def score(res):
    nn = [r for r in res if not r["null"]]

    def cnt(k):
        s = [r for r in nn if k in r]
        return (sum(r[k] for r in s), len(s))
    return {"H2": (sum(r["h2"] for r in res), len(res)), "H3a": cnt("h3a"), "H3b": cnt("h3b"), "H5": cnt("h5"), "H6": cnt("h6"), "H7": (sum(r["h7"] for r in res), len(res))}


def fmt(x):
    return "%+.6e" % x


def quick():
    print("pyphi " + version("pyphi"))
    n, bad = check_h1()
    print("predictions equal the hypotheses.md table (%d points): %s" % (n, "PASS" if not bad else "FAIL %s" % bad[:3]))
    ok = not bad
    a = part_formulas()
    for ln in formula_lines(a):
        print("  " + ln)
    print("  formula checks H4 %s" % ("PASS" if a["ok"] else "FAIL"))
    ok = ok and a["ok"]
    for pt in QUICK_POINTS:
        r = analyse(pt, evaluate(pt))
        print("  quick %s (%s) p=%s q=%s eta=%s sigma %d  category %s  interaction toward sigma %s  sets moving the reading: %d  all-cuts min %s  sia %s" % (
            r["label"], r["rule"], pt[1], pt[2], pt[3], r["sig"], r["cat"], "yes" if r["inter"] else "no", r["nflip"], fmt(r["m_tie"]), fmt(r["sia_phi"])))
        ok = ok and not r["null"] and r["h2"] and r["h3a"] and r["h3b"] and r["h7"]
    print("QUICK OK" if ok else "QUICK FAILED")
    return 0 if ok else 1


def compute(jobs):
    print("pyphi " + version("pyphi"))
    pts = points()
    with Pool(jobs) as pool:
        for _ in pool.imap_unordered(run_point, sorted(pts, key=lambda x: -nvot(x[0]))):
            pass
    n1, bad = check_h1()
    res = [analyse(pt, evaluate(pt)) for pt in pts]
    sc = score(res)
    a = part_formulas()
    v = {"H1": not bad, "H2": sc["H2"][0] == sc["H2"][1], "H3": sc["H3a"][0] == sc["H3a"][1] and sc["H3b"][0] == sc["H3b"][1], "H4": a["ok"], "H5": sc["H5"][0] == sc["H5"][1] and sc["H5"][1] > 0,
         "H6": sc["H6"][0] == sc["H6"][1] and sc["H6"][1] > 0, "H7": sc["H7"][0] == sc["H7"][1]}
    nn = [r for r in res if not r["null"]]
    print("H1: predictions equal the table at %d/%d points" % (n1 - len(bad), n1))
    print("points %d, null %d, negative %d, positive %d, zero %d; interaction toward sigma %d, weak %d" % (len(res), len(res) - len(nn), sum(r["neg"] for r in nn), sum(r["pos"] for r in nn),
          sum(1 for r in nn if not r["neg"] and not r["pos"]), sum(r["inter"] for r in res), sum(r["weak"] for r in res)))
    for ln in formula_lines(a):
        print(ln)
    print("")
    print("| rule | label | n | category | p | q | eta | sigma | interaction toward sigma | sets moving the reading | weak | Phi (all-cuts min) | sia |")
    print("|---|---|---:|---|---:|---:|---:|---:|---|---:|---|---:|---:|")
    for r in res:
        print("| %s | %s | %d | %s | %s | %s | %s | %d | %s | %d | %s | %s | %s |" % (r["rule"], r["label"], r["n"], r["cat"], r["p"], r["q"], r["eta"], r["sig"], "yes" if r["inter"] else "no", r["nflip"], "yes" if r["weak"] else "no", fmt(r["m_tie"]), fmt(r["sia_phi"])))
    print("")
    print("scores: " + json.dumps(sc))
    print("verdicts: " + ", ".join("%s %s" % (k, "SUPPORTED" if x else "REFUTED") for k, x in v.items()))
    z = [r for r in nn if not r["neg"] and not r["pos"]]
    ph = sum(1 for r in nn if (r["maxg"] > 1e-9 and r["neg"]) or (r["gz"] and not r["neg"] and not r["pos"]) or (r["maxg"] < -1e-9 and r["pos"]))
    print("post hoc (added after the H6 refutation, not part of the registered hypotheses): points with an exactly zero largest gain %d, with Phi in [-1e-9, 1e-9] %d (all of them exactly 0: %s); sharpened criterion (largest gain > 1e-9: negative; exactly 0: Phi = 0; < -1e-9: positive) matches at %d of %d points" % (
        sum(1 for r in nn if r["gz"]), len(z), all(r["m_tie"] == 0.0 for r in z), ph, len(nn)))
    print("post hoc zero points by table: " + json.dumps(dict(sorted(__import__("collections").Counter("%s %s" % (r["label"], r["cat"]) for r in z).items()))))
    print("tally: %d of %d supported" % (sum(v.values()), len(v)))
    fails = {k: [(r["label"], r["p"], r["q"], r["eta"]) for r in nn if r.get(k) is False] for k in ("h3a", "h3b", "h5", "h6")}
    fails["h2"] = [(r["label"], r["p"], r["q"], r["eta"]) for r in res if not r["h2"]]
    fails["h7"] = [(r["label"], r["p"], r["q"], r["eta"]) for r in res if not r["h7"]]
    fails["sia_not_min"] = [(r["label"], r["p"], r["q"], r["eta"], r["sia_phi"], r["m_tie"]) for r in nn if not r["sia_eq_min"]]
    print("failures: " + json.dumps({k: (len(x), x[:6]) for k, x in fails.items()}))
    (HERE / "results").mkdir(parents=True, exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(scores=sc, verdicts=v, points=res, failures=fails, h1_bad=bad, formulas=dict(ok=a["ok"], minterm=a["minterm"], nor=a["nor"]), s3={"%s %d" % k: x for k, x in a["s3"]["pts"].items()}, s4={"%s %d" % k: x for k, x in a["s4"]["pts"].items()}), separators=(",", ":"), default=str))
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
        for ln in formula_lines(part_formulas()):
            print(ln)
        sys.exit(0)
    sys.exit(quick() if a.quick else compute(a.jobs) if a.compute else table_md() if a.table else 2)
