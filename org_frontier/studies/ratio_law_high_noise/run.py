"""ratio_law_high_noise: does the k-of-n all-off ratio law survive eta in 0.35-0.49?

python -m org_frontier.studies.ratio_law_high_noise.run            # print (CI; slow, about 1 min)
python -m org_frontier.studies.ratio_law_high_noise.run --write    # also save results/results.json
Hypotheses and predictions fixed in hypotheses.md (commit ba29ce92) before this file existed.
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

def form(p):
    return " / ".join(line.strip() for line in str(p).splitlines())


def A(n, k, eta, m):
    t = 0.0
    for a in range(m + 1):
        for b in range(n - m + 1):
            if a + b < k:
                t += (comb(m, a) * (1 - eta) ** a * eta ** (m - a)
                      * comb(n - m, b) * eta ** b * (1 - eta) ** (n - m - b))
    return t


def pred(n, k, eta):
    a0, a1 = A(n, k, eta, 0), A(n, k, eta, 1)
    return a0 * log2(2 * a0 / (a0 + a1)) / sum(comb(n, j) for j in range(k))


HUBS = ((3, 2), (4, 2), (4, 3), (5, 3))
ETAS = (0.35, 0.40, 0.45, 0.49)


def run_one(n, k, eta):
    tpm = input_tpm(table_of((1,) * n, k), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    sub = pyphi.Subsystem(net, (0,) * (n + 1))
    s = new_big_phi.sia(sub)
    ss = new_big_phi.system_intrinsic_information(sub)
    return dict(n=n, k=k, eta=eta, phi=float(s.phi), cause_phi=float(s.cause.phi), effect_phi=float(s.effect.phi),
                cut=form(s.partition), cause_state="".join(map(str, ss.cause.state)),
                effect_state="".join(map(str, ss.effect.state)), predicted=pred(n, k, eta))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    c = run_one(3, 2, 0.30)
    c1 = abs(c["phi"] - 0.032045752) < 1e-8
    print(f"C1 2-of-3 at 0.30 Phi = {c['phi']:.9f}: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("C1 FAILED")
    rows, h1, h2, h3 = [], True, True, True
    for n, k in HUBS:
        for eta in ETAS:
            r = run_one(n, k, eta)
            off = "0" * (n + 1)
            r["law_ok"] = abs(r["phi"] - r["predicted"]) <= 1e-9
            h1 &= r["law_ok"]
            h2 &= r["cause_state"] == off and r["effect_state"] == off
            h3 &= r["phi"] > 0
            rows.append(r)
            print(f"{k}-of-{n} eta={eta:.2f} Phi={r['phi']:.9f} predicted={r['predicted']:.9f} "
                  f"law={'ok' if r['law_ok'] else 'MISS'} cause={r['cause_state']} effect={r['effect_state']} "
                  f"phi_c={r['cause_phi']:.9f} phi_e={r['effect_phi']:.9f}", flush=True)
            print(f"   cut: {r['cut']}", flush=True)
    h = {"H1": h1, "H2": h2, "H3": h3}
    for k_, v in h.items():
        print(f"{k_}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(
            dict(hypotheses={k_: "SUPPORTED" if v else "REFUTED" for k_, v in h.items()}, rows=rows), indent=2) + "\n")


if __name__ == "__main__":
    main()
