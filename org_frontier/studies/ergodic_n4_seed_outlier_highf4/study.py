"""ergodic_n4_seed_outlier_highf4: max-deviation calibration of the high-F4 F6 = 0 share, fixed and rebuilt units, stratified sensitivity.

python org_frontier/studies/ergodic_n4_seed_outlier_highf4/study.py --quick   # gate + spot rows + controls + all tests (no new scoring)
Tests, nulls and hypotheses were fixed in hypotheses.md (commit 8faa527a on this branch) before this file existed.
results/seed71_stream.csv and seed89_stream.csv are copied unchanged from #1469; seed107_stream.csv from #1471; seed131_stream.csv from #1477.
No form is scored here: the only PyPhi calls are the gate and a 4-row spot recompute. No node feature, function class, loop-sign or basin statistic is used.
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



LOW = 46  # F4 <= 5.75


def share0(d, idx):
    return float((d["F6"][idx] == 0).mean()) if len(idx) else float("nan")


def low_devs_share(d, groups):
    """groups: unit forms of three pseudo-seeds. Low-F4 sets; delta_s = q_s - q_rest."""
    lows = [g[d["f4"][g] <= LOW] for g in groups]
    qs = [share0(d, l) for l in lows]
    dl = []
    for s in range(3):
        rest = np.concatenate([l for t, l in enumerate(lows) if t != s])
        dl.append(qs[s] - share0(d, rest))
    return lows, qs, dl, max(abs(x) for x in dl)


def low_devs_rho(d, groups):
    lows = [g[d["f4"][g] <= LOW] for g in groups]
    bs = [b_of(d, l) for l in lows]
    dl = []
    for s in range(3):
        rest = np.concatenate([l for t, l in enumerate(lows) if t != s])
        dl.append(b_of(d, rest) - bs[s])
    return bs, dl, max(abs(x) for x in dl)


def deviations(d, groups):
    bs = [b_of(d, g) for g in groups]
    dl = []
    for s in range(len(groups)):
        rest = np.concatenate([g for t, g in enumerate(groups) if t != s])
        dl.append(b_of(d, rest) - bs[s])
    return bs, dl, max(abs(x) for x in dl)



HIGH = 50  # F4 >= 6.25


def high_devs_share(d, groups):
    """groups: unit forms of three pseudo-seeds. High-F4 sets; delta_s = q_s - q_rest."""
    hs = [g[d["f4"][g] >= HIGH] for g in groups]
    qs = [share0(d, h) for h in hs]
    dl = []
    for s in range(3):
        rest = np.concatenate([h for t, h in enumerate(hs) if t != s])
        dl.append(qs[s] - share0(d, rest))
    return hs, qs, dl, max(abs(x) for x in dl)


def high_devs_rho(d, groups):
    hs = [g[d["f4"][g] >= HIGH] for g in groups]
    bs = [b_of(d, h) for h in hs]
    dl = []
    for s in range(3):
        rest = np.concatenate([h for t, h in enumerate(hs) if t != s])
        dl.append(b_of(d, rest) - bs[s])
    return bs, dl, max(abs(x) for x in dl)

def build_units(d, parts):
    """unit rule of #1482-#1505 applied to pseudo-seeds: parts = [p1, p2, p3] triadic forms; OLD = p1 + p2, FRESH = p3."""
    units = []
    old = np.concatenate([parts[0], parts[1]])
    co, _, _ = common_set(d, old)
    cf, _, _ = common_set(d, parts[2])
    inset = {0: co, 1: co, 2: cf}
    for g in range(3):
        sidx = np.intersect1d(parts[g], inset[g])
        cnt_l = collections.Counter(d["f4"][sidx].tolist())
        units.append(sidx[np.isin(d["f4"][sidx], [k for k, v in cnt_l.items() if v >= MIN_N])])
    return units


