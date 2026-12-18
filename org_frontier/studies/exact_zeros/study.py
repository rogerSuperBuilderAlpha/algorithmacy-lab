"""exact_zeros: why Phi is exactly 0 on some tables (#1547's 40 points) and which tables do it.

Model as in #1517-#1547: hub S (node 0) reads n voters through table t with input noise eta; voters copy S, flipped with probability q; S's output is flipped with probability p; state 0...0.
Per cut class (K, empty) (the voters in K stop feeding the hub) PyPhi gives a cause value phi_c, an effect value phi_e, and the cut's value is min(phi_c, phi_e).
Effect side: phi_e < 0 iff G_K > 0, and (tested here) phi_e = 0 iff G_K = 0, with G_K = s (T_K(0) - T(0)) as in #1547.
Cause side (tested here): the cause state is the hub at 0 and the voters at xs = the lowest-numbered state that minimises T(x) = P(hub reads 1 | voters x); phi_c >= 0, and phi_c = 0 iff averaging x_K over its values at xs leaves T unchanged (A_K = 0).
--quick checks the prediction table, the formula scans and three PyPhi points; --compute --jobs 2 evaluates every point and scores H1-H7; --table prints the prediction table; --formulas prints the formula scans.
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


def bits_from(n, f):
    return "".join("1" if f(x) else "0" for x in range(2**n))


def non_dummy_tables(n):
    """Every labelled table with f < 1/2 and no dummy voter, as bit strings t(x), x = 0..2^n-1 (voter i is bit i of x)."""
    out = []
    for N in range(2 ** (2**n)):
        t = [(N >> x) & 1 for x in range(2**n)]
        if sum(t) * 2 >= 2**n:
            continue
        if all(any(t[x | (1 << j)] != t[x] for x in range(2**n) if not (x >> j) & 1) for j in range(n)):
            out.append("".join(map(str, t)))
    return out


T3 = non_dummy_tables(3)  # the 80 labelled three-voter tables
UNAN = {4: bits_from(4, lambda x: x in (0, 15)), 5: bits_from(5, lambda x: x in (0, 31))}


def kname(n, b):
    return "R%d_%s" % (n, b)


RULES = {}
LABEL = {}
for _b in T3:
    RULES[kname(3, _b)] = (3, tuple(int(c) for c in _b))
    LABEL[kname(3, _b)] = _b
for _n, _b in UNAN.items():
    RULES[kname(_n, _b)] = (_n, tuple(int(c) for c in _b))
    LABEL[kname(_n, _b)] = "UNAN%d" % _n
LABEL[kname(3, "10000001")] = "UNAN3 10000001"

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


# ---------------------------------------------------------------- points
CELLS = {3: [("0.05", "0.3"), ("0.2", "0.12"), ("0.02", "0.46")], 4: [("0.05", "0.3"), ("0.2", "0.12"), ("0.33", "0.36"), ("0.02", "0.46")], 5: [("0.05", "0.3"), ("0.2", "0.12"), ("0.02", "0.46")]}
ETAS = {3: ["0.03", "0.09", "0.15", "0.21", "0.27", "0.33", "0.39", "0.45"], 4: ["0.07", "0.13", "0.19", "0.25", "0.31", "0.37", "0.43"], 5: ["0.06", "0.16", "0.26", "0.36"]}


def points():
    pts = []
    for name, (n, _t) in RULES.items():
        pts += [(name, D(p), D(q), D(e)) for (p, q) in CELLS[n] for e in ETAS[n]]
    return pts


QUICK_POINTS = ((kname(3, "10000001"), D("0.05"), D("0.3"), D("0.09")), (kname(3, "00011000"), D("0.05"), D("0.3"), D("0.15")), (kname(4, UNAN[4]), D("0.2"), D("0.12"), D("0.25")))


# ---------------------------------------------------------------- the two sides
def cause_info(name, p, e):
    """xs = lowest-numbered voter state minimising T (the cause state); flat = the voter sets K whose averaging at xs leaves T unchanged."""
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
    if effect_zero(g) or cause_info(*(pt[0], pt[1], pt[3]))[1]:
        return "zero"
    return "pos"


def setnames(ks):
    return " ".join(setstr(K) for K in ks) or "-"


HEADER = ["rule", "n", "p", "q", "eta", "sigma", "sets with zero effect gain", "sets with zero cause gain", "predicted"]


def row(pt):
    g = shape(pt)["g"]
    return [pt[0], str(nvot(pt[0])), str(pt[1]), str(pt[2]), str(pt[3]), str(g["sig"]), setnames(effect_zero(g)), setnames(cause_info(pt[0], pt[1], pt[3])[1]), predicted(pt)]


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
        if c is None or c != row(pt):
            bad.append(pkey(pt))
    return len(pts), bad


# ---------------------------------------------------------------- formula scans (no PyPhi)
def scan_labelled():
    """All 80 labelled three-voter tables, eta = k/100 (k = 1..49), both signs: the exact zeros of the effect side (largest signed gain exactly 0) and of the cause side (a flat voter set at xs)."""
    cause, eff = {}, {}
    n = 3
    for b in T3:
        name = kname(3, b)
        t = table(name)
        for k in range(1, 50):
            e = D(k) / 100
            T = tfun(t, n, e, D(0))
            if cause_info(name, D(0), e)[1]:
                cause.setdefault(b, []).append(k)
            for s in (1, -1):
                mx = max(s * (avg_k(T, K, 0) - T[0]) for K in all_k(n))
                if abs(mx) < ZERO:
                    eff.setdefault((b, s), []).append(k)
    return cause, eff


def scan_unan():
    """All-or-none tables on n = 3, 4, 5 voters: flat voter sets at xs for eta = k/100, k = 1..49; also the number of ones in xs."""
    out = {}
    for n in (3, 4, 5):
        name = kname(n, bits_from(n, lambda x: x in (0, 2**n - 1)))
        if name not in RULES:
            name = kname(3, "10000001")
        t = table(name)
        flat_all, ones = True, set()
        flat_any = False
        for k in range(1, 50):
            e = D(k) / 100
            xs, fl = cause_info(name, D(0), e)
            ones.add(pc(xs))
            flat_all = flat_all and bool(fl)
            flat_any = flat_any or bool(fl)
        out[n] = (flat_all, flat_any, sorted(ones))
    return out


def scan_push():
    """Table 00011000: the push of voters 0 and 1 at the all-eta corner is exactly 0 for every eta; voter 2's is not."""
    name = kname(3, "00011000")
    t = table(name)
    z01, z2 = True, True
    for k in range(1, 50):
        e = D(k) / 100
        z01 = z01 and push(t, 3, e, 0) == 0 and push(t, 3, e, 1) == 0
        z2 = z2 and push(t, 3, e, 2) == 0
    return z01, z2


