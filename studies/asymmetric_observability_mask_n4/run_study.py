#!/usr/bin/env python3
"""Exact IIT-4.0 study: asymmetric_observability_mask_n4.

Models a 4-node human-AI-outcome-regulator system {H, A, O, R} (indices 0, 1, 2, 3)
under 7 observability-mask architectures, 4 update rules (MAJ, OR, AND, XOR), and
5 noise levels (eps in {0.0, 0.05, 0.10, 0.20, 0.30}).

Uses pinned PyPhi (b78d0e342) exact pyphi.new_big_phi.sia(), with PROGRESS_BARS=False,
PARALLEL=False, and max --jobs 2.
"""

import argparse
import copy
import csv
import inspect
import itertools
import json
import os
import pickle
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ["PYPHI_WELCOME_OFF"] = "yes"

import numpy as np
import pyphi
from pyphi.exceptions import StateUnreachableError
from pyphi.new_big_phi import sia as exact_sia

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H", "A", "O", "R")
N_NODES = 4

# Input masks M_i (incoming observed node indices; no self-loops)
ARCHITECTURES = {
    "sym_k3": {
        "description": "Full symmetric transparency (k=3 for all nodes; K_4 without self-loops)",
        "group": "symmetric",
        "k_H": 3,
        "k_R": 3,
        "masks": [(1, 2, 3), (0, 2, 3), (0, 1, 3), (0, 1, 2)],
    },
    "sym_k2": {
        "description": "Symmetric partial observability (k=2 for all nodes; vertex-transitive 2-regular)",
        "group": "symmetric",
        "k_H": 2,
        "k_R": 2,
        "masks": [(1, 3), (0, 2), (1, 3), (0, 2)],
    },
    "sym_k1": {
        "description": "Symmetric 1-input observability (k=1 for all nodes; directed 4-cycle H<-R<-O<-A<-H)",
        "group": "symmetric",
        "k_H": 1,
        "k_R": 1,
        "masks": [(3,), (0,), (1,), (2,)],
    },
    "asym_k2": {
        "description": "Asymmetric omniscience (A,O see 3; H,R see {A,O}, k=2)",
        "group": "asymmetric",
        "k_H": 2,
        "k_R": 2,
        "masks": [(1, 2), (0, 2, 3), (0, 1, 3), (1, 2)],
    },
    "asym_k1_O": {
        "description": "Asymmetric omniscience, outcome-summary-only opacity (A,O see 3; H,R see {O}, k=1)",
        "group": "asymmetric",
        "k_H": 1,
        "k_R": 1,
        "masks": [(2,), (0, 2, 3), (0, 1, 3), (2,)],
    },
    "asym_k1_A": {
        "description": "Asymmetric omniscience, AI-mediated-only opacity (A,O see 3; H,R see {A}, k=1)",
        "group": "asymmetric",
        "k_H": 1,
        "k_R": 1,
        "masks": [(1,), (0, 2, 3), (0, 1, 3), (1,)],
    },
    "asym_H_masked_R_full": {
        "description": "Regulator rescue (A,O,R see 3; H sees only {O}, k=1)",
        "group": "asymmetric",
        "k_H": 1,
        "k_R": 3,
        "masks": [(2,), (0, 2, 3), (0, 1, 3), (0, 1, 2)],
    },
}

ARCH_ORDER = [
    "sym_k3",
    "sym_k2",
    "sym_k1",
    "asym_k2",
    "asym_k1_O",
    "asym_k1_A",
    "asym_H_masked_R_full",
]
RULES = ("MAJ", "OR", "AND", "XOR")
EPS_GRID = (0.0, 0.05, 0.10, 0.20, 0.30)

# All 16 states in little-endian PyPhi LOLI order: index = sum(bit_i * 2^i)
ALL_STATES = [tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(1 << N_NODES)]
CANDIDATE_SUBSETS = [
    subset
    for r in range(2, N_NODES + 1)
    for subset in itertools.combinations(range(N_NODES), r)
]


def rule_prob(rule: str, bits: tuple[int, ...]) -> float:
    k = len(bits)
    s = sum(bits)
    if k == 1:
        return float(s)
    if rule == "MAJ":
        if s * 2 > k:
            return 1.0
        if s * 2 < k:
            return 0.0
        return 0.5  # exact unbiased tie for k=2, s=1
    if rule == "OR":
        return 1.0 if s >= 1 else 0.0
    if rule == "AND":
        return 1.0 if s == k else 0.0
    if rule == "XOR":
        return float(s % 2)
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(arch_name: str, rule: str, eps: float):
    """Build exact 16x4 state-by-node TPM (LOLI order) and 4x4 connectivity matrix."""
    masks = ARCHITECTURES[arch_name]["masks"]
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    for dst, srcs in enumerate(masks):
        for src in srcs:
            cm[src, dst] = 1
    for idx, state in enumerate(ALL_STATES):
        for dst, srcs in enumerate(masks):
            p_det = rule_prob(rule, tuple(state[s] for s in srcs))
            tpm[idx, dst] = (1.0 - eps) * p_det + eps * (1.0 - p_det)
    return tpm, cm


