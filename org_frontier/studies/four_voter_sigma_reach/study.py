"""four_voter_sigma_reach: which of the 770 four-voter points that need all four voters (#1538) can the hub's effect state sigma match, at some (p, q)?

Model as in #1517-#1543: hub S (node 0) reads four voters through a 16-entry table t with input noise eta; voters copy S, flipped with probability q; S's output is flipped with probability p; state 0,0,0,0,0.
Closed form (as #1543 with n = 4): P1 = p + (1 - 2p) tau0(eta), F = p + (1 - 2p) f, f = (number of ones in t)/16, c(q) = log2(2 / (1 + (q/(1-q))^4)), h0(x, F) = x log2(x/F) - (1-x) log2((1-x)/(1-F)).
The hub's effect state is 1 iff h0(P1, F) + c (2 P1 - 1) > 0 (hypotheses.md has the rest). Two-number test: rho = (tau0 - f)/(1/2 - f) (the position of P1 between F and 1/2; the same for every p and q).
--quick checks the prediction tables, the formula identities and four PyPhi points; --compute --jobs 2 evaluates every PyPhi point (sia and every SET_UNI/BI partition) and scores the hypotheses;
--table prints the class table, --points prints the PyPhi point table, --formulas prints the formula scans.
"""
import argparse
import collections
import json
import os
import sys
from decimal import Decimal as D
from decimal import getcontext
from importlib.metadata import version
from itertools import combinations, permutations
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402

getcontext().prec = 50
LN2 = D(2).ln()
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed
POS = 1e-9
RHO_SUP = LN2 / (1 + LN2)
N = 4


def lg(x):
    return x.ln() / LN2


def ones(t):
    return bin(t).count("1")


def bitstr(t):
    return "".join(str((t >> y) & 1) for y in range(16))


def fromstr(b):
    return sum(int(ch) << y for y, ch in enumerate(b))


def f_of(t):
    return D(ones(t)) / 16


def tau0(t, e):
    """P(hub output 1 | all four voters read 0) with p = 0: the table applied through input noise eta."""
    tot = D(0)
    for y in range(16):
        if (t >> y) & 1:
            k = bin(y).count("1")
            tot += e ** k * (1 - e) ** (4 - k)
    return tot


def c_of(q):
    return lg(D(2) / (1 + (q / (1 - q)) ** 4))


def h0(x, big_f):
    return x * lg(x / big_f) - (1 - x) * lg((1 - x) / (1 - big_f))


def p1f(t, p, e):
    return p + (1 - 2 * p) * tau0(t, e), p + (1 - 2 * p) * f_of(t)


def sigma_direct(t, p, q, e):
    """The hub's effect state from ii(1) > ii(0), no root finding."""
    x, big_f = p1f(t, p, e)
    c = c_of(q)
    return 1 if h0(x, big_f) + c * (2 * x - 1) > 0 else 0


def cstar(t, p, e):
    """For f < 1/2 and F < P1 < 1/2: the hub reads 1 iff c(q) < c* = h0(P1, F)/(1 - 2 P1)."""
    x, big_f = p1f(t, p, e)
    return h0(x, big_f) / (1 - 2 * x)


def qstar(c):
    """The q at which c(q) = c: r^4 = 2^(1 - c) - 1, q = r/(1 + r); 0 when c >= 1."""
    if c >= 1:
        return D(0)
    r = (D(2) ** (1 - c) - 1) ** (D(1) / 4)
    return r / (1 + r)


def orient(t, s):
    """The complement of the table swaps the hub's output readings: sigma becomes 1 - sigma, the gains G_K are unchanged. Return the representative with f <= 1/2 and its sign."""
    return (t ^ 0xFFFF, -s) if ones(t) > 8 else (t, s)


def rho_of(t, e):
    return (tau0(t, e) - f_of(t)) / (D(1) / 2 - f_of(t))


def needed_sigma(s):
    return 1 if s == 1 else 0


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


