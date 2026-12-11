"""Adaptive coordinator: S's quota depends on its own last decision (q0 to switch on, q1 to stay on).

Run from the repo root: python org_frontier/studies/adaptive_quota/run.py [--quick] [--write]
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

from org_frontier.classifier.classifier import PHI_EPS, tpm_from_rules  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    gate_c1, labels_for, rules_for, table_of,
)
from org_frontier.studies.update_order_quorum.run import phi_read  # noqa: E402

pyphi.config.PROGRESS_BARS = False
N = 3
QUOTAS = (1, 2, 3)
RULES = tuple((a, b) for a in QUOTAS for b in QUOTAS)
RATES = (0.0, 0.1)
KNOWN = {(1, 1): 3.0, (2, 2): 0.0, (3, 3): 3.0}
QUICK = ((3, 1, 0.0), (1, 3, 0.0), (2, 1, 0.1))
LABELS = labels_for(N)


def adaptive_tpm(q0, q1, r):
    """S' = 1 w.p. P(table_q(observed) = 1), q = q1 if S is on else q0; parties copy S."""
    tables = {0: table_of((1, 1, 1), q0), 1: table_of((1, 1, 1), q1)}
    tpm = np.zeros((2 ** (N + 1), N + 1))
    for state in range(len(tpm)):
        own = state & 1
        actual = state >> 1
        for observed, output in enumerate(tables[own]):
            d = (actual ^ observed).bit_count()
            tpm[state, 0] += output * r ** d * (1 - r) ** (N - d)
        tpm[state, 1:] = own
    return tpm


def read(q0, q1, r):
    tpm = adaptive_tpm(q0, q1, r)
    if q0 == q1:
        table = table_of((1, 1, 1), q0)
        ref = tpm_from_rules(rules_for(table, N)) if r == 0 else input_tpm(table, N, r)
        assert np.allclose(tpm, ref, atol=1e-12, rtol=0)
    out = phi_read(tpm, LABELS)
    return dict(q0=q0, q1=q1, r=r, kind=("plain" if q0 == q1 else "sticky" if q0 > q1 else "jumpy"), **out)


def show(x):
    ties = ",".join(x["top_ties"]) if len(x["top_ties"]) <= 6 else f"{len(x['top_ties'])} subsets"
    print(f"({x['q0']},{x['q1']}) {x['kind']:<6} r={x['r']:<4} states={x['n_states']:<2} "
          f"whole={x['whole_phi']:.6f} top={x['top']:.6f} full_in_top={'Y' if x['full_in_top'] else 'N'} "
          f"ties={ties or '-'}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    cases = QUICK if args.quick else [(a, b, r) for a, b in RULES for r in RATES]
    rows = []
    for c in cases:
        rows.append(read(*c))
        show(rows[-1])
    print("C2 diagonal TPMs equal the plain-quorum TPMs (1e-12): PASS")
    if args.quick:
        return
    g = {(x["q0"], x["q1"], x["r"]): x for x in rows}
    for k, v in KNOWN.items():
        assert abs(g[(*k, 0.0)]["whole_phi"] - v) < 1e-6, k
    assert abs(g[(2, 2, 0.1)]["whole_phi"] - 0.026981) < 1e-6
    print("C3 known whole values (3.0, 0, 3.0; MAJ3 0.026981 at r = 0.1): PASS")
    off = [(a, b) for a, b in RULES if a != b]
    scores = {
        "H1": all(g[(a, b, 0.0)]["whole_phi"] > PHI_EPS for a, b in off),
        "H2": all(abs(g[(a, b, r)]["whole_phi"] - g[(4 - b, 4 - a, r)]["whole_phi"]) <= 1e-9
                  for a, b in RULES for r in RATES),
        "H3": all(g[(a, b, 0.1)]["whole_phi"] > 0.026981 for a, b in ((2, 1), (3, 2))),
        "H4": all(g[(a, b, 0.1)]["full_in_top"] for a, b in off),
        "H5": abs(g[(3, 1, 0.0)]["whole_phi"] - g[(1, 3, 0.0)]["whole_phi"]) > 1e-9,
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
