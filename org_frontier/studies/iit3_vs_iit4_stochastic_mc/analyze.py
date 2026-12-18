"""O05 follow-up: IIT 3.0 (PyPhi 1.2.0) vs IIT 4.0 (PyPhi b78d0e342) major-complex
and non-binding disagreements under uniform execution noise.

Pre-registered hypotheses locked in hypotheses.md (Commit 1) before any code was written.
Reads committed results/iit3_results.json (produced by run_iit3.py under PyPhi 1.2.0) and
recomputes the IIT 4.0 side live using the repo's pinned PyPhi (b78d0e342, stub graphillion).

Run from repo root:
    PYPHI_WELCOME_OFF=true PYTHONPATH=. /workspace/obgs-venv/bin/python \
        org_frontier/studies/iit3_vs_iit4_stochastic_mc/analyze.py --write --jobs 2
    PYPHI_WELCOME_OFF=true PYTHONPATH=. /workspace/obgs-venv/bin/python \
        org_frontier/studies/iit3_vs_iit4_stochastic_mc/analyze.py --ci --jobs 2
"""
import argparse
import csv
import itertools
import json
import os
import sys
import time
import warnings
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import new_big_phi

from org_frontier.studies.three_node_orbits.run import (
    INS,
    ev,
    node_type,
    orbits as compute_orbits,
    reads_edges,
    strongly_connected,
    tables,
)

HERE = Path(__file__).resolve().parent
EPS = 1e-9

SM_NOISE_GRID = [0.0, 0.001, 0.01, 0.05, 0.10, 0.20]
PANEL_B_NOISE_GRID = [0.0, 0.01, 0.05, 0.10]

PANEL_B_GROUPS = {
    "sc_non_binding": [41, 52, 62, 63, 64, 72, 88],
    "iit4_only_strict_mc": [74, 76, 106],
    "iit4_tied_mc": [53, 59, 86, 99, 103, 107, 108],
    "ctrl_agree_strict_mc": [40, 50, 60],
    "ctrl_iit3_only_strict_mc": [37, 38, 46],
    "ctrl_non_sc": [1, 6],
}
PANEL_B_ORBITS = sorted(oid for g in PANEL_B_GROUPS.values() for oid in g)
SM_LIVE_ORBITS = [53, 62, 99, 106]
SM_ORBIT_MULT = {53: 8, 62: 16, 99: 8, 106: 8}

