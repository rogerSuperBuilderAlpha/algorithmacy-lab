"""Why is the whole-group score 0 when the mediator and all three parties are on?

Run from the repo root: python org_frontier/studies/why_allon_zero/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md.
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from pathlib import Path

import numpy as np
import pyphi
from pyphi import config, new_big_phi
from pyphi.new_big_phi import evaluate_partition, system_partitions

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.learner_two_relays.run import (  # noqa: E402
    CELLS,
    L,
    NN,
    PAIRS,
    bits_of,
    network_for,
)
from org_frontier.studies.learner_two_relays.run import control as control5  # noqa: E402
from org_frontier.studies.why_the_cuts_tie.run import (  # noqa: E402
    TWO_WAY,
    maxdiff,
    pack_ev,
)

pyphi.config.PROGRESS_BARS = False

HYPOTHESES_COMMIT = "41eb1079ca964d0c945ac756599bddab7a65ce9f"
STORED_PHI = -0.16212407515427057
STORED_CONTRAST = -0.1313205008749592
IDENT = 1e-12
# Incoming-only isolation of L (index 6) on a 7-node network.
INCOMING7 = "0000001" * 6 + "0000000"
STATES = (
    (1, 1, 1, 1, 0, 0, 1),  # 1111001
    (1, 1, 1, 1, 1, 0, 1),  # 1111101
    (1, 1, 1, 1, 0, 1, 1),  # 1111011
    (1, 1, 1, 1, 1, 1, 1),  # 1111111
)
CONTRAST = (0, 0, 0, 0, 0, 0, 1)  # 0000001


def cut_of7(part):
    cm = np.array(part.cut_matrix(NN)) > 0
    return "".join(map(str, cm.astype(int).ravel()))


def incoming_partition(sub):
    for part in system_partitions(
        sub.node_indices,
        node_labels=sub.node_labels,
        partition_scheme=config.SYSTEM_PARTITION_TYPE,
    ):
        if cut_of7(part) == INCOMING7:
            return part
    return None


def vecs_equal(part, side):
    a = (part.get(side) or {}).get("forward")
    b = (part.get(side) or {}).get("partitioned")
    d = maxdiff(a, b)
    return dict(diff=d, equal=(d is not None and d <= IDENT))


def l_next_probs(tpm):
    tpm = np.asarray(tpm, dtype=float)
    if tpm.shape != (2 ** NN, NN):
        raise SystemExit(f"expected TPM shape ({2 ** NN}, {NN}), got {tpm.shape}")
    on, off = [], []
    for i in range(2 ** NN):
        bits = bits_of(i)
        rec = dict(state=list(bits), p_L=float(tpm[i, L]))
        (on if bits[L] == 1 else off).append(rec)
    return on, off


def group_range(recs):
    ps = [r["p_L"] for r in recs]
    return dict(
        n=len(ps),
        min=float(min(ps)),
        max=float(max(ps)),
        range=float(max(ps) - min(ps)),
        constant=bool((max(ps) - min(ps)) <= IDENT),
        all_one=bool(min(ps) >= 1.0 - IDENT),
    )


def score_state(pair, variant, e, state):
    tpm, net = network_for(pair, variant, e)
    sub = pyphi.Subsystem(net, state, range(NN))
    sia = new_big_phi.sia(sub)
    mip = cut_of7(sia.partition) if sia.partition is not None else None
    sysst = new_big_phi.system_intrinsic_information(sub)
    inc_part = incoming_partition(sub)
    if inc_part is None:
        inc = dict(missing=True, cut=INCOMING7, phi=None)
    else:
        inc = pack_ev(evaluate_partition(inc_part, sub, sysst))
        inc["cut"] = INCOMING7
        inc["missing"] = False
        inc["cause_vec"] = vecs_equal(inc, "cause")
        inc["effect_vec"] = vecs_equal(inc, "effect")
    on, off = l_next_probs(tpm)
    return dict(
        pair=list(pair),
        variant=variant,
        e=e,
        state=list(state),
        whole_phi=float(sia.phi),
        mip=mip,
        incoming=inc,
        L_on=group_range(on),
        L_off=group_range(off),
    )


def brief(rec):
    inc = rec.get("incoming") or {}
    return (
        f"{rec['variant']} e={rec['e']} {tuple(rec['pair'])} "
        f"state={''.join(map(str, rec['state']))} "
        f"whole={rec['whole_phi']} mip={rec['mip']} "
        f"incoming_phi={inc.get('phi')} missing={inc.get('missing')} "
        f"inc_cause_eq={(inc.get('cause_vec') or {}).get('equal')} "
        f"inc_effect_eq={(inc.get('effect_vec') or {}).get('equal')} "
        f"L_on_all_one={rec['L_on'].get('all_one')} L_on_constant={rec['L_on'].get('constant')}"
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    ctl = control5()
    if (
        abs(ctl["phi"] - STORED_PHI) > 1e-9
        or ctl.get("mip") != TWO_WAY
        or ctl.get("on_phi") is None
        or abs(float(ctl["on_phi"])) > IDENT
    ):
        msg = (
            f"CONTROL failed: sia phi={ctl['phi']} mip={ctl['mip']} "
            f"incoming_on={ctl.get('on_phi')} vs stored {STORED_PHI} cut {TWO_WAY}"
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

    # Write-time 7-node contrast gate from hypotheses.md
    contrast = score_state((2, 1), "and", 0.0, CONTRAST)
    print("CONTRAST " + brief(contrast), flush=True)
    if abs(contrast["whole_phi"] - STORED_CONTRAST) > 1e-9:
        msg = (
            f"CONTROL failed: contrast 0000001 whole={contrast['whole_phi']} "
            f"vs stored {STORED_CONTRAST}"
        )
        if args.write:
            Path(__file__).with_name("FAILED_CONTROL.md").write_text(msg + "\n")
        raise SystemExit(msg)

    cases = []
    for variant, e in CELLS:
        for pair in PAIRS:
            for st in STATES:
                rec = score_state(pair, variant, e, st)
                cases.append(rec)
                print(brief(rec), flush=True)

    print("CONTROL ((2,1) and e=0.0 five-node sia, MIP, incoming φ=0; seven-node 0000001): PASS")

    def inc_ok(rec):
        inc = rec.get("incoming") or {}
        return (
            not inc.get("missing")
            and inc.get("phi") is not None
            and abs(float(inc["phi"])) <= IDENT
        )

    h1 = bool(cases) and all(abs(float(c["whole_phi"])) <= IDENT for c in cases)
    h2 = bool(cases) and all(inc_ok(c) for c in cases)
    h3 = bool(cases) and all(c.get("mip") == INCOMING7 for c in cases)
    h4 = bool(cases) and all(
        (c.get("incoming") or {}).get("cause_vec", {}).get("equal")
        and (c.get("incoming") or {}).get("effect_vec", {}).get("equal")
        for c in cases
    )
    h5 = bool(cases) and all(c["L_on"]["constant"] and c["L_on"]["all_one"] for c in cases)
    h6 = (
        inc_ok(contrast)
        and contrast.get("mip") is not None
        and contrast["mip"] != INCOMING7
    )
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6)
    for h, s in scores.items():
        print(f"{h}: {'SUPPORTED' if s else 'REFUTED'}")
    if args.write:
        o = Path(__file__).with_name("results")
        o.mkdir(exist_ok=True)
        payload = dict(
            pyphi_version=version("pyphi"),
            hypotheses_commit=HYPOTHESES_COMMIT,
            incoming_cut=INCOMING7,
            hypotheses={h: ("SUPPORTED" if s else "REFUTED") for h, s in scores.items()},
            contrast=contrast,
            cases=cases,
        )
        (o / "results.json").write_text(json.dumps(payload, indent=1) + "\n")


if __name__ == "__main__":
    main()
