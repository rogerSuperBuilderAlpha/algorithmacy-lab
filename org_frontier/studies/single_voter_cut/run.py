"""single_voter_cut: closed form for the effect side of the single-party cut in k-of-n hubs; which side sets Phi?

python -m org_frontier.studies.single_voter_cut.run            # print (CI)
python -m org_frontier.studies.single_voter_cut.run --write    # also save results/results.json
Hypotheses and predictions fixed in hypotheses.md (commit 59690033) before this file existed.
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

CASES = ((3, 2, 0.1), (3, 2, 0.2), (4, 2, 0.1), (4, 2, 0.2), (4, 3, 0.1), (4, 3, 0.2),
         (5, 2, 0.15), (5, 3, 0.15), (5, 4, 0.15))


def form(p):
    return " / ".join(line.strip() for line in str(p).splitlines())


def A(n, k, eta, m):
    """P(fewer than k observed yeses | m parties actually on)."""
    t = 0.0
    for a in range(m + 1):
        for b in range(n - m + 1):
            if a + b < k:
                t += (comb(m, a) * (1 - eta) ** a * eta ** (m - a)
                      * comb(n - m, b) * eta ** b * (1 - eta) ** (n - m - b))
    return t


def phi_e_pred(n, k, eta):
    a0, a1 = A(n, k, eta, 0), A(n, k, eta, 1)
    return a0 * log2(2 * a0 / (a0 + a1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    rows, h1, h2, h3, c1 = [], True, True, True, None
    for n, k, eta in CASES:
        tpm = input_tpm(table_of((1,) * n, k), n, eta)
        net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
        s = new_big_phi.sia(pyphi.Subsystem(net, (0,) * (n + 1)))
        phi, pc, pe, part = float(s.phi), float(s.cause.phi), float(s.effect.phi), form(s.partition)
        pred = phi_e_pred(n, k, eta)
        single = part.startswith("2 parts: {P1,S" + "".join(f"P{i}" for i in range(2, n + 1)) + "}")
        if (n, k, eta) == (3, 2, 0.1):
            c1 = abs(phi - 0.026980609) < 1e-8
            print(f"C1 2-of-3 at 0.1 Phi = {phi:.9f}: {'PASS' if c1 else 'FAIL'}", flush=True)
            if not c1:
                raise SystemExit("C1 FAILED")
        h1 &= abs(pe - pred) <= 1e-9
        h2 &= abs(phi - pc) <= 1e-12 and pc < pe
        if n == 5:
            h3 &= single
        rows.append(dict(n=n, k=k, eta=eta, phi=phi, cause_phi=pc, effect_phi=pe, effect_pred=pred, cut=part))
        print(f"{k}-of-{n} eta={eta:.2f} Phi={phi:.9f} cause={pc:.9f} effect={pe:.9f} pred={pred:.9f}", flush=True)
        print(f"   cut: {part}", flush=True)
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
