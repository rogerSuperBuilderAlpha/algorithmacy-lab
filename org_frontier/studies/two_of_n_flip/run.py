"""two_of_n_flip: locate where 2-of-n hubs switch their all-off effect state, and check Phi there.

python -m org_frontier.studies.two_of_n_flip.run            # print (CI; slow)
python -m org_frontier.studies.two_of_n_flip.run --write    # also save results/results.json
Hypotheses and predictions fixed in hypotheses.md (commit 6bce6c10) before this file existed.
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


HUBS = ((4, 2), (5, 2), (6, 2))
ETAS = tuple(round(0.30 + 0.01 * i, 2) for i in range(20))


def sub_for(n, k, eta):
    tpm = input_tpm(table_of((1,) * n, k), n, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    return pyphi.Subsystem(net, (0,) * (n + 1))


def effect_state(n, k, eta):
    return "".join(map(str, new_big_phi.system_intrinsic_information(sub_for(n, k, eta)).effect.state))


def full(n, k, eta):
    sub = sub_for(n, k, eta)
    s = new_big_phi.sia(sub)
    ss = new_big_phi.system_intrinsic_information(sub)
    return dict(eta=eta, phi=float(s.phi), cut=form(s.partition), predicted=pred(n, k, eta),
                cause_state="".join(map(str, ss.cause.state)), effect_state="".join(map(str, ss.effect.state)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    c = full(4, 2, 0.45)
    c1 = c["effect_state"] == "00000" and abs(c["phi"] - 0.006051024) < 1e-8
    print(f"C1 2-of-4 at 0.45 effect={c['effect_state']} Phi = {c['phi']:.9f}: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("C1 FAILED")
    out, switch = {}, {}
    for n, k in HUBS:
        off = "0" * (n + 1)
        states = [effect_state(n, k, e) for e in ETAS]
        changes = [i for i in range(1, len(ETAS)) if states[i] != states[i - 1]]
        print(f"{k}-of-{n} scan: " + " ".join(f"{e:.2f}:{s}" for e, s in zip(ETAS, states)), flush=True)
        rec = dict(n=n, k=k, scan=dict(zip(map(str, ETAS), states)), changes=len(changes))
        if changes and states[0] == off:
            lo, hi = ETAS[changes[0] - 1], ETAS[changes[0]]
            while hi - lo > 1e-6:
                mid = (lo + hi) / 2
                if effect_state(n, k, mid) == off:
                    lo = mid
                else:
                    hi = mid
            es = (lo + hi) / 2
            below, above = full(n, k, es - 1e-4), full(n, k, es + 1e-4)
            rec.update(switch=es, below=below, above=above)
            switch[(n, k)] = es
            print(f"{k}-of-{n} switch at eta = {es:.6f} (to {states[changes[0]]}); changes in scan: {len(changes)}", flush=True)
            for tag, r in (("below", below), ("above", above)):
                print(f"   {tag} eta={r['eta']:.6f} Phi={r['phi']:.9f} predicted={r['predicted']:.9f} "
                      f"cause={r['cause_state']} effect={r['effect_state']}", flush=True)
                print(f"      cut: {r['cut']}", flush=True)
        else:
            print(f"{k}-of-{n}: no switch from all-off in scan", flush=True)
        out[f"{k}-of-{n}"] = rec
    r4 = out["2-of-4"]
    h1 = (r4["changes"] == 1 and "switch" in r4 and 0.45 < r4["switch"] <= 0.49 and r4["above"]["phi"] < 0)
    h2 = (5, 2) in switch
    h3 = (6, 2) in switch and (5, 2) in switch and switch[(6, 2)] < switch[(5, 2)]
    h4 = bool(switch) and all(abs(out[f"{k}-of-{n}"]["below"]["phi"] - out[f"{k}-of-{n}"]["below"]["predicted"]) <= 1e-9
                              for n, k in switch)
    h = {"H1": h1, "H2": h2, "H3": h3, "H4": h4}
    for k_, v in h.items():
        print(f"{k_}: {'SUPPORTED' if v else 'REFUTED'}")
    if a.write:
        res = Path(__file__).with_name("results")
        res.mkdir(exist_ok=True)
        (res / "results.json").write_text(json.dumps(
            dict(hypotheses={k_: "SUPPORTED" if v else "REFUTED" for k_, v in h.items()}, hubs=out), indent=2) + "\n")


if __name__ == "__main__":
    main()
