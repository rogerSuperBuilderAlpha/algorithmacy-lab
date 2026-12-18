"""ergodic_n4_cycles: does Φ's link to attractor count come from cycles, and do feedback loops predict cycles better than Φ?

python org_frontier/studies/ergodic_n4_cycles/study.py --quick
Reuses results/seed71_stream.csv and results/seed89_stream.csv (copied unchanged from #1463); no PyPhi scoring.
Hypotheses fixed in hypotheses.md (commit b540523b) before this file existed.
"""

from __future__ import annotations

import argparse
import csv
import itertools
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
         "F9_n_negative_mutual_pairs", "F10_mean_density", "F11_n_negative_3loops", "F12_n_negative_4loops",
         "F13_n_negative_loops", "F14_n_positive_loops"]
NF = len(FEATS)
FB = [5, 7, 8, 9, 10]          # F9, F11, F12, F13, F14 (positions in FEATS)
LONG = [7, 8, 9, 10]           # F11, F12, F13, F14
JOINT = [j for j in range(NF) if j != 9]  # F13 = F9 + F11 + F12, left out of joint partials
# rows of the data matrix
PHI, ENT, CNT, FIX, CYC, F0 = 0, 1, 2, 3, 4, 5
CBM = F0 + NF          # cycle basin mass (full pool)
CES, CML = CBM + 1, CBM + 2   # cycle entropy share, mean cycle length (NaN where undefined)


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
    """n_attractors, entropy, fixed points, cycles, cycle entropy share, mean cycle length, cycle basin mass."""
    atts = find_attractors(next_map(rules_of(spec), 4))
    h = lambda b: -(len(b) / 16) * math.log2(len(b) / 16)  # noqa: E731
    ent = sum(h(b) for _, b in atts if b)
    cyc = [(c, b) for c, b in atts if len(c) >= 2]
    ces = sum(h(b) for _, b in cyc) / ent if ent > 1e-12 else float("nan")
    cml = sum(len(c) for c, _ in cyc) / len(cyc) if cyc else float("nan")
    return (len(atts), ent, len(atts) - len(cyc), len(cyc), ces, cml, sum(len(b) for _, b in cyc) / 16)


def node_stats(t):
    f = [(t >> x) & 1 for x in range(8)]
    const = t in (0, 255)
    sens = sum(f[x] != f[x ^ (1 << i)] for x in range(8) for i in range(3)) / 8
    canal = (not const) and any(len({f[x] for x in range(8) if ((x >> i) & 1) == v}) == 1
                                for i in range(3) for v in (0, 1))
    signs = []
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
    esign = lambda a, b: edge[(b, a)]  # edge a -> b means b reads a  # noqa: E731
    unate = sum(all(s != 0 for s in n[5]) for n in ns)
    mutual = 0
    for i in range(4):
        for j in range(i + 1, 4):
            mutual += esign(i, j) is not None and esign(j, i) is not None
    neg = {2: 0, 3: 0, 4: 0}
    pos = 0
    loops = []
    for i in range(4):
        for j in range(i + 1, 4):
            loops.append((i, j))
    for tri in itertools.combinations(range(4), 3):
        a, b, c = tri
        loops += [(a, b, c), (a, c, b)]
    loops += [(0,) + p for p in itertools.permutations((1, 2, 3))]
    for lp in loops:
        s = [esign(lp[k], lp[(k + 1) % len(lp)]) for k in range(len(lp))]
        if any(x is None or x == 0 for x in s):
            continue
        prod = int(np.prod(s))
        if prod == -1:
            neg[len(lp)] += 1
        else:
            pos += 1
    return [sum(n[1] for n in ns), sum(n[2] for n in ns) / 4, sum(n[3] for n in ns), unate, mutual, neg[2],
            sum(n[4] for n in ns) / 4, neg[3], neg[4], neg[2] + neg[3] + neg[4], pos]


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


