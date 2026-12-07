"""negative_phi_early_stop: is a negative whole Phi the first non-positive cut or the cheapest one?

python -m org_frontier.studies.negative_phi_early_stop.run            # print, all 8 cases (about 2 min)
python -m org_frontier.studies.negative_phi_early_stop.run --write    # also save results/results.json
python -m org_frontier.studies.negative_phi_early_stop.run --quick    # eta = 0.2, rho = 1.0 only (CI)
Hypotheses fixed in hypotheses.md (commit 82e4f1c9) before this file existed.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.conf import config  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

N, Q, K = 5, 3, 3
CASES = ((0.1, 0.0), (0.1, 0.5), (0.1, 0.75), (0.1, 1.0), (0.2, 0.0), (0.2, 0.5), (0.2, 0.75), (0.2, 1.0))
REF = {  # whole Phi, state 000000, from negative_phi_anatomy (#1368) run_output.txt
    (0.1, 0.0): 0.001770, (0.1, 0.5): -0.011894, (0.1, 0.75): -0.031564, (0.1, 1.0): -0.050925,
    (0.2, 0.0): 0.004260, (0.2, 0.5): -0.001384, (0.2, 0.75): -0.034810, (0.2, 1.0): -0.067251,
}
TIE = 1e-12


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


def form(p):
    return " / ".join(line.strip() for line in str(p).splitlines())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true", help="eta = 0.2, rho = 1.0 only (CI)")
    a = ap.parse_args()
    print(f"SYSTEM_PARTITION_TYPE = {config.SYSTEM_PARTITION_TYPE}")
    table = table_of((1,) * N, Q)
    rows, c1, c2 = [], True, True
    for eta, rho in CASES:
        if a.quick and (eta, rho) != (0.2, 1.0):
            continue
        tpm = block_tpm(table, K, eta, rho)
        net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(N))
        sub = pyphi.Subsystem(net, (0,) * (N + 1))
        s = new_big_phi.sia(sub)
        ss = new_big_phi.system_intrinsic_information(sub)
        sc = []
        for part in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                      partition_scheme=config.SYSTEM_PARTITION_TYPE):
            e = new_big_phi.evaluate_partition(part, sub, ss)
            sc.append((float(e.normalized_phi), float(e.phi), form(part)))
        rep = form(s.partition)
        pos = [i for i, x in enumerate(sc) if x[2] == rep]
        first_np = next((i for i, x in enumerate(sc) if x[1] <= 0), None)
        mn = min(x[0] for x in sc)
        best = max((x for x in sc if x[0] - mn <= TIE), key=lambda x: x[1])  # PyPhi key: min nphi, then max phi
        bi = sc.index(best)
        rep_n = sc[pos[0]][0] if pos else float("nan")
        c1 &= abs(float(s.phi) - REF[(eta, rho)]) < 5e-7 and len(pos) == 1
        if rho == 0.0:
            c2 &= abs(rep_n - mn) <= TIE
        r = dict(eta=eta, rho=rho, phi_s=float(s.phi), reported=rep, reported_pos=pos[0] if pos else None,
                 reported_nphi=rep_n, first_nonpositive_pos=first_np, n_partitions=len(sc),
                 full_min_nphi=mn, full_min_phi=best[1], full_min_pos=bi, full_min=best[2])
        rows.append(r)
        print(f"eta={eta:.1f} rho={rho:.2f} phi_s={r['phi_s']:.6f} reported_pos={r['reported_pos']} "
              f"first_nonpositive_pos={first_np} reported_nphi={rep_n:.6f} full_min_nphi={mn:.6f} "
              f"full_min_phi={best[1]:.6f} full_min_pos={bi} of {len(sc)}", flush=True)
        print(f"   reported: {rep}\n   full-search min: {best[2]}", flush=True)
    print(f"C1 reported phi reproduces #1368: {'PASS' if c1 else 'FAIL'}")
    if a.quick:
        print("C2 at rho = 0 the reported cut is the full-search minimum: not run (quick)")
    else:
        print(f"C2 at rho = 0 the reported cut is the full-search minimum: {'PASS' if c2 else 'FAIL'}")
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    neg = [r for r in rows if r["phi_s"] < 0]
    h = {
        "H1": all(r["reported_pos"] == r["first_nonpositive_pos"] for r in neg),
        "H2": any(r["full_min_nphi"] < r["reported_nphi"] - TIE for r in neg),
        "H3": all(r["full_min_nphi"] < 0 for r in neg),
    }
    if a.quick:
        print("(quick: one case; hypotheses are scored on the full run)")
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write and not a.quick:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
