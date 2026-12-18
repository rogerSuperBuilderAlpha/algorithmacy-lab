"""ergodic_n4_length3_seed89: is seed 89 lower for cycles of length >= 3, and does the length-2 vs length >= 3 split replicate? No new PyPhi scoring.

python org_frontier/studies/ergodic_n4_length3_seed89/study.py --quick    # gate + controls + all analyses
Tests and call rules fixed in hypotheses.md before this file existed. CSVs copied unchanged from #1479.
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
S131 = os.path.join(RES, "seed131_stream.csv")
FIELDS = ["idx", "spec", "phi", "n_attractors", "basin_entropy"]
LABELS = ("W", "S", "C", "D")
BOOT_SEED, N_BOOT, EPS = 11, 2000, 1e-6
ZA, ZB = 1.959964, 0.841621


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


def load(path):
    with open(path) as fh:
        return list(csv.DictReader(fh))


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


from scipy.stats import norm, chi2  # noqa: E402

SEEDS = (71, 89, 107, 131)
FILES = {71: S71, 89: S89, 107: S107, 131: S131}


def lengths(spec):
    atts = find_attractors(next_map(rules_of(spec), 4))
    p2 = sum(1 for c, _ in atts if len(c) == 2)
    l3 = sum(1 for c, _ in atts if len(c) >= 3)
    return p2, l3


def parts_for(d, groups, outs=("C1", "P2", "L3")):
    res = []
    for g in groups:
        rx = rankdata(d["phi"][g])
        cx = rx - rx.mean()
        cy = {}
        for k in outs:
            ry = rankdata(d[k][g])
            cy[k] = ry - ry.mean()
        res.append((cx, cy))
    return res


def stat(parts, outs=("C1", "P2", "L3")):
    cx = np.concatenate([p[0] for p in parts])
    return {k: pearson(cx, np.concatenate([p[1][k] for p in parts])) for k in outs}


def dgap(d, grp, seeds, ref=89):
    """per-seed stats, 'others' stats and the gaps D_Y = others - ref, E = D_L3 - D_P2."""
    ps = {s: parts_for(d, grp[s]) for s in seeds}
    per = {s: stat(ps[s]) for s in seeds}
    oth = stat([p for s in seeds if s != ref for p in ps[s]])
    D = {k: oth[k] - per[ref][k] for k in oth}
    return per, oth, D, D["L3"] - D["P2"]


def resample(groups, rng):
    return [g[rng.integers(0, len(g), len(g))] for g in groups]


def meta(est, se):
    w = {s: 1 / se[s] ** 2 for s in est}
    m = sum(w[s] * est[s] for s in est) / sum(w.values())
    sm = math.sqrt(1 / sum(w.values()))
    q = sum(w[s] * (est[s] - m) ** 2 for s in est)
    return m, sm, q, float(chi2.sf(q, len(est) - 1))


def analyze():
    gate()
    rows = {s: load(FILES[s]) for s in SEEDS}
    tri = {s: [x for x in rows[s] if float(x["phi"]) > EPS] for s in SEEDS}
    counts = tuple(len(tri[s]) for s in SEEDS)
    print("csv counts: triadic " + ", ".join(f"seed {s} {len(tri[s])}" for s in SEEDS) + f"; pooled {sum(counts)}: "
          + ("PASS" if counts == (877, 2110, 1800, 993) else "FAIL"))
    d = {}
    ok_dyn = True
    for s in SEEDS:
        dd = prep(tri[s])
        ln = [lengths(tuple(map(int, x["spec"].split("-")))) for x in tri[s]]
        dd["P2"] = np.array([a for a, _ in ln], float)
        dd["L3"] = np.array([b for _, b in ln], float)
        ok_dyn &= all(a[0] == int(x["n_attractors"]) and abs(a[1] - float(x["basin_entropy"])) < 5e-7 and a[0] - a[3] == a[2]
                      for a, x in zip(dd["dyn"], tri[s]))
        ok_dyn &= bool(np.all(dd["P2"] + dd["L3"] == dd["C1"]))
        d[s] = dd
    print(f"recompute from spec: attractor count and basin entropy equal the CSV, count - cycles = fixed points, P2 + L3 = cycles "
          f"for all {sum(counts)} triadic forms: {'PASS' if ok_dyn else 'FAIL'}")
    specs = [x["spec"] for s in SEEDS for x in rows[s]]
    print(f"specs across the four seeds: {len(specs)} rows, duplicates {len(specs) - len(set(specs))}: "
          f"{'PASS' if len(specs) == len(set(specs)) else 'FAIL'}")
    if counts != (877, 2110, 1800, 993) or not ok_dyn or len(specs) != len(set(specs)):
        raise SystemExit("CONTROL FAILED")
    A = cat([d[s] for s in SEEDS])
    A["P2"] = np.concatenate([d[s]["P2"] for s in SEEDS])
    A["L3"] = np.concatenate([d[s]["L3"] for s in SEEDS])
    sd = np.concatenate([np.full(len(d[s]["phi"]), s) for s in SEEDS])
    lv = levels_of(A["f4"])
    grp = cell_groups(sd, A["f4"], lv, list(SEEDS))
    per, oth, D, E = dgap(A, grp, SEEDS)
    ctl = tuple(round(per[s]["C1"], 4) for s in SEEDS)
    print(f"control #1479 per-seed within-F4 rho(phi,cycles): 71 {ctl[0]:+.4f}, 89 {ctl[1]:+.4f}, 107 {ctl[2]:+.4f}, 131 {ctl[3]:+.4f} "
          f"(expected +0.0865, +0.0229, +0.0616, +0.1148): {'PASS' if ctl == (0.0865, 0.0229, 0.0616, 0.1148) else 'FAIL'}")
    if ctl != (0.0865, 0.0229, 0.0616, 0.1148):
        raise SystemExit("CONTROL #1479 FAILED")
    print(f"design: {len(lv)} F4 levels with >= 100 forms in the pool of {sum(counts)}; (seed, F4) cells with >= 30: "
          + ", ".join(f"seed {s} {len(grp[s])} cells / {sum(len(g) for g in grp[s])} forms" for s in SEEDS))
    # bootstrap (paired over outcomes)
    rng = np.random.default_rng(BOOT_SEED)
    bs = []
    for _ in range(N_BOOT):
        gb = {s: resample(grp[s], rng) for s in SEEDS}
        p_, o_, D_, E_ = dgap(A, gb, SEEDS)
        bs.append((p_, D_, E_))
    se = {k: {s: float(np.std([b[0][s][k] for b in bs], ddof=1)) for s in SEEDS} for k in ("C1", "P2", "L3")}
    ci = {k: {s: pct([b[0][s][k] for b in bs]) for s in SEEDS} for k in ("C1", "P2", "L3")}
    Dci = {k: pct([b[1][k] for b in bs]) for k in D}
    Eci = pct([b[2] for b in bs])
    Ssd = {s: float(np.std([b[0][s]["L3"] - b[0][s]["P2"] for b in bs], ddof=1)) for s in SEEDS}
    Sci = {s: pct([b[0][s]["L3"] - b[0][s]["P2"] for b in bs]) for s in SEEDS}
    # permutation of seed labels
    rng = np.random.default_rng(BOOT_SEED)
    sizes = [len(d[s]["phi"]) for s in SEEDS]
    n = sum(sizes)
    ge = {"C1": 0, "P2": 0, "L3": 0, "E": 0}
    NP = 2000
    for _ in range(NP):
        pm = rng.permutation(n)
        lab = np.empty(n, int)
        a = 0
        for s, z in zip(SEEDS, sizes):
            lab[pm[a:a + z]] = s
            a += z
        gp = cell_groups(lab, A["f4"], lv, list(SEEDS))
        _, _, Dp, Ep = dgap(A, gp, SEEDS)
        for k in ("C1", "P2", "L3"):
            ge[k] += Dp[k] >= D[k]
        ge["E"] += Ep >= E
    pv = {k: (1 + v) / (1 + NP) for k, v in ge.items()}
    for s in SEEDS:
        print(f"seed {s}: within-F4 rho(phi,C1) {fmt(per[s]['C1'], ci['C1'][s])}; rho(phi,P2) {fmt(per[s]['P2'], ci['P2'][s])}; "
              f"rho(phi,L3) {fmt(per[s]['L3'], ci['L3'][s])}; split S = L3 - P2 {fmt(per[s]['L3'] - per[s]['P2'], Sci[s])}")
    print(f"others (71+107+131 cells): rho(phi,C1) {oth['C1']:+.4f}; rho(phi,P2) {oth['P2']:+.4f}; rho(phi,L3) {oth['L3']:+.4f}")
    calls = {}
    for k, nm in (("C1", "T0"), ("P2", "T2"), ("L3", "T1")):
        c = "DIFFERS" if pv[k] < 0.05 else "NOT_DETECTED"
        calls[nm] = c
        print(f"({nm}) gap D_{k} = others - seed 89 = {fmt(D[k], Dci[k])}; permutation {NP}: {ge[k]} permutations >= observed, "
              f"p = {pv[k]:.4f} -> {c}")
    c3 = "SPECIFIC" if pv["E"] < 0.05 else "NOT_SPECIFIC"
    print(f"(T3) E = D_L3 - D_P2 = {fmt(E, Eci)}; permutation: {ge['E']} permutations >= observed, p = {pv['E']:.4f} -> {c3}")
    out = {}
    for k in ("L3", "P2"):
        m, sm, q, pq = meta({s: per[s][k] for s in SEEDS}, se[k])
        out[k] = (m, sm, q, pq)
        print(f"(T4) {k}: seed SEs " + ", ".join(f"{s} {se[k][s]:.4f}" for s in SEEDS) + f"; Cochran Q {q:.3f} (df 3), p = {pq:.4f} -> "
              + ("HETEROGENEOUS" if pq < 0.05 else "HOMOGENEOUS"))
    Sest = {s: per[s]["L3"] - per[s]["P2"] for s in SEEDS}
    ms, sms, qs, pqs = meta(Sest, Ssd)
    allpos = all(v > 0 for v in Sest.values())
    c5 = "REPLICATES" if allpos and ms - ZA * sms > 0 and pqs >= 0.05 else ("PARTIAL" if ms - ZA * sms > 0 else "NOT")
    print(f"(T5) split S = rho(phi,L3) - rho(phi,P2): " + ", ".join(f"{s} {Sest[s]:+.4f}" for s in SEEDS)
          + f"; all four positive: {allpos}; fixed-effects meta {fmt(ms, (ms - ZA * sms, ms + ZA * sms))}; Cochran Q {qs:.3f} (df 3), p = {pqs:.4f} -> {c5}")
    ml, sml = out["L3"][0], out["L3"][1]
    c6 = "POSITIVE" if ml - ZA * sml > 0 else "NOT_POSITIVE"
    mp, smp = out["P2"][0], out["P2"][1]
    print(f"(T6) fixed-effects meta rho(phi,L3) {fmt(ml, (ml - ZA * sml, ml + ZA * sml))} -> {c6}; meta rho(phi,P2) "
          f"{fmt(mp, (mp - ZA * smp, mp + ZA * smp))}")
    c4 = "HOMOGENEOUS" if out["L3"][3] >= 0.05 else "HETEROGENEOUS"
    hs = [("H1", calls["T1"] == "NOT_DETECTED"), ("H2", calls["T2"] == "NOT_DETECTED"), ("H3", D["L3"] > D["P2"]),
          ("H4", c3 == "NOT_SPECIFIC"), ("H5", c4 == "HOMOGENEOUS"), ("H6", c5 == "REPLICATES"), ("H7", c6 == "POSITIVE")]
    for k, t in hs:
        print(f"{k}: {'TRUE' if t else 'FALSE'}")
    print(f"summary: T1 {calls['T1']}, T2 {calls['T2']}, T3 {c3}, T4 {c4}, T5 {c5}, T6 {c6}; {sum(t for _, t in hs)} of 7 hypotheses true")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.parse_args()
    analyze()


if __name__ == "__main__":
    main()