def target_stats(C, phi, off, t, nd):
    """Φ vs feature sets for target row t. Features sit at rows off + j; nd = non-degenerate feature positions."""
    pt = float(C[phi, t])
    absf = {j: abs(float(C[off + j, t])) for j in range(NF)}
    fb = [j for j in FB if j in nd]
    bfb = max(fb, key=absf.get)
    be = max(nd, key=absf.get)
    return dict(pt=pt, absFB=absf[bfb], absE=absf[be], dFB=pt - absf[bfb], dE=pt - absf[be], bFB=bfb, bE=be,
                perrho=[float(C[off + j, t]) for j in range(NF)], perdelta=[pt - absf[j] for j in range(NF)],
                partFB=partial(C, phi, t, [off + bfb]), partJoint=partial(C, phi, t, [off + j for j in JOINT if j in nd]))


def full_stats(X, nd):
    rows = list(range(CBM + 1))
    C = corr_of(X[rows])
    out = {}
    for name, t in (("cyc", CYC), ("fix", FIX), ("mass", CBM)):
        for k, v in target_stats(C, PHI, F0, t, nd).items():
            out[f"{name}_{k}"] = v
    out["diff_cyc_fix"] = float(C[PHI, CYC] - C[PHI, FIX])
    for m, mr in (("count", CNT), ("entropy", ENT)):
        raw = float(C[PHI, mr])
        pc, pf = partial(C, PHI, mr, [CYC]), partial(C, PHI, mr, [FIX])
        out.update({f"raw_{m}": raw, f"partcyc_{m}": pc, f"partfix_{m}": pf,
                    f"share_{m}": 1 - pc / raw if abs(raw) > 1e-9 else float("nan"),
                    f"rho_cyc_{m}": float(C[CYC, mr]), f"rho_fix_{m}": float(C[FIX, mr])})
    out["part_cyc_given_fix"] = partial(C, PHI, CYC, [FIX])
    out["part_fix_given_cyc"] = partial(C, PHI, FIX, [CYC])
    out["rho_fix_cyc"] = float(C[FIX, CYC])
    f9 = abs(float(C[F0 + 5, FIX]))
    bl = max(LONG, key=lambda j: abs(C[F0 + j, FIX]))
    out["long_best"], out["long_abs"], out["f9_abs"] = bl, abs(float(C[F0 + bl, FIX])), f9
    out["dlong"] = abs(float(C[F0 + bl, FIX])) - f9
    return out


def sub_stats(M, nd):
    C = corr_of(M)
    return target_stats(C, 0, 1, NF + 1, nd)


def bootstrap(fn, M):
    n = M.shape[1]
    rng = np.random.default_rng(BOOT_SEED)
    obs = fn(M)
    runs = [fn(M[:, rng.integers(0, n, n)]) for _ in range(N_BOOT)]
    ci = {}
    for k, v in obs.items():
        if k.endswith(("_bFB", "_bE", "long_best")) or k in ("bFB", "bE"):
            ci[k] = np.bincount([r[k] for r in runs], minlength=NF) / N_BOOT
        elif isinstance(v, list):
            arr = np.array([r[k] for r in runs])
            ci[k] = [pct(arr[:, j]) for j in range(len(v))]
        else:
            ci[k] = pct(np.array([r[k] for r in runs]))
    return obs, ci


def fmt(v, c):
    return f"{v:+.4f} [{c[0]:+.4f}, {c[1]:+.4f}]"


