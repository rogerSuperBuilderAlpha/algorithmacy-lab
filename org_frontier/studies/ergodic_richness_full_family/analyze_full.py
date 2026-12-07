"""ergodic_richness_full_family: B5's rank test on the complete 4,096-form three-node family.

python org_frontier/studies/ergodic_richness_full_family/analyze_full.py --compute --jobs 4  # write results/forms.csv
python org_frontier/studies/ergodic_richness_full_family/analyze_full.py                     # analyse committed CSV
python org_frontier/studies/ergodic_richness_full_family/analyze_full.py --ci                # + recompute the 256 strict rows
Hypotheses fixed in hypotheses.md (commit 5c032a96) before this file existed.
"""

from __future__ import annotations

import argparse
import csv
import math
import os
import sys
import time
from multiprocessing import Pool

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
from scipy.stats import spearmanr  # noqa: E402

from org_frontier.classifier.classifier import PHI_EPS, classify_rules  # noqa: E402
from org_frontier.ergodicity._boolean_ergo import (  # noqa: E402
    find_attractors, next_map, rules_memoryless, rules_sticky,
)

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "results", "forms.csv")
FIELDS = ["spec", "strict", "phi", "structure", "n_attractors", "basin_entropy"]
PERM_SEED, N_PERM = 7, 2000


def _rule(j, t):
    others = [i for i in range(3) if i != j]
    return lambda x: t[(x[others[0]] & 1) | ((x[others[1]] & 1) << 1)]


def rules_of(spec):
    return [_rule(j, tuple((spec[j] >> k) & 1 for k in range(4))) for j in range(3)]


def is_strict(spec):
    tw = [(spec[0] >> k) & 1 for k in range(4)]   # W reads (S, C): idx = S | C<<1
    tc = [(spec[2] >> k) & 1 for k in range(4)]   # C reads (W, S): idx = W | S<<1
    return int(tw[0] == tw[2] and tw[1] == tw[3] and tc[0] == tc[1] and tc[2] == tc[3])


def specs():
    return [(a, b, c) for a in range(16) for b in range(16) for c in range(16)]


def measure(spec):
    rules = rules_of(spec)
    v = classify_rules(rules)
    atts = find_attractors(next_map(rules, 3))
    sizes = [len(b) for _, b in atts]
    ent = -sum((s / 8) * math.log2(s / 8) for s in sizes if s)
    return {"spec": "-".join(map(str, spec)), "strict": is_strict(spec), "phi": f"{v.max_phi:.6f}",
            "structure": v.structure, "n_attractors": len(atts), "basin_entropy": f"{ent:.6f}"}


def rho(x, y):
    if len(set(x)) < 2 or len(set(y)) < 2:
        return float("nan")
    return float(spearmanr(x, y).statistic)


def perm_ps(phi, target):
    obs = rho(phi, target)
    rng = np.random.default_rng(PERM_SEED)
    phi = np.asarray(phi)
    null = np.array([rho(rng.permutation(phi), target) for _ in range(N_PERM)])
    return obs, (1 + int((null >= obs).sum())) / (N_PERM + 1), (1 + int((null <= obs).sum())) / (N_PERM + 1)


def load():
    with open(CSV) as fh:
        return list(csv.DictReader(fh))


