"""POST HOC (not pre-registered): in AND/AND all-zeros at k = 5, H4's second clause (cause value = effect value) failed in most partitions. What are the two values there?

Written after seeing H4 fail. Run from the repo root: python org_frontier/studies/cause_selectivity_derivation/post_hoc.py [--write]
"""
import argparse
import collections
import json
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from pyphi import new_big_phi  # noqa: E402
from org_frontier.studies.cause_selectivity_derivation import run as r  # noqa: E402
from org_frontier.studies.cut_ties import run as ct  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    out = {}
    for k in (2, 3, 4, 5):
        sub, _, n = ct.build(k, "complete", "AND", "AND", 0)
        ct.init(k, "complete", "AND", "AND", 0)
        pl = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
        with Pool(6, initializer=ct.init, initargs=(k, "complete", "AND", "AND", 0)) as p:
            rows = p.map(r.ev, pl, chunksize=8)
        eq0 = sum(abs(x["cause"]) < 1e-9 and abs(x["effect"]) < 1e-9 for x in rows)
        eq_pos = sum(abs(x["cause"] - x["effect"]) < 1e-9 and x["effect"] > 1e-9 for x in rows)
        lt = sum(x["cause"] < x["effect"] - 1e-9 for x in rows)
        gt = sum(x["cause"] > x["effect"] + 1e-9 for x in rows)
        mx = max(x["cause"] for x in rows)
        out[k] = dict(n_partitions=len(rows), both_zero=eq0, equal_and_positive=eq_pos, cause_lt_effect=lt, cause_gt_effect=gt, max_cause=mx)
        print(f"k={k}: partitions={len(rows)} both zero={eq0} equal and positive={eq_pos} cause<effect={lt} cause>effect={gt} largest cause value={mx:.6f}", flush=True)
    if a.write:
        d = Path(__file__).with_name("results")
        d.mkdir(exist_ok=True)
        (d / "post_hoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
