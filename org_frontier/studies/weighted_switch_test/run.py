"""weighted_switch_test: do the all-off switch equation and negative-Phi formula hold for weighted hubs?

python -m org_frontier.studies.weighted_switch_test.run            # print (CI)
python -m org_frontier.studies.weighted_switch_test.run --write    # also save results/results.json
Predictions (formulas.py) and hypotheses fixed in hypotheses.md (commit df889997) before this file existed.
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
from org_frontier.studies.weighted_switch_test.formulas import negative_phi, switch  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

SWITCHERS = (((2, 1, 1), 2), ((2, 1, 1, 1), 2), ((2, 2, 1, 1), 3), ((3, 1, 1, 1), 3))
NON_SWITCHERS = (((2, 1, 1), 3), ((2, 2, 1), 3), ((2, 1, 1, 1), 3), ((3, 1, 1, 1), 4))
NEG = (((2, 1, 1), 2, 0.48), ((2, 1, 1, 1), 2, 0.45), ((2, 2, 1, 1), 3, 0.49))
SCAN = tuple(round(0.30 + 0.01 * i, 2) for i in range(20)) + (0.499,)


def sub_for(w, q, eta):
    n = len(w)
    tpm = input_tpm(table_of(w, q), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    return pyphi.Subsystem(net, (0,) * (n + 1))


def eff_state(w, q, eta):
    return "".join(map(str, new_big_phi.system_intrinsic_information(sub_for(w, q, eta)).effect.state))


def name(w, q):
    return f"({','.join(map(str, w))}) q{q}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    b, c = eff_state((1, 1, 1, 1), 2, 0.451808 - 1e-5), eff_state((1, 1, 1, 1), 2, 0.451808 + 1e-5)
    c1 = b == "00000" and c == "10000"
    print(f"C1 2-of-4 below={b} above={c}: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("C1 FAILED")
    out, h1, h2, h3 = dict(switchers=[], non_switchers=[], negative=[]), True, True, True
    for w, q in SWITCHERS:
        es, n = switch(w, q), len(w)
        sb, sa = eff_state(w, q, es - 1e-5), eff_state(w, q, es + 1e-5)
        ok = sb == "0" * (n + 1) and sa == "1" + "0" * n
        h1 &= ok
        out["switchers"].append(dict(w=w, q=q, predicted=es, below=sb, above=sa))
        print(f"{name(w, q)} predicted switch {es:.6f}: below={sb} above={sa} {'ok' if ok else 'MISS'}", flush=True)
    for w, q in NON_SWITCHERS:
        states = [eff_state(w, q, e) for e in SCAN]
        ok = switch(w, q) is None and all(s == "0" * (len(w) + 1) for s in states)
        h2 &= ok
        out["non_switchers"].append(dict(w=w, q=q, scan=dict(zip(map(str, SCAN), states))))
        print(f"{name(w, q)} scan 0.30-0.499: {'all-off throughout' if ok else 'SWITCH: ' + ' '.join(states)}", flush=True)
    for w, q, e in NEG:
        s = new_big_phi.sia(sub_for(w, q, e))
        phi, p = float(s.phi), negative_phi(w, q, e)
        cut = " / ".join(x.strip() for x in str(s.partition).splitlines())
        ok = abs(phi - p) <= 1e-9 and cut.startswith("2 parts: {S,P1")
        h3 &= ok
        out["negative"].append(dict(w=w, q=q, eta=e, phi=phi, predicted=p, cut=cut))
        print(f"{name(w, q)} eta={e:.2f} Phi={phi:.9f} predicted={p:.9f} {'ok' if ok else 'MISS'}", flush=True)
        print(f"   cut: {cut}", flush=True)
    h = {"H1": h1, "H2": h2, "H3": h3}
    for k_, v in h.items():
        print(f"{k_}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        res = Path(__file__).with_name("results")
        res.mkdir(exist_ok=True)
        (res / "results.json").write_text(json.dumps(
            dict(hypotheses={k_: "SUPPORTED" if v else "REFUTED" for k_, v in h.items()}, **out), indent=2) + "\n")


if __name__ == "__main__":
    main()
