"""negative_phi_formula: test Phi = (1 - A0) log2((1 - A0) / (1 - Abar)) above the k-of-n switch point.

python -m org_frontier.studies.negative_phi_formula.run            # print (CI)
python -m org_frontier.studies.negative_phi_formula.run --write    # also save results/results.json
Derivation, predictions and hypotheses fixed in hypotheses.md (commit f8356c75) before this file existed.
"""

import argparse
import json
import os
from math import comb, log2
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

CASES = ((4, 2, 0.47), (5, 2, 0.45), (5, 2, 0.48), (6, 2, 0.42), (6, 3, 0.48))


def A(n, k, eta, m):
    return sum(comb(m, a) * (1 - eta) ** a * eta ** (m - a) * comb(n - m, b) * eta ** b * (1 - eta) ** (n - m - b)
               for a in range(m + 1) for b in range(n - m + 1) if a + b < k)


def pred(n, k, eta):
    a0 = A(n, k, eta, 0)
    abar = sum(comb(n, m) * A(n, k, eta, m) for m in range(n + 1)) / 2 ** n
    return (1 - a0) * log2((1 - a0) / (1 - abar))


def run_one(n, k, eta):
    tpm = input_tpm(table_of((1,) * n, k), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    sub = pyphi.Subsystem(net, (0,) * (n + 1))
    s = new_big_phi.sia(sub)
    ss = new_big_phi.system_intrinsic_information(sub)
    return dict(n=n, k=k, eta=eta, phi=float(s.phi), effect_phi=float(s.effect.phi), cause_phi=float(s.cause.phi),
                cut=" / ".join(x.strip() for x in str(s.partition).splitlines()),
                cause_state="".join(map(str, ss.cause.state)), effect_state="".join(map(str, ss.effect.state)),
                predicted=pred(n, k, eta))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    c = run_one(4, 2, 0.49)
    c1 = abs(c["phi"] - (-0.021611355)) < 1e-8
    print(f"C1 2-of-4 at 0.49 Phi = {c['phi']:.9f}: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("C1 FAILED")
    rows, h1, h2, h3 = [], True, True, True
    for n, k, eta in CASES:
        r = run_one(n, k, eta)
        off, on = "0" * (n + 1), "1" + "0" * n
        h1 &= abs(r["phi"] - r["predicted"]) <= 1e-9
        h2 &= r["cut"].startswith("2 parts: {S,P1") and abs(r["phi"] - r["effect_phi"]) <= 1e-12
        h3 &= r["effect_state"] == on and r["cause_state"] == off
        rows.append(r)
        print(f"{k}-of-{n} eta={eta:.2f} Phi={r['phi']:.9f} predicted={r['predicted']:.9f} "
              f"phi_e={r['effect_phi']:.9f} phi_c={r['cause_phi']:.9f} cause={r['cause_state']} effect={r['effect_state']}",
              flush=True)
        print(f"   cut: {r['cut']}", flush=True)
    h = {"H1": h1, "H2": h2, "H3": h3}
    for k_, v in h.items():
        print(f"{k_}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        res = Path(__file__).with_name("results")
        res.mkdir(exist_ok=True)
        (res / "results.json").write_text(json.dumps(
            dict(hypotheses={k_: "SUPPORTED" if v else "REFUTED" for k_, v in h.items()}, rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
