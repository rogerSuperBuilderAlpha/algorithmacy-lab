"""Cause side of the parity hub with both noises: min(Cut P, Cut H) / D, tested on 60 new cells.

Run from the repo root: python org_frontier/studies/parity_cause_law/run.py [--quick] [--write] [--jobs N]
Hypotheses and predictions: hypotheses.md, predictions.json (commit 19071da0, the first commit on the study branch), before this ran.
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

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.direction import Direction  # noqa: E402

from org_frontier.studies.parity_cause_law.laws import cells, g, values  # noqa: E402
from org_frontier.studies.two_noises_parity_hub.run import run_cell as base_run_cell, tpm_both  # noqa: E402
from org_frontier.classifier.classifier import cm_from_rules  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
TOL, STRICT = 1e-6, 1e-9


def old_cause(n, p, q):
    m = n - 1
    a = (1 - q) ** m
    f = m * a * (1 + math.log2(1 - q))
    return g(p) * 2 ** (2 - n) * min(a, f) / (a + q ** m)


def run_cell(cell):
    n, p, q = cell
    t, rules = tpm_both(n, p, q)
    net = pyphi.Network(t, cm=cm_from_rules(rules, n=n), node_labels=tuple(f"n{i}" for i in range(n)))
    sia = new_big_phi.sia(pyphi.Subsystem(net, (1,) * n, tuple(range(n))))
    st = sia.system_state
    return dict(n=n, p=p, q=q, cause=float(sia.cause.phi), effect=float(sia.effect.phi), system=float(sia.phi),
                cause_state=[int(x) for x in st[Direction.CAUSE].state], effect_state=[int(x) for x in st[Direction.EFFECT].state])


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
        n, p, q = r["n"], r["p"], r["q"]
        v = values(n, p, q)
        lab = f"n={n} p={p} q={q} side={v['regime']}"
        side = f"Cut {v['regime']}"
        rec("H1", abs(r["cause"] - v["cause"]) <= TOL, lab + f" cause={r['cause']:.6f} pred={v['cause']:.6f}", side)
        rec("H2", abs(r["effect"] - v["effect"]) <= TOL, lab + f" effect={r['effect']:.6f} pred={v['effect']:.6f}", side)
        rec("H3", abs(r["system"] - r["cause"]) <= TOL, lab + f" system={r['system']:.6f} cause={r['cause']:.6f}", side)
        old = old_cause(n, p, q)
        if abs(old - v["cause"]) > TOL:
            rec("H4", abs(r["cause"] - v["cause"]) < abs(r["cause"] - old), lab + f" obs={r['cause']:.6f} new={v['cause']:.6f} old={old:.6f}", side)
        rec("H5", r["cause"] < r["effect"] - STRICT, lab, side)
        cs = r["cause_state"]
        rec("H6", cs[0] == 1 and sum(cs[1:]) % 2 == 1, lab + f" cause_state={cs}", side)
    return sc, miss, by


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    if a.quick:
        for cell in [(3, 0.04, 0.10), (3, 0.04, 0.47)]:
            r = run_cell(cell)
            v = values(*cell)
            print(f"n={cell[0]} p={cell[1]} q={cell[2]} cause={r['cause']:.6f} (pred {v['cause']:.6f}) effect={r['effect']:.6f} (pred {v['effect']:.6f}) system={r['system']:.6f}")
        return
    cs = cells()
    if a.jobs > 1:
        with ProcessPoolExecutor(a.jobs) as ex:
            rows = list(ex.map(run_cell, cs))
    else:
        rows = [run_cell(c) for c in cs]
    sc, miss, by = score(rows)
    for h in sorted(sc):
        print(f"{h}: {sc[h][0]}/{sc[h][1]}   by side: " + str({k: f'{v[0]}/{v[1]}' for k, v in by[h].items()}))
        for lab in miss.get(h, [])[:8]:
            print("   miss:", lab)
    if a.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi=version("pyphi"), scores=sc, misses=miss, by_side=by, rows=rows), separators=(",", ":")))


if __name__ == "__main__":
    main()
