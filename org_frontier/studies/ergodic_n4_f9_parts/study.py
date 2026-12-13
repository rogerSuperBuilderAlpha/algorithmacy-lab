"""ergodic_n4_f9_parts: what inside F9 carries the within-F4 link between Phi and long cycles; does F9 carry all cycles; F2/F3/F7. No new PyPhi scoring.

python org_frontier/studies/ergodic_n4_f9_parts/study.py --quick    # gate + controls + all analyses
Tests and call rules fixed in hypotheses.md before this file existed. CSVs copied unchanged from #1487.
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


PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def struct(spec):
    """edge signs as in F9 (#1461-#1477) and every feature built from them."""
    edge = {}
    for j, t in enumerate(spec):
        f = [(t >> x) & 1 for x in range(8)]
        o = [i for i in range(4) if i != j]
        for k in range(3):
            dd = {f[x | (1 << k)] - f[x] for x in range(8) if not (x >> k) & 1}
            edge[(j, o[k])] = None if dd == {0} else 1 if dd <= {0, 1} else -1 if dd <= {0, -1} else 0
    pmp = mmp = nmp = xmp = 0
    nij = []
    for i, j in PAIRS:
        a, b = edge[(i, j)], edge[(j, i)]
        neg = 0
        if a is not None and b is not None:
            if a == 0 or b == 0:
                xmp += 1
            elif a * b == -1:
                nmp += 1
                neg = 1
            elif a == 1:
                pmp += 1
            else:
                mmp += 1
        nij.append(neg)
    vals = [v for v in edge.values()]
    f2 = f3 = f7 = 0
    for t in spec:
        f = [(t >> x) & 1 for x in range(8)]
        f2 += (t not in (0, 255)) and any(len({f[x] for x in range(8) if ((x >> i) & 1) == v}) == 1 for i in range(3) for v in (0, 1))
        f3 += abs(sum(f) - 4)
        sg = []
        for k in range(3):
            dd = {f[x | (1 << k)] - f[x] for x in range(8) if not (x >> k) & 1}
            sg.append(None if dd == {0} else 1 if dd <= {0, 1} else -1 if dd <= {0, -1} else 0)
        f7 += all(s != 0 for s in sg)
    return {"PMP": pmp, "MMP": mmp, "F9": nmp, "XMP": xmp, "F8": pmp + mmp + nmp + xmp,
            "EPOS": sum(v == 1 for v in vals), "ENEG": sum(v == -1 for v in vals), "EMIX": sum(v == 0 for v in vals),
            **{f"N{i}{j}": n for (i, j), n in zip(PAIRS, nij)}, "F2": int(f2), "F3": int(f3), "F7": int(f7)}


NIJ = [f"N{i}{j}" for i, j in PAIRS]
# model name -> (x variable, y variable, controls)
MODELS = {
    "M0": ("phi", "L3", []), "M3": ("phi", "L3", ["K", "H"]), "M4": ("phi", "L3", ["K", "H", "F9"]),
    "A1": ("phi", "L3", ["K", "H", "PMP"]), "A2": ("phi", "L3", ["K", "H", "MMP"]), "A3": ("phi", "L3", ["K", "H", "XMP"]),
    "A4": ("phi", "L3", ["K", "H", "F8"]), "A5": ("phi", "L3", ["K", "H", "PMP", "MMP", "XMP", "F9"]),
    "A6": ("phi", "L3", ["K", "H", "EPOS", "ENEG", "EMIX"]), "A7": ("phi", "L3", ["K", "H"] + NIJ),
    "C0": ("phi", "C1", []), "C3": ("phi", "C1", ["K", "H"]), "C4": ("phi", "C1", ["K", "H", "F9"]),
    "P0": ("phi", "P2", []), "P3": ("phi", "P2", ["K", "H"]), "P4": ("phi", "P2", ["K", "H", "F9"]),
    "B1": ("phi", "L3", ["K", "H", "F9", "F2"]), "B2": ("phi", "L3", ["K", "H", "F9", "F3"]),
    "B3": ("phi", "L3", ["K", "H", "F9", "F7"]), "B4": ("phi", "L3", ["K", "H", "F9", "F2", "F3", "F7"]),
    "D1": ("phi", "F9", []), "D2": ("F9", "L3", []), "D3": ("phi", "PMP", []), "D4": ("PMP", "L3", []),
    "D5": ("phi", "MMP", []), "D6": ("MMP", "L3", []), "D7": ("phi", "XMP", []), "D8": ("XMP", "L3", []),
}
# (model, reference): drop = rho_ref - rho_model
DROPS = {"M4": "M3", "A1": "M3", "A2": "M3", "A3": "M3", "A4": "M3", "A5": "M3", "A6": "M3", "A7": "M3", "A7x": ("A7", "M4"),
         "C4": "C3", "P4": "P3", "B1": "M4", "B2": "M4", "B3": "M4", "B4": "M4"}
NEED = sorted({v for x, y, c in MODELS.values() for v in [x, y] + c})


def rc(x):
    r = rankdata(x)
    return r - r.mean()


def cell_resid(d, g):
    rk = {v: rc(d[v][g]) for v in NEED}
    out = {}
    for m, (x, y, cs) in MODELS.items():
        Y = np.column_stack([rk[x], rk[y]])
        if cs:
            X = np.column_stack([rk[c] for c in cs])
            Y = Y - X @ np.linalg.lstsq(X, Y, rcond=None)[0]
        out[m] = Y
    return out


def seed_rhos(d, groups):
    cells = [cell_resid(d, g) for g in groups]
    return {m: pearson(np.concatenate([c[m][:, 0] for c in cells]), np.concatenate([c[m][:, 1] for c in cells])) for m in MODELS}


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
    ok_dyn = ok_f8 = ok_f9 = True
    for s in SEEDS:
        dd = prep(tri[s])
        specs_s = [tuple(map(int, x["spec"].split("-"))) for x in tri[s]]
        ln = [lengths(sp) for sp in specs_s]
        dd["P2"] = np.array([a for a, _ in ln], float)
        dd["L3"] = np.array([b for _, b in ln], float)
        dd["H"] = np.array([float(x["basin_entropy"]) for x in tri[s]])
        st = [struct(sp) for sp in specs_s]
        for k in st[0]:
            dd[k] = np.array([z[k] for z in st], float)
        ok_dyn &= all(a[0] == int(x["n_attractors"]) and abs(a[1] - float(x["basin_entropy"])) < 5e-7 and a[0] - a[3] == a[2]
                      for a, x in zip(dd["dyn"], tri[s]))
        ok_dyn &= bool(np.all(dd["P2"] + dd["L3"] == dd["C1"]))
        ok_f8 &= all(z["F8"] == z["PMP"] + z["MMP"] + z["F9"] + z["XMP"] for z in st)
        ok_f9 &= all(z["F9"] == f4_f9(sp)[1] for z, sp in zip(st, specs_s))
        d[s] = dd
    print(f"recompute from spec: attractor count and basin entropy equal the CSV, count - cycles = fixed points, P2 + L3 = cycles "
          f"for all {sum(counts)} triadic forms: {'PASS' if ok_dyn else 'FAIL'}")
    print(f"F8 = PMP + MMP + F9 + XMP for all forms: {'PASS' if ok_f8 else 'FAIL'}; F9 recomputation equals the F9 of f4_f9 (#1487): "
          f"{'PASS' if ok_f9 else 'FAIL'}")
    specs = [x["spec"] for s in SEEDS for x in rows[s]]
    print(f"specs across the four seeds: {len(specs)} rows, duplicates {len(specs) - len(set(specs))}: "
          f"{'PASS' if len(specs) == len(set(specs)) else 'FAIL'}")
    if counts != (877, 2110, 1800, 993) or not (ok_dyn and ok_f8 and ok_f9) or len(specs) != len(set(specs)):
        raise SystemExit("CONTROL FAILED")
    keys = ["phi", "K", "H", "L3", "P2", "C1"] + list(struct((0, 0, 0, 0)))
    A = {k: np.concatenate([d[s][k] for s in SEEDS]) for k in keys + ["f4"]}
    A["K"] = np.concatenate([d[s]["K"] for s in SEEDS])
    sd = np.concatenate([np.full(len(d[s]["phi"]), s) for s in SEEDS])
    lv = levels_of(A["f4"])
    grp = cell_groups(sd, A["f4"], lv, list(SEEDS))
    pt = {s: seed_rhos(A, grp[s]) for s in SEEDS}
    got = {m: tuple(round(pt[s][m], 4) for s in SEEDS) for m in ("M0", "M3", "M4")}
    want = {"M0": (0.1070, 0.0559, 0.0833, 0.0617), "M3": (0.1099, 0.0592, 0.0842, 0.0558), "M4": (0.0869, 0.0253, 0.0566, 0.0388)}
    ok_c = got == want
    print("control #1487 per-seed (71, 89, 107, 131): " + "; ".join(f"{m} " + ", ".join(f"{v:+.4f}" for v in got[m]) for m in got)
          + f": {'PASS' if ok_c else 'FAIL'}")
    if not ok_c:
        raise SystemExit("CONTROL #1487 FAILED")
    print(f"design: {len(lv)} F4 levels with >= 100 forms in the pool of {sum(counts)}; (seed, F4) cells with >= 30: "
          + ", ".join(f"seed {s} {len(grp[s])} cells / {sum(len(g) for g in grp[s])} forms" for s in SEEDS))
    rng = np.random.default_rng(BOOT_SEED)
    bs = [{s: seed_rhos(A, resample(grp[s], rng)) for s in SEEDS} for _ in range(N_BOOT)]
    est, se, ci = {}, {}, {}
    for m in MODELS:
        est[m] = {s: pt[s][m] for s in SEEDS}
        se[m] = {s: float(np.std([b[s][m] for b in bs], ddof=1)) for s in SEEDS}
        ci[m] = {s: pct([b[s][m] for b in bs]) for s in SEEDS}
    mt = {m: meta(est[m], se[m]) for m in MODELS}
    for m, (x, y, cs) in MODELS.items():
        lab = f"{m} rho({x},{y}" + (f" | {'+'.join(cs) if len(cs) < 5 else str(len(cs)) + ' controls'}" if cs else "") + ")"
        print(f"{lab}: " + "; ".join(f"{s} {fmt(est[m][s], ci[m][s])}" for s in SEEDS))
        print(f"   meta {fmt(mt[m][0], ci_of(mt[m][0], mt[m][1]))}; Cochran Q {mt[m][2]:.3f}, p = {mt[m][3]:.4f}")
    dres = {}
    for nm, ref in DROPS.items():
        m, r_ = (nm, ref) if isinstance(ref, str) else ref
        e = {s: pt[s][r_] - pt[s][m] for s in SEEDS}
        sd_ = {s: float(np.std([b[s][r_] - b[s][m] for b in bs], ddof=1)) for s in SEEDS}
        mm, sm, q, pq = meta(e, sd_)
        dres[nm] = (mm, sm, mm - ZA * sm > 0)
        print(f"drop {r_} - {m}: {fmt(mm, ci_of(mm, sm))}; share of {r_} {mm / mt[r_][0]:+.3f} -> {'CARRIES' if mm - ZA * sm > 0 else 'NOT_CARRY'}")
    d_f9, d_all = dres["M4"][0], dres["A5"][0]
    dom = "NONE" if d_all <= 0 else ("F9_DOMINANT" if d_f9 >= 0.75 * d_all else "SHARED")
    ident = "IDENTITY_MATTERS" if dres["A7x"][2] else "COUNT_ONLY"
    fin = "ABSORBED" if mt["B4"][0] - ZA * mt["B4"][1] <= 0 else "REMAINS"
    print(f"F9 dominance: drop F9 {d_f9:+.4f}, drop all four types {d_all:+.4f}, ratio {d_f9 / d_all if d_all else float('nan'):.3f} -> {dom}")
    print(f"pair identity: drop of the six pair indicators beyond F9 {fmt(dres['A7x'][0], ci_of(dres['A7x'][0], dres['A7x'][1]))} -> {ident}")
    print(f"final partial (K + H + F9 + F2 + F3 + F7): {fmt(mt['B4'][0], ci_of(mt['B4'][0], mt['B4'][1]))} -> {fin}")
    lo = lambda m: mt[m][0] - ZA * mt[m][1] > 0
    hs = [("H1", not dres["A1"][2]), ("H2", not dres["A2"][2]), ("H3", not dres["A3"][2]), ("H4", dom == "F9_DOMINANT"),
          ("H5", ident == "COUNT_ONLY"), ("H6", dres["C4"][2]), ("H7", not (dres["B1"][2] or dres["B2"][2] or dres["B3"][2])),
          ("H8", fin == "REMAINS"), ("H9", dres["A6"][2]), ("H10", lo("D1") and lo("D2"))]
    for k, t in hs:
        print(f"{k}: {'TRUE' if t else 'FALSE'}")
    print(f"summary: dominance {dom}; identity {ident}; final {fin}; all-cycles F9 drop {'CARRIES' if dres['C4'][2] else 'NOT_CARRY'}; "
          f"{sum(t for _, t in hs)} of 10 hypotheses true")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.parse_args()
    analyze()


if __name__ == "__main__":
    main()
