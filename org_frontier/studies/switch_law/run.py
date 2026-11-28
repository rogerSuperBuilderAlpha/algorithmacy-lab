"""When does the coordinator-side specified effect state change? A formula for the switch rate.

Run from the repo root: python org_frontier/studies/switch_law/run.py [--quick] [--write] [--big]
Hypotheses are fixed in hypotheses.md (commit 7b577f9eb9a6cedfaeff9bc5c172ca6c9388b2f2) before this ran.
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

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    cm_numeric, gate_c1, labels_for, table_of,
)
from org_frontier.studies.placement_equality.run import placement_tpm  # noqa: E402

HYPOTHESES_COMMIT = "7b577f9eb9a6cedfaeff9bc5c172ca6c9388b2f2"
II_TOL = 1e-9
PHI_TOL = 1e-6
NS = (2, 3, 4, 5)
RS = [round(0.20 + 0.01 * i, 2) for i in range(27)]
PRED_ROOTS = {2: 0.409062, 3: 0.357989, 4: 0.320830, 5: 0.291648, 6: 0.267997, 7: 0.248445, 8: 0.232016}


def F(n, r):
    """noise_formula: n * (1 - r)^n * (1 + log2(1 - r))."""
    return n * (1 - r) ** n * (1 + math.log2(1 - r))


def F8(n, r):
    """noise_formula H8: p' log2(p'/q'), p' = 1 - (1 - r)^n, q' = 1 - 2^-n."""
    p = 1 - (1 - r) ** n
    return p * math.log2(p / (1 - 2.0 ** (-n)))


def ii0(n, r):
    a = (1 - r) ** n
    return a * math.log2(a * 2 ** (n + 1))


def ii1(n, r):
    a = (1 - r) ** n
    return (1 - a) * math.log2(2 * (1 - a) / (1 - 2.0 ** (-n)))


def root(n):
    lo, hi = 0.01, 0.49
    for _ in range(60):
        mid = (lo + hi) / 2
        if ii0(n, mid) > ii1(n, mid):
            lo = mid
        else:
            hi = mid
    return lo


def run_cell(cell):
    n, placement, r = cell
    table = table_of((1,) * n, 1)
    tpm = placement_tpm(table, n, placement, r)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    sia = new_big_phi.sia(pyphi.Subsystem(net, (0,) * (n + 1), tuple(range(n + 1))))
    ss = sia.effect.specified_state
    state = "".join(map(str, ss.state))
    ii = ss.intrinsic_information
    return dict(
        n=n, placement=placement, r=r,
        parts=int(str(sia.partition).split(" parts")[0]),
        effect_state=state,
        effect_ii=None if ii is None else float(ii),
        cause_phi=float(sia.cause.phi), effect_phi=float(sia.effect.phi), system_phi=float(sia.phi),
    )


def label_state(n, state):
    if state == "0" * (n + 1):
        return "off"
    if state == "1" + "0" * n:
        return "coordinator"
    return "other:" + state


def cells(quick, big):
    if quick:
        return [(3, "mediator", 0.35), (3, "mediator", 0.36)]
    if big:
        return [(6, "mediator", 0.26), (6, "mediator", 0.27), (7, "mediator", 0.24), (7, "mediator", 0.25)]
    return ([(n, "mediator", r) for n in NS for r in RS] + [(n, "party", 0.49) for n in NS])


def show(x):
    print(f"n={x['n']} {x['placement']:<8} r={x['r']:<5} parts={x['parts']} effect_state={x['effect_state']} "
          f"effect_ii={x['effect_ii']:.6f} effect_phi={x['effect_phi']:.6f} cause_phi={x['cause_phi']:.6f}")


def score(by, big_by):
    sc, miss = {}, {}

    def rec(h, ok, lab):
        sc.setdefault(h, [0, 0])
        sc[h][1] += 1
        if ok:
            sc[h][0] += 1
        else:
            miss.setdefault(h, []).append(lab)

    def expected(n, r):
        return "off" if r < root(n) else "coordinator"

    for n in NS:
        for r in RS:
            x = by[(n, "mediator", r)]
            lab = f"n={n} r={r}"
            kind = label_state(n, x["effect_state"])
            rec("H1", kind == expected(n, r), lab + f" state={kind}")
            ii = x["effect_ii"]
            rec("H2", ii is not None and abs(ii - max(ii0(n, r), ii1(n, r))) <= II_TOL, lab)
            rec("H3", x["parts"] == (2 if kind == "coordinator" else n + 1), lab + f" parts={x['parts']} state={kind}")
            if kind == "coordinator":
                rec("H6", abs(x["effect_phi"] - F8(n, r)) <= PHI_TOL, lab)
                rec("H8b", abs(x["system_phi"] - x["effect_phi"]) <= PHI_TOL, lab)
            rec("H8a", abs(x["cause_phi"] - F(n, r)) <= PHI_TOL, lab)
    for (n, p, r), x in big_by.items():
        kind = label_state(n, x["effect_state"])
        if n == 6:
            rec("H4", kind == expected(n, r) and x["parts"] == (7 if r < root(n) else 2), f"n={n} r={r} state={kind} parts={x['parts']}")
        if n == 7:
            rec("H5", kind == expected(n, r) and x["parts"] == (8 if r < root(n) else 2), f"n={n} r={r} state={kind} parts={x['parts']}")
        if kind == "coordinator":
            rec("H6", abs(x["effect_phi"] - F8(n, r)) <= PHI_TOL, f"n={n} r={r}")
    for n in NS:
        x = by[(n, "party", 0.49)]
        ok = label_state(n, x["effect_state"]) == "off" and abs(x["effect_phi"] - F(n, 0.49)) <= PHI_TOL
        rec("H7", ok, f"n={n} state={x['effect_state']} phi={x['effect_phi']}")
    return sc, miss


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--big", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    for n, v in PRED_ROOTS.items():
        assert abs(root(n) - v) <= 1e-6, (n, root(n), v)
    print("pre-registered switch rates reproduced:", " ".join(f"n={n}:{root(n):.6f}" for n in PRED_ROOTS))
    cs = cells(args.quick, args.big)
    if args.quick:
        rows = [run_cell(c) for c in cs]
    else:
        with ProcessPoolExecutor(args.jobs) as ex:
            rows = list(ex.map(run_cell, cs))
    for x in rows:
        show(x)
    if args.quick:
        return
    out = Path(__file__).parent / "results"
    if args.big:
        if args.write:
            out.mkdir(exist_ok=True)
            (out / "results_big.json").write_text(json.dumps(dict(
                pyphi=version("pyphi"), hypotheses_commit=HYPOTHESES_COMMIT, rows=rows), indent=1) + "\n")
        return
    by = {(x["n"], x["placement"], x["r"]): x for x in rows}
    big_by = {}
    pb = out / "results_big.json"
    if pb.exists():
        big_by = {(x["n"], x["placement"], x["r"]): x for x in json.loads(pb.read_text())["rows"]}
    sc, miss = score(by, big_by)
    for h in sorted(sc):
        ok, tot = sc[h]
        print(f"{h}: {ok}/{tot} {'SUPPORTED' if ok == tot else 'REFUTED'}")
        for m in miss.get(h, []):
            print(f"   miss {m}")
    if args.write:
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), ii_tol=II_TOL, phi_tol=PHI_TOL, hypotheses_commit=HYPOTHESES_COMMIT,
            roots={str(n): root(n) for n in PRED_ROOTS},
            scores={h: dict(held=v[0], of=v[1]) for h, v in sc.items()}, misses=miss, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
