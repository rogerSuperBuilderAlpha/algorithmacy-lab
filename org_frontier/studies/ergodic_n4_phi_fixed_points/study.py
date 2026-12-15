"""ergodic_n4_phi_fixed_points: does Φ's rank predict the number of fixed points better than rule features, and do fixed points mediate Φ's link to count / entropy?

python org_frontier/studies/ergodic_n4_phi_fixed_points/study.py --quick
Reuses results/seed71_stream.csv and results/seed89_stream.csv (copied unchanged from #1461); no PyPhi scoring.
Hypotheses fixed in hypotheses.md (commit 4c0841ec) before this file existed.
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
FEATS = ["F2_n_canalizing", "F3_mean_bias", "F4_net_sensitivity", "F7_n_unate_nodes", "F8_n_mutual_pairs",
         "F9_n_negative_mutual_pairs", "F10_mean_density"]
NF = len(FEATS)
PHI, ENT, CNT, F0, FIX = 0, 1, 2, 3, 3 + NF  # rows: phi, entropy, count, 7 features, fixed points
PRIMARY = [0, 1, 2]  # F2-F4, offsets from F0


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
    nxt = next_map(rules_of(spec), 4)
    atts = find_attractors(nxt)
    ent = -sum((len(b) / 16) * math.log2(len(b) / 16) for _, b in atts if b)
    return len(atts), ent, sum(1 for s, n in nxt.items() if s == n)


def node_stats(t):
    f = [(t >> x) & 1 for x in range(8)]
    const = t in (0, 255)
    sens = sum(f[x] != f[x ^ (1 << i)] for x in range(8) for i in range(3)) / 8
    canal = (not const) and any(len({f[x] for x in range(8) if ((x >> i) & 1) == v}) == 1
                                for i in range(3) for v in (0, 1))
    signs = []  # per slot k: None (not essential), +1, -1, 0 (mixed)
    for k in range(3):
        d = {f[x | (1 << k)] - f[x] for x in range(8) if not (x >> k) & 1}
        signs.append(None if d == {0} else 1 if d <= {0, 1} else -1 if d <= {0, -1} else 0)
    return const, canal, abs(sum(f) / 8 - 0.5), sens, sum(f) / 8, signs


def features(spec):
    ns = [node_stats(t) for t in spec]
    edge = {}  # (reader j, source node) -> sign
    for j in range(4):
        o = [i for i in range(4) if i != j]
        for k in range(3):
            edge[(j, o[k])] = ns[j][5][k]
    unate = sum(all(s != 0 for s in n[5]) for n in ns)
    mutual = negm = 0
    for i in range(4):
        for j in range(i + 1, 4):
            a, b = edge[(i, j)], edge[(j, i)]
            if a is not None and b is not None:
                mutual += 1
                negm += (a != 0 and b != 0 and a * b == -1)
    return [sum(n[1] for n in ns), sum(n[2] for n in ns) / 4, sum(n[3] for n in ns), unate, mutual, negm,
            sum(n[4] for n in ns) / 4]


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


def stats_of(X, rrows):
    C = corr_of(X)
    pf = C[PHI, FIX]
    absf = np.array([abs(C[F0 + j, FIX]) for j in range(NF)])
    bp = max((F0 + j for j in PRIMARY), key=lambda r: abs(C[r, FIX]))
    br = max(rrows, key=lambda r: abs(C[r, FIX]))
    out = dict(phiF6=float(pf), absP=float(abs(C[bp, FIX])), deltaP=float(pf - abs(C[bp, FIX])),
               absR=float(abs(C[br, FIX])), deltaR=float(pf - abs(C[br, FIX])), bestR=br, bestP=bp,
               perdelta=[float(pf - a) for a in absf], perrho=[float(C[F0 + j, FIX]) for j in range(NF)],
               perphi=[float(C[PHI, F0 + j]) for j in range(NF)],
               partP=partial(C, PHI, FIX, [bp]), partR=partial(C, PHI, FIX, list(rrows)))
    for name, m in (("entropy", ENT), ("count", CNT)):
        raw = float(C[PHI, m])
        part = partial(C, PHI, m, [FIX])
        out[f"raw_{name}"], out[f"part_{name}"] = raw, part
        out[f"share_{name}"] = 1 - part / raw if abs(raw) > 1e-9 else float("nan")
        out[f"fix_{name}"] = float(C[FIX, m])
    return out


def boot(X, rrows):
    n = X.shape[1]
    rng = np.random.default_rng(BOOT_SEED)
    obs = stats_of(X, rrows)
    runs = [stats_of(X[:, rng.integers(0, n, n)], rrows) for _ in range(N_BOOT)]
    ci = {}
    for k in obs:
        if k in ("bestR", "bestP"):
            ci[k] = np.bincount([r[k] for r in runs], minlength=FIX) / N_BOOT
        elif isinstance(obs[k], list):
            arr = np.array([r[k] for r in runs])
            ci[k] = [pct(arr[:, j]) for j in range(len(obs[k]))]
        else:
            ci[k] = pct(np.array([r[k] for r in runs]))
    return obs, ci


def fmt(v, c):
    return f"{v:+.4f} [{c[0]:+.4f}, {c[1]:+.4f}]"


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
    ctrl = ((round(c[PHI, ENT], 4), round(c[PHI, CNT], 4), round(c[F0 + 2, ENT], 4), round(c[F0 + 2, CNT], 4),
             round(c[FIX, ENT], 4), round(c[FIX, CNT], 4)) == (0.1017, 0.1486, 0.1298, 0.1356, 0.5987, 0.7156))
    print(f"control #1461 pooled: rho(phi,entropy)={c[PHI, ENT]:.4f} rho(phi,count)={c[PHI, CNT]:.4f} "
          f"rho(F4,entropy)={c[F0 + 2, ENT]:.4f} rho(F4,count)={c[F0 + 2, CNT]:.4f} "
          f"rho(F6,entropy)={c[FIX, ENT]:.4f} rho(F6,count)={c[FIX, CNT]:.4f}: {'PASS' if ctrl else 'FAIL'}")
    if not ctrl:
        raise SystemExit("CONTROL FAILED")
    print("feature summary (pooled): " + "; ".join(
        f"{FEATS[j]} mean {X[F0 + j].mean():.4f} sd {X[F0 + j].std():.4f}" for j in range(NF))
        + f"; F6_n_fixed_points mean {X[FIX].mean():.4f} sd {X[FIX].std():.4f}; values "
        + ",".join(f"{int(v)}:{int((X[FIX] == v).sum())}" for v in sorted(set(X[FIX]))))
    degen = [FEATS[j] for j in range(NF) if X[F0 + j].std() == 0]
    rrows = [F0 + j for j in range(NF) if X[F0 + j].std() > 0]
    print(f"degenerate features (constant in the triadic pool; excluded from R): {', '.join(degen) or 'none'}")
    obs, ci = boot(X, rrows)
    print(f"pooled rho(phi,F6) fixed points: {fmt(obs['phiF6'], ci['phiF6'])}")
    for j in range(NF):
        print(f"pooled {FEATS[j]}: rho with F6={obs['perrho'][j]:+.4f}; rho(phi,F)={obs['perphi'][j]:+.4f}; "
              f"phi-|rho|={fmt(obs['perdelta'][j], ci['perdelta'][j])}")
    nm = lambda r: FEATS[r - F0]  # noqa: E731
    print(f"pooled best in P: {nm(obs['bestP'])} (chosen in {ci['bestP'][obs['bestP']]:.3f} of resamples); "
          f"best in R: {nm(obs['bestR'])} (chosen in {ci['bestR'][obs['bestR']]:.3f})")
    print(f"pooled max|rho(F,F6)| in P={fmt(obs['absP'], ci['absP'])}; in R={fmt(obs['absR'], ci['absR'])}")
    print(f"pooled delta_P=rho(phi,F6)-max|rho| in P={fmt(obs['deltaP'], ci['deltaP'])}")
    print(f"pooled delta_R=rho(phi,F6)-max|rho| in R={fmt(obs['deltaR'], ci['deltaR'])}")
    print(f"pooled partial rho(phi,F6|best in P)={fmt(obs['partP'], ci['partP'])}")
    print(f"pooled partial rho(phi,F6|all of R)={fmt(obs['partR'], ci['partR'])}")
    for m in ("entropy", "count"):
        print(f"pooled {m}: rho(phi,{m})={fmt(obs['raw_' + m], ci['raw_' + m])}; rho(F6,{m})={fmt(obs['fix_' + m], ci['fix_' + m])}")
        print(f"pooled {m}: partial rho(phi,{m}|F6)={fmt(obs['part_' + m], ci['part_' + m])}")
        print(f"pooled {m}: share mediated=1-partial/raw={fmt(obs['share_' + m], ci['share_' + m])}")
    # held-out: choose best in R on seed 71, evaluate Delta on seed 89
    n71 = len(t71)
    c71 = corr_of(X[:, :n71])
    b = max(rrows, key=lambda r: abs(c71[r, FIX]))
    X89 = X[:, n71:]
    n = X89.shape[1]
    rng = np.random.default_rng(BOOT_SEED)
    ds = []
    for _ in range(N_BOOT):
        C = corr_of(X89[:, rng.integers(0, n, n)][[PHI, b, FIX]])
        ds.append(C[0, 2] - abs(C[1, 2]))
    C = corr_of(X89[[PHI, b, FIX]])
    print(f"held-out: best in R on seed71 = {nm(b)}; on seed89 |rho|={abs(C[1, 2]):.4f} vs rho(phi,F6)={C[0, 2]:.4f}; "
          f"delta={fmt(C[0, 2] - abs(C[1, 2]), pct(np.array(ds)))}")
    hs = {"H1": ci["phiF6"][0] > 0, "H2": ci["deltaP"][0] <= 0 <= ci["deltaP"][1], "H3": ci["deltaR"][1] < 0,
          "H4": ci["part_count"][0] > 0, "H5": ci["part_entropy"][0] > 0,
          "H6": 0.20 <= obs["share_count"] <= 0.60, "H7": 0.40 <= obs["share_entropy"] <= 0.85,
          "H8": ci["partP"][0] > 0, "H9": ci["partR"][0] <= 0 <= ci["partR"][1],
          "H10": obs["bestR"] - F0 >= 3}
    for k, v in hs.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    call = lambda d: ("PHI_BEATS_FEATURES" if d[0] > 0 else "FEATURES_BEAT_PHI" if d[1] < 0 else "TIE_UNRESOLVED")  # noqa: E731

    def med(m):
        if ci["part_" + m][0] <= 0 <= ci["part_" + m][1]:
            return "FULL_MEDIATION"
        return "PARTIAL_MEDIATION" if ci["part_" + m][0] > 0 and obs["part_" + m] < obs["raw_" + m] else "NO_MEDIATION"
    print(f"verdict: P {call(ci['deltaP'])}; R {call(ci['deltaR'])}; count {med('count')}; entropy {med('entropy')}")


if __name__ == "__main__":
    main()
