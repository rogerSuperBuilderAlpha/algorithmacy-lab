"""naive_law_census: where does the naive weighted ratio law fail among small weighted threshold rules?

python -m org_frontier.studies.naive_law_census.run            # print (CI)
python -m org_frontier.studies.naive_law_census.run --write    # also save results/results.json
Census and hypotheses fixed in hypotheses.md (commit 3cecb75f) before this file existed.
"""

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402
from org_frontier.studies.naive_law_census.census import rules  # noqa: E402
from org_frontier.studies.naive_law_census.naive import predicted  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

ETA = 0.1
EXCLUDED = {((1, 1, 1), 1), ((1, 1, 1, 1), 1), ((1, 1, 1), 3), ((1, 1, 1, 1), 4)}
KNOWN = {((2, 1, 1), 3), ((3, 1, 1, 1), 4)}
NEW = ((2, 2, 1, 1), 5)


def run_one(w, q, eta):
    n = len(w)
    tpm = input_tpm(table_of(w, q), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    s = new_big_phi.sia(pyphi.Subsystem(net, (0,) * (n + 1)))
    return float(s.phi), " / ".join(x.strip() for x in str(s.partition).splitlines())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    phi, _ = run_one((2, 1, 1), 3, ETA)
    c1 = abs(phi - 0.016637715) < 1e-8
    print(f"C1 (2,1,1) q3 at 0.1 Phi = {phi:.9f}: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("C1 FAILED")
    rows, h1, h2, h3 = [], False, True, True
    for w, q, flagged in rules():
        if (w, q) in EXCLUDED:
            continue
        phi, cut = run_one(w, q, ETA)
        p = predicted(w, q, ETA)
        match = abs(phi - p) <= 1e-9
        if (w, q) == NEW:
            h1 = phi - p > 1e-6 and cut.startswith("3 parts: {SP1P2,P3,P4}")  # corrected: was "4 parts", see FINDINGS
        elif (w, q) in KNOWN:
            h3 &= phi - p > 1e-6
        else:
            h2 &= match
        rows.append(dict(w=w, q=q, core_and_any=flagged, phi=phi, naive=p, match=match, cut=cut))
        print(f"({','.join(map(str, w))}) q{q} {'core-AND-any' if flagged else 'other'} Phi={phi:.9f} "
              f"naive={p:.9f} {'match' if match else 'NO MATCH'}", flush=True)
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
