"""all_away: only AND (and its complement) has every single voter and every interaction pointing away from sigma, for every number of voters; tested with five voters.

Model as in #1517-#1538: hub S (node 0) reads n voters through table t with input noise eta; voters copy S, flipped with probability q; S's output is flipped with probability p; state 0...0.
Delta_S is the multilinear derivative of the table at (eta, ..., eta); all-away means s Delta_j < 0 for every voter and s Delta_S <= 0 for every set of two or more voters. Predictions in hypotheses.md;
--quick checks the prediction table and three PyPhi points; --compute --jobs 2 evaluates every point (sia and every SET_UNI/BI partition) and scores H1-H8; --formulas runs the formula checks of the theorem.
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
    (5, "00000000000000000000000000000001", "AND"),
    (5, "00000000000000010000000100010111", "K4"),
    (5, "10000000000000000000000000000001", "UNAN"),
    (5, "01000000000000000000000000000001", "AND+1"),
    (5, "00010000000000000000000000000001", "AND+2"),
    (5, "00000001000000000000000000000001", "AND+3"),
    (5, "00000000000000000000000000010101", "ANDOR"),
)
RULES = {kname(n, b): (n, tuple(int(c) for c in b)) for n, b, g in _PICK}
GROUP = {kname(n, b): g for n, b, g in _PICK}
CELLS = ((D("0.05"), D("0.3")), (D("0.2"), D("0.12")), (D("0.33"), D("0.36")))
ETAS = (D("0.05"), D("0.15"), D("0.25"), D("0.35"), D("0.45"))
QUICK_POINTS = (("R5_00000000000000000000000000000001", D("0.2"), D("0.12"), D("0.25")), ("R5_10000000000000000000000000000001", D("0.05"), D("0.3"), D("0.35")), ("R5_00000000000000010000000100010111", D("0.33"), D("0.36"), D("0.25")))
BLAB = {}


def points():
    return [(r, p, q, e) for r in RULES for (p, q) in CELLS for e in ETAS]


def kind(pt):
    return "grid"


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



# ---------------------------------------------------------------- the theorem, checked by formulas (no PyPhi)
def m_int(n, k, den=40):
    """Integer matrix whose product with a table gives Delta_S at eta = k/den, each column scaled by den^(n-|S|) (positive, so signs are exact)."""
    sets = subsets(n)
    m = np.zeros((2**n, len(sets)), dtype=np.int64)
    for y in range(2**n):
        for si, S in enumerate(sets):
            w, sg = 1, 1
            for i in range(n):
                b = (y >> i) & 1
                if i in S:
                    sg *= 1 if b else -1
                else:
                    w *= k if b else den - k
            m[y, si] = sg * w
    return m, sets


def all_away(tt, n, k):
    """Rows of tt that are all-away at eta = k/40: s = -1 (every Delta_S >= 0, every Delta_j > 0) and s = +1 (every Delta_S <= 0, every Delta_j < 0)."""
    m, sets = m_int(n, k)
    dd = tt @ m
    single = [i for i, S in enumerate(sets) if len(S) == 1]
    neg = (dd >= 0).all(1) & (dd[:, single] > 0).all(1)
    pos = (dd <= 0).all(1) & (dd[:, single] < 0).all(1)
    return np.nonzero(neg)[0], np.nonzero(pos)[0]


def rowbits(r):
    return "".join(str(int(v)) for v in r)


def theorem_scan():
    out = {}
    for n in (1, 2, 3, 4):
        L = 2**n
        tt = (np.arange(2**L, dtype=np.int64)[:, None] >> np.arange(L)[None, :]) & 1
        res = set()
        for k in range(1, 21):
            a, b = all_away(tt, n, k)
            res.add(json.dumps([sorted(rowbits(tt[i]) for i in a), sorted(rowbits(tt[i]) for i in b)]))
        out["n%d_eta_le_half" % n] = sorted(res)
    L = 4
    tt = (np.arange(16, dtype=np.int64)[:, None] >> np.arange(L)[None, :]) & 1
    res = set()
    for k in range(21, 40):
        a, b = all_away(tt, 2, k)
        res.add(json.dumps([sorted(rowbits(tt[i]) for i in a), sorted(rowbits(tt[i]) for i in b)]))
    out["n2_eta_gt_half"] = sorted(res)
    n = 5
    rng = np.random.default_rng(20261260)
    rand = rng.integers(0, 2, size=(200000, 32), dtype=np.int64)
    andv = np.zeros(32, dtype=np.int64)
    andv[31] = 1
    near = [andv.copy()]
    for i in range(32):
        v = andv.copy()
        v[i] ^= 1
        near.append(v)
    for i, j in combinations(range(32), 2):
        v = andv.copy()
        v[i] ^= 1
        v[j] ^= 1
        near.append(v)
    struct = [np.array([int(c) for c in RULES[r][1]], dtype=np.int64) for r in RULES]
    tt5 = np.vstack([rand, np.array(near), np.array(struct), 1 - np.array(near), 1 - np.array(struct)])
    found = set()
    for k in range(1, 21):
        a, b = all_away(tt5, n, k)
        found |= {(rowbits(tt5[i]), -1) for i in a} | {(rowbits(tt5[i]), 1) for i in b}
    out["n5_rows"] = int(tt5.shape[0])
    out["n5_found"] = sorted(found)
    return out


def theorem_ok(sc):
    ok = True
    for n in (1, 2, 3, 4):
        a, b = "0" * (2**n - 1) + "1", "1" * (2**n - 1) + "0"
        ok = ok and sc["n%d_eta_le_half" % n] == [json.dumps([[a], [b]])]
    ok = ok and sc["n2_eta_gt_half"] == [json.dumps([["0001", "1001"], ["0110", "1110"]])]
    return ok and sc["n5_found"] == [("0" * 31 + "1", -1), ("1" * 31 + "0", 1)]


def taylor_ok(name, e):
    """t(y) = sum over S (including the empty set) of Delta_S * prod over i in S of (y_i - eta), at every vertex y (exact decimals)."""
    t, n = table(name), nvot(name)
    ds = {S: delta_s(name, e, S) for S in subsets(n)}
    ds[()] = delta_s(name, e, ())
    for y in range(2**n):
        v = D(0)
        for S, d in ds.items():
            pr = D(1)
            for i in S:
                pr *= ((y >> i) & 1) - e
            v += d * pr
        if v != t[y]:
            return False
    return True


def analyse(pt, d):
    f = shape(pt)
    g, n = f["g"], f["n"]
    pr = predict2(pt)
    out = dict(rule=pt[0], group=GROUP[pt[0]], n=n, p=str(pt[1]), q=str(pt[2]), eta=str(pt[3]), null=d["null"], sia_phi=d["sia_phi"], phi_sa=float(pr["full"][1]), sig=g["sig"],
               set_only=f["set_only"], nflip=len(f["fl"]), inter=f["inter"], away=f["away"], gap=f["gap"])
    out["h2"] = all(abs(g["direct"][K] - g["expand"][K]) <= D("1e-40") for K in g["direct"]) and taylor_ok(pt[0], pt[3])
    if d["null"]:
        return out
    parts = d["parts"]
    best, near, exact = tie_min(parts)
    mtie = parts[best][5]
    out.update(m_tie=mtie, neg=mtie < -POS, pos=mtie > POS)
    cls = {}
    for x in parts:
        if not x[1]:
            cls[tuple(x[0])] = x[4]
    out["h3"] = all((cls[K] < -1e-9) == (g["direct"][K] > D("1e-9")) for K in g["direct"])
    out["h3_n"] = len(g["direct"])
    meas_single = any(cls[K] < -1e-9 for K in cls if len(K) == 1)
    out["meas_set_only"] = out["neg"] and not meas_single and any(cls[K] < -1e-9 for K in cls if len(K) > 1)
    if GROUP[pt[0]] == "AND":
        out["h5"] = f["away"] and out["pos"] and all(cls[K] > 1e-9 for K in cls) and g["sig"] == 0 and d["eff_state"][0] == 0
        out["min_class"] = min(cls.values())
    else:
        h6 = not f["away"]
        if not f["inter"]:
            h6 = h6 and out["neg"] == meas_single
        out["h6"] = h6
    allk = tuple(range(n))
    out["h7"] = (cls[allk] < -1e-9) == f["gap"] == (g["direct"][allk] > D("1e-9"))
    out["h8"] = d["eff_state"] == [g["sig"]] + [0] * n and min(x[3] for x in parts) >= -1e-12
    out["sia_eq_min"] = close(d["sia_phi"], mtie)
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
    return {"H2": (sum(r["h2"] for r in res), len(res)), "H3": cnt("h3"), "H5": cnt("h5"), "H6": cnt("h6"), "H7": cnt("h7"), "H8": cnt("h8")}


def quick():
    print("pyphi " + version("pyphi"))
    n, bad = check_h1()
    print("predictions equal the hypotheses.md table (%d points): %s" % (n, "PASS" if not bad else "FAIL %s" % bad[:3]))
    ok = not bad
    for pt in QUICK_POINTS:
        r = analyse(pt, evaluate(pt))
        print("  quick %s p=%s q=%s eta=%s sigma %d  all-away %s  voter sets moving the reading: %d  all-cuts min %s  sia %s" % (
            pt[0], pt[1], pt[2], pt[3], r["sig"], "yes" if r["away"] else "no", r["nflip"], fmt(r["m_tie"]), fmt(r["sia_phi"])))
        ok = ok and not r["null"] and r["h3"] and r["h7"] and r["h8"] and r["h2"]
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
    th = theorem_scan()
    v = {"H1": not bad}
    v["H2"] = sc["H2"][0] == sc["H2"][1]
    v["H3"] = sc["H3"][0] == sc["H3"][1]
    v["H4"] = theorem_ok(th)
    for k in ("H5", "H6", "H7", "H8"):
        v[k] = sc[k][0] == sc[k][1] and sc[k][1] > 0
    nn = [r for r in res if not r["null"]]
    print("H1: predictions equal the table at %d/%d points" % (n1 - len(bad), n1))
    print("points %d, null %d, negative %d, positive %d; all-away %d; set-only %d (measured %d); no interaction toward sigma %d" % (len(res), len(res) - len(nn), sum(r["neg"] for r in nn),
          sum(r["pos"] for r in nn), sum(r["away"] for r in nn), sum(r["set_only"] for r in nn), sum(r["meas_set_only"] for r in nn), sum(not r["inter"] for r in nn)))
    print("formula scan: " + json.dumps(th))
    print("")
    print("| rule | group | p | q | eta | sigma | all-away | F<P1<theta | voter sets moving the reading | set-only | Phi_sa | all-cuts min | sia |")
    print("|---|---|---:|---:|---:|---:|---|---|---:|---|---:|---:|---:|")
    for r in res:
        print("| %s | %s | %s | %s | %s | %d | %s | %s | %d | %s | %s | %s | %s |" % (r["rule"], r["group"], r["p"], r["q"], r["eta"], r["sig"], "yes" if r["away"] else "no", "yes" if r["gap"] else "no",
              r["nflip"], "yes" if r["set_only"] else "no", fmt(r["phi_sa"]), fmt(r["m_tie"]), fmt(r["sia_phi"])))
    print("")
    print("scores: " + json.dumps(sc))
    print("verdicts: " + ", ".join("%s %s" % (k, "SUPPORTED" if x else "REFUTED") for k, x in v.items()))
    print("tally: %d of %d supported" % (sum(v.values()), len(v)))
    fails = {k: [(r["rule"], r["p"], r["q"], r["eta"]) for r in nn if r.get(k) is False] for k in ("h3", "h5", "h6", "h7", "h8")}
    fails["h2"] = [(r["rule"], r["p"], r["q"], r["eta"]) for r in res if not r["h2"]]
    fails["sia_not_min"] = [(r["rule"], r["p"], r["q"], r["eta"], r["sia_phi"], r["m_tie"]) for r in nn if not r["sia_eq_min"]]
    print("failures: " + json.dumps({k: (len(x), x[:6]) for k, x in fails.items()}))
    (HERE / "results").mkdir(parents=True, exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(scores=sc, verdicts=v, points=res, failures=fails, h1_bad=bad, formula=th), separators=(",", ":"), default=str))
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
        th = theorem_scan()
        print(json.dumps(th))
        print("theorem checks: %s" % ("PASS" if theorem_ok(th) else "FAIL"))
        sys.exit(0)
    sys.exit(quick() if a.quick else compute(a.jobs) if a.compute else table_md() if a.table else 2)
