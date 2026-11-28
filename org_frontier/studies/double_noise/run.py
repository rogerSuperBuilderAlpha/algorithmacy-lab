"""Noise on the relay and on the last hop together: B1 flips S's value with probability q, each party flips B1's with p.

Run from the repo root: python org_frontier/studies/double_noise/run.py [--quick] [--write]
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
CELLS = (("OR3", 1, 0.0), ("OR3", 1, 0.1), ("MAJ3", 2, 0.1))
QP = ((0.1, 0.1), (0.2, 0.1), (0.1, 0.2), (0.2, 0.2))
LABELS = labels_for(N) + ("B1",)
MAJ_BASE = 0.026981
JOBS = 3
QUICK = (("OR3", 1, 0.0, 0.1, 0.1, (0, 0, 0, 0, 0)), ("MAJ3", 2, 0.1, 0.2, 0.2, (0, 0, 0, 0, 0)))


def double_tpm(table, r, q, p):
    """delay_quorum d = 1: B1 (node 4) flips S's value w.p. q; each party (nodes 1..3) flips B1's value w.p. p."""
    tpm = delay_tpm(table, r, 1)
    for state in range(2 ** NN):
        s0, b1 = state & 1, (state >> 4) & 1
        tpm[state, 4] = (1 - q) * s0 + q * (1 - s0)
        for i in range(1, N + 1):
            tpm[state, i] = (1 - p) * b1 + p * (1 - b1)
    return tpm


def read(name, quota, r, q, p):
    tpm = double_tpm(table_of((1, 1, 1), quota), r, q, p)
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
    return dict(form=name, r=r, q=q, p=p, n_states=len(states), whole_phi=max(s["full_phi"] for s in states),
                top=best["top"], top_ties=best["ties"], full_in_top=best["full_in"], states=states)


def phi_at(name, quota, r, q, p, state):
    tpm = double_tpm(table_of((1, 1, 1), quota), r, q, p)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=LABELS)
    return float(new_big_phi.sia(pyphi.Subsystem(net, state, range(NN))).phi)


def show(x):
    ties = ",".join(x["top_ties"]) if len(x["top_ties"]) <= 6 else f"{len(x['top_ties'])} subsets"
    print(f"{x['form']:<5} r={x['r']:<4} q={x['q']:<4} p={x['p']:<4} states={x['n_states']:<2} whole={x['whole_phi']:.6f} "
          f"top={x['top']:.6f} full_in_top={'Y' if x['full_in_top'] else 'N'} ties={ties or '-'}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:  # CI: full-group φ in one state of two cases (narrower than the full run)
        for f, qu, r, q, p, st in QUICK:
            print(f"{f} r={r} q={q} p={p} state={''.join(map(str, st))} full-group phi={phi_at(f, qu, r, q, p, st):.6f}", flush=True)
        return
    from multiprocessing import Pool
    ctl_jobs = [(f, qu, r, 0.0, 0.0) for f, qu, r in CELLS] + [("OR3", 1, 0.0, 0.1, 0.0), ("OR3", 1, 0.0, 0.0, 0.1),
                                                               ("OR3", 1, 0.0, 0.2, 0.0), ("OR3", 1, 0.1, 0.1, 0.0),
                                                               ("OR3", 1, 0.1, 0.2, 0.0), ("MAJ3", 2, 0.1, 0.0, 0.1),
                                                               ("MAJ3", 2, 0.1, 0.0, 0.2), ("MAJ3", 2, 0.1, 0.1, 0.0),
                                                               ("MAJ3", 2, 0.1, 0.2, 0.0)]
    jobs = ctl_jobs + [(f, qu, r, q, p) for f, qu, r in CELLS for q, p in QP]
    with Pool(JOBS) as pool:
        done = pool.starmap(read, jobs)
    for x in done:
        show(x)
    g = {(x["form"], x["r"], x["q"], x["p"]): x for x in done}
    w = lambda f, r, q, p: g[(f, r, q, p)]["whole_phi"]  # noqa: E731
    for (f, r), want in {("OR3", 0.0): 1.0, ("OR3", 0.1): 0.729, ("MAJ3", 0.1): MAJ_BASE}.items():
        if abs(w(f, r, 0.0, 0.0) - want) > 1e-6:
            raise SystemExit(f"delay_quorum d = 1 control failed for {f}, r={r}")
    if abs(w("OR3", 0.0, 0.1, 0.0) - 0.763197) > 1e-6 or abs(w("OR3", 0.0, 0.0, 0.1) - 0.729) > 1e-6:
        raise SystemExit("noisy_relay / last_hop_noise control failed")
    if abs(w("MAJ3", 0.1, 0.1, 0.0) - 0.024283) > 1e-6 or abs(w("MAJ3", 0.1, 0.2, 0.0) - 0.021584) > 1e-6:
        raise SystemExit("noisy_relay MAJ3 control failed")
    print("C2 q = p = 0, p = 0 and q = 0 reproduce delay_quorum d = 1, noisy_relay and last_hop_noise: PASS")
    rows = [x for x in done if x["q"] > 0 and x["p"] > 0]
    lh = {0.1: 0.026944, 0.2: 0.026566}
    pred = lambda f, r, q, p: (  # noqa: E731
        (1 - p) ** 3 * w(f, r, q, 0.0) if f == "OR3" else (1 - q) * lh[p])
    h1 = all(abs(w("OR3", 0.0, q, p) - (1 - p) ** 3 * w("OR3", 0.0, q, 0.0)) <= 1e-6 for q, p in QP)
    h2 = all(abs(w("OR3", 0.1, q, p) - (1 - p) ** 3 * w("OR3", 0.1, q, 0.0)) <= 1e-6 for q, p in QP)
    h3 = all(abs(w("MAJ3", 0.1, q, p) - (1 - q) * lh[p]) <= 1e-6 for q, p in QP)
    h4 = all(not x["full_in_top"] for x in rows)
    h5 = abs(w("OR3", 0.0, 0.1, 0.1) - w("OR3", 0.1, 0.1, 0.0)) <= 1e-5
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5)
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    for f, r, q, p in sorted(k for k in g if k[2] > 0 and k[3] > 0):
        print(f"{f} r={r} q={q} p={p}: whole {w(f, r, q, p):.9f} | product {pred(f, r, q, p):.9f} | "
              f"ratio to relay-only {w(f, r, q, p) / w(f, r, q, 0.0):.9f}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()}, rows=done), indent=1) + "\n")


if __name__ == "__main__":
    main()
