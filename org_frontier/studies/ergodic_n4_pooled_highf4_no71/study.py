"""ergodic_n4_pooled_highf4_no71: pooled high-F4 F6 = 0 share over seeds 89, 107, 131 and 137, with an interval, and seed 71's departure from it.

python org_frontier/studies/ergodic_n4_pooled_highf4_no71/study.py --quick   # reanalysis of the committed scores; scores nothing; no timing printed
Definitions, controls and hypotheses were fixed in hypotheses.md (pushed to this branch as commit 33ea0cf0) before any analysis code existed.
results/seed*_stream.csv and seed{23,37,53}_forms.csv are copied unchanged from #1519.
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


def hi(d, u):
    return u[d["f4"][u] >= HIGH]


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
    units = {}
    for s in SEEDS5:
        sidx = cat[d["seed"][cat] == s]
        cnt_l = collections.Counter(d["f4"][sidx].tolist())
        units[s] = sidx[np.isin(d["f4"][sidx], [k for k, v in cnt_l.items() if v >= MIN_N])]
    ns = {s: len(units[s]) for s in units}
    ok_u = [ns[s] for s in SEEDS5] == [671, 1840, 1566, 1173, 1142]
    print(f"control #1519: seed units {[ns[s] for s in SEEDS5]} (expected [671, 1840, 1566, 1173, 1142]): {'PASS' if ok_u else 'FAIL'}")
    H = {s: hi(d, units[s]) for s in SEEDS5}
    nh = {s: len(H[s]) for s in SEEDS5}
    q = {s: share0(d, H[s]) for s in SEEDS5}
    ok_h = ([nh[s] for s in SEEDS5] == [320, 938, 808, 593, 583] and [round(q[s], 4) for s in SEEDS5] == [0.3969, 0.3166, 0.3082, 0.3153, 0.2813])
    print(f"control #1519: high-F4 sets {[nh[s] for s in SEEDS5]}, shares {[round(q[s], 4) for s in SEEDS5]}: {'PASS' if ok_h else 'FAIL'}")
    t1, to = H[71], np.concatenate([H[89], H[107]])
    gap = share0(d, t1) - share0(d, to)
    ok_g = (len(t1), len(to)) == (320, 1746) and round(gap, 4) == 0.0842
    print(f"control #1501: high-F4 sets seed 71 {len(t1)}, seeds 89 + 107 {len(to)}; Gap_hi {gap:+.4f}: {'PASS' if ok_g else 'FAIL'}")
    if not (ok_u and ok_h and ok_g):
        raise SystemExit("CONTROL FAILED")

    oth = np.concatenate([H[s] for s in ORD])
    qo = share0(d, oth)
    qu = float(np.mean([q[s] for s in ORD]))
    G = q[71] - qo
    rng = np.random.default_rng(BOOT_SEED)
    B = {k: [] for k in ("qo", "qu", "G", "q71")}
    bs = {s: [] for s in SEEDS5}
    for _ in range(N_BOOT):
        rs = {s: units[s][rng.integers(0, len(units[s]), len(units[s]))] for s in SEEDS5}
        hs = {s: hi(d, rs[s]) for s in SEEDS5}
        bo = np.concatenate([hs[s] for s in ORD])
        bqo = share0(d, bo)
        B["qo"].append(bqo)
        B["qu"].append(float(np.mean([share0(d, hs[s]) for s in ORD])))
        B["G"].append(share0(d, hs[71]) - bqo)
        B["q71"].append(share0(d, hs[71]))
        for s in SEEDS5:
            bs[s].append(share0(d, hs[s]))
    ci = {k: pct(v) for k, v in B.items()}
    for s in SEEDS5:
        k0 = int((d["F6"][H[s]] == 0).sum())
        print(f"seed {s}: unit {ns[s]} forms, high-F4 set {nh[s]} ({k0} with F6 = 0); share F6=0 {fmt(q[s], pct(bs[s]))}")
    k0o = int((d["F6"][oth] == 0).sum())
    print(f"pooled ordinary share q_o (seeds 89, 107, 131, 137): {k0o} of {len(oth)} high-F4 forms with F6 = 0; q_o {fmt(qo, ci['qo'])}; interval width {ci['qo'][1] - ci['qo'][0]:.4f}")
    print(f"unweighted ordinary share q_u {fmt(qu, ci['qu'])}; |q_u - q_o| = {abs(qu - qo):.4f}")
    print(f"seed 71 share {fmt(q[71], ci['q71'])}; departure G = q_71 - q_o {fmt(G, ci['G'])}; #1501 Gap_hi +0.0842")
    qs = np.array([q[s] for s in ORD])
    nn = np.array([nh[s] for s in ORD], float)
    w = nn / (qs * (1 - qs))
    qb = float((w * qs).sum() / w.sum())
    Q = float((w * (qs - qb) ** 2).sum())
    pQ = float(chi2.sf(Q, 3))
    het = "HOMOGENEOUS" if pQ >= 0.05 else "HETEROGENEOUS"
    print(f"heterogeneity among seeds 89, 107, 131, 137: Cochran Q = {Q:.4f}, df 3, p_Q = {pQ:.4f} -> {het}")
    overlap = not (ci["q71"][0] > ci["qo"][1] or ci["qo"][0] > ci["q71"][1])
    hs_ = [
        ("H1", 0.28 <= qo <= 0.33, "q_o between 0.28 and 0.33"),
        ("H2", G > 0 and ci["G"][0] > 0, "G > 0 and its interval excludes 0"),
        ("H3", G > 0.0842, "G larger than #1501 Gap_hi +0.0842"),
        ("H4", pQ >= 0.05, "four ordinary seeds HOMOGENEOUS"),
        ("H5", q[71] > ci["qo"][1] and not overlap, "seed 71 above q_o interval and intervals do not overlap"),
        ("H6", abs(qu - qo) <= 0.01, "q_u within 0.01 of q_o"),
        ("H7", all(q[s] < q[71] for s in ORD), "each ordinary seed below seed 71"),
        ("H8", ci["qo"][1] - ci["qo"][0] < 0.05, "width of q_o interval below 0.05"),
    ]
    for nmv, ok, txt in hs_:
        print(f"{nmv}: {'TRUE' if ok else 'FALSE'} ({txt})")
    print(f"summary: q_o {qo:.4f} [{ci['qo'][0]:.4f}, {ci['qo'][1]:.4f}]; G {G:+.4f} [{ci['G'][0]:+.4f}, {ci['G'][1]:+.4f}]; ordinary seeds {het}; "
          f"{sum(ok for _, ok, _ in hs_)}/{len(hs_)} hypotheses true")


if __name__ == "__main__":
    main()

