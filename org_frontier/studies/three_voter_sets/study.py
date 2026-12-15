"""three_voter_sets: can a voter set move the hub's reading toward sigma when no single voter does, with three voters? A test for triples with four voters, and the positive side of the screen of #1533.

Model as in #1517-#1533: hub S (node 0) reads n voters through table t with input noise eta; voters copy S, flipped with probability q; S's output is flipped with probability p; state 0...0.
G_K = s (T_K(0) - T(0)) = s (1 - 2p) sum over nonempty S in K of (1/2 - eta)^|S| Delta_S; Phi < 0 iff G_K > 0 for some K. Predictions in hypotheses.md; --quick checks the prediction table, the exact
three-voter scan and three PyPhi points; --compute --jobs 2 evaluates every point (sia and every SET_UNI/BI partition) and scores H1-H11; --formulas prints the exact and exhaustive formula scans.
"""
import argparse
import json
import math
import os
from itertools import combinations, permutations
import sys
from decimal import Decimal as D
from fractions import Fraction
from decimal import getcontext
from importlib.metadata import version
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


def lg(x):
    return x.ln() / LN2


def bits(f, n):
    return tuple(1 if f(*[(x >> i) & 1 for i in range(n)]) else 0 for x in range(2**n))


def wset(n, w):
    return tuple(1 if bin(x).count("1") in w else 0 for x in range(2**n))


def fromstr(b):
    return tuple(int(c) for c in b)







def kname(n, t):
    return "R%d_%s" % (n, "".join(map(str, t)))


