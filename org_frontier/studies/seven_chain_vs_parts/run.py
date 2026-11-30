"""Does the seven-person two-relay group ever outscore every pair and every single person?

Run from the repo root: python org_frontier/studies/seven_chain_vs_parts/run.py [--quick] [--write]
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
    CELLS,
    NN,
    PAIRS,
    network_for,
)
from org_frontier.studies.learner_two_relays.run import control as control5  # noqa: E402
from org_frontier.studies.why_the_cuts_tie.run import TWO_WAY  # noqa: E402

pyphi.config.PROGRESS_BARS = False

HYPOTHESES_COMMIT = "ad23dc8984b9c845888a2dc611efde1be7e1f3b0"
STORED_PHI = -0.16212407515427057
STORED_OFF = 0.0
STORED_ON = -0.1313205008749592
IDENT = 1e-12
STATES = (
    (0, 0, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 0, 0, 1),
    (1, 1, 1, 1, 1, 1, 1),
)
LABELS = ("S", "P1", "P2", "P3", "B1", "B2", "L")


def part_name(idxs):
    return "+".join(LABELS[i] for i in idxs)


def phi_of(net, state, nodes):
    sub = pyphi.Subsystem(net, state, nodes)
    return float(new_big_phi.sia(sub).phi)


def score_state(pair, variant, e, state):
    _, net = network_for(pair, variant, e)
    try:
        pyphi.Subsystem(net, state, range(NN))
    except StateUnreachableError:
        return dict(
            pair=list(pair),
            variant=variant,
            e=e,
            state=list(state),
            buildable=False,
        )
    whole = phi_of(net, state, range(NN))
    parts = []
    for k in (1, 2):
        for idxs in itertools.combinations(range(NN), k):
            phi = phi_of(net, state, idxs)
            parts.append(dict(nodes=list(idxs), name=part_name(idxs), k=k, phi=phi))
    max_part = max(parts, key=lambda p: p["phi"])
    outscores = whole > max_part["phi"] + IDENT
    return dict(
        pair=list(pair),
        variant=variant,
        e=e,
        state=list(state),
        buildable=True,
        whole_phi=whole,
        parts=parts,
        max_part=max_part,
        outscores_every_part=outscores,
        some_part_strictly_greater=max_part["phi"] > whole + IDENT,
    )


def brief(rec):
    if not rec.get("buildable"):
        return (
            f"{rec['variant']} e={rec['e']} {tuple(rec['pair'])} "
            f"state={''.join(map(str, rec['state']))} UNBUILDABLE"
        )
    mp = rec["max_part"]
    return (
        f"{rec['variant']} e={rec['e']} {tuple(rec['pair'])} "
        f"state={''.join(map(str, rec['state']))} "
        f"whole={rec['whole_phi']} max_part={mp['name']}:{mp['phi']} "
        f"outscores={rec['outscores_every_part']} "
        f"part_gt_whole={rec['some_part_strictly_greater']}"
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

    gate0 = score_state((2, 1), "and", 0.0, STATES[0])
    gate1 = score_state((2, 1), "and", 0.0, STATES[1])
    print("GATE0 " + brief(gate0), flush=True)
    print("GATE1 " + brief(gate1), flush=True)
    if (
        not gate0.get("buildable")
        or abs(gate0["whole_phi"] - STORED_OFF) > 1e-9
        or not gate1.get("buildable")
        or abs(gate1["whole_phi"] - STORED_ON) > 1e-9
    ):
        msg = (
            f"CONTROL failed: 0000000 whole={gate0.get('whole_phi')} "
            f"0000001 whole={gate1.get('whole_phi')}"
        )
        if args.write:
            Path(__file__).with_name("FAILED_CONTROL.md").write_text(msg + "\n")
        raise SystemExit(msg)

    cases = []
    for variant, e in CELLS:
        for pair in PAIRS:
            for st in STATES:
                # reuse the already-scored tight (2,1) gates
                if variant == "and" and e == 0.0 and tuple(pair) == (2, 1) and st == STATES[0]:
                    rec = gate0
                elif variant == "and" and e == 0.0 and tuple(pair) == (2, 1) and st == STATES[1]:
                    rec = gate1
                else:
                    rec = score_state(pair, variant, e, st)
                cases.append(rec)
                print(brief(rec), flush=True)

    print("CONTROL (five-node sia, MIP, incoming φ=0; seven-node 0000000 and 0000001): PASS")
    built = [c for c in cases if c.get("buildable")]
    h1 = bool(built) and all(not c["outscores_every_part"] for c in built)
    on_cases = [c for c in built if tuple(c["state"]) == STATES[1]]
    h2 = bool(on_cases) and all(c["some_part_strictly_greater"] for c in on_cases)
    h3 = len(built) == 18
    tight_off = [
        c
        for c in built
        if c["variant"] == "and" and c["e"] == 0.0 and tuple(c["state"]) == STATES[0]
    ]
    h4 = len(tight_off) == 3 and all(abs(c["whole_phi"]) <= IDENT for c in tight_off)
    allon = [c for c in built if tuple(c["state"]) == STATES[2]]
    h5 = len(allon) == 6 and all(abs(c["whole_phi"]) <= IDENT for c in allon)
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5)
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
