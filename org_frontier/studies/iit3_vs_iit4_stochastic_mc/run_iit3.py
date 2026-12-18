"""IIT 3.0 side of O05 follow-up (stochastic major-complex study): PyPhi 1.2.0.

Pre-registered hypotheses locked in hypotheses.md (Commit 1) before this script was written.
Runs under Python 3.9 + PyPhi 1.2.0:

    PYPHI_WELCOME_OFF=yes /workspace/iit3-venv/bin/python \
        org_frontier/studies/iit3_vs_iit4_stochastic_mc/run_iit3.py --jobs 2
"""
import argparse
import itertools
import json
import os
import time
import warnings
from multiprocessing import Pool

import numpy as np
import pyphi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL_CONCEPT_EVALUATION = False
pyphi.config.PARALLEL_CUT_EVALUATION = False
pyphi.config.PARALLEL_COMPLEX_EVALUATION = False

HERE = os.path.dirname(os.path.abspath(__file__))
EPS = 1e-9
INS = [(1, 2), (0, 2), (0, 1)]
GROUP = [
    (p, f)
    for p in itertools.permutations(range(3))
    for f in itertools.product((0, 1), repeat=3)
]

SM_NOISE_GRID = [0.0, 0.001, 0.01, 0.05, 0.10, 0.20]
PANEL_B_NOISE_GRID = [0.0, 0.01, 0.05, 0.10]

# Exact Panel B orbit IDs locked in hypotheses.md
PANEL_B_GROUPS = {
    "sc_non_binding": [41, 52, 62, 63, 64, 72, 88],
    "iit4_only_strict_mc": [74, 76, 106],
    "iit4_tied_mc": [53, 59, 86, 99, 103, 107, 108],
    "ctrl_agree_strict_mc": [40, 50, 60],
    "ctrl_iit3_only_strict_mc": [37, 38, 46],
    "ctrl_non_sc": [1, 6],
}
PANEL_B_ORBITS = sorted(
    oid for g in PANEL_B_GROUPS.values() for oid in g
)
SM_LIVE_ORBITS = [53, 62, 99, 106]


def tables(code):
    return (code & 15, (code >> 4) & 15, (code >> 8) & 15)


def ev(m, a, b):
    return (m >> (a | (b << 1))) & 1


def next_state(code, s):
    t = tables(code)
    x = [(s >> i) & 1 for i in range(3)]
    return tuple(ev(t[i], x[INS[i][0]], x[INS[i][1]]) for i in range(3))


def code_of(nxt):
    out = []
    for i in range(3):
        m = 0
        for a in (0, 1):
            for b in (0, 1):
                vals = {
                    nxt[s][i]
                    for s in range(8)
                    if ((s >> INS[i][0]) & 1) == a and ((s >> INS[i][1]) & 1) == b
                }
                if len(vals) != 1:
                    return None
                m |= vals.pop() << (a | (b << 1))
        out.append(m)
    return out[0] | (out[1] << 4) | (out[2] << 8)


def transform(code, perm, flip):
    nxt = {s: next_state(code, s) for s in range(8)}
    new = {}
    for s in range(8):
        x = [(s >> i) & 1 for i in range(3)]
        old = [0] * 3
        for j in range(3):
            old[perm[j]] = x[j] ^ flip[j]
        y = nxt[sum(old[i] << i for i in range(3))]
        new[s] = tuple(y[perm[j]] ^ flip[j] for j in range(3))
    return code_of(new)


def compute_orbits():
    seen, out = {}, []
    for c in range(4096):
        if c in seen:
            continue
        o = sorted({transform(c, p, f) for p, f in GROUP})
        for x in o:
            seen[x] = len(out)
        out.append(o)
    return out, seen


def strict_mediation_live_codes():
    """Return sorted list of (code, label) for the 40 all-links-live strict-mediation forms."""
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
                    out[code] = "W%d_S%d_C%d" % (iw, is_, ic)
    return out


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


