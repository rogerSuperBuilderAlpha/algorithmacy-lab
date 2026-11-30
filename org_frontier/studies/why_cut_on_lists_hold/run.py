"""Why is the previous-state list unchanged at some on-states after the incoming-only cut?

Run from the repo root: python org_frontier/studies/why_cut_on_lists_hold/run.py [--quick] [--write]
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
STORED_L0_PHI = 0.011352526476231807
CELLS = [("and", 0.0), ("or", 0.5)]
PAIRS = ((2, 1), (3, 1), (3, 2))
IDENT = 1e-12
L_INDEX = 4
HYPOTHESES_COMMIT = "db961a8e14498f4381c9de2e0c4c0a6029b95346"


def bits_of(i):
    return tuple((i >> k) & 1 for k in range(NN))


def as_vec(arr):
    return np.asarray(arr, dtype=float).reshape(-1)


def l1_mass(vec):
    v = as_vec(vec)
    return float(v[1::2].sum())


def incoming_phi(pair, variant, e, state):
    _, sub = sub_for(pair, variant, e, state)
    found = named_partitions(sub)
    part = found.get(INCOMING)
    if part is None:
        return None
    sysst = new_big_phi.system_intrinsic_information(sub)
    return float(evaluate_partition(part, sub, sysst).phi)


def l1_effect_rows(pair, variant, e):
    # Some L = 1 inputs are unreachable in the "and" networks, so we start
    # one intact subsystem and one cut subsystem at the reachable state 00001
    # and ask each for the next-state list from the input of interest.
    _, sub = sub_for(pair, variant, e, (0, 0, 0, 0, 1))
    found = named_partitions(sub)
    part = found.get(INCOMING)
    if part is None:
        return dict(identical=False, max_diff=None, rows=[], missing=True)
    cutsub = sub.apply_cut(part)
    idx = sub.node_indices
    rows = []
    all_ident = True
    max_d = 0.0
    for i in range(32):
        st = bits_of(i)
        if st[L_INDEX] != 1:
            continue
        intact = as_vec(sub.effect_repertoire(idx, idx, mechanism_state=st))
        cut = as_vec(cutsub.effect_repertoire(idx, idx, mechanism_state=st))
        d = maxdiff(intact, cut)
        d = 0.0 if d is None else float(d)
        all_ident = all_ident and d <= IDENT
        if d > max_d:
            max_d = d
        rows.append(dict(state=list(st), effect_diff=d, identical=d <= IDENT))
    return dict(identical=all_ident, max_diff=max_d, rows=rows)


def analyse_cell(variant, e):
    details = []
    h1 = h2 = h3 = True
    n_l1 = n_cut_mass_one = 0
    row_max = 0.0
    for p in PAIRS:
        tpm, _ = sub_for(p, variant, e, (0, 0, 0, 0, 1))
        rows = l1_effect_rows(p, variant, e)
        h1 = h1 and rows["identical"]
        if rows["max_diff"] > row_max:
            row_max = rows["max_diff"]
        reach = sorted(reachable_states(tpm, NN))
        ons = [bits_of(i) for i in reach if bits_of(i)[L_INDEX] == 1]
        n_l1 += len(ons)
        for st in ons:
            _, sub = sub_for(p, variant, e, st)
            found = named_partitions(sub)
            part = found.get(INCOMING)
            if part is None:
                h2 = h3 = False
                details.append(dict(pair=list(p), state=list(st), missing=True))
                continue
            cutsub = sub.apply_cut(part)
            idx = sub.node_indices
            intact = as_vec(sub.cause_repertoire(idx, idx))
            cut = as_vec(cutsub.cause_repertoire(idx, idx))
            mass = l1_mass(intact)
            mass_cut = l1_mass(cut)
            d = maxdiff(intact, cut)
            d = 0.0 if d is None else float(d)
            lists_ident = d <= IDENT
            cut_one = abs(mass_cut - 1.0) <= IDENT
            if cut_one:
                n_cut_mass_one += 1
                h2 = h2 and lists_ident
            else:
                h3 = h3 and (not lists_ident)
            details.append(
                dict(
                    pair=list(p),
                    state=list(st),
                    l1_mass=mass,
                    l1_mass_cut=mass_cut,
                    cause_diff=d,
                    lists_identical=lists_ident,
                    cut_mass_is_one=cut_one,
                    l1_rows_identical=rows["identical"],
                    l1_rows_max_diff=rows["max_diff"],
                )
            )
    return dict(
        variant=variant,
        e=e,
        n_L1=n_l1,
        n_cut_mass_one=n_cut_mass_one,
        l1_rows_max_diff=row_max,
        H1=h1,
        H2=h2,
        H3=h3,
        states=details,
    )


def control():
    tpm, sub = sub_for((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    sia = new_big_phi.sia(sub)
    mip = cut_of(sia.partition) if sia.partition is not None else None
    on_phi = incoming_phi((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    off_phi = incoming_phi((2, 1), "and", 0.0, (0, 0, 0, 0, 0))
    return dict(phi=float(sia.phi), mip=mip, on_phi=on_phi, off_phi=off_phi)


def brief(rec):
    return (
        f"{rec['variant']} e={rec['e']} L1={rec['n_L1']} cut_mass_one={rec['n_cut_mass_one']} "
        f"H1={rec['H1']} H2={rec['H2']} H3={rec['H3']}"
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    ctl = control()
    if (
        abs(ctl["phi"] - STORED_PHI) > 1e-9
        or ctl.get("mip") != TWO_WAY
        or ctl.get("on_phi") is None
        or abs(float(ctl["on_phi"])) > IDENT
        or ctl.get("off_phi") is None
        or abs(float(ctl["off_phi"]) - STORED_L0_PHI) > IDENT
    ):
        msg = (
            f"CONTROL failed: sia phi={ctl['phi']} mip={ctl['mip']} "
            f"incoming_on={ctl.get('on_phi')} incoming_00000={ctl.get('off_phi')} "
            f"vs stored {STORED_PHI} cut {TWO_WAY} l0 {STORED_L0_PHI}"
        )
        if args.write:
            Path(__file__).with_name("FAILED_CONTROL.md").write_text(msg + "\n")
        raise SystemExit(msg)
    print(
        f"(2,1) and e=0.0 state=00001 full-group phi={ctl['phi']:.6f} mip={ctl['mip']} "
        f"incoming_phi={float(ctl['on_phi']):.6f}",
        flush=True,
    )
    if args.quick:
        return
    cases = []
    for v, e in CELLS:
        row = analyse_cell(v, e)
        cases.append(row)
        print(brief(row), flush=True)
    print("CONTROL ((2,1) and e=0.0 sia, MIP, incoming φ=0 at 00001, published off-score at 00000): PASS")
    h1 = bool(cases) and all(c["H1"] for c in cases)
    h2 = bool(cases) and all(c["H2"] for c in cases)
    h3 = bool(cases) and all(c["H3"] for c in cases)
    scores = dict(H1=h1, H2=h2, H3=h3)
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
