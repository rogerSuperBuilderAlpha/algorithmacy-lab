"""Is the spare-voter cause formula the cause value at one cut (person 1's links), whatever PyPhi reports?

Run from the repo root: python org_frontier/studies/cut_level_cause_law/run.py [--quick] [--write] [--jobs N]
Hypotheses and predictions: hypotheses.md, predictions.json (commit 7f8d0791, the first commit on the study branch), before this ran.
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
from org_frontier.studies.cut_level_cause_law.laws import cells, group, predict_cause  # noqa: E402
from org_frontier.studies.threshold_hub_laws.run import threshold_hub  # noqa: E402
from org_frontier.studies.two_noises_conjunctive.run import cut_P  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
TOL, ZERO = 1e-6, 1e-9


def person1_cut(n):
    c = np.zeros((n, n), dtype=int)
    c[1, :] = 1
    c[1, 1] = 0
    return c


def edges(c):
    return sorted([int(a), int(b)] for a, b in zip(*np.nonzero(np.asarray(c))))


def run_cell(cell):
    m, k, p, q = cell
    n = m + 1
    rules = threshold_hub(m, k)
    t = tpm_from_rules(rules, n=n).copy()
    t[:, 1:] = (1 - q) * t[:, 1:] + q * (1 - t[:, 1:])
    t[:, 0] = (1 - p) * t[:, 0] + p * (1 - t[:, 0])
    net = pyphi.Network(t, cm=cm_from_rules(rules, n=n), node_labels=tuple(f"n{i}" for i in range(n)))
    sub = pyphi.Subsystem(net, (1,) * n, tuple(range(n)))
    sia = new_big_phi.sia(sub)
    st = sia.system_state
    out = dict(m=m, k=k, p=p, q=q, group=group(m, k), cause=float(sia.cause.phi), effect=float(sia.effect.phi), system=float(sia.phi),
               reported_cut=edges(sia.cause.partition.cut_matrix(n)), pred_cause_person1=predict_cause(m, k, p, q))
    for nm, mat in (("p1", person1_cut(n)), ("P", cut_P(n))):
        part = GeneralSetPartition(tuple(range(n)), mat, set_partition=[(i,) for i in range(n)], node_labels=sub.node_labels)
        out[f"cause_{nm}"] = float(new_big_phi.integration_value(Direction.CAUSE, sub, part, st).phi)
        out[f"effect_{nm}"] = float(new_big_phi.integration_value(Direction.EFFECT, sub, part, st).phi)
    out["person1_edges"] = edges(person1_cut(n))
    return out


def score(rows):
    sc, miss, by = {}, {}, {}

    def rec(h, ok, lab, key):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        b = by.setdefault(h, {}).setdefault(key, [0, 0])
        b[1] += 1
        if ok:
            sc[h][0] += 1
            b[0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    for r in rows:
        g_ = r["group"]
        lab = f"m={r['m']} k={r['k']} p={r['p']} q={r['q']}"
        spare = g_.startswith("spare")
        gk = "spare" if spare else g_
        rec("H1", abs(r["cause_p1"] - r["pred_cause_person1"]) <= TOL, lab + f" cause_p1={r['cause_p1']:.6f} pred={r['pred_cause_person1']:.6f}", gk)
        if g_ == "allyes":
            rec("H2a", abs(r["cause"] - r["cause_p1"]) > ZERO, lab + f" reported={r['cause']:.6f} p1={r['cause_p1']:.6f}", g_)
            rec("H2b", r["reported_cut"] != r["person1_edges"], lab, g_)
        if g_ == "spare_hi":
            rec("H3", r["cause_P"] < r["cause_p1"] - ZERO, lab + f" causeP={r['cause_P']:.6f} p1={r['cause_p1']:.6f}", g_)
        if g_ == "spare_lo":
            rec("H3", r["cause_P"] > r["cause_p1"] + ZERO, lab + f" causeP={r['cause_P']:.6f} p1={r['cause_p1']:.6f}", g_)
        if spare:
            rec("H4", min(r["cause_P"], r["effect_P"]) > ZERO, lab + f" causeP={r['cause_P']:.6f} effectP={r['effect_P']:.6f}", g_)
            rec("H5", r["effect_p1"] <= ZERO, lab + f" effect_p1={r['effect_p1']:.6f}", "spare")
        else:
            rec("H5", r["effect_p1"] > ZERO, lab + f" effect_p1={r['effect_p1']:.6f}", g_)
    return sc, miss, by


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        for cell in [(3, 2, 0.06, 0.12), (3, 3, 0.06, 0.12)]:
            r = run_cell(cell)
            print(f"m={cell[0]} k={cell[1]} p={cell[2]} q={cell[3]} cause_person1_cut={r['cause_p1']:.6f} (pred {r['pred_cause_person1']:.6f}) reported_cause={r['cause']:.6f}")
        return
    cs = cells()
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_cell, cs))
    else:
        rows = [run_cell(c) for c in cs]
    sc, miss, by = score(rows)
    for h in sorted(sc):
        print(f"{h}: {sc[h][0]}/{sc[h][1]}   by group: " + str({k: f'{v[0]}/{v[1]}' for k, v in by[h].items()}))
        for lab in miss.get(h, [])[:8]:
            print("   miss:", lab)
    if a.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, by_group=by, rows=rows), separators=(",", ":")))


if __name__ == "__main__":
    main()
