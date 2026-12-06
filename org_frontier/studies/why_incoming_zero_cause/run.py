"""Why is the backward-looking score also 0 after the incoming-only cut?

Run from the repo root: python org_frontier/studies/why_incoming_zero_cause/run.py [--quick] [--write]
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
    pack_ev,
    maxdiff,
)

STORED_PHI = -0.16212407515427057
STORED_FWD_CAUSE = 0.7289999999999999
CELLS = [("and", 0.0), ("or", 0.5)]
NEG = ((2, 1), (3, 1), (3, 2))
IDENT = 1e-12
L_INDEX = 4
HYPOTHESES_COMMIT = "a2ab442add63add35f412a16599feecb9a972b37"


def bits_of(i):
    return tuple((i >> k) & 1 for k in range(NN))


def as_vec(arr):
    if arr is None:
        return None
    return np.asarray(arr, dtype=float).reshape(-1)


def analyse_state(pair, variant, e, state):
    tpm, sub = sub_for(pair, variant, e, state)
    found = named_partitions(sub)
    part = found.get(INCOMING)
    if part is None:
        return dict(missing=True, state=list(state), L=int(state[L_INDEX]))
    sysst = new_big_phi.system_intrinsic_information(sub)
    ev = pack_ev(evaluate_partition(part, sub, sysst))
    cutsub = sub.apply_cut(part)
    idx = sub.node_indices
    specified = tuple(sysst.cause.state)
    effect = as_vec(sub.effect_repertoire(idx, idx))
    effect_cut = as_vec(cutsub.effect_repertoire(idx, idx))
    cause = as_vec(sub.cause_repertoire(idx, idx))
    cause_cut = as_vec(cutsub.cause_repertoire(idx, idx))
    fwd = float(sub.forward_cause_probability(idx, idx, state))
    fwd_cut = float(cutsub.forward_cause_probability(idx, idx, state))
    effect_diff = maxdiff(effect, effect_cut)
    cause_diff = maxdiff(cause, cause_cut)
    return dict(
        missing=False,
        state=list(state),
        L=int(state[L_INDEX]),
        specified_cause=list(specified),
        specified_equals_current=specified == tuple(state),
        phi=ev.get("phi"),
        is_zero=ev.get("phi") is not None and abs(float(ev["phi"])) <= IDENT,
        effect_diff=effect_diff,
        effect_identical=effect_diff is not None and effect_diff <= IDENT,
        cause_diff=cause_diff,
        cause_identical=cause_diff is not None and cause_diff <= IDENT,
        fwd_cause=fwd,
        fwd_cause_cut=fwd_cut,
        fwd_cause_identical=abs(fwd - fwd_cut) <= IDENT,
        cause_forward_at_state=(ev.get("cause") or {}).get("forward_at_state"),
        cause_partitioned_at_state=(ev.get("cause") or {}).get("partitioned_at_state"),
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
    on = [r for r in recs if r.get("L") == 1]
    off = [r for r in recs if r.get("L") == 0]
    return dict(
        variant=variant,
        e=e,
        pair=list(pair),
        n_reachable=len(recs),
        n_L1=len(on),
        n_L0=len(off),
        L1_all_specified_eq=bool(on) and all(r.get("specified_equals_current") for r in on),
        L1_all_effect_identical=bool(on) and all(r.get("effect_identical") for r in on),
        L1_all_fwd_identical=bool(on) and all(r.get("fwd_cause_identical") for r in on),
        L1_all_cause_not_identical=bool(on) and all(not r.get("cause_identical") for r in on),
        L0_all_effect_not_identical=bool(off) and all(not r.get("effect_identical") for r in off),
        states=recs,
    )


def brief(rec):
    return (
        f"({rec['pair'][0]},{rec['pair'][1]}) {rec['variant']} e={rec['e']} "
        f"reachable={rec['n_reachable']} L1={rec['n_L1']} L0={rec['n_L0']} "
        f"L1_spec={rec['L1_all_specified_eq']} L1_effect={rec['L1_all_effect_identical']} "
        f"L1_fwd={rec['L1_all_fwd_identical']} L1_cause_differs={rec['L1_all_cause_not_identical']} "
        f"L0_effect_differs={rec['L0_all_effect_not_identical']}"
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
        or not rec.get("is_zero")
        or rec.get("fwd_cause") is None
        or abs(float(rec["fwd_cause"]) - STORED_FWD_CAUSE) > IDENT
    ):
        msg = (
            f"CONTROL failed: sia phi={ctl['phi']} mip={ctl['mip']} "
            f"incoming={rec.get('phi')} fwd_cause={rec.get('fwd_cause')} "
            f"vs stored {STORED_PHI} cut {TWO_WAY} fwd {STORED_FWD_CAUSE}"
        )
        if args.write:
            Path(__file__).with_name("FAILED_CONTROL.md").write_text(msg + "\n")
        raise SystemExit(msg)
    print(
        f"(2,1) and e=0.0 state=00001 full-group phi={ctl['phi']:.6f} mip={ctl['mip']} "
        f"incoming_phi={float(rec['phi']):.6f}",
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
    print("CONTROL ((2,1) and e=0.0 state 00001 sia, MIP, incoming φ=0, fwd cause): PASS")
    h1 = bool(cases) and all(c["L1_all_specified_eq"] for c in cases)
    h2 = bool(cases) and all(c["L1_all_effect_identical"] for c in cases)
    h3 = bool(cases) and all(c["L1_all_fwd_identical"] for c in cases)
    h4 = bool(cases) and all(c["L1_all_cause_not_identical"] for c in cases)
    h5 = bool(cases) and all(c["L0_all_effect_not_identical"] for c in cases)
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5)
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
