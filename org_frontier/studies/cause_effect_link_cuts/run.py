"""Cause and effect value at every set of links of a threshold hub, against one likelihood-ratio rule written from the rules alone.

Run from the repo root: python org_frontier/studies/cause_effect_link_cuts/run.py [--quick] [--write] [--jobs N]
Hypotheses and predictions: hypotheses.md, predictions.json (the first commit on the study branch), before this ran.
"""
import argparse
import json
import math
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
from org_frontier.studies.cause_effect_link_cuts.laws import cells, dee, key, likelihoods, link_sets, value  # noqa: E402
from org_frontier.studies.threshold_hub_laws.run import threshold_hub  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
TOL, TOL_L = 1e-6, 1e-9


def link_matrix(n, Eh, S):
    c = np.zeros((n, n), dtype=int)
    for j in Eh:
        c[0, j] = 1
    for j in S:
        c[j, 0] = 1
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
    out = {}
    for Eh, S in link_sets(m):
        part = GeneralSetPartition(tuple(range(n)), link_matrix(n, Eh, S), set_partition=[(i,) for i in range(n)], node_labels=sub.node_labels)
        cs = sub.apply_cut(part)
        rec = []
        for d in (Direction.CAUSE, Direction.EFFECT):
            s = tuple(int(x) for x in st[d].state)
            val = float(new_big_phi.integration_value(d, sub, part, st).phi)
            fr = cs.forward_repertoire(d, sub.node_indices, sub.node_indices, s)
            rec += [val, float(np.asarray(fr).squeeze()[s])]
        out[key(Eh, S)] = rec
    return dict(m=m, k=k, p=p, q=q, cause_state=[int(x) for x in st[Direction.CAUSE].state], effect_state=[int(x) for x in st[Direction.EFFECT].state], cuts=out)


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
        cuts = r["cuts"]
        for Eh, S in link_sets(m):
            kk = key(Eh, S)
            cv, cf, ev, ef = cuts[kk]
            pc, pe = value(m, k, p, q, Eh, S, "cause"), value(m, k, p, q, Eh, S, "effect")
            rec("H1", abs(cv - pc) <= TOL, lab + f" {kk} obs={cv:.6f} pred={pc:.6f}", rule)
            rec("H2", abs(ev - pe) <= TOL, lab + f" {kk} obs={ev:.6f} pred={pe:.6f}", rule)
            rec("H3", abs(cf - likelihoods(m, k, p, q, Eh, S, "cause")[1]) <= TOL_L, lab + f" cause {kk}", rule)
            rec("H3", abs(ef - likelihoods(m, k, p, q, Eh, S, "effect")[1]) <= TOL_L, lab + f" effect {kk}", rule)
            if Eh and S:
                a = cuts[key(Eh, ())]
                b = cuts[key((), S)]
                rec("H5", abs(cv - (a[0] + b[0])) <= TOL and abs(ev - (a[2] + b[2])) <= TOL, lab + f" {kk}", rule)
        a_, D = (1 - q) ** m, dee(m, k, p, q)
        P = (1 - p) * a_
        for j in range(1, m + 1):
            c_h, e_h = cuts[key((j,), ())][0], cuts[key((j,), ())][2]
            ok = abs(c_h - P / D * math.log2(2 * (1 - q))) <= TOL and abs(e_h - P * math.log2(2 * (1 - q))) <= TOL
            rec("H4", ok, lab + f" hub->{j} cause={c_h:.6f} effect={e_h:.6f}", rule)
            if j > k:
                rec("H4", abs(cuts[key((), (j,))][0]) <= TOL_L, lab + f" {j}->hub cause={cuts[key((), (j,))][0]:.6g}", rule)
    return sc, miss, by


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        for cell in [(3, 2, 0.07, 0.10), (4, 3, 0.20, 0.35)]:
            r = run_cell(cell)
            Eh, S = (1,), (2, 3)
            kk = key(Eh, S)
            print(f"m={cell[0]} k={cell[1]} p={cell[2]} q={cell[3]} {kk} cause obs={r['cuts'][kk][0]:.6f} pred={value(*cell, Eh, S, 'cause'):.6f} effect obs={r['cuts'][kk][2]:.6f} pred={value(*cell, Eh, S, 'effect'):.6f}")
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