# Exact PR #1571 (iit3_vs_iit4_4096) deterministic eps=0.0 baseline for all 25 Panel B orbits
PR1571_BASELINE = json.loads('{"1":{"rep":1,"size":24,"sc":false,"types":"and+const+const","phi3":0,"t3":false,"phi4":0,"t4":false,"mc3_strict":false,"mc3_weak":false,"mc3_sizes":[0],"mc4_strict":false,"mc4_weak":false,"mc4_sizes":[0]},"6":{"rep":17,"size":24,"sc":false,"types":"and+and+const","phi3":0,"t3":false,"phi4":0,"t4":false,"mc3_strict":false,"mc3_weak":false,"mc3_sizes":[2],"mc4_strict":false,"mc4_weak":false,"mc4_sizes":[2]},"37":{"rep":273,"size":8,"sc":true,"types":"and+and+and","phi3":1.264445,"t3":true,"phi4":0.830075,"t4":true,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":false,"mc4_weak":false,"mc4_sizes":[0,2]},"38":{"rep":274,"size":48,"sc":true,"types":"and+and+and","phi3":1.013888,"t3":true,"phi4":0.830075,"t4":true,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":false,"mc4_weak":false,"mc4_sizes":[2]},"40":{"rep":278,"size":24,"sc":true,"types":"and+and+xor","phi3":1.883333,"t3":true,"phi4":0.830075,"t4":true,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":true,"mc4_weak":true,"mc4_sizes":[2,3]},"41":{"rep":279,"size":24,"sc":true,"types":"and+and+and","phi3":0.263889,"t3":true,"phi4":0,"t4":false,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":false,"mc4_weak":false,"mc4_sizes":[0,2]},"46":{"rep":286,"size":24,"sc":true,"types":"and+and+and","phi3":1.883054,"t3":true,"phi4":0.830075,"t4":true,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":false,"mc4_weak":false,"mc4_sizes":[2]},"50":{"rep":293,"size":48,"sc":true,"types":"and+and+one-input","phi3":0.743055,"t3":true,"phi4":0.830075,"t4":true,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":true,"mc4_weak":true,"mc4_sizes":[0,2,3]},"52":{"rep":295,"size":48,"sc":true,"types":"and+and+and","phi3":0.555556,"t3":true,"phi4":0,"t4":false,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[3],"mc4_strict":false,"mc4_weak":false,"mc4_sizes":[0]},"53":{"rep":307,"size":24,"sc":true,"types":"and+one-input+one-input","phi3":0.4375,"t3":true,"phi4":2,"t4":true,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":false,"mc4_weak":true,"mc4_sizes":[0,2,3]},"59":{"rep":313,"size":48,"sc":true,"types":"and+one-input+xor","phi3":2.145832,"t3":true,"phi4":2,"t4":true,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":false,"mc4_weak":true,"mc4_sizes":[0,2,3]},"60":{"rep":314,"size":48,"sc":true,"types":"and+one-input+one-input","phi3":0.4375,"t3":true,"phi4":2,"t4":true,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":true,"mc4_weak":true,"mc4_sizes":[0,2,3]},"62":{"rep":316,"size":48,"sc":true,"types":"and+one-input+one-input","phi3":0.4375,"t3":true,"phi4":0,"t4":false,"mc3_strict":false,"mc3_weak":false,"mc3_sizes":[2],"mc4_strict":false,"mc4_weak":false,"mc4_sizes":[2]},"63":{"rep":317,"size":48,"sc":true,"types":"and+and+one-input","phi3":0.340278,"t3":true,"phi4":0,"t4":false,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":false,"mc4_weak":false,"mc4_sizes":[0,2]},"64":{"rep":318,"size":48,"sc":true,"types":"and+and+one-input","phi3":0.375,"t3":true,"phi4":0,"t4":false,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":false,"mc4_weak":false,"mc4_sizes":[0,2]},"72":{"rep":333,"size":48,"sc":true,"types":"and+and+and","phi3":0.993055,"t3":true,"phi4":0,"t4":false,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":false,"mc4_weak":false,"mc4_sizes":[0,2]},"74":{"rep":342,"size":48,"sc":true,"types":"and+one-input+xor","phi3":0.687499,"t3":true,"phi4":0.415037,"t4":true,"mc3_strict":false,"mc3_weak":false,"mc3_sizes":[2],"mc4_strict":true,"mc4_weak":true,"mc4_sizes":[2,3]},"76":{"rep":345,"size":48,"sc":true,"types":"and+one-input+xor","phi3":0.687499,"t3":true,"phi4":0.415037,"t4":true,"mc3_strict":false,"mc3_weak":false,"mc3_sizes":[2],"mc4_strict":true,"mc4_weak":true,"mc4_sizes":[2,3]},"86":{"rep":364,"size":48,"sc":true,"types":"and+one-input+xor","phi3":2.145832,"t3":true,"phi4":2,"t4":true,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":false,"mc4_weak":true,"mc4_sizes":[0,2,3]},"88":{"rep":392,"size":24,"sc":true,"types":"and+and+and","phi3":0.383056,"t3":true,"phi4":0,"t4":false,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":false,"mc4_weak":false,"mc4_sizes":[0,2]},"99":{"rep":460,"size":24,"sc":true,"types":"and+one-input+one-input","phi3":0.4375,"t3":true,"phi4":2,"t4":true,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[2,3],"mc4_strict":false,"mc4_weak":true,"mc4_sizes":[0,2,3]},"103":{"rep":854,"size":48,"sc":true,"types":"one-input+one-input+xor","phi3":0.5,"t3":true,"phi4":2,"t4":true,"mc3_strict":false,"mc3_weak":false,"mc3_sizes":[2],"mc4_strict":false,"mc4_weak":true,"mc4_sizes":[2,3]},"106":{"rep":869,"size":24,"sc":true,"types":"one-input+one-input+xor","phi3":0.25,"t3":true,"phi4":0.5,"t4":true,"mc3_strict":false,"mc3_weak":false,"mc3_sizes":[2],"mc4_strict":true,"mc4_weak":true,"mc4_sizes":[3]},"107":{"rep":870,"size":24,"sc":true,"types":"one-input+xor+xor","phi3":2.25,"t3":true,"phi4":2,"t4":true,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[3],"mc4_strict":false,"mc4_weak":true,"mc4_sizes":[2,3]},"108":{"rep":873,"size":24,"sc":true,"types":"one-input+xor+xor","phi3":2.25,"t3":true,"phi4":2,"t4":true,"mc3_strict":true,"mc3_weak":true,"mc3_sizes":[3],"mc4_strict":false,"mc4_weak":true,"mc4_sizes":[2,3]}}')


def tpm_cm(code):
    t = tables(code)
    tpm = np.zeros((8, 3), dtype=float)
    for s in range(8):
        x = [(s >> i) & 1 for i in range(3)]
        for j in range(3):
            tpm[s, j] = ev(t[j], x[INS[j][0]], x[INS[j][1]])
    cm = np.zeros((3, 3), dtype=int)
    for j in range(3):
        for k in range(2):
            i = INS[j][k]
            for s in range(8):
                x = [(s >> b) & 1 for b in range(3)]
                fl = list(x)
                fl[i] ^= 1
                if ev(t[j], x[INS[j][0]], x[INS[j][1]]) != ev(t[j], fl[INS[j][0]], fl[INS[j][1]]):
                    cm[i, j] = 1
                    break
    return tpm, cm


def noisy_tpm(tpm, eps):
    if eps == 0.0:
        return tpm.copy()
    return (1.0 - eps) * tpm + eps * (1.0 - tpm)


def strict_mediation_live_codes():
    ones = [(o0, o1) for o0 in (0, 1) for o1 in (0, 1)]
    out = {}
    for iw, tw in enumerate(ones):
        mw = sum(tw[a] << (a | (b << 1)) for a in (0, 1) for b in (0, 1))
        for ic, tc in enumerate(ones):
            mc = sum(tc[b] << (a | (b << 1)) for a in (0, 1) for b in (0, 1))
            for is_ in range(16):
                code = mw | (is_ << 4) | (mc << 8)
                _, cm = tpm_cm(code)
                if int(cm.sum()) == 4:
                    out[code] = f"W{iw}_S{is_}_C{ic}"
    return out


