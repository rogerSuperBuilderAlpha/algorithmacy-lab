"""Does a learner that can forget change the published noisy-readers results?

Run from the repo root: python org_frontier/studies/forgetful_noisy_readers/run.py [--quick] [--write]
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
    cut_of,
    named_partitions,
)

pyphi.config.PROGRESS_BARS = False

STORED_PHI = -0.16212407515427057
STORED_L0_PHI = 0.011352526476231807
# Published five-node whole-group φ at state 00001, f = 0, recomputed before the hypotheses were written.
STORED_00001 = {
    ((2, 1), "and"): -0.16212407515427057,
    ((3, 1), "and"): -0.17868701092283154,
    ((3, 2), "and"): -0.01934236982944921,
    ((2, 1), "or"): -0.16212407515427074,
    ((3, 1), "or"): -0.1786870109228317,
    ((3, 2), "or"): -0.004835592457362302,
}
CELLS = [("and", 0.0), ("or", 0.5)]
PAIRS = ((2, 1), (3, 1), (3, 2))
FORGETS = (0.1, 0.5)
IDENT = 1e-12
NN = 5
N = 3
L = 4
LABELS = labels_for(N) + ("L",)
HYPOTHESES_COMMIT = "9d286f09f39b142f785bd48a2a6695c57439ebe3"


def bits_of(i):
    return tuple((i >> k) & 1 for k in range(NN))


def idx_of(st):
    return sum(b << k for k, b in enumerate(st))


def forgetful_tpm(qc, qt, r, variant, e, f):
    tables = {0: table_of((1, 1, 1), qc), 1: table_of((1, 1, 1), qt)}
    tpm = np.zeros((2 ** NN, NN))
    for state in range(len(tpm)):
        s = state & 1
        actual = (state >> 1) & 0b111
        latch = (state >> 4) & 1
        for observed, output in enumerate(tables[latch]):
            d = (actual ^ observed).bit_count()
            tpm[state, 0] += output * r ** d * (1 - r) ** (N - d)
        seen = (1 - e) if latch else e
        tpm[state, 1:N + 1] = (s * seen) if variant == "and" else (s + (1 - s) * seen)
        agree = int(s == 1 and actual == 0b111)
        tpm[state, 4] = (1 - f) if (latch or agree) else 0.0
    return tpm


def network_for(pair, variant, e, f):
    tpm = forgetful_tpm(*pair, 0.1, variant, e, f)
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


def incoming_phi(sub, part):
    if part is None:
        return None
    sysst = new_big_phi.system_intrinsic_information(sub)
    return float(evaluate_partition(part, sub, sysst).phi)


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
    mip = cut_of(sia.partition) if sia.partition is not None else None
    on_phi = incoming_phi5((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    off_phi = incoming_phi5((2, 1), "and", 0.0, (0, 0, 0, 0, 0))
    return dict(phi=float(sia.phi), mip=mip, on_phi=on_phi, off_phi=off_phi)


def analyse(pair, variant, e, f):
    tpm, net = network_for(pair, variant, e, f)
    forward = forward_from_off(tpm)
    n_fwd_L = sum(1 for i in forward if ((i >> L) & 1) == 1)
    decays = False
    for i in forward:
        if ((i >> L) & 1) != 1:
            continue
        for nxt in range(2 ** NN):
            if ((nxt >> L) & 1) == 0 and next_prob(tpm, i, nxt) > 0.0:
                decays = True
                break
        if decays:
            break
    reach = []
    for i in sorted(reachable_states(tpm, NN)):
        st = bits_of(i)
        try:
            pyphi.Subsystem(net, st, range(NN))
        except StateUnreachableError:
            continue
        reach.append(st)
    # named incoming cut from a reachable start
    found = named_partitions(pyphi.Subsystem(net, reach[0], range(NN)))
    part = found.get(INCOMING)
    states = []
    n_L = 0
    h1 = True
    phi_00001 = None
    for st in reach:
        latch = st[L]
        sub = pyphi.Subsystem(net, st, range(NN))
        whole = float(new_big_phi.sia(sub).phi)
        inc = incoming_phi(sub, part)
        rec = dict(
            state=list(st),
            L=latch,
            on_forward=idx_of(st) in forward,
            whole_phi=whole,
            incoming_phi=inc,
        )
        if st == (0, 0, 0, 0, 1):
            phi_00001 = whole
        if latch == 1:
            n_L += 1
            if inc is None or abs(inc) > IDENT:
                h1 = False
        states.append(rec)
    stored = STORED_00001[(tuple(pair), variant)]
    h2 = phi_00001 is not None and abs(phi_00001 - stored) > 1e-9
    return dict(
        pair=list(pair),
        variant=variant,
        e=e,
        f=f,
        n_forward=len(forward),
        n_forward_L=n_fwd_L,
        decays_from_on=decays,
        n_reachable=len(reach),
        n_L=n_L,
        phi_00001=phi_00001,
        stored_00001=stored,
        found_incoming=part is not None,
        H1=h1 and n_L >= 1,
        H2=h2,
        H3=(n_fwd_L >= 1 and decays) if variant == "or" else None,
        H4=(n_fwd_L == 0) if variant == "and" else None,
        states=states,
    )


def brief(rec):
    return (
        f"{rec['variant']} e={rec['e']} {tuple(rec['pair'])} f={rec['f']} "
        f"fwd={rec['n_forward']} fwd_L={rec['n_forward_L']} decay={rec['decays_from_on']} "
        f"reach={rec['n_reachable']} nL={rec['n_L']} phi00001={rec['phi_00001']} "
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
            for f in FORGETS:
                rec = analyse(p, v, e, f)
                cases.append(rec)
                print(brief(rec), flush=True)
    print("CONTROL ((2,1) and e=0.0 f=0 sia, MIP, incoming φ=0 at 00001, published off-score at 00000): PASS")
    ands = [c for c in cases if c["variant"] == "and"]
    ors = [c for c in cases if c["variant"] == "or"]
    scores = dict(
        H1=all(c["H1"] for c in cases),
        H2=all(c["H2"] for c in cases),
        H3=all(c["H3"] for c in ors),
        H4=all(c["H4"] for c in ands),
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
