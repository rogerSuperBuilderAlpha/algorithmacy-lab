"""ergodic_n4_sixth_seed: score a sixth fresh seed (139) to 1,500 triadic forms; six-seed and without-seed-71 high-F4 max-deviation calibrations.

python org_frontier/studies/ergodic_n4_sixth_seed/study.py --compute --jobs 2   # scores seed 139 (resumes from results/seed139_stream.csv if it exists)
python org_frontier/studies/ergodic_n4_sixth_seed/study.py --quick              # reanalysis of the committed scores; scores nothing; no timing printed
Seed, target, units, nulls, calls and hypotheses were fixed in hypotheses.md (pushed to this branch as commit b98fd012) before any seed-139 form was scored.
results/seed71_stream.csv, seed89_stream.csv, seed107_stream.csv, seed131_stream.csv, seed139_stream.csv and seed{23,37,53}_forms.csv are copied unchanged from #1536.
No node feature, function class, loop-sign or basin statistic is used.
"""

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
S71, S89, S107, S131, S137, S139 = (os.path.join(RES, f"seed{s}_stream.csv") for s in (71, 89, 107, 131, 137, 139))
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
SEED, TARGET_TRIADIC, CHUNK, WALL_S, LOAD_MAX = 139, 1500, 120, 3 * 3600, 20
HIGH = 50  # F4 >= 6.25 (8*F4)
SEEDS6 = (71, 89, 107, 131, 137, 139)
SEEDS5 = (71, 89, 107, 131, 137)
SEEDS4 = (71, 89, 107, 131)
SEEDS3 = (71, 89, 107)
PRIOR = [os.path.join(RES, f) for f in ("seed23_forms.csv", "seed37_forms.csv", "seed53_forms.csv", "seed71_stream.csv", "seed89_stream.csv", "seed107_stream.csv", "seed131_stream.csv", "seed137_stream.csv")]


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
    rows = load(S139) if os.path.exists(S139) else []
    gen, seen, skipped = replay(rows)
    n_tri = sum(float(r["phi"]) > EPS for r in rows)
    n0 = len(rows)
    print(f"resume: {n0} existing seed-139 rows replayed from the generator ({n_tri} triadic); not rescored", flush=True)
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
            with open(S139, "w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
                w.writeheader()
                w.writerows(rows)
            print(f"  scored {len(rows)} triadic {n_tri}  {time.time() - t:.0f}s load {os.getloadavg()[0]:.1f}", flush=True)
    print(f"computed {len(rows) - n0} new seed-139 forms ({n_tri} triadic in all; {skipped} excluded/duplicate draws skipped) in "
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


def build_units(d, parts, old=True):
    """unit rule on pseudo-seeds: samples are OLD = parts 0 + 1, then each further part its own sample."""
    K = len(parts)
    samples = ([[0, 1]] + [[g] for g in range(2, K)]) if old else [[g] for g in range(K)]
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


def fixed_runs(d, pool, sizes, lv_pool, names=("primary", "stratified")):
    """primary then stratified null with one default_rng(11); both outcomes on every split."""
    K = len(sizes)
    seed_of = np.concatenate([np.full(sizes[i], i) for i in range(K)])
    edges = np.cumsum([0] + list(sizes))
    rng = np.random.default_rng(BOOT_SEED)
    out = {}
    for nm in names:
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


def analyze_set(label, seeds, d, fixed_units, reb_units, tri_idx, old):
    """max-deviation calibration for a set of seeds: fixed primary, fixed stratified (one default_rng(11)), rebuilt (fresh default_rng(11))."""
    K = len(seeds)
    obs = stats_both(d, fixed_units)
    sizes = [len(u) for u in fixed_units]
    pool = np.concatenate(fixed_units)
    f = fixed_runs(d, pool, sizes, d["f4"][pool])
    pv = {}
    for nm in ("primary", "stratified"):
        pA, cA = pval(f[nm][0], obs["TA"])
        pB, cB = pval(f[nm][1], obs["TB"])
        pv[nm] = (pA, pB)
        print(f"[{label}] (fixed {nm}) {K} seeds, {N_SIM} partitions: A p = {pA:.4f} ({cA} with T >= T_A; null T median {np.median(f[nm][0]):.4f}, 95th percentile {np.percentile(f[nm][0], 95):.4f}); "
              f"B p = {pB:.4f} ({cB} with T >= T_B; null T median {np.median(f[nm][1]):.4f}, 95th percentile {np.percentile(f[nm][1], 95):.4f})")
    obr = stats_both(d, reb_units)
    tri_sizes = [len(t) for t in tri_idx]
    alltri = np.concatenate(tri_idx)
    edges = np.cumsum([0] + tri_sizes)
    rng = np.random.default_rng(BOOT_SEED)
    TAs, TBs, skipped, usz = [], [], 0, []
    for _ in range(N_SIM):
        perm = rng.permutation(len(alltri))
        parts = [alltri[perm[edges[i]:edges[i + 1]]] for i in range(K)]
        us = build_units(d, parts, old)
        if any(len(u) < 3 for u in us) or any(len(u[d["f4"][u] >= HIGH]) < 1 for u in us):
            skipped += 1
            continue
        usz.append([len(u) for u in us])
        st = stats_both(d, us)
        TAs.append(st["TA"])
        TBs.append(st["TB"])
    usz = np.array(usz)
    pRA, cRA = pval(TAs, obr["TA"])
    pRB, cRB = pval(TBs, obr["TB"])
    print(f"[{label}] (rebuilt) {K} seeds, {N_SIM} splits of {len(alltri)} triadic forms into {tri_sizes}; skipped {skipped}; completed {len(TAs)}")
    print(f"[{label}] (rebuilt) real rebuilt units {[len(u) for u in reb_units]}; unit sizes in the splits: " + "; ".join(
        f"pseudo-seed {i + 1} median {np.median(usz[:, i]):.0f}, min {usz[:, i].min()}, max {usz[:, i].max()}" for i in range(K)))
    print(f"[{label}] (rebuilt) A p = {pRA:.4f} ({cRA} of {len(TAs)} with T >= T_A = {obr['TA']:.4f}; null T median {np.median(TAs):.4f}, 95th percentile {np.percentile(TAs, 95):.4f}); "
          f"B p = {pRB:.4f} ({cRB} of {len(TBs)} with T >= T_B = {obr['TB']:.4f}; null T median {np.median(TBs):.4f}, 95th percentile {np.percentile(TBs, 95):.4f})")
    call_of = lambda p: "OUTLIER" if p < 0.05 else "NO_OUTLIER"
    mA, mB = int(np.argmax(np.abs(obs["dA"]))), int(np.argmax(np.abs(obs["dB"])))
    mAr, mBr = int(np.argmax(np.abs(obr["dA"]))), int(np.argmax(np.abs(obr["dB"])))
    print(f"[{label}] T_A = {obs['TA']:.4f} (largest |delta| seed {seeds[mA]}), T_B = {obs['TB']:.4f} (largest |delta| seed {seeds[mB]}); rebuilt units: largest |delta| A seed {seeds[mAr]}, B seed {seeds[mBr]}")
    print(f"[{label}] calls, outcome A (high-F4 share): fixed primary {call_of(pv['primary'][0])}; stratified {call_of(pv['stratified'][0])}; rebuilt {call_of(pRA)}")
    print(f"[{label}] calls, outcome B (rho(F4,F6)): fixed primary {call_of(pv['primary'][1])}; stratified {call_of(pv['stratified'][1])}; rebuilt {call_of(pRB)}")
    return dict(obs=obs, obr=obr, pv=pv, pRA=pRA, pRB=pRB, mA=mA, mB=mB, call_of=call_of)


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
    PATHS = {71: S71, 89: S89, 107: S107, 131: S131, 137: S137, 139: S139}
    rows = {s: load(PATHS[s]) for s in SEEDS6}
    tri = {s: [r for r in rows[s] if float(r["phi"]) > EPS] for s in rows}
    bad = 0
    for s in SEEDS6:
        r = tri[s][0]
        spec = tuple(map(int, r["spec"].split("-")))
        bad += any(str(v) != r[k] for k, v in measure(spec).items())
    print(f"quick recompute: {6 - bad}/6 rows match (first triadic row of seeds 71, 89, 107, 131, 137, 139)")
    P = {s: prep(tri[s], s) for s in tri}
    nt = {s: len(tri[s]) for s in tri}
    ok_dyn = all(dd[0] == int(r["n_attractors"]) and abs(dd[1] - float(r["basin_entropy"])) < 5e-7 and dd[0] - dd[3] == dd[2]
                 for s in P for dd, r in zip(P[s]["dyn"], P[s]["rows"]))
    print(f"counts: seed71 {nt[71]}, seed89 {nt[89]}, seed107 {nt[107]}, seed131 {nt[131]}, seed137 {nt[137]}, seed139 {nt[139]} triadic forms ({len(rows[139])} seed-139 rows scored); "
          f"attractor count and basin entropy recomputed from spec equal the CSV for all {sum(nt.values())}; count - cycles = fixed points: {'PASS' if ok_dyn else 'FAIL'}")
    specs = [r["spec"] for p in PRIOR for r in load(p)] + [r["spec"] for r in rows[139]]
    nodup = len(specs) == len(set(specs))
    print(f"specs across seeds 23, 37, 53, 71, 89, 107, 131, 137 and 139: {len(specs)} rows, duplicates {len(specs) - len(set(specs))}: {'PASS' if nodup else 'FAIL'}")
    replay(rows[139])
    print("seed-139 rows replay from the generator random.Random(139) in order (idx and spec): PASS")
    ok_n = tuple(nt[s] for s in SEEDS6) == (877, 2110, 1800, 1500, 1500, 1500)
    print(f"seed 139 reached its target of 1500 triadic forms: {'PASS' if ok_n else 'FAIL'}")
    if bad or not ok_dyn or not nodup or not ok_n:
        raise SystemExit("CONTROL FAILED")

    # ---------- seed units (independent path, as #1519) ----------
    d = concat([P[s] for s in SEEDS6])
    off = np.cumsum([0] + [nt[s] for s in SEEDS6])
    tri_idx = [np.arange(off[i], off[i + 1]) for i in range(6)]
    cs = [common_set(d, np.arange(0, off[2])), common_set(d, tri_idx[2]), common_set(d, tri_idx[3]), common_set(d, tri_idx[4]), common_set(d, tri_idx[5])]
    cat = np.concatenate([c[0] for c in cs])
    units = {}
    for s in SEEDS6:
        sidx = cat[d["seed"][cat] == s]
        cnt_l = collections.Counter(d["f4"][sidx].tolist())
        units[s] = sidx[np.isin(d["f4"][sidx], [k for k, v in cnt_l.items() if v >= MIN_N])]
    ns = {s: len(units[s]) for s in units}
    bs = {s: b_of(d, units[s]) for s in units}
    ok_s = ([ns[s] for s in SEEDS5] == [671, 1840, 1566, 1173, 1142] and [round(bs[s], 4) for s in SEEDS5] == [-0.1436, -0.0457, -0.0112, -0.0736, 0.0015])
    print(f"control #1519: seed units {[ns[s] for s in SEEDS5]}, rho(F4,F6) {[round(bs[s], 4) for s in SEEDS5]}: {'PASS' if ok_s else 'FAIL'}")
    ru = build_units(d, tri_idx)
    ok_ru = all(np.array_equal(np.sort(ru[i]), np.sort(units[s])) for i, s in enumerate(SEEDS6))
    print(f"control: unit rule rebuilt on the real triadic forms gives the real seed units {[len(u) for u in ru]}: {'PASS' if ok_ru else 'FAIL'}")
    rb5 = build_units(d, tri_idx[1:], False)
    ok_rb = [len(u) for u in rb5[:4]] == [1815, 1566, 1173, 1142]
    print(f"control #1532: units rebuilt without seed 71 (each seed its own sample) {[len(u) for u in rb5]}; first four equal 1815 / 1566 / 1173 / 1142: {'PASS' if ok_rb else 'FAIL'}")
    if not (ok_s and ok_ru and ok_rb):
        raise SystemExit("CONTROL FAILED")
    print(f"seed 139 unit: own common set {cs[4][1]} forms, {cs[4][2]} F4 levels kept, unit {ns[139]} forms, rho(F4,F6) {bs[139]:+.4f}")

    # ---------- #1519 five-seed reproduction and #1527 four-seed control (same code path) ----------
    pool5 = np.concatenate([units[s] for s in SEEDS5])
    obs5 = stats_both(d, [units[s] for s in SEEDS5])
    f5c = fixed_runs(d, pool5, [ns[s] for s in SEEDS5], d["f4"][pool5])
    p5 = {nm: (pval(f5c[nm][0], obs5["TA"])[0], pval(f5c[nm][1], obs5["TB"])[0]) for nm in f5c}
    ok_5 = (round(p5["primary"][0], 4), round(p5["stratified"][0], 4), round(p5["primary"][1], 4), round(p5["stratified"][1], 4)) == (0.0013, 0.0011, 0.0090, 0.0068)
    print(f"control five seeds (71, 89, 107, 131, 137): outcome A p {p5['primary'][0]:.4f} / {p5['stratified'][0]:.4f} (#1519: 0.0013 / 0.0011); "
          f"outcome B p {p5['primary'][1]:.4f} / {p5['stratified'][1]:.4f} (#1519: 0.0090 / 0.0068): {'PASS' if ok_5 else 'FAIL'}")
    S4 = (89, 107, 131, 137)
    pool4 = np.concatenate([units[s] for s in S4])
    obs4 = stats_both(d, [units[s] for s in S4])
    f4c = fixed_runs(d, pool4, [ns[s] for s in S4], d["f4"][pool4], ("primary",))
    p4 = (pval(f4c["primary"][0], obs4["TA"])[0], pval(f4c["primary"][1], obs4["TB"])[0])
    ok_4 = (round(p4[0], 4), round(p4[1], 4)) == (0.3347, 0.3006)
    print(f"control four seeds without seed 71 (89, 107, 131, 137), fixed primary: A p {p4[0]:.4f} (#1527: 0.3347); B p {p4[1]:.4f} (#1527: 0.3006): {'PASS' if ok_4 else 'FAIL'}")
    if not (ok_5 and ok_4):
        raise SystemExit("CONTROL FAILED")

    # ---------- six-seed observed, bootstrap ----------
    K = 6
    groups6 = [units[s] for s in SEEDS6]
    obs = stats_both(d, groups6)
    rng = np.random.default_rng(BOOT_SEED)
    boots = []
    for _ in range(N_BOOT):
        rs = [units[s][rng.integers(0, len(units[s]), len(units[s]))] for s in SEEDS6]
        st = stats_both(d, rs)
        oth = np.concatenate([rs[1], rs[2], rs[3], rs[4]])
        oh = oth[d["f4"][oth] >= HIGH]
        st["qoth"], st["both"] = share0(d, oh), b_of(d, oth)
        boots.append(st)
    ci = lambda f: pct([f(b) for b in boots])
    for i, s in enumerate(SEEDS6):
        rest_h = np.concatenate([groups6[t][d["f4"][groups6[t]] >= HIGH] for t in range(K) if t != i])
        print(f"(A) seed {s}: unit {ns[s]} forms, high-F4 set {obs['nh'][i]}; share F6=0 {fmt(obs['qs'][i], ci(lambda b: b['qs'][i]))}; rest {share0(d, rest_h):.4f}; "
              f"delta = seed - rest {fmt(obs['dA'][i], ci(lambda b: b['dA'][i]))}")
    for i, s in enumerate(SEEDS6):
        print(f"(B) seed {s}: rho(F4,F6) {fmt(obs['bs'][i], ci(lambda b: b['bs'][i]))}; delta = rest - seed {fmt(obs['dB'][i], ci(lambda b: b['dB'][i]))}")

    # ---------- seed-139 resemblance ----------
    oth_u = np.concatenate([units[s] for s in S4])
    xoth = {"A": share0(d, oth_u[d["f4"][oth_u] >= HIGH]), "B": b_of(d, oth_u)}
    calls = {}
    for key, nm in (("A", "high-F4 share"), ("B", "rho(F4,F6)")):
        x71, x139 = (obs["qs"][0], obs["qs"][5]) if key == "A" else (obs["bs"][0], obs["bs"][5])
        fx = (lambda b: b["qs"][5]) if key == "A" else (lambda b: b["bs"][5])
        f7 = (lambda b: b["qs"][0]) if key == "A" else (lambda b: b["bs"][0])
        fo = (lambda b: b["qoth"]) if key == "A" else (lambda b: b["both"])
        c_o = pct([fx(b) - fo(b) for b in boots])
        c_7 = pct([fx(b) - f7(b) for b in boots])
        calls[key] = resemble(x139, x71, xoth[key], c_o, c_7)
        print(f"({key}) seed 139 {nm}: {x139:+.4f}; seed 71 {x71:+.4f}; seeds 89 + 107 + 131 + 137 {xoth[key]:+.4f}; "
              f"139 - others {fmt(x139 - xoth[key], c_o)}; 139 - 71 {fmt(x139 - x71, c_7)} -> {calls[key]}")
    allfour = np.concatenate([units[s] for s in SEEDS6[1:]])
    print(f"ordinary pool with seed 139 (seeds 89, 107, 131, 137, 139): high-F4 share {share0(d, allfour[d['f4'][allfour] >= HIGH]):.4f}, rho(F4,F6) {b_of(d, allfour):+.4f}")

    # ---------- the two calibrations ----------
    R6 = analyze_set("six seeds", SEEDS6, d, groups6, ru, tri_idx, True)
    S5 = SEEDS6[1:]
    R5 = analyze_set("without seed 71", S5, d, [units[s] for s in S5], rb5, tri_idx[1:], False)
    print(f"[without seed 71] fixed-unit values: A shares {[round(x, 4) for x in R5['obs']['qs']]}; B rho {[round(x, 4) for x in R5['obs']['bs']]}; rebuilt units {[len(u) for u in rb5]}: "
          f"A shares {[round(x, 4) for x in R5['obr']['qs']]}; B rho {[round(x, 4) for x in R5['obr']['bs']]}")

    co = R6["call_of"]
    hs = [
        ("H1", 0.27 <= obs["qs"][5] <= 0.35, "seed 139 high-F4 share in [0.27, 0.35]"),
        ("H2", obs["qs"][5] < 0.352, "seed 139 share closer to 0.307 than 0.397 (< 0.352)"),
        ("H3", calls["A"] == "LIKE_OTHERS", "seed 139 high-F4 share LIKE_OTHERS"),
        ("H4", -0.10 <= obs["bs"][5] <= 0.04, "seed 139 rho(F4,F6) in [-0.10, +0.04]"),
        ("H5", calls["B"] != "LIKE_71", "seed 139 rho(F4,F6) not LIKE_71"),
        ("H6", R6["pv"]["primary"][0] < 0.05, "six-seed A fixed primary p < 0.05"),
        ("H7", SEEDS6[R6["mA"]] == 71, "six-seed A: seed 71 largest |delta|"),
        ("H8", R6["pv"]["primary"][1] < 0.05, "six-seed B fixed primary p < 0.05"),
        ("H9", SEEDS6[R6["mB"]] == 71, "six-seed B: seed 71 largest |delta|"),
        ("H10", R6["pv"]["stratified"][0] < 0.05 and R6["pRA"] < 0.05, "six-seed A stratified and rebuilt p < 0.05"),
        ("H11", R5["pv"]["primary"][0] >= 0.05, "without seed 71, A fixed primary p >= 0.05"),
        ("H12", R5["pv"]["primary"][1] >= 0.05, "without seed 71, B fixed primary p >= 0.05"),
        ("H13", R6["pv"]["primary"][0] <= 0.01, "six-seed A fixed primary p <= 0.01"),
    ]
    for nmv, ok, txt in hs:
        print(f"{nmv}: {'TRUE' if ok else 'FALSE'} ({txt})")
    print(f"summary: six seeds A fixed primary {co(R6['pv']['primary'][0])}, stratified {co(R6['pv']['stratified'][0])}, rebuilt {co(R6['pRA'])}; "
          f"B fixed primary {co(R6['pv']['primary'][1])}, stratified {co(R6['pv']['stratified'][1])}, rebuilt {co(R6['pRB'])}; "
          f"without seed 71 A {co(R5['pv']['primary'][0])} / {co(R5['pv']['stratified'][0])} / {co(R5['pRA'])}, B {co(R5['pv']['primary'][1])} / {co(R5['pv']['stratified'][1])} / {co(R5['pRB'])}; "
          f"seed 139 A {calls['A']}, B {calls['B']}; {sum(ok for _, ok, _ in hs)}/{len(hs)} hypotheses true")


if __name__ == "__main__":
    main()