def report_target(tag, o, c, nd, pre=""):
    print(f"{tag}: rho(phi,T)={fmt(o[pre + 'pt'], c[pre + 'pt'])}")
    for j in range(NF):
        if j in nd:
            print(f"{tag} {FEATS[j]}: rho with T={o[pre + 'perrho'][j]:+.4f}; "
                  f"phi-|rho|={fmt(o[pre + 'perdelta'][j], c[pre + 'perdelta'][j])}")
    print(f"{tag} best in FB: {FEATS[o[pre + 'bFB']]} (chosen in {c[pre + 'bFB'][o[pre + 'bFB']]:.3f} of resamples); "
          f"best in E: {FEATS[o[pre + 'bE']]} (chosen in {c[pre + 'bE'][o[pre + 'bE']]:.3f})")
    print(f"{tag} max|rho| in FB={fmt(o[pre + 'absFB'], c[pre + 'absFB'])}; in E={fmt(o[pre + 'absE'], c[pre + 'absE'])}")
    print(f"{tag} delta_FB={fmt(o[pre + 'dFB'], c[pre + 'dFB'])}")
    print(f"{tag} delta_E={fmt(o[pre + 'dE'], c[pre + 'dE'])}")
    print(f"{tag} partial rho(phi,T|best of FB)={fmt(o[pre + 'partFB'], c[pre + 'partFB'])}")
    print(f"{tag} partial rho(phi,T|all features)={fmt(o[pre + 'partJoint'], c[pre + 'partJoint'])}")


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
    ok = ok and all(d[0] == int(r["n_attractors"]) and abs(d[1] - float(r["basin_entropy"])) < 5e-7 for d, r in zip(dyn, pool))
    ok2 = all(d[2] + d[3] == d[0] for d in dyn)
    print(f"counts: seed71 {len(t71)}, seed89 {len(t89)}, pooled triadic {len(pool)}; attractor count and basin "
          f"entropy recomputed from spec equal the CSV for all {len(pool)}: {'PASS' if ok else 'FAIL'}; "
          f"fixed points + cycles = attractor count for all: {'PASS' if ok2 else 'FAIL'}")
    if not (ok and ok2):
        raise SystemExit("COUNT/RECOMPUTE CHECK FAILED")
    X = np.array([[float(r["phi"]), float(r["basin_entropy"]), float(r["n_attractors"]), d[2], d[3]] + features(s)
                  + [d[6], d[4], d[5]] for r, s, d in zip(pool, specs, dyn)]).T
    c = corr_of(X[:CBM + 1])
    pf = partial(c, PHI, CNT, [FIX])
    pe = partial(c, PHI, ENT, [FIX])
    ctrl = ((round(c[PHI, ENT], 4), round(c[PHI, CNT], 4), round(c[PHI, FIX], 4), round(c[F0 + 5, FIX], 4),
             round(pf, 4), round(pe, 4)) == (0.1017, 0.1486, 0.0282, -0.1667, 0.1840, 0.1060))
    print(f"control #1463 pooled: rho(phi,entropy)={c[PHI, ENT]:.4f} rho(phi,count)={c[PHI, CNT]:.4f} "
          f"rho(phi,F6)={c[PHI, FIX]:.4f} rho(F9,F6)={c[F0 + 5, FIX]:.4f} partial(phi,count|F6)={pf:.4f} "
          f"partial(phi,entropy|F6)={pe:.4f}: {'PASS' if ctrl else 'FAIL'}")
    if not ctrl:
        raise SystemExit("CONTROL FAILED")
    cyc_forms = int((X[CYC] > 0).sum())
    ent_forms = int((~np.isnan(X[CES])).sum())
    print(f"cycles per form: " + ",".join(f"{int(v)}:{int((X[CYC] == v).sum())}" for v in sorted(set(X[CYC])))
          + f"; forms with a cycle {cyc_forms}; forms with basin entropy > 0 {ent_forms}; "
          f"mean cycle length (cycle-bearing) mean {np.nanmean(X[CML]):.4f}; rho(F6,C1)={c[FIX, CYC]:.4f}")
    print("feature summary (pooled): " + "; ".join(
        f"{FEATS[j]} mean {X[F0 + j].mean():.4f} sd {X[F0 + j].std():.4f}" for j in range(NF)))
    nd_full = [j for j in range(NF) if X[F0 + j].std() > 0]
    print("degenerate features (constant in the full pool; excluded): "
          + (", ".join(FEATS[j] for j in range(NF) if j not in nd_full) or "none"))
    # ---- full pool: C1 (n_cycles), F6 follow-up, C4, mediation
    obs, ci = bootstrap(lambda M: full_stats(M, nd_full), X)
    report_target("pooled C1 n_cycles", obs, ci, nd_full, "cyc_")
    report_target("pooled F6 n_fixed_points (follow-up)", obs, ci, nd_full, "fix_")
    print(f"pooled C4 cycle_basin_mass (supplement): rho(phi,C4)={fmt(obs['mass_pt'], ci['mass_pt'])}; "
          f"best in FB {FEATS[obs['mass_bFB']]} delta_FB={fmt(obs['mass_dFB'], ci['mass_dFB'])}")
    print(f"pooled rho(phi,C1)-rho(phi,F6) (paired)={fmt(obs['diff_cyc_fix'], ci['diff_cyc_fix'])}")
    print(f"pooled partial rho(phi,C1|F6)={fmt(obs['part_cyc_given_fix'], ci['part_cyc_given_fix'])}; "
          f"partial rho(phi,F6|C1)={fmt(obs['part_fix_given_cyc'], ci['part_fix_given_cyc'])}")
    for m in ("count", "entropy"):
        print(f"pooled {m}: rho(phi,{m})={fmt(obs['raw_' + m], ci['raw_' + m])}; rho(C1,{m})="
              f"{fmt(obs['rho_cyc_' + m], ci['rho_cyc_' + m])}; rho(F6,{m})={fmt(obs['rho_fix_' + m], ci['rho_fix_' + m])}")
        print(f"pooled {m}: partial rho(phi,{m}|C1)={fmt(obs['partcyc_' + m], ci['partcyc_' + m])}; "
              f"partial rho(phi,{m}|F6)={fmt(obs['partfix_' + m], ci['partfix_' + m])}")
        print(f"pooled {m}: share removed by cycles=1-partial/raw={fmt(obs['share_' + m], ci['share_' + m])}")
    print(f"pooled follow-up: |rho(F9,F6)|={obs['f9_abs']:.4f}; best long-loop {FEATS[obs['long_best']]} "
          f"|rho|={fmt(obs['long_abs'], ci['long_abs'])}; delta_long=|rho(best long)|-|rho(F9)|="
          f"{fmt(obs['dlong'], ci['dlong'])}")
    # ---- cycle-bearing forms: C3 mean cycle length
    m3 = ~np.isnan(X[CML])
    M3 = X[[PHI] + [F0 + j for j in range(NF)] + [CML]][:, m3]
    nd3 = [j for j in range(NF) if M3[1 + j].std() > 0]
    o3, c3 = bootstrap(lambda M: sub_stats(M, nd3), M3)
    report_target(f"cycle-bearing forms n={int(m3.sum())} C3 mean_cycle_length", o3, c3, nd3)
    # ---- forms with basin entropy > 0: C2 cycle entropy share
    m2 = ~np.isnan(X[CES])
    M2 = X[[PHI] + [F0 + j for j in range(NF)] + [CES]][:, m2]
    nd2 = [j for j in range(NF) if M2[1 + j].std() > 0]
    o2, c2 = bootstrap(lambda M: sub_stats(M, nd2), M2)
    report_target(f"entropy-positive forms n={int(m2.sum())} C2 cycle_entropy_share", o2, c2, nd2)
    hs = {"H1": ci["cyc_pt"][0] > 0, "H2": ci["diff_cyc_fix"][0] > 0, "H3": c3["pt"][0] > 0, "H4": c2["pt"][0] > 0,
          "H5": 0.30 <= obs["share_count"] <= 0.70, "H6": ci["partcyc_count"][0] > 0,
          "H7": ci["cyc_dFB"][1] < 0, "H8": ci["cyc_dE"][1] < 0, "H9": obs["cyc_bFB"] in (7, 8, 9),
          "H10": ci["dlong"][0] <= 0 <= ci["dlong"][1], "H11": ci["cyc_partFB"][0] > 0}
    for k, v in hs.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    call = lambda d: ("PHI_BEATS_FEATURES" if d[0] > 0 else "FEATURES_BEAT_PHI" if d[1] < 0 else "TIE_UNRESOLVED")  # noqa: E731
    pc = ci["partcyc_count"]
    src = ("LINK_FROM_CYCLES" if pc[0] <= 0 <= pc[1] else
           "LINK_PARTLY_FROM_CYCLES" if pc[0] > 0 and obs["partcyc_count"] < obs["raw_count"] else "LINK_NOT_FROM_CYCLES")
    print(f"verdict: C1 FB {call(ci['cyc_dFB'])}; C1 E {call(ci['cyc_dE'])}; C3 FB {call(c3['dFB'])}; "
          f"C3 E {call(c3['dE'])}; C2 FB {call(c2['dFB'])}; C2 E {call(c2['dE'])}; count {src}")


if __name__ == "__main__":
    main()
