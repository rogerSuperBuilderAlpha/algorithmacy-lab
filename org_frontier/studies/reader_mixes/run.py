"""Mixed readers of the learner: each party is a copy, an AND-reader or an OR-reader of the latch learner L.

Run from the repo root: python org_frontier/studies/reader_mixes/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md.
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    cm_numeric, gate_c1, labels_for, table_of,
)

pyphi.config.PROGRESS_BARS = False
N = 3
NN = 5
PAIRS = ((3, 1), (2, 1))
RATES = (0.0, 0.1)
LABELS = labels_for(N) + ("L",)
TYPES = ("copy", "and", "or")
MIXES = [(a, b, c) for a in range(3) for b in range(a, 3) for c in range(b, 3)]  # sorted type indexes for P1, P2, P3
QUICK = (((2, 1), 0.1, (0, 0, 2), (0, 1, 1, 1, 0)), ((3, 1), 0.1, (0, 2, 2), (1, 0, 0, 0, 0)))
CELLS = [((3, 1), 0.0), ((2, 1), 0.0), ((3, 1), 0.1), ((2, 1), 0.1)]


def name(mix):
    return "+".join(TYPES[t] for t in mix)


def learner_tpm(qc, qt, r, mix):
    """Nodes: 0 = S, 1..3 = parties of the given types, 4 = learner L. S's quota is qt if L = 1 else qc."""
    tables = {0: table_of((1, 1, 1), qc), 1: table_of((1, 1, 1), qt)}
    tpm = np.zeros((2 ** NN, NN))
    for state in range(len(tpm)):
        s, learner = state & 1, (state >> 4) & 1
        actual = (state >> 1) & 0b111
        for observed, output in enumerate(tables[learner]):
            d = (actual ^ observed).bit_count()
            tpm[state, 0] += output * r ** d * (1 - r) ** (N - d)
        for i, t in enumerate(mix):
            tpm[state, 1 + i] = (s, s * learner, max(s, learner))[t]
        agree = int(s == 1 and actual == 0b111)
        tpm[state, 4] = float(learner or agree)
    return tpm


def read(pair, r, mix):
    qc, qt = pair
    tpm = learner_tpm(qc, qt, r, mix)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=LABELS)
    full = tuple(range(NN))
    states = []
    for index in reachable_states(tpm, NN):
        state = tuple((index >> i) & 1 for i in range(NN))
        phis = {tuple(s.node_indices): float(new_big_phi.sia(s).phi)
                for s in new_big_phi.reachable_subsystems(net, net.node_indices, state)}
        top = max(phis.values()) if phis else 0.0
        ties = sorted((k for k, v in phis.items() if top > PHI_EPS and top - v <= PHI_EPS),
                      key=lambda k: (len(k), k))
        states.append(dict(state=list(state), top=top, full_phi=phis.get(full, 0.0),
                           ties=["".join(LABELS[i] for i in k) for k in ties], full_in=full in ties))
    best = max(states, key=lambda s: s["top"])
    return dict(qc=qc, qt=qt, r=r, mix=name(mix), n_states=len(states),
                whole_phi=max(s["full_phi"] for s in states), top=best["top"], top_ties=best["ties"],
                learner_in_top=any("L" in t for t in best["ties"]), states=states)


def phi_at(pair, r, mix, state):
    tpm = learner_tpm(*pair, r, mix)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=LABELS)
    return float(new_big_phi.sia(pyphi.Subsystem(net, state, range(NN))).phi)


def show(x):
    ties = ",".join(x["top_ties"]) if len(x["top_ties"]) <= 4 else f"{len(x['top_ties'])} subsets"
    print(f"({x['qc']},{x['qt']}) r={x['r']:<4} {x['mix']:<11} states={x['n_states']:<2} whole={x['whole_phi']:.6f} "
          f"top={x['top']:.6f} ties={ties or '-'}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:  # CI: full-group phi in one state of two cases (narrower than the full run)
        for pair, r, mix, st in QUICK:
            print(f"({pair[0]},{pair[1]}) r={r} {name(mix)} state={''.join(map(str, st))} full-group phi={phi_at(pair, r, mix, st):.6f}", flush=True)
        return
    from multiprocessing import Pool
    jobs = [(p, r, m) for m in MIXES for p, r in CELLS]
    with Pool(3) as pool:
        done = pool.starmap(read, jobs)
    for x in done:
        show(x)
    g = {(x["mix"], (x["qc"], x["qt"]), x["r"]): x["whole_phi"] for x in done}
    want = {"copy+copy+copy": (0.0, 0.0, 0.000826, 0.022626), "or+or+or": (0.0, 0.0, 0.005782, 0.022785),
            "and+and+and": (0.0, 0.0, 0.0, 0.0)}
    for m, vals in want.items():
        for (p, r), v in zip(CELLS, vals):
            if abs(g[(m, p, r)] - v) > 1e-6:
                raise SystemExit(f"C2 control failed: {m} {p} r={r}")
    print("C2 copy x3, and x3 and or x3 reproduce the earlier values: PASS")
    has = lambda x, t: TYPES[t] in x["mix"].split("+")  # noqa: E731
    with_and = [x for x in done if has(x, 1)]
    or_only = [x for x in done if not has(x, 1) and has(x, 2)]
    ref = {(p, r): g[("or+or+or", p, r)] for p, r in CELLS}
    scores = {
        "H1": all(x["whole_phi"] <= PHI_EPS for x in with_and),
        "H2": all(abs(x["whole_phi"] - ref[((x["qc"], x["qt"]), x["r"])]) <= 1e-6 for x in or_only),
        "H3": all(x["whole_phi"] <= PHI_EPS for x in done if x["r"] == 0.0),
        "H4": sum(x["top_ties"] == ["L"] for x in with_and) <= 4,
        "H5": len({round(x["whole_phi"], 6) for x in done}) == 5,
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    print("cells with an and party:", len(with_and), "| or-only cells:", len(or_only),
          "| L alone in top (and cells):", sum(x["top_ties"] == ["L"] for x in with_and),
          "| distinct whole values:", sorted({round(x["whole_phi"], 6) for x in done}))
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            rows=done), indent=1) + "\n")


if __name__ == "__main__":
    main()
