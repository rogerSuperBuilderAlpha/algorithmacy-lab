"""ergodic_n4_seed71_direct_gap: direct bootstrap intervals for seed 71's gap to the other seeds of the same set, A and B, fixed and rebuilt units.

python org_frontier/studies/ergodic_n4_seed71_direct_gap/study.py --quick   # reanalysis of the committed scores; scores nothing; no timing printed
Definitions, controls and hypotheses were fixed in hypotheses.md (pushed to this branch as commit 85e04f3a) before any analysis code existed.
results/seed*_stream.csv and seed{23,37,53}_forms.csv are copied unchanged from #1535.
No node feature, function class, loop-sign or basin statistic is used; the sia early stop is not studied.
"""

import argparse
import collections
import csv
import math
import os
import time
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
S71, S89, S107, S131, S137 = (os.path.join(RES, f"seed{s}_stream.csv") for s in (71, 89, 107, 131, 137))
LABELS = ("W", "S", "C", "D")
BOOT_SEED, N_BOOT, N_PERM, EPS, MIN_N = 11, 2000, 2000, 1e-6, 30
N_SIM = 10000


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
    """F4 net sensitivity (as the integer 8*F4) and F9 n_negative_mutual_pairs, definitions as in #1461-#1474."""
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
    """pooled within-stratum rho on within-stratum centred ranks (#1466-#1474)."""
    order = np.argsort(lab, kind="stable")
    xs, ys, ls = x[order], y[order], lab[order]
    cx, cy = [], []
    for s in np.split(np.arange(len(ls)), np.flatnonzero(np.diff(ls)) + 1):
        rx, ry = rankdata(xs[s]), rankdata(ys[s])
        cx.append(rx - rx.mean())
        cy.append(ry - ry.mean())
    return pearson(np.concatenate(cx), np.concatenate(cy))


def prep(rows, seed):
    specs = [tuple(map(int, r["spec"].split("-"))) for r in rows]
    dyn = [dynamics(s) for s in specs]
    ff = [f4_f9(s) for s in specs]
    return dict(rows=rows, dyn=dyn, phi=np.array([float(r["phi"]) for r in rows]),
                F6=np.array([x[2] for x in dyn], float), f4=np.array([a for a, _ in ff]),
                f9=np.array([b for _, b in ff]), seed=np.full(len(rows), seed))


def concat(parts):
    out = {k: np.concatenate([p[k] for p in parts]) for k in ("phi", "F6", "f4", "f9", "seed")}
    out["dyn"] = [x for p in parts for x in p["dyn"]]
    out["rows"] = [r for p in parts for r in p["rows"]]
    return out


def common_set(d, idx):
    """#1469/#1471 rule inside one sample: (F4,F9) cells with >= 30 forms -> common set -> F4 levels with >= 30 forms of it."""
    f4, f9 = d["f4"][idx], d["f9"][idx]
    joint = f4 * 10 + f9
    cj = collections.Counter(joint.tolist())
    common = np.isin(joint, [k for k, v in cj.items() if v >= MIN_N])
    cc = collections.Counter(f4[common].tolist())
    keep = [k for k, v in cc.items() if v >= MIN_N]
    return idx[common & np.isin(f4, keep)], int(common.sum()), len(keep)



def pct(xs):
    lo, hi = np.nanpercentile(xs, [2.5, 97.5])
    return float(lo), float(hi)


def fmt(v, c):
    return f"{v:+.4f} [{c[0]:+.4f}, {c[1]:+.4f}]"


def b_of(d, idx):
    return rho(d["f4"][idx], d["F6"][idx])


def cochran(bs, ns):
    z = np.arctanh(np.clip(np.array(bs), -0.999999, 0.999999))
    w = (np.array(ns, float) - 3) / 1.06
    zb = (w * z).sum() / w.sum()
    q = float((w * (z - zb) ** 2).sum())
    df = len(z) - 1
    return q, df, float(chi2.sf(q, df)), (max(0.0, (q - df) / q) if q > 0 else 0.0), float(np.tanh(zb))




