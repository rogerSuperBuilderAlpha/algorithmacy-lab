"""four_voter_eta_windows: exact eta windows for the 22 four-voter "need all four voters" classes of #1538 (770 points on its 0.01 eta grid), and which windows the hub's own reading sigma allows.

Model as in #1517-#1545: hub S (node 0) reads four voters through a 16-entry table t with input noise eta; voters copy S flipped with probability q; S's output is flipped with probability p; state 0,0,0,0,0.
The gain of a voter set K is G_K = s (1 - 2p) (average of tau over the states of K, others 0, minus tau(0)), tau_x(eta) = the table's output chance when the voters read x. Each g_K is a polynomial in eta of degree at most 4,
so the eta set where no set of fewer than four voters has a gain above 0 and all four have one is a union of intervals whose ends are roots of integer polynomials (found exactly: square-free part, Sturm count, 50-digit Newton).
--quick checks the tables in hypotheses.md, the exact scan and four PyPhi points; --compute --jobs 2 evaluates every PyPhi point (sia and every SET_UNI/BI partition), runs the independent float scan and scores the hypotheses;
--windows, --edges and --points print the tables; --formulas prints the exact-scan facts and the float scan.
"""
import argparse
import os
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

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


def sigma_closed(t, p, q, e):
    if ones(t) > 8:
        return 1 - sigma_closed(t ^ 0xFFFF, p, q, e)
    if ones(t) == 8:
        return 1 if tau0(t, e) > D(1) / 2 else 0
    x, big_f = p1f(t, p, e)
    if x >= D(1) / 2:
        return 1
    if x <= big_f:
        return 0
    return 1 if c_of(q) < h0(x, big_f) / (1 - 2 * x) else 0


def qfmt(x):
    return D(str(round(float(x), 4)))


def efmt(x):
    return x.quantize(D("0.000001"))


PR_ALL = (D("0.05"), D("0.3"))
PR_RHO = (D("0.495"),)
PQ_U = ((D("0.05"), D("0.001")), (D("0.05"), D("0.2")), (D("0.45"), D("0.001")), (D("0.45"), D("0.2")))
PQ_UE = ((D("0.05"), D("0.2")), (D("0.45"), D("0.001")))
_PTS = None


def build_points():
    """The PyPhi points: per window and orientation (a = the oriented representative, b = its complement)."""
    global _PTS
    if _PTS is not None:
        return _PTS
    pts = []
    dropped = []
    for r in window_list():
        t0, s0 = r["t"], r["s"]
        a, b = r["a"], r["b"]
        orients = (("a", t0, s0), ("b", t0 ^ 0xFFFF, -s0))
        rc = r["reach"]
        if rc:
            rb = rc[1]
            w = rb - a
            dl = efmt(w / 10)
            rho_end = "rho_sup" in rc[3]
            plist = PR_RHO if rho_end else PR_ALL
            specs = [("L", "in", efmt(a) + dl, PR_ALL), ("L", "out", efmt(a) - dl, PR_ALL), ("R", "in", efmt(rb) - dl, plist), ("R", "out", efmt(rb) + dl, plist), ("M", "mid", efmt((a + rb) / 2), PR_ALL)]
            ein = {"L": efmt(a) + dl, "R": efmt(rb) - dl, "M": efmt((a + rb) / 2)}
            kind = {"L": "tau0=f", "R": "rho_sup" if rho_end else "K", "M": "-"}
            for edge, role, eta, ps in specs:
                for p in ps:
                    qs = qstar(cstar(t0, p, ein[edge]))
                    if qs <= 0:
                        dropped.append((r["id"], edge, role, str(p)))
                        continue
                    q = qfmt(D("0.9") * qs)
                    for on, tt, ss in orients:
                        pts.append(dict(w=r["id"], o=on, t=tt, s=ss, p=p, q=q, e=eta, role=role, edge=edge, kind=kind[edge], grp="reach"))
        else:
            w = b - a
            dl = efmt(w / 10)
            for p, q in PQ_U:
                for on, tt, ss in orients:
                    pts.append(dict(w=r["id"], o=on, t=tt, s=ss, p=p, q=q, e=efmt((a + b) / 2), role="mid", edge="M", kind="-", grp="U"))
            for edge, role, eta in (("L", "in", efmt(a) + dl), ("L", "out", efmt(a) - dl), ("R", "in", efmt(b) - dl), ("R", "out", efmt(b) + dl)):
                for p, q in PQ_UE:
                    for on, tt, ss in orients:
                        pts.append(dict(w=r["id"], o=on, t=tt, s=ss, p=p, q=q, e=eta, role=role, edge=edge, kind="tau0=f" if edge == "L" else "K", grp="U"))
    _PTS = (pts, dropped)
    return _PTS


