"""four_voter_phi_q_dependence: does the eta at which the all-cuts minimum Phi crosses 0 depend on q?

Model as in #1517-#1556: hub S (node 0) reads four voters through a 16-entry table t with input noise eta; voters copy S flipped with probability q; S's output is flipped with probability p; state 0,0,0,0,0.
#1556 found that in the 12 reachable four-voter eta windows of #1549 the sign change of Phi sits at the window's left edge a (the root of tau0 = f), at one q per window (0.9 q*), p = 0.05 and 0.3.
Here: four windows, p = 0.05, q = f q*(p, a) for f = 0.1 ... 1.3 (q* = the largest q at which the hub's effect state is still 0), bisection with exact PyPhi in a bracket around a, compared with the crossing predicted by the formula (Phi negative iff some voter set pushes toward sigma; sigma from the closed form).
The windows, root finding and closed form are as in #1549 and #1556 (the exact scan is re-run here; nothing is imported from those PRs).
--quick checks the tables in hypotheses.md, the window facts and a few PyPhi points; --compute --jobs 2 runs the bisections and scores the hypotheses; --cells prints the table; --formulas prints the window facts.
"""
import argparse
import collections
import json
import os
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed
POS = 1e-9

import collections
import json
from decimal import Decimal as D
from decimal import getcontext
from fractions import Fraction as Fr
from itertools import combinations, permutations

import numpy as np

getcontext().prec = 50
LN2 = D(2).ln()
RHO_SUP = LN2 / (1 + LN2)
HALF = Fr(1, 2)
TOL = D("1e-30")


# ---------------------------------------------------------------- exact polynomials in eta (integer coefficients, lowest degree first)
def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


BASIS = np.zeros((16, 16, 5), dtype=np.int64)
for _x in range(16):
    for _y in range(16):
        _p = [1]
        for _i in range(4):
            _p = pmul(_p, [0, 1] if ((_x >> _i) & 1) != ((_y >> _i) & 1) else [1, -1])
        BASIS[_x, _y, :] = _p

SETS = [K for s_ in range(1, 5) for K in combinations(range(4), s_)]
FULL = (0, 1, 2, 3)


def setstr(K):
    return "".join(map(str, K))


def bits(t):
    return np.array([(t >> y) & 1 for y in range(16)], dtype=np.int64)


def ones(t):
    return bin(t).count("1")


def bitstr(t):
    return "".join(str((t >> y) & 1) for y in range(16))


def tau_polys(t):
    """tau(x) as a polynomial in eta, x = 0..15: the table's output probability when the voters read x, through input noise eta. Integer coefficients."""
    return np.einsum("y,xyk->xk", bits(t), BASIS)


def g_polys(t):
    """g_K(eta) = 2^|K| (avg over the states of K, others 0, of tau - tau(0)): the sign of the gain of voter set K is s * sign(g_K). Integer coefficients."""
    tau = tau_polys(t)
    out = {}
    for K in SETS:
        km = sum(1 << i for i in K)
        acc = np.zeros(5, dtype=np.int64)
        for x in range(16):
            if x & ~km == 0:
                acc = acc + tau[x]
        out[K] = tuple(int(v) for v in (acc - (1 << len(K)) * tau[0]))
    return out


def trim(c):
    c = list(c)
    while c and c[-1] == 0:
        c.pop()
    return tuple(c)


def peval(c, x):
    r = 0
    for a in reversed(c):
        r = r * x + a
    return r


def pderiv(c):
    return tuple(i * c[i] for i in range(1, len(c)))


def pdivmod(a, b):
    a = [Fr(v) for v in a]
    b = [Fr(v) for v in b]
    q = [Fr(0)] * max(len(a) - len(b) + 1, 1)
    while len(a) >= len(b) and any(a):
        k = len(a) - len(b)
        f = a[-1] / b[-1]
        q[k] = f
        for i, v in enumerate(b):
            a[i + k] -= f * v
        while a and a[-1] == 0:
            a.pop()
    return q, a


def pgcd(a, b):
    a, b = list(a), list(b)
    while b:
        _, r = pdivmod(a, b)
        a, b = b, [Fr(v) for v in r]
    return a


def hor(c, x):
    r = D(0)
    for a in reversed(c):
        r = r * x + a
    return r


_SQF = {}


def sqf(c):
    """Square-free part (rational coefficients)."""
    c = trim(c)
    if c in _SQF:
        return _SQF[c]
    if len(c) <= 1:
        r = tuple(Fr(v) for v in c)
    else:
        g = pgcd(c, pderiv(c))
        if len(g) <= 1:
            r = tuple(Fr(v) for v in c)
        else:
            q, rem = pdivmod(c, g)
            assert not rem
            r = tuple(q)
    _SQF[c] = r
    return r


def sturm_count(c, a, b):
    """Number of distinct real roots of the square-free c in (a, b]."""
    seq = [list(c), list(pderiv(c))]
    while len(seq[-1]) > 1:
        _, r = pdivmod(seq[-2], seq[-1])
        r = [-v for v in r]
        if not r:
            break
        seq.append(r)

    def var(x):
        sg = [peval(p, x) for p in seq]
        sg = [v for v in sg if v != 0]
        return sum(1 for i in range(len(sg) - 1) if (sg[i] > 0) != (sg[i + 1] > 0))
    return var(a) - var(b)