_PICK = (
    (3, "10000000"),
    (3, "01000000"),
    (3, "01100000"),
    (3, "11100000"),
    (3, "00010000"),
    (3, "10010000"),
    (3, "11010000"),
    (3, "01110000"),
    (3, "01101000"),
    (3, "00011000"),
    (3, "10011000"),
    (3, "01011000"),
    (3, "00010100"),
    (3, "10010100"),
    (3, "01010100"),
    (3, "00110100"),
    (3, "00010110"),
    (3, "00000001"),
    (3, "10000001"),
    (3, "01000001"),
    (3, "11000001"),
    (3, "01100001"),
    (3, "10010001"),
    (3, "01010001"),
    (3, "00011001"),
    (3, "00010101"),
    (4, "0011110011000100"),
    (4, "1000001000101110"),
    (4, "0110100010011001"),
    (4, "0110100011101000"),
    (4, "1000001000101111"),
    (4, "0110100110011000"),
    (4, "0000000000000001"),
)
RULES = {kname(n, b): (n, tuple(int(c) for c in b)) for n, b in _PICK}
GROUP = {kname(n, b): g for n, b, g in [(3, "10000000", "C3"), (3, "01000000", "C3"), (3, "01100000", "C3"), (3, "11100000", "C3"), (3, "00010000", "C3"), (3, "10010000", "C3"), (3, "11010000", "C3"), (3, "01110000", "C3"), (3, "01101000", "W"), (3, "00011000", "C3"), (3, "10011000", "C3"), (3, "01011000", "C3"), (3, "00010100", "C3"), (3, "10010100", "C3"), (3, "01010100", "C3"), (3, "00110100", "C3"), (3, "00010110", "C3"), (3, "00000001", "C3"), (3, "10000001", "C3"), (3, "01000001", "C3"), (3, "11000001", "C3"), (3, "01100001", "C3"), (3, "10010001", "W"), (3, "01010001", "C3"), (3, "00011001", "C3"), (3, "00010101", "C3"), (4, "0011110011000100", "T4"), (4, "1000001000101110", "T4"), (4, "0110100010011001", "T4"), (4, "0110100011101000", "T4"), (4, "1000001000101111", "T4"), (4, "0110100110011000", "T4"), (4, "0000000000000001", "P4")]}
CELLS3 = tuple((D(str(p)), D(str(q))) for p, q in [[0.05, 0.3], [0.2, 0.12], [0.33, 0.36]])
ETAS3 = tuple(D(str(e)) for e in [0.04, 0.1, 0.16, 0.2, 0.24, 0.28, 0.32, 0.36, 0.4, 0.44])
CELLS4 = tuple((D(str(p)), D(str(q))) for p, q in [[0.05, 0.3], [0.2, 0.12], [0.33, 0.36], [0.02, 0.46], [0.12, 0.2]])
ETAS4 = tuple(D(str(e)) for e in [0.04, 0.08, 0.12, 0.16, 0.2, 0.24, 0.28, 0.32, 0.36, 0.4])
WCELLS = {b: tuple((D(str(p)), D(str(q))) for p, q in v) for b, v in {'01101000': [['0.05', '0.05'], ['0.1', '0.2'], ['0.25', '0.1']], '10010001': [['0.01', '0.49'], ['0.03', '0.47'], ['0.05', '0.45']]}.items()}
WETAS = {b: tuple(D(str(e)) for e in v) for b, v in {'01101000': ['0.15', '0.19', '0.2', '0.22', '0.24', '0.26', '0.28', '0.3', '0.32', '0.34', '0.36'], '10010001': ['0.3', '0.31', '0.32', '0.34', '0.36', '0.375', '0.39', '0.41']}.items()}
# boundary points: (table, p, q) -> [(eta, target, label)]: eta chosen from the formulas so that the gain s (T_K(0) - T(0)) of the named voter set equals the target
BOUNDARY = {
    ("R3_01101000", "0.05", "0.05"): [("0.191197598", "+0.0002", "lo-all"), ("0.191036618", "+5e-05", "lo-all"), ("0.190929417", "-5e-05", "lo-all"), ("0.190768793", "-0.0002", "lo-all"), ("0.33266997", "+0.0002", "hi-single"), ("0.333166875", "+5e-05", "hi-single"), ("0.333500209", "-5e-05", "hi-single"), ("0.334003364", "-0.0002", "hi-single")],
    ("R3_01101000", "0.1", "0.2"): [("0.191224449", "+0.0002", "lo-all"), ("0.191043321", "+5e-05", "lo-all"), ("0.19092272", "-5e-05", "lo-all"), ("0.190742043", "-0.0002", "lo-all"), ("0.332587509", "+0.0002", "hi-single"), ("0.333146096", "+5e-05", "hi-single"), ("0.333521098", "-5e-05", "hi-single"), ("0.334087596", "-0.0002", "hi-single")],
    ("R3_01101000", "0.25", "0.1"): [("0.191369546", "+0.0002", "lo-all"), ("0.191079525", "+5e-05", "lo-all"), ("0.190886563", "-5e-05", "lo-all"), ("0.190597695", "-0.0002", "lo-all"), ("0.332143958", "+0.0002", "hi-single"), ("0.333034006", "+5e-05", "hi-single"), ("0.333634011", "-5e-05", "hi-single"), ("0.334544316", "-0.0002", "hi-single")],
    ("R3_10010001", "0.01", "0.49"): [("0.314241887", "+0.0002", "lo-pair"), ("0.313954818", "+5e-05", "lo-pair"), ("0.313763962", "-5e-05", "lo-pair"), ("0.313478456", "-0.0002", "lo-pair")],
    ("R3_10010001", "0.03", "0.47"): [("0.314258203", "+0.0002", "lo-pair"), ("0.313958884", "+5e-05", "lo-pair"), ("0.313759906", "-5e-05", "lo-pair"), ("0.313462285", "-0.0002", "lo-pair"), ("0.381165588", "+0.0002", "hi-single"), ("0.381764837", "+5e-05", "hi-single"), ("0.38216791", "-5e-05", "hi-single"), ("0.38277803", "-0.0002", "hi-single")],
    ("R3_10010001", "0.05", "0.45"): [("0.314275973", "+0.0002", "lo-pair"), ("0.313963311", "+5e-05", "lo-pair"), ("0.31375549", "-5e-05", "lo-pair"), ("0.31344468", "-0.0002", "lo-pair"), ("0.381130276", "+0.0002", "hi-single"), ("0.381755913", "+5e-05", "hi-single"), ("0.3821769", "-5e-05", "hi-single"), ("0.382814396", "-0.0002", "hi-single")],
}
BLAB = {}
for (_r, _p, _q), _lst in BOUNDARY.items():
    for _e, _t, _k in _lst:
        BLAB[(_r, D(_p), D(_q), D(_e))] = (_k, _t)
