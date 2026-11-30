"""Why do the two-way cut and the outgoing-only cut have the same score?

Run from the repo root: python org_frontier/studies/why_the_cuts_tie/run.py [--quick] [--write]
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

from pyphi import config, new_big_phi  # noqa: E402
from pyphi.new_big_phi import evaluate_partition, system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.learner_on_negative_phi.run import (  # noqa: E402
    gid_product,
    ria_record,
)
from org_frontier.studies.noisy_readers.run import NN  # noqa: E402
from org_frontier.studies.quota_equality_cause.run import sub_for  # noqa: E402

TWO_WAY = "0000100001000010000111110"
OUTGOING = "0000000000000000000011110"
INCOMING = "0000100001000010000100000"
STORED_PHI = -0.16212407515427057
CELLS = [("and", 0.0, (0, 0, 0, 0, 1)), ("or", 0.5, (0, 0, 0, 0, 1))]
NEG = ((2, 1), (3, 1), (3, 2))
IDENT = 1e-12
CUTS = {"two_way": TWO_WAY, "outgoing": OUTGOING, "incoming": INCOMING}


def cut_of(part):
    cm = np.array(part.cut_matrix(NN)) > 0
    return "".join(map(str, cm.astype(int).ravel()))


def named_partitions(sub):
    found = {}
    want = set(CUTS.values())
    for part in system_partitions(
        sub.node_indices,
        node_labels=sub.node_labels,
        partition_scheme=config.SYSTEM_PARTITION_TYPE,
    ):
        c = cut_of(part)
        if c in want and c not in found:
            found[c] = part
        if len(found) == len(want):
            break
    return found


def side_pack(ria):
    rec = ria_record(ria)
    gid = gid_product(ria)
    rec["forward"] = gid["forward"]
    rec["partitioned"] = gid["partitioned"]
    return rec


def maxdiff(a, b):
    if a is None or b is None:
        return None
    aa = np.asarray(a, dtype=float).reshape(-1)
    bb = np.asarray(b, dtype=float).reshape(-1)
    if aa.size != bb.size:
        return float("inf")
    if aa.size == 0:
        return 0.0
    return float(np.max(np.abs(aa - bb)))


def side_identity(a, b):
    """Forward, partitioned, and selectivity identical to IDENT."""
    if a is None or b is None:
        return dict(ok=False, forward=None, partitioned=None, selectivity=None)
    fd = maxdiff(a.get("forward"), b.get("forward"))
    pd = maxdiff(a.get("partitioned"), b.get("partitioned"))
    sa, sb = a.get("selectivity"), b.get("selectivity")
    if sa is None or sb is None:
        sd = None
        sel_ok = False
    else:
        sd = abs(float(sa) - float(sb))
        sel_ok = sd <= IDENT
    ok = fd is not None and fd <= IDENT and pd is not None and pd <= IDENT and sel_ok
    return dict(ok=ok, forward=fd, partitioned=pd, selectivity=sd)


def pack_ev(ev):
    return dict(
        phi=float(ev.phi),
        cause=side_pack(ev.cause),
        effect=side_pack(ev.effect),
    )


def sia_control():
    tpm, sub = sub_for((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    sia = new_big_phi.sia(sub)
    mip = cut_of(sia.partition) if sia.partition is not None else None
    found = named_partitions(sub)
    sysst = new_big_phi.system_intrinsic_information(sub)
    evs = {}
    for name, cut in (("two_way", TWO_WAY), ("outgoing", OUTGOING)):
        part = found.get(cut)
        evs[name] = None if part is None else float(evaluate_partition(part, sub, sysst).phi)
    return dict(phi=float(sia.phi), mip=mip, evs=evs, found=sorted(found))


def analyse(pair, variant, e, state):
    tpm, sub = sub_for(pair, variant, e, state)
    found = named_partitions(sub)
    sysst = new_big_phi.system_intrinsic_information(sub)
    parts = {}
    for name, cut in CUTS.items():
        part = found.get(cut)
        if part is None:
            parts[name] = dict(missing=True, cut=cut)
            continue
        ev = evaluate_partition(part, sub, sysst)
        rec = pack_ev(ev)
        rec["cut"] = cut
        rec["missing"] = False
        parts[name] = rec
    cmp_cause = side_identity(parts["two_way"].get("cause"), parts["outgoing"].get("cause"))
    cmp_effect = side_identity(parts["two_way"].get("effect"), parts["outgoing"].get("effect"))
    inc_cause_p = maxdiff(
        (parts["two_way"].get("cause") or {}).get("partitioned"),
        (parts["incoming"].get("cause") or {}).get("partitioned"),
    )
    inc_effect_p = maxdiff(
        (parts["two_way"].get("effect") or {}).get("partitioned"),
        (parts["incoming"].get("effect") or {}).get("partitioned"),
    )
    tw_phi = parts["two_way"].get("phi")
    inc_phi = parts["incoming"].get("phi")
    if tw_phi is None or inc_phi is None:
        inc_phi_diff = None
    else:
        inc_phi_diff = abs(float(tw_phi) - float(inc_phi))
    return dict(
        variant=variant,
        e=e,
        state=list(state),
        pair=list(pair),
        parts=parts,
        two_way_vs_outgoing=dict(cause=cmp_cause, effect=cmp_effect),
        incoming_vs_two_way=dict(
            cause_partitioned=inc_cause_p,
            effect_partitioned=inc_effect_p,
            differs_on_a_partitioned=(
                inc_cause_p is not None
                and inc_effect_p is not None
                and (inc_cause_p > IDENT or inc_effect_p > IDENT)
            ),
            phi_diff=inc_phi_diff,
        ),
    )


def brief(rec):
    tw = rec["parts"]["two_way"]
    og = rec["parts"]["outgoing"]
    inc = rec["parts"]["incoming"]
    c, e = rec["two_way_vs_outgoing"]["cause"], rec["two_way_vs_outgoing"]["effect"]
    iv = rec["incoming_vs_two_way"]
    return (
        f"({rec['pair'][0]},{rec['pair'][1]}) {rec['variant']} e={rec['e']} "
        f"state={''.join(map(str, rec['state']))} "
        f"two_way={tw.get('phi')} outgoing={og.get('phi')} incoming={inc.get('phi')} "
        f"cause_ident={c['ok']} effect_ident={e['ok']} "
        f"incoming_part_differs={iv['differs_on_a_partitioned']} incoming_phi_diff={iv['phi_diff']}"
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    ctl = sia_control()
    ev_tw, ev_og = ctl["evs"].get("two_way"), ctl["evs"].get("outgoing")
    if (
        abs(ctl["phi"] - STORED_PHI) > 1e-9
        or ctl.get("mip") != TWO_WAY
        or ev_tw is None
        or ev_og is None
        or abs(ev_tw - STORED_PHI) > 1e-9
        or abs(ev_og - STORED_PHI) > 1e-9
    ):
        msg = (
            f"CONTROL failed: sia phi={ctl['phi']} mip={ctl['mip']} "
            f"eval two_way={ev_tw} outgoing={ev_og} vs stored {STORED_PHI} cut {TWO_WAY}"
        )
        if args.write:
            Path(__file__).with_name("FAILED_CONTROL.md").write_text(msg + "\n")
        raise SystemExit(msg)
    print(
        f"(2,1) and e=0.0 state=00001 full-group phi={ctl['phi']:.6f} mip={ctl['mip']}",
        flush=True,
    )
    if args.quick:
        return
    cases = []
    for v, e, st in CELLS:
        for p in NEG:
            rec = analyse(p, v, e, st)
            cases.append(rec)
            print(brief(rec), flush=True)
    print("CONTROL ((2,1) and e=0.0 state 00001 sia and both named cuts recover stored phi): PASS")
    h1 = bool(cases) and all(c["two_way_vs_outgoing"]["cause"]["ok"] for c in cases)
    h2 = bool(cases) and all(c["two_way_vs_outgoing"]["effect"]["ok"] for c in cases)
    h3 = bool(cases) and all(c["incoming_vs_two_way"]["differs_on_a_partitioned"] for c in cases)
    h4 = bool(cases) and all(
        c["incoming_vs_two_way"]["phi_diff"] is not None
        and c["incoming_vs_two_way"]["phi_diff"] > IDENT
        for c in cases
    )
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4)
    for h, s in scores.items():
        print(f"{h}: {'SUPPORTED' if s else 'REFUTED'}")
    if args.write:
        o = Path(__file__).with_name("results")
        o.mkdir(exist_ok=True)
        payload = dict(
            pyphi_version=version("pyphi"),
            hypotheses_commit="7b2c4613a5970d5296f46a673789497963d447a5",
            hypotheses={h: ("SUPPORTED" if s else "REFUTED") for h, s in scores.items()},
            cases=cases,
        )
        (o / "results.json").write_text(json.dumps(payload, indent=1) + "\n")


if __name__ == "__main__":
    main()
