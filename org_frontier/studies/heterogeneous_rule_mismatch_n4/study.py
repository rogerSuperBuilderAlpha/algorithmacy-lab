#!/usr/bin/env python3
"""Exact IIT 4.0 study: Heterogeneous Rule Mismatch (n = 4).

Topology: Fixed recurrent ring-plus-chords on (H1, H2, A, O), no self-loops,
in-degrees (2, 3, 3, 2) and out-degrees (2, 2, 3, 3).
Human nodes {H1, H2} run rule r_H in {AND, OR, MAJ, XOR};
Algorithmic/outcome nodes {A, O} run rule r_A in {AND, OR, MAJ, XOR}.

Sweeps:
  - Main 4x4 grid x c in {0.5, 1.0} at eps = 0.05 (32 networks)
  - Corner noise sweeps eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50} at c = 1.0
    on 7 pairs: (XOR,XOR), (AND,AND), (MAJ,MAJ), (XOR,AND), (AND,XOR), (XOR,MAJ), (MAJ,XOR)
    (42 evaluations, 35 new -> 67 unique networks)
  - Controls C1 (eps=0.50 null), C2 (node-relabeling invariance, raw + clamped),
    C3 (analytic CM exactness + 0/77 PyPhi files modified)
  - PyPhi 4.0 upstream defect audit (11 probes -> results/pyphi_audit.json)
"""

from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import itertools
import json
import multiprocessing as mp
import os
import pickle
import sys
import time
from typing import Any, Dict, List, Optional, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H1", "H2", "A", "O")
RULES = ("AND", "OR", "MAJ", "XOR")
COUPLINGS = (0.5, 1.0)
MAIN_EPS = 0.05
CORNER_PAIRS = (
    ("XOR", "XOR"),
    ("AND", "AND"),
    ("MAJ", "MAJ"),
    ("XOR", "AND"),
    ("AND", "XOR"),
    ("XOR", "MAJ"),
    ("MAJ", "XOR"),
)
CORNER_EPS_LIST = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)

# Fixed recurrent ring-plus-chords topology:
# Ring: H1(0)->H2(1)->A(2)->O(3)->H1(0)
# Chords: H1->A, H2->O, A->H1, O->H2, O->A, A->H2
# Parents:
#   pa(H1=0) = (2, 3)       d_in=2, d_out=2
#   pa(H2=1) = (0, 2, 3)    d_in=3, d_out=2
#   pa(A=2)  = (0, 1, 3)    d_in=3, d_out=3
#   pa(O=3)  = (1, 2)       d_in=2, d_out=3
PARENTS: Tuple[Tuple[int, ...], ...] = (
    (2, 3),
    (0, 2, 3),
    (0, 1, 3),
    (1, 2),
)

CM = np.zeros((4, 4), dtype=int)
for target, srcs in enumerate(PARENTS):
    for src in srcs:
        CM[src, target] = 1

ALL_STATES: List[Tuple[int, int, int, int]] = [
    tuple((s >> i) & 1 for i in range(4)) for s in range(16)
]

CANDIDATE_SUBSETS: List[Tuple[int, ...]] = [
    sub
    for k in (2, 3, 4)
    for sub in itertools.combinations(range(4), k)
]


def _rule_output(rule: str, parent_sum: int, k: int) -> float:
    if rule == "AND":
        return 1.0 if parent_sum == k else 0.0
    if rule == "OR":
        return 1.0 if parent_sum >= 1 else 0.0
    if rule == "XOR":
        return 1.0 if (parent_sum % 2 == 1) else 0.0
    if rule == "MAJ":
        if 2 * parent_sum > k:
            return 1.0
        if 2 * parent_sum < k:
            return 0.0
        return 0.5
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm(r_h: str, r_a: str, coupling: float, eps: float) -> np.ndarray:
    """Build 2D state-by-node TPM (16 x 4) in PyPhi little-endian state order."""
    tpm = np.zeros((16, 4), dtype=float)
    alpha = (1.0 - 2.0 * eps) * coupling
    node_rules = (r_h, r_h, r_a, r_a)
    for s_idx, state in enumerate(ALL_STATES):
        for i in range(4):
            pa = PARENTS[i]
            s_val = sum(state[j] for j in pa)
            f_val = _rule_output(node_rules[i], s_val, len(pa))
            tpm[s_idx, i] = 0.5 + alpha * (f_val - 0.5)
    return tpm


