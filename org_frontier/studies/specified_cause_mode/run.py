"""Is the specified cause state just the most likely previous state?

Run from the repo root: python org_frontier/studies/specified_cause_mode/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md.
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from pyphi import new_big_phi  # noqa: E402
from pyphi.new_big_phi import evaluate_partition  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.noisy_readers.run import NN  # noqa: E402
from org_frontier.studies.quota_equality_cause.run import sub_for  # noqa: E402
from org_frontier.studies.why_the_cuts_tie.run import (  # noqa: E402
    INCOMING,
    TWO_WAY,
    cut_of,
    named_partitions,
    maxdiff,
)

STORED_PHI = -0.16212407515427057
CELLS = [("and", 0.0), ("or", 0.5)]
NEG = ((2, 1), (3, 1), (3, 2))
IDENT = 1e-12
L_INDEX = 4
UNIFORM = 1.0 / 32.0
HYPOTHESES_COMMIT = "1e4bcfb443af627abac927f47cf96d4282d4859b"


def bits_of(i):
    return tuple((i >> k) & 1 for k in range(NN))


def as_vec(arr):
    return np.asarray(arr, dtype=float).reshape(-1)


def state_from_flat(i):
    # C-order flatten of shape (2,2,2,2,2) over (S,P1,P2,P3,L)
    # index = 16*S + 8*P1 + 4*P2 + 2*P3 + L
    return tuple((i >> k) & 1 for k in (4, 3, 2, 1, 0))


def maximizers(vec):
    v = as_vec(vec)
    m = float(np.max(v))
    idx = [int(i) for i, x in enumerate(v) if abs(float(x) - m) <= IDENT]
    states = [list(state_from_flat(i)) for i in idx]
    return dict(mass=m, n=len(states), states=states, unique=len(states) == 1)


def analyse_state(pair, variant, e, state):
    tpm, sub = sub_for(pair, variant, e, state)
    found = named_partitions(sub)
    part = found.get(INCOMING)
    phi = None
    if part is not None:
        sysst = new_big_phi.system_intrinsic_information(sub)
        phi = float(evaluate_partition(part, sub, sysst).phi)
    else:
        sysst = new_big_phi.system_intrinsic_information(sub)
    specified = list(sysst.cause.state)
    cause = as_vec(sub.cause_repertoire(sub.node_indices, sub.node_indices))
    unc = as_vec(sub.unconstrained_cause_repertoire(sub.node_indices))
    mx = maximizers(cause)
    uniform = maxdiff(unc, np.full(unc.size, UNIFORM)) is not None and maxdiff(unc, np.full(unc.size, UNIFORM)) <= IDENT
    mode = mx["states"][0] if mx["unique"] else None
    return dict(
        state=list(state),
        L=int(state[L_INDEX]),
        specified_cause=specified,
        incoming_phi=phi,
        maximizer_mass=mx["mass"],
        n_maximizers=mx["n"],
        maximizers=mx["states"],
        unique_maximizer=mx["unique"],
        mode=mode,
        specified_equals_mode=mx["unique"] and mode == specified,
        unconstrained_uniform=uniform,
        unconstrained_diff_from_uniform=maxdiff(unc, np.full(unc.size, UNIFORM)),
    )


def control():
    tpm, sub = sub_for((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    sia = new_big_phi.sia(sub)
    mip = cut_of(sia.partition) if sia.partition is not None else None
    rec = analyse_state((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    return dict(phi=float(sia.phi), mip=mip, rec=rec)


def analyse(pair, variant, e):
    tpm, _ = sub_for(pair, variant, e, (0, 0, 0, 0, 1))
    reach = sorted(reachable_states(tpm, NN))
    recs = [analyse_state(pair, variant, e, bits_of(i)) for i in reach]
    on = [r for r in recs if r["L"] == 1]
    off = [r for r in recs if r["L"] == 0]
    return dict(
        variant=variant,
        e=e,
        pair=list(pair),
        n_reachable=len(recs),
        n_L1=len(on),
        n_L0=len(off),
        all_uniform=all(r["unconstrained_uniform"] for r in recs),
        L1_all_specified_eq_mode=bool(on) and all(r["specified_equals_mode"] for r in on),
        L0_all_specified_eq_mode=bool(off) and all(r["specified_equals_mode"] for r in off),
        all_unique=all(r["unique_maximizer"] for r in recs),
        states=recs,
    )


def brief(rec):
    return (
        f"({rec['pair'][0]},{rec['pair'][1]}) {rec['variant']} e={rec['e']} "
        f"reachable={rec['n_reachable']} L1={rec['n_L1']} L0={rec['n_L0']} "
        f"uniform={rec['all_uniform']} L1_mode={rec['L1_all_specified_eq_mode']} "
        f"L0_mode={rec['L0_all_specified_eq_mode']} unique={rec['all_unique']}"
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    ctl = control()
    rec = ctl.get("rec") or {}
    if (
        abs(ctl["phi"] - STORED_PHI) > 1e-9
        or ctl.get("mip") != TWO_WAY
        or rec.get("incoming_phi") is None
        or abs(float(rec["incoming_phi"])) > IDENT
        or rec.get("specified_cause") != [0, 0, 0, 0, 1]
        or not rec.get("unique_maximizer")
        or rec.get("mode") != [0, 0, 0, 0, 1]
    ):
        msg = (
            f"CONTROL failed: sia phi={ctl['phi']} mip={ctl['mip']} "
            f"incoming={rec.get('incoming_phi')} specified={rec.get('specified_cause')} "
            f"mode={rec.get('mode')} unique={rec.get('unique_maximizer')} "
            f"vs stored {STORED_PHI} cut {TWO_WAY}"
        )
        if args.write:
            Path(__file__).with_name("FAILED_CONTROL.md").write_text(msg + "\n")
        raise SystemExit(msg)
    print(
        f"(2,1) and e=0.0 state=00001 full-group phi={ctl['phi']:.6f} mip={ctl['mip']} "
        f"incoming_phi={float(rec['incoming_phi']):.6f}",
        flush=True,
    )
    if args.quick:
        return
    cases = []
    for v, e in CELLS:
        for p in NEG:
            row = analyse(p, v, e)
            cases.append(row)
            print(brief(row), flush=True)
    print("CONTROL ((2,1) and e=0.0 sia, MIP, incoming φ=0, specified=mode=00001): PASS")
    h1 = bool(cases) and all(c["all_uniform"] for c in cases)
    h2 = bool(cases) and all(c["L1_all_specified_eq_mode"] for c in cases)
    h3 = bool(cases) and all(c["L0_all_specified_eq_mode"] for c in cases)
    h4 = bool(cases) and all(c["all_unique"] for c in cases)
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4)
    for h, s in scores.items():
        print(f"{h}: {'SUPPORTED' if s else 'REFUTED'}")
    if args.write:
        o = Path(__file__).with_name("results")
        o.mkdir(exist_ok=True)
        payload = dict(
            pyphi_version=version("pyphi"),
            hypotheses_commit=HYPOTHESES_COMMIT,
            hypotheses={h: ("SUPPORTED" if s else "REFUTED") for h, s in scores.items()},
            cases=cases,
        )
        (o / "results.json").write_text(json.dumps(payload, indent=1) + "\n")


if __name__ == "__main__":
    main()
