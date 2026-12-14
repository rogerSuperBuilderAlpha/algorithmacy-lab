"""sign_aware_edges: the sign-aware edge rule and the all-class closed form (#1517), tested on fresh points (f <= 1/2, state 0...0).

Model as in noise_boundary (#1498), f_half_rules (#1512) and one_voter_cut (#1517): hub S (node 0) reads n voters through a table t with input noise eta;
voters copy S, flipped with probability q; S's output is flipped with probability p. All nodes start in state 0...0.
A cut class (K, M): K = voters whose voter->S edge is cut, M = voters whose S->voter edge is cut. PyPhi normalises a partition by 1/(number of cut edges).
Closed forms (hypotheses.md): phi_e, phi_c per class. Sign-aware rule: phi/E with E = most edges of the class when phi > 0 and fewest when phi < 0;
ties (relative 1e-9) go to the larger phi. Phi_sa = best over all classes, Phi_A = best of the one-voter cuts and the hub cut, Phi_max = the E = most-edges control.
m_tie = the same tie rule on every evaluated PyPhi partition. Every point records sia and every partition of system_partitions(..., "SET_UNI/BI") through evaluate_partition.
--quick: formula table check (H1, all 351 points) and three PyPhi points. --compute --jobs 2: all 351 points, scoring H1-H10, writes results/results.json.
"""
import argparse
import json
import math
import os
import sys
from decimal import Decimal as D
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


RULES = {
    "NS2A": (2, bits(lambda a, b: a and not b, 2)),
    "NOR3": (3, wset(3, (0,))),
    "EVEN3": (3, wset(3, (0, 2))),
    "NS3A": (3, bits(lambda a, b, c: a and (b or c), 3)),
    "NS3B": (3, bits(lambda a, b, c: a ^ (b and c), 3)),
    "NS3C": (3, bits(lambda a, b, c: a and not b and c, 3)),
    "NS3D": (3, bits(lambda a, b, c: (not a and not b) or (a and b and c), 3)),
    "NS3E": (3, fromstr("11000001")),
    "NS3F": (3, fromstr("11000100")),
    "NOR4": (4, wset(4, (0,))),
    "ATMOST1OF4": (4, wset(4, (0, 1))),
    "W03OF4": (4, wset(4, (0, 3))),
    "EVEN4": (4, wset(4, (0, 2, 4))),
    "W034OF4": (4, wset(4, (0, 3, 4))),
    "EXACT1OF4": (4, wset(4, (1,))),
    "NS4A": (4, bits(lambda a, b, c, d: (a and b) or (c and d), 4)),
    "NS4C": (4, fromstr("0011101010010000")),
    "NS4D": (4, fromstr("1001001110110000")),
    "NS4E": (4, fromstr("1010001000010010")),
    "NS4F": (4, fromstr("0000101000011100")),
    "NS4B": (4, bits(lambda a, b, c, d: (not a and not b) or (c and d), 4)),
}
CELLS = ((D("0.1"), D("0.1")), (D("0.2"), D("0.4")), (D("0.35"), D("0.25")))
ETAS = (D("0.06"), D("0.14"), D("0.26"), D("0.34"), D("0.44"))
NEAR_CELLS = ((D("0.15"), D("0.49")), (D("0.15"), D("0.499")))
NEAR_ETAS = (D("0.1"), D("0.38"))
QUICK_POINTS = (("NS2A", D("0.1"), D("0.1"), D("0.14")), ("NS3D", D("0.2"), D("0.4"), D("0.34")), ("NS4B", D("0.1"), D("0.1"), D("0.44")))


def table(name):
    return RULES[name][1]


def nvot(name):
    return RULES[name][0]


def is_sym(name):
    n, t = RULES[name]
    return all(t[x] == t[y] for x in range(2**n) for y in range(2**n) if bin(x).count("1") == bin(y).count("1"))


def points():
    pts = [(r, p, q, e) for r in RULES for (p, q) in CELLS for e in ETAS]
    pts += [(r, p, q, e) for r in RULES if nvot(r) <= 3 for (p, q) in NEAR_CELLS for e in NEAR_ETAS]
    return pts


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


def lab(k, rule):
    kk, mm = k
    if is_sym(rule):
        return "k%dm%d" % (len(kk), len(mm))
    return "K{%s}M{%s}" % (",".join(map(str, kk)), ",".join(map(str, mm)))


def xs_str(m):
    return "".join(str((m["xs"] >> i) & 1) for i in range(m["n"]))


