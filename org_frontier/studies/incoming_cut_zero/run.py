"""Why does cutting only the links into the learner score exactly 0?

Run from the repo root: python org_frontier/studies/incoming_cut_zero/run.py [--quick] [--write]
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

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.noisy_readers.run import NN  # noqa: E402
from org_frontier.studies.quota_equality_cause.run import sub_for  # noqa: E402
from org_frontier.studies.why_the_cuts_tie.run import (  # noqa: E402
    INCOMING,
    OUTGOING,
    TWO_WAY,
    cut_of,
    maxdiff,
    named_partitions,
    pack_ev,
)

STORED_PHI = -0.16212407515427057
CELLS = [("and", 0.0, (0, 0, 0, 0, 1)), ("or", 0.5, (0, 0, 0, 0, 1))]
NEG = ((2, 1), (3, 1), (3, 2))
IDENT = 1e-12
L_INDEX = 4  # LABELS = (S, P1, P2, P3, L)


def l_next_probs(tpm):
    """P(L_{t+1}=1 | state) for all 32 states, split by current L."""
    tpm = np.asarray(tpm, dtype=float)
    if tpm.shape != (32, 5):
        raise SystemExit(f"expected state-by-node TPM of shape (32, 5), got {tpm.shape}")
    on, off = [], []
    for i in range(32):
        bits = tuple((i >> k) & 1 for k in range(5))
        rec = dict(state=list(bits), p_L=float(tpm[i, L_INDEX]))
        (on if bits[L_INDEX] == 1 else off).append(rec)
    return on, off


def group_range(recs):
    ps = [r["p_L"] for r in recs]
    return dict(
        n=len(ps),
        min=float(min(ps)),
        max=float(max(ps)),
        range=float(max(ps) - min(ps)),
        constant=bool((max(ps) - min(ps)) <= IDENT),
        values=ps,
    )


def vecs_equal(part, side):
    a = (part.get(side) or {}).get("forward")
    b = (part.get(side) or {}).get("partitioned")
    d = maxdiff(a, b)
    return dict(diff=d, equal=(d is not None and d <= IDENT))


def control():
    tpm, sub = sub_for((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    sia = new_big_phi.sia(sub)
    mip = cut_of(sia.partition) if sia.partition is not None else None
    found = named_partitions(sub)
    sysst = new_big_phi.system_intrinsic_information(sub)
    inc_part = found.get(INCOMING)
    if inc_part is None:
        ev = None
    else:
        ev = pack_ev(evaluate_partition(inc_part, sub, sysst))
    return dict(phi=float(sia.phi), mip=mip, incoming=ev)


def analyse(pair, variant, e, state):
    tpm, sub = sub_for(pair, variant, e, state)
    found = named_partitions(sub)
    sysst = new_big_phi.system_intrinsic_information(sub)
    parts = {}
    for name, cut in (("incoming", INCOMING), ("outgoing", OUTGOING)):
        part = found.get(cut)
        if part is None:
            parts[name] = dict(missing=True, cut=cut)
            continue
        rec = pack_ev(evaluate_partition(part, sub, sysst))
        rec["cut"] = cut
        rec["missing"] = False
        rec["cause_vec"] = vecs_equal(rec, "cause")
        rec["effect_vec"] = vecs_equal(rec, "effect")
        parts[name] = rec
    on, off = l_next_probs(tpm)
    return dict(
        variant=variant,
        e=e,
        state=list(state),
        pair=list(pair),
        parts=parts,
        L_on=group_range(on),
        L_off=group_range(off),
        L_on_states=on,
        L_off_states=off,
    )


def brief(rec):
    inc, og = rec["parts"]["incoming"], rec["parts"]["outgoing"]
    return (
        f"({rec['pair'][0]},{rec['pair'][1]}) {rec['variant']} e={rec['e']} "
        f"state={''.join(map(str, rec['state']))} "
        f"incoming_phi={inc.get('phi')} outgoing_phi={og.get('phi')} "
        f"inc_cause_eq={inc.get('cause_vec', {}).get('equal')} "
        f"inc_effect_eq={inc.get('effect_vec', {}).get('equal')} "
        f"og_cause_eq={og.get('cause_vec', {}).get('equal')} "
        f"og_effect_eq={og.get('effect_vec', {}).get('equal')} "
        f"L_on_constant={rec['L_on']['constant']} L_on_range={rec['L_on']['range']} "
        f"L_off_constant={rec['L_off']['constant']} L_off_range={rec['L_off']['range']}"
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
    inc_ok = False
    if inc.get("phi") is not None:
        c, e = inc.get("cause") or {}, inc.get("effect") or {}
        inc_ok = (
            abs(float(inc["phi"])) <= IDENT
            and c.get("forward_at_state") is not None
            and e.get("forward_at_state") is not None
            and c.get("partitioned_at_state") is not None
            and e.get("partitioned_at_state") is not None
            and abs(c["forward_at_state"] - c["partitioned_at_state"]) <= IDENT
            and abs(e["forward_at_state"] - e["partitioned_at_state"]) <= IDENT
        )
    if (
        abs(ctl["phi"] - STORED_PHI) > 1e-9
        or ctl.get("mip") != TWO_WAY
        or not inc_ok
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
        f"incoming_phi={inc['phi']:.6f}",
        flush=True,
    )
    if args.quick:
        return
    cases = []
    for v, e, st in CELLS:
        for p in NEG:
            rec = analyse(p, v, e, st)
            cases.append(rec)
            print(brief(rec), flush=True)
    print("CONTROL ((2,1) and e=0.0 state 00001 sia, MIP, and incoming φ=0): PASS")
    h1 = bool(cases) and all(
        c["parts"]["incoming"].get("cause_vec", {}).get("equal")
        and c["parts"]["incoming"].get("effect_vec", {}).get("equal")
        for c in cases
    )
    h2 = bool(cases) and all(
        c["parts"]["outgoing"].get("cause_vec", {}).get("diff") is not None
        and c["parts"]["outgoing"]["cause_vec"]["diff"] > IDENT
        and c["parts"]["outgoing"].get("effect_vec", {}).get("diff") is not None
        and c["parts"]["outgoing"]["effect_vec"]["diff"] > IDENT
        for c in cases
    )
    h3 = bool(cases) and all(c["L_on"]["constant"] for c in cases)
    h4 = bool(cases) and all(not c["L_off"]["constant"] for c in cases)
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4)
    for h, s in scores.items():
        print(f"{h}: {'SUPPORTED' if s else 'REFUTED'}")
    if args.write:
        o = Path(__file__).with_name("results")
        o.mkdir(exist_ok=True)
        payload = dict(
            pyphi_version=version("pyphi"),
            hypotheses_commit="a433e46e334b01e0658eb9b1d0625b109ad8a6f2",
            hypotheses={h: ("SUPPORTED" if s else "REFUTED") for h, s in scores.items()},
            cases=cases,
        )
        (o / "results.json").write_text(json.dumps(payload, indent=1) + "\n")


if __name__ == "__main__":
    main()
