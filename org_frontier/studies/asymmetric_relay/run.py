"""One-way relay: B1 turns S's 1 into 0 with probability a and S's 0 into 1 with probability b.

Run from the repo root: python org_frontier/studies/asymmetric_relay/run.py [--quick] [--write]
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
FLIPS = ((0.2, 0.0), (0.0, 0.2))
LABELS = labels_for(N) + ("B1",)
MAJ_BASE = 0.026981
JOBS = 2
QUICK = (("OR3", 1, 0.0, 0.2, 0.0, (0, 0, 0, 0, 1)), ("OR3", 1, 0.0, 0.0, 0.2, (0, 0, 0, 0, 0)))


def relay_tpm(table, r, a, b):
    tpm = delay_tpm(table, r, 1)
    for state in range(2 ** NN):
        tpm[state, 4] = (1 - a) if state & 1 else b
    return tpm


def read(name, quota, r, a, b):
    table = table_of((1, 1, 1), quota)
    tpm = relay_tpm(table, r, a, b)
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
    return dict(form=name, r=r, a=a, b=b, n_states=len(states),
                whole_phi=max(s["full_phi"] for s in states), top=best["top"],
                top_ties=best["ties"], full_in_top=best["full_in"], states=states)


def phi_at(name, quota, r, a, b, state):
    """Full-group φ in one named state (the state where the full-group φ is largest, from results.json)."""
    tpm = relay_tpm(table_of((1, 1, 1), quota), r, a, b)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=LABELS)
    return float(new_big_phi.sia(pyphi.Subsystem(net, state, range(NN))).phi)


def show(x):
    ties = ",".join(x["top_ties"]) if len(x["top_ties"]) <= 6 else f"{len(x['top_ties'])} subsets"
    print(f"{x['form']:<5} r={x['r']:<4} a={x['a']:<4} b={x['b']:<4} states={x['n_states']:<2} "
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
        for f, qu, r, a, b, st in QUICK:
            print(f"{f} r={r} a={a} b={b} state={''.join(map(str, st))} full-group phi={phi_at(f, qu, r, a, b, st):.6f}",
                  flush=True)
        return
    from multiprocessing import Pool
    ctl_jobs = [(f, qu, r, 0.0, 0.0) for f, qu in FORMS for r in NOISE] + \
               [(f, qu, r, 0.1, 0.1) for f, qu in FORMS for r in NOISE]
    jobs = [(f, qu, r, a, b) for f, qu in FORMS for r in NOISE for a, b in FLIPS]
    with Pool(JOBS) as pool:
        done = pool.starmap(read, ctl_jobs + jobs)
    ctl, rows = done[:12], done[12:]
    for x in done:
        show(x)
    known0 = {("OR3", 0.0): 1.0, ("AND3", 0.0): 1.0, ("MAJ3", 0.0): 0.0,
              ("OR3", 0.1): 0.729, ("AND3", 0.1): 0.729, ("MAJ3", 0.1): MAJ_BASE}
    knownq = {("OR3", 0.0): 0.763197, ("AND3", 0.0): 0.763197, ("MAJ3", 0.0): 0.0,
              ("OR3", 0.1): 0.556371, ("AND3", 0.1): 0.556371, ("MAJ3", 0.1): 0.024283}
    for x in ctl[:6]:
        if abs(x["whole_phi"] - known0[(x["form"], x["r"])]) > 1e-6:
            raise SystemExit(f"delay_quorum control failed for {x['form']}, r={x['r']}")
    for x in ctl[6:]:
        if abs(x["whole_phi"] - knownq[(x["form"], x["r"])]) > 1e-6:
            raise SystemExit(f"noisy_relay control failed for {x['form']}, r={x['r']}")
    print("C2 (0,0) reproduces delay_quorum d = 1 and (0.1,0.1) reproduces noisy_relay q = 0.1: PASS")
    g = {(x["form"], x["r"], x["a"], x["b"]): x["whole_phi"] for x in rows}
    pos = [x for x in rows if x["whole_phi"] > PHI_EPS]
    scores = {
        "H1": all(abs(g[("OR3", r, a, b)] - g[("AND3", r, b, a)]) <= 1e-9 for r in NOISE for a, b in FLIPS),
        "H2": abs(g[("OR3", 0.0, 0.2, 0.0)] - g[("OR3", 0.0, 0.0, 0.2)]) > 0.01,
        "H3": all(0.542458 < g[("OR3", 0.0, a, b)] < 0.763197 for a, b in FLIPS),
        "H4": all(0.88 <= g[("MAJ3", 0.1, a, b)] / MAJ_BASE <= 0.92 for a, b in FLIPS),
        "H5": all(g[("MAJ3", 0.0, a, b)] <= PHI_EPS for a, b in FLIPS),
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
            controls=ctl, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
