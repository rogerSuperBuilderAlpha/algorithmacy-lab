"""Cause selectivity at k = 7 and k = 8: prospective test of 1/(2^n - n - 1).

Run from the repo root: python org_frontier/studies/cause_selectivity_k7/run.py [--quick] [--write] [--procs N]
Hypotheses are fixed in hypotheses.md (commit ad634ab8). Reuses cause_selectivity_derivation.
"""
import argparse
import json
import math
import os
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from pyphi import new_big_phi  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.studies.cause_selectivity_derivation import run as cs  # noqa: E402
from org_frontier.studies.cut_ties import run as ct  # noqa: E402

SYSTEMS = cs.SYSTEMS


def partition_check(k, op, bit, procs):
    sub, labels, n = ct.build(k, "complete", op, op, bit)
    ct.init(k, "complete", op, op, bit)
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    with Pool(procs, initializer=ct.init, initargs=(k, "complete", op, op, bit)) as pool:
        rows = pool.map(cs.ev, plist, chunksize=64)
    close = lambda a, b: a is not None and b is not None and abs(a - b) < PHI_EPS  # noqa: E731
    q = 1 - 2.0 ** -(n - 1)
    form = lambda r: -sum(math.log2(q) for c in r["cut_in"] if c == n - 1)  # noqa: E731
    return dict(op=op, k=k, n=n, state=bit, n_partitions=len(rows), selectivities=sorted({round(r["sel"], 9) for r in rows}),
                n_sel_pred=sum(close(r["sel"], 1.0 / (2 ** n - n - 1)) for r in rows),
                n_cause_formula=sum(close(r["cause"], r["sel"] * math.log2(r["c_unpart"] / r["c_part"])) for r in rows),
                n_cause_le_effect=sum(r["cause"] <= r["effect"] + PHI_EPS for r in rows),
                n_cause_gt_effect=sum(r["cause"] > r["effect"] + PHI_EPS for r in rows),
                n_equal_and_positive=sum(close(r["cause"], r["effect"]) and r["effect"] > PHI_EPS for r in rows),
                n_effect_formula=sum(close(r["effect"], form(r)) for r in rows))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=6)
    args = ap.parse_args()
    n_p, phi, ok_all = cs.control(args.procs)
    ok = n_p == 150 and abs(phi - 12.0) < 1e-6 and ok_all
    print(f"C1 k=3 complete AND/AND all-ones: {n_p} partitions, raw φ = cut count in all: {ok_all}, reported φ={phi:.6f}: {'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        raise SystemExit("control failed")
    if args.quick:
        return
    reps = []
    for op, bit in SYSTEMS:
        for k in (7, 8):
            r = cs.repertoire_check(k, op, bit)
            reps.append(r)
            print(f"{op}/{op} state={bit} k={k} impossible={r['n_impossible']} repertoire matches={r['rep_ok']} cause state={r['cause_state']} as predicted={r['cause_state_ok']} "
                  f"1/{2 ** r['n'] - r['n'] - 1}", flush=True)
    parts = []
    for op, bit in SYSTEMS:
        r = partition_check(7, op, bit, args.procs)
        parts.append(r)
        print(f"{op}/{op} k=7 partitions={r['n_partitions']} selectivities={r['selectivities']} sel=pred:{r['n_sel_pred']} cause=sel*log:{r['n_cause_formula']} "
              f"cause<=effect:{r['n_cause_le_effect']} cause>effect:{r['n_cause_gt_effect']} equal&positive:{r['n_equal_and_positive']} effect=formula:{r['n_effect_formula']}", flush=True)
    andp = [r for r in parts if r["op"] == "AND"]
    orp = [r for r in parts if r["op"] == "OR"]
    full = lambda key, rs: all(r[key] == r["n_partitions"] for r in rs)  # noqa: E731
    scores = {
        "H1": all(r["rep_ok"] for r in reps),
        "H2": all(r["cause_state_ok"] for r in reps),
        "H3": all(r["selectivities"] == [round(1.0 / 247, 9)] and r["n_sel_pred"] == r["n_partitions"] for r in parts),
        "H4": full("n_cause_formula", parts) and full("n_cause_le_effect", andp) and all(r["n_equal_and_positive"] == 0 for r in andp),
        "H5": full("n_effect_formula", orp),
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
                                                            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()}, repertoire_checks=reps, partition_checks=parts), indent=1) + "\n")


if __name__ == "__main__":
    main()
