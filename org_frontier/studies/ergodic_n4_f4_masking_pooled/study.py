"""ergodic_n4_f4_masking_pooled: do the F4-masking estimates of #1469 (+0.0471) and #1471 (+0.0021) differ by more than chance?

python org_frontier/studies/ergodic_n4_f4_masking_pooled/study.py --quick   # gate + spot rows + controls + all tests (no new scoring)
Statistics, bootstrap, call rules and hypotheses were fixed in hypotheses.md (commit 7806ee7d on this branch) before this file existed.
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
from scipy.stats import rankdata  # noqa: E402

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


def pair(d, idx, lab):
    """(none, F4-alone, F4-alone - none) on the forms idx with stratum labels lab."""
    x, y = d["phi"][idx], d["F6"][idx]
    n, s = rho(x, y), pooled(x, y, lab)
    return n, s, s - n


def fmt(v, c):
    return f"{v:+.4f} [{c[0]:+.4f}, {c[1]:+.4f}]"


def call_d(c):
    return "DIFFER" if (c[0] > 0 or c[1] < 0) else "NOT_DISTINGUISHABLE"


def call_m(c):
    return "MASKING" if c[0] > 0 else ("NONE" if c[1] < 0 else "UNRESOLVED")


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
    print(f"counts: seed71 {len(t71)}, seed89 {len(t89)}, seed107 {len(t107)} triadic forms; attractor count and basin entropy "
          f"recomputed from spec equal the CSV for all {len(t71) + len(t89) + len(t107)}; count - cycles = fixed points: "
          f"{'PASS' if ok_dyn else 'FAIL'}")
    if bad or not ok_dyn or (len(t71), len(t89), len(t107)) != (877, 2110, 1800):
        raise SystemExit("CONTROL FAILED")
    old, fresh = concat([p71, p89]), p107
    d = concat([old, fresh])
    n_old = len(old["phi"])
    io, nco, ko = common_set(d, np.arange(n_old))
    if_, ncf, kf = common_set(d, np.arange(n_old, len(d["phi"])))
    lo_, lf_ = d["f4"][io], d["f4"][if_]
    o_none, o_st, o_d = pair(d, io, lo_)
    f_none, f_st, f_d = pair(d, if_, lf_)
    ok_o = nco == 2629 and len(io) == 2629 and ko == 13 and (round(o_none, 4), round(o_st, 4), round(o_d, 4)) == (0.0406, 0.0877, 0.0471)
    ok_f = ncf == 1566 and len(if_) == 1566 and kf == 12 and (round(f_none, 4), round(f_st, 4), round(f_d, 4)) == (0.0701, 0.0722, 0.0021)
    print(f"control #1469 (OLD): common set {nco} forms, {ko} F4 levels, none {o_none:+.4f} F4-alone {o_st:+.4f} "
          f"F4-alone - none {o_d:+.4f}: {'PASS' if ok_o else 'FAIL'}")
    print(f"control #1471 (FRESH): common set {ncf} forms, {kf} F4 levels, none {f_none:+.4f} F4-alone {f_st:+.4f} "
          f"F4-alone - none {f_d:+.4f}: {'PASS' if ok_f else 'FAIL'}")
    if not (ok_o and ok_f):
        raise SystemExit("CONTROL FAILED")
    # bootstrap: OLD and FRESH independently, each from its own common set with its own default_rng(11)
    def draws(idx, lev):
        rng = np.random.default_rng(BOOT_SEED)
        return [rng.integers(0, len(idx), len(idx)) for _ in range(N_BOOT)]
    po, pf = draws(io, lo_), draws(if_, lf_)
    rec = []
    for a, b in zip(po, pf):
        ia, la, ib, lb = io[a], lo_[a], if_[b], lf_[b]
        on, os_, od = pair(d, ia, la)
        fn, fs, fd = pair(d, ib, lb)
        cat = np.concatenate([ia, ib])
        lev = np.concatenate([la, 1000 + lb])
        smp = np.concatenate([np.zeros(len(ia), int), np.ones(len(ib), int)])
        x, y = d["phi"][cat], d["F6"][cat]
        pn, ps = pooled(x, y, smp), pooled(x, y, lev)
        rec.append((on, os_, od, fn, fs, fd, pn, ps, ps - pn,
                    rho(d["f4"][ia], d["phi"][ia]), rho(d["f4"][ib], d["phi"][ib]),
                    rho(d["f4"][ia], d["F6"][ia]), rho(d["f4"][ib], d["F6"][ib])))
    rec = np.array(rec)
    ci = lambda col: pct(rec[:, col])
    cid = lambda a, b: pct(rec[:, a] - rec[:, b])
    ci_od, ci_fd = ci(2), ci(5)
    same_o = (round(ci_od[0], 4), round(ci_od[1], 4)) == (0.0209, 0.0745)
    same_f = (round(ci_fd[0], 4), round(ci_fd[1], 4)) == (-0.0340, 0.0405)
    print(f"bootstrap controls: Δ_FRESH interval {fmt(f_d, ci_fd)} vs #1471 [-0.0340, +0.0405]: {'PASS' if same_f else 'FAIL'}; "
          f"Δ_OLD interval {fmt(o_d, ci_od)} vs #1469 [+0.0209, +0.0745]: {'reproduced' if same_o else 'differs (informational)'}")
    if not same_f:
        raise SystemExit("BOOTSTRAP CONTROL FAILED")
    # observed pooled with sample term
    cat = np.concatenate([io, if_])
    smp = np.concatenate([np.zeros(len(io), int), np.ones(len(if_), int)])
    lev = np.concatenate([lo_, 1000 + lf_])
    x, y = d["phi"][cat], d["F6"][cat]
    pn, ps = pooled(x, y, smp), pooled(x, y, lev)
    pd_ = ps - pn
    print(f"Δ_OLD (F4-alone - none) = {fmt(o_d, ci_od)}   Δ_FRESH = {fmt(f_d, ci_fd)}")
    D_ = o_d - f_d
    c_D = cid(2, 5)
    print(f"(1) D = Δ_OLD - Δ_FRESH = {fmt(D_, c_D)} -> {call_d(c_D)}")
    print(f"    none_FRESH - none_OLD = {fmt(f_none - o_none, cid(3, 0))}; F4-alone_FRESH - F4-alone_OLD = {fmt(f_st - o_st, cid(4, 1))}")
    print(f"(2) pooled with sample term, {len(cat)} forms: within-sample none {pn:+.4f}, within-(sample, F4 level) {ps:+.4f}; "
          f"Δ_pooled = {fmt(pd_, ci(8))} -> {call_m(ci(8))}")
    # permutation: shuffle the sample label within F4 level
    f4c = d["f4"][cat]
    rng = np.random.default_rng(BOOT_SEED)
    cnt = 0
    order = [np.flatnonzero(f4c == k) for k in np.unique(f4c)]
    # observed statistic through the same all-levels code path
    def dstat(lbl):
        out = []
        for s in (0, 1):
            m = lbl == s
            out.append(pair(d, cat[m], f4c[m])[2])
        return out[0] - out[1]
    d_obs = dstat(smp)
    if abs(d_obs - D_) > 1e-12:
        raise SystemExit("PERMUTATION PATH DISAGREES WITH OBSERVED D")
    for _ in range(N_PERM):
        lbl = smp.copy()
        for ix in order:
            lbl[ix] = rng.permutation(smp[ix])
        cnt += abs(dstat(lbl)) >= abs(d_obs) - 1e-15
    p_perm = (1 + cnt) / (N_PERM + 1)
    print(f"(3) permutation (sample label shuffled within F4 level, {N_PERM} times): observed D {d_obs:+.4f}; p = {p_perm:.4f}")
    rfo, rfp = (rho(d["f4"][io], d["phi"][io]), rho(d["f4"][if_], d["phi"][if_]))
    rfo6, rfp6 = (rho(d["f4"][io], d["F6"][io]), rho(d["f4"][if_], d["F6"][if_]))
    c_ph, c_f6 = cid(9, 10), cid(11, 12)
    print(f"(4) rho(F4, Φ): OLD {fmt(rfo, ci(9))}, FRESH {fmt(rfp, ci(10))}, OLD - FRESH {fmt(rfo - rfp, c_ph)}")
    print(f"    rho(F4, F6): OLD {fmt(rfo6, ci(11))}, FRESH {fmt(rfp6, ci(12))}, OLD - FRESH {fmt(rfo6 - rfp6, c_f6)}")
    # seed-term variant: strata (seed, F4 level) with >= 30 forms of the common sets, none within seed
    keep, seeds_ = [], []
    for s in (71, 89, 107):
        sidx = cat[d["seed"][cat] == s]
        cnt_l = collections.Counter(d["f4"][sidx].tolist())
        ok_l = [k for k, v in cnt_l.items() if v >= MIN_N]
        keep.append(sidx[np.isin(d["f4"][sidx], ok_l)])
        seeds_.append(s)
    def seed_stats(parts):
        xs = np.concatenate([d["phi"][p] for p in parts])
        ys = np.concatenate([d["F6"][p] for p in parts])
        sl = np.concatenate([np.full(len(p), i) for i, p in enumerate(parts)])
        lv = np.concatenate([d["f4"][p] + 1000 * i for i, p in enumerate(parts)])
        per = [pair(d, p, d["f4"][p]) for p in parts]
        pn_, ps_ = pooled(xs, ys, sl), pooled(xs, ys, lv)
        return [ps_ - pn_, pn_, ps_] + [t[2] for t in per]
    sobs = seed_stats(keep)
    rng = np.random.default_rng(BOOT_SEED)
    sb = np.array([seed_stats([p[rng.integers(0, len(p), len(p))] for p in keep]) for _ in range(N_BOOT)])
    sci = lambda j: pct(sb[:, j])
    print(f"(5) seed-term variant: {sum(len(p) for p in keep)} forms (seed 71 {len(keep[0])}, seed 89 {len(keep[1])}, seed 107 {len(keep[2])}); "
          f"within-seed none {sobs[1]:+.4f}, within-(seed, F4 level) {sobs[2]:+.4f}; Δ_seed-term = {fmt(sobs[0], sci(0))} -> {call_m(sci(0))}")
    print(f"    Δ per seed (descriptive): seed 71 {fmt(sobs[3], sci(3))}; seed 89 {fmt(sobs[4], sci(4))}; seed 107 {fmt(sobs[5], sci(5))}")
    hs = [("H1 Δ_pooled MASKING", call_m(ci(8)) == "MASKING"),
          ("H2 D NOT_DISTINGUISHABLE", call_d(c_D) == "NOT_DISTINGUISHABLE"),
          ("H3 permutation p >= 0.05", p_perm >= 0.05),
          ("H4 none_FRESH - none_OLD includes 0", call_d(cid(3, 0)) == "NOT_DISTINGUISHABLE"),
          ("H5 F4-alone_FRESH - F4-alone_OLD includes 0", call_d(cid(4, 1)) == "NOT_DISTINGUISHABLE"),
          ("H6 rho(F4,Φ) OLD - FRESH includes 0", call_d(c_ph) == "NOT_DISTINGUISHABLE"),
          ("H7 rho(F4,F6) OLD - FRESH includes 0", call_d(c_f6) == "NOT_DISTINGUISHABLE"),
          ("H8 Δ_seed-term MASKING", call_m(sci(0)) == "MASKING")]
    for i, (t, v) in enumerate(hs, 1):
        print(f"H{i}: {'TRUE' if v else 'FALSE'} ({t[t.index(' ') + 1:]})")
    print(f"summary: D {call_d(c_D)}; Δ_pooled {call_m(ci(8))}; Δ_seed-term {call_m(sci(0))}; "
          f"{sum(v for _, v in hs)}/{len(hs)} hypotheses true; prediction (all eight true) matched on {sum(v for _, v in hs)}/{len(hs)}")


if __name__ == "__main__":
    main()
