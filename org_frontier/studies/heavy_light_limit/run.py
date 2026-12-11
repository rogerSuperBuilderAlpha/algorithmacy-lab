"""heavy_light_limit: the (1, 2, 1) quota-2 hub as light P1 and heavy P2 approach fully shared mistakes.

python -m org_frontier.studies.heavy_light_limit.run            # print (CI; about 1 min)
python -m org_frontier.studies.heavy_light_limit.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 85de3d52) before this file existed.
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

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

W, Q = (1, 2, 1), 2
GRID_A = (0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 0.99, 0.999, 1.0)
GRID_B = (0.05, 0.1, 0.2, 0.3)
REF = {0.5: 0.011722, 0.75: 0.023508, 1.0: 0.000000}  # heavy_light_pair_errors (#1377), eta = 0.2
SINGLE = "2 parts: {SP1P2,P3}"
THREE = "3 parts: {P1,SP2,P3}"
NEAR = 1e-12


def p_obs(x, y, eta, rho):
    """Copied verbatim from quorum_pair_errors/run.py (#1364): P1,P2 share a mixture shock; P3 independent."""
    xp, yp = x & 3, y & 3
    d = (xp ^ yp).bit_count()
    pair = rho * ((eta if yp == xp ^ 3 else 0.0) + ((1 - eta) if yp == xp else 0.0)) \
        + (1 - rho) * eta ** d * (1 - eta) ** (2 - d)
    p3 = eta if ((x >> 2) & 1) != ((y >> 2) & 1) else 1 - eta
    return pair * p3


def pair_tpm(table, eta, rho):
    tpm = np.zeros((16, 4))
    for state in range(16):
        x = state >> 1
        p = sum(out * p_obs(x, y, eta, rho) for y, out in enumerate(table))
        tpm[state, 0] = min(1.0, max(0.0, p))  # clip float round-off (sums of 8 terms can exceed 1 by ~1e-16)
        tpm[state, 1:] = state & 1
    return tpm


def analyse(eta, rho, labels, core=False):
    tpm = pair_tpm(table_of(W, Q), eta, rho)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels)
    best = None
    for idx in reachable_states(tpm, 4):
        st = tuple((idx >> i) & 1 for i in range(4))
        sub = pyphi.Subsystem(net, st)
        s = new_big_phi.sia(sub)
        if best is None or float(s.phi) > float(best[1].phi):
            best = (st, s, sub)
    st, s, sub = best
    if float(s.phi) <= 1e-9:
        st = (0, 0, 0, 0)
    ss = new_big_phi.system_intrinsic_information(sub)
    sc = []
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                  partition_scheme=config.SYSTEM_PARTITION_TYPE):
        e = new_big_phi.evaluate_partition(part, sub, ss)
        sc.append((float(e.normalized_phi), float(e.phi), str(part).splitlines()[0].strip()))
    mn = min(x[0] for x in sc)
    near = [x[2] for x in sc if x[0] - mn <= NEAR]
    r = dict(eta=eta, rho=rho, state="".join(map(str, st)), phi_s=float(s.phi),
             mip=str(s.partition).splitlines()[0].strip() if float(s.phi) > 1e-9 else "none (phi = 0)",
             near=near)
    if core:
        mc = new_big_phi.maximal_complex(net, st)
        r["core"] = "+".join(labels[i] for i in mc.node_indices) if float(mc.phi) > 1e-9 else "none"
        r["core_phi"] = float(mc.phi)
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    labels = labels_for(3)
    ga = [analyse(0.2, rho, labels) for rho in GRID_A]
    for r in ga:
        print(f"A eta=0.2 rho={r['rho']:g} state={r['state']} phi_s={r['phi_s']:.6f} mip={r['mip']}", flush=True)
    gb = [analyse(eta, 1.0, labels, core=True) for eta in GRID_B]
    for r in gb:
        print(f"B eta={r['eta']:g} rho=1 state={r['state']} phi_s={r['phi_s']:.6f} core={r['core']} "
              f"core_phi={r['core_phi']:.6f}", flush=True)
    by = {r["rho"]: r for r in ga}
    c1 = all(abs(by[k]["phi_s"] - v) < 5e-7 for k, v in REF.items())
    print(f"C1 reproduces #1377: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    seq = [r for r in ga if r["rho"] <= 0.999]
    first3 = next((i for i, r in enumerate(seq) if r["mip"] == THREE), None)
    h3 = (first3 is not None and 0.50 < seq[first3]["rho"] <= 0.75
          and all(r["mip"] == SINGLE for r in seq[:first3]) and all(r["mip"] == THREE for r in seq[first3:]))
    print(f"switch rho* = {seq[first3]['rho'] if first3 is not None else 'none'}")
    h = {
        "H1": all(abs(r["phi_s"]) <= 1e-9 for r in gb),
        "H2": by[0.999]["phi_s"] < 1e-3,
        "H3": h3,
        "H4": all("P1" not in r["core"] for r in gb),
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, grid_a=ga, grid_b=gb),
            indent=2) + "\n")


if __name__ == "__main__":
    main()
