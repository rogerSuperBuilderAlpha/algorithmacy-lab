#!/usr/bin/env python3
"""Exact IIT 4.0 study: Algorithmic Fisheries Quota Enforcement & Satellite VMS Governance (n = 5).

Nodes (n = 5):
  0: F — Small-Scale Fisher
  1: I — Industrial Fleet
  2: A — Satellite/AI Vessel-Monitoring Engine
  3: P — Port Inspector
  4: C — Regional Fisheries Council

Run:
  python -m org_frontier.studies.algorithmic_fisheries_quota_enforcement_n5.study --jobs 2
  python -m org_frontier.studies.algorithmic_fisheries_quota_enforcement_n5.study --quick
"""

from __future__ import annotations

import argparse
import hashlib
import inspect
import itertools
import json
import os
import pickle
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import convert
from pyphi.exceptions import StateUnreachableError
from pyphi.new_big_phi import NullPhiStructure, sia as new_sia
from pyphi.partition import _cut_matrices
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS: Tuple[str, ...] = ("F", "I", "A", "P", "C")
N_NODES = 5
RULES: Tuple[str, ...] = ("AND", "XOR", "MAJ")
ALL_STATES: List[Tuple[int, ...]] = list(itertools.product((0, 1), repeat=N_NODES))
MULTI_SUBSYSTEMS: List[Tuple[int, ...]] = [
    sub
    for k in range(2, N_NODES + 1)
    for sub in itertools.combinations(range(N_NODES), k)
]
TOL = 1e-12


def pyphi_tree_sha256() -> Tuple[int, str]:
    """Compute combined SHA-256 across all .py files in site-packages/pyphi/."""
    pyphi_root = Path(pyphi.__file__).resolve().parent
    py_files = sorted(pyphi_root.rglob("*.py"))
    h = hashlib.sha256()
    for p in py_files:
        rel = p.relative_to(pyphi_root).as_posix().encode("utf-8")
        h.update(rel + b"\0" + p.read_bytes() + b"\0")
    return len(py_files), h.hexdigest()


def _apply_rule(rule: str, inputs: Tuple[int, ...], self_val: int) -> int:
    k = len(inputs)
    if k == 1:
        return int(inputs[0])
    if k == 2:
        x, y = inputs
        if rule == "AND":
            return int(x & y)
        if rule == "XOR":
            return int(x ^ y)
        if rule == "MAJ":
            return 1 if (x + y + self_val) >= 2 else 0
    if k == 3:
        x, y, z = inputs
        if rule == "AND":
            return int(x & y & z)
        if rule == "XOR":
            return int(x ^ y ^ z)
        if rule == "MAJ":
            return 1 if (x + y + z) >= 2 else 0
    raise ValueError(f"Unsupported rule={rule} for k={k}")


def _corner_outputs(state: Tuple[int, ...], rule: str) -> Dict[Tuple[int, int], Tuple[int, ...]]:
    F, I, A, P, C = state
    c00 = (
        _apply_rule(rule, (I, P), F),
        _apply_rule(rule, (F, P), I),
        A,
        _apply_rule(rule, (F, I), P),
        C,
    )
    c10 = (
        P,
        A,
        P,
        A,
        C,
    )
    c01 = (
        _apply_rule(rule, (P, C), F),
        _apply_rule(rule, (F, C), I),
        A,
        _apply_rule(rule, (I, C), P),
        _apply_rule(rule, (F, I, P), C),
    )
    c11 = (
        _apply_rule(rule, (P, C), F),
        _apply_rule(rule, (F, A), I),
        _apply_rule(rule, (I, P, C), A),
        _apply_rule(rule, (F, A), P),
        _apply_rule(rule, (F, I, P), C),
    )
    return {(0, 0): c00, (1, 0): c10, (0, 1): c01, (1, 1): c11}


def _noisy(bit: int, eps: float) -> float:
    return (1.0 - eps) if bit == 1 else eps


