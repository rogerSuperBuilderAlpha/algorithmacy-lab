"""ergodic_phi_ladder: is the Φ–richness link only the triadic/dyadic split, or does it climb the Φ ladder?

python org_frontier/studies/ergodic_phi_ladder/study.py --compute --jobs 3   # writes results/forms.csv (~2 min)
python org_frontier/studies/ergodic_phi_ladder/study.py --ci                 # gate + recompute 41 rows + score
Hypotheses fixed in hypotheses.md (commit 58b46035) before this file existed.
"""

from __future__ import annotations

import argparse
import csv
import math
import os
import sys
import time
from collections import defaultdict
from multiprocessing import Pool

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
from scipy.stats import spearmanr  # noqa: E402

from org_frontier.classifier.classifier import classify_rules  # noqa: E402
from org_frontier.ergodicity._boolean_ergo import (  # noqa: E402
    find_attractors, next_map, rules_memoryless, rules_sticky,
)

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "results", "forms.csv")
FIELDS = ["spec", "phi", "n_attractors", "basin_entropy"]
PERM_SEED, N_PERM, EPS = 7, 2000, 1e-6


def specs():
    return [(a, b, c) for a in range(16) for b in range(16) for c in range(16)]


def rules_of(spec):
    """Node j reads the other two nodes in index order; 2-input table spec[j]."""
    out = []
    for j in range(3):
        others = [i for i in range(3) if i != j]
        out.append(lambda x, o=others, t=spec[j]: (t >> (x[o[0]] | (x[o[1]] << 1))) & 1)
    return out


def measure(spec):
    rules = rules_of(spec)
    v = classify_rules(rules)
    atts = find_attractors(next_map(rules, 3))
    ent = -sum((len(b) / 8) * math.log2(len(b) / 8) for _, b in atts if b)
    return {"spec": "-".join(map(str, spec)), "phi": f"{v.max_phi:.6f}", "n_attractors": len(atts),
            "basin_entropy": f"{ent:.6f}"}


def perm(x, y):
    obs = float(spearmanr(x, y).statistic)
    rng = np.random.default_rng(PERM_SEED)
    x = np.asarray(x)
    null = np.array([spearmanr(rng.permutation(x), y).statistic for _ in range(N_PERM)])
    return obs, (1 + int((null >= obs).sum())) / (N_PERM + 1)


def gate():
    m = classify_rules(rules_memoryless())
    s = classify_rules(rules_sticky())
    ok = (m.structure == "triadic" and abs(m.max_phi - 2) < 1e-6
          and s.structure == "dyadic" and abs(s.max_phi) < 1e-9)
    print(f"gate: memoryless {m.structure} Φ={m.max_phi:.6f}; sticky {s.structure} Φ={s.max_phi:.6f}  "
          f"{'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("GATE FAILED")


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
            rows = p.map(measure, specs(), chunksize=32)
        os.makedirs(os.path.dirname(CSV), exist_ok=True)
        with open(CSV, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(f"computed {len(rows)} forms in {time.time() - t:.2f}s with {a.jobs} jobs")
    with open(CSV) as fh:
        rows = list(csv.DictReader(fh))
    if a.ci:
        sample = specs()[::100]
        bad = sum(any(str(v) != rows[i * 100][k] for k, v in measure(s).items()) for i, s in enumerate(sample))
        print(f"ci recompute: {len(sample) - bad}/{len(sample)} rows match")
        if bad:
            raise SystemExit("CI MISMATCH")
    phi = np.array([float(r["phi"]) for r in rows])
    att = np.array([int(r["n_attractors"]) for r in rows])
    ent = np.array([float(r["basin_entropy"]) for r in rows])
    tri = phi > EPS
    print(f"forms={len(rows)} triadic={tri.sum()} dyadic={(~tri).sum()}")
    r_all, p_all = perm(phi, ent)
    rc_all, pc_all = perm(phi, att)
    print(f"whole family rho(phi,entropy)={r_all:.4f} p={p_all:.4f}  rho(phi,count)={rc_all:.4f} p={pc_all:.4f}")
    r1, p1 = perm(phi[tri], ent[tri])
    r2, p2 = perm(phi[tri], att[tri])
    print(f"H1 triadic-only rho(phi,entropy)={r1:.4f} p={p1:.4f}")
    print(f"H2 triadic-only rho(phi,count)={r2:.4f} p={p2:.4f}")
    lv = defaultdict(list)
    for p_, e_, a_ in zip(phi, ent, att):
        lv[round(float(p_), 6)].append((e_, a_))
    print("level  n  mean_entropy  mean_attractors")
    for k in sorted(lv):
        es = [e for e, _ in lv[k]]
        as_ = [x for _, x in lv[k]]
        print(f"{k:.6f} {len(es)} {np.mean(es):.4f} {np.mean(as_):.4f}")
    big = [k for k in sorted(lv) if len(lv[k]) >= 30]
    means = [float(np.mean([e for e, _ in lv[k]])) for k in big]
    h3 = all(means[i] >= means[i - 1] for i in range(1, len(means)))
    print("H3 levels>=30: " + ", ".join(f"{k:.6f}:{m:.4f}" for k, m in zip(big, means)))
    r4 = float(spearmanr(tri.astype(int), ent).statistic)
    print(f"H4 rho(triadic indicator, entropy)={r4:.4f} vs 0.80*rho(phi,entropy)={0.8 * r_all:.4f}")
    h1 = r1 >= 0.20 and p1 < 0.05
    h2 = r2 >= 0.20 and p2 < 0.05
    h4 = r4 >= 0.8 * r_all
    w = lambda b: "SUPPORTED" if b else "REFUTED"  # noqa: E731
    for k, b in (("H1", h1), ("H2", h2), ("H3", h3), ("H4", h4)):
        print(f"{k}: {w(b)}")
    v = "PHI_LADDER" if h1 and h3 else "SPLIT_ONLY" if (not h1 and not h3 and h4) else "MIXED_LADDER"
    print(f"verdict: {v}")


if __name__ == "__main__":
    main()
