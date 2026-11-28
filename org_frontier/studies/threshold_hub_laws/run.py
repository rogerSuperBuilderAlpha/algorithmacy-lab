"""Does the two-cut rule hold for k-of-m threshold hubs (majority, "any yes") with commit noise p and people noise q?

Run from the repo root: python org_frontier/studies/threshold_hub_laws/run.py [--quick] [--write] [--jobs N] [--rescore]
Hypotheses and predictions: hypotheses.md, predictions.json (commit 41af6192, the first commit on the study branch), before this ran.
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

from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.threshold_hub_laws.laws import cells as law_cells, predict, qstar  # noqa: E402
from org_frontier.studies.two_noises_conjunctive.run import cut_H, cut_P  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
TOL = 1e-6


def threshold_hub(m, k):
    n = m + 1
    rules = [None] * n
    rules[0] = lambda x, m=m, k=k: int(sum(x[1:m + 1]) >= k)
    for i in range(1, n):
        rules[i] = (lambda x: x[0])
    return rules


def run_cell(cell):
    m, k, p, q = cell
    n = m + 1
    rules = threshold_hub(m, k)
    t = tpm_from_rules(rules, n=n).copy()
    t[:, 1:] = (1 - q) * t[:, 1:] + q * (1 - t[:, 1:])
    t[:, 0] = (1 - p) * t[:, 0] + p * (1 - t[:, 0])
    cm = cm_from_rules(rules, n=n)
    net = pyphi.Network(t, cm=cm, node_labels=tuple(f"n{i}" for i in range(n)))
    sub = pyphi.Subsystem(net, (1,) * n, tuple(range(n)))
    sia = new_big_phi.sia(sub)
    st = sia.system_state
    out = dict(m=m, k=k, p=p, q=q, cause=float(sia.cause.phi), effect=float(sia.effect.phi), system=float(sia.phi),
               cause_cut=sia.cause.partition.cut_matrix(n).astype(int).tolist(),
               eff_cut=sia.effect.partition.cut_matrix(n).astype(int).tolist(),
               cause_state=[int(x) for x in st[Direction.CAUSE].state],
               effect_state=[int(x) for x in st[Direction.EFFECT].state])
    if cell in set(law_cells()[1]):
        for nm, mat in (("P", cut_P(n)), ("H", cut_H(n))):
            part = GeneralSetPartition(tuple(range(n)), mat, set_partition=[(i,) for i in range(n)], node_labels=sub.node_labels)
            out[f"eff_val_{nm}"] = float(new_big_phi.integration_value(Direction.EFFECT, sub, part, st).phi)
    return out


def score(rows):
    sc, miss, by_rule = {}, {}, {}

    def rec(h, ok, lab, rule):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        br = by_rule.setdefault(h, {}).setdefault(f"{rule[0]}-of-{rule[1]}", [0, 0])
        br[1] += 1
        if ok:
            sc[h][0] += 1
            br[0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    cross = set(law_cells()[1])
    for r in rows:
        m, k, p, q = r["m"], r["k"], r["p"], r["q"]
        n = m + 1
        pr = predict(m, k, p, q)
        lab = f"m={m} k={k} p={p} q={q}"
        rl = (m, k)
        rec("H1", abs(r["effect"] - pr["effect"]) <= TOL, f"{lab} effect={r['effect']:.6f} pred={pr['effect']:.6f}", rl)
        rec("H4", abs(r["cause"] - pr["cause"]) <= TOL, f"{lab} cause={r['cause']:.6f} pred={pr['cause']:.6f}", rl)
        rec("H5", abs(r["system"] - pr["system"]) <= TOL, f"{lab} system={r['system']:.6f} pred={pr['system']:.6f}", rl)
        rec("H6", r["cause_state"] == [1] * n and r["effect_state"] == [1] * n,
            f"{lab} cause_state={r['cause_state']} effect_state={r['effect_state']}", rl)
        if (m, k, p, q) in cross:
            below = q < qstar(p, m, k)
            want = (cut_P(n) if below else cut_H(n)).tolist()
            rec("H2", r["eff_cut"] == want, f"{lab} predicted cut {'P' if below else 'H'}", rl)
            rec("H3", abs(r["eff_val_P"] - pr["V_P"]) <= TOL, f"P {lab} val={r['eff_val_P']:.6f} pred={pr['V_P']:.6f}", rl)
            rec("H3", abs(r["eff_val_H"] - pr["V_H"]) <= TOL, f"H {lab} val={r['eff_val_H']:.6f} pred={pr['V_H']:.6f}", rl)
    return sc, miss, by_rule


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--rescore", action="store_true")
    args = ap.parse_args()
    g, x = law_cells()
    if args.rescore:
        rows = json.loads((Path(__file__).parent / "results" / "results.json").read_text())["rows"]
    elif args.quick:
        rows = [run_cell(c) for c in [(3, 2, 0.15, 0.25), (3, 1, 0.05, 0.02)]]
    else:
        with ProcessPoolExecutor(args.jobs) as ex:
            rows = list(ex.map(run_cell, g + x))
    for r in rows:
        pr = predict(r["m"], r["k"], r["p"], r["q"])
        print(f"m={r['m']} k={r['k']} p={r['p']} q={r['q']} effect={r['effect']:.6f} (pred {pr['effect']:.6f}) cause={r['cause']:.6f} (pred {pr['cause']:.6f}) system={r['system']:.6f}")
    if args.quick:
        return
    sc, miss, by_rule = score(rows)
    for h in sorted(sc):
        ok, tot = sc[h]
        print(f"{h}: {ok}/{tot} {'SUPPORTED' if ok == tot else 'REFUTED'}")
        print("   by rule:", {k: f"{v[0]}/{v[1]}" for k, v in by_rule[h].items()})
        for m_ in miss.get(h, [])[:6]:
            print("   miss", m_)
    if args.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), tol=TOL, scores={h: dict(held=v[0], of=v[1], by_rule={k: f"{a}/{b}" for k, (a, b) in by_rule[h].items()}) for h, v in sc.items()},
            misses=miss, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
