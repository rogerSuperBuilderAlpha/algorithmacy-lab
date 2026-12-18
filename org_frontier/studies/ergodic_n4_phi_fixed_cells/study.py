"""ergodic_n4_phi_fixed_cells: does Φ's surviving link to attractor count sit with fixed points, inside (F4, F9) cells?

python org_frontier/studies/ergodic_n4_phi_fixed_cells/study.py --quick
Reuses results/seed71_stream.csv and results/seed89_stream.csv (copied unchanged from #1467); no PyPhi scoring.
Hypotheses and cell rule fixed in hypotheses.md (commit 90fa953f) before this file existed.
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


def centred(groups):
    """groups: list of (phi, F6, C1, K) arrays per cell. Returns pooled centred-rank vectors and per-cell rhos."""
    cols = [[] for _ in range(4)]
    per = {n: [] for n in ("F6", "C1", "K")}
    for g in groups:
        rk = []
        for a in g:
            r = rankdata(a)
            rk.append(r - r.mean())
        for j in range(4):
            cols[j].append(rk[j])
        for n, j in (("F6", 1), ("C1", 2), ("K", 3)):
            d = math.sqrt(float((rk[0] * rk[0]).sum() * (rk[j] * rk[j]).sum()))
            per[n].append(float((rk[0] * rk[j]).sum() / d) if d > 0 else float("nan"))
    return [np.concatenate(c) for c in cols], per


def partial(a, b, z):
    r_ab, r_az, r_bz = pearson(a, b), pearson(a, z), pearson(b, z)
    return (r_ab - r_az * r_bz) / math.sqrt((1 - r_az ** 2) * (1 - r_bz ** 2))


def stats(groups):
    (P, F, C, K), per = centred(groups)
    allp = np.concatenate([g[0] for g in groups])
    allf = np.concatenate([g[1] for g in groups])
    s = {"F6": pearson(P, F), "C1": pearson(P, C), "K": pearson(P, K),
         "pK|C1": partial(P, K, C), "pK|F6": partial(P, K, F), "unF6": rho(allp, allf)}
    s["dF6_un"] = s["F6"] - s["unF6"]
    s["dF6_C1"] = s["F6"] - s["C1"]
    return s, per


def boot(groups):
    rng = np.random.default_rng(BOOT_SEED)
    obs, per = stats(groups)
    res = []
    for _ in range(N_BOOT):
        gs = []
        for g in groups:
            i = rng.integers(0, len(g[0]), len(g[0]))
            gs.append(tuple(a[i] for a in g))
        res.append(stats(gs)[0])
    return obs, per, {k: pct([r[k] for r in res]) for k in obs}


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
    if ci[0] <= 0:
        return "ABSORBED"
    return "SURVIVES" if (ratio is None or ratio >= 0.5) else "SHRINKS"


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
    ok2 = all(d[0] - d[3] == d[2] for d in dyn)
    print(f"counts: seed71 {len(t71)}, seed89 {len(t89)}, pooled triadic {len(pool)}; attractor count and basin "
          f"entropy recomputed from spec equal the CSV for all {len(pool)}: {'PASS' if ok else 'FAIL'}; "
          f"attractor count - cycles = fixed points for all: {'PASS' if ok2 else 'FAIL'}")
    if not (ok and ok2):
        raise SystemExit("COUNT/RECOMPUTE CHECK FAILED")
    phi = np.array([float(r["phi"]) for r in pool])
    ff = [f4_f9(s) for s in specs]
    f4 = np.array([a for a, _ in ff])
    f9 = np.array([b for _, b in ff])
    f4lev = np.round(f4 * 8).astype(int)
    assert np.allclose(f4 * 8, f4lev)
    K = np.array([d[0] for d in dyn], float)
    F6 = np.array([d[2] for d in dyn], float)
    C1 = np.array([d[3] for d in dyn], float)
    c = (round(rho(phi, K), 4), round(rho(phi, C1), 4), round(rho(phi, F6), 4))
    ctrl1 = c == (0.1486, 0.1556, 0.0282)
    print(f"control unstratified (all forms): rho(phi,K)={c[0]:.4f} rho(phi,C1)={c[1]:.4f} rho(phi,F6)={c[2]:.4f}: "
          f"{'PASS' if ctrl1 else 'FAIL'}")
    cell = f4lev * 10 + f9
    cc = collections.Counter(cell.tolist())
    keep = sorted(k for k, v in cc.items() if v >= MIN_CELL)
    nused = sum(cc[k] for k in keep)
    qa = np.isin(cell, keep)
    cf = lambda k: f"F4={(k // 10) / 8:.3f},F9={k % 10}"  # noqa: E731
    groups = [tuple(a[cell == k] for a in (phi, F6, C1, K)) for k in keep]
    ns = [len(g[0]) for g in groups]
    print(f"cells: {len(cc)} occupied; with >= {MIN_CELL} forms: {len(keep)} covering {nused} forms")
    obs, per, ci = boot(groups)
    ctrl2 = (len(keep), nused, round(obs["K"], 4), round(obs["C1"], 4)) == (27, 2629, 0.1070, 0.0389)
    print(f"control #1467 reproduced: 27 cells, 2629 forms, pooled within-cell rho(phi,K)={obs['K']:+.4f} "
          f"rho(phi,C1)={obs['C1']:+.4f}: {'PASS' if ctrl2 else 'FAIL'}")
    if not (ctrl1 and ctrl2):
        raise SystemExit("CONTROL FAILED")
    allp = np.concatenate([g[0] for g in groups])
    un = {n: rho(allp, np.concatenate([g[j] for g in groups])) for n, j in (("F6", 1), ("C1", 2), ("K", 3))}
    res = {}
    for n in ("F6", "C1", "K"):
        defined = [r for r in per[n] if not math.isnan(r)]
        npos = sum(1 for r in defined if r > 0)
        nneg = sum(1 for r in defined if r < 0)
        q, p, k1 = cochran(per[n], ns)
        ratio = obs[n] / un[n] if un[n] > 0.01 else None
        cl = call(ci[n], ratio)
        rs = f"{ratio:.4f}" if ratio is not None else "n/a"
        print(f"{n}: pooled within-cell rho={fmt(obs[n], ci[n])}; unstratified on same forms={un[n]:+.4f}; ratio={rs}; "
              f"cells defined={len(defined)} positive={npos} negative={nneg} share positive={npos / len(defined):.4f}; "
              f"Cochran Q={q:.4f} df={k1 - 1} p={p:.4f}  -> {cl}")
        res[n] = dict(share=npos / len(defined), p=p)
    print(f"paired: rho_cell(phi,F6) - rho_unstratified(phi,F6) = {fmt(obs['dF6_un'], ci['dF6_un'])}")
    print(f"paired: rho_cell(phi,F6) - rho_cell(phi,C1) = {fmt(obs['dF6_C1'], ci['dF6_C1'])}")
    print(f"partial within cells: rho(phi,K|C1)={fmt(obs['pK|C1'], ci['pK|C1'])}; "
          f"rho(phi,K|F6)={fmt(obs['pK|F6'], ci['pK|F6'])} (descriptive)")
    for k, g, r in zip(keep, groups, zip(*[per[n] for n in ("F6", "C1", "K")])):
        print(f"cell {cf(k)} n={len(g[0])}: " + " ".join(f"{nm}={'nan' if math.isnan(v) else format(v, '+.3f')}"
                                                           for nm, v in zip(("F6", "C1", "K"), r)))
    hs = {"H1": ci["F6"][0] > 0, "H2": obs["F6"] >= 0.05, "H3": res["F6"]["share"] >= 0.70, "H4": res["F6"]["p"] >= 0.05,
          "H5": ci["dF6_un"][0] > 0, "H6": ci["dF6_C1"][0] > 0, "H7": ci["pK|C1"][0] > 0 and obs["pK|C1"] >= 0.07}
    for h, v in hs.items():
        print(f"{h}: {'TRUE' if v else 'FALSE'}")


if __name__ == "__main__":
    main()
