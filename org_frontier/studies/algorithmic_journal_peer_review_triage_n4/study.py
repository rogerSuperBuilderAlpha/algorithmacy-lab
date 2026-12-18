#!/usr/bin/env python3
"""Exact IIT 4.0 study of Algorithmic Journal Peer Review & Desk-Reject Triage (n = 4).

Nodes (n = 4):
  0: U (Author)
  1: E (Handling Editor)
  2: A (Automated Desk-Reject / Integrity Screener)
  3: R (Peer Referee)

Run full study:
  PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_journal_peer_review_triage_n4.study --full --jobs 2

Run quick CI verification (< 45 s):
  PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_journal_peer_review_triage_n4.study --quick
"""

from __future__ import annotations

import argparse
import hashlib
import inspect
import itertools
import json
import os
import pathlib
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")

import numpy as np
import pyphi
from pyphi import convert, exceptions, new_big_phi, partition, tpm as pyphi_tpm
from pyphi.new_big_phi import NullPhiStructure, maximal_complex, sia

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("U", "E", "A", "R")
N_NODES = 4
RULES = ("AND", "XOR", "MAJ")
GRID_VALUES = (0.0, 0.25, 0.50, 0.75, 1.0)
ANCHOR_CORNERS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
NOISE_VALUES = (0.01, 0.05, 0.15, 0.30, 0.50)
ALL_STATES = tuple(itertools.product((0, 1), repeat=N_NODES))
MULTI_SUBSYSTEMS = tuple(
    sub
    for k in range(2, N_NODES + 1)
    for sub in itertools.combinations(range(N_NODES), k)
)
TOL = 1e-12
STUDY_DIR = pathlib.Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def _apply_rule(rule: str, bits: tuple[int, ...]) -> int:
    s = sum(bits)
    k = len(bits)
    if rule == "AND":
        return 1 if s == k else 0
    if rule == "XOR":
        return s % 2
    if rule == "MAJ":
        return 1 if s >= (k + 1) // 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def _clean_probs(state: tuple[int, int, int, int], a: float, r: float, rule: str) -> tuple[float, float, float, float]:
    u, e, al, ref = state
    # Corner (0, 0): manual desk dyad {U, E}
    f00 = (_apply_rule(rule, (u, e)), _apply_rule(rule, (u, e)), al, ref)
    # Corner (1, 0): automated desk-reject dyad {E, A}
    f10 = (u, _apply_rule(rule, (e, al)), _apply_rule(rule, (e, al)), ref)
    # Corner (0, 1): traditional peer-review triad {U, E, R}
    f01 = (
        _apply_rule(rule, (u, e, ref)),
        _apply_rule(rule, (u, e, ref)),
        al,
        _apply_rule(rule, (u, e, ref)),
    )
    # Corner (1, 1): full 4-node human-in-the-loop peer review {U, E, A, R}
    f11 = (
        _apply_rule(rule, (u, e, ref)),
        _apply_rule(rule, (e, al, ref)),
        _apply_rule(rule, (u, e, al)),
        _apply_rule(rule, (u, al, ref)),
    )

    w00 = (1.0 - a) * (1.0 - r)
    w10 = a * (1.0 - r)
    w01 = (1.0 - a) * r
    w11 = a * r

    return tuple(
        w00 * f00[i] + w10 * f10[i] + w01 * f01[i] + w11 * f11[i]
        for i in range(N_NODES)
    )


