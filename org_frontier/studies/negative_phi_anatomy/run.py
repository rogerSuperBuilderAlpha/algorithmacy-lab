"""negative_phi_anatomy: where the negative whole Phi of the 3-of-5, k = 3 hub comes from.

python -m org_frontier.studies.negative_phi_anatomy.run            # print (CI)
python -m org_frontier.studies.negative_phi_anatomy.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 26224a45) before this file existed.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

N, Q, K = 5, 3, 3
ETAS = (0.1, 0.2)
RHOS = (0.0, 0.25, 0.5, 0.75, 1.0)
REF = {  # whole Phi from shared_block_partial (#1367), k = 3
    (0.1, 0.0): 0.001770, (0.1, 0.25): 0.000505, (0.1, 0.5): -0.011894, (0.1, 0.75): -0.031564,
    (0.1, 1.0): -0.050925, (0.2, 0.0): 0.004260, (0.2, 0.25): 0.002060, (0.2, 0.5): -0.001384,
    (0.2, 0.75): -0.034810, (0.2, 1.0): -0.067251,
}


def p_obs(x, y, k, eta, rho):
    """Copied verbatim from shared_block_partial/run.py (#1367)."""
    m = (1 << k) - 1
    xb, yb = x & m, y & m
    d = (xb ^ yb).bit_count()
    shared = eta if yb == xb ^ m else (1 - eta) if yb == xb else 0.0
    p = rho * shared + (1 - rho) * eta ** d * (1 - eta) ** (k - d)
    for i in range(k, N):
        p *= eta if ((x >> i) & 1) != ((y >> i) & 1) else 1 - eta
    return p


def block_tpm(table, k, eta, rho):
    """Copied verbatim from shared_block_partial/run.py (#1367)."""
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
    print(f"REPERTOIRE_DISTANCE = {pyphi.config.REPERTOIRE_DISTANCE}")
    labels = labels_for(N)
    table = table_of((1,) * N, Q)
    rows, c1 = [], True
    for eta in ETAS:
        for rho in RHOS:
            tpm = block_tpm(table, K, eta, rho)
            net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels)
            phis = []
            for idx in reachable_states(tpm, N + 1):
                st = tuple((idx >> i) & 1 for i in range(N + 1))
                s = new_big_phi.sia(pyphi.Subsystem(net, st))
                part = str(s.partition).splitlines()[0].strip()
                r = dict(eta=eta, rho=rho, state="".join(map(str, st)), phi_s=float(s.phi),
                         cause_phi=float(s.cause.phi), effect_phi=float(s.effect.phi),
                         effect_rep=float(s.effect.repertoire),
                         effect_part_rep=float(s.effect.partitioned_repertoire), partition=part)
                rows.append(r)
                phis.append(r["phi_s"])
                print(f"eta={eta:.1f} rho={rho:.2f} state={r['state']} phi_s={r['phi_s']:.6f} "
                      f"cause={r['cause_phi']:.6f} effect={r['effect_phi']:.6f} "
                      f"eff_rep={r['effect_rep']:.6f} eff_part={r['effect_part_rep']:.6f} cut={part}",
                      flush=True)
            ok = abs(max(phis) - REF[(eta, rho)]) < 5e-7
            c1 &= ok
    print(f"C1 max phi_s reproduces #1367: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    neg_cases = {key for key, v in REF.items() if v < -PHI_EPS}
    neg = [r for r in rows if (r["eta"], r["rho"]) in neg_cases]
    pos = [r for r in rows if r["rho"] in (0.0, 0.25)]
    print(f"negative state-cases: {len(neg)}; contrast state-cases: {len(pos)}")
    s = {
        "H1": all(abs(r["phi_s"] - r["effect_phi"]) <= 1e-9 and r["effect_phi"] < -PHI_EPS
                  and r["cause_phi"] >= -PHI_EPS for r in neg),
        "H2": all(r["effect_part_rep"] > r["effect_rep"] for r in neg),
        "H3": all(r["partition"] == "2 parts: {P1,SP2P3P4P5}" for r in neg),
        "H4": all(r["effect_phi"] >= -PHI_EPS for r in pos),
    }
    for h, v in s.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(phi_eps=PHI_EPS, hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in s.items()},
                 rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
