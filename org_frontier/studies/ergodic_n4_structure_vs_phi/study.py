"""ergodic_n4_structure_vs_phi: does a simple structural feature explain entropy / count better than Φ's rank?

python org_frontier/studies/ergodic_n4_structure_vs_phi/study.py --quick
Reuses results/seed71_stream.csv and results/seed89_stream.csv (copied unchanged from #1459); no PyPhi scoring.
Hypotheses fixed in hypotheses.md (commit 52fb7615) before this file existed.
"""

from __future__ import annotations

import argparse
import csv
import math
import os
import sys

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
S71, S89 = os.path.join(RES, "seed71_stream.csv"), os.path.join(RES, "seed89_stream.csv")
LABELS = ("W", "S", "C", "D")
BOOT_SEED, N_BOOT, EPS = 11, 2000, 1e-6
FEATS = ["F1_n_constant", "F2_n_canalizing", "F3_mean_bias", "F4_net_sensitivity", "F5_n_essential_edges"]
BENCH = "F6_n_fixed_points"
# rows of the data matrix: 0 phi, 1 entropy, 2 count, 3..7 F1..F5, 8 F6
PHI, ENT, CNT, F0, FB = 0, 1, 2, 3, 8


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
    """Attractor count, basin entropy, fixed points from the spec alone (no PyPhi)."""
    nxt = next_map(rules_of(spec), 4)
    atts = find_attractors(nxt)
    ent = -sum((len(b) / 16) * math.log2(len(b) / 16) for _, b in atts if b)
    return len(atts), ent, sum(1 for s, n in nxt.items() if s == n)


def node_stats(t):
    f = [(t >> x) & 1 for x in range(8)]
    const = t in (0, 255)
    sens = sum(f[x] != f[x ^ (1 << i)] for x in range(8) for i in range(3)) / 8
    ess = sum(any(f[x] != f[x ^ (1 << i)] for x in range(8)) for i in range(3))
    canal = (not const) and any(len({f[x] for x in range(8) if ((x >> i) & 1) == v}) == 1
                                for i in range(3) for v in (0, 1))
    return const, canal, abs(sum(f) / 8 - 0.5), sens, ess


def features(spec):
    ns = [node_stats(t) for t in spec]
    return [sum(n[0] for n in ns), sum(n[1] for n in ns), sum(n[2] for n in ns) / 4,
            sum(n[3] for n in ns), sum(n[4] for n in ns)]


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
    lo, hi = np.percentile(xs, [2.5, 97.5])
    return float(lo), float(hi)


def corr_of(X):
    """Spearman correlation matrix of the rows of X (ties averaged)."""
    with np.errstate(invalid="ignore", divide="ignore"):
        C = np.corrcoef(rankdata(X, axis=1))
    return np.nan_to_num(C)  # a constant row (sd 0) gets correlation 0 with everything


def partial(C, a, b, z):
    if len(z) == 1:
        z = z[0]
        d = math.sqrt(max((1 - C[a, z] ** 2) * (1 - C[b, z] ** 2), 1e-12))
        return float((C[a, b] - C[a, z] * C[b, z]) / d)
    idx = [a, b] + list(z)
    P = np.linalg.pinv(C[np.ix_(idx, idx)])
    return float(-P[0, 1] / math.sqrt(max(P[0, 0] * P[1, 1], 1e-12)))


def stats_of(X):
    C = corr_of(X)
    out = {}
    for name, m in (("entropy", ENT), ("count", CNT)):
        fr = np.abs(C[F0:F0 + 5, m])
        b = F0 + int(np.argmax(fr))
        out[name] = dict(phi=float(C[PHI, m]), best=b, absbest=float(fr.max()), delta=float(fr.max() - C[PHI, m]),
                         part1=partial(C, PHI, m, [b]), partall=partial(C, PHI, m, list(range(F0, F0 + 5))),
                         per=[float(C[f, m]) for f in range(F0, F0 + 5)], bench=float(C[FB, m]),
                         perdelta=[float(abs(C[f, m]) - C[PHI, m]) for f in range(F0, F0 + 5)])
    return out


def boot(X, label):
    n = X.shape[1]
    rng = np.random.default_rng(BOOT_SEED)
    obs = stats_of(X)
    acc = {m: dict(absbest=[], delta=[], part1=[], partall=[], phi=[], per=[], perdelta=[], best=[], bench=[])
           for m in ("entropy", "count")}
    for _ in range(N_BOOT):
        s = stats_of(X[:, rng.integers(0, n, n)])
        for m in acc:
            for k in acc[m]:
                acc[m][k].append(s[m][k])
    ci = {m: {k: (pct(np.array(v)) if k not in ("per", "perdelta", "best") else
                  [pct(np.array(v)[:, j]) for j in range(5)] if k != "best" else None)
              for k, v in acc[m].items()} for m in acc}
    for m in acc:
        fr = np.bincount(np.array(acc[m]["best"]) - F0, minlength=5) / N_BOOT
        ci[m]["best_freq"] = fr
    return obs, ci


def name_of(b):
    return FEATS[b - F0]


