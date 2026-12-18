"""ergodic_n4_phi_strata: does F4's link to cycles survive inside groups of forms sharing one exact Φ, and vice versa?

python org_frontier/studies/ergodic_n4_phi_strata/study.py --quick
Reuses results/seed71_stream.csv and results/seed89_stream.csv (copied unchanged from #1464); no PyPhi scoring.
Hypotheses and strata rules fixed in hypotheses.md (commit b9d0c3ce) before this file existed.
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
MIN_STRATUM, MIN_STRATUM_C3 = 100, 50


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
    """attractor count, basin entropy, fixed points, cycles, mean cycle length (NaN if no cycle)."""
    atts = find_attractors(next_map(rules_of(spec), 4))
    ent = -sum((len(b) / 16) * math.log2(len(b) / 16) for _, b in atts if b)
    cyc = [c for c, _ in atts if len(c) >= 2]
    return (len(atts), ent, len(atts) - len(cyc), len(cyc),
            sum(len(c) for c in cyc) / len(cyc) if cyc else float("nan"))


def f4_f9(spec):
    """F4 net sensitivity and F9 n_negative_mutual_pairs, definitions as in #1461-#1464."""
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
    return sens, f9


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


def strat_stat(groups):
    """groups: list of (x, y) arrays per stratum. Returns pooled within-stratum rho and per-stratum rhos."""
    cx, cy, per = [], [], []
    for x, y in groups:
        rx, ry = rankdata(x), rankdata(y)
        rx, ry = rx - rx.mean(), ry - ry.mean()
        cx.append(rx)
        cy.append(ry)
        d = math.sqrt(float((rx * rx).sum() * (ry * ry).sum()))
        per.append(float((rx * ry).sum() / d) if d > 0 else 0.0)
    return pearson(np.concatenate(cx), np.concatenate(cy)), per


def strat_boot(groups):
    rng = np.random.default_rng(BOOT_SEED)
    obs, per = strat_stat(groups)
    pooled, pers = [], []
    for _ in range(N_BOOT):
        gs = []
        for x, y in groups:
            i = rng.integers(0, len(x), len(x))
            gs.append((x[i], y[i]))
        p, ps = strat_stat(gs)
        pooled.append(p)
        pers.append(ps)
    pers = np.array(pers)
    return obs, per, pct(pooled), [pct(pers[:, j]) for j in range(len(per))]


def cochran(per, ns):
    z = np.arctanh(np.clip(per, -0.999999, 0.999999))
    w = (np.array(ns) - 3) / 1.06
    zb = (w * z).sum() / w.sum()
    q = float((w * (z - zb) ** 2).sum())
    return q, float(chi2.sf(q, len(per) - 1))


def fmt(v, c):
    return f"{v:+.4f} [{c[0]:+.4f}, {c[1]:+.4f}]"


def analyze(tag, x, y, level, label_fmt, min_n):
    """x, y arrays; level array of stratum keys. Strata with >= min_n forms are used."""
    cnt = collections.Counter(level.tolist())
    keep = sorted(k for k, v in cnt.items() if v >= min_n)
    groups = [(x[level == k], y[level == k]) for k in keep]
    used = sum(len(g[0]) for g in groups)
    un = rho(np.concatenate([g[0] for g in groups]), np.concatenate([g[1] for g in groups]))
    obs, per, ci, perci = strat_boot(groups)
    ns = [len(g[0]) for g in groups]
    q, p = cochran(per, ns)
    sign = int(sum(1 for v in per if v * obs > 0))
    sig = int(sum(1 for c in perci if c[0] > 0 or c[1] < 0))
    print(f"{tag}: strata={len(keep)} (levels with >= {min_n}), forms used {used} of {len(x)}; "
          f"unstratified rho on those forms={un:+.4f}")
    for k, g, r, c in zip(keep, groups, per, perci):
        print(f"{tag} stratum {label_fmt(k)} n={len(g[0])}: rho_s={fmt(r, c)}")
    print(f"{tag} pooled within-stratum rho={fmt(obs, ci)}; survival ratio={obs / un:.4f}")
    print(f"{tag} strata with the pooled sign={sign}/{len(keep)}; strata with own interval excluding 0={sig}/{len(keep)}; "
          f"Cochran Q={q:.4f} df={len(keep) - 1} p={p:.4f}")
    return dict(obs=obs, ci=ci, per=per, keep=len(keep), sign=sign, q=q, p=p, ratio=obs / un)


