"""Exploration (NOT pre-registered): whole Phi of OR3 and AND3 under party-side flips on a fine epsilon grid, eta = 0.2.

Run from the repo root: python org_frontier/studies/extreme_g/explore.py [--write]
Run before hypotheses.md was written; its output is disclosed there.
"""
import argparse
import json
import os
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402

RULES = {"OR3": ((1, 1, 1), 1), "AND3": ((1, 1, 1), 3)}
GRID = [0.0, 0.05, 0.1, 0.15, 0.2, 0.22, 0.24, 0.26, 0.28, 0.3, 0.32, 0.34, 0.36, 0.38, 0.4, 0.42, 0.44, 0.46, 0.48]


def whole(case):
    name, eps = case
    w, q = RULES[name]
    n = len(w)
    tpm = noisy_tpm(w, q, 0.2, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    best, arg = 0.0, None
    for index in reachable_states(tpm, n + 1):
        st = tuple((index >> i) & 1 for i in range(n + 1))
        v = float(new_big_phi.sia(pyphi.Subsystem(net, st, tuple(range(n + 1)))).phi)
        if v > best:
            best, arg = v, list(st)
    return dict(form=name, n=n, eps=eps, whole_phi=best, argmax_state=arg)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    cases = [(r, e) for r in RULES for e in GRID]
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(whole, cases, chunksize=1)
    by = {(r["form"], r["eps"]): r for r in rows}
    for r in rows:
        phi0 = by[(r["form"], 0.0)]["whole_phi"]
        r["ratio"] = r["whole_phi"] / phi0
        r["g"] = r["ratio"] / (1 - r["eps"]) ** r["n"]
        print(f"{r['form']} eps={r['eps']:<5} whole={r['whole_phi']:.6f} ratio={r['ratio']:.6f} g={r['g']:.6f} state={r['argmax_state']}")
    if args.write:
        (Path(__file__).parent / "results" / "explore.json").write_text(json.dumps(rows, indent=1) + "\n")


if __name__ == "__main__":
    main()
