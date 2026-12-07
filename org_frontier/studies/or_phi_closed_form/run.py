"""or_phi_closed_form: test a closed form for the all-off Phi of symmetric OR hubs on both sides of eta*.

python -m org_frontier.studies.or_phi_closed_form.run            # print (CI)
python -m org_frontier.studies.or_phi_closed_form.run --write    # also save results/results.json
Hypotheses and predictions fixed in hypotheses.md (commit a044d1c4) before this file existed.
"""

import argparse
import json
import os
from math import log2
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

BELOW = ((2, 0.05), (2, 0.15), (3, 0.05), (3, 0.15), (3, 0.27), (4, 0.12), (4, 0.27), (5, 1 / 6), (5, 0.25))
ABOVE = ((2, 0.43), (3, 0.42), (4, 0.37), (5, 0.35))


def f_below(n, eta):
    return n * (1 - eta) ** n * (1 + log2(1 - eta))


def f_above(n, eta):
    q = 1 - (1 - eta) ** n
    return q * log2(q / (1 - 2 ** -n))


def net_of(n, eta):
    tpm = input_tpm(table_of((1,) * n, 1), n, eta)
    return tpm, pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))


def off_phi(n, eta):
    return float(new_big_phi.sia(pyphi.Subsystem(net_of(n, eta)[1], (0,) * (n + 1))).phi)


def whole(n, eta):
    tpm, net = net_of(n, eta)
    best = None
    for idx in reachable_states(tpm, n + 1):
        st = tuple((idx >> i) & 1 for i in range(n + 1))
        v = float(new_big_phi.sia(pyphi.Subsystem(net, st)).phi)
        best = v if best is None else max(best, v)
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    c = off_phi(5, 0.1)
    c1 = abs(c - 2.503668) < 5e-7
    print(f"C1 OR5 all-off at 0.1 = {c:.6f} (#1375 2.503668): {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("C1 FAILED")
    rows, h1, h2, h3 = [], True, True, True
    for n, eta in BELOW:
        p, f = off_phi(n, eta), f_below(n, eta)
        w = whole(n, eta)
        h1 &= abs(p - f) <= 1e-9
        h3 &= abs(p - w) <= 1e-9
        rows.append(dict(n=n, eta=eta, branch="below", pyphi=p, formula=f, whole=w))
        print(f"OR{n} eta={eta:.4f} below pyphi={p:.9f} formula={f:.9f} diff={p - f:.1e} whole={w:.9f}", flush=True)
    for n, eta in ABOVE:
        p, f = off_phi(n, eta), f_above(n, eta)
        h2 &= abs(p - f) <= 1e-9
        rows.append(dict(n=n, eta=eta, branch="above", pyphi=p, formula=f))
        print(f"OR{n} eta={eta:.4f} above pyphi={p:.9f} formula={f:.9f} diff={p - f:.1e}", flush=True)
    h = {"H1": h1, "H2": h2, "H3": h3}
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
