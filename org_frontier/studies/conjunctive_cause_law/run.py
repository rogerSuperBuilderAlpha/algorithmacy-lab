"""The cause side of the "all yes" hub with two kinds of noise: a fitted formula tested on new cells.

Run from the repo root: python org_frontier/studies/conjunctive_cause_law/run.py [--quick] [--write] [--jobs N] [--rescore]
Hypotheses and predictions: hypotheses.md, predictions.json (commit 21d5c892, the first commit on the study branch), before this ran.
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

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.direction import Direction  # noqa: E402
from pyphi.models.cuts import GeneralSetPartition  # noqa: E402

from org_frontier.classifier.classifier import cm_from_rules  # noqa: E402
from org_frontier.studies.conjunctive_cause_law.laws import cells as law_cells, predict, qstar  # noqa: E402
from org_frontier.studies.two_noises_conjunctive.run import cut_H, cut_P, tpm_both  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
TOL = 1e-6


def run_cell(cell):
    n, p, q = cell
    t, rules = tpm_both(n, p, q)
    cm = cm_from_rules(rules, n=n)
    net = pyphi.Network(t, cm=cm, node_labels=tuple(f"n{i}" for i in range(n)))
    sub = pyphi.Subsystem(net, (1,) * n, tuple(range(n)))
    sia = new_big_phi.sia(sub)
    st = sia.system_state
    out = dict(n=n, p=p, q=q, cause=float(sia.cause.phi), effect=float(sia.effect.phi), system=float(sia.phi),
               cause_cut=sia.cause.partition.cut_matrix(n).astype(int).tolist(),
               eff_cut=sia.effect.partition.cut_matrix(n).astype(int).tolist(),
               cause_state=[int(x) for x in st[Direction.CAUSE].state],
               effect_state=[int(x) for x in st[Direction.EFFECT].state])
    if cell in set(law_cells()[2]):
        for nm, mat in (("P", cut_P(n)), ("H", cut_H(n))):
            part = GeneralSetPartition(tuple(range(n)), mat, set_partition=[(i,) for i in range(n)], node_labels=sub.node_labels)
            out[f"cause_val_{nm}"] = float(new_big_phi.integration_value(Direction.CAUSE, sub, part, st).phi)
    return out


def score(rows):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    cross = set(law_cells()[2])
    for r in rows:
        n, p, q = r["n"], r["p"], r["q"]
        pr = predict(n, p, q)
        lab = f"n={n} p={p} q={q}"
        rec("H1", abs(r["cause"] - pr["cause"]) <= TOL, f"{lab} cause={r['cause']:.6f} pred={pr['cause']:.6f}")
        rec("H4", abs(r["system"] - pr["system"]) <= TOL and (r["system"] < r["effect"] - TOL) == (pr["system"] < pr["effect"] - 1e-9),
            f"{lab} system={r['system']:.6f} pred={pr['system']:.6f} effect={r['effect']:.6f}")
        rec("H5", abs(r["effect"] - pr["effect"]) <= TOL, f"{lab} effect={r['effect']:.6f} pred={pr['effect']:.6f}")
        rec("H6", r["cause_state"] == [1] * n and r["effect_state"] == [1] * n, f"{lab} cause_state={r['cause_state']} effect_state={r['effect_state']}")
        if (n, p, q) in cross:
            below = q < qstar(p, n - 1)
            want = (cut_P(n) if below else cut_H(n)).tolist()
            rec("H2", r["cause_cut"] == want and r["eff_cut"] == want, f"{lab} predicted cut {'P' if below else 'H'} (both sides)")
            rec("H3", abs(r["cause_val_P"] - pr["C_P"]) <= TOL, f"P {lab} val={r['cause_val_P']:.6f} pred={pr['C_P']:.6f}")
            rec("H3", abs(r["cause_val_H"] - pr["C_H"]) <= TOL, f"H {lab} val={r['cause_val_H']:.6f} pred={pr['C_H']:.6f}")
    return sc, miss


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--rescore", action="store_true")
    args = ap.parse_args()
    g, s, x = law_cells()
    if args.rescore:
        rows = json.loads((Path(__file__).parent / "results" / "results.json").read_text())["rows"]
    elif args.quick:
        rows = [run_cell(c) for c in [(4, 0.15, 0.01), (3, 0.03, 0.35)]]
    else:
        with ProcessPoolExecutor(args.jobs) as ex:
            rows = list(ex.map(run_cell, g + s + x))
    for r in rows:
        pr = predict(r["n"], r["p"], r["q"])
        print(f"n={r['n']} p={r['p']} q={r['q']} cause={r['cause']:.6f} (pred {pr['cause']:.6f}) effect={r['effect']:.6f} system={r['system']:.6f}")
    if args.quick:
        return
    sc, miss = score(rows)
    for h in sorted(sc):
        ok, tot = sc[h]
        print(f"{h}: {ok}/{tot} {'SUPPORTED' if ok == tot else 'REFUTED'}")
        for m_ in miss.get(h, [])[:12]:
            print("   miss", m_)
    if args.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), tol=TOL, scores={h: dict(held=v[0], of=v[1]) for h, v in sc.items()},
            misses=miss, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