def two_number(t, s, e):
    """The two-number test: (reachable?, why). Uses tau0 and f only."""
    tt, ss = orient(t, s)
    if ones(tt) == 8:
        t0 = tau0(tt, e)
        return ((t0 > D(1) / 2) == (ss == 1) and t0 != D(1) / 2), "half"
    rho = rho_of(tt, e)
    if ss == 1:
        return (rho > 0), ("sigma1-need" if rho <= 0 else "sigma1")
    if rho <= 0:
        return True, "always0"
    if rho >= RHO_SUP:
        return False, "rho-high"
    return True, "cond"


# ---------------------------------------------------------------- the 770 points (formulas only, as #1538 scan4)
def subsets(n):
    return [K for s in range(1, n + 1) for K in combinations(range(n), s)]


def quad_only_points():
    """All 65536 four-voter tables, both signs, eta = 0.01 ... 0.49: the points where no single voter, no pair and no triple moves the hub's reading toward sigma but all four together do. Returns [(t, s, eta_hundredths)]."""
    sets = subsets(N)
    idx = {S: i for i, S in enumerate(sets)}
    NT = 2 ** 16
    tt = ((np.arange(NT)[:, None] >> np.arange(16)[None, :]) & 1).astype(np.float64)
    out = []
    for ek in range(1, 50):
        eta = ek / 100.0
        m = np.zeros((16, len(sets)))
        for y in range(16):
            for si, S in enumerate(sets):
                w, sg = 1.0, 1
                for i in range(N):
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
            out += [(int(x), s, ek) for x in np.nonzero(sel)[0]]
    return out


PERMS = list(permutations(range(4)))


def permute(t, pm):
    out = 0
    for y in range(16):
        y2 = 0
        for i in range(4):
            if (y >> i) & 1:
                y2 |= 1 << pm[i]
        if (t >> y2) & 1:
            out |= 1 << y
    return out


def canon(t, s):
    best = None
    for pm in PERMS:
        t2 = permute(t, pm)
        for comp in (0, 1):
            key = (t2 ^ 0xFFFF, -s) if comp else (t2, s)
            if best is None or key < best:
                best = key
    return best


_PTS = None


def pts770():
    global _PTS
    if _PTS is None:
        _PTS = quad_only_points()
    return _PTS


def classes():
    """The 770 points grouped by symmetry (voter relabelling and table complement): {(canonical (t, s), eta_hundredths): [points]}."""
    cl = collections.defaultdict(list)
    for t, s, ek in pts770():
        cl[(canon(t, s), ek)].append((t, s, ek))
    return cl


def class_rows():
    """One row per class: representative with f <= 1/2 (smallest table), orientation sign, number of the 770 points, formula facts."""
    rows = []
    for (c, ek), v in classes().items():
        reps = sorted(orient(t, s) + (ek,) for t, s, ek in v)
        t, s, _ = reps[0]
        rows.append((t, s, ek, len(v)))
    rows.sort(key=lambda r: (r[2], r[0], r[1]))
    return rows


# ---------------------------------------------------------------- PyPhi points
PQ_R = (D("0.05"), D("0.3"))
PQ_U = ((D("0.05"), D("0.001")), (D("0.05"), D("0.2")), (D("0.45"), D("0.001")), (D("0.45"), D("0.2")))
CORNER = (D("0.495"), D("0.0005"))


def qfmt(x):
    return D(str(round(float(x), 4)))


def build_points():
    """Per class and per orientation (a = the f <= 1/2 representative, b = its complement): reachable classes get two (p, q) cells, one just inside the region (q = 0.9 q*) and one outside (q = min(1.1 q*, halfway to 1/2)); other classes get four corner-style cells."""
    pts = []
    for ci, (t, s, ek, n) in enumerate(class_rows(), 1):
        e = D(ek) / 100
        ok, why = two_number(t, s, e)
        cells = []
        if ok and why == "cond":
            for p in PQ_R:
                qs = qstar(cstar(t, p, e))
                cells.append((p, qfmt(D("0.9") * qs), "R-in"))
                cells.append((p, qfmt(min(D("1.1") * qs, (qs + D("0.5")) / 2)), "R-out"))
        else:
            cells += [(p, q, "U") for p, q in PQ_U]
            if why == "rho-high":
                cells.append((CORNER[0], CORNER[1], "U-corner"))
        for orient_name, tt, ss in (("a", t, s), ("b", t ^ 0xFFFF, -s)):
            for p, q, g in cells:
                pts.append((ci, orient_name, tt, p, q, e, g))
    return pts


