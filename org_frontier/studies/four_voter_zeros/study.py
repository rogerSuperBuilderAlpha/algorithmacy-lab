"""four_voter_zeros: an exact scan of all 65,536 four-voter labellings for the two kinds of exact zero found in #1550.

Model as in #1517-#1550: hub S (node 0) reads n = 4 voters through table t with input noise eta; voters copy S, flipped with probability q; S's output is flipped with probability p; state 0...0.
Per cut class (K, empty) PyPhi gives a cause value phi_c and an effect value phi_e; the cut's value is min(phi_c, phi_e).
Effect side: phi_e < 0 iff G_K > 0 and phi_e = 0 iff G_K = 0, with G_K = s (T_K(0) - T(0)) (#1547, #1550).
Cause side: the cause state is the hub at 0 and the voters at xs = the lowest-numbered state minimising T(x); phi_c = 0 iff averaging x_K at xs leaves T unchanged (a "flat" set; a flat set exists iff a flat single voter exists).
Phi = 0 is possible iff no gain is positive and (some gain is exactly 0 or some set is flat).
--quick checks the prediction table, the exact scan and three PyPhi points; --compute --jobs 2 evaluates every point and scores H1-H7; --table prints the prediction table; --formulas prints the scan.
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
ZERO = D("1e-40")
_E = {}


def pc(x):
    return bin(x).count("1")


def kname(n, b):
    return "R%d_%s" % (n, b)


# One labelled representative per class (under voter relabelling) with a possible zero, and the (eta = k/100, sigma sign s) pairs tested for it.
SPEC = (
    ("1101100000000000", ((1, 1), (25, 1), (49, 1),)),
    ("1000000100000000", ((1, 1), (25, 1), (49, 1),)),
    ("1011110100000000", ((1, 1), (25, 1), (49, 1),)),
    ("0110100010000000", ((25, 1),)),
    ("1111010010000000", ((1, 1), (25, 1), (49, 1),)),
    ("1110100110000000", ((25, 1),)),
    ("0001010110000000", ((1, -1), (13, -1), (25, -1),)),
    ("1011010110000000", ((1, 1), (25, 1), (49, 1),)),
    ("0101011110000000", ((1, -1), (11, -1), (21, -1),)),
    ("1001010001000000", ((25, 1),)),
    ("0001011001000000", ((25, -1),)),
    ("0000000101000000", ((1, -1), (25, -1), (49, -1),)),
    ("1010000101000000", ((1, 1), (25, 1), (49, 1),)),
    ("1011100101000000", ((1, 1), (25, 1), (49, 1),)),
    ("1110001101000000", ((1, 1), (25, 1), (49, 1),)),
    ("1001011011000000", ((25, 1),)),
    ("1011000111000000", ((1, 1), (25, 1), (49, 1),)),
    ("1010001111000000", ((1, 1), (25, 1), (49, 1),)),
    ("0001101111000000", ((1, -1), (15, -1), (29, -1),)),
    ("0001111001100000", ((25, -1),)),
    ("1001111001100000", ((40, 1),)),
    ("1110000101100000", ((1, 1), (25, 1), (49, 1),)),
    ("0000100101100000", ((1, -1), (25, -1), (49, -1),)),
    ("1100100101100000", ((1, 1), (25, 1), (49, 1),)),
    ("1001010101100000", ((25, 1),)),
    ("0001100111100000", ((1, -1), (15, -1), (29, -1),)),
    ("1001000100010000", ((25, 1),)),
    ("1000010100010000", ((1, 1), (16, 1), (30, 1),)),
    ("1110100110010000", ((40, 1),)),
    ("1000011110010000", ((1, 1), (25, 1), (49, 1),)),
    ("0000011111010000", ((1, -1), (25, -1), (49, -1),)),
    ("1000000100011000", ((1, 1), (25, 1), (49, 1),)),
    ("0000010100011000", ((1, -1), (25, -1), (49, -1),)),
    ("1010010100011000", ((1, 1), (25, 1), (49, 1),)),
    ("0001010110011000", ((1, -1), (25, -1), (49, -1),)),
    ("0000011110011000", ((1, -1), (25, -1), (49, -1),)),
    ("0100001101011000", ((1, -1), (25, -1), (49, -1),)),
    ("0000101101011000", ((1, -1), (25, -1), (49, -1),)),
    ("1110000100010100", ((25, 1),)),
    ("1110100100010100", ((40, 1),)),
    ("1001001100010100", ((1, 1), (12, 1), (22, 1),)),
    ("1000001101010100", ((1, 1), (14, 1), (27, 1),)),
    ("1111100000000001", ((1, 1), (25, 1), (49, 1),)),
    ("1001100110000001", ((1, 1), (25, 1), (49, 1),)),
    ("1010100101000001", ((1, 1), (25, 1), (49, 1),)),
    ("1001001101000001", ((25, 1),)),
    ("0001011101000001", ((25, -1),)),
    ("1010000111000001", ((1, 1), (25, 1), (49, 1),)),
    ("0100011001100001", ((25, -1),)),
    ("1001000101100001", ((25, 1),)),
    ("0001011101100001", ((40, -1),)),
    ("0000010100010001", ((1, -1), (25, -1), (49, -1),)),
    ("1000010110010001", ((1, 1), (20, 1), (38, 1),)),
    ("0001010110010001", ((1, -1), (25, -1), (49, -1),)),
    ("0000101101010001", ((1, -1), (25, -1), (49, -1),)),
    ("1000000101101001", ((25, 1),)),
    ("0101000100011001", ((1, -1), (25, -1), (49, -1),)),
    ("0010010100011001", ((1, -1), (25, -1), (49, -1),)),
    ("1001000100010101", ((1, 1), (12, 1), (23, 1),)),
    ("0001001100010101", ((1, -1), (25, -1), (49, -1),)),
    ("0100000100010111", ((25, -1),)),
    ("0110000100010111", ((40, -1),)),)
RULES = {}
LABEL = {}
for _b, _ in SPEC:
    RULES[kname(4, _b)] = (4, tuple(int(c) for c in _b))
    LABEL[kname(4, _b)] = _b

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


CELLS = (("0.05", "0.3"), ("0.2", "0.12"), ("0.33", "0.36"), ("0.02", "0.46"), ("0.1", "0.05"), ("0.4", "0.2"))


def cells_for(name, e, s):
    """The first two (p, q) cells where the hub's effect state is sigma = (s == +1); padded with the first cells if fewer than two qualify."""
    ok = [c for c in CELLS if sigma_pred((name, D(c[0]), D(c[1]), e)) == (1 if s == 1 else 0)]
    return (ok + [c for c in CELLS if c not in ok])[:2]


