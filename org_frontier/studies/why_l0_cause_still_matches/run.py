"""Why do the backward-looking lists still match when the learner is off?

Run from the repo root: python org_frontier/studies/why_l0_cause_still_matches/run.py [--quick] [--write]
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
HYPOTHESES_COMMIT = "a5ba15d0ae443836a0bd2acc26107c58ec66ce13"


def bits_of(i):
    return tuple((i >> k) & 1 for k in range(NN))


def as_vec(arr):
    return np.asarray(arr, dtype=float).reshape(-1)


def l1_mass(vec):
    # C-order flatten of shape (2,2,2,2,2) over (S,P1,P2,P3,L): L is last, odd indices have L=1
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


def cause_bundle(pair, variant, e, state):
    _, sub = sub_for(pair, variant, e, state)
    found = named_partitions(sub)
    part = found.get(INCOMING)
    if part is None:
        return dict(missing=True, state=list(state), L=int(state[L_INDEX]))
    cutsub = sub.apply_cut(part)
    idx = sub.node_indices
    intact = as_vec(sub.cause_repertoire(idx, idx))
    cut = as_vec(cutsub.cause_repertoire(idx, idx))
    return dict(
        missing=False,
        state=list(state),
        L=int(state[L_INDEX]),
        cause=intact.tolist(),
        cause_cut=cut.tolist(),
        l1_mass=l1_mass(intact),
        l1_mass_cut=l1_mass(cut),
    )


def control():
    tpm, sub = sub_for((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    sia = new_big_phi.sia(sub)
    mip = cut_of(sia.partition) if sia.partition is not None else None
    on_phi = incoming_phi((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    off_phi = incoming_phi((2, 1), "and", 0.0, (0, 0, 0, 0, 0))
    return dict(phi=float(sia.phi), mip=mip, on_phi=on_phi, off_phi=off_phi)


def analyse_cell(variant, e):
    recs = {}
    for p in PAIRS:
        tpm, _ = sub_for(p, variant, e, (0, 0, 0, 0, 0))
        reach = sorted(reachable_states(tpm, NN))
        recs[p] = [cause_bundle(p, variant, e, bits_of(i)) for i in reach]

    def by_state(rows):
        return {tuple(r["state"]): r for r in rows}

    a = by_state(recs[(3, 1)])
    b = by_state(recs[(3, 2)])
    states = sorted(set(a) | set(b) | set(by_state(recs[(2, 1)])))
    details = []
    h1 = h2 = h3 = h4 = True
    n_l0 = n_l1 = 0
    for st in states:
        rows = {p: by_state(recs[p]).get(st) for p in PAIRS}
        if any(r is None or r.get("missing") for r in rows.values()):
            h1 = h2 = h3 = h4 = False
            details.append(dict(state=list(st), missing=True))
            continue
        L = int(st[L_INDEX])
        masses = {str(list(p)): dict(intact=rows[p]["l1_mass"], cut=rows[p]["l1_mass_cut"]) for p in PAIRS}
        if L == 0:
            n_l0 += 1
            h1 = h1 and all(rows[p]["l1_mass"] <= IDENT for p in PAIRS)
            h2 = h2 and all(rows[p]["l1_mass_cut"] <= IDENT for p in PAIRS)
            cause_diff = None
        else:
            n_l1 += 1
            h3 = h3 and all(rows[p]["l1_mass"] > IDENT for p in PAIRS)
            cause_diff = maxdiff(rows[(3, 1)]["cause"], rows[(3, 2)]["cause"])
            h4 = h4 and cause_diff is not None and cause_diff > IDENT
        details.append(
            dict(
                state=list(st),
                L=L,
                l1_mass=masses,
                cause_31_32_diff=cause_diff,
            )
        )
    return dict(
        variant=variant,
        e=e,
        n_L0=n_l0,
        n_L1=n_l1,
        H1=h1,
        H2=h2,
        H3=h3,
        H4=h4,
        states=details,
    )


def brief(rec):
    return (
        f"{rec['variant']} e={rec['e']} L0={rec['n_L0']} L1={rec['n_L1']} "
        f"H1={rec['H1']} H2={rec['H2']} H3={rec['H3']} H4={rec['H4']}"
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
    h4 = bool(cases) and all(c["H4"] for c in cases)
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
