"""Why the cause selectivity is 1/(2^n - n - 1) and why the OR/OR all-ones cause state is (1, 1, 0, ...).

Run from the repo root: python org_frontier/studies/cause_selectivity_derivation/run.py [--quick] [--write] [--k6-partitions]
Hypotheses are fixed in hypotheses.md (commit 98d0d35f). Reuses per-partition scoring from cut_ties.
"""
import argparse
import itertools
import json
import math
import os
import sys
import time
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from pyphi import new_big_phi  # noqa: E402
from pyphi.direction import Direction  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.studies.cut_ties import run as ct  # noqa: E402

SYSTEMS = [("AND", 0), ("OR", 1)]


def scalar(rep):
    a = np.asarray(rep, dtype=float)
    return float(a.reshape(())) if a.size == 1 else None


def impossible_states(op, n):
    """States with zero cause probability by the derivation in hypotheses.md."""
    if op == "AND":   # current all zeros: all-ones and the n one-zero states
        return {s for s in itertools.product((0, 1), repeat=n) if sum(s) >= n - 1}
    return {s for s in itertools.product((0, 1), repeat=n) if sum(s) <= 1}  # OR, current all ones


def ev(p):
    sub, n = ct._G["sub"], len(ct._G["labels"])
    e = new_big_phi.evaluate_partition(p, sub, ct._G["state"])
    cm = p.cut_matrix(n)
    return dict(pairs=int(cm.sum()), cause=float(e.cause.phi), effect=float(e.effect.phi), sel=float(e.cause.selectivity),
                cut_in=[int(cm[:, j].sum()) for j in range(n)],
                c_unpart=scalar(e.cause.repertoire), c_part=scalar(e.cause.partitioned_repertoire))


def repertoire_check(k, op, bit):
    sub, labels, n = ct.build(k, "complete", op, op, bit)
    ct.init(k, "complete", op, op, bit)
    nodes = tuple(range(n))
    rep = np.asarray(sub.repertoire(Direction.CAUSE, nodes, nodes)).squeeze()
    imp = impossible_states(op, n)
    p = 1.0 / (2 ** n - n - 1)
    ok = True
    for s in itertools.product((0, 1), repeat=n):
        want = 0.0 if s in imp else p
        ok &= abs(float(rep[s]) - want) < PHI_EPS
    cs = tuple(int(x) for x in ct._G["state"][Direction.CAUSE].state)
    want_state = (0,) * n if op == "AND" else (1, 1) + (0,) * (n - 2)
    return dict(op=op, k=k, n=n, state=bit, n_impossible=len(imp), rep_ok=bool(ok), cause_state=list(cs), cause_state_ok=cs == want_state,
                predicted_selectivity=p)


def partition_check(k, op, bit, procs):
    sub, labels, n = ct.build(k, "complete", op, op, bit)
    ct.init(k, "complete", op, op, bit)
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    t0 = time.time()
    with Pool(procs, initializer=ct.init, initargs=(k, "complete", op, op, bit)) as pool:
        rows = pool.map(ev, plist, chunksize=8)
    secs = time.time() - t0
    close = lambda a, b: a is not None and b is not None and abs(a - b) < PHI_EPS  # noqa: E731
    q = 1 - 2.0 ** -(n - 1)
    form = lambda r: -sum(math.log2(q) for c in r["cut_in"] if c == n - 1)  # noqa: E731
    sels = sorted({round(r["sel"], 9) for r in rows})
    return dict(op=op, k=k, n=n, state=bit, n_partitions=len(rows), seconds=round(secs, 1), selectivities=sels,
                n_sel_pred=sum(close(r["sel"], 1.0 / (2 ** n - n - 1)) for r in rows),
                n_cause_formula=sum(close(r["cause"], r["sel"] * math.log2(r["c_unpart"] / r["c_part"])) for r in rows),
                n_cause_eq_effect=sum(close(r["cause"], r["effect"]) for r in rows),
                n_effect_formula=sum(close(r["effect"], form(r)) for r in rows))


def control(procs):
    sub, labels, n = ct.build(3, "complete", "AND", "AND", 1)
    ct.init(3, "complete", "AND", "AND", 1)
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    with Pool(procs, initializer=ct.init, initargs=(3, "complete", "AND", "AND", 1)) as pool:
        rows = pool.map(ev, plist, chunksize=8)
    ok_all = all(abs(min(r["cause"], r["effect"]) - r["pairs"]) < PHI_EPS for r in rows)
    phi = float(new_big_phi.sia(sub).phi)
    return len(rows), phi, ok_all


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--k6-partitions", action="store_true")
    ap.add_argument("--procs", type=int, default=6)
    args = ap.parse_args()
    n_p, phi, ok_all = control(args.procs)
    ok = n_p == 150 and abs(phi - 12.0) < 1e-6 and ok_all
    print(f"C1 k=3 complete AND/AND all-ones: {n_p} partitions, raw φ = cut count in all: {ok_all}, reported φ={phi:.6f}: {'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        raise SystemExit("control failed")
    if args.quick:
        return
    reps = []
    for op, bit in SYSTEMS:
        for k in range(2, 7):
            r = repertoire_check(k, op, bit)
            reps.append(r)
            print(f"{op}/{op} state={bit} k={k} impossible={r['n_impossible']} repertoire matches={r['rep_ok']} cause state={r['cause_state']} as predicted={r['cause_state_ok']} "
                  f"1/{2 ** r['n'] - r['n'] - 1}", flush=True)
    parts = []
    t0 = time.time()
    for op, bit in SYSTEMS:
        r = partition_check(5, op, bit, args.procs)
        parts.append(r)
        print(f"{op}/{op} k=5 partitions={r['n_partitions']} {r['seconds']}s selectivities={r['selectivities']} sel=pred:{r['n_sel_pred']} "
              f"cause=sel*log:{r['n_cause_formula']} cause=effect:{r['n_cause_eq_effect']} effect=formula:{r['n_effect_formula']}", flush=True)
    k5_secs = time.time() - t0
    print(f"k=5 partition runs took {k5_secs:.0f}s", flush=True)
    if args.k6_partitions or k5_secs < 600:
        for op, bit in SYSTEMS:
            r = partition_check(6, op, bit, args.procs)
            parts.append(r)
            print(f"{op}/{op} k=6 partitions={r['n_partitions']} {r['seconds']}s selectivities={r['selectivities']} sel=pred:{r['n_sel_pred']} "
                  f"cause=sel*log:{r['n_cause_formula']}", flush=True)
    p5 = [r for r in parts if r["k"] == 5]
    and5 = [r for r in p5 if r["op"] == "AND"]
    or5 = [r for r in p5 if r["op"] == "OR"]
    full = lambda key, rs: all(r[key] == r["n_partitions"] for r in rs)  # noqa: E731
    scores = {
        "H1": all(r["rep_ok"] for r in reps),
        "H2": all(r["cause_state_ok"] for r in reps),
        "H3": all(r["selectivities"] == [round(1.0 / (2 ** r["n"] - r["n"] - 1), 9)] for r in parts),
        "H4": full("n_cause_formula", p5) and full("n_cause_eq_effect", and5),
        "H5": full("n_effect_formula", or5),
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS, k5_seconds=round(k5_secs, 1),
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()}, repertoire_checks=reps, partition_checks=parts), indent=1) + "\n")


if __name__ == "__main__":
    main()