_ROOTS = {}


def roots_in_half(c):
    """Distinct roots of the integer polynomial c in the open interval (0, 1/2), as 50-digit Decimals, checked against an exact Sturm count."""
    c = trim(c)
    if c in _ROOTS:
        return _ROOTS[c]
    if len(c) <= 1:
        _ROOTS[c] = []
        return []
    s = sqf(c)
    if len(s) <= 1:
        _ROOTS[c] = []
        return []
    cnt = sturm_count(s, Fr(0), HALF)
    if peval(s, Fr(0)) == 0:
        cnt += 0
    if peval(s, HALF) == 0:
        cnt -= 1
    fl = np.roots([float(v) for v in reversed(s)])
    cand = [r.real for r in fl if abs(r.imag) < 1e-6 and -1e-6 < r.real < 0.5 + 1e-6]
    sd = [D(v.numerator) / D(v.denominator) for v in s]
    dd = [i * sd[i] for i in range(1, len(sd))]
    out = []
    for r0 in cand:
        x = D(r0)
        for _ in range(60):
            fx = hor(sd, x)
            dx = hor(dd, x)
            if dx == 0:
                break
            nx = x - fx / dx
            if abs(nx - x) < D("1e-45"):
                x = nx
                break
            x = nx
        if TOL < x < D("0.5") - TOL and not any(abs(x - y) < TOL for y in out):
            out.append(x)
    out.sort()
    cnt_exact = cnt
    assert len(out) == cnt_exact, (c, len(out), cnt_exact)
    _ROOTS[c] = out
    return out


def roots_dec_poly(coefs):
    """Roots in (0, 1/2) of a polynomial with Decimal coefficients (the rho_sup threshold). Plain Newton from the float roots; simple roots assumed (the dense scan checks)."""
    cs = [D(v) for v in coefs]
    while cs and cs[-1] == 0:
        cs.pop()
    if len(cs) <= 1:
        return []
    fl = np.roots([float(v) for v in reversed(cs)])
    dd = [i * cs[i] for i in range(1, len(cs))]
    out = []
    for r in fl:
        if abs(r.imag) > 1e-6 or not (-1e-6 < r.real < 0.5 + 1e-6):
            continue
        x = D(r.real)
        for _ in range(60):
            fx = hor(cs, x)
            dx = hor(dd, x)
            if dx == 0:
                break
            nx = x - fx / dx
            if abs(nx - x) < D("1e-45"):
                x = nx
                break
            x = nx
        if TOL < x < D("0.5") - TOL and not any(abs(x - y) < TOL for y in out):
            out.append(x)
    out.sort()
    return out


def dec_eval(cs, x):
    return hor([D(v) for v in cs], x)


def fr_of(x):
    return Fr(x)  # Decimal -> Fraction (exact)


# ---------------------------------------------------------------- symmetry orbits of (table, sign) under voter relabelling and complement
PERMS = list(permutations(range(4)))
_PERM_MAPS = []
for _pm in PERMS:
    _m = []
    for _y in range(16):
        _y2 = 0
        for _i in range(4):
            if (_y >> _i) & 1:
                _y2 |= 1 << _pm[_i]
        _m.append(_y2)
    _PERM_MAPS.append(_m)


def permute(t, pm_idx):
    m = _PERM_MAPS[pm_idx]
    out = 0
    for y in range(16):
        if (t >> m[y]) & 1:
            out |= 1 << y
    return out


def canon(t, s):
    best = None
    for k in range(24):
        t2 = permute(t, k)
        for key in ((t2, s), (t2 ^ 0xFFFF, -s)):
            if best is None or key < best:
                best = key
    return best


def all_canon():
    """Canonical (table, sign) for every one of the 65536 tables and both signs: {(t, s): canonical key}. Vectorised."""
    tt = np.arange(65536, dtype=np.int64)
    perm_t = np.zeros((24, 65536), dtype=np.int64)
    for k in range(24):
        m = _PERM_MAPS[k]
        acc = np.zeros(65536, dtype=np.int64)
        for y in range(16):
            acc |= ((tt >> m[y]) & 1) << y
        perm_t[k] = acc
    a = perm_t.min(0)
    b = (perm_t ^ 0xFFFF).min(0)
    out = {}
    for s in (1, -1):
        # candidates (a, s) and (b, -s): the smaller (table, sign) pair wins
        use_b = (b < a) | ((b == a) & (-s < s))
        ct = np.where(use_b, b, a)
        cs = np.where(use_b, -s, s)
        out[s] = (ct, cs)
    return out


def orient(t, s):
    return (t ^ 0xFFFF, -s) if ones(t) > 8 else (t, s)


# ---------------------------------------------------------------- exact windows in eta for one (table, sign)
def tau0_poly(t):
    return [int(v) for v in tau_polys(t)[0]]


def eval_quad(gp, s, x):
    """Exact test at eta = x (Fraction): no set of fewer than four voters has a gain above 0, the full set has."""
    for K, c in gp.items():
        v = s * peval(c, x)
        if len(K) < 4:
            if v > 0:
                return False
        elif v <= 0:
            return False
    return True


