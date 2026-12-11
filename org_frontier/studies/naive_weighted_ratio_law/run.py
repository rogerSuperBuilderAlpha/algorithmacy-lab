"""weighted_ratio_law: does min_i A0 log2(2A0/(A0+A1_i))/N give the all-off Phi of weighted hubs?

python -m org_frontier.studies.naive_weighted_ratio_law.run            # print (CI)
python -m org_frontier.studies.naive_weighted_ratio_law.run --write    # also save results/results.json
Predictions (formulas.py) and hypotheses fixed in hypotheses.md (commit e156453e) before this file existed.
"""

import argparse
import json
import os
import re
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402
from org_frontier.studies.naive_weighted_ratio_law.formulas import CASES, predicted  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False


def run_one(w, q, eta):
    n = len(w)
    tpm = input_tpm(table_of(w, q), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    s = new_big_phi.sia(pyphi.Subsystem(net, (0,) * (n + 1)))
    return float(s.phi), float(s.cause.phi), float(s.effect.phi), " / ".join(x.strip() for x in str(s.partition).splitlines())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    phi = run_one((2, 2, 1), 3, 0.1)[0]
    c1 = abs(phi - 0.026980609) < 1e-8
    print(f"C1 (2,2,1) q3 at 0.1 Phi = {phi:.9f}: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("C1 FAILED")
    rows, h1, h2, h3 = [], True, True, True
    for w, q, e in CASES:
        phi, pc, pe, cut = run_one(w, q, e)
        p = predicted(w, q, e)
        # Single-voter cuts print either as "{P2,SP1P3}" or as "{SP1P2,P3}" (correction, see FINDINGS).
        m = re.match(r"2 parts: \{P(\d+),S", cut) or re.match(r"2 parts: \{S[P\d]*,P(\d+)\}", cut)
        light = bool(m) and w[int(m.group(1)) - 1] == 1
        print(f"   single light-voter cut: {'yes' if light else 'no'}", flush=True)
        ok1, ok3 = abs(phi - p) <= 1e-9, abs(phi - pc) <= 1e-12
        h1 &= ok1
        h2 &= light
        h3 &= ok3
        rows.append(dict(w=w, q=q, eta=e, phi=phi, predicted=p, cause_phi=pc, effect_phi=pe, cut=cut))
        print(f"({','.join(map(str, w))}) q{q} eta={e:.1f} Phi={phi:.9f} predicted={p:.9f} "
              f"{'ok' if ok1 else 'MISS'} phi_c={pc:.9f} phi_e={pe:.9f}", flush=True)
        print(f"   cut: {cut}", flush=True)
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
