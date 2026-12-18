"""ergodic_n4_phi_cells: what does Φ carry about attractor count and cycle length beyond F4 and F9?

python org_frontier/studies/ergodic_n4_phi_cells/study.py --quick
Reuses results/seed71_stream.csv and results/seed89_stream.csv (copied unchanged from #1466); no PyPhi scoring.
Hypotheses and cell rule fixed in hypotheses.md (commit 9d19bf27) before this file existed.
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


def pooled_multi(groups):
    """groups: list of (x, [y1..ym]) per cell. Returns (pooled rho per y, per-cell rho per y)."""
    m = len(groups[0][1])
    cx = []
    cy = [[] for _ in range(m)]
    per = [[] for _ in range(m)]
    for x, ys in groups:
        rx = rankdata(x)
        rx = rx - rx.mean()
        cx.append(rx)
        for k, y in enumerate(ys):
            ry = rankdata(y)
            ry = ry - ry.mean()
            cy[k].append(ry)
            d = math.sqrt(float((rx * rx).sum() * (ry * ry).sum()))
            per[k].append(float((rx * ry).sum() / d) if d > 0 else float("nan"))
    X = np.concatenate(cx)
    return [pearson(X, np.concatenate(cy[k])) for k in range(m)], per


def boot(groups):
    rng = np.random.default_rng(BOOT_SEED)
    obs, per = pooled_multi(groups)
    res = []
    for _ in range(N_BOOT):
        gs = []
        for x, ys in groups:
            i = rng.integers(0, len(x), len(x))
            gs.append((x[i], [y[i] for y in ys]))
        res.append(pooled_multi(gs)[0])
    return obs, per, np.array(res)


def cochran(per, ns):
    pairs = [(r, n) for r, n in zip(per, ns) if not math.isnan(r)]
    z = np.arctanh(np.clip([r for r, _ in pairs], -0.999999, 0.999999))
    w = (np.array([n for _, n in pairs]) - 3) / 1.06
    zb = (w * z).sum() / w.sum()
    q = float((w * (z - zb) ** 2).sum())
    return q, float(chi2.sf(q, len(pairs) - 1)), len(pairs)


def fmt(v, c):
    return f"{v:+.4f} [{c[0]:+.4f}, {c[1]:+.4f}]"


def call(ci, ratio):
    return "ABSORBED" if ci[0] <= 0 else ("SURVIVES" if ratio >= 0.5 else "SHRINKS")


def strata_pooled(x, y, key, min_n):
    """pooled within-stratum rho (point only) for the #1466 control."""
    cnt = collections.Counter(key.tolist())
    keep = [k for k, v in cnt.items() if v >= min_n]
    gs = [(x[key == k], [y[key == k]]) for k in keep]
    return pooled_multi(gs)[0][0]