def reach_ok(t, s, x_dec, tp):
    """Needed sigma (+1 -> 1, -1 -> 0) can be the hub's effect state at some (p, q) at eta = x_dec; t is oriented (f <= 1/2)."""
    n1 = ones(t)
    a = 16 * dec_eval(tp, x_dec) - n1  # 16 (tau0 - f)
    if s == 1:
        return a > 0
    if n1 == 8:
        return a < 0
    return a < RHO_SUP * (8 - n1)


def windows(T, S):
    """For canonical (T, S): the oriented (t, s), the quad-only windows and the quad-only-and-reachable windows in eta (open intervals, 50-digit endpoints), with the polynomials whose roots end them."""
    t, s = orient(T, S)
    gp = g_polys(t)
    tp = tau0_poly(t)
    n1 = ones(t)
    brk = {}  # root -> set of tags
    for K, c in gp.items():
        for r in roots_in_half(c):
            brk.setdefault(r, set()).add("g" + setstr(K))
    r0 = list(tp)
    r0[0] -= Fr(n1, 16)
    r0 = [Fr(v) for v in r0]
    c0 = [v * 16 for v in r0]
    cints = tuple(int(v) for v in c0)
    for r in roots_in_half(cints):
        brk.setdefault(r, set()).add("tau0=f")
    if n1 != 8:
        c1 = [D(v) for v in cints]
        c1[0] -= RHO_SUP * (8 - n1)
        for r in roots_dec_poly(c1):
            brk.setdefault(r, set()).add("rho_sup")
    # merge breakpoints that coincide
    keys = sorted(brk)
    merged = []
    for r in keys:
        if merged and abs(r - merged[-1][0]) < TOL:
            merged[-1][1] |= brk[r]
        else:
            merged.append([r, set(brk[r])])
    pts = [D(0)] + [m[0] for m in merged] + [D("0.5")]
    tags = [{"domain"}] + [m[1] for m in merged] + [{"domain"}]
    quad, both = [], []
    for i in range(len(pts) - 1):
        mid = (pts[i] + pts[i + 1]) / 2
        q = eval_quad(gp, s, fr_of(mid))
        if q:
            quad.append((pts[i], pts[i + 1], tags[i], tags[i + 1]))
            if reach_ok(t, s, mid, tp):
                both.append((pts[i], pts[i + 1], tags[i], tags[i + 1]))

    def merge(ws):
        out = []
        for w in ws:
            if out and w[0] == out[-1][1]:
                out[-1] = (out[-1][0], w[1], out[-1][2], w[3])
            else:
                out.append(w)
        return out
    return dict(t=t, s=s, quad=merge(quad), both=merge(both))


# ---------------------------------------------------------------- sigma (closed form of #1543, four voters) and the voter-set gains at one point
def f_of(t):
    return D(ones(t)) / 16


def tau0(t, e):
    """P(table reads 1 | all four voters read 0) through input noise eta."""
    tot = D(0)
    for y in range(16):
        if (t >> y) & 1:
            k = bin(y).count("1")
            tot += e ** k * (1 - e) ** (4 - k)
    return tot


def lg(x):
    return x.ln() / LN2


def c_of(q):
    return lg(D(2) / (1 + (q / (1 - q)) ** 4))


def h0(x, big_f):
    return x * lg(x / big_f) - (1 - x) * lg((1 - x) / (1 - big_f))


def p1f(t, p, e):
    return p + (1 - 2 * p) * tau0(t, e), p + (1 - 2 * p) * f_of(t)


def sigma_direct(t, p, q, e):
    """The hub's effect state: 1 iff h0(P1, F) + c (2 P1 - 1) > 0."""
    x, big_f = p1f(t, p, e)
    return 1 if h0(x, big_f) + c_of(q) * (2 * x - 1) > 0 else 0


def cstar(t, p, e):
    x, big_f = p1f(t, p, e)
    return h0(x, big_f) / (1 - 2 * x)


def qstar(c):
    """The q at which c(q) = c: r^4 = 2^(1 - c) - 1, q = r/(1 + r); 0 when c >= 1."""
    if c >= 1:
        return D(0)
    r = (D(2) ** (1 - c) - 1) ** (D(1) / 4)
    return r / (1 + r)


def tfun(t, e, p):
    out = {}
    for x in range(16):
        s_ = D(0)
        for y in range(16):
            if (t >> y) & 1:
                pr = D(1)
                for i in range(4):
                    pr *= e if ((x >> i) & 1) != ((y >> i) & 1) else 1 - e
                s_ += pr
        out[x] = s_ * (1 - p) + (1 - s_) * p
    return out


def avg_k(T, k, base):
    vals = []
    for sub in range(2 ** len(k)):
        x = base
        for idx_, v in enumerate(k):
            x = (x & ~(1 << v)) | (((sub >> idx_) & 1) << v)
        vals.append(T[x])
    return sum(vals) / len(vals)


def gains(t, p, q, e):
    """G_K = s (T_K(0) - T(0)) for every nonempty voter set K, s = +1 when the hub's effect state is 1, else -1."""
    sig = sigma_direct(t, p, q, e)
    s = 1 if sig == 1 else -1
    T = tfun(t, e, p)
    return sig, {K: s * (avg_k(T, K, 0) - T[0]) for K in SETS}


def needed_sigma(s):
    return 1 if s == 1 else 0


# ---------------------------------------------------------------- the exact scan
_SCAN = None