def gate():
    m = classify_rules(rules_memoryless())
    s = classify_rules(rules_sticky())
    ok_m = m.structure == "triadic" and abs(m.max_phi - 2.0) < 1e-6
    ok_s = s.structure == "dyadic" and abs(s.max_phi) < 1e-9
    print(f"memoryless whole: {m.structure} Φ={m.max_phi:.6f}  {'PASS' if ok_m else 'FAIL'}")
    print(f"sticky whole:     {s.structure} Φ={s.max_phi:.6f}  {'PASS' if ok_s else 'FAIL'}")
    if not (ok_m and ok_s):
        raise SystemExit("C1 FAILED")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--ci", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    gate()
    if a.compute:
        t = time.time()
        with Pool(a.jobs) as p:
            rows = p.map(measure, specs(), chunksize=16)
        os.makedirs(os.path.dirname(CSV), exist_ok=True)
        with open(CSV, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=FIELDS)
            w.writeheader()
            w.writerows(rows)
        print(f"computed {len(rows)} forms in {time.time() - t:.2f}s with {a.jobs} jobs")
    rows = load()
    if a.ci:
        by = {r["spec"]: r for r in rows}
        strict = [s for s in specs() if is_strict(s)]
        bad = 0
        for s in strict:
            m = measure(s)
            r = by[m["spec"]]
            bad += any(str(m[k]) != str(r[k]) for k in FIELDS)
        print(f"ci recompute strict rows: {len(strict) - bad}/{len(strict)} match")
        if bad:
            raise SystemExit("CI MISMATCH")
    phi = [float(r["phi"]) for r in rows]
    ent = [float(r["basin_entropy"]) for r in rows]
    cnt = [int(r["n_attractors"]) for r in rows]
    tri = [r["structure"] == "triadic" for r in rows]
    st = [r["strict"] == "1" for r in rows]
    # C2: strict subset reproduces B5
    sp = [p for p, s in zip(phi, st) if s]
    c2_tri = sum(t for t, s in zip(tri, st) if s)
    c2_re = rho(sp, [e for e, s in zip(ent, st) if s])
    c2_rc = rho(sp, [c for c, s in zip(cnt, st) if s])
    c2 = sum(st) == 256 and c2_tri == 24 and f"{c2_re:.4f}" == "0.1015" and f"{c2_rc:.4f}" == "0.1286"
    print(f"C2 strict subset: n={sum(st)} triadic={c2_tri} rho_entropy={c2_re:.4f} rho_count={c2_rc:.4f}  "
          f"{'PASS' if c2 else 'FAIL'}")
    if not c2:
        raise SystemExit("C2 FAILED")
    nt = sum(tri)
    print(f"n_forms={len(rows)} n_triadic={nt} n_dyadic={len(rows) - nt}")
    vals = sorted({round(p, 6) for p in phi})
    print(f"distinct whole-form Φ values: {len(vals)}")
    re, pe_pos, pe_neg = perm_ps(phi, ent)
    rc, pc_pos, pc_neg = perm_ps(phi, cnt)
    print(f"rho_entropy={re:.4f} p_pos_entropy={pe_pos:.4f} p_neg_entropy={pe_neg:.4f}")
    print(f"rho_count={rc:.4f} p_pos_count={pc_pos:.4f} p_neg_count={pc_neg:.4f}")
    mean = lambda xs: sum(xs) / len(xs)  # noqa: E731
    et = mean([e for e, t in zip(ent, tri) if t]); ed = mean([e for e, t in zip(ent, tri) if not t])
    ct = mean([c for c, t in zip(cnt, tri) if t]); cd = mean([c for c, t in zip(cnt, tri) if not t])
    print(f"entropy mean triadic={et:.4f} dyadic={ed:.4f} diff={et - ed:.4f}")
    print(f"count mean triadic={ct:.4f} dyadic={cd:.4f} diff={ct - cd:.4f}")
    bp = [p for p, s in zip(phi, st) if not s]
    r5, p5, _ = perm_ps(bp, [e for e, s in zip(ent, st) if not s])
    print(f"back-channel forms n={len(bp)} rho_entropy={r5:.4f} p_pos={p5:.4f}")
    h1 = re >= 0.20 and pe_pos < 0.05
    h2 = rc >= 0.20 and pc_pos < 0.05
    h3 = et - ed >= 0.1
    h4 = ct - cd >= 0.5
    h5 = r5 >= 0.20 and p5 < 0.05
    w = lambda b: "SUPPORTED" if b else "REFUTED"  # noqa: E731
    print(f"H1 (basin entropy tracks Φ):        {w(h1)}")
    print(f"H2 (attractor count tracks Φ):      {w(h2)}")
    print(f"H3 (entropy mean tracks triadic):   {w(h3)}")
    print(f"H4 (count mean tracks triadic):     {w(h4)}")
    print(f"H5 (back-channel forms, entropy):   {w(h5)}")
    neg = (re <= -0.20 and pe_neg < 0.05) or (rc <= -0.20 and pc_neg < 0.05)
    verdict = ("RICHNESS_TRACKS_PHI" if h1 and h2 else "ENTROPY_ONLY" if h1 else "COUNT_ONLY" if h2
               else "NEGATIVE_ASSOCIATION" if neg else "NO_ENSEMBLE_LINK")
    print(f"verdict: {verdict}")


if __name__ == "__main__":
    main()
