"""ergodic_n4_seed71_pair_types: do F9, mutual-pair-type counts or signed edge counts explain seed 71's higher F6 = 0 share at high F4?

python org_frontier/studies/ergodic_n4_seed71_pair_types/study.py --quick   # gate + spot rows + controls + all tests (no new scoring)
Features, counterfactuals, bootstrap, call rules and hypotheses were fixed in hypotheses.md (commit fe40c202 on this branch) before this file existed.
results/seed71_stream.csv and seed89_stream.csv are copied unchanged from #1469; seed107_stream.csv from #1471.
No form is scored here: the only PyPhi calls are the gate and a 3-row spot recompute. No node sensitivity is used.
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





MISSING = [0]
FEATS = ("F9", "PP", "MM", "SAME", "EPOS", "ENEG", "EZERO", "JOINT")


def pair_features(spec):
    """edge signs as in f4_f9; returns dict of F9, PP, MM, SAME, EPOS, ENEG, EZERO, ENONE and a validity flag."""
    edge = {}
    for j, t in enumerate(spec):
        f = [(t >> x) & 1 for x in range(8)]
        o = [i for i in range(4) if i != j]
        for k in range(3):
            dd = {f[x | (1 << k)] - f[x] for x in range(8) if not (x >> k) & 1}
            edge[(o[k], j)] = None if dd == {0} else 1 if dd <= {0, 1} else -1 if dd <= {0, -1} else 0
    # edge[(source, target)]: effect of source on target; same classification as f4_f9 (which indexes edge[(target, source)])
    pp = mm = mix = 0
    for i in range(4):
        for j in range(i + 1, 4):
            a, b = edge[(i, j)], edge[(j, i)]
            if a is None or b is None or a == 0 or b == 0:
                continue
            if a == 1 and b == 1:
                pp += 1
            elif a == -1 and b == -1:
                mm += 1
            elif a * b == -1:
                mix += 1
    vals = list(edge.values())
    return dict(F9=mix, PP=pp, MM=mm, SAME=pp + mm, EPOS=vals.count(1), ENEG=vals.count(-1), EZERO=vals.count(0),
                ENONE=vals.count(None), JOINT=mix * 10 + pp + mm)


def add_feats(d):
    specs = [tuple(map(int, r["spec"].split("-"))) for r in d["rows"]]
    fs = [pair_features(s) for s in specs]
    for k in ("F9", "PP", "MM", "SAME", "EPOS", "ENEG", "EZERO", "ENONE", "JOINT"):
        d[k] = np.array([f[k] for f in fs])
    d["f9_ok"] = bool((d["F9"] == d["f9"]).all())
    d["ident_ok"] = all(f["EPOS"] + f["ENEG"] + f["EZERO"] + f["ENONE"] == 12 for f in fs)
    return d


def wshare(z, w):
    return float((w * z).sum() / w.sum())


def reweight_to(src_f, src_z, ref_f):
    """weights for src so its distribution of feature f equals ref's; values absent in ref get weight 0 (counted)."""
    w = np.ones(len(src_f))
    n_s, n_r = len(src_f), len(ref_f)
    for v in set(src_f.tolist()):
        m = src_f == v
        pr = float((ref_f == v).sum()) / n_r
        ps = float(m.sum()) / n_s
        if pr == 0:
            MISSING[0] += 1
        w[m] = pr / ps
    return w


def target(d, idx):
    m = d["f4"][idx] >= 50
    return idx[m]


def call_e(pt, c):
    if pt >= 0.50 and c[0] > 0.25:
        return "EXPLAINS"
    return "PARTIAL" if pt > 0.25 else "NO"


