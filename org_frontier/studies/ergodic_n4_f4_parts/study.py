"""ergodic_n4_f4_parts: which part of F4 (net sensitivity) masks Φ's link to fixed points?

python org_frontier/studies/ergodic_n4_f4_parts/study.py --quick
Reuses results/seed71_stream.csv and results/seed89_stream.csv (copied unchanged from #1469); no PyPhi scoring.
Hypotheses, strata rule and predictions fixed in hypotheses.md (commit 701b863a) before this file existed.
"""

from __future__ import annotations

import argparse
import collections
import csv
import math
import os
import sys

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
from scipy.stats import chi2, rankdata  # noqa: E402

from org_frontier.classifier.classifier import classify_rules  # noqa: E402
from org_frontier.ergodicity._boolean_ergo import (  # noqa: E402
    find_attractors, next_map, rules_memoryless, rules_sticky,
)

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
S71, S89 = os.path.join(RES, "seed71_stream.csv"), os.path.join(RES, "seed89_stream.csv")
LABELS = ("W", "S", "C", "D")
BOOT_SEED, N_BOOT, EPS = 11, 2000, 1e-6
MIN_CELL, MIN_CELL_C3 = 30, 30


def rules_of(spec):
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


def dynamics(spec):
    """(attractor count, basin entropy, fixed points, cycles, mean cycle length (NaN if none), P2, L3)."""
    atts = find_attractors(next_map(rules_of(spec), 4))
    ent = -sum((len(b) / 16) * math.log2(len(b) / 16) for _, b in atts if b)
    cyc = [len(c) for c, _ in atts if len(c) >= 2]
    return (len(atts), ent, len(atts) - len(cyc), len(cyc),
            sum(cyc) / len(cyc) if cyc else float("nan"),
            sum(1 for x in cyc if x == 2), sum(1 for x in cyc if x >= 3))


def f4_f9(spec):
    """F4 net sensitivity and F9 n_negative_mutual_pairs, definitions as in #1461-#1466."""
    sens, edge = 0.0, {}
    for j, t in enumerate(spec):
        f = [(t >> x) & 1 for x in range(8)]
        sens += sum(f[x] != f[x ^ (1 << i)] for x in range(8) for i in range(3)) / 8
        o = [i for i in range(4) if i != j]
        for k in range(3):
            d = {f[x | (1 << k)] - f[x] for x in range(8) if not (x >> k) & 1}
            edge[(j, o[k])] = None if d == {0} else 1 if d <= {0, 1} else -1 if d <= {0, -1} else 0
    f9 = 0
    for i in range(4):
        for j in range(i + 1, 4):
            a, b = edge[(i, j)], edge[(j, i)]
            f9 += a is not None and b is not None and a != 0 and b != 0 and a * b == -1
    return sens, int(f9)


