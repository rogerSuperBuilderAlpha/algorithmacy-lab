"""Cause value at single-node cuts of a threshold hub, predicted from the cause repertoire by hand.

Run from the repo root: python org_frontier/studies/cause_cut_repertoire/run.py [--quick] [--write] [--jobs N]
Hypotheses and predictions: hypotheses.md, predictions.json (commit 798ace81, the first commit on the study branch), before this ran.
"""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.direction import Direction  # noqa: E402
from pyphi.models.cuts import GeneralSetPartition  # noqa: E402

from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.cause_cut_repertoire.laws import cells, values  # noqa: E402
from org_frontier.studies.threshold_hub_laws.run import threshold_hub  # noqa: E402
from org_frontier.studies.two_noises_conjunctive.run import cut_H, cut_P  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
TOL, ZERO = 1e-6, 1e-9


def node_cut(n, j):
    c = np.zeros((n, n), dtype=int)
    c[j, :] = 1
    c[j, j] = 0
    return c


def run_cell(cell):
    m, k, p, q = cell
    n = m + 1
    rules = threshold_hub(m, k)
    t = tpm_from_rules(rules, n=n).copy()
    t[:, 1:] = (1 - q) * t[:, 1:] + q * (1 - t[:, 1:])
    t[:, 0] = (1 - p) * t[:, 0] + p * (1 - t[:, 0])
    net = pyphi.Network(t, cm=cm_from_rules(rules, n=n), node_labels=tuple(f"n{i}" for i in range(n)))
    sub = pyphi.Subsystem(net, (1,) * n, tuple(range(n)))
    st = new_big_phi.system_intrinsic_information(sub)

    def cause_at(mat):
        part = GeneralSetPartition(tuple(range(n)), mat, set_partition=[(i,) for i in range(n)], node_labels=sub.node_labels)
        return float(new_big_phi.integration_value(Direction.CAUSE, sub, part, st).phi)

    return dict(m=m, k=k, p=p, q=q, cause_state=[int(x) for x in st[Direction.CAUSE].state],
                person=[cause_at(node_cut(n, j)) for j in range(1, n)], hub=cause_at(cut_H(n)), people=cause_at(cut_P(n)))


def score(rows):
    sc, miss, by = {}, {}, {}

    def rec(h, ok, lab, rule):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        b = by.setdefault(h, {}).setdefault(f"{rule[0]}-of-{rule[1]}", [0, 0])
        b[1] += 1
        if ok:
            sc[h][0] += 1
            b[0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    for r in rows:
        m, k, p, q = r["m"], r["k"], r["p"], r["q"]
        v = values(m, k, p, q)
        rule, lab = (m, k), f"m={m} k={k} p={p} q={q}"
        for j in range(1, m + 1):
            obs = r["person"][j - 1]
            if j <= k:
                rec("H1", abs(obs - v["on"]) <= TOL, lab + f" person{j} obs={obs:.6f} pred={v['on']:.6f}", rule)
            else:
                rec("H2", abs(obs) <= ZERO, lab + f" person{j} obs={obs:.6f}", rule)
        rec("H3", abs(r["people"] - v["people"]) <= TOL, lab + f" obs={r['people']:.6f} pred={v['people']:.6f}", rule)
        rec("H4", abs(r["hub"] - v["hub"]) <= TOL, lab + f" obs={r['hub']:.6f} pred={v['hub']:.6f}", rule)
        rec("H5", r["cause_state"] == [1] * (k + 1) + [0] * (m - k), lab + f" state={r['cause_state']}", rule)
    return sc, miss, by


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        for cell in [(3, 2, 0.05, 0.10), (4, 3, 0.15, 0.25)]:
            r = run_cell(cell)
            v = values(*cell)
            print(f"m={cell[0]} k={cell[1]} p={cell[2]} q={cell[3]} person1={r['person'][0]:.6f} (pred {v['on']:.6f}) "
                  f"cutP={r['people']:.6f} (pred {v['people']:.6f}) hub={r['hub']:.6f} (pred {v['hub']:.6f})")
        return
    cs = cells()
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_cell, cs))
    else:
        rows = [run_cell(c) for c in cs]
    sc, miss, by = score(rows)
    for h in sorted(sc):
        print(f"{h}: {sc[h][0]}/{sc[h][1]}   by rule: " + str({k: f'{v[0]}/{v[1]}' for k, v in by[h].items()}))
        for lab in miss.get(h, [])[:6]:
            print("   miss:", lab)
    if a.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, by_rule=by, rows=rows), separators=(",", ":")))


if __name__ == "__main__":
    main()