def summarize_states(per_state):
    whole_max = 0.0
    whole_best_state = ""
    mc_max_phi = 0.0
    mc_strict_whole = False
    mc_weak_whole = False
    mc_max_size = 0
    mc_sizes_seen = set()
    mc_ties = 0
    mc_ties_3v2 = 0

    for ps in per_state:
        wp = ps["whole_phi"]
        if wp > whole_max:
            whole_max = wp
            whole_best_state = ps["state"]
        winners = [tuple(w) for w in ps["winners"]]
        top = ps["mc_phi"]
        if winners and top > EPS:
            if len(winners) > 1:
                mc_ties += 1
                sizes = {len(w) for w in winners}
                if 3 in sizes and 2 in sizes:
                    mc_ties_3v2 += 1
            if top > mc_max_phi:
                mc_max_phi = top
            for w in winners:
                mc_sizes_seen.add(len(w))
                if len(w) > mc_max_size:
                    mc_max_size = len(w)
            if (0, 1, 2) in winners:
                mc_weak_whole = True
                if len(winners) == 1:
                    mc_strict_whole = True
        else:
            mc_sizes_seen.add(0)

    return {
        "whole_max_phi": round(whole_max, 6),
        "whole_triadic": whole_max > EPS,
        "whole_best_state": whole_best_state,
        "mc_max_phi": round(mc_max_phi, 6),
        "mc_strict_whole": mc_strict_whole,
        "mc_weak_whole": mc_weak_whole,
        "mc_max_size": mc_max_size,
        "mc_sizes_seen": sorted(mc_sizes_seen),
        "mc_tied_states": mc_ties,
        "mc_tied_3v2_states": mc_ties_3v2,
    }


def eval_iit4_pair(task):
    code, eps = task
    t0 = time.time()
    tpm0, cm = tpm_cm(code)
    det_reach = sorted({int(sum(int(tpm0[s, j]) << j for j in range(3))) for s in range(8)})
    det_reach_set = set(det_reach)
    tpm = noisy_tpm(tpm0, eps)
    reach = det_reach if eps == 0.0 else list(range(8))

    net = pyphi.Network(tpm, cm=cm)
    per_state = []
    warn_msgs = []
    neg_whole_phi_states = 0
    neg_sub_phi_count = 0
    min_neg_whole_phi = 0.0
    sia_state_tie_states = 0
    sia_state_tie_phi_spread_states = 0
    mc_null_attr_errors = 0

    with warnings.catch_warnings(record=True) as wlist:
        warnings.simplefilter("always")
        for idx in reach:
            st = tuple((idx >> i) & 1 for i in range(3))
            st_str = "".join(map(str, st))
            sub = pyphi.Subsystem(net, st, (0, 1, 2))
            whole_sia = new_big_phi.sia(sub)
            whole_phi = float(whole_sia.phi)
            if whole_phi < -EPS:
                neg_whole_phi_states += 1
                if whole_phi < min_neg_whole_phi:
                    min_neg_whole_phi = whole_phi

            # Check system_state ties in IIT 4.0 sia
            ss = getattr(whole_sia, "system_state", None)
            n_cause_ties = len(getattr(getattr(ss, "cause", None), "ties", []) or [])
            n_effect_ties = len(getattr(getattr(ss, "effect", None), "ties", []) or [])
            if n_cause_ties > 1 or n_effect_ties > 1:
                sia_state_tie_states += 1

            cx_map = {}
            for s_sia in new_big_phi.all_complexes(net, st):
                p = float(s_sia.phi)
                if p < -EPS:
                    neg_sub_phi_count += 1
                if p > EPS:
                    cx_map[tuple(s_sia.node_indices)] = p

            # Probe maximal_complex for NullPhiStructure AttributeError
            mc_obj = new_big_phi.maximal_complex(net, st)
            if not hasattr(mc_obj, "node_indices"):
                mc_null_attr_errors += 1
                mc_ret = None
            else:
                mc_ret = list(mc_obj.node_indices)

            if cx_map:
                top = max(cx_map.values())
                winners = sorted(
                    [k for k, v in cx_map.items() if abs(v - top) <= EPS],
                    key=lambda k: (len(k), k),
                )
                per_state.append({
                    "state": st_str,
                    "in_det_reach": idx in det_reach_set,
                    "whole_phi": round(whole_phi, 6),
                    "mc_phi": round(top, 6),
                    "winners": [list(w) for w in winners],
                    "maximal_complex_returned": mc_ret,
                    "complexes": {
                        "".join(map(str, k)): round(v, 6) for k, v in sorted(cx_map.items())
                    },
                })
            else:
                per_state.append({
                    "state": st_str,
                    "in_det_reach": idx in det_reach_set,
                    "whole_phi": round(whole_phi, 6),
                    "mc_phi": 0.0,
                    "winners": [],
                    "maximal_complex_returned": mc_ret,
                    "complexes": {},
                })
        for w in wlist:
            warn_msgs.append(f"{w.category.__name__}: {w.message}")

    summary_all = summarize_states(per_state)
    summary_det = summarize_states([ps for ps in per_state if ps["in_det_reach"]])

    return {
        "code": code,
        "eps": eps,
        "n_reach": len(reach),
        "n_det_reach": len(det_reach),
        "elapsed_s": round(time.time() - t0, 4),
        "neg_whole_phi_states": neg_whole_phi_states,
        "neg_sub_phi_count": neg_sub_phi_count,
        "min_neg_whole_phi": round(min_neg_whole_phi, 6),
        "sia_state_tie_states": sia_state_tie_states,
        "mc_null_attr_errors": mc_null_attr_errors,
        "warnings": sorted(set(warn_msgs)),
        "all": summary_all,
        "det_reach_only": summary_det,
        "per_state": per_state,
    }


