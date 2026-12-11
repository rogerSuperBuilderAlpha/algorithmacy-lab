"""A cause-side formula for spare voters (found after the fact), tested on new rules and noise levels.

Run from the repo root: python org_frontier/studies/spare_cause_law/run.py [--quick] [--write] [--jobs N] [--rescore]
Hypotheses and predictions: hypotheses.md, predictions.json (commit 1f4ceb2e, the first commit on the study branch), before this ran.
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

from org_frontier.studies.spare_cause_law.laws import cells, predict_cause  # noqa: E402
from org_frontier.studies.spare_voter_rule.run import person1_cut  # noqa: E402
from org_frontier.studies.threshold_hub_laws.run import run_cell  # noqa: E402

ZERO, TOL = 1e-9, 1e-6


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

    for r in rows:
        m, k, p, q = r["m"], r["k"], r["p"], r["q"]
        n = m + 1
        rl = (m, k)
        lab = f"m={m} k={k} p={p} q={q}"
        rec("H3", r["cause_state"] == [1] * (k + 1) + [0] * (m - k), f"{lab} cause_state={r['cause_state']}", rl)
        rec("H4", r["effect"] <= ZERO and r["system"] <= ZERO, f"{lab} effect={r['effect']:.3g} system={r['system']:.3g}", rl)
        if k >= 2:
            pr = predict_cause(m, k, p, q)
            rec("H1", abs(r["cause"] - pr) <= TOL, f"{lab} cause={r['cause']:.6f} pred={pr:.6f}", rl)
            rec("H2", r["cause_cut"] == person1_cut(n), f"{lab} cause_cut rows differ", rl)
            rec("H6", r["eff_cut"] == person1_cut(n), f"{lab} eff_cut rows differ", rl)
        else:
            rec("H5", r["cause"] <= ZERO, f"{lab} cause={r['cause']:.3g}", rl)
    return sc, miss, by_rule


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--rescore", action="store_true")
    args = ap.parse_args()
    a, b, c = cells()
    if args.rescore:
        rows = json.loads((Path(__file__).parent / "results" / "results.json").read_text())["rows"]
    elif args.quick:
        rows = [run_cell(x) for x in [(3, 2, 0.03, 0.05), (3, 1, 0.03, 0.05)]]
    else:
        with ProcessPoolExecutor(args.jobs) as ex:
            rows = list(ex.map(run_cell, a + b + c))
    for r in rows:
        pr = predict_cause(r["m"], r["k"], r["p"], r["q"]) if r["k"] >= 2 else 0.0
        print(f"m={r['m']} k={r['k']} p={r['p']} q={r['q']} cause={r['cause']:.6f} (pred {pr:.6f}) effect={r['effect']:.6f} system={r['system']:.6f}")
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
            pyphi=version("pyphi"), scores={h: dict(held=v[0], of=v[1], by_rule={k: f"{x}/{y}" for k, (x, y) in by_rule[h].items()}) for h, v in sc.items()},
            misses=miss, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
