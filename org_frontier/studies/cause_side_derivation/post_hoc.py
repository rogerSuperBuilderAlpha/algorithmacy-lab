"""POST HOC (not pre-registered): why do H2 and H3 fail? (a) is the cause side's cut applied to rows instead of columns of the cut matrix? (b) is each value
selectivity x log2(unpartitioned probability / partitioned probability)?

Written after seeing that H2 and H3 failed in the main run. For every partition of AND/AND all-zeros and OR/OR all-ones (k = 2..4), and the matched
systems as a sanity check, compare PyPhi's partitioned cause probability with a hand-computed product over nodes
q_j = P(node j shows its current value | cut inputs are fair coins, other inputs at the specified cause state), for two orientations of the cut matrix.
Run from the repo root: python org_frontier/studies/cause_side_derivation/post_hoc.py [--write]
"""
import argparse
import itertools
import json
import os
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from pyphi import new_big_phi  # noqa: E402
from pyphi.direction import Direction  # noqa: E402
from org_frontier.studies.cut_ties import run as ct  # noqa: E402

SYSTEMS = [("AND", 1), ("OR", 0), ("AND", 0), ("OR", 1)]
RULE = {"AND": all, "OR": any}


def pred(op, bit, n, cm, s, by):
    """Product over nodes j of P(rule(inputs) == bit); by='col' cuts inputs of j (column j), by='row' cuts the outputs of node j (row j) as inputs elsewhere."""
    out = 1.0
    for j in range(n):
        others = [i for i in range(n) if i != j]
        cut = [i for i in others if (cm[i, j] if by == "col" else cm[j, i])]
        fixed = [s[i] for i in others if i not in cut]
        tot = 0
        for coins in itertools.product((0, 1), repeat=len(cut)):
            tot += int(int(RULE[op](list(fixed) + list(coins))) == bit)
        out *= tot / 2 ** len(cut)
    return out


def ev(p):
    sub, n = ct._G["sub"], len(ct._G["labels"])
    ss = ct._G["state"]
    e = new_big_phi.evaluate_partition(p, sub, ss)
    cm = p.cut_matrix(n)
    s = tuple(ss[Direction.CAUSE].state)
    f = lambda x: float(np.asarray(x).reshape(()))  # noqa: E731
    cu, cp, eu, ep = f(e.cause.repertoire), f(e.cause.partitioned_repertoire), f(e.effect.repertoire), f(e.effect.partitioned_repertoire)
    cs_sel, es_sel = float(e.cause.selectivity), float(e.effect.selectivity)
    return dict(c_part=cp, cs=list(s), c_sel=cs_sel, e_sel=es_sel,
                c_form=cs_sel * float(np.log2(cu / cp)), e_form=es_sel * float(np.log2(eu / ep)), cause=float(e.cause.phi), effect=float(e.effect.phi),
                col=pred(ct._G["op"], ct._G["bit"], n, cm, s, "col"), row=pred(ct._G["op"], ct._G["bit"], n, cm, s, "row"))


def init(k, op, bit):
    ct.init(k, "complete", op, op, bit)
    ct._G.update(op=op, bit=bit)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    res = []
    for op, bit in SYSTEMS:
        for k in (2, 3, 4):
            sub, labels, n = ct.build(k, "complete", op, op, bit)
            plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
            with Pool(6, initializer=init, initargs=(k, op, bit)) as pool:
                rows = pool.map(ev, plist, chunksize=8)
            r = dict(op=op, state=bit, k=k, n_partitions=len(rows), cause_state=rows[0]["cs"],
                     n_match_col=sum(abs(x["c_part"] - x["col"]) < 1e-9 for x in rows),
                     n_match_row=sum(abs(x["c_part"] - x["row"]) < 1e-9 for x in rows),
                     cause_selectivity=sorted({round(x["c_sel"], 9) for x in rows}), effect_selectivity=sorted({round(x["e_sel"], 9) for x in rows}),
                     n_cause_eq_sel_log=sum(abs(x["cause"] - x["c_form"]) < 1e-9 for x in rows),
                     n_effect_eq_sel_log=sum(abs(x["effect"] - x["e_form"]) < 1e-9 for x in rows))
            res.append(r)
            print(f"{op}/{op} state={bit} k={k} cause state={r['cause_state']} partitions={r['n_partitions']} "
                  f"matches by columns={r['n_match_col']} by rows={r['n_match_row']} | cause selectivity={r['cause_selectivity']} effect selectivity={r['effect_selectivity']} "
                  f"cause=sel*log2(unpart/part):{r['n_cause_eq_sel_log']} effect=same:{r['n_effect_eq_sel_log']}", flush=True)
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "post_hoc.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
