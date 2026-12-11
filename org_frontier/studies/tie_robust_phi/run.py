"""tie_robust_phi: a whole-Phi reporting rule that does not depend on PyPhi's tie-break.

Rule R: score every partition; among partitions whose normalized phi is within 1e-9 of the
minimum, report the smallest raw phi.

python -m org_frontier.studies.tie_robust_phi.run            # print (CI)
python -m org_frontier.studies.tie_robust_phi.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit cface29b) before this file existed.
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

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

TOL = 1e-9
ETAS = (0.1, 0.2)
RHOS = (0.0, 1e-6, 1e-4, 1e-3, 1e-2)
REF = {("pair", 0.1, 0.0): 1.854569, ("pair", 0.2, 0.0): 1.041518, ("pair", 0.1, 1e-3): 0.618258,
       ("OR4", 0.1, None): 2.225483}


def p_obs(x, y, eta, rho):
    """Copied verbatim from quorum_pair_errors/run.py (#1364): P1,P2 share a mixture shock; P3 independent."""
    xp, yp = x & 3, y & 3
    d = (xp ^ yp).bit_count()
    pair = rho * ((eta if yp == xp ^ 3 else 0.0) + ((1 - eta) if yp == xp else 0.0)) \
        + (1 - rho) * eta ** d * (1 - eta) ** (2 - d)
    p3 = eta if ((x >> 2) & 1) != ((y >> 2) & 1) else 1 - eta
    return pair * p3


def pair_tpm(table, eta, rho):
    """Copied verbatim from pair_error_jump/run.py (#1370)."""
    tpm = np.zeros((16, 4))
    for state in range(16):
        x = state >> 1
        p = sum(out * p_obs(x, y, eta, rho) for y, out in enumerate(table))
        tpm[state, 0] = min(1.0, max(0.0, p))
        tpm[state, 1:] = state & 1
    return tpm


def form(p):
    return " / ".join(line.strip() for line in str(p).splitlines())


def analyse(tpm, n):
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    sub = pyphi.Subsystem(net, (0,) * (n + 1))
    s = new_big_phi.sia(sub)
    ss = new_big_phi.system_intrinsic_information(sub)
    sc = []
    for part in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                  partition_scheme=config.SYSTEM_PARTITION_TYPE):
        e = new_big_phi.evaluate_partition(part, sub, ss)
        sc.append((float(e.normalized_phi), float(e.phi), form(part)))
    m = min(x[0] for x in sc)
    near = [x for x in sc if x[0] - m <= TOL]
    r_raw = min(x[1] for x in near)
    two_part = [x for x in sc if x[2].startswith("2 parts")]
    cheapest2 = min(two_part, key=lambda x: (x[0], x[1]))
    return dict(phi=float(s.phi), reported=form(s.partition), phi_R=r_raw, near=len(near),
                n_partitions=len(sc), reported_norm=float(s.normalized_phi),
                cheapest_two_part=cheapest2[2], cheapest_two_part_norm=cheapest2[0],
                cheapest_two_part_raw=cheapest2[1], norm_gap=float(s.normalized_phi) - cheapest2[0])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    print(f"SYSTEM_PARTITION_TYPE = {config.SYSTEM_PARTITION_TYPE}  PRECISION = {config.PRECISION}  TOL = {TOL}")
    rows = []
    for eta in ETAS:
        for rho in RHOS:
            r = dict(case="pair", eta=eta, rho=rho, **analyse(pair_tpm(table_of((1, 1, 1), 1), eta, rho), 3))
            rows.append(r)
            print(f"pair eta={eta} rho={rho:g}: pyphi={r['phi']:.6f} phi_R={r['phi_R']:.6f} near={r['near']} "
                  f"norm_gap(reported - cheapest 2-part)={r['norm_gap']:.3e} reported={r['reported'].split(' / ')[0]}",
                  flush=True)
    r = dict(case="OR4", eta=0.1, rho=None, **analyse(input_tpm(table_of((1,) * 4, 1), 4, 0.1), 4))
    rows.append(r)
    print(f"OR4 eta=0.1: pyphi={r['phi']:.6f} phi_R={r['phi_R']:.6f} near={r['near']} "
          f"pyphi/phi_R={r['phi'] / r['phi_R']:.6f} reported={r['reported'].split(' / ')[0]}", flush=True)
    g = {(x["case"], x["eta"], x["rho"]): x for x in rows}
    c1 = all(abs(g[k]["phi"] - v) < 5e-7 for k, v in REF.items())
    print(f"C1 PyPhi reproduces known values: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    s = {
        "H1": all(g[("pair", e, 0.0)]["phi"] >= 2.9 * g[("pair", e, 1e-6)]["phi"] for e in ETAS),
        "H2": all(abs(g[("pair", e, 0.0)]["phi_R"] / g[("pair", e, 1e-6)]["phi_R"] - 1) <= 1e-3 for e in ETAS),
        "H3": all(abs(x["phi_R"] - x["phi"]) <= 1e-9 for x in rows if x["case"] == "pair" and x["rho"] > 0),
        "H4": abs(g[("OR4", 0.1, None)]["phi_R"] - g[("OR4", 0.1, None)]["phi"] / 4) <= 1e-6,
    }
    for h, v in s.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        p = Path(__file__).with_name("results")
        p.mkdir(exist_ok=True)
        (p / "results.json").write_text(json.dumps(
            dict(tol=TOL, hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in s.items()}, rows=rows),
            indent=2) + "\n")


if __name__ == "__main__":
    main()