HIGH = 50  # F4 >= 6.25 (8*F4)
SEEDS5 = (71, 89, 107, 131, 137)
PRIOR = [os.path.join(RES, f) for f in ("seed23_forms.csv", "seed37_forms.csv", "seed53_forms.csv", "seed71_stream.csv", "seed89_stream.csv", "seed107_stream.csv", "seed131_stream.csv")]


# ---------------- statistics ----------------
def share0(d, idx):
    return float((d["F6"][idx] == 0).mean()) if len(idx) else float("nan")


def stats_both(d, groups):
    """For groups of unit forms: outcome A (high-F4 F6=0 share) and B (rho(F4,F6)). Returns dict of deltas and T's."""
    K = len(groups)
    hs = [g[d["f4"][g] >= HIGH] for g in groups]
    qs = [share0(d, h) for h in hs]
    bs = [b_of(d, g) for g in groups]
    dA, dB = [], []
    for s in range(K):
        rh = np.concatenate([h for t, h in enumerate(hs) if t != s])
        rg = np.concatenate([g for t, g in enumerate(groups) if t != s])
        dA.append(qs[s] - share0(d, rh))
        dB.append(b_of(d, rg) - bs[s])
    return dict(qs=qs, bs=bs, dA=dA, dB=dB, TA=max(abs(x) for x in dA), TB=max(abs(x) for x in dB), nh=[len(h) for h in hs])


def build_units(d, parts):
    """unit rule on pseudo-seeds: samples are OLD = parts 0 + 1, then each further part its own sample."""
    K = len(parts)
    samples = [[0, 1]] + [[g] for g in range(2, K)]
    inset = {}
    for smp in samples:
        co, _, _ = common_set(d, np.concatenate([parts[g] for g in smp]))
        for g in smp:
            inset[g] = co
    units = []
    for g in range(K):
        sidx = np.intersect1d(parts[g], inset[g])
        cnt_l = collections.Counter(d["f4"][sidx].tolist())
        units.append(sidx[np.isin(d["f4"][sidx], [k for k, v in cnt_l.items() if v >= MIN_N])])
    return units


def pval(sims, obs):
    sims = np.asarray(sims)
    c = int((sims >= obs - 1e-15).sum())
    return (1 + c) / (len(sims) + 1), c


def fixed_runs(d, pool, sizes, lv_pool):
    """primary then stratified null with one default_rng(11); both outcomes on every split."""
    K = len(sizes)
    seed_of = np.concatenate([np.full(sizes[i], i) for i in range(K)])
    edges = np.cumsum([0] + list(sizes))
    rng = np.random.default_rng(BOOT_SEED)
    out = {}
    for nm in ("primary", "stratified"):
        TA, TB, d1A = [], [], []
        for _ in range(N_SIM):
            if nm == "primary":
                perm = rng.permutation(len(pool))
                groups = [pool[perm[edges[i]:edges[i + 1]]] for i in range(K)]
            else:
                assign = np.empty(len(pool), int)
                for k in np.unique(lv_pool):
                    ix = np.flatnonzero(lv_pool == k)
                    cnt = [int(((lv_pool == k) & (seed_of == g)).sum()) for g in range(K)]
                    pm = ix[rng.permutation(len(ix))]
                    e = np.cumsum([0] + cnt)
                    for g in range(K):
                        assign[pm[e[g]:e[g + 1]]] = g
                groups = [pool[assign == g] for g in range(K)]
            st = stats_both(d, groups)
            TA.append(st["TA"])
            TB.append(st["TB"])
            d1A.append(st["dA"][0])
        out[nm] = (np.array(TA), np.array(TB), np.array(d1A))
    return out


def resemble(x131, x71, xoth, ci131oth, ci13171):
    d_o, d_7 = abs(x131 - xoth), abs(x131 - x71)
    inc_o = ci131oth[0] <= 0 <= ci131oth[1]
    inc_7 = ci13171[0] <= 0 <= ci13171[1]
    if d_o < d_7 and inc_o and not inc_7:
        return "LIKE_OTHERS"
    if d_7 < d_o and inc_7 and not inc_o:
        return "LIKE_71"
    return "INDETERMINATE"