EXPECT_ZERO = ("00011000", "00100100", "01000010", "10000001")


def part_formulas():
    cause, eff = scan_labelled()
    un = scan_unan()
    pz = scan_push()
    allk = list(range(1, 50))
    ok_c = sorted(cause) == sorted(EXPECT_ZERO) and all(v == allk for v in cause.values())
    ok_e = sorted(eff) == sorted([(b, -1) for b in EXPECT_ZERO[:3]]) and all(v == allk for v in eff.values())
    ok_u = un[3][0] and un[4][1] is False and un[5][0]
    ok_p = pz[0] and not pz[1]
    return dict(cause=cause, eff=eff, un=un, pz=pz, ok_c=ok_c, ok_e=ok_e, ok_u=ok_u, ok_p=ok_p, ok=bool(ok_c and ok_e and ok_u and ok_p))


def formula_lines(a):
    out = ["exact scan, all %d labelled three-voter tables with f < 1/2, eta = k/100 (k = 1..49): a flat cause-side voter set at xs occurs for exactly the tables %s (every eta: %s); the largest signed gain is exactly 0 for exactly %s (every eta: %s)" % (
        len(T3), ", ".join(sorted(a["cause"])), a["ok_c"], ", ".join("%s (sigma = 0)" % b for b, s in sorted(a["eff"])), a["ok_e"]),
        "all-or-none tables: flat cause-side voter set at every eta for n = 3: %s, for n = 5: %s, for n = 4 at no eta: %s; ones in xs: n = 3 %s, n = 4 %s, n = 5 %s" % (
            a["un"][3][0], a["un"][5][0], a["un"][4][1] is False, a["un"][3][2], a["un"][4][2], a["un"][5][2]),
        "table 00011000: the push of voters 0 and 1 at the all-eta corner is exactly 0 at every eta: %s; voter 2's push is nonzero at some eta: %s" % (a["pz"][0], not a["pz"][1])]
    return out


