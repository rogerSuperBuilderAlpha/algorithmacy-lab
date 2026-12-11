"""Closed formulas for conjunctive and parity hubs under commit noise, and when adding a person helps.

Run from the repo root: python org_frontier/studies/hub_noise_laws/run.py [--quick] [--write] [--jobs N]
Hypotheses are fixed in hypotheses.md (commit f54d25bc88b127aec6425e25524e270da0fa6df4) before this ran.
"""
import argparse
import csv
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

from org_frontier.classifier.classifier import cm_from_rules  # noqa: E402
from org_frontier.studies.parity_vs_conjunctive_noise.analyze_families import (  # noqa: E402
    conjunctive_hub, noisy_hub_tpm, parity_hub,
)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

HYPOTHESES_COMMIT = "f54d25bc88b127aec6425e25524e270da0fa6df4"
TOL = 1e-6
RATIO_TOL = 1e-9
P1 = (0.005, 0.01, 0.02, 0.03, 0.05, 0.10, 0.12, 0.20, 0.25, 0.30, 0.31, 0.33, 0.45, 0.49)
P2 = (0.01, 0.05, 0.10, 0.20, 0.25, 0.30, 0.45, 0.49)
PRED_CROSS = {2: 0.321876, 3: 0.109728, 4: 0.039424, 5: 0.015089, 6: 0.006070}
SIGN_CHECKS = (  # (n, p_up, p_down)
    (2, 0.31, 0.33), (3, 0.10, 0.12), (4, 0.03, 0.05), (5, 0.01, 0.02), (6, 0.005, 0.01))
STORED = ROOT / "org_frontier" / "studies" / "parity_vs_conjunctive_noise" / "results" / "sweep.csv"


def g(p):
    return (1 - p) * (1 + math.log2(1 - p))


def conj_effect(n, p):
    return (1 - p) * math.log2((1 - p) / (p + 2.0 ** (1 - n) * (1 - 2 * p)))


def conj_cause(n, p):
    c = (1 - p) / (1 + (2 ** (n - 1) - 2) * p)
    return c * math.log2(c * 2 ** (n - 1))


def run_cell(cell):
    kind, n, p = cell
    rules = (conjunctive_hub if kind == "conj" else parity_hub)(n)
    cm = cm_from_rules(rules, n=n)
    tpm = noisy_hub_tpm(rules, p)
    net = pyphi.Network(tpm, cm=cm, node_labels=tuple(f"n{i}" for i in range(n)))
    sia = new_big_phi.sia(pyphi.Subsystem(net, (1,) * n, tuple(range(n))))
    return dict(kind=kind, n=n, p=p, cause=float(sia.cause.phi), effect=float(sia.effect.phi),
                system=float(sia.phi))


def cells(quick):
    if quick:
        return [("conj", 3, 0.1), ("parity", 4, 0.25)]
    out = [("conj", n, p) for n in range(2, 7) for p in P1] + [("conj", 7, p) for p in (0.005, 0.01, 0.10)]
    out += [("parity", n, p) for n in range(3, 7) for p in P2] + [("parity", 7, 0.10)]
    return out


def show(x):
    print(f"{x['kind']:<6} n={x['n']} p={x['p']:<5} cause={x['cause']:.6f} effect={x['effect']:.6f} "
          f"system={x['system']:.6f}")


def score(by):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    for (kind, n, p), x in by.items():
        lab = f"{kind} n={n} p={p}"
        if kind == "conj":
            rec("H1", abs(x["effect"] - conj_effect(n, p)) <= TOL, lab)
            rec("H2", abs(x["cause"] - conj_cause(n, p)) <= TOL, lab)
            rec("H3", x["cause"] <= x["effect"] + 1e-9 and abs(x["system"] - x["cause"]) <= TOL, lab)
        else:
            rec("H4", abs(x["effect"] - g(p)) <= TOL, lab)
            rec("H5", abs(x["cause"] - 2.0 ** (2 - n) * g(p)) <= TOL and abs(x["system"] - x["cause"]) <= TOL, lab)
    for n in (3, 4, 5, 6):
        for p in P2:
            a, b = by.get(("parity", n, p)), by.get(("parity", n + 1, p))
            if a and b:
                rec("H6", abs(b["system"] / a["system"] - 0.5) <= RATIO_TOL, f"parity {n}->{n + 1} p={p}")
    for n, up, down in SIGN_CHECKS:
        for p, sign in ((up, 1), (down, -1)):
            a, b = by.get(("conj", n, p)), by.get(("conj", n + 1, p))
            if a and b:
                rec("H7", (b["system"] - a["system"]) * sign > 0, f"conj {n}->{n + 1} p={p} diff={b['system'] - a['system']:.6f}")
    for n in (3, 4, 5, 6):
        for p in P2:
            a, b = by.get(("conj", n, p)), by.get(("parity", n, p))
            if a and b:
                rec("H8", a["system"] > b["system"], f"n={n} p={p}")
    stored = {}
    with open(STORED) as fh:
        for r in csv.DictReader(fh):
            stored[(r["family"], int(r["n"]), float(r["p"]))] = float(r["phi"])
    for fam, kind in (("conjunctive", "conj"), ("parity", "parity")):
        for n in (3, 4):
            for p in (0.10, 0.25):
                x = by.get((kind, n, p))
                if x:
                    rec("H9", abs(x["system"] - stored[(fam, n, p)]) <= TOL, f"{kind} n={n} p={p}")
    return sc, miss


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=3)
    args = ap.parse_args()
    cs = cells(args.quick)
    if args.quick:
        rows = [run_cell(c) for c in cs]
    else:
        with ProcessPoolExecutor(args.jobs) as ex:
            rows = list(ex.map(run_cell, cs))
    for x in rows:
        show(x)
    if args.quick:
        return
    by = {(x["kind"], x["n"], x["p"]): x for x in rows}
    sc, miss = score(by)
    for h in sorted(sc):
        ok, tot = sc[h]
        print(f"{h}: {ok}/{tot} {'SUPPORTED' if ok == tot else 'REFUTED'}")
        for m in miss.get(h, []):
            print(f"   miss {m}")
    if args.write:
        out = Path(__file__).parent / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), tol=TOL, hypotheses_commit=HYPOTHESES_COMMIT,
            predicted_crossings=PRED_CROSS,
            scores={h: dict(held=v[0], of=v[1]) for h, v in sc.items()}, misses=miss, rows=rows),
            indent=1) + "\n")


if __name__ == "__main__":
    main()