ORD = (89, 107, 131, 137)




FIXED_P = {71: (0.3347, 0.3006), 89: (0.0013, 0.0069), 107: (0.0009, 0.0168), 131: (0.0006, 0.0028), 137: (0.0029, 0.0134)}


def rebuilt_units(d, parts, seeds):
    """unit rule on parts (pseudo-seeds or real seeds), in the given seed order.
    OLD sample = first two parts only if the set holds both 71 and 89; every other part is its own sample."""
    K = len(parts)
    pair = 71 in seeds and 89 in seeds
    samples = ([[0, 1]] + [[g] for g in range(2, K)]) if pair else [[g] for g in range(K)]
    inset = {}
    for smp in samples:
        co, _, _ = common_set(d, np.concatenate([parts[g] for g in smp]))
        for g in smp:
            inset[g] = co
    units = []
    for g in range(K):
        sidx = np.intersect1d(parts[g], inset[g])
        cnt_l = collections.Counter(d["f4"][sidx].tolist())
        units.append(sidx[np.isin(d["f4"][sidx], [k for k, v in cnt_l.items() if v >= MIN_N])])
    return units


def rebuilt_null(d, seeds):
    parts0 = [np.flatnonzero(d["seed"] == s) for s in seeds]
    obs_units = rebuilt_units(d, parts0, seeds)
    obs = stats_both(d, obs_units)
    alltri = np.concatenate(parts0)
    sizes = [len(p) for p in parts0]
    edges = np.cumsum([0] + sizes)
    rng = np.random.default_rng(BOOT_SEED)
    TAs, TBs, skipped, usz = [], [], 0, []
    for _ in range(N_SIM):
        perm = rng.permutation(len(alltri))
        parts = [alltri[perm[edges[i]:edges[i + 1]]] for i in range(len(seeds))]
        us = rebuilt_units(d, parts, seeds)
        if any(len(u) < 3 for u in us) or any(len(u[d["f4"][u] >= HIGH]) < 1 for u in us):
            skipped += 1
            continue
        usz.append([len(u) for u in us])
        st = stats_both(d, us)
        TAs.append(st["TA"])
        TBs.append(st["TB"])
    return dict(seeds=seeds, units=obs_units, obs=obs, sizes=sizes, pA=pval(TAs, obs["TA"]), pB=pval(TBs, obs["TB"]),
                skipped=skipped, n=len(TAs), usz=np.array(usz), TAs=np.array(TAs), TBs=np.array(TBs), ntri=len(alltri))



ORD_LO, ORD_HI = 0.2902, 0.3235


def hi(d, u):
    return u[d["f4"][u] >= HIGH]


def vals(d, u):
    h = hi(d, u)
    return share0(d, h), b_of(d, u), len(h)


def boot_ci(d, u):
    rng = np.random.default_rng(BOOT_SEED)
    A, B = [], []
    for _ in range(N_BOOT):
        r = u[rng.integers(0, len(u), len(u))]
        a, b, _ = vals(d, r)
        A.append(a)
        B.append(b)
    return pct(A), pct(B)