def pkey(pt):
    return "%s_%s_%s_%s" % (bitstr(pt["t"]), pt["p"], pt["q"], pt["e"])


_WIN = {}


def win_of(wid):
    if not _WIN:
        for r in window_list():
            _WIN[r["id"]] = r
    return _WIN[wid]


def in_window(pt):
    r = win_of(pt["w"])
    return r["a"] < pt["e"] < r["b"]


def point_cells(i, pt):
    t, p, q, e = pt["t"], pt["p"], pt["q"], pt["e"]
    sd = sigma_direct(t, p, q, e)
    sc = sigma_closed(t, p, q, e)
    sig, G = gains(t, p, q, e)
    neg = [K for K in G if G[K] > D("1e-9")]
    qo = neg == [FULL]
    need = needed_sigma(pt["s"])
    return ["p%03d" % i, pt["w"], pt["o"], bitstr(t), str(p), str(q), str(e), pt["role"], pt["edge"], pt["kind"], str(need), str(sd), str(sc), "yes" if in_window(pt) else "no", "yes" if sd == need else "no",
            " ".join(setstr(K) for K in neg) or "-", "yes" if qo else "no"]


PHEAD = ["point", "window", "orient", "table", "p", "q", "eta", "role", "edge", "edge kind", "needs sigma", "sigma (direct)", "sigma (c < c*)", "in quad window", "sigma = needed", "negative classes", "quad-only"]


def point_table():
    return [point_cells(i + 1, pt) for i, pt in enumerate(build_points()[0])]


def table_md(head, rows):
    print("| " + " | ".join(head) + " |")
    print("|" + "---|" * len(head))
    for r in rows:
        print("| " + " | ".join(r) + " |")


