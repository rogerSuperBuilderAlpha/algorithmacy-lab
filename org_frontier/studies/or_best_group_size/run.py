"""or_best_group_size: at input noise eta, which OR-hub group size (2..5 parties) has the most Phi?

python -m org_frontier.studies.or_best_group_size.run            # print (CI)
python -m org_frontier.studies.or_best_group_size.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit a286b71c) before this file existed.
"""

import argparse
import json
import math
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

ETAS = (0.18, 0.23, 0.29, 0.40)
SIZES = (2, 3, 4, 5)
EPS = 1e-6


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
    c = {n: whole_phi(n, 0.25)[1] for n in (3, 4)}
    c1 = all(abs(v - 0.740343) < 5e-7 for v in c.values())
    print(f"C1 OR3 = OR4 = 0.740343 at eta = 0.25: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("C1 FAILED")
    phi, states = {}, {}
    for eta in ETAS:
        for n in SIZES:
            st, v = whole_phi(n, eta)
            phi[(n, eta)], states[(n, eta)] = v, st
            print(f"OR{n} eta={eta:.2f} state={st} phi_s={v:.6f}", flush=True)
    h1 = h2 = True
    best = {}
    for eta in ETAS:
        pred = math.floor(1 / eta)
        vals = [phi[(n, eta)] for n in SIZES]
        top = max(SIZES, key=lambda n: phi[(n, eta)])
        best[eta] = phi[(top, eta)]
        margin = min(phi[(top, eta)] - phi[(n, eta)] for n in SIZES if n != top)
        print(f"eta={eta:.2f} best_n={top} predicted={pred} margin={margin:.6f}", flush=True)
        h1 &= top == pred and margin > EPS
        k = SIZES.index(pred) if pred in SIZES else -1
        h2 &= k >= 0 and all(vals[i + 1] - vals[i] > EPS for i in range(k)) and all(
            vals[i] - vals[i + 1] > EPS for i in range(k, len(vals) - 1))
    h3 = all(best[ETAS[i]] > best[ETAS[i + 1]] + EPS for i in range(len(ETAS) - 1))
    h = {"H1": h1, "H2": h2, "H3": h3}
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                 control={f"OR{n} eta=0.25": v for n, v in c.items()},
                 phi={f"OR{n} eta={e!r}": dict(state=states[(n, e)], phi=v) for (n, e), v in phi.items()}),
            indent=2) + "\n")


if __name__ == "__main__":
    main()
