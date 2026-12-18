"""ergodic_n4_phi_fixed_masks: which of F4 and F9 masks Φ's link to fixed points?

python org_frontier/studies/ergodic_n4_phi_fixed_masks/study.py --quick
Reuses results/seed71_stream.csv and results/seed89_stream.csv (copied unchanged from #1468); no PyPhi scoring.
Hypotheses, strata rule and predictions fixed in hypotheses.md (commit 965a6f74) before this file existed.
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
S71, S89 = os.path.join(RES, "seed71_stream.csv"), os.path.join(RES, "seed89_stream.csv")
LABELS = ("W", "S", "C", "D")
BOOT_SEED, N_BOOT, EPS = 11, 2000, 1e-6
MIN_CELL, MIN_CELL_C3 = 30, 30


def rules_of(spec):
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


def dynamics(spec):
    """(attractor count, basin entropy, fixed points, cycles, mean cycle length (NaN if none), P2, L3)."""
    atts = find_attractors(next_map(rules_of(spec), 4))
    ent = -sum((len(b) / 16) * math.log2(len(b) / 16) for _, b in atts if b)
    cyc = [len(c) for c, _ in atts if len(c) >= 2]
    return (len(atts), ent, len(atts) - len(cyc), len(cyc),
            sum(cyc) / len(cyc) if cyc else float("nan"),
            sum(1 for x in cyc if x == 2), sum(1 for x in cyc if x >= 3))


def f4_f9(spec):
    """F4 net sensitivity and F9 n_negative_mutual_pairs, definitions as in #1461-#1466."""
    sens, edge = 0.0, {}
    for j, t in enumerate(spec):
        f = [(t >> x) & 1 for x in range(8)]
        sens += sum(f[x] != f[x ^ (1 << i)] for x in range(8) for i in range(3)) / 8
        o = [i for i in range(4) if i != j]
        for k in range(3):
            d = {f[x | (1 << k)] - f[x] for x in range(8) if not (x >> k) & 1}
            edge[(j, o[k])] = None if d == {0} else 1 if d <= {0, 1} else -1 if d <= {0, -1} else 0
    f9 = 0
    for i in range(4):
        for j in range(i + 1, 4):
            a, b = edge[(i, j)], edge[(j, i)]
            f9 += a is not None and b is not None and a != 0 and b != 0 and a * b == -1
    return sens, int(f9)


