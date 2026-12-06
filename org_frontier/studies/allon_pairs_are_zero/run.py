"""At everyone-on, does every pair also score exactly 0?

Run from the repo root: python org_frontier/studies/allon_pairs_are_zero/run.py [--quick] [--write]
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

HYPOTHESES_COMMIT = "a9eaecddf57a9ab11b8c967a9d469e7dbbedfa7e"
STORED_PHI = -0.16212407515427057
IDENT = 1e-12
STATE = (1, 1, 1, 1, 1, 1, 1)
LABELS = ("S", "P1", "P2", "P3", "B1", "B2", "L")


def part_name(idxs):
    return "+".join(LABELS[i] for i in idxs)


def phi_of(net, state, nodes):
    sub = pyphi.Subsystem(net, state, nodes)
    return float(new_big_phi.sia(sub).phi)


def score_cell(pair, variant, e):
    _, net = network_for(pair, variant, e)
    try:
        pyphi.Subsystem(net, STATE, range(NN))
    except StateUnreachableError:
        return dict(
            pair=list(pair),
            variant=variant,
            e=e,
            state=list(STATE),
            buildable=False,
        )
    whole = phi_of(net, STATE, range(NN))
    singles = []
    pairs = []
    for k, bucket in ((1, singles), (2, pairs)):
        for idxs in itertools.combinations(range(NN), k):
            bucket.append(
                dict(nodes=list(idxs), name=part_name(idxs), k=k, phi=phi_of(net, STATE, idxs))
            )
    return dict(
        pair=list(pair),
        variant=variant,
        e=e,
        state=list(STATE),
        buildable=True,
        whole_phi=whole,
        singles=singles,
        pairs=pairs,
        all_pairs_zero=all(abs(p["phi"]) <= IDENT for p in pairs),
        all_singles_zero=all(abs(s["phi"]) <= IDENT for s in singles),
        whole_zero=abs(whole) <= IDENT,
    )


def brief(rec):
    if not rec.get("buildable"):
        return (
            f"{rec['variant']} e={rec['e']} {tuple(rec['pair'])} "
            f"state=1111111 UNBUILDABLE"
        )
    return (
        f"{rec['variant']} e={rec['e']} {tuple(rec['pair'])} "
        f"state=1111111 whole={rec['whole_phi']} "
        f"pairs_zero={rec['all_pairs_zero']} singles_zero={rec['all_singles_zero']}"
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

    gate = score_cell((2, 1), "and", 0.0)
    print("GATE " + brief(gate), flush=True)
    if not gate.get("buildable") or not gate["whole_zero"]:
        msg = f"CONTROL failed: tight (2,1) 1111111 whole={gate.get('whole_phi')}"
        if args.write:
            Path(__file__).with_name("FAILED_CONTROL.md").write_text(msg + "\n")
        raise SystemExit(msg)

    cases = []
    for variant, e in CELLS:
        for pair in PAIRS:
            if variant == "and" and e == 0.0 and tuple(pair) == (2, 1):
                rec = gate
            else:
                rec = score_cell(pair, variant, e)
            cases.append(rec)
            print(brief(rec), flush=True)

    print("CONTROL (five-node sia, MIP, incoming φ=0; seven-node 1111111): PASS")
    built = [c for c in cases if c.get("buildable")]
    h1 = len(built) == 6 and all(c["all_pairs_zero"] for c in built)
    h2 = len(built) == 6 and all(c["whole_zero"] for c in built)
    h3 = len(built) == 6 and all(c["all_singles_zero"] for c in built)
    tight = [c for c in built if c["variant"] == "and" and c["e"] == 0.0]
    loose = [c for c in built if not (c["variant"] == "and" and c["e"] == 0.0)]
    h4 = h1 and len(tight) == 3 and len(loose) == 3
    h5 = len(built) == 6
    verdicts = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5)
    for k, v in verdicts.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}", flush=True)

    payload = dict(
        study="allon_pairs_are_zero",
        hypotheses_commit=HYPOTHESES_COMMIT,
        pyphi=version("pyphi"),
        ident=IDENT,
        state=list(STATE),
        control=dict(phi=ctl["phi"], mip=ctl["mip"], incoming_on=float(ctl["on_phi"])),
        cases=cases,
        verdicts=verdicts,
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