def pkey(pt):
    return "%s_%s_%s_%s" % (bitstr(pt[2]), pt[3], pt[4], pt[5])


def need_sigma_pt(pt):
    """Sigma the point needs (orientation a keeps the sign of the class, b flips it)."""
    ci, o, t, p, q, e, g = pt
    cr = class_rows()[ci - 1]
    s = cr[1] if o == "a" else -cr[1]
    return needed_sigma(s)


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
    return sig, {K: s * (avg_k(T, K, 0) - T[0]) for K in subsets(4)}


# ---------------------------------------------------------------- tables (predictions, hypotheses.md)
CHEAD = ["class", "table (voter order 0123, entries for voter-read states 0..15)", "s", "eta", "points of the 770", "ones/16", "rho", "two-number test", "reachable", "c*(p=0.0001)", "q*(p=0.2)", "q*(p=0.495)"]
PHEAD = ["point", "class", "orient", "table", "p", "q", "eta", "group", "needs sigma", "sigma (direct)", "sigma (c < c*)", "in region", "negative classes", "set-only", "quad-only"]


def class_row_cells(ci):
    t, s, ek, n = class_rows()[ci - 1]
    e = D(ek) / 100
    ok, why = two_number(t, s, e)
    rho = rho_of(t, e) if ones(t) != 8 else None
    if why == "cond":
        cs0 = "%.6f" % cstar(t, D("0.0001"), e)
        q2 = "%.6f" % qstar(cstar(t, D("0.2"), e))
        q3 = "%.6f" % qstar(cstar(t, D("0.495"), e))
    else:
        cs0 = q2 = q3 = "-"
    return ["c%02d" % ci, bitstr(t), "%+d" % s, str(e), str(n), str(ones(t)), "-" if rho is None else "%.6f" % rho, why, "yes" if ok else "no", cs0, q2, q3]


def setstr(K):
    return "".join(map(str, K))


def point_cells(i, pt):
    ci, o, t, p, q, e, g = pt
    sd = sigma_direct(t, p, q, e)
    sc = sigma_closed(t, p, q, e)
    sig, G = gains(t, p, q, e)
    neg = [K for K in G if G[K] > D("1e-9")]
    single = any(len(K) == 1 for K in neg)
    so = (not single) and any(len(K) > 1 for K in neg)
    qo = neg == [(0, 1, 2, 3)]
    need = need_sigma_pt(pt)
    return ["p%03d" % i, "c%02d" % ci, o, bitstr(t), str(p), str(q), str(e), g, str(need), str(sd), str(sc), "yes" if sd == need else "no",
            " ".join(setstr(K) for K in neg) or "-", "yes" if so else "no", "yes" if qo else "no"]


def class_table():
    return [class_row_cells(i + 1) for i in range(len(class_rows()))]


def point_table():
    return [point_cells(i + 1, pt) for i, pt in enumerate(build_points())]


def table_md(head, rows):
    print("| " + " | ".join(head) + " |")
    print("|" + "---|" * len(head))
    for r in rows:
        print("| " + " | ".join(r) + " |")


