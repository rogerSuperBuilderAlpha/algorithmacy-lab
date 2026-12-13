"""ergodic_n4_seed71_chance: is seed 71's F4-F6 difference plausibly chance? Null simulation, max-deviation statistic, multiplicity note, leave-one-seed-out.

python org_frontier/studies/ergodic_n4_seed71_chance/study.py --quick   # gate + spot rows + controls + all tests (no new scoring)
Null simulation, statistics, multiplicity rule, leave-one-seed-out and hypotheses were fixed in hypotheses.md (commit 455c9987 on this branch) before this file existed.
results/seed71_stream.csv and seed89_stream.csv are copied unchanged from #1469; seed107_stream.csv from #1471; seed131_stream.csv from #1477.
No form is scored here: the only PyPhi calls are the gate and a 4-row spot recompute. No node-level feature is used.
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


FALLBACK = [0]


def wpearson(rx, ry, w):
    W = w.sum()
    xb, yb = (w * rx).sum() / W, (w * ry).sum() / W
    return float((w * (rx - xb) * (ry - yb)).sum() / math.sqrt((w * (rx - xb) ** 2).sum() * (w * (ry - yb) ** 2).sum()))


def unit(d, idx):
    f4, f6 = d["f4"][idx], d["F6"][idx]
    return dict(f4=f4, f6=f6, z=(f6 == 0), rx=rankdata(f4), ry=rankdata(f6), lv=sorted(set(f4.tolist())))


def shares0(u):
    return {k: float(u["z"][u["f4"] == k].mean()) for k in u["lv"]}


def reweight_c1(src, ref):
    """#1499 C1: weights for src so its within-level prevalence of F6 = 0 equals ref's."""
    w = np.ones(len(src["f4"]))
    p_src, p_ref = shares0(src), shares0(ref)
    for k in src["lv"]:
        m = src["f4"] == k
        for z in (True, False):
            sel = m & (src["z"] == z)
            if not sel.any():
                continue
            ps, pr = p_src.get(k), p_ref.get(k)
            if z is False:
                ps, pr = (1 - ps if ps is not None else None), (1 - pr if pr is not None else None)
            if ps and pr is not None and ps > 0:
                w[sel] = pr / ps
            else:
                FALLBACK[0] += 1
    return w


def deviations(d, groups):
    """delta_s = rho(rest of s) - rho(s) for each group; returns deltas and T = max |delta|."""
    bs = [b_of(d, g) for g in groups]
    dl = []
    for s in range(len(groups)):
        rest = np.concatenate([g for t, g in enumerate(groups) if t != s])
        dl.append(b_of(d, rest) - bs[s])
    return bs, dl, max(abs(x) for x in dl)


def boot_p(vals):
    v = np.asarray(vals, float)
    return float(2 * min((v <= 0).mean(), (v >= 0).mean()))


def holm(ps):
    m = len(ps)
    order = np.argsort(ps)
    adj = [0.0] * m
    run = 0.0
    for r, i in enumerate(order):
        run = max(run, min(1.0, (m - r) * ps[i]))
        adj[i] = run
    return adj


