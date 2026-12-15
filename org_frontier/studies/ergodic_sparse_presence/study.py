"""ergodic_sparse_presence: on a sparse self-input family, do forms with any major complex have more attractors?

python org_frontier/studies/ergodic_sparse_presence/study.py --compute --jobs 2   # writes results/sparse.csv, dense.csv
python org_frontier/studies/ergodic_sparse_presence/study.py --ci                 # gate + recompute 30 rows + score
Hypotheses fixed in hypotheses.md (commit b40cacb7) before this file existed.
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
from scipy.stats import mannwhitneyu, spearmanr  # noqa: E402

from org_frontier.classifier.classifier import classify_rules  # noqa: E402
from org_frontier.ergodicity._boolean_ergo import (  # noqa: E402
    find_attractors, next_map, rules_memoryless, rules_sticky,
)
from org_frontier.probes.lib import major_complex  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = {"sparse": os.path.join(HERE, "results", "sparse.csv"), "dense": os.path.join(HERE, "results", "dense.csv")}
FIELDS = ["spec", "phi", "n_attractors", "basin_entropy", "has_complex", "core", "s_in_core"]
LABELS = ("W", "S", "C")
N_FORMS, SPARSE_SEED, DENSE_SEED, PERM_SEED, N_PERM, EPS = 1500, 29, 31, 7, 2000, 1e-6
INPUT_SETS = [c for k in (1, 2) for c in combinations(range(3), k)]  # 6 sets, self-input allowed


def expand(inputs, small):
    """Full 3-input table (bit index x0|x1<<1|x2<<2) for a table `small` over `inputs`."""
    t = 0
    for idx in range(8):
        x = [(idx >> i) & 1 for i in range(3)]
        sub = sum(x[v] << b for b, v in enumerate(inputs))
        t |= ((small >> sub) & 1) << idx
    return t


def specs(family):
    if family == "dense":
        rng = random.Random(DENSE_SEED)
        return [tuple(rng.randrange(256) for _ in range(3)) for _ in range(N_FORMS)]
    rng = random.Random(SPARSE_SEED)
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
    has = core is not None
    return {"spec": "-".join(map(str, spec)), "phi": f"{v.max_phi:.6f}", "n_attractors": len(atts),
            "basin_entropy": f"{ent:.6f}", "has_complex": int(has), "core": "".join(core) if has else "",
            "s_in_core": int(has and "S" in core)}


def perm(x, y):
    obs = float(spearmanr(x, y).statistic)
    rng = np.random.default_rng(PERM_SEED)
    x = np.asarray(x)
    null = np.array([spearmanr(rng.permutation(x), y).statistic for _ in range(N_PERM)])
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


def load(family):
    with open(CSV[family]) as fh:
        return list(csv.DictReader(fh))


def arrays(rows):
    return (np.array([float(r["phi"]) for r in rows]), np.array([int(r["n_attractors"]) for r in rows]),
            np.array([r["has_complex"] == "1" for r in rows]), np.array([r["s_in_core"] == "1" for r in rows]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--ci", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    gate()
    if a.compute:
        os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
        for fam in ("sparse", "dense"):
            t = time.time()
            with Pool(a.jobs) as p:
                rows = p.map(measure, specs(fam), chunksize=16)
            with open(CSV[fam], "w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
                w.writeheader()
                w.writerows(rows)
            print(f"computed {fam}: {len(rows)} forms in {time.time() - t:.2f}s with {a.jobs} jobs")
    data = {fam: load(fam) for fam in ("sparse", "dense")}
    if a.ci:
        for fam in ("sparse", "dense"):
            sample = specs(fam)[::100]
            bad = sum(any(str(v) != data[fam][i * 100][k] for k, v in measure(s).items())
                      for i, s in enumerate(sample))
            print(f"ci recompute {fam}: {len(sample) - bad}/{len(sample)} rows match")
            if bad:
                raise SystemExit("CI MISMATCH")
    rows = data["sparse"]
    phi, att, has, sin = arrays(rows)
    tri = phi > EPS
    print(f"sparse forms={len(rows)} distinct_specs={len({r['spec'] for r in rows})} has_complex={has.sum()} "
          f"no_complex={(~has).sum()} s_in={sin.sum()} s_out_with_complex={(has & ~sin).sum()} "
          f"triadic={tri.sum()}")
    ok1 = has.sum() >= 30 and (~has).sum() >= 30
    d1 = att[has].mean() - att[~has].mean()
    p1 = float(mannwhitneyu(att[has], att[~has], alternative="greater").pvalue) if ok1 else float("nan")
    print(f"H1 attractors has={att[has].mean():.4f} none={att[~has].mean():.4f} diff={d1:.4f} mw_p={p1:.4g}")
    a_in, a_out = att[has & sin], att[has & ~sin]
    ok2 = len(a_in) >= 30 and len(a_out) >= 30
    d2 = a_in.mean() - a_out.mean()
    print(f"H2 attractors S_in={a_in.mean():.4f} (n={len(a_in)}) S_out={a_out.mean():.4f} (n={len(a_out)}) diff={d2:.4f}")
    r3, p3 = perm(phi, att)
    print(f"H3 sparse rho(phi,count)={r3:.4f} p={p3:.4f}")
    dphi, datt, dhas, _ = arrays(data["dense"])
    r4, p4 = perm(dphi, datt)
    print(f"dense forms={len(data['dense'])} no_complex={(~dhas).sum()} triadic={(dphi > EPS).sum()}")
    print(f"H4 dense seed31 rho(phi,count)={r4:.4f} p={p4:.4f}")
    ok5 = tri.sum() >= 30
    r5 = float(spearmanr(phi[tri], att[tri]).statistic) if ok5 else float("nan")
    print(f"H5 sparse triadic-only rho(phi,count)={r5:.4f} (n={tri.sum()})")
    h1 = ok1 and d1 >= 0.5 and p1 < 0.05
    h2 = ok2 and abs(d2) < 0.25
    h3 = r3 >= 0.20 and p3 < 0.05
    h4 = r4 >= 0.20 and p4 < 0.05
    h5 = ok5 and r5 < 0.20
    w = lambda b: "SUPPORTED" if b else "REFUTED"  # noqa: E731
    for k, b in (("H1", h1), ("H2", h2), ("H3", h3), ("H4", h4), ("H5", h5)):
        print(f"{k}: {w(b)}")
    v = ("COMPLEX_PRESENCE_NOT_MEDIATOR" if h1 and h2 else "COMPLEX_PRESENCE_AND_MEDIATOR" if h1
         else "NO_PRESENCE_LINK")
    print(f"verdict: {v}")


if __name__ == "__main__":
    main()