def gate():
    m = classify_rules(rules_memoryless())
    s = classify_rules(rules_sticky())
    ok = (m.structure == "triadic" and abs(m.max_phi - 2) < 1e-6
          and s.structure == "dyadic" and abs(s.max_phi) < 1e-9)
    print(f"gate: memoryless {m.structure} Φ={m.max_phi:.6f}; sticky {s.structure} Φ={s.max_phi:.6f}  "
          f"{'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("GATE FAILED")


def load(path):
    with open(path) as fh:
        return list(csv.DictReader(fh))


def pct(xs):
    lo, hi = np.nanpercentile(xs, [2.5, 97.5])
    return float(lo), float(hi)


def pearson(a, b):
    a, b = a - a.mean(), b - b.mean()
    d = math.sqrt(float((a * a).sum() * (b * b).sum()))
    return float((a * b).sum() / d) if d > 0 else 0.0


def rho(a, b):
    return pearson(rankdata(a), rankdata(b))


def f2_f3_f7(spec):
    """F2 n_canalizing, F3 as the integer 32*mean_bias = sum over nodes of |#ones - 4|, F7 n_unate_nodes."""
    f2 = f3 = f7 = 0
    for t in spec:
        f = [(t >> x) & 1 for x in range(8)]
        const = t in (0, 255)
        f2 += (not const) and any(len({f[x] for x in range(8) if ((x >> i) & 1) == v}) == 1
                                  for i in range(3) for v in (0, 1))
        f3 += abs(sum(f) - 4)
        signs = []
        for k in range(3):
            d = {f[x | (1 << k)] - f[x] for x in range(8) if not (x >> k) & 1}
            signs.append(None if d == {0} else 1 if d <= {0, 1} else -1 if d <= {0, -1} else 0)
        f7 += all(s != 0 for s in signs)
    return int(f2), int(f3), int(f7)


def codes(*cols):
    m = np.stack(cols, axis=1)
    return np.unique(m, axis=0, return_inverse=True)[1].reshape(-1)


def segments(lab):
    order = np.argsort(lab, kind="stable")
    ls = lab[order]
    return order, np.split(np.arange(len(ls)), np.flatnonzero(np.diff(ls)) + 1)


def pooled(x, y, lab, per=False):
    order, segs = segments(lab)
    xs, ys = x[order], y[order]
    cx, cy, rs, ns = [], [], [], []
    for s in segs:
        rx, ry = rankdata(xs[s]), rankdata(ys[s])
        rx, ry = rx - rx.mean(), ry - ry.mean()
        cx.append(rx)
        cy.append(ry)
        if per:
            d = math.sqrt(float((rx * rx).sum() * (ry * ry).sum()))
            rs.append(float((rx * ry).sum() / d) if d > 0 else float("nan"))
            ns.append(len(s))
    r = pearson(np.concatenate(cx), np.concatenate(cy))
    return (r, rs, ns, [int(lab[order][s[0]]) for s in segs]) if per else r


def cochran(per, ns):
    pairs = [(r, n) for r, n in zip(per, ns) if not math.isnan(r)]
    z = np.arctanh(np.clip([r for r, _ in pairs], -0.999999, 0.999999))
    w = (np.array([n for _, n in pairs]) - 3) / 1.06
    zb = (w * z).sum() / w.sum()
    q = float((w * (z - zb) ** 2).sum())
    return q, float(chi2.sf(q, len(pairs) - 1)), len(pairs)


def fmt(v, c):
    return f"{v:+.4f} [{c[0]:+.4f}, {c[1]:+.4f}]"


def run_set(phi, f6, schemes, diffs):
    """schemes: name -> label array on the same forms. Returns obs, ci, per-scheme descriptive, diff obs/ci."""
    rng = np.random.default_rng(BOOT_SEED)
    obs = {k: pooled(phi, f6, lab) for k, lab in schemes.items()}
    draws = {k: [] for k in schemes}
    n = len(phi)
    for _ in range(N_BOOT):
        i = rng.integers(0, n, n)
        for k, lab in schemes.items():
            draws[k].append(pooled(phi[i], f6[i], lab[i]))
    ci = {k: pct(v) for k, v in draws.items()}
    dobs = {(a, b): obs[a] - obs[b] for a, b in diffs}
    dci = {(a, b): pct(np.array(draws[a]) - np.array(draws[b])) for a, b in diffs}
    desc = {}
    for k, lab in schemes.items():
        r, rs, ns, ls = pooled(phi, f6, lab, per=True)
        defined = [v for v in rs if not math.isnan(v)]
        npos = sum(1 for v in defined if v > 0)
        q, p, k1 = cochran(rs, ns) if len(defined) > 1 else (float("nan"), float("nan"), len(defined))
        desc[k] = dict(strata=len(rs), defined=len(defined), pos=npos, neg=sum(1 for v in defined if v < 0),
                       share=npos / len(defined), q=q, p=p, rs=rs, ns=ns, ls=ls)
    return obs, ci, desc, dobs, dci


def show(tag, forms, obs, ci, desc, dobs, dci, names):
    print(f"{tag}: forms={forms}")
    for k in names:
        d = desc[k]
        print(f"{tag} {k}: pooled rho(phi,F6)={fmt(obs[k], ci[k])}; strata={d['strata']} defined={d['defined']} "
              f"positive={d['pos']} negative={d['neg']} share positive={d['share']:.4f}; "
              f"Cochran Q={d['q']:.4f} df={d['defined'] - 1} p={d['p']:.4f}")
    for (a, b), v in dobs.items():
        print(f"{tag} paired {a} - {b} = {fmt(v, dci[(a, b)])}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="accepted for CI parity; the full analysis always runs")
    ap.parse_args()
    gate()
    s71, s89 = load(S71), load(S89)
    tri = lambda rows: [r for r in rows if float(r["phi"]) > EPS]  # noqa: E731
    t71, t89 = tri(s71), tri(s89)
    bad = 0
    for r in (t71[0], t89[0]):
        spec = tuple(map(int, r["spec"].split("-")))
        bad += any(str(v) != r[k] for k, v in measure(spec).items())
    print(f"quick recompute: {2 - bad}/2 rows match (first triadic row of seed 71 and seed 89)")
    if bad:
        raise SystemExit("QUICK MISMATCH")
    pool = t71 + t89
    specs = [tuple(map(int, r["spec"].split("-"))) for r in pool]
    dyn = [dynamics(s) for s in specs]
    ok = (len(t71), len(t89), len(pool), len({r["spec"] for r in pool})) == (877, 2110, 2987, 2987)
    ok = ok and all(d[0] == int(r["n_attractors"]) and abs(d[1] - float(r["basin_entropy"])) < 5e-7
                    for d, r in zip(dyn, pool))
    ok2 = all(d[0] - d[3] == d[2] for d in dyn)
    print(f"counts: seed71 {len(t71)}, seed89 {len(t89)}, pooled triadic {len(pool)}; attractor count and basin "
          f"entropy recomputed from spec equal the CSV for all {len(pool)}: {'PASS' if ok else 'FAIL'}; "
          f"attractor count - cycles = fixed points for all: {'PASS' if ok2 else 'FAIL'}")
    if not (ok and ok2):
        raise SystemExit("COUNT/RECOMPUTE CHECK FAILED")
    phi = np.array([float(r["phi"]) for r in pool])
    ff = [f4_f9(s) for s in specs]
    f4lev = np.round(np.array([a for a, _ in ff]) * 8).astype(int)
    f9 = np.array([b for _, b in ff])
    f2, f3, f7 = (np.array(v) for v in zip(*[f2_f3_f7(s) for s in specs]))
    f6 = np.array([d[2] for d in dyn], float)
    c0 = round(rho(phi, f6), 4)
    print(f"control unstratified (all forms): rho(phi,F6)={c0:.4f}: {'PASS' if c0 == 0.0282 else 'FAIL'}")
    joint = codes(f4lev, f9)
    cj = collections.Counter(joint.tolist())
    common = np.isin(joint, [k for k, v in cj.items() if v >= MIN_CELL])
    cph, cf6 = phi[common], f6[common]
    zero = np.zeros(common.sum(), int)
    lab = {"UN": zero, "F4": codes(f4lev[common]), "F9": codes(f9[common]), "JOINT": codes(f4lev[common], f9[common])}
    print(f"cells: 27 expected; joint cells with >= {MIN_CELL} forms: {sum(1 for v in cj.values() if v >= MIN_CELL)} "
          f"covering {int(common.sum())} forms")
    print(f"common set: F4 levels {len(set(f4lev[common].tolist()))} (min forms {min(collections.Counter(f4lev[common].tolist()).values())}), "
          f"F9 values {sorted(set(f9[common].tolist()))}")
    diffs = [("F4", "UN"), ("F9", "UN"), ("F4", "F9"), ("JOINT", "F4"), ("JOINT", "F9"), ("JOINT", "UN")]
    obs, ci, desc, dobs, dci = run_set(cph, cf6, lab, diffs)
    ctrl = (int(common.sum()), round(obs["JOINT"], 4), round(obs["UN"], 4)) == (2629, 0.0853, 0.0406)
    print(f"control #1468 reproduced: 27 cells, 2629 forms, joint pooled rho(phi,F6)={obs['JOINT']:+.4f}, "
          f"unstratified on same forms={obs['UN']:+.4f}: {'PASS' if ctrl else 'FAIL'}")
    if not (c0 == 0.0282 and ctrl):
        raise SystemExit("CONTROL FAILED")
    show("(primary, common set)", int(common.sum()), obs, ci, desc, dobs, dci, ["UN", "F4", "F9", "JOINT"])
    for nm in ("F4", "F9"):
        d = desc[nm]
        for lv, r, n in zip(d["ls"], d["rs"], d["ns"]):
            name = f"F4={sorted(set(f4lev[common].tolist()))[lv] / 8:.3f}" if nm == "F4" else f"F9={sorted(set(f9[common].tolist()))[lv]}"
            print(f"(primary) {nm} stratum {name} n={n}: rho_s={'nan' if math.isnan(r) else format(r, '+.3f')}")
    # call
    masks4, masks9 = dci[("F4", "UN")][0] > 0, dci[("F9", "UN")][0] > 0
    callv = "BOTH" if masks4 and masks9 else "F4_ONLY" if masks4 else "F9_ONLY" if masks9 else "NEITHER_ALONE"
    jn = dci[("JOINT", "F4")][0] > 0 and dci[("JOINT", "F9")][0] > 0
    print(f"masking call: {callv}{'; JOINT_NEEDED' if jn else '; joint not needed'}")
    # secondary
    fcols = {"S1": (f2,), "S2": (f3,), "S3": (f7,), "S4": (f2, f3, f7)}
    sec = {}
    for nm, cols in fcols.items():
        sl = codes(f4lev[common], f9[common], *[c[common] for c in cols])
        cnt = collections.Counter(sl.tolist())
        used = np.isin(sl, [k for k, v in cnt.items() if v >= MIN_CELL])
        sub = {"UN": np.zeros(int(used.sum()), int), "JOINT": lab["JOINT"][used], nm: sl[used]}
        o2, c2, d2, do2, dc2 = run_set(cph[used], cf6[used], sub, [(nm, "JOINT"), (nm, "UN")])
        print(f"(secondary) {nm}: cells with >= {MIN_CELL} forms {sum(1 for v in cnt.values() if v >= MIN_CELL)} of "
              f"{len(cnt)}, covering {int(used.sum())} forms")
        show(f"(secondary {nm})", int(used.sum()), o2, c2, d2, do2, dc2, ["UN", "JOINT", nm])
        sec[nm] = dc2[(nm, "JOINT")]
    # supplement: single-feature strata on the full pool
    for nm, col in (("F4", f4lev), ("F9", f9)):
        sl = codes(col)
        cnt = collections.Counter(sl.tolist())
        used = np.isin(sl, [k for k, v in cnt.items() if v >= MIN_CELL])
        sub = {"UN": np.zeros(int(used.sum()), int), nm: sl[used]}
        o2, c2, d2, do2, dc2 = run_set(phi[used], f6[used], sub, [(nm, "UN")])
        show(f"(supplement full pool {nm}-only)", int(used.sum()), o2, c2, d2, do2, dc2, ["UN", nm])
    hs = {"H1": ci["F4"][0] > 0, "H2": obs["F4"] >= 0.06, "H3": masks4, "H4": masks9,
          "H5": dci[("F4", "F9")][0] > 0, "H6": dci[("JOINT", "F4")][0] > 0, "H7": dci[("JOINT", "F9")][0] > 0,
          "H8": desc["F4"]["share"] >= 0.70, "H9": desc["F4"]["p"] >= 0.05, "H10": desc["F9"]["share"] >= 0.70,
          "H11": desc["F9"]["p"] >= 0.05,
          "H12": all(sec[k][0] <= 0 <= sec[k][1] for k in ("S1", "S2", "S3"))}
    for h, v in hs.items():
        print(f"{h}: {'TRUE' if v else 'FALSE'}")


if __name__ == "__main__":
    main()
