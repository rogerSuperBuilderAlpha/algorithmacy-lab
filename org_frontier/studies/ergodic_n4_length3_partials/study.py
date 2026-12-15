"""ergodic_n4_length3_partials: why do cycles of length >= 3 carry the within-F4 link with Phi? Partial correlations. No new PyPhi scoring.

python org_frontier/studies/ergodic_n4_length3_partials/study.py --quick    # gate + controls + all analyses
Tests and call rules fixed in hypotheses.md before this file existed. CSVs copied unchanged from #1483.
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


MODELS = {"M0": [], "M1": ["K"], "M2": ["H"], "M3": ["K", "H"], "M4": ["K", "H", "F9"], "M5": ["K", "H", "P2"]}


def rc(x):
    r = rankdata(x)
    return r - r.mean()


def cell_resid(d, g):
    cphi, cl3 = rc(d["phi"][g]), rc(d["L3"][g])
    ctrl = {k: rc(d[k][g]) for k in ("K", "H", "F9", "P2")}
    Y = np.column_stack([cphi, cl3])
    out = {}
    for m, cs in MODELS.items():
        if not cs:
            out[m] = Y
        else:
            X = np.column_stack([ctrl[c] for c in cs])
            coef = np.linalg.lstsq(X, Y, rcond=None)[0]
            out[m] = Y - X @ coef
    out["PRES"] = np.column_stack([cphi, rc((d["L3"][g] > 0).astype(float))])
    return out


def seed_rhos(d, groups):
    cells = [cell_resid(d, g) for g in groups]
    return {m: pearson(np.concatenate([c[m][:, 0] for c in cells]), np.concatenate([c[m][:, 1] for c in cells]))
            for m in list(MODELS) + ["PRES"]}


def resample(groups, rng):
    return [g[rng.integers(0, len(g), len(g))] for g in groups]


def meta(est, se):
    w = {s: 1 / se[s] ** 2 for s in est}
    m = sum(w[s] * est[s] for s in est) / sum(w.values())
    sm = math.sqrt(1 / sum(w.values()))
    q = sum(w[s] * (est[s] - m) ** 2 for s in est)
    return m, sm, q, float(chi2.sf(q, len(est) - 1))


def ci_of(m, sm):
    return (m - ZA * sm, m + ZA * sm)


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
        dd["H"] = np.array([float(x["basin_entropy"]) for x in tri[s]])
        ok_dyn &= all(a[0] == int(x["n_attractors"]) and abs(a[1] - float(x["basin_entropy"])) < 5e-7 and a[0] - a[3] == a[2]
                      for a, x in zip(dd["dyn"], tri[s]))
        ok_dyn &= bool(np.all(dd["P2"] + dd["L3"] == dd["C1"]))
        dd["F9"] = dd["f9"].astype(float)
        d[s] = dd
    print(f"recompute from spec: attractor count and basin entropy equal the CSV, count - cycles = fixed points, P2 + L3 = cycles "
          f"for all {sum(counts)} triadic forms: {'PASS' if ok_dyn else 'FAIL'}")
    specs = [x["spec"] for s in SEEDS for x in rows[s]]
    print(f"specs across the four seeds: {len(specs)} rows, duplicates {len(specs) - len(set(specs))}: "
          f"{'PASS' if len(specs) == len(set(specs)) else 'FAIL'}")
    if counts != (877, 2110, 1800, 993) or not ok_dyn or len(specs) != len(set(specs)):
        raise SystemExit("CONTROL FAILED")
    A = cat([d[s] for s in SEEDS])
    for k in ("P2", "L3", "H", "F9"):
        A[k] = np.concatenate([d[s][k] for s in SEEDS])
    sd = np.concatenate([np.full(len(d[s]["phi"]), s) for s in SEEDS])
    lv = levels_of(A["f4"])
    grp = cell_groups(sd, A["f4"], lv, list(SEEDS))
    pt = {s: seed_rhos(A, grp[s]) for s in SEEDS}
    ctl = tuple(round(pt[s]["M0"], 4) for s in SEEDS)
    ok_c = ctl == (0.1070, 0.0559, 0.0833, 0.0617)
    print(f"control #1483 per-seed within-F4 rho(phi,L3) as M0: 71 {ctl[0]:+.4f}, 89 {ctl[1]:+.4f}, 107 {ctl[2]:+.4f}, 131 {ctl[3]:+.4f} "
          f"(expected +0.1070, +0.0559, +0.0833, +0.0617): {'PASS' if ok_c else 'FAIL'}")
    if not ok_c:
        raise SystemExit("CONTROL #1483 FAILED")
    print(f"design: {len(lv)} F4 levels with >= 100 forms in the pool of {sum(counts)}; (seed, F4) cells with >= 30: "
          + ", ".join(f"seed {s} {len(grp[s])} cells / {sum(len(g) for g in grp[s])} forms" for s in SEEDS))
    rng = np.random.default_rng(BOOT_SEED)
    bs = []
    for _ in range(N_BOOT):
        bs.append({s: seed_rhos(A, resample(grp[s], rng)) for s in SEEDS})
    keys = list(MODELS) + ["PRES"]
    est, se, ci = {}, {}, {}
    for m in keys:
        est[m] = {s: pt[s][m] for s in SEEDS}
        se[m] = {s: float(np.std([b[s][m] for b in bs], ddof=1)) for s in SEEDS}
        ci[m] = {s: pct([b[s][m] for b in bs]) for s in SEEDS}
    dest, dse = {}, {}
    for m in MODELS:
        if m == "M0":
            continue
        dest[m] = {s: pt[s]["M0"] - pt[s][m] for s in SEEDS}
        dse[m] = {s: float(np.std([b[s]["M0"] - b[s][m] for b in bs], ddof=1)) for s in SEEDS}
    for s in SEEDS:
        print(f"seed {s} partial rho(phi,L3) within F4: " + "; ".join(f"{m} {fmt(est[m][s], ci[m][s])}" for m in MODELS))
    mt = {m: meta(est[m], se[m]) for m in keys}
    m0 = mt["M0"][0]
    print(f"M0 meta rho(phi,L3) {fmt(m0, ci_of(*mt['M0'][:2]))}; Cochran Q {mt['M0'][2]:.3f} (df 3), p = {mt['M0'][3]:.4f}")
    calls = {}
    dcall = {}
    for m in list(MODELS)[1:]:
        mm, sm, q, pq = mt[m]
        lo = mm - ZA * sm
        r = mm / m0
        calls[m] = "ABSORBED" if lo <= 0 else ("RETAINED" if r >= 0.5 else "REDUCED")
        dm, dsm, dq, dpq = meta(dest[m], dse[m])
        dcall[m] = "SHRINKS" if dm - ZA * dsm > 0 else "NO_SHRINK"
        print(f"{m} (controls {' + '.join(MODELS[m])}): meta partial {fmt(mm, ci_of(mm, sm))}; retention ratio {r:.3f}; Cochran Q {q:.3f}, "
              f"p = {pq:.4f}; drop vs M0 {fmt(dm, ci_of(dm, dsm))} -> {calls[m]}, {dcall[m]}")
    mp = mt["PRES"][0]
    c7 = "PRESENCE_DRIVEN" if mp >= 0.9 * m0 else ("COUNT_MATTERS" if mp <= 0.7 * m0 else "MIXED")
    print(f"PRES meta rho(phi, has a cycle of length >= 3) {fmt(mp, ci_of(mp, mt['PRES'][1]))}; ratio to rho(phi,L3) {mp / m0:.3f} -> {c7}")
    q3 = mt["M3"][3]
    hs = [("H1", calls["M1"] in ("REDUCED", "ABSORBED")), ("H2", calls["M2"] == "RETAINED"),
          ("H3", calls["M3"] in ("REDUCED", "ABSORBED")), ("H4", calls["M3"] != "ABSORBED"),
          ("H5", abs(mt["M4"][0] - mt["M3"][0]) < 0.01), ("H6", q3 >= 0.05), ("H7", c7 == "PRESENCE_DRIVEN"),
          ("H8", dcall["M1"] == "SHRINKS")]
    for k, t in hs:
        print(f"{k}: {'TRUE' if t else 'FALSE'}")
    print("summary: " + ", ".join(f"{m} {calls[m]}" for m in calls) + f"; PRES {c7}; M3 Q p {'>= 0.05' if q3 >= 0.05 else '< 0.05'}; "
          f"{sum(t for _, t in hs)} of 8 hypotheses true")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.parse_args()
    analyze()


if __name__ == "__main__":
    main()
