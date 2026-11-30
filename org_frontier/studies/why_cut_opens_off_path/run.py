"""Why does the incoming-only cut open an off-path in "or" but not at "and" 01111 and 11111?

Run from the repo root: python org_frontier/studies/why_cut_opens_off_path/run.py [--quick] [--write]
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
AND_TARGETS = ((0, 0, 0, 0, 1), (1, 0, 0, 0, 1))  # unused except for comments
PARTY_ON_TARGETS = ((0, 1, 1, 1, 1), (1, 1, 1, 1, 1))
HYPOTHESES_COMMIT = "b785f119ee1a582e5ce1c5d87811e28930d06ccf"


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


def party_probs(vec):
    v = as_vec(vec)
    return [
        float(sum(v[i] for i in range(32) if (i >> (3 - k)) & 1))
        for k in range(3)
    ]


def incoming_phi(pair, variant, e, state):
    _, sub = sub_for(pair, variant, e, state)
    found = named_partitions(sub)
    part = found.get(INCOMING)
    if part is None:
        return None
    sysst = new_big_phi.system_intrinsic_information(sub)
    return float(evaluate_partition(part, sub, sysst).phi)


def l0_effect_rows(pair, variant, e):
    # Some L = 0 inputs are unreachable, so start at reachable 00001.
    _, sub = sub_for(pair, variant, e, (0, 0, 0, 0, 1))
    found = named_partitions(sub)
    part = found.get(INCOMING)
    if part is None:
        return dict(missing=True, rows=[])
    cutsub = sub.apply_cut(part)
    idx = sub.node_indices
    rows = []
    for i in range(32):
        st = bits_of(i)
        if st[L_INDEX] != 0:
            continue
        intact = as_vec(sub.effect_repertoire(idx, idx, mechanism_state=st))
        cut = as_vec(cutsub.effect_repertoire(idx, idx, mechanism_state=st))
        p_int = party_probs(intact)
        p_cut = party_probs(cut)
        party_diff = max(abs(a - b) for a, b in zip(p_int, p_cut))
        rows.append(
            dict(
                state=list(st),
                p_parties_intact=p_int,
                p_parties_cut=p_cut,
                party_diff=party_diff,
                p_at_01111_cut=float(cut[flat_index((0, 1, 1, 1, 1))]),
                p_at_11111_cut=float(cut[flat_index((1, 1, 1, 1, 1))]),
                p_L_next_intact=float(sum(intact[1::2])),
                p_L_next_cut=float(sum(cut[1::2])),
                cut_vec=cut.tolist(),
            )
        )
    return dict(missing=False, rows=rows)


def analyse_pair(pair, variant, e):
    rows_pack = l0_effect_rows(pair, variant, e)
    if rows_pack["missing"]:
        return dict(pair=list(pair), variant=variant, e=e, missing=True)
    rows = rows_pack["rows"]
    h1 = all(r["party_diff"] <= IDENT for r in rows)
    all_parties_zero = all(
        all(p <= IDENT for p in r["p_parties_intact"])
        and all(p <= IDENT for p in r["p_parties_cut"])
        for r in rows
    )
    mass_on_targets_zero = all(
        r["p_at_01111_cut"] <= IDENT and r["p_at_11111_cut"] <= IDENT for r in rows
    )
    tpm, _ = sub_for(pair, variant, e, (0, 0, 0, 0, 1))
    reach = sorted(reachable_states(tpm, NN))
    ons = [bits_of(i) for i in reach if bits_of(i)[L_INDEX] == 1]
    states = []
    h3_mass = True
    h4 = True
    for st in ons:
        _, sub = sub_for(pair, variant, e, st)
        found = named_partitions(sub)
        part = found.get(INCOMING)
        if part is None:
            h3_mass = False
            h4 = False
            states.append(dict(state=list(st), missing=True))
            continue
        cutsub = sub.apply_cut(part)
        idx = sub.node_indices
        cut_cause = as_vec(cutsub.cause_repertoire(idx, idx))
        mass_cut = l1_mass(cut_cause)
        cut_one = abs(mass_cut - 1.0) <= IDENT
        # Chance of current from each L=0 input after the cut, from the 00001-based rows.
        p_from_off = []
        for r in rows:
            # r["cut_vec"] is C-order flatten of next-state list from that L=0 input
            p = float(r["cut_vec"][flat_index(st)])
            p_from_off.append(p)
        max_from_off = max(p_from_off) if p_from_off else 0.0
        has_off_path = max_from_off > IDENT
        if variant == "and" and st in PARTY_ON_TARGETS:
            h3_mass = h3_mass and cut_one
        if variant == "or":
            h4 = h4 and has_off_path and (not cut_one)
        states.append(
            dict(
                state=list(st),
                l1_mass_cut=mass_cut,
                cut_mass_is_one=cut_one,
                max_p_from_L0_cut=max_from_off,
                has_off_path=has_off_path,
            )
        )
    # Drop bulky cut_vec from saved rows
    slim_rows = []
    for r in rows:
        slim = dict(r)
        slim.pop("cut_vec", None)
        slim_rows.append(slim)
    rec = dict(
        pair=list(pair),
        variant=variant,
        e=e,
        H1=h1,
        party_max_diff=max(r["party_diff"] for r in rows),
        all_parties_zero=all_parties_zero,
        mass_on_01111_11111_cut_zero=mass_on_targets_zero,
        n_L1=len(ons),
        n_cut_mass_one=sum(1 for s in states if s.get("cut_mass_is_one")),
        rows=slim_rows,
        states=states,
    )
    if variant == "and":
        rec["H2"] = all_parties_zero
        rec["H3"] = mass_on_targets_zero and h3_mass
        rec["H4"] = None
    else:
        rec["H2"] = None
        rec["H3"] = None
        rec["H4"] = h4
    return rec


def control():
    tpm, sub = sub_for((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    sia = new_big_phi.sia(sub)
    mip = cut_of(sia.partition) if sia.partition is not None else None
    on_phi = incoming_phi((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    off_phi = incoming_phi((2, 1), "and", 0.0, (0, 0, 0, 0, 0))
    return dict(phi=float(sia.phi), mip=mip, on_phi=on_phi, off_phi=off_phi)


def brief(rec):
    return (
        f"{rec['variant']} e={rec['e']} {tuple(rec['pair'])} "
        f"H1={rec['H1']} H2={rec['H2']} H3={rec['H3']} H4={rec['H4']} "
        f"cut_mass_one={rec.get('n_cut_mass_one')}"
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
        for p in PAIRS:
            rec = analyse_pair(p, v, e)
            cases.append(rec)
            print(brief(rec), flush=True)
    print("CONTROL ((2,1) and e=0.0 sia, MIP, incoming φ=0 at 00001, published off-score at 00000): PASS")
    h1 = all(c["H1"] is True for c in cases)
    h2 = all(c["H2"] is True for c in cases if c["variant"] == "and")
    h3 = all(c["H3"] is True for c in cases if c["variant"] == "and")
    h4 = all(c["H4"] is True for c in cases if c["variant"] == "or")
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
