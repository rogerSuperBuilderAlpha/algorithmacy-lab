"""one_voter_cut: Phi as the cheaper of the one-voter cut and the hub cut, tested against the minimum over all cuts (f <= 1/2, state 0...0).

Model as in noise_boundary (#1498) and f_half_rules (#1512): hub S (node 0) reads n voters through a symmetric table t with input noise eta;
voters copy S, flipped with probability q; S's output is flipped with probability p. All nodes start in state 0...0.
A cut class (K, M): K = voters whose voter->S edge is cut, M = voters whose S->voter edge is cut. PyPhi normalises a partition by 1/(number of cut edges).
Closed forms (hypotheses.md): phi_e, phi_c per class; Phi_A = best of the n one-voter cuts and the hub cut; Phi_fam = best of all classes;
both by phi/E with ties (relative 1e-9) to the larger phi. m_tie = the same rule applied to every evaluated PyPhi partition.
Every point records sia and every partition of system_partitions(..., "SET_UNI/BI") through evaluate_partition (cause and effect phi, class, edges).
--quick: formula table check (H1, all 180 points) and three PyPhi points. --compute --jobs 2: all 180 points, scoring H1-H10, writes results/results.json.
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

RULES = {
    "NOR2": (2, (0,)), "AND2": (2, (2,)), "XOR2": (2, (1,)), "XNOR2": (2, (0, 2)),
    "EXACT2OF3": (3, (2,)), "AND3": (3, (3,)), "ATMOST1OF3": (3, (0, 1)), "W02OF3": (3, (0, 2)), "W03OF3": (3, (0, 3)),
    "EXACT2OF4": (4, (2,)), "XOR4": (4, (1, 3)), "ALLSAME4": (4, (0, 4)),
}
CELLS = ((D("0.05"), D("0.15")), (D("0"), D("0.3")), (D("0.25"), D("0.35")))
ETAS = (D("0.08"), D("0.22"), D("0.36"), D("0.46"))
NEAR_CELLS = ((D("0.05"), D("0.49")), (D("0.05"), D("0.499")))
NEAR_ETAS = (D("0.12"), D("0.3"))
QUICK_POINTS = (("NOR2", D("0.05"), D("0.15"), D("0.22")), ("EXACT2OF3", D("0"), D("0.3"), D("0.22")), ("W02OF3", D("0.05"), D("0.499"), D("0.3")))


def lg(x):
    return x.ln() / LN2


def table(name):
    n, w = RULES[name]
    return tuple(1 if bin(x).count("1") in w else 0 for x in range(2**n))


def points():
    pts = [(r, p, q, e) for r in RULES for (p, q) in CELLS for e in ETAS]
    pts += [(r, p, q, e) for r in RULES if RULES[r][0] <= 3 for (p, q) in NEAR_CELLS for e in NEAR_ETAS]
    return pts


def pkey(pt):
    return "%s_%s_%s_%s" % (pt[0], pt[1], pt[2], pt[3])


_E = {}


def edges(n):
    """E(K, M): the largest number of cut edges among PyPhi's SET_UNI/BI partitions with that class."""
    if n not in _E:
        best = {}
        for pt in system_partitions(tuple(range(n + 1)), node_labels=None, partition_scheme="SET_UNI/BI"):
            m = np.array(pt._cut_matrix)
            k = tuple(i - 1 for i in range(1, n + 1) if m[i, 0])
            mm = tuple(i - 1 for i in range(1, n + 1) if m[0, i])
            tot = int(m.sum())
            if (k, mm) not in best or tot > best[(k, mm)]:
                best[(k, mm)] = tot
        _E[n] = best
    return _E[n]


_EMIN = {}


def edges_min(n):
    """Post hoc (not pre-registered): the smallest number of cut edges among partitions of each class. A negative phi is made more negative by fewer edges."""
    if n not in _EMIN:
        best = {}
        for pt in system_partitions(tuple(range(n + 1)), node_labels=None, partition_scheme="SET_UNI/BI"):
            m = np.array(pt._cut_matrix)
            k = tuple(i - 1 for i in range(1, n + 1) if m[i, 0])
            mm = tuple(i - 1 for i in range(1, n + 1) if m[0, i])
            tot = int(m.sum())
            if (k, mm) not in best or tot < best[(k, mm)]:
                best[(k, mm)] = tot
        _EMIN[n] = best
    return _EMIN[n]


