"""ergodic_n4_f4_f6_seed_heterogeneity: does rho(F4, F6) differ across seeds 71, 89, 107 (-0.144, -0.046, -0.011)?

python org_frontier/studies/ergodic_n4_f4_f6_seed_heterogeneity/study.py --quick   # gate + spot rows + controls + all tests (no new scoring)
Tests, bootstrap, call rules and hypotheses were fixed in hypotheses.md (commit 120a2bad on this branch) before this file existed.
results/seed71_stream.csv and seed89_stream.csv are copied unchanged from #1469; seed107_stream.csv from #1471; seed131_stream.csv from #1477 (partial sample, descriptive).
No form is scored here: the only PyPhi calls are the gate and a 4-row spot recompute.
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
S71, S89, S107, S131 = (os.path.join(RES, f"seed{s}_stream.csv") for s in (71, 89, 107, 131))
LABELS = ("W", "S", "C", "D")
BOOT_SEED, N_BOOT, N_PERM, EPS, MIN_N = 11, 2000, 2000, 1e-6, 30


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


def mix_std(d, idx, q):
    """corrected mix standardisation (see FINDINGS.md): weighted Spearman of F4 and F6 with form weights q_k / share_k, over the
    seed's own F4 levels with q renormalised over them. Equals the plain Spearman when the seed's level shares are proportional to q."""
    f4, f6 = d["f4"][idx], d["F6"][idx]
    cnt = collections.Counter(f4.tolist())
    n = len(idx)
    keep = {int(k): v for k, v in q.items()}
    tot = sum(keep.values())
    w = np.array([(keep[int(k)] / tot) / (cnt[int(k)] / n) for k in f4])
    rx, ry = rankdata(f4), rankdata(f6)
    W = w.sum()
    xb, yb = (w * rx).sum() / W, (w * ry).sum() / W
    return float((w * (rx - xb) * (ry - yb)).sum() / math.sqrt((w * (rx - xb) ** 2).sum() * (w * (ry - yb) ** 2).sum()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.parse_args()
    gate()
    rows = {71: load(S71), 89: load(S89), 107: load(S107), 131: load(S131)}
    tri = {s: [r for r in rows[s] if float(r["phi"]) > EPS] for s in rows}
    bad = 0
    for s in (71, 89, 107, 131):
        r = tri[s][0]
        spec = tuple(map(int, r["spec"].split("-")))
        bad += any(str(v) != r[k] for k, v in measure(spec).items())
    print(f"quick recompute: {4 - bad}/4 rows match (first triadic row of seed 71, seed 89, seed 107, seed 131)")
    P = {s: prep(tri[s], s) for s in tri}
    nt = {s: len(tri[s]) for s in tri}
    ok_dyn = all(dd[0] == int(r["n_attractors"]) and abs(dd[1] - float(r["basin_entropy"])) < 5e-7 and dd[0] - dd[3] == dd[2]
                 for s in P for dd, r in zip(P[s]["dyn"], P[s]["rows"]))
    print(f"counts: seed71 {nt[71]}, seed89 {nt[89]}, seed107 {nt[107]}, seed131 {nt[131]} triadic forms; attractor count and basin entropy "
          f"recomputed from spec equal the CSV for all {sum(nt.values())}; count - cycles = fixed points: {'PASS' if ok_dyn else 'FAIL'}")
    if bad or not ok_dyn or (nt[71], nt[89], nt[107], nt[131]) != (877, 2110, 1800, 993):
        raise SystemExit("CONTROL FAILED")
    old, fresh = concat([P[71], P[89]]), P[107]
    d = concat([old, fresh])
    n_old = len(old["phi"])
    io, nco, ko = common_set(d, np.arange(n_old))
    if_, ncf, kf = common_set(d, np.arange(n_old, len(d["phi"])))
    cat = np.concatenate([io, if_])
    units = {}
    for s in (71, 89, 107):
        sidx = cat[d["seed"][cat] == s]
        cnt_l = collections.Counter(d["f4"][sidx].tolist())
        units[s] = sidx[np.isin(d["f4"][sidx], [k for k, v in cnt_l.items() if v >= MIN_N])]
    bs = {s: b_of(d, units[s]) for s in units}
    ns = {s: len(units[s]) for s in units}
    ok_s = [ns[s] for s in (71, 89, 107)] == [671, 1840, 1566] and [round(bs[s], 4) for s in (71, 89, 107)] == [-0.1436, -0.0457, -0.0112]
    print(f"control #1485 seed units: forms {[ns[s] for s in (71, 89, 107)]}, rho(F4,F6) {[round(bs[s], 4) for s in (71, 89, 107)]}: {'PASS' if ok_s else 'FAIL'}")
    if not ok_s:
        raise SystemExit("CONTROL FAILED")
    seeds3 = (71, 89, 107)
    # 1. heterogeneity
    q, df, pq, i2, bbar = cochran([bs[s] for s in seeds3], [ns[s] for s in seeds3])
    het = "HETEROGENEOUS" if pq < 0.05 else "NOT_HETEROGENEOUS"
    print(f"(1) heterogeneity of rho(F4,F6) across seeds 71, 89, 107: Cochran Q {q:.4f} df {df} p {pq:.4f}; I2 {i2:.3f}; weighted mean rho {bbar:+.4f} -> {het}")
    # descriptive bootstrap per seed and pairwise
    ci_b, bboot = {}, {}
    for s in seeds3:
        rng = np.random.default_rng(BOOT_SEED)
        u = units[s]
        bboot[s] = np.array([b_of(d, u[rng.integers(0, len(u), len(u))]) for _ in range(N_BOOT)])
        ci_b[s] = pct(bboot[s])
        print(f"    seed {s}: rho(F4,F6) = {fmt(bs[s], ci_b[s])} (n {ns[s]})")
    dci = {}
    for a, b in ((71, 89), (71, 107), (89, 107)):
        dci[(a, b)] = pct(bboot[a] - bboot[b])
        print(f"    seed {a} - seed {b}: {fmt(bs[a] - bs[b], dci[(a, b)])}")
    # 2. permutation of the seed label within F4 level
    pool = np.concatenate([units[s] for s in seeds3])
    lab = np.concatenate([np.full(len(units[s]), s) for s in seeds3])
    f4p, f6p = d["f4"][pool], d["F6"][pool]
    lvl = [np.flatnonzero(f4p == k) for k in np.unique(f4p)]
    rng = np.random.default_rng(BOOT_SEED)
    cnt = 0
    for _ in range(N_PERM):
        l2 = lab.copy()
        for ix in lvl:
            l2[ix] = rng.permutation(lab[ix])
        qp = cochran([rho(f4p[l2 == s], f6p[l2 == s]) for s in seeds3], [ns[s] for s in seeds3])[0]
        cnt += qp >= q - 1e-12
    p_perm = (1 + cnt) / (N_PERM + 1)
    perm_call = "DIFFER" if p_perm < 0.05 else "NOT_DIFFERENT"
    print(f"(2) permutation of the seed label within F4 level ({N_PERM} shuffles): observed Q {q:.4f}; p = {p_perm:.4f} -> {perm_call}")
    # 3. F4-level mix
    q_share = {int(k): float((f4p == k).mean()) for k in np.unique(f4p)}
    bmix = {s: mix_std(d, units[s], q_share) for s in seeds3}
    rng_obs = max(bs.values()) - min(bs.values())
    rng_mix = max(bmix.values()) - min(bmix.values())
    v_mix = rng_obs - rng_mix
    groups = {s: [units[s][d["f4"][units[s]] == k] for k in sorted(set(d["f4"][units[s]].tolist()))] for s in seeds3}
    rng = np.random.default_rng(BOOT_SEED)
    vb = []
    for _ in range(N_BOOT):
        rb, rm, pooled_parts = {}, {}, []
        for s in seeds3:
            rs = np.concatenate([g[rng.integers(0, len(g), len(g))] for g in groups[s]])
            rb[s] = b_of(d, rs)
            pooled_parts.append(rs)
        allr = np.concatenate(pooled_parts)
        qs = {int(k): float((d["f4"][allr] == k).mean()) for k in np.unique(d["f4"][allr])}
        for s in seeds3:
            rs = pooled_parts[seeds3.index(s)]
            rm[s] = mix_std(d, rs, qs)
        vb.append((max(rb.values()) - min(rb.values())) - (max(rm.values()) - min(rm.values())))
    ci_mix = pct(vb)
    mix_call = "MIX_EXPLAINS" if ci_mix[0] > 0 else ("MIX_CONTRIBUTES" if v_mix > 0 else "MIX_NO")
    for s in seeds3:
        cnt_l = collections.Counter(d["f4"][units[s]].tolist())
        shares = {int(k): cnt_l.get(k, 0) / ns[s] for k in sorted(q_share)}
        tv = 0.5 * sum(abs(shares[k] - q_share[k]) for k in q_share)
        print(f"    seed {s}: F4 levels {len(cnt_l)} of {len(q_share)} pooled levels; total variation distance of its level mix from the pooled mix {tv:.4f}; "
              f"rho(F4,F6) raw {bs[s]:+.4f}, standardised to the pooled mix {bmix[s]:+.4f}")
    print(f"(3) F4-level mix: range of raw rho {rng_obs:.4f}; range of standardised rho {rng_mix:.4f}; V_mix = {fmt(v_mix, ci_mix)} -> {mix_call}")
    # seed 131 descriptive
    d131 = P[131]
    i131, nc131, k131 = common_set(d131, np.arange(len(d131["phi"])))
    b131 = b_of(d131, i131)
    rng = np.random.default_rng(BOOT_SEED)
    c131 = pct([b_of(d131, i131[rng.integers(0, len(i131), len(i131))]) for _ in range(N_BOOT)])
    b131_all = b_of(d131, np.arange(len(d131["phi"])))
    print(f"(4) seed 131 (descriptive, partial sample): {len(d131['phi'])} triadic forms; common set {nc131} forms, {k131} F4 levels kept, "
          f"{len(i131)} forms used; rho(F4,F6) = {fmt(b131, c131)}; on all its triadic forms {b131_all:+.4f}")
    hs = [("H1 heterogeneity NOT_HETEROGENEOUS", het == "NOT_HETEROGENEOUS"),
          ("H2 permutation NOT_DIFFERENT", perm_call == "NOT_DIFFERENT"),
          ("H3 mix not MIX_EXPLAINS", mix_call != "MIX_EXPLAINS"),
          ("H4 b_71 most negative and interval excludes 0", bs[71] < min(bs[89], bs[107]) and ci_b[71][1] < 0),
          ("H5 b_107 interval includes 0", ci_b[107][0] <= 0 <= ci_b[107][1]),
          ("H6 b_71 - b_107 interval excludes 0", not (dci[(71, 107)][0] <= 0 <= dci[(71, 107)][1])),
          ("H7 b_71 - b_89 interval includes 0", dci[(71, 89)][0] <= 0 <= dci[(71, 89)][1])]
    pred = [True, True, True, True, True, False, True]
    for i, (t, v) in enumerate(hs, 1):
        print(f"H{i}: {'TRUE' if v else 'FALSE'} ({t[t.index(' ') + 1:]})")
    hit = sum(v == p for (_, v), p in zip(hs, pred))
    print(f"summary: heterogeneity {het}; permutation {perm_call}; mix {mix_call}; {sum(v for _, v in hs)}/{len(hs)} hypotheses true; "
          f"prediction matched on {hit}/{len(hs)}")


if __name__ == "__main__":
    main()
