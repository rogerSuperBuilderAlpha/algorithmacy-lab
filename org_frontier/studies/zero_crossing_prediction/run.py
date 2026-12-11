"""zero_crossing_prediction: test the sign change of whole Phi predicted by #1368's straight lines.

python -m org_frontier.studies.zero_crossing_prediction.run            # print (CI)
python -m org_frontier.studies.zero_crossing_prediction.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 2f4b3b4a) before this file existed.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.classifier.classifier import PHI_EPS, classify  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    cm_numeric, gate_c1, labels_for, table_of,
)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

N, Q, K = 5, 3, 3
GRID = {0.2: (0.45, 0.48, 0.50, 0.53), 0.1: (0.31, 0.34, 0.36, 0.39)}
LINES = {0.2: ((0.94208, -0.14208), (0.896, -0.048)), 0.1: ((0.99144, -0.09144), (0.972, -0.036))}
RHO_STAR = {0.2: 0.04608 / 0.09408, 0.1: 0.01944 / 0.05544}
def p_obs(x, y, k, eta, rho):
    """Copied verbatim from shared_block_partial/run.py (#1367), via #1368."""
    m = (1 << k) - 1
    xb, yb = x & m, y & m
    d = (xb ^ yb).bit_count()
    shared = eta if yb == xb ^ m else (1 - eta) if yb == xb else 0.0
    p = rho * shared + (1 - rho) * eta ** d * (1 - eta) ** (k - d)
    for i in range(k, N):
        p *= eta if ((x >> i) & 1) != ((y >> i) & 1) else 1 - eta
    return p


def block_tpm(table, k, eta, rho):
    """Copied verbatim from shared_block_partial/run.py (#1367), via #1368."""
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
    a = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 FAILED")
    print("C1 instrument gate: PASS")
    labels = labels_for(N)
    table = table_of((1,) * N, Q)
    rows = []
    for eta, rhos in GRID.items():
        print(f"eta={eta:.1f} predicted rho*={RHO_STAR[eta]:.4f}")
        for rho in rhos:
            tpm = block_tpm(table, K, eta, rho)
            cm = cm_numeric(tpm)
            whole = float(classify(tpm, cm, labels=labels).max_phi)
            net = pyphi.Network(tpm, cm=cm, node_labels=labels)
            s = new_big_phi.sia(pyphi.Subsystem(net, (0,) * (N + 1)))
            (u0, u1), (c0, c1) = LINES[eta]
            r = dict(eta=eta, rho=rho, below=rho < RHO_STAR[eta], whole_phi=whole,
                     effect_rep=float(s.effect.repertoire), effect_part_rep=float(s.effect.partitioned_repertoire),
                     pred_rep=u0 + u1 * rho, pred_part=c0 + c1 * rho,
                     partition=str(s.partition).splitlines()[0].strip())
            rows.append(r)
            print(f"eta={eta:.1f} rho={rho:.2f} whole={whole:.6f} eff_rep={r['effect_rep']:.6f} "
                  f"(pred {r['pred_rep']:.6f}) eff_part={r['effect_part_rep']:.6f} (pred {r['pred_part']:.6f}) "
                  f"cut={r['partition']}", flush=True)
    s = {
        "H1": all(r["whole_phi"] > PHI_EPS for r in rows if r["below"]),
        "H2": all(r["whole_phi"] < -PHI_EPS for r in rows if not r["below"]),
        "H3": all(abs(r["effect_rep"] - r["pred_rep"]) <= 1e-9 and abs(r["effect_part_rep"] - r["pred_part"]) <= 1e-9
                  for r in rows),
        "H4": all(r["partition"] == "2 parts: {P1,SP2P3P4P5}" for r in rows),
    }
    for h, v in s.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(phi_eps=PHI_EPS, rho_star=RHO_STAR, hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in s.items()},
                 rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