def gate():
    m = classify_rules(rules_memoryless())
    s = classify_rules(rules_sticky())
    ok = (m.structure == "triadic" and abs(m.max_phi - 2) < 1e-6
          and s.structure == "dyadic" and abs(s.max_phi) < 1e-9)
    print(f"gate: memoryless {m.structure} Φ={m.max_phi:.6f}; sticky {s.structure} Φ={s.max_phi:.6f}  "
          f"{'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("GATE FAILED")


def load(path):
    with open(path) as fh:
        return list(csv.DictReader(fh))


def pct(xs):
    lo, hi = np.nanpercentile(xs, [2.5, 97.5])
    return float(lo), float(hi)


def pearson(a, b):
    a, b = a - a.mean(), b - b.mean()
    d = math.sqrt(float((a * a).sum() * (b * b).sum()))
    return float((a * b).sum() / d) if d > 0 else 0.0


def rho(a, b):
    return pearson(rankdata(a), rankdata(b))


def codes(*cols):
    m = np.stack(cols, axis=1)
    return np.unique(m, axis=0, return_inverse=True)[1].reshape(-1)


def segments(lab):
    order = np.argsort(lab, kind="stable")
    ls = lab[order]
    return order, np.split(np.arange(len(ls)), np.flatnonzero(np.diff(ls)) + 1)


def pooled(x, y, lab, per=False):
    order, segs = segments(lab)
    xs, ys = x[order], y[order]
    cx, cy, rs, ns = [], [], [], []
    for s in segs:
        rx, ry = rankdata(xs[s]), rankdata(ys[s])
        rx, ry = rx - rx.mean(), ry - ry.mean()
        cx.append(rx)
        cy.append(ry)
        if per:
            d = math.sqrt(float((rx * rx).sum() * (ry * ry).sum()))
            rs.append(float((rx * ry).sum() / d) if d > 0 else float("nan"))
            ns.append(len(s))
    r = pearson(np.concatenate(cx), np.concatenate(cy))
    return (r, rs, ns, [int(lab[order][s[0]]) for s in segs]) if per else r


def cochran(per, ns):
    pairs = [(r, n) for r, n in zip(per, ns) if not math.isnan(r)]
    z = np.arctanh(np.clip([r for r, _ in pairs], -0.999999, 0.999999))
    w = (np.array([n for _, n in pairs]) - 3) / 1.06
    zb = (w * z).sum() / w.sum()
    q = float((w * (z - zb) ** 2).sum())
    return q, float(chi2.sf(q, len(pairs) - 1)), len(pairs)


def fmt(v, c):
    return f"{v:+.4f} [{c[0]:+.4f}, {c[1]:+.4f}]"


def run_set(phi, f6, schemes, diffs):
    """schemes: name -> label array on the same forms. Returns obs, ci, per-scheme descriptive, diff obs/ci."""
    rng = np.random.default_rng(BOOT_SEED)
    obs = {k: pooled(phi, f6, lab) for k, lab in schemes.items()}
    draws = {k: [] for k in schemes}
    n = len(phi)
    for _ in range(N_BOOT):
        i = rng.integers(0, n, n)
        for k, lab in schemes.items():
            draws[k].append(pooled(phi[i], f6[i], lab[i]))
    ci = {k: pct(v) for k, v in draws.items()}
    dobs = {(a, b): obs[a] - obs[b] for a, b in diffs}
    dci = {(a, b): pct(np.array(draws[a]) - np.array(draws[b])) for a, b in diffs}
    desc = {}
    for k, lab in schemes.items():
        r, rs, ns, ls = pooled(phi, f6, lab, per=True)
        defined = [v for v in rs if not math.isnan(v)]
        npos = sum(1 for v in defined if v > 0)
        q, p, k1 = cochran(rs, ns) if len(defined) > 1 else (float("nan"), float("nan"), len(defined))
        desc[k] = dict(strata=len(rs), defined=len(defined), pos=npos, neg=sum(1 for v in defined if v < 0),
                       share=npos / len(defined), q=q, p=p, rs=rs, ns=ns, ls=ls)
    return obs, ci, desc, dobs, dci


def show(tag, forms, obs, ci, desc, dobs, dci, names):
    print(f"{tag}: forms={forms}")
    for k in names:
        d = desc[k]
        print(f"{tag} {k}: pooled rho(phi,F6)={fmt(obs[k], ci[k])}; strata={d['strata']} defined={d['defined']} "
              f"positive={d['pos']} negative={d['neg']} share positive={d['share']:.4f}; "
              f"Cochran Q={d['q']:.4f} df={d['defined'] - 1} p={d['p']:.4f}")
    for (a, b), v in dobs.items():
        print(f"{tag} paired {a} - {b} = {fmt(v, dci[(a, b)])}")


def components(spec):
    """Integer node sensitivities (8*s_j) and the pre-registered components A1-A7, A9."""
    s8, edges = [], 0
    for t in spec:
        f = [(t >> x) & 1 for x in range(8)]
        tot = 0
        for i in range(3):
            c = sum(f[x] != f[x ^ (1 << i)] for x in range(8))
            tot += c
            edges += c > 0
        s8.append(tot)
    v = sorted(s8, reverse=True)
    return {"F4x8": sum(s8), "A1": v[0], "A2": v[3], "A3": sum(x > 12 for x in s8), "A4": v[1], "A5": v[2],
            "A6": v[0] - v[3], "A7": edges, "A9": tuple(v)}


NAMES = {"A1": "max node sensitivity", "A2": "min node sensitivity", "A3": "number of sensitive nodes (s>1.5)",
         "A4": "second-largest node sensitivity", "A5": "third-largest node sensitivity",
         "A6": "sensitivity range", "A7": "number of essential edges", "A9": "full sorted sensitivity vector"}


def call(dci, key, ref):
    if dci[(key, ref)][0] > 0:
        return "EXCEEDS_F4"
    if dci[(key, "UN")][0] > 0:
        return "REPRODUCES" if dci[(key, ref)][0] <= 0 <= dci[(key, ref)][1] else (
            "PARTIAL" if dci[(key, ref)][1] < 0 else "EXCEEDS_F4")
    return "NOT_MASKING"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="accepted for CI parity; the full analysis always runs")
    ap.parse_args()
    gate()
    s71, s89 = load(S71), load(S89)
    tri = lambda rows: [r for r in rows if float(r["phi"]) > EPS]  # noqa: E731
    t71, t89 = tri(s71), tri(s89)
    bad = 0
    for r in (t71[0], t89[0]):
        spec = tuple(map(int, r["spec"].split("-")))
        bad += any(str(v) != r[k] for k, v in measure(spec).items())
    print(f"quick recompute: {2 - bad}/2 rows match (first triadic row of seed 71 and seed 89)")
    if bad:
        raise SystemExit("QUICK MISMATCH")
    pool = t71 + t89
    specs = [tuple(map(int, r["spec"].split("-"))) for r in pool]
    dyn = [dynamics(s) for s in specs]
    comp = [components(s) for s in specs]
    ok = (len(t71), len(t89), len(pool), len({r["spec"] for r in pool})) == (877, 2110, 2987, 2987)
    ok = ok and all(d[0] == int(r["n_attractors"]) and abs(d[1] - float(r["basin_entropy"])) < 5e-7
                    for d, r in zip(dyn, pool))
    ok2 = all(d[0] - d[3] == d[2] for d in dyn)
    f4lev = np.round(np.array([a for a, _ in [f4_f9(s) for s in specs]]) * 8).astype(int)
    f9 = np.array([b for _, b in [f4_f9(s) for s in specs]])
    ok3 = all(c["F4x8"] == k for c, k in zip(comp, f4lev))
    print(f"counts: seed71 {len(t71)}, seed89 {len(t89)}, pooled triadic {len(pool)}; attractor count and basin "
          f"entropy recomputed from spec equal the CSV for all {len(pool)}: {'PASS' if ok else 'FAIL'}; "
          f"attractor count - cycles = fixed points for all: {'PASS' if ok2 else 'FAIL'}; "
          f"sum of node sensitivities = F4 for all: {'PASS' if ok3 else 'FAIL'}")
    if not (ok and ok2 and ok3):
        raise SystemExit("COUNT/RECOMPUTE CHECK FAILED")
    phi = np.array([float(r["phi"]) for r in pool])
    f6 = np.array([d[2] for d in dyn], float)
    K = np.array([d[0] for d in dyn], float)
    C1 = np.array([d[3] for d in dyn], float)
    C3 = np.array([d[4] for d in dyn])
    c0 = round(rho(phi, f6), 4)
    print(f"control unstratified (all forms): rho(phi,F6)={c0:.4f}: {'PASS' if c0 == 0.0282 else 'FAIL'}")
    joint = codes(f4lev, f9)
    cj = collections.Counter(joint.tolist())
    common = np.isin(joint, [k for k, v in cj.items() if v >= MIN_CELL])
    idx = np.flatnonzero(common)
    cph, cf6 = phi[idx], f6[idx]
    f4c, jc = codes(f4lev[idx]), codes(f4lev[idx], f9[idx])
    zero = np.zeros(len(idx), int)
    o0, c0_, d0, do0, dc0 = run_set(cph, cf6, {"UN": zero, "F4": f4c, "JOINT": jc}, [("F4", "UN"), ("JOINT", "F4")])
    ctrl = (len(idx), round(o0["UN"], 4), round(o0["F4"], 4), round(o0["JOINT"], 4)) == (2629, 0.0406, 0.0877, 0.0853)
    print(f"control #1469 reproduced: 2629 forms, none {o0['UN']:+.4f}, F4-alone {o0['F4']:+.4f}, joint {o0['JOINT']:+.4f}: "
          f"{'PASS' if ctrl else 'FAIL'}")
    kj = (round(pooled(phi[idx], K[idx], jc), 4), round(pooled(phi[idx], C1[idx], jc), 4))
    ctrl2 = kj == (0.1070, 0.0389)
    print(f"control #1467 reproduced: joint-cell rho(phi,K)={kj[0]:+.4f}, rho(phi,C1)={kj[1]:+.4f}: "
          f"{'PASS' if ctrl2 else 'FAIL'}")
    if not (c0 == 0.0282 and ctrl and ctrl2):
        raise SystemExit("CONTROL FAILED")
    # --- components
    res = {}
    for key in ("A1", "A2", "A3", "A4", "A5", "A6", "A7", "A9"):
        vals = [comp[i][key] for i in idx]
        xc = codes(*([np.array([v[j] for v in vals]) for j in range(4)] if key == "A9" else [np.array(vals)]))
        cnt = collections.Counter(xc.tolist())
        used = np.isin(xc, [k for k, v in cnt.items() if v >= MIN_CELL])
        n_levels, n_used = len(cnt), sum(1 for v in cnt.values() if v >= MIN_CELL)
        sub = {"UN": np.zeros(int(used.sum()), int), "F4": f4c[used], key: xc[used]}
        o, c, d, do, dc = run_set(cph[used], cf6[used], sub, [(key, "UN"), (key, "F4"), ("F4", "UN")])
        gain = do[(key, "UN")] / do[("F4", "UN")] if do[("F4", "UN")] != 0 else float("nan")
        cl = call(dc, key, "F4")
        print(f"[{key} {NAMES[key]}] strata used {n_used} of {n_levels} levels, covering {int(used.sum())} forms; "
              f"pooled rho(phi,F6)={fmt(o[key], c[key])}; none {o['UN']:+.4f}; F4-alone {o['F4']:+.4f}; "
              f"strata positive {d[key]['pos']}/{d[key]['defined']}; Cochran Q={d[key]['q']:.4f} df={d[key]['defined'] - 1} p={d[key]['p']:.4f}")
        print(f"[{key}] paired {key} - none = {fmt(do[(key, 'UN')], dc[(key, 'UN')])}; {key} - F4-alone = "
              f"{fmt(do[(key, 'F4')], dc[(key, 'F4')])}; gain ratio vs F4 = {gain:.3f}  -> {cl}")
        res[key] = dict(obs=o[key], dc=dc, cl=cl, gain=gain, n=int(used.sum()))
    # --- secondary
    sec = {}
    for tname, y, base in (("K", K, np.ones(len(pool), bool)), ("C1", C1, np.ones(len(pool), bool)),
                           ("C3", C3, ~np.isnan(C3))):
        sel = idx[base[idx]]
        a, b = codes(f4lev[sel]), codes(f4lev[sel], f9[sel])
        ca, cb_ = collections.Counter(a.tolist()), collections.Counter(b.tolist())
        keep = np.isin(a, [k for k, v in ca.items() if v >= (MIN_CELL)]) & np.isin(b, [k for k, v in cb_.items() if v >= MIN_CELL])
        sub = {"F4": a[keep], "JOINT": b[keep]}
        o, c, d, do, dc = run_set(phi[sel][keep], y[sel][keep], sub, [("JOINT", "F4")])
        print(f"(secondary {tname}) forms={int(keep.sum())}: F4-alone {fmt(o['F4'], c['F4'])} (strata {d['F4']['strata']}, "
              f"positive {d['F4']['pos']}/{d['F4']['defined']}, Q p={d['F4']['p']:.4f}); joint {fmt(o['JOINT'], c['JOINT'])} "
              f"(strata {d['JOINT']['strata']}, positive {d['JOINT']['pos']}/{d['JOINT']['defined']}, Q p={d['JOINT']['p']:.4f}); "
              f"paired joint - F4-alone = {fmt(do[('JOINT', 'F4')], dc[('JOINT', 'F4')])}")
        sec[tname] = dc[("JOINT", "F4")]
    A = [k for k in ("A1", "A2", "A3", "A4", "A5", "A6", "A7")]
    best = max(A, key=lambda k: res[k]["obs"])
    hs = {"H1": any(res[k]["dc"][(k, "UN")][0] > 0 for k in A), "H2": res["A2"]["dc"][("A2", "UN")][0] > 0,
          "H3": res["A1"]["dc"][("A1", "UN")][0] > 0, "H4": res["A7"]["dc"][("A7", "UN")][0] > 0,
          "H5": all(res[k]["dc"][(k, "F4")][0] <= 0 for k in A), "H6": res[best]["obs"] >= 0.07,
          "H7": res[best]["dc"][(best, "F4")][0] <= 0 <= res[best]["dc"][(best, "F4")][1],
          "H8": res["A9"]["dc"][("A9", "F4")][0] <= 0 <= res["A9"]["dc"][("A9", "F4")][1],
          "H9": sec["K"][0] <= 0 <= sec["K"][1], "H10": sec["C1"][0] <= 0 <= sec["C1"][1],
          "H11": sec["C3"][0] <= 0 <= sec["C3"][1]}
    print(f"best component (A1-A7 by pooled rho): {best} {NAMES[best]}")
    print("calls: " + "; ".join(f"{k} {res[k]['cl']}" for k in ("A1", "A2", "A3", "A4", "A5", "A6", "A7", "A9")))
    for h, v in hs.items():
        print(f"{h}: {'TRUE' if v else 'FALSE'}")


if __name__ == "__main__":
    main()
