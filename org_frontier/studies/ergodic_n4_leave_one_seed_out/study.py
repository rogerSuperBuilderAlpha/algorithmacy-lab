"""ergodic_n4_leave_one_seed_out: leave-one-seed-out check of #1519's five-seed max-deviation p, outcomes A and B.

python org_frontier/studies/ergodic_n4_leave_one_seed_out/study.py --quick   # reanalysis of the committed scores; scores nothing; no timing printed
Definitions, controls and hypotheses were fixed in hypotheses.md (pushed to this branch as commit 0eb27d4b) before any analysis code existed.
results/seed*_stream.csv and seed{23,37,53}_forms.csv are copied unchanged from #1522.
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


def calibrate(d, units, seeds):
    pool = np.concatenate([units[s] for s in seeds])
    sizes = [len(units[s]) for s in seeds]
    obs = stats_both(d, [units[s] for s in seeds])
    fr = fixed_runs(d, pool, sizes, d["f4"][pool])
    out = {"obs": obs}
    for nm in ("primary", "stratified"):
        out[nm] = (pval(fr[nm][0], obs["TA"]), pval(fr[nm][1], obs["TB"]))
    return out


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
    q = {s: share0(d, H[s]) for s in SEEDS5}
    b = {s: b_of(d, units[s]) for s in SEEDS5}
    ok_h = ([len(H[s]) for s in SEEDS5] == [320, 938, 808, 593, 583] and [round(q[s], 4) for s in SEEDS5] == [0.3969, 0.3166, 0.3082, 0.3153, 0.2813]
            and [round(b[s], 4) for s in SEEDS5] == [-0.1436, -0.0457, -0.0112, -0.0736, 0.0015])
    print(f"control #1519: high-F4 sets {[len(H[s]) for s in SEEDS5]}, A shares {[round(q[s], 4) for s in SEEDS5]}, B rho {[round(b[s], 4) for s in SEEDS5]}: {'PASS' if ok_h else 'FAIL'}")
    oth = np.concatenate([H[s] for s in SEEDS5 if s != 71])
    qo = share0(d, oth)
    ok_q = round(qo, 4) == 0.3070
    print(f"control #1522: pooled A share without seed 71 = {qo:.4f} (expected 0.3070): {'PASS' if ok_q else 'FAIL'}")
    five = calibrate(d, units, SEEDS5)
    p5 = {nm: (round(five[nm][0][0], 4), round(five[nm][1][0], 4)) for nm in ("primary", "stratified")}
    ok_5 = p5["primary"] == (0.0013, 0.0090) and p5["stratified"] == (0.0011, 0.0068)
    print(f"control #1519 five seeds: fixed primary A p {five['primary'][0][0]:.4f}, B p {five['primary'][1][0]:.4f}; stratified A p {five['stratified'][0][0]:.4f}, B p {five['stratified'][1][0]:.4f} "
          f"(expected 0.0013 / 0.0090 and 0.0011 / 0.0068): {'PASS' if ok_5 else 'FAIL'}")
    if not (ok_u and ok_h and ok_q and ok_5):
        raise SystemExit("CONTROL FAILED")

    call_of = lambda p: "OUTLIER" if p < 0.05 else "NO_OUTLIER"
    res = {}
    for L in SEEDS5:
        S = tuple(s for s in SEEDS5 if s != L)
        c = calibrate(d, units, S)
        res[L] = (S, c)
        obs = c["obs"]
        mA, mB = S[int(np.argmax(np.abs(obs["dA"])))], S[int(np.argmax(np.abs(obs["dB"])))]
        print(f"leave out seed {L}: set {list(S)}; A values {[round(x, 4) for x in obs['qs']]}, T_A = {obs['TA']:.4f} (largest |delta| seed {mA}); "
              f"B values {[round(x, 4) for x in obs['bs']]}, T_B = {obs['TB']:.4f} (largest |delta| seed {mB})")
        for nm in ("primary", "stratified"):
            (pA, cA), (pB, cB) = c[nm]
            print(f"leave out seed {L} (fixed {nm}): A p = {pA:.4f} ({cA} with T >= T_A) -> {call_of(pA)}; B p = {pB:.4f} ({cB} with T >= T_B) -> {call_of(pB)}")

    def pp(L, nm, i):
        return res[L][1][nm][i][0]

    def largest(L, key):
        S, c = res[L]
        return S[int(np.argmax(np.abs(c["obs"][key])))]
    ORD = (89, 107, 131, 137)
    hs = [
        ("H1", pp(71, "primary", 0) >= 0.05, "A, leave out 71: primary p >= 0.05"),
        ("H2", all(pp(L, "primary", 0) < 0.05 for L in ORD), "A, leave out 89/107/131/137: primary p < 0.05 in all four"),
        ("H3", all(largest(L, "dA") == 71 for L in ORD), "A: seed 71 largest |delta| in each set that keeps it"),
        ("H4", pp(71, "primary", 1) >= 0.05, "B, leave out 71: primary p >= 0.05"),
        ("H5", all(pp(L, "primary", 1) < 0.05 for L in ORD), "B, leave out 89/107/131/137: primary p < 0.05 in all four"),
        ("H6", all(largest(L, "dB") == 71 for L in ORD), "B: seed 71 largest |delta| in each set that keeps it"),
        ("H7", pp(71, "stratified", 0) >= 0.05, "A, leave out 71: stratified p >= 0.05"),
        ("H8", all(pp(L, "stratified", 0) < 0.05 for L in ORD), "A, leave out 89/107/131/137: stratified p < 0.05 in all four"),
    ]
    for nmv, ok, txt in hs:
        print(f"{nmv}: {'TRUE' if ok else 'FALSE'} ({txt})")
    print("summary: " + "; ".join(f"leave out {L}: A p {pp(L, 'primary', 0):.4f} {call_of(pp(L, 'primary', 0))}, B p {pp(L, 'primary', 1):.4f} {call_of(pp(L, 'primary', 1))}" for L in SEEDS5)
          + f"; {sum(ok for _, ok, _ in hs)}/{len(hs)} hypotheses true")


if __name__ == "__main__":
    main()