def call_m(c):
    return "MASKING" if c[0] > 0 else ("NONE" if c[1] < 0 else "UNRESOLVED")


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

    # ---------- seed units (as #1482-#1501) ----------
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
    print(f"control #1494/#1497/#1499/#1501: seed units {[ns[s] for s in (71, 89, 107)]}, rho(F4,F6) {[round(bs[s], 4) for s in (71, 89, 107)]}, "
          f"others {bo:+.4f}, G {G:+.4f}, F6=0 counts {z71} / {zot}: {'PASS' if ok_s else 'FAIL'}")
    if not ok_s:
        raise SystemExit("CONTROL FAILED")

    # ---------- (a)/(b) null simulation and max-deviation ----------
    pool = np.concatenate([units[71], units[89], units[107]])
    sizes = [ns[71], ns[89], ns[107]]
    obs_groups = [units[71], units[89], units[107]]
    obs_b, obs_dl, T_obs = deviations(d, obs_groups)
    most = int(np.argmax([abs(x) for x in obs_dl]))
    print(f"pool of seed units: {len(pool)} forms; observed rho(F4,F6): " + ", ".join(f"seed {s} {b:+.4f}" for s, b in zip((71, 89, 107), obs_b)))
    print("observed deviations delta_s = rho(rest) - rho(s): " + ", ".join(f"seed {s} {x:+.4f}" for s, x in zip((71, 89, 107), obs_dl))
          + f"; T_obs = {T_obs:.4f}; most extreme seed {(71, 89, 107)[most]}")
    lab_pos = {int(v): i for i, v in enumerate(pool)}
    lv_pool = d["f4"][pool]
    seed_of = np.concatenate([np.full(sizes[i], i) for i in range(3)])
    rng = np.random.default_rng(BOOT_SEED)
    res = {}
    for nm in ("primary", "stratified"):
        Ts, d1s, ext = [], [], collections.Counter()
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
            _, dl, T = deviations(d, groups)
            Ts.append(T)
            d1s.append(dl[0])
            ext[int(np.argmax([abs(x) for x in dl]))] += 1
        Ts, d1s = np.array(Ts), np.array(d1s)
        p_max = (1 + int((Ts >= T_obs - 1e-15).sum())) / (N_SIM + 1)
        p_unc = (1 + int((np.abs(d1s) >= abs(obs_dl[0]) - 1e-15).sum())) / (N_SIM + 1)
        res[nm] = (p_max, p_unc, Ts, ext)
        print(f"({nm}) null simulation, {N_SIM} partitions: p_max = {p_max:.4f} ({int((Ts >= T_obs - 1e-15).sum())} of {N_SIM} with T >= T_obs); "
              f"null T median {np.median(Ts):.4f}, 95th percentile {np.percentile(Ts, 95):.4f}; "
              f"uncorrected p for the size-671 pseudo-seed = {p_unc:.4f}; "
              f"most extreme pseudo-seed by size: 671 {ext[0] / N_SIM:.3f}, 1840 {ext[1] / N_SIM:.3f}, 1566 {ext[2] / N_SIM:.3f}")
    p_prim, p_strat = res["primary"][0], res["stratified"][0]
    call_prim = "NOT_CHANCE" if p_prim < 0.05 else "CHANCE_PLAUSIBLE"
    print(f"primary call: {call_prim}; |p_primary - p_stratified| = {abs(p_prim - p_strat):.4f}")
    # seed 131 descriptive
    d131 = P[131]
    i131, nc131, k131 = common_set(d131, np.arange(len(d131["phi"])))
    b131 = b_of(d131, i131)
    bpool = b_of(d, pool)
    print(f"seed 131 (descriptive, partial sample): common set {len(i131)} forms; rho(F4,F6) = {b131:+.4f}; pool of seeds 71/89/107 {bpool:+.4f}; "
          f"delta = pool - seed 131 = {bpool - b131:+.4f}; |delta_71| = {abs(obs_dl[0]):.4f}")

    # ---------- (c) multiplicity ----------
    # bootstrap replicates of #1497/#1499 (same bootstrap: within seed units, default_rng(11), order 71, 89, 107)
    rng = np.random.default_rng(BOOT_SEED)
    gboot, c1boot, gapboot = [], [], []
    for _ in range(N_BOOT):
        r71 = u71[rng.integers(0, len(u71), len(u71))]
        r89 = units[89][rng.integers(0, len(units[89]), len(units[89]))]
        r107 = units[107][rng.integers(0, len(units[107]), len(units[107]))]
        rot = np.concatenate([r89, r107])
        gboot.append(b_of(d, rot) - b_of(d, r71))
        a, b = unit(d, r71), unit(d, rot)
        base_w = wpearson(a["rx"], a["ry"], np.ones(len(a["f4"])))
        bc = wpearson(a["rx"], a["ry"], reweight_c1(a, b))
        Gb = b_of(d, rot) - b_of(d, r71)
        c1boot.append((bc - base_w) / Gb if Gb != 0 else float("nan"))
        t1, to = r71[d["f4"][r71] >= 50], rot[d["f4"][rot] >= 50]
        gapboot.append(float((d["F6"][t1] == 0).mean() - (d["F6"][to] == 0).mean()))
    U71, UOT = unit(d, u71), unit(d, uot)
    base_w = wpearson(U71["rx"], U71["ry"], np.ones(len(U71["f4"])))
    c1 = (wpearson(U71["rx"], U71["ry"], reweight_c1(U71, UOT)) - base_w) / G
    t1, to = u71[d["f4"][u71] >= 50], uot[d["f4"][uot] >= 50]
    gap_hi = float((d["F6"][t1] == 0).mean() - (d["F6"][to] == 0).mean())
    cgi, cc1, cgh = pct(gboot), pct(c1boot), pct(gapboot)
    ok_b = ((round(cgi[0], 4), round(cgi[1], 4)) == (0.0311, 0.1915) and (round(c1, 4), round(cc1[0], 4), round(cc1[1], 4)) == (1.0312, 0.6377, 1.9652)
            and (round(gap_hi, 4), round(cgh[0], 4), round(cgh[1], 4)) == (0.0842, 0.0252, 0.1431) and FALLBACK[0] == 0)
    print(f"bootstrap controls: G {fmt(G, cgi)} vs #1497 [+0.0311, +0.1915]; #1499 C1 explained share {fmt(c1, cc1)} vs [+0.6377, +1.9652]; "
          f"#1501 Gap_hi {fmt(gap_hi, cgh)} vs [+0.0252, +0.1431]: {'PASS' if ok_b else 'FAIL'}")
    if not ok_b:
        raise SystemExit("BOOTSTRAP CONTROL FAILED")
    q, df, pq, _, _ = cochran([bs[s] for s in (71, 89, 107)], [ns[s] for s in (71, 89, 107)])
    p_g = boot_p(gboot)
    p_c1 = boot_p(c1boot)
    p_gap = boot_p(gapboot)
    listed = [("#1494 Cochran Q (p 0.0193 published)", round(pq, 4)),
              ("#1494 permutation of seed label within F4 level (p 0.0155 published)", 0.0155),
              ("#1497 permutation of seed-71/others label within F4 level (p 0.0055 published)", 0.0055),
              ("#1497 G, bootstrap p computed here", p_g),
              ("#1499 C1 explained share, bootstrap p computed here", p_c1),
              ("#1501 Gap_hi, bootstrap p computed here", p_gap)]
    head = [("#1494 permutation", 0.0155), ("#1497 permutation", 0.0055), ("#1499 C1", p_c1), ("#1501 Gap_hi", p_gap)]
    for nmv, pv in listed:
        print(f"(c) listed: {nmv}: p = {pv:.4f}")
    ah = holm([p for _, p in head])
    for (nmv, pv), a in zip(head, ah):
        print(f"(c) headline: {nmv}: p = {pv:.4f}; Holm (4 headlines) = {a:.4f}")
    h3 = holm([0.0155, 0.0055, p_gap])
    print("(c) Holm with #1499 dropped (shares G with #1497): " + "; ".join(f"{nmv} {a:.4f}" for (nmv, _), a in zip([head[0], head[1], head[3]], h3)))
    al = holm([p for _, p in listed])
    print("(c) Holm over all 6 listed p-values: " + "; ".join(f"{nmv.split(' (')[0].split(',')[0]} {a:.4f}" for (nmv, _), a in zip(listed, al)))

    # ---------- (d) leave-one-seed-out ----------
    def boot_ci(fn, parts_list):
        # #1482 draws each part's resamples from its own default_rng(11)
        draws = []
        for p in parts_list:
            rng_ = np.random.default_rng(BOOT_SEED)
            draws.append([rng_.integers(0, len(p), len(p)) for _ in range(N_BOOT)])
        return pct([fn([p[dr[b]] for p, dr in zip(parts_list, draws)]) for b in range(N_BOOT)])

    def boot_ci_seq(fn, parts_list):
        # #1482 seed-term variant draws all parts from one default_rng(11), in order
        rng_ = np.random.default_rng(BOOT_SEED)
        return pct([fn([p[rng_.integers(0, len(p), len(p))] for p in parts_list]) for _ in range(N_BOOT)])

    def sample_term(parts):
        # parts: list of (forms, sample id)
        xs = np.concatenate([d["phi"][p] for p, _ in parts])
        ys = np.concatenate([d["F6"][p] for p, _ in parts])
        smp = np.concatenate([np.full(len(p), sid) for p, sid in parts])
        lev = np.concatenate([d["f4"][p] + 1000 * sid for p, sid in parts])
        return pooled(xs, ys, lev) - pooled(xs, ys, smp)

    def seed_term(parts):
        xs = np.concatenate([d["phi"][p] for p in parts])
        ys = np.concatenate([d["F6"][p] for p in parts])
        sl = np.concatenate([np.full(len(p), i) for i, p in enumerate(parts)])
        lv = np.concatenate([d["f4"][p] + 1000 * i for i, p in enumerate(parts)])
        return pooled(xs, ys, lv) - pooled(xs, ys, sl)

    # #1482 control
    full_st = sample_term([(io, 0), (if_, 1)])
    kp = [units[s] for s in (71, 89, 107)]
    full_sd = seed_term(kp)
    ci_st = boot_ci(lambda ps: sample_term([(ps[0], 0), (ps[1], 1)]), [io, if_])
    ci_sd = boot_ci_seq(seed_term, kp)
    ok_82 = (round(full_st, 4)) == 0.0393 and \
            (round(full_sd, 4), round(ci_sd[0], 4), round(ci_sd[1], 4)) == (0.0304, 0.0062, 0.0543)
    print(f"(d) control #1482: Δ_pooled sample term {fmt(full_st, ci_st)} (point expected +0.0393); "
          f"Δ_seed-term {fmt(full_sd, ci_sd)} (expected +0.0304 [+0.0062, +0.0543]): {'PASS' if ok_82 else 'FAIL'}")
    print(f"(d) note: #1482 published sample-term interval [+0.0162, +0.0627]; bootstrap draws here follow #1482 (each part from its own default_rng(11))")
    if not ok_82:
        raise SystemExit("CONTROL FAILED")
    loso = {}
    tri_idx = {s: np.flatnonzero(d["seed"] == s) for s in (71, 89, 107)}
    for drop in (None, 71, 89, 107):
        olds = [s for s in (71, 89) if s != drop]
        fr = [s for s in (107,) if s != drop]
        parts = []
        if olds:
            oi = np.concatenate([tri_idx[s] for s in olds])
            oi = oi[np.argsort(oi)]
            co, _, _ = common_set(d, oi)
            parts.append((co, 0))
        if fr:
            cf, _, _ = common_set(d, tri_idx[107])
            parts.append((cf, 1))
        if len(parts) == 2:
            v = sample_term(parts)
            c = boot_ci(lambda ps: sample_term([(ps[0], 0), (ps[1], 1)]), [p for p, _ in parts])
            st = (v, c, sum(len(p) for p, _ in parts))
        else:
            p0 = parts[0][0]
            n_, s_, dd_ = rho(d["phi"][p0], d["F6"][p0]), pooled(d["phi"][p0], d["F6"][p0], d["f4"][p0]), None
            v = s_ - n_
            c = boot_ci(lambda ps: pooled(d["phi"][ps[0]], d["F6"][ps[0]], d["f4"][ps[0]]) - rho(d["phi"][ps[0]], d["F6"][ps[0]]), [p0])
            st = (v, c, len(p0))
        rem = [s for s in (71, 89, 107) if s != drop]
        sps = []
        for s in rem:
            sidx = cat[d["seed"][cat] == s]
            cnt_l = collections.Counter(d["f4"][sidx].tolist())
            sps.append(sidx[np.isin(d["f4"][sidx], [k for k, v2 in cnt_l.items() if v2 >= MIN_N])])
        v2 = seed_term(sps)
        c2 = boot_ci_seq(seed_term, sps)
        loso[drop] = (st, (v2, c2, sum(len(p) for p in sps)))
        nmv = "all seeds" if drop is None else f"without seed {drop}"
        note = " (only OLD remains: Δ of OLD alone)" if len(parts) == 1 else ""
        print(f"(d) #1482 {nmv}: Δ_pooled sample term {fmt(st[0], st[1])} ({st[2]} forms) -> {call_m(st[1])}{note}; "
              f"Δ_seed-term {fmt(v2, c2)} ({sum(len(p) for p in sps)} forms) -> {call_m(c2)}")

    # #1479 four-seed pool
    A = {k: np.concatenate([P[s][k] for s in (71, 89, 107, 131)]) for k in ("phi", "F6", "f4", "f9", "seed")}

    def ef_delta(dd, seeds):
        idx = np.flatnonzero(np.isin(dd["seed"], seeds))
        joint = dd["f4"][idx] * 10 + dd["f9"][idx]
        cj = collections.Counter(joint.tolist())
        common = np.isin(joint, [k for k, v in cj.items() if v >= 30])
        cc = collections.Counter(dd["f4"][idx][common].tolist())
        ok = common & np.isin(dd["f4"][idx], [k for k, v in cc.items() if v >= 30])
        i = idx[ok]
        return pooled(dd["phi"][i], dd["F6"][i], dd["f4"][i]) - rho(dd["phi"][i], dd["F6"][i]), len(i)

    def ef_ci(seeds):
        idx = np.flatnonzero(np.isin(A["seed"], seeds))
        joint = A["f4"][idx] * 10 + A["f9"][idx]
        cj = collections.Counter(joint.tolist())
        common = np.isin(joint, [k for k, v in cj.items() if v >= 30])
        cc = collections.Counter(A["f4"][idx][common].tolist())
        ok = common & np.isin(A["f4"][idx], [k for k, v in cc.items() if v >= 30])
        i = idx[ok]
        x, y, lab = A["phi"][i], A["F6"][i], A["f4"][i]
        rng_ = np.random.default_rng(BOOT_SEED)
        vals = []
        for _ in range(N_BOOT):
            j = rng_.integers(0, len(i), len(i))
            vals.append(pooled(x[j], y[j], lab[j]) - rho(x[j], y[j]))
        return pct(vals)

    loso79 = {}
    for drop in (None, 71, 89, 107, 131):
        seeds = [s for s in (71, 89, 107, 131) if s != drop]
        v, n_ = ef_delta(A, seeds)
        c = ef_ci(seeds)
        loso79[drop] = (v, c, n_)
        nmv = "all four seeds" if drop is None else f"without seed {drop}"
        print(f"(d) #1479 {nmv}: (e) Δ = {fmt(v, c)} ({n_} analysis forms) -> {call_m(c)}")
    ok_79 = (round(loso79[None][0], 4)) == 0.0405 and loso79[None][2] == 5471
    print(f"(d) control #1479: four-seed (e) Δ {loso79[None][0]:+.4f}, {loso79[None][2]} forms (expected +0.0405, 5471): {'PASS' if ok_79 else 'FAIL'}")

    # ---------- hypotheses ----------
    hs = [
        ("H1", p_prim < 0.05, "primary p_max < 0.05"),
        ("H2", most == 0, "seed 71 most extreme"),
        ("H3", p_strat < 0.05, "stratified p_max < 0.05"),
        ("H4", abs(p_prim - p_strat) < 0.02, "primary and stratified p_max differ by < 0.02"),
        ("H5", all(a < 0.05 for a in ah), "all four headline p-values < 0.05 after Holm"),
        ("H6", call_m(loso[71][1][1]) == "MASKING", "#1482 Δ_seed-term MASKING without seed 71"),
        ("H7", call_m(loso[71][0][1]) == "MASKING", "#1482 Δ_pooled sample term MASKING without seed 71"),
        ("H8", call_m(loso79[71][1]) == "MASKING", "#1479 (e) Δ MASKING without seed 71"),
    ]
    for nmv, ok, txt in hs:
        print(f"{nmv}: {'TRUE' if ok else 'FALSE'} ({txt})")
    print(f"summary: primary {call_prim}; stratified {'NOT_CHANCE' if p_strat < 0.05 else 'CHANCE_PLAUSIBLE'}; "
          f"{sum(ok for _, ok, _ in hs)}/{len(hs)} hypotheses true")


if __name__ == "__main__":
    main()