def call(r):
    return "ABSORBED" if r["ci"][0] <= 0 else ("SURVIVES" if r["ratio"] >= 0.5 else "SHRINKS")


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
    ok2 = all(d[2] + d[3] == d[0] for d in dyn)
    print(f"counts: seed71 {len(t71)}, seed89 {len(t89)}, pooled triadic {len(pool)}; attractor count and basin "
          f"entropy recomputed from spec equal the CSV for all {len(pool)}: {'PASS' if ok else 'FAIL'}; "
          f"fixed points + cycles = attractor count for all: {'PASS' if ok2 else 'FAIL'}")
    if not (ok and ok2):
        raise SystemExit("COUNT/RECOMPUTE CHECK FAILED")
    phi_str = np.array([r["phi"] for r in pool])
    phi = phi_str.astype(float)
    ff = [f4_f9(s) for s in specs]
    f4, f9 = np.array([a for a, _ in ff]), np.array([b for _, b in ff], dtype=float)
    f4lev = np.round(f4 * 8).astype(int)
    assert np.allclose(f4 * 8, f4lev)
    K, C1, C3 = np.array([d[0] for d in dyn], float), np.array([d[3] for d in dyn], float), np.array([d[4] for d in dyn])
    cb = ~np.isnan(C3)
    c = (round(rho(f4, C1), 4), round(rho(phi, C1), 4), round(rho(f4, K), 4), round(rho(phi, K), 4),
         round(rho(f4[cb], C3[cb]), 4), round(rho(phi[cb], C3[cb]), 4), round(rho(phi, f4), 4))
    ctrl = c == (0.2197, 0.1556, 0.1356, 0.1486, 0.0091, 0.0775, 0.5130)
    print(f"control #1464/#1463 unstratified: rho(F4,C1)={c[0]:.4f} rho(phi,C1)={c[1]:.4f} rho(F4,K)={c[2]:.4f} "
          f"rho(phi,K)={c[3]:.4f} rho(F4,C3)={c[4]:.4f} rho(phi,C3)={c[5]:.4f} rho(phi,F4)={c[6]:.4f} (C3 on "
          f"{int(cb.sum())} cycle-bearing forms): {'PASS' if ctrl else 'FAIL'}")
    if not ctrl:
        raise SystemExit("CONTROL FAILED")
    nphi = collections.Counter(phi_str.tolist())
    print(f"phi levels: {len(nphi)} distinct, {sum(1 for v in nphi.values() if v >= MIN_STRATUM)} with >= {MIN_STRATUM} "
          f"forms covering {sum(v for v in nphi.values() if v >= MIN_STRATUM)}; F4 levels: {len(set(f4lev.tolist()))} distinct, "
          f"{sum(1 for v in collections.Counter(f4lev.tolist()).values() if v >= MIN_STRATUM)} with >= {MIN_STRATUM}")
    # strata keys
    phikey = np.array([int(round(float(s) * 1e6)) for s in phi_str])
    fl = lambda k: f"phi={k / 1e6:.6f}"  # noqa: E731
    fl4 = lambda k: f"F4={k / 8:.3f}"  # noqa: E731
    # keep only C3-qualified strata for C3 analyses (>= 50 cycle-bearing forms)
    res = {}
    for name, yv, mask, mn in (("C1 n_cycles", C1, np.ones(len(pool), bool), MIN_STRATUM),
                                ("K attractor count", K, np.ones(len(pool), bool), MIN_STRATUM),
                                ("C3 mean cycle length", C3, cb, MIN_STRATUM_C3)):
        # strata must have >= 100 forms in the pool; C3 additionally >= 50 cycle-bearing forms
        qa = {k for k, v in collections.Counter(phikey.tolist()).items() if v >= MIN_STRATUM}
        qb = {k for k, v in collections.Counter(f4lev.tolist()).items() if v >= MIN_STRATUM}
        ma = mask & np.isin(phikey, list(qa))
        mb = mask & np.isin(f4lev, list(qb))
        res[("A", name)] = analyze(f"(A) F4 within Phi strata, {name}", f4[ma], yv[ma], phikey[ma], fl, mn)
        res[("B", name)] = analyze(f"(B) Phi within F4 strata, {name}", phi[mb], yv[mb], f4lev[mb], fl4, mn)
    # supplement (descriptive): F9 within Phi strata for C3
    qa = {k for k, v in collections.Counter(phikey.tolist()).items() if v >= MIN_STRATUM}
    ms = cb & np.isin(phikey, list(qa))
    analyze("supplement (A) F9 within Phi strata, C3 mean cycle length", f9[ms], C3[ms], phikey[ms], fl, MIN_STRATUM_C3)
    a1, a2, a3 = res[("A", "C1 n_cycles")], res[("A", "K attractor count")], res[("A", "C3 mean cycle length")]
    b1, b2, b3 = res[("B", "C1 n_cycles")], res[("B", "K attractor count")], res[("B", "C3 mean cycle length")]
    hs = {"H1": a1["ci"][0] > 0, "H2": a1["obs"] >= 0.15,
          "H3": a1["sign"] >= math.ceil(7 / 8 * a1["keep"]) if a1["keep"] != 8 else a1["sign"] >= 7,
          "H4": a1["p"] >= 0.05, "H5": a2["ci"][0] > 0, "H6": a3["ci"][0] <= 0 <= a3["ci"][1],
          "H7": b1["ci"][0] > 0, "H8": b1["obs"] <= 0.104, "H9": b3["ci"][0] > 0, "H10": b2["ci"][0] > 0}
    for k, v in hs.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    print(f"verdict: (A) F4 within Phi strata: C1 {call(a1)}; K {call(a2)}; C3 {call(a3)}; "
          f"(B) Phi within F4 strata: C1 {call(b1)}; K {call(b2)}; C3 {call(b3)}")


if __name__ == "__main__":
    main()
