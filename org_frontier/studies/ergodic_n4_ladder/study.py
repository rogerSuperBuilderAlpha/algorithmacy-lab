"""ergodic_n4_ladder: does the Φ–richness link (#1362) hold at four nodes, and is it split-only (#1402)?

python org_frontier/studies/ergodic_n4_ladder/study.py --compute --jobs 2   # writes results/forms.csv
python org_frontier/studies/ergodic_n4_ladder/study.py --ci                 # gate + recompute 4 rows + score
Hypotheses fixed in hypotheses.md (commit 206f62aa) before this file existed.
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
FIELDS = ["spec", "phi", "n_attractors", "basin_entropy"]
LABELS = ("W", "S", "C", "D")
N_FORMS, SEED, PERM_SEED, N_PERM, EPS = 400, 23, 7, 2000, 1e-6


def specs():
    rng = random.Random(SEED)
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
    print(f"forms={len(rows)} distinct_specs={len({r['spec'] for r in rows})} triadic={tri.sum()} "
          f"dyadic={(~tri).sum()} phi_levels={len(set(np.round(phi, 6)))}")
    r1, p1 = perm(phi, ent)
    r2, p2 = perm(phi, att)
    print(f"H1 rho(phi,entropy)={r1:.4f} p={p1:.4f}")
    print(f"H2 rho(phi,count)={r2:.4f} p={p2:.4f}")
    ok = tri.sum() >= 30 and (~tri).sum() >= 30
    me_t, me_d = ent[tri].mean(), (ent[~tri].mean() if (~tri).any() else float("nan"))
    ma_t, ma_d = att[tri].mean(), (att[~tri].mean() if (~tri).any() else float("nan"))
    print(f"H3 mean entropy triadic={me_t:.4f} dyadic={me_d:.4f} gap={me_t - me_d:.4f}")
    print(f"H4 mean attractors triadic={ma_t:.4f} dyadic={ma_d:.4f} gap={ma_t - ma_d:.4f}")
    r5, p5 = perm(phi[tri], ent[tri])
    print(f"H5 triadic-only rho(phi,entropy)={r5:.4f} p={p5:.4f}")
    r6 = float(spearmanr(tri.astype(int), ent).statistic) if ok else float("nan")
    print(f"H6 rho(triadic indicator, entropy)={r6:.4f} vs 0.80*rho(phi,entropy)={0.8 * r1:.4f}")
    h1 = r1 >= 0.20 and p1 < 0.05
    h2 = r2 >= 0.20 and p2 < 0.05
    h3 = ok and me_t - me_d >= 0.1
    h4 = ok and ma_t - ma_d >= 0.5
    h5 = r5 >= 0.20 and p5 < 0.05
    h6 = ok and r1 > 0 and r6 >= 0.8 * r1
    w = lambda b: "SUPPORTED" if b else "REFUTED"  # noqa: E731
    for k, b in (("H1", h1), ("H2", h2), ("H3", h3), ("H4", h4), ("H5", h5), ("H6", h6)):
        print(f"{k}: {w(b)}")
    v = "RICHNESS_TRACKS_PHI_N4" if h1 and h2 else "PARTIAL_N4_LINK" if h1 or h2 else "NO_N4_LINK"
    v2 = "LADDER_N4" if h5 else "SPLIT_ONLY_N4" if h6 else "UNRESOLVED"
    print(f"verdict: {v} / {v2}")


if __name__ == "__main__":
    main()
