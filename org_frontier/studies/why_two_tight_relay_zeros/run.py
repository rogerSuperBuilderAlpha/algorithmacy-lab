"""Why two tight zeros with the mediator on and parties off score 0, and the other two do not.

Run from the repo root: python org_frontier/studies/why_two_tight_relay_zeros/run.py [--quick] [--write]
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
    L,
    NN,
    PAIRS,
    network_for,
)
from org_frontier.studies.learner_two_relays.run import control as control5  # noqa: E402
from org_frontier.studies.why_the_cuts_tie.run import (  # noqa: E402
    TWO_WAY,
    maxdiff,
    pack_ev,
)

pyphi.config.PROGRESS_BARS = False

HYPOTHESES_COMMIT = "2c6a4b07c69dcebbc052ba5233cfd166c51e7a97"
STORED_PHI = -0.16212407515427057
IDENT = 1e-12
# Incoming-only isolation of L (index 6) on a 7-node network (49 characters).
INCOMING7 = "0000001" * 6 + "0000000"
TIGHT = ("and", 0.0)
ZEROS = (
    (1, 0, 0, 0, 0, 1, 1),  # 1000011
    (1, 0, 0, 0, 1, 1, 1),  # 1000111
)
NONZEROS = (
    (1, 0, 0, 0, 0, 0, 1),  # 1000001
    (1, 0, 0, 0, 1, 0, 1),  # 1000101
)
# Published tight_other_zeros scores, compared to 1e-9.
PUBLISHED_NONZERO = {
    ((2, 1), "1000001"): -0.1313205008749591,
    ((2, 1), "1000101"): -0.1313205008749591,
    ((3, 1), "1000001"): -0.14473647884749347,
    ((3, 1), "1000101"): -0.14473647884749347,
    ((3, 2), "1000001"): -0.01566731956185397,
    ((3, 2), "1000101"): -0.01566731956185397,
}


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


def bits_str(state):
    return "".join(map(str, state))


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
    return dict(
        pair=list(pair),
        variant=variant,
        e=e,
        state=list(state),
        bits=bits_str(state),
        whole_phi=float(sia.phi),
        mip=mip,
        incoming=inc,
    )


def brief(rec):
    inc = rec.get("incoming") or {}
    return (
        f"{rec['variant']} e={rec['e']} {tuple(rec['pair'])} "
        f"state={rec['bits']} "
        f"whole={rec['whole_phi']} mip={rec['mip']} "
        f"incoming_phi={inc.get('phi')} missing={inc.get('missing')} "
        f"inc_cause_eq={(inc.get('cause_vec') or {}).get('equal')} "
        f"inc_effect_eq={(inc.get('effect_vec') or {}).get('equal')}"
    )


def inc_ok(rec):
    inc = rec.get("incoming") or {}
    return (
        not inc.get("missing")
        and inc.get("phi") is not None
        and abs(float(inc["phi"])) <= IDENT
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

    variant, e = TIGHT
    zeros = []
    nonzeros = []
    for pair in PAIRS:
        for st in ZEROS:
            rec = score_state(pair, variant, e, st)
            zeros.append(rec)
            print(brief(rec), flush=True)
        for st in NONZEROS:
            rec = score_state(pair, variant, e, st)
            nonzeros.append(rec)
            print(brief(rec), flush=True)

    print("CONTROL ((2,1) and e=0.0 five-node sia, MIP, incoming φ=0): PASS")

    h1 = bool(zeros) and all(abs(float(c["whole_phi"])) <= IDENT for c in zeros)
    h2_zero = bool(nonzeros) and all(float(c["whole_phi"]) < -IDENT for c in nonzeros)
    h2_pub = bool(nonzeros) and all(
        abs(
            float(c["whole_phi"])
            - PUBLISHED_NONZERO[(tuple(c["pair"]), c["bits"])]
        )
        <= 1e-9
        for c in nonzeros
    )
    h2 = h2_zero and h2_pub
    h3 = bool(zeros) and bool(nonzeros) and all(inc_ok(c) for c in zeros + nonzeros)
    h4 = bool(zeros) and all(c.get("mip") == INCOMING7 for c in zeros)
    h5 = bool(nonzeros) and all(
        c.get("mip") is not None and c.get("mip") != INCOMING7 for c in nonzeros
    )
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5)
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
            zeros=zeros,
            nonzeros=nonzeros,
            h2_below_zero=h2_zero,
            h2_published_scores=h2_pub,
        )
        (o / "results.json").write_text(json.dumps(payload, indent=1) + "\n")


if __name__ == "__main__":
    main()
