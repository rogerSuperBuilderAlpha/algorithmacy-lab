"""switch_point_formula: test a derived formula for where k-of-n hubs switch their all-off effect state.

python -m org_frontier.studies.switch_point_formula.run            # print (CI)
python -m org_frontier.studies.switch_point_formula.run --write    # also save results/results.json
Derivation, predictions and hypotheses fixed in hypotheses.md (commit 7b00f37e) before this file existed.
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

SWITCHERS = ((7, 2), (6, 3), (7, 3))
NON_SWITCHERS = ((3, 2), (4, 3), (5, 3), (6, 4), (7, 4))
SCAN = tuple(round(0.30 + 0.01 * i, 2) for i in range(20)) + (0.499,)


def A(n, k, eta, m):
    return sum(comb(m, a) * (1 - eta) ** a * eta ** (m - a) * comb(n - m, b) * eta ** b * (1 - eta) ** (n - m - b)
               for a in range(m + 1) for b in range(n - m + 1) if a + b < k)


def ii_pair(n, k, eta):
    a0 = A(n, k, eta, 0)
    abar = sum(comb(n, m) * A(n, k, eta, m) for m in range(n + 1)) / 2 ** n
    return a0 * log2(2 * a0 / abar), (1 - a0) * log2(2 * (1 - a0) / (1 - abar))


def predicted_switch(n, k):
    f = lambda e: ii_pair(n, k, e)[0] - ii_pair(n, k, e)[1]  # noqa: E731
    lo, hi = 0.01, 0.4999
    if f(lo) * f(hi) > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def sub_for(n, k, eta):
    tpm = input_tpm(table_of((1,) * n, k), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    return pyphi.Subsystem(net, (0,) * (n + 1))


def eff(n, k, eta):
    e = new_big_phi.system_intrinsic_information(sub_for(n, k, eta)).effect
    return "".join(map(str, e.state)), float(e.intrinsic_information)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    s4 = predicted_switch(4, 2)
    lo, hi = eff(4, 2, s4 - 1e-5)[0], eff(4, 2, s4 + 1e-5)[0]
    c1 = lo == "00000" and hi == "10000"
    print(f"C1 2-of-4 switch {s4:.6f}: below={lo} above={hi}: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("C1 FAILED")
    out, h1, h2, h3 = dict(switchers=[], non_switchers=[]), True, True, True
    for n, k in SWITCHERS:
        es = predicted_switch(n, k)
        (sb, iib), (sa, _) = eff(n, k, es - 1e-5), eff(n, k, es + 1e-5)
        off, on = "0" * (n + 1), "1" + "0" * n
        f_ii = ii_pair(n, k, es - 1e-5)[0]
        ok1, ok3 = sb == off and sa == on, abs(iib - f_ii) <= 1e-9
        h1 &= ok1
        h3 &= ok3
        out["switchers"].append(dict(n=n, k=k, predicted=es, below=sb, above=sa, ii_pyphi=iib, ii_formula=f_ii))
        print(f"{k}-of-{n} predicted switch {es:.6f}: below={sb} above={sa} {'ok' if ok1 else 'MISS'}; "
              f"ii_e PyPhi={iib:.12f} formula={f_ii:.12f} {'ok' if ok3 else 'MISS'}", flush=True)
    for n, k in NON_SWITCHERS:
        states = [eff(n, k, e)[0] for e in SCAN]
        ok = predicted_switch(n, k) is None and all(s == "0" * (n + 1) for s in states)
        h2 &= ok
        out["non_switchers"].append(dict(n=n, k=k, scan=dict(zip(map(str, SCAN), states))))
        print(f"{k}-of-{n} scan 0.30-0.499: {'all-off throughout' if ok else 'SWITCH: ' + ' '.join(states)}", flush=True)
    es = predicted_switch(6, 3)
    phis = []
    for e in (es - 1e-4, es + 1e-4):
        s = new_big_phi.sia(sub_for(6, 3, e))
        phis.append(float(s.phi))
        print(f"3-of-6 eta={e:.6f} Phi={float(s.phi):.9f}", flush=True)
        print(f"   cut: {' / '.join(x.strip() for x in str(s.partition).splitlines())}", flush=True)
    h4 = phis[0] > 0 > phis[1]
    out["phi_3of6"] = phis
    h = {"H1": h1, "H2": h2, "H3": h3, "H4": h4}
    for k_, v in h.items():
        print(f"{k_}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        res = Path(__file__).with_name("results")
        res.mkdir(exist_ok=True)
        (res / "results.json").write_text(json.dumps(
            dict(hypotheses={k_: "SUPPORTED" if v else "REFUTED" for k_, v in h.items()}, **out), indent=2) + "\n")


if __name__ == "__main__":
    main()
