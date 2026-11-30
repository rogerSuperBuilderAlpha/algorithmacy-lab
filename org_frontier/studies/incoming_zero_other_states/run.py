"""Does the incoming-only cut score 0 at every state where the learner is on?

Run from the repo root: python org_frontier/studies/incoming_zero_other_states/run.py [--quick] [--write]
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
)

STORED_PHI = -0.16212407515427057
CELLS = [("and", 0.0), ("or", 0.5)]
NEG = ((2, 1), (3, 1), (3, 2))
IDENT = 1e-12
L_INDEX = 4


def bits_of(i):
    return tuple((i >> k) & 1 for k in range(NN))


def incoming_at(pair, variant, e, state):
    tpm, sub = sub_for(pair, variant, e, state)
    found = named_partitions(sub)
    part = found.get(INCOMING)
    if part is None:
        return dict(missing=True, state=list(state))
    sysst = new_big_phi.system_intrinsic_information(sub)
    rec = pack_ev(evaluate_partition(part, sub, sysst))
    rec["missing"] = False
    rec["state"] = list(state)
    rec["L"] = int(state[L_INDEX])
    c, ev = rec.get("cause") or {}, rec.get("effect") or {}
    rec["cause_fwd_eq_part"] = (
        c.get("forward_at_state") is not None
        and c.get("partitioned_at_state") is not None
        and abs(c["forward_at_state"] - c["partitioned_at_state"]) <= IDENT
    )
    rec["effect_fwd_eq_part"] = (
        ev.get("forward_at_state") is not None
        and ev.get("partitioned_at_state") is not None
        and abs(ev["forward_at_state"] - ev["partitioned_at_state"]) <= IDENT
    )
    rec["is_zero"] = rec.get("phi") is not None and abs(float(rec["phi"])) <= IDENT
    return rec


def control():
    tpm, sub = sub_for((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    sia = new_big_phi.sia(sub)
    mip = cut_of(sia.partition) if sia.partition is not None else None
    inc = incoming_at((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    return dict(phi=float(sia.phi), mip=mip, incoming=inc)


def analyse(pair, variant, e):
    # Reachability does not depend on the current state argument of sub_for,
    # but sub_for still needs one; use 00001, then convert reachable indices.
    tpm, _ = sub_for(pair, variant, e, (0, 0, 0, 0, 1))
    reach = sorted(reachable_states(tpm, NN))
    states = [bits_of(i) for i in reach]
    recs = [incoming_at(pair, variant, e, st) for st in states]
    on = [r for r in recs if r.get("L") == 1]
    off = [r for r in recs if r.get("L") == 0]
    return dict(
        variant=variant,
        e=e,
        pair=list(pair),
        n_reachable=len(recs),
        n_L1=len(on),
        n_L0=len(off),
        L1_all_zero=bool(on) and all(r.get("is_zero") for r in on),
        L1_all_fwd_eq=bool(on) and all(r.get("cause_fwd_eq_part") and r.get("effect_fwd_eq_part") for r in on),
        L0_all_zero=bool(off) and all(r.get("is_zero") for r in off),
        L0_n_nonzero=sum(1 for r in off if not r.get("is_zero")),
        states=recs,
    )


def brief(rec):
    return (
        f"({rec['pair'][0]},{rec['pair'][1]}) {rec['variant']} e={rec['e']} "
        f"reachable={rec['n_reachable']} L1={rec['n_L1']} L0={rec['n_L0']} "
        f"L1_all_zero={rec['L1_all_zero']} L1_fwd_eq={rec['L1_all_fwd_eq']} "
        f"L0_all_zero={rec['L0_all_zero']} L0_n_nonzero={rec['L0_n_nonzero']}"
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    ctl = control()
    inc = ctl.get("incoming") or {}
    if (
        abs(ctl["phi"] - STORED_PHI) > 1e-9
        or ctl.get("mip") != TWO_WAY
        or not inc.get("is_zero")
    ):
        msg = (
            f"CONTROL failed: sia phi={ctl['phi']} mip={ctl['mip']} "
            f"incoming={inc.get('phi')} vs stored {STORED_PHI} cut {TWO_WAY}"
        )
        if args.write:
            Path(__file__).with_name("FAILED_CONTROL.md").write_text(msg + "\n")
        raise SystemExit(msg)
    print(
        f"(2,1) and e=0.0 state=00001 full-group phi={ctl['phi']:.6f} mip={ctl['mip']} "
        f"incoming_phi={float(inc['phi']):.6f}",
        flush=True,
    )
    if args.quick:
        return
    cases = []
    for v, e in CELLS:
        for p in NEG:
            rec = analyse(p, v, e)
            cases.append(rec)
            print(brief(rec), flush=True)
    print("CONTROL ((2,1) and e=0.0 state 00001 sia, MIP, and incoming φ=0): PASS")
    h1 = bool(cases) and all(c["L1_all_zero"] for c in cases)
    h2 = bool(cases) and all(c["L1_all_fwd_eq"] for c in cases)
    h3 = bool(cases) and any(c["L0_n_nonzero"] > 0 for c in cases)
    scores = dict(H1=h1, H2=h2, H3=h3)
    for h, s in scores.items():
        print(f"{h}: {'SUPPORTED' if s else 'REFUTED'}")
    if args.write:
        o = Path(__file__).with_name("results")
        o.mkdir(exist_ok=True)
        payload = dict(
            pyphi_version=version("pyphi"),
            hypotheses_commit="ee8bad20d878c4a41c27fca9d9244eab430a5b87",
            hypotheses={h: ("SUPPORTED" if s else "REFUTED") for h, s in scores.items()},
            cases=cases,
        )
        (o / "results.json").write_text(json.dumps(payload, indent=1) + "\n")


if __name__ == "__main__":
    main()
