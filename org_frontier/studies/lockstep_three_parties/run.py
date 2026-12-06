"""Lockstep symmetry with three parties (see hypotheses.md, fixed before computation).

Run from the repo root: python org_frontier/studies/lockstep_three_parties/run.py [--quick] [--write] [--jobs N]
"""
import argparse
import itertools
import json
import os
import sys
import warnings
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
ONE = [(0, 0), (0, 1), (1, 0), (1, 1)]  # const0, copy, NOT, const1 (table over S = 0, 1)
INS = list(itertools.product((0, 1), repeat=3))
JOBS = []  # (kind, reads(3 indices into ONE), h bits); workers inherit by fork


def rules_of(reads, hbits):
    """Nodes 0..2 = parties P1..P3, node 3 = S. P_i' = ONE[reads[i]][S]; S' = h(P1, P2, P3)."""
    h = dict(zip(INS, hbits))
    parties = [(lambda x, t=ONE[r]: t[x[3]]) for r in reads]
    return parties + [lambda x: h[(x[0], x[1], x[2])]]


def swap_sym(h, i, j):
    for x in INS:
        y = list(x)
        y[i], y[j] = y[j], y[i]
        if h[x] != h[tuple(y)]:
            return False
    return True


def depends(h, i):
    for x in INS:
        y = list(x)
        y[i] ^= 1
        if h[x] != h[tuple(y)]:
            return True
    return False


def klass(hbits):
    h = dict(zip(INS, hbits))
    if not all(depends(h, i) for i in range(3)):
        return "fewer"
    sw = [swap_sym(h, i, j) for i, j in ((0, 1), (0, 2), (1, 2))]
    return "full" if all(sw) else ("pair" if any(sw) else "none")


def aligned_counterpart(reads, hbits):
    """All-copy form equivalent by renaming each party's values: flip h's input i when party i negates S."""
    h = dict(zip(INS, hbits))
    flip = tuple(1 if r == 2 else 0 for r in reads)
    return tuple(h[tuple(x[i] ^ flip[i] for i in range(3))] for x in INS)


def score(j):
    _, reads, hbits = JOBS[j]
    v = classify_rules_ties(rules_of(reads, hbits))
    return dict(phi_default=v.phi_default, phi_every=v.phi_every, phi_some=v.phi_some, n_tied_states=v.n_tied_states)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    tables = list(itertools.product((0, 1), repeat=8))
    counts = {}
    for t in tables:
        counts[klass(t)] = counts.get(klass(t), 0) + 1
    print(f"classes of h: fewer than three inputs {counts['fewer']}, full {counts['full']}, "
          f"pair only {counts['pair']}, none {counts['none']}")
    if args.quick:
        return
    rng = np.random.default_rng(310)
    ctrl = []
    for _ in range(24):
        reads = tuple(int(rng.choice([1, 2])) for _ in range(3))
        hb = tuple(int(b) for b in rng.integers(0, 2, size=8))
        ctrl.append((reads, hb))
    rng2 = np.random.default_rng(311)
    const = []
    for _ in range(20):
        reads = [int(rng2.choice([0, 1, 2, 3])) for _ in range(3)]
        if all(r in (1, 2) for r in reads):
            reads[int(rng2.integers(3))] = int(rng2.choice([0, 3]))
        const.append((tuple(reads), tuple(int(b) for b in rng2.integers(0, 2, size=8))))
    JOBS.extend(("main", (1, 1, 1), t) for t in tables)
    JOBS.extend(("ctrl", r, t) for r, t in ctrl)
    JOBS.extend(("const", r, t) for r, t in const)
    with Pool(args.jobs) as pool:
        res = pool.map(score, range(len(JOBS)), chunksize=1)
    main_rows = []
    for t, s in zip(tables, res[:256]):
        main_rows.append(dict(h=list(t), klass=klass(t), **s))
    byk = {}
    for r in main_rows:
        byk.setdefault(r["klass"], []).append(r)
    bs = lambda r: r["phi_some"] > PHI_EPS
    be = lambda r: r["phi_every"] > PHI_EPS
    summ = {k: dict(n=len(v), binds_some=sum(map(bs, v)), binds_every=sum(map(be, v))) for k, v in byk.items()}
    ctrl_rows = []
    index = {tuple(r["h"]): r for r in main_rows}
    for (reads, hb), s in zip(ctrl, res[256:256 + 24]):
        base = index[aligned_counterpart(reads, hb)]
        ctrl_rows.append(dict(reads=list(reads), h=list(hb), phi_some=s["phi_some"], base_phi_some=base["phi_some"],
                              same=bool(abs(s["phi_some"] - base["phi_some"]) < 1e-9
                                        and (s["phi_some"] > PHI_EPS) == bs(base))))
    const_rows = [dict(reads=list(r), h=list(t), phi_some=s["phi_some"]) for (r, t), s in zip(const, res[256 + 24:])]
    tot_bind = sum(map(bs, main_rows))
    tie_dep = sum(bs(r) and not be(r) for r in main_rows)
    out = dict(classes=summ, binding_total=tot_bind, tie_dependent_binders=tie_dep,
               tie_dependent_share=(tie_dep / tot_bind if tot_bind else 0.0),
               control_same=sum(c["same"] for c in ctrl_rows), control_n=len(ctrl_rows),
               const_binding=sum(r["phi_some"] > PHI_EPS for r in const_rows), const_n=len(const_rows))
    for k in ("fewer", "full", "pair", "none"):
        s = summ[k]
        print(f"class {k}: {s['n']} tables; bind under some tie choice {s['binds_some']}; under every {s['binds_every']}")
    print(f"binding total {tot_bind}; tie-dependent binders {tie_dep} ({out['tie_dependent_share']:.4f})")
    print(f"renaming control same: {out['control_same']}/{out['control_n']}; constant-read forms binding: "
          f"{out['const_binding']}/{out['const_n']}")
    h = {"H1": summ["fewer"]["binds_some"] == 0,
         "H2": summ["none"]["binds_some"] == 0,
         "H3": 4 <= summ["full"]["binds_some"] <= 13,
         "H4": 0.05 <= summ["pair"]["binds_some"] / summ["pair"]["n"] <= 0.60,
         "H5": out["control_same"] == out["control_n"] == 24,
         "H6": out["tie_dependent_share"] >= 0.25,
         "H7": out["const_binding"] == 0 and out["const_n"] == 20}
    for k, ok in h.items():
        print(f"{k}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        o = HERE / "results"
        o.mkdir(exist_ok=True)
        (o / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            summary=out, rows=main_rows, controls=ctrl_rows, constant_reads=const_rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