def fmt(v, ci):
    return f"{v:+.4f} [{ci[0]:+.4f}, {ci[1]:+.4f}]"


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
    ok = ok and all(d[0] == int(r["n_attractors"]) and f"{d[1]:.6f}" == r["basin_entropy"] for d, r in zip(dyn, pool))
    print(f"counts: seed71 {len(t71)}, seed89 {len(t89)}, pooled triadic {len(pool)}; attractor count and basin "
          f"entropy recomputed from spec equal the CSV for all {len(pool)}: {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("COUNT/RECOMPUTE CHECK FAILED")
    X = np.array([[float(r["phi"]), float(r["basin_entropy"]), float(r["n_attractors"])] + features(s) + [d[2]]
                  for r, s, d in zip(pool, specs, dyn)]).T
    c = corr_of(X)
    ctrl = (round(c[PHI, ENT], 4), round(c[PHI, CNT], 4)) == (0.1017, 0.1486)
    print(f"control #1459 pooled: rho(phi,entropy)={c[PHI, ENT]:.4f} rho(phi,count)={c[PHI, CNT]:.4f}: "
          f"{'PASS' if ctrl else 'FAIL'}")
    if not ctrl:
        raise SystemExit("CONTROL FAILED")
    print("feature summary (pooled): " + "; ".join(
        f"{FEATS[j]} mean {X[F0 + j].mean():.4f} sd {X[F0 + j].std():.4f}" for j in range(5))
        + f"; {BENCH} mean {X[FB].mean():.4f} sd {X[FB].std():.4f}")
    degen = [FEATS[j] for j in range(5) if X[F0 + j].std() == 0]
    print(f"degenerate features (constant in the triadic pool; rho set to 0): {', '.join(degen) or 'none'}")
    obs, ci = boot(X, "pooled")
    for m in ("entropy", "count"):
        o, b = obs[m], ci[m]
        print(f"pooled {m}: rho(phi)={fmt(o['phi'], b['phi'])}")
        for j in range(5):
            print(f"pooled {m} {FEATS[j]}: rho={o['per'][j]:+.4f} [{b['per'][j][0]:+.4f}, {b['per'][j][1]:+.4f}]; "
                  f"|rho|-rho(phi)={o['perdelta'][j]:+.4f} [{b['perdelta'][j][0]:+.4f}, {b['perdelta'][j][1]:+.4f}]")
        print(f"pooled {m} {BENCH}: rho={o['bench']:+.4f} [{b['bench'][0]:+.4f}, {b['bench'][1]:+.4f}]")
        print(f"pooled {m} best={name_of(o['best'])} (chosen in {b['best_freq'][o['best'] - F0]:.3f} of resamples; "
              f"shares " + ", ".join(f"{FEATS[j].split('_')[0]} {b['best_freq'][j]:.3f}" for j in range(5)) + ")")
        print(f"pooled {m} |rho(best)|={fmt(o['absbest'], b['absbest'])}")
        print(f"pooled {m} delta=|rho(best)|-rho(phi)={fmt(o['delta'], b['delta'])}")
        print(f"pooled {m} partial rho(phi,{m}|best)={fmt(o['part1'], b['part1'])}")
        print(f"pooled {m} partial rho(phi,{m}|all five)={fmt(o['partall'], b['partall'])}")
    # held-out: choose on seed 71, evaluate on seed 89
    n71 = len(t71)
    c71 = corr_of(X[:, :n71])
    X89 = X[:, n71:]
    hold = {}
    for m, mn in ((ENT, "entropy"), (CNT, "count")):
        b = F0 + int(np.argmax(np.abs(c71[F0:F0 + 5, m])))
        rng = np.random.default_rng(BOOT_SEED)
        n = X89.shape[1]
        ds = []
        for _ in range(N_BOOT):
            C = corr_of(X89[:, rng.integers(0, n, n)][[PHI, m, b]])
            ds.append(abs(C[1, 2]) - C[0, 1])
        C = corr_of(X89[[PHI, m, b]])
        d = abs(C[1, 2]) - C[0, 1]
        hold[mn] = (d, pct(np.array(ds)))
        print(f"held-out {mn}: best on seed71 = {name_of(b)}; on seed89 |rho|={abs(C[1, 2]):.4f} vs "
              f"rho(phi)={C[0, 1]:.4f}; delta={fmt(d, hold[mn][1])}")
    E, K = obs["entropy"], obs["count"]
    bE, bK = ci["entropy"], ci["count"]
    hs = {"H1": K["absbest"] >= 0.20 and bK["delta"][0] > 0, "H2": bE["delta"][0] > 0,
          "H3": hold["count"][0] > 0 and hold["entropy"][0] > 0,
          "H4": bK["part1"][0] > 0 and K["part1"] < K["phi"], "H5": bE["part1"][0] > 0,
          "H6": bK["partall"][0] > 0, "H7": bE["partall"][0] <= 0 <= bE["partall"][1],
          "H8": K["bench"] >= 0.40, "H9": E["best"] == K["best"]}
    for k, b in hs.items():
        print(f"{k}: {'SUPPORTED' if b else 'REFUTED'}")
    beat = lambda b: ("FEATURE_BEATS_PHI" if b["delta"][0] > 0 else  # noqa: E731
                      "PHI_BEATS_FEATURE" if b["delta"][1] < 0 else "TIE_UNRESOLVED")
    adds = lambda b: "PHI_ADDS_BEYOND_FEATURE" if b["part1"][0] > 0 else "PHI_ABSORBED_BY_FEATURE"  # noqa: E731
    print(f"verdict: entropy {beat(bE)} / {adds(bE)}; count {beat(bK)} / {adds(bK)}")


if __name__ == "__main__":
    main()
