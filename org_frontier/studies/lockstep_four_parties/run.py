"""Lockstep symmetry with four parties: exhaustive census of all 65,536 commits (see hypotheses.md).

Run from the repo root: python org_frontier/studies/lockstep_four_parties/run.py [--quick] [--write] [--jobs N]

Nodes 0..3 = parties P1..P4, node 4 = S. P_i' = S (all-copy form); S' = h(P1..P4) for each 4-input table h.
Renaming the parties permutes h's inputs, so one table per orbit under the 24 permutations is scored and the
verdict is shared by the whole orbit (checked directly on 40 random tables).
"""
import argparse
import itertools
import json
import os
import sys
import warnings
from collections import Counter
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402

from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.tie_aware import classify_rules_ties  # noqa: E402

HERE = Path(__file__).parent
INS = list(itertools.product((0, 1), repeat=4))
IDX = {x: i for i, x in enumerate(INS)}
PERMS = list(itertools.permutations(range(4)))
# for each permutation, which input position feeds each input of the permuted table
PERM_MAP = [[IDX[tuple(x[p[m]] for m in range(4))] for x in INS] for p in PERMS]
JOBS = []


def to_int(bits):
    return sum(b << i for i, b in enumerate(bits))


def to_bits(n):
    return tuple((n >> i) & 1 for i in range(16))


def canon(bits):
    return min(to_int(tuple(bits[m] for m in pm)) for pm in PERM_MAP)


def rules_of(hbits):
    h = dict(zip(INS, hbits))
    return [(lambda x: x[4])] * 4 + [lambda x: h[(x[0], x[1], x[2], x[3])]]


def swap_sym(h, i, j):
    for x in INS:
        y = list(x)
        y[i], y[j] = y[j], y[i]
        if h[x] != h[tuple(y)]:
            return False
    return True


def depends(h, i):
    return any(h[x] != h[tuple(x[m] ^ (m == i) for m in range(4))] for x in INS)


def sens_profile(hbits):
    h = dict(zip(INS, hbits))
    return tuple(sorted(sum(h[x] != h[tuple(x[m] ^ (m == i) for m in range(4))] for x in INS) for i in range(4)))


def klass(hbits):
    """fewer: depends on fewer than four inputs; full: symmetric under all swaps (count only);
    some: symmetric under some but not all swaps; none: symmetric under no swap."""
    h = dict(zip(INS, hbits))
    if not all(depends(h, i) for i in range(4)):
        return "fewer"
    sw = [swap_sym(h, i, j) for i, j in itertools.combinations(range(4), 2)]
    return "full" if all(sw) else ("some" if any(sw) else "none")


def score(j):
    v = classify_rules_ties(rules_of(JOBS[j]))
    return dict(phi_default=v.phi_default, phi_every=v.phi_every, phi_some=v.phi_some, n_tied_states=v.n_tied_states)


def census():
    reps = {}
    for n in range(1 << 16):
        c = canon(to_bits(n))
        reps.setdefault(c, []).append(n)
    return reps


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=7)
    args = ap.parse_args()
    reps = census()
    cls_tables, cls_orbits = Counter(), Counter()
    for c, members in reps.items():
        k = klass(to_bits(c))
        cls_tables[k] += len(members)
        cls_orbits[k] += 1
    print(f"orbits {len(reps)}; tables by class {dict(cls_tables)}; orbits by class {dict(cls_orbits)}")
    if args.quick:
        return
    order = sorted(reps)
    JOBS.extend(to_bits(c) for c in order)
    rng = np.random.default_rng(410)
    ctrl = []
    for _ in range(40):
        n = int(rng.integers(0, 1 << 16))
        bits = to_bits(n)
        pm = PERM_MAP[int(rng.integers(0, 24))]
        ctrl.append((bits, tuple(bits[m] for m in pm)))
    JOBS.extend(a for a, _ in ctrl)
    JOBS.extend(b for _, b in ctrl)
    with Pool(args.jobs) as pool:
        res = pool.map(score, range(len(JOBS)), chunksize=8)
    n_o = len(order)
    rows = []
    for c, s in zip(order, res[:n_o]):
        bits = to_bits(c)
        rows.append(dict(rep=c, size=len(reps[c]), klass=klass(bits), sens=list(sens_profile(bits)), **s))
    bs = lambda r: r["phi_some"] > PHI_EPS
    be = lambda r: r["phi_every"] > PHI_EPS
    summ = {}
    for k in ("fewer", "full", "some", "none"):
        rs = [r for r in rows if r["klass"] == k]
        summ[k] = dict(
            tables=sum(r["size"] for r in rs),
            orbits=len(rs),
            binds_some=sum(r["size"] for r in rs if bs(r)),
            binds_every=sum(r["size"] for r in rs if be(r)),
            orbits_binding=sum(1 for r in rs if bs(r)),
        )
    binders = [r for r in rows if bs(r)]
    tot = dict(
        tables=sum(r["size"] for r in rows),
        binds_some=sum(r["size"] for r in binders),
        binds_every=sum(r["size"] for r in rows if be(r)),
        max_phi_some=max(r["phi_some"] for r in rows),
    )
    ctrl_rows = []
    for i, (a, b) in enumerate(ctrl):
        pa, pb = res[n_o + i]["phi_some"], res[n_o + 40 + i]["phi_some"]
        ctrl_rows.append(dict(h=list(a), permuted=list(b), phi_a=pa, phi_b=pb, same=abs(pa - pb) < 1e-9))
    # hypothesis checks
    full_extreme = [r for r in rows if r["klass"] == "full"]
    summary = dict(classes=summ, total=tot, control_same=sum(c["same"] for c in ctrl_rows), control_n=40)
    out = dict(pyphi_version=version("pyphi"), phi_eps=PHI_EPS, summary=summary, rows=rows, controls=ctrl_rows)
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(out, separators=(",", ":")) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