QUICK_POINTS = (("R3_01101000", D("0.05"), D("0.05"), D("0.22")), ("R3_10010001", D("0.01"), D("0.49"), D("0.34")), ("R3_00000001", D("0.2"), D("0.12"), D("0.2")), ("R4_0011110011000100", D("0.05"), D("0.3"), D("0.24")))
XB, YB = "01101000", "10010001"


def points():
    pts = []
    for r in RULES:
        g, b = GROUP[r], r.split("_")[1]
        cs, es = (CELLS3, ETAS3) if g == "C3" else (tuple(WCELLS[b]), tuple(WETAS[b])) if g == "W" else (CELLS4, ETAS4)
        pts += [(r, p, q, e) for (p, q) in cs for e in es]
    pts += [k for k in BLAB]
    return pts


def kind(pt):
    b = BLAB.get(pt)
    return "grid" if b is None else "%s:%s" % (b[0], b[1])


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


def h_sign_changes(big_f, c):
    f_, cc = float(big_f), float(c)
    prev, ch = None, 0
    for i in range(1, 4000):
        x = i / 4000.0
        v = x * (math.log2(x / f_) + cc) - (1 - x) * (math.log2((1 - x) / (1 - f_)) + cc)
        s = v > 0
        if prev is not None and s != prev:
            ch += 1
        prev = s
    return ch


def category(name):
    n, t = RULES[name]
    dirs = []
    for j in range(n):
        ds = {t[x | (1 << j)] - t[x] for x in range(2**n) if not (x >> j) & 1}
        dirs.append((1 in ds, -1 in ds))
    if any(u and d for u, d in dirs):
        return "non-unate"
    up = any(u for u, d in dirs)
    dn = any(d for u, d in dirs)
    return "mixed" if up and dn else ("monotone" if up else "antimonotone")


def table(name):
    return RULES[name][1]


def nvot(name):
    return RULES[name][0]


def is_sym(name):
    n, t = RULES[name]
    return all(t[x] == t[y] for x in range(2**n) for y in range(2**n) if bin(x).count("1") == bin(y).count("1"))


def pkey(pt):
    return "%s_%s_%s_%s" % (pt[0], pt[1], pt[2], pt[3])


_E = {}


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


def predict(pt):
    m = model(*pt)
    n, cuts = m["n"], m["cuts"]
    keys_a = [((j,), ()) for j in range(n)] + [(tuple(range(n)), ())]
    return m, choose(cuts, keys_a, "sa"), choose(cuts, list(cuts), "sa"), choose(cuts, list(cuts), "max")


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


def autos(name):
    n, t = RULES[name]
    return [pm for pm in permutations(range(n)) if all(t[x] == t[sum(((x >> i) & 1) << pm[i] for i in range(n))] for x in range(2**n))]


def canon(c, name):
    """A class up to the voter relabellings that leave the table unchanged."""
    return min((tuple(sorted(pm[i] for i in c[0])), tuple(sorted(pm[i] for i in c[1]))) for pm in autos(name))


def lab(k):
    return "K{%s}M{%s}" % (",".join(map(str, k[0])), ",".join(map(str, k[1])))


def xs_str(m):
    return "".join(str((m["xs"] >> i) & 1) for i in range(m["n"]))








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


def row(pt):
    d = predict2(pt)
    f = shape(pt)
    g, n = f["g"], f["n"]
    neg = d["full"][1] < 0
    return [pt[0], str(pt[1]), str(pt[2]), str(pt[3]), kind(pt), str(g["sig"]), "yes" if f["gap"] else "no", "".join("+" if g["s"] * g["ds"][(j,)] > 0 else "-" for j in range(n)),
            "yes" if f["inter"] else "no", " ".join(setstr(K) for K in f["fl"]) or "-", str(min(len(K) for K in f["fl"])) if f["fl"] else "-", "yes" if f["set_only"] else "no",
            "neg" if f["fl"] else "pos", " ".join(setstr(K) for K in f["trf"]) or "-", "%.6e" % d["full"][1], "-" if neg else "+"]


HEADER = ["rule", "p", "q", "eta", "kind", "sigma", "F < P1 < theta", "singles toward sigma", "some interaction toward sigma", "voter sets that move the reading toward sigma", "smallest set",
          "set-only", "sign (voter sets)", "triples (A, B, c test)", "Phi_sa", "sign"]