def choose_sign_aware(cuts, keys, n):
    """Post hoc: phi/E with E the largest edge count when phi > 0 and the smallest when phi < 0; ties (relative 1e-9) to the larger phi."""
    emin = edges_min(n)
    best = None
    for k in keys:
        phi, _, _, emax = cuts[k]
        nv = phi / (emax if phi > 0 else emin[k])
        if best is None or nv < best[0] - abs(best[0]) * TIE - D("1e-40") or (abs(nv - best[0]) <= abs(best[0]) * TIE + D("1e-40") and phi > best[1]):
            best = (nv, phi, k)
    return best


def posthoc(pts, res):
    out = []
    for pt, r in zip(pts, res):
        if r["null"]:
            continue
        m = model(*pt)
        n, cuts = m["n"], m["cuts"]
        keys_a = [((j,), ()) for j in range(n)] + [(tuple(range(n)), ())]
        a, fm = choose_sign_aware(cuts, keys_a, n), choose_sign_aware(cuts, list(cuts), n)
        out.append(dict(rule=r["rule"], p=r["p"], q=r["q"], eta=r["eta"], positive=r["positive"], phi_a2=float(a[1]), phi_fam2=float(fm[1]),
                        m_tie=r["m_tie"], a_agrees=close(float(a[1]), r["m_tie"]), fam_agrees=close(float(fm[1]), r["m_tie"]),
                        fam_class=[len(fm[2][0]), len(fm[2][1])], min_class=r["m_tie_class"], sia_phi=r["sia_phi"]))
    return out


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
    t, n = table(name), RULES[name][0]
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

    cuts = {}
    for (k, mm), edge in edges(n).items():
        m = len(mm)
        pk, tk = avg(k, 0), avg(k, xs)
        if sig == 1:
            fe = s * p1 * lg(p1 / pk * (2 * g0) ** m)
        else:
            fe = s * (1 - p1) * lg((1 - p1) / (1 - pk) * (2 * g0) ** m)
        fc = pic * lg((1 - T[xs]) / (1 - tk) * (2 * g0) ** m)
        cuts[(k, mm)] = (min(fc, fe), fc, fe, edge)
    return dict(n=n, sig=sig, xs=xs, rho=rho, cuts=cuts, T=T)


def choose(cuts, keys):
    best = None
    for k in keys:
        phi, _, _, e = cuts[k]
        nv = phi / e
        if best is None or nv < best[0] - abs(best[0]) * TIE - D("1e-40") or (abs(nv - best[0]) <= abs(best[0]) * TIE + D("1e-40") and phi > best[1]):
            best = (nv, phi, k)
    return best


def predict(pt):
    m = model(*pt)
    n, cuts = m["n"], m["cuts"]
    keys_a = [((j,), ()) for j in range(n)] + [(tuple(range(n)), ())]
    return m, choose(cuts, keys_a), choose(cuts, list(cuts))


def xs_str(m):
    n = m["n"]
    return "".join(str((m["xs"] >> i) & 1) for i in range(n))