def scan():
    """Exact windows for one representative of every symmetry class of (table, sign). Returns (sizes, results)."""
    global _SCAN
    if _SCAN is None:
        ac = all_canon()
        size = collections.Counter()
        for s in (1, -1):
            ct, cs = ac[s]
            for t in range(65536):
                size[(int(ct[t]), int(cs[t]))] += 1
        res = {k: windows(*k) for k in sorted(size)}
        _SCAN = (size, res)
    return _SCAN


def grid_in(t, s, ws):
    """Exact test at eta = k/100, k = 1..49 (the grid of #1538): the k that are quad-only."""
    gp = g_polys(t)
    return [k for k in range(1, 50) if eval_quad(gp, s, Fr(k, 100))]


def window_list():
    """The nonempty quad-only windows, sorted by (left edge, table, sign): list of dict rows."""
    size, res = scan()
    rows = []
    for k, v in res.items():
        if not v["quad"]:
            continue
        assert len(v["quad"]) == 1
        a, b, ta, tb = v["quad"][0]
        t, s = v["t"], v["s"]
        gk = grid_in(t, s, v["quad"])
        reach = v["both"]
        assert len(reach) <= 1
        rows.append(dict(key=k, t=t, s=s, n1=ones(t), size=size[k], a=a, b=b, ta=ta, tb=tb, grid=gk, reach=(reach[0] if reach else None)))
    rows.sort(key=lambda r: (r["a"], r["t"], r["s"]))
    for i, r in enumerate(rows):
        r["id"] = "w%02d" % (i + 1)
    return rows


def tagstr(tags):
    return "/".join(sorted(x for x in tags if x != "domain")) or "domain"


