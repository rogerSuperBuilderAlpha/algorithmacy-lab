"""Cause value at the cut of every group of people (and the hub), against closed forms derived by hand.

Run from the repo root: python org_frontier/studies/cause_subset_cuts/run.py [--quick] [--write] [--jobs N]
Hypotheses and predictions: hypotheses.md, predictions.json (the first commit on the study branch), before this ran.
"""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from itertools import combinations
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
from org_frontier.studies.cause_subset_cuts.laws import base, cells, hub_value, subset_value, subsets  # noqa: E402
from org_frontier.studies.threshold_hub_laws.run import threshold_hub  # noqa: E402
from org_frontier.studies.two_noises_conjunctive.run import cut_H  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
TOL, ZERO = 1e-6, 1e-9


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

    groups = {"".join(map(str, S)): cause_at(cut_group(n, S)) for S in subsets(m)}
    return dict(m=m, k=k, p=p, q=q, hub=cause_at(cut_H(n)), groups=groups)


def cut_group(n, S):
    c = np.zeros((n, n), dtype=int)
    for j in S:
        c[j, :] = 1
        c[j, j] = 0
    return c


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
        rule, lab = (m, k), f"m={m} k={k} p={p} q={q}"
        a, h, d, pi = base(m, k, p, q)
        G = {tuple(int(c) for c in key): v for key, v in r["groups"].items()}
        for S, obs in G.items():
            t = sum(1 for j in S if j <= k)
            if t >= 1:
                pred = subset_value(m, k, p, q, S)
                rec("H1", abs(obs - pred) <= TOL, lab + f" S={S} obs={obs:.6f} pred={pred:.6f}", rule)
                rec("H4", obs > 0, lab + f" S={S} obs={obs:.6g}", rule)
            else:
                rec("H2", abs(obs) <= ZERO, lab + f" S={S} obs={obs:.6g}", rule)
        rec("H3", abs(r["hub"] - hub_value(m, k, p, q)) <= TOL, lab + f" obs={r['hub']:.6f} pred={hub_value(m, k, p, q):.6f}", rule)
        for S, obs in G.items():
            for j in range(1, m + 1):
                if j in S:
                    continue
                T = tuple(sorted(S + (j,)))
                up = G[T] - obs
                ok = up >= -1e-9 if j <= k else up <= 1e-9
                rec("H5", ok, lab + f" S={S}+{j} change={up:.6g}", rule)
        S_on = tuple(range(1, k + 1))
        best = max(G.items(), key=lambda kv: kv[1])
        pred = pi * np.log2((1 - p) / (2.0 ** -k * (1 - 2 * p) + p))
        rec("H6", best[0] == S_on and abs(best[1] - pred) <= TOL, lab + f" argmax={best[0]} val={best[1]:.6f} pred={pred:.6f}", rule)
    return sc, miss, by


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        for cell in [(4, 2, 0.08, 0.15), (5, 3, 0.20, 0.33)]:
            r = run_cell(cell)
            m = cell[0]
            for S in [(1, 2), (1, 3, 4), (2, 3, 4)]:
                key = "".join(map(str, S))
                print(f"m={m} k={cell[1]} p={cell[2]} q={cell[3]} S={key} obs={r['groups'][key]:.6f} pred={subset_value(*cell, S):.6f}")
            print(f"  hub obs={r['hub']:.6f} pred={hub_value(*cell):.6f}")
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
