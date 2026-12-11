"""ergodic_complex_presence: does having any major complex (not the mediator's place in it) track attractor count?

python org_frontier/studies/ergodic_complex_presence/study.py --compute --jobs 3   # writes results/forms.csv
python org_frontier/studies/ergodic_complex_presence/study.py --ci                 # gate + recompute 30 rows + score
Hypotheses fixed in hypotheses.md (commit 8f696fe9) before this file existed.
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
from scipy.stats import mannwhitneyu, spearmanr  # noqa: E402

from org_frontier.classifier.classifier import classify_rules  # noqa: E402
from org_frontier.ergodicity._boolean_ergo import (  # noqa: E402
    find_attractors, next_map, rules_memoryless, rules_sticky,
)
from org_frontier.probes.lib import major_complex  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "results", "forms.csv")
FIELDS = ["spec", "phi", "n_attractors", "basin_entropy", "has_complex", "core", "s_in_core"]
LABELS = ("W", "S", "C")
N_FORMS, SEED, PERM_SEED, N_PERM = 3000, 13, 7, 2000


def specs():
    rng = random.Random(SEED)
    return [tuple(rng.randrange(256) for _ in range(3)) for _ in range(N_FORMS)]


def rules_of(spec):
    return [(lambda x, t=spec[j]: (t >> (x[0] | (x[1] << 1) | (x[2] << 2))) & 1) for j in range(3)]


def measure(spec):
    rules = rules_of(spec)
    v = classify_rules(rules)
    atts = find_attractors(next_map(rules, 3))
    ent = -sum((len(b) / 8) * math.log2(len(b) / 8) for _, b in atts if b)
    core, _ = major_complex(rules, LABELS)
    has = core is not None
    return {"spec": "-".join(map(str, spec)), "phi": f"{v.max_phi:.6f}", "n_attractors": len(atts),
            "basin_entropy": f"{ent:.6f}", "has_complex": int(has), "core": "".join(core) if has else "",
            "s_in_core": int(has and "S" in core)}


def perm(phi, y):
    obs = float(spearmanr(phi, y).statistic)
    rng = np.random.default_rng(PERM_SEED)
    phi = np.asarray(phi)
    null = np.array([spearmanr(rng.permutation(phi), y).statistic for _ in range(N_PERM)])
    return obs, (1 + int((null >= obs).sum())) / (N_PERM + 1)


def gate():
    m = classify_rules(rules_memoryless())
    core, _ = major_complex(rules_memoryless(), LABELS)
    s = classify_rules(rules_sticky())
    ok = (m.structure == "triadic" and abs(m.max_phi - 2) < 1e-6 and core and "S" in core
          and s.structure == "dyadic" and abs(s.max_phi) < 1e-9)
    print(f"gate: memoryless {m.structure} Φ={m.max_phi:.6f} core={''.join(core or ())}; "
          f"sticky {s.structure} Φ={s.max_phi:.6f}  {'PASS' if ok else 'FAIL'}")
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
            rows = p.map(measure, specs(), chunksize=16)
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
    att = np.array([int(r["n_attractors"]) for r in rows])
    ent = np.array([float(r["basin_entropy"]) for r in rows])
    phi = np.array([float(r["phi"]) for r in rows])
    has = np.array([r["has_complex"] == "1" for r in rows])
    sin = np.array([r["s_in_core"] == "1" for r in rows])
    print(f"forms={len(rows)} distinct_specs={len({r['spec'] for r in rows})} has_complex={has.sum()} "
          f"no_complex={(~has).sum()} s_in={sin.sum()} s_out_with_complex={(has & ~sin).sum()} "
          f"triadic={(phi > 1e-6).sum()}")
    ok1 = has.sum() >= 30 and (~has).sum() >= 30
    d1 = att[has].mean() - att[~has].mean()
    p1 = float(mannwhitneyu(att[has], att[~has], alternative="greater").pvalue) if ok1 else float("nan")
    print(f"H1 attractors has={att[has].mean():.4f} none={att[~has].mean():.4f} diff={d1:.4f} mw_p={p1:.4g}")
    a_in, a_out = att[has & sin], att[has & ~sin]
    ok2 = len(a_in) >= 30 and len(a_out) >= 30
    d2 = a_in.mean() - a_out.mean()
    print(f"H2 attractors S_in={a_in.mean():.4f} S_out={a_out.mean():.4f} diff={d2:.4f}")
    r3, p3 = perm(phi, ent)
    r4, p4 = perm(phi, att)
    print(f"H3 rho_entropy={r3:.4f} p={p3:.4f}")
    print(f"H4 rho_count={r4:.4f} p={p4:.4f}")
    h1 = ok1 and d1 >= 0.5 and p1 < 0.05
    h2 = ok2 and abs(d2) < 0.25
    h3 = r3 >= 0.20 and p3 < 0.05
    h4 = r4 >= 0.20 and p4 < 0.05
    w = lambda b: "SUPPORTED" if b else "REFUTED"  # noqa: E731
    for k, b in (("H1", h1), ("H2", h2), ("H3", h3), ("H4", h4)):
        print(f"{k}: {w(b)}")
    v = ("COMPLEX_PRESENCE_NOT_MEDIATOR" if h1 and h2 else "COMPLEX_PRESENCE_AND_MEDIATOR" if h1
         else "NO_PRESENCE_LINK")
    print(f"verdict: {v}")


if __name__ == "__main__":
    main()