def poly_of_tag(t, tag):
    """Primitive integer polynomial (lowest degree first) behind an edge tag, for the table of the window."""
    if tag == "tau0=f":
        c = [int(v) for v in tau0_poly(t)]
        c = [16 * v for v in c]
        c[0] -= ones(t)
        return tuple(c)
    if tag == "rho_sup":
        return None
    K = tuple(int(ch) for ch in tag[1:])
    c = list(g_polys(t)[K])
    from math import gcd

    g = 0
    for v in c:
        g = gcd(g, abs(v))
    return tuple(v // g for v in c) if g else tuple(c)


def dstr(x, n=7):
    return ("%." + str(n) + "f") % x


def window_cells(r):
    gk = r["grid"]
    npts = r["size"] * len(gk)
    rc = r["reach"]
    nreach = r["size"] * sum(1 for k in gk if rc and rc[0] < D(k) / 100 < rc[1]) if rc else 0
    lt, rt = sorted(x for x in r["ta"] if x != "domain"), sorted(x for x in r["tb"] if x != "domain")
    rrt = "-"
    if rc:
        rrt = dstr(rc[1]) + " [" + tagstr(rc[3]) + "]"
    return ["%s" % r["id"], bitstr(r["t"]), "%+d" % r["s"], str(r["n1"]), str(r["size"]), dstr(r["a"]) + " [" + tagstr(r["ta"]) + "]", dstr(r["b"]) + " [" + tagstr(r["tb"]) + "]", dstr(r["b"] - r["a"]),
            str(len(gk)), "%d-%d" % (gk[0], gk[-1]), str(npts), "yes" if rc else "no", rrt, str(nreach)]


WHEAD = ["window", "table (oriented, f <= 1/2)", "s", "ones/16", "(table, sign) pairs", "quad-only window, left edge", "right edge", "width", "grid eta inside", "grid k (eta = k/100)", "points of the 770", "reachable", "reachable window right edge", "reachable points of the 770"]


def edge_cells(r):
    t = r["t"]
    lp = poly_of_tag(t, "tau0=f")
    rtag = sorted(x for x in r["tb"] if x != "domain")[0] if any(x != "domain" for x in r["tb"]) else "domain"
    rp = poly_of_tag(t, rtag) if rtag != "domain" else None
    rc = r["reach"]
    ctag = None
    if rc and "rho_sup" in rc[3]:
        c = [int(v) for v in tau0_poly(t)]
        cc = [16 * v for v in c]
        cc[0] -= r["n1"]
        ctag = "16 tau0 - %d = rho_sup (8 - %d), 16 tau0 - %d: %s" % (r["n1"], r["n1"], r["n1"], ",".join(map(str, cc)))
    return [r["id"], ",".join(map(str, lp)), rtag, ",".join(map(str, rp)) if rp else "-", ctag or "-"]


EHEAD = ["window", "left edge: 16 tau0 - ones, coefficients (eta^0 first)", "right edge: set", "right edge: g_K, coefficients", "reachable end at rho_sup"]


def qfmt(x):
    return D(str(round(float(x), 4)))


def q6(x):
    return x.quantize(D("0.000001"))


def efmt(x):
    return x.quantize(D("0.000001"))


def e12(x):
    return x.quantize(D("0.000000000001"))


P0 = D("0.05")
NIT = 14
WINS = ("w01", "w05", "w21")
QFIX = (D("0.05"), D("0.2"), D("0.35"), D("0.475"))
TOLX = 2e-6


def reach_windows():
    return [r for r in window_list() if r["reach"]]


def pneg(t, p, q, e):
    return bool(negs_pred(dict(t=t, p=p, q=q, e=e))[1])


def pred_cross(c):
    """Formula prediction: bisection (40 steps) on 'some voter set pushes toward sigma'; None when the sign is the same at both ends."""
    lo, hi = c["lo"], c["hi"]
    nl, nh = pneg(c["t"], c["p"], c["q"], lo), pneg(c["t"], c["p"], c["q"], hi)
    if nl == nh:
        return None
    for _ in range(40):
        mid = (lo + hi) / 2
        if pneg(c["t"], c["p"], c["q"], mid) == nh:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def inner_etas(c):
    return [e12(c["lo"] + (c["hi"] - c["lo"]) * k / 10) for k in range(1, 10)]


def build_cells():
    """Per window in WINS, p = 0.05, orientation a, bracket a -/+ (reachable width)/10 as in #1556. q = 0.05, 0.2, 0.35, 0.475 (sigma = 0 across the bracket) and two q at which sigma flips to 1 inside the bracket: q = q*(p, a + d/4) and q*(p, a + 3d/4), d = half bracket width."""
    cells = []
    for r in reach_windows():
        if r["id"] not in WINS:
            continue
        t0 = r["t"]
        a, rb = r["a"], r["reach"][1]
        dl = efmt((rb - a) / 10)
        lo, hi = efmt(a) - dl, efmt(a) + dl
        qs = [("fixed", q) for q in QFIX] + [("flip at a + d/4", q6(qstar(cstar(t0, P0, efmt(a) + dl / 4)))), ("flip at a + 3d/4", q6(qstar(cstar(t0, P0, efmt(a) + 3 * dl / 4))))]
        for lab, q in qs:
            cells.append(dict(w=r["id"], t=t0, p=P0, kind=lab, q=q, lo=lo, hi=hi, a=a, qs=qstar(cstar(t0, P0, hi))))
    for i, c in enumerate(cells):
        c["id"] = "c%02d" % (i + 1)
        c["pred"] = pred_cross(c)
    return cells


def pkey(pt):
    return "%s_%s_%s_%s" % (bitstr(pt["t"]), pt["p"], pt["q"], pt["e"])


def negs_pred(pt):
    sig, G = gains(pt["t"], pt["p"], pt["q"], pt["e"])
    return sig, [K for K in G if G[K] > D("1e-9")]


def ns(neg):
    return " ".join(setstr(K) for K in neg) or "-"


CHEAD = ["cell", "window", "table", "p", "q rule", "q", "q* at high end", "bracket low eta", "bracket high eta", "left edge a", "sigma at low", "negative classes at low", "sigma at high", "negative classes at high", "predicted crossing", "predicted - a"]


def cell_cells(c):
    s1, n1 = negs_pred(dict(t=c["t"], p=c["p"], q=c["q"], e=c["lo"]))
    s2, n2 = negs_pred(dict(t=c["t"], p=c["p"], q=c["q"], e=c["hi"]))
    pr = c["pred"]
    return [c["id"], c["w"], bitstr(c["t"]), str(c["p"]), c["kind"], str(c["q"]), "%.6f" % c["qs"], str(c["lo"]), str(c["hi"]), "%.9f" % c["a"], str(s1), ns(n1), str(s2), ns(n2),
            "none" if pr is None else "%.9f" % pr, "-" if pr is None else "%+.3e" % (pr - c["a"])]


IHEAD = ["point", "cell", "eta", "sigma", "negative classes", "Phi negative"]


def inner_pts(cells):
    out = []
    for c in cells:
        if c["kind"].startswith("flip"):
            for e in inner_etas(c):
                out.append(dict(c=c["id"], t=c["t"], p=c["p"], q=c["q"], e=e))
    for i, x in enumerate(out):
        x["id"] = "i%03d" % (i + 1)
    return out


def inner_cells(x):
    sig, neg = negs_pred(x)
    return [x["id"], x["c"], str(x["e"]), str(sig), ns(neg), "yes" if neg else "no"]


def table_md(head, rows):
    print("| " + " | ".join(head) + " |")
    print("|" + "---|" * len(head))
    for r in rows:
        print("| " + " | ".join(r) + " |")


def parse_rows(prefix, ncol, skip):
    rows = {}
    for line in (HERE / "hypotheses.md").read_text(encoding="utf-8").split("\n"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("| " + prefix) and len(c) == ncol and c[0] not in skip:
            rows[c[0]] = c
    return rows


def check_h1():
    ct, it = parse_rows("c", len(CHEAD), ("cell",)), parse_rows("i", len(IHEAD), ("point",))
    bad = []
    cells = build_cells()
    ips = inner_pts(cells)
    for c in cells:
        if ct.get(c["id"]) != cell_cells(c):
            bad.append(c["id"])
    for x in ips:
        if it.get(x["id"]) != inner_cells(x):
            bad.append(x["id"])
    return len(ct) == len(cells) and len(it) == len(ips), len(cells) + len(ips), bad


def window_facts():
    W = reach_windows()
    return dict(n=len(W), edges=[dstr(r["a"]) for r in W if r["id"] in WINS], ids=[r["id"] for r in W if r["id"] in WINS], all_tau=all("tau0=f" in r["ta"] for r in W))


def facts_lines(F):
    cs = build_cells()
    return ["reachable windows of #1549 re-derived exactly: %d; windows used here: %s with left edges (roots of tau0 = f) %s; every left edge is a tau0 = f root: %s" % (F["n"], " ".join(F["ids"]), " ".join(F["edges"]), F["all_tau"]),
            "cells %d (%d windows x 6 q values, p = 0.05, orientation a), %d bisection steps each, plus %d inner points in the flip cells; predicted sign change at %d cells, none at %d" % (len(cs), len(F["ids"]), NIT, len(inner_pts(cs)), sum(c["pred"] is not None for c in cs), sum(c["pred"] is None for c in cs))]


FACT_CHECKS = {"H1": lambda F: F["n"] == 12 and F["all_tau"]}


# ---------------------------------------------------------------- PyPhi
def fmt(x):
    return "%+.6e" % x


def tpm_of(t, e, p, q):
    from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm

    tpm = input_tpm(tuple((t >> y) & 1 for y in range(16)), 4, e)
    tpm[:, 1:] = tpm[:, 1:] * (1 - q) + (1 - tpm[:, 1:]) * q
    tpm[:, 0] = (1 - p) * tpm[:, 0] + p * (1 - tpm[:, 0])
    return tpm


def cm_numeric(tpm):
    nn = tpm.shape[1]
    cm = np.zeros((nn, nn), dtype=int)
    for j in range(nn):
        for i in range(nn):
            if any(abs(tpm[s, j] - tpm[s ^ (1 << i), j]) > 1e-12 for s in range(2 ** nn)):
                cm[i, j] = 1
    return cm


def evaluate(pt):
    import pyphi
    from pyphi import new_big_phi
    from pyphi.direction import Direction
    from pyphi.partition import system_partitions

    f = CACHE / (pkey(pt) + ".json")
    if f.exists():
        return json.loads(f.read_text())
    tpm = tpm_of(pt["t"], float(pt["e"]), float(pt["p"]), float(pt["q"]))
    sub = pyphi.Subsystem(pyphi.Network(tpm, cm=cm_numeric(tpm)), (0,) * 5, nodes=tuple(range(5)))
    r = new_big_phi.sia(sub)
    ss = new_big_phi.system_intrinsic_information(sub)
    d = dict(eff_state=[int(v) for v in ss[Direction.EFFECT].state], cause_state=[int(v) for v in ss[Direction.CAUSE].state])
    if r.cause is None or r.effect is None:
        d.update(null=True, sia_phi=float(r.phi), parts=[])
    else:
        d.update(null=False, sia_phi=float(r.phi))
        parts = []
        for pt_ in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="SET_UNI/BI"):
            mm = np.array(pt_._cut_matrix)
            s = new_big_phi.evaluate_partition(pt_, sub, ss)
            parts.append([[i - 1 for i in range(1, 5) if mm[i, 0]], [i - 1 for i in range(1, 5) if mm[0, i]], int(mm.sum()),
                          float(s.cause.phi), float(s.effect.phi), float(s.phi), float(s.normalized_phi)])
        d["parts"] = parts
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def tie_min(parts):
    """The partition with the smallest phi/E (relative tolerance 1e-9); ties go to the larger phi."""
    nvs = [x[5] / x[2] for x in parts]
    mn = min(nvs)
    near = [i for i, v in enumerate(nvs) if v <= mn + abs(mn) * 1e-9 + 1e-30]
    return max(near, key=lambda i: parts[i][5])


def point_result(pt):
    """Measured: eta, min Phi (all cuts), sia Phi, negative classes, effect state."""
    d = evaluate(pt)
    parts = d["parts"]
    m = parts[tie_min(parts)][5]
    cls = {}
    for x in parts:
        if not x[1]:
            cls[tuple(x[0])] = x[4]
    negs = sorted((K for K in cls if cls[K] < -1e-9), key=lambda K: (len(K), K))
    return dict(e=str(pt["e"]), m=m, sia=d["sia_phi"], neg=[setstr(K) for K in negs], eff=d["eff_state"], ncls=len(cls), mincause=min(x[3] for x in parts))


def run_task(task):
    kind, obj = task
    if kind == "inner":
        return ("inner", obj["id"], point_result(obj))
    c = obj
    pts = []

    def ev(e):
        r = point_result(dict(t=c["t"], p=c["p"], q=c["q"], e=e))
        pts.append(r)
        return r
    rl, rh = ev(c["lo"]), ev(c["hi"])
    lo, hi = c["lo"], c["hi"]
    for _ in range(NIT):
        mid = e12((lo + hi) / 2)
        if ev(mid)["m"] < 0:
            hi = mid
        else:
            lo = mid
    cross = (lo + hi) / 2
    return ("cell", c["id"], dict(lo_res=rl, hi_res=rh, final_lo=str(lo), final_hi=str(hi), cross=str(cross), width=float(hi - lo), pts=pts))


def analyse(cells, cres, ips, ires):
    out = dict(cells=[], inner=[])
    for c in cells:
        r = cres[c["id"]]
        lo, hi = r["lo_res"], r["hi_res"]
        s1, n1 = negs_pred(dict(t=c["t"], p=c["p"], q=c["q"], e=c["lo"]))
        s2, n2 = negs_pred(dict(t=c["t"], p=c["p"], q=c["q"], e=c["hi"]))
        ok_lo = (lo["m"] < -POS) == bool(n1) and lo["neg"] == [setstr(K) for K in n1] and lo["eff"][0] == s1
        ok_hi = (hi["m"] < -POS) == bool(n2) and hi["neg"] == [setstr(K) for K in n2] and hi["eff"][0] == s2
        cr = D(r["cross"])
        out["cells"].append(dict(id=c["id"], w=c["w"], kind=c["kind"], q=str(c["q"]), a=float(c["a"]), pred=None if c["pred"] is None else float(c["pred"]), cross=r["cross"], off_a=float(cr - c["a"]),
                                 off_pred=None if c["pred"] is None else float(cr - c["pred"]), width=r["width"], lo_m=lo["m"], hi_m=hi["m"], lo_sia=lo["sia"], hi_sia=hi["sia"], ends_ok=ok_lo and ok_hi, npts=len(r["pts"]),
                                 sign_ok=all((x["sia"] < 0) == (x["m"] < 0) for x in r["pts"]), sia_eq=sum(abs(x["sia"] - x["m"]) <= max(1e-9, 1e-6 * abs(x["m"])) for x in r["pts"]),
                                 sia_above=sum(x["sia"] > x["m"] + max(1e-9, 1e-6 * abs(x["m"])) for x in r["pts"]), sia_below=sum(x["sia"] < x["m"] - max(1e-9, 1e-6 * abs(x["m"])) for x in r["pts"])))
    for x in ips:
        r = ires[x["id"]]
        sig, neg = negs_pred(x)
        out["inner"].append(dict(id=x["id"], c=x["c"], eta=str(x["e"]), sig=sig, ok=((r["m"] < -POS) == bool(neg)) and r["neg"] == [setstr(K) for K in neg] and r["eff"][0] == sig, m=r["m"], sia=r["sia"], neg=r["neg"], sign_ok=(r["sia"] < 0) == (r["m"] < 0),
                                 rel=(1 if r["sia"] > r["m"] + max(1e-9, 1e-6 * abs(r["m"])) else (-1 if r["sia"] < r["m"] - max(1e-9, 1e-6 * abs(r["m"])) else 0))))
    return out


def check_scores(an):
    c, s = an["cells"], an["inner"]
    fixed = [x for x in c if x["kind"] == "fixed"]
    h2 = (sum(x["ends_ok"] for x in c), len(c))
    h3 = (sum(abs(x["off_a"]) <= TOLX for x in fixed), len(fixed))
    h4 = (sum(x["off_pred"] is not None and abs(x["off_pred"]) <= TOLX for x in c), len(c))
    h5 = (sum(x["ok"] for x in s), len(s))
    h6 = (sum(x["npts"] for x in c if x["sign_ok"]) + sum(x["sign_ok"] for x in s), sum(x["npts"] for x in c) + len(s))
    return {"H2": h2, "H3": h3, "H4": h4, "H5": h5, "H6": h6}


QUICK_CELLS = ("c01", "c05")
QUICK_INNER = ("i005", "i007")


def quick():
    print("pyphi " + version("pyphi"))
    ok_n, n, bad = check_h1()
    print("predictions equal the hypotheses.md tables (%d cell and inner rows): %s" % (n, "PASS" if ok_n and not bad else "FAIL %s" % bad[:3]))
    ok = ok_n and not bad
    F = window_facts()
    for ln in facts_lines(F):
        print("  " + ln)
    fc = {k: bool(fn(F)) for k, fn in FACT_CHECKS.items()}
    print("  window checks " + ", ".join("%s %s" % (k, "PASS" if v else "FAIL") for k, v in fc.items()))
    ok = ok and all(fc.values())
    cells = {c["id"]: c for c in build_cells()}
    for cid in QUICK_CELLS:
        c = cells[cid]
        rl = point_result(dict(t=c["t"], p=c["p"], q=c["q"], e=c["lo"]))
        rh = point_result(dict(t=c["t"], p=c["p"], q=c["q"], e=c["hi"]))
        print("  quick %s %s q=%s: low eta %s sigma %d min Phi %s sia %s negative classes %s; high eta %s sigma %d min Phi %s sia %s negative classes %s" % (
            cid, c["w"], c["q"], c["lo"], rl["eff"][0], fmt(rl["m"]), fmt(rl["sia"]), " ".join(rl["neg"]) or "-", c["hi"], rh["eff"][0], fmt(rh["m"]), fmt(rh["sia"]), " ".join(rh["neg"]) or "-"))
        s1, n1 = negs_pred(dict(t=c["t"], p=c["p"], q=c["q"], e=c["lo"]))
        s2, n2 = negs_pred(dict(t=c["t"], p=c["p"], q=c["q"], e=c["hi"]))
        ok = ok and rl["neg"] == [setstr(K) for K in n1] and rh["neg"] == [setstr(K) for K in n2] and (rl["m"] < 0) == bool(n1) and (rh["m"] < 0) == bool(n2)
    ip = {x["id"]: x for x in inner_pts(list(cells.values()))}
    for iid in QUICK_INNER:
        x = ip[iid]
        r = point_result(x)
        sig, neg = negs_pred(x)
        print("  quick %s %s eta=%s: sigma %d, negative classes %s, min Phi %s sia %s" % (iid, x["c"], x["e"], r["eff"][0], " ".join(r["neg"]) or "-", fmt(r["m"]), fmt(r["sia"])))
        ok = ok and r["neg"] == [setstr(K) for K in neg] and ((r["m"] < -POS) == bool(neg)) and r["eff"][0] == sig
    print("QUICK OK" if ok else "QUICK FAILED")
    return 0 if ok else 1


def compute(jobs):
    print("pyphi " + version("pyphi"))
    cells = build_cells()
    ips = inner_pts(cells)
    tasks = [("cell", c) for c in cells] + [("inner", x) for x in ips]
    cres, ires = {}, {}
    with Pool(jobs) as pool:
        for kind, i, r in pool.imap_unordered(run_task, tasks):
            (cres if kind == "cell" else ires)[i] = r
    ok_n, n1, bad = check_h1()
    F = window_facts()
    an = analyse(cells, cres, ips, ires)
    sc = check_scores(an)
    v = {"H1": ok_n and not bad and all(fn(F) for fn in FACT_CHECKS.values())}
    for k in ("H2", "H3", "H4", "H5", "H6"):
        v[k] = sc[k][0] == sc[k][1] and sc[k][1] > 0
    print("H1: cell and inner rows equal the tables at %d of %d" % (n1 - len(bad), n1))
    for ln in facts_lines(F):
        print(ln)
    npts = sum(x["npts"] for x in an["cells"])
    print("bisection points %d, inner points %d" % (npts, len(an["inner"])))
    print("crossing minus left edge over the %d cells: largest absolute offset %.3e; crossing minus predicted: largest absolute %.3e; final bracket width at most %.3e" % (
        len(an["cells"]), max(abs(x["off_a"]) for x in an["cells"]), max(abs(x["off_pred"]) for x in an["cells"] if x["off_pred"] is not None), max(x["width"] for x in an["cells"])))
    print("")
    print("| cell | window | q rule | q | left edge a | crossing (middle of final bracket) | crossing - a | crossing - predicted | bracket width | min Phi low | min Phi high | sia low | sia high | ends as predicted |")
    print("|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for x in an["cells"]:
        print("| %s | %s | %s | %s | %.12f | %s | %+.3e | %+.3e | %.2e | %s | %s | %s | %s | %s |" % (x["id"], x["w"], x["kind"], x["q"], x["a"], x["cross"], x["off_a"], x["off_pred"], x["width"], fmt(x["lo_m"]), fmt(x["hi_m"]), fmt(x["lo_sia"]), fmt(x["hi_sia"]), "yes" if x["ends_ok"] else "no"))
    print("")
    print("| point | cell | eta | sigma | negative classes | min Phi | sia | as predicted |")
    print("|---|---|---:|---:|---|---:|---:|---|")
    for x in an["inner"]:
        print("| %s | %s | %s | %d | %s | %s | %s | %s |" % (x["id"], x["c"], x["eta"], x["sig"], " ".join(x["neg"]) or "-", fmt(x["m"]), fmt(x["sia"]), "yes" if x["ok"] else "no"))
    eq = sum(x["sia_eq"] for x in an["cells"]) + sum(x["rel"] == 0 for x in an["inner"])
    ab = sum(x["sia_above"] for x in an["cells"]) + sum(x["rel"] == 1 for x in an["inner"])
    be = sum(x["sia_below"] for x in an["cells"]) + sum(x["rel"] == -1 for x in an["inner"])
    print("")
    print("sia against the all-cuts minimum over all %d points: equal at %d, above at %d, below at %d" % (npts + len(an["inner"]), eq, ab, be))
    print("sia equal / above / below: bisection points %d / %d / %d, inner points %d / %d / %d" % (sum(x["sia_eq"] for x in an["cells"]), sum(x["sia_above"] for x in an["cells"]), sum(x["sia_below"] for x in an["cells"]),
          sum(x["rel"] == 0 for x in an["inner"]), sum(x["rel"] == 1 for x in an["inner"]), sum(x["rel"] == -1 for x in an["inner"])))
    print("scores: " + json.dumps(sc))
    print("verdicts: " + ", ".join("%s %s" % (k, "SUPPORTED" if x else "REFUTED") for k, x in v.items()))
    print("tally: %d of %d supported" % (sum(v.values()), len(v)))
    fails = {"h2": [x["id"] for x in an["cells"] if not x["ends_ok"]], "h3": [(x["id"], x["off_a"]) for x in an["cells"] if x["kind"] == "fixed" and abs(x["off_a"]) > TOLX],
             "h4": [(x["id"], x["off_pred"]) for x in an["cells"] if abs(x["off_pred"]) > TOLX], "h5": [x["id"] for x in an["inner"] if not x["ok"]], "h6": [x["id"] for x in an["cells"] if not x["sign_ok"]] + [x["id"] for x in an["inner"] if not x["sign_ok"]]}
    print("failures: " + json.dumps({k: (len(x), x[:8]) for k, x in fails.items()}))
    (HERE / "results").mkdir(parents=True, exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(scores=sc, verdicts=v, analysis=an, failures=fails, h1_bad=bad), separators=(",", ":"), default=str))
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--cells", action="store_true")
    ap.add_argument("--inner", action="store_true")
    ap.add_argument("--formulas", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    if a.cells:
        table_md(CHEAD, [cell_cells(c) for c in build_cells()])
    elif a.inner:
        table_md(IHEAD, [inner_cells(x) for x in inner_pts(build_cells())])
    elif a.formulas:
        for ln in facts_lines(window_facts()):
            print(ln)
    elif a.quick:
        sys.exit(quick())
    elif a.compute:
        sys.exit(compute(a.jobs))
    else:
        sys.exit(2)
