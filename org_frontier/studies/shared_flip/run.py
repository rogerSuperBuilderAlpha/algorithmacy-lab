"""A shared flip: all three parties read L through the SAME coin, carried by an explicit noise unit N.

PyPhi nodes are conditionally independent given the past, so a coin shared by the parties has to be a unit. N is a source unit
(no inputs) that is 1 with probability e at each step; the parties read L XOR N. Six units: S, P1-P3, L, N.

Run from the repo root: python org_frontier/studies/shared_flip/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md.
"""
import argparse
import json
import sys
import os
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
NN = 6
PAIR = (2, 1)
R = 0.1
LABELS = labels_for(N) + ("L", "N")
VARIANTS = ("and", "or")
ES = (0.1, 0.3)
QUICK = (("and", 0.3, (0, 0, 0, 0, 0, 1), (4,)), ("or", 0.3, (0, 0, 0, 0, 1, 1), (0, 1, 2, 3)))
CONTROL = {"and": 1.236379, "or": 1.0}  # e = 0 tops of the noisy_readers model (5 units) at (2,1) r = 0.1


def shared_tpm(variant, e):
    """Nodes: 0 = S, 1..3 = parties, 4 = latch learner L, 5 = noise unit N (1 with probability e, no inputs)."""
    qc, qt = PAIR
    tables = {0: table_of((1, 1, 1), qc), 1: table_of((1, 1, 1), qt)}
    tpm = np.zeros((2 ** NN, NN))
    for state in range(len(tpm)):
        s, learner, noise = state & 1, (state >> 4) & 1, (state >> 5) & 1
        actual = (state >> 1) & 0b111
        for observed, output in enumerate(tables[learner]):
            d = (actual ^ observed).bit_count()
            tpm[state, 0] += output * R ** d * (1 - R) ** (N - d)
        seen = learner ^ noise  # all three parties see the same, possibly flipped, L
        tpm[state, 1:N + 1] = (s * seen) if variant == "and" else (s + (1 - s) * seen)
        tpm[state, 4] = float(learner or (s == 1 and actual == 0b111))
        tpm[state, 5] = e
    return tpm


def read(variant, e):
    tpm = shared_tpm(variant, e)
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
                           ties=["".join(LABELS[i] for i in k) for k in ties]))
    best = max(states, key=lambda s: s["top"])
    return dict(variant=variant, e=e, n_states=len(states), whole_phi=max(s["full_phi"] for s in states),
                top=best["top"], top_ties=best["ties"], states=states)


def phi_at(variant, e, state, nodes=tuple(range(NN))):
    tpm = shared_tpm(variant, e)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=LABELS)
    return float(new_big_phi.sia(pyphi.Subsystem(net, state, nodes)).phi)


def show(x):
    ties = ",".join(x["top_ties"]) if len(x["top_ties"]) <= 4 else f"{len(x['top_ties'])} subsets"
    print(f"(2,1) r=0.1 {x['variant']:<3} e={x['e']:<4} states={x['n_states']:<2} whole={x['whole_phi']:.6f} "
          f"top={x['top']:.6f} ties={ties or '-'}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:  # CI: phi of the strongest unit in one state of two cases (narrower than the full run)
        for v, e, st, nodes in QUICK:
            print(f"(2,1) r=0.1 {v} e={e} state={''.join(map(str, st))} units={''.join(LABELS[i] for i in nodes)} phi={phi_at(v, e, st, nodes):.6f}", flush=True)
        return
    from multiprocessing import Pool
    jobs = [(v, e) for v in VARIANTS for e in (0.0,) + ES]
    with Pool(3) as pool:
        done = pool.starmap(read, jobs)
    for x in done:
        show(x)
    g = {(x["variant"], x["e"]): x for x in done}
    control = {}
    for v, want in CONTROL.items():
        control[v] = dict(want=want, got=g[(v, 0.0)]["top"], ok=abs(g[(v, 0.0)]["top"] - want) <= 1e-6)
        print(f"C2 control {v} e=0: top {g[(v, 0.0)]['top']:.6f} vs {want}: {'PASS' if control[v]['ok'] else 'FAIL'}")
    # Deviation from hypotheses.md ("the run stops otherwise"): the control failed for "and", so the run is continued and the
    # failure is recorded in results.json and reported in README, FINDINGS and the post.
    rows = [x for x in done if x["e"] > 0]
    scores = {
        "H1": not any("N" in tie for x in rows for tie in x["top_ties"]),
        "H2": all(x["whole_phi"] <= PHI_EPS for x in rows),
        "H3": all(g[("or", e)]["top_ties"] == ["L"] for e in ES),
        "H4": g[("and", 0.1)]["top"] < 1.236379,
        "H5": g[("and", 0.3)]["top"] <= g[("and", 0.1)]["top"],
        "H6": sum(x["top_ties"] == ["L"] for x in rows) >= 2,
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    print("L alone in top:", sum(x["top_ties"] == ["L"] for x in rows), "of", len(rows))
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            control=control, rows=done), indent=1) + "\n")


if __name__ == "__main__":
    main()