def build_tpm_and_cm(a: float, r: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build 2^4 x 4 state-by-node TPM (little-endian state order) and structural CM."""
    clean = np.zeros((1 << N_NODES, N_NODES), dtype=np.float64)
    for idx in range(1 << N_NODES):
        state = convert.le_index2state(idx, N_NODES)
        clean[idx] = _clean_probs(state, a, r, rule)

    # Structural CM from clean probabilities (preserved even at eps = 0.50 for C3)
    cm = np.zeros((N_NODES, N_NODES), dtype=np.int64)
    for j in range(N_NODES):
        bit = 1 << j
        for idx in range(1 << N_NODES):
            if idx & bit:
                continue
            diff = np.abs(clean[idx] - clean[idx | bit])
            for i in range(N_NODES):
                if diff[i] > 1e-12:
                    cm[j, i] = 1

    noisy = (1.0 - eps) * clean + eps * (1.0 - clean)
    return noisy, cm


def compute_pyphi_tree_sha256() -> dict[str, Any]:
    root = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for p in files:
        rel = p.relative_to(root).as_posix()
        h.update(rel.encode("utf-8") + b"\0")
        h.update(p.read_bytes())
    return {
        "root": str(root),
        "file_count": len(files),
        "sha256": h.hexdigest(),
    }


def _subset_name(sub: tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in sub)


def evaluate_network_cell(args: tuple[float, float, str, float]) -> dict[str, Any]:
    """Evaluate all 11 multi-node subsystems across all reachable states for one network."""
    a, r, rule, eps = args
    tpm_arr, cm_arr = build_tpm_and_cm(a, r, rule, eps)
    net = pyphi.Network(tpm_arr, cm=cm_arr, node_labels=NODE_LABELS)

    total_calls = 0
    neg_calls = 0
    min_raw_phi = 0.0
    min_raw_detail: dict[str, Any] | None = None
    reachable_states = 0
    unreachable_states = 0
    positive_states = 0
    tie_states = 0

    winner_counts: dict[str, int] = {}
    unique_4node_wins = 0
    actor_inclusions_pos = {lbl: 0 for lbl in NODE_LABELS}
    actor_inclusions_all = {lbl: 0 for lbl in NODE_LABELS}
    phi4_clamped_list: list[float] = []
    max_phi_clamped_list: list[float] = []

    for state in ALL_STATES:
        # Check reachability on full 4-node subsystem first
        try:
            full_sub = pyphi.Subsystem(net, state, (0, 1, 2, 3))
        except exceptions.StateUnreachableError:
            unreachable_states += 1
            continue

        reachable_states += 1
        sub_clamped: dict[tuple[int, ...], float] = {}
        for sub in MULTI_SUBSYSTEMS:
            if len(sub) == N_NODES:
                subsystem = full_sub
            else:
                try:
                    subsystem = pyphi.Subsystem(net, state, sub)
                except exceptions.StateUnreachableError:
                    sub_clamped[sub] = 0.0
                    continue
            res = sia(subsystem)
            raw_phi = float(res.phi)
            total_calls += 1
            if raw_phi < -TOL:
                neg_calls += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
                    min_raw_detail = {
                        "state": list(state),
                        "subsystem": _subset_name(sub),
                        "raw_phi": raw_phi,
                    }
            clamped = raw_phi if raw_phi > TOL else 0.0
            sub_clamped[sub] = clamped

        phi4 = sub_clamped[(0, 1, 2, 3)]
        phi4_clamped_list.append(phi4)
        best_phi = max(sub_clamped.values())
        max_phi_clamped_list.append(best_phi)

        if best_phi > TOL:
            positive_states += 1
            winners = [sub for sub, val in sub_clamped.items() if abs(val - best_phi) <= TOL]
            if len(winners) == 1:
                w = winners[0]
                w_name = _subset_name(w)
                winner_counts[w_name] = winner_counts.get(w_name, 0) + 1
                if w == (0, 1, 2, 3):
                    unique_4node_wins += 1
            else:
                tie_states += 1
                tie_key = "TIE:" + "+".join(sorted(_subset_name(w) for w in winners))
                winner_counts[tie_key] = winner_counts.get(tie_key, 0) + 1

            # Actor inclusion: actor is included if present in at least one winning maximal complex
            # (for unique winners, exact membership; for ties, fractional or union? We record exact union
            # AND also verify whether ties occur.)
            winning_actors = set().union(*winners)
            for idx_actor in winning_actors:
                lbl = NODE_LABELS[idx_actor]
                actor_inclusions_pos[lbl] += 1
                actor_inclusions_all[lbl] += 1

    mean_phi4 = float(np.mean(phi4_clamped_list)) if phi4_clamped_list else 0.0
    mean_max_phi = float(np.mean(max_phi_clamped_list)) if max_phi_clamped_list else 0.0

    inc_pos_pct = {
        lbl: (100.0 * actor_inclusions_pos[lbl] / positive_states if positive_states > 0 else 0.0)
        for lbl in NODE_LABELS
    }
    inc_all_pct = {
        lbl: (100.0 * actor_inclusions_all[lbl] / reachable_states if reachable_states > 0 else 0.0)
        for lbl in NODE_LABELS
    }

    return {
        "a": a,
        "r": r,
        "rule": rule,
        "eps": eps,
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "positive_states": positive_states,
        "tie_states": tie_states,
        "total_calls": total_calls,
        "neg_calls": neg_calls,
        "min_raw_phi": min_raw_phi,
        "min_raw_detail": min_raw_detail,
        "mean_phi4": mean_phi4,
        "mean_max_phi": mean_max_phi,
        "unique_4node_wins": unique_4node_wins,
        "unique_4node_pct_pos": (100.0 * unique_4node_wins / positive_states if positive_states > 0 else 0.0),
        "unique_4node_pct_all": (100.0 * unique_4node_wins / reachable_states if reachable_states > 0 else 0.0),
        "winner_counts": winner_counts,
        "actor_inclusion_pos_pct": inc_pos_pct,
        "actor_inclusion_all_pct": inc_all_pct,
    }


def run_control_c1() -> dict[str, Any]:
    """C1: Decoupled 4-node self-copy network (CM = I_4, eps = 0.05)."""
    eps = 0.05
    clean = np.zeros((1 << N_NODES, N_NODES), dtype=np.float64)
    for idx in range(1 << N_NODES):
        clean[idx] = convert.le_index2state(idx, N_NODES)
    tpm_arr = (1.0 - eps) * clean + eps * (1.0 - clean)
    cm_arr = np.eye(N_NODES, dtype=np.int64)
    net = pyphi.Network(tpm_arr, cm=cm_arr, node_labels=NODE_LABELS)

    max_clamped = 0.0
    max_abs_raw = 0.0
    calls = 0
    for state in ALL_STATES:
        for sub in MULTI_SUBSYSTEMS:
            res = sia(pyphi.Subsystem(net, state, sub))
            raw = float(res.phi)
            clamped = raw if raw > TOL else 0.0
            max_clamped = max(max_clamped, clamped)
            max_abs_raw = max(max_abs_raw, abs(raw))
            calls += 1
    return {
        "name": "C1_decoupled_null",
        "calls": calls,
        "max_clamped_phi": max_clamped,
        "max_abs_raw_phi": max_abs_raw,
        "passed": max_clamped <= TOL,
    }


def _permute_tpm_cm(tpm_arr: np.ndarray, cm_arr: np.ndarray, perm: tuple[int, ...]) -> tuple[np.ndarray, np.ndarray]:
    """Permute node order: new node k corresponds to old node perm[k]."""
    new_tpm = np.zeros_like(tpm_arr)
    for new_idx in range(1 << N_NODES):
        new_state = convert.le_index2state(new_idx, N_NODES)
        old_state = [0] * N_NODES
        for k, old_i in enumerate(perm):
            old_state[old_i] = new_state[k]
        old_idx = convert.state2le_index(tuple(old_state))
        for k, old_i in enumerate(perm):
            new_tpm[new_idx, k] = tpm_arr[old_idx, old_i]
    new_cm = cm_arr[np.ix_(perm, perm)]
    return new_tpm, new_cm


def run_control_c2() -> dict[str, Any]:
    """C2: Exact node-order reversal (U, E, A, R) -> (R, A, E, U) at (1.0, 1.0, eps=0.05)."""
    perm = (3, 2, 1, 0)
    rev_labels = tuple(NODE_LABELS[i] for i in perm)
    max_tpm_err = 0.0
    max_clamped_phi4_diff = 0.0
    max_clamped_all_diff = 0.0
    max_raw_diff = 0.0
    raw_asym_count = 0
    clamped_asym_count = 0
    worst_raw_asym: dict[str, Any] | None = None
    worst_clamped_asym: dict[str, Any] | None = None
    pairs_checked = 0

    for rule in RULES:
        tpm_orig, cm_orig = build_tpm_and_cm(1.0, 1.0, rule, 0.05)
        tpm_rev, cm_rev = _permute_tpm_cm(tpm_orig, cm_orig, perm)
        # Verify round-trip isomorphism
        tpm_back, cm_back = _permute_tpm_cm(tpm_rev, cm_rev, perm)
        max_tpm_err = max(max_tpm_err, float(np.max(np.abs(tpm_orig - tpm_back))))
        assert np.array_equal(cm_orig, cm_back)

        net_orig = pyphi.Network(tpm_orig, cm=cm_orig, node_labels=NODE_LABELS)
        net_rev = pyphi.Network(tpm_rev, cm=cm_rev, node_labels=rev_labels)

        for state in ALL_STATES:
            rev_state = tuple(state[i] for i in perm)
            for sub in MULTI_SUBSYSTEMS:
                rev_sub = tuple(sorted(perm.index(i) for i in sub))
                raw_o = float(sia(pyphi.Subsystem(net_orig, state, sub)).phi)
                raw_r = float(sia(pyphi.Subsystem(net_rev, rev_state, rev_sub)).phi)
                cl_o = raw_o if raw_o > TOL else 0.0
                cl_r = raw_r if raw_r > TOL else 0.0
                pairs_checked += 1

                rdiff = abs(raw_o - raw_r)
                cdiff = abs(cl_o - cl_r)
                if rdiff > 1e-9:
                    raw_asym_count += 1
                    if rdiff > max_raw_diff:
                        max_raw_diff = rdiff
                        worst_raw_asym = {
                            "rule": rule,
                            "state": list(state),
                            "subsystem": _subset_name(sub),
                            "orig_raw_phi": raw_o,
                            "rev_raw_phi": raw_r,
                            "abs_diff": rdiff,
                        }
                if cdiff > 1e-9:
                    clamped_asym_count += 1
                    if cdiff > max_clamped_all_diff:
                        max_clamped_all_diff = cdiff
                        worst_clamped_asym = {
                            "rule": rule,
                            "state": list(state),
                            "subsystem": _subset_name(sub),
                            "orig_clamped_phi": cl_o,
                            "rev_clamped_phi": cl_r,
                            "orig_raw_phi": raw_o,
                            "rev_raw_phi": raw_r,
                            "abs_diff": cdiff,
                        }
                if len(sub) == N_NODES:
                    max_clamped_phi4_diff = max(max_clamped_phi4_diff, cdiff)

    return {
        "name": "C2_node_relabeling_invariance",
        "pairs_checked": pairs_checked,
        "max_tpm_isomorphism_error": max_tpm_err,
        "max_clamped_phi4_diff": max_clamped_phi4_diff,
        "max_clamped_all_diff": max_clamped_all_diff,
        "clamped_asym_count": clamped_asym_count,
        "worst_clamped_asym": worst_clamped_asym,
        "raw_asym_count": raw_asym_count,
        "max_raw_diff": max_raw_diff,
        "worst_raw_asym": worst_raw_asym,
        "phi4_invariant": max_clamped_phi4_diff <= 1e-9,
        "all_clamped_invariant": max_clamped_all_diff <= 1e-9,
        "passed": (max_tpm_err == 0.0 and max_clamped_phi4_diff <= 1e-9),
    }


def _raise_unreachable_worker(args: tuple[np.ndarray, np.ndarray, tuple[int, ...]]) -> str:
    tpm_arr, cm_arr, state = args
    net = pyphi.Network(tpm_arr, cm=cm_arr, node_labels=NODE_LABELS)
    pyphi.Subsystem(net, state, (0, 1, 2, 3))
    return "reachable"


def _source_loc(obj: Any) -> str:
    root = pathlib.Path(pyphi.__file__).resolve().parent
    f = pathlib.Path(inspect.getsourcefile(obj)).resolve().relative_to(root.parent).as_posix()
    lines, start = inspect.getsourcelines(obj)
    return f"{f}:{start}-{start + len(lines) - 1}"


def run_pyphi_audit(main_grid_results: list[dict[str, Any]], c2_res: dict[str, Any], quick: bool = False) -> dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream defect audit with exact file:line references."""
    defects: list[dict[str, Any]] = []

    # 1. Negative raw sia.phi values
    total_neg = sum(c["neg_calls"] for c in main_grid_results)
    total_calls = sum(c["total_calls"] for c in main_grid_results)
    min_cell = min(main_grid_results, key=lambda c: c["min_raw_phi"])
    defects.append({
        "id": "PYPHI-PR-01",
        "title": "Negative raw sia.phi returned by pyphi.new_big_phi.sia()",
        "location": _source_loc(sia),
        "reproduced": total_neg > 0,
        "evidence": {
            "negative_calls": total_neg,
            "total_calls": total_calls,
            "min_raw_phi": min_cell["min_raw_phi"],
            "worst_cell": {
                "a": min_cell["a"],
                "r": min_cell["r"],
                "rule": min_cell["rule"],
                "eps": min_cell["eps"],
                "detail": min_cell["min_raw_detail"],
            },
        },
    })

    # 2. Node-relabeling raw/clamped sia.phi asymmetry
    defects.append({
        "id": "PYPHI-PR-02",
        "title": "Node-relabeling asymmetry in pyphi.new_big_phi.sia()",
        "location": _source_loc(sia),
        "reproduced": c2_res["raw_asym_count"] > 0,
        "evidence": {
            "pairs_checked": c2_res["pairs_checked"],
            "max_tpm_isomorphism_error": c2_res["max_tpm_isomorphism_error"],
            "raw_asym_count": c2_res["raw_asym_count"],
            "max_raw_diff": c2_res["max_raw_diff"],
            "worst_raw_asym": c2_res["worst_raw_asym"],
            "clamped_asym_count": c2_res["clamped_asym_count"],
            "max_clamped_all_diff": c2_res["max_clamped_all_diff"],
            "worst_clamped_asym": c2_res["worst_clamped_asym"],
        },
    })

    # 3. sbn2sbs -> sbs2sbn float drift mutating ExplicitTPM.infer_cm()
    cells_to_check = main_grid_results if not quick else main_grid_results[:12]
    mutated_networks = 0
    false_edges_total = 0
    max_drift = 0.0
    for c in cells_to_check:
        tpm_arr, _ = build_tpm_and_cm(c["a"], c["r"], c["rule"], c["eps"])
        cm_before = pyphi_tpm.ExplicitTPM(tpm_arr).infer_cm()
        sbs = convert.state_by_node2state_by_state(tpm_arr)
        sbn_rt = convert.state_by_state2state_by_node(sbs)
        sbn_rt_2d = convert.to_2dimensional(sbn_rt)
        drift = float(np.max(np.abs(tpm_arr - sbn_rt_2d)))
        max_drift = max(max_drift, drift)
        cm_after = pyphi_tpm.ExplicitTPM(sbn_rt_2d).infer_cm()
        diff_edges = int(np.sum(cm_after != cm_before))
        if diff_edges > 0:
            mutated_networks += 1
            false_edges_total += int(np.sum((cm_after == 1) & (cm_before == 0)))
    defects.append({
        "id": "PYPHI-PR-03",
        "title": "sbn2sbs -> sbs2sbn float drift mutates ExplicitTPM.infer_cm()",
        "location": f"{_source_loc(convert.state_by_node2state_by_state)}; {_source_loc(convert.state_by_state2state_by_node)}; {_source_loc(pyphi_tpm.ExplicitTPM.infer_cm)}",
        "reproduced": mutated_networks > 0,
        "evidence": {
            "networks_checked": len(cells_to_check),
            "mutated_networks": mutated_networks,
            "false_edges_added": false_edges_total,
            "max_roundtrip_drift": max_drift,
        },
    })

    # 4. Network(tpm, cm=None) dense-CM slowdown and raw drift on sparse (1.0, 0.0, XOR, eps=0.05)
    tpm_sp, cm_sp = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    net_explicit = pyphi.Network(tpm_sp, cm=cm_sp, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_sp, cm=None, node_labels=NODE_LABELS)
    probe_states = ALL_STATES if not quick else ALL_STATES[:4]
    t0 = time.perf_counter()
    raw_exp = [float(sia(pyphi.Subsystem(net_explicit, s, (0, 1, 2, 3))).phi) for s in probe_states]
    t_exp = time.perf_counter() - t0
    t1 = time.perf_counter()
    raw_none = [float(sia(pyphi.Subsystem(net_none, s, (0, 1, 2, 3))).phi) for s in probe_states]
    t_none = time.perf_counter() - t1
    slowdown = t_none / max(t_exp, 1e-9)
    max_none_raw_diff = float(max(abs(x - y) for x, y in zip(raw_exp, raw_none)))
    defects.append({
        "id": "PYPHI-PR-04",
        "title": "Network(tpm, cm=None) defaults to dense all-ones CM causing major slowdown",
        "location": _source_loc(pyphi.Network.__init__),
        "reproduced": slowdown > 2.0,
        "evidence": {
            "states_timed": len(probe_states),
            "explicit_cm_seconds": round(t_exp, 6),
            "cm_none_seconds": round(t_none, 6),
            "slowdown_factor": round(slowdown, 2),
            "max_raw_phi_diff": max_none_raw_diff,
        },
    })

    # 5. NullPhiStructure missing .node_indices
    tpm_c1 = np.full((1 << N_NODES, N_NODES), 0.5, dtype=np.float64)
    net_null = pyphi.Network(tpm_c1, cm=np.eye(N_NODES, dtype=np.int64), node_labels=NODE_LABELS)
    null_missing_count = 0
    null_attr_err = None
    for s in ALL_STATES:
        mc = maximal_complex(net_null, s)
        # Check NullPhiStructure directly as well
        if not hasattr(mc, "node_indices"):
            null_missing_count += 1
    nps = NullPhiStructure()
    nps_has_attr = hasattr(nps, "node_indices")
    if not nps_has_attr:
        try:
            _ = nps.node_indices
        except AttributeError as exc:
            null_attr_err = str(exc)
    defects.append({
        "id": "PYPHI-PR-05",
        "title": "NullPhiStructure lacks .node_indices attribute",
        "location": _source_loc(NullPhiStructure),
        "reproduced": (not nps_has_attr),
        "evidence": {
            "null_phi_structure_has_node_indices": nps_has_attr,
            "attribute_error": null_attr_err,
            "maximal_complex_states_missing_node_indices": null_missing_count,
        },
    })

    # 6. ExplicitTPM.conditionally_independent() ValueError on 2D state-by-node TPM
    ci_error_type = None
    ci_error_msg = None
    try:
        pyphi_tpm.ExplicitTPM(tpm_sp).conditionally_independent()
    except Exception as exc:
        ci_error_type = type(exc).__name__
        ci_error_msg = str(exc)
    defects.append({
        "id": "PYPHI-PR-06",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on 2D SBN TPM",
        "location": _source_loc(pyphi_tpm.ExplicitTPM.conditionally_independent),
        "reproduced": ci_error_type is not None,
        "evidence": {
            "exception_type": ci_error_type,
            "exception_message": ci_error_msg,
        },
    })

    # 7. StateUnreachableError pickle message doubling (direct + live ProcessPoolExecutor)
    tpm_det, cm_det = build_tpm_and_cm(1.0, 0.0, "AND", 0.0)
    net_det = pyphi.Network(tpm_det, cm=cm_det, node_labels=NODE_LABELS)
    unreach_state = None
    orig_msg = None
    for s in ALL_STATES:
        try:
            pyphi.Subsystem(net_det, s, (0, 1, 2, 3))
        except exceptions.StateUnreachableError as exc:
            unreach_state = list(s)
            orig_msg = str(exc)
            unpickled = pickle.loads(pickle.dumps(exc))
            unpickled_msg = str(unpickled)
            break
    pool_msg = None
    if unreach_state is not None:
        with ProcessPoolExecutor(max_workers=1) as ex:
            fut = ex.submit(_raise_unreachable_worker, (tpm_det, cm_det, tuple(unreach_state)))
            try:
                fut.result()
            except exceptions.StateUnreachableError as exc:
                pool_msg = str(exc)
    defects.append({
        "id": "PYPHI-PR-07",
        "title": "StateUnreachableError doubles its error message on pickle/unpickle (including ProcessPoolExecutor)",
        "location": _source_loc(exceptions.StateUnreachableError),
        "reproduced": (orig_msg is not None and len(unpickled_msg) > len(orig_msg)),
        "evidence": {
            "unreachable_state": unreach_state,
            "original_len": len(orig_msg) if orig_msg else 0,
            "unpickled_len": len(unpickled_msg) if orig_msg else 0,
            "pool_len": len(pool_msg) if pool_msg else 0,
            "original_msg": orig_msg,
            "unpickled_msg": unpickled_msg if orig_msg else None,
            "pool_msg": pool_msg,
        },
    })

    # 8. pyphi.partition._cut_matrices(4, symmetric=True) asymmetry
    mats = list(partition._cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    defects.append({
        "id": "PYPHI-PR-08",
        "title": "pyphi.partition._cut_matrices(4, symmetric=True) yields asymmetric matrices",
        "location": _source_loc(partition._cut_matrices),
        "reproduced": asym_mats > 0,
        "evidence": {
            "total_matrices": len(mats),
            "asymmetric_matrices": asym_mats,
        },
    })

    # 9. maximal_complex() returning 1-node singletons on 4-node networks
    tpm_11, cm_11 = build_tpm_and_cm(1.0, 1.0, "MAJ", 0.05)
    net_11 = pyphi.Network(tpm_11, cm=cm_11, node_labels=NODE_LABELS)
    singleton_states = 0
    for s in ALL_STATES:
        mc = maximal_complex(net_11, s)
        if hasattr(mc, "subsystem") and len(mc.subsystem.node_indices) == 1:
            singleton_states += 1
        elif hasattr(mc, "node_indices") and len(mc.node_indices) == 1:
            singleton_states += 1
    defects.append({
        "id": "PYPHI-PR-09",
        "title": "pyphi.new_big_phi.maximal_complex() selects 1-node singletons over multi-node complexes",
        "location": _source_loc(maximal_complex),
        "reproduced": singleton_states > 0,
        "evidence": {
            "network": "(a=1.0, r=1.0, MAJ, eps=0.05)",
            "singleton_states": singleton_states,
            "total_states": len(ALL_STATES),
        },
    })

    reproduced_count = sum(1 for d in defects if d["reproduced"])
    return {
        "total_probes": len(defects),
        "reproduced_count": reproduced_count,
        "defects": defects,
    }


def evaluate_hypotheses(
    main_grid: list[dict[str, Any]],
    noise_sweep: list[dict[str, Any]],
    det_corners: list[dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    by_key = {(c["a"], c["r"], c["rule"], c["eps"]): c for c in (main_grid + noise_sweep + det_corners)}

    # H1: At (1.0, 0.0, 0.05), {E, A} uniquely wins 16/16 across AND, XOR, MAJ; U=0%, R=0%, mean_phi4=0
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        c = by_key[(1.0, 0.0, rule, 0.05)]
        ea_wins = c["winner_counts"].get("EA", 0)
        ok = (
            ea_wins == 16
            and c["actor_inclusion_all_pct"]["U"] == 0.0
            and c["actor_inclusion_all_pct"]["R"] == 0.0
            and c["mean_phi4"] <= TOL
        )
        h1_ok = h1_ok and ok
        h1_details[rule] = {
            "EA_unique_wins": ea_wins,
            "positive_states": c["positive_states"],
            "U_inc_pos_pct": c["actor_inclusion_pos_pct"]["U"],
            "R_inc_pos_pct": c["actor_inclusion_pos_pct"]["R"],
            "mean_phi4": c["mean_phi4"],
            "passed": ok,
        }

    # H2: At (1.0, 1.0, 0.05), U >= 50% and R >= 50% (pos states) across AND, XOR, MAJ
    h2_details = {}
    h2_ok = True
    for rule in RULES:
        c = by_key[(1.0, 1.0, rule, 0.05)]
        u_pct = c["actor_inclusion_pos_pct"]["U"]
        r_pct = c["actor_inclusion_pos_pct"]["R"]
        ok = (u_pct >= 50.0 and r_pct >= 50.0)
        h2_ok = h2_ok and ok
        h2_details[rule] = {
            "U_inc_pos_pct": round(u_pct, 4),
            "R_inc_pos_pct": round(r_pct, 4),
            "positive_states": c["positive_states"],
            "passed": ok,
        }

    # H3: At (1.0, 1.0, 0.05), XOR >= 80% unique 4-node wins (pos states); AND < 50%, MAJ < 50%
    h3_details = {}
    for rule in RULES:
        c = by_key[(1.0, 1.0, rule, 0.05)]
        h3_details[rule] = {
            "unique_4node_wins": c["unique_4node_wins"],
            "positive_states": c["positive_states"],
            "unique_4node_pct_pos": round(c["unique_4node_pct_pos"], 4),
            "unique_4node_pct_all": round(c["unique_4node_pct_all"], 4),
            "mean_phi4": c["mean_phi4"],
            "winner_counts": c["winner_counts"],
        }
    h3_ok = (
        h3_details["XOR"]["unique_4node_pct_pos"] >= 80.0
        and h3_details["AND"]["unique_4node_pct_pos"] < 50.0
        and h3_details["MAJ"]["unique_4node_pct_pos"] < 50.0
    )

    # H4: Main-grid mean clamped Phi_4 strictly orders XOR > AND > MAJ, and along r=0.0 U falls monotonically 100% -> 0%
    rule_means = {
        rule: float(np.mean([c["mean_phi4"] for c in main_grid if c["rule"] == rule]))
        for rule in RULES
    }
    ordering_ok = rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"]
    u_grad = {}
    grad_ok = True
    for rule in RULES:
        seq = [by_key[(a, 0.0, rule, 0.05)]["actor_inclusion_pos_pct"]["U"] for a in GRID_VALUES]
        mono = (
            abs(seq[0] - 100.0) <= 1e-9
            and abs(seq[-1] - 0.0) <= 1e-9
            and all(seq[i] >= seq[i + 1] - 1e-9 for i in range(len(seq) - 1))
        )
        grad_ok = grad_ok and mono
        u_grad[rule] = {"U_inc_pos_pct_by_a": [round(x, 4) for x in seq], "monotonic_100_to_0": mono}
    h4_ok = ordering_ok and grad_ok

    # H5: All 12 noise-sweep curves decay monotonically with eps (tol 1e-9) to 0.0 at eps=0.50
    eps_seq = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
    h5_curves = {}
    h5_mono_count = 0
    for a, r in ANCHOR_CORNERS:
        for rule in RULES:
            vals = [by_key[(a, r, rule, e)]["mean_max_phi"] for e in eps_seq]
            mono = all(vals[i] >= vals[i + 1] - 1e-9 for i in range(len(vals) - 1)) and vals[-1] <= TOL
            if mono:
                h5_mono_count += 1
            h5_curves[f"({a},{r})_{rule}"] = {
                "eps_values": list(eps_seq),
                "mean_max_phi": [round(v, 6) for v in vals],
                "monotonic": mono,
            }
    h5_ok = (h5_mono_count == 12)

    # H6: At least 6 distinct PyPhi 4.0 defects reproduced
    h6_ok = audit["reproduced_count"] >= 6

    return {
        "H1": {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "details": h1_details},
        "H2": {"verdict": "SUPPORTED" if h2_ok else "REFUTED", "details": h2_details},
        "H3": {"verdict": "SUPPORTED" if h3_ok else "REFUTED", "details": h3_details},
        "H4": {
            "verdict": "SUPPORTED" if h4_ok else "REFUTED",
            "details": {
                "main_grid_mean_phi4": rule_means,
                "ordering_XOR_gt_AND_gt_MAJ": ordering_ok,
                "zero_override_U_gradient": u_grad,
            },
        },
        "H5": {
            "verdict": "SUPPORTED" if h5_ok else "REFUTED",
            "details": {
                "monotonic_curves": h5_mono_count,
                "total_curves": 12,
                "curves": h5_curves,
            },
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_ok else "REFUTED",
            "details": {
                "reproduced_count": audit["reproduced_count"],
                "total_probes": audit["total_probes"],
            },
        },
    }


def run_full(jobs: int) -> None:
    t_start = time.perf_counter()
    sha_before = compute_pyphi_tree_sha256()

    # Build unique task list:
    # 1) 75 main-grid cells (eps = 0.05)
    # 2) 48 extra noise-sweep cells (4 anchors x 3 rules x {0.01, 0.15, 0.30, 0.50})
    # 3) 12 deterministic corners (4 anchors x 3 rules x {0.0})
    main_tasks = [(a, r, rule, 0.05) for a in GRID_VALUES for r in GRID_VALUES for rule in RULES]
    extra_noise_tasks = [
        (a, r, rule, eps)
        for a, r in ANCHOR_CORNERS
        for rule in RULES
        for eps in NOISE_VALUES
        if eps != 0.05
    ]
    det_tasks = [(a, r, rule, 0.0) for a, r in ANCHOR_CORNERS for rule in RULES]
    all_tasks = main_tasks + extra_noise_tasks + det_tasks

    with ProcessPoolExecutor(max_workers=max(1, min(jobs, 2))) as ex:
        all_results = list(ex.map(evaluate_network_cell, all_tasks))

    main_grid = all_results[: len(main_tasks)]
    extra_noise = all_results[len(main_tasks) : len(main_tasks) + len(extra_noise_tasks)]
    det_corners = all_results[len(main_tasks) + len(extra_noise_tasks) :]

    # Controls
    c1 = run_control_c1()
    c2 = run_control_c2()
    eps050_cells = [c for c in extra_noise if c["eps"] == 0.50]
    c3_max_phi = max(c["mean_max_phi"] for c in eps050_cells)
    c3_calls = sum(c["total_calls"] for c in eps050_cells)
    c3 = {
        "name": "C3_max_noise_collapse",
        "networks": len(eps050_cells),
        "calls": c3_calls,
        "max_mean_max_phi": c3_max_phi,
        "passed": c3_max_phi <= TOL,
    }

    audit = run_pyphi_audit(main_grid, c2, quick=False)
    hypotheses = evaluate_hypotheses(main_grid, extra_noise, det_corners, audit)
    sha_after = compute_pyphi_tree_sha256()

    elapsed = time.perf_counter() - t_start
    total_sweep_calls = sum(c["total_calls"] for c in all_results)
    total_sweep_neg = sum(c["neg_calls"] for c in all_results)

    summary = {
        "study": "algorithmic_journal_peer_review_triage_n4",
        "nodes": list(NODE_LABELS),
        "runtime_seconds": round(elapsed, 2),
        "unique_networks": len(all_results),
        "main_grid_networks": len(main_grid),
        "extra_noise_networks": len(extra_noise),
        "deterministic_corner_networks": len(det_corners),
        "total_sweep_sia_calls": total_sweep_calls,
        "total_sweep_negative_sia_calls": total_sweep_neg,
        "pyphi_integrity": {
            "before": sha_before,
            "after": sha_after,
            "unchanged": (sha_before["sha256"] == sha_after["sha256"] and sha_before["file_count"] == sha_after["file_count"]),
        },
        "controls": {"C1": c1, "C2": c2, "C3": c3},
        "hypotheses": hypotheses,
        "main_grid": main_grid,
        "extra_noise": extra_noise,
        "deterministic_corners": det_corners,
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"FULL RUN COMPLETE in {elapsed:.2f}s")
    print(f"Networks: {len(all_results)} | Sweep sia() calls: {total_sweep_calls} | Negative raw calls: {total_sweep_neg}")
    print(f"PyPhi SHA-256 unchanged ({sha_before['file_count']} files): {summary['pyphi_integrity']['unchanged']} ({sha_before['sha256']})")
    print(f"Controls: C1={c1['passed']} C2={c2['passed']} (phi4_inv={c2['phi4_invariant']}, all_clamped_inv={c2['all_clamped_invariant']}, raw_asym={c2['raw_asym_count']}) C3={c3['passed']}")
    for k in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{k}: {hypotheses[k]['verdict']}")


def run_quick() -> None:
    """Fast (< 45 s) CI verification against committed results/summary.json and results/pyphi_audit.json."""
    t0 = time.perf_counter()
    summary = json.loads((RESULTS_DIR / "summary.json").read_text())
    audit_saved = json.loads((RESULTS_DIR / "pyphi_audit.json").read_text())

    # 1. Verify C1 decoupled null live
    c1 = run_control_c1()
    assert c1["passed"], f"C1 failed: {c1}"
    print(f"C1 decoupled null: PASS (calls={c1['calls']}, max_clamped_phi={c1['max_clamped_phi']:.6f})")

    # 2. Verify C3 eps=0.50 collapse live on (1.0, 1.0, XOR, 0.50)
    c3_probe = evaluate_network_cell((1.0, 1.0, "XOR", 0.50))
    assert c3_probe["mean_max_phi"] <= TOL, f"C3 probe failed: {c3_probe}"
    print(f"C3 max-noise probe (1.0,1.0,XOR,0.50): PASS (mean_max_phi={c3_probe['mean_max_phi']:.6f})")

    # 3. Live recomputation of key anchor corners at eps=0.05 across AND, XOR, MAJ (6 networks)
    anchors_live = [
        (1.0, 0.0, "AND", 0.05),
        (1.0, 0.0, "XOR", 0.05),
        (1.0, 0.0, "MAJ", 0.05),
        (1.0, 1.0, "AND", 0.05),
        (1.0, 1.0, "XOR", 0.05),
        (1.0, 1.0, "MAJ", 0.05),
    ]
    saved_map = {(c["a"], c["r"], c["rule"], c["eps"]): c for c in summary["main_grid"]}
    for key in anchors_live:
        live = evaluate_network_cell(key)
        saved = saved_map[key]
        assert abs(live["mean_phi4"] - saved["mean_phi4"]) <= 1e-9, f"Phi4 drift on {key}"
        assert live["winner_counts"] == saved["winner_counts"], f"Winner drift on {key}"
        print(
            f"anchor {key[2]} ({key[0]},{key[1]}): mean_phi4={live['mean_phi4']:.6f} "
            f"unique_4node={live['unique_4node_wins']}/{live['positive_states']} "
            f"U={live['actor_inclusion_pos_pct']['U']:.2f}% R={live['actor_inclusion_pos_pct']['R']:.2f}%"
        )

    # 4. Live verification of key PyPhi 4.0 upstream audit probes
    nps = NullPhiStructure()
    assert not hasattr(nps, "node_indices")
    mats = list(partition._cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    assert asym_mats > 0
    print(f"PyPhi audit probes: NullPhiStructure.node_indices=False, _cut_matrices_asym={asym_mats}/{len(mats)}, saved_reproduced={audit_saved['reproduced_count']}/{audit_saved['total_probes']}")

    # 5. Print saved verdicts
    verdicts = " ".join(f"{k}={summary['hypotheses'][k]['verdict']}" for k in ("H1", "H2", "H3", "H4", "H5", "H6"))
    print(f"Verdicts: {verdicts}")
    print(f"QUICK OK ({time.perf_counter() - t0:.2f}s)")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true", help="Run full 135-network sweep + controls + PyPhi audit")
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification (< 45 s)")
    parser.add_argument("--jobs", type=int, default=2, help="Worker processes (max 2)")
    args = parser.parse_args()

    if args.full:
        run_full(jobs=args.jobs)
    elif args.quick:
        run_quick()
    else:
        parser.error("Specify --full or --quick")


if __name__ == "__main__":
    main()