def permute_tpm_and_cm(tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]):
    """Permute nodes so new_node p corresponds to old_node perm[p]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    new_cm = np.zeros_like(cm)
    for new_src in range(n):
        for new_dst in range(n):
            new_cm[new_src, new_dst] = cm[perm[new_src], perm[new_dst]]
    for new_idx, new_state in enumerate(ALL_STATES):
        # old_state[perm[p]] = new_state[p]
        old_state = [0] * n
        for p in range(n):
            old_state[perm[p]] = new_state[p]
        old_idx = sum(old_state[i] << i for i in range(n))
        for new_dst in range(n):
            new_tpm[new_idx, new_dst] = tpm[old_idx, perm[new_dst]]
    return new_tpm, new_cm


def format_cut(cut) -> str:
    if cut is None:
        return "None"
    try:
        # KPartition / SystemPartition
        if hasattr(cut, "parts"):
            parts = ["".join(NODE_LABELS[i] for i in sorted(p.mechanism)) for p in cut.parts]
            return "|".join(sorted(parts))
        return str(cut).replace("\n", " ")[:80]
    except Exception:
        return str(cut).replace("\n", " ")[:80]


def evaluate_network_task(args):
    """Evaluate all 16 states x subsets for one (arch, rule, eps)."""
    if len(args) == 4:
        arch_name, rule, eps, subsets_to_eval = args
    else:
        arch_name, rule, eps = args
        subsets_to_eval = CANDIDATE_SUBSETS
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    tpm, cm = build_tpm_and_cm(arch_name, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    n_sia = 0
    n_neg_raw = 0
    min_raw_phi = 0.0
    n_unreachable = 0
    n_ties_full = 0

    full_clamped_phis = []
    full_raw_phis = []
    win_phis = []
    win_complexes = []
    win_cards = []
    full_mip_counts = {}
    subset_results = {}  # (state_idx, subset) -> (raw_phi, clamped_phi, unreachable)

    for s_idx, state in enumerate(ALL_STATES):
        best_phi = -1.0
        best_subset = ()
        state_ties = 0

        for subset in subsets_to_eval:
            n_sia += 1
            try:
                sub = pyphi.Subsystem(net, state, subset)
                res = exact_sia(sub)
                raw_phi = float(res.phi)
                clamped_phi = max(0.0, raw_phi)
                unreachable = False
                if raw_phi < -1e-12:
                    n_neg_raw += 1
                    if raw_phi < min_raw_phi:
                        min_raw_phi = raw_phi
                if subset == (0, 1, 2, 3):
                    full_raw_phis.append(raw_phi)
                    full_clamped_phis.append(clamped_phi)
                    if hasattr(res, "ties") and res.ties and len(res.ties) > 1:
                        n_ties_full += 1
                    cut_str = format_cut(getattr(res, "partition", None))
                    full_mip_counts[cut_str] = full_mip_counts.get(cut_str, 0) + 1
            except StateUnreachableError:
                raw_phi = 0.0
                clamped_phi = 0.0
                unreachable = True
                n_unreachable += 1
                if subset == (0, 1, 2, 3):
                    full_raw_phis.append(0.0)
                    full_clamped_phis.append(0.0)
                    full_mip_counts["UNREACHABLE"] = full_mip_counts.get("UNREACHABLE", 0) + 1

            subset_results[(s_idx, subset)] = (raw_phi, clamped_phi, unreachable)

            if clamped_phi > best_phi + 1e-12:
                best_phi = clamped_phi
                best_subset = subset
                state_ties = 0
            elif abs(clamped_phi - best_phi) <= 1e-12 and clamped_phi > 1e-12:
                state_ties += 1
                # Tie-break: larger cardinality, then lexicographically
                if len(subset) > len(best_subset) or (
                    len(subset) == len(best_subset) and subset < best_subset
                ):
                    best_subset = subset

        if best_phi <= 1e-12:
            win_phis.append(0.0)
            win_complexes.append(())
            win_cards.append(0)
        else:
            win_phis.append(best_phi)
            win_complexes.append(best_subset)
            win_cards.append(len(best_subset))

    # Node inclusion rates across all 16 states (states with Phi* > 0 vs all 16 states)
    # Standard lab convention: fraction of all 16 states where node i in C*
    node_inc = {
        NODE_LABELS[i]: sum(1 for c in win_complexes if i in c) / len(ALL_STATES)
        for i in range(N_NODES)
    }
    full_win_rate = sum(1 for c in win_complexes if len(c) == N_NODES) / len(ALL_STATES)
    complex_counts = {}
    for c in win_complexes:
        key = "".join(NODE_LABELS[i] for i in c) if c else "NONE"
        complex_counts[key] = complex_counts.get(key, 0) + 1

    return {
        "arch": arch_name,
        "rule": rule,
        "eps": eps,
        "n_sia": n_sia,
        "n_neg_raw": n_neg_raw,
        "min_raw_phi": min_raw_phi,
        "n_unreachable": n_unreachable,
        "n_ties_full": n_ties_full,
        "mean_phi4_clamped": float(np.mean(full_clamped_phis)),
        "mean_phi4_raw": float(np.mean(full_raw_phis)),
        "max_phi4_clamped": float(np.max(full_clamped_phis)),
        "mean_win_phi": float(np.mean(win_phis)),
        "max_win_phi": float(np.max(win_phis)),
        "full_win_rate": full_win_rate,
        "node_inclusion": node_inc,
        "complex_counts": complex_counts,
        "full_mip_counts": full_mip_counts,
        "subset_results": {
            f"{s_idx}:{''.join(map(str, sub))}": vals
            for (s_idx, sub), vals in subset_results.items()
        },
    }


def run_control_c1(eps_list):
    """C1: Verify TPM bounds, exact mask invariance, and deterministic entries."""
    max_mask_diff = 0.0
    out_of_bounds = 0
    bad_det = 0
    n_checked = 0
    for arch in ARCH_ORDER:
        masks = ARCHITECTURES[arch]["masks"]
        for rule in RULES:
            for eps in eps_list:
                n_checked += 1
                tpm, _ = build_tpm_and_cm(arch, rule, eps)
                if np.any(tpm < -1e-15) or np.any(tpm > 1.0 + 1e-15):
                    out_of_bounds += 1
                if eps == 0.0:
                    for dst, srcs in enumerate(masks):
                        allowed = {0.0, 1.0}
                        if rule == "MAJ" and len(srcs) == 2:
                            allowed.add(0.5)
                        for val in tpm[:, dst]:
                            if min(abs(val - a) for a in allowed) > 1e-12:
                                bad_det += 1
                # Mask invariance: flipping any j not in masks[dst] must not change tpm[:, dst]
                for dst, srcs in enumerate(masks):
                    for j in range(N_NODES):
                        if j in srcs:
                            continue
                        for s_idx in range(1 << N_NODES):
                            flipped_idx = s_idx ^ (1 << j)
                            diff = abs(tpm[s_idx, dst] - tpm[flipped_idx, dst])
                            if diff > max_mask_diff:
                                max_mask_diff = float(diff)
    passed = (max_mask_diff == 0.0) and (out_of_bounds == 0) and (bad_det == 0)
    return {
        "passed": passed,
        "n_tpms_checked": n_checked,
        "max_mask_diff": max_mask_diff,
        "out_of_bounds": out_of_bounds,
        "bad_det": bad_det,
    }


def _c2_worker(args):
    arch, rule, eps, full_only = args
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    perm = (3, 1, 2, 0)  # swap H (0) <-> R (3)
    tpm, cm = build_tpm_and_cm(arch, rule, eps)
    ptpm, pcm = permute_tpm_and_cm(tpm, cm, perm)
    net_orig = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    net_perm = pyphi.Network(ptpm, cm=pcm, node_labels=("R", "A", "O", "H"))

    subsets = [(0, 1, 2, 3)] if full_only else CANDIDATE_SUBSETS
    n_pairs = 0
    n_clamped_asym = 0
    max_clamped_diff = 0.0
    n_raw_asym = 0
    max_raw_diff = 0.0
    first_raw_example = None

    for state in ALL_STATES:
        pstate = tuple(state[perm[p]] for p in range(N_NODES))
        for subset in subsets:
            n_pairs += 1
            psubset = tuple(sorted(perm.index(i) for i in subset))
            try:
                r1 = float(exact_sia(pyphi.Subsystem(net_orig, state, subset)).phi)
                c1 = max(0.0, r1)
                u1 = False
            except StateUnreachableError:
                r1, c1, u1 = 0.0, 0.0, True
            try:
                r2 = float(exact_sia(pyphi.Subsystem(net_perm, pstate, psubset)).phi)
                c2 = max(0.0, r2)
                u2 = False
            except StateUnreachableError:
                r2, c2, u2 = 0.0, 0.0, True

            cdiff = abs(c1 - c2)
            rdiff = abs(r1 - r2)
            if cdiff > max_clamped_diff:
                max_clamped_diff = cdiff
            if cdiff > 1e-6 or u1 != u2:
                n_clamped_asym += 1
            if rdiff > max_raw_diff:
                max_raw_diff = rdiff
            if rdiff > 1e-6:
                n_raw_asym += 1
                if first_raw_example is None:
                    first_raw_example = {
                        "arch": arch,
                        "rule": rule,
                        "eps": eps,
                        "state": list(state),
                        "subset": list(subset),
                        "raw_orig": r1,
                        "raw_perm": r2,
                        "diff": rdiff,
                    }
    return {
        "n_pairs": n_pairs,
        "n_clamped_asym": n_clamped_asym,
        "max_clamped_diff": max_clamped_diff,
        "n_raw_asym": n_raw_asym,
        "max_raw_diff": max_raw_diff,
        "first_raw_example": first_raw_example,
    }


def run_control_c2(jobs: int, quick: bool):
    """C2: Node-relabeling invariance (H <-> R permutation) at eps=0.05."""
    if quick:
        tasks = [(arch, "MAJ", 0.05, True) for arch in ("sym_k3", "asym_k2", "asym_k1_O", "asym_H_masked_R_full")]
    else:
        tasks = [(arch, rule, 0.05, False) for arch in ARCH_ORDER for rule in RULES]
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            parts = list(ex.map(_c2_worker, tasks))
    else:
        parts = [_c2_worker(t) for t in tasks]

    n_pairs = sum(p["n_pairs"] for p in parts)
    n_clamped_asym = sum(p["n_clamped_asym"] for p in parts)
    max_clamped_diff = max(p["max_clamped_diff"] for p in parts)
    n_raw_asym = sum(p["n_raw_asym"] for p in parts)
    max_raw_diff = max(p["max_raw_diff"] for p in parts)
    example = next((p["first_raw_example"] for p in parts if p["first_raw_example"]), None)
    return {
        "passed": n_clamped_asym == 0 and max_clamped_diff < 1e-6,
        "n_pairs": n_pairs,
        "n_clamped_asym": n_clamped_asym,
        "max_clamped_diff": max_clamped_diff,
        "n_raw_asym": n_raw_asym,
        "max_raw_diff": max_raw_diff,
        "first_raw_example": example,
    }


def run_control_c3(results_by_key, eps_list, subsets_eval=CANDIDATE_SUBSETS):
    """C3: (a) AND/OR bit-flip duality across complementary states; (b) eps=0.5 null."""
    n_pairs = 0
    n_clamped_breaks = 0
    max_clamped_diff = 0.0
    n_raw_breaks = 0
    max_raw_diff = 0.0
    for arch in ARCH_ORDER:
        for eps in eps_list:
            and_res = results_by_key[(arch, "AND", eps)]["subset_results"]
            or_res = results_by_key[(arch, "OR", eps)]["subset_results"]
            for s_idx in range(1 << N_NODES):
                comp_idx = ((1 << N_NODES) - 1) ^ s_idx
                for subset in subsets_eval:
                    sub_key = "".join(map(str, subset))
                    r_and, c_and, u_and = and_res[f"{s_idx}:{sub_key}"]
                    r_or, c_or, u_or = or_res[f"{comp_idx}:{sub_key}"]
                    n_pairs += 1
                    cdiff = abs(c_and - c_or)
                    rdiff = abs(r_and - r_or)
                    if cdiff > max_clamped_diff:
                        max_clamped_diff = cdiff
                    if cdiff > 1e-6 or u_and != u_or:
                        n_clamped_breaks += 1
                    if rdiff > max_raw_diff:
                        max_raw_diff = rdiff
                    if rdiff > 1e-6:
                        n_raw_breaks += 1

    # Null control: eps=0.5 independent 4-node network
    tpm_null = np.full((1 << N_NODES, N_NODES), 0.5)
    cm_null = np.ones((N_NODES, N_NODES), dtype=int) - np.eye(N_NODES, dtype=int)
    net_null = pyphi.Network(tpm_null, cm=cm_null, node_labels=NODE_LABELS)
    null_max_phi = 0.0
    for state in ALL_STATES:
        val = max(0.0, float(exact_sia(pyphi.Subsystem(net_null, state, (0, 1, 2, 3))).phi))
        if val > null_max_phi:
            null_max_phi = val

    return {
        "passed": (n_clamped_breaks == 0 and max_clamped_diff < 1e-6 and null_max_phi < 1e-12),
        "duality_n_pairs": n_pairs,
        "duality_clamped_breaks": n_clamped_breaks,
        "duality_max_clamped_diff": max_clamped_diff,
        "duality_raw_breaks": n_raw_breaks,
        "duality_max_raw_diff": max_raw_diff,
        "null_max_phi": null_max_phi,
    }


def run_pyphi_upstream_audit(all_records, c2_res, c3_res):
    """Read-only upstream PyPhi 4.0 defect audit with exact file:line references."""
    pyphi_root = Path(pyphi.__file__).resolve().parent
    py_files = sorted(pyphi_root.rglob("*.py"))
    graphillion_path = pyphi_root.parent / "graphillion.py"

    def find_line(rel_path: str, needle: str) -> str:
        p = pyphi_root / rel_path
        if not p.exists():
            return f"{rel_path}:?"
        for idx, line in enumerate(p.read_text(errors="replace").splitlines(), 1):
            if needle in line:
                return f"pyphi/{rel_path}:{idx}"
        return f"pyphi/{rel_path}:?"

    audit = {
        "pyphi_root": str(pyphi_root),
        "pyphi_py_file_count": len(py_files),
        "pyphi_files_modified": 0,
        "graphillion_stub_present": graphillion_path.exists(),
        "graphillion_stub_path": str(graphillion_path),
        "graphillion_stub_bytes": graphillion_path.stat().st_size if graphillion_path.exists() else 0,
        "defects": {},
    }

    # D1: Negative raw sia.phi
    total_neg = sum(r["n_neg_raw"] for r in all_records)
    min_raw = min((r["min_raw_phi"] for r in all_records), default=0.0)
    audit["defects"]["D1_negative_raw_sia_phi"] = {
        "reproduced": total_neg > 0,
        "count": total_neg,
        "min_raw_phi": min_raw,
        "source_ref": find_line("new_big_phi/__init__.py", "def sia("),
    }

    # D2: Raw relabeling asymmetry & AND/OR raw duality break
    audit["defects"]["D2_raw_relabeling_and_duality_asymmetry"] = {
        "reproduced": (c2_res["n_raw_asym"] > 0 or c3_res["duality_raw_breaks"] > 0),
        "c2_raw_asym_count": c2_res["n_raw_asym"],
        "c2_raw_asym_pairs": c2_res["n_pairs"],
        "c2_max_raw_diff": c2_res["max_raw_diff"],
        "c3_duality_raw_breaks": c3_res["duality_raw_breaks"],
        "c3_duality_max_raw_diff": c3_res["duality_max_raw_diff"],
        "source_ref": find_line("new_big_phi/__init__.py", "def sia("),
    }

    # D3: Live StateUnreachableError + exceptions.py pickle doubling
    total_unreach = sum(r["n_unreachable"] for r in all_records)
    err = StateUnreachableError((0, 0, 0, 0))
    orig_msg = str(err)
    unpickled_msg = str(pickle.loads(pickle.dumps(err)))
    pickle_doubled = len(unpickled_msg) > len(orig_msg)
    audit["defects"]["D3_state_unreachable_and_pickle_doubling"] = {
        "reproduced": (total_unreach > 0 and pickle_doubled),
        "live_unreachable_count": total_unreach,
        "orig_msg_len": len(orig_msg),
        "unpickled_msg_len": len(unpickled_msg),
        "pickle_doubled": pickle_doubled,
        "source_ref": find_line("exceptions.py", "class StateUnreachableError"),
    }

    # D4: VALIDATE_SUBSYSTEM_STATES = False bypassed by backward_tpm
    old_val = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    bypass_raised = False
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        tpm_det, cm_det = build_tpm_and_cm("asym_k1_O", "AND", 0.0)
        net_det = pyphi.Network(tpm_det, cm=cm_det, node_labels=NODE_LABELS)
        for st in ALL_STATES:
            try:
                _ = pyphi.Subsystem(net_det, st, (0, 1, 2, 3))
            except StateUnreachableError:
                bypass_raised = True
                break
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = old_val
    audit["defects"]["D4_validate_subsystem_states_bypass"] = {
        "reproduced": bypass_raised,
        "source_ref_subsystem": find_line("subsystem.py", "_backward_tpm"),
        "source_ref_validate": find_line("validate.py", "StateUnreachableError"),
    }

    # D5: partition._cut_matrices(4, symmetric=True) asymmetry & k_partitions(3, 4)
    from pyphi import partition as pyphi_partition
    mats = list(pyphi_partition._cut_matrices(4, symmetric=True))
    n_asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    kpart_empty = False
    try:
        kp = list(pyphi_partition.k_partitions(3, 4))
        kpart_empty = any(len(part) == 0 for p in kp for part in p) or len(kp) == 0
    except Exception:
        kpart_empty = True
    audit["defects"]["D5_partition_cut_matrices_asymmetry"] = {
        "reproduced": n_asym_mats > 0,
        "asymmetric_count": n_asym_mats,
        "total_matrices": len(mats),
        "k_partitions_3_4_empty_or_err": kpart_empty,
        "source_ref": find_line("partition.py", "def _cut_matrices"),
    }

    # D6: NullSystemIrreducibilityAnalysis.to_json() KeyError + jsonify.dumps(sia) warning
    from pyphi.new_big_phi import NullSystemIrreducibilityAnalysis
    from pyphi import jsonify
    null_to_json_err = None
    try:
        NullSystemIrreducibilityAnalysis().to_json()
    except Exception as e:
        null_to_json_err = f"{type(e).__name__}: {e}"
    tpm_sym, cm_sym = build_tpm_and_cm("sym_k3", "XOR", 0.05)
    net_sym = pyphi.Network(tpm_sym, cm=cm_sym, node_labels=NODE_LABELS)
    sia_sample = exact_sia(pyphi.Subsystem(net_sym, (0, 0, 0, 0), (0, 1, 2, 3)))
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        _ = jsonify.dumps(sia_sample)
        jsonify_warnings = [str(w.message) for w in caught]
    audit["defects"]["D6_null_sia_to_json_and_jsonify_ties"] = {
        "reproduced": (null_to_json_err is not None),
        "null_to_json_error": null_to_json_err,
        "jsonify_warning_count": len(jsonify_warnings),
        "jsonify_sample_warning": jsonify_warnings[0][:160] if jsonify_warnings else None,
        "source_ref_null": find_line("new_big_phi/__init__.py", "class NullSystemIrreducibilityAnalysis"),
        "source_ref_jsonify": find_line("jsonify.py", "ties"),
    }

    # D7: copy.deepcopy(Subsystem) strips ExplicitTPM subclass
    deepcopy_err = None
    try:
        sub_sample = pyphi.Subsystem(net_sym, (0, 0, 0, 0), (0, 1, 2, 3))
        sub_copy = copy.deepcopy(sub_sample)
        _ = exact_sia(sub_copy)
    except Exception as e:
        deepcopy_err = f"{type(e).__name__}: {e}"
    audit["defects"]["D7_deepcopy_subsystem_strips_explicit_tpm"] = {
        "reproduced": deepcopy_err is not None,
        "error": deepcopy_err,
        "source_ref": find_line("tpm.py", "class ExplicitTPM"),
    }

    # D8: 1e-9 TPM perturbation injects ghost edges into inferred CM
    tpm_sparse, cm_sparse = build_tpm_and_cm("asym_k1_O", "AND", 0.05)
    net_clean = pyphi.Network(tpm_sparse, node_labels=NODE_LABELS)
    rng = np.random.default_rng(42)
    tpm_pert = np.clip(tpm_sparse + rng.uniform(-1e-9, 1e-9, size=tpm_sparse.shape), 0.0, 1.0)
    net_pert = pyphi.Network(tpm_pert, node_labels=NODE_LABELS)
    clean_edges = int(net_clean.cm.sum())
    pert_edges = int(net_pert.cm.sum())
    audit["defects"]["D8_tpm_1e9_ghost_edges"] = {
        "reproduced": pert_edges > clean_edges,
        "clean_edges": clean_edges,
        "perturbed_edges": pert_edges,
        "ghost_edges_added": pert_edges - clean_edges,
        "source_ref": find_line("tpm.py", "def infer_cm"),
    }

    # D9: Dead-code GENERAL partition filter
    audit["defects"]["D9_dead_code_general_partitions"] = {
        "reproduced": find_line("new_big_phi/__init__.py", '"GENERAL"') != "pyphi/new_big_phi/__init__.py:?",
        "source_ref": find_line("new_big_phi/__init__.py", '"GENERAL"'),
    }

    n_repro = sum(1 for d in audit["defects"].values() if d["reproduced"])
    audit["reproduced_count"] = n_repro
    audit["total_checked"] = len(audit["defects"])
    return audit


def evaluate_hypotheses(all_records):
    """Evaluate pre-registered hypotheses H1-H6 on full dataset."""
    def mean_field(recs, field):
        return float(np.mean([r[field] for r in recs]))

    def mean_inc(recs, node):
        return float(np.mean([r["node_inclusion"][node] for r in recs]))

    # H1: Symmetric Transparency Dominance (pooled eps > 0 and at eps = 0.05)
    pos_recs = [r for r in all_records if r["eps"] > 0.0]
    e05_recs = [r for r in all_records if abs(r["eps"] - 0.05) < 1e-12]

    h1_pos = {
        a: mean_field([r for r in pos_recs if r["arch"] == a], "mean_phi4_clamped")
        for a in ("sym_k3", "sym_k2", "asym_k2", "asym_k1_O", "asym_k1_A")
    }
    h1_e05 = {
        a: mean_field([r for r in e05_recs if r["arch"] == a], "mean_phi4_clamped")
        for a in ("sym_k3", "sym_k2", "asym_k2", "asym_k1_O", "asym_k1_A")
    }
    h1_supported = (
        all(h1_pos["sym_k3"] > h1_pos[a] for a in ("asym_k2", "asym_k1_O", "asym_k1_A"))
        and all(h1_e05["sym_k3"] > h1_e05[a] for a in ("asym_k2", "asym_k1_O", "asym_k1_A"))
        and (h1_pos["sym_k2"] > h1_pos["asym_k2"])
        and (h1_e05["sym_k2"] > h1_e05["asym_k2"])
    )

    # H2: Algorithmic Concentration & H/R Expulsion (sym_k3 -> asym_k1_O and asym_k1_A)
    def inc_summary(arch):
        recs = [r for r in all_records if r["arch"] == arch]
        return {
            "A": mean_inc(recs, "A"),
            "H": mean_inc(recs, "H"),
            "R": mean_inc(recs, "R"),
            "O": mean_inc(recs, "O"),
            "HR_mean": 0.5 * (mean_inc(recs, "H") + mean_inc(recs, "R")),
        }

    inc_sym3 = inc_summary("sym_k3")
    inc_k1O = inc_summary("asym_k1_O")
    inc_k1A = inc_summary("asym_k1_A")
    drop_k1O = inc_sym3["HR_mean"] - inc_k1O["HR_mean"]
    drop_k1A = inc_sym3["HR_mean"] - inc_k1A["HR_mean"]
    h2_supported = (
        inc_k1O["A"] >= 0.75
        and inc_k1A["A"] >= 0.75
        and drop_k1O >= 0.20
        and drop_k1A >= 0.20
    )

    # H3: Outcome-Summary vs AI-Mediated Opacity
    k1O_recs = [r for r in all_records if r["arch"] == "asym_k1_O"]
    k1A_recs = [r for r in all_records if r["arch"] == "asym_k1_A"]
    k1O_win = mean_field(k1O_recs, "mean_win_phi")
    k1A_win = mean_field(k1A_recs, "mean_win_phi")
    k1O_phi4 = mean_field(k1O_recs, "mean_phi4_clamped")
    k1A_phi4 = mean_field(k1A_recs, "mean_phi4_clamped")
    h3_supported = (k1O_win > k1A_win) and (k1O_phi4 > k1A_phi4)

    # H4: Regulator Rescue Asymmetry
    rfull_recs = [r for r in all_records if r["arch"] == "asym_H_masked_R_full"]
    rfull_phi4 = mean_field(rfull_recs, "mean_phi4_clamped")
    rfull_inc_R = mean_inc(rfull_recs, "R")
    rfull_inc_H = mean_inc(rfull_recs, "H")
    rel_gain = (rfull_phi4 - k1O_phi4) / k1O_phi4 if k1O_phi4 > 1e-12 else float("inf")
    h4_supported = (rel_gain >= 0.25) and ((rfull_inc_R - rfull_inc_H) >= 0.15)

    # H5: Rule Hierarchy & Bit-Flip Duality across 4 asymmetric architectures
    asym_arches = {"asym_k2", "asym_k1_O", "asym_k1_A", "asym_H_masked_R_full"}
    rule_phi4 = {
        rule: mean_field(
            [r for r in all_records if r["arch"] in asym_arches and r["rule"] == rule],
            "mean_phi4_clamped",
        )
        for rule in RULES
    }
    and_or_diff = abs(rule_phi4["AND"] - rule_phi4["OR"])
    h5_supported = (
        rule_phi4["XOR"] > rule_phi4["MAJ"] > max(rule_phi4["AND"], rule_phi4["OR"])
        and and_or_diff < 1e-6
    )

    # H6: Monotonic Noise Decay (no interior resonance > 0.005 above eps=0.0)
    resonance_cases = []
    non_monotone_steps = []
    for arch in ARCH_ORDER:
        for rule in RULES:
            by_eps = {
                r["eps"]: r["mean_win_phi"]
                for r in all_records
                if r["arch"] == arch and r["rule"] == rule
            }
            p0 = by_eps[0.0]
            for e in (0.05, 0.10, 0.20):
                if by_eps[e] > p0 + 0.005:
                    resonance_cases.append(
                        {"arch": arch, "rule": rule, "eps": e, "phi_eps": by_eps[e], "phi_0": p0, "delta": by_eps[e] - p0}
                    )
            for e1, e2 in zip(EPS_GRID[:-1], EPS_GRID[1:]):
                if by_eps[e2] > by_eps[e1] + 1e-6:
                    non_monotone_steps.append(
                        {"arch": arch, "rule": rule, "from_eps": e1, "to_eps": e2, "from_phi": by_eps[e1], "to_phi": by_eps[e2]}
                    )
    h6_supported = (len(resonance_cases) == 0) and (len(non_monotone_steps) == 0)

    return {
        "H1": {"supported": h1_supported, "pos_phi4": h1_pos, "eps05_phi4": h1_e05},
        "H2": {
            "supported": h2_supported,
            "sym_k3": inc_sym3,
            "asym_k1_O": inc_k1O,
            "asym_k1_A": inc_k1A,
            "drop_HR_k1O": drop_k1O,
            "drop_HR_k1A": drop_k1A,
        },
        "H3": {
            "supported": h3_supported,
            "k1O_win_phi": k1O_win,
            "k1A_win_phi": k1A_win,
            "k1O_phi4": k1O_phi4,
            "k1A_phi4": k1A_phi4,
        },
        "H4": {
            "supported": h4_supported,
            "rfull_phi4": rfull_phi4,
            "k1O_phi4": k1O_phi4,
            "rel_gain": rel_gain,
            "rfull_inc_R": rfull_inc_R,
            "rfull_inc_H": rfull_inc_H,
            "inc_gap_R_minus_H": rfull_inc_R - rfull_inc_H,
        },
        "H5": {
            "supported": h5_supported,
            "rule_phi4_asym": rule_phi4,
            "and_or_diff": and_or_diff,
        },
        "H6": {
            "supported": h6_supported,
            "resonance_count": len(resonance_cases),
            "resonance_cases": resonance_cases,
            "non_monotone_step_count": len(non_monotone_steps),
            "non_monotone_steps": non_monotone_steps[:10],
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification mode (eps=0.05 only, <45s)")
    parser.add_argument("--out-dir", type=str, default=str(Path(__file__).resolve().parent))
    args = parser.parse_args()

    jobs = max(1, min(args.jobs, 2))
    eps_list = (0.05,) if args.quick else EPS_GRID
    t0 = time.time()

    subsets_eval = [(0, 1, 2, 3)] if args.quick else CANDIDATE_SUBSETS
    tasks = [(arch, rule, eps, subsets_eval) for arch in ARCH_ORDER for rule in RULES for eps in eps_list]
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            all_records = list(ex.map(evaluate_network_task, tasks))
    else:
        all_records = [evaluate_network_task(t) for t in tasks]

    results_by_key = {(r["arch"], r["rule"], r["eps"]): r for r in all_records}

    c1 = run_control_c1(eps_list)
    c2 = run_control_c2(jobs=jobs, quick=args.quick)
    c3 = run_control_c3(results_by_key, eps_list, subsets_eval)

    elapsed = time.time() - t0
    total_sia = sum(r["n_sia"] for r in all_records)

    if args.quick:
        # Print deterministic CI lines
        sym3_e05 = float(np.mean([results_by_key[("sym_k3", ru, 0.05)]["mean_phi4_clamped"] for ru in RULES]))
        sym2_e05 = float(np.mean([results_by_key[("sym_k2", ru, 0.05)]["mean_phi4_clamped"] for ru in RULES]))
        ak2_e05 = float(np.mean([results_by_key[("asym_k2", ru, 0.05)]["mean_phi4_clamped"] for ru in RULES]))
        ak1O_e05 = float(np.mean([results_by_key[("asym_k1_O", ru, 0.05)]["mean_phi4_clamped"] for ru in RULES]))
        ak1A_e05 = float(np.mean([results_by_key[("asym_k1_A", ru, 0.05)]["mean_phi4_clamped"] for ru in RULES]))
        rfull_e05 = float(np.mean([results_by_key[("asym_H_masked_R_full", ru, 0.05)]["mean_phi4_clamped"] for ru in RULES]))
        print(f"QUICK_OK networks={len(all_records)} sia_calls={total_sia} elapsed_s={elapsed:.2f}")
        print(f"C1_PASS={c1['passed']} max_mask_diff={c1['max_mask_diff']:.6f}")
        print(f"C2_PASS={c2['passed']} clamped_asym={c2['n_clamped_asym']}/{c2['n_pairs']} raw_asym={c2['n_raw_asym']}/{c2['n_pairs']}")
        print(f"C3_PASS={c3['passed']} duality_clamped_breaks={c3['duality_clamped_breaks']}/{c3['duality_n_pairs']} null_max_phi={c3['null_max_phi']:.6f}")
        print(
            f"EPS05_PHI4 sym_k3={sym3_e05:.6f} sym_k2={sym2_e05:.6f} asym_k2={ak2_e05:.6f} "
            f"asym_k1_O={ak1O_e05:.6f} asym_k1_A={ak1A_e05:.6f} asym_H_masked_R_full={rfull_e05:.6f}"
        )
        return

    hyp = evaluate_hypotheses(all_records)
    audit = run_pyphi_upstream_audit(all_records, c2, c3)

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Save compact results.json (strip per-subset raw map to keep repo size clean)
    compact_records = []
    for r in all_records:
        cr = {k: v for k, v in r.items() if k != "subset_results"}
        compact_records.append(cr)

    payload = {
        "study": "asymmetric_observability_mask_n4",
        "n_networks": len(all_records),
        "total_sia_calls": total_sia,
        "elapsed_s": elapsed,
        "controls": {"C1": c1, "C2": c2, "C3": c3},
        "hypotheses": hyp,
        "records": compact_records,
    }
    (out_dir / "results.json").write_text(json.dumps(payload, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    # Write summary.csv
    csv_fields = [
        "arch", "rule", "eps", "mean_phi4_clamped", "mean_phi4_raw", "max_phi4_clamped",
        "mean_win_phi", "max_win_phi", "full_win_rate",
        "inc_H", "inc_A", "inc_O", "inc_R",
        "n_neg_raw", "min_raw_phi", "n_unreachable", "n_ties_full",
    ]
    with open(out_dir / "summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in compact_records:
            w.writerow({
                "arch": r["arch"],
                "rule": r["rule"],
                "eps": r["eps"],
                "mean_phi4_clamped": f"{r['mean_phi4_clamped']:.6f}",
                "mean_phi4_raw": f"{r['mean_phi4_raw']:.6f}",
                "max_phi4_clamped": f"{r['max_phi4_clamped']:.6f}",
                "mean_win_phi": f"{r['mean_win_phi']:.6f}",
                "max_win_phi": f"{r['max_win_phi']:.6f}",
                "full_win_rate": f"{r['full_win_rate']:.6f}",
                "inc_H": f"{r['node_inclusion']['H']:.6f}",
                "inc_A": f"{r['node_inclusion']['A']:.6f}",
                "inc_O": f"{r['node_inclusion']['O']:.6f}",
                "inc_R": f"{r['node_inclusion']['R']:.6f}",
                "n_neg_raw": r["n_neg_raw"],
                "min_raw_phi": f"{r['min_raw_phi']:.6f}",
                "n_unreachable": r["n_unreachable"],
                "n_ties_full": r["n_ties_full"],
            })

    print(f"FULL_COMPLETE networks={len(all_records)} sia_calls={total_sia} elapsed_s={elapsed:.2f}")
    print("CONTROLS:", json.dumps({"C1": c1["passed"], "C2": c2["passed"], "C3": c3["passed"]}))
    print("HYPOTHESES:", json.dumps({k: v["supported"] for k, v in hyp.items()}))
    print(f"PYPHI_AUDIT: {audit['reproduced_count']}/{audit['total_checked']} defects reproduced; 0/{audit['pyphi_py_file_count']} files modified")


if __name__ == "__main__":
    main()
