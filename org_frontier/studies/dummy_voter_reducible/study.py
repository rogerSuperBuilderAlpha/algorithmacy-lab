"""dummy_voter_reducible (FS-52): why a voter the rule ignores makes the input-noise hub reducible.

cm[i][j] = 1 iff node j's TPM column depends on node i. A dummy voter D (table ignores it) has an all-zero cm row, so the system is not
strongly connected and PyPhi's sia returns a null analysis (Phi = 0). The directed cut D -> rest severs no connection, so even without that
short circuit the minimum over cuts is 0.
--quick: set sizes, H1/H2 (cm and strong connectivity, no sia), one dummy and one no-dummy sia check.
--compute: H3-H8, 2 workers, every PyPhi value cached.
"""
import argparse
import itertools
import json
import math
import random
import sys
from fractions import Fraction
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import connectivity, new_big_phi  # noqa: E402
from pyphi.models.cuts import Cut  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402

TOL = 1e-9
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed; lets an interrupted run resume
ETAS = (0.10, 0.30, 0.45, 0.49)
CETAS = (0.10, 0.30, 0.45)
A_TABLES = [((1, 2, 2, 4), 4), ((1, 1, 3, 3), 3), ((1, 2, 2, 2), 2), ((1, 2, 2, 4, 4), 6), ((1, 2, 2, 2, 2), 4),
            ((1, 1, 1, 4, 4), 4), ((1, 2, 2, 2, 4), 4), ((1, 2, 2, 4, 4), 4), ((1, 1, 3, 3, 3), 3), ((1, 2, 2, 2, 2), 2)]


def table_of(w, q):
    n = len(w)
    return tuple(int(sum(wi * ((x >> i) & 1) for i, wi in enumerate(w)) >= q) for x in range(2 ** n))


def canon(t, n):
    best = None
    for p in itertools.permutations(range(n)):
        u = [0] * (2 ** n)
        for x in range(2 ** n):
            y = 0
            for i in range(n):
                if (x >> i) & 1:
                    y |= 1 << p[i]
            u[y] = t[x]
        u = tuple(u)
        if best is None or u < best:
            best = u
    return best


def dummies(t, n):
    return [i for i in range(n) if all(t[x] == t[x ^ (1 << i)] for x in range(2 ** n))]


def nm(n, w, q):
    return "n%d_w%sq%d" % (n, "".join(map(str, w)), q)


def sets():
    """A (10 dummy tables of #1489), B (18 fresh dummy), C (22 fresh no-dummy), D (8 reduced tables with predicted onset)."""
    A = [dict(name=nm(len(w), w, q), n=len(w), table=list(table_of(w, q))) for w, q in A_TABLES]
    oldd = {(d["n"], canon(tuple(d["table"]), d["n"])) for d in A}
    found = {}
    for n, mx in ((3, 6), (4, 6), (5, 5)):
        for w in itertools.combinations_with_replacement(range(1, mx + 1), n):
            for q in range(1, sum(w) + 1):
                t = table_of(w, q)
                f = Fraction(sum(t), 2 ** n)
                if not (0 < f < 1):
                    continue
                if n == 5 and not dummies(t, n):
                    continue
                c = (n, canon(t, n))
                if c in oldd:
                    continue
                cur = found.get(c)
                if cur is None or (sum(w), w) < (sum(cur["w"]), tuple(cur["w"])):
                    found[c] = dict(n=n, w=list(w), q=q, table=list(t))
    L = sorted(found.values(), key=lambda d: (d["n"], nm(d["n"], d["w"], d["q"])))
    for d in L:
        d["name"] = nm(d["n"], d["w"], d["q"])
        d["dummy"] = len(dummies(tuple(d["table"]), d["n"]))
    dum = [d for d in L if d["dummy"] > 0]
    non = [d for d in L if d["dummy"] == 0]
    r = random.Random(52)
    dum3 = [d for d in dum if d["n"] <= 4]
    dum5 = [d for d in dum if d["n"] == 5]
    r.shuffle(dum5)
    dum5 = sorted(dum5[:40], key=lambda d: d["name"])
    non3 = [d for d in non if d["n"] == 3]
    non4 = [d for d in non if d["n"] == 4]
    r.shuffle(non4)
    non4 = sorted(non4[:24], key=lambda d: d["name"])
    B, C = dum3 + dum5, non3 + non4
    for d in A:
        d["dummy"] = len(dummies(tuple(d["table"]), d["n"]))
    # D: delete dummy voters
    seen = {}
    for d in A + B:
        t, n = tuple(d["table"]), d["n"]
        keep = [i for i in range(n) if i not in dummies(t, n)]
        m = len(keep)
        red = []
        for y in range(2 ** m):
            x = 0
            for j, i in enumerate(keep):
                if (y >> j) & 1:
                    x |= 1 << i
            red.append(t[x])
        f = Fraction(sum(red), 2 ** m)
        if m < 2 or not (Fraction(1, 2) < f < 1):
            continue
        c = (m, canon(tuple(red), m))
        if c in seen:
            seen[c]["from"].append(d["name"])
        else:
            seen[c] = dict(n=m, table=list(c[1]), f=str(f), **{"from": [d["name"]]})
    D = list(seen.values())
    for i, r_ in enumerate(D):
        r_["name"] = "r%d_f%s_%d" % (r_["n"], r_["f"].replace("/", "o"), i + 1)
        r_["eta_star"] = root(tuple(r_["table"]), r_["n"])
    return A, B, C, D


