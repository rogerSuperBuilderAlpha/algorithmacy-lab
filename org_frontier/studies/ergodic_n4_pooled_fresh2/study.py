"""ergodic_n4_pooled_fresh2: pooled within-F4 test (seeds 71+89+107) and a second fresh stream (seed 131).

python org_frontier/studies/ergodic_n4_pooled_fresh2/study.py --compute --jobs 2   # writes results/seed131_stream.csv
python org_frontier/studies/ergodic_n4_pooled_fresh2/study.py --quick              # gate + spot rows + controls + tests
Seed, target n, tests and call rules fixed in hypotheses.md before this file existed.
results/seed{23,37,53}_forms.csv and seed{71,89,107}_stream.csv are copied unchanged from #1471.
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
                                     "seed71_stream.csv", "seed89_stream.csv", "seed107_stream.csv")]
S71, S89, S107 = OLD[3], OLD[4], OLD[5]
STREAM = os.path.join(RES, "seed131_stream.csv")
FIELDS = ["idx", "spec", "phi", "n_attractors", "basin_entropy"]
LABELS = ("W", "S", "C", "D")
SEED, BOOT_SEED, N_BOOT, EPS = 131, 11, 2000, 1e-6
TARGET_TRIADIC, CHUNK, GUARD_S = 1500, 120, 35 * 60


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
    print(f"computed {len(rows)} seed-131 forms ({n_tri} triadic; skipped {skipped} excluded/duplicate draws) in "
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


def cat(ds):
    return {k: np.concatenate([d[k] for d in ds]) for k in ("phi", "K", "F6", "C1", "f4", "f9")}


def cell_groups(seed, f4, levels, seeds):
    """(seed, F4 level) cells with >= 30 forms, F4 levels restricted to 'levels'."""
    out = {}
    for s in seeds:
        out[s] = [g for lv in levels for g in [np.flatnonzero((seed == s) & (f4 == lv))] if len(g) >= 30]
    return out


def levels_of(f4, k=100):
    cnt = collections.Counter(f4.tolist())
    return sorted(v for v, c in cnt.items() if c >= k)


def cr(phi, y, g):
    rx, ry = rankdata(phi[g]), rankdata(y[g])
    return rx - rx.mean(), ry - ry.mean()


def comb(parts):
    if not parts:
        return float("nan")
    return pearson(np.concatenate([p[0] for p in parts]), np.concatenate([p[1] for p in parts]))


def boot_groups(phi, y, groups, seeds, rng):
    """one stratified resample; returns the centred-rank parts per seed."""
    return {s: [cr(phi, y, g[rng.integers(0, len(g), len(g))]) for g in groups[s]] for s in seeds}


def a_stats(parts, seeds, old, fresh):
    allp = [p for s in seeds for p in parts[s]]
    return {"all": comb(allp), "old": comb([p for s in old for p in parts[s]]),
            "fresh": comb([p for s in fresh for p in parts[s]]), **{f"s{s}": comb(parts[s]) for s in seeds}}


def b_call(v, c):
    return ("REPLICATES" if abs(v) < 0.05 and c[0] > -0.10 and c[1] < 0.10 else
            "FAILS" if c[0] > 0.05 or c[1] < -0.05 else "UNRESOLVED")


def run_b(d):
    n = len(d["phi"])
    obs = rho(d["phi"], d["F6"])
    rng = np.random.default_rng(BOOT_SEED)
    bs = []
    for _ in range(N_BOOT):
        i = rng.integers(0, n, n)
        bs.append(rho(d["phi"][i], d["F6"][i]))
    sets = efsets(d)
    ok, col, nst = sets["F4"]
    idx = np.flatnonzero(ok)
    o = ef_points(d, sets, "F4")
    rng = np.random.default_rng(BOOT_SEED)
    dr = [ef_points(d, sets, "F4", idx[rng.integers(0, len(idx), len(idx))]) for _ in range(N_BOOT)]
    return obs, pct(bs), o, [pct([x[j] for x in dr]) for j in range(3)], sets, nst, len(idx)


def analyze():
    gate()
    r = {s: load(p) for s, p in ((71, S71), (89, S89), (107, S107), (131, STREAM))}
    r89 = r[89]
    bad = 0
    tri = {s: [x for x in rows if float(x["phi"]) > EPS] for s, rows in r.items()}
    dy131 = [x for x in r[131] if float(x["phi"]) <= EPS]
    for x in (tri[131][0], dy131[0], tri[107][0]):
        spec = tuple(map(int, x["spec"].split("-")))
        bad += any(str(v) != x[k] for k, v in measure(spec).items())
    print(f"quick recompute: {3 - bad}/3 rows match (first seed-131 triadic, first seed-131 dyadic, first seed-107 triadic)")
    g89 = stream(89)
    gen_ok = all("-".join(map(str, next(g89)[1])) == r89[i]["spec"] for i in range(5))
    print(f"generator identity: random.Random(89) reproduces the first 5 seed-89 specs: {'PASS' if gen_ok else 'FAIL'}")
    old_specs = {x["spec"] for p in OLD for x in load(p)}
    specs = [x["spec"] for x in r[131]]
    ov = sum(s in old_specs for s in specs)
    print(f"seed-131 stream: {len(r[131])} scored forms (last idx {r[131][-1]['idx']}), {len(tri[131])} triadic, {len(dy131)} dyadic; "
          f"overlap with seeds 23/37/53/71/89/107 = {ov}; duplicates = {len(specs) - len(set(specs))}")
    if bad or not gen_ok or ov or len(specs) != len(set(specs)):
        raise SystemExit("CONTROL FAILED")
    d = {s: prep(tri[s]) for s in (71, 89, 107, 131)}
    ok_dyn = all(dd[0] == int(x["n_attractors"]) and abs(dd[1] - float(x["basin_entropy"])) < 5e-7 and dd[0] - dd[3] == dd[2]
                 for dd, x in zip(d[131]["dyn"], tri[131]))
    print(f"seed-131: attractor count and basin entropy recomputed from spec equal the CSV and count - cycles = fixed points "
          f"for all {len(tri[131])} triadic forms: {'PASS' if ok_dyn else 'FAIL'}")
    if not ok_dyn:
        raise SystemExit("SEED-131 RECOMPUTE FAILED")
    # controls: #1471 numbers reproduced by this code
    o89 = cat([d[71], d[89]])
    sets_o = efsets(o89)
    e_o = ef_points(o89, sets_o, "F4")
    g_o = g_points(o89, g_set(o89))
    b_o = rho(o89["phi"], o89["F6"])
    f107 = d[107]
    a_f = rho(f107["phi"], f107["C1"])
    b_f = rho(f107["phi"], f107["F6"])
    sets_f = efsets(f107)
    e_f = ef_points(f107, sets_f, "F4")
    gr_f = g_set(f107)
    g_f = g_points(f107, gr_f)
    got = (len(tri[71]) + len(tri[89]), round(b_o, 4), sets_o["n_common"], round(e_o[0], 4), round(e_o[1], 4), round(g_o[0], 4),
           round(g_o[1], 4), len(tri[107]), round(a_f, 4), round(b_f, 4), round(e_f[0], 4), round(e_f[1], 4), len(gr_f),
           sum(len(x) for x in gr_f), round(g_f[0], 4), round(g_f[0] / g_f[1], 4))
    want = (2987, 0.0282, 2629, 0.0406, 0.0877, 0.0380, 0.1106, 1800, 0.1533, 0.0509, 0.0701, 0.0722, 8, 1421, 0.0599, 0.5557)
    ok_c = got == want
    print(f"control #1471 reproduced: seeds 71+89 ({got[0]} forms) rho(phi,F6) {got[1]:+.4f}; common {got[2]} none {got[3]:+.4f} "
          f"F4-alone {got[4]:+.4f}; (g) pooled {got[5]:+.4f} unstratified {got[6]:+.4f}; seed 107 ({got[7]} forms) (a) {got[8]:+.4f} "
          f"(b) {got[9]:+.4f} (e) none {got[10]:+.4f} F4-alone {got[11]:+.4f}; (g) {got[12]} levels, {got[13]} forms, pooled "
          f"{got[14]:+.4f} ratio {got[15]:.4f}: {'PASS' if ok_c else 'FAIL'}")
    if not ok_c:
        raise SystemExit("CONTROL #1471 FAILED")
    # Part A
    seeds = [71, 89, 107]
    A = cat([d[s] for s in seeds])
    sd = np.concatenate([np.full(len(d[s]["phi"]), s) for s in seeds])
    n_a = len(sd)
    if n_a != 4787:
        raise SystemExit("POOL SIZE != 4787")
    lv = levels_of(A["f4"])
    grp = cell_groups(sd, A["f4"], lv, seeds)
    ncell = sum(len(grp[s]) for s in seeds)
    nform = sum(len(g) for s in seeds for g in grp[s])
    rng = np.random.default_rng(BOOT_SEED)
    parts0 = {s: [cr(A["phi"], A["C1"], g) for g in grp[s]] for s in seeds}
    pt = a_stats(parts0, seeds, [71, 89], [107])
    bsA = [a_stats(boot_groups(A["phi"], A["C1"], grp, seeds, rng), seeds, [71, 89], [107]) for _ in range(N_BOOT)]
    cA = {k: pct([b[k] for b in bsA]) for k in pt}
    dl = [b["fresh"] - b["old"] for b in bsA]
    dpt, dci = pt["fresh"] - pt["old"], pct(dl)
    ii = np.concatenate([g for s in seeds for g in grp[s]])
    un = rho(A["phi"][ii], A["C1"][ii])
    ratio = pt["all"] / un
    call_a = "ABSORBED" if cA["all"][0] <= 0 else ("PERSISTS" if ratio >= 0.5 else "PARTIAL")
    call_h = "DIFFER" if (dci[0] > 0 or dci[1] < 0) else "NO_DIFFERENCE_DETECTED"
    per = []
    for s in seeds:
        ii_s = np.concatenate(grp[s])
        per.append(f"seed {s}: {len(grp[s])} cells, {len(ii_s)} forms, {fmt(pt['s%d' % s], cA['s%d' % s])} "
                   f"(unstratified {rho(A['phi'][ii_s], A['C1'][ii_s]):+.4f})")
    # secondary 1: F4 levels only
    g1 = {0: [np.flatnonzero(A["f4"] == v) for v in lv]}
    rng = np.random.default_rng(BOOT_SEED)
    p1 = comb([cr(A["phi"], A["C1"], g) for g in g1[0]])
    b1 = pct([comb(boot_groups(A["phi"], A["C1"], g1, [0], rng)[0]) for _ in range(N_BOOT)])
    i1 = np.concatenate(g1[0])
    u1 = rho(A["phi"][i1], A["C1"][i1])
    # secondary 2: four seeds
    s4 = [71, 89, 107, 131]
    A4 = cat([d[s] for s in s4])
    sd4 = np.concatenate([np.full(len(d[s]["phi"]), s) for s in s4])
    lv4 = levels_of(A4["f4"])
    grp4 = cell_groups(sd4, A4["f4"], lv4, s4)
    rng = np.random.default_rng(BOOT_SEED)
    p4 = comb([cr(A4["phi"], A4["C1"], g) for s in s4 for g in grp4[s]])
    b4 = pct([comb([p for s in s4 for p in boot_groups(A4["phi"], A4["C1"], grp4, s4, rng)[s]]) for _ in range(N_BOOT)])
    i4 = np.concatenate([g for s in s4 for g in grp4[s]])
    u4 = rho(A4["phi"][i4], A4["C1"][i4])
    print(f"(A) pooled {n_a} forms (71: {len(tri[71])}, 89: {len(tri[89])}, 107: {len(tri[107])}); F4 levels with >= 100 forms: "
          f"{len(lv)} ({', '.join(str(v / 8).rstrip('0').rstrip('.') for v in lv)}); (seed, F4) cells with >= 30: {ncell}, {nform} forms")
    print(f"(A) pooled within-(seed, F4) rho(phi,C1) = {fmt(pt['all'], cA['all'])}; unstratified on same forms {un:+.4f}; "
          f"ratio {ratio:.4f}  -> {call_a}")
    print(f"(A) old (71+89) {fmt(pt['old'], cA['old'])}; fresh (107) {fmt(pt['fresh'], cA['fresh'])}; "
          f"fresh - old = {fmt(dpt, dci)}  -> {call_h}")
    for line in per:
        print("(A) " + line)
    print(f"(A secondary) F4 levels only, ignoring seed: {len(lv)} levels, {len(i1)} forms, {fmt(p1, b1)}; unstratified {u1:+.4f}; "
          f"ratio {p1 / u1:.4f}")
    print(f"(A secondary) four seeds 71+89+107+131 ({len(A4['phi'])} forms), (seed, F4) cells >= 30 within {len(lv4)} F4 levels: "
          f"{len(i4)} forms, {fmt(p4, b4)}; unstratified {u4:+.4f}; ratio {p4 / u4:.4f}")
    # Part B
    ob, cb, oe, ce, st, nst, ne = run_b(d[131])
    c_b1 = b_call(ob, cb)
    c_e1 = call_pos(oe[2], ce[2])
    F2 = cat([d[107], d[131]])
    ob2, cb2, oe2, ce2, st2, nst2, ne2 = run_b(F2)
    c_b2 = b_call(ob2, cb2)
    c_e2 = call_pos(oe2[2], ce2[2])
    print(f"(b1) seed 131 ({len(tri[131])} triadic) rho(phi,F6) = {fmt(ob, cb)}  [earlier +0.0282 (71+89), +0.0509 (107)]  -> {c_b1}")
    print(f"(e1) seed 131: common set {st['n_common']} forms in {st['cells']} (F4,F9) cells with >= 30; F4 strata {nst}, forms {ne}: "
          f"none {fmt(oe[0], ce[0])}; F4-alone {fmt(oe[1], ce[1])}; F4-alone - none = {fmt(oe[2], ce[2])}  [earlier +0.0471, +0.0021]  -> {c_e1}")
    print(f"(b2) fresh seeds 107+131 ({len(F2['phi'])} triadic) rho(phi,F6) = {fmt(ob2, cb2)}  -> {c_b2}")
    print(f"(e2) fresh seeds 107+131: common set {st2['n_common']} forms in {st2['cells']} cells; F4 strata {nst2}, forms {ne2}: "
          f"none {fmt(oe2[0], ce2[0])}; F4-alone {fmt(oe2[1], ce2[1])}; F4-alone - none = {fmt(oe2[2], ce2[2])}  -> {c_e2}")
    hs = [("H1", call_a != "ABSORBED", call_a), ("H2", call_a == "PERSISTS", call_a), ("H3", call_h == "NO_DIFFERENCE_DETECTED", call_h),
          ("H4", cb[0] > 0, c_b1), ("H5", c_e1 == "UNRESOLVED", c_e1), ("H6", cb2[0] > 0, c_b2), ("H7", c_e2 == "UNRESOLVED", c_e2)]
    for k, t, cl in hs:
        print(f"{k}: {'TRUE' if t else 'FALSE'} ({cl})")
    print(f"summary: (A) {call_a}, heterogeneity {call_h}, (b1) {c_b1}, (e1) {c_e1}, (b2) {c_b2}, (e2) {c_e2}")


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
