"""Three noisy relays in a row: S -> B1 -> B2 -> B3 -> parties, each relay flips with probability q.

Run from the repo root: python org_frontier/studies/three_relays/run.py [--quick] [--write]
Only the full-group φ is computed (whole Φ = its maximum over reachable states). Hypotheses are in hypotheses.md.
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
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    cm_numeric, gate_c1, labels_for, table_of,
)
from org_frontier.studies.delay_quorum.run import delay_tpm  # noqa: E402

pyphi.config.PROGRESS_BARS = False
N = 3
CELLS = (("OR3", 1, 0.0), ("OR3", 1, 0.1), ("MAJ3", 2, 0.1))
QS = (0.1, 0.2)
MAJ_BASE = 0.026980609
TWO = {("OR3", 0.0, 0.1): 0.686877, ("OR3", 0.0, 0.2): 0.433966, ("OR3", 0.1, 0.1): 0.500734,
       ("OR3", 0.1, 0.2): 0.316361, ("MAJ3", 0.1, 0.1): 0.021854, ("MAJ3", 0.1, 0.2): 0.017268}
JOBS = 3
QUICK = (("OR3", 1, 0.0, (0.1, 0.1, 0.1), (0, 0, 0, 0, 0, 0, 0)), ("MAJ3", 2, 0.1, (0.2, 0.2, 0.2), (0, 0, 0, 0, 1, 0, 0)))


def relay_tpm(table, r, qs):
    """delay_quorum d = len(qs) chain (relay j is node N + 1 + j) where relay j flips its input with probability qs[j]."""
    k = len(qs)
    tpm = delay_tpm(table, r, k)
    for state in range(2 ** (N + 1 + k)):
        for j, q in enumerate(qs):
            src = 0 if j == 0 else N + j
            s = (state >> src) & 1
            tpm[state, N + 1 + j] = (1 - q) * s + q * (1 - s)
    return tpm


def net_for(name, quota, r, qs):
    k = len(qs)
    labels = labels_for(N) + tuple(f"B{j + 1}" for j in range(k))
    tpm = relay_tpm(table_of((1, 1, 1), quota), r, qs)
    if all(q == 0 for q in qs):
        assert np.allclose(tpm, delay_tpm(table_of((1, 1, 1), quota), r, k), atol=1e-12, rtol=0)
    return tpm, pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels), N + 1 + k


def whole_phi(name, quota, r, qs):
    """Largest full-group φ over reachable states, and the per-state values."""
    tpm, net, nn = net_for(name, quota, r, qs)
    states = []
    for index in reachable_states(tpm, nn):
        state = tuple((index >> i) & 1 for i in range(nn))
        states.append(dict(state=list(state), full_phi=float(new_big_phi.sia(pyphi.Subsystem(net, state, range(nn))).phi)))
    return dict(form=name, r=r, qs=list(qs), n_states=len(states), whole_phi=max(s["full_phi"] for s in states), states=states)


def phi_at(name, quota, r, qs, state):
    _, net, nn = net_for(name, quota, r, qs)
    return float(new_big_phi.sia(pyphi.Subsystem(net, state, range(nn))).phi)


def show(x):
    pos = sum(1 for s in x["states"] if s["full_phi"] > 1e-9)
    print(f"{x['form']:<5} r={x['r']:<4} q={x['qs']} states={x['n_states']:<2} positive={pos:<2} whole={x['whole_phi']:.6f}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:  # CI: full-group φ in one state of two cases (narrower than the full run)
        for f, qu, r, qs, st in QUICK:
            print(f"{f} r={r} q={qs[0]} relays=3 state={''.join(map(str, st))} full-group phi={phi_at(f, qu, r, qs, st):.6f}", flush=True)
        return
    from multiprocessing import Pool
    jobs = ([(f, qu, r, (0.0, 0.0, 0.0)) for f, qu, r in CELLS] + [("OR3", 1, 0.0, (0.1, 0.1))]
            + [(f, qu, r, (q, q, q)) for f, qu, r in CELLS for q in QS])
    with Pool(JOBS) as pool:
        done = pool.starmap(whole_phi, jobs)
    controls, two_ctl, rows = done[:3], done[3], done[4:]
    for x in done:
        show(x)
    for x, want in zip(controls, (1.0, 0.729, MAJ_BASE)):
        if abs(x["whole_phi"] - want) > 1e-6:
            raise SystemExit(f"delay_quorum d = 3 control failed for {x['form']}, r={x['r']}")
    print("C2 q = 0 reproduces delay_quorum d = 3 (OR3 1.0 and 0.729, MAJ3 0.026981): PASS")
    if abs(two_ctl["whole_phi"] - 0.686877) > 1e-6:
        raise SystemExit("two_relays control failed")
    print("C3 two relays at q = 0.1 reproduces two_relays (OR3 r=0 0.686877) from the full group alone: PASS")
    res = {(x["form"], x["r"], x["qs"][0]): x for x in rows}
    h1 = (abs(res[("OR3", 0.0, 0.1)]["whole_phi"] - 0.618189) <= 1e-6
          and abs(res[("OR3", 0.0, 0.2)]["whole_phi"] - 0.347173) <= 1e-6)
    h2 = all(abs(res[k]["whole_phi"] / TWO[k] - (1 - k[2])) <= 1e-6 for k in TWO)
    h3 = all(abs(res[("MAJ3", 0.1, q)]["whole_phi"] - (1 - q) ** 3 * MAJ_BASE) <= 1e-6 for q in QS)
    h4 = all(sum(1 for s in x["states"] if s["full_phi"] > 1e-9) == 8 and x["n_states"] == 32
             and all(s["state"][0] == 0 and s["state"][1:4] == [0, 0, 0] for s in x["states"] if s["full_phi"] > 1e-9)
             and max(s["full_phi"] for s in x["states"]) - min(s["full_phi"] for s in x["states"] if s["full_phi"] > 1e-9) <= 1e-9
             for x in rows)
    h5 = 1.0 > 0.763197 > 0.686877 > res[("OR3", 0.0, 0.1)]["whole_phi"]
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5)
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    for k in sorted(TWO):
        print(f"ratio three/two {k}: {res[k]['whole_phi'] / TWO[k]:.9f} (1 - q = {1 - k[2]:.1f})")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            controls=controls, two_relay_control=two_ctl, three_relays=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
