"""Why does 11110 point at opposite states in the two setups?

Run from the repo root: python org_frontier/studies/why_11110_points_opposite/run.py [--quick] [--write]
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
OFF_ON = (1, 1, 1, 1, 0)
AND_TARGETS = ((0, 0, 0, 0, 1), (1, 0, 0, 0, 1))
OR_TARGETS = ((0, 1, 1, 1, 1), (1, 1, 1, 1, 1))
PUB_S = {(2, 1): 0.9720000000000002, (3, 1): 0.7290000000000001, (3, 2): 0.7290000000000001}
HYPOTHESES_COMMIT = "7279d15e3a5d15bb44f7ba57be3a78072522cd04"


def bits_of(i):
    return tuple((i >> k) & 1 for k in range(5))


def as_vec(arr):
    return np.asarray(arr, dtype=float).reshape(-1)


def flat_index(state):
    s, p1, p2, p3, L = state
    return 16 * s + 8 * p1 + 4 * p2 + 2 * p3 + L


def le_index(state):
    return state[0] + 2 * state[1] + 4 * state[2] + 8 * state[3] + 16 * state[4]


def incoming_phi(pair, variant, e, state):
    _, sub = sub_for(pair, variant, e, state)
    found = named_partitions(sub)
    part = found.get(INCOMING)
    if part is None:
        return None
    sysst = new_big_phi.system_intrinsic_information(sub)
    return float(evaluate_partition(part, sub, sysst).phi)


def row_and_list(pair, variant, e):
    tpm, sub = sub_for(pair, variant, e, (0, 0, 0, 0, 1))
    row = as_vec(tpm[le_index(OFF_ON)])
    nxt = as_vec(sub.effect_repertoire(sub.node_indices, sub.node_indices, mechanism_state=OFF_ON))
    return row, nxt


def mass_on(nxt, states):
    return float(sum(nxt[flat_index(st)] for st in states))


def analyse_pair(pair, variant, e):
    row, nxt = row_and_list(pair, variant, e)
    p_s = float(row[0])
    p_parties = [float(row[k]) for k in (1, 2, 3)]
    p_L = float(row[4])
    if variant == "and":
        targets = AND_TARGETS
        h1 = all(p <= IDENT for p in p_parties)
        h2 = None
    else:
        targets = OR_TARGETS
        h1 = None
        h2 = all(abs(p - 1.0) <= IDENT for p in p_parties)
    m = mass_on(nxt, targets)
    other = float(nxt.sum() - m)
    h3 = abs(m - 1.0) <= IDENT and other <= IDENT
    return dict(
        pair=list(pair),
        variant=variant,
        e=e,
        p_S_next=p_s,
        p_parties_next=p_parties,
        p_L_next=p_L,
        target_mass=m,
        other_mass=other,
        p_at={"".join(map(str, st)): float(nxt[flat_index(st)]) for st in targets},
        H1=h1,
        H2=h2,
        H3=h3,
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
        f"{rec['variant']} e={rec['e']} {tuple(rec['pair'])} "
        f"pS={rec['p_S_next']} parties={rec['p_parties_next']} "
        f"target_mass={rec['target_mass']} H1={rec['H1']} H2={rec['H2']} H3={rec['H3']}"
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
    h1 = all(c["H1"] is True for c in cases if c["variant"] == "and")
    h2 = all(c["H2"] is True for c in cases if c["variant"] == "or")
    h3 = all(c["H3"] for c in cases)
    h4 = True
    for p in PAIRS:
        ands = next(c for c in cases if c["variant"] == "and" and tuple(c["pair"]) == p)
        ors = next(c for c in cases if c["variant"] == "or" and tuple(c["pair"]) == p)
        same = abs(ands["p_S_next"] - ors["p_S_next"]) <= IDENT
        match = abs(ands["p_S_next"] - PUB_S[p]) <= IDENT
        h4 = h4 and same and match
        ands["H4_same_as_or"] = same
        ands["H4_matches_published"] = match
        ors["H4_same_as_or"] = same
        ors["H4_matches_published"] = match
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