def p1(t, n, e):
    return sum(t[x] * e ** bin(x).count("1") * (1 - e) ** (n - bin(x).count("1")) for x in range(2 ** n))


def ii(p, u):
    return p * (math.log2(p / u) + 1) if p > 0 else 0.0


def gap(t, n, e):
    a, f = p1(t, n, e), sum(t) / 2 ** n
    return ii(a, f) - ii(1 - a, 1 - f)


def root(t, n):
    prev, k = 1e-6, 1
    while prev < 0.5 - 1e-4:
        cur = min(1e-6 + k * 1e-4, 0.5 - 1e-9)
        if gap(t, n, cur) > 0:
            lo, hi = prev, cur
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (lo, m) if gap(t, n, m) > 0 else (m, hi)
            return hi
        prev, k = cur, k + 1
    return None


def cm_numeric(tpm):
    nn = tpm.shape[1]
    cm = np.zeros((nn, nn), dtype=int)
    for j in range(nn):
        for i in range(nn):
            if any(abs(tpm[s, j] - tpm[s ^ (1 << i), j]) > 1e-12 for s in range(2 ** nn)):
                cm[i, j] = 1
    return cm


def net_for(t, n, e):
    tpm = input_tpm(t, n, e)
    return pyphi.Network(tpm, cm=cm_numeric(tpm))


def states(n):
    return [(s,) + (p,) * n for p in (0, 1) for s in (0, 1)]


def fmt(st):
    return "".join(map(str, st))


def sia_record(net, st, n):
    r = new_big_phi.sia(pyphi.Subsystem(net, st, nodes=tuple(range(n + 1))))
    return dict(phi=float(r.phi), sia_class=type(r).__name__, reasons=[str(x) for x in getattr(r, "reasons", None) or []],
                partition=str(getattr(r, "partition", "")).replace("\n", " "))


def cached(key, fn):
    f = CACHE / (key + ".json")
    if f.exists():
        return json.loads(f.read_text())
    d = fn()
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def edges_check(d, e):
    """H1 for one table at one eta: expected cm structure."""
    n, t = d["n"], tuple(d["table"])
    cm = cm_numeric(input_tpm(t, n, e))
    dum = set(dummies(t, n)) if e != 0.5 else set(range(n))
    ok = True
    for i in range(n):
        node = i + 1
        ok &= bool(cm[0][node] == 1)  # S -> voter
        ok &= bool(cm[node][0] == (0 if i in dum else 1))  # voter -> S iff not a dummy
        ok &= bool(cm[node][node] == 0 and all(cm[node][j] == 0 for j in range(1, n + 1)))  # voters feed only S
        if i in dum:
            ok &= bool(not cm[node].any())  # zero row
    ok &= bool(cm[0][0] == 0)
    return ok, connectivity.is_strong(cm, tuple(range(n + 1)))


def t_dummy(task):
    d, e, st = task
    n, t = d["n"], tuple(d["table"])
    return dict(kind="H3", name=d["name"], eta=e, state=fmt(st), **cached(f"H3_{d['name']}_{e}_{fmt(st)}", lambda: sia_record(net_for(t, n, e), st, n)))


