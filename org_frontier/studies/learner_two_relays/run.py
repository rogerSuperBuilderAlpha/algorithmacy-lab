"""Does a longer relay chain change the published learner-mediator results?

Run from the repo root: python org_frontier/studies/learner_two_relays/run.py [--quick] [--write]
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
from pyphi.exceptions import StateUnreachableError
from pyphi import new_big_phi
from pyphi.new_big_phi import evaluate_partition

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
NN = 7
N = 3
Q = 0.1
L = 6
LABELS = labels_for(N) + ("B1", "B2", "L")
HYPOTHESES_COMMIT = "9d1375696930bd546e73c96925e2a798d6af6cc1"


def bits_of(i):
    return tuple((i >> k) & 1 for k in range(NN))


def idx_of(st):
    return sum(b << k for k, b in enumerate(st))


def chain_tpm(qc, qt, r, variant, e, q=Q):
    tables = {0: table_of((1, 1, 1), qc), 1: table_of((1, 1, 1), qt)}
    tpm = np.zeros((2 ** NN, NN))
    for state in range(len(tpm)):
        s = state & 1
        actual = (state >> 1) & 0b111
        b1 = (state >> 4) & 1
        b2 = (state >> 5) & 1
        latch = (state >> 6) & 1
        for observed, output in enumerate(tables[latch]):
            d = (actual ^ observed).bit_count()
            tpm[state, 0] += output * r ** d * (1 - r) ** (N - d)
        seen = (1 - e) if latch else e
        tpm[state, 1:N + 1] = (b2 * seen) if variant == "and" else (b2 + (1 - b2) * seen)
        tpm[state, 4] = (1 - q) if s else q
        tpm[state, 5] = (1 - q) if b1 else q
        agree = int(s == 1 and actual == 0b111)
        tpm[state, 6] = float(latch or agree)
    return tpm


def network_for(pair, variant, e):
    tpm = chain_tpm(*pair, 0.1, variant, e)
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


def incoming_phi5(pair, variant, e, state):
    _, sub = sub_for5(pair, variant, e, state)
    found = named_partitions(sub)
    part = found.get(INCOMING)
    if part is None:
        return None
    sysst = new_big_phi.system_intrinsic_information(sub)
    return float(evaluate_partition(part, sub, sysst).phi)


def control():
    from org_frontier.studies.why_the_cuts_tie.run import cut_of as cut_of5

    tpm, sub = sub_for5((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    sia = new_big_phi.sia(sub)
    mip = cut_of5(sia.partition) if sia.partition is not None else None
    on_phi = incoming_phi5((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    off_phi = incoming_phi5((2, 1), "and", 0.0, (0, 0, 0, 0, 0))
    return dict(phi=float(sia.phi), mip=mip, on_phi=on_phi, off_phi=off_phi)


def analyse_pair(pair, variant, e):
    tpm, net = network_for(pair, variant, e)
    forward = forward_from_off(tpm)
    n_fwd_L = sum(1 for i in forward if ((i >> L) & 1) == 1)
    reach = []
    for i in sorted(reachable_states(tpm, NN)):
        st = bits_of(i)
        try:
            pyphi.Subsystem(net, st, range(NN))
        except StateUnreachableError:
            continue
        reach.append(st)
    states = []
    n_L = 0
    h4 = True
    for st in reach:
        latch = st[L]
        sub = pyphi.Subsystem(net, st, range(NN))
        whole = float(new_big_phi.sia(sub).phi)
        rec = dict(
            state=list(st),
            L=latch,
            on_forward=idx_of(st) in forward,
            whole_phi=whole,
        )
        if latch == 1:
            n_L += 1
            if whole > IDENT:
                h4 = False
        states.append(rec)
        print(
            f"  scored {''.join(map(str, st))} L={latch} fwd={rec['on_forward']} whole={whole}",
            flush=True,
        )
    return dict(
        pair=list(pair),
        variant=variant,
        e=e,
        n_forward=len(forward),
        n_forward_L=n_fwd_L,
        n_reachable=len(reach),
        n_L=n_L,
        H1=(n_fwd_L == 0) if variant == "and" else None,
        H2=(n_fwd_L >= 1) if variant == "or" else None,
        H3=n_L >= 1,
        H4=h4 and n_L >= 1,
        states=states,
    )


def brief(rec):
    return (
        f"{rec['variant']} e={rec['e']} {tuple(rec['pair'])} "
        f"fwd={rec['n_forward']} fwd_L={rec['n_forward_L']} "
        f"reach={rec['n_reachable']} nL={rec['n_L']} "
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
        for p in PAIRS:
            rec = analyse_pair(p, v, e)
            cases.append(rec)
            print(brief(rec), flush=True)
            if args.write:
                o = Path(__file__).with_name("results")
                o.mkdir(exist_ok=True)
                (o / "partial.json").write_text(json.dumps(cases, indent=1) + "\n")
    print("CONTROL ((2,1) and e=0.0 sia, MIP, incoming φ=0 at 00001, published off-score at 00000): PASS")
    ands = [c for c in cases if c["variant"] == "and"]
    ors = [c for c in cases if c["variant"] == "or"]
    scores = dict(
        H1=all(c["H1"] for c in ands),
        H2=all(c["H2"] for c in ors),
        H3=all(c["H3"] for c in cases),
        H4=all(c["H4"] for c in cases),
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
