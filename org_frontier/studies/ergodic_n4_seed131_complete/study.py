"""ergodic_n4_seed131_complete: finish seed 131 to 1,500 triadic forms; four-seed high-F4 max-deviation calibration and the #1505 headline.

python org_frontier/studies/ergodic_n4_seed131_complete/study.py --compute --jobs 2   # resumes seed 131 from the committed #1477 rows; scores only new forms
python org_frontier/studies/ergodic_n4_seed131_complete/study.py --quick              # reanalysis of the committed scores; scores nothing; no timing printed
Seed, target, units, nulls, calls and hypotheses were fixed in hypotheses.md (pushed to this branch as commit 7db0d8ec) before any new form was scored.
results/seed71_stream.csv and seed89_stream.csv are copied unchanged from #1469; seed107_stream.csv from #1471; seed{23,37,53}_forms.csv and seed131_partial_1477.csv from #1477.
No node feature, function class, loop-sign or basin statistic is used.
"""

from __future__ import annotations

import argparse
import collections
import csv
import math
import os
import random
import time
from multiprocessing import Pool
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




FIELDS = ["idx", "spec", "phi", "n_attractors", "basin_entropy"]
SEED, TARGET_TRIADIC, CHUNK, WALL_S, LOAD_MAX = 131, 1500, 120, 3 * 3600, 20
HIGH = 50  # F4 >= 6.25 (8*F4)
SEEDS4 = (71, 89, 107, 131)
SEEDS3 = (71, 89, 107)
PRIOR = [os.path.join(RES, f) for f in ("seed23_forms.csv", "seed37_forms.csv", "seed53_forms.csv", "seed71_stream.csv", "seed89_stream.csv", "seed107_stream.csv")]
PARTIAL = os.path.join(RES, "seed131_partial_1477.csv")


# ---------------- scoring (resume) ----------------
def stream(seed=SEED):
    rng = random.Random(seed)
    i = 0
    while True:
        yield i, tuple(rng.randrange(256) for _ in range(4))
        i += 1


def _measure_idx(item):
    i, spec = item
    return {"idx": i, **measure(spec)}


def replay(rows, check=True):
    """Replay the generator over the rows; every row must equal the n-th non-skipped draw. Returns (generator, seen, skipped)."""
    seen = {r["spec"] for p in PRIOR for r in load(p)}
    gen, skipped = stream(), 0
    for r in rows:
        while True:
            i, s = next(gen)
            key = "-".join(map(str, s))
            if key in seen:
                skipped += 1
                continue
            seen.add(key)
            break
        if check and (i != int(r["idx"]) or key != r["spec"]):
            raise SystemExit("REPLAY MISMATCH")
    return gen, seen, skipped


