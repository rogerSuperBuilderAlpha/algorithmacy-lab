"""Two noisy relays and last-hop noise together: S -> B1 -> B2 -> parties; relays flip w.p. q, each party flips B2's value w.p. p.

Run from the repo root: python org_frontier/studies/relays_and_last_hop/run.py [--quick] [--write]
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

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    cm_numeric, gate_c1, labels_for, table_of,
)
from org_frontier.studies.delay_quorum.run import delay_tpm  # noqa: E402

pyphi.config.PROGRESS_BARS = False
N = 3
K = 2
NN = N + 1 + K
CELLS = (("OR3", 1, 0.0), ("OR3", 1, 0.1), ("MAJ3", 2, 0.1))
QP = ((0.1, 0.1), (0.2, 0.1), (0.1, 0.2), (0.2, 0.2))
LABELS = labels_for(N) + ("B1", "B2")
TWO = {("OR3", 0.0, 0.1): 0.686877, ("OR3", 0.0, 0.2): 0.433966, ("OR3", 0.1, 0.1): 0.500734,
       ("OR3", 0.1, 0.2): 0.316361, ("MAJ3", 0.1, 0.1): 0.021854, ("MAJ3", 0.1, 0.2): 0.017268}
JOBS = 3
QUICK = (("OR3", 1, 0.0, 0.1, 0.1, (0, 0, 0, 0, 0, 0)), ("MAJ3", 2, 0.1, 0.2, 0.2, (0, 0, 0, 0, 0, 0)))


def chain_tpm(table, r, q, p):
    """delay_quorum d = 2: B1 (node 4) flips S's value w.p. q, B2 (node 5) flips B1's w.p. q, parties flip B2's w.p. p."""
    tpm = delay_tpm(table, r, K)
    for state in range(2 ** NN):
        s0, b1, b2 = state & 1, (state >> 4) & 1, (state >> 5) & 1
        tpm[state, 4] = (1 - q) * s0 + q * (1 - s0)
        tpm[state, 5] = (1 - q) * b1 + q * (1 - b1)
        for i in range(1, N + 1):
            tpm[state, i] = (1 - p) * b2 + p * (1 - b2)
    return tpm


def whole_phi(name, quota, r, q, p):
    tpm = chain_tpm(table_of((1, 1, 1), quota), r, q, p)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=LABELS)
    states = []
    for index in reachable_states(tpm, NN):
        state = tuple((index >> i) & 1 for i in range(NN))
        states.append(dict(state=list(state), full_phi=float(new_big_phi.sia(pyphi.Subsystem(net, state, range(NN))).phi)))
    return dict(form=name, r=r, q=q, p=p, n_states=len(states), whole_phi=max(s["full_phi"] for s in states), states=states)


def phi_at(name, quota, r, q, p, state):
    tpm = chain_tpm(table_of((1, 1, 1), quota), r, q, p)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=LABELS)
    return float(new_big_phi.sia(pyphi.Subsystem(net, state, range(NN))).phi)


def show(x):
    print(f"{x['form']:<5} r={x['r']:<4} q={x['q']:<4} p={x['p']:<4} states={x['n_states']:<2} whole={x['whole_phi']:.6f}", flush=True)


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
    ctl = [(f, qu, r, 0.0, 0.0) for f, qu, r in CELLS] + [(f, qu, r, q, 0.0) for f, qu, r in CELLS for q in (0.1, 0.2)]
    jobs = ctl + [(f, qu, r, q, p) for f, qu, r in CELLS for q, p in QP]
    with Pool(JOBS) as pool:
        done = pool.starmap(whole_phi, jobs)
    for x in done:
        show(x)
    g = {(x["form"], x["r"], x["q"], x["p"]): x["whole_phi"] for x in done}
    for (f, r), want in {("OR3", 0.0): 1.0, ("OR3", 0.1): 0.729, ("MAJ3", 0.1): 0.026981}.items():
        if abs(g[(f, r, 0.0, 0.0)] - want) > 1e-6:
            raise SystemExit(f"delay_quorum d = 2 control failed for {f}, r={r}")
    for (f, r, q), want in TWO.items():
        if abs(g[(f, r, q, 0.0)] - want) > 1e-6:
            raise SystemExit(f"two_relays control failed for {f}, r={r}, q={q}")
    print("C2 q = p = 0 reproduces delay_quorum d = 2 and p = 0 reproduces two_relays (six values): PASS")
    w = lambda f, r, q, p: g[(f, r, q, p)]  # noqa: E731
    lh = lambda p: (1 - p) ** 3 / ((1 - p) ** 3 + p ** 3)  # noqa: E731
    h1 = all(abs(w("OR3", 0.0, q, p) - (1 - p) ** 3 * w("OR3", 0.0, q, 0.0)) <= 1e-6 for q, p in QP)
    h2 = all(abs(w("OR3", 0.1, q, p) - (1 - p) ** 3 * w("OR3", 0.1, q, 0.0)) <= 1e-6 for q, p in QP)
    h3 = all(abs(w("MAJ3", 0.1, q, p) - lh(p) * w("MAJ3", 0.1, q, 0.0)) <= 1e-6 for q, p in QP)
    h4 = all(w(f, r, 0.2, 0.1) < w(f, r, 0.1, 0.2) for f, _, r in CELLS)
    h5 = abs(w("OR3", 0.0, 0.1, 0.1) - w("OR3", 0.1, 0.1, 0.0)) <= 1e-5
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5)
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    for f, _, r in CELLS:
        for q, p in QP:
            pred = (lh(p) if f == "MAJ3" else (1 - p) ** 3) * w(f, r, q, 0.0)
            print(f"{f} r={r} q={q} p={p}: whole {w(f, r, q, p):.9f} | product {pred:.9f} | ratio to p = 0 {w(f, r, q, p) / w(f, r, q, 0.0):.9f}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            rows=done), indent=1) + "\n")


if __name__ == "__main__":
    main()
