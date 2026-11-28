"""Two noisy relays in a row: S -> B1 -> B2 -> parties, each relay flips with probability q.

Run from the repo root: python org_frontier/studies/two_relays/run.py [--quick] [--write]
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
FORMS = (("OR3", 1), ("MAJ3", 2))
CELLS = (("OR3", 1, 0.0), ("OR3", 1, 0.1), ("MAJ3", 2, 0.1))
QS = (0.1, 0.2)
MAJ_BASE = 0.026981
QUICK = (("OR3", 1, 0.0, 0.1, 2), ("MAJ3", 2, 0.1, 0.2, 2))
JOBS = 3


def relay_tpm(table, r, q, k):
    """delay_quorum's d = k chain (relay j is node N+j) with every relay flipping its input w.p. q."""
    tpm = delay_tpm(table, r, k)
    for state in range(2 ** (N + 1 + k)):
        for j in range(k):
            src = 0 if j == 0 else N + j
            s = (state >> src) & 1
            tpm[state, N + 1 + j] = (1 - q) * s + q * (1 - s)
    return tpm


def read(name, quota, r, q, k):
    labels = labels_for(N) + tuple(f"B{j + 1}" for j in range(k))
    nn = N + 1 + k
    table = table_of((1, 1, 1), quota)
    tpm = relay_tpm(table, r, q, k)
    if q == 0:
        assert np.allclose(tpm, delay_tpm(table, r, k), atol=1e-12, rtol=0)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels)
    full = tuple(range(nn))
    states = []
    for index in reachable_states(tpm, nn):
        state = tuple((index >> i) & 1 for i in range(nn))
        phis = {tuple(s.node_indices): float(new_big_phi.sia(s).phi)
                for s in new_big_phi.reachable_subsystems(net, net.node_indices, state)}
        top = max(phis.values()) if phis else 0.0
        ties = sorted((kk for kk, v in phis.items() if top > PHI_EPS and top - v <= PHI_EPS),
                      key=lambda kk: (len(kk), kk))
        states.append(dict(state=list(state), top=top, full_phi=phis.get(full, 0.0),
                           ties=["".join(labels[i] for i in kk) for kk in ties], full_in=full in ties))
    best = max(states, key=lambda s: s["top"])
    return dict(form=name, r=r, q=q, relays=k, n_states=len(states),
                whole_phi=max(s["full_phi"] for s in states), top=best["top"],
                top_ties=best["ties"], full_in_top=best["full_in"], states=states)


def whole_only(name, quota, r, q, k):
    """Whole-group Φ only (max over reachable states of the full-group φ): the fast CI check."""
    labels = labels_for(N) + tuple(f"B{j + 1}" for j in range(k))
    nn = N + 1 + k
    tpm = relay_tpm(table_of((1, 1, 1), quota), r, q, k)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels)
    best = 0.0
    for index in reachable_states(tpm, nn):
        state = tuple((index >> i) & 1 for i in range(nn))
        best = max(best, float(new_big_phi.sia(pyphi.Subsystem(net, state, range(nn))).phi))
    return best


def show(x):
    ties = ",".join(x["top_ties"]) if len(x["top_ties"]) <= 6 else f"{len(x['top_ties'])} subsets"
    print(f"{x['form']:<5} r={x['r']:<4} relays={x['relays']} q={x['q']:<5} states={x['n_states']:<2} "
          f"whole={x['whole_phi']:.6f} top={x['top']:.6f} full_in_top={'Y' if x['full_in_top'] else 'N'} "
          f"ties={ties or '-'}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    known = {("OR3", 0.0): 1.0, ("OR3", 0.1): 0.729, ("MAJ3", 0.1): MAJ_BASE}
    if args.quick:
        for f, qu, r, q, k in QUICK:
            print(f"{f} r={r} relays={k} q={q} whole={whole_only(f, qu, r, q, k):.6f}", flush=True)
        return
    from multiprocessing import Pool
    jobs = ([(f, qu, r, 0.0, 2) for f, qu, r in CELLS] + [("OR3", 1, 0.0, 0.1, 1)]
            + [(f, qu, r, q, 2) for f, qu, r in CELLS for q in QS]
            + [(f, qu, r, round(2 * q * (1 - q), 10), 1) for f, qu, r in CELLS for q in QS])
    with Pool(JOBS) as pool:
        done = pool.starmap(read, jobs)
    controls, one_q, rows, ones = done[:3], done[3], done[4:10], done[10:]
    for x in done:
        show(x)
    for x in controls:
        if abs(x["whole_phi"] - known[(x["form"], x["r"])]) > 1e-6:
            raise SystemExit(f"delay_quorum d = 2 control failed for {x['form']}, r={x['r']}")
    print("C2 q = 0 reproduces delay_quorum d = 2 (OR3 1.0 and 0.729, MAJ3 0.026981): PASS")
    if abs(one_q["whole_phi"] - 0.763197) > 1e-6:
        raise SystemExit("noisy_relay control failed (OR3, r=0, q=0.1)")
    print("C3 one relay at q = 0.1 reproduces noisy_relay (OR3 r=0 0.763197): PASS")
    two = {(x["form"], x["r"], x["q"]): x for x in rows}
    one = {(x["form"], x["r"], round(x["q"], 10)): x for x in ones}
    qeq = lambda q: round(2 * q * (1 - q), 10)  # noqa: E731
    single = {0.1: 0.763197, 0.2: 0.542458}
    ratio = {q: two[("MAJ3", 0.1, q)]["whole_phi"] / MAJ_BASE for q in QS}
    pos = [x for x in rows if x["whole_phi"] > PHI_EPS]
    scores = {
        "H1": all(two[("OR3", 0.0, q)]["whole_phi"] < single[q] for q in QS),
        "H2": 0.5 <= two[("OR3", 0.0, 0.1)]["whole_phi"] <= 0.7,
        "H3": all(abs(two[(f, r, q)]["whole_phi"] - one[(f, r, qeq(q))]["whole_phi"])
                  <= 0.05 * one[(f, r, qeq(q))]["whole_phi"] for f, _, r in CELLS for q in QS),
        "H4": 0.78 <= ratio[0.1] <= 0.84,
        "H5": all(abs(ratio[q] - (1 - q) ** 2) <= 1e-6 for q in QS),
        "H6": all(x["top_ties"] == ["SP1B1B2", "SP2B1B2", "SP3B1B2"] and not x["full_in_top"] for x in pos),
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            controls=controls, one_relay_control=one_q, two_relays=rows, one_relay_equivalent=ones),
            indent=1) + "\n")


if __name__ == "__main__":
    main()