def run_cells(tag, x, ys, names, cellkey, min_n, cell_fmt):
    cnt = collections.Counter(cellkey.tolist())
    keep = sorted(k for k, v in cnt.items() if v >= min_n)
    groups = []
    for k in keep:
        m = cellkey == k
        groups.append((x[m], [y[m] for y in ys]))
    used = sum(len(g[0]) for g in groups)
    print(f"{tag}: cells used={len(keep)} (>= {min_n}), forms used {used} of {len(x)}")
    obs, per, bs = boot(groups)
    ns = [len(g[0]) for g in groups]
    out = {}
    allx = np.concatenate([g[0] for g in groups])
    for j, name in enumerate(names):
        ally = np.concatenate([g[1][j] for g in groups])
        un = rho(allx, ally)
        ci = pct(bs[:, j])
        pj = [p[j] if False else p for p in per[j]]
        defined = [r for r in per[j] if not math.isnan(r)]
        npos = sum(1 for r in defined if r > 0)
        nneg = sum(1 for r in defined if r < 0)
        q, p, df1 = cochran(per[j], ns)
        ratio = obs[j] / un if abs(un) > 1e-12 else float("nan")
        print(f"{tag} {name}: pooled within-cell rho={fmt(obs[j], ci)}; unstratified on same forms={un:+.4f}; "
              f"ratio={ratio:.4f}; cells defined={len(defined)} positive={npos} negative={nneg} "
              f"share positive={npos / len(defined):.4f}; Cochran Q={q:.4f} df={df1 - 1} p={p:.4f}  -> {call(ci, ratio)}")
        out[name] = dict(obs=obs[j], ci=ci, ratio=ratio, share=npos / len(defined), p=p, call=call(ci, ratio))
    for k, g, r in zip(keep, groups, zip(*per)):
        print(f"{tag} cell {cell_fmt(k)} n={len(g[0])}: " + " ".join(f"{nm}={'nan' if math.isnan(v) else format(v, '+.3f')}"
                                                                      for nm, v in zip(names, r)))
    return out, bs, names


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
    ok = (len(t71), len(t89), len(pool), len({r["spec"] for r in pool})) == (877, 2110, 2987, 2987)
    ok = ok and all(d[0] == int(r["n_attractors"]) and abs(d[1] - float(r["basin_entropy"])) < 5e-7
                    for d, r in zip(dyn, pool))
    ok2 = all(d[2] + d[3] == d[0] and d[5] + d[6] == d[3] for d in dyn)
    print(f"counts: seed71 {len(t71)}, seed89 {len(t89)}, pooled triadic {len(pool)}; attractor count and basin "
          f"entropy recomputed from spec equal the CSV for all {len(pool)}: {'PASS' if ok else 'FAIL'}; "
          f"fixed points + cycles = attractor count and P2 + L3 = cycles for all: {'PASS' if ok2 else 'FAIL'}")
    if not (ok and ok2):
        raise SystemExit("COUNT/RECOMPUTE CHECK FAILED")
    phi_str = np.array([r["phi"] for r in pool])
    phi = phi_str.astype(float)
    ff = [f4_f9(s) for s in specs]
    f4 = np.array([a for a, _ in ff])
    f9 = np.array([b for _, b in ff])
    f4lev = np.round(f4 * 8).astype(int)
    assert np.allclose(f4 * 8, f4lev)
    K = np.array([d[0] for d in dyn], float)
    C1 = np.array([d[3] for d in dyn], float)
    C3 = np.array([d[4] for d in dyn])
    P2 = np.array([d[5] for d in dyn], float)
    L3 = np.array([d[6] for d in dyn], float)
    cb = ~np.isnan(C3)
    c = (round(rho(phi, K), 4), round(rho(phi, C1), 4), round(rho(phi[cb], C3[cb]), 4))
    ctrl1 = c == (0.1486, 0.1556, 0.0775)
    print(f"control unstratified: rho(phi,K)={c[0]:.4f} rho(phi,C1)={c[1]:.4f} rho(phi,C3)={c[2]:.4f} "
          f"(C3 on {int(cb.sum())} cycle-bearing forms): {'PASS' if ctrl1 else 'FAIL'}")
    cntf4 = collections.Counter(f4lev.tolist())
    q100 = np.isin(f4lev, [k for k, v in cntf4.items() if v >= 100])
    w = (round(strata_pooled(phi[q100], K[q100], f4lev[q100], 100), 4),
         round(strata_pooled(phi[q100], C1[q100], f4lev[q100], 100), 4))
    q50 = q100 & cb
    w3 = round(strata_pooled(phi[q50], C3[q50], f4lev[q50], 50), 4)
    ctrl2 = (w[0], w[1], w3) == (0.1003, 0.0380, 0.0658)
    print(f"control #1466 within-F4 pooled: rho(phi,K)={w[0]:+.4f} rho(phi,C1)={w[1]:+.4f} rho(phi,C3)={w3:+.4f}: "
          f"{'PASS' if ctrl2 else 'FAIL'}")
    if not (ctrl1 and ctrl2):
        raise SystemExit("CONTROL FAILED")
    cell = f4lev * 10 + f9
    cc = collections.Counter(cell.tolist())
    print(f"cells: {len(cc)} occupied (F9 values {sorted(set(f9.tolist()))}); with >= {MIN_CELL} forms: "
          f"{sum(1 for v in cc.values() if v >= MIN_CELL)} covering {sum(v for v in cc.values() if v >= MIN_CELL)} forms")
    cf = lambda k: f"F4={(k // 10) / 8:.3f},F9={k % 10}"  # noqa: E731
    qa = np.isin(cell, [k for k, v in cc.items() if v >= MIN_CELL])
    resA, bsA, namesA = run_cells("(all forms)", phi[qa], [K[qa], P2[qa], L3[qa], C1[qa]], ["K", "P2", "L3", "C1"],
                                  cell[qa], MIN_CELL, cf)
    # cycle-bearing forms in used cells; cell must also have >= 30 cycle-bearing forms (enforced by min_n)
    qb = qa & cb
    resB, _, _ = run_cells("(cycle-bearing)", phi[qb], [C3[qb]], ["C3"], cell[qb], MIN_CELL_C3, cf)
    dif = bsA[:, 2] - bsA[:, 1]
    dobs = resA["L3"]["obs"] - resA["P2"]["obs"]
    dci = pct(dif)
    print(f"paired difference rho(phi,L3)-rho(phi,P2) within cells = {fmt(dobs, dci)}")
    k, c3 = resA["K"], resB["C3"]
    l3, p2 = resA["L3"], resA["P2"]
    hs = {"H1": k["ci"][0] > 0, "H2": k["obs"] >= 0.07, "H3": c3["ci"][0] > 0, "H4": c3["obs"] >= 0.04,
          "H5": k["share"] >= 0.70, "H6": c3["share"] > 0.50, "H7": k["p"] >= 0.05, "H8": c3["p"] >= 0.05,
          "H9": l3["ci"][0] > 0, "H10": p2["ci"][0] <= 0 <= p2["ci"][1], "H11": dci[0] > 0 or dci[1] < 0}
    for h, v in hs.items():
        print(f"{h}: {'TRUE' if v else 'FALSE'}")
    print(f"verdict: K {k['call']}; C3 {c3['call']}; L3 {l3['call']}; P2 {p2['call']}; C1 (tertiary) {resA['C1']['call']}")


if __name__ == "__main__":
    main()