def compute(jobs):
    t = time.time()
    base = load(S131) if os.path.exists(S131) else load(PARTIAL)
    part = load(PARTIAL)
    if base[:len(part)] != part:
        raise SystemExit("PARTIAL ROWS CHANGED")
    gen, seen, skipped = replay(base)
    rows = list(base)
    n_tri = sum(float(r["phi"]) > EPS for r in rows)
    print(f"resume: {len(rows)} committed rows replayed from the generator ({n_tri} triadic); not rescored", flush=True)
    with Pool(jobs) as p:
        while n_tri < TARGET_TRIADIC and time.time() - t < WALL_S:
            while os.getloadavg()[0] > LOAD_MAX:
                print(f"  load {os.getloadavg()[0]:.1f} above {LOAD_MAX}: waiting 60 s", flush=True)
                time.sleep(60)
            batch = []
            while len(batch) < CHUNK:
                i, s = next(gen)
                k = "-".join(map(str, s))
                if k in seen:
                    skipped += 1
                    continue
                seen.add(k)
                batch.append((i, s))
            for r in p.map(_measure_idx, batch, chunksize=4):
                if n_tri >= TARGET_TRIADIC:
                    break
                rows.append(r)
                n_tri += float(r["phi"]) > EPS
            with open(S131, "w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
                w.writeheader()
                w.writerows(rows)
            print(f"  scored {len(rows)} triadic {n_tri}  {time.time() - t:.0f}s load {os.getloadavg()[0]:.1f}", flush=True)
    print(f"computed {len(rows) - len(part)} new seed-131 forms ({n_tri} triadic in all; {skipped} excluded/duplicate draws skipped) in "
          f"{time.time() - t:.2f}s with {jobs} jobs; target {'reached' if n_tri >= TARGET_TRIADIC else 'NOT reached (wall limit)'}")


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    if a.compute:
        gate()
        compute(a.jobs)
        return
    gate()
    rows = {s: load(p) for s, p in ((71, S71), (89, S89), (107, S107), (131, S131))}
    part = load(PARTIAL)
    tri = {s: [r for r in rows[s] if float(r["phi"]) > EPS] for s in rows}
    bad = 0
    for s in SEEDS4:
        r = tri[s][0]
        spec = tuple(map(int, r["spec"].split("-")))
        bad += any(str(v) != r[k] for k, v in measure(spec).items())
    print(f"quick recompute: {4 - bad}/4 rows match (first triadic row of seed 71, seed 89, seed 107, seed 131)")
    P = {s: prep(tri[s], s) for s in tri}
    nt = {s: len(tri[s]) for s in tri}
    ok_dyn = all(dd[0] == int(r["n_attractors"]) and abs(dd[1] - float(r["basin_entropy"])) < 5e-7 and dd[0] - dd[3] == dd[2]
                 for s in P for dd, r in zip(P[s]["dyn"], P[s]["rows"]))
    print(f"counts: seed71 {nt[71]}, seed89 {nt[89]}, seed107 {nt[107]}, seed131 {nt[131]} triadic forms ({len(rows[131])} seed-131 rows scored); attractor count and basin entropy "
          f"recomputed from spec equal the CSV for all {sum(nt.values())}; count - cycles = fixed points: {'PASS' if ok_dyn else 'FAIL'}")
    specs = [r["spec"] for p in PRIOR for r in load(p)] + [r["spec"] for r in rows[131]]
    nodup = len(specs) == len(set(specs))
    print(f"specs across seeds 23, 37, 53, 71, 89, 107 and 131: {len(specs)} rows, duplicates {len(specs) - len(set(specs))}: {'PASS' if nodup else 'FAIL'}")
    replay(rows[131])
    same_prefix = rows[131][:len(part)] == part
    print(f"seed-131 rows replay from the generator random.Random(131) in order (idx and spec); first {len(part)} rows equal the committed #1477 rows (not rescored): "
          f"{'PASS' if same_prefix else 'FAIL'}")
    ok_n = nt[131] == 1500 and (nt[71], nt[89], nt[107]) == (877, 2110, 1800)
    print(f"seed 131 reached its target of 1500 triadic forms: {'PASS' if ok_n else 'FAIL'}")
    if bad or not ok_dyn or not nodup or not same_prefix or not ok_n:
        raise SystemExit("CONTROL FAILED")

    # ---------- seed units ----------
    d = concat([P[71], P[89], P[107], P[131]])
    n71, n89, n107, n131 = (nt[s] for s in SEEDS4)
    off = np.cumsum([0, n71, n89, n107, n131])
    io, _, _ = common_set(d, np.arange(0, off[2]))
    if_, _, _ = common_set(d, np.arange(off[2], off[3]))
    i4, nc131, k131 = common_set(d, np.arange(off[3], off[4]))
    cat = np.concatenate([io, if_, i4])
    units = {}
    for s in SEEDS4:
        sidx = cat[d["seed"][cat] == s]
        cnt_l = collections.Counter(d["f4"][sidx].tolist())
        units[s] = sidx[np.isin(d["f4"][sidx], [k for k, v in cnt_l.items() if v >= MIN_N])]
    ns = {s: len(units[s]) for s in units}
    bs = {s: b_of(d, units[s]) for s in units}
    ok_s = ([ns[s] for s in SEEDS3] == [671, 1840, 1566] and [round(bs[s], 4) for s in SEEDS3] == [-0.1436, -0.0457, -0.0112])
    print(f"control #1494-#1509: seed units {[ns[s] for s in SEEDS3]}, rho(F4,F6) {[round(bs[s], 4) for s in SEEDS3]}: {'PASS' if ok_s else 'FAIL'}")
    if not ok_s:
        raise SystemExit("CONTROL FAILED")
    tri_idx = [np.flatnonzero(d["seed"] == s) for s in SEEDS4]
    ru = build_units(d, tri_idx)
    ok_ru = all(np.array_equal(np.sort(ru[i]), np.sort(units[s])) for i, s in enumerate(SEEDS4))
    print(f"control: unit rule rebuilt on the real triadic forms gives the real seed units {[len(u) for u in ru]}: {'PASS' if ok_ru else 'FAIL'}")
    if not ok_ru:
        raise SystemExit("CONTROL FAILED")
    print(f"seed 131 unit: own common set {nc131} forms, {k131} F4 levels kept, unit {ns[131]} forms, rho(F4,F6) {bs[131]:+.4f}")

    # ---------- three-seed controls (same code path) ----------
    pool3 = np.concatenate([units[s] for s in SEEDS3])
    sizes3 = [ns[s] for s in SEEDS3]
    obs3 = stats_both(d, [units[s] for s in SEEDS3])
    t1, to = units[71][d["f4"][units[71]] >= HIGH], np.concatenate([units[89], units[107]])
    to = to[d["f4"][to] >= HIGH]
    gap = share0(d, t1) - share0(d, to)
    ok_g = (len(t1), len(to)) == (320, 1746) and round(gap, 4) == 0.0842
    print(f"control #1501: high-F4 sets seed 71 {len(t1)}, others {len(to)}; Gap_hi {gap:+.4f}: {'PASS' if ok_g else 'FAIL'}")
    f3 = fixed_runs(d, pool3, sizes3, d["f4"][pool3])
    p3 = {nm: (pval(f3[nm][0], obs3["TA"])[0], pval(f3[nm][1], obs3["TB"])[0]) for nm in f3}
    ok_3 = (round(p3["primary"][1], 4), round(p3["stratified"][1], 4), round(p3["primary"][0], 4), round(p3["stratified"][0], 4)) == (0.0074, 0.0056, 0.0020, 0.0035)
    print(f"control three seeds (71, 89, 107): outcome B p {p3['primary'][1]:.4f} / {p3['stratified'][1]:.4f} (#1505: 0.0074 / 0.0056); "
          f"outcome A p {p3['primary'][0]:.4f} / {p3['stratified'][0]:.4f} (#1509: 0.0020 / 0.0035): {'PASS' if ok_g and ok_3 else 'FAIL'}")
    if not (ok_g and ok_3):
        raise SystemExit("CONTROL FAILED")

    # ---------- four-seed observed ----------
    groups4 = [units[s] for s in SEEDS4]
    obs = stats_both(d, groups4)
    rng = np.random.default_rng(BOOT_SEED)
    boots = []
    for _ in range(N_BOOT):
        rs = [units[s][rng.integers(0, len(units[s]), len(units[s]))] for s in SEEDS4]
        st = stats_both(d, rs)
        oth = np.concatenate([rs[1], rs[2]])
        oh = oth[d["f4"][oth] >= HIGH]
        st["qoth"], st["both"] = share0(d, oh), b_of(d, oth)
        boots.append(st)
    ci = lambda f: pct([f(b) for b in boots])
    for i, s in enumerate(SEEDS4):
        rest_h = np.concatenate([groups4[t][d["f4"][groups4[t]] >= HIGH] for t in range(4) if t != i])
        print(f"(A) seed {s}: unit {ns[s]} forms, high-F4 set {obs['nh'][i]}; share F6=0 {fmt(obs['qs'][i], ci(lambda b: b['qs'][i]))}; rest {share0(d, rest_h):.4f}; "
              f"delta = seed - rest {fmt(obs['dA'][i], ci(lambda b: b['dA'][i]))}")
    for i, s in enumerate(SEEDS4):
        print(f"(B) seed {s}: rho(F4,F6) {fmt(obs['bs'][i], ci(lambda b: b['bs'][i]))}; delta = rest - seed {fmt(obs['dB'][i], ci(lambda b: b['dB'][i]))}")
    mostA, mostB = int(np.argmax(np.abs(obs["dA"]))), int(np.argmax(np.abs(obs["dB"])))
    print(f"T_A = {obs['TA']:.4f} (largest |delta| seed {SEEDS4[mostA]}); T_B = {obs['TB']:.4f} (largest |delta| seed {SEEDS4[mostB]})")

    # ---------- seed-131 resemblance ----------
    oth_h = np.concatenate([units[89], units[107]])
    xoth = {"A": share0(d, oth_h[d["f4"][oth_h] >= HIGH]), "B": b_of(d, oth_h)}
    calls = {}
    for key, nm in (("A", "high-F4 share"), ("B", "rho(F4,F6)")):
        x71, x131 = (obs["qs"][0], obs["qs"][3]) if key == "A" else (obs["bs"][0], obs["bs"][3])
        i = 0 if key == "A" else 1
        fx = (lambda b: b["qs"][3]) if key == "A" else (lambda b: b["bs"][3])
        f7 = (lambda b: b["qs"][0]) if key == "A" else (lambda b: b["bs"][0])
        fo = (lambda b: b["qoth"]) if key == "A" else (lambda b: b["both"])
        c_o = pct([fx(b) - fo(b) for b in boots])
        c_7 = pct([fx(b) - f7(b) for b in boots])
        calls[key] = resemble(x131, x71, xoth[key], c_o, c_7)
        print(f"({key}) seed 131 {nm}: {x131:+.4f}; seed 71 {x71:+.4f}; seeds 89 + 107 {xoth[key]:+.4f}; "
              f"131 - others {fmt(x131 - xoth[key], c_o)}; 131 - 71 {fmt(x131 - x71, c_7)} -> {calls[key]}")

    # ---------- four-seed nulls ----------
    pool = np.concatenate(groups4)
    sizes = [ns[s] for s in SEEDS4]
    f4r = fixed_runs(d, pool, sizes, d["f4"][pool])
    pv = {}
    for nm in ("primary", "stratified"):
        pA, cA = pval(f4r[nm][0], obs["TA"])
        pB, cB = pval(f4r[nm][1], obs["TB"])
        pU = (1 + int((np.abs(f4r[nm][2]) >= abs(obs["dA"][0]) - 1e-15).sum())) / (N_SIM + 1)
        pv[nm] = (pA, pB)
        print(f"(fixed {nm}) four seeds, {N_SIM} partitions: A p = {pA:.4f} ({cA} with T >= T_A; null T median {np.median(f4r[nm][0]):.4f}, 95th percentile {np.percentile(f4r[nm][0], 95):.4f}; "
              f"uncorrected p for seed 71's size {pU:.4f}); B p = {pB:.4f} ({cB} with T >= T_B; null T median {np.median(f4r[nm][1]):.4f}, 95th percentile {np.percentile(f4r[nm][1], 95):.4f})")
    tri_sizes = [nt[s] for s in SEEDS4]
    alltri = np.arange(len(d["phi"]))
    edges = np.cumsum([0] + tri_sizes)
    rng = np.random.default_rng(BOOT_SEED)
    TAs, TBs, skipped, usz, ext = [], [], 0, [], collections.Counter()
    for _ in range(N_SIM):
        perm = rng.permutation(len(alltri))
        parts = [alltri[perm[edges[i]:edges[i + 1]]] for i in range(4)]
        us = build_units(d, parts)
        if any(len(u) < 3 for u in us) or any(len(u[d["f4"][u] >= HIGH]) < 1 for u in us):
            skipped += 1
            continue
        usz.append([len(u) for u in us])
        st = stats_both(d, us)
        TAs.append(st["TA"])
        TBs.append(st["TB"])
        ext[int(np.argmax(np.abs(st["dA"])))] += 1
    usz = np.array(usz)
    pRA, cRA = pval(TAs, obs["TA"])
    pRB, cRB = pval(TBs, obs["TB"])
    print(f"(rebuilt) four seeds, {N_SIM} splits of {len(alltri)} triadic forms into {tri_sizes}; skipped {skipped}; completed {len(TAs)}")
    print("(rebuilt) unit sizes: " + "; ".join(f"pseudo-seed {i + 1} (real {sizes[i]}) median {np.median(usz[:, i]):.0f}, min {usz[:, i].min()}, max {usz[:, i].max()}" for i in range(4)))
    print(f"(rebuilt) A p = {pRA:.4f} ({cRA} of {len(TAs)} with T >= T_A; null T median {np.median(TAs):.4f}, 95th percentile {np.percentile(TAs, 95):.4f}); "
          f"B p = {pRB:.4f} ({cRB} of {len(TBs)} with T >= T_B; null T median {np.median(TBs):.4f}, 95th percentile {np.percentile(TBs, 95):.4f})")
    call_of = lambda p: "OUTLIER" if p < 0.05 else "NO_OUTLIER"
    print(f"calls, outcome A (high-F4 share): fixed primary {call_of(pv['primary'][0])}; stratified {call_of(pv['stratified'][0])}; rebuilt {call_of(pRA)}")
    print(f"calls, outcome B (rho(F4,F6)): fixed primary {call_of(pv['primary'][1])}; stratified {call_of(pv['stratified'][1])}; rebuilt {call_of(pRB)}")

    hs = [
        ("H1", calls["A"] == "LIKE_OTHERS", "seed 131 high-F4 share LIKE_OTHERS"),
        ("H2", calls["B"] != "LIKE_71", "seed 131 rho(F4,F6) not LIKE_71"),
        ("H3", pv["primary"][0] < 0.05, "four-seed A fixed primary p < 0.05"),
        ("H4", mostA == 0, "four-seed A: seed 71 largest |delta|"),
        ("H5", pv["stratified"][0] < 0.05, "four-seed A stratified p < 0.05"),
        ("H6", pRA < 0.05, "four-seed A rebuilt p < 0.05"),
        ("H7", pv["primary"][1] < 0.05, "four-seed B fixed primary p < 0.05"),
        ("H8", mostB == 0, "four-seed B: seed 71 largest |delta|"),
        ("H9", pv["stratified"][1] < 0.05 and pRB < 0.05, "four-seed B stratified and rebuilt p < 0.05"),
        ("H10", pv["primary"][0] <= 0.01, "four-seed A fixed primary p <= 0.01"),
    ]
    for nmv, ok, txt in hs:
        print(f"{nmv}: {'TRUE' if ok else 'FALSE'} ({txt})")
    print(f"summary: A fixed primary {call_of(pv['primary'][0])}, stratified {call_of(pv['stratified'][0])}, rebuilt {call_of(pRA)}; "
          f"B fixed primary {call_of(pv['primary'][1])}, stratified {call_of(pv['stratified'][1])}, rebuilt {call_of(pRB)}; "
          f"seed 131 A {calls['A']}, B {calls['B']}; {sum(ok for _, ok, _ in hs)}/{len(hs)} hypotheses true")


if __name__ == "__main__":
    main()
