"""Spare voters: three after-the-fact observations from threshold_hub_laws, tested on rules not yet run.

Run from the repo root: python org_frontier/studies/spare_voter_rule/run.py [--quick] [--write] [--jobs N] [--rescore]
Hypotheses: hypotheses.md (commit ba40cc8c, the first commit on the study branch), before this ran.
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

from org_frontier.studies.spare_voter_rule.spec import CONTROL_RULES, SPARE_RULES, cells, control_predict  # noqa: E402
from org_frontier.studies.threshold_hub_laws.laws import predict as thr_predict  # noqa: E402
from org_frontier.studies.threshold_hub_laws.run import run_cell  # noqa: E402

ZERO, TOL = 1e-9, 1e-6


def cut_rows(cm):
    n = len(cm)
    return [i for i in range(n) if any(cm[i][j] for j in range(n) if j != i)]


def person1_cut(n):
    c = np.zeros((n, n), dtype=int)
    c[1, :] = 1
    c[1, 1] = 0
    return c.tolist()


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

    by = {(r["m"], r["k"], r["p"], r["q"]): r for r in rows}
    for r in rows:
        m, k, p, q = r["m"], r["k"], r["p"], r["q"]
        n = m + 1
        rl = (m, k)
        lab = f"m={m} k={k} p={p} q={q}"
        spare = k < m
        if spare:
            rec("H1", r["effect"] <= ZERO and r["system"] <= ZERO, f"{lab} effect={r['effect']:.3g} system={r['system']:.3g}", rl)
            if k >= 2:
                rec("H2", r["eff_cut"] == person1_cut(n), f"{lab} cut rows {cut_rows(r['eff_cut'])}", rl)
            else:
                rec("H2", len(cut_rows(r["eff_cut"])) >= 2, f"{lab} cut rows {cut_rows(r['eff_cut'])}", rl)
        rec("H3", r["cause_state"] == [1] * (k + 1) + [0] * (m - k), f"{lab} cause_state={r['cause_state']}", rl)
        rec("H4", (r["cause"] > ZERO) == (k >= 2), f"{lab} cause={r['cause']:.3g}", rl)
        if not spare:
            pr = control_predict(m, p, q)
            rec("H5e", abs(r["effect"] - pr["effect"]) <= TOL, f"{lab} effect={r['effect']:.6f} pred={pr['effect']:.6f}", rl)
            rec("H5c", abs(r["cause"] - pr["cause"]) <= TOL, f"{lab} cause={r['cause']:.6f} pred={pr['cause']:.6f}", rl)
            rec("H5s", r["cause_state"] == [1] * n and r["effect_state"] == [1] * n, f"{lab} states {r['cause_state']} {r['effect_state']}", rl)
        if spare and 2 <= k <= 5 and m == 6 and q == 0.02:
            r2 = by.get((m, k, p, 0.25))
            if r2:
                ra = r["cause"] / thr_predict(m, k, p, 0.02)["cause"]
                rb = r2["cause"] / thr_predict(m, k, p, 0.25)["cause"]
                rec("H6", abs(ra - rb) <= 1e-4 * abs(ra), f"{lab} ratio(q=.02)={ra:.6f} ratio(q=.25)={rb:.6f}", rl)
    return sc, miss, by_rule


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--rescore", action="store_true")
    args = ap.parse_args()
    if args.rescore:
        rows = json.loads((Path(__file__).parent / "results" / "results.json").read_text())["rows"]
    elif args.quick:
        rows = [run_cell(c) for c in [(2, 1, 0.05, 0.02), (3, 3, 0.05, 0.02)]]
    else:
        with ProcessPoolExecutor(args.jobs) as ex:
            rows = list(ex.map(run_cell, cells()))
    for r in rows:
        print(f"m={r['m']} k={r['k']} p={r['p']} q={r['q']} effect={r['effect']:.6f} cause={r['cause']:.6f} system={r['system']:.6f} cause_state={r['cause_state']}")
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
            pyphi=version("pyphi"), scores={h: dict(held=v[0], of=v[1], by_rule={k: f"{a}/{b}" for k, (a, b) in by_rule[h].items()}) for h, v in sc.items()},
            misses=miss, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
