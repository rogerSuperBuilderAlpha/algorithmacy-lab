"""ergodic_n4_seed2: second four-node seed, pooled with #1432's seed 23, to settle the borderline n = 4 link.

python org_frontier/studies/ergodic_n4_seed2/study.py --compute --jobs 2   # writes results/forms.csv (seed 37)
python org_frontier/studies/ergodic_n4_seed2/study.py --ci                 # gate + recompute 6 rows + score
Hypotheses fixed in hypotheses.md (commit 7bff8687) before this file existed.
results/seed23_forms.csv is copied unchanged from PR #1432 (ergodic_n4_ladder/results/forms.csv).
"""

from __future__ import annotations

import argparse
import csv
import math
import os
import random
import sys
import time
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
CSV23 = os.path.join(HERE, "results", "seed23_forms.csv")
FIELDS = ["spec", "phi", "n_attractors", "basin_entropy"]
LABELS = ("W", "S", "C", "D")
N_FORMS, SEED, SEED_OLD, PERM_SEED, N_PERM, EPS = 400, 37, 23, 7, 2000, 1e-6


def specs(seed=SEED):
    rng = random.Random(seed)
    return [tuple(rng.randrange(256) for _ in range(4)) for _ in range(N_FORMS)]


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


def arrays(rows):
    return (np.array([float(r["phi"]) for r in rows]), np.array([int(r["n_attractors"]) for r in rows]),
            np.array([float(r["basin_entropy"]) for r in rows]))


def report(tag, rows):
    phi, att, ent = arrays(rows)
    tri = phi > EPS
    print(f"{tag} forms={len(rows)} triadic={tri.sum()} dyadic={(~tri).sum()}")
    r_e, p_e = perm(phi, ent)
    r_c, p_c = perm(phi, att)
    r_t, p_t = perm(phi[tri], ent[tri])
    r_s = float(spearmanr(tri.astype(int), ent).statistic)
    print(f"{tag} rho(phi,entropy)={r_e:.4f} p={p_e:.4f}")
    print(f"{tag} rho(phi,count)={r_c:.4f} p={p_c:.4f}")
    print(f"{tag} triadic-only rho(phi,entropy)={r_t:.4f} p={p_t:.4f}")
    print(f"{tag} rho(triadic indicator,entropy)={r_s:.4f} vs 0.80*rho(phi,entropy)={0.8 * r_e:.4f}")
    return (r_e, p_e), (r_c, p_c), (r_t, p_t), r_s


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
            rows = p.map(measure, specs(), chunksize=4)
        with open(CSV, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(f"computed {len(rows)} forms in {time.time() - t:.2f}s with {a.jobs} jobs")
    with open(CSV) as fh:
        new = list(csv.DictReader(fh))
    with open(CSV23) as fh:
        old = list(csv.DictReader(fh))
    if a.ci:
        bad = 0
        for rows, sp, step in ((new, specs(), 100), (old, specs(SEED_OLD), 200)):
            for i, s in enumerate(sp[::step]):
                bad += any(str(v) != rows[i * step][k] for k, v in measure(s).items())
        print(f"ci recompute: {6 - bad}/6 rows match (4 seed 37, 2 seed 23)")
        if bad:
            raise SystemExit("CI MISMATCH")
    seen, pool = set(), []
    for r in new + old:
        if r["spec"] not in seen:
            seen.add(r["spec"])
            pool.append(r)
    (e1, c1, t1, _) = report("seed37", new)
    (e4, c4, t4, s7) = report("pooled", pool)
    ok = lambda rp: rp[0] >= 0.20 and rp[1] < 0.05  # noqa: E731
    hs = {"H1": ok(e1), "H2": ok(c1), "H3": ok(t1), "H4": ok(e4), "H5": ok(c4), "H6": ok(t4),
          "H7": e4[0] > 0 and s7 >= 0.8 * e4[0]}
    for k, b in hs.items():
        print(f"{k}: {'SUPPORTED' if b else 'REFUTED'}")
    v1 = ("N4_LINK_CONFIRMED" if hs["H4"] and hs["H5"] else "N4_LINK_PARTIAL" if hs["H4"] or hs["H5"]
          else "N4_LINK_FAILS")
    v2 = "LADDER_N4" if hs["H6"] else "SPLIT_ONLY_N4" if hs["H7"] else "WEAK_LADDER_N4"
    print(f"verdict: {v1} / {v2}")


if __name__ == "__main__":
    main()