def parse_table():
    rows = {}
    for line in (HERE / "hypotheses.md").read_text(encoding="utf-8").split("\n"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("| ") and len(c) == 12 and c[0] in RULES:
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
        m, a, fm = predict(pt)
        ok = (int(c[4]) == m["sig"] and c[5] == xs_str(m) and abs(float(c[6]) - float(m["rho"])) <= 6e-5
              and close(float(c[7]), float(a[1]), 2e-6, 1e-12) and close(float(c[9]), float(fm[1]), 2e-6, 1e-12)
              and c[8] == "k%dm%d" % (len(a[2][0]), len(a[2][1])) and c[10] == "k%dm%d" % (len(fm[2][0]), len(fm[2][1]))
              and c[11] == ("+" if fm[1] > D("1e-9") else "-"))
        if not ok:
            bad.append((pkey(pt), c[7:11]))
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
    n = RULES[name][0]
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
    """m_tie: among partitions with phi/E within relative 1e-9 of the smallest, the largest phi. Also the exact PyPhi key minimum."""
    nvs = [x[5] / x[2] for x in parts]
    mn = min(nvs)
    near = [i for i, v in enumerate(nvs) if v <= mn + abs(mn) * 1e-9 + 1e-30]
    best = max(near, key=lambda i: parts[i][5])
    exact = min(range(len(parts)), key=lambda i: (parts[i][6], -parts[i][5]))
    return best, near, exact


def analyse(pt, d):
    """Everything scored for one point, from the cached PyPhi record and the decimal formulas."""
    m, a, fm = predict(pt)
    n = m["n"]
    out = dict(rule=pt[0], p=str(pt[1]), q=str(pt[2]), eta=str(pt[3]), null=d["null"], phi_a=float(a[1]), phi_fam=float(fm[1]), cls_a=[len(a[2][0]), len(a[2][1])],
               cls_fam=[len(fm[2][0]), len(fm[2][1])], sig=m["sig"], xs=xs_str(m), rho=float(m["rho"]), sia_phi=d["sia_phi"])
    if d["null"]:
        return out
    parts = d["parts"]
    best, near, exact = tie_min(parts)
    mtie, mexact = parts[best][5], parts[exact][5]
    out.update(m_tie=mtie, m_exact=mexact, m_tie_class=[len(parts[best][0]), len(parts[best][1])], sia_class=[len(d["sia_k"]), len(d["sia_m"])], n_parts=len(parts),
               positive=mtie > POS, near_classes=sorted({(len(parts[i][0]), len(parts[i][1])) for i in near}))
    # H2: class dependence
    grp = {}
    for x in parts:
        grp.setdefault((tuple(x[0]), tuple(x[1])), []).append(x)
    h2 = all(close(y[3], g[0][3]) and close(y[4], g[0][4]) for g in grp.values() for y in g)
    # H3: states
    eff_ok = d["eff_state"] == [m["sig"]] + [0] * n
    cs = d["cause_state"]
    xv = sum(cs[i + 1] << i for i in range(n))
    cause_ok = cs[0] == 0 and abs(m["T"][xv] - min(m["T"].values())) <= D("1e-12")
    # H4: closed forms for the one-voter and hub classes
    h4 = True
    h4_detail = []
    for k in [(j,) for j in range(n)] + [tuple(range(n))]:
        cl = [x for x in parts if tuple(x[0]) == k and not x[1]]
        pf, fc, fe, _ = m["cuts"][(k, ())]
        ok = bool(cl) and close(cl[0][3], float(fc)) and close(cl[0][4], float(fe))
        h4 = h4 and ok
        h4_detail.append([list(k), cl[0][3] if cl else None, float(fc), cl[0][4] if cl else None, float(fe)])
    flagged = abs(a[1] - fm[1]) > D("1e-9") * abs(fm[1])
    out.update(h2=h2, h3=eff_ok and cause_ok, h3_eff=eff_ok, h3_cause=cause_ok, h4=h4, h4_detail=h4_detail, flagged=flagged,
               a_agrees=close(float(a[1]), mtie), fam_agrees=close(float(fm[1]), mtie), a_above=float(a[1]) > mtie)
    # H8
    z = m["sig"] == 0 and m["xs"] == 0
    out["z00"] = z
    if z:
        rho = float(m["rho"])
        out["h8i"] = all(abs(x[3] - rho * x[4]) <= 1e-9 * abs(rho * x[4]) + 1e-14 for x in parts if abs(x[4]) > 1e-12)
        if mtie > POS and abs(rho - 1) > 1e-3:
            out["h8ii"] = (parts[best][3] < parts[best][4]) == (rho < 1)
    # H9, H10
    near_phi = [parts[i][5] for i in near]
    if mtie > POS:
        out["h9a"] = any(close(d["sia_phi"], v) for v in near_phi)
        out["h9b"] = close(d["sia_phi"], mtie)
        want = (len(fm[2][0]), len(fm[2][1]))
        out["h10"] = any((len(parts[i][0]), len(parts[i][1])) == want and close(parts[i][5], mtie) for i in near)
    out["sia_eq_tie"] = close(d["sia_phi"], mtie)
    out["tie_eq_exact"] = close(mtie, mexact, 1e-12, 1e-14)
    return out


def run_point(pt):
    return pkey(pt), evaluate(pt)


def fmt(x):
    return "%+.6e" % x


def score(res):
    nn = [r for r in res if not r["null"]]
    pos = [r for r in nn if r["positive"]]
    q_high = lambda r: float(r["q"]) >= 0.49  # noqa: E731
    sc = {}
    sc["H1"] = None
    sc["H2"] = (sum(r["h2"] for r in nn), len(nn))
    sc["H3"] = (sum(r["h3"] for r in nn), len(nn))
    sc["H4"] = (sum(r["h4"] for r in nn), len(nn))
    h5 = [r for r in nn if (r["a_agrees"] if not r["flagged"] else (r["a_above"] and not r["a_agrees"]))]
    sc["H5"] = (len(h5), len(nn))
    near = [r for r in nn if q_high(r)]
    h6 = [r for r in near if r["fam_agrees"] and (not r["flagged"] or (r["a_above"] and r["m_tie_class"][0] == 0 and r["m_tie_class"][1] >= 2))]
    sc["H6"] = (len(h6), len(near))
    sc["H7"] = (sum(r["fam_agrees"] for r in nn), len(nn))
    z = [r for r in nn if r["z00"]]
    h8a = [r for r in z if r["h8i"]]
    h8b = [r for r in z if "h8ii" in r]
    sc["H8"] = ((len(h8a), len(z)), (sum(r["h8ii"] for r in h8b), len(h8b)))
    sc["H9"] = ((sum(r["h9a"] for r in pos), len(pos)), (sum(r["h9b"] for r in pos if not q_high(r)), len([r for r in pos if not q_high(r)])))
    sc["H10"] = (sum(r["h10"] for r in pos), len(pos))
    return sc


def verdicts(sc, h1):
    v = {"H1": h1[0] == h1[1] and not h1[2]}
    for k in ("H2", "H3", "H4", "H5", "H6", "H7", "H10"):
        v[k] = sc[k][0] == sc[k][1]
    v["H8"] = sc["H8"][0][0] == sc["H8"][0][1] and sc["H8"][1][0] == sc["H8"][1][1]
    v["H9"] = sc["H9"][0][0] == sc["H9"][0][1] and sc["H9"][1][0] == sc["H9"][1][1]
    return v


def quick():
    print("pyphi " + version("pyphi"))
    n, bad = check_h1()
    print("decimal formulas equal the hypotheses.md table (%d points): %s" % (n, "PASS" if not bad else "FAIL %s" % bad[:3]))
    ok = not bad
    for pt in QUICK_POINTS:
        d = evaluate(pt)
        r = analyse(pt, d)
        print("  quick %-9s p=%-5s q=%-5s eta=%-4s Phi_A %s  Phi_fam %s  all-cuts min %s  sia %s  class %s" % (
            pt[0], pt[1], pt[2], pt[3], fmt(r["phi_a"]), fmt(r["phi_fam"]), fmt(r.get("m_tie", float("nan"))), fmt(r["sia_phi"]), r["cls_fam"]))
        ok = ok and not r["null"] and math.isfinite(r["m_tie"])
    print("QUICK OK" if ok else "QUICK FAILED")
    return 0 if ok else 1


def compute(jobs):
    print("pyphi " + version("pyphi"))
    pts = points()
    order = sorted(pts, key=lambda pt: -RULES[pt[0]][0])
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
    print("| rule | p | q | eta | Phi_A | Phi_fam | all-cuts min (tie rule) | all-cuts min (exact key) | sia | sia class k,m | min class k,m | state sig / x* |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|")
    for r in res:
        if r["null"]:
            print("| %s | %s | %s | %s | %s | %s | null | null | %s | | | |" % (r["rule"], r["p"], r["q"], r["eta"], fmt(r["phi_a"]), fmt(r["phi_fam"]), fmt(r["sia_phi"])))
        else:
            print("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %d / %s |" % (
                r["rule"], r["p"], r["q"], r["eta"], fmt(r["phi_a"]), fmt(r["phi_fam"]), fmt(r["m_tie"]), fmt(r["m_exact"]), fmt(r["sia_phi"]),
                r["sia_class"], r["m_tie_class"], r["sig"], r["xs"]))
    print("")
    print("scores: " + json.dumps({k: sc[k] for k in sc if k != "H1"}))
    print("H1 %d/%d" % (n - len(bad), n))
    print("verdicts: " + ", ".join("%s %s" % (k, "SUPPORTED" if val else "REFUTED") for k, val in v.items()))
    print("tally: %d of 10 supported" % sum(v.values()))
    extra = dict(
        sia_differs_from_tie=[(r["rule"], r["p"], r["q"], r["eta"], r["sia_phi"], r["m_tie"]) for r in nn if not r["sia_eq_tie"]],
        tie_differs_from_exact=[(r["rule"], r["p"], r["q"], r["eta"], r["m_tie"], r["m_exact"]) for r in nn if not r["tie_eq_exact"]],
        h5_failures=[(r["rule"], r["p"], r["q"], r["eta"], r["phi_a"], r["m_tie"], r["flagged"]) for r in nn if not (r["a_agrees"] if not r["flagged"] else (r["a_above"] and not r["a_agrees"]))],
        h7_failures=[(r["rule"], r["p"], r["q"], r["eta"], r["phi_fam"], r["m_tie"]) for r in nn if not r["fam_agrees"]],
        h4_failures=[(r["rule"], r["p"], r["q"], r["eta"], r["h4_detail"]) for r in nn if not r["h4"]],
        h3_failures=[(r["rule"], r["p"], r["q"], r["eta"], r["h3_eff"], r["h3_cause"]) for r in nn if not r["h3"]],
        h2_failures=[(r["rule"], r["p"], r["q"], r["eta"]) for r in nn if not r["h2"]],
        h10_failures=[(r["rule"], r["p"], r["q"], r["eta"], r["cls_fam"], r["near_classes"]) for r in pos if not r["h10"]],
        h1_failures=bad)
    print("failures: " + json.dumps({k: (len(x), x[:6]) for k, x in extra.items()}))
    ph = posthoc(pts, res)
    ph_pos = [x for x in ph if x["positive"]]
    ph_neg = [x for x in ph if not x["positive"]]
    print("post hoc (not pre-registered; E = most edges when phi > 0, fewest edges when phi < 0):")
    print("  Phi_fam agrees with the all-cuts minimum at %d/%d points (%d/%d positive, %d/%d not positive)" % (
        sum(x["fam_agrees"] for x in ph), len(ph), sum(x["fam_agrees"] for x in ph_pos), len(ph_pos), sum(x["fam_agrees"] for x in ph_neg), len(ph_neg)))
    print("  Phi_A agrees with the all-cuts minimum at %d/%d points (%d/%d positive, %d/%d not positive)" % (
        sum(x["a_agrees"] for x in ph), len(ph), sum(x["a_agrees"] for x in ph_pos), len(ph_pos), sum(x["a_agrees"] for x in ph_neg), len(ph_neg)))
    print("  sia equals the all-cuts minimum (tie rule) at %d/%d points" % (sum(close(x["sia_phi"], x["m_tie"]) for x in ph), len(ph)))
    print("  Phi_fam misses: " + json.dumps([(x["rule"], x["p"], x["q"], x["eta"], x["phi_fam2"], x["m_tie"]) for x in ph if not x["fam_agrees"]][:8]))
    extra["posthoc"] = ph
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