# ---------------------------------------------------------------- tables in hypotheses.md
def parse_rows(prefix, ncol, skip):
    rows = {}
    for line in (HERE / "hypotheses.md").read_text(encoding="utf-8").split("\n"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("| " + prefix) and len(c) == ncol and c[0] not in skip:
            rows[c[0]] = c
    return rows


def check_h1():
    wt, et, pt = parse_rows("w", len(WHEAD), ("window",)), None, parse_rows("p", len(PHEAD), ("point",))
    et = parse_rows("w", len(EHEAD), ("window",))
    bad = []
    W = window_list()
    for r in W:
        if wt.get(r["id"]) != window_cells(r):
            bad.append("W" + r["id"])
        if et.get(r["id"]) != edge_cells(r):
            bad.append("E" + r["id"])
    pts = build_points()[0]
    for i, p in enumerate(pts):
        r = point_cells(i + 1, p)
        if pt.get(r[0]) != r:
            bad.append(r[0])
    return len(wt) == len(W) and len(et) == len(W) and len(pt) == len(pts), len(W) * 2 + len(pts), bad


# ---------------------------------------------------------------- formula facts (no PyPhi)
def formula_facts():
    size, res = scan()
    W = window_list()
    ac = all_canon()
    bits_all = ((np.arange(65536)[:, None] >> np.arange(16)[None, :]) & 1).astype(np.int64)
    tau_sum = np.einsum("ty,xyk->tk", bits_all, BASIS)  # sum over the 16 reads x of tau_x(eta): should be the constant "number of ones"
    ident = int(np.sum((tau_sum[:, 0] == bits_all.sum(1)) & (tau_sum[:, 1:] == 0).all(1)))
    ng = {w["key"]: len(w["grid"]) for w in W}
    per_sign, tabs = collections.Counter(), set()
    for s in (1, -1):
        ct, cs = ac[s]
        for t in range(65536):
            n = ng.get((int(ct[t]), int(cs[t])), 0)
            if n:
                per_sign[s] += n
                tabs.add(t)
    pts = sum(per_sign.values())
    widths = [w["b"] - w["a"] for w in W]
    left_tau = sum(1 for w in W if "tau0=f" in w["ta"] and "g0123" in w["ta"])
    reach = [w for w in W if w["reach"]]
    reach_pts = sum(w["size"] * sum(1 for k in w["grid"] if w["reach"][0] < D(k) / 100 < w["reach"][1]) for w in reach)
    rho_w = [w for w in reach if "rho_sup" in w["reach"][3]]
    k_w = [w for w in reach if "rho_sup" not in w["reach"][3]]
    ends = sorted({dstr(w["reach"][1]) for w in rho_w})
    s_plus = [w for w in W if w["s"] == 1]
    half = [w for w in W if w["n1"] == 8]
    rho_total = sum(w["size"] * len(w["grid"]) for w in rho_w)
    rho_reach = sum(w["size"] * sum(1 for k in w["grid"] if w["reach"][0] < D(k) / 100 < w["reach"][1]) for w in rho_w)
    rho_k_max = max((tau0(w["t"], w["reach"][1]) - f_of(w["t"])) / (D(1) / 2 - f_of(w["t"])) for w in k_w)
    return dict(ident=ident, pairs=sum(size.values()), classes=len(size), windows=len(W), win_single=all(len(r["quad"]) == 1 for r in res.values() if r["quad"]), widths=(min(widths), max(widths)),
                grid_all=all(w["grid"] for w in W), grid_range=(min(len(w["grid"]) for w in W), max(len(w["grid"]) for w in W)), left_tau=left_tau, pts=pts, per_sign=dict(per_sign), tables=len(tabs),
                wk=sum(len(w["grid"]) for w in W), reach_w=len(reach), reach_s=sorted({(w["s"], w["n1"] < 8) for w in reach}), reach_pts=reach_pts, rho_w=len(rho_w), k_w=len(k_w), ends=ends,
                eta_min=min(w["a"] for w in reach), eta_max=max(w["reach"][1] for w in reach), third=abs(max(w["reach"][1] for w in reach) - D(1) / 3) < D("1e-40"),
                splus_pts=sum(w["size"] * len(w["grid"]) for w in s_plus), half_pts=sum(w["size"] * len(w["grid"]) for w in half), rho_high=rho_total - rho_reach, rho_k_max=rho_k_max,
                n_splus=len(s_plus), n_half=len(half), n_rho_total=rho_total)


def facts_lines(F):
    return ["all 65536 tables: the sum over the 16 reads of tau_x(eta) is the constant (ones in the table), so the full set's gain is s (1 - 2p) (f - tau0), f = ones/16: %d of 65536" % F["ident"],
            "(table, sign) pairs %d in %d symmetry classes; classes with a quad-only window: %d, each with one window: %s" % (F["pairs"], F["classes"], F["windows"], F["win_single"]),
            "the %d windows: left edge is the root of tau0 = f at %d of %d; widths from %s to %s; every window holds a grid eta: %s (%d to %d grid values each)" % (
                F["windows"], F["left_tau"], F["windows"], dstr(F["widths"][0]), dstr(F["widths"][1]), F["grid_all"], F["grid_range"][0], F["grid_range"][1]),
            "exact evaluation at eta = k/100, k = 1..49: %d points (sign +1: %d, -1: %d), %d distinct tables, %d (window, k) classes" % (F["pts"], F["per_sign"][1], F["per_sign"][-1], F["tables"], F["wk"]),
            "reachable windows: %d of %d (oriented sign -1 and f < 1/2: %s), %d of the %d grid points; %d end at rho_sup (ends %s), %d end where a smaller voter set's gain turns positive" % (
                F["reach_w"], F["windows"], F["reach_s"] == [(-1, True)], F["reach_pts"], F["pts"], F["rho_w"], ", ".join(F["ends"]), F["k_w"]),
            "reachable eta from %s to %s (the upper end is 1/3 to 40 digits: %s); rho at the end of the %d windows that end at a smaller set: at most %s (rho_sup = %s)" % (
                dstr(F["eta_min"]), dstr(F["eta_max"]), F["third"], F["k_w"], dstr(F["rho_k_max"], 6), dstr(RHO_SUP, 6)),
            "unreachable grid points: %d + %d + %d = %d (oriented sign +1 in %d windows, f = 1/2 in %d window, rho above rho_sup in the %d windows that end at rho_sup)" % (
                F["splus_pts"], F["half_pts"], F["rho_high"], F["splus_pts"] + F["half_pts"] + F["rho_high"], F["n_splus"], F["n_half"], F["rho_w"])]


FACT_CHECKS = {
    "H2": lambda F: F["pairs"] == 131072 and F["classes"] == 3984 and F["windows"] == 22 and F["win_single"] and F["grid_all"] and F["pts"] == 770 and F["per_sign"] == {1: 385, -1: 385} and F["tables"] == 260 and F["wk"] == 73,
    "H3": lambda F: F["ident"] == 65536 and F["left_tau"] == 22,
    "H4": lambda F: F["reach_w"] == 12 and F["reach_s"] == [(-1, True)] and F["reach_pts"] == 324 and F["rho_w"] == 7 and F["k_w"] == 5 and F["third"] and F["splus_pts"] == 282 and F["half_pts"] == 36 and F["rho_high"] == 128,
}


# ---------------------------------------------------------------- dense independent float scan (H5)
def subsets4():
    return [K for s in range(1, 5) for K in combinations(range(4), s)]


def quad_only_float(etas):
    """Float scan in the style of #1538: all 65536 tables, both signs: no set of fewer than four voters has a gain above 1e-12, the full set does. Returns {(t, s, k)}."""
    sets = subsets4()
    idx = {S: i for i, S in enumerate(sets)}
    tt = ((np.arange(65536)[:, None] >> np.arange(16)[None, :]) & 1).astype(np.float64)
    out = set()
    for ek, eta in enumerate(etas):
        m = np.zeros((16, len(sets)))
        for y in range(16):
            for si, S in enumerate(sets):
                w, sg = 1.0, 1
                for i in range(4):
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
            lower = np.stack([flip[:, idx[K]] for K in sets if len(K) < 4], 1).any(1)
            sel = ~lower & flip[:, idx[(0, 1, 2, 3)]]
            out |= {(int(x), s, ek) for x in np.nonzero(sel)[0]}
    return out


def dense_check():
    etas = [(2 * k + 1) / 4000 for k in range(1000)]
    fl = quad_only_float(etas)
    ac = all_canon()
    size, res = scan()
    W = window_list()
    flk = {((int(ac[s][0][t]), int(ac[s][1][t])), ek) for t, s, ek in fl}
    wk = set()
    for w in W:
        a, b = float(w["a"]), float(w["b"])
        for ek, eta in enumerate(etas):
            if a < eta < b:
                wk.add((w["key"], ek))
    cnt_w = sum(size[k] for k, ek in wk)
    return len(fl), cnt_w, flk == wk


def dense_line(r):
    return "independent float scan at 1000 off-grid eta (eta = (2k+1)/4000): %d points; the exact windows give %d; the same (class, eta) sets: %s" % r


# ---------------------------------------------------------------- PyPhi
def close(a, b, rel=1e-6, ab=1e-9):
    return abs(a - b) <= max(ab, rel * max(abs(a), abs(b)))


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
        mt = np.array(r.partition._cut_matrix)
        d.update(null=False, sia_phi=float(r.phi), sia_k=[i - 1 for i in range(1, 5) if mt[i, 0]], sia_m=[i - 1 for i in range(1, 5) if mt[0, i]], sia_edges=int(mt.sum()))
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
    best = max(near, key=lambda i: parts[i][5])
    return best, near


def analyse(i, pt, d):
    t, p, q, e = pt["t"], pt["p"], pt["q"], pt["e"]
    sig, G = gains(t, p, q, e)
    sc = sigma_closed(t, p, q, e)
    need = needed_sigma(pt["s"])
    pneg = [K for K in G if G[K] > D("1e-9")]
    out = dict(id="p%03d" % (i + 1), w=pt["w"], orient=pt["o"], grp=pt["grp"], role=pt["role"], edge=pt["edge"], kind=pt["kind"], p=str(p), q=str(q), eta=str(e), need=need, sig=sig, null=d["null"], sia_phi=d["sia_phi"],
               in_window=in_window(pt), pred_neg=[setstr(K) for K in pneg], pred_quad=pneg == [FULL])
    out["h9"] = d["eff_state"] == [sig, 0, 0, 0, 0] and sc == sig
    if d["null"]:
        out.update(h10=False, neg=False, neg_classes=[], quad_only=False, signs="", meas_single=False)
        return out
    parts = d["parts"]
    out["h9"] = out["h9"] and min(x[3] for x in parts) >= -1e-12
    best, near = tie_min(parts)
    mtie = parts[best][5]
    out.update(m_tie=mtie, neg=mtie < -POS, sia_neg=d["sia_phi"] < -POS, sia_eq_min=close(d["sia_phi"], mtie), sia_k=d["sia_k"], sia_m=d["sia_m"], min_k=parts[best][0], min_m=parts[best][1])
    cls = {}
    for x in parts:
        if not x[1]:
            cls[tuple(x[0])] = x[4]
    out["h10"] = len(cls) == 15 and all((cls[K] < -1e-9) == (G[K] > D("1e-9")) for K in G)
    negs = sorted((K for K in cls if cls[K] < -1e-9), key=lambda K: (len(K), K))
    out["neg_classes"] = [setstr(K) for K in negs]
    out["signs"] = "".join("1" if cls[K] < -1e-9 else "0" for K in SETS)
    out["meas_single"] = any(len(K) == 1 for K in negs)
    out["quad_only"] = negs == [FULL]
    if pt["grp"] == "reach" and pt["role"] in ("in", "mid"):
        out["h6"] = out["quad_only"] and sig == need
        out["h12"] = out["neg"] and out["sia_neg"] and out["sia_eq_min"]
    elif pt["grp"] == "reach":
        out["h7"] = not out["quad_only"]
    else:
        out["h8"] = not out["quad_only"]
    return out


def run_point(pt):
    return pkey(pt), evaluate(pt)


def pair_check(res):
    by = collections.defaultdict(dict)
    for r in res:
        by[(r["w"], r["p"], r["q"], r["eta"], r["role"], r["edge"])][r["orient"]] = r
    ok, n, bad = 0, 0, []
    for k, v in sorted(by.items()):
        n += 1
        a, b = v["a"], v["b"]
        good = a["sig"] != b["sig"] and a.get("signs") == b.get("signs") and a.get("quad_only") == b.get("quad_only") and not a["null"] and not b["null"]
        ok += good
        if not good:
            bad.append(k)
    return ok, n, bad


def score(res):
    nn = [r for r in res if not r["null"]]

    def cnt(k):
        s = [r for r in nn if k in r]
        return (sum(r[k] for r in s), len(s))
    pc = pair_check(res)
    sc = {"H6": cnt("h6"), "H7": cnt("h7"), "H8": cnt("h8"), "H9": (sum(r["h9"] for r in res), len(res)), "H10": (sum(r["h10"] for r in res), len(res)), "H11": pc[:2], "H12": cnt("h12")}
    return sc, pc


def run_lines(res):
    lines = ["| point | window | orient | role | edge | p | q | eta | needs sigma | sigma | negative classes | quad-only | all-cuts min | sia |", "|---|---|---|---|---|---:|---:|---:|---:|---:|---|---|---:|---:|"]
    for r in res:
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %s | %d | %d | %s | %s | %s | %s |" % (r["id"], r["w"], r["orient"], r["role"], r["edge"], r["p"], r["q"], r["eta"], r["need"], r["sig"], " ".join(r["neg_classes"]) or "-",
                                                                                              "yes" if r["quad_only"] else "no", fmt(r["m_tie"]) if "m_tie" in r else "-", fmt(r["sia_phi"])))
    return lines


