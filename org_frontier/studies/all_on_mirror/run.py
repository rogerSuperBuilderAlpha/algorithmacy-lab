"""all_on_mirror: does the all-on state of k-of-n mirror the all-off state of (n-k+1)-of-n?

python -m org_frontier.studies.all_on_mirror.run            # print (CI)
python -m org_frontier.studies.all_on_mirror.run --write    # also save results/results.json
Hypotheses fixed in hypotheses.md (commit 2160196d) before this file existed.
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

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

VALUES = ((4, 3, 0.30, 0.027344339), (6, 4, 0.10, 0.001941128), (4, 3, 0.47, -0.064486657), (5, 4, 0.45, -0.094822606))
SWITCH = ((4, 3, 0.451808), (5, 4, 0.416773), (6, 4, 0.467229))
NONE = ((4, 2), (5, 2))
SCAN = tuple(round(0.30 + 0.01 * i, 2) for i in range(20)) + (0.499,)


def sub_for(n, k, eta, state):
    tpm = input_tpm(table_of((1,) * n, k), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    return pyphi.Subsystem(net, state)


def phi(n, k, eta, on):
    return float(new_big_phi.sia(sub_for(n, k, eta, ((1,) if on else (0,)) * (n + 1))).phi)


def eff(n, k, eta):
    return "".join(map(str, new_big_phi.system_intrinsic_information(sub_for(n, k, eta, (1,) * (n + 1))).effect.state))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    c = phi(4, 2, 0.30, False)
    c1 = abs(c - 0.027344339) < 1e-8
    print(f"C1 2-of-4 all-off at 0.30 Phi = {c:.9f}: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("C1 FAILED")
    out, h1, h2, h3 = dict(values=[], switches=[], none=[]), True, True, True
    for n, k, e, p in VALUES:
        v = phi(n, k, e, True)
        ok = abs(v - p) <= 1e-9
        h1 &= ok
        out["values"].append(dict(n=n, k=k, eta=e, phi=v, predicted=p))
        print(f"{k}-of-{n} all-on eta={e:.2f} Phi={v:.9f} predicted={p:.9f} {'ok' if ok else 'MISS'}", flush=True)
    for n, k, es in SWITCH:
        b, c_ = eff(n, k, es - 1e-5), eff(n, k, es + 1e-5)
        ok = b == "1" * (n + 1) and c_ == "0" + "1" * n
        h2 &= ok
        out["switches"].append(dict(n=n, k=k, eta=es, below=b, above=c_))
        print(f"{k}-of-{n} all-on switch {es:.6f}: below={b} above={c_} {'ok' if ok else 'MISS'}", flush=True)
    for n, k in NONE:
        st = [eff(n, k, e) for e in SCAN]
        ok = all(s == "1" * (n + 1) for s in st)
        h3 &= ok
        out["none"].append(dict(n=n, k=k, scan=dict(zip(map(str, SCAN), st))))
        print(f"{k}-of-{n} all-on scan 0.30-0.499: {'all-on throughout' if ok else 'SWITCH: ' + ' '.join(st)}", flush=True)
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
