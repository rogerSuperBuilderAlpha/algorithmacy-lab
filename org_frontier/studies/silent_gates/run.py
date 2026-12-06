"""Which wirings of an always-off unit lower φ? Follow-up to silent_unit (its backlog item 4).

Run from the repo root: python org_frontier/studies/silent_gates/run.py [--quick] [--write]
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

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1, table_of  # noqa: E402
from org_frontier.studies.silent_unit import run as su  # noqa: E402

GATES = {
    "OR": lambda learner, z: learner | z,
    "ANDNOT": lambda learner, z: learner & (1 - z),
    "XOR": lambda learner, z: learner ^ z,
    "IGNORE": lambda learner, z: learner,
}
STATE6, SUB = (0, 0, 0, 0, 1, 0), (0, 1, 2)


def tpm_with_gate(f):
    """Six units S,P1,P2,P3,L,Z. P' = S AND f(L, Z); Z always 0; everything else as in noisy_readers ("and", (2,1), r = 0.1)."""
    qc, qt = su.PAIR
    tables = {0: table_of((1, 1, 1), qc), 1: table_of((1, 1, 1), qt)}
    tpm = np.zeros((64, 6))
    for state in range(64):
        s, learner, z = state & 1, (state >> 4) & 1, (state >> 5) & 1
        actual = (state >> 1) & 0b111
        for observed, output in enumerate(tables[learner]):
            d = (actual ^ observed).bit_count()
            tpm[state, 0] += output * su.R ** d * (1 - su.R) ** (su.N - d)
        tpm[state, 1:4] = s * f(learner, z)
        tpm[state, 4] = float(learner or (s == 1 and actual == 0b111))
    return tpm


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    ctl = su.compute()
    for k, want in su.EXPECT.items():
        print(f"control {k}: {ctl[k]:.7f} vs {want}: {'PASS' if abs(ctl[k] - want) <= 1e-6 else 'FAIL'}", flush=True)
    failed = [k for k, want in su.EXPECT.items() if abs(ctl[k] - want) > 1e-6]
    out = Path(__file__).with_name("results")
    if failed:
        if args.write:
            out.mkdir(exist_ok=True)
            (out / "results.json").write_text(json.dumps(dict(pyphi_version=version("pyphi"), stopped="control failed",
                                                              control=ctl, failed=failed), indent=1) + "\n")
        raise SystemExit(f"STOP: control failed {failed}; nothing scored (as pre-registered)")
    if args.quick:  # CI: the controls plus the XOR gate (narrower than the full run)
        x = su.phi(tpm_with_gate(GATES["XOR"]), su.LABELS6, STATE6, SUB)
        print(f"REF {ctl['REF']:.7f} WIRE {ctl['WIRE']:.7f} XOR {x:.7f}")
        return
    v = {name: su.phi(tpm_with_gate(f), su.LABELS6, STATE6, SUB) for name, f in GATES.items()}
    for k, x in v.items():
        print(k, f"{x:.7f}", flush=True)
    ref, wire = ctl["REF"], ctl["WIRE"]
    scores = {
        "H1": abs(v["OR"] - ref) <= 1e-6 and abs(v["IGNORE"] - ref) <= 1e-6,
        "H2": abs(v["XOR"] - wire) <= 1e-9,
        "H3": v["ANDNOT"] < ref - 1e-6,
        "H4": abs(v["ANDNOT"] - v["XOR"]) > 1e-6,
        "H5": v["XOR"] < v["ANDNOT"] < ref,
    }
    for h, ok in scores.items():
        print(f"{h}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), control=ctl, gates=v,
            hypotheses={h: "SUPPORTED" if ok else "REFUTED" for h, ok in scores.items()}), indent=1) + "\n")


if __name__ == "__main__":
    main()
