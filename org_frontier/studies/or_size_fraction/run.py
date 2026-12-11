"""or_size_fraction: do OR_n and OR_{n+1} hubs have equal whole Phi at eta = 1/(n + 1)?

python -m org_frontier.studies.or_size_fraction.run            # print (CI; under 1 min)
python -m org_frontier.studies.or_size_fraction.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 4af4049a) before this file existed.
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

CASES = ((2, 1 / 3), (3, 1 / 3), (2, 0.30), (3, 0.30), (2, 0.36), (3, 0.36),
         (3, 0.22), (4, 0.22), (3, 0.28), (4, 0.28), (3, 0.25), (4, 0.25))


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
    a = ap.parse_args()
    phi = {}
    for n, eta in CASES:
        st, v = whole_phi(n, eta)
        phi[(n, eta)] = v
        print(f"OR{n} eta={eta:.4f} state={st} phi_s={v:.6f}", flush=True)
    t = 1 / 3
    c1 = all(abs(phi[(n, 0.25)] - 0.740343) < 5e-7 for n in (3, 4)) and abs(phi[(3, 0.25)] - phi[(4, 0.25)]) <= 1e-9
    print(f"C1 OR3 = OR4 = 0.740343 at eta = 0.25: {'PASS' if c1 else 'FAIL'}")
    if not c1:
        raise SystemExit("C1 FAILED")
    d13 = phi[(2, t)] - phi[(3, t)]
    print(f"OR2 - OR3 at eta = 1/3: {d13:.3e}")
    h = {
        "H1": abs(d13) <= 1e-9,
        "H2": phi[(3, 0.30)] > phi[(2, 0.30)] + 1e-6 and phi[(3, 0.36)] < phi[(2, 0.36)] - 1e-6,
        "H3": phi[(4, 0.22)] > phi[(3, 0.22)] + 1e-6 and phi[(4, 0.28)] < phi[(3, 0.28)] - 1e-6,
    }
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                 phi={f"OR{n} eta={e!r}": v for (n, e), v in phi.items()}), indent=2) + "\n")


if __name__ == "__main__":
    main()
