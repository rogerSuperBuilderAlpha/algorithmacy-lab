"""Only some parties read the learner (P1..Pk: P = S OR L; the rest copy S).

Based on learner_readers;  S's quota is q_c while L is 0 and q_t while L is 1; L is a latch; parties update as copy (P = S), and (P = S AND L) or or (P = S OR L).

Run from the repo root: python org_frontier/studies/partial_readers/run.py [--quick] [--write]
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
KS = (1, 2)
RATES = (0.0, 0.1)
LABELS = labels_for(N) + ("L",)
QUICK = (((2, 1), 0.1, 1, (0, 1, 1, 1, 0)), ((3, 1), 0.1, 2, (1, 0, 0, 0, 0)))


def learner_tpm(qc, qt, r, k):
    """Nodes: 0 = S, 1..3 = parties, 4 = learner L. S's quota is qt if L = 1 else qc."""
    tables = {0: table_of((1, 1, 1), qc), 1: table_of((1, 1, 1), qt)}
    tpm = np.zeros((2 ** NN, NN))
    for state in range(len(tpm)):
        s, learner = state & 1, (state >> 4) & 1
        actual = (state >> 1) & 0b111
        for observed, output in enumerate(tables[learner]):
            d = (actual ^ observed).bit_count()
            tpm[state, 0] += output * r ** d * (1 - r) ** (N - d)
        for i in range(N):
            tpm[state, 1 + i] = max(s, learner) if i < k else s
        agree = int(s == 1 and actual == 0b111)
        tpm[state, 4] = float(learner or agree)
    return tpm


def read(pair, r, k):
    qc, qt = pair
    tpm = learner_tpm(qc, qt, r, k)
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
    return dict(qc=qc, qt=qt, r=r, k=k, n_states=len(states),
                whole_phi=max(s["full_phi"] for s in states), top=best["top"], top_ties=best["ties"],
                full_in_top=best["full_in"], learner_in_top=any("L" in t for t in best["ties"]), states=states)


def phi_at(pair, r, k, state):
    tpm = learner_tpm(*pair, r, k)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=LABELS)
    return float(new_big_phi.sia(pyphi.Subsystem(net, state, range(NN))).phi)


def show(x):
    ties = ",".join(x["top_ties"]) if len(x["top_ties"]) <= 6 else f"{len(x['top_ties'])} subsets"
    print(f"({x['qc']},{x['qt']}) r={x['r']:<4} k={x['k']} states={x['n_states']:<2} whole={x['whole_phi']:.6f} "
          f"top={x['top']:.6f} full_in_top={'Y' if x['full_in_top'] else 'N'} ties={ties or '-'}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:  # CI: full-group φ in one state of two cases (narrower than the full run)
        for pair, r, k, st in QUICK:
            print(f"({pair[0]},{pair[1]}) r={r} k={k} state={''.join(map(str, st))} full-group phi={phi_at(pair, r, k, st):.6f}", flush=True)
        return
    from multiprocessing import Pool
    cells = [((3, 1), 0.0), ((2, 1), 0.0), ((3, 1), 0.1), ((2, 1), 0.1)]
    ctl_jobs = [(p, r, k) for k in (0, 3) for p, r in cells]
    jobs = ctl_jobs + [(p, r, k) for p in PAIRS for r in RATES for k in KS]
    with Pool(3) as pool:
        done = pool.starmap(read, jobs)
    for x in done:
        show(x)
    controls, rows = done[:8], done[8:]
    want = {0: (0.0, 0.0, 0.000826, 0.022626), 3: (0.0, 0.0, 0.005782, 0.022785)}
    for x in controls:
        w0 = want[x["k"]][cells.index(((x["qc"], x["qt"]), x["r"]))]
        if abs(x["whole_phi"] - w0) > 1e-6:
            raise SystemExit(f"C2 control failed: k={x['k']} does not reproduce the earlier value for ({x['qc']},{x['qt']}) r={x['r']}")
    print("C2 k = 0 reproduces learning_coordinator and k = 3 reproduces learner_readers 'or': PASS")
    g = {((x["qc"], x["qt"]), x["r"], x["k"]): x for x in rows + controls}
    w = lambda p, r, k: g[(p, r, k)]["whole_phi"]  # noqa: E731
    scores = {
        "H1": all(w(p, 0.0, k) <= PHI_EPS for p in PAIRS for k in KS),
        "H2": all(0.0181 <= w((2, 1), 0.1, k) <= 0.0272 for k in KS),
        "H3": sum(x["top_ties"] == ["L"] for x in rows) >= 2,
        "H4": sum("SP1P2P3" in x["top_ties"] for x in rows) >= 3,
        "H5": 0.000826 - 1e-9 <= w((3, 1), 0.1, 1) <= w((3, 1), 0.1, 2) <= 0.005782 + 1e-9,
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    print("learner alone in top:", sum(x["top_ties"] == ["L"] for x in rows), "of", len(rows),
          "| S+all parties in top:", sum("SP1P2P3" in x["top_ties"] for x in rows), "of", len(rows))
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            controls=controls, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
