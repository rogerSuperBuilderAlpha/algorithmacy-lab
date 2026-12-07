"""majority_closed_form: does the OR-hub effect-side closed form carry over to k-of-n hubs?

python -m org_frontier.studies.majority_closed_form.run            # print (CI)
python -m org_frontier.studies.majority_closed_form.run --write    # also save results/results.json
Hypotheses and predictions fixed in hypotheses.md (commit e93cb0da) before this file existed.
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

CASES = [(n, k, e) for n, k in ((3, 2), (4, 2), (4, 3)) for e in (0.1, 0.2)]


def form(p):
    return " / ".join(line.strip() for line in str(p).splitlines())


def predicted(n, k, eta):
    off = sum(comb(n, j) * eta ** j * (1 - eta) ** (n - j) for j in range(k))
    c = sum(comb(n, j) for j in range(k)) / 2 ** n
    return off * log2(off / (c / 2)), off * log2(off / c)


def sub_of(n, k, eta):
    tpm = input_tpm(table_of((1,) * n, k), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    return pyphi.Subsystem(net, (0,) * (n + 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    c = float(new_big_phi.sia(sub_of(3, 1, 0.15)).phi)
    c1 = abs(c - 1.410402078) < 1e-8
    print(f"C1 OR3 all-off at 0.15 = {c:.9f}: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("C1 FAILED")
    rows, h1, h2, h3 = [], True, True, True
    for n, k, eta in CASES:
        sub = sub_of(n, k, eta)
        ss = new_big_phi.system_intrinsic_information(sub)
        s = new_big_phi.sia(sub)
        ii_pred, F = predicted(n, k, eta)
        est, ii = "".join(map(str, ss.effect.state)), float(ss.effect.intrinsic_information)
        phi, part = float(s.phi), form(s.partition)
        hub_alone = part.startswith("2 parts: {S," + "".join(f"P{i}" for i in range(1, n + 1)) + "}")
        h1 &= est == "0" * (n + 1) and abs(ii - ii_pred) <= 1e-9
        h2 &= phi < 0.5 * F
        h3 &= not hub_alone
        rows.append(dict(n=n, k=k, eta=eta, effect_state=est, ii_e=ii, ii_pred=ii_pred, phi=phi, F=F, cut=part))
        print(f"{k}-of-{n} eta={eta:.1f} effect={est} II_e={ii:.9f} pred={ii_pred:.9f} phi={phi:.9f} F={F:.9f}",
              flush=True)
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
