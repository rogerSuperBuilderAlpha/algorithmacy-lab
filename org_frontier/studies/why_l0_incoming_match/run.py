"""Why do (3,1) and (3,2) have the same incoming-only score when the learner is off?

Run from the repo root: python org_frontier/studies/why_l0_incoming_match/run.py [--quick] [--write]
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

from pyphi import new_big_phi  # noqa: E402
from pyphi.new_big_phi import evaluate_partition  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import gate_c1  # noqa: E402
from org_frontier.studies.noisy_readers.run import NN  # noqa: E402
from org_frontier.studies.quota_equality_cause.run import sub_for  # noqa: E402
from org_frontier.studies.why_the_cuts_tie.run import (  # noqa: E402
    INCOMING,
    TWO_WAY,
    cut_of,
    named_partitions,
    maxdiff,
)

STORED_PHI = -0.16212407515427057
STORED_L0_PHI = 0.011352526476231807
CELLS = [("and", 0.0), ("or", 0.5)]
PAIRS = ((2, 1), (3, 1), (3, 2))
IDENT = 1e-12
L_INDEX = 4
HYPOTHESES_COMMIT = "e89ceea76e07a9dbe6e3e61d6a4e9a0df657ab5f"


def bits_of(i):
    return tuple((i >> k) & 1 for k in range(NN))


def as_vec(arr):
    return np.asarray(arr, dtype=float).reshape(-1)


def l0_tpm_rows(tpm):
    rows = []
    for i in range(len(tpm)):
        st = bits_of(i)
        if st[L_INDEX] == 0:
            rows.append((st, as_vec(tpm[i]).tolist()))
    rows.sort(key=lambda x: x[0])
    return rows


def incoming_bundle(pair, variant, e, state):
    tpm, sub = sub_for(pair, variant, e, state)
    found = named_partitions(sub)
    part = found.get(INCOMING)
    if part is None:
        return dict(missing=True, state=list(state), L=int(state[L_INDEX]))
    sysst = new_big_phi.system_intrinsic_information(sub)
    ev = evaluate_partition(part, sub, sysst)
    cutsub = sub.apply_cut(part)
    idx = sub.node_indices
    return dict(
        missing=False,
        state=list(state),
        L=int(state[L_INDEX]),
        phi=float(ev.phi),
        effect=as_vec(sub.effect_repertoire(idx, idx)).tolist(),
        effect_cut=as_vec(cutsub.effect_repertoire(idx, idx)).tolist(),
        cause=as_vec(sub.cause_repertoire(idx, idx)).tolist(),
        cause_cut=as_vec(cutsub.cause_repertoire(idx, idx)).tolist(),
    )


def control():
    tpm, sub = sub_for((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    sia = new_big_phi.sia(sub)
    mip = cut_of(sia.partition) if sia.partition is not None else None
    on = incoming_bundle((2, 1), "and", 0.0, (0, 0, 0, 0, 1))
    off = incoming_bundle((2, 1), "and", 0.0, (0, 0, 0, 0, 0))
    return dict(phi=float(sia.phi), mip=mip, on=on, off=off)


def tpm_l0_identical(pair_a, pair_b, variant, e):
    tpm_a, _ = sub_for(pair_a, variant, e, (0, 0, 0, 0, 0))
    tpm_b, _ = sub_for(pair_b, variant, e, (0, 0, 0, 0, 0))
    a = np.array([r[1] for r in l0_tpm_rows(tpm_a)], dtype=float)
    b = np.array([r[1] for r in l0_tpm_rows(tpm_b)], dtype=float)
    d = maxdiff(a, b)
    return dict(diff=d, identical=d is not None and d <= IDENT)


def analyse_cell(variant, e):
    recs = {}
    for p in PAIRS:
        tpm, _ = sub_for(p, variant, e, (0, 0, 0, 0, 0))
        reach = sorted(reachable_states(tpm, NN))
        offs = [bits_of(i) for i in reach if bits_of(i)[L_INDEX] == 0]
        recs[p] = [incoming_bundle(p, variant, e, st) for st in offs]
    tpm_match = tpm_l0_identical((3, 1), (3, 2), variant, e)

    def by_state(rows):
        return {tuple(r["state"]): r for r in rows}

    a = by_state(recs[(3, 1)])
    b = by_state(recs[(3, 2)])
    c = by_state(recs[(2, 1)])
    states = sorted(set(a) | set(b))
    effect_ok = True
    cause_ok = True
    phi_ok = True
    contrast_ok = True
    details = []
    for st in states:
        ra, rb = a.get(st), b.get(st)
        rc = c.get(st)
        if ra is None or rb is None:
            effect_ok = cause_ok = phi_ok = False
            details.append(dict(state=list(st), missing=True))
            continue
        ed = max(maxdiff(ra["effect"], rb["effect"]) or 0, maxdiff(ra["effect_cut"], rb["effect_cut"]) or 0)
        cd = max(maxdiff(ra["cause"], rb["cause"]) or 0, maxdiff(ra["cause_cut"], rb["cause_cut"]) or 0)
        pd = abs(float(ra["phi"]) - float(rb["phi"]))
        effect_ok = effect_ok and ed <= IDENT
        cause_ok = cause_ok and cd <= IDENT
        phi_ok = phi_ok and pd <= IDENT
        if rc is None:
            contrast_ok = False
            cphi_diff = None
        else:
            cphi_diff = min(abs(float(rc["phi"]) - float(ra["phi"])), abs(float(rc["phi"]) - float(rb["phi"])))
            contrast_ok = contrast_ok and cphi_diff > IDENT
        details.append(
            dict(
                state=list(st),
                phi_31=ra["phi"],
                phi_32=rb["phi"],
                phi_21=None if rc is None else rc["phi"],
                effect_diff=ed,
                cause_diff=cd,
                phi_diff=pd,
                contrast_min_diff=cphi_diff,
            )
        )
    return dict(
        variant=variant,
        e=e,
        n_L0=len(states),
        tpm_l0_identical=tpm_match["identical"],
        tpm_l0_diff=tpm_match["diff"],
        effect_identical=effect_ok,
        cause_identical=cause_ok,
        phi_identical=phi_ok,
        contrast_21_differs=contrast_ok,
        states=details,
    )


def brief(rec):
    return (
        f"{rec['variant']} e={rec['e']} L0={rec['n_L0']} "
        f"tpm={rec['tpm_l0_identical']} effect={rec['effect_identical']} "
        f"cause={rec['cause_identical']} phi={rec['phi_identical']} "
        f"contrast_21={rec['contrast_21_differs']}"
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    ctl = control()
    on, off = ctl.get("on") or {}, ctl.get("off") or {}
    if (
        abs(ctl["phi"] - STORED_PHI) > 1e-9
        or ctl.get("mip") != TWO_WAY
        or on.get("phi") is None
        or abs(float(on["phi"])) > IDENT
        or off.get("phi") is None
        or abs(float(off["phi"]) - STORED_L0_PHI) > IDENT
    ):
        msg = (
            f"CONTROL failed: sia phi={ctl['phi']} mip={ctl['mip']} "
            f"incoming_on={on.get('phi')} incoming_00000={off.get('phi')} "
            f"vs stored {STORED_PHI} cut {TWO_WAY} l0 {STORED_L0_PHI}"
        )
        if args.write:
            Path(__file__).with_name("FAILED_CONTROL.md").write_text(msg + "\n")
        raise SystemExit(msg)
    print(
        f"(2,1) and e=0.0 state=00001 full-group phi={ctl['phi']:.6f} mip={ctl['mip']} "
        f"incoming_phi={float(on['phi']):.6f}",
        flush=True,
    )
    if args.quick:
        return
    cases = []
    for v, e in CELLS:
        row = analyse_cell(v, e)
        cases.append(row)
        print(brief(row), flush=True)
    print("CONTROL ((2,1) and e=0.0 sia, MIP, incoming φ=0 at 00001, published off-score at 00000): PASS")
    h1 = bool(cases) and all(c["tpm_l0_identical"] for c in cases)
    h2 = bool(cases) and all(c["effect_identical"] for c in cases)
    h3 = bool(cases) and all(c["phi_identical"] for c in cases)
    h4 = bool(cases) and all(c["cause_identical"] for c in cases)
    h5 = bool(cases) and all(c["contrast_21_differs"] for c in cases)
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
