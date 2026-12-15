"""ergodic_n4_balanced_rep: independent balanced replication (200 dyadic + 200 triadic, seed 89) of #1453.

python org_frontier/studies/ergodic_n4_balanced_rep/study.py --compute --jobs 2   # writes results/seed89_stream.csv
python org_frontier/studies/ergodic_n4_balanced_rep/study.py --quick              # gate + spot rows + controls + scoring
Hypotheses and the exact sampling rule are fixed in hypotheses.md (commit ae546e45) before this file existed.
results/seed{23,37,53}_forms.csv and results/seed71_stream.csv are copied unchanged from #1453; they are
used only to exclude overlap, for controls, and for the labeled descriptive combined view.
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
from scipy.stats import rankdata  # noqa: E402

from org_frontier.classifier.classifier import classify_rules  # noqa: E402
from org_frontier.ergodicity._boolean_ergo import (  # noqa: E402
    find_attractors, next_map, rules_memoryless, rules_sticky,
)

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
OLD = {s: os.path.join(RES, f"seed{s}_forms.csv") for s in (23, 37, 53)}
S71 = os.path.join(RES, "seed71_stream.csv")
STREAM = os.path.join(RES, "seed89_stream.csv")
FIELDS = ["idx", "spec", "phi", "n_attractors", "basin_entropy"]
LABELS = ("W", "S", "C", "D")
SEED, PERM_SEED, N_PERM, BOOT_SEED, N_BOOT, EPS = 89, 7, 2000, 11, 2000, 1e-6
N_REP, CHUNK = 200, 120


def stream():
    rng = random.Random(SEED)
    i = 0
    while True:
        yield i, tuple(rng.randrange(256) for _ in range(4))
        i += 1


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


def _measure_idx(item):
    i, spec = item
    return {"idx": i, **measure(spec)}


def _rho_ranks(ra, rb):
    ra, rb = ra - ra.mean(), rb - rb.mean()
    d = math.sqrt((ra * ra).sum() * (rb * rb).sum())
    return float((ra * rb).sum() / d) if d > 0 else 0.0


def rho(a, b):
    return _rho_ranks(rankdata(a), rankdata(b))


def perm(x, y):
    rx, ry = rankdata(x), rankdata(y)
    obs = _rho_ranks(rx, ry)
    rng = np.random.default_rng(PERM_SEED)
    null = np.array([_rho_ranks(rng.permutation(rx), ry) for _ in range(N_PERM)])
    return obs, (1 + int((null >= obs - 1e-12).sum())) / (N_PERM + 1)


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


def load(path):
    with open(path) as fh:
        return list(csv.DictReader(fh))


def compute(jobs, excluded):
    t = time.time()
    seen, rows, n_dy, skipped = set(excluded), [], 0, 0
    gen = stream()
    with Pool(jobs) as p:
        while n_dy < N_REP:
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
                if n_dy >= N_REP:
                    break
                rows.append(r)
                n_dy += float(r["phi"]) <= EPS
            print(f"  scored {len(rows)} dyadic {n_dy}  {time.time() - t:.0f}s", flush=True)
    with open(STREAM, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"computed {len(rows)} seed-89 forms (skipped {skipped} excluded/duplicate draws) in "
          f"{time.time() - t:.2f}s with {jobs} jobs")


def stratified_boot(phi, ind, m):
    rng = np.random.default_rng(BOOT_SEED)
    gi = [np.flatnonzero(ind == 0), np.flatnonzero(ind == 1)]
    ds = []
    for _ in range(N_BOOT):
        i = np.concatenate([rng.choice(g, len(g), replace=True) for g in gi])
        ds.append(rho(ind[i], m[i]) - 0.8 * rho(phi[i], m[i]))
    lo, hi = np.percentile(ds, [2.5, 97.5])
    return float(lo), float(hi)


def score(tag, rows):
    phi, att, ent = arrays(rows)
    ind = (phi > EPS).astype(int)
    print(f"{tag}: forms={len(rows)} triadic={ind.sum()} dyadic={(1 - ind).sum()}")
    out = {}
    for name, m in (("entropy", ent), ("count", att)):
        r, p = perm(phi, m)
        ri = rho(ind, m)
        rt, pt = perm(phi[ind == 1], m[ind == 1])
        d = ri - 0.8 * r
        lo, hi = stratified_boot(phi, ind, m)
        print(f"{tag} {name}: rho(phi)={r:.4f} p={p:.4f}; rho(indicator)={ri:.4f}; "
              f"D={ri:.4f}-0.80*{r:.4f}={d:+.4f}; 95% stratified bootstrap [{lo:+.4f}, {hi:+.4f}]; "
              f"triadic-only rho(phi)={rt:.4f} p={pt:.4f}")
        out[name] = dict(r=r, p=p, ri=ri, d=d, lo=lo, hi=hi, rt=rt, pt=pt)
    return out


def call(o):
    if o["rt"] >= 0.20 and o["pt"] < 0.05:
        c = "LADDER_N4"
    else:
        c = "SPLIT_ONLY_N4" if o["d"] >= 0 else "WEAK_LADDER_N4"
    return c, ("(DECISIVE)" if o["lo"] > 0 or o["hi"] < 0 else "(MARGIN_UNRESOLVED)")


def check_rows(rows):
    bad = 0
    for r in rows:
        spec = tuple(map(int, r["spec"].split("-")))
        bad += any(str(v) != r[k] for k, v in measure(spec).items())
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    gate()
    old = [r for s in (23, 37, 53) for r in load(OLD[s])]
    s71 = load(S71)
    excluded = {r["spec"] for r in old} | {r["spec"] for r in s71}
    if a.compute:
        compute(a.jobs, excluded)
    st = load(STREAM)
    dy89 = [r for r in st if float(r["phi"]) <= EPS]
    tr89 = [r for r in st if float(r["phi"]) > EPS]
    dy71 = [r for r in s71 if float(r["phi"]) <= EPS]
    tr71 = [r for r in s71 if float(r["phi"]) > EPS]
    if a.quick:
        bad = check_rows([dy89[0], tr89[0], s71[0], dy71[0]])
        print(f"quick recompute: {4 - bad}/4 rows match (first seed-89 dyadic and triadic; seed-71 row 0 and first dyadic)")
        if bad:
            raise SystemExit("QUICK MISMATCH")
    fresh71 = dy71[:100] + tr71[:100]
    c = score("control fresh71 (#1453)", fresh71)
    got = tuple(round(c[m][k], 4) for m in ("entropy", "count") for k in ("r", "ri", "d", "lo", "hi"))
    ok = got == (0.2190, 0.1996, 0.0244, -0.0316, 0.0782, 0.3138, 0.3007, 0.0497, -0.0068, 0.1022)
    print(f"control #1453 fresh200 reproduced: {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("CONTROL FAILED")
    idx = [int(r["idx"]) for r in st]
    sok = (idx == sorted(idx) and len({r["spec"] for r in st}) == len(st)
           and not any(r["spec"] in excluded for r in st) and len(dy89) == N_REP
           and float(st[-1]["phi"]) <= EPS and len(tr89) >= N_REP)
    print(f"seed89 stream: {len(st)} scored forms (last idx {idx[-1]}), {len(tr89)} triadic, {len(dy89)} dyadic; "
          f"independence/integrity {'PASS' if sok else 'FAIL'}")
    if not sok:
        raise SystemExit("STREAM CHECK FAILED")
    rep = dy89[:N_REP] + tr89[:N_REP]
    assert len({r["spec"] for r in rep}) == 400
    print("sampling check: replication set 200+200, no duplicates, no overlap with seeds 23/37/53/71: PASS")
    f = score("rep400", rep)
    ok20 = lambda o: o["r"] >= 0.20 and o["p"] < 0.05  # noqa: E731
    E, C = f["entropy"], f["count"]
    hs = {"H1": ok20(E), "H2": ok20(C), "H3": E["d"] >= 0, "H4": C["d"] >= 0,
          "H5": E["lo"] > 0 or E["hi"] < 0, "H6": C["lo"] > 0 or C["hi"] < 0,
          "H7": E["rt"] >= 0.20 and E["pt"] < 0.05, "H8": C["rt"] >= 0.20 and C["pt"] < 0.05}
    hs["H9"] = call(E) == ("SPLIT_ONLY_N4", "(DECISIVE)") and call(C) == ("SPLIT_ONLY_N4", "(DECISIVE)") \
        and E["d"] > 0 and C["d"] > 0
    for k, b in hs.items():
        print(f"{k}: {'SUPPORTED' if b else 'REFUTED'}")
    link = ("N4_LINK_CONFIRMED" if hs["H1"] and hs["H2"] else "N4_LINK_PARTIAL" if hs["H1"] or hs["H2"]
            else "N4_LINK_FAILS")
    print(f"verdict: {link}; entropy {' '.join(call(E))}; count {' '.join(call(C))}")
    # descriptive only: combined independent fresh set (fresh-71 + fresh-89)
    comb = score("descriptive combined fresh600 (fresh71+fresh89)", dy71[:100] + dy89[:N_REP] + tr71[:100] + tr89[:N_REP])
    print(f"descriptive combined fresh600 calls: entropy {' '.join(call(comb['entropy']))}; "
          f"count {' '.join(call(comb['count']))}")


if __name__ == "__main__":
    main()
