"""ergodic_n4_power_seed89: power for (e), why seed 89 is lower, fixed-effects meta-estimate. No new PyPhi scoring.

python org_frontier/studies/ergodic_n4_power_seed89/study.py --quick    # gate + controls + all analyses
Tests and call rules fixed in hypotheses.md before this file existed. CSVs copied unchanged from #1477.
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


def cell_rho(d, g, y="C1"):
    return rho(d["phi"][g], d[y][g])


def seed_stat(d, groups_s, y="C1"):
    return comb([cr(d["phi"], d[y], g) for g in groups_s])


def boot_sd_seed(d, groups_s, rng, y="C1"):
    return float(np.std([comb([cr(d["phi"], d[y], g[rng.integers(0, len(g), len(g))]) for g in groups_s])
                         for _ in range(N_BOOT)], ddof=1))


def analyze():
    t0 = time.time()
    gate()
    rows = {s: load(FILES[s]) for s in SEEDS}
    tri = {s: [x for x in rows[s] if float(x["phi"]) > EPS] for s in SEEDS}
    counts = tuple(len(tri[s]) for s in SEEDS)
    print(f"csv counts: scored " + ", ".join(f"seed {s} {len(rows[s])}" for s in SEEDS) + "; triadic "
          + ", ".join(f"{s} {len(tri[s])}" for s in SEEDS) + f"; pooled triadic {sum(counts)}: "
          + ("PASS" if counts == (877, 2110, 1800, 993) else "FAIL"))
    d = {}
    ok_dyn = True
    for s in SEEDS:
        dd = prep(tri[s])
        dd["P2"] = np.array([lengths(tuple(map(int, x["spec"].split("-"))))[0] for x in tri[s]], float)
        dd["L3"] = np.array([lengths(tuple(map(int, x["spec"].split("-"))))[1] for x in tri[s]], float)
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

    # ---------- (1) power for (e) ----------
    A = cat([d[s] for s in SEEDS])
    n_tri = len(A["phi"])
    sets = efsets(A)
    ok, col, nst = sets["F4"]
    idx = np.flatnonzero(ok)
    n_obs = len(idx)
    x, y, lab = A["phi"][idx], A["F6"][idx], col[idx]
    none, st, delta = rho(x, y), pooled(x, y, lab), None
    delta = st - none
    rng = np.random.default_rng(BOOT_SEED)
    bs = []
    for _ in range(N_BOOT):
        i = rng.integers(0, n_obs, n_obs)
        bs.append(pooled(x[i], y[i], lab[i]) - rho(x[i], y[i]))
    se = float(np.std(bs, ddof=1))
    ci = pct(bs)
    print(f"(1) four-seed pool {n_tri} triadic forms; common set {sets['n_common']} forms in {sets['cells']} (F4,F9) cells with >= 30; "
          f"F4 strata {nst}, analysis forms {n_obs}: none {none:+.4f}; F4-alone {st:+.4f}; (e) delta = {fmt(delta, ci)}; "
          f"bootstrap SE {se:.4f}")
    frac = n_obs / n_tri
    nreq = {}
    for nm, dv in (("pooled point", delta), ("0.0471", 0.0471)):
        nr = n_obs * ((ZA + ZB) * se / abs(dv)) ** 2 if dv != 0 else float("inf")
        nreq[nm] = nr
        print(f"(1) normal approximation, delta = {nm} ({dv:+.4f}): analysis forms needed for 80% power {nr:,.0f} "
              f"({nr / n_obs:.2f}x current {n_obs}); total triadic forms needed {nr / frac:,.0f} "
              f"({(nr / frac) / n_tri:.2f}x current pool {n_tri}) -> {'POWER_SHORT' if nr > n_obs else 'POWER_OK'}")
    # subsampling check
    fr = [round(0.1 * k, 1) for k in range(2, 11)]
    sub = {}
    rng = np.random.default_rng(BOOT_SEED)
    for f in fr:
        m = int(round(f * n_obs))
        vals = []
        for _ in range(400):
            i = rng.choice(n_obs, m, replace=False)
            vals.append(pooled(x[i], y[i], lab[i]) - rho(x[i], y[i]))
        sub[f] = float(np.std(vals, ddof=1))
        if f == 1.0:
            sub[f] = se  # subsampling all forms without replacement gives no variation; use the bootstrap SE
    for nm, dv in (("pooled point", delta), ("0.0471", 0.0471)):
        pw = {f: float(norm.cdf(abs(dv) / sub[f] - ZA) + norm.cdf(-abs(dv) / sub[f] - ZA)) for f in fr}
        hit = [f for f in fr if pw[f] >= 0.80]
        txt = ", ".join(f"{f:.1f}:{pw[f]:.2f}" for f in fr)
        if hit:
            f0 = hit[0]
            res = f"smallest fraction with power >= 0.80: {f0:.1f} (about {f0 * n_obs:,.0f} analysis forms)"
        else:
            res = "not reached within the pool"
        print(f"(1) subsampling check, delta = {nm}: power by fraction " + txt + f"; {res}; subsample SD at f=1.0 {sub[1.0]:.4f}")

    # ---------- (2) why seed 89 is lower ----------
    P3 = cat([d[s] for s in (71, 89, 107)])
    sd3 = np.concatenate([np.full(len(d[s]["phi"]), s) for s in (71, 89, 107)])
    lv3 = levels_of(P3["f4"])
    grp3 = cell_groups(sd3, P3["f4"], lv3, [71, 89, 107])
    for s in (71, 89, 107):
        P3.setdefault("P2", None)
    P3["P2"] = np.concatenate([d[s]["P2"] for s in (71, 89, 107)])
    P3["L3"] = np.concatenate([d[s]["L3"] for s in (71, 89, 107)])
    rs = {s: seed_stat(P3, grp3[s]) for s in (71, 89, 107)}
    ctl = tuple(round(rs[s], 4) for s in (71, 89, 107))
    print(f"control #1477 per-seed within-F4 rho(phi,cycles): 71 {ctl[0]:+.4f}, 89 {ctl[1]:+.4f}, 107 {ctl[2]:+.4f} "
          f"(expected +0.0865, +0.0229, +0.0615): {'PASS' if ctl == (0.0865, 0.0229, 0.0615) else 'FAIL'}")
    G = (rs[71] + rs[107]) / 2 - rs[89]
    print(f"(2) gap G = mean(71, 107) - 89 = {G:+.4f}")
    # E1
    lev = {s: {int(P3['f4'][g][0]): g for g in grp3[s]} for s in (71, 89, 107)}
    common_levels = sorted(set.intersection(*[set(lev[s]) for s in (71, 89, 107)]))
    lr = {s: {L: cell_rho(P3, lev[s][L]) for L in common_levels} for s in (71, 89, 107)}
    own, com = {}, {}
    wts = {L: sum(len(lev[s][L]) for s in (71, 89, 107)) for L in common_levels}
    for s in (71, 89, 107):
        w = np.array([len(lev[s][L]) for L in common_levels], float)
        v = np.array([lr[s][L] for L in common_levels])
        own[s] = float((w * v).sum() / w.sum())
        wc = np.array([wts[L] for L in common_levels], float)
        com[s] = float((wc * v).sum() / wc.sum())
    Gown = (own[71] + own[107]) / 2 - own[89]
    Gcom = (com[71] + com[107]) / 2 - com[89]
    share = 1 - Gcom / Gown if Gown > 0 else float("nan")
    e1 = ("NOT_APPLICABLE" if Gown <= 0 else "EXPLAINS" if share >= 0.5 else "NOT" if share <= 0.25 else "PARTIAL")
    print(f"(2 E1) F4 levels common to all three seeds: {len(common_levels)} of {len(lv3)}; own-weighted 71 {own[71]:+.4f}, "
          f"89 {own[89]:+.4f}, 107 {own[107]:+.4f}; common-weighted 71 {com[71]:+.4f}, 89 {com[89]:+.4f}, 107 {com[107]:+.4f}; "
          f"gap own {Gown:+.4f}, common {Gcom:+.4f}, share explained {share:+.3f} -> {e1}")
    dist = "; ".join(f"F4 {L / 8:g}: " + "/".join(str(len(lev[s][L])) for s in (71, 89, 107)) for L in common_levels)
    print(f"(2 E1) cell sizes (71/89/107) by F4 level: {dist}")
    # E2
    sds, iq = {}, {}
    for s in (71, 89, 107):
        ii = np.concatenate(grp3[s])
        sds[s] = (float(np.std(P3["phi"][ii], ddof=1)), float(np.std(P3["C1"][ii], ddof=1)))
        iq[s] = (float(np.subtract(*np.percentile(P3["phi"][ii], [75, 25]))), float(np.subtract(*np.percentile(P3["C1"][ii], [75, 25]))))
    rphi = sds[89][0] / ((sds[71][0] + sds[107][0]) / 2)
    rc1 = sds[89][1] / ((sds[71][1] + sds[107][1]) / 2)
    e2 = "RESTRICTED" if min(rphi, rc1) < 0.90 else ("NOT_RESTRICTED" if min(rphi, rc1) >= 0.95 else "MILD")
    print(f"(2 E2) SD phi: 71 {sds[71][0]:.4f}, 89 {sds[89][0]:.4f}, 107 {sds[107][0]:.4f} (ratio {rphi:.4f}); SD cycles: "
          f"71 {sds[71][1]:.4f}, 89 {sds[89][1]:.4f}, 107 {sds[107][1]:.4f} (ratio {rc1:.4f}); IQR phi "
          + "/".join(f"{iq[s][0]:.4f}" for s in (71, 89, 107)) + "; IQR cycles " + "/".join(f"{iq[s][1]:.4f}" for s in (71, 89, 107))
          + f" -> {e2}")
    # E3
    rp2 = {s: seed_stat(P3, grp3[s], "P2") for s in (71, 89, 107)}
    rl3 = {s: seed_stat(P3, grp3[s], "L3") for s in (71, 89, 107)}
    Gp2 = (rp2[71] + rp2[107]) / 2 - rp2[89]
    Gl3 = (rl3[71] + rl3[107]) / 2 - rl3[89]
    shr = {}
    for s in (71, 89, 107):
        ii = np.concatenate(grp3[s])
        shr[s] = float(P3["L3"][ii].sum() / P3["C1"][ii].sum())
    if G <= 0:
        e3 = "NOT_APPLICABLE"
    elif Gp2 >= 0.5 * G and Gl3 >= 0.5 * G:
        e3 = "BOTH_LOWER"
    elif (Gp2 >= 0.5 * G and Gl3 <= 0.25 * G) or (Gl3 >= 0.5 * G and Gp2 <= 0.25 * G):
        e3 = "MIX"
    else:
        e3 = "UNCLEAR"
    print(f"(2 E3) within-F4 rho(phi,P2): 71 {rp2[71]:+.4f}, 89 {rp2[89]:+.4f}, 107 {rp2[107]:+.4f} (gap {Gp2:+.4f}); "
          f"rho(phi,L3): 71 {rl3[71]:+.4f}, 89 {rl3[89]:+.4f}, 107 {rl3[107]:+.4f} (gap {Gl3:+.4f}); share of cycles of length >= 3: "
          + "/".join(f"{shr[s]:.4f}" for s in (71, 89, 107)) + f" -> {e3}")
    # E4
    tsh = {s: len(tri[s]) / len(rows[s]) for s in SEEDS}
    spread = max(tsh[s] for s in (71, 89, 107)) - min(tsh[s] for s in (71, 89, 107))
    e4 = "SIMILAR" if spread < 0.05 else "DIFFERENT"
    print("(2 E4) triadic share of scored forms: " + ", ".join(f"seed {s} {tsh[s]:.4f}" for s in SEEDS)
          + f"; spread across 71/89/107 {spread:.4f} -> {e4}")
    # E5
    rng = np.random.default_rng(BOOT_SEED)
    n3 = len(sd3)
    Tobs = G
    ge = 0
    NP = 2000
    for _ in range(NP):
        pm = rng.permutation(n3)
        lab_p = np.empty(n3, int)
        a = len(d[71]["phi"])
        b = a + len(d[89]["phi"])
        lab_p[pm[:a]] = 71
        lab_p[pm[a:b]] = 89
        lab_p[pm[b:]] = 107
        gp = cell_groups(lab_p, P3["f4"], lv3, [71, 89, 107])
        if any(len(gp[s]) == 0 for s in (71, 89, 107)):
            continue
        rr = {s: seed_stat(P3, gp[s]) for s in (71, 89, 107)}
        ge += ((rr[71] + rr[107]) / 2 - rr[89]) >= Tobs
    pval = (1 + ge) / (1 + NP)
    e5 = "NOISE_CONSISTENT" if pval >= 0.05 else "SEED_DIFFERENCE"
    print(f"(2 E5) permutation of seed labels, {NP} permutations: T_obs {Tobs:+.4f}; permutations with T >= T_obs: {ge}; "
          f"p = {pval:.4f} -> {e5}")

    # ---------- (3) meta ----------
    A4 = cat([d[s] for s in SEEDS])
    sd4 = np.concatenate([np.full(len(d[s]["phi"]), s) for s in SEEDS])
    lv4 = levels_of(A4["f4"])
    grp4 = cell_groups(sd4, A4["f4"], lv4, list(SEEDS))
    est, ses, cis = {}, {}, {}
    for s in SEEDS:
        est[s] = seed_stat(A4, grp4[s])
        rng = np.random.default_rng(BOOT_SEED)
        vals = [seed_stat_boot(A4, grp4[s], rng) for _ in range(N_BOOT)]
        ses[s] = float(np.std(vals, ddof=1))
        cis[s] = pct(vals)
    w = {s: 1 / ses[s] ** 2 for s in SEEDS}
    meta = sum(w[s] * est[s] for s in SEEDS) / sum(w.values())
    mse = math.sqrt(1 / sum(w.values()))
    mci = (meta - ZA * mse, meta + ZA * mse)
    Q = sum(w[s] * (est[s] - meta) ** 2 for s in SEEDS)
    pq = float(chi2.sf(Q, len(SEEDS) - 1))
    pooled4 = comb([cr(A4["phi"], A4["C1"], g) for s in SEEDS for g in grp4[s]])
    mcall = "POSITIVE" if mci[0] > 0 else "NOT_POSITIVE"
    for s in SEEDS:
        print(f"(3) seed {s}: {len(grp4[s])} cells, {sum(len(g) for g in grp4[s])} forms, within-F4 rho(phi,cycles) "
              f"{fmt(est[s], cis[s])}; bootstrap SE {ses[s]:.4f}")
    print(f"(3) fixed-effects meta-estimate {fmt(meta, mci)}; SE {mse:.4f}; Cochran Q {Q:.3f} (df 3), p = {pq:.4f}; "
          f"pooled within-(seed, F4) estimate {pooled4:+.4f} -> {mcall}")
    hs = [("H1", nreq["pooled point"] > n_obs), ("H2", nreq["0.0471"] <= n_obs), ("H3", e1 in ("NOT", "PARTIAL")),
          ("H4", e2 == "NOT_RESTRICTED"), ("H5", e3 == "BOTH_LOWER"), ("H6", e4 == "SIMILAR"),
          ("H7", e5 == "NOISE_CONSISTENT"), ("H8", mcall == "POSITIVE" and pq >= 0.05)]
    for k, t in hs:
        print(f"{k}: {'TRUE' if t else 'FALSE'}")
    print(f"summary: power pooled {'POWER_SHORT' if nreq['pooled point'] > n_obs else 'POWER_OK'}, power 0.0471 "
          f"{'POWER_SHORT' if nreq['0.0471'] > n_obs else 'POWER_OK'}, E1 {e1}, E2 {e2}, E3 {e3}, E4 {e4}, E5 {e5}, meta {mcall}; "
          f"{sum(t for _, t in hs)} of 8 hypotheses true; {time.time() - t0:.0f}s")


def seed_stat_boot(d, groups_s, rng, y="C1"):
    return comb([cr(d["phi"], d[y], g[rng.integers(0, len(g), len(g))]) for g in groups_s])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.parse_args()
    analyze()


if __name__ == "__main__":
    main()
