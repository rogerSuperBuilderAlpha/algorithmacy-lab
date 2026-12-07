"""heavy_light_switch_bisect: bisect the two MIP switches #1378 saw in the (1, 2, 1) quota-2 hub.

python -m org_frontier.studies.heavy_light_switch_bisect.run            # print (CI)
python -m org_frontier.studies.heavy_light_switch_bisect.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 105407c9) before this file existed.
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
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

W, Q = (1, 2, 1), 2
THREE = "3 parts: {P1,SP2,P3}"
REF = {0.60: 0.009348, 0.65: 0.019516, 0.80: 0.025524, 0.85: 0.010435}  # heavy_light_limit (#1378), eta = 0.2
STEPS = 6
GRID_ETA01 = tuple(round(0.50 + 0.05 * i, 2) for i in range(10))


def p_obs(x, y, eta, rho):
    """Copied verbatim from heavy_light_limit/run.py (#1378): P1,P2 share a mixture shock; P3 independent."""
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
        tpm[state, 0] = min(1.0, max(0.0, p))
        tpm[state, 1:] = state & 1
    return tpm


def analyse(eta, rho, labels):
    tpm = pair_tpm(table_of(W, Q), eta, rho)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels)
    best = None
    for idx in reachable_states(tpm, 4):
        st = tuple((idx >> i) & 1 for i in range(4))
        s = new_big_phi.sia(pyphi.Subsystem(net, st))
        if best is None or float(s.phi) > float(best[1].phi):
            best = (st, s)
    st, s = best
    phi = float(s.phi)
    mip = str(s.partition).splitlines()[0].strip() if phi > 1e-9 else "none (phi = 0)"
    r = dict(eta=eta, rho=rho, state="".join(map(str, st)), phi_s=phi, mip=mip)
    print(f"eta={eta:g} rho={rho:.6f} state={r['state']} phi_s={phi:.6f} mip={mip}", flush=True)
    return r


def bisect(lo, hi, labels, three_on_right):
    a, b = analyse(0.2, lo, labels), analyse(0.2, hi, labels)
    for _ in range(STEPS):
        m = analyse(0.2, (a["rho"] + b["rho"]) / 2, labels)
        if (m["mip"] == THREE) == three_on_right:
            b = m
        else:
            a = m
    return a, b


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    labels = labels_for(3)
    lo_a, lo_b = bisect(0.60, 0.65, labels, three_on_right=True)
    up_a, up_b = bisect(0.80, 0.85, labels, three_on_right=False)
    # the bracket ends move during bisection, so C1 recomputes the four #1378 points
    c1 = all(abs(analyse(0.2, k, labels)["phi_s"] - v) < 5e-7 for k, v in REF.items())
    print(f"C1 reproduces #1378: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    print(f"lower switch in ({lo_a['rho']:.6f}, {lo_b['rho']:.6f}): "
          f"{lo_a['state']} {lo_a['phi_s']:.6f} -> {lo_b['state']} {lo_b['phi_s']:.6f}")
    print(f"upper switch in ({up_a['rho']:.6f}, {up_b['rho']:.6f}): "
          f"{up_a['state']} {up_a['phi_s']:.6f} -> {up_b['state']} {up_b['phi_s']:.6f}")
    g = [analyse(0.1, rho, labels) for rho in GRID_ETA01]
    h = {
        "H1": lo_a["state"] == "0000" and lo_b["state"] == "1000",
        "H2": abs(lo_b["phi_s"] - lo_a["phi_s"]) > 0.005,
        "H3": abs(up_b["phi_s"] - up_a["phi_s"]) < 0.001 and up_a["state"] == "1000" == up_b["state"],
        "H4": any(r["mip"] == THREE for r in g),
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            lower=[lo_a, lo_b], upper=[up_a, up_b], grid_eta_0_1=g), indent=2) + "\n")


if __name__ == "__main__":
    main()
