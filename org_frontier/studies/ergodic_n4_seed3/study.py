"""ergodic_n4_seed3: third four-node seed (53), pooled with seeds 23 (#1432) and 37 (#1442) for 1,200 forms.

python org_frontier/studies/ergodic_n4_seed3/study.py --compute --jobs 2   # writes results/seed53_forms.csv
python org_frontier/studies/ergodic_n4_seed3/study.py --quick              # gate + 3 spot rows + controls + pooled scoring
Hypotheses fixed in hypotheses.md (commit ba2e01d0) before this file existed.
results/seed23_forms.csv = #1432 ergodic_n4_ladder/results/forms.csv (unchanged);
results/seed37_forms.csv = #1442 ergodic_n4_seed2/results/forms.csv (unchanged).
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
from scipy.stats import rankdata, spearmanr  # noqa: E402

from org_frontier.classifier.classifier import classify_rules  # noqa: E402
from org_frontier.ergodicity._boolean_ergo import (  # noqa: E402
    find_attractors, next_map, rules_memoryless, rules_sticky,
)

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
CSVS = {s: os.path.join(RES, f"seed{s}_forms.csv") for s in (23, 37, 53)}
FIELDS = ["spec", "phi", "n_attractors", "basin_entropy"]
LABELS = ("W", "S", "C", "D")
N_FORMS, SEED, PERM_SEED, N_PERM, BOOT_SEED, N_BOOT, EPS = 400, 53, 7, 2000, 11, 2000, 1e-6
SPOT = {23: 0, 37: 100, 53: 200}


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
    print(f"{tag} rho(triadic indicator,entropy)={r_s:.4f} vs 0.80*rho(phi,entropy)={0.8 * r_e:.4f} "
          f"margin={r_s - 0.8 * r_e:+.4f}")
    return (r_e, p_e), (r_c, p_c), (r_t, p_t), r_s


def _rho(a, b):
    ra, rb = rankdata(a), rankdata(b)
    ra, rb = ra - ra.mean(), rb - rb.mean()
    d = math.sqrt((ra * ra).sum() * (rb * rb).sum())
    return float((ra * rb).sum() / d) if d > 0 else 0.0


def boot_margin(rows):
    phi, _, ent = arrays(rows)
    ind = (phi > EPS).astype(int)
    rng = np.random.default_rng(BOOT_SEED)
    n = len(rows)
    ds = []
    for _ in range(N_BOOT):
        i = rng.integers(0, n, n)
        ds.append(_rho(ind[i], ent[i]) - 0.8 * _rho(phi[i], ent[i]))
    lo, hi = np.percentile(ds, [2.5, 97.5])
    print(f"pooled1200 bootstrap margin 95% interval=[{lo:+.4f}, {hi:+.4f}] ({N_BOOT} resamples)")
    return float(lo), float(hi)


def load(seed):
    with open(CSVS[seed]) as fh:
        return list(csv.DictReader(fh))


def dedup(rows):
    seen, out = set(), []
    for r in rows:
        if r["spec"] not in seen:
            seen.add(r["spec"])
            out.append(r)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    gate()
    if a.compute:
        t = time.time()
        with Pool(a.jobs) as p:
            rows = p.map(measure, specs(), chunksize=4)
        with open(CSVS[53], "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(f"computed {len(rows)} forms in {time.time() - t:.2f}s with {a.jobs} jobs")
    data = {s: load(s) for s in (23, 37, 53)}
    if a.quick:
        bad = 0
        for s, i in SPOT.items():
            bad += any(str(v) != data[s][i][k] for k, v in measure(specs(s)[i]).items())
        print(f"quick recompute: {3 - bad}/3 rows match (seeds 23, 37, 53)")
        if bad:
            raise SystemExit("QUICK MISMATCH")
    # controls: earlier studies' numbers
    c23 = report("seed23", data[23])
    c37 = report("seed37", data[37])
    c800 = report("pooled800", dedup(data[37] + data[23]))
    ctrl = (round(c23[0][0], 4), round(c23[1][0], 4), round(c23[2][0], 4)) == (0.2032, 0.2258, 0.1854) and \
        (round(c37[0][0], 4), round(c37[1][0], 4), round(c37[2][0], 4), round(c37[3], 4)) == (0.1442, 0.2113, 0.0665, 0.1782) and \
        (round(c800[0][0], 4), round(c800[1][0], 4), round(c800[2][0], 4), round(c800[3], 4)) == (0.1717, 0.2175, 0.1237, 0.1400)
    print(f"controls (seed 23, seed 37, pooled 800 match #1432/#1442): {'PASS' if ctrl else 'FAIL'}")
    if not ctrl:
        raise SystemExit("CONTROL FAILED")
    pool = dedup(data[53] + data[37] + data[23])
    print(f"pooled1200 duplicates dropped={1200 - len(pool)}")
    (e1, c1, t1, _) = report("seed53", data[53])
    (e4, c4, t4, s7) = report("pooled1200", pool)
    lo, hi = boot_margin(pool)
    ok = lambda rp: rp[0] >= 0.20 and rp[1] < 0.05  # noqa: E731
    hs = {"H1": ok(e1), "H2": ok(c1), "H3": ok(t1), "H4": ok(e4), "H5": ok(c4), "H6": ok(t4),
          "H7": e4[0] > 0 and s7 >= 0.8 * e4[0], "H8": lo > 0 or hi < 0, "H9": s7 >= e4[0]}
    for k, b in hs.items():
        print(f"{k}: {'SUPPORTED' if b else 'REFUTED'}")
    v1 = ("N4_LINK_CONFIRMED" if hs["H4"] and hs["H5"] else "N4_LINK_PARTIAL" if hs["H4"] or hs["H5"]
          else "N4_LINK_FAILS")
    v2 = "LADDER_N4" if hs["H6"] else "SPLIT_ONLY_N4" if hs["H7"] else "WEAK_LADDER_N4"
    v3 = "(DECISIVE)" if hs["H8"] else "(MARGIN_UNRESOLVED)"
    print(f"verdict: {v1} / {v2} {v3}")


if __name__ == "__main__":
    main()
