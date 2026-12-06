"""Which other tight-cell learner-on states also score exactly 0?

Run from the repo root: python org_frontier/studies/tight_other_zeros/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md.
"""
import argparse
import itertools
import json
import os
import sys
from importlib.metadata import version
from pathlib import Path

import pyphi
from pyphi import new_big_phi
from pyphi.exceptions import StateUnreachableError

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.learner_two_relays.run import (  # noqa: E402
    NN,
    PAIRS,
    network_for,
)
from org_frontier.studies.learner_two_relays.run import control as control5  # noqa: E402
from org_frontier.studies.why_the_cuts_tie.run import TWO_WAY  # noqa: E402

pyphi.config.PROGRESS_BARS = False

HYPOTHESES_COMMIT = "f98a3036f9c71975e7bccdcf6ffa49f58d9aa661"
STORED_PHI = -0.16212407515427057
IDENT = 1e-12
NAMED = {
    (1, 1, 1, 1, 0, 0, 1),  # 1111001
    (1, 1, 1, 1, 1, 0, 1),  # 1111101
    (1, 1, 1, 1, 0, 1, 1),  # 1111011
    (1, 1, 1, 1, 1, 1, 1),  # 1111111
}
GATE_STATE = (1, 1, 1, 1, 1, 1, 1)


def bits(state):
    return "".join(str(int(b)) for b in state)


def l_on_states():
    for flags in itertools.product((0, 1), repeat=6):
        yield flags + (1,)


def parties_unanimous(state):
    p = state[1:4]
    return p == (0, 0, 0) or p == (1, 1, 1)


def parties_all_off(state):
    return state[1:4] == (0, 0, 0)


def mediator_off_parties_on(state):
    return state[0] == 0 and state[1:4] == (1, 1, 1)


def phi_whole(net, state):
    sub = pyphi.Subsystem(net, state, range(NN))
    return float(new_big_phi.sia(sub).phi)


def score_state(pair, state):
    _, net = network_for(pair, "and", 0.0)
    try:
        pyphi.Subsystem(net, state, range(NN))
    except StateUnreachableError:
        return dict(
            pair=list(pair),
            variant="and",
            e=0.0,
            state=list(state),
            bits=bits(state),
            buildable=False,
            named=tuple(state) in NAMED,
            parties_unanimous=parties_unanimous(state),
            parties_all_off=parties_all_off(state),
            mediator_off_parties_on=mediator_off_parties_on(state),
        )
    whole = phi_whole(net, state)
    return dict(
        pair=list(pair),
        variant="and",
        e=0.0,
        state=list(state),
        bits=bits(state),
        buildable=True,
        whole_phi=whole,
        exactly_zero=abs(whole) <= IDENT,
        named=tuple(state) in NAMED,
        parties_unanimous=parties_unanimous(state),
        parties_all_off=parties_all_off(state),
        mediator_off_parties_on=mediator_off_parties_on(state),
    )


def brief(rec):
    if not rec.get("buildable"):
        return f"{tuple(rec['pair'])} state={rec['bits']} UNBUILDABLE"
    return (
        f"{tuple(rec['pair'])} state={rec['bits']} whole={rec['whole_phi']} "
        f"zero={rec['exactly_zero']} named={rec['named']} "
        f"unanimous={rec['parties_unanimous']}"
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

    gate = score_state((2, 1), GATE_STATE)
    print("GATE " + brief(gate), flush=True)
    if not gate.get("buildable") or not gate["exactly_zero"]:
        msg = f"CONTROL failed: tight (2,1) 1111111 whole={gate.get('whole_phi')}"
        if args.write:
            Path(__file__).with_name("FAILED_CONTROL.md").write_text(msg + "\n")
        raise SystemExit(msg)

    cases = []
    for pair in PAIRS:
        for st in l_on_states():
            if tuple(pair) == (2, 1) and st == GATE_STATE:
                rec = gate
            else:
                rec = score_state(pair, st)
            cases.append(rec)
            print(brief(rec), flush=True)

    print("CONTROL (five-node sia, MIP, incoming φ=0; seven-node 1111111): PASS")
    built = [c for c in cases if c.get("buildable")]

    def per_pair(pred, require_zero=True):
        ok = True
        seen = 0
        for pair in PAIRS:
            group = [c for c in built if tuple(c["pair"]) == tuple(pair) and pred(c)]
            seen += len(group)
            if require_zero and (not group or not all(c["exactly_zero"] for c in group)):
                ok = False
        return ok, seen

    h1, n1 = per_pair(lambda c: c["named"])
    h2, n2 = per_pair(lambda c: c["parties_all_off"])
    h3, n3 = per_pair(lambda c: c["mediator_off_parties_on"])
    other_zeros = [c for c in built if c["exactly_zero"] and not c["parties_unanimous"]]
    h4 = not other_zeros
    zero_sets = []
    for pair in PAIRS:
        zero_sets.append(
            frozenset(c["bits"] for c in built if tuple(c["pair"]) == tuple(pair) and c["exactly_zero"])
        )
    h5 = len(zero_sets) == 3 and len(set(zero_sets)) == 1
    verdicts = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5)
    for k, v in verdicts.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}", flush=True)
    print(
        f"counts named={n1} all_off={n2} med_off_parties_on={n3} "
        f"built={len(built)} other_zeros={len(other_zeros)}",
        flush=True,
    )

    payload = dict(
        study="tight_other_zeros",
        hypotheses_commit=HYPOTHESES_COMMIT,
        pyphi=version("pyphi"),
        ident=IDENT,
        control=dict(phi=ctl["phi"], mip=ctl["mip"], incoming_on=float(ctl["on_phi"])),
        cases=cases,
        verdicts=verdicts,
        counts=dict(
            named=n1,
            parties_all_off=n2,
            mediator_off_parties_on=n3,
            built=len(built),
            other_zeros=len(other_zeros),
        ),
        other_zero_states=[c["bits"] for c in other_zeros],
        zero_states_by_pair={
            str(tuple(pair)): sorted(
                c["bits"]
                for c in built
                if tuple(c["pair"]) == tuple(pair) and c["exactly_zero"]
            )
            for pair in PAIRS
        },
    )
    text = json.dumps(payload, indent=2) + "\n"
    print(text)
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(text)
        print(f"wrote {out / 'results.json'}", flush=True)


if __name__ == "__main__":
    main()