def points():
    pts = []
    for b, ch in SPEC:
        name = kname(4, b)
        for k, s in ch:
            e = D(k) / 100
            for p, q in cells_for(name, e, s):
                if (name, D(p), D(q), e) not in pts:
                    pts.append((name, D(p), D(q), e))
    return pts


# ---------------------------------------------------------------- the two sides
def cause_info(name, p, e):
    t, n = table(name), nvot(name)
    T = tfun(t, n, e, p)
    mn = min(T.values())
    xs = min(x for x in T if T[x] - mn < ZERO)
    flat = [K for K in all_k(n) if abs(avg_k(T, K, xs) - T[xs]) < ZERO]
    return xs, flat


def effect_zero(g):
    return [K for K in g["direct"] if abs(g["direct"][K]) < ZERO]


def predicted(pt):
    g = shape(pt)["g"]
    if any(v > D("1e-9") for v in g["direct"].values()):
        return "neg"
    if effect_zero(g) or cause_info(pt[0], pt[1], pt[3])[1]:
        return "zero"
    return "pos"


def setnames(ks):
    return " ".join(setstr(K) for K in ks) or "-"


HEADER = ["rule", "p", "q", "eta", "sigma", "sets with zero effect gain", "sets with zero cause gain", "predicted"]


def row(pt):
    g = shape(pt)["g"]
    return [pt[0], str(pt[1]), str(pt[2]), str(pt[3]), str(g["sig"]), setnames(effect_zero(g)), setnames(cause_info(pt[0], pt[1], pt[3])[1]), predicted(pt)]


