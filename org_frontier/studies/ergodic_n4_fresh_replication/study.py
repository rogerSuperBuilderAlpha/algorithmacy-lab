"""ergodic_n4_fresh_replication: out-of-sample replication (fresh seed-107 stream) of seven headline findings of #1463-#1469.

python org_frontier/studies/ergodic_n4_fresh_replication/study.py --compute --jobs 2   # writes results/seed107_stream.csv
python org_frontier/studies/ergodic_n4_fresh_replication/study.py --quick              # gate + spot rows + controls + tests
Seed, target n, tests and call rules fixed in hypotheses.md (commit a05c8bbc) before this file existed.
results/seed{23,37,53}_forms.csv, seed71_stream.csv and seed89_stream.csv are copied unchanged from #1458; they are used
only to exclude overlap and for the controls that rerun this code on the old 2,987 triadic forms.
"""

from __future__ import annotations

import argparse
import collections
import csv
import math
import os
import random
import sys
import time
from multiprocessing import Pool

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
from scipy.stats import rankdata  # noqa: E402

from org_frontier.classifier.classifier import classify_rules  # noqa: E402
from org_frontier.ergodicity._boolean_ergo import (  # noqa: E402
    find_attractors, next_map, rules_memoryless, rules_sticky,
)

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
OLD = [os.path.join(RES, f) for f in ("seed23_forms.csv", "seed37_forms.csv", "seed53_forms.csv",
                                     "seed71_stream.csv", "seed89_stream.csv")]
S71, S89 = OLD[3], OLD[4]
STREAM = os.path.join(RES, "seed107_stream.csv")
FIELDS = ["idx", "spec", "phi", "n_attractors", "basin_entropy"]
LABELS = ("W", "S", "C", "D")
SEED, BOOT_SEED, N_BOOT, EPS = 107, 11, 2000, 1e-6
TARGET_TRIADIC, CHUNK, GUARD_S = 1800, 120, 45 * 60


def stream(seed=SEED):
    rng = random.Random(seed)
    i = 0
    while True:
        yield i, tuple(rng.randrange(256) for _ in range(4))
        i += 1


def rules_of(spec):
    """Node j reads the other three nodes in index order; 3-input table spec[j]."""
    out = []
    for j in range(4):
        o = [i for i in range(4) if i != j]
        out.append(lambda x, o=o, t=spec[j]: (t >> (x[o[0]] | (x[o[1]] << 1) | (x[o[2]] << 2))) & 1)
    return out


def measure(spec):
    rules = rules_of(spec)
    v = classify_rules(rules, labels=LABELS)
    atts = find_attractors(next_map(rules, 4))
    ent = -sum((len(b) / 16) * math.log2(len(b) / 16) for _, b in atts if b)
    return {"spec": "-".join(map(str, spec)), "phi": f"{v.max_phi:.6f}", "n_attractors": len(atts),
            "basin_entropy": f"{ent:.6f}"}


def _measure_idx(item):
    i, spec = item
    return {"idx": i, **measure(spec)}


def load(path):
    with open(path) as fh:
        return list(csv.DictReader(fh))


def compute(jobs):
    t = time.time()
    seen = {r["spec"] for p in OLD for r in load(p)}
    rows, n_tri, skipped = [], 0, 0
    gen = stream()
    with Pool(jobs) as p:
        while n_tri < TARGET_TRIADIC and time.time() - t < GUARD_S:
            batch = []
            while len(batch) < CHUNK:
                i, s = next(gen)
                k = "-".join(map(str, s))
                if k in seen:
                    skipped += 1
                    continue
                seen.add(k)
                batch.append((i, s))
            for r in p.map(_measure_idx, batch, chunksize=4):
                if n_tri >= TARGET_TRIADIC:
                    break
                rows.append(r)
                n_tri += float(r["phi"]) > EPS
            print(f"  scored {len(rows)} triadic {n_tri}  {time.time() - t:.0f}s", flush=True)
    with open(STREAM, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"computed {len(rows)} seed-107 forms ({n_tri} triadic; skipped {skipped} excluded/duplicate draws) in "
          f"{time.time() - t:.2f}s with {jobs} jobs; guard {'HIT' if n_tri < TARGET_TRIADIC else 'not hit'}")


def dynamics(spec):
    atts = find_attractors(next_map(rules_of(spec), 4))
    ent = -sum((len(b) / 16) * math.log2(len(b) / 16) for _, b in atts if b)
    cyc = sum(1 for c, _ in atts if len(c) >= 2)
    return len(atts), ent, len(atts) - cyc, cyc