def build_tpm_and_cm(
    a: float, g: float, rule: str, eps: float
) -> Tuple[np.ndarray, np.ndarray]:
    """Build exact multidimensional (2,2,2,2,2,5) TPM and analytical sparse CM."""
    tpm = np.zeros((2, 2, 2, 2, 2, N_NODES), dtype=np.float64)
    w00 = (1.0 - a) * (1.0 - g)
    w10 = a * (1.0 - g)
    w01 = (1.0 - a) * g
    w11 = a * g
    for s in ALL_STATES:
        outs = _corner_outputs(s, rule)
        for i in range(N_NODES):
            p = (
                w00 * _noisy(outs[(0, 0)][i], eps)
                + w10 * _noisy(outs[(1, 0)][i], eps)
                + w01 * _noisy(outs[(0, 1)][i], eps)
                + w11 * _noisy(outs[(1, 1)][i], eps)
            )
            tpm[s[0], s[1], s[2], s[3], s[4], i] = p

    cm = np.zeros((N_NODES, N_NODES), dtype=np.int64)
    for src in range(N_NODES):
        for dst in range(N_NODES):
            diff = np.max(np.abs(np.take(tpm[..., dst], 1, axis=src) - np.take(tpm[..., dst], 0, axis=src)))
            if diff > TOL:
                cm[src, dst] = 1
    return tpm, cm


def build_decoupled_null(eps: float = 0.05) -> Tuple[np.ndarray, np.ndarray]:
    tpm = np.zeros((2, 2, 2, 2, 2, N_NODES), dtype=np.float64)
    for s in ALL_STATES:
        for i in range(N_NODES):
            tpm[s[0], s[1], s[2], s[3], s[4], i] = _noisy(s[i], eps)
    cm = np.eye(N_NODES, dtype=np.int64)
    return tpm, cm


def reverse_network_spec(
    tpm: np.ndarray, cm: np.ndarray
) -> Tuple[np.ndarray, np.ndarray]:
    """Exact node-relabeling isomorphism (0,1,2,3,4) -> (4,3,2,1,0)."""
    perm = tuple(reversed(range(N_NODES)))
    rev_tpm = np.transpose(tpm, axes=perm + (N_NODES,))[..., ::-1].copy()
    rev_cm = cm[np.ix_(perm, perm)].copy()
    return rev_tpm, rev_cm


def subset_label(sub: Tuple[int, ...], labels: Tuple[str, ...] = NODE_LABELS) -> str:
    return "".join(labels[i] for i in sub)