def eval_pair(task):
    code, eps = task
    t0 = time.time()
    tpm0, cm = tpm_cm(code)
    det_reach = sorted({int(sum(int(tpm0[s, j]) << j for j in range(3))) for s in range(8)})
    det_reach_set = set(det_reach)
    tpm = noisy_tpm(tpm0, eps)
    reach = det_reach if eps == 0.0 else list(range(8))

    net = pyphi.Network(tpm, cm=cm)
    per_state = []
    anomalies = []
    warn_msgs = []
    neg_phi_count = 0

    with warnings.catch_warnings(record=True) as wlist:
        warnings.simplefilter("always")
        for idx in reach:
            st = tuple((idx >> i) & 1 for i in range(3))
            st_str = "".join(map(str, st))
            whole_phi = float(pyphi.compute.phi(pyphi.Subsystem(net, st, range(3))))
            if whole_phi < -EPS:
                neg_phi_count += 1

            cxs = pyphi.compute.complexes(net, st)
            cx_map = {}
            for s in cxs:
                p = float(s.phi)
                if p < -EPS:
                    neg_phi_count += 1
                if p > EPS:
                    cx_map[tuple(s.subsystem.node_indices)] = p

            if cx_map:
                top = max(cx_map.values())
                winners = sorted(
                    [k for k, v in cx_map.items() if abs(v - top) <= EPS],
                    key=lambda k: (len(k), k),
                )
                mc = pyphi.compute.major_complex(net, st)
                mc_nodes = tuple(mc.subsystem.node_indices)
                if mc_nodes not in winners or abs(float(mc.phi) - top) > 1e-6:
                    anomalies.append(
                        "state=%s major_complex=%s(%.6f) vs winners=%s(%.6f)"
                        % (st_str, mc_nodes, float(mc.phi), winners, top)
                    )
                per_state.append({
                    "state": st_str,
                    "in_det_reach": idx in det_reach_set,
                    "whole_phi": round(whole_phi, 6),
                    "mc_phi": round(top, 6),
                    "winners": [list(w) for w in winners],
                    "major_complex_returned": list(mc_nodes),
                    "complexes": {
                        "".join(map(str, k)): round(v, 6) for k, v in sorted(cx_map.items())
                    },
                })
            else:
                mc = pyphi.compute.major_complex(net, st)
                mc_nodes = tuple(mc.subsystem.node_indices)
                if float(mc.phi) > EPS:
                    anomalies.append(
                        "state=%s empty_complexes but major_complex=%s(%.6f)"
                        % (st_str, mc_nodes, float(mc.phi))
                    )
                per_state.append({
                    "state": st_str,
                    "in_det_reach": idx in det_reach_set,
                    "whole_phi": round(whole_phi, 6),
                    "mc_phi": 0.0,
                    "winners": [],
                    "major_complex_returned": list(mc_nodes),
                    "complexes": {},
                })
        for w in wlist:
            warn_msgs.append("%s: %s" % (w.category.__name__, str(w.message)))

    summary_all = summarize_states(per_state)
    summary_det = summarize_states([ps for ps in per_state if ps["in_det_reach"]])

    return {
        "code": code,
        "eps": eps,
        "n_reach": len(reach),
        "n_det_reach": len(det_reach),
        "elapsed_s": round(time.time() - t0, 4),
        "neg_phi_count": neg_phi_count,
        "anomalies": anomalies,
        "warnings": sorted(set(warn_msgs)),
        "all": summary_all,
        "det_reach_only": summary_det,
        "per_state": per_state,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--jobs", type=int, default=2)
    args = ap.parse_args()

    t0 = time.time()
    orbs, orb_of = compute_orbits()
    sm_live = strict_mediation_live_codes()

    # Build deduplicated task list of (code, eps)
    tasks = set()
    # 1. All 40 SM-live forms at eps = 0.0 (exact PR #1571 control)
    for c in sm_live:
        tasks.add((c, 0.0))

    # 2. SM-live 4 orbits: orbit rep + 2nd distinct SM-live member at all 6 eps
    sm_by_orb = {}
    for c in sorted(sm_live):
        sm_by_orb.setdefault(orb_of[c], []).append(c)
    sm_audit_members = {}
    for oid in SM_LIVE_ORBITS:
        rep = orbs[oid][0]
        # pick first SM-live member different from rep (or 2nd SM-live member)
        sm_members = sm_by_orb[oid]
        second = next((c for c in sm_members if c != rep), sm_members[0])
        third = next((c for c in sm_members if c not in (rep, second)), second)
        sm_audit_members[oid] = [rep, second, third]
        for c in (rep, second):
            for eps in SM_NOISE_GRID:
                tasks.add((c, eps))

    # 3. All 25 Panel B orbit reps across PANEL_B_NOISE_GRID
    for oid in PANEL_B_ORBITS:
        rep = orbs[oid][0]
        for eps in PANEL_B_NOISE_GRID:
            tasks.add((rep, eps))

    task_list = sorted(tasks)
    print("IIT 3.0 evaluating %d unique (code, eps) pairs with jobs=%d..." % (len(task_list), args.jobs), flush=True)

    if args.jobs <= 1:
        rows = [eval_pair(t) for t in task_list]
    else:
        with Pool(processes=args.jobs) as pool:
            rows = list(pool.map(eval_pair, task_list, chunksize=4))

    elapsed = round(time.time() - t0, 2)
    out = {
        "pyphi_version": "1.2.0",
        "elapsed_s": elapsed,
        "n_tasks": len(task_list),
        "sm_noise_grid": SM_NOISE_GRID,
        "panel_b_noise_grid": PANEL_B_NOISE_GRID,
        "panel_b_groups": PANEL_B_GROUPS,
        "sm_audit_members": {str(k): v for k, v in sm_audit_members.items()},
        "sm_live_labels": {str(c): lbl for c, lbl in sorted(sm_live.items())},
        "results": {
            "%d_%.4f" % (r["code"], r["eps"]): r for r in rows
        },
    }

    res_dir = os.path.join(HERE, "results")
    os.makedirs(res_dir, exist_ok=True)
    out_path = os.path.join(res_dir, "iit3_results.json")
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=2)
    print("Saved %s (%d tasks in %.2fs)" % (out_path, len(rows), elapsed), flush=True)


if __name__ == "__main__":
    main()