def pair_key(code, eps):
    return f"{code}_{eps:.4f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true", help="Write results CSVs, JSON, and analyze_output.txt")
    ap.add_argument("--ci", action="store_true", help="CI reproduction mode: verify controls and verdicts")
    ap.add_argument("--jobs", type=int, default=2)
    args = ap.parse_args()

    t0 = time.time()
    orbs, orb_of = compute_orbits()
    sm_live = strict_mediation_live_codes()

    with open(HERE / "results" / "iit3_results.json") as fh:
        iit3_raw = json.load(fh)
    iit3 = iit3_raw["results"]
    sm_audit_members = {int(k): v for k, v in iit3_raw["sm_audit_members"].items()}

    # Build task list
    tasks = set()
    if not args.ci:
        for c in sm_live:
            tasks.add((c, 0.0))
        for oid in SM_LIVE_ORBITS:
            rep, second = sm_audit_members[oid][0], sm_audit_members[oid][1]
            for c in (rep, second):
                for eps in SM_NOISE_GRID:
                    tasks.add((c, eps))
    else:
        # In CI mode, still check 4 SM orbit reps + 2nd member at eps=0.01 and all 25 Panel B reps across grid
        for oid in SM_LIVE_ORBITS:
            rep, second = sm_audit_members[oid][0], sm_audit_members[oid][1]
            for eps in SM_NOISE_GRID:
                tasks.add((rep, eps))
            tasks.add((second, 0.01))
    for oid in PANEL_B_ORBITS:
        rep = orbs[oid][0]
        for eps in PANEL_B_NOISE_GRID:
            tasks.add((rep, eps))

    task_list = sorted(tasks)
    if args.jobs <= 1:
        iit4_rows = [eval_iit4_pair(t) for t in task_list]
    else:
        with Pool(processes=args.jobs) as pool:
            iit4_rows = list(pool.map(eval_iit4_pair, task_list, chunksize=4))
    iit4 = {pair_key(r["code"], r["eps"]): r for r in iit4_rows}
    elapsed_iit4 = round(time.time() - t0, 2)

    lines = []
    def log(s=""):
        lines.append(s)
        print(s)

    log("=== O05 Follow-Up: IIT 3.0 vs IIT 4.0 Stochastic Major-Complex Study ===")
    log(f"IIT 4.0 evaluated {len(task_list)} unique (code, eps) pairs in {elapsed_iit4:.2f}s (jobs={args.jobs}, ci={args.ci})")
    log(f"IIT 3.0 loaded {len(iit3)} pairs from results/iit3_results.json (elapsed {iit3_raw['elapsed_s']}s)")
    log()

    # --- Control C1: exact eps=0.0 match to PR #1571 ---
    c1_mismatches = []
    for oid in PANEL_B_ORBITS:
        b = PR1571_BASELINE[str(oid)]
        rep = orbs[oid][0]
        assert rep == b["rep"], f"orbit {oid} rep mismatch: {rep} vs {b['rep']}"
        r3 = iit3[pair_key(rep, 0.0)]["all"]
        r4 = iit4[pair_key(rep, 0.0)]["all"]
        if (
            abs(r3["whole_max_phi"] - b["phi3"]) > 1e-5
            or r3["whole_triadic"] != b["t3"]
            or r3["mc_strict_whole"] != b["mc3_strict"]
            or r3["mc_weak_whole"] != b["mc3_weak"]
            or r3["mc_sizes_seen"] != b["mc3_sizes"]
        ):
            c1_mismatches.append((oid, "iit3", r3, b))
        if (
            abs(r4["whole_max_phi"] - b["phi4"]) > 1e-5
            or r4["whole_triadic"] != b["t4"]
            or r4["mc_strict_whole"] != b["mc4_strict"]
            or r4["mc_weak_whole"] != b["mc4_weak"]
            or r4["mc_sizes_seen"] != b["mc4_sizes"]
        ):
            c1_mismatches.append((oid, "iit4", r4, b))
    # Also check all 40 SM-live forms at eps=0.0 if not --ci
    sm40_eps0_mismatches = 0
    if not args.ci:
        for c in sm_live:
            oid = orb_of[c]
            rep = orbs[oid][0]
            for ver, store in (("iit3", iit3), ("iit4", iit4)):
                a = store[pair_key(c, 0.0)]["all"]
                b = store[pair_key(rep, 0.0)]["all"]
                if (
                    abs(a["whole_max_phi"] - b["whole_max_phi"]) > 1e-5
                    or a["mc_strict_whole"] != b["mc_strict_whole"]
                    or a["mc_weak_whole"] != b["mc_weak_whole"]
                    or a["mc_sizes_seen"] != b["mc_sizes_seen"]
                ):
                    sm40_eps0_mismatches += 1
    c1_pass = (len(c1_mismatches) == 0 and sm40_eps0_mismatches == 0)
    log(f"Control C1 (eps=0.0 match to PR #1571): {'PASS' if c1_pass else 'FAIL'} (panel_b_mismatches={len(c1_mismatches)}, sm40_mismatches={sm40_eps0_mismatches})")

    # --- Control C2: orbit invariance under noise ---
    c2_mismatches_3 = []
    c2_mismatches_4 = []
    c2_neg_sym_breaks_4 = []
    c2_eps_list = [0.01] if args.ci else SM_NOISE_GRID
    for oid in SM_LIVE_ORBITS:
        rep, second = sm_audit_members[oid][0], sm_audit_members[oid][1]
        for eps in c2_eps_list:
            for ver, store, mlist in (("iit3", iit3, c2_mismatches_3), ("iit4", iit4, c2_mismatches_4)):
                a = store[pair_key(rep, eps)]["all"]
                b = store[pair_key(second, eps)]["all"]
                if (
                    abs(a["whole_max_phi"] - b["whole_max_phi"]) > 1e-5
                    or abs(a["mc_max_phi"] - b["mc_max_phi"]) > 1e-5
                    or a["mc_strict_whole"] != b["mc_strict_whole"]
                    or a["mc_weak_whole"] != b["mc_weak_whole"]
                    or a["mc_sizes_seen"] != b["mc_sizes_seen"]
                ):
                    mlist.append({"orbit": oid, "rep": rep, "second": second, "eps": eps, "a": a, "b": b})
            # Also check negative whole_phi multiset symmetry in IIT 4.0!
            negs_a = sorted(round(ps["whole_phi"], 5) for ps in iit4[pair_key(rep, eps)]["per_state"] if ps["whole_phi"] < -EPS)
            negs_b = sorted(round(ps["whole_phi"], 5) for ps in iit4[pair_key(second, eps)]["per_state"] if ps["whole_phi"] < -EPS)
            if negs_a != negs_b:
                c2_neg_sym_breaks_4.append({"orbit": oid, "rep": rep, "second": second, "eps": eps, "negs_rep": negs_a, "negs_second": negs_b})

    c2_pass = (len(c2_mismatches_3) == 0 and len(c2_mismatches_4) == 0)
    log(f"Control C2 (positive-Phi & MC orbit invariance under noise): {'PASS' if c2_pass else 'FAIL'} (iit3={len(c2_mismatches_3)}, iit4={len(c2_mismatches_4)}, iit4_neg_phi_sym_breaks={len(c2_neg_sym_breaks_4)})")
    log()

    # --- Panel A: Strict-mediation 40 all-links-live forms ---
    log("=== Panel A: 40 All-Links-Live Strict-Mediation Forms across Noise ===")
    panel_a_rows = []
    sm_overlap_by_eps = {}
    for eps in SM_NOISE_GRID:
        n3_strict = 0
        n4_strict = 0
        n_both_strict = 0
        n3_weak = 0
        n4_weak = 0
        n_both_weak = 0
        for oid in SM_LIVE_ORBITS:
            rep = orbs[oid][0]
            mult = SM_ORBIT_MULT[oid]
            r3 = iit3[pair_key(rep, eps)]
            r4 = iit4[pair_key(rep, eps)]
            a3, a4 = r3["all"], r4["all"]
            d3, d4 = r3["det_reach_only"], r4["det_reach_only"]
            if a3["mc_strict_whole"]: n3_strict += mult
            if a4["mc_strict_whole"]: n4_strict += mult
            if a3["mc_strict_whole"] and a4["mc_strict_whole"]: n_both_strict += mult
            if a3["mc_weak_whole"]: n3_weak += mult
            if a4["mc_weak_whole"]: n4_weak += mult
            if a3["mc_weak_whole"] and a4["mc_weak_whole"]: n_both_weak += mult
            panel_a_rows.append({
                "eps": eps,
                "orbit_id": oid,
                "rep_code": rep,
                "sm_forms": mult,
                "node_types": PR1571_BASELINE[str(oid)]["types"],
                "iit3_whole_phi": a3["whole_max_phi"],
                "iit3_mc_phi": a3["mc_max_phi"],
                "iit3_mc_strict_whole": a3["mc_strict_whole"],
                "iit3_mc_weak_whole": a3["mc_weak_whole"],
                "iit3_mc_sizes": a3["mc_sizes_seen"],
                "iit3_mc_ties_3v2": a3["mc_tied_3v2_states"],
                "iit4_whole_phi": a4["whole_max_phi"],
                "iit4_mc_phi": a4["mc_max_phi"],
                "iit4_mc_strict_whole": a4["mc_strict_whole"],
                "iit4_mc_weak_whole": a4["mc_weak_whole"],
                "iit4_mc_sizes": a4["mc_sizes_seen"],
                "iit4_mc_ties_3v2": a4["mc_tied_3v2_states"],
                "iit4_det_reach_whole_phi": d4["whole_max_phi"],
                "iit4_det_reach_mc_strict_whole": d4["mc_strict_whole"],
            })
        sm_overlap_by_eps[str(eps)] = {
            "iit3_strict": n3_strict,
            "iit4_strict": n4_strict,
            "both_strict": n_both_strict,
            "iit3_weak": n3_weak,
            "iit4_weak": n4_weak,
            "both_weak": n_both_weak,
        }
        log(f"  eps={eps:5.3f}: strict 3-node MC -> IIT3={n3_strict:2d}/40, IIT4={n4_strict:2d}/40, overlap={n_both_strict:2d}/40 | weak -> IIT3={n3_weak:2d}, IIT4={n4_weak:2d}, overlap={n_both_weak:2d}")
    log()
    log("  Per-orbit detail (Panel A):")
    for oid in SM_LIVE_ORBITS:
        log(f"  Orbit {oid} (rep={orbs[oid][0]}, sm_forms={SM_ORBIT_MULT[oid]}, {PR1571_BASELINE[str(oid)]['types']}):")
        for r in [x for x in panel_a_rows if x["orbit_id"] == oid]:
            log(f"    eps={r['eps']:5.3f} | IIT3: whole={r['iit3_whole_phi']:.4f} mc={r['iit3_mc_phi']:.4f} strict3={str(r['iit3_mc_strict_whole']):5s} sizes={r['iit3_mc_sizes']} | IIT4: whole={r['iit4_whole_phi']:.4f} mc={r['iit4_mc_phi']:.4f} strict3={str(r['iit4_mc_strict_whole']):5s} sizes={r['iit4_mc_sizes']} ties3v2={r['iit4_mc_ties_3v2']} (det_reach_strict3={r['iit4_det_reach_mc_strict_whole']})")
    log()

    # --- Panel B: 25 Representative Orbits across Noise ---
    log("=== Panel B: 25 Representative Orbits across Noise ===")
    panel_b_rows = []
    oid_to_group = {}
    for gname, oids in PANEL_B_GROUPS.items():
        for oid in oids:
            oid_to_group[oid] = gname

    for gname, oids in PANEL_B_GROUPS.items():
        log(f"  Group [{gname}] ({len(oids)} orbits, {sum(len(orbs[o]) for o in oids)} forms):")
        for oid in oids:
            rep = orbs[oid][0]
            sz = len(orbs[oid])
            nt = PR1571_BASELINE[str(oid)]["types"]
            row_strs = []
            for eps in PANEL_B_NOISE_GRID:
                r3 = iit3[pair_key(rep, eps)]
                r4 = iit4[pair_key(rep, eps)]
                a3, a4 = r3["all"], r4["all"]
                d4 = r4["det_reach_only"]
                panel_b_rows.append({
                    "group": gname,
                    "orbit_id": oid,
                    "rep_code": rep,
                    "orbit_size": sz,
                    "node_types": nt,
                    "eps": eps,
                    "iit3_whole_phi": a3["whole_max_phi"],
                    "iit3_whole_triadic": a3["whole_triadic"],
                    "iit3_mc_phi": a3["mc_max_phi"],
                    "iit3_mc_strict_whole": a3["mc_strict_whole"],
                    "iit3_mc_weak_whole": a3["mc_weak_whole"],
                    "iit3_mc_sizes": a3["mc_sizes_seen"],
                    "iit4_whole_phi": a4["whole_max_phi"],
                    "iit4_whole_triadic": a4["whole_triadic"],
                    "iit4_mc_phi": a4["mc_max_phi"],
                    "iit4_mc_strict_whole": a4["mc_strict_whole"],
                    "iit4_mc_weak_whole": a4["mc_weak_whole"],
                    "iit4_mc_sizes": a4["mc_sizes_seen"],
                    "iit4_mc_ties_3v2": a4["mc_tied_3v2_states"],
                    "iit4_det_reach_whole_phi": d4["whole_max_phi"],
                    "iit4_det_reach_mc_strict_whole": d4["mc_strict_whole"],
                })
                row_strs.append(
                    f"e={eps:.2f}[3:w={a3['whole_max_phi']:.3f},s3={int(a3['mc_strict_whole'])}|4:w={a4['whole_max_phi']:.3f},s3={int(a4['mc_strict_whole'])},w3={int(a4['mc_weak_whole'])},t={a4['mc_tied_3v2_states']},sz={a4['mc_sizes_seen']}]"
                )
            log(f"    O{oid:3d}(rep={rep:3d},sz={sz:2d},{nt}): " + "  ".join(row_strs))
    log()

    # --- Evaluate Pre-Registered Hypotheses H1..H6 ---
    # H1: Across 7 IIT-4.0 tied orbits at eps=0.01: >=5/7 have mc_tied_3v2_states==0,
    #     AND among broken-tie orbits, >50% resolve to 2-node (mc_strict_whole==False).
    tied_oids = PANEL_B_GROUPS["iit4_tied_mc"]
    h1_zero_ties = 0
    h1_broken_to_2 = 0
    h1_broken_to_3 = 0
    h1_details = {}
    for oid in tied_oids:
        a4 = iit4[pair_key(orbs[oid][0], 0.01)]["all"]
        broken = (a4["mc_tied_3v2_states"] == 0)
        if broken:
            h1_zero_ties += 1
            if a4["mc_strict_whole"]:
                h1_broken_to_3 += 1
            else:
                h1_broken_to_2 += 1
        h1_details[oid] = {
            "ties_3v2": a4["mc_tied_3v2_states"],
            "mc_strict_whole": a4["mc_strict_whole"],
            "mc_weak_whole": a4["mc_weak_whole"],
            "mc_sizes": a4["mc_sizes_seen"],
            "whole_phi": a4["whole_max_phi"],
            "mc_phi": a4["mc_max_phi"],
        }
    h1_supported = (h1_zero_ties >= 5 and h1_broken_to_2 > h1_broken_to_3)

    # H2: On 40 SM-live forms, strict 3-node MC overlap <= 8/40 at every eps in {0.001, 0.01, 0.05, 0.10, 0.20}
    h2_max_overlap = max(sm_overlap_by_eps[str(e)]["both_strict"] for e in SM_NOISE_GRID if e > 0.0)
    h2_supported = (h2_max_overlap <= 8)

    # H3: Across 7 SC non-binding orbits at eps=0.01: >=5/7 (>=200/288 forms) flip Phi_4 > 1e-9, while all 7/7 keep Phi_3 > 1e-9
    scnb_oids = PANEL_B_GROUPS["sc_non_binding"]
    h3_iit4_rescued_orbits = sum(1 for oid in scnb_oids if iit4[pair_key(orbs[oid][0], 0.01)]["all"]["whole_triadic"])
    h3_iit4_rescued_forms = sum(len(orbs[oid]) for oid in scnb_oids if iit4[pair_key(orbs[oid][0], 0.01)]["all"]["whole_triadic"])
    h3_iit3_kept_orbits = sum(1 for oid in scnb_oids if iit3[pair_key(orbs[oid][0], 0.01)]["all"]["whole_triadic"])
    h3_supported = (h3_iit4_rescued_orbits >= 5 and h3_iit4_rescued_forms >= 200 and h3_iit3_kept_orbits == 7)

    # H4: Across 3 IIT-4.0-only XOR strict-MC orbits (74, 76, 106) at eps=0.01:
    #     IIT 4.0 keeps mc_strict_whole==True on 3/3, IIT 3.0 keeps mc_strict_whole==False on >=2/3
    xor_oids = PANEL_B_GROUPS["iit4_only_strict_mc"]
    h4_iit4_kept = sum(1 for oid in xor_oids if iit4[pair_key(orbs[oid][0], 0.01)]["all"]["mc_strict_whole"])
    h4_iit3_not_strict3 = sum(1 for oid in xor_oids if not iit3[pair_key(orbs[oid][0], 0.01)]["all"]["mc_strict_whole"])
    h4_supported = (h4_iit4_kept == 3 and h4_iit3_not_strict3 >= 2)

    # H5: (a) non-SC controls (1, 6) stay whole_phi == 0 in both versions at all eps in PANEL_B_NOISE_GRID
    #     (b) agreeing strict 3-node controls (40, 50, 60) stay mc_strict_whole==True in both versions at eps=0.01
    h5a_ok = all(
        (not iit3[pair_key(orbs[oid][0], e)]["all"]["whole_triadic"])
        and (not iit4[pair_key(orbs[oid][0], e)]["all"]["whole_triadic"])
        for oid in PANEL_B_GROUPS["ctrl_non_sc"]
        for e in PANEL_B_NOISE_GRID
    )
    h5b_ok = all(
        iit3[pair_key(orbs[oid][0], 0.01)]["all"]["mc_strict_whole"]
        and iit4[pair_key(orbs[oid][0], 0.01)]["all"]["mc_strict_whole"]
        for oid in PANEL_B_GROUPS["ctrl_agree_strict_mc"]
    )
    h5_supported = (h5a_ok and h5b_ok)

    # H6: Monotonic non-increasing whole_max_phi across eps in {0.01, 0.05, 0.10, 0.20} on all 4 SM orbits in both versions,
    #     AND Phi(0.20) < 0.5 * Phi(0.01) on all 3 deterministic-triadic SM orbits (53, 99, 106) in both versions
    mono_eps = [0.01, 0.05, 0.10, 0.20]
    h6_mono_violations = []
    h6_half_violations = []
    for ver, store in (("iit3", iit3), ("iit4", iit4)):
        for oid in SM_LIVE_ORBITS:
            rep = orbs[oid][0]
            vals = [store[pair_key(rep, e)]["all"]["whole_max_phi"] for e in mono_eps]
            for i in range(len(vals) - 1):
                if vals[i + 1] > vals[i] + 1e-6:
                    h6_mono_violations.append((ver, oid, mono_eps[i], vals[i], mono_eps[i + 1], vals[i + 1]))
            if oid in (53, 99, 106):
                if not (vals[-1] < 0.5 * vals[0]):
                    h6_half_violations.append((ver, oid, vals[0], vals[-1]))
    h6_supported = (len(h6_mono_violations) == 0 and len(h6_half_violations) == 0)

    verdicts = {
        "H1": {"verdict": "SUPPORTED" if h1_supported else "REFUTED", "zero_ties": h1_zero_ties, "broken_to_2node": h1_broken_to_2, "broken_to_3node": h1_broken_to_3, "details": h1_details},
        "H2": {"verdict": "SUPPORTED" if h2_supported else "REFUTED", "max_strict_overlap_out_of_40": h2_max_overlap, "by_eps": sm_overlap_by_eps},
        "H3": {"verdict": "SUPPORTED" if h3_supported else "REFUTED", "iit4_rescued_orbits": h3_iit4_rescued_orbits, "iit4_rescued_forms": h3_iit4_rescued_forms, "iit3_kept_orbits": h3_iit3_kept_orbits},
        "H4": {"verdict": "SUPPORTED" if h4_supported else "REFUTED", "iit4_kept_strict3": h4_iit4_kept, "iit3_not_strict3": h4_iit3_not_strict3},
        "H5": {"verdict": "SUPPORTED" if h5_supported else "REFUTED", "h5a_non_sc_zero": h5a_ok, "h5b_ctrl_agree_strict3": h5b_ok},
        "H6": {"verdict": "SUPPORTED" if h6_supported else "REFUTED", "mono_violations": h6_mono_violations, "half_violations": h6_half_violations},
    }

    log("=== Hypothesis Verdicts ===")
    for hk, hv in verdicts.items():
        log(f"  {hk}: {hv['verdict']} -> { {k: v for k, v in hv.items() if k not in ('verdict', 'details', 'by_eps')} }")
    log()

    # --- PyPhi Audit Summary ---
    audit_iit4 = {
        "total_pairs": len(iit4_rows),
        "total_elapsed_s": elapsed_iit4,
        "pairs_with_neg_whole_phi": sum(1 for r in iit4_rows if r["neg_whole_phi_states"] > 0),
        "total_neg_whole_phi_states": sum(r["neg_whole_phi_states"] for r in iit4_rows),
        "total_neg_sub_phi_count": sum(r["neg_sub_phi_count"] for r in iit4_rows),
        "min_neg_whole_phi": min((r["min_neg_whole_phi"] for r in iit4_rows), default=0.0),
        "pairs_with_sia_state_ties": sum(1 for r in iit4_rows if r["sia_state_tie_states"] > 0),
        "pairs_with_sia_state_ties_noisy": sum(1 for r in iit4_rows if r["eps"] > 0 and r["sia_state_tie_states"] > 0),
        "mc_null_attr_errors_total": sum(r["mc_null_attr_errors"] for r in iit4_rows),
        "mc_null_attr_errors_noisy": sum(r["mc_null_attr_errors"] for r in iit4_rows if r["eps"] > 0),
        "neg_phi_sym_breaks_c2": c2_neg_sym_breaks_4,
        "warnings": sorted({w for r in iit4_rows for w in r["warnings"]}),
    }
    iit3_vals = list(iit3.values())
    audit_iit3 = {
        "total_pairs": len(iit3_vals),
        "total_elapsed_s": iit3_raw["elapsed_s"],
        "mean_s_det": round(float(np.mean([r["elapsed_s"] for r in iit3_vals if r["eps"] == 0.0])), 4),
        "mean_s_noisy": round(float(np.mean([r["elapsed_s"] for r in iit3_vals if r["eps"] > 0.0])), 4),
        "max_s_noisy": round(float(max(r["elapsed_s"] for r in iit3_vals if r["eps"] > 0.0)), 4),
        "anomalies_count": sum(len(r["anomalies"]) for r in iit3_vals),
        "neg_phi_count": sum(r["neg_phi_count"] for r in iit3_vals),
        "warnings": sorted({w for r in iit3_vals for w in r["warnings"]}),
    }
    log("=== PyPhi Runtime & Issue Audit ===")
    log(f"  IIT 4.0: {json.dumps({k: v for k, v in audit_iit4.items() if k != 'neg_phi_sym_breaks_c2'})}")
    log(f"  IIT 4.0 neg-phi symmetry breaks in C2: {len(c2_neg_sym_breaks_4)}")
    log(f"  IIT 3.0: {json.dumps(audit_iit3)}")

    if args.write:
        res_dir = HERE / "results"
        res_dir.mkdir(parents=True, exist_ok=True)
        with open(res_dir / "panel_a_strict_mediation.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(panel_a_rows[0].keys()))
            w.writeheader()
            w.writerows(panel_a_rows)
        with open(res_dir / "panel_b_orbits.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(panel_b_rows[0].keys()))
            w.writeheader()
            w.writerows(panel_b_rows)
        summary = {
            "controls": {"C1_pass": c1_pass, "C2_pass": c2_pass, "c2_neg_phi_sym_breaks_4": len(c2_neg_sym_breaks_4)},
            "verdicts": verdicts,
            "sm_overlap_by_eps": sm_overlap_by_eps,
            "audit_iit4": audit_iit4,
            "audit_iit3": audit_iit3,
        }
        with open(res_dir / "results.json", "w") as fh:
            json.dump(summary, fh, indent=2)
        with open(res_dir / "analyze_output.txt", "w") as fh:
            fh.write("\n".join(lines) + "\n")
        log(f"\nWrote results to {res_dir}")

    if args.ci:
        assert c1_pass, "C1 baseline check failed!"
        assert c2_pass, "C2 orbit invariance check failed!"
        with open(HERE / "results" / "results.json") as fh:
            ref = json.load(fh)
        for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
            assert verdicts[hk]["verdict"] == ref["verdicts"][hk]["verdict"], f"{hk} verdict mismatch!"
        log("\nCI CHECK PASSED.")


if __name__ == "__main__":
    main()
