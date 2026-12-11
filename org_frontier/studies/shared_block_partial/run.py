"""shared_block_partial: 3-of-5 hub, a block of k readings shares errors with mixture weight rho.

python -m org_frontier.studies.shared_block_partial.run            # full grid (~16 min)
python -m org_frontier.studies.shared_block_partial.run --quick    # CI: k = 3, eta = 0.2 only (added after the scored run)
python -m org_frontier.studies.shared_block_partial.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit d6a1f9dd) before this file existed.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402

from org_frontier.classifier.classifier import PHI_EPS, classify  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    cm_numeric, gate_c1, labels_for, table_of,
)

N = 5
Q = 3
BLOCKS = (2, 3)
ETAS = (0.1, 0.2)
RHOS = (0.0, 0.25, 0.5, 0.75, 1.0)
REF = {(0.0, 2): 0.004260, (0.0, 3): 0.004260, (1.0, 2): 0.0, (1.0, 3): -0.067251}  # eta = 0.2


def p_obs(x, y, k, eta, rho):
    """P(observed y | actual x). Bits 0..k-1: mixture of one shared coin (rho) and independent
    flips (1 - rho). Bits k..N-1: independent flips."""
    m = (1 << k) - 1
    xb, yb = x & m, y & m
    d = (xb ^ yb).bit_count()
    shared = eta if yb == xb ^ m else (1 - eta) if yb == xb else 0.0
    p = rho * shared + (1 - rho) * eta ** d * (1 - eta) ** (k - d)
    for i in range(k, N):
        p *= eta if ((x >> i) & 1) != ((y >> i) & 1) else 1 - eta
    return p


def block_tpm(table, k, eta, rho):
    tpm = np.zeros((1 << (N + 1), N + 1))
    for state in range(1 << (N + 1)):
        x = state >> 1
        p = sum(out * p_obs(x, y, k, eta, rho) for y, out in enumerate(table))
        tpm[state, 0] = min(1.0, max(0.0, p))  # clip float round-off
        tpm[state, 1:] = state & 1
    return tpm


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true", help="CI subset: k = 3, eta = 0.2, no scoring")
    a = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 FAILED")
    print("C1 instrument gate: PASS")
    labels = labels_for(N)
    table = table_of((1,) * N, Q)
    rows = []
    for k in ((3,) if a.quick else BLOCKS):
        for eta in ((0.2,) if a.quick else ETAS):
            for rho in RHOS:
                tpm = block_tpm(table, k, eta, rho)
                if rho == 0.0:
                    assert np.allclose(tpm, input_tpm(table, N, eta), atol=1e-12, rtol=0), "rho=0 TPM"
                phi = float(classify(tpm, cm_numeric(tpm), labels=labels).max_phi)
                rows.append(dict(k=k, eta=eta, rho=rho, whole_phi=phi))
                print(f"k={k} eta={eta:.1f} rho={rho:.2f} whole={phi:.6f}", flush=True)
    g = {(r["k"], r["eta"], r["rho"]): r["whole_phi"] for r in rows}
    c2 = all(abs(g[(k, 0.2, rho)] - v) < 5e-7 for (rho, k), v in REF.items() if (k, 0.2, rho) in g)
    print(f"C2 matches five_six_node_quorum_ties and #1366: {'PASS' if c2 else 'FAIL'}")
    if not c2:
        raise SystemExit("C2 FAILED")
    if a.quick:
        return
    inner = RHOS[:-1]
    s = {
        "H1": all(g[(2, e, r)] > PHI_EPS for e in ETAS for r in inner),
        "H2": all(g[(2, e, a_)] > g[(2, e, b_)] for e in ETAS for a_, b_ in zip(RHOS, RHOS[1:])),
        "H3": all(g[(3, e, 1.0)] <= PHI_EPS for e in ETAS),
        "H4": all(g[(3, e, r)] > PHI_EPS for e in ETAS for r in inner),
        "H5": not any(g[(k, e, r)] < -PHI_EPS for k in BLOCKS for e in ETAS for r in inner),
    }
    for h, v in s.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(n=N, q=Q, phi_eps=PHI_EPS, hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in s.items()},
                 rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