def parse_rows(prefix, ncol):
    rows = {}
    for line in (HERE / "hypotheses.md").read_text(encoding="utf-8").split("\n"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("| " + prefix) and len(c) == ncol and c[0] not in ("class", "point"):
            rows[c[0]] = c
    return rows


def check_h1():
    ct, pt = parse_rows("c", len(CHEAD)), parse_rows("p", len(PHEAD))
    bad = []
    for r in class_table():
        if ct.get(r[0]) != r:
            bad.append(r[0])
    pts = build_points()
    for i, p in enumerate(pts):
        r = point_cells(i + 1, p)
        if pt.get(r[0]) != r:
            bad.append(r[0])
    return len(ct) == len(class_rows()) and len(pt) == len(pts), len(class_rows()) + len(pts), bad


# ---------------------------------------------------------------- formula facts (no PyPhi)
PG = [D("0.0001")] + [D(k) / 200 for k in range(1, 100)] + [D("0.4999")]
QG = [D(x) for x in ("0.0005", "0.001", "0.002", "0.005", "0.01", "0.02", "0.05", "0.1", "0.2", "0.3", "0.4", "0.45", "0.49", "0.499", "0.4999")]
PS_BRUTE = (D("0.0001"), D("0.01"), D("0.05"), D("0.1"), D("0.2"), D("0.3"), D("0.4"), D("0.45"), D("0.495"), D("0.4999"))


def brute_reach(t, s, e):
    need = needed_sigma(s)
    for p in PS_BRUTE:
        for q in QG:
            if sigma_direct(t, p, q, e) == need:
                return True
    return False


def formula_facts():
    pts = pts770()
    n = len(pts)
    per_sign = collections.Counter(s for _, s, _ in pts)
    tables = len({t for t, _, _ in pts})
    cl = classes()
    ps = set(pts)
    pairs = sum(1 for (t, s, ek) in pts if (t ^ 0xFFFF, -s, ek) in ps)
    status = collections.Counter()
    t2 = {}
    brute_cache = {}
    agree = 0
    by_key = {}
    for t, s, ek in pts:
        e = D(ek) / 100
        ok, why = two_number(t, s, e)
        tt, ss = orient(t, s)
        key = (bitstr(tt), ss, ek)
        if key not in brute_cache:
            brute_cache[key] = brute_reach(tt, ss, e)
        agree += brute_cache[key] == ok
        status[(why, ok)] += 1
        t2[(t, s, ek)] = (ok, why)
    reach = sum(1 for v in t2.values() if v[0])
    # region checks for the reachable classes
    rows = class_rows()
    cstar_max, qmin, qmax, mono, lattice_ok, lattice_n = D(0), D(1), D(0), True, 0, 0
    rho_reach_max, rho_unreach_min_cond = D(0), D(1)
    for t, s, ek, nn in rows:
        e = D(ek) / 100
        ok, why = two_number(t, s, e)
        if why == "rho-high":
            rho_unreach_min_cond = min(rho_unreach_min_cond, rho_of(t, e))
        if not (ok and why == "cond"):
            continue
        rho_reach_max = max(rho_reach_max, rho_of(t, e))
        prev = None
        for p in PG:
            cs = cstar(t, p, e)
            if p == PG[0]:
                cstar_max = max(cstar_max, cs)
            qs = qstar(cs)
            qmin, qmax = min(qmin, qs), max(qmax, qs)
            if prev is not None and not (cs <= prev):
                mono = False
            prev = cs
        for p in (D("0.0001"), D("0.05"), D("0.2"), D("0.4"), D("0.495")):
            qs = qstar(cstar(t, p, e))
            for q in (qs * D("0.5"), qs * D("0.99"), qs * D("1.01"), (qs + D("0.5")) / 2):
                lattice_n += 1
                lattice_ok += (sigma_direct(t, p, q, e) == 0) == (q <= qs) and sigma_closed(t, p, q, e) == sigma_direct(t, p, q, e)
    return dict(n=n, per_sign=dict(per_sign), tables=tables, classes=len(cl), pairs=pairs, status={"%s/%s" % k: v for k, v in sorted(status.items())}, reach=reach, brute_agree=(agree, n),
                brute_classes=len(brute_cache), cstar_max=cstar_max, qmin=qmin, qmax=qmax, cstar_monotone=mono, lattice=(lattice_ok, lattice_n), rho_reach_max=rho_reach_max, rho_unreach_min=rho_unreach_min_cond)


def facts_lines(F):
    return ["the 770 points: %d (sign +1: %d, -1: %d), %d distinct tables, %d symmetry classes of (table, eta), %d of the 770 have their complement point (complement table, opposite sign, same eta) in the set" % (
                F["n"], F["per_sign"][1], F["per_sign"][-1], F["tables"], F["classes"], F["pairs"]),
            "two-number test: " + "; ".join("%s -> %d" % (k, v) for k, v in F["status"].items()) + "; reachable %d of %d, unreachable %d" % (F["reach"], F["n"], F["n"] - F["reach"]),
            "two-number test against a brute-force search for the needed sigma over %d (p, q) cells for each of the %d distinct (table, sign, eta) after complementing to f <= 1/2: %d of %d points agree" % (len(PS_BRUTE) * len(QG), F["brute_classes"], F["brute_agree"][0], F["brute_agree"][1]),
            "reachable classes: largest rho %.6f (rho_sup = ln2/(1+ln2) = %.6f); smallest rho among the unreachable classes with rho above 0 %.6f; largest c*(p = 0.0001) %.6f; q* on the p grid from %.6f to %.6f; c* decreasing in p on the %d-point grid: %s" % (
                F["rho_reach_max"], RHO_SUP, F["rho_unreach_min"], F["cstar_max"], F["qmin"], F["qmax"], len(PG), F["cstar_monotone"]),
            "region lattice: sigma = 0 iff q <= q*(p), and the closed form equals the direct sigma, at %d of %d lattice points" % F["lattice"]]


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

    ci, o, t, p, q, e = pt[:6]
    f = CACHE / (pkey(pt) + ".json")
    if f.exists():
        return json.loads(f.read_text())
    tpm = tpm_of(t, float(e), float(p), float(q))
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
    ci, o, t, p, q, e, g = pt
    sig, G = gains(t, p, q, e)
    sc = sigma_closed(t, p, q, e)
    need = need_sigma_pt(pt)
    pneg = [K for K in G if G[K] > D("1e-9")]
    out = dict(id="p%03d" % (i + 1), cls="c%02d" % ci, orient=o, group=g, p=str(p), q=str(q), eta=str(e), need=need, sig=sig, null=d["null"], sia_phi=d["sia_phi"], in_region=(sig == need),
               pred_neg=[setstr(K) for K in pneg])
    out["h8"] = d["eff_state"] == [sig, 0, 0, 0, 0] and sc == sig
    if d["null"]:
        out.update(h9=False, h11=False, neg=False, neg_classes=[], quad_only=False, meas_single=False, signs="")
        return out
    parts = d["parts"]
    out["h8"] = out["h8"] and min(x[3] for x in parts) >= -1e-12
    best, near = tie_min(parts)
    mtie = parts[best][5]
    out.update(m_tie=mtie, neg=mtie < -POS, sia_neg=d["sia_phi"] < -POS, sia_eq_min=close(d["sia_phi"], mtie), sia_k=d["sia_k"], sia_m=d["sia_m"], min_k=parts[best][0], min_m=parts[best][1])
    cls = {}
    for x in parts:
        if not x[1]:
            cls[tuple(x[0])] = x[4]
    out["h9"] = len(cls) == 15 and all((cls[K] < -1e-9) == (G[K] > D("1e-9")) for K in G)
    negs = sorted((K for K in cls if cls[K] < -1e-9), key=lambda K: (len(K), K))
    out["neg_classes"] = [setstr(K) for K in negs]
    out["signs"] = "".join("1" if cls[K] < -1e-9 else "0" for K in subsets(4))
    out["meas_single"] = any(len(K) == 1 for K in negs)
    out["meas_set_only"] = out["neg"] and not out["meas_single"] and any(len(K) > 1 for K in negs)
    out["quad_only"] = negs == [(0, 1, 2, 3)]
    out["h11"] = out["neg"] and out["sia_neg"]
    if g == "R-in":
        out["h6"] = out["quad_only"] and out["meas_set_only"]
    else:
        out["h7"] = (not out["quad_only"]) and out["meas_single"]
    return out


def run_point(pt):
    return pkey(pt), evaluate(pt)


def pair_check(res):
    by = collections.defaultdict(dict)
    for r in res:
        by[(r["cls"], r["p"], r["q"], r["group"])][r["orient"]] = r
    ok, n, bad = 0, 0, []
    for k, v in sorted(by.items()):
        n += 1
        a, b = v["a"], v["b"]
        good = a["sig"] != b["sig"] and a.get("signs") == b.get("signs") and a.get("quad_only") == b.get("quad_only") and not a["null"] and not b["null"]
        ok += good
        if not good:
            bad.append(k)
    return ok, n, bad


FACT_CHECKS = {
    "H2": lambda F: F["n"] == 770 and F["per_sign"] == {1: 385, -1: 385} and F["tables"] == 260 and F["classes"] == 73 and F["pairs"] == 770,
    "H3": lambda F: F["reach"] == 324 and F["status"] == {"cond/True": 324, "half/False": 36, "rho-high/False": 128, "sigma1-need/False": 282},
    "H4": lambda F: F["brute_agree"] == (770, 770),
    "H5": lambda F: "%.6f" % F["rho_reach_max"] == "0.398400" and "%.6f" % F["cstar_max"] == "0.958011" and F["cstar_monotone"] and "%.6f" % F["qmin"] == "0.293060" and "%.6f" % F["qmax"] == "0.499018" and F["lattice"] == (640, 640),
}


def score(res, F):
    nn = [r for r in res if not r["null"]]

    def cnt(k):
        s = [r for r in nn if k in r]
        return (sum(r[k] for r in s), len(s))
    pc = pair_check(res)
    sc = {"H6": cnt("h6"), "H7": cnt("h7"), "H8": (sum(r["h8"] for r in res), len(res)), "H9": (sum(r["h9"] for r in res), len(res)), "H10": pc[:2], "H11": (sum(r["h11"] for r in res), len(res))}
    return sc, pc


def run_lines(res):
    lines = ["| point | class | orient | group | p | q | eta | needs sigma | sigma | negative classes | quad-only | all-cuts min | sia |", "|---|---|---|---|---:|---:|---:|---:|---:|---|---|---:|---:|"]
    for r in res:
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %d | %d | %s | %s | %s | %s |" % (r["id"], r["cls"], r["orient"], r["group"], r["p"], r["q"], r["eta"], r["need"], r["sig"], " ".join(r["neg_classes"]) or "-",
                                                                                          "yes" if r["quad_only"] else "no", fmt(r["m_tie"]), fmt(r["sia_phi"])))
    return lines


