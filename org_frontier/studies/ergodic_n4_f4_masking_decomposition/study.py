"""ergodic_n4_f4_masking_decomposition: do rho(Phi,F6), rho(F4,Phi), rho(F4,F6) reproduce the F4 masking Delta in seeds 71, 89, 107?

python org_frontier/studies/ergodic_n4_f4_masking_decomposition/study.py --quick   # gate + spot rows + controls + all tests (no new scoring)
Decomposition, bootstrap, call rules and hypotheses were fixed in hypotheses.md (commit 69ccbe79 on this branch) before this file existed.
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


NAMES = ["none", "a", "b", "strat", "partial", "dobs", "dpart", "R", "T1", "T2"]


def stats(d, idx, lab):
    """[none, a=rho(F4,Phi), b=rho(F4,F6), strat, partial, Δ_obs, Δ_partial, R, T1, T2] on the forms idx with strata lab."""
    x, y, f = d["phi"][idx], d["F6"][idx], d["f4"][idx]
    n, s = rho(x, y), pooled(x, y, lab)
    a, b = rho(f, x), rho(f, y)
    den = math.sqrt((1 - a * a) * (1 - b * b))
    part = (n - a * b) / den
    t1, t2 = -a * b / den, n * (1 / den - 1)
    v = [n, a, b, s, part, s - n, part - n, s - part, t1, t2]
    if abs(v[5] - (v[6] + v[7])) > 1e-12 or abs(v[6] - (t1 + t2)) > 1e-12:
        raise SystemExit("IDENTITY FAILED")
    return v


def fmt(v, c):
    return f"{v:+.4f} [{c[0]:+.4f}, {c[1]:+.4f}]"


def call_c(point, c, dpt):
    if c[0] > 0:
        return "EXPLAINS"
    return "CONTRIBUTES" if (point > 0 and point >= 0.25 * dpt) else "NO"


def repro(c):
    return "REPRODUCED" if c[0] <= 0 <= c[1] else "NOT_REPRODUCED"


def line(tag, v, cis):
    return (f"{tag}: none {v[0]:+.4f}, rho(F4,Φ) {v[1]:+.4f}, rho(F4,F6) {v[2]:+.4f}, F4-alone {v[3]:+.4f}, partial {v[4]:+.4f}; "
            f"Δ_obs {fmt(v[5], cis[5])}; Δ_partial {fmt(v[6], cis[6])}; R {fmt(v[7], cis[7])}; T1 {fmt(v[8], cis[8])}; T2 {fmt(v[9], cis[9])}")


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
    so, sf = stats(d, io, lo_), stats(d, if_, lf_)
    ok_s = (nco, ncf, ko, kf) == (2629, 1566, 13, 12) and [round(v, 4) for v in (so[0], so[3], so[5], sf[0], sf[3], sf[5])] == [0.0406, 0.0877, 0.0471, 0.0701, 0.0722, 0.0021] \
        and [round(v, 4) for v in (so[1], so[2], sf[1], sf[2])] == [0.4615, -0.0558, 0.4486, -0.0112]
    print(f"control #1469/#1471/#1482 (points): OLD {nco} forms none {so[0]:+.4f} F4-alone {so[3]:+.4f} Δ {so[5]:+.4f} rho(F4,Φ) {so[1]:+.4f} rho(F4,F6) {so[2]:+.4f}; "
          f"FRESH {ncf} forms none {sf[0]:+.4f} F4-alone {sf[3]:+.4f} Δ {sf[5]:+.4f} rho(F4,Φ) {sf[1]:+.4f} rho(F4,F6) {sf[2]:+.4f}: {'PASS' if ok_s else 'FAIL'}")
    if not ok_s:
        raise SystemExit("CONTROL FAILED")
    # sample level bootstrap: independent, each from its own default_rng(11)
    def draws(n):
        rng = np.random.default_rng(BOOT_SEED)
        return [rng.integers(0, n, n) for _ in range(N_BOOT)]
    po, pf = draws(len(io)), draws(len(if_))
    rec = np.array([stats(d, io[a], lo_[a]) + stats(d, if_[b], lf_[b]) for a, b in zip(po, pf)])
    co = [pct(rec[:, j]) for j in range(10)]
    cf = [pct(rec[:, 10 + j]) for j in range(10)]
    cc = [pct(rec[:, j] - rec[:, 10 + j]) for j in range(10)]
    ok_ci = [round(x, 4) for x in (*co[5], *cf[5], *cc[5])] == [0.0209, 0.0745, -0.0340, 0.0405, -0.0015, 0.0907]
    print(f"control bootstrap: Δ_OLD [{co[5][0]:+.4f}, {co[5][1]:+.4f}], Δ_FRESH [{cf[5][0]:+.4f}, {cf[5][1]:+.4f}], D = {fmt(so[5] - sf[5], cc[5])} "
          f"vs #1469 [+0.0209, +0.0745], #1471 [-0.0340, +0.0405], #1482 [-0.0015, +0.0907]: {'PASS' if ok_ci else 'FAIL'}")
    if not ok_ci:
        raise SystemExit("BOOTSTRAP CONTROL FAILED")
    print("identities: Δ_obs = Δ_partial + R and Δ_partial = T1 + T2 to 1e-12 in every unit and resample: PASS")
    print(line("OLD  (seeds 71+89)", so, co))
    print(line("FRESH (seed 107)", sf, cf))
    Dpt = so[5] - sf[5]
    cs = {}
    for nm, j in (("Δ_partial", 6), ("T1", 8), ("R", 7), ("T2", 9)):
        pt = so[j] - sf[j]
        cs[nm] = call_c(pt, cc[j], Dpt)
        print(f"contrast OLD - FRESH {nm} = {fmt(pt, cc[j])}; share of D {pt / Dpt:+.2f} -> {cs[nm]}")
    print(f"D = Δ_obs OLD - FRESH = {fmt(Dpt, cc[5])}")
    print(f"R OLD {repro(co[7])}; R FRESH {repro(cf[7])}")
    # seed level (#1482 seed-term procedure)
    cat = np.concatenate([io, if_])
    keep = []
    for s in (71, 89, 107):
        sidx = cat[d["seed"][cat] == s]
        cnt_l = collections.Counter(d["f4"][sidx].tolist())
        keep.append(sidx[np.isin(d["f4"][sidx], [k for k, v in cnt_l.items() if v >= MIN_N])])
    obs_s = [stats(d, p, d["f4"][p]) for p in keep]
    rng = np.random.default_rng(BOOT_SEED)
    def one_resample():
        out = []
        for p in keep:
            q = p[rng.integers(0, len(p), len(p))]
            out += stats(d, q, d["f4"][q])
        return out
    sb = np.array([one_resample() for _ in range(N_BOOT)])
    sc = [[pct(sb[:, 10 * k + j]) for j in range(10)] for k in range(3)]
    ok_seed = [len(p) for p in keep] == [671, 1840, 1566] and [round(v[5], 4) for v in obs_s] == [0.0646, 0.0470, 0.0021] and \
        [round(x, 4) for k in range(3) for x in sc[k][5]] == [0.0168, 0.1152, 0.0145, 0.0796, -0.0346, 0.0379]
    print(f"control #1482 per seed: forms {[len(p) for p in keep]}, Δ {[round(v[5], 4) for v in obs_s]} with the #1482 intervals: {'PASS' if ok_seed else 'FAIL'}")
    if not ok_seed:
        raise SystemExit("SEED CONTROL FAILED")
    for k, s in enumerate((71, 89, 107)):
        print(line(f"seed {s} ({len(keep[k])} forms)", obs_s[k], sc[k]) + f"; R {repro(sc[k][7])}")
    rs = [repro(sc[k][7]) for k in range(3)]
    hs = [("H1 R_OLD REPRODUCED", repro(co[7]) == "REPRODUCED"),
          ("H2 R_FRESH REPRODUCED", repro(cf[7]) == "REPRODUCED"),
          ("H3 E4 Δ_partial contrast CONTRIBUTES", cs["Δ_partial"] == "CONTRIBUTES"),
          ("H4 E2 R contrast CONTRIBUTES", cs["R"] == "CONTRIBUTES"),
          ("H5 E1 T1 contrast CONTRIBUTES", cs["T1"] == "CONTRIBUTES"),
          ("H6 E3 T2 contrast NO", cs["T2"] == "NO"),
          ("H7 Δ_partial smallest in seed 107", obs_s[2][6] < min(obs_s[0][6], obs_s[1][6])),
          ("H8 R REPRODUCED in all three seeds", all(x == "REPRODUCED" for x in rs)),
          ("H9 overall NOT_EXPLAINED_BEYOND_NOISE", not any(v == "EXPLAINS" for v in cs.values()))]
    pred = [True, True, True, True, True, True, True, False, True]
    for i, (t, v) in enumerate(hs, 1):
        print(f"H{i}: {'TRUE' if v else 'FALSE'} ({t[t.index(' ') + 1:]})")
    hit = sum(v == p for (_, v), p in zip(hs, pred))
    overall = "NOT_EXPLAINED_BEYOND_NOISE" if not any(v == "EXPLAINS" for v in cs.values()) else "EXPLAINED"
    print(f"summary: overall {overall}; {sum(v for _, v in hs)}/{len(hs)} hypotheses true; prediction matched on {hit}/{len(hs)}")


if __name__ == "__main__":
    main()
