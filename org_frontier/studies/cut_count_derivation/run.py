"""Why is raw φ the cut-matrix count in AND/AND (all-ones) and OR/OR (all-zeros)? Cause side, effect side and repertoires per partition.

Run from the repo root: python org_frontier/studies/cut_count_derivation/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Reuses per-partition scoring from cut_ties.
"""
import argparse
import json
import math
import os
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from pyphi import new_big_phi  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.studies.cut_ties import run as ct  # noqa: E402

MATCHED = [("AND", "AND", 1), ("OR", "OR", 0)]


def rep_at(rep, state, n):
    # PyPhi returns the repertoire already evaluated at the specified state, as a 0-d array (first run assumed a full 2**n table).
    a = np.asarray(rep, dtype=float)
    if a.size == 1:
        return float(a.reshape(()))
    if a.size == 2 ** n:
        return float(a.reshape((2,) * n)[tuple(state)])
    return None


def ev(p):
    sub, n, state = ct._G["sub"], len(ct._G["labels"]), ct._G["bit"]
    e = new_big_phi.evaluate_partition(p, sub, ct._G["state"])
    cm = p.cut_matrix(n)
    cut_in = [int(cm[:, j].sum()) for j in range(n)]
    return dict(pairs=int(cm.sum()), phi=float(e.phi), cause=float(e.cause.phi), effect=float(e.effect.phi),
                cut_in=cut_in, p_unpart=rep_at(e.effect.repertoire, (state,) * n, n),
                p_part=rep_at(e.effect.partitioned_repertoire, (state,) * n, n))


def init(k, op, sh, bit):
    ct.init(k, "complete", op, sh, bit)
    ct._G["bit"] = bit


def study(k, op, sh, bit, procs):
    sub, labels, n = ct.build(k, "complete", op, sh, bit)
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    with Pool(procs, initializer=init, initargs=(k, op, sh, bit)) as pool:
        rows = pool.map(ev, plist, chunksize=8)
    chosen = new_big_phi.sia(sub)
    close = lambda a, b: a is not None and abs(a - b) < PHI_EPS  # noqa: E731
    out = dict(op=op, shared=sh, k=k, n=n, state=bit, n_partitions=len(rows),
               n_effect_eq=sum(close(r["effect"], r["pairs"]) for r in rows),
               n_cause_eq=sum(close(r["cause"], r["pairs"]) for r in rows),
               n_raw_eq=sum(close(r["phi"], r["pairs"]) for r in rows),
               n_unpart_one=sum(close(r["p_unpart"], 1.0) for r in rows),
               n_part_pow=sum(close(r["p_part"], 2.0 ** -r["pairs"]) for r in rows),
               reported_phi=float(chosen.phi))
    if (op, bit) == ("AND", 0):
        q = 1 - 2.0 ** -(n - 1)
        form = lambda r: -sum(math.log2(q) for c in r["cut_in"] if c == n - 1)  # noqa: E731
        out["n_effect_formula"] = sum(close(r["effect"], form(r)) for r in rows)
        out["n_raw_ne_count"] = sum(not close(r["phi"], r["pairs"]) for r in rows)
        out["n_cause_ne_count"] = sum(not close(r["cause"], r["pairs"]) for r in rows)
        out["n_effect_ne_count"] = sum(not close(r["effect"], r["pairs"]) for r in rows)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=6)
    args = ap.parse_args()
    c = study(3, "AND", "AND", 1, args.procs)
    ok = c["n_partitions"] == 150 and c["n_raw_eq"] == 150 and abs(c["reported_phi"] - 12.0) < 1e-6
    print(f"C1 k=3 complete AND/AND: {c['n_raw_eq']} of {c['n_partitions']} partitions have raw φ = cut count, reported φ={c['reported_phi']:.6f}: "
          f"{'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        raise SystemExit("control failed")
    if args.quick:
        return
    res = []
    for op, sh, bit in MATCHED:
        for k in (2, 3, 4, 5):
            r = study(k, op, sh, bit, args.procs)
            res.append(r)
            print(f"{op}/{sh} k={k} partitions={r['n_partitions']} effect=count:{r['n_effect_eq']} cause=count:{r['n_cause_eq']} raw=count:{r['n_raw_eq']} "
                  f"p_unpart=1:{r['n_unpart_one']} p_part=2^-count:{r['n_part_pow']}", flush=True)
    scope = []
    for k in (2, 3, 4):
        r = study(k, "AND", "AND", 0, args.procs)
        scope.append(r)
        print(f"scope AND/AND zeros k={k} partitions={r['n_partitions']} effect=formula:{r['n_effect_formula']} raw!=count:{r['n_raw_ne_count']} "
              f"cause!=count:{r['n_cause_ne_count']} effect!=count:{r['n_effect_ne_count']}", flush=True)
    full = lambda key, rs: all(r[key] == r["n_partitions"] for r in rs)  # noqa: E731
    scores = {
        "H1": full("n_effect_eq", res), "H2": full("n_cause_eq", res), "H3": full("n_unpart_one", res) and full("n_part_pow", res),
        "H4": full("n_effect_formula", scope) and all(r["n_raw_ne_count"] >= 1 for r in scope),
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()}, matched=res, scope=scope), indent=1) + "\n")


if __name__ == "__main__":
    main()