def parse_table():
    rows = {}
    for line in (HERE / "hypotheses.md").read_text(encoding="utf-8").split("\n"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("| ") and len(c) == 13 and c[0] in RULES:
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
            bad.append((pkey(pt), "missing"))
            continue
        m, a, fs, fm = predict(pt)
        ok = (int(c[4]) == m["sig"] and c[5] == xs_str(m) and abs(float(c[6]) - float(m["rho"])) <= 6e-5
              and close(float(c[7]), float(a[1]), 2e-6, 1e-12) and close(float(c[9]), float(fs[1]), 2e-6, 1e-12) and close(float(c[11]), float(fm[1]), 2e-6, 1e-12)
              and c[8] == lab(a[2], pt[0]) and c[10] == lab(fs[2], pt[0]) and c[12] == ("+" if fs[1] > D("1e-9") else "-"))
        if not ok:
            bad.append((pkey(pt), c[7:12]))
    return len(pts), bad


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


def analyse(pt, d):
    m, a, fs, fm = predict(pt)
    n = m["n"]
    out = dict(rule=pt[0], p=str(pt[1]), q=str(pt[2]), eta=str(pt[3]), null=d["null"], phi_a=float(a[1]), phi_sa=float(fs[1]), phi_max=float(fm[1]),
               cls_sa=[len(fs[2][0]), len(fs[2][1])], sig=m["sig"], xs=xs_str(m), rho=float(m["rho"]), sia_phi=d["sia_phi"], sym=is_sym(pt[0]),
               t0=table(pt[0])[0])
    if d["null"]:
        return out
    parts = d["parts"]
    best, near, exact = tie_min(parts)
    mtie, mexact = parts[best][5], parts[exact][5]
    out.update(m_tie=mtie, m_exact=mexact, m_tie_class=[len(parts[best][0]), len(parts[best][1])], sia_class=[len(d["sia_k"]), len(d["sia_m"])], n_parts=len(parts),
               positive=mtie > POS)
    # H2
    grp = {}
    for x in parts:
        grp.setdefault((tuple(x[0]), tuple(x[1])), []).append(x)
    out["h2"] = all(close(y[3], g[0][3]) and close(y[4], g[0][4]) for g in grp.values() for y in g)
    # H3
    eff_ok = d["eff_state"] == [m["sig"]] + [0] * n
    cs = d["cause_state"]
    xv = sum(cs[i + 1] << i for i in range(n))
    cause_ok = cs[0] == 0 and abs(m["T"][xv] - min(m["T"].values())) <= D("1e-12")
    out["h3"] = eff_ok and cause_ok
    out["h3_eff"], out["h3_cause"] = eff_ok, cause_ok
    # H4: every class
    bad4 = []
    for key, g in grp.items():
        pf, fc, fe, _, _ = m["cuts"][key]
        if not (close(g[0][3], float(fc)) and close(g[0][4], float(fe))):
            bad4.append([list(key[0]), list(key[1]), g[0][3], float(fc), g[0][4], float(fe)])
    out["h4"] = not bad4
    out["h4_bad"] = bad4[:3]
    out["n_classes"] = len(grp)
    # H5, H7: predicted class among near-min partitions with phi agreeing with m_tie
    near_ok = [i for i in near if close(parts[i][5], mtie)]
    want_sizes = (len(fs[2][0]), len(fs[2][1]))
    out["sa_agrees"] = close(float(fs[1]), mtie)
    out["h5"] = out["sa_agrees"] and any((len(parts[i][0]), len(parts[i][1])) == want_sizes for i in near_ok)
    out["h7cls"] = any((tuple(parts[i][0]), tuple(parts[i][1])) == fs[2] for i in near_ok)
    out["max_agrees"] = close(float(fm[1]), mtie)
    out["flag_max"] = abs(fs[1] - fm[1]) > D("1e-9") * abs(fs[1])
    out["a_agrees"] = close(float(a[1]), mtie)
    # H10
    hi, lo = edges(n)
    bp = parts[best]
    key = (tuple(bp[0]), tuple(bp[1]))
    out["h10"] = bp[2] == (hi[key] if bp[5] > 0 else lo[key])
    out["sia_eq_tie"] = close(d["sia_phi"], mtie)
    out["tie_eq_exact"] = close(mtie, mexact, 1e-12, 1e-14)
    return out


def run_point(pt):
    return pkey(pt), evaluate(pt)


def fmt(x):
    return "%+.6e" % x


def score(res):
    nn = [r for r in res if not r["null"]]
    sc = {}
    sc["H2"] = (sum(r["h2"] for r in nn), len(nn))
    sc["H3"] = (sum(r["h3"] for r in nn), len(nn))
    sc["H4"] = (sum(r["h4"] for r in nn), len(nn))
    sc["H5"] = (sum(r["h5"] for r in nn), len(nn))
    h6 = [r for r in nn if (r["max_agrees"] if not r["flag_max"] else not r["max_agrees"])]
    sc["H6"] = (len(h6), len(nn))
    ns = [r for r in nn if not r["sym"]]
    sc["H7"] = (sum(r["sa_agrees"] and r["h7cls"] for r in ns), len(ns))
    t1 = [r for r in nn if r["t0"] == 1]
    sc["H8"] = (sum(r["sa_agrees"] for r in t1), len(t1))
    sc["H9"] = (sum(r["sia_eq_tie"] for r in nn), len(nn))
    sc["H10"] = (sum(r["h10"] for r in nn), len(nn))
    return sc


def verdicts(sc, h1):
    v = {"H1": h1[0] == h1[1] and not h1[2]}
    for k in ("H2", "H3", "H4", "H5", "H6", "H7", "H8", "H9", "H10"):
        v[k] = sc[k][0] == sc[k][1]
    return v


def quick():
    print("pyphi " + version("pyphi"))
    n, bad = check_h1()
    print("decimal formulas equal the hypotheses.md table (%d points): %s" % (n, "PASS" if not bad else "FAIL %s" % bad[:3]))
    ok = not bad
    for pt in QUICK_POINTS:
        d = evaluate(pt)
        r = analyse(pt, d)
        print("  quick %-5s p=%-5s q=%-5s eta=%-4s Phi_A %s  Phi_sa %s  Phi_max %s  all-cuts min %s  sia %s  class %s" % (
            pt[0], pt[1], pt[2], pt[3], fmt(r["phi_a"]), fmt(r["phi_sa"]), fmt(r["phi_max"]), fmt(r.get("m_tie", float("nan"))), fmt(r["sia_phi"]), r["cls_sa"]))
        ok = ok and not r["null"] and math.isfinite(r["m_tie"])
    print("QUICK OK" if ok else "QUICK FAILED")
    return 0 if ok else 1


def compute(jobs):
    print("pyphi " + version("pyphi"))
    pts = points()
    order = sorted(pts, key=lambda pt: -nvot(pt[0]))
    with Pool(jobs) as pool:
        for _ in pool.imap_unordered(run_point, order):
            pass
    n, bad = check_h1()
    print("H1: decimal formulas equal the table at %d/%d points" % (n - len(bad), n))
    res = [analyse(pt, evaluate(pt)) for pt in pts]
    nulls = [r for r in res if r["null"]]
    sc = score(res)
    v = verdicts(sc, (n - len(bad), n, bad))
    nn = [r for r in res if not r["null"]]
    pos = [r for r in nn if r["positive"]]
    print("points %d, null %d, positive %d, not positive %d" % (len(res), len(nulls), len(pos), len(nn) - len(pos)))
    print("")
    print("| rule | p | q | eta | Phi_A | Phi_sa | Phi_max | all-cuts min (tie rule) | sia | sia class k,m | min class k,m | state sig / x* |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|")
    for r in res:
        if r["null"]:
            print("| %s | %s | %s | %s | %s | %s | %s | null | %s | | | |" % (r["rule"], r["p"], r["q"], r["eta"], fmt(r["phi_a"]), fmt(r["phi_sa"]), fmt(r["phi_max"]), fmt(r["sia_phi"])))
        else:
            print("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %d / %s |" % (
                r["rule"], r["p"], r["q"], r["eta"], fmt(r["phi_a"]), fmt(r["phi_sa"]), fmt(r["phi_max"]), fmt(r["m_tie"]), fmt(r["sia_phi"]), r["sia_class"], r["m_tie_class"], r["sig"], r["xs"]))
    print("")
    print("scores: " + json.dumps(sc))
    print("verdicts: " + ", ".join("%s %s" % (k, "SUPPORTED" if val else "REFUTED") for k, val in v.items()))
    print("tally: %d of 10 supported" % sum(v.values()))
    extra = dict(
        sia_differs_from_tie=[(r["rule"], r["p"], r["q"], r["eta"], r["sia_phi"], r["m_tie"]) for r in nn if not r["sia_eq_tie"]],
        tie_differs_from_exact=[(r["rule"], r["p"], r["q"], r["eta"], r["m_tie"], r["m_exact"]) for r in nn if not r["tie_eq_exact"]],
        h5_failures=[(r["rule"], r["p"], r["q"], r["eta"], r["phi_sa"], r["m_tie"]) for r in nn if not r["h5"]],
        h4_failures=[(r["rule"], r["p"], r["q"], r["eta"], r["h4_bad"]) for r in nn if not r["h4"]],
        h3_failures=[(r["rule"], r["p"], r["q"], r["eta"], r["h3_eff"], r["h3_cause"]) for r in nn if not r["h3"]],
        h2_failures=[(r["rule"], r["p"], r["q"], r["eta"]) for r in nn if not r["h2"]],
        h6_failures=[(r["rule"], r["p"], r["q"], r["eta"], r["phi_max"], r["m_tie"], r["flag_max"]) for r in nn if not ((not r["flag_max"] and r["max_agrees"]) or (r["flag_max"] and not r["max_agrees"]))],
        h10_failures=[(r["rule"], r["p"], r["q"], r["eta"]) for r in nn if not r["h10"]],
        a_misses=[(r["rule"], r["p"], r["q"], r["eta"], r["phi_a"], r["m_tie"], r["positive"]) for r in nn if not r["a_agrees"]],
        h1_failures=bad)
    print("failures: " + json.dumps({k: (len(x), x[:6]) for k, x in extra.items()}))
    (HERE / "results").mkdir(parents=True, exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(scores=sc, verdicts=v, points=res, extra=extra), separators=(",", ":"), default=str))
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    sys.exit(quick() if a.quick else compute(a.jobs) if a.compute else 2)
