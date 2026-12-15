"""ergodic_n4_seed71_f4_f6: what makes seed 71 different? Is its rho(F4, F6) difference spread across F4 levels / fixed-point counts or concentrated in a few?

python org_frontier/studies/ergodic_n4_seed71_f4_f6/study.py --quick   # gate + spot rows + controls + all tests (no new scoring)
Decomposition, bootstrap, call rules and hypotheses were fixed in hypotheses.md (commit 044e54d3 on this branch) before this file existed.
results/seed71_stream.csv and seed89_stream.csv are copied unchanged from #1469; seed107_stream.csv from #1471.
No form is scored here: the only PyPhi calls are the gate and a 3-row spot recompute.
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
S71, S89, S107 = (os.path.join(RES, f"seed{s}_stream.csv") for s in (71, 89, 107))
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



def loo_infl(x, y, grp, keys):
    """influence I_k = rho(without group k) - rho(all), on the forms given."""
    b = rho(x, y)
    return b, {k: rho(x[grp != k], y[grp != k]) - b for k in keys}


def shares(i71, iot, keys):
    num = {k: i71[k] - iot[k] for k in keys}
    tot = sum(num.values())
    return {k: (num[k] / tot if tot != 0 else float("nan")) for k in keys}


def call_conc(sh):
    m = max(sh.values())
    return "CONCENTRATED" if m >= 0.50 else ("SPREAD" if m < 0.25 else "MIXED")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.parse_args()
    gate()
    rows = {71: load(S71), 89: load(S89), 107: load(S107)}
    tri = {s: [r for r in rows[s] if float(r["phi"]) > EPS] for s in rows}
    bad = 0
    for s in (71, 89, 107):
        r = tri[s][0]
        spec = tuple(map(int, r["spec"].split("-")))
        bad += any(str(v) != r[k] for k, v in measure(spec).items())
    print(f"quick recompute: {3 - bad}/3 rows match (first triadic row of seed 71, seed 89, seed 107)")
    P = {s: prep(tri[s], s) for s in tri}
    nt = {s: len(tri[s]) for s in tri}
    ok_dyn = all(dd[0] == int(r["n_attractors"]) and abs(dd[1] - float(r["basin_entropy"])) < 5e-7 and dd[0] - dd[3] == dd[2]
                 for s in P for dd, r in zip(P[s]["dyn"], P[s]["rows"]))
    print(f"counts: seed71 {nt[71]}, seed89 {nt[89]}, seed107 {nt[107]} triadic forms; attractor count and basin entropy "
          f"recomputed from spec equal the CSV for all {sum(nt.values())}; count - cycles = fixed points: {'PASS' if ok_dyn else 'FAIL'}")
    if bad or not ok_dyn or (nt[71], nt[89], nt[107]) != (877, 2110, 1800):
        raise SystemExit("CONTROL FAILED")
    d = concat([P[71], P[89], P[107]])
    n_old = nt[71] + nt[89]
    io, nco, ko = common_set(d, np.arange(n_old))
    if_, ncf, kf = common_set(d, np.arange(n_old, len(d["phi"])))
    cat = np.concatenate([io, if_])
    units = {}
    for s in (71, 89, 107):
        sidx = cat[d["seed"][cat] == s]
        cnt_l = collections.Counter(d["f4"][sidx].tolist())
        units[s] = sidx[np.isin(d["f4"][sidx], [k for k, v in cnt_l.items() if v >= MIN_N])]
    bs = {s: rho(d["f4"][units[s]], d["F6"][units[s]]) for s in units}
    ns = {s: len(units[s]) for s in units}
    ok_s = [ns[s] for s in (71, 89, 107)] == [671, 1840, 1566] and [round(bs[s], 4) for s in (71, 89, 107)] == [-0.1436, -0.0457, -0.0112]
    print(f"control #1494 seed units: forms {[ns[s] for s in (71, 89, 107)]}, rho(F4,F6) {[round(bs[s], 4) for s in (71, 89, 107)]}: {'PASS' if ok_s else 'FAIL'}")
    if not ok_s:
        raise SystemExit("CONTROL FAILED")
    u71 = units[71]
    uot = np.concatenate([units[89], units[107]])
    lv = sorted(set(d["f4"][u71].tolist()))
    f6v = sorted(set(d["F6"][u71].tolist()))

    def compute(a71, aot):
        x1, y1 = d["f4"][a71], d["F6"][a71]
        xo, yo = d["f4"][aot], d["F6"][aot]
        b1, i1 = loo_infl(x1, y1, x1, lv)
        bo, io_ = loo_infl(xo, yo, xo, lv)
        sl = shares(i1, io_, lv)
        c1, c1i = loo_infl(x1, y1, y1, f6v)
        co, coi = loo_infl(xo, yo, yo, f6v)
        sc = shares(c1i, coi, f6v)
        return dict(b1=b1, bo=bo, G=bo - b1, i1=i1, io=io_, sl=sl, c1i=c1i, coi=coi, sc=sc)

    obs = compute(u71, uot)
    rng = np.random.default_rng(BOOT_SEED)
    recs = []
    for _ in range(N_BOOT):
        r71 = u71[rng.integers(0, len(u71), len(u71))]
        r89 = units[89][rng.integers(0, len(units[89]), len(units[89]))]
        r107 = units[107][rng.integers(0, len(units[107]), len(units[107]))]
        recs.append(compute(r71, np.concatenate([r89, r107])))
    ciG = pct([r["G"] for r in recs])
    ci_b1, ci_bo = pct([r["b1"] for r in recs]), pct([r["bo"] for r in recs])
    print(f"seed 71 rho(F4,F6) = {fmt(obs['b1'], ci_b1)}; others (seeds 89+107, {len(uot)} forms) = {fmt(obs['bo'], ci_bo)}; "
          f"G = others - seed 71 = {fmt(obs['G'], ciG)}")
    print(f"seed 71 F4 levels: {[k / 8 for k in lv]}; fixed-point counts present in seed 71: {[int(v) for v in f6v]}")
    # 1. levels
    for k in lv:
        n1 = int((d["f4"][u71] == k).sum())
        no = int((d["f4"][uot] == k).sum())
        m1 = float(d["F6"][u71][d["f4"][u71] == k].mean())
        mo = float(d["F6"][uot][d["f4"][uot] == k].mean()) if no else float("nan")
        ci_i1 = pct([r["i1"][k] for r in recs])
        ci_s = pct([r["sl"][k] for r in recs])
        print(f"  level F4={k / 8:.2f}: n seed71 {n1}, n others {no}; mean F6 seed71 {m1:.3f}, others {mo:.3f}, diff {m1 - mo:+.3f}; "
              f"influence seed71 {fmt(obs['i1'][k], ci_i1)}; influence others {obs['io'][k]:+.4f}; share of gap {fmt(obs['sl'][k], ci_s)}")
    lvl_call = call_conc(obs["sl"])
    kmax = max(obs["sl"], key=lambda k: obs["sl"][k])
    ci_max = pct([max(r["sl"].values()) for r in recs])
    ci_kmax = pct([r["sl"][kmax] for r in recs])
    print(f"(1) leave-one-level-out: largest share at F4={kmax / 8:.2f}: {fmt(obs['sl'][kmax], ci_kmax)}; largest share over levels (bootstrap of the max) "
          f"{fmt(max(obs['sl'].values()), ci_max)}; levels with share >= 0.25: {sum(v >= 0.25 for v in obs['sl'].values())} of {len(lv)} -> {lvl_call}")
    # 2. fixed-point counts
    for v in f6v:
        n1 = int((d["F6"][u71] == v).sum())
        no = int((d["F6"][uot] == v).sum())
        ci_s = pct([r["sc"][v] for r in recs])
        print(f"  fixed points F6={int(v)}: n seed71 {n1}, n others {no}; influence seed71 {obs['c1i'][v]:+.4f}; influence others {obs['coi'][v]:+.4f}; "
              f"share of gap {fmt(obs['sc'][v], ci_s)}")
    cnt_call = call_conc(obs["sc"])
    vmax = max(obs["sc"], key=lambda v: obs["sc"][v])
    ci_vmax = pct([r["sc"][vmax] for r in recs])
    print(f"(2) leave-one-fixed-point-count-out: largest share at F6={int(vmax)}: {fmt(obs['sc'][vmax], ci_vmax)}; "
          f"counts with share >= 0.25: {sum(v >= 0.25 for v in obs['sc'].values())} of {len(f6v)} -> {cnt_call}")
    # 3. sign changes of level mean-F6 difference
    diffs = []
    for k in lv:
        m1 = float(d["F6"][u71][d["f4"][u71] == k].mean())
        mo = float(d["F6"][uot][d["f4"][uot] == k].mean())
        diffs.append(m1 - mo)
    signs = [np.sign(x) for x in diffs if x != 0]
    changes = sum(1 for a, b in zip(signs, signs[1:]) if a != b)
    print(f"(3) level mean-F6 difference (seed 71 - others), by level: {[round(x, 3) for x in diffs]}; sign changes {changes}")
    # 4. permutation
    pool = np.concatenate([u71, uot])
    lab = np.concatenate([np.zeros(len(u71), int), np.ones(len(uot), int)])
    f4p, f6p = d["f4"][pool], d["F6"][pool]
    lvl_ix = [np.flatnonzero(f4p == k) for k in np.unique(f4p)]
    G_obs = obs["G"]
    rng = np.random.default_rng(BOOT_SEED)
    cnt = 0
    for _ in range(N_PERM):
        l2 = lab.copy()
        for ix in lvl_ix:
            l2[ix] = rng.permutation(lab[ix])
        gp = rho(f4p[l2 == 1], f6p[l2 == 1]) - rho(f4p[l2 == 0], f6p[l2 == 0])
        cnt += abs(gp) >= abs(G_obs) - 1e-15
    p_perm = (1 + cnt) / (N_PERM + 1)
    print(f"(4) permutation of the seed-71 / others label within F4 level ({N_PERM} shuffles): observed G {G_obs:+.4f}; p = {p_perm:.4f}")
    hs = [("H1 level decomposition SPREAD or MIXED", lvl_call in ("SPREAD", "MIXED")),
          ("H2 fixed-point-count decomposition SPREAD or MIXED", cnt_call in ("SPREAD", "MIXED")),
          ("H3 G positive with lower bound > 0", obs["G"] > 0 and ciG[0] > 0),
          ("H4 largest level share interval includes values below 0.50", ci_kmax[0] < 0.50),
          ("H5 sign of level mean-F6 difference changes at least once", changes >= 1),
          ("H6 permutation p < 0.05", p_perm < 0.05)]
    for i, (t, v) in enumerate(hs, 1):
        print(f"H{i}: {'TRUE' if v else 'FALSE'} ({t[t.index(' ') + 1:]})")
    print(f"summary: level {lvl_call}; fixed-point count {cnt_call}; {sum(v for _, v in hs)}/{len(hs)} hypotheses true; "
          f"prediction (all six true) matched on {sum(v for _, v in hs)}/{len(hs)}")


if __name__ == "__main__":
    main()
