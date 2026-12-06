"""Effect value at every cut set of a threshold hub, against one likelihood-ratio rule written from the rules alone.

Run from the repo root: python org_frontier/studies/effect_group_cuts/run.py [--quick] [--write] [--jobs N]
Hypotheses and predictions: hypotheses.md, predictions.json (the first commit on the study branch), before this ran.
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
from org_frontier.studies.effect_group_cuts.laws import all_cuts, cells, dee, effect_value, likelihoods  # noqa: E402
from org_frontier.studies.threshold_hub_laws.run import threshold_hub  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
TOL, TOL_L = 1e-6, 1e-9


def cut_matrix(n, C):
    c = np.zeros((n, n), dtype=int)
    for j in C:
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
    s = tuple(int(x) for x in st[Direction.EFFECT].state)
    out = {}
    cause_hub = None
    for C in all_cuts(m):
        part = GeneralSetPartition(tuple(range(n)), cut_matrix(n, C), set_partition=[(i,) for i in range(n)], node_labels=sub.node_labels)
        val = float(new_big_phi.integration_value(Direction.EFFECT, sub, part, st).phi)
        fr = sub.apply_cut(part).forward_repertoire(Direction.EFFECT, sub.node_indices, sub.node_indices, s)
        out["".join(map(str, C))] = [val, float(np.asarray(fr).squeeze()[s])]
        if C == (0,):
            cause_hub = float(new_big_phi.integration_value(Direction.CAUSE, sub, part, st).phi)
    unc = float(np.asarray(sub.forward_repertoire(Direction.EFFECT, sub.node_indices, sub.node_indices, s)).squeeze()[s])
    return dict(m=m, k=k, p=p, q=q, state=list(s), uncut=unc, cause_hub=cause_hub, cuts=out)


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
        a = (1 - q) ** m
        rec("H3", r["state"] == [1] * (m + 1) and abs(r["uncut"] - (1 - p) * a) <= TOL_L, lab + f" state={r['state']} uncut={r['uncut']:.9f}", rule)
        cuts = r["cuts"]
        rec("H4", abs(cuts["0"][0] / r["cause_hub"] - dee(m, k, p, q)) <= TOL, lab + f" ratio={cuts['0'][0] / r['cause_hub']:.6f} D={dee(m, k, p, q):.6f}", rule)
        for key, (val, fwd) in cuts.items():
            C = tuple(int(c) for c in key)
            pred = effect_value(m, k, p, q, C)
            full, cut = likelihoods(m, k, p, q, C)
            rec("H1", abs(val - pred) <= TOL, lab + f" C={key} obs={val:.6f} pred={pred:.6f}", rule)
            rec("H3", abs(fwd - cut) <= TOL_L, lab + f" C={key} fwd={fwd:.9f} hand={cut:.9f}", rule)
            S = [j for j in C if j >= 1]
            if 0 not in C:
                if len(S) <= m - k:
                    rec("H2", abs(val) <= TOL_L, lab + f" C={key} obs={val:.6g} (expected 0)", rule)
                else:
                    rec("H2", val > 0, lab + f" C={key} obs={val:.6g} (expected > 0)", rule)
            elif len(C) > 1:
                base = cuts["0"][0]
                ok = val >= base - 1e-9 and ((abs(val - base) <= 1e-9) == (len(S) <= m - k))
                rec("H5", ok, lab + f" C={key} obs={val:.6f} hub={base:.6f}", rule)
    return sc, miss, by


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        for cell in [(4, 2, 0.04, 0.08), (5, 3, 0.18, 0.30)]:
            r = run_cell(cell)
            for key in ["0", "123", "1234"]:
                print(f"m={cell[0]} k={cell[1]} p={cell[2]} q={cell[3]} C={key} obs={r['cuts'][key][0]:.6f} pred={effect_value(*cell, tuple(int(c) for c in key)):.6f}")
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
