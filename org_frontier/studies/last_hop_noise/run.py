"""Last-hop noise: each party copies the (exact) relay B1 but flips it with probability p.

Run from the repo root: python org_frontier/studies/last_hop_noise/run.py [--quick] [--write]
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
from org_frontier.studies.delay_quorum.run import delay_tpm  # noqa: E402

pyphi.config.PROGRESS_BARS = False
N = 3
NN = 5
FORMS = (("OR3", 1), ("MAJ3", 2), ("AND3", 3))
NOISE = (0.0, 0.1)
PS = (0.05, 0.1, 0.2)
LABELS = labels_for(N) + ("B1",)
MAJ_BASE = 0.026981
JOBS = 3
QUICK = (("OR3", 1, 0.0, 0.1, (0, 0, 0, 0, 0)), ("MAJ3", 2, 0.1, 0.2, (0, 0, 0, 0, 0)))


def party_tpm(table, r, p):
    """delay_quorum d = 1 matrix; party i (nodes 1..3) copies B1 (node 4) and flips it w.p. p."""
    tpm = delay_tpm(table, r, 1)
    for state in range(2 ** NN):
        b1 = (state >> 4) & 1
        for i in range(1, N + 1):
            tpm[state, i] = (1 - p) * b1 + p * (1 - b1)
    return tpm


def read(name, quota, r, p):
    table = table_of((1, 1, 1), quota)
    tpm = party_tpm(table, r, p)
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
    return dict(form=name, r=r, p=p, n_states=len(states),
                whole_phi=max(s["full_phi"] for s in states), top=best["top"],
                top_ties=best["ties"], full_in_top=best["full_in"], states=states)


def phi_at(name, quota, r, p, state):
    """Full-group φ in one named state (the state where the full-group φ is largest, from results.json)."""
    tpm = party_tpm(table_of((1, 1, 1), quota), r, p)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=LABELS)
    return float(new_big_phi.sia(pyphi.Subsystem(net, state, range(NN))).phi)


def show(x):
    ties = ",".join(x["top_ties"]) if len(x["top_ties"]) <= 6 else f"{len(x['top_ties'])} subsets"
    print(f"{x['form']:<5} r={x['r']:<4} p={x['p']:<5} states={x['n_states']:<2} "
          f"whole={x['whole_phi']:.6f} top={x['top']:.6f} full_in_top={'Y' if x['full_in_top'] else 'N'} "
          f"ties={ties or '-'}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for f, qu, r, p, st in QUICK:
            print(f"{f} r={r} p={p} state={''.join(map(str, st))} full-group phi={phi_at(f, qu, r, p, st):.6f}",
                  flush=True)
        return
    from multiprocessing import Pool
    jobs = [(f, qu, r, p) for f, qu in FORMS for r in NOISE for p in (0.0,) + PS]
    with Pool(JOBS) as pool:
        done = pool.starmap(read, jobs)
    for x in done:
        show(x)
    g = {(x["form"], x["r"], x["p"]): x for x in done}
    known0 = {("OR3", 0.0): 1.0, ("AND3", 0.0): 1.0, ("MAJ3", 0.0): 0.0,
              ("OR3", 0.1): 0.729, ("AND3", 0.1): 0.729, ("MAJ3", 0.1): MAJ_BASE}
    for (f, r, p), x in g.items():
        if p == 0.0 and abs(x["whole_phi"] - known0[(f, r)]) > 1e-6:
            raise SystemExit(f"delay_quorum control failed for {f}, r={r}")
    print("C2 p = 0 reproduces delay_quorum d = 1 (OR3/AND3 1.0 and 0.729, MAJ3 0 and 0.026981): PASS")
    rows = [x for x in done if x["p"] > 0]
    w = lambda f, r, p: g[(f, r, p)]["whole_phi"]  # noqa: E731
    or0 = [w("OR3", 0.0, p) for p in (0.0,) + PS]
    pos = [x for x in rows if x["whole_phi"] > PHI_EPS]
    scores = {
        "H1": all(a > b for a, b in zip(or0, or0[1:])) and 0.5 <= w("OR3", 0.0, 0.1) <= 0.9,
        "H2": all(w("MAJ3", 0.0, p) <= PHI_EPS for p in PS),
        "H3": all(abs(w("OR3", r, p) - w("AND3", r, p)) <= 1e-9 for r in NOISE for p in PS),
        "H4": 0.6 <= w("MAJ3", 0.1, 0.2) / MAJ_BASE <= 0.9,
        "H5": all(abs(w("OR3", 0.1, p) - 0.729 * w("OR3", 0.0, p)) <= 1e-6 for p in PS),
        "H6": all(not x["full_in_top"] for x in pos),
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            rows=done), indent=1) + "\n")


if __name__ == "__main__":
    main()
