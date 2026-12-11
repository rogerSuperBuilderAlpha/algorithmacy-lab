"""or_size_crossing: is eta = 0.2 a crossing point for 4- vs 5-party symmetric OR hubs?

python -m org_frontier.studies.or_size_crossing.run            # print, all cases (several minutes)
python -m org_frontier.studies.or_size_crossing.run --write    # also save results/results.json
python -m org_frontier.studies.or_size_crossing.run --quick    # n = 3 and 4 only (CI)
Hypotheses fixed in hypotheses.md (commit 909a88dc) before this file existed.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NS = (3, 4, 5)
ETAS = (0.15, 0.2, 0.25)
REF = {(3, 0.2): 1.041518, (4, 0.2): 1.110953, (5, 0.2): 1.110953}  # #1371 and #1375


def whole_phi(n, eta):
    tpm = input_tpm(table_of((1,) * n, 1), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    best = None
    for idx in reachable_states(tpm, n + 1):
        st = tuple((idx >> i) & 1 for i in range(n + 1))
        s = new_big_phi.sia(pyphi.Subsystem(net, st))
        if best is None or float(s.phi) > best[1]:
            best = ("".join(map(str, st)), float(s.phi))
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quick", action="store_true", help="n = 3 and 4 only (CI)")
    a = ap.parse_args()
    phi = {}
    for n in NS:
        if a.quick and n == 5:
            continue
        for eta in ETAS:
            st, v = whole_phi(n, eta)
            phi[(n, eta)] = v
            print(f"OR{n} eta={eta:.2f} state={st} phi_s={v:.6f}", flush=True)
    c1 = all(abs(phi[k] - v) < 5e-7 for k, v in REF.items() if k in phi)
    print(f"C1 eta=0.2 reproduces #1371/#1375: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    if a.quick:
        print("(quick: n = 3 and 4 only; H1 and H2 need n = 5 and are scored on the full run)")
        h = {"H3": all(phi[(4, e)] > phi[(3, e)] for e in (0.15, 0.25))}
    else:
        h = {
            "H1": phi[(5, 0.15)] > phi[(4, 0.15)] + 1e-6,
            "H2": phi[(5, 0.25)] < phi[(4, 0.25)] - 1e-6,
            "H3": all(phi[(4, e)] > phi[(3, e)] for e in (0.15, 0.25)),
        }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write and not a.quick:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                 phi={f"OR{n} eta={e}": v for (n, e), v in phi.items()}), indent=2) + "\n")


if __name__ == "__main__":
    main()