def t_nodummy(task):
    d, e = task
    n, t = d["n"], tuple(d["table"])
    return dict(kind="H4" if e != 0.5 else "H7", name=d["name"], eta=e, state="0" * (n + 1),
                **cached(f"H4_{d['name']}_{e}", lambda: sia_record(net_for(t, n, e), (0,) * (n + 1), n)))


def t_nocircuit(task):
    d, e = task
    n, t = d["n"], tuple(d["table"])

    def run():
        orig = connectivity.is_strong
        connectivity.is_strong = lambda *a, **k: True
        try:
            return sia_record(net_for(t, n, e), (0,) * (n + 1), n)
        finally:
            connectivity.is_strong = orig
    return dict(kind="H5", name=d["name"], eta=e, **cached(f"H5_{d['name']}_{e}", run))


def t_cuts(task):
    d, e = task
    n, t = d["n"], tuple(d["table"])
    dum = [i + 1 for i in dummies(t, n)]
    rest = tuple(i for i in range(n + 1) if i not in dum)
    st = (0,) * (n + 1)
    net = net_for(t, n, e)
    nodes = tuple(range(n + 1))

    def rep(cut):
        s = pyphi.Subsystem(net, st, nodes=nodes, cut=cut)
        return np.asarray(s.effect_repertoire(nodes, nodes)), np.asarray(s.cause_repertoire(nodes, nodes))
    e0, c0 = rep(None)
    e1, c1 = rep(Cut(tuple(dum), rest))  # D -> rest
    e2, c2 = rep(Cut(rest, tuple(dum)))  # rest -> D
    return dict(kind="H6", name=d["name"], eta=e, d_to_rest_effect_diff=float(np.abs(e1 - e0).max()),
                d_to_rest_cause_diff=float(np.abs(c1 - c0).max()), rest_to_d_effect_diff=float(np.abs(e2 - e0).max()),
                rest_to_d_cause_diff=float(np.abs(c2 - c0).max()))


def t_reduced(task):
    d, hi = task
    n, t = d["n"], tuple(d["table"])
    e = d["eta_star"] + (5e-6 if hi else -5e-6)
    return dict(kind="H8", name=d["name"], side="hi" if hi else "lo", eta=e, **cached(f"H8_{d['name']}_{e!r}", lambda: sia_record(net_for(t, n, e), (0,) * (n + 1), n)))


