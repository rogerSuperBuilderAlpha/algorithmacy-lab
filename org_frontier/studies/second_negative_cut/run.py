"""What is the other negative cut when the learner is on?

Run from the repo root: python org_frontier/studies/second_negative_cut/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Each case is saved to /workspace/partials (or $PARTIALS) and reused on a rerun.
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

import pyphi  # noqa: E402
from pyphi import config, new_big_phi  # noqa: E402
from pyphi.new_big_phi import evaluate_partition, system_partitions  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.noisy_readers.run import NN  # noqa: E402
from org_frontier.studies.quota_equality_cause.run import LS, sub_for  # noqa: E402

pyphi.config.PROGRESS_BARS = False

MIP = "0000100001000010000111110"
INCOMING = "0000100001000010000100000"
OUTGOING = "0000000000000000000011110"
STORED_PHI = -0.16212407515427057
CELLS = [("and", 0.0, (0, 0, 0, 0, 1)), ("or", 0.5, (0, 0, 0, 0, 1))]
NEG = ((2, 1), (3, 1), (3, 2))


def units_of(cut):
    """Unit split implied by a 5x5 0/1 cut string: nodes with any cut edge between them are separated."""
    cm = np.array([int(b) for b in cut]).reshape(NN, NN)
    # For a bipartition recorded as cut_matrix, a 1 at [i,j] means i's edge to j is cut,
    # which in the standard MIP means i and j are in different parts.
    # Recover parts from the published form: last column / last row pattern.
    # More generally, two nodes are in the same part if there is no cut edge either way
    # that would be required by a complete split... Use connected components of the
    # "uncut-complete-graph minus cut edges" is messy. The studies record the PyPhi
    # partition string as well; we also test same-split by: cut edges only involve L (index 4)
    # versus the others. That is the operational meaning of "{S,P1,P2,P3} / {L}".
    others = list(range(4))
    only_L = True
    for i in range(NN):
        for j in range(NN):
            if cm[i, j] and not ((i == 4 and j in others) or (j == 4 and i in others)):
                only_L = False
    return only_L


def sia_only(pair, variant, e, state):
    tpm, sub = sub_for(pair, variant, e, state)
    if sum(1 << i for i, b in enumerate(state)) not in set(reachable_states(tpm, NN)):
        return dict(reachable=False)
    sia = new_big_phi.sia(sub)
    if sia.partition is None:
        mip_cut = None
    else:
        cm = np.array(sia.partition.cut_matrix(NN)) > 0
        mip_cut = "".join(map(str, cm.astype(int).ravel()))
    return dict(reachable=True, phi=float(sia.phi), mip_cut=mip_cut)


def analyse(pair, variant, e, state):
    rec = sia_only(pair, variant, e, state)
    if not rec.get("reachable"):
        return rec
    tpm, sub = sub_for(pair, variant, e, state)
    sysst = new_big_phi.system_intrinsic_information(sub)
    negs = []
    n = 0
    for part in system_partitions(
        sub.node_indices, node_labels=sub.node_labels,
        partition_scheme=config.SYSTEM_PARTITION_TYPE,
    ):
        ev = evaluate_partition(part, sub, sysst)
        n += 1
        if ev.phi < -1e-12:
            cm = np.array(part.cut_matrix(NN)) > 0
            cut = "".join(map(str, cm.astype(int).ravel()))
            negs.append(dict(
                phi=float(ev.phi),
                cut=cut,
                cuts_LS=bool(cm[LS]),
                isolates_L=units_of(cut),
                partition=str(part),
            ))
    negs.sort(key=lambda x: x["phi"])
    return dict(
        reachable=True,
        variant=variant,
        e=e,
        state=list(state),
        pair=list(pair),
        phi=rec['phi'],
        mip_cut=rec['mip_cut'],
        n_partitions=n,
        n_neg=len(negs),
        negatives=negs,
    )


def cached(pair, variant, e, state, pdir):
    f = pdir / f"secneg_{variant}_{e}_{''.join(map(str, state))}_{pair[0]}{pair[1]}.json"
    if f.exists():
        return json.loads(f.read_text())
    rec = analyse(pair, variant, e, state)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(rec))
    return rec


def second_of(rec):
    negs = [n for n in rec.get("negatives", []) if n["cut"] != MIP]
    return negs[0] if len(negs) == 1 else None


def brief(rec):
    if not rec.get("reachable"):
        return "unreachable"
    secs = [n for n in rec.get("negatives", []) if n["cut"] != MIP]
    sec = secs[0] if secs else None
    extra = ""
    if sec:
        extra = f" second={sec['cut']} second_phi={sec['phi']:.6f} cuts_LS={sec['cuts_LS']} isolates_L={sec['isolates_L']}"
    return (
        f"({rec['pair'][0]},{rec['pair'][1]}) {rec['variant']} e={rec['e']} "
        f"state={''.join(map(str, rec['state']))} sia={rec['phi']:.6f} "
        f"mip={rec['mip_cut']} n_neg={rec['n_neg']}{extra}"
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    ctl = sia_only((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    if (
        not ctl.get("reachable")
        or abs(ctl["phi"] - STORED_PHI) > 1e-9
        or ctl.get("mip_cut") != MIP
    ):
        msg = (
            f"CONTROL failed: (2,1) and e=0.0 state 00001 sia {ctl.get('phi')} "
            f"cut {ctl.get('mip_cut')} vs stored {STORED_PHI} cut {MIP}"
        )
        if args.write:
            Path(__file__).with_name("FAILED_CONTROL.md").write_text(msg + "\n")
        raise SystemExit(msg)
    print(
        f"(2,1) and e=0.0 state=00001 full-group phi={ctl['phi']:.6f} mip={ctl['mip_cut']}",
        flush=True,
    )
    if args.quick:
        return
    pdir = Path(os.environ.get("PARTIALS", "/workspace/partials"))
    cases = []
    for v, e, st in CELLS:
        for p in NEG:
            rec = cached(p, v, e, st, pdir)
            cases.append(rec)
            print(brief(rec), flush=True)
    print("CONTROL ((2,1) and e=0.0 state 00001 reproduces stored phi and MIP): PASS")
    h1 = bool(cases) and all(c["n_neg"] == 2 for c in cases)
    seconds = [second_of(c) for c in cases]
    h2 = bool(cases) and all(s is not None and s["isolates_L"] for s in seconds)
    h3 = bool(cases) and all(s is not None for s in seconds) and len({s["cut"] for s in seconds}) == 1
    h4 = bool(cases) and all(s is not None and s["cut"] == INCOMING for s in seconds)
    if h4:
        h5 = None  # not applicable
    else:
        h5 = bool(cases) and all(s is not None and s["cut"] == OUTGOING for s in seconds)
    scores = dict(H1=h1, H2=h2, H3=h3, H4=h4)
    if h5 is not None:
        scores["H5"] = h5
    else:
        print("H5: NOT APPLICABLE (H4 held)")
    for h, s in scores.items():
        print(f"{h}: {'SUPPORTED' if s else 'REFUTED'}")
    if args.write:
        o = Path(__file__).with_name("results")
        o.mkdir(exist_ok=True)
        payload = dict(
            pyphi_version=version("pyphi"),
            hypotheses={h: ("SUPPORTED" if s else "REFUTED") for h, s in scores.items()},
            cases=cases,
        )
        if h5 is None:
            payload["hypotheses"]["H5"] = "NOT APPLICABLE"
        (o / "results.json").write_text(json.dumps(payload, indent=1) + "\n")


if __name__ == "__main__":
    main()
