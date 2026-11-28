"""Noisy relay: one go-between B1 that flips the mediator's decision with probability q.

Run from the repo root: python org_frontier/studies/noisy_relay/run.py [--quick] [--write]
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
FLIPS = (0.05, 0.1, 0.2)
LABELS = labels_for(N) + ("B1",)
KNOWN = {("OR3", 0.0): 1.0, ("AND3", 0.0): 1.0, ("MAJ3", 0.0): 0.0,
         ("OR3", 0.1): 0.729, ("AND3", 0.1): 0.729, ("MAJ3", 0.1): 0.026981}
QUICK = (("OR3", 1, 0.0, 0.1), ("MAJ3", 2, 0.1, 0.2))


def relay_tpm(table, r, q):
    """delay_quorum's d = 1 matrix with B1 (node 4) flipping S's value w.p. q."""
    tpm = delay_tpm(table, r, 1)
    for state in range(2 ** NN):
        s = state & 1
        tpm[state, 4] = (1 - q) * s + q * (1 - s)
    return tpm


def read(name, quota, r, q):
    table = table_of((1, 1, 1), quota)
    tpm = relay_tpm(table, r, q)
    if q == 0:
        assert np.allclose(tpm, delay_tpm(table, r, 1), atol=1e-12, rtol=0)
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
    return dict(form=name, r=r, q=q, n_states=len(states),
                whole_phi=max(s["full_phi"] for s in states), top=best["top"],
                top_ties=best["ties"], full_in_top=best["full_in"], states=states)


def show(x):
    ties = ",".join(x["top_ties"]) if len(x["top_ties"]) <= 6 else f"{len(x['top_ties'])} subsets"
    print(f"{x['form']:<5} r={x['r']:<4} q={x['q']:<5} states={x['n_states']:<2} "
          f"whole={x['whole_phi']:.6f} top={x['top']:.6f} full_in_top={'Y' if x['full_in_top'] else 'N'} "
          f"ties={ties or '-'}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    controls = [read(f, qu, r, 0.0) for f, qu in FORMS for r in NOISE]
    for x in controls:
        if abs(x["whole_phi"] - KNOWN[(x["form"], x["r"])]) > 1e-6:
            raise SystemExit(f"delay_quorum control failed for {x['form']}, r={x['r']}")
    print("C2 q = 0 reproduces delay_quorum d = 1 (OR3/AND3 1.0 and 0.729, MAJ3 0 and 0.026981): PASS")
    cases = QUICK if args.quick else [(f, qu, r, q) for f, qu in FORMS for r in NOISE for q in FLIPS]
    rows = []
    for c in cases:
        rows.append(read(*c))
        show(rows[-1])
    if args.quick:
        return
    g = {(x["form"], x["r"], x["q"]): x for x in rows}
    g.update({(x["form"], x["r"], 0.0): x for x in controls})
    or0 = [g[("OR3", 0.0, q)]["whole_phi"] for q in (0.0,) + FLIPS]
    scores = {
        "H1": all(a > b for a, b in zip(or0, or0[1:])) and 0.6 <= g[("OR3", 0.0, 0.1)]["whole_phi"] <= 0.9,
        "H2": all(g[("MAJ3", 0.0, q)]["whole_phi"] <= PHI_EPS for q in FLIPS),
        "H3": all(abs(g[("OR3", r, q)]["whole_phi"] - g[("AND3", r, q)]["whole_phi"]) <= 1e-9
                  for r in NOISE for q in FLIPS),
        "H4": 0.0216 <= g[("MAJ3", 0.1, 0.2)]["whole_phi"] <= 0.0324,
        "H5": g[("OR3", 0.1, 0.1)]["whole_phi"] < 0.729 * g[("OR3", 0.0, 0.1)]["whole_phi"],
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            rows=controls + rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