def quick_points():
    pts = build_points()
    want = ["R-in", "R-out", "U", "U-corner"]
    out = []
    for g in want:
        for i, pt in enumerate(pts):
            if pt[6] == g and pt[1] == "a" and pt[0] >= 3:
                out.append((i, pt))
                break
    return out


def quick():
    print("pyphi " + version("pyphi"))
    ok_n, n, bad = check_h1()
    print("predictions equal the hypotheses.md tables (%d class rows and point rows): %s" % (n, "PASS" if ok_n and not bad else "FAIL %s" % bad[:3]))
    ok = ok_n and not bad
    F = formula_facts()
    for ln in facts_lines(F):
        print("  " + ln)
    fc = {k: bool(fn(F)) for k, fn in FACT_CHECKS.items()}
    print("  formula checks " + ", ".join("%s %s" % (k, "PASS" if v else "FAIL") for k, v in fc.items()))
    ok = ok and all(fc.values())
    for i, pt in quick_points():
        r = analyse(i, pt, evaluate(pt))
        print("  quick %s %s p=%s q=%s eta=%s: needs sigma %d, sigma %d, negative classes: %s  quad-only %s  all-cuts min %s  sia %s" % (
            r["id"], r["group"], pt[3], pt[4], pt[5], r["need"], r["sig"], " ".join(r["neg_classes"]) or "-", "yes" if r["quad_only"] else "no", fmt(r["m_tie"]), fmt(r["sia_phi"])))
        ok = ok and not r["null"] and r["h8"] and r["h9"] and r["h11"] and (r["h6"] if "h6" in r else r["h7"])
    print("QUICK OK" if ok else "QUICK FAILED")
    return 0 if ok else 1