def parse_table():
    rows = {}
    for line in (HERE / "hypotheses.md").read_text(encoding="utf-8").split("\n"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("| ") and len(c) == len(HEADER) and c[0] in RULES:
            rows[(c[0], D(c[1]), D(c[2]), D(c[3]))] = c
    return rows


def close(a, b, rel=1e-6, ab=1e-9):
    return abs(a - b) <= ab + rel * abs(b)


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


# ---------------------------------------------------------------- exact and exhaustive formula checks (no PyPhi)
def pmul(a, b):
    r = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def padd(a, b):
    m = max(len(a), len(b))
    return [(a[i] if i < len(a) else Fraction(0)) + (b[i] if i < len(b) else Fraction(0)) for i in range(m)]


def peval(a, x):
    r = Fraction(0)
    for c in reversed(a):
        r = r * x + c
    return r


def poly_delta(t, n, S):
    tot = [Fraction(0)]
    for y in range(2**n):
        if not t[y]:
            continue
        p, sg = [Fraction(1)], 1
        for i in range(n):
            b = (y >> i) & 1
            if i in S:
                sg *= 1 if b else -1
            else:
                p = pmul(p, [Fraction(0), Fraction(1)] if b else [Fraction(1), Fraction(-1)])
        tot = padd(tot, [x * sg for x in p])
    return tot


def real_roots(poly):
    c = [float(x) for x in poly]
    while c and abs(c[-1]) < 1e-15:
        c.pop()
    if len(c) <= 1:
        return []
    return [float(r.real) for r in np.roots(c[::-1]) if abs(r.imag) < 1e-9 and 1e-9 < r.real < 0.5 - 1e-9]


def exact3():
    """All 256 three-voter tables, both signs s: the eta windows in (0, 1/2) where (a) set-only holds (every single G_j <= 0 and some set of two or more G_K > 0)
    and (b) all-away holds (every single strictly away, every s Delta_S <= 0 for |S| >= 2). Exact rational polynomial signs between the real roots."""
    n = 3
    sets = subsets(n)
    so, aw = {}, {}
    U = [Fraction(1, 2), Fraction(-1)]
    for x in range(256):
        t = tuple((x >> b) & 1 for b in range(8))
        for s in (1, -1):
            d = {S: [c * s for c in poly_delta(t, n, S)] for S in sets}
            A = {j: [-c for c in d[(j,)]] for j in range(n)}
            Bp = {}
            for K in sets:
                if len(K) < 2:
                    continue
                tot = [Fraction(0)]
                for r in range(1, len(K) + 1):
                    for S in combinations(K, r):
                        up = [Fraction(1)]
                        for _ in range(len(S)):
                            up = pmul(up, U)
                        tot = padd(tot, pmul(up, d[S]))
                Bp[K] = tot
            inter = {S: [-c for c in d[S]] for S in sets if len(S) > 1}
            allp = list(A.values()) + list(Bp.values()) + list(inter.values())
            pts = sorted(set([0.0, 0.5] + [r for p in allp for r in real_roots(p)]))
            for a, b in zip(pts, pts[1:]):
                if b - a < 1e-12:
                    continue
                xm = Fraction((a + b) / 2).limit_denominator(10**9)
                if all(peval(A[j], xm) >= 0 for j in A) and any(peval(v, xm) > 0 for v in Bp.values()):
                    so.setdefault((x, s), []).append((a, b))
                if all(peval(A[j], xm) > 0 for j in A) and all(peval(v, xm) >= 0 for v in inter.values()):
                    aw.setdefault((x, s), []).append((a, b))
    def merge(l):
        out = []
        for a, b in sorted(l):
            if out and abs(out[-1][1] - a) < 1e-9:
                out[-1] = (out[-1][0], b)
            else:
                out.append((a, b))
        return out
    return {k: merge(v) for k, v in so.items()}, {k: merge(v) for k, v in aw.items()}


def tbits(x, n=3):
    return "".join(str((x >> b) & 1) for b in range(2**n))


def scan4():
    """All 65536 four-voter tables, both signs, eta = 0.01, 0.02, ..., 0.49 (formulas only): counts of the points where a pair-free, single-free flip needs a triple or all four voters,
    and the check that a flipping triple with no flipping single or pair always has B > 0."""
    n = 4
    sets = subsets(n)
    idx = {S: i for i, S in enumerate(sets)}
    N = 2 ** 16
    tt = ((np.arange(N)[:, None] >> np.arange(16)[None, :]) & 1).astype(np.float64)
    st = dict(points=0, single=0, pair_only=0, triple_only=0, quad_only=0, tri_pairs=0, tri_c_neg=0, tri_B_le0=0, allaway_tables=set())
    for eta in np.arange(0.01, 0.495, 0.01):
        m = np.zeros((16, len(sets)))
        for y in range(16):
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
        for s in (1, -1):
            sD = s * Dm
            G = np.zeros_like(sD)
            for K in sets:
                tot = 0
                for r in range(1, len(K) + 1):
                    for S in combinations(K, r):
                        tot = tot + u ** len(S) * sD[:, idx[S]]
                G[:, idx[K]] = tot
            flip = G > 1e-12
            single = np.stack([flip[:, idx[(j,)]] for j in range(n)], 1).any(1)
            pair = np.stack([flip[:, idx[K]] for K in sets if len(K) == 2], 1).any(1)
            tri = np.stack([flip[:, idx[K]] for K in sets if len(K) == 3], 1).any(1)
            quad = flip[:, idx[(0, 1, 2, 3)]]
            nos = ~single
            st["points"] += N
            st["single"] += int(single.sum())
            st["pair_only"] += int((nos & pair).sum())
            st["triple_only"] += int((nos & ~pair & tri).sum())
            st["quad_only"] += int((nos & ~pair & ~tri & quad).sum())
            for K in sets:
                if len(K) != 3:
                    continue
                sel = nos & ~pair & flip[:, idx[K]]
                st["tri_pairs"] += int(sel.sum())
                Bv = sum(sD[:, idx[S]] for S in combinations(K, 2))
                st["tri_c_neg"] += int((sel & (sD[:, idx[K]] < 0)).sum())
                st["tri_B_le0"] += int((sel & (Bv <= 1e-12)).sum())
            inter = np.stack([sD[:, idx[S]] > 1e-12 for S in sets if len(S) > 1], 1).any(1)
            aa = (np.stack([sD[:, idx[(j,)]] for j in range(n)], 1) < -1e-9).all(1) & ~inter
            for x in np.nonzero(aa)[0]:
                st["allaway_tables"].add((int(x), s))
    st["allaway_tables"] = sorted(st["allaway_tables"])
    return st


def exact_summary():
    so, aw = exact3()
    return {"set_only": sorted((tbits(x), s, [(round(a, 6), round(b, 6)) for a, b in v]) for (x, s), v in so.items()),
            "all_away": sorted((tbits(x), s, [(round(a, 6), round(b, 6)) for a, b in v]) for (x, s), v in aw.items())}


def h4_ok(summ, st):
    r5, r33 = math.sqrt(5), math.sqrt(33)
    wx, wy = ((3 - r5) / 4, 1 / 3), ((7 - r33) / 4, (3 - r5) / 2)
    exp = {"01101000": (-1, wx), "10010111": (1, wx), "10010001": (1, wy), "10000101": (1, wy), "10000011": (1, wy), "01101110": (-1, wy), "01111010": (-1, wy), "01111100": (-1, wy)}
    so, aw = summ["set_only"], summ["all_away"]
    ok = len(so) == 8
    for tb, sg, w in so:
        ok = ok and tb in exp and exp[tb][0] == sg and len(w) == 1 and abs(w[0][0] - exp[tb][1][0]) < 2e-6 and abs(w[0][1] - exp[tb][1][1]) < 2e-6
    ok = ok and [(tb, sg) for tb, sg, w in aw] == [("00000001", -1), ("11111110", 1)] and all(list(w[0]) == [0.0, 0.5] and len(w) == 1 for tb, sg, w in aw)
    ok = ok and (st["triple_only"], st["quad_only"], st["pair_only"], st["tri_pairs"], st["tri_c_neg"], st["tri_B_le0"]) == (7188, 770, 28680, 8552, 8512, 0)
    return ok and st["allaway_tables"] == [(32767, 1), (32768, -1)]


def analyse(pt, d):
    f = shape(pt)
    g, n = f["g"], f["n"]
    pr = predict2(pt)
    fl = f["fl"]
    out = dict(rule=pt[0], group=GROUP[pt[0]], n=n, p=str(pt[1]), q=str(pt[2]), eta=str(pt[3]), kind=kind(pt), null=d["null"], sia_phi=d["sia_phi"], phi_sa=float(pr["full"][1]), sig=g["sig"],
               set_only=f["set_only"], nflip=len(fl), inter=f["inter"], away=f["away"], gap=f["gap"])
    out["h2"] = all(abs(g["direct"][K] - g["expand"][K]) <= D("1e-40") for K in g["direct"]) and all(abs(g["tri"][K][3] - g["direct"][K]) <= D("1e-40") for K in g["tri"])
    if d["null"]:
        return out
    parts = d["parts"]
    best, near, exact = tie_min(parts)
    mtie = parts[best][5]
    out.update(m_tie=mtie, m_exact=parts[exact][5], neg=mtie < -POS, pos=mtie > POS)
    cls = {}
    for x in parts:
        if not x[1]:
            cls[tuple(x[0])] = x[4]
    out["h3"] = all((cls[K] < -1e-9) == (g["direct"][K] > D("1e-9")) for K in g["direct"])
    out["h3_n"] = len(g["direct"])
    meas_single = any(cls[K] < -1e-9 for K in cls if len(K) == 1)
    meas_sets = any(cls[K] < -1e-9 for K in cls if len(K) > 1)
    meas_set_only = out["neg"] and not meas_single and meas_sets
    out["meas_set_only"] = meas_set_only
    if n == 3:
        if f["set_only"]:
            out["h5"] = meas_set_only
        else:
            out["h6"] = not meas_set_only and (out["neg"] == meas_single)
    allk = tuple(range(n))
    out["h7"] = (cls[allk] < -1e-9) == f["gap"] == (g["direct"][allk] > D("1e-9"))
    meas_pair = any(cls[K] < -1e-9 for K in cls if len(K) == 2)
    mt = [K for K in cls if len(K) == 3 and cls[K] < -1e-9]
    if n == 4 and out["neg"] and not meas_single and not meas_pair and mt:
        out["h8"] = all(g["s"] * sum(g["ds"][S] for S in combinations(K, 2)) > D("1e-12") for K in mt) and all(K in f["trf"] for K in mt)
        out["h8_tri_only"] = True
    if not f["inter"]:
        out["h9a"] = out["neg"] == meas_single and out["neg"] == bool(f["singles"])
    if f["away"]:
        out["h9b"] = out["pos"] and all(cls[K] > 1e-9 for K in cls)
    if pt in BLAB:
        out["h10"] = out["h3"] and (out["neg"] == bool(fl))
    out["h11"] = d["eff_state"] == [g["sig"]] + [0] * n and min(x[3] for x in parts) >= -1e-12
    out["sia_eq_min"] = close(d["sia_phi"], mtie)
    out["meas_single"] = meas_single
    return out


def fmt(x):
    return "%+.6e" % x


def run_point(pt):
    return pkey(pt), evaluate(pt)


def score(res):
    nn = [r for r in res if not r["null"]]

    def cnt(k):
        s = [r for r in nn if k in r]
        return (sum(r[k] for r in s), len(s))
    return {"H2": (sum(r["h2"] for r in res), len(res)), "H3": cnt("h3"), "H5": cnt("h5"), "H6": cnt("h6"), "H7": cnt("h7"), "H8": cnt("h8"),
            "H9a": cnt("h9a"), "H9b": cnt("h9b"), "H10": cnt("h10"), "H11": cnt("h11")}


def quick():
    print("pyphi " + version("pyphi"))
    n, bad = check_h1()
    print("predictions equal the hypotheses.md table (%d points): %s" % (n, "PASS" if not bad else "FAIL %s" % bad[:3]))
    ok = not bad
    es = exact_summary()
    so, aw = es["set_only"], es["all_away"]
    print("exact scan of all 256 three-voter tables: %d (table, sign) pairs with a set-only window, %d with an all-away window" % (len(so), len(aw)))
    for tb, s, w in so:
        if tb in (XB, YB, "10010111"):
            print("  set-only %s s=%+d eta in %s" % (tb, s, " ".join("(%.6f, %.6f)" % x for x in w)))
    ok = ok and len(so) == 8 and len(aw) == 2
    for pt in QUICK_POINTS:
        r = analyse(pt, evaluate(pt))
        print("  quick %s p=%s q=%s eta=%s %s sigma %d  voter sets moving the reading: %d  set-only %s  all-cuts min %s  sia %s" % (
            pt[0], pt[1], pt[2], pt[3], r["kind"], r["sig"], r["nflip"], "yes" if r["set_only"] else "no", fmt(r["m_tie"]), fmt(r["sia_phi"])))
        ok = ok and not r["null"] and r["h3"] and r["h7"] and r["h11"]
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
    summ = exact_summary()
    st = scan4()
    h4 = dict(exact3_set_only=summ["set_only"], exact3_all_away=summ["all_away"], scan4={k: v for k, v in st.items()})
    v = {"H1": not bad}
    v["H2"] = sc["H2"][0] == sc["H2"][1]
    v["H3"] = sc["H3"][0] == sc["H3"][1]
    v["H4"] = h4_ok(summ, st)
    v["H5"] = sc["H5"][0] == sc["H5"][1] and sc["H5"][1] > 0
    v["H6"] = sc["H6"][0] == sc["H6"][1]
    v["H7"] = sc["H7"][0] == sc["H7"][1]
    v["H8"] = sc["H8"][0] == sc["H8"][1] and sc["H8"][1] > 0
    v["H9"] = sc["H9a"][0] == sc["H9a"][1] and sc["H9b"][0] == sc["H9b"][1] and sc["H9b"][1] > 0
    v["H10"] = sc["H10"][0] == sc["H10"][1]
    v["H11"] = sc["H11"][0] == sc["H11"][1]
    nn = [r for r in res if not r["null"]]
    print("H1: predictions equal the table at %d/%d points" % (n1 - len(bad), n1))
    print("points %d, null %d, negative %d, positive %d; set-only %d (n = 3: %d, n = 4: %d); all-away points %d" % (len(res), len(res) - len(nn), sum(r["neg"] for r in nn), sum(r["pos"] for r in nn),
          sum(r["set_only"] for r in nn), sum(r["set_only"] for r in nn if r["n"] == 3), sum(r["set_only"] for r in nn if r["n"] == 4), sum(r["away"] for r in nn)))
    print("exact three-voter scan, set-only windows: " + json.dumps(summ["set_only"]))
    print("exact three-voter scan, all-away windows: " + json.dumps(summ["all_away"]))
    print("four-voter formula scan: " + json.dumps(st))
    print("")
    print("| rule | group | p | q | eta | kind | sigma | F<P1<theta | smallest set | set-only | Phi_sa | all-cuts min | sia |")
    print("|---|---|---:|---:|---:|---|---:|---|---:|---|---:|---:|---:|")
    for r in res:
        print("| %s | %s | %s | %s | %s | %s | %d | %s | %s | %s | %s | %s | %s |" % (r["rule"], r["group"], r["p"], r["q"], r["eta"], r["kind"], r["sig"], "yes" if r["gap"] else "no",
              r["nflip"] and "set" or "-", "yes" if r["set_only"] else "no", fmt(r["phi_sa"]), fmt(r["m_tie"]), fmt(r["sia_phi"])))
    print("")
    print("scores: " + json.dumps(sc))
    print("verdicts: " + ", ".join("%s %s" % (k, "SUPPORTED" if x else "REFUTED") for k, x in v.items()))
    print("tally: %d of %d supported" % (sum(v.values()), len(v)))
    fails = {k: [(r["rule"], r["p"], r["q"], r["eta"]) for r in nn if r.get(k) is False] for k in ("h3", "h5", "h6", "h7", "h8", "h9a", "h9b", "h10", "h11")}
    fails["h2"] = [(r["rule"], r["p"], r["q"], r["eta"]) for r in res if not r["h2"]]
    fails["sia_not_min"] = [(r["rule"], r["p"], r["q"], r["eta"], r["sia_phi"], r["m_tie"]) for r in nn if not r["sia_eq_min"]]
    print("failures: " + json.dumps({k: (len(x), x[:6]) for k, x in fails.items()}))
    (HERE / "results").mkdir(parents=True, exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(scores=sc, verdicts=v, points=res, failures=fails, h1_bad=bad, formula=h4), separators=(",", ":"), default=str))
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
        print(json.dumps(exact_summary()))
        print(json.dumps(scan4()))
        sys.exit(0)
    sys.exit(quick() if a.quick else compute(a.jobs) if a.compute else table_md() if a.table else 2)