def f4_f9(spec):
    """F4 net sensitivity (as the integer 8*F4) and F9 n_negative_mutual_pairs, definitions as in #1461-#1470."""
    sens8, edge = 0, {}
    for j, t in enumerate(spec):
        f = [(t >> x) & 1 for x in range(8)]
        sens8 += sum(f[x] != f[x ^ (1 << i)] for x in range(8) for i in range(3))
        o = [i for i in range(4) if i != j]
        for k in range(3):
            d = {f[x | (1 << k)] - f[x] for x in range(8) if not (x >> k) & 1}
            edge[(j, o[k])] = None if d == {0} else 1 if d <= {0, 1} else -1 if d <= {0, -1} else 0
    f9 = 0
    for i in range(4):
        for j in range(i + 1, 4):
            a, b = edge[(i, j)], edge[(j, i)]
            f9 += a is not None and b is not None and a != 0 and b != 0 and a * b == -1
    return sens8, int(f9)


def gate():
    m = classify_rules(rules_memoryless())
    s = classify_rules(rules_sticky())
    ok = (m.structure == "triadic" and abs(m.max_phi - 2) < 1e-6
          and s.structure == "dyadic" and abs(s.max_phi) < 1e-9)
    print(f"gate: memoryless {m.structure} Φ={m.max_phi:.6f}; sticky {s.structure} Φ={s.max_phi:.6f}  "
          f"{'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("GATE FAILED")


def pct(xs):
    lo, hi = np.nanpercentile(xs, [2.5, 97.5])
    return float(lo), float(hi)


def pearson(a, b):
    a, b = a - a.mean(), b - b.mean()
    d = math.sqrt(float((a * a).sum() * (b * b).sum()))
    return float((a * b).sum() / d) if d > 0 else 0.0


def rho(a, b):
    return pearson(rankdata(a), rankdata(b))


def pooled(x, y, lab):
    """pooled within-stratum rho on within-stratum centred ranks (#1466-#1470)."""
    order = np.argsort(lab, kind="stable")
    xs, ys, ls = x[order], y[order], lab[order]
    cx, cy = [], []
    for s in np.split(np.arange(len(ls)), np.flatnonzero(np.diff(ls)) + 1):
        rx, ry = rankdata(xs[s]), rankdata(ys[s])
        cx.append(rx - rx.mean())
        cy.append(ry - ry.mean())
    return pearson(np.concatenate(cx), np.concatenate(cy))


def prep(rows):
    specs = [tuple(map(int, r["spec"].split("-"))) for r in rows]
    dyn = [dynamics(s) for s in specs]
    ff = [f4_f9(s) for s in specs]
    return dict(rows=rows, phi=np.array([float(r["phi"]) for r in rows]), dyn=dyn,
                K=np.array([d[0] for d in dyn], float), F6=np.array([d[2] for d in dyn], float),
                C1=np.array([d[3] for d in dyn], float), f4=np.array([a for a, _ in ff]), f9=np.array([b for _, b in ff]))


def abcd(phi, K, F6, C1, f4):
    rpc, rpf, rpk = rho(phi, C1), rho(phi, F6), rho(phi, K)
    rkc = rho(K, C1)
    part = (rpk - rpc * rkc) / math.sqrt((1 - rpc ** 2) * (1 - rkc ** 2))
    rfc = rho(f4, C1)
    return {"a": rpc, "b": rpf, "rawK": rpk, "partK": part, "c": rpk - part, "absF4": abs(rfc), "d": abs(rfc) - rpc}


def efsets(d):
    joint = d["f4"] * 10 + d["f9"]
    cj = collections.Counter(joint.tolist())
    common = np.isin(joint, [k for k, v in cj.items() if v >= 30])
    out = {"n_common": int(common.sum()), "cells": sum(1 for v in cj.values() if v >= 30)}
    for nm, col in (("F4", d["f4"]), ("F9", d["f9"])):
        cc = collections.Counter(col[common].tolist())
        ok = common & np.isin(col, [k for k, v in cc.items() if v >= 30])
        out[nm] = (ok, col, sum(1 for v in cc.values() if v >= 30))
    return out


def ef_points(d, sets, nm, idx=None):
    ok, col, _ = sets[nm]
    i = np.flatnonzero(ok) if idx is None else idx
    x, y, lab = d["phi"][i], d["F6"][i], col[i]
    none, st = rho(x, y), pooled(x, y, lab)
    return none, st, st - none


def g_set(d):
    cnt = collections.Counter(d["f4"].tolist())
    keep = sorted(k for k, v in cnt.items() if v >= 100)
    return [np.flatnonzero(d["f4"] == k) for k in keep]


def g_points(d, groups):
    i = np.concatenate(groups)
    lab = np.concatenate([np.full(len(g), j) for j, g in enumerate(groups)])
    return pooled(d["phi"][i], d["C1"][i], lab), rho(d["phi"][i], d["C1"][i])


def fmt(v, c):
    return f"{v:+.4f} [{c[0]:+.4f}, {c[1]:+.4f}]"


def call_pos(v, c):
    return "REPLICATES" if c[0] > 0 else ("FAILS" if v <= 0 else "UNRESOLVED")


def analyze():
    gate()
    fresh = load(STREAM)
    s89 = load(S89)
    bad = 0
    tri = [r for r in fresh if float(r["phi"]) > EPS]
    dy = [r for r in fresh if float(r["phi"]) <= EPS]
    for r in (tri[0], dy[0], s89[0]):
        spec = tuple(map(int, r["spec"].split("-")))
        bad += any(str(v) != r[k] for k, v in measure(spec).items())
    print(f"quick recompute: {3 - bad}/3 rows match (first fresh triadic, first fresh dyadic, first seed-89 row)")
    g89 = stream(89)
    gen_ok = all("-".join(map(str, next(g89)[1])) == s89[i]["spec"] for i in range(5))
    print(f"generator identity: random.Random(89) reproduces the first 5 seed-89 specs: {'PASS' if gen_ok else 'FAIL'}")
    old_specs = {r["spec"] for p in OLD for r in load(p)}
    specs = [r["spec"] for r in fresh]
    ov = sum(s in old_specs for s in specs)
    print(f"fresh stream: {len(fresh)} scored forms (last idx {fresh[-1]['idx']}), {len(tri)} triadic, {len(dy)} dyadic; "
          f"overlap with seeds 23/37/53/71/89 = {ov}; duplicates = {len(specs) - len(set(specs))}")
    if bad or not gen_ok or ov or len(specs) != len(set(specs)):
        raise SystemExit("CONTROL FAILED")
    # controls: this code on the old 2,987 forms
    old = [r for p in (S71, S89) for r in load(p) if float(r["phi"]) > EPS]
    od = prep(old)
    p = abcd(od["phi"], od["K"], od["F6"], od["C1"], od["f4"])
    os_ = efsets(od)
    e0 = ef_points(od, os_, "F4")
    f0 = ef_points(od, os_, "F9")
    g0 = g_points(od, g_set(od))
    got = tuple(round(v, 4) for v in (p["a"], p["b"], p["rawK"], p["partK"], p["absF4"], e0[0], e0[1], f0[1], g0[0], g0[1]))
    want = (0.1556, 0.0282, 0.1486, 0.0913, 0.2197, 0.0406, 0.0877, 0.0037, 0.0380, 0.1106)
    ok_old = len(old) == 2987 and os_["n_common"] == 2629 and got == want
    print(f"control old 2987 forms: (a) {got[0]:+.4f} (b) {got[1]:+.4f} (c) raw {got[2]:+.4f} partial {got[3]:+.4f} "
          f"(d) |rho(F4,C1)| {got[4]:.4f} (e) common {os_['n_common']} none {got[5]:+.4f} F4-alone {got[6]:+.4f} "
          f"(f) F9-alone {got[7]:+.4f} (g) pooled {got[8]:+.4f} unstratified {got[9]:+.4f}: {'PASS' if ok_old else 'FAIL'}")
    if not ok_old:
        raise SystemExit("OLD-DATA CONTROL FAILED")
    # fresh
    fd = prep(tri)
    ok_dyn = all(dd[0] == int(r["n_attractors"]) and abs(dd[1] - float(r["basin_entropy"])) < 5e-7 and dd[0] - dd[3] == dd[2]
                 for dd, r in zip(fd["dyn"], tri))
    print(f"fresh: attractor count and basin entropy recomputed from spec equal the CSV and count - cycles = fixed points "
          f"for all {len(tri)} triadic forms: {'PASS' if ok_dyn else 'FAIL'}")
    if not ok_dyn:
        raise SystemExit("FRESH RECOMPUTE FAILED")
    n = len(tri)
    obs = abcd(fd["phi"], fd["K"], fd["F6"], fd["C1"], fd["f4"])
    rng = np.random.default_rng(BOOT_SEED)
    bs = []
    for _ in range(N_BOOT):
        i = rng.integers(0, n, n)
        bs.append(abcd(fd["phi"][i], fd["K"][i], fd["F6"][i], fd["C1"][i], fd["f4"][i]))
    ci = {k: pct([b[k] for b in bs]) for k in obs}
    sets = efsets(fd)
    ef = {}
    for nm in ("F4", "F9"):
        ok, col, nst = sets[nm]
        idx = np.flatnonzero(ok)
        o = ef_points(fd, sets, nm)
        rng = np.random.default_rng(BOOT_SEED)
        dr = [ef_points(fd, sets, nm, idx[rng.integers(0, len(idx), len(idx))]) for _ in range(N_BOOT)]
        ef[nm] = (o, [pct([x[j] for x in dr]) for j in range(3)], nst, len(idx))
    groups = g_set(fd)
    g = g_points(fd, groups)
    rng = np.random.default_rng(BOOT_SEED)
    gb = []
    for _ in range(N_BOOT):
        gs = [grp[rng.integers(0, len(grp), len(grp))] for grp in groups]
        gb.append(g_points(fd, gs)[0])
    gci = pct(gb)
    ratio = g[0] / g[1] if g[1] != 0 else float("nan")
    # calls
    ca = call_pos(obs["a"], ci["a"])
    b_, bc = obs["b"], ci["b"]
    cb = ("REPLICATES" if abs(b_) < 0.05 and bc[0] > -0.10 and bc[1] < 0.10 else
          "FAILS" if bc[0] > 0.05 or bc[1] < -0.05 else "UNRESOLVED")
    cc = call_pos(obs["c"], ci["c"])
    cd = call_pos(obs["d"], ci["d"])
    (e_none, e_st, e_d), e_ci, e_k, e_n = ef["F4"]
    ce = call_pos(e_d, e_ci[2])
    (f_none, f_st, f_d), f_ci, f_k, f_n = ef["F9"]
    cf = "REPLICATES" if f_d <= 0 and f_ci[2][1] < 0.02 else ("FAILS" if f_ci[2][0] > 0 else "UNRESOLVED")
    cg = "REPLICATES" if gci[0] <= 0 else ("FAILS" if ratio >= 0.5 else "UNRESOLVED")
    print(f"(a) rho(phi,C1) = {fmt(obs['a'], ci['a'])}  [orig +0.1556]  -> {ca}")
    print(f"(b) rho(phi,F6) = {fmt(obs['b'], ci['b'])}  [orig +0.0282]  -> {cb}")
    print(f"(c) rho(phi,K) = {fmt(obs['rawK'], ci['rawK'])}; partial rho(phi,K|C1) = {fmt(obs['partK'], ci['partK'])}; "
          f"raw - partial = {fmt(obs['c'], ci['c'])}  [orig +0.1486 -> +0.0913]  -> {cc}")
    print(f"(d) |rho(F4,C1)| = {fmt(obs['absF4'], ci['absF4'])}; D = |rho(F4,C1)| - rho(phi,C1) = {fmt(obs['d'], ci['d'])}  "
          f"[orig 0.2197 vs 0.1556]  -> {cd}")
    print(f"(e) common set {sets['n_common']} forms in {sets['cells']} (F4,F9) cells with >= 30; F4 strata {e_k}, forms {e_n}: "
          f"none {fmt(e_none, e_ci[0])}; F4-alone {fmt(e_st, e_ci[1])}; F4-alone - none = {fmt(e_d, e_ci[2])}  "
          f"[orig +0.0471]  -> {ce}")
    print(f"(f) F9 strata {f_k}, forms {f_n}: none {fmt(f_none, f_ci[0])}; F9-alone {fmt(f_st, f_ci[1])}; "
          f"F9-alone - none = {fmt(f_d, f_ci[2])}  [orig -0.0368]  -> {cf}")
    print(f"(g) F4 levels with >= 100 forms: {len(groups)} covering {sum(len(x) for x in groups)} forms; pooled within-F4 "
          f"rho(phi,C1) = {fmt(g[0], gci)}; unstratified on same forms {g[1]:+.4f}; ratio {ratio:.4f}  [orig +0.0380]  -> {cg}")
    calls = [ca, cb, cc, cd, ce, cf, cg]
    for k, cl in enumerate(calls, 1):
        print(f"H{k}: {'TRUE' if cl == 'REPLICATES' else 'FALSE'} ({cl})")
    print("summary: " + ", ".join(f"({t}) {c}" for t, c in zip("abcdefg", calls)))



def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.compute:
        compute(min(a.jobs, 2))
        return
    analyze()


if __name__ == "__main__":
    main()