def evaluate_network(
    tpm: np.ndarray,
    cm: np.ndarray,
    states: List[Tuple[int, ...]] | None = None,
    labels: Tuple[str, ...] = NODE_LABELS,
    return_per_sub: bool = False,
) -> Dict[str, Any]:
    """Evaluate exact pyphi.new_big_phi.sia() across all 26 multi-node subsystems."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    if states is None:
        states = ALL_STATES
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)

    reachable = 0
    unreachable = 0
    sia_calls = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    pos_phi_states = 0
    max_phi_sum = 0.0
    phi5_clamped_sum = 0.0
    phi5_raw_sum = 0.0
    unique_winners: Dict[str, int] = {}
    tie_states = 0
    node_inc_pos = [0] * N_NODES
    node_inc_all = [0] * N_NODES
    per_sub_raw: Dict[Tuple[Tuple[int, ...], Tuple[int, ...]], float] = {}

    for state in states:
        try:
            _ = pyphi.Subsystem(net, state, tuple(range(N_NODES)))
        except StateUnreachableError:
            unreachable += 1
            continue

        reachable += 1
        state_phis: Dict[Tuple[int, ...], float] = {}
        for sub in MULTI_SUBSYSTEMS:
            try:
                subsys = pyphi.Subsystem(net, state, sub)
            except StateUnreachableError:
                state_phis[sub] = 0.0
                if return_per_sub:
                    per_sub_raw[(state, sub)] = 0.0
                continue
            res = new_sia(subsys)
            sia_calls += 1
            raw = float(res.phi)
            if raw < -TOL:
                neg_raw_count += 1
                if raw < min_raw_phi:
                    min_raw_phi = raw
            clamped = raw if raw > 0.0 else 0.0
            state_phis[sub] = clamped
            if return_per_sub:
                per_sub_raw[(state, sub)] = raw
            if len(sub) == N_NODES:
                phi5_clamped_sum += clamped
                phi5_raw_sum += raw

        best_phi = max(state_phis.values())
        max_phi_sum += best_phi
        if best_phi > TOL:
            pos_phi_states += 1
            winners = [sub for sub, val in state_phis.items() if abs(val - best_phi) <= TOL]
            if len(winners) == 1:
                w_lbl = subset_label(winners[0], labels)
                unique_winners[w_lbl] = unique_winners.get(w_lbl, 0) + 1
            else:
                tie_states += 1
            winner_union = set().union(*winners)
            for idx in winner_union:
                node_inc_pos[idx] += 1
                node_inc_all[idx] += 1

    denom_r = max(reachable, 1)
    out: Dict[str, Any] = {
        "reachable_states": reachable,
        "unreachable_states": unreachable,
        "sia_calls": sia_calls,
        "cm_edges": int(cm.sum()),
        "negative_raw_phi_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "positive_phi_states": pos_phi_states,
        "mean_max_phi": max_phi_sum / denom_r,
        "mean_phi_5": phi5_clamped_sum / denom_r,
        "mean_raw_phi_5": phi5_raw_sum / denom_r,
        "unique_winners": unique_winners,
        "tie_states": tie_states,
        "node_inclusion_pos_pct": {
            labels[i]: (100.0 * node_inc_pos[i] / pos_phi_states if pos_phi_states > 0 else 0.0)
            for i in range(N_NODES)
        },
        "node_inclusion_all_pct": {
            labels[i]: (100.0 * node_inc_all[i] / denom_r)
            for i in range(N_NODES)
        },
    }
    if return_per_sub:
        out["per_sub_raw"] = per_sub_raw
    return out


def _eval_cell_task(
    task: Tuple[float, float, str, float, bool, bool]
) -> Tuple[Tuple[float, float, str, float, bool, bool], Dict[str, Any]]:
    a, g, rule, eps, reversed_flag, need_per_sub = task
    t0 = time.perf_counter()
    tpm, cm = build_tpm_and_cm(a, g, rule, eps)
    labels = NODE_LABELS
    if reversed_flag:
        tpm, cm = reverse_network_spec(tpm, cm)
        labels = tuple(reversed(NODE_LABELS))
    res = evaluate_network(tpm, cm, labels=labels, return_per_sub=need_per_sub)
    res["elapsed_s"] = round(time.perf_counter() - t0, 3)
    res["a"] = a
    res["g"] = g
    res["rule"] = rule
    res["eps"] = eps
    return task, res


def summarize_c2_relabeling(
    forward_map: Dict[str, Dict[Tuple[Tuple[int, ...], Tuple[int, ...]], float]],
    reversed_map: Dict[str, Dict[Tuple[Tuple[int, ...], Tuple[int, ...]], float]],
    states: List[Tuple[int, ...]],
) -> Dict[str, Any]:
    """Compare forward and reversed exact n = 5 evaluations on (1.0, 1.0, eps = 0.05)."""
    details: Dict[str, Any] = {}
    total_pairs = 0
    raw_asym_count = 0
    max_raw_asym = 0.0
    clamped_asym_count = 0
    max_clamped_asym = 0.0
    max_tpm_err = 0.0
    sample_breaks: List[Dict[str, Any]] = []

    for rule in RULES:
        tpm, cm = build_tpm_and_cm(1.0, 1.0, rule, 0.05)
        rev_tpm, _ = reverse_network_spec(tpm, cm)
        for s in ALL_STATES:
            rs = tuple(reversed(s))
            err = float(np.max(np.abs(tpm[s] - rev_tpm[rs][::-1])))
            if err > max_tpm_err:
                max_tpm_err = err

        r_raw_asym = 0
        r_max_raw = 0.0
        r_clamped_asym = 0
        r_max_clamped = 0.0
        for s in states:
            rs = tuple(reversed(s))
            for sub in MULTI_SUBSYSTEMS:
                rsub = tuple(sorted(N_NODES - 1 - i for i in sub))
                v1 = forward_map[rule][(s, sub)]
                v2 = reversed_map[rule][(rs, rsub)]
                total_pairs += 1
                diff_raw = abs(v1 - v2)
                diff_clamped = abs(max(0.0, v1) - max(0.0, v2))
                if diff_raw > 1e-9:
                    raw_asym_count += 1
                    r_raw_asym += 1
                    if diff_raw > max_raw_asym:
                        max_raw_asym = diff_raw
                    if diff_raw > r_max_raw:
                        r_max_raw = diff_raw
                    if len(sample_breaks) < 8 or diff_clamped > 1e-9:
                        sample_breaks.append({
                            "rule": rule,
                            "state": list(s),
                            "subsystem": subset_label(sub),
                            "orig_raw_phi": round(v1, 6),
                            "rev_raw_phi": round(v2, 6),
                            "abs_raw_diff": round(diff_raw, 6),
                            "abs_clamped_diff": round(diff_clamped, 6),
                        })
                if diff_clamped > 1e-9:
                    clamped_asym_count += 1
                    r_clamped_asym += 1
                    if diff_clamped > max_clamped_asym:
                        max_clamped_asym = diff_clamped
                    if diff_clamped > r_max_clamped:
                        r_max_clamped = diff_clamped
        details[rule] = {
            "pairs": len(states) * len(MULTI_SUBSYSTEMS),
            "raw_asym_count": r_raw_asym,
            "max_raw_asym": round(r_max_raw, 6),
            "clamped_asym_count": r_clamped_asym,
            "max_clamped_asym": round(r_max_clamped, 6),
        }

    return {
        "max_tpm_isomorphism_error": max_tpm_err,
        "total_paired_evaluations": total_pairs,
        "raw_asym_count": raw_asym_count,
        "max_raw_asym": round(max_raw_asym, 6),
        "clamped_asym_count": clamped_asym_count,
        "max_clamped_asym": round(max_clamped_asym, 6),
        "by_rule": details,
        "sample_breaks": sample_breaks[:16],
    }


def run_pyphi_audit(
    main_grid_results: Dict[str, Any] | None = None,
    c2_result: Dict[str, Any] | None = None,
    quick: bool = False,
) -> Dict[str, Any]:
    """Targeted PyPhi 4.0 upstream defect audit on n = 5 fisheries networks."""
    pyphi_root = Path(pyphi.__file__).resolve().parent
    issues: List[Dict[str, Any]] = []

    if main_grid_results is not None:
        total_neg = sum(v["negative_raw_phi_count"] for v in main_grid_results.values())
        min_neg = min(v["min_raw_phi"] for v in main_grid_results.values())
        total_calls = sum(v["sia_calls"] for v in main_grid_results.values())
        issues.append({
            "id": "PYPHI-FISH-01",
            "title": "Negative raw sia.phi values returned via MapReduce utils.is_falsy short-circuit",
            "file_line": "pyphi/new_big_phi/__init__.py:375-387",
            "reproduced": total_neg > 0,
            "evidence": {
                "negative_sia_calls": total_neg,
                "total_main_grid_sia_calls": total_calls,
                "min_raw_phi": round(min_neg, 6),
            },
        })

    if c2_result is not None:
        issues.append({
            "id": "PYPHI-FISH-02",
            "title": "n = 5 node-relabeling (0,1,2,3,4)->(4,3,2,1,0) breaks raw and clamped sia.phi invariance",
            "file_line": "pyphi/new_big_phi/__init__.py:297-413",
            "reproduced": c2_result["raw_asym_count"] > 0,
            "evidence": {
                "total_paired_evaluations": c2_result["total_paired_evaluations"],
                "raw_asym_count": c2_result["raw_asym_count"],
                "max_raw_asym": c2_result["max_raw_asym"],
                "clamped_asym_count": c2_result["clamped_asym_count"],
                "max_clamped_asym": c2_result["max_clamped_asym"],
                "max_tpm_isomorphism_error": c2_result["max_tpm_isomorphism_error"],
            },
        })

    sia_src = inspect.getsource(new_sia)
    dead_code_present = ('if partitions is None:' in sia_src) and ('if partitions == "GENERAL":' in sia_src)
    issues.append({
        "id": "PYPHI-FISH-03",
        "title": "Unreachable dead-code branch 'if partitions == GENERAL:' inside 'if partitions is None:'",
        "file_line": "pyphi/new_big_phi/__init__.py:354-364",
        "reproduced": dead_code_present,
        "evidence": {
            "dead_branch_literal_present": dead_code_present,
            "bug": "Checks partitions == 'GENERAL' instead of partition_scheme == 'GENERAL' inside if partitions is None:, so is_disconnecting_partition filter_func is never attached.",
        },
    })

    mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    test_cells = [(a, g, r) for a in (0.0, 0.5, 1.0) for g in (0.0, 0.5, 1.0) for r in RULES]
    if quick:
        test_cells = [(0.0, 0.0, "XOR"), (1.0, 0.0, "XOR"), (1.0, 1.0, "XOR"), (0.5, 0.5, "MAJ")]
    for a, g, r in test_cells:
        tpm, _ = build_tpm_and_cm(a, g, r, 0.05)
        sbs = convert.sbn2sbs(tpm)
        sbn_rt = convert.sbs2sbn(sbs)
        drift = float(np.max(np.abs(tpm - sbn_rt)))
        if drift > max_rt_drift:
            max_rt_drift = drift
        cm_orig = ExplicitTPM(tpm).infer_cm()
        cm_rt = ExplicitTPM(sbn_rt).infer_cm()
        false_edges = int(np.sum(cm_rt > cm_orig))
        if false_edges > 0:
            mutated_nets += 1
            total_false_edges += false_edges
    issues.append({
        "id": "PYPHI-FISH-04",
        "title": "sbn2sbs -> sbs2sbn ~1e-16 round-trip drift mutates ExplicitTPM.infer_cm() with false edges",
        "file_line": "pyphi/tpm.py:478; pyphi/convert.py",
        "reproduced": mutated_nets > 0,
        "evidence": {
            "networks_tested": len(test_cells),
            "networks_mutated": mutated_nets,
            "total_false_edges": total_false_edges,
            "max_roundtrip_drift": max_rt_drift,
        },
    })

    if not quick:
        tpm_s, cm_s = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
        st_bench = (1, 0, 1, 0, 1)
        t0 = time.perf_counter()
        net_sparse = pyphi.Network(tpm_s, cm=cm_s, node_labels=NODE_LABELS)
        phis_sparse = [float(new_sia(pyphi.Subsystem(net_sparse, st_bench, sub)).phi) for sub in MULTI_SUBSYSTEMS]
        dt_sparse = time.perf_counter() - t0

        t1 = time.perf_counter()
        net_none = pyphi.Network(tpm_s, cm=None, node_labels=NODE_LABELS)
        phis_none = [float(new_sia(pyphi.Subsystem(net_none, st_bench, sub)).phi) for sub in MULTI_SUBSYSTEMS]
        dt_none = time.perf_counter() - t1

        slowdown = dt_none / max(dt_sparse, 1e-9)
        max_phi_drift = max(abs(x - y) for x, y in zip(phis_sparse, phis_none))
        issues.append({
            "id": "PYPHI-FISH-05",
            "title": "Network(tpm, cm=None) defaults to all-ones CM, causing severe n = 5 runtime slowdown",
            "file_line": "pyphi/network.py:98-106",
            "reproduced": slowdown >= 5.0,
            "evidence": {
                "sparse_cm_edges": int(cm_s.sum()),
                "none_cm_edges": int(net_none.cm.sum()),
                "dt_sparse_s": round(dt_sparse, 4),
                "dt_cm_none_s": round(dt_none, 4),
                "slowdown_factor": round(slowdown, 2),
                "max_raw_phi_drift": round(max_phi_drift, 6),
            },
        })

    cmats = list(_cut_matrices(5, symmetric=True))
    asym_mats = sum(1 for m in cmats if not np.array_equal(m, m.T))
    issues.append({
        "id": "PYPHI-FISH-06",
        "title": "_cut_matrices(5, symmetric=True) emits non-symmetric cut matrices",
        "file_line": "pyphi/partition.py:721",
        "reproduced": asym_mats > 0,
        "evidence": {
            "n": 5,
            "total_matrices": len(cmats),
            "asymmetric_matrices": asym_mats,
        },
    })

    err0 = StateUnreachableError((0, 1, 0, 1, 0))
    err1 = pickle.loads(pickle.dumps(err0))
    doubled = len(str(err1)) > len(str(err0))
    issues.append({
        "id": "PYPHI-FISH-07",
        "title": "StateUnreachableError pickle round-trip wraps and doubles error message",
        "file_line": "pyphi/exceptions.py:13-19",
        "reproduced": doubled,
        "evidence": {
            "orig_len": len(str(err0)),
            "unpickled_len": len(str(err1)),
            "orig_msg": str(err0),
            "unpickled_msg": str(err1),
        },
    })

    tpm_ci, _ = build_tpm_and_cm(1.0, 1.0, "XOR", 0.05)
    ci_err = None
    try:
        _ = ExplicitTPM(tpm_ci).conditionally_independent()
    except Exception as exc:
        ci_err = f"{type(exc).__name__}: {exc}"
    issues.append({
        "id": "PYPHI-FISH-08",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on n = 5 state-by-node TPM",
        "file_line": "pyphi/tpm.py:329",
        "reproduced": ci_err is not None,
        "evidence": {"exception": ci_err},
    })

    nps = NullPhiStructure()
    has_ni = hasattr(nps, "node_indices")
    issues.append({
        "id": "PYPHI-FISH-09",
        "title": "NullPhiStructure lacks .node_indices attribute present on PhiStructure",
        "file_line": "pyphi/new_big_phi/__init__.py",
        "reproduced": not has_ni,
        "evidence": {"has_node_indices": has_ni},
    })

    reproduced_count = sum(1 for item in issues if item["reproduced"])
    return {
        "pyphi_path": str(pyphi_root),
        "total_probes": len(issues),
        "reproduced_count": reproduced_count,
        "issues": issues,
    }


def run_quick() -> None:
    t0 = time.perf_counter()
    n_files_before, sha_before = pyphi_tree_sha256()

    tpm_null, cm_null = build_decoupled_null(0.05)
    c1 = evaluate_network(tpm_null, cm_null)
    c1_pass = c1["mean_max_phi"] == 0.0 and c1["positive_phi_states"] == 0

    sample_states = [(1, 0, 1, 0, 1), (0, 1, 0, 1, 0)]

    tpm_c3, cm_c3 = build_tpm_and_cm(1.0, 1.0, "XOR", 0.50)
    c3 = evaluate_network(tpm_c3, cm_c3, states=sample_states)
    c3_pass = c3["mean_max_phi"] == 0.0 and c3["positive_phi_states"] == 0

    h1_ok = True
    for r in RULES:
        tpm, cm = build_tpm_and_cm(1.0, 0.0, r, 0.05)
        res = evaluate_network(tpm, cm, states=sample_states)
        if res["unique_winners"].get("AP", 0) != len(sample_states) or res["mean_phi_5"] != 0.0:
            h1_ok = False

    # Evaluate (1.0, 1.0) forward and reversed ONCE on 2 representative states
    c11_phi5 = {}
    fwd_map: Dict[str, Any] = {}
    rev_map: Dict[str, Any] = {}
    rev_states = [tuple(reversed(s)) for s in sample_states]
    rev_labels = tuple(reversed(NODE_LABELS))
    for r in RULES:
        tpm, cm = build_tpm_and_cm(1.0, 1.0, r, 0.05)
        res_f = evaluate_network(tpm, cm, states=sample_states, labels=NODE_LABELS, return_per_sub=True)
        c11_phi5[r] = res_f["mean_phi_5"]
        fwd_map[r] = res_f["per_sub_raw"]
        rtpm, rcm = reverse_network_spec(tpm, cm)
        res_r = evaluate_network(rtpm, rcm, states=rev_states, labels=rev_labels, return_per_sub=True)
        rev_map[r] = res_r["per_sub_raw"]

    c2 = summarize_c2_relabeling(fwd_map, rev_map, states=sample_states)
    c2_iso_pass = c2["max_tpm_isomorphism_error"] == 0.0

    audit = run_pyphi_audit(c2_result=c2, quick=True)
    n_files_after, sha_after = pyphi_tree_sha256()
    integrity_pass = (n_files_before == n_files_after) and (sha_before == sha_after)

    dt = time.perf_counter() - t0
    print(f"C1 decoupled null (32 states, 26 subsystems): max_phi={c1['mean_max_phi']:.6f} PASS={c1_pass}")
    print(f"C2 n=5 reversal isomorphism error={c2['max_tpm_isomorphism_error']:.6f} raw_asym={c2['raw_asym_count']}/{c2['total_paired_evaluations']} clamped_asym={c2['clamped_asym_count']} PASS={c2_iso_pass}")
    print(f"C3 eps=0.50 collapse: max_phi={c3['mean_max_phi']:.6f} PASS={c3_pass}")
    print(f"H1 quick (1.0,0.0) AP unique 2/2 all rules: {h1_ok}")
    print(f"Corner (1.0,1.0) quick mean_phi_5: XOR={c11_phi5['XOR']:.6f} AND={c11_phi5['AND']:.6f} MAJ={c11_phi5['MAJ']:.6f}")
    repro_ids = [item["id"] for item in audit["issues"] if item["reproduced"]]
    print(f"PyPhi audit quick reproduced: {audit['reproduced_count']}/{audit['total_probes']} ({','.join(repro_ids)})")
    print(f"PyPhi tree integrity ({n_files_after} files): PASS={integrity_pass}")
    print(f"QUICK OK in {dt:.2f}s")


def run_full(jobs: int) -> None:
    t_start = time.perf_counter()
    results_dir = Path(__file__).resolve().parent / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    n_files_before, sha_before = pyphi_tree_sha256()

    tasks: List[Tuple[float, float, str, float, bool, bool]] = []
    # Main grid: 27 cells at eps = 0.05 (capture per_sub_raw on (1.0, 1.0) for C2 reuse)
    for a in (0.0, 0.5, 1.0):
        for g in (0.0, 0.5, 1.0):
            for r in RULES:
                need_sub = (a == 1.0 and g == 1.0)
                tasks.append((a, g, r, 0.05, False, need_sub))
    # Noise sweep: (1.0, 0.0) and (1.0, 1.0) across eps in {0.0, 0.01, 0.15, 0.30, 0.50} = 30 cells
    for a, g in ((1.0, 0.0), (1.0, 1.0)):
        for r in RULES:
            for eps in (0.0, 0.01, 0.15, 0.30, 0.50):
                tasks.append((a, g, r, eps, False, False))
    # Deterministic manual corners: (0.0, 0.0) and (0.0, 1.0) at eps = 0.0 = 6 cells
    for a, g in ((0.0, 0.0), (0.0, 1.0)):
        for r in RULES:
            tasks.append((a, g, r, 0.0, False, False))
    # C2 reversed networks: 3 cells (1.0, 1.0, eps = 0.05, reversed=True)
    for r in RULES:
        tasks.append((1.0, 1.0, r, 0.05, True, True))

    assert len(tasks) == 66

    cell_results: Dict[str, Any] = {}
    c2_fwd_map: Dict[str, Any] = {}
    c2_rev_map: Dict[str, Any] = {}
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        for task, res in ex.map(_eval_cell_task, tasks):
            a, g, r, eps, rev_flag, need_sub = task
            if rev_flag:
                c2_rev_map[r] = res.pop("per_sub_raw")
            else:
                if need_sub:
                    c2_fwd_map[r] = res.pop("per_sub_raw")
                key = f"a={a:.1f}|g={g:.1f}|r={r}|eps={eps:.2f}"
                cell_results[key] = res

    assert len(cell_results) == 63

    tpm_null, cm_null = build_decoupled_null(0.05)
    c1 = evaluate_network(tpm_null, cm_null)
    c2 = summarize_c2_relabeling(c2_fwd_map, c2_rev_map, states=ALL_STATES)

    c3_cells = [v for k, v in cell_results.items() if k.endswith("eps=0.50")]
    c3_max_phi = max(v["mean_max_phi"] for v in c3_cells)

    main_grid = {k: v for k, v in cell_results.items() if k.endswith("eps=0.05")}
    audit = run_pyphi_audit(main_grid_results=main_grid, c2_result=c2, quick=False)

    n_files_after, sha_after = pyphi_tree_sha256()

    h1_checks = {}
    for r in RULES:
        rec = cell_results[f"a=1.0|g=0.0|r={r}|eps=0.05"]
        h1_checks[r] = {
            "AP_unique": rec["unique_winners"].get("AP", 0),
            "F_pct": rec["node_inclusion_pos_pct"]["F"],
            "I_pct": rec["node_inclusion_pos_pct"]["I"],
            "C_pct": rec["node_inclusion_pos_pct"]["C"],
            "mean_phi_5": rec["mean_phi_5"],
            "pass": (
                rec["unique_winners"].get("AP", 0) == 32
                and rec["node_inclusion_pos_pct"]["F"] == 0.0
                and rec["node_inclusion_pos_pct"]["I"] == 0.0
                and rec["node_inclusion_pos_pct"]["C"] == 0.0
                and rec["mean_phi_5"] == 0.0
            ),
        }
    h1_pass = all(v["pass"] for v in h1_checks.values())

    h2_checks = {}
    for r in RULES:
        rec = cell_results[f"a=1.0|g=1.0|r={r}|eps=0.05"]
        f_p = rec["node_inclusion_pos_pct"]["F"]
        i_p = rec["node_inclusion_pos_pct"]["I"]
        c_p = rec["node_inclusion_pos_pct"]["C"]
        h2_checks[r] = {
            "F_pct": round(f_p, 2),
            "I_pct": round(i_p, 2),
            "C_pct": round(c_p, 2),
            "pos_states": rec["positive_phi_states"],
            "pass": (f_p >= 50.0 and i_p >= 50.0 and c_p >= 50.0),
        }
    h2_pass = all(v["pass"] for v in h2_checks.values())

    h3_checks = {}
    for r in RULES:
        rec = cell_results[f"a=1.0|g=1.0|r={r}|eps=0.05"]
        u5 = rec["unique_winners"].get("FIAPC", 0)
        pos = rec["positive_phi_states"]
        pct5 = (100.0 * u5 / pos) if pos > 0 else 0.0
        h3_checks[r] = {
            "FIAPC_unique": u5,
            "pos_states": pos,
            "FIAPC_unique_pct": round(pct5, 2),
            "mean_phi_5": round(rec["mean_phi_5"], 6),
        }
    h3_pass = (
        h3_checks["XOR"]["FIAPC_unique_pct"] >= 50.0
        and h3_checks["AND"]["FIAPC_unique_pct"] < 50.0
        and h3_checks["MAJ"]["FIAPC_unique_pct"] < 50.0
        and h3_checks["XOR"]["mean_phi_5"] > h3_checks["AND"]["mean_phi_5"]
        and h3_checks["XOR"]["mean_phi_5"] > h3_checks["MAJ"]["mean_phi_5"]
    )

    rule_grid_phi5 = {}
    for r in RULES:
        vals = [v["mean_phi_5"] for v in main_grid.values() if v["rule"] == r]
        rule_grid_phi5[r] = sum(vals) / len(vals)
    manual_ac_zero = all(
        cell_results[f"a=0.0|g=0.0|r={r}|eps=0.05"]["node_inclusion_pos_pct"]["A"] == 0.0
        and cell_results[f"a=0.0|g=0.0|r={r}|eps=0.05"]["node_inclusion_pos_pct"]["C"] == 0.0
        for r in RULES
    )
    h4_pass = (
        rule_grid_phi5["XOR"] > rule_grid_phi5["AND"] > rule_grid_phi5["MAJ"]
        and manual_ac_zero
    )

    noise_levels = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
    noise_curves = {}
    h5_pass = True
    for a, g in ((1.0, 0.0), (1.0, 1.0)):
        for r in RULES:
            curve = [cell_results[f"a={a:.1f}|g={g:.1f}|r={r}|eps={e:.2f}"]["mean_max_phi"] for e in noise_levels]
            mono = all(curve[i + 1] <= curve[i] + 1e-9 for i in range(len(curve) - 1)) and abs(curve[-1]) <= 1e-12
            noise_curves[f"({a:.1f},{g:.1f})|{r}"] = {
                "values": [round(x, 6) for x in curve],
                "monotonic": mono,
            }
            if not mono:
                h5_pass = False

    h6_pass = audit["reproduced_count"] >= 6

    total_sweep_sia = sum(v["sia_calls"] for v in cell_results.values())
    total_runtime = round(time.perf_counter() - t_start, 2)

    summary = {
        "study": "algorithmic_fisheries_quota_enforcement_n5",
        "n_nodes": N_NODES,
        "node_labels": list(NODE_LABELS),
        "unique_networks": len(cell_results),
        "total_sweep_sia_calls": total_sweep_sia,
        "total_runtime_s": total_runtime,
        "pyphi_integrity": {
            "py_file_count_before": n_files_before,
            "py_file_count_after": n_files_after,
            "sha256_before": sha_before,
            "sha256_after": sha_after,
            "unchanged": (n_files_before == n_files_after and sha_before == sha_after),
        },
        "controls": {
            "C1_decoupled_null": {
                "mean_max_phi": c1["mean_max_phi"],
                "positive_phi_states": c1["positive_phi_states"],
                "sia_calls": c1["sia_calls"],
                "pass": (c1["mean_max_phi"] == 0.0 and c1["positive_phi_states"] == 0),
            },
            "C2_node_relabeling_n5": c2,
            "C3_eps_050_collapse": {
                "networks_checked": len(c3_cells),
                "max_mean_phi": c3_max_phi,
                "pass": (c3_max_phi == 0.0),
            },
        },
        "verdicts": {
            "H1": {"supported": h1_pass, "details": h1_checks},
            "H2": {"supported": h2_pass, "details": h2_checks},
            "H3": {"supported": h3_pass, "details": h3_checks},
            "H4": {
                "supported": h4_pass,
                "main_grid_mean_phi_5": {k: round(v, 6) for k, v in rule_grid_phi5.items()},
                "manual_AC_zero": manual_ac_zero,
            },
            "H5": {"supported": h5_pass, "curves": noise_curves},
            "H6": {
                "supported": h6_pass,
                "reproduced_count": audit["reproduced_count"],
                "total_probes": audit["total_probes"],
            },
        },
        "cells": cell_results,
    }

    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (results_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"FULL STUDY COMPLETE in {total_runtime:.2f}s")
    print(f"Networks: {len(cell_results)}, sweep sia() calls: {total_sweep_sia}")
    print(f"Controls: C1={summary['controls']['C1_decoupled_null']['pass']} C2_iso={c2['max_tpm_isomorphism_error']==0.0} (raw_asym={c2['raw_asym_count']}/{c2['total_paired_evaluations']}, clamped_asym={c2['clamped_asym_count']}) C3={summary['controls']['C3_eps_050_collapse']['pass']}")
    for h in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {h}: {'SUPPORTED' if summary['verdicts'][h]['supported'] else 'REFUTED'}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="Run fast CI verification (<45s)")
    ap.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = ap.parse_args()
    if args.quick:
        run_quick()
    else:
        run_full(jobs=max(1, min(args.jobs, 2)))


if __name__ == "__main__":
    main()