def pval(sims, obs):
    sims = np.asarray(sims)
    c = int((sims >= obs - 1e-15).sum())
    return (1 + c) / (len(sims) + 1), c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.parse_args()
    gate()
    rows = {s: load(p) for s, p in ((71, S71), (89, S89), (107, S107), (131, S131))}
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
    specs = [r["spec"] for s in rows for r in rows[s]]
    nodup = len(specs) == len(set(specs))
    print(f"specs across the four seeds: {len(specs)} rows, duplicates {len(specs) - len(set(specs))}: {'PASS' if nodup else 'FAIL'}")
    if bad or not ok_dyn or not nodup or (nt[71], nt[89], nt[107], nt[131]) != (877, 2110, 1800, 993):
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
    bs = {s: b_of(d, units[s]) for s in units}
    ns = {s: len(units[s]) for s in units}
    u71, uot = units[71], np.concatenate([units[89], units[107]])
    z71, zot = int((d["F6"][u71] == 0).sum()), int((d["F6"][uot] == 0).sum())
    bo = b_of(d, uot)
    G = bo - bs[71]
    ok_s = ([ns[s] for s in (71, 89, 107)] == [671, 1840, 1566] and [round(bs[s], 4) for s in (71, 89, 107)] == [-0.1436, -0.0457, -0.0112]
            and round(bo, 4) == -0.0296 and round(G, 4) == 0.1141 and (z71, zot) == (214, 997))
    print(f"control #1494-#1505: seed units {[ns[s] for s in (71, 89, 107)]}, rho(F4,F6) {[round(bs[s], 4) for s in (71, 89, 107)]}, "
          f"others {bo:+.4f}, G {G:+.4f}, F6=0 counts {z71} / {zot}: {'PASS' if ok_s else 'FAIL'}")
    if not ok_s:
        raise SystemExit("CONTROL FAILED")
    # rebuilt-unit rule on the real seeds reproduces the real units
    tri_idx = [np.flatnonzero(d["seed"] == s) for s in (71, 89, 107)]
    ru = build_units(d, tri_idx)
    ok_ru = all(np.array_equal(np.sort(ru[i]), np.sort(units[s])) for i, s in enumerate((71, 89, 107)))
    print(f"control: unit rule rebuilt on the real triadic forms gives the real seed units {[len(u) for u in ru]}: {'PASS' if ok_ru else 'FAIL'}")
    if not ok_ru:
        raise SystemExit("CONTROL FAILED")

    pool = np.concatenate([units[71], units[89], units[107]])
    sizes = [ns[71], ns[89], ns[107]]
    obs_groups = [units[71], units[89], units[107]]
    SEEDS = (71, 89, 107)

    # ---------- control: #1505 null ----------
    obs_b, obs_dl, T_obs = deviations(d, obs_groups)
    lv_pool = d["f4"][pool]
    seed_of = np.concatenate([np.full(sizes[i], i) for i in range(3)])
    rng = np.random.default_rng(BOOT_SEED)
    p1505 = {}
    for nm in ("primary", "stratified"):
        Ts = []
        for _ in range(N_SIM):
            if nm == "primary":
                perm = rng.permutation(len(pool))
                groups = [pool[perm[:sizes[0]]], pool[perm[sizes[0]:sizes[0] + sizes[1]]], pool[perm[sizes[0] + sizes[1]:]]]
            else:
                assign = np.empty(len(pool), int)
                for k in np.unique(lv_pool):
                    ix = np.flatnonzero(lv_pool == k)
                    cnt = [int(((lv_pool == k) & (seed_of == g)).sum()) for g in range(3)]
                    pm = ix[rng.permutation(len(ix))]
                    assign[pm[:cnt[0]]] = 0
                    assign[pm[cnt[0]:cnt[0] + cnt[1]]] = 1
                    assign[pm[cnt[0] + cnt[1]:]] = 2
                groups = [pool[assign == g] for g in range(3)]
            Ts.append(deviations(d, groups)[2])
        p1505[nm] = pval(Ts, T_obs)[0]
    ok_1505 = (round(p1505["primary"], 4), round(p1505["stratified"], 4)) == (0.0074, 0.0056) and round(T_obs, 4) == 0.1141
    print("observed deviations delta_s = rho(rest) - rho(s): " + ", ".join(f"seed {s} {x:+.4f}" for s, x in zip(SEEDS, obs_dl)) + f"; T_obs = {T_obs:.4f}")
    print(f"control #1505: primary p_max {p1505['primary']:.4f}, stratified {p1505['stratified']:.4f} (expected 0.0074, 0.0056): {'PASS' if ok_1505 else 'FAIL'}")
    if not ok_1505:
        raise SystemExit("CONTROL FAILED")

    # ---------- control: #1507 low-F4 primary p (same generator sequence as #1507) ----------
    lows, qs_l, dl_low, T_low = low_devs_share(d, obs_groups)
    rng = np.random.default_rng(BOOT_SEED)
    Tl = []
    for _ in range(N_SIM):
        perm = rng.permutation(len(pool))
        groups = [pool[perm[:sizes[0]]], pool[perm[sizes[0]:sizes[0] + sizes[1]]], pool[perm[sizes[0] + sizes[1]:]]]
        Tl.append(low_devs_share(d, groups)[3])
    p_1507 = pval(Tl, T_low)[0]
    ok_1507 = round(p_1507, 4) == 0.0986
    print(f"control #1507: low-F4 primary p_low {p_1507:.4f} (expected 0.0986): {'PASS' if ok_1507 else 'FAIL'}")
    if not ok_1507:
        raise SystemExit("CONTROL FAILED")

    # ---------- high-F4 calibration, fixed units ----------
    highs, qs, dl_hi, T_high = high_devs_share(d, obs_groups)
    most = int(np.argmax([abs(x) for x in dl_hi]))
    t1n, ton = len(highs[0]), len(highs[1]) + len(highs[2])
    gap_hi = qs[0] - share0(d, np.concatenate([highs[1], highs[2]]))
    ok_1501 = (t1n, ton) == (320, 1746) and round(gap_hi, 4) == 0.0842
    print(f"control #1501: high-F4 sets seed 71 {t1n}, others {ton}; Gap_hi = seed 71 - others = {gap_hi:+.4f} (expected 320, 1746, +0.0842): {'PASS' if ok_1501 else 'FAIL'}")
    if not ok_1501:
        raise SystemExit("CONTROL FAILED")
    rng = np.random.default_rng(BOOT_SEED)
    bq = [[] for _ in range(3)]
    bd = [[] for _ in range(3)]
    for _ in range(N_BOOT):
        rs = [units[s][rng.integers(0, len(units[s]), len(units[s]))] for s in SEEDS]
        _, q_, d_, _ = high_devs_share(d, rs)
        for i in range(3):
            bq[i].append(q_[i])
            bd[i].append(d_[i])
    for i, sd in enumerate(SEEDS):
        rest = np.concatenate([highs[t] for t in range(3) if t != i])
        print(f"(1) seed {sd}: high-F4 set {len(highs[i])} forms; share F6=0 {fmt(qs[i], pct(bq[i]))}; rest {share0(d, rest):.4f}; "
              f"delta = seed - rest {fmt(dl_hi[i], pct(bd[i]))}")
    print(f"(1) T_high = {T_high:.4f}; largest |delta| seed {SEEDS[most]}")

    def fixed_split(nm, rng):
        if nm == "primary":
            perm = rng.permutation(len(pool))
            return [pool[perm[:sizes[0]]], pool[perm[sizes[0]:sizes[0] + sizes[1]]], pool[perm[sizes[0] + sizes[1]:]]]
        assign = np.empty(len(pool), int)
        for k in np.unique(lv_pool):
            ix = np.flatnonzero(lv_pool == k)
            cnt = [int(((lv_pool == k) & (seed_of == g)).sum()) for g in range(3)]
            pm = ix[rng.permutation(len(ix))]
            assign[pm[:cnt[0]]] = 0
            assign[pm[cnt[0]:cnt[0] + cnt[1]]] = 1
            assign[pm[cnt[0] + cnt[1]:]] = 2
        return [pool[assign == g] for g in range(3)]

    rng = np.random.default_rng(BOOT_SEED)
    res = {}
    for nm in ("primary", "stratified"):
        Ts, d1s, Tr = [], [], []
        for _ in range(N_SIM):
            groups = fixed_split(nm, rng)
            _, _, dl_, T_ = high_devs_share(d, groups)
            Ts.append(T_)
            d1s.append(dl_[0])
            Tr.append(high_devs_rho(d, groups)[2])
        p_hi, c_hi = pval(Ts, T_high)
        p_unc = (1 + int((np.abs(d1s) >= abs(dl_hi[0]) - 1e-15).sum())) / (N_SIM + 1)
        res[nm] = (p_hi, np.array(Tr))
        print(f"(fixed {nm}) high-F4 share calibration, {N_SIM} partitions: p_high = {p_hi:.4f} ({c_hi} of {N_SIM} with T >= T_high); "
              f"null T median {np.median(Ts):.4f}, 95th percentile {np.percentile(Ts, 95):.4f}; uncorrected p for the size-671 pseudo-seed = {p_unc:.4f}")
    p_prim, p_strat = res["primary"][0], res["stratified"][0]
    call_of = lambda p: "OUTLIER" if p < 0.05 else "NO_OUTLIER"
    print(f"(fixed) calls: primary {call_of(p_prim)}; stratified {call_of(p_strat)}; |p_primary - p_stratified| = {abs(p_prim - p_strat):.4f}")
    bs_r, dl_r, T_r = high_devs_rho(d, obs_groups)
    print("(secondary) rho(F4,F6) within high-F4 sets: " + ", ".join(f"seed {sd} {b:+.4f}" for sd, b in zip(SEEDS, bs_r))
          + "; deviations (rest - seed) " + ", ".join(f"{x:+.4f}" for x in dl_r) + f"; T = {T_r:.4f}")
    p_rho = {}
    for nm in ("primary", "stratified"):
        p_rho[nm] = pval(res[nm][1], T_r)[0]
        print(f"(secondary fixed {nm}) max-deviation p for rho(F4,F6) within high-F4 sets = {p_rho[nm]:.4f}")
    d131 = P[131]
    i131, _, _ = common_set(d131, np.arange(len(d131["phi"])))
    h131 = i131[d131["f4"][i131] >= HIGH]
    print(f"(1) seed 131 (descriptive): common set {len(i131)} forms, high-F4 set {len(h131)} forms, share F6=0 {share0(d131, h131):.4f}")

    # ---------- (3) rebuilt units ----------
    tri_sizes = [nt[71], nt[89], nt[107]]
    alltri = np.arange(len(d["phi"]))
    rng = np.random.default_rng(BOOT_SEED)
    Ts, skipped, unit_sizes, ext, Ths = [], 0, [], collections.Counter(), []
    for _ in range(N_SIM):
        perm = rng.permutation(len(alltri))
        parts = [alltri[perm[:tri_sizes[0]]], alltri[perm[tri_sizes[0]:tri_sizes[0] + tri_sizes[1]]], alltri[perm[tri_sizes[0] + tri_sizes[1]:]]]
        us = build_units(d, parts)
        if any(len(u) < 3 for u in us) or any(len(u[d["f4"][u] >= HIGH]) < 1 for u in us):
            skipped += 1
            continue
        unit_sizes.append([len(u) for u in us])
        _, _, dl_, T_ = high_devs_share(d, us)
        Ts.append(T_)
        ext[int(np.argmax([abs(x) for x in dl_]))] += 1
        Ths.append([len(u[d["f4"][u] >= HIGH]) for u in us])
    unit_sizes = np.array(unit_sizes)
    p_reb, c_reb = pval(Ts, T_high)
    print(f"(rebuilt) null, {N_SIM} splits of {len(alltri)} triadic forms into {tri_sizes}; skipped {skipped}; completed {len(Ts)}")
    print("(rebuilt) unit sizes: " + "; ".join(
        f"pseudo-seed {i + 1} (real {sizes[i]}) median {np.median(unit_sizes[:, i]):.0f}, min {unit_sizes[:, i].min()}, max {unit_sizes[:, i].max()}" for i in range(3)))
    print(f"(rebuilt) high-F4 share max-deviation: T_high {T_high:.4f}; p_rebuilt = {p_reb:.4f} ({c_reb} of {len(Ts)} with T >= T_high); "
          f"null T median {np.median(Ts):.4f}, 95th percentile {np.percentile(Ts, 95):.4f}; most extreme pseudo-seed is the first (size 877) in {ext[0] / len(Ts):.3f} -> {call_of(p_reb)}")
    print(f"(rebuilt) |p_rebuilt - fixed primary p| = {abs(p_reb - p_prim):.4f}")

    hs = [
        ("H1", p_prim < 0.05, "fixed-unit primary p < 0.05"),
        ("H2", most == 0, "seed 71 largest |delta|"),
        ("H3", dl_hi[0] > 0, "seed 71 deviation positive"),
        ("H4", p_strat < 0.05, "stratified p < 0.05"),
        ("H5", p_reb < 0.05, "rebuilt-unit p < 0.05"),
        ("H6", abs(p_reb - p_prim) < 0.01, "rebuilt p differs from fixed primary by < 0.01"),
        ("H7", abs(p_strat - p_prim) < 0.02, "stratified p differs from primary by < 0.02"),
        ("H8", p_rho["primary"] < 0.05, "secondary rho within high-F4 sets p < 0.05"),
    ]
    for nmv, ok, txt in hs:
        print(f"{nmv}: {'TRUE' if ok else 'FALSE'} ({txt})")
    print(f"summary: fixed primary {call_of(p_prim)}; stratified {call_of(p_strat)}; rebuilt {call_of(p_reb)}; {sum(ok for _, ok, _ in hs)}/{len(hs)} hypotheses true")


if __name__ == "__main__":
    main()
