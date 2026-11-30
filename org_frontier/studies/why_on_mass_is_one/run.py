"""Why do some on-states put all of their weight on previous on-states?

Run from the repo root: python org_frontier/studies/why_on_mass_is_one/run.py [--quick] [--write]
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
)

STORED_PHI = -0.16212407515427057
STORED_L0_PHI = 0.011352526476231807
CELLS = [("and", 0.0), ("or", 0.5)]
PAIRS = ((2, 1), (3, 1), (3, 2))
IDENT = 1e-12
L_INDEX = 4
OFF_ON = (1, 1, 1, 1, 0)
HYPOTHESES_COMMIT = "1e496f20e55648b0cc1d31ad8022c369b8c3e0fa"


def bits_of(i):
    return tuple((i >> k) & 1 for k in range(NN))


def as_vec(arr):
    return np.asarray(arr, dtype=float).reshape(-1)


def flat_index(state):
    s, p1, p2, p3, L = state
    return 16 * s + 8 * p1 + 4 * p2 + 2 * p3 + L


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


def p_L_next_from_l0(tpm):
    rows = []
    for i in range(len(tpm)):
        st = bits_of(i)
        if st[L_INDEX] == 0:
            rows.append(dict(state=list(st), p_L_next=float(tpm[i][L_INDEX])))
    rows.sort(key=lambda r: tuple(r["state"]))
    return rows


def p_current_from_11110(pair, variant, e, current):
    # 11110 is unreachable in the "and" networks, so we start a subsystem at
    # the reachable state 00001 and ask for the next-state list from 11110.
    _, sub = sub_for(pair, variant, e, (0, 0, 0, 0, 1))
    idx = sub.node_indices
    nxt = as_vec(sub.effect_repertoire(idx, idx, mechanism_state=OFF_ON))
    return float(nxt[flat_index(current)])


def analyse_cell(variant, e):
    details = []
    h1 = h2 = h3 = True
    n_l1 = n_mass_one = 0
    for p in PAIRS:
        tpm, _ = sub_for(p, variant, e, (0, 0, 0, 0, 1))
        l0_rows = p_L_next_from_l0(tpm)
        only_11110 = True
        for r in l0_rows:
            st = tuple(r["state"])
            if st == OFF_ON:
                only_11110 = only_11110 and abs(r["p_L_next"] - 1.0) <= IDENT
            else:
                only_11110 = only_11110 and r["p_L_next"] <= IDENT
        h1 = h1 and only_11110
        reach = sorted(reachable_states(tpm, NN))
        ons = [bits_of(i) for i in reach if bits_of(i)[L_INDEX] == 1]
        n_l1 += len(ons)
        for st in ons:
            _, sub = sub_for(p, variant, e, st)
            idx = sub.node_indices
            cause = as_vec(sub.cause_repertoire(idx, idx))
            mass = l1_mass(cause)
            p_from = p_current_from_11110(p, variant, e, st)
            mass_one = abs(mass - 1.0) <= IDENT
            p_zero = p_from <= IDENT
            iff_ok = mass_one == p_zero
            h2 = h2 and iff_ok
            if mass_one:
                n_mass_one += 1
            if variant == "and" and st in ((0, 1, 1, 1, 1), (1, 1, 1, 1, 1)):
                h3 = h3 and p_zero
            if variant == "and" and st in ((0, 0, 0, 0, 1), (1, 0, 0, 0, 1)):
                h3 = h3 and (not p_zero)
            details.append(
                dict(
                    pair=list(p),
                    state=list(st),
                    l1_mass=mass,
                    p_current_from_11110=p_from,
                    mass_is_one=mass_one,
                    p_is_zero=p_zero,
                    iff_holds=iff_ok,
                    l0_only_11110_turns_on=only_11110,
                    l0_rows=l0_rows if st == ons[0] else None,
                )
            )
    return dict(
        variant=variant,
        e=e,
        n_L1=n_l1,
        n_mass_one=n_mass_one,
        H1=h1,
        H2=h2,
        H3=h3 if variant == "and" else None,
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
        f"{rec['variant']} e={rec['e']} L1={rec['n_L1']} mass_one={rec['n_mass_one']} "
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
    h3 = bool(cases) and all(c["H3"] is not False and (c["H3"] is None or c["H3"]) for c in cases) and any(
        c["H3"] is True for c in cases
    )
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