# ---------------------------------------------------------------- PyPhi analysis
def bits(x, n):
    return [(x >> i) & 1 for i in range(n)]


def analyse(pt, d):
    name = pt[0]
    n = nvot(name)
    f = shape(pt)
    g = f["g"]
    xs, flat = cause_info(name, pt[1], pt[3])
    ez = effect_zero(g)
    pred = predicted(pt)
    pr = predict2(pt)
    out = dict(rule=name, label=LABEL[name], n=n, p=str(pt[1]), q=str(pt[2]), eta=str(pt[3]), null=d["null"], sia_phi=d["sia_phi"], sig=g["sig"], pred=pred, nflat=len(flat), nez=len(ez))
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
    other_bad = 0
    for x in parts:
        if not x[1]:
            cls[tuple(x[0])] = (x[3], x[4])
        elif x[5] <= 1e-12:
            other_bad += 1
    flatset = set(flat)
    out["oz"] = sum(1 for x in parts if x[1] and abs(x[5]) <= 1e-12)
    out["on"] = sum(1 for x in parts if x[1] and x[5] < -1e-12)
    out["h2c"] = all((abs(cls[K][0]) < 1e-12) == (K in flatset) and cls[K][0] > -1e-12 for K in g["direct"])
    out["h2e"] = all((cls[K][1] < -1e-9) == (g["direct"][K] > D("1e-9")) and (abs(cls[K][1]) < 1e-12) == (abs(g["direct"][K]) < ZERO) for K in g["direct"])
    out["h2o"] = other_bad == 0
    out["h2m"] = all(abs(x[5] - min(x[3], x[4])) < 1e-12 for x in parts)
    out["h2"] = out["h2c"] and out["h2e"] and out["h2o"] and out["h2m"]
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
    print("  formula checks H5 and H6 %s" % ("PASS" if a["ok"] else "FAIL"))
    ok = ok and a["ok"]
    for pt in QUICK_POINTS:
        r = analyse(pt, evaluate(pt))
        print("  quick %s p=%s q=%s eta=%s sigma %d  predicted %s  sets with zero effect gain %d  flat cause sets %d  all-cuts min %s  sia %s" % (
            r["label"], pt[1], pt[2], pt[3], r["sig"], r["pred"], r["nez"], r["nflat"], fmt(r["m_tie"]), fmt(r["sia_phi"])))
        ok = ok and not r["null"] and r["h2"] and r["h3"] and r["h4"] and r["h7"]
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
    nn = [r for r in res if not r["null"]]
    un = {n: [r for r in nn if r["n"] == n and r["label"].startswith("UNAN")] for n in (3, 4, 5)}
    h6 = all(((r["meas"] == "zero") == (r["sig"] == 1)) and (r["sig"] == 1 or r["meas"] == "neg") for r in un[3] + un[5]) and all(r["meas"] != "zero" for r in un[4]) and len(un[5]) > 0
    v = {"H1": not bad, "H2": sc["H2"][0] == sc["H2"][1], "H3": sc["H3"][0] == sc["H3"][1], "H4": sc["H4"][0] == sc["H4"][1], "H5": a["ok_c"] and a["ok_e"] and a["ok_p"], "H6": bool(h6 and a["ok_u"]), "H7": sc["H7"][0] == sc["H7"][1]}
    z = [r for r in nn if r["meas"] == "zero"]
    print("H1: predictions equal the table at %d/%d points" % (n1 - len(bad), n1))
    print("points %d, null %d, negative %d, positive %d, zero %d" % (len(res), len(res) - len(nn), sum(r["meas"] == "neg" for r in nn), sum(r["meas"] == "pos" for r in nn), len(z)))
    print("zero points by table: " + json.dumps(dict(sorted(__import__("collections").Counter(r["label"] for r in z).items()))))
    for ln in formula_lines(a):
        print(ln)
    print("all-or-none tables, PyPhi: " + "; ".join("n = %d: %d points, %d with sigma = 1, zero %d, negative %d, positive %d" % (n, len(x), sum(r["sig"] == 1 for r in x), sum(r["meas"] == "zero" for r in x), sum(r["meas"] == "neg" for r in x), sum(r["meas"] == "pos" for r in x)) for n, x in un.items()))
    print("sia vs the true minimum (all-cuts min, ties to the larger Phi): equal at %d of %d points; differs at %d, all with negative Phi: %s; sia above the minimum at %d, below at %d" % (
        sum(r["sia_eq_min"] for r in nn), len(nn), sum(not r["sia_eq_min"] for r in nn), all(r["meas"] == "neg" for r in nn if not r["sia_eq_min"]),
        sum(1 for r in nn if not r["sia_eq_min"] and r["sia_phi"] > r["m_tie"]), sum(1 for r in nn if not r["sia_eq_min"] and r["sia_phi"] < r["m_tie"])))
    print("post hoc (added after the H2(d) refutation, not part of the registered hypotheses): partitions with voters cut in the other direction have a value within 1e-12 of 0 at %d points; a value below -1e-12 at %d points, of which %d have negative Phi; at the %d points with Phi not negative none is below -1e-12" % (
        sum(1 for r in nn if r["oz"]), sum(1 for r in nn if r["on"]), sum(1 for r in nn if r["on"] and r["meas"] == "neg"), sum(1 for r in nn if r["meas"] != "neg")))
    print("")
    print("| rule | n | p | q | eta | sigma | predicted | measured | Phi (all-cuts min) | sia |")
    print("|---|---:|---:|---:|---:|---:|---|---|---:|---:|")
    for r in res:
        print("| %s | %d | %s | %s | %s | %d | %s | %s | %s | %s |" % (r["label"], r["n"], r["p"], r["q"], r["eta"], r["sig"], r["pred"], r["meas"], fmt(r["m_tie"]), fmt(r["sia_phi"])))
    print("")
    print("scores: " + json.dumps(sc))
    print("verdicts: " + ", ".join("%s %s" % (k, "SUPPORTED" if x else "REFUTED") for k, x in v.items()))
    print("tally: %d of %d supported" % (sum(v.values()), len(v)))
    fails = {k: [(r["label"], r["p"], r["q"], r["eta"]) for r in nn if r.get(k) is False] for k in ("h2", "h2c", "h2e", "h2o", "h2m", "h4")}
    fails["h3"] = [(r["label"], r["p"], r["q"], r["eta"]) for r in res if not r["h3"]]
    fails["h7"] = [(r["label"], r["p"], r["q"], r["eta"]) for r in res if not r["h7"]]
    print("failures: " + json.dumps({k: (len(x), x[:6]) for k, x in fails.items()}))
    (HERE / "results").mkdir(parents=True, exist_ok=True)
    slim = [{k: r[k] for k in ("label", "n", "p", "q", "eta", "sig", "pred", "meas", "m_tie", "sia_phi", "sia_eq_min", "h2", "h3", "h4") if k in r} for r in res]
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