QUICK_SPEC = (("w06", "mid", "M", "-"), ("w11", "out", "R", "rho_sup"), ("w21", "out", "R", "K"), ("w13", "mid", "M", "-"))


def quick_points():
    pts = build_points()[0]
    out = []
    for spec in QUICK_SPEC:
        for i, pt in enumerate(pts):
            if (pt["w"], pt["role"], pt["edge"], pt["kind"]) == spec and pt["o"] == "a":
                out.append((i, pt))
                break
    return out


def quick():
    print("pyphi " + version("pyphi"))
    ok_n, n, bad = check_h1()
    print("predictions equal the hypotheses.md tables (%d window, edge and point rows): %s" % (n, "PASS" if ok_n and not bad else "FAIL %s" % bad[:3]))
    ok = ok_n and not bad
    F = formula_facts()
    for ln in facts_lines(F):
        print("  " + ln)
    fc = {k: bool(fn(F)) for k, fn in FACT_CHECKS.items()}
    print("  formula checks " + ", ".join("%s %s" % (k, "PASS" if v else "FAIL") for k, v in fc.items()))
    ok = ok and all(fc.values())
    for i, pt in quick_points():
        r = analyse(i, pt, evaluate(pt))
        print("  quick %s %s %s %s p=%s q=%s eta=%s: needs sigma %d, sigma %d, negative classes: %s  quad-only %s  all-cuts min %s  sia %s" % (
            r["id"], r["w"], r["role"], r["edge"], pt["p"], pt["q"], pt["e"], r["need"], r["sig"], " ".join(r["neg_classes"]) or "-", "yes" if r["quad_only"] else "no", fmt(r["m_tie"]), fmt(r["sia_phi"])))
        ok = ok and not r["null"] and r["h9"] and r["h10"] and r["quad_only"] == r["pred_quad"] and r["neg_classes"] == r["pred_neg"]
    print("QUICK OK" if ok else "QUICK FAILED")
    return 0 if ok else 1


