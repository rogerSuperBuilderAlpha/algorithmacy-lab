"""ergodic_n4_seed71_no_fixed_points: the no-fixed-point (F6 = 0) forms in seed 71 - is its rho(F4, F6) gap explained by more F6 = 0 forms at high F4, or by a different F4 profile?

python org_frontier/studies/ergodic_n4_seed71_no_fixed_points/study.py --quick   # gate + spot rows + controls + all tests (no new scoring)
Tests, counterfactuals, bootstrap, call rules and hypotheses were fixed in hypotheses.md (commit 4aff2c38 on this branch) before this file existed.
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




FALLBACK = [0]


def wpearson(rx, ry, w):
    W = w.sum()
    xb, yb = (w * rx).sum() / W, (w * ry).sum() / W
    return float((w * (rx - xb) * (ry - yb)).sum() / math.sqrt((w * (rx - xb) ** 2).sum() * (w * (ry - yb) ** 2).sum()))


def unit(d, idx):
    f4, f6 = d["f4"][idx], d["F6"][idx]
    return dict(f4=f4, f6=f6, z=(f6 == 0), rx=rankdata(f4), ry=rankdata(f6), lv=sorted(set(f4.tolist())))


def shares0(u):
    out = {}
    for k in u["lv"]:
        m = u["f4"] == k
        out[k] = float(u["z"][m].mean())
    return out


def profile(u, z):
    m = u["z"] if z else ~u["z"]
    n = int(m.sum())
    return {k: float(((u["f4"] == k) & m).sum() / n) for k in u["lv"]} if n else {}


def reweight(src, ref, mode):
    """weights for src toward ref. mode: C1 prevalence within level; C2 profile of F6=0 forms; C3 profile of F6>0 forms; C4 all."""
    w = np.ones(len(src["f4"]))
    p_src, p_ref = shares0(src), shares0(ref)
    q0s, q0r = profile(src, True), profile(ref, True)
    q1s, q1r = profile(src, False), profile(ref, False)
    for k in src["lv"]:
        m = src["f4"] == k
        for z, do_prev, prof_s, prof_r in ((True, True, q0s, q0r), (False, True, q1s, q1r)):
            sel = m & (src["z"] == z)
            if not sel.any():
                continue
            f = 1.0
            if mode in ("C1", "C4"):
                ps, pr = p_src.get(k), p_ref.get(k)
                if z is False:
                    ps, pr = (1 - ps if ps is not None else None), (1 - pr if pr is not None else None)
                if ps and pr is not None and ps > 0:
                    f *= pr / ps
                else:
                    FALLBACK[0] += 1
            if mode in (("C2", "C4") if z else ("C3", "C4")):
                a, b = prof_s.get(k, 0.0), prof_r.get(k, 0.0)
                if a > 0:
                    f *= b / a
                else:
                    FALLBACK[0] += 1
            w[sel] = f
    return w


def level_contrib(u):
    rx, ry = u["rx"] - u["rx"].mean(), u["ry"] - u["ry"].mean()
    den = math.sqrt(float((rx * rx).sum() * (ry * ry).sum()))
    out = {}
    for k in u["lv"]:
        m = u["f4"] == k
        out[k] = (float((rx[m & u["z"]] * ry[m & u["z"]]).sum() / den), float((rx[m & ~u["z"]] * ry[m & ~u["z"]]).sum() / den))
    return out


def call_e(pt, c):
    if pt >= 0.50 and c[0] > 0.25:
        return "EXPLAINS"
    return "PARTIAL" if pt > 0.25 else "NO"


def analyze_units(u71, uot):
    b1, bo = rho(u71["f4"], u71["f6"]), rho(uot["f4"], uot["f6"])
    G = bo - b1
    res = dict(b1=b1, bo=bo, G=G)
    base_w = wpearson(u71["rx"], u71["ry"], np.ones(len(u71["f4"])))
    for mode in ("C1", "C2", "C3", "C4"):
        bc = wpearson(u71["rx"], u71["ry"], reweight(u71, uot, mode))
        res[mode] = bc
        res["E" + mode[1]] = (bc - base_w) / G if G != 0 else float("nan")
    res["base_w"] = base_w
    res["p0_71"], res["p0_ot"] = float(u71["z"].mean()), float(uot["z"].mean())
    res["m0_71"] = float(u71["f4"][u71["z"]].mean() / 8)
    res["m0_ot"] = float(uot["f4"][uot["z"]].mean() / 8)
    res["m1_71"] = float(u71["f4"][~u71["z"]].mean() / 8)
    res["m1_ot"] = float(uot["f4"][~uot["z"]].mean() / 8)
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
    u71i = units[71]
    uoti = np.concatenate([units[89], units[107]])
    z71, zot = int((d["F6"][u71i] == 0).sum()), int((d["F6"][uoti] == 0).sum())
    u71, uot = unit(d, u71i), unit(d, uoti)
    o = analyze_units(u71, uot)
    ok_s = ([ns[s] for s in (71, 89, 107)] == [671, 1840, 1566] and [round(bs[s], 4) for s in (71, 89, 107)] == [-0.1436, -0.0457, -0.0112]
            and round(o["bo"], 4) == -0.0296 and round(o["G"], 4) == 0.1141 and (z71, zot) == (214, 997))
    print(f"control #1494/#1497: seed units {[ns[s] for s in (71, 89, 107)]}, rho(F4,F6) {[round(bs[s], 4) for s in (71, 89, 107)]}, "
          f"others {o['bo']:+.4f}, G {o['G']:+.4f}, F6=0 counts {z71} / {zot}: {'PASS' if ok_s else 'FAIL'}")
    if not ok_s:
        raise SystemExit("CONTROL FAILED")
    ok_w = abs(o["base_w"] - o["b1"]) < 1e-12
    print(f"weighted Spearman with equal weights equals the plain Spearman for seed 71: {'PASS' if ok_w else 'FAIL'}")
    if not ok_w:
        raise SystemExit("WEIGHT CHECK FAILED")
    rng = np.random.default_rng(BOOT_SEED)
    recs = []
    for _ in range(N_BOOT):
        r71 = u71i[rng.integers(0, len(u71i), len(u71i))]
        r89 = units[89][rng.integers(0, len(units[89]), len(units[89]))]
        r107 = units[107][rng.integers(0, len(units[107]), len(units[107]))]
        recs.append((analyze_units(unit(d, r71), unit(d, np.concatenate([r89, r107]))), r71, np.concatenate([r89, r107])))
    ci = lambda key: pct([r[0][key] for r in recs])
    print(f"seed 71 rho(F4,F6) = {fmt(o['b1'], ci('b1'))}; others ({len(uoti)} forms) = {fmt(o['bo'], ci('bo'))}; G = others - seed 71 = {fmt(o['G'], ci('G'))}")
    # 1. shares of F6 = 0
    dp0 = [r[0]["p0_71"] - r[0]["p0_ot"] for r in recs]
    print(f"(1) share of F6 = 0 forms: seed 71 {o['p0_71']:.4f}, others {o['p0_ot']:.4f}; seed 71 - others = {fmt(o['p0_71'] - o['p0_ot'], pct(dp0))}")
    s71, sot = shares0(u71), shares0(uot)
    lvl_diff = {}
    for k in u71["lv"]:
        dd = []
        for rr, a, b in recs:
            ua, ub = unit(d, a), unit(d, b)
            pa, pb = shares0(ua), shares0(ub)
            dd.append(pa.get(k, np.nan) - pb.get(k, np.nan))
        lvl_diff[k] = s71[k] - sot.get(k, float("nan"))
        n1, no = int((u71["f4"] == k).sum()), int((uot["f4"] == k).sum())
        print(f"    F4={k / 8:.2f}: n seed71 {n1}, n others {no}; share F6=0 seed71 {s71[k]:.4f}, others {sot.get(k, float('nan')):.4f}; "
              f"diff {fmt(lvl_diff[k], pct(dd))}")
    # 2. profiles
    for nm, a, b in (("F6 = 0", "m0_71", "m0_ot"), ("F6 > 0", "m1_71", "m1_ot")):
        print(f"(2) mean F4 of the {nm} forms: seed 71 {o[a]:.4f}, others {o[b]:.4f}; seed 71 - others = {fmt(o[a] - o[b], pct([r[0][a] - r[0][b] for r in recs]))}")
    # 3. counterfactuals
    calls = {}
    names = {"C1": "prevalence within level", "C2": "F4 profile of the F6 = 0 forms", "C3": "F4 profile of the F6 > 0 forms", "C4": "all three"}
    for mode in ("C1", "C2", "C3", "C4"):
        e = "E" + mode[1]
        calls[mode] = call_e(o[e], ci(e))
        print(f"(3) {mode} {names[mode]}: seed 71 rho reweighted = {fmt(o[mode], ci(mode))}; explained share of G = {fmt(o[e], ci(e))} -> {calls[mode]}")
    print(f"    counterfactual fallbacks (a level/group missing in a unit, weight left at 1): {FALLBACK[0]} (observed + bootstrap)")
    # 4. exact level decomposition
    L1, Lo = level_contrib(u71), level_contrib(uot)
    sum1 = sum(a + b for a, b in L1.values())
    sumo = sum(a + b for a, b in Lo.values())
    ok_L = abs(sum1 - o["b1"]) < 1e-12 and abs(sumo - o["bo"]) < 1e-12
    print(f"(4) exact level decomposition: sum of level contributions = rho: seed 71 {sum1:+.6f} vs {o['b1']:+.6f}, others {sumo:+.6f} vs {o['bo']:+.6f}: {'PASS' if ok_L else 'FAIL'}")
    if not ok_L:
        raise SystemExit("LEVEL DECOMPOSITION FAILED")
    z_part = sum(Lo.get(k, (0, 0))[0] - L1[k][0] for k in u71["lv"])
    p_part = sum(Lo.get(k, (0, 0))[1] - L1[k][1] for k in u71["lv"])
    diffs = {}
    for k in u71["lv"]:
        a1, b1_ = L1[k]
        ao, bo_ = Lo.get(k, (0.0, 0.0))
        diffs[k] = (ao + bo_) - (a1 + b1_)
        print(f"    F4={k / 8:.2f}: seed 71 L {a1 + b1_:+.4f} (F6=0 part {a1:+.4f}, F6>0 part {b1_:+.4f}); others L {ao + bo_:+.4f} "
              f"(F6=0 part {ao:+.4f}, F6>0 part {bo_:+.4f}); others - seed 71 {diffs[k]:+.4f}")
    klead = max(diffs, key=lambda k: abs(diffs[k]))
    zshare = z_part / o["G"]
    print(f"    others - seed 71 summed over levels: F6=0 part {z_part:+.4f} (share of G {zshare:+.4f}); F6>0 part {p_part:+.4f} (share {p_part / o['G']:+.4f}); "
          f"leading level by |difference| F4={klead / 8:.2f} ({diffs[klead]:+.4f})")
    top2 = [k for k in u71["lv"]][-2:]
    hs = [("H1 overall share of F6=0 higher in seed 71, lower bound > 0", pct(dp0)[0] > 0),
          ("H2 share of F6=0 higher in seed 71 at the two highest levels", all(lvl_diff[k] > 0 for k in top2)),
          ("H3 C1 EXPLAINS", calls["C1"] == "EXPLAINS"),
          ("H4 C2 not EXPLAINS", calls["C2"] != "EXPLAINS"),
          ("H5 C4 explained share >= 0.50", o["E4"] >= 0.50),
          ("H6 mean F4 of F6=0 forms higher in seed 71", o["m0_71"] > o["m0_ot"]),
          ("H7 F6=0 part of level contributions >= half of G", zshare >= 0.50),
          ("H8 G positive with lower bound > 0", o["G"] > 0 and ci("G")[0] > 0)]
    for i, (t, v) in enumerate(hs, 1):
        print(f"H{i}: {'TRUE' if v else 'FALSE'} ({t[t.index(' ') + 1:]})")
    print(f"summary: C1 {calls['C1']}; C2 {calls['C2']}; C3 {calls['C3']}; C4 {calls['C4']}; {sum(v for _, v in hs)}/{len(hs)} hypotheses true; "
          f"prediction (all eight true) matched on {sum(v for _, v in hs)}/{len(hs)}")


if __name__ == "__main__":
    main()