def gaps(d, units71, others):
    """G_A = q_71 - q_oth ; G_B = b_oth - b_71."""
    ho = np.concatenate([hi(d, u) for u in others])
    oth = np.concatenate(list(others))
    q71 = share0(d, hi(d, units71))
    return q71, share0(d, ho), q71 - share0(d, ho), b_of(d, units71), b_of(d, oth), b_of(d, oth) - b_of(d, units71)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()
    gate()
    rows = {s: load(os.path.join(RES, f"seed{s}_stream.csv")) for s in SEEDS5}
    tri = {s: [r for r in rows[s] if float(r["phi"]) > EPS] for s in rows}
    bad = 0
    for s in SEEDS5:
        r = tri[s][0]
        spec = tuple(map(int, r["spec"].split("-")))
        bad += any(str(v) != r[k] for k, v in measure(spec).items())
    print(f"quick recompute: {5 - bad}/5 rows match (first triadic row of seed 71, seed 89, seed 107, seed 131, seed 137)")
    P = {s: prep(tri[s], s) for s in tri}
    nt = {s: len(tri[s]) for s in tri}
    ok_dyn = all(dd[0] == int(r["n_attractors"]) and abs(dd[1] - float(r["basin_entropy"])) < 5e-7 and dd[0] - dd[3] == dd[2]
                 for s in P for dd, r in zip(P[s]["dyn"], P[s]["rows"]))
    ok_n = tuple(nt[s] for s in SEEDS5) == (877, 2110, 1800, 1500, 1500)
    print(f"counts: seed71 {nt[71]}, seed89 {nt[89]}, seed107 {nt[107]}, seed131 {nt[131]}, seed137 {nt[137]} triadic forms; attractor count and basin entropy "
          f"recomputed from spec equal the CSV for all {sum(nt.values())}; count - cycles = fixed points: {'PASS' if ok_dyn else 'FAIL'}; counts as #1519: {'PASS' if ok_n else 'FAIL'}")
    specs = [r["spec"] for p in PRIOR for r in load(p)] + [r["spec"] for r in rows[137]]
    nodup = len(specs) == len(set(specs))
    print(f"specs across seeds 23, 37, 53, 71, 89, 107, 131 and 137: {len(specs)} rows, duplicates {len(specs) - len(set(specs))}: {'PASS' if nodup else 'FAIL'}")
    if bad or not ok_dyn or not nodup or not ok_n:
        raise SystemExit("CONTROL FAILED")

    d = concat([P[s] for s in SEEDS5])
    off = np.cumsum([0] + [nt[s] for s in SEEDS5])
    io, _, _ = common_set(d, np.arange(0, off[2]))
    if_, _, _ = common_set(d, np.arange(off[2], off[3]))
    i4, _, _ = common_set(d, np.arange(off[3], off[4]))
    i5, _, _ = common_set(d, np.arange(off[4], off[5]))
    cat = np.concatenate([io, if_, i4, i5])
    fixed = {}
    for s in SEEDS5:
        sidx = cat[d["seed"][cat] == s]
        cnt_l = collections.Counter(d["f4"][sidx].tolist())
        fixed[s] = sidx[np.isin(d["f4"][sidx], [k for k, v in cnt_l.items() if v >= MIN_N])]
    ok_u = [len(fixed[s]) for s in SEEDS5] == [671, 1840, 1566, 1173, 1142]
    print(f"control #1519: fixed seed units {[len(fixed[s]) for s in SEEDS5]} (expected [671, 1840, 1566, 1173, 1142]): {'PASS' if ok_u else 'FAIL'}")

    sets = [("all five", SEEDS5)] + [(f"leave out {L}", tuple(s for s in SEEDS5 if s != L)) for L in (89, 107, 131, 137)]
    table = []
    for rule in ("fixed", "rebuilt"):
        for nm, S in sets:
            if rule == "fixed":
                U = {s: fixed[s] for s in S}
            else:
                us = rebuilt_units(d, [np.flatnonzero(d["seed"] == s) for s in S], S)
                U = {s: us[i] for i, s in enumerate(S)}
            table.append((rule, nm, S, U))

    res = []
    for rule, nm, S, U in table:
        q71, qo, GA, b71, bo, GB = gaps(d, U[71], [U[s] for s in S if s != 71])
        rng = np.random.default_rng(BOOT_SEED)
        bA, bB = [], []
        for _ in range(N_BOOT):
            R = {s: U[s][rng.integers(0, len(U[s]), len(U[s]))] for s in S}
            g = gaps(d, R[71], [R[s] for s in S if s != 71])
            bA.append(g[2])
            bB.append(g[5])
        cA, cB = pct(bA), pct(bB)
        res.append(dict(rule=rule, nm=nm, GA=GA, GB=GB, cA=cA, cB=cB, u71=len(U[71]), q71=q71, qo=qo, b71=b71, bo=bo))
        callA = "GAP" if (cA[0] > 0 or cA[1] < 0) else "NO_GAP"
        callB = "GAP" if (cB[0] > 0 or cB[1] < 0) else "NO_GAP"
        print(f"{rule} units, {nm}: units {[len(U[s]) for s in S]} (seed order {list(S)}); seed 71 A {q71:.4f}, others pooled A {qo:.4f}; "
              f"G_A = seed 71 - others {fmt(GA, cA)} -> {callA}; seed 71 B {b71:+.4f}, others pooled B {bo:+.4f}; G_B = others - seed 71 {fmt(GB, cB)} -> {callB}")

    def row(rule, nm):
        return [r for r in res if r["rule"] == rule and r["nm"] == nm][0]
    f5 = row("fixed", "all five")
    ok_f = (round(f5["q71"], 4), round(f5["b71"], 4)) == (0.3969, -0.1436)
    print(f"control #1519: seed 71 fixed A {f5['q71']:.4f}, B {f5['b71']:+.4f} (expected 0.3969, -0.1436): {'PASS' if ok_f else 'FAIL'}")
    rr = row("rebuilt", "leave out 89")
    ok_r = rr["u71"] == 511 and round(rr["q71"], 4) == 0.3815 and round(rr["b71"], 4) == -0.1671
    print(f"control #1532/#1535: rebuilt without seed 89, seed 71 unit {rr['u71']}, A {rr['q71']:.4f}, B {rr['b71']:+.4f} (expected 511, 0.3815, -0.1671): {'PASS' if ok_r else 'FAIL'}")
    ok_g = (round(f5["GA"], 4), round(f5["cA"][0], 4), round(f5["cA"][1], 4)) == (0.0899, 0.0382, 0.1455) and \
           (round(f5["GB"], 4), round(f5["cB"][0], 4), round(f5["cB"][1], 4)) == (0.1112, 0.0382, 0.1849)
    print(f"control #1519: fixed units, all five, G_A {fmt(f5['GA'], f5['cA'])}, G_B {fmt(f5['GB'], f5['cB'])} "
          f"(expected +0.0899 [+0.0382, +0.1455], +0.1112 [+0.0382, +0.1849]): {'PASS' if ok_g else 'FAIL'}")
    if not (ok_u and ok_f and ok_r and ok_g):
        raise SystemExit("CONTROL FAILED")

    gapA = lambda r: r["GA"] > 0 and r["cA"][0] > 0
    gapB = lambda r: r["GB"] > 0 and r["cB"][0] > 0
    hs = [
        ("H1", gapA(rr), "rebuilt, leave out 89: G_A > 0 and interval excludes 0"),
        ("H2", gapB(rr), "rebuilt, leave out 89: G_B > 0 and interval excludes 0"),
        ("H3", all(gapA(r) for r in res), "G_A > 0 with interval excluding 0 in every row"),
        ("H4", all(gapB(r) for r in res), "G_B > 0 with interval excluding 0 in every row"),
        ("H5", rr["GA"] >= 0.05, "rebuilt, leave out 89: G_A >= +0.05"),
        ("H6", ok_g, "fixed, all five: G_A +0.0899 [+0.0382, +0.1455]"),
        ("H7", all(abs(row("rebuilt", nm)["GA"] - row("fixed", nm)["GA"]) <= 0.03 for nm, _ in sets), "rebuilt G_A within 0.03 of fixed G_A in every set"),
        ("H8", all(r["cA"][0] > 0.02 for r in res), "lower end of G_A interval above 0.02 in every row"),
    ]
    for nmv, ok, txt in hs:
        print(f"{nmv}: {'TRUE' if ok else 'FALSE'} ({txt})")
    print(f"summary: rebuilt, leave out 89: G_A {fmt(rr['GA'], rr['cA'])}, G_B {fmt(rr['GB'], rr['cB'])}; "
          f"G_A range over rows {min(r['GA'] for r in res):+.4f} to {max(r['GA'] for r in res):+.4f}; G_B range {min(r['GB'] for r in res):+.4f} to {max(r['GB'] for r in res):+.4f}; "
          f"{sum(ok for _, ok, _ in hs)}/{len(hs)} hypotheses true")


if __name__ == "__main__":
    main()
