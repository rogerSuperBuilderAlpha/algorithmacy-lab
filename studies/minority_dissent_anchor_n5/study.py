#!/usr/bin/env python3
"""Exact IIT 4.0 study: Stubborn Minority / Dissenting Anchor in a 5-Node Committee (n = 5).

Study ID: minority_dissent_anchor_n5
Nodes: (0, 1, 2, 3, 4) = (H1, H2, A, O, D)
Instrument: pyphi.new_big_phi.sia() (PyPhi b78d0e342)
"""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import itertools
import json
import os
import pickle
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Tuple

os.environ["PYPHI_WELCOME_OFF"] = "yes"

import numpy as np
import pyphi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H1", "H2", "A", "O", "D")
N_NODES = 5
ALL_STATES = [tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(1 << N_NODES)]
ALL_SUBSETS = [
    comb
    for k in range(2, N_NODES + 1)
    for comb in itertools.combinations(range(N_NODES), k)
]
RULES = ("MAJ", "XOR", "AND")
MODES = ("self_loop_anchor", "constant_anchor", "contrarian")
W_VALUES = (0.0, 0.5, 1.0)
S_VALUES = (0.0, 0.5, 1.0)

# Base committee neighborhoods for adaptive nodes {H1, H2, A, O}
CORE_INPUTS: Dict[int, Tuple[int, ...]] = {
    0: (1, 3),     # H1 reads {H2, O}
    1: (0, 3),     # H2 reads {H1, O}
    2: (0, 1),     # A  reads {H1, H2}
    3: (0, 1, 2),  # O  reads {H1, H2, A}
}
D_OBS_INPUTS: Tuple[int, ...] = (0, 1, 2)  # D observes {H1, H2, A}


