"""Does a second, easier-to-trigger learner change the published learner-mediator results?

Run from the repo root: python org_frontier/studies/second_latch_learner/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md.
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from itertools import combinations
from pathlib import Path

import numpy as np
import pyphi
from pyphi.exceptions import StateUnreachableError
from pyphi import config, new_big_phi
from pyphi.new_big_phi import evaluate_partition
from pyphi.partition import system_partitions

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    cm_numeric,
    gate_c1,
    labels_for,
    table_of,
)
from org_frontier.studies.quota_equality_cause.run import sub_for as sub_for5  # noqa: E402
from org_frontier.studies.why_the_cuts_tie.run import (  # noqa: E402
    INCOMING,
    TWO_WAY,
    cut_of,
    named_partitions,
)

pyphi.config.PROGRESS_BARS = False

STORED_PHI = -0.16212407515427057
STORED_L0_PHI = 0.011352526476231807
CELLS = [("and", 0.0), ("or", 0.5)]
PAIRS = ((2, 1), (3, 1), (3, 2))
IDENT = 1e-12
NN = 6
N = 3
L1, L2 = 4, 5
LABELS = labels_for(N) + ("L1", "L2")
HYPOTHESES_COMMIT = "bbfc1c3ecb18a4286d9fae4273202e908ff46c30"


def bits_of(i):
    return tuple((i >> k) & 1 for k in range(NN))


def incoming_cut_string(target):
    bits = ["0"] * (NN * NN)
    for i in range(NN):
        if i != target:
            bits[i * NN + target] = "1"
    return "".join(bits)


IN_L1 = incoming_cut_string(L1)
IN_L2 = incoming_cut_string(L2)


def cut_string(part):
    cm = np.array(part.cut_matrix(NN)) > 0
    return "".join(map(str, cm.astype(int).ravel()))


def two_learner_tpm(qc, qt, r, variant, e):
    tables = {0: table_of((1, 1, 1), qc), 1: table_of((1, 1, 1), qt)}
    tpm = np.zeros((2 ** NN, NN))
    for state in range(len(tpm)):
        s, l1, l2 = state & 1, (state >> 4) & 1, (state >> 5) & 1
        actual = (state >> 1) & 0b111
        on = 1 if (l1 or l2) else 0
        for observed, output in enumerate(tables[on]):
            d = (actual ^ observed).bit_count()
            tpm[state, 0] += output * r ** d * (1 - r) ** (N - d)
        seen = (1 - e) if l1 else e
        tpm[state, 1:N + 1] = (s * seen) if variant == "and" else (s + (1 - s) * seen)
        agree1 = int(s == 1 and actual == 0b111)
        agree2 = int(s == 1 and actual.bit_count() >= 2)
        tpm[state, 4] = float(l1 or agree1)
        tpm[state, 5] = float(l2 or agree2)
    return tpm


def network_for(pair, variant, e):
    tpm = two_learner_tpm(*pair, 0.1, variant, e)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=LABELS)
    return tpm, net


def find_incoming_parts(net, state):
    # Partitions depend on the node set, not the state; start at a reachable state.
    sub = pyphi.Subsystem(net, state, range(NN))
    want = {IN_L1: "L1", IN_L2: "L2"}
    found = {}
    for part in system_partitions(
        sub.node_indices,
        node_labels=sub.node_labels,
        partition_scheme=config.SYSTEM_PARTITION_TYPE,
    ):
        c = cut_string(part)
        if c in want and want[c] not in found:
            found[want[c]] = part
        if len(found) == 2:
            break
    return found


def incoming_phi(sub, part):
    if part is None:
        return None
    sysst = new_big_phi.system_intrinsic_information(sub)
    return float(evaluate_partition(part, sub, sysst).phi)


def subset_phis(net, state):
    # Some 1- and 2-node subsystems raise StateUnreachableError under PyPhi's
    # default state check even when the full group at the same state is accepted.
    # Turn that check off so every pre-registered 1- and 2-node subset can be scored.
    prev = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
    try:
        scores = []
        for k in (1, 2):
            for idx in combinations(range(NN), k):
                sub = pyphi.Subsystem(net, state, idx)
                scores.append(float(new_big_phi.sia(sub).phi))
        return max(scores) if scores else None
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = prev


def incoming_phi5(pair, variant, e, state):
    _, sub = sub_for5(pair, variant, e, state)
    found = named_partitions(sub)
    part = found.get(INCOMING)
    if part is None:
        return None
    sysst = new_big_phi.system_intrinsic_information(sub)
    return float(evaluate_partition(part, sub, sysst).phi)


def control():
    tpm, sub = sub_for5((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    sia = new_big_phi.sia(sub)
    from org_frontier.studies.why_the_cuts_tie.run import cut_of as cut_of5

    mip = cut_of5(sia.partition) if sia.partition is not None else None
    on_phi = incoming_phi5((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    off_phi = incoming_phi5((2, 1), "and", 0.0, (0, 0, 0, 0, 0))
    return dict(phi=float(sia.phi), mip=mip, on_phi=on_phi, off_phi=off_phi)


def analyse_pair(pair, variant, e):
    tpm, net = network_for(pair, variant, e)
    # A state counts as reachable only if PyPhi will build a full-group subsystem
    # there (the reachable_states helper can list a predecessor that PyPhi still
    # rejects). The first run crashed on StateUnreachableError before scoring.
    reach_idx = sorted(reachable_states(tpm, NN))
    reach = []
    for i in reach_idx:
        st = bits_of(i)
        try:
            pyphi.Subsystem(net, st, range(NN))
        except StateUnreachableError:
            continue
        reach.append(st)
    parts = find_incoming_parts(net, reach[0])
    states = []
    n_l1_on_l2_off = 0
    n_l2_on_l1_off = 0
    n_l1 = 0
    n_l2 = 0
    h3 = True
    h4 = True
    h5 = True
    for st in reach:
        l1, l2 = st[L1], st[L2]
        if l1 == 1 and l2 == 0:
            n_l1_on_l2_off += 1
        if l2 == 1 and l1 == 0:
            n_l2_on_l1_off += 1
        sub = pyphi.Subsystem(net, st, range(NN))
        whole = float(new_big_phi.sia(sub).phi)
        best_small = subset_phis(net, st)
        whole_le = best_small is not None and (whole - best_small) <= IDENT
        h5 = h5 and whole_le
        rec = dict(
            state=list(st),
            L1=l1,
            L2=l2,
            whole_phi=whole,
            best_small=best_small,
            whole_le_small=whole_le,
        )
        if l1 == 1:
            n_l1 += 1
            p1 = incoming_phi(sub, parts.get("L1"))
            rec["in_L1_phi"] = p1
            if p1 is None or abs(p1) > IDENT:
                h3 = False
        if l2 == 1:
            n_l2 += 1
            p2 = incoming_phi(sub, parts.get("L2"))
            rec["in_L2_phi"] = p2
            if p2 is None or abs(p2) > IDENT:
                h4 = False
        states.append(rec)
    return dict(
        pair=list(pair),
        variant=variant,
        e=e,
        n_reachable=len(reach),
        n_L1_on_L2_off=n_l1_on_l2_off,
        n_L2_on_L1_off=n_l2_on_l1_off,
        n_L1=n_l1,
        n_L2=n_l2,
        found_cuts=sorted(parts),
        H1=n_l1_on_l2_off == 0,
        H2=n_l2_on_l1_off >= 1,
        H3=h3 and n_l1 >= 1,
        H4=h4 and n_l2 >= 1,
        H5=h5 and len(states) >= 1,
        states=states,
    )


def brief(rec):
    return (
        f"{rec['variant']} e={rec['e']} {tuple(rec['pair'])} "
        f"reach={rec['n_reachable']} L1on_L2off={rec['n_L1_on_L2_off']} "
        f"L2on_L1off={rec['n_L2_on_L1_off']} "
        f"H1={rec['H1']} H2={rec['H2']} H3={rec['H3']} H4={rec['H4']} H5={rec['H5']}"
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
    scores = dict(
        H1=all(c["H1"] for c in cases),
        H2=all(c["H2"] for c in cases),
        H3=all(c["H3"] for c in cases),
        H4=all(c["H4"] for c in cases),
        H5=all(c["H5"] for c in cases),
    )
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
