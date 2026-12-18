"""ergodic_n4_f4_level_heterogeneity: what separates F4 levels where Phi tracks fixed points from levels where it does not.

python org_frontier/studies/ergodic_n4_f4_level_heterogeneity/study.py --quick   # gate + spot rows + controls + all tests (no new scoring)
Units, moderators M1-M6, tests and call rules were fixed in hypotheses.md (commit 2baef2b7 on this branch) before this file existed.
results/seed71_stream.csv and seed89_stream.csv are copied unchanged from #1469; results/seed107_stream.csv from #1471.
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
MODS = ("M1", "M2", "M3", "M4", "M5", "M6")
MOD_NAMES = {"M1": "SD of phi", "M2": "cycle share", "M3": "F9 share", "M4": "mean third-largest node sensitivity",
             "M5": "SD of F6", "M6": "F4 level"}
PRED = {"M1": +1, "M2": -1, "M3": +1, "M4": +1, "M5": +1, "M6": -1}
# #1469 controls (OLD, 3 dp): F4 level -> (n, rho)
OLD_CTRL = {4.75: (31, -0.018), 5.00: (108, 0.147), 5.25: (204, -0.064), 5.50: (260, 0.181), 5.75: (344, 0.055),
            6.00: (364, 0.130), 6.25: (347, 0.132), 6.50: (313, -0.003), 6.75: (266, 0.098), 7.00: (191, 0.037),
            7.25: (82, 0.039), 7.50: (73, -0.076), 7.75: (46, 0.004)}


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
    """F4 net sensitivity (as the integer 8*F4), F9 n_negative_mutual_pairs and the sorted node sensitivities (8*s_j)."""
    sens8, edge, s8 = 0, {}, []
    for j, t in enumerate(spec):
        f = [(t >> x) & 1 for x in range(8)]
        c = sum(f[x] != f[x ^ (1 << i)] for x in range(8) for i in range(3))
        sens8 += c
        s8.append(c)
        o = [i for i in range(4) if i != j]
        for k in range(3):
            d = {f[x | (1 << k)] - f[x] for x in range(8) if not (x >> k) & 1}
            edge[(j, o[k])] = None if d == {0} else 1 if d <= {0, 1} else -1 if d <= {0, -1} else 0
    f9 = 0
    for i in range(4):
        for j in range(i + 1, 4):
            a, b = edge[(i, j)], edge[(j, i)]
            f9 += a is not None and b is not None and a != 0 and b != 0 and a * b == -1
    return sens8, int(f9), sorted(s8, reverse=True)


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


def segments(lab):
    order = np.argsort(lab, kind="stable")
    ls = lab[order]
    return order, np.split(np.arange(len(ls)), np.flatnonzero(np.diff(ls)) + 1)


def pooled(x, y, lab):
    """pooled within-stratum rho on within-stratum centred ranks (#1466-#1470)."""
    order, segs = segments(lab)
    xs, ys = x[order], y[order]
    cx, cy = [], []
    for s in segs:
        rx, ry = rankdata(xs[s]), rankdata(ys[s])
        cx.append(rx - rx.mean())
        cy.append(ry - ry.mean())
    return pearson(np.concatenate(cx), np.concatenate(cy))


def prep(rows, seed):
    specs = [tuple(map(int, r["spec"].split("-"))) for r in rows]
    dyn = [dynamics(s) for s in specs]
    ff = [f4_f9(s) for s in specs]
    return dict(rows=rows, dyn=dyn, phi=np.array([float(r["phi"]) for r in rows]),
                F6=np.array([d[2] for d in dyn], float), C1=np.array([d[3] for d in dyn], float),
                f4=np.array([a for a, _, _ in ff]), f9=np.array([b for _, b, _ in ff]),
                third8=np.array([v[2] for _, _, v in ff], float), seed=np.full(len(rows), seed),
                sum_ok=all(a == sum(v) for a, _, v in ff))


def concat(parts):
    out = {k: np.concatenate([p[k] for p in parts]) for k in ("phi", "F6", "C1", "f4", "f9", "third8", "seed")}
    out["dyn"] = [d for p in parts for d in p["dyn"]]
    out["rows"] = [r for p in parts for r in p["rows"]]
    return out


def common_units(d, idx):
    """#1469/#1471 rule inside one sample: (F4,F9) cells with >= 30 forms -> common set -> F4 levels with >= 30 forms of it."""
    f4, f9 = d["f4"][idx], d["f9"][idx]
    joint = f4 * 10 + f9
    cj = collections.Counter(joint.tolist())
    common = np.isin(joint, [k for k, v in cj.items() if v >= MIN_N])
    cc = collections.Counter(f4[common].tolist())
    keep = sorted(k for k, v in cc.items() if v >= MIN_N)
    units = [idx[common & (f4 == k)] for k in keep]
    return units, [k / 8 for k in keep], int(common.sum()), sum(1 for v in cj.values() if v >= MIN_N)


def seed_units(d):
    units, labs, seeds = [], [], []
    for s in (71, 89, 107):
        sidx = np.flatnonzero(d["seed"] == s)
        cnt = collections.Counter(d["f4"][sidx].tolist())
        for k in sorted(k for k, v in cnt.items() if v >= MIN_N):
            units.append(sidx[d["f4"][sidx] == k])
            labs.append(k / 8)
            seeds.append(s)
    return units, labs, seeds


def ustats(d, idx):
    """(rho_u, n_u, [M1..M6]) for the forms idx; rho_u is nan when Phi or F6 is constant in the unit."""
    x, y = d["phi"][idx], d["F6"][idx]
    r = float("nan") if (np.ptp(x) == 0 or np.ptp(y) == 0) else rho(x, y)
    m = [float(x.std()), float((d["C1"][idx] > 0).mean()), float((d["f9"][idx] > 0).mean()),
         float(d["third8"][idx].mean() / 8), float(y.std()), float(d["f4"][idx[0]] / 8)]
    return r, len(idx), m


def wls_slope(z, w, x):
    ok = ~(np.isnan(z) | np.isnan(x))
    z, w, x = z[ok], w[ok], x[ok]
    if len(z) < 3:
        return float("nan")
    xb, zb = (w * x).sum() / w.sum(), (w * z).sum() / w.sum()
    den = (w * (x - xb) ** 2).sum()
    return float((w * (x - xb) * (z - zb)).sum() / den) if den > 0 else float("nan")


def zw(rhos, ns):
    r = np.array(rhos, float)
    return np.arctanh(np.clip(r, -0.999999, 0.999999)), (np.array(ns, float) - 3) / 1.06


def cochran(rhos, ns):
    ok = ~np.isnan(rhos)
    z, w = zw(np.array(rhos)[ok], np.array(ns)[ok])
    zb = (w * z).sum() / w.sum()
    q = float((w * (z - zb) ** 2).sum())
    df = len(z) - 1
    c = w.sum() - (w ** 2).sum() / w.sum()
    return dict(q=q, df=df, p=float(chi2.sf(q, df)) if df > 0 else float("nan"),
                i2=max(0.0, (q - df) / q) if q > 0 else 0.0, tau2=max(0.0, (q - df) / c), k=len(z))


def meta(rhos, ns, mods, sample, scale, centre):
    """slopes (pooled / sample A / sample B) per moderator; sample is an array of 0/1 (OLD=0, FRESH=1)."""
    z, w = zw(rhos, ns)
    out = {}
    for j, k in enumerate(MODS):
        x = (np.array([m[j] for m in mods]) - centre[j]) / scale[j]
        out[k] = (wls_slope(z, w, x), wls_slope(z[sample == 0], w[sample == 0], x[sample == 0]),
                  wls_slope(z[sample == 1], w[sample == 1], x[sample == 1]))
    ok = ~np.isnan(z)
    zb = lambda s: float((w[ok & s] * z[ok & s]).sum() / w[ok & s].sum()) if (ok & s).any() else float("nan")
    out["diff"] = zb(sample == 1) - zb(sample == 0)
    return out


def boot_meta(d, units, sample, seed=BOOT_SEED):
    obs = [ustats(d, u) for u in units]
    rhos, ns = np.array([o[0] for o in obs]), [o[1] for o in obs]
    mods = [o[2] for o in obs]
    arr = np.array(mods)
    centre, scale = arr.mean(0), arr.std(0, ddof=1)
    scale = np.where(scale > 0, scale, 1.0)
    o = meta(rhos, ns, mods, sample, scale, centre)
    rng = np.random.default_rng(seed)
    bs = []
    for _ in range(N_BOOT):
        st = [ustats(d, u[rng.integers(0, len(u), len(u))]) for u in units]
        bs.append(meta(np.array([s[0] for s in st]), ns, [s[2] for s in st], sample, scale, centre))
    ci = {k: [pct([b[k][i] for b in bs]) for i in range(3)] for k in MODS}
    ci["diff"] = pct([b["diff"] for b in bs])
    return obs, o, ci, scale


def call_mod(k, o, ci):
    sg = PRED[k]
    b, a, f = o[k]
    lo, hi = ci[k][0]
    if lo > 0 or hi < 0:
        if b * sg <= 0:
            return "OPPOSITE"
        return "SUPPORTED" if (a * sg > 0 and f * sg > 0) else "SPLIT"
    return "NOT_SUPPORTED"


def fmt(v, c):
    return f"{v:+.4f} [{c[0]:+.4f}, {c[1]:+.4f}]"


def perm_check(d, units, rhos):
    rng = np.random.default_rng(BOOT_SEED)
    ok = [i for i, r in enumerate(rhos) if not math.isnan(r)]
    rx = [rankdata(d["phi"][units[i]]) for i in ok]
    ry = [rankdata(d["F6"][units[i]]) for i in ok]
    ry = [v - v.mean() for v in ry]
    nrm = [math.sqrt(float((v * v).sum())) for v in ry]
    obs = float(np.std(np.array(rhos)[ok], ddof=1))
    cnt, null = 0, []
    for _ in range(N_PERM):
        rr = []
        for a, b, n in zip(rx, ry, nrm):
            p = rng.permutation(a)
            p = p - p.mean()
            rr.append(float((p * b).sum() / (math.sqrt(float((p * p).sum())) * n)))
        s = float(np.std(rr, ddof=1))
        null.append(s)
        cnt += s >= obs
    return obs, (1 + cnt) / (N_PERM + 1), float(np.mean(null))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.parse_args()
    gate()
    r71, r89, r107 = load(S71), load(S89), load(S107)
    tri = lambda rows: [r for r in rows if float(r["phi"]) > EPS]
    t71, t89, t107 = tri(r71), tri(r89), tri(r107)
    bad = 0
    for r in (t71[0], t89[0], t107[0]):
        spec = tuple(map(int, r["spec"].split("-")))
        bad += any(str(v) != r[k] for k, v in measure(spec).items())
    print(f"quick recompute: {3 - bad}/3 rows match (first triadic row of seed 71, seed 89, seed 107)")
    p71, p89, p107 = prep(t71, 71), prep(t89, 89), prep(t107, 107)
    ok_dyn = all(dd[0] == int(r["n_attractors"]) and abs(dd[1] - float(r["basin_entropy"])) < 5e-7 and dd[0] - dd[3] == dd[2]
                 for p in (p71, p89, p107) for dd, r in zip(p["dyn"], p["rows"]))
    ok_sum = p71["sum_ok"] and p89["sum_ok"] and p107["sum_ok"]
    print(f"counts: seed71 {len(t71)}, seed89 {len(t89)}, seed107 {len(t107)} triadic forms; attractor count and basin entropy "
          f"recomputed from spec equal the CSV for all {len(t71) + len(t89) + len(t107)}; count - cycles = fixed points; "
          f"sorted node sensitivities sum to 8*F4: {'PASS' if ok_dyn and ok_sum else 'FAIL'}")
    if bad or not ok_dyn or not ok_sum or (len(t71), len(t89), len(t107)) != (877, 2110, 1800):
        raise SystemExit("CONTROL FAILED")
    old, fresh = concat([p71, p89]), p107
    d = concat([old, fresh])
    n_old = len(old["phi"])
    sample_of_form = np.r_[np.zeros(n_old, int), np.ones(len(fresh["phi"]), int)]
    uo, lo_, nco, cells_o = common_units(d, np.flatnonzero(sample_of_form == 0))
    uf, lf_, ncf, cells_f = common_units(d, np.flatnonzero(sample_of_form == 1))
    units = uo + uf
    labels = lo_ + lf_
    sample = np.r_[np.zeros(len(uo), int), np.ones(len(uf), int)]
    obs = [ustats(d, u) for u in units]
    rhos, ns = np.array([o[0] for o in obs]), [o[1] for o in obs]
    # controls #1469 (old) and #1471 (fresh)
    got = {lab: (n, round(r, 3) + 0.0) for lab, (r, n, _) in zip(lo_, obs[:len(uo)])}
    ok1469 = got == {k: (n, r + 0.0) for k, (n, r) in OLD_CTRL.items()} and nco == 2629
    qo = cochran(rhos[:len(uo)], ns[:len(uo)])
    xo = np.concatenate([u for u in uo])
    lab_o = np.concatenate([np.full(len(u), i) for i, u in enumerate(uo)])
    none_o, st_o = rho(d["phi"][xo], d["F6"][xo]), pooled(d["phi"][xo], d["F6"][xo], lab_o)
    ok_q = abs(qo["q"] - 13.5235) < 5e-5 and abs(qo["p"] - 0.3322) < 5e-5 and round(none_o, 4) == 0.0406 and round(st_o, 4) == 0.0877
    print(f"control #1469 (OLD): common set {nco} forms, {len(uo)} F4 units with the #1469 sizes and rho_u (3 dp): "
          f"{'PASS' if ok1469 else 'FAIL'}; none {none_o:+.4f} F4-alone {st_o:+.4f} Cochran Q {qo['q']:.4f} df {qo['df']} "
          f"p {qo['p']:.4f}: {'PASS' if ok_q else 'FAIL'}")
    xf = np.concatenate([u for u in uf])
    lab_f = np.concatenate([np.full(len(u), i) for i, u in enumerate(uf)])
    none_f, st_f = rho(d["phi"][xf], d["F6"][xf]), pooled(d["phi"][xf], d["F6"][xf], lab_f)
    ok1471 = ncf == 1566 and len(uf) == 12 and round(none_f, 4) == 0.0701 and round(st_f, 4) == 0.0722
    print(f"control #1471 (FRESH): common set {ncf} forms, {len(uf)} F4 units; none {none_f:+.4f} F4-alone {st_f:+.4f}: "
          f"{'PASS' if ok1471 else 'FAIL'}")
    if not (ok1469 and ok_q and ok1471):
        raise SystemExit("CONTROL FAILED")
    dropped = int(np.isnan(rhos).sum())
    print(f"units: {len(units)} (OLD {len(uo)}, FRESH {len(uf)}), {sum(ns)} forms; units dropped for constant Φ or F6: {dropped}")
    for lab, s, o in zip(labels, sample, obs):
        print(f"  unit {'FRESH' if s else 'OLD  '} F4={lab:.2f} n={o[1]:3d} rho_u={o[0]:+.4f} sdphi={o[2][0]:.3f} cyc={o[2][1]:.3f} "
              f"f9={o[2][2]:.3f} third={o[2][3]:.3f} sdF6={o[2][4]:.3f}")
    # heterogeneity
    qa = cochran(rhos, ns)
    qf = cochran(rhos[len(uo):], ns[len(uo):])
    for nm, q in (("all", qa), ("OLD", qo), ("FRESH", qf)):
        print(f"heterogeneity {nm}: Cochran Q {q['q']:.4f} df {q['df']} p {q['p']:.4f}; I2 {q['i2']:.3f}; tau2 {q['tau2']:.5f}")
    sd_obs, p_perm, sd_null = perm_check(d, units, rhos)
    print(f"permutation check: across-unit SD of rho_u {sd_obs:.4f} vs shuffled mean {sd_null:.4f}; p {p_perm:.4f}")
    # meta-regression
    _, o, ci, scale = boot_meta(d, units, sample)
    calls = {}
    for j, k in enumerate(MODS):
        calls[k] = call_mod(k, o, ci)
        zz, ww = zw(rhos, ns)
        x = (np.array([m[2][j] for m in obs]) - np.array([m[2] for m in obs]).mean(0)[j]) / scale[j]
        b = o[k][0]
        okk = ~np.isnan(zz)
        xb, zb = (ww[okk] * x[okk]).sum() / ww[okk].sum(), (ww[okk] * zz[okk]).sum() / ww[okk].sum()
        res = zz[okk] - (zb + b * (x[okk] - xb))
        qres = float((ww[okk] * res ** 2).sum())
        dfr = int(okk.sum()) - 2
        r2 = 1 - qres / float((ww[okk] * (zz[okk] - zb) ** 2).sum())
        print(f"{k} {MOD_NAMES[k]} (predicted {'+' if PRED[k] > 0 else '-'}; across-unit SD {scale[j]:.4f}): pooled slope "
              f"{fmt(b, ci[k][0])}; OLD {fmt(o[k][1], ci[k][1])}; FRESH {fmt(o[k][2], ci[k][2])}; weighted R2 {r2:.3f}; "
              f"residual Q {qres:.4f} df {dfr} p {float(chi2.sf(qres, dfr)):.4f} -> {calls[k]}")
    print(f"sample difference: weighted mean z, FRESH - OLD = {fmt(o['diff'], ci['diff'])}")
    # secondary: seed-level units
    su, sl, ss = seed_units(d)
    ssample = np.array([0 if s != 107 else 1 for s in ss])
    sobs, so, sci, sscale = boot_meta(d, su, ssample)
    srhos, sns = np.array([x[0] for x in sobs]), [x[1] for x in sobs]
    sq = cochran(srhos, sns)
    print(f"secondary seed-level units: {len(su)} units (seed 71: {ss.count(71)}, seed 89: {ss.count(89)}, seed 107: {ss.count(107)}), "
          f"{sum(sns)} forms, {int(np.isnan(srhos).sum())} dropped; Cochran Q {sq['q']:.4f} df {sq['df']} p {sq['p']:.4f}")
    scalls = {}
    for k in MODS:
        scalls[k] = call_mod(k, so, sci)
        print(f"S {k} {MOD_NAMES[k]}: pooled slope {fmt(so[k][0], sci[k][0])}; seeds 71+89 {fmt(so[k][1], sci[k][1])}; "
              f"seed 107 {fmt(so[k][2], sci[k][2])} -> {scalls[k]}")
    sdir = [k for k in MODS if (sci[k][0][0] > 0 and PRED[k] > 0) or (sci[k][0][1] < 0 and PRED[k] < 0)]
    # hypotheses
    n_sup = sum(calls[k] == "SUPPORTED" for k in MODS[:5])
    hs = [("H1 Q over all pooled units p >= 0.05", qa["p"] >= 0.05),
          ("H2 permutation check p >= 0.05", p_perm >= 0.05)]
    hs += [(f"H{3 + i} {k} {MOD_NAMES[k]} SUPPORTED", calls[k] == "SUPPORTED") for i, k in enumerate(MODS)]
    hs += [("H9 fresh - old interval includes 0", ci["diff"][0] <= 0 <= ci["diff"][1]),
           ("H10 seed-level: no moderator excludes 0 in its predicted direction", not sdir),
           ("H11 fewer than two of M1-M5 SUPPORTED", n_sup < 2)]
    for i, (t, v) in enumerate(hs, 1):
        print(f"H{i}: {'TRUE' if v else 'FALSE'} ({t[t.index(' ') + 1:]})")
    pred = [True, True, False, False, False, False, False, False, True, True, True]  # as written in hypotheses.md
    hit = sum(v == p for (_, v), p in zip(hs, pred))
    print("summary: " + ", ".join(f"{k} {calls[k]}" for k in MODS)
          + f"; {sum(v for _, v in hs)}/{len(hs)} hypotheses true; prediction matched on {hit}/{len(hs)}")


if __name__ == "__main__":
    main()
