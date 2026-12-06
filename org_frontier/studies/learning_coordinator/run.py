"""A coordinator that learns to trust: S's quota is q_c while the learner L is 0 and q_t once L is 1.

Run from the repo root: python org_frontier/studies/learning_coordinator/run.py [--quick] [--write]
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
PAIRS = ((2, 1), (3, 1), (3, 2), (1, 3))
RATES = (0.0, 0.1)
VARIANTS = ("latch", "last-step")
LABELS = labels_for(N) + ("L",)
QUICK = (((3, 1), 0.0, "latch", (0, 0, 0, 0, 0)), ((2, 1), 0.1, "latch", (0, 0, 0, 0, 0)))


def learner_tpm(qc, qt, r, variant):
    """Nodes: 0 = S, 1..3 = parties (copy S), 4 = learner L. S's quota is qt if L = 1 else qc."""
    tables = {0: table_of((1, 1, 1), qc), 1: table_of((1, 1, 1), qt)}
    tpm = np.zeros((2 ** NN, NN))
    for state in range(len(tpm)):
        s, learner = state & 1, (state >> 4) & 1
        actual = (state >> 1) & 0b111
        for observed, output in enumerate(tables[learner]):
            d = (actual ^ observed).bit_count()
            tpm[state, 0] += output * r ** d * (1 - r) ** (N - d)
        tpm[state, 1:N + 1] = s
        agree = int(s == 1 and actual == 0b111)
        tpm[state, 4] = float(learner or agree) if variant == "latch" else float(agree)
    return tpm


def read(pair, r, variant):
    qc, qt = pair
    tpm = learner_tpm(qc, qt, r, variant)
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
    return dict(qc=qc, qt=qt, r=r, variant=variant, n_states=len(states),
                whole_phi=max(s["full_phi"] for s in states), top=best["top"], top_ties=best["ties"],
                full_in_top=best["full_in"], learner_in_top=any("L" in t for t in best["ties"]), states=states)


def phi_at(pair, r, variant, state):
    tpm = learner_tpm(*pair, r, variant)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=LABELS)
    return float(new_big_phi.sia(pyphi.Subsystem(net, state, range(NN))).phi)


def show(x):
    ties = ",".join(x["top_ties"]) if len(x["top_ties"]) <= 6 else f"{len(x['top_ties'])} subsets"
    print(f"({x['qc']},{x['qt']}) r={x['r']:<4} {x['variant']:<9} states={x['n_states']:<2} whole={x['whole_phi']:.6f} "
          f"top={x['top']:.6f} full_in_top={'Y' if x['full_in_top'] else 'N'} ties={ties or '-'}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:  # CI: full-group φ in one state of two cases (narrower than the full run)
        for pair, r, variant, st in QUICK:
            print(f"({pair[0]},{pair[1]}) r={r} {variant} state={''.join(map(str, st))} full-group phi={phi_at(pair, r, variant, st):.6f}", flush=True)
        return
    from multiprocessing import Pool
    ctl_jobs = [((q, q), 0.0, "latch") for q in (1, 2, 3)]
    jobs = ctl_jobs + [(p, r, v) for p in PAIRS for r in RATES for v in VARIANTS]
    with Pool(3) as pool:
        done = pool.starmap(read, jobs)
    for x in done:
        show(x)
    controls, rows = done[:3], done[3:]
    for x in controls:
        if x["whole_phi"] > PHI_EPS:
            raise SystemExit(f"C2 control failed: ({x['qc']},{x['qt']}) with a learner that feeds nothing has whole Φ > 0")
    print("C2 equal quotas (learner feeds nothing): whole Φ = 0: PASS")
    g = {((x["qc"], x["qt"]), x["r"], x["variant"]): x for x in rows}
    w = lambda p, r, v: g[(p, r, v)]["whole_phi"]  # noqa: E731
    cells = [(p, r) for p in PAIRS for r in RATES]
    scores = {
        "H1": all(w(p, 0.0, "latch") <= PHI_EPS for p in ((2, 1), (3, 2))) and all(w(p, 0.0, "latch") > PHI_EPS for p in ((3, 1), (1, 3))),
        "H2": 0.05 <= w((2, 1), 0.1, "latch") <= 0.2,
        "H3": sum(abs(w(p, r, "latch") - w(p, r, "last-step")) > 1e-6 for p, r in cells) >= 5,
        "H4": sum(x["learner_in_top"] for x in rows) <= 7,
        "H5": w((3, 1), 0.0, "latch") <= 2.5,
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    print("learner in top unit:", sum(x["learner_in_top"] for x in rows), "of", len(rows))
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            controls=controls, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