def relabel_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: Tuple[int, int, int, int]
) -> Tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new node index a corresponds to old node perm[a]."""
    n = len(perm)
    new_cm = np.zeros_like(cm)
    for a in range(n):
        for b in range(n):
            new_cm[a, b] = cm[perm[a], perm[b]]
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = [(new_idx >> a) & 1 for a in range(n)]
        old_state = [0] * n
        for a in range(n):
            old_state[perm[a]] = new_state[a]
        old_idx = sum(old_state[i] << i for i in range(n))
        for a in range(n):
            new_tpm[new_idx, a] = tpm[old_idx, perm[a]]
    return new_tpm, new_cm


def _init_worker() -> None:
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False


def evaluate_network(args: Tuple[str, str, float, float]) -> Dict[str, Any]:
    """Evaluate exact IIT 4.0 sia() across all 16 states x 11 multi-node subsets."""
    r_h, r_a, coupling, eps = args
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    tpm = build_tpm(r_h, r_a, coupling, eps)
    net = pyphi.Network(tpm, cm=CM, node_labels=NODE_LABELS)

    phi4_vals: List[float] = []
    win_phi_vals: List[float] = []
    winner_sizes = {0: 0, 2: 0, 3: 0, 4: 0}
    node_wins = [0, 0, 0, 0]
    full_wins = 0

    sia_calls = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    unreachable_count = 0
    pickle_doubled_count = 0

    for state in ALL_STATES:
        best_phi = 0.0
        best_sub: Optional[Tuple[int, ...]] = None
        state_phi4 = 0.0

        for sub in CANDIDATE_SUBSETS:
            sia_calls += 1
            try:
                ss = pyphi.Subsystem(net, state, sub)
                res = pyphi.new_big_phi.sia(ss)
                raw_phi = float(res.phi)
            except pyphi.exceptions.StateUnreachableError as exc:
                unreachable_count += 1
                before = len(str(exc))
                after = len(str(pickle.loads(pickle.dumps(exc))))
                if after > before:
                    pickle_doubled_count += 1
                raw_phi = 0.0

            if raw_phi < -1e-12:
                neg_raw_count += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi

            clamped = max(0.0, raw_phi)
            if sub == (0, 1, 2, 3):
                state_phi4 = clamped

            if clamped > best_phi + 1e-12:
                best_phi = clamped
                best_sub = sub
            elif best_sub is not None and clamped > 0.0 and abs(clamped - best_phi) <= 1e-12:
                if len(sub) > len(best_sub) or (len(sub) == len(best_sub) and sub < best_sub):
                    best_phi = clamped
                    best_sub = sub

        phi4_vals.append(state_phi4)
        win_phi_vals.append(best_phi)
        if best_sub is None or best_phi <= 1e-12:
            winner_sizes[0] += 1
        else:
            winner_sizes[len(best_sub)] += 1
            if best_sub == (0, 1, 2, 3):
                full_wins += 1
            for node in best_sub:
                node_wins[node] += 1

    node_inc = [w / 16.0 for w in node_wins]
    return {
        "r_H": r_h,
        "r_A": r_a,
        "coupling": coupling,
        "eps": eps,
        "homogeneous": r_h == r_a,
        "mean_phi_4": float(np.mean(phi4_vals)),
        "max_phi_4": float(np.max(phi4_vals)),
        "mean_win_phi": float(np.mean(win_phi_vals)),
        "full_win_rate": full_wins / 16.0,
        "human_inclusion_rate": 0.5 * (node_inc[0] + node_inc[1]),
        "ai_inclusion_rate": 0.5 * (node_inc[2] + node_inc[3]),
        "node_inclusion": {
            "H1": node_inc[0],
            "H2": node_inc[1],
            "A": node_inc[2],
            "O": node_inc[3],
        },
        "winner_size_dist": {str(k): v for k, v in winner_sizes.items()},
        "sia_calls": sia_calls,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "unreachable_count": unreachable_count,
        "pickle_doubled_count": pickle_doubled_count,
    }


def check_pyphi_integrity() -> Dict[str, Any]:
    """Verify 0/77 PyPhi .py files modified against dist-info RECORD."""
    pyphi_dir = os.path.dirname(pyphi.__file__)
    site_dir = os.path.dirname(pyphi_dir)
    dist_dirs = [
        d for d in os.listdir(site_dir)
        if d.startswith("pyphi-") and d.endswith(".dist-info")
    ]
    rec_path = os.path.join(site_dir, dist_dirs[0], "RECORD")
    py_files = 0
    modified: List[str] = []
    with open(rec_path) as f:
        for row in csv.reader(f):
            rel, digest, _ = row
            if rel.startswith("pyphi/") and rel.endswith(".py"):
                py_files += 1
                full = os.path.join(site_dir, rel)
                if digest.startswith("sha256="):
                    expected = digest.split("=", 1)[1]
                    with open(full, "rb") as fp:
                        actual = (
                            base64.urlsafe_b64encode(hashlib.sha256(fp.read()).digest())
                            .rstrip(b"=")
                            .decode()
                        )
                    if actual != expected:
                        modified.append(rel)
    stub_path = os.path.join(site_dir, "graphillion.py")
    return {
        "dist_info": dist_dirs[0],
        "py_files_checked": py_files,
        "modified_count": len(modified),
        "modified_files": modified,
        "graphillion_stub_present": os.path.exists(stub_path),
    }


def run_c2_relabeling(
    cells: List[Tuple[str, str, float, float]],
    perm: Tuple[int, int, int, int] = (2, 3, 0, 1),
) -> Dict[str, Any]:
    """Test raw and clamped node-relabeling invariance under perm."""
    inv_perm = [0] * 4
    for new_i, old_i in enumerate(perm):
        inv_perm[old_i] = new_i

    total_pairs = 0
    raw_asym = 0
    clamped_asym = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    examples: List[Dict[str, Any]] = []
    sia_calls = 0

    for r_h, r_a, coupling, eps in cells:
        tpm = build_tpm(r_h, r_a, coupling, eps)
        net1 = pyphi.Network(tpm, cm=CM, node_labels=NODE_LABELS)
        tpm2, cm2 = relabel_tpm_and_cm(tpm, CM, perm)
        labels2 = tuple(NODE_LABELS[perm[a]] for a in range(4))
        net2 = pyphi.Network(tpm2, cm=cm2, node_labels=labels2)

        for state in ALL_STATES:
            state2 = tuple(state[perm[a]] for a in range(4))
            for sub in CANDIDATE_SUBSETS:
                sub2 = tuple(sorted(inv_perm[i] for i in sub))
                sia_calls += 2
                total_pairs += 1
                try:
                    raw1 = float(pyphi.new_big_phi.sia(pyphi.Subsystem(net1, state, sub)).phi)
                except pyphi.exceptions.StateUnreachableError:
                    raw1 = 0.0
                try:
                    raw2 = float(pyphi.new_big_phi.sia(pyphi.Subsystem(net2, state2, sub2)).phi)
                except pyphi.exceptions.StateUnreachableError:
                    raw2 = 0.0

                rd = abs(raw1 - raw2)
                cd = abs(max(0.0, raw1) - max(0.0, raw2))
                if rd > max_raw_diff:
                    max_raw_diff = rd
                if cd > max_clamped_diff:
                    max_clamped_diff = cd
                if rd > 1e-9:
                    raw_asym += 1
                if cd > 1e-9:
                    clamped_asym += 1
                    if len(examples) < 5:
                        examples.append({
                            "cell": [r_h, r_a, coupling, eps],
                            "state": list(state),
                            "subset": list(sub),
                            "raw_orig": raw1,
                            "raw_relabeled": raw2,
                            "clamped_diff": cd,
                        })

    return {
        "permutation": list(perm),
        "cells_tested": [list(c) for c in cells],
        "total_pairs": total_pairs,
        "sia_calls": sia_calls,
        "raw_asym_count": raw_asym,
        "max_raw_asym": max_raw_diff,
        "clamped_asym_count": clamped_asym,
        "max_clamped_asym": max_clamped_diff,
        "clamped_pass": clamped_asym == 0,
        "examples": examples,
    }


def run_pyphi_audit(
    unique_results: Dict[Tuple[str, str, float, float], Dict[str, Any]],
    c2_res: Dict[str, Any],
) -> Tuple[Dict[str, Any], int]:
    """Run all 11 PyPhi 4.0 upstream defect probes."""
    extra_sia_calls = 0

    # PYPHI-01: negative raw sia.phi
    sweep_sia = sum(r["sia_calls"] for r in unique_results.values())
    neg_count = sum(r["neg_raw_count"] for r in unique_results.values())
    min_raw = min(r["min_raw_phi"] for r in unique_results.values())

    # PYPHI-03: infer_cm mutations on all eps < 0.5 networks
    cm_tested = 0
    cm_mutated = 0
    false_edges = 0
    missing_edges = 0
    cm_examples: List[Dict[str, Any]] = []
    for (r_h, r_a, c, eps) in unique_results:
        if eps >= 0.5:
            continue
        cm_tested += 1
        tpm = build_tpm(r_h, r_a, c, eps)
        inferred = np.array(pyphi.tpm.ExplicitTPM(tpm).infer_cm(), dtype=int)
        if not np.array_equal(inferred, CM):
            cm_mutated += 1
            fe = int(np.sum((inferred == 1) & (CM == 0)))
            me = int(np.sum((inferred == 0) & (CM == 1)))
            false_edges += fe
            missing_edges += me
            if len(cm_examples) < 5:
                cm_examples.append({"cell": [r_h, r_a, c, eps], "false": fe, "missing": me})

    # PYPHI-04: cm=None slowdown and drift on 3 networks x 16 states (full 4-node)
    cm_none_cells = [("XOR", "XOR", 1.0, 0.05), ("AND", "AND", 1.0, 0.05), ("XOR", "AND", 1.0, 0.05)]
    t0 = time.perf_counter()
    vals_cm: List[float] = []
    for r_h, r_a, c, eps in cm_none_cells:
        tpm = build_tpm(r_h, r_a, c, eps)
        net = pyphi.Network(tpm, cm=CM, node_labels=NODE_LABELS)
        for st in ALL_STATES:
            extra_sia_calls += 1
            vals_cm.append(max(0.0, float(pyphi.new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi)))
    t_with_cm = time.perf_counter() - t0

    t0 = time.perf_counter()
    vals_none: List[float] = []
    for r_h, r_a, c, eps in cm_none_cells:
        tpm = build_tpm(r_h, r_a, c, eps)
        net = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
        for st in ALL_STATES:
            extra_sia_calls += 1
            vals_none.append(max(0.0, float(pyphi.new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi)))
    t_cm_none = time.perf_counter() - t0

    diffs_cm = [abs(a - b) for a, b in zip(vals_cm, vals_none)]
    drift_count = sum(1 for d in diffs_cm if d > 1e-9)
    max_drift = max(diffs_cm) if diffs_cm else 0.0
    slowdown_x = (t_cm_none / t_with_cm) if t_with_cm > 0 else 1.0

    # PYPHI-05: 1e-9 ghost-edge sensitivity in infer_cm
    base_tpm = build_tpm("XOR", "AND", 1.0, 0.05)
    base_cm = np.array(pyphi.tpm.ExplicitTPM(base_tpm).infer_cm(), dtype=int)
    ghost_probes = []
    for row_idx, col_idx in ((0, 0), (1, 1), (4, 3)):
        ptpm = base_tpm.copy()
        ptpm[row_idx, col_idx] = min(1.0, ptpm[row_idx, col_idx] + 1e-9)
        pcm = np.array(pyphi.tpm.ExplicitTPM(ptpm).infer_cm(), dtype=int)
        added = int(np.sum((pcm == 1) & (base_cm == 0)))
        ghost_probes.append({
            "perturbed": [row_idx, col_idx],
            "added_edges": added,
        })
    ghost_repro = any(p["added_edges"] > 0 for p in ghost_probes)

    # PYPHI-06 & PYPHI-07: maximal_complex defects & NullPhiStructure
    mc_cells = [("MAJ", "MAJ", 1.0, 0.05), ("AND", "AND", 1.0, 0.05), ("XOR", "AND", 1.0, 0.05)]
    perm = (2, 3, 0, 1)
    singleton_count = 0
    null_phi_count = 0
    mc_flip_count = 0
    mc_flip_examples: List[Dict[str, Any]] = []
    mc_states_tested = 0

    for r_h, r_a, c, eps in mc_cells:
        tpm = build_tpm(r_h, r_a, c, eps)
        net1 = pyphi.Network(tpm, cm=CM, node_labels=NODE_LABELS)
        tpm2, cm2 = relabel_tpm_and_cm(tpm, CM, perm)
        net2 = pyphi.Network(tpm2, cm=cm2, node_labels=tuple(NODE_LABELS[perm[a]] for a in range(4)))
        for st in ALL_STATES:
            mc_states_tested += 1
            mc1 = pyphi.new_big_phi.maximal_complex(net1, st)
            st2 = tuple(st[perm[a]] for a in range(4))
            mc2 = pyphi.new_big_phi.maximal_complex(net2, st2)

            if isinstance(mc1, pyphi.new_big_phi.NullPhiStructure):
                null_phi_count += 1
                nodes1: Tuple[int, ...] = ()
            else:
                nodes1 = tuple(sorted(mc1.node_indices))
                if len(nodes1) == 1:
                    singleton_count += 1

            if isinstance(mc2, pyphi.new_big_phi.NullPhiStructure):
                nodes2_mapped: Tuple[int, ...] = ()
            else:
                nodes2_mapped = tuple(sorted(perm[i] for i in mc2.node_indices))

            if nodes1 != nodes2_mapped:
                mc_flip_count += 1
                if len(mc_flip_examples) < 5:
                    mc_flip_examples.append({
                        "cell": [r_h, r_a, c, eps],
                        "state": list(st),
                        "orig": list(nodes1),
                        "relabeled_mapped_back": list(nodes2_mapped),
                    })

    # Also verify NullPhiStructure attribute error directly
    null_attr_error = False
    try:
        _ = pyphi.new_big_phi.NullPhiStructure().node_indices
    except AttributeError:
        null_attr_error = True

    # PYPHI-08: conditionally_independent on 2D SBN TPM
    ci_repro = False
    ci_detail = ""
    try:
        _ = pyphi.tpm.ExplicitTPM(base_tpm).conditionally_independent()
        ci_detail = "returned without error"
    except Exception as exc:
        ci_repro = True
        ci_detail = f"raised {type(exc).__name__}: {exc}"

    # PYPHI-09: StateUnreachableError pickle doubling
    live_unreach = sum(r["unreachable_count"] for r in unique_results.values())
    live_doubled = sum(r["pickle_doubled_count"] for r in unique_results.values())
    synth_err = pyphi.exceptions.StateUnreachableError((0, 0, 0, 0))
    direct_before = len(str(synth_err))
    direct_after = len(str(pickle.loads(pickle.dumps(synth_err))))

    # PYPHI-10: _cut_matrices asymmetric matrices
    cm_mats = list(pyphi.partition._cut_matrices(4))
    asym_mats = sum(1 for m in cm_mats if not np.array_equal(m, m.T))

    # PYPHI-11: subsystem reachability validation on deterministic eps=0.0 network
    # Check (XOR, XOR) and (XOR, AND) at c=1.0, eps=0.0
    p11_cell = ("XOR", "XOR", 1.0, 0.0)
    p11_tpm = build_tpm(*p11_cell)
    # Check full-system state reachability (in-degrees in state-by-state transitions)
    # For deterministic TPM, each row s maps to a single next state
    next_states = [
        sum(int(round(p11_tpm[s, i])) << i for i in range(4))
        for s in range(16)
    ]
    reachable_full = set(next_states)
    net_p11 = pyphi.Network(p11_tpm, cm=CM, node_labels=NODE_LABELS)

    flagged_with_val = 0
    flagged_on_reachable_full = 0
    flagged_without_val = 0
    phi_with_val: List[float] = []
    phi_without_val: List[float] = []

    old_val = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = True
        for s_idx, st in enumerate(ALL_STATES):
            best = 0.0
            for sub in CANDIDATE_SUBSETS:
                extra_sia_calls += 1
                try:
                    ss = pyphi.Subsystem(net_p11, st, sub)
                    val = max(0.0, float(pyphi.new_big_phi.sia(ss).phi))
                except pyphi.exceptions.StateUnreachableError:
                    flagged_with_val += 1
                    if s_idx in reachable_full:
                        flagged_on_reachable_full += 1
                    val = 0.0
                if val > best:
                    best = val
            phi_with_val.append(best)

        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        for st in ALL_STATES:
            best = 0.0
            for sub in CANDIDATE_SUBSETS:
                extra_sia_calls += 1
                try:
                    ss = pyphi.Subsystem(net_p11, st, sub)
                    val = max(0.0, float(pyphi.new_big_phi.sia(ss).phi))
                except pyphi.exceptions.StateUnreachableError:
                    flagged_without_val += 1
                    val = 0.0
                if val > best:
                    best = val
            phi_without_val.append(best)
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = old_val

    defects = {
        "PYPHI-01_negative_raw_sia_phi": {
            "location": "new_big_phi/__init__.py:297-413",
            "reproduced": neg_count > 0,
            "negative_count": neg_count,
            "sweep_sia_calls": sweep_sia,
            "min_raw_phi": min_raw,
        },
        "PYPHI-02_relabeling_asymmetry": {
            "location": "new_big_phi/__init__.py:297-413 (root causes: subsystem.py:1039-1056 ties[0]; new_big_phi/__init__.py:369-409 shortcircuit)",
            "reproduced": (c2_res["raw_asym_count"] > 0) or (c2_res["clamped_asym_count"] > 0),
            "total_pairs": c2_res["total_pairs"],
            "raw_asym_count": c2_res["raw_asym_count"],
            "max_raw_asym": c2_res["max_raw_asym"],
            "clamped_asym_count": c2_res["clamped_asym_count"],
            "max_clamped_asym": c2_res["max_clamped_asym"],
        },
        "PYPHI-03_infer_cm_mutations": {
            "location": "tpm.py:478",
            "reproduced": cm_mutated > 0,
            "networks_tested": cm_tested,
            "mutated_networks": cm_mutated,
            "false_edges": false_edges,
            "missing_edges": missing_edges,
            "examples": cm_examples,
        },
        "PYPHI-04_cm_none_slowdown_and_drift": {
            "location": "network.py:58-75",
            "reproduced": (drift_count > 0) or (slowdown_x > 1.25),
            "t_with_cm_s": round(t_with_cm, 4),
            "t_cm_none_s": round(t_cm_none, 4),
            "slowdown_x": round(slowdown_x, 3),
            "drift_count": drift_count,
            "max_clamped_drift": max_drift,
            "evaluations": len(vals_cm),
        },
        "PYPHI-05_ghost_edge_1e9_sensitivity": {
            "location": "tpm.py:478",
            "reproduced": ghost_repro,
            "probes": ghost_probes,
        },
        "PYPHI-06_maximal_complex_defects": {
            "location": "new_big_phi/__init__.py:578",
            "reproduced": (singleton_count > 0) or (null_phi_count > 0) or (mc_flip_count > 0),
            "states_tested": mc_states_tested,
            "singleton_count": singleton_count,
            "null_phi_structure_count": null_phi_count,
            "relabeling_flip_count": mc_flip_count,
            "flip_examples": mc_flip_examples,
        },
        "PYPHI-07_null_phi_structure_attr_error": {
            "location": "new_big_phi/__init__.py:519-526",
            "reproduced": (null_phi_count > 0) or null_attr_error,
            "null_occurrences_in_mc": null_phi_count,
            "direct_node_indices_attr_error": null_attr_error,
        },
        "PYPHI-08_conditionally_independent_2d_sbn": {
            "location": "tpm.py:329",
            "reproduced": ci_repro,
            "detail": ci_detail,
        },
        "PYPHI-09_state_unreachable_pickle_doubling": {
            "location": "exceptions.py:13-19",
            "reproduced": direct_after > direct_before,
            "live_unreachable_count": live_unreach,
            "live_pickle_doubled_count": live_doubled,
            "direct_pickle_len_before": direct_before,
            "direct_pickle_len_after": direct_after,
        },
        "PYPHI-10_cut_matrices_symmetric_asymmetry": {
            "location": "partition.py:721",
            "reproduced": asym_mats > 0,
            "total_matrices": len(cm_mats),
            "asymmetric_count": asym_mats,
        },
        "PYPHI-11_subsystem_reachability_eps0": {
            "location": "validate.py:121-132 (called from subsystem.py:110-111)",
            "reproduced": flagged_with_val > flagged_without_val,
            "cell": list(p11_cell),
            "full_system_reachable_states": len(reachable_full),
            "flagged_with_validation": flagged_with_val,
            "flagged_on_reachable_full_states": flagged_on_reachable_full,
            "flagged_without_validation": flagged_without_val,
            "mean_winning_phi_with_validation": float(np.mean(phi_with_val)),
            "mean_winning_phi_without_validation": float(np.mean(phi_without_val)),
        },
    }

    reproduced_count = sum(1 for d in defects.values() if d["reproduced"])
    audit = {
        "total_probes": len(defects),
        "reproduced_count": reproduced_count,
        "defects": defects,
    }
    return audit, extra_sia_calls


def evaluate_hypotheses(
    main_rows: List[Dict[str, Any]],
    corner_rows: List[Dict[str, Any]],
    audit: Dict[str, Any],
) -> Dict[str, Any]:
    """Evaluate pre-registered H1-H6 quantitatively."""
    c1_rows = [r for r in main_rows if abs(r["coupling"] - 1.0) < 1e-9]
    by_pair = {(r["r_H"], r["r_A"]): r for r in c1_rows}

    # H1: homogeneous diagonal vs heterogeneous off-diagonal Phi_4
    diag = [r["mean_phi_4"] for r in c1_rows if r["homogeneous"]]
    offdiag = [r["mean_phi_4"] for r in c1_rows if not r["homogeneous"]]
    mean_diag = float(np.mean(diag))
    mean_offdiag = float(np.mean(offdiag))
    h1_diff = mean_diag - mean_offdiag
    h1_supported = h1_diff >= 0.15

    # H2: (AND, XOR) - (XOR, AND) >= 0.05
    phi_and_xor = by_pair[("AND", "XOR")]["mean_phi_4"]
    phi_xor_and = by_pair[("XOR", "AND")]["mean_phi_4"]
    h2_diff = phi_and_xor - phi_xor_and
    h2_supported = h2_diff >= 0.05

    # H3: off-diagonal AI inclusion - Human inclusion >= +0.05 (5 pp)
    off_rows = [r for r in c1_rows if not r["homogeneous"]]
    mean_ai_inc = float(np.mean([r["ai_inclusion_rate"] for r in off_rows]))
    mean_h_inc = float(np.mean([r["human_inclusion_rate"] for r in off_rows]))
    h3_diff_pp = (mean_ai_inc - mean_h_inc) * 100.0
    h3_supported = h3_diff_pp >= 5.0

    # H4: (XOR, XOR) highest full-system win rate >= 0.75 AND >= 6/12 off-diagonal <= 0.25
    xor_xor_win = by_pair[("XOR", "XOR")]["full_win_rate"]
    max_win = max(r["full_win_rate"] for r in c1_rows)
    xor_is_highest = xor_xor_win >= max_win - 1e-12
    off_le_25 = sum(1 for r in off_rows if r["full_win_rate"] <= 0.25 + 1e-12)
    h4_supported = xor_is_highest and (xor_xor_win >= 0.75 - 1e-12) and (off_le_25 >= 6)

    # H5: noise monotonicity on 3 homogeneous corners AND >= 1 bump on 4 mixed corners
    corner_by_pair: Dict[Tuple[str, str], List[Dict[str, Any]]] = {}
    for r in corner_rows:
        corner_by_pair.setdefault((r["r_H"], r["r_A"]), []).append(r)
    for k in corner_by_pair:
        corner_by_pair[k].sort(key=lambda x: x["eps"])

    homo_pairs = [("XOR", "XOR"), ("AND", "AND"), ("MAJ", "MAJ")]
    mixed_pairs = [("XOR", "AND"), ("AND", "XOR"), ("XOR", "MAJ"), ("MAJ", "XOR")]

    homo_mono = {}
    for p in homo_pairs:
        vals = [r["mean_phi_4"] for r in corner_by_pair[p]]
        bumps = [vals[i] - vals[i - 1] for i in range(1, len(vals)) if vals[i] > vals[i - 1] + 1e-9]
        homo_mono[f"{p[0]}_{p[1]}"] = {"monotone": len(bumps) == 0, "max_bump": max(bumps) if bumps else 0.0}

    mixed_bumps = {}
    for p in mixed_pairs:
        vals = [r["mean_phi_4"] for r in corner_by_pair[p]]
        bumps = [vals[i] - vals[i - 1] for i in range(1, len(vals)) if vals[i] > vals[i - 1] + 1e-4]
        mixed_bumps[f"{p[0]}_{p[1]}"] = {"has_bump": len(bumps) > 0, "max_bump": max(bumps) if bumps else 0.0}

    all_homo_mono = all(v["monotone"] for v in homo_mono.values())
    mixed_bump_count = sum(1 for v in mixed_bumps.values() if v["has_bump"])
    h5_supported = all_homo_mono and (mixed_bump_count >= 1)

    # H6: >= 7 of 11 PyPhi defects reproduced
    h6_supported = audit["reproduced_count"] >= 7

    return {
        "H1": {
            "verdict": "SUPPORTED" if h1_supported else "REFUTED",
            "mean_diag_phi_4": mean_diag,
            "mean_offdiag_phi_4": mean_offdiag,
            "diff_diag_minus_offdiag": h1_diff,
            "threshold": 0.15,
        },
        "H2": {
            "verdict": "SUPPORTED" if h2_supported else "REFUTED",
            "phi_4_AND_XOR": phi_and_xor,
            "phi_4_XOR_AND": phi_xor_and,
            "diff_AND_XOR_minus_XOR_AND": h2_diff,
            "threshold": 0.05,
        },
        "H3": {
            "verdict": "SUPPORTED" if h3_supported else "REFUTED",
            "mean_offdiag_ai_inclusion": mean_ai_inc,
            "mean_offdiag_human_inclusion": mean_h_inc,
            "diff_pp": h3_diff_pp,
            "threshold_pp": 5.0,
        },
        "H4": {
            "verdict": "SUPPORTED" if h4_supported else "REFUTED",
            "xor_xor_full_win_rate": xor_xor_win,
            "max_full_win_rate": max_win,
            "xor_is_highest": xor_is_highest,
            "offdiag_le_25pct_count": off_le_25,
            "offdiag_total": len(off_rows),
        },
        "H5": {
            "verdict": "SUPPORTED" if h5_supported else "REFUTED",
            "all_homogeneous_monotone": all_homo_mono,
            "mixed_bump_count": mixed_bump_count,
            "homogeneous_detail": homo_mono,
            "mixed_detail": mixed_bumps,
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_supported else "REFUTED",
            "reproduced_count": audit["reproduced_count"],
            "total_probes": audit["total_probes"],
            "threshold": 7,
        },
    }


def run_quick() -> int:
    t0 = time.perf_counter()
    quick_cells = [
        ("XOR", "XOR", 1.0, 0.05),
        ("AND", "AND", 1.0, 0.05),
        ("XOR", "AND", 1.0, 0.05),
        ("AND", "XOR", 1.0, 0.05),
        ("XOR", "XOR", 1.0, 0.50),
    ]
    res = {c: evaluate_network(c) for c in quick_cells}

    # C1 null check
    c1_pass = (
        res[("XOR", "XOR", 1.0, 0.50)]["mean_phi_4"] == 0.0
        and res[("XOR", "XOR", 1.0, 0.50)]["mean_win_phi"] == 0.0
    )

    # C2 relabeling check on (XOR, XOR) and (XOR, AND)
    c2 = run_c2_relabeling([("XOR", "XOR", 1.0, 0.05), ("XOR", "AND", 1.0, 0.05)])

    # C3 CM exactness + PyPhi integrity
    cm_ok = True
    for c in quick_cells[:4]:
        inferred = np.array(pyphi.tpm.ExplicitTPM(build_tpm(*c)).infer_cm(), dtype=int)
        if not np.array_equal(inferred, CM):
            cm_ok = False
    integrity = check_pyphi_integrity()
    c3_pass = cm_ok and integrity["modified_count"] == 0

    elapsed = time.perf_counter() - t0
    print(f"heterogeneous_rule_mismatch_n4 quick check ({elapsed:.2f}s)")
    print(f"C1 null (eps=0.50): {'PASS' if c1_pass else 'FAIL'}")
    print(
        f"C2 relabeling (352 pairs): raw_asym={c2['raw_asym_count']} "
        f"clamped_asym={c2['clamped_asym_count']} max_clamped_diff={c2['max_clamped_asym']:.6f}"
    )
    print(
        f"C3 CM exact + PyPhi integrity: {'PASS' if c3_pass else 'FAIL'} "
        f"({integrity['modified_count']}/{integrity['py_files_checked']} modified)"
    )
    for pair in (("XOR", "XOR"), ("AND", "AND"), ("XOR", "AND"), ("AND", "XOR")):
        r = res[(pair[0], pair[1], 1.0, 0.05)]
        print(
            f"pair=({pair[0]},{pair[1]}) mean_phi_4={r['mean_phi_4']:.6f} "
            f"full_win={r['full_win_rate']:.4f} "
            f"H_inc={r['human_inclusion_rate']:.4f} AI_inc={r['ai_inclusion_rate']:.4f}"
        )
    print("QUICK RUN COMPLETE")
    return 0 if (c1_pass and c3_pass) else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Heterogeneous rule mismatch n=4 IIT 4.0 study")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification subset")
    args = parser.parse_args()

    if args.quick:
        return run_quick()

    jobs = max(1, min(2, args.jobs))
    t0 = time.perf_counter()

    # Build unique network task list
    main_keys = [
        (r_h, r_a, c, MAIN_EPS)
        for r_h in RULES
        for r_a in RULES
        for c in COUPLINGS
    ]
    corner_keys = [
        (r_h, r_a, 1.0, eps)
        for (r_h, r_a) in CORNER_PAIRS
        for eps in CORNER_EPS_LIST
    ]
    unique_keys = list(dict.fromkeys(main_keys + corner_keys))

    print(f"Evaluating {len(unique_keys)} unique networks with jobs={jobs}...", flush=True)
    if jobs > 1:
        with mp.Pool(processes=jobs, initializer=_init_worker) as pool:
            results_list = pool.map(evaluate_network, unique_keys)
    else:
        results_list = [evaluate_network(k) for k in unique_keys]

    unique_results = dict(zip(unique_keys, results_list))
    main_rows = [unique_results[k] for k in main_keys]
    corner_rows = [unique_results[k] for k in corner_keys]

    # C1: eps = 0.50 null across all 7 corner pairs
    null_rows = [unique_results[(r_h, r_a, 1.0, 0.50)] for (r_h, r_a) in CORNER_PAIRS]
    c1_max_phi = max(max(r["mean_phi_4"], r["mean_win_phi"]) for r in null_rows)
    c1_res = {
        "pass": c1_max_phi == 0.0,
        "networks_checked": len(null_rows),
        "max_clamped_phi": c1_max_phi,
    }

    # C2: relabeling invariance on 4 representative networks at c=1.0, eps=0.05
    c2_cells = [
        ("XOR", "XOR", 1.0, 0.05),
        ("AND", "AND", 1.0, 0.05),
        ("MAJ", "MAJ", 1.0, 0.05),
        ("XOR", "AND", 1.0, 0.05),
    ]
    c2_res = run_c2_relabeling(c2_cells)

    # PyPhi 4.0 upstream defect audit (includes CM exactness check across all 60 non-null networks)
    audit, audit_sia_calls = run_pyphi_audit(unique_results, c2_res)

    # C3: CM exactness + PyPhi integrity
    integrity = check_pyphi_integrity()
    cm_defect = audit["defects"]["PYPHI-03_infer_cm_mutations"]
    c3_res = {
        "pass": (cm_defect["mutated_networks"] == 0) and (integrity["modified_count"] == 0),
        "cm_networks_checked": cm_defect["networks_tested"],
        "cm_mutated": cm_defect["mutated_networks"],
        "pyphi_integrity": integrity,
    }

    # Hypotheses H1-H6
    hypotheses = evaluate_hypotheses(main_rows, corner_rows, audit)

    elapsed = time.perf_counter() - t0
    sweep_sia_calls = sum(r["sia_calls"] for r in unique_results.values())
    total_sia_calls = sweep_sia_calls + c2_res["sia_calls"] + audit_sia_calls

    summary = {
        "study": "heterogeneous_rule_mismatch_n4",
        "topology": {
            "nodes": list(NODE_LABELS),
            "parents": {NODE_LABELS[i]: [NODE_LABELS[j] for j in PARENTS[i]] for i in range(4)},
            "cm": CM.tolist(),
            "in_degrees": [len(p) for p in PARENTS],
            "out_degrees": [int(np.sum(CM[i, :])) for i in range(4)],
            "total_edges": int(np.sum(CM)),
        },
        "scale": {
            "unique_networks": len(unique_keys),
            "main_grid_evaluations": len(main_rows),
            "corner_noise_evaluations": len(corner_rows),
            "sweep_sia_calls": sweep_sia_calls,
            "c2_sia_calls": c2_res["sia_calls"],
            "audit_sia_calls": audit_sia_calls,
            "total_sia_calls": total_sia_calls,
            "runtime_s": round(elapsed, 2),
            "jobs": jobs,
        },
        "controls": {
            "C1_null_eps050": c1_res,
            "C2_relabeling": c2_res,
            "C3_cm_and_integrity": c3_res,
        },
        "hypotheses": hypotheses,
        "main_grid": main_rows,
        "corner_noise": corner_rows,
    }

    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    with open(os.path.join(out_dir, "pyphi_audit.json"), "w") as f:
        json.dump(audit, f, indent=2)

    print(
        f"DONE in {elapsed:.2f}s | unique_nets={len(unique_keys)} "
        f"| total_sia={total_sia_calls} | PyPhi defects={audit['reproduced_count']}/{audit['total_probes']}"
    )
    print(f"Controls: C1={'PASS' if c1_res['pass'] else 'FAIL'}, C2_clamped={'PASS' if c2_res['clamped_pass'] else 'FAIL'} (raw_asym={c2_res['raw_asym_count']}, clamped_asym={c2_res['clamped_asym_count']}), C3={'PASS' if c3_res['pass'] else 'FAIL'}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {hk}: {hypotheses[hk]['verdict']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