def parse_table():
    rows = {}
    for line in (HERE / "hypotheses.md").read_text(encoding="utf-8").split("\n"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("| ") and len(c) == len(HEADER) and c[0] in RULES:
            rows[(c[0], D(c[1]), D(c[2]), D(c[3]))] = c
    return rows


def check_h1():
    tab = parse_table()
    pts = points()
    bad = [pkey(pt) for pt in pts if tab.get(pt) != row(pt)]
    return len(pts), bad


QUICK_POINTS = None


def quick_points():
    pts = points()
    zs = [pt for pt in pts if predicted(pt) == "zero"]
    ngs = [pt for pt in pts if predicted(pt) != "zero"]
    return [zs[0], zs[len(zs) // 2], zs[-1], ngs[0]]


# ---------------------------------------------------------------- the exact scan (integers, no PyPhi)

# ---------------------------------------------------------------- the exact scan of all 65,536 four-voter labellings (integers, no rounding)
PERMS4 = list(permutations(range(4)))


def scan4():
    """All 65,536 labelled four-voter tables; those with f < 1/2 and no dummy voter (25,988). For eta = k/100, k = 1..49, with exact integer arithmetic (probabilities scaled by 100^4):
    cause[k]: some voter j with T(xs xor e_j) = min T, xs the lowest-numbered minimiser (a flat set exists iff a flat single voter exists);
    noPos[s][k]: no voter set has a positive signed gain s (psi(1/2 on K) - psi(eta..eta));  effz[s][k]: the largest signed gain is exactly 0;
    cand[s][k] = noPos & (effz | cause): Phi = 0 is possible if sigma = (s = +1)."""
    n, M = 4, 16
    N = 2**M
    tt = ((np.arange(N, dtype=np.int64)[:, None] >> np.arange(M)[None, :]) & 1).astype(np.int64)
    up = np.zeros((N, n), bool)
    dn = np.zeros((N, n), bool)
    for j in range(n):
        for x in range(M):
            if not (x >> j) & 1:
                d = tt[:, x | (1 << j)] - tt[:, x]
                up[:, j] |= d > 0
                dn[:, j] |= d < 0
    sel = (up | dn).all(1) & (tt.sum(1) * 2 < M)
    T = tt[np.nonzero(sel)[0]]
    ns = len(T)
    subs = [K for r in range(1, n + 1) for K in combinations(range(n), r)]

    def wvec(th):
        w = np.ones(M, dtype=np.int64)
        for y in range(M):
            r = 1
            for i in range(n):
                r *= th[i][(y >> i) & 1]
            w[y] = r
        return w

    cause = np.zeros((ns, 49), bool)
    noPos = {1: np.zeros((ns, 49), bool), -1: np.zeros((ns, 49), bool)}
    effz = {1: np.zeros((ns, 49), bool), -1: np.zeros((ns, 49), bool)}
    for k in range(1, 50):
        Wx = np.stack([wvec([(k, 100 - k) if (x >> i) & 1 else (100 - k, k) for i in range(n)]) for x in range(M)], 1)
        tau = T @ Wx
        mn = tau.min(1)
        xs = (tau == mn[:, None]).argmax(1)
        fl = np.zeros(ns, bool)
        for j in range(n):
            fl |= tau[np.arange(ns), xs ^ (1 << j)] == mn
        cause[:, k - 1] = fl
        p0 = T @ wvec([(100 - k, k)] * n)
        G = np.stack([T @ wvec([(50, 50) if i in K else (100 - k, k) for i in range(n)]) - p0 for K in subs], 1)
        for s in (1, -1):
            mx = (s * G).max(1)
            noPos[s][:, k - 1] = mx <= 0
            effz[s][:, k - 1] = mx == 0
    cand = {s: noPos[s] & (effz[s] | cause) for s in (1, -1)}
    pw = (1 << np.arange(M)).astype(np.int64)
    pm = []
    for pr in PERMS4:
        mp = np.array([sum(1 << pr[i] for i in range(n) if (x >> i) & 1) for x in range(M)])
        pm.append(T[:, mp] @ pw)
    canon = np.min(np.stack(pm, 1), 1)
    anyc = cause.any(1) | effz[1].any(1) | effz[-1].any(1)
    anycand = cand[1].any(1) | cand[-1].any(1)
    return dict(T=T, ns=ns, cause=cause, noPos=noPos, effz=effz, cand=cand, canon=canon, anyc=anyc, anycand=anycand)


def bitstr(v):
    return "".join(str(int(b)) for b in v)


def class_rows(sc):
    """One row per class (under voter relabelling) with a possible zero (cand): canonical table, labellings, f, side, eta counts, label-independence."""
    T, canon = sc["T"], sc["canon"]
    rows = []
    for c in sorted(set(canon[sc["anycand"]].tolist())):
        ii = np.nonzero(canon == c)[0]
        rep = ii[T[ii].tolist().index(max(T[ii].tolist()))] if False else ii[0]
        etas = {}
        for s in (1, -1):
            sets = {tuple(np.nonzero(sc["cand"][s][i])[0] + 1) for i in ii}
            etas[s] = (sorted(sets)[0] if len(sets) == 1 else None)
        csets = {tuple(np.nonzero(sc["cause"][i])[0] + 1) for i in ii}
        esets = {tuple(np.nonzero(sc["effz"][1][i] | sc["effz"][-1][i])[0] + 1) for i in ii}
        rows.append(dict(canon=int(c), rep=bitstr(T[rep_index(T, ii, c)]), n=int(len(ii)), f=int(T[ii[0]].sum()), cause=bool(sc["cause"][ii].any()), eff=bool(sc["effz"][1][ii].any() or sc["effz"][-1][ii].any()),
                         ncand={s: int(sc["cand"][s][ii].any(0).sum()) for s in (1, -1)}, same=bool(len(csets) == 1 and len({tuple(np.nonzero(sc["cand"][1][i])[0]) for i in ii}) == 1 and len({tuple(np.nonzero(sc["cand"][-1][i])[0]) for i in ii}) == 1)))
    return rows


def rep_index(T, ii, c):
    pw = 1 << np.arange(16)
    vals = T[ii] @ pw
    return ii[int(np.argmin(np.where(vals == c, 0, 1)))]


def part_formulas():
    sc = scan4()
    rows = class_rows(sc)
    n_sel = sc["ns"]
    ok_sel = n_sel == 25988
    ok_spec = sorted(r["rep"] for r in rows) == sorted(b for b, _ in SPEC)
    ok_same = all(r["same"] for r in rows)
    cs = {(r["cause"], r["eff"]) for r in rows}
    cnt = {k: sum(1 for r in rows if (r["cause"], r["eff"]) == k) for k in cs}
    nums = dict(n_sel=n_sel, cause_any=int(sc["cause"].any(1).sum()), cause_all=int(sc["cause"].all(1).sum()),
                eff1=int(sc["effz"][1].any(1).sum()), effm1=int(sc["effz"][-1].any(1).sum()), cand1=int(sc["cand"][1].any(1).sum()), candm1=int(sc["cand"][-1].any(1).sum()),
                lab=int(sc["anycand"].sum()), cls=len(rows), classes_any=len(set(sc["canon"][sc["anyc"]].tolist())), both=cnt.get((True, True), 0), eff_only=cnt.get((False, True), 0), cause_only=cnt.get((True, False), 0))
    return dict(nums=nums, ok_sel=ok_sel, ok_spec=ok_spec, ok_same=ok_same, ok=bool(ok_sel and ok_spec and ok_same))


def formula_lines(a):
    m = a["nums"]
    return ["exact scan, all 65536 labelled four-voter tables: %d have f < 1/2 and no dummy voter (25988 expected: %s); eta = k/100, k = 1..49; integer arithmetic" % (m["n_sel"], a["ok_sel"]),
            "a flat cause-side voter set exists for %d tables (at every eta for %d); the largest signed gain is exactly 0 for %d tables with sigma = 1 and %d with sigma = 0" % (m["cause_any"], m["cause_all"], m["eff1"], m["effm1"]),
            "Phi = 0 is possible (no positive gain, and a zero gain or a flat set) for %d labelled tables (%d with sigma = 1, %d with sigma = 0), in %d classes under voter relabelling: %d with both kinds of tie, %d effect side only, %d cause side only; same at every labelling of a class: %s; the class list equals the tested list: %s" % (
                m["lab"], m["cand1"], m["candm1"], m["cls"], m["both"], m["eff_only"], m["cause_only"], a["ok_same"], a["ok_spec"])]


# ---------------------------------------------------------------- PyPhi analysis
def bits(x, n):
    return [(x >> i) & 1 for i in range(n)]


def analyse(pt, d):
    name = pt[0]
    n = nvot(name)
    g = shape(pt)["g"]
    xs, flat = cause_info(name, pt[1], pt[3])
    pred = predicted(pt)
    out = dict(rule=name, label=LABEL[name], n=n, p=str(pt[1]), q=str(pt[2]), eta=str(pt[3]), null=d["null"], sia_phi=d["sia_phi"], sig=g["sig"], pred=pred, nflat=len(flat), nez=len(effect_zero(g)))
    out["h3"] = d["cause_state"] == [0] + bits(xs, n)
    out["h7"] = d["eff_state"] == [g["sig"]] + [0] * n
    if d["null"]:
        return out
    parts = d["parts"]
    out["h7"] = out["h7"] and min(x[3] for x in parts) >= -1e-12
    best, near, exact = tie_min(parts)
    mtie = parts[best][5]
    out["m_tie"] = mtie
    out["meas"] = "neg" if mtie < -POS else "pos" if mtie > POS else "zero"
    out["h4"] = out["meas"] == pred
    cls = {}
    other_low = 0
    for x in parts:
        if not x[1]:
            cls[tuple(x[0])] = (x[3], x[4])
        elif x[5] <= 1e-12:
            other_low += 1
    flatset = set(flat)
    out["h2c"] = all((abs(cls[K][0]) < 1e-12) == (K in flatset) and cls[K][0] > -1e-12 for K in g["direct"])
    out["h2e"] = all((cls[K][1] < -1e-9) == (g["direct"][K] > D("1e-9")) and (abs(cls[K][1]) < 1e-12) == (abs(g["direct"][K]) < ZERO) for K in g["direct"])
    out["h2m"] = all(abs(x[5] - min(x[3], x[4])) < 1e-12 for x in parts)
    out["h2o"] = other_low == 0 or mtie < -POS
    out["h2"] = out["h2c"] and out["h2e"] and out["h2m"] and out["h2o"]
    out["sia_eq_min"] = close(d["sia_phi"], mtie)
    return out


def run_point(pt):
    return pkey(pt), evaluate(pt)


def score(res):
    nn = [r for r in res if not r["null"]]

    def cnt(k):
        return (sum(r[k] for r in nn), len(nn))
    return {"H2": cnt("h2"), "H3": (sum(r["h3"] for r in res), len(res)), "H4": cnt("h4"), "H7": (sum(r["h7"] for r in res), len(res))}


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
    print("  scan check H5 %s" % ("PASS" if a["ok"] else "FAIL"))
    ok = ok and a["ok"]
    for pt in quick_points():
        r = analyse(pt, evaluate(pt))
        print("  quick %s p=%s q=%s eta=%s sigma %d  predicted %s  sets with zero effect gain %d  flat cause sets %d  all-cuts min %s  sia %s" % (
            r["label"], pt[1], pt[2], pt[3], r["sig"], r["pred"], r["nez"], r["nflat"], fmt(r["m_tie"]), fmt(r["sia_phi"])))
        ok = ok and not r["null"] and r["h2"] and r["h3"] and r["h4"] and r["h7"]
    print("QUICK OK" if ok else "QUICK FAILED")
    return 0 if ok else 1


def compute(jobs):
    import collections
    print("pyphi " + version("pyphi"))
    pts = points()
    with Pool(jobs) as pool:
        for _ in pool.imap_unordered(run_point, pts):
            pass
    n1, bad = check_h1()
    res = [analyse(pt, evaluate(pt)) for pt in pts]
    sc = score(res)
    a = part_formulas()
    nn = [r for r in res if not r["null"]]
    zc = collections.Counter(r["rule"] for r in nn if r["meas"] == "zero")
    pzc = collections.Counter(r["rule"] for r in nn if r["pred"] == "zero")
    h6 = all(zc[r] >= 1 for r in RULES) and zc == pzc
    v = {"H1": not bad, "H2": sc["H2"][0] == sc["H2"][1], "H3": sc["H3"][0] == sc["H3"][1], "H4": sc["H4"][0] == sc["H4"][1], "H5": a["ok"], "H6": bool(h6), "H7": sc["H7"][0] == sc["H7"][1]}
    z = [r for r in nn if r["meas"] == "zero"]
    print("H1: predictions equal the table at %d/%d points" % (n1 - len(bad), n1))
    print("points %d, null %d, negative %d, positive %d, zero %d" % (len(res), len(res) - len(nn), sum(r["meas"] == "neg" for r in nn), sum(r["meas"] == "pos" for r in nn), len(z)))
    for ln in formula_lines(a):
        print(ln)
    print("classes with at least one measured zero point: %d of %d; predicted zero points %d, measured zero points %d, same per class: %s" % (sum(1 for r in RULES if zc[r] >= 1), len(RULES), sum(pzc.values()), sum(zc.values()), zc == pzc))
    print("zero points by tie: both sides %d, effect side only %d, cause side only %d" % (
        sum(1 for r in z if r["nez"] and r["nflat"]), sum(1 for r in z if r["nez"] and not r["nflat"]), sum(1 for r in z if not r["nez"] and r["nflat"])))
    print("sia vs the true minimum (all-cuts min, ties to the larger Phi): equal at %d of %d points; differs at %d, all with negative Phi: %s; sia above the minimum at %d, below at %d" % (
        sum(r["sia_eq_min"] for r in nn), len(nn), sum(not r["sia_eq_min"] for r in nn), all(r["meas"] == "neg" for r in nn if not r["sia_eq_min"]),
        sum(1 for r in nn if not r["sia_eq_min"] and r["sia_phi"] > r["m_tie"]), sum(1 for r in nn if not r["sia_eq_min"] and r["sia_phi"] < r["m_tie"])))
    print("")
    print("| rule | p | q | eta | sigma | predicted | measured | Phi (all-cuts min) | sia |")
    print("|---|---:|---:|---:|---:|---|---|---:|---:|")
    for r in res:
        print("| %s | %s | %s | %s | %d | %s | %s | %s | %s |" % (r["label"], r["p"], r["q"], r["eta"], r["sig"], r["pred"], r["meas"], fmt(r["m_tie"]), fmt(r["sia_phi"])))
    print("")
    print("scores: " + json.dumps(sc))
    print("verdicts: " + ", ".join("%s %s" % (k, "SUPPORTED" if x else "REFUTED") for k, x in v.items()))
    print("tally: %d of %d supported" % (sum(v.values()), len(v)))
    fails = {k: [(r["label"], r["p"], r["q"], r["eta"]) for r in nn if r.get(k) is False] for k in ("h2", "h2c", "h2e", "h2m", "h2o", "h4")}
    fails["h3"] = [(r["label"], r["p"], r["q"], r["eta"]) for r in res if not r["h3"]]
    fails["h7"] = [(r["label"], r["p"], r["q"], r["eta"]) for r in res if not r["h7"]]
    print("failures: " + json.dumps({k: (len(x), x[:6]) for k, x in fails.items()}))
    (HERE / "results").mkdir(parents=True, exist_ok=True)
    slim = [{k: r[k] for k in ("label", "p", "q", "eta", "sig", "pred", "meas", "m_tie", "sia_phi", "sia_eq_min", "h2", "h3", "h4") if k in r} for r in res]
    (HERE / "results" / "results.json").write_text(json.dumps(dict(scores=sc, verdicts=v, points=slim, failures=fails, h1_bad=bad), separators=(",", ":"), default=str))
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