def compute(d, i71, iot):
    t1, to = target(d, i71), target(d, iot)
    z1 = (d["F6"][t1] == 0).astype(float)
    zo = (d["F6"][to] == 0).astype(float)
    p1, po = float(z1.mean()), float(zo.mean())
    gap = p1 - po
    res = dict(p1=p1, po=po, gap=gap, n1=len(t1), no=len(to))
    for f in FEATS:
        wf = reweight_to(d[f][t1], z1, d[f][to])
        wr = reweight_to(d[f][to], zo, d[f][t1])
        res["fwd_" + f] = (p1 - wshare(z1, wf)) / gap if gap != 0 else float("nan")
        res["rev_" + f] = (wshare(zo, wr) - po) / gap if gap != 0 else float("nan")
        res["m1_" + f] = float(d[f][t1].mean())
        res["mo_" + f] = float(d[f][to].mean())
    return res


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
    P = {s: add_feats(prep(tri[s], s)) for s in tri}
    nt = {s: len(tri[s]) for s in tri}
    ok_dyn = all(dd[0] == int(r["n_attractors"]) and abs(dd[1] - float(r["basin_entropy"])) < 5e-7 and dd[0] - dd[3] == dd[2]
                 for s in P for dd, r in zip(P[s]["dyn"], P[s]["rows"]))
    ok_f = all(P[s]["f9_ok"] and P[s]["ident_ok"] for s in P)
    print(f"counts: seed71 {nt[71]}, seed89 {nt[89]}, seed107 {nt[107]} triadic forms; attractor count and basin entropy "
          f"recomputed from spec equal the CSV for all {sum(nt.values())}; count - cycles = fixed points; pair-feature F9 equals the F9 of #1461-#1499 "
          f"and signed edge counts sum to 12: {'PASS' if ok_dyn and ok_f else 'FAIL'}")
    if bad or not ok_dyn or not ok_f or (nt[71], nt[89], nt[107]) != (877, 2110, 1800):
        raise SystemExit("CONTROL FAILED")
    d = concat([P[71], P[89], P[107]])
    for k in ("F9", "PP", "MM", "SAME", "EPOS", "ENEG", "EZERO", "ENONE", "JOINT"):
        d[k] = np.concatenate([P[s][k] for s in (71, 89, 107)])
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
    u71 = units[71]
    uot = np.concatenate([units[89], units[107]])
    z71, zot = int((d["F6"][u71] == 0).sum()), int((d["F6"][uot] == 0).sum())
    ok_s = ([ns[s] for s in (71, 89, 107)] == [671, 1840, 1566] and [round(bs[s], 4) for s in (71, 89, 107)] == [-0.1436, -0.0457, -0.0112]
            and (z71, zot) == (214, 997))
    print(f"control #1494/#1497/#1499: seed units {[ns[s] for s in (71, 89, 107)]}, rho(F4,F6) {[round(bs[s], 4) for s in (71, 89, 107)]}, "
          f"F6=0 counts {z71} / {zot}: {'PASS' if ok_s else 'FAIL'}")
    if not ok_s:
        raise SystemExit("CONTROL FAILED")
    o = compute(d, u71, uot)
    rng = np.random.default_rng(BOOT_SEED)
    recs = []
    for _ in range(N_BOOT):
        r71 = u71[rng.integers(0, len(u71), len(u71))]
        r89 = units[89][rng.integers(0, len(units[89]), len(units[89]))]
        r107 = units[107][rng.integers(0, len(units[107]), len(units[107]))]
        recs.append(compute(d, r71, np.concatenate([r89, r107])))
    ci = lambda key: pct([r[key] for r in recs])
    print(f"target set F4 >= 6.25: seed 71 {o['n1']} forms, others {o['no']} forms; share F6=0: seed 71 {o['p1']:.4f}, others {o['po']:.4f}; "
          f"Gap_hi = seed 71 - others = {fmt(o['gap'], ci('gap'))}")
    # descriptive feature means
    for f in FEATS:
        if f == "JOINT":
            continue
        dm = [r["m1_" + f] - r["mo_" + f] for r in recs]
        print(f"(1) mean {f} on the target set: seed 71 {o['m1_' + f]:.4f}, others {o['mo_' + f]:.4f}; seed 71 - others = {fmt(o['m1_' + f] - o['mo_' + f], pct(dm))}")
    t1, to = target(d, u71), target(d, uot)
    for f in ("F9", "SAME", "ENEG"):
        vals = sorted(set(d[f][t1].tolist()) | set(d[f][to].tolist()))
        parts = []
        for v in vals:
            a, b = t1[d[f][t1] == v], to[d[f][to] == v]
            if len(a) >= 20 and len(b) >= 20:
                parts.append(f"{f}={v}: {float((d['F6'][a] == 0).mean()):.3f} (n {len(a)}) vs {float((d['F6'][b] == 0).mean()):.3f} (n {len(b)})")
        print(f"    share F6=0 by {f} value, seed 71 vs others: " + "; ".join(parts))
    # counterfactuals
    calls = {}
    for f in FEATS:
        cf, cr = ci("fwd_" + f), ci("rev_" + f)
        calls[f] = (call_e(o["fwd_" + f], cf), call_e(o["rev_" + f], cr))
        print(f"(2/3) feature {f}: forward explained share {fmt(o['fwd_' + f], cf)} -> {calls[f][0]}; reverse explained share {fmt(o['rev_' + f], cr)} -> {calls[f][1]}")
    print(f"    feature values present in one target set but not the other (weight 0), observed + bootstrap: {MISSING[0]}")
    # held-fixed check
    best = max(FEATS, key=lambda f: o["fwd_" + f])
    def held(i71, iot, f):
        a, b = target(d, i71), target(d, iot)
        num = den = 0.0
        for v in sorted(set(d[f][a].tolist()) | set(d[f][b].tolist())):
            xa, xb = a[d[f][a] == v], b[d[f][b] == v]
            if len(xa) >= 20 and len(xb) >= 20:
                wgt = len(xa) + len(xb)
                num += wgt * (float((d["F6"][xa] == 0).mean()) - float((d["F6"][xb] == 0).mean()))
                den += wgt
        return num / den if den else float("nan")
    hv = held(u71, uot, best)
    rng = np.random.default_rng(BOOT_SEED)
    hb = []
    for _ in range(N_BOOT):
        r71 = u71[rng.integers(0, len(u71), len(u71))]
        r89 = units[89][rng.integers(0, len(units[89]), len(units[89]))]
        r107 = units[107][rng.integers(0, len(units[107]), len(units[107]))]
        hb.append(held(r71, np.concatenate([r89, r107]), best))
    hci = pct(hb)
    print(f"(4) held-fixed check on feature {best} (largest forward explained share): pooled F6=0 share difference seed 71 - others within feature values = {fmt(hv, hci)}")
    single = ("F9", "PP", "MM", "SAME", "EPOS", "ENEG", "EZERO")
    hs = [("H1 Gap_hi positive with lower bound > 0", o["gap"] > 0 and ci("gap")[0] > 0),
          ("H2 no single feature EXPLAINS forward", not any(calls[f][0] == "EXPLAINS" for f in single)),
          ("H3 joint (F9, SAME) not EXPLAINS forward", calls["JOINT"][0] != "EXPLAINS"),
          ("H4 F9 forward explained share > 0", o["fwd_F9"] > 0),
          ("H5 ENEG forward explained share > 0", o["fwd_ENEG"] > 0),
          ("H6 forward and reverse explained shares have the same sign for every feature", all(np.sign(o["fwd_" + f]) == np.sign(o["rev_" + f]) for f in FEATS)),
          ("H7 mean F9 difference excludes 0", not (pct([r["m1_F9"] - r["mo_F9"] for r in recs])[0] <= 0 <= pct([r["m1_F9"] - r["mo_F9"] for r in recs])[1])),
          ("H8 held-fixed difference positive with lower bound > 0", hv > 0 and hci[0] > 0)]
    for i, (t, v) in enumerate(hs, 1):
        print(f"H{i}: {'TRUE' if v else 'FALSE'} ({t[t.index(' ') + 1:]})")
    print("summary: " + "; ".join(f"{f} fwd {calls[f][0]} rev {calls[f][1]}" for f in FEATS)
          + f"; {sum(v for _, v in hs)}/{len(hs)} hypotheses true")


if __name__ == "__main__":
    main()
