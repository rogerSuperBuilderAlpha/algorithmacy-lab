"""correlated_errors_n4: #1361's shared reading errors on four- and five-party equal-weight quorum hubs.

python -m org_frontier.studies.correlated_errors_n4.run            # print (CI; n = 3 and 4 only)
python -m org_frontier.studies.correlated_errors_n4.run --full     # also the n = 5 case
python -m org_frontier.studies.correlated_errors_n4.run --full --write
Hypotheses fixed in hypotheses.md (commit 2d7c573e) before this file existed.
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

ETA = 0.2
RHOS = (0.0, 0.5, 1.0)


def correlated_tpm(table, n, eta, rho):
    """Copied verbatim from quorum_correlated_errors/run.py (#1361)."""
    tpm = np.zeros((2 ** (n + 1), n + 1))
    full = (1 << n) - 1
    for state in range(len(tpm)):
        actual = state >> 1
        p = 0.0
        for observed, output in enumerate(table):
            d = (actual ^ observed).bit_count()
            indep = eta ** d * (1 - eta) ** (n - d)
            shared = (eta if observed == actual ^ full else 0.0) + ((1 - eta) if observed == actual else 0.0)
            p += output * (rho * shared + (1 - rho) * indep)
        tpm[state, 0] = p
        tpm[state, 1:] = state & 1
    return tpm


def whole_phi(n, q, rho):
    tpm = correlated_tpm(table_of((1,) * n, q), n, ETA, rho)
    tpm[:, 0] = np.clip(tpm[:, 0], 0.0, 1.0)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    best, bst, bmip = 0.0, None, "none (phi = 0)"
    for idx in reachable_states(tpm, n + 1):
        st = tuple((idx >> i) & 1 for i in range(n + 1))
        s = new_big_phi.sia(pyphi.Subsystem(net, st))
        if bst is None or float(s.phi) > best:
            best, bst = float(s.phi), st
            bmip = str(s.partition).splitlines()[0].strip() if best > 1e-9 else "none (phi = 0)"
    r = dict(n=n, quota=q, rho=rho, phi_s=best, state="".join(map(str, bst)), mip=bmip)
    print(f"n={n} q={q} rho={rho:g} phi_s={best:.6f} state={r['state']} mip={bmip}", flush=True)
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    c = [whole_phi(3, 2, 0.0), whole_phi(3, 2, 1.0)]
    c1 = abs(c[0]["phi_s"] - 0.036624) < 5e-7 and abs(c[1]["phi_s"]) < 5e-7
    print(f"C1 reproduces #1361: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    rows = [whole_phi(4, q, rho) for q in (2, 3) for rho in RHOS]
    by = {(r["quota"], r["rho"]): r["phi_s"] for r in rows}
    h = {
        "H1": all(abs(by[(2, x)] - by[(3, x)]) < 1e-6 for x in RHOS),
        "H2": by[(2, 1.0)] > 1e-6 and by[(3, 1.0)] > 1e-6,
        "H3": by[(2, 0.0)] > by[(2, 0.5)] > by[(2, 1.0)],
    }
    five = None
    if args.full:
        five = whole_phi(5, 3, 1.0)
        h["H4"] = five["phi_s"] <= 1e-9
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            controls=c, n4=rows, n5=five), indent=2) + "\n")


if __name__ == "__main__":
    main()
