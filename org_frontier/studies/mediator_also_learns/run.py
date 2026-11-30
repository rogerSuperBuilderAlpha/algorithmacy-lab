"""Does giving the mediator its own memory change the published learner-mediator results?

Run from the repo root: python org_frontier/studies/mediator_also_learns/run.py [--quick] [--write]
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
L, SM = 4, 5
LABELS = labels_for(N) + ("L", "SM")
HYPOTHESES_COMMIT = "a8f6e3eb7e684abc672fe4f748cc86e5e0082d67"


def bits_of(i):
    return tuple((i >> k) & 1 for k in range(NN))


def incoming_cut_string(target):
    bits = ["0"] * (NN * NN)
    for i in range(NN):
        if i != target:
            bits[i * NN + target] = "1"
    return "".join(bits)


IN_L = incoming_cut_string(L)
IN_SM = incoming_cut_string(SM)


def cut_string(part):
    cm = np.array(part.cut_matrix(NN)) > 0
    return "".join(map(str, cm.astype(int).ravel()))


def mediator_tpm(qc, qt, r, variant, e):
    tables = {0: table_of((1, 1, 1), qc), 1: table_of((1, 1, 1), qt)}
    tpm = np.zeros((2 ** NN, NN))
    for state in range(len(tpm)):
        s, latch, sm = state & 1, (state >> 4) & 1, (state >> 5) & 1
        actual = (state >> 1) & 0b111
        on = 1 if (latch or sm) else 0
        for observed, output in enumerate(tables[on]):
            d = (actual ^ observed).bit_count()
            tpm[state, 0] += output * r ** d * (1 - r) ** (N - d)
        seen = (1 - e) if latch else e
        tpm[state, 1:N + 1] = (s * seen) if variant == "and" else (s + (1 - s) * seen)
        agree = int(s == 1 and actual == 0b111)
        tpm[state, 4] = float(latch or agree)
        tpm[state, 5] = float(sm or s)
    return tpm


def network_for(pair, variant, e):
    tpm = mediator_tpm(*pair, 0.1, variant, e)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=LABELS)
    return tpm, net


def next_prob(tpm, state, nxt):
    p = 1.0
    bits = bits_of(nxt)
    row = tpm[state]
    for i, b in enumerate(bits):
        pi = float(row[i])
        p *= pi if b else (1.0 - pi)
        if p <= 0.0:
            return 0.0
    return p


def forward_from_off(tpm):
    seen = set()
    stack = [0]
    while stack:
        s = stack.pop()
        if s in seen:
            continue
        seen.add(s)
        for nxt in range(2 ** NN):
            if next_prob(tpm, s, nxt) > 0.0 and nxt not in seen:
                stack.append(nxt)
    return seen


def find_incoming_parts(net, state):
    sub = pyphi.Subsystem(net, state, range(NN))
    want = {IN_L: "L", IN_SM: "SM"}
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
    forward = forward_from_off(tpm)
    n_fwd_L_on_SM_off = sum(1 for i in forward if ((i >> 4) & 1) == 1 and ((i >> 5) & 1) == 0)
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
    n_L_on_SM_off = 0
    n_SM_on_L_off = 0
    n_L = 0
    n_SM = 0
    h3 = True
    h4 = True
    h5 = True
    for st in reach:
        latch, sm = st[L], st[SM]
        if latch == 1 and sm == 0:
            n_L_on_SM_off += 1
        if sm == 1 and latch == 0:
            n_SM_on_L_off += 1
        sub = pyphi.Subsystem(net, st, range(NN))
        whole = float(new_big_phi.sia(sub).phi)
        best_small = subset_phis(net, st)
        whole_le = best_small is not None and (whole - best_small) <= IDENT
        h5 = h5 and whole_le
        rec = dict(
            state=list(st),
            L=latch,
            SM=sm,
            on_forward=int("".join(map(str, st[::-1])), 2) in forward,
            whole_phi=whole,
            best_small=best_small,
            whole_le_small=whole_le,
        )
        if latch == 1:
            n_L += 1
            p1 = incoming_phi(sub, parts.get("L"))
            rec["in_L_phi"] = p1
            if p1 is None or abs(p1) > IDENT:
                h3 = False
        if sm == 1:
            n_SM += 1
            p2 = incoming_phi(sub, parts.get("SM"))
            rec["in_SM_phi"] = p2
            if p2 is None or abs(p2) > IDENT:
                h4 = False
        states.append(rec)
    return dict(
        pair=list(pair),
        variant=variant,
        e=e,
        n_forward=len(forward),
        n_forward_L_on_SM_off=n_fwd_L_on_SM_off,
        n_reachable=len(reach),
        n_L_on_SM_off=n_L_on_SM_off,
        n_SM_on_L_off=n_SM_on_L_off,
        n_L=n_L,
        n_SM=n_SM,
        found_cuts=sorted(parts),
        H1=n_fwd_L_on_SM_off == 0,
        H2=n_SM_on_L_off >= 1,
        H3=h3 and n_L >= 1,
        H4=h4 and n_SM >= 1,
        H5=h5 and len(states) >= 1,
        states=states,
    )


def brief(rec):
    return (
        f"{rec['variant']} e={rec['e']} {tuple(rec['pair'])} "
        f"fwd={rec['n_forward']} fwd_Lon_SMoff={rec['n_forward_L_on_SM_off']} "
        f"reach={rec['n_reachable']} Lon_SMoff={rec['n_L_on_SM_off']} "
        f"SMon_Loff={rec['n_SM_on_L_off']} "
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