def quick():
    A, B, C, D = sets()
    print(f"sets: A {len(A)}, B {len(B)}, C {len(C)}, D {len(D)}", flush=True)
    ok1 = ok2 = True
    n1 = 0
    for d in A + B + C:
        for e in CETAS + (0.49, 0.5):
            ok, strong = edges_check(d, e)
            ok1 &= ok
            expect = (d["dummy"] == 0) and e != 0.5
            ok2 &= (strong == expect)
            n1 += 1
    print(f"H1 cm structure over {n1} (table, eta) pairs: {'PASS' if ok1 else 'FAIL'}", flush=True)
    print(f"H2 strong connectivity iff no dummy voter and eta < 0.5: {'PASS' if ok2 else 'FAIL'}", flush=True)
    dd = B[0]
    r1 = sia_record(net_for(tuple(dd["table"]), dd["n"], 0.45), (0,) * (dd["n"] + 1), dd["n"])
    t2 = table_of((1, 1), 1)
    r2 = sia_record(net_for(t2, 2, 0.45), (0, 0, 0), 2)
    print(f"dummy table {dd['name']} at eta 0.45: Phi = {r1['phi']:.9f}, {r1["sia_class"]}, reasons {r1['reasons']}", flush=True)
    print(f"no-dummy 1of2 at eta 0.45: Phi = {r2['phi']:.9f}, {r2["sia_class"]}", flush=True)
    if not (ok1 and ok2 and abs(r1["phi"]) < TOL and abs(r2["phi"] + 0.073026422) < 1e-8 and (len(A), len(B), len(C), len(D)) == (10, 18, 22, 8)):
        raise SystemExit("QUICK CHECK FAILED")
    print("QUICK OK")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    print(f"pyphi {version('pyphi')}", flush=True)
    if a.quick:
        quick()
        return
    if not a.compute:
        return
    A, B, C, D = sets()
    AB = A + B
    # H1, H2 (no sia)
    h1 = h2 = True
    for d in AB + C:
        for e in CETAS + (0.49, 0.5):
            ok, strong = edges_check(d, e)
            h1 &= ok
            h2 &= (strong == ((d["dummy"] == 0) and e != 0.5))
    print(f"H1 {'SUPPORTED' if h1 else 'REFUTED'}, H2 {'SUPPORTED' if h2 else 'REFUTED'}", flush=True)
    with Pool(min(a.jobs, 2)) as pool:
        r3 = pool.map(t_dummy, [(d, e, st) for d in AB for e in ETAS for st in states(d["n"])], chunksize=4)
        h3 = all(abs(r["phi"]) < TOL and r["sia_class"] == "NullSystemIrreducibilityAnalysis" and any("NO_STRONG_CONNECTIVITY" in x for x in r["reasons"]) for r in r3)
        print(f"H3: {len(r3)} evaluations, max |Phi| {max(abs(r['phi']) for r in r3):.3g}: {'SUPPORTED' if h3 else 'REFUTED'}", flush=True)
        r7 = pool.map(t_nodummy, [(d, 0.5) for d in C], chunksize=2)
        h7 = all(abs(r["phi"]) < TOL and any("NO_STRONG_CONNECTIVITY" in x for x in r["reasons"]) for r in r7)
        print(f"H7: {len(r7)} tables at eta 0.5: {'SUPPORTED' if h7 else 'REFUTED'}", flush=True)
        small = [d for d in AB if d["n"] <= 4]
        r5 = pool.map(t_nocircuit, [(d, e) for d in small for e in (0.30, 0.45)], chunksize=1)
        h5 = all(r["phi"] < TOL and abs(r["phi"]) < TOL for r in r5)
        print(f"H5: {len(r5)} evaluations without the short circuit, max |Phi| {max(abs(r['phi']) for r in r5):.3g}: {'SUPPORTED' if h5 else 'REFUTED'}", flush=True)
        r6 = pool.map(t_cuts, [(d, e) for d in small for e in (0.30, 0.45)], chunksize=1)
        h6 = all(r["d_to_rest_effect_diff"] < 1e-12 and r["d_to_rest_cause_diff"] < 1e-12 and r["rest_to_d_effect_diff"] > 1e-6 for r in r6)
        print(f"H6: {len(r6)} systems: D->rest max diff {max(max(r['d_to_rest_effect_diff'], r['d_to_rest_cause_diff']) for r in r6):.3g}, "
              f"rest->D min effect diff {min(r['rest_to_d_effect_diff'] for r in r6):.3g}: {'SUPPORTED' if h6 else 'REFUTED'}", flush=True)
        r8 = pool.map(t_reduced, [(d, hi) for d in D for hi in (False, True)], chunksize=1)
        by = {}
        for r in r8:
            by.setdefault(r["name"], {})[r["side"]] = r
        h8 = all(v["lo"]["phi"] >= -TOL and v["hi"]["phi"] < -TOL for v in by.values())
        print(f"H8: {sum(1 for v in by.values() if v['lo']['phi'] >= -TOL and v['hi']['phi'] < -TOL)}/{len(by)} reduced tables straddle: {'SUPPORTED' if h8 else 'REFUTED'}", flush=True)
        r4 = pool.map(t_nodummy, [(d, e) for d in C for e in (0.30, 0.45)], chunksize=1)
        h4 = all(abs(r["phi"]) > TOL for r in r4)
        print(f"H4: {len(r4)} evaluations, min |Phi| {min(abs(r['phi']) for r in r4):.3g}: {'SUPPORTED' if h4 else 'REFUTED'}", flush=True)
    hyp = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6, H7=h7, H8=h8)
    print("SCORES " + ", ".join(f"{k} {'SUPPORTED' if v else 'REFUTED'}" for k, v in hyp.items()), flush=True)
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), hypotheses={k: ("SUPPORTED" if v else "REFUTED") for k, v in hyp.items()},
                                                                    H3=r3, H4=r4, H5=r5, H6=r6, H7=r7, H8=r8, reduced=D), indent=1))


if __name__ == "__main__":
    main()