def compute(jobs):
    print("pyphi " + version("pyphi"))
    pts = build_points()[0]
    with Pool(jobs) as pool:
        for _ in pool.imap_unordered(run_point, pts):
            pass
    ok_n, n1, bad = check_h1()
    res = [analyse(i, pt, evaluate(pt)) for i, pt in enumerate(pts)]
    F = formula_facts()
    dc = dense_check()
    fc = {k: bool(fn(F)) for k, fn in FACT_CHECKS.items()}
    fc["H5"] = dc[0] == 14954 and dc[1] == 14954 and dc[2]
    sc, pc = score(res)
    v = {"H1": ok_n and not bad, "H2": fc["H2"], "H3": fc["H3"], "H4": fc["H4"], "H5": fc["H5"]}
    for k in ("H6", "H7", "H8", "H9", "H10", "H11", "H12"):
        v[k] = sc[k][0] == sc[k][1] and sc[k][1] > 0
    nn = [r for r in res if not r["null"]]
    print("H1: window, edge and point rows equal the table at %d of %d" % (n1 - len(bad), n1))
    for ln in facts_lines(F):
        print(ln)
    print(dense_line(dc))
    print("points %d, null %d, Phi negative %d; sigma = needed %d; quad-only (measured) %d" % (len(res), len(res) - len(nn), sum(r["neg"] for r in nn), sum(r["sig"] == r["need"] for r in res), sum(r["quad_only"] for r in nn)))
    for g, ro in (("reach", "in"), ("reach", "mid"), ("reach", "out"), ("U", "in"), ("U", "mid"), ("U", "out")):
        s = [r for r in nn if r["grp"] == g and r["role"] == ro]
        print("group %s %s: %d points, quad-only %d, sigma = needed %d, no class negative %d, Phi negative %d" % (g, ro, len(s), sum(r["quad_only"] for r in s), sum(r["sig"] == r["need"] for r in s), sum(not r["neg_classes"] for r in s), sum(r["neg"] for r in s)))
    sia_eq = [r for r in nn if r["sia_eq_min"]]
    above = [r for r in nn if not r["sia_eq_min"] and r["sia_phi"] > r["m_tie"]]
    below = [r for r in nn if not r["sia_eq_min"] and r["sia_phi"] < r["m_tie"]]
    print("sia against the all-cuts minimum: equal at %d of %d points; sia above the minimum (less negative) at %d; below at %d; sign of sia Phi matches at %d" % (len(sia_eq), len(nn), len(above), len(below), sum(r["neg"] == r["sia_neg"] for r in nn)))
    print("")
    for ln in run_lines(res):
        print(ln)
    print("")
    print("scores: " + json.dumps(sc))
    print("verdicts: " + ", ".join("%s %s" % (k, "SUPPORTED" if x else "REFUTED") for k, x in v.items()))
    print("tally: %d of %d supported" % (sum(v.values()), len(v)))
    fails = {k: [r["id"] for r in nn if r.get(k) is False] for k in ("h6", "h7", "h8", "h10", "h12")}
    fails["h9"] = [r["id"] for r in res if not r["h9"]]
    fails["h11"] = ["%s %s %s %s %s %s" % k for k in pc[2]]
    fails["sia_not_min"] = [(r["id"], r["sia_phi"], r["m_tie"]) for r in nn if not r["sia_eq_min"]]
    print("failures: " + json.dumps({k: (len(x), x[:6]) for k, x in fails.items()}))
    (HERE / "results").mkdir(parents=True, exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(scores=sc, verdicts=v, points=res, failures=fails, h1_bad=bad), separators=(",", ":"), default=str))
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--windows", action="store_true")
    ap.add_argument("--edges", action="store_true")
    ap.add_argument("--points", action="store_true")
    ap.add_argument("--formulas", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    if a.windows:
        table_md(WHEAD, [window_cells(r) for r in window_list()])
    elif a.edges:
        table_md(EHEAD, [edge_cells(r) for r in window_list()])
    elif a.points:
        table_md(PHEAD, point_table())
    elif a.formulas:
        for ln in facts_lines(formula_facts()):
            print(ln)
        print(dense_line(dense_check()))
    elif a.quick:
        sys.exit(quick())
    elif a.compute:
        sys.exit(compute(a.jobs))
    else:
        sys.exit(2)