def eval_rule(rule: str, bits: Tuple[int, ...]) -> float:
    if rule == "MAJ":
        s = sum(bits)
        half = len(bits) / 2.0
        if s > half:
            return 1.0
        if s < half:
            return 0.0
        return 0.5
    if rule == "XOR":
        return float(sum(bits) % 2)
    if rule == "AND":
        return 1.0 if all(bits) else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm(mode: str, rule: str, s: float, w: float, eps: float) -> np.ndarray:
    """Build exact (32, 5) state-by-node TPM in PyPhi LOLI state order."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=np.float64)
    for idx, state in enumerate(ALL_STATES):
        for node in range(4):
            base_bits = tuple(state[j] for j in CORE_INPUTS[node])
            ext_bits = tuple(state[j] for j in (CORE_INPUTS[node] + (4,)))
            g0 = eval_rule(rule, base_bits)
            g1 = eval_rule(rule, ext_bits)
            g = (1.0 - w) * g0 + w * g1
            tpm[idx, node] = eps + (1.0 - 2.0 * eps) * g

        m_comm = eval_rule(rule, tuple(state[j] for j in D_OBS_INPUTS))
        if s == 0.0 or mode == "conformist":
            g_d = m_comm
        elif mode == "self_loop_anchor":
            g_d = s * float(state[4]) + (1.0 - s) * m_comm
        elif mode == "constant_anchor":
            g_d = s * 1.0 + (1.0 - s) * m_comm
        elif mode == "contrarian":
            g_d = s * (1.0 - m_comm) + (1.0 - s) * m_comm
        else:
            raise ValueError(f"Unknown mode: {mode}")
        tpm[idx, 4] = eps + (1.0 - 2.0 * eps) * g_d
    return tpm


def infer_exact_cm(tpm: np.ndarray) -> np.ndarray:
    """Exact structural connectivity matrix from a state-by-node TPM (zero-effect edges removed)."""
    n = tpm.shape[1]
    cm = np.zeros((n, n), dtype=int)
    for i in range(n):
        step = 1 << i
        for idx in range(len(tpm)):
            if (idx & step) == 0:
                diff = np.abs(tpm[idx] - tpm[idx | step])
                cm[i, diff > 1e-12] = 1
    return cm


def permute_tpm_h1_h2(tpm: np.ndarray) -> np.ndarray:
    """Swap node 0 (H1) and node 1 (H2) in a (32, 5) LOLI TPM."""
    out = np.zeros_like(tpm)
    for idx, state in enumerate(ALL_STATES):
        swapped = (state[1], state[0], state[2], state[3], state[4])
        swapped_idx = sum(bit << i for i, bit in enumerate(swapped))
        row = tpm[idx]
        out[swapped_idx] = [row[1], row[0], row[2], row[3], row[4]]
    return out


def is_isolated_config(mode: str, s: float, w: float) -> bool:
    if w == 0.0:
        return True
    if s == 1.0 and mode in ("constant_anchor", "self_loop_anchor"):
        return True
    if s == 0.5 and mode == "contrarian":
        return True
    return False


def build_grid() -> List[Dict[str, Any]]:
    """Build the exact 75-network grid (63 primary eps=0.05 + 12 deterministic eps=0.0)."""
    configs: List[Dict[str, Any]] = []
    for rule in RULES:
        for w in W_VALUES:
            configs.append({
                "grid": "primary",
                "mode": "conformist",
                "rule": rule,
                "s": 0.0,
                "w": w,
                "eps": 0.05,
                "isolated": is_isolated_config("conformist", 0.0, w),
            })
            for mode in MODES:
                for s in (0.5, 1.0):
                    configs.append({
                        "grid": "primary",
                        "mode": mode,
                        "rule": rule,
                        "s": s,
                        "w": w,
                        "eps": 0.05,
                        "isolated": is_isolated_config(mode, s, w),
                    })
    for rule in RULES:
        configs.append({
            "grid": "deterministic_corner",
            "mode": "conformist",
            "rule": rule,
            "s": 0.0,
            "w": 1.0,
            "eps": 0.0,
            "isolated": False,
        })
        for mode in MODES:
            configs.append({
                "grid": "deterministic_corner",
                "mode": mode,
                "rule": rule,
                "s": 1.0,
                "w": 1.0,
                "eps": 0.0,
                "isolated": is_isolated_config(mode, 1.0, 1.0),
            })
    return configs


def _partition_isolates_d(partition: Any) -> bool:
    """Return True if a 5-node SystemPartition severs singleton {4} (D) from {0,1,2,3}."""
    if partition is None:
        return False
    fn = getattr(partition, "from_nodes", None)
    tn = getattr(partition, "to_nodes", None)
    if fn is not None and tn is not None:
        return tuple(fn) == (4,) or tuple(tn) == (4,)
    return False


def evaluate_network_worker(cfg: Dict[str, Any], states: List[Tuple[int, ...]] | None = None) -> Dict[str, Any]:
    """Worker evaluating all states × 26 subsets via exact pyphi.new_big_phi.sia()."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    t0 = time.perf_counter()
    use_states = states if states is not None else ALL_STATES
    tpm = build_tpm(cfg["mode"], cfg["rule"], cfg["s"], cfg["w"], cfg["eps"])
    cm = infer_exact_cm(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi5_clamped: List[float] = []
    phi5_raw: List[float] = []
    phi_star_list: List[float] = []
    winning_complexes: List[Tuple[int, ...]] = []
    mip_d_isolated_all = 0
    mip_d_isolated_pos = 0
    phi5_pos_states = 0

    sia_calls = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    unreachable_count = 0
    pickle_doubled_count = 0
    full_state_unreachable = 0

    for state in use_states:
        best_phi = -1.0
        best_subset: Tuple[int, ...] = ()
        state_phi5 = 0.0
        state_phi5_raw = 0.0

        for subset in ALL_SUBSETS:
            try:
                sub = pyphi.Subsystem(net, state, subset)
            except pyphi.exceptions.StateUnreachableError as exc:
                unreachable_count += 1
                if len(subset) == N_NODES:
                    full_state_unreachable += 1
                try:
                    unpickled = pickle.loads(pickle.dumps(exc))
                    if "cannot be reached" in str(unpickled.state):
                        pickle_doubled_count += 1
                except Exception:
                    pass
                continue

            sia_calls += 1
            res = pyphi.new_big_phi.sia(sub)
            raw_phi = float(res.phi)
            if raw_phi < -1e-12:
                neg_raw_count += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
            clamped = max(0.0, raw_phi)

            if len(subset) == N_NODES:
                state_phi5 = clamped
                state_phi5_raw = raw_phi
                d_iso = _partition_isolates_d(res.partition)
                if d_iso:
                    mip_d_isolated_all += 1
                if clamped > 1e-12:
                    phi5_pos_states += 1
                    if d_iso:
                        mip_d_isolated_pos += 1

            if clamped > best_phi + 1e-12:
                best_phi = clamped
                best_subset = subset
            elif abs(clamped - best_phi) <= 1e-12:
                if len(subset) > len(best_subset) or (
                    len(subset) == len(best_subset) and subset < best_subset
                ):
                    best_subset = subset

        phi5_clamped.append(state_phi5)
        phi5_raw.append(state_phi5_raw)
        if best_phi <= 1e-12:
            phi_star_list.append(0.0)
            winning_complexes.append(())
        else:
            phi_star_list.append(best_phi)
            winning_complexes.append(best_subset)

    pos_win = [c for c in winning_complexes if len(c) > 0]
    n_pos_win = len(pos_win)
    node_inc = {
        NODE_LABELS[i]: (
            sum(1 for c in pos_win if i in c) / n_pos_win if n_pos_win > 0 else 0.0
        )
        for i in range(N_NODES)
    }
    p_full5_win = sum(1 for c in winning_complexes if len(c) == N_NODES) / len(use_states)
    mean_win_size = float(np.mean([len(c) for c in pos_win])) if n_pos_win > 0 else 0.0

    comp_counts: Dict[str, int] = {}
    for c in winning_complexes:
        key = ",".join(NODE_LABELS[i] for i in c) if c else "NONE"
        comp_counts[key] = comp_counts.get(key, 0) + 1

    dt = time.perf_counter() - t0
    return {
        **cfg,
        "cm_edges": int(cm.sum()),
        "mean_phi5": float(np.mean(phi5_clamped)),
        "max_phi5": float(np.max(phi5_clamped)),
        "mean_phi5_raw": float(np.mean(phi5_raw)),
        "phi5_pos_states": phi5_pos_states,
        "mean_phi_star": float(np.mean(phi_star_list)),
        "max_phi_star": float(np.max(phi_star_list)),
        "pos_win_states": n_pos_win,
        "p_full5_win": p_full5_win,
        "mean_win_size": mean_win_size,
        "p_inc_H1": node_inc["H1"],
        "p_inc_H2": node_inc["H2"],
        "p_inc_A": node_inc["A"],
        "p_inc_O": node_inc["O"],
        "p_inc_D": node_inc["D"],
        "mip_d_isolated_all": mip_d_isolated_all,
        "mip_d_isolated_pos": mip_d_isolated_pos,
        "mip_d_isolated_pos_rate": (
            mip_d_isolated_pos / phi5_pos_states if phi5_pos_states > 0 else 0.0
        ),
        "sia_calls": sia_calls,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "unreachable_count": unreachable_count,
        "full_state_unreachable": full_state_unreachable,
        "pickle_doubled_count": pickle_doubled_count,
        "winning_complex_counts": comp_counts,
        "elapsed_s": round(dt, 3),
    }


def evaluate_phi5_states(cfg: Dict[str, Any], states: List[Tuple[int, ...]]) -> Dict[str, Any]:
    tpm = build_tpm(cfg["mode"], cfg["rule"], cfg["s"], cfg["w"], cfg["eps"])
    cm = infer_exact_cm(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    vals = []
    for state in states:
        sub = pyphi.Subsystem(net, state, tuple(range(N_NODES)))
        vals.append(max(0.0, float(pyphi.new_big_phi.sia(sub).phi)))
    return {
        **cfg,
        "mean_phi5": float(np.mean(vals)),
        "max_phi5": float(np.max(vals)),
    }


def run_control_c1(configs: List[Dict[str, Any]]) -> Dict[str, Any]:
    """C1: TPM shape, bounds, zero-edge invariance, and exact CM equivalence."""
    max_w0_diff = 0.0
    max_s1_stubborn_diff = 0.0
    bounds_ok = True
    for cfg in configs:
        tpm = build_tpm(cfg["mode"], cfg["rule"], cfg["s"], cfg["w"], cfg["eps"])
        if tpm.shape != (32, 5) or not np.all(np.isfinite(tpm)):
            bounds_ok = False
        eps = cfg["eps"]
        if np.min(tpm) < eps - 1e-12 or np.max(tpm) > 1.0 - eps + 1e-12:
            bounds_ok = False
        if cfg["w"] == 0.0:
            diff = float(np.max(np.abs(tpm[:16, :4] - tpm[16:, :4])))
            max_w0_diff = max(max_w0_diff, diff)
        if cfg["s"] == 1.0 and cfg["mode"] in ("constant_anchor", "self_loop_anchor"):
            d0_diff = float(np.max(np.abs(tpm[:16, 4] - tpm[0, 4])))
            d1_diff = float(np.max(np.abs(tpm[16:, 4] - tpm[16, 4])))
            max_s1_stubborn_diff = max(max_s1_stubborn_diff, d0_diff, d1_diff)

    # Verify exact equivalence of inferred CM vs default dense CM on a sample state
    sample_tpm = build_tpm("contrarian", "XOR", 1.0, 1.0, 0.05)
    net_dense = pyphi.Network(sample_tpm, node_labels=NODE_LABELS)
    net_sparse = pyphi.Network(sample_tpm, cm=infer_exact_cm(sample_tpm), node_labels=NODE_LABELS)
    p_dense = float(pyphi.new_big_phi.sia(pyphi.Subsystem(net_dense, (0, 0, 0, 0, 0), tuple(range(N_NODES)))).phi)
    p_sparse = float(pyphi.new_big_phi.sia(pyphi.Subsystem(net_sparse, (0, 0, 0, 0, 0), tuple(range(N_NODES)))).phi)
    cm_equiv_diff = abs(p_dense - p_sparse)

    passed = bounds_ok and max_w0_diff == 0.0 and max_s1_stubborn_diff == 0.0 and cm_equiv_diff <= 1e-12
    return {
        "passed": passed,
        "networks_checked": len(configs),
        "bounds_ok": bounds_ok,
        "max_w0_diff": max_w0_diff,
        "max_s1_stubborn_diff": max_s1_stubborn_diff,
        "cm_equiv_diff": cm_equiv_diff,
    }


def run_control_c2() -> Dict[str, Any]:
    """C2: Exact H1 <-> H2 relabeling symmetry across 12 representative non-isolated networks (384 pairs)."""
    test_specs = [
        (mode, s, rule)
        for rule in RULES
        for (mode, s) in (
            ("conformist", 0.0),
            ("contrarian", 1.0),
            ("self_loop_anchor", 0.5),
            ("constant_anchor", 0.5),
        )
    ]
    total_pairs = 0
    clamped_asym = 0
    max_clamped_diff = 0.0
    raw_asym = 0
    max_raw_diff = 0.0

    for mode, s, rule in test_specs:
        tpm = build_tpm(mode, rule, s, 1.0, 0.05)
        tpm_swap = permute_tpm_h1_h2(tpm)
        net1 = pyphi.Network(tpm, cm=infer_exact_cm(tpm), node_labels=NODE_LABELS)
        net2 = pyphi.Network(tpm_swap, cm=infer_exact_cm(tpm_swap), node_labels=("H2", "H1", "A", "O", "D"))
        for state in ALL_STATES:
            swapped = (state[1], state[0], state[2], state[3], state[4])
            r1 = float(pyphi.new_big_phi.sia(pyphi.Subsystem(net1, state, tuple(range(N_NODES)))).phi)
            r2 = float(pyphi.new_big_phi.sia(pyphi.Subsystem(net2, swapped, tuple(range(N_NODES)))).phi)
            c1, c2 = max(0.0, r1), max(0.0, r2)
            total_pairs += 1
            cdiff = abs(c1 - c2)
            rdiff = abs(r1 - r2)
            if cdiff > max_clamped_diff:
                max_clamped_diff = cdiff
            if cdiff > 1e-9:
                clamped_asym += 1
            if rdiff > max_raw_diff:
                max_raw_diff = rdiff
            if rdiff > 1e-9:
                raw_asym += 1

    return {
        "passed": clamped_asym == 0,
        "total_pairs": total_pairs,
        "clamped_asymmetries": clamped_asym,
        "max_clamped_diff": max_clamped_diff,
        "raw_asymmetries": raw_asym,
        "max_raw_diff": max_raw_diff,
    }


def hash_pyphi_files() -> Dict[str, str]:
    pyphi_root = Path(pyphi.__file__).resolve().parent
    hashes: Dict[str, str] = {}
    for p in sorted(pyphi_root.rglob("*.py")):
        rel = str(p.relative_to(pyphi_root))
        hashes[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return hashes


def run_pyphi_audit(rows: List[Dict[str, Any]], c2_res: Dict[str, Any]) -> Dict[str, Any]:
    """Read-only PyPhi 4.0 upstream defect audit with exact file:line references."""
    total_sia_calls = sum(r["sia_calls"] for r in rows)
    total_neg_raw = sum(r["neg_raw_count"] for r in rows)
    min_raw_phi = min(r["min_raw_phi"] for r in rows)
    total_unreachable = sum(r["unreachable_count"] for r in rows)
    total_pickle_doubled = sum(r["pickle_doubled_count"] for r in rows)

    mats_5 = list(pyphi.partition._cut_matrices(5, symmetric=True))
    asym_5 = sum(1 for m in mats_5 if not np.array_equal(m, m.T))

    det_tpm = build_tpm("constant_anchor", "AND", 1.0, 1.0, 0.0)
    det_net = pyphi.Network(det_tpm, cm=infer_exact_cm(det_tpm), node_labels=NODE_LABELS)
    bypass_raised = False
    bypass_msg = ""
    old_val = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        try:
            pyphi.Subsystem(det_net, (0, 0, 0, 0, 0), tuple(range(N_NODES)))
        except pyphi.exceptions.StateUnreachableError as exc:
            bypass_raised = True
            bypass_msg = str(exc)
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = old_val

    null_to_json_error = ""
    try:
        null_sia = pyphi.new_big_phi.NullSystemIrreducibilityAnalysis()
        null_sia.to_json()
    except Exception as exc:
        null_to_json_error = f"{type(exc).__name__}: {exc}"

    jsonify_warnings = 0
    sample_tpm = build_tpm("contrarian", "XOR", 1.0, 1.0, 0.05)
    sample_net = pyphi.Network(sample_tpm, cm=infer_exact_cm(sample_tpm), node_labels=NODE_LABELS)
    sample_sub = pyphi.Subsystem(sample_net, (0, 0, 0, 0, 0), tuple(range(N_NODES)))
    sample_sia = pyphi.new_big_phi.sia(sample_sub)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        _ = pyphi.jsonify.dumps(sample_sia)
        jsonify_warnings = len(caught)

    deepcopy_error = ""
    try:
        sub_copy = copy.deepcopy(sample_sub)
        _ = pyphi.new_big_phi.sia(sub_copy)
    except Exception as exc:
        deepcopy_error = f"{type(exc).__name__}: {exc}"

    kp_empty = False
    try:
        parts = list(pyphi.partition.k_partitions([0, 1, 2], 4))
        kp_empty = any(len(part) == 0 for p in parts for part in p) or len(parts) > 0
    except Exception:
        kp_empty = False

    import graphillion
    graphillion_path = str(Path(graphillion.__file__).resolve())

    return {
        "D1_negative_raw_sia_phi": {
            "reproduced": total_neg_raw > 0,
            "count": total_neg_raw,
            "total_sia_calls": total_sia_calls,
            "min_raw_phi": min_raw_phi,
            "location": "pyphi/new_big_phi/__init__.py:199-278",
        },
        "D2_raw_relabeling_asymmetry": {
            "reproduced": c2_res["raw_asymmetries"] > 0,
            "raw_asymmetries": c2_res["raw_asymmetries"],
            "clamped_asymmetries": c2_res["clamped_asymmetries"],
            "total_pairs": c2_res["total_pairs"],
            "max_raw_diff": c2_res["max_raw_diff"],
            "max_clamped_diff": c2_res["max_clamped_diff"],
            "location": "pyphi/new_big_phi/__init__.py:290-395",
        },
        "D3_state_unreachable_pickle_doubling": {
            "reproduced": total_pickle_doubled > 0,
            "unreachable_count": total_unreachable,
            "pickle_doubled_count": total_pickle_doubled,
            "location": "pyphi/exceptions.py:13-19",
        },
        "D4_cut_matrices_n5_symmetric_asymmetry": {
            "reproduced": asym_5 > 0,
            "asymmetric_count": asym_5,
            "total_matrices": len(mats_5),
            "asymmetric_pct": round(100.0 * asym_5 / len(mats_5), 2),
            "location": "pyphi/partition.py:721-745",
        },
        "D5_validate_subsystem_states_false_bypass": {
            "reproduced": bypass_raised,
            "error_message": bypass_msg,
            "location": "pyphi/subsystem.py:110-113 -> pyphi/tpm.py:675-709",
        },
        "D6_null_sia_to_json_keyerror": {
            "reproduced": "KeyError" in null_to_json_error,
            "error": null_to_json_error,
            "jsonify_dumps_warnings": jsonify_warnings,
            "location": "pyphi/new_big_phi/__init__.py:159-165, pyphi/jsonify.py:186",
        },
        "D7_deepcopy_subsystem_strips_explicit_tpm": {
            "reproduced": "AttributeError" in deepcopy_error,
            "error": deepcopy_error,
            "location": "pyphi/tpm.py (ExplicitTPM.__deepcopy__ missing)",
        },
        "D8_k_partitions_k_gt_n": {
            "reproduced": kp_empty,
            "location": "pyphi/partition.py:347-368",
        },
        "graphillion_stub_disclosed": {
            "path": graphillion_path,
            "used_by_sia": False,
        },
    }


def evaluate_hypotheses(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Evaluate H1-H6 strictly against pre-registered falsification criteria."""
    prim = [r for r in rows if r["grid"] == "primary"]

    def get(mode: str, s: float, w: float, rule: str) -> Dict[str, Any]:
        for r in prim:
            if r["mode"] == mode and r["s"] == s and r["w"] == w and r["rule"] == rule:
                return r
        raise KeyError((mode, s, w, rule))

    iso_rows = [r for r in prim if r["isolated"]]
    h1_max_phi5 = max(r["max_phi5"] for r in iso_rows)
    h1_max_d_inc = max(r["p_inc_D"] for r in iso_rows)
    h1_supported = (h1_max_phi5 <= 1e-9) and (h1_max_d_inc == 0.0)

    conf_w1 = float(np.mean([get("conformist", 0.0, 1.0, rule)["mean_phi5"] for rule in RULES]))
    cont_w1 = float(np.mean([get("contrarian", 1.0, 1.0, rule)["mean_phi5"] for rule in RULES]))
    h2_ratio = cont_w1 / conf_w1 if conf_w1 > 0 else 0.0
    h2_supported = (cont_w1 > 0.01) and (cont_w1 >= 0.90 * conf_w1)

    cont_s05 = float(np.mean([get("contrarian", 0.5, 1.0, rule)["mean_phi5"] for rule in RULES]))
    const_s05 = float(np.mean([get("constant_anchor", 0.5, 1.0, rule)["mean_phi5"] for rule in RULES]))
    const_s10 = float(np.mean([get("constant_anchor", 1.0, 1.0, rule)["mean_phi5"] for rule in RULES]))
    self_s05 = float(np.mean([get("self_loop_anchor", 0.5, 1.0, rule)["mean_phi5"] for rule in RULES]))
    self_s10 = float(np.mean([get("self_loop_anchor", 1.0, 1.0, rule)["mean_phi5"] for rule in RULES]))
    h3_v_shape = (cont_s05 <= 1e-12) and (cont_s05 < min(conf_w1, cont_w1))
    h3_const_mono = (conf_w1 > const_s05 > const_s10) and (const_s10 <= 1e-12)
    h3_self_mono = (conf_w1 > self_s05 > self_s10) and (self_s10 <= 1e-12)
    h3_supported = h3_v_shape and h3_const_mono and h3_self_mono

    self_d_inc = float(np.mean([get("self_loop_anchor", 0.5, 1.0, rule)["p_inc_D"] for rule in RULES]))
    const_d_inc = float(np.mean([get("constant_anchor", 0.5, 1.0, rule)["p_inc_D"] for rule in RULES]))
    h4_supported = (self_s05 > const_s05) and (self_d_inc > const_d_inc)

    const_star_w0 = float(np.mean([get("constant_anchor", 1.0, 0.0, rule)["mean_phi_star"] for rule in RULES]))
    const_star_w1 = float(np.mean([get("constant_anchor", 1.0, 1.0, rule)["mean_phi_star"] for rule in RULES]))
    self_star_w0 = float(np.mean([get("self_loop_anchor", 1.0, 0.0, rule)["mean_phi_star"] for rule in RULES]))
    self_star_w1 = float(np.mean([get("self_loop_anchor", 1.0, 1.0, rule)["mean_phi_star"] for rule in RULES]))
    h5_supported = (const_star_w1 < const_star_w0) and (self_star_w1 < self_star_w0)

    non_iso = [r for r in prim if not r["isolated"]]
    rule_means = {
        rule: float(np.mean([r["mean_phi5"] for r in non_iso if r["rule"] == rule]))
        for rule in RULES
    }
    h6_supported = rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"]

    return {
        "H1": {
            "supported": h1_supported,
            "isolated_networks": len(iso_rows),
            "max_phi5": h1_max_phi5,
            "max_p_inc_D": h1_max_d_inc,
        },
        "H2": {
            "supported": h2_supported,
            "conformist_w1_mean_phi5": conf_w1,
            "contrarian_w1_mean_phi5": cont_w1,
            "ratio": h2_ratio,
        },
        "H3": {
            "supported": h3_supported,
            "v_shape": h3_v_shape,
            "constant_anchor_monotonic": h3_const_mono,
            "self_loop_anchor_monotonic": h3_self_mono,
            "contrarian_curve": [conf_w1, cont_s05, cont_w1],
            "constant_anchor_curve": [conf_w1, const_s05, const_s10],
            "self_loop_anchor_curve": [conf_w1, self_s05, self_s10],
        },
        "H4": {
            "supported": h4_supported,
            "self_loop_s05_mean_phi5": self_s05,
            "constant_s05_mean_phi5": const_s05,
            "self_loop_s05_p_inc_D": self_d_inc,
            "constant_s05_p_inc_D": const_d_inc,
        },
        "H5": {
            "supported": h5_supported,
            "constant_s1_star_w0": const_star_w0,
            "constant_s1_star_w1": const_star_w1,
            "self_loop_s1_star_w0": self_star_w0,
            "self_loop_s1_star_w1": self_star_w1,
        },
        "H6": {
            "supported": h6_supported,
            "non_isolated_networks": len(non_iso),
            "rule_mean_phi5": rule_means,
        },
    }


def run_quick() -> int:
    t0 = time.perf_counter()
    before_hashes = hash_pyphi_files()
    configs = build_grid()
    c1 = run_control_c1(configs)
    print(f"C1_PASS={c1['passed']} networks={c1['networks_checked']} cm_equiv_diff={c1['cm_equiv_diff']:.1e}", flush=True)

    probe_states = [(0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (1, 1, 1, 1, 0), (1, 1, 1, 1, 1)]
    quick_specs = [
        {"mode": "conformist", "rule": "XOR", "s": 0.0, "w": 1.0, "eps": 0.05},
        {"mode": "contrarian", "rule": "XOR", "s": 1.0, "w": 1.0, "eps": 0.05},
        {"mode": "contrarian", "rule": "XOR", "s": 0.5, "w": 1.0, "eps": 0.05},
        {"mode": "constant_anchor", "rule": "XOR", "s": 1.0, "w": 1.0, "eps": 0.05},
        {"mode": "self_loop_anchor", "rule": "XOR", "s": 0.5, "w": 1.0, "eps": 0.05},
        {"mode": "constant_anchor", "rule": "XOR", "s": 0.5, "w": 1.0, "eps": 0.05},
    ]
    for sp in quick_specs:
        r = evaluate_phi5_states(sp, probe_states)
        print(
            f"QUICK_PHI5 mode={sp['mode']} rule={sp['rule']} s={sp['s']} w={sp['w']} "
            f"mean_phi5={r['mean_phi5']:.6f} max_phi5={r['max_phi5']:.6f}",
            flush=True,
        )

    full_cfg = {
        "grid": "primary",
        "mode": "contrarian",
        "rule": "MAJ",
        "s": 1.0,
        "w": 1.0,
        "eps": 0.05,
        "isolated": False,
    }
    r_full = evaluate_network_worker(full_cfg, states=probe_states)
    print(
        f"QUICK_FULL mode=contrarian rule=MAJ s=1.0 w=1.0 "
        f"mean_phi5={r_full['mean_phi5']:.6f} mean_phi_star={r_full['mean_phi_star']:.6f} "
        f"p_inc_D={r_full['p_inc_D']:.6f}",
        flush=True,
    )

    after_hashes = hash_pyphi_files()
    modified = sum(1 for k, v in before_hashes.items() if after_hashes.get(k) != v)
    print(f"C3_PYPHI_MODIFIED={modified}/{len(before_hashes)} elapsed_s={time.perf_counter() - t0:.2f}", flush=True)
    print("QUICK_OK", flush=True)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--quick", action="store_true")
    args = ap.parse_args()

    if args.quick:
        return run_quick()

    jobs = max(1, min(2, args.jobs))
    t0 = time.perf_counter()
    before_hashes = hash_pyphi_files()
    configs = build_grid()

    c1 = run_control_c1(configs)
    print(f"[C1] passed={c1['passed']} checked={c1['networks_checked']} cm_equiv_diff={c1['cm_equiv_diff']:.1e}", flush=True)

    rows: List[Dict[str, Any]] = []
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        futs = {pool.submit(evaluate_network_worker, cfg): cfg for cfg in configs}
        done = 0
        for fut in as_completed(futs):
            res = fut.result()
            rows.append(res)
            done += 1
            if done % 15 == 0 or done == len(configs):
                print(
                    f"[progress] {done}/{len(configs)} elapsed={time.perf_counter() - t0:.1f}s "
                    f"last={res['mode']}/{res['rule']}/s={res['s']}/w={res['w']}/eps={res['eps']} "
                    f"phi5={res['mean_phi5']:.6f} phi*={res['mean_phi_star']:.6f}",
                    flush=True,
                )

    rows.sort(key=lambda r: (r["grid"], r["eps"], r["rule"], r["mode"], r["s"], r["w"]))

    c2 = run_control_c2()
    print(
        f"[C2] passed={c2['passed']} clamped_asym={c2['clamped_asymmetries']}/{c2['total_pairs']} "
        f"raw_asym={c2['raw_asymmetries']}/{c2['total_pairs']} max_raw_diff={c2['max_raw_diff']:.6f}",
        flush=True,
    )

    ref_cfg = next(
        r for r in rows if r["grid"] == "primary" and r["mode"] == "contrarian" and r["rule"] == "XOR" and r["s"] == 1.0 and r["w"] == 1.0
    )
    rep = evaluate_network_worker({k: ref_cfg[k] for k in ("grid", "mode", "rule", "s", "w", "eps", "isolated")})
    det_diff_phi5 = abs(rep["mean_phi5"] - ref_cfg["mean_phi5"])
    det_diff_star = abs(rep["mean_phi_star"] - ref_cfg["mean_phi_star"])
    after_hashes = hash_pyphi_files()
    modified_files = [k for k, v in before_hashes.items() if after_hashes.get(k) != v]
    c3 = {
        "passed": (det_diff_phi5 == 0.0) and (det_diff_star == 0.0) and (len(modified_files) == 0),
        "det_diff_phi5": det_diff_phi5,
        "det_diff_phi_star": det_diff_star,
        "pyphi_files_checked": len(before_hashes),
        "pyphi_files_modified": len(modified_files),
    }
    print(
        f"[C3] passed={c3['passed']} det_diff=({det_diff_phi5}, {det_diff_star}) "
        f"pyphi_modified={c3['pyphi_files_modified']}/{c3['pyphi_files_checked']}",
        flush=True,
    )

    hypotheses = evaluate_hypotheses(rows)
    pyphi_audit = run_pyphi_audit(rows, c2)
    total_elapsed = time.perf_counter() - t0

    out_dir = Path(__file__).resolve().parent
    summary = {
        "study_id": "minority_dissent_anchor_n5",
        "n_nodes": N_NODES,
        "node_labels": list(NODE_LABELS),
        "total_networks": len(rows),
        "primary_networks": sum(1 for r in rows if r["grid"] == "primary"),
        "deterministic_corner_networks": sum(1 for r in rows if r["grid"] == "deterministic_corner"),
        "total_sia_calls": sum(r["sia_calls"] for r in rows),
        "total_elapsed_s": round(total_elapsed, 2),
        "controls": {"C1": c1, "C2": c2, "C3": c3},
        "hypotheses": hypotheses,
        "pyphi_audit": pyphi_audit,
        "networks": rows,
    }
    (out_dir / "results.json").write_text(json.dumps(summary, indent=2) + "\n")

    csv_fields = [
        "grid", "mode", "rule", "s", "w", "eps", "isolated", "cm_edges",
        "mean_phi5", "max_phi5", "mean_phi5_raw", "phi5_pos_states",
        "mean_phi_star", "max_phi_star", "pos_win_states", "p_full5_win", "mean_win_size",
        "p_inc_H1", "p_inc_H2", "p_inc_A", "p_inc_O", "p_inc_D",
        "mip_d_isolated_all", "mip_d_isolated_pos", "mip_d_isolated_pos_rate",
        "sia_calls", "neg_raw_count", "min_raw_phi", "unreachable_count",
        "full_state_unreachable", "pickle_doubled_count", "elapsed_s",
    ]
    with (out_dir / "results.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: r[k] for k in csv_fields})

    print(f"DONE total_networks={len(rows)} total_sia_calls={summary['total_sia_calls']} elapsed_s={total_elapsed:.2f}", flush=True)
    for hk, hv in hypotheses.items():
        print(f"  {hk}: {'SUPPORTED' if hv['supported'] else 'REFUTED'} -> {hv}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
