"""Parties that read the learner through different amounts of noise (quota pair (2,1), r = 0.1).

Run from the repo root: python org_frontier/studies/party_flips/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. If a control fails the run stops without scoring.
"""
import argparse
import json
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, table_of  # noqa: E402
from org_frontier.studies.noisy_readers import run as base  # noqa: E402

N, NN, PAIR, R = 3, 5, (2, 1), 0.1
VECTORS = [(0.1, 0.1, 0.1), (0.3, 0.3, 0.3), (0.5, 0.5, 0.5), (0.3, 0.1, 0.1), (0.1, 0.1, 0.3),
           (0.5, 0.1, 0.1), (0.3, 0.0, 0.0), (0.1, 0.2, 0.3)]
WANT = {"and": 0.0104311, "or": 0.0227622}


def tpm_for(variant, es):
    qc, qt = PAIR
    tables = {0: table_of((1, 1, 1), qc), 1: table_of((1, 1, 1), qt)}
    tpm = np.zeros((2 ** NN, NN))
    for state in range(len(tpm)):
        s, learner = state & 1, (state >> 4) & 1
        actual = (state >> 1) & 0b111
        for observed, output in enumerate(tables[learner]):
            d = (actual ^ observed).bit_count()
            tpm[state, 0] += output * R ** d * (1 - R) ** (N - d)
        for i, e in enumerate(es):
            seen = (1 - e) if learner else e
            tpm[state, 1 + i] = (s * seen) if variant == "and" else (s + (1 - s) * seen)
        tpm[state, 4] = float(learner or (s == 1 and actual == 0b111))
    return tpm


def whole_phi(job):
    variant, es = job
    tpm = tpm_for(variant, es)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=base.LABELS)
    best = 0.0
    for index in reachable_states(tpm, NN):
        state = tuple((index >> i) & 1 for i in range(NN))
        best = max(best, float(new_big_phi.sia(pyphi.Subsystem(net, state, range(NN))).phi))
    return best


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    ctl = {v: whole_phi((v, (0.1, 0.1, 0.1))) for v in ("and", "or")}
    for v, w in WANT.items():
        print(f"control {v}: {ctl[v]:.7f} vs {w}: {'PASS' if abs(ctl[v] - w) <= 1e-6 else 'FAIL'}", flush=True)
    failed = [v for v, w in WANT.items() if abs(ctl[v] - w) > 1e-6]
    out = Path(__file__).with_name("results")
    if failed:
        if args.write:
            out.mkdir(exist_ok=True)
            (out / "results.json").write_text(json.dumps(dict(pyphi_version=version("pyphi"), stopped="control failed",
                                                              control=ctl, failed=failed), indent=1) + "\n")
        raise SystemExit(f"STOP: control failed {failed}; nothing scored (as pre-registered)")
    if args.quick:  # CI: the two controls only (narrower than the full run)
        print(f"and {ctl['and']:.7f} or {ctl['or']:.7f}")
        return
    from multiprocessing import Pool
    jobs = [(v, es) for v in ("and", "or") for es in VECTORS]
    with Pool(3) as pool:
        vals = pool.map(whole_phi, jobs)
    w = {(v, es): x for (v, es), x in zip(jobs, vals)}
    for (v, es), x in w.items():
        print(f"{v:<3} e={es} whole={x:.9f}", flush=True)

    def U(v, e):
        return w[(v, (e, e, e))]

    def between(x, a, b):
        lo, hi = min(a, b), max(a, b)
        return lo + 1e-9 < x < hi - 1e-9

    scores = {
        "H1": all(abs(w[(v, (0.3, 0.1, 0.1))] - w[(v, (0.1, 0.1, 0.3))]) <= 1e-9 for v in ("and", "or")),
        "H2": between(w[("or", (0.3, 0.1, 0.1))], U("or", 0.3), U("or", 0.1)),
        "H3": between(w[("or", (0.5, 0.1, 0.1))], U("or", 0.5), U("or", 0.1)),
        "H4": U("and", 0.1) + 1e-9 < w[("and", (0.3, 0.1, 0.1))] < U("and", 0.3) - 1e-9,
        "H5": U("and", 0.1) + 1e-9 < w[("and", (0.5, 0.1, 0.1))] < U("and", 0.5) - 1e-9,
        "H6": w[("and", (0.3, 0.0, 0.0))] < U("and", 0.3) - 1e-9,
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), control=ctl,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()},
            whole_phi=[dict(variant=v, e=list(es), whole_phi=x) for (v, es), x in w.items()]), indent=1) + "\n")


if __name__ == "__main__":
    main()
