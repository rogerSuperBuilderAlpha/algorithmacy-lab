"""ergodic_complex_size: does the size of the major complex matter, or only having one?

python org_frontier/studies/ergodic_complex_size/study.py --compute --jobs 2   # writes results/forms.csv
python org_frontier/studies/ergodic_complex_size/study.py --ci                 # gate + recompute 15 rows + score
Hypotheses fixed in hypotheses.md (commit 964ff0ef) before this file existed.
"""

from __future__ import annotations

import argparse
import csv
import math
import os
import random
import sys
import time
from itertools import combinations
from multiprocessing import Pool

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
from scipy.stats import mannwhitneyu  # noqa: E402

from org_frontier.classifier.classifier import classify_rules  # noqa: E402
from org_frontier.ergodicity._boolean_ergo import (  # noqa: E402
    find_attractors, next_map, rules_memoryless, rules_sticky,
)
from org_frontier.probes.lib import major_complex  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "results", "forms.csv")
FIELDS = ["spec", "phi", "n_attractors", "basin_entropy", "core", "core_size"]
LABELS = ("W", "S", "C")
N_FORMS, SEED = 1500, 41
INPUT_SETS = [c for k in (1, 2) for c in combinations(range(3), k)]  # 6 sets, self-input allowed


def expand(inputs, small):
    t = 0
    for idx in range(8):
        x = [(idx >> i) & 1 for i in range(3)]
        sub = sum(x[v] << b for b, v in enumerate(inputs))
        t |= ((small >> sub) & 1) << idx
    return t


def specs():
    rng = random.Random(SEED)
    out = []
    for _ in range(N_FORMS):
        spec = []
        for _ in range(3):
            ins = INPUT_SETS[rng.randrange(len(INPUT_SETS))]
            spec.append(expand(ins, rng.randrange(2 ** (2 ** len(ins)))))
        out.append(tuple(spec))
    return out


def rules_of(spec):
    return [(lambda x, t=spec[j]: (t >> (x[0] | (x[1] << 1) | (x[2] << 2))) & 1) for j in range(3)]


def measure(spec):
    rules = rules_of(spec)
    v = classify_rules(rules)
    atts = find_attractors(next_map(rules, 3))
    ent = -sum((len(b) / 8) * math.log2(len(b) / 8) for _, b in atts if b)
    core, _ = major_complex(rules, LABELS)
    return {"spec": "-".join(map(str, spec)), "phi": f"{v.max_phi:.6f}", "n_attractors": len(atts),
            "basin_entropy": f"{ent:.6f}", "core": "".join(core) if core else "",
            "core_size": len(core) if core else 0}


def gate():
    m = classify_rules(rules_memoryless())
    core, _ = major_complex(rules_memoryless(), LABELS)
    s = classify_rules(rules_sticky())
    ok = (m.structure == "triadic" and abs(m.max_phi - 2) < 1e-6 and core and "".join(core) == "WSC"
          and s.structure == "dyadic" and abs(s.max_phi) < 1e-9)
    print(f"gate: memoryless {m.structure} Φ={m.max_phi:.6f} core={''.join(core or ())}; "
          f"sticky {s.structure} Φ={s.max_phi:.6f}  {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("GATE FAILED")


def test(a, b, margin):
    if len(a) < 30 or len(b) < 30:
        return float("nan"), float("nan"), False, False
    d = a.mean() - b.mean()
    p = float(mannwhitneyu(a, b, alternative="greater").pvalue)
    return d, p, d >= margin and p < 0.05, True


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
    size = np.array([int(r["core_size"]) for r in rows])
    print(f"forms={len(rows)} distinct_specs={len({r['spec'] for r in rows})} "
          + " ".join(f"size{k}={(size == k).sum()}" for k in range(4)))
    for k in range(4):
        if (size == k).any():
            print(f"size{k} mean_attractors={att[size == k].mean():.4f}")
    d1, p1, h1, _ = test(att[size > 0], att[size == 0], 0.5)
    d2, p2, h2, ok2 = test(att[size == 2], att[size == 0], 0.5)
    d3, p3, h3, ok3 = test(att[size == 3], att[size == 2], 0.25)
    print(f"H1 has-complex minus none diff={d1:.4f} mw_p={p1:.4g}")
    print(f"H2 size2 minus none diff={d2:.4f} mw_p={p2:.4g}")
    print(f"H3 size3 minus size2 diff={d3:.4f} mw_p={p3:.4g}")
    h4 = ok2 and ok3 and abs(d3) < 0.5 * d2
    print(f"H4 |size3-size2|={abs(d3):.4f} vs 0.5*(size2-none)={0.5 * d2:.4f}")
    for k, b in (("H1", h1), ("H2", h2), ("H3", h3), ("H4", h4)):
        print(f"{k}: {'SUPPORTED' if b else 'REFUTED'}")
    if not (ok2 and ok3):
        v = "UNTESTABLE"
    else:
        v = "PAIR_NOT_ENOUGH" if not h2 else "SIZE_ALSO_MATTERS" if h3 else "ANY_COMPLEX_NOT_SIZE"
    print(f"verdict: {v}")


if __name__ == "__main__":
    main()