def compute(jobs):
    print("pyphi " + version("pyphi"))
    pts = build_points()
    with Pool(jobs) as pool:
        for _ in pool.imap_unordered(run_point, pts):
            pass
    ok_n, n1, bad = check_h1()
    res = [analyse(i, pt, evaluate(pt)) for i, pt in enumerate(pts)]
    F = formula_facts()
    fc = {k: bool(fn(F)) for k, fn in FACT_CHECKS.items()}
    sc, pc = score(res, F)
    v = {"H1": ok_n and not bad, "H2": fc["H2"], "H3": fc["H3"], "H4": fc["H4"], "H5": fc["H5"]}
    for k in ("H6", "H7", "H8", "H9", "H10", "H11"):
        v[k] = sc[k][0] == sc[k][1] and sc[k][1] > 0
    nn = [r for r in res if not r["null"]]
    print("H1: class rows and point rows equal the table at %d of %d" % (n1 - len(bad), n1))
    for ln in facts_lines(F):
        print(ln)
    print("points %d, null %d, Phi negative %d; in region (sigma = needed) %d; quad-only (measured) %d; set-only %d" % (len(res), len(res) - len(nn), sum(r["neg"] for r in nn), sum(r["in_region"] for r in res), sum(r["quad_only"] for r in nn), sum(r["meas_set_only"] for r in nn)))
    for g in ("R-in", "R-out", "U", "U-corner"):
        s = [r for r in nn if r["group"] == g]
        print("group %s: %d points, quad-only %d, a single class negative %d, sigma = needed %d" % (g, len(s), sum(r["quad_only"] for r in s), sum(r["meas_single"] for r in s), sum(r["in_region"] for r in s)))
    sia = [r for r in nn if not r["sia_eq_min"]]
    print("sia against the all-cuts minimum: equal at %d of %d points; sia above the minimum at %d; largest gap %s" % (len(nn) - len(sia), len(nn), len(sia), fmt(max((r["sia_phi"] - r["m_tie"] for r in nn), default=0.0))))
    print("")
    for ln in run_lines(res):
        print(ln)
    print("")
    print("scores: " + json.dumps(sc))
    print("verdicts: " + ", ".join("%s %s" % (k, "SUPPORTED" if x else "REFUTED") for k, x in v.items()))
    print("tally: %d of %d supported" % (sum(v.values()), len(v)))
    fails = {k: [r["id"] for r in nn if r.get(k) is False] for k in ("h6", "h7", "h9", "h11")}
    fails["h8"] = [r["id"] for r in res if not r["h8"]]
    fails["h10"] = ["%s %s %s %s" % k for k in pc[2]]
    fails["sia_not_min"] = [(r["id"], r["sia_phi"], r["m_tie"]) for r in sia]
    print("failures: " + json.dumps({k: (len(x), x[:6]) for k, x in fails.items()}))
    (HERE / "results").mkdir(parents=True, exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(scores=sc, verdicts=v, points=res, failures=fails, h1_bad=bad), separators=(",", ":"), default=str))
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--classes", action="store_true")
    ap.add_argument("--points", action="store_true")
    ap.add_argument("--formulas", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    if a.classes:
        table_md(CHEAD, class_table())
    elif a.points:
        table_md(PHEAD, point_table())
    elif a.formulas:
        for ln in facts_lines(formula_facts()):
            print(ln)
    elif a.quick:
        sys.exit(quick())
    elif a.compute:
        sys.exit(compute(a.jobs))
    else:
        sys.exit(2)
