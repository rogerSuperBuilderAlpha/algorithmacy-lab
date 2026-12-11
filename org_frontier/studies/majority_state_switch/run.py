"""majority_state_switch: is the negative Phi of the shared-block five-party majority a specified effect-state switch?

python -m org_frontier.studies.majority_state_switch.run            # print (CI)
python -m org_frontier.studies.majority_state_switch.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit f9bf357c) before this file existed.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

N, Q, K = 5, 3, 3
CASES = ((0.1, 0.0), (0.1, 0.5), (0.1, 0.75), (0.1, 1.0), (0.2, 0.0), (0.2, 0.5), (0.2, 0.75), (0.2, 1.0))
REF = {  # copied from negative_phi_early_stop (#1372); whole Phi, state 000000, from negative_phi_anatomy (#1368) run_output.txt
    (0.1, 0.0): 0.001770, (0.1, 0.5): -0.011894, (0.1, 0.75): -0.031564, (0.1, 1.0): -0.050925,
    (0.2, 0.0): 0.004260, (0.2, 0.5): -0.001384, (0.2, 0.75): -0.034810, (0.2, 1.0): -0.067251,
}


def p_obs(x, y, k, eta, rho):
    """Copied verbatim from negative_phi_early_stop/run.py (#1372), itself from shared_block_partial (#1367)."""
    m = (1 << k) - 1
    xb, yb = x & m, y & m
    d = (xb ^ yb).bit_count()
    shared = eta if yb == xb ^ m else (1 - eta) if yb == xb else 0.0
    p = rho * shared + (1 - rho) * eta ** d * (1 - eta) ** (k - d)
    for i in range(k, N):
        p *= eta if ((x >> i) & 1) != ((y >> i) & 1) else 1 - eta
    return p


def block_tpm(table, k, eta, rho):
    """Copied verbatim from negative_phi_early_stop/run.py (#1372), itself from shared_block_partial (#1367)."""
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
    table = table_of((1,) * N, Q)
    rows, c1 = [], True
    off = "0" * (N + 1)
    for eta, rho in CASES:
        tpm = block_tpm(table, K, eta, rho)
        net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(N))
        sub = pyphi.Subsystem(net, (0,) * (N + 1))
        ss = new_big_phi.system_intrinsic_information(sub)
        phi = float(new_big_phi.sia(sub).phi)
        r = dict(eta=eta, rho=rho, phi=phi, cause="".join(map(str, ss.cause.state)),
                 ii_c=float(ss.cause.intrinsic_information), effect="".join(map(str, ss.effect.state)),
                 ii_e=float(ss.effect.intrinsic_information))
        rows.append(r)
        c1 &= abs(phi - REF[(eta, rho)]) < 5e-7
        print(f"eta={eta:.1f} rho={rho:.2f} phi={phi:.6f} cause={r['cause']} II_c={r['ii_c']:.6f} "
              f"effect={r['effect']} II_e={r['ii_e']:.6f}", flush=True)
    print(f"C1 phi reproduces #1372 REF: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    neg = [r for r in rows if r["phi"] < 0]
    pos = [r for r in rows if r["phi"] > 0]
    h = {
        "H1": all(r["effect"] != off for r in neg),
        "H2": all(r["cause"] == off and r["effect"] == off for r in pos),
        "H3": all(r["cause"] == off for r in neg),
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
