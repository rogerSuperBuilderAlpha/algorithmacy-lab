#!/usr/bin/env python3
"""Exact IIT 4.0 study: Phase-Locked Alternation & Turn-Taking Cycle (n = 4).

Compares phase-locked alternating / inverting dynamics (NOT, XOR, XNOR) against
synchronous lockstep dynamics (COPY, MAJ, AND) on a 4-node coordination ring
H1 -> A -> H2 -> O -> H1 with tunable bidirectional cross-coupling (b),
self-inertia (m), and symmetric channel noise (eps).

Uses exact pyphi.new_big_phi.sia() and pyphi.new_big_phi.phi_structure()
(RELATION_COMPUTATION="ANALYTICAL") with pinned PyPhi b78d0e342.
"""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import itertools
import json
import math
import os
import pickle
import sys
import time
import warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ["PYPHI_WELCOME_OFF"] = "yes"

import numpy as np
import pyphi
from pyphi import exceptions as pyphi_exc
from pyphi import jsonify as pyphi_jsonify
from pyphi import new_big_phi
from pyphi import partition as pyphi_partition

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H1", "A", "H2", "O")
ALL_NODES = (0, 1, 2, 3)
SUBSETS_GE2 = tuple(
    sub
    for k in range(2, 5)
    for sub in itertools.combinations(ALL_NODES, k)
)  # 11 candidate subsets of size >= 2
ALL_STATES = tuple(itertools.product((0, 1), repeat=4))  # 16 states

ALT_RULES = ("NOT", "XOR", "XNOR")
SYNC_RULES = ("COPY", "MAJ", "AND")
ALL_RULES = ALT_RULES + SYNC_RULES

B_VALUES = (0.0, 0.5, 1.0)
M_VALUES = (0.0, 0.25, 0.50)
EPS_VALUES = (0.0, 0.05, 0.15)


def rule_family(rule: str) -> str:
    return "ALT" if rule in ALT_RULES else "SYNC"


def build_ring_tpm(rule: str, b: float, m: float, eps: float) -> np.ndarray:
    """Build exact 16x4 state-by-node TPM in PyPhi little-endian state order."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        # PyPhi little-endian: bit i is node i's state
        x = [(idx >> i) & 1 for i in range(4)]
        for i in range(4):
            u = x[(i - 1) % 4]
            v = x[(i + 1) % 4]
            s = x[i]
            if rule == "NOT":
                f_uni = 1.0 - u
                f_bi = 0.5 * (1.0 - u) + 0.5 * (1.0 - v)
            elif rule == "XOR":
                f_uni = float(u ^ s)
                f_bi = float(u ^ v)
            elif rule == "XNOR":
                f_uni = float(1 - (u ^ s))
                f_bi = float(1 - (u ^ v))
            elif rule == "COPY":
                f_uni = float(u)
                f_bi = 0.5 * u + 0.5 * v
            elif rule == "MAJ":
                f_uni = 0.5 * u + 0.5 * s
                f_bi = 1.0 if (u + v + s) >= 2 else 0.0
            elif rule == "AND":
                f_uni = float(u & s)
                f_bi = float(u & v)
            else:
                raise ValueError(f"Unknown rule: {rule}")

            p_drive = (1.0 - b) * f_uni + b * f_bi
            p_clean = (1.0 - m) * p_drive + m * float(s)
            p_final = (1.0 - 2.0 * eps) * p_clean + eps
            tpm[idx, i] = float(np.clip(p_final, 0.0, 1.0))
    return tpm


def permute_tpm(tpm: np.ndarray, perm: tuple[int, int, int, int]) -> np.ndarray:
    """Relabel nodes so new node j corresponds to old node perm[j]."""
    out = np.zeros_like(tpm)
    for new_idx in range(16):
        new_x = [(new_idx >> j) & 1 for j in range(4)]
        old_x = [0, 0, 0, 0]
        for j, old_i in enumerate(perm):
            old_x[old_i] = new_x[j]
        old_idx = sum(old_x[i] << i for i in range(4))
        for j, old_i in enumerate(perm):
            out[new_idx, j] = tpm[old_idx, old_i]
    return out


def classify_partition(part) -> str:
    """Classify MIP cut topology by sorted part-size tuple."""
    if part is None:
        return "none"
    parts = getattr(part, "parts", None)
    if parts is None:
        return "unknown"
    sizes = tuple(sorted(len(p) for p in parts))
    return "-".join(str(k) for k in sizes)


def _eval_network_task(args: tuple[str, float, float, float]) -> dict:
    """Evaluate one (rule, b, m, eps) network across all 16 states & 11 subsets."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    rule, b, m, eps = args
    tpm = build_ring_tpm(rule, b, m, eps)
    net = pyphi.Network(tpm, node_labels=NODE_LABELS)

    full_clamped = []
    full_raw = []
    full_by_state = {}
    full_unreachable = 0
    subset_unreachable = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    total_sia_calls = 0

    mip_counter = Counter()
    pos_full_states = 0

    win_phis = []
    win_sizes = []
    full_win_states = 0
    node_inclusions = [0, 0, 0, 0]
    reachable_win_states = 0
    tie_states = 0

    for state in ALL_STATES:
        state_key = "".join(str(bit) for bit in state)
        best_phi = -1.0
        best_sub = None
        candidates = []

        for sub_nodes in SUBSETS_GE2:
            total_sia_calls += 1
            try:
                sub = pyphi.Subsystem(net, state, sub_nodes)
                res = new_big_phi.sia(sub)
            except pyphi_exc.StateUnreachableError:
                if len(sub_nodes) == 4:
                    full_unreachable += 1
                else:
                    subset_unreachable += 1
                continue

            raw_phi = float(res.phi)
            if raw_phi < 0.0:
                neg_raw_count += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
            clamped_phi = max(0.0, raw_phi)

            if len(sub_nodes) == 4:
                full_clamped.append(clamped_phi)
                full_raw.append(raw_phi)
                full_by_state[state_key] = clamped_phi
                if clamped_phi > 1e-12:
                    pos_full_states += 1
                    mip_counter[classify_partition(res.partition)] += 1

            candidates.append((clamped_phi, sub_nodes))
            if (
                clamped_phi > best_phi + 1e-12
                or (
                    abs(clamped_phi - best_phi) <= 1e-12
                    and best_sub is not None
                    and (len(sub_nodes) > len(best_sub) or (len(sub_nodes) == len(best_sub) and sub_nodes < best_sub))
                )
            ):
                best_phi = clamped_phi
                best_sub = sub_nodes

        if best_sub is not None:
            reachable_win_states += 1
            win_phis.append(best_phi)
            win_sizes.append(len(best_sub))
            if best_phi > 1e-12:
                tied = [s for p, s in candidates if abs(p - best_phi) <= 1e-12]
                if len(tied) > 1:
                    tie_states += 1
                if len(best_sub) == 4:
                    full_win_states += 1
                for idx in best_sub:
                    node_inclusions[idx] += 1

    mean_full = float(np.mean(full_clamped)) if full_clamped else 0.0
    std_full = float(np.std(full_clamped)) if full_clamped else 0.0
    cv_full = (std_full / mean_full) if mean_full > 1e-12 else 0.0
    mean_win = float(np.mean(win_phis)) if win_phis else 0.0

    alt_states = [full_by_state[k] for k in ("0101", "1010") if k in full_by_state]
    hom_states = [full_by_state[k] for k in ("0000", "1111") if k in full_by_state]

    pos_win_states = sum(1 for p in win_phis if p > 1e-12)
    denom = pos_win_states if pos_win_states > 0 else 1

    return {
        "rule": rule,
        "family": rule_family(rule),
        "b": b,
        "m": m,
        "eps": eps,
        "reachable_full_states": len(full_clamped),
        "full_unreachable": full_unreachable,
        "subset_unreachable": subset_unreachable,
        "total_sia_calls": total_sia_calls,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "mean_phi4": mean_full,
        "std_phi4": std_full,
        "cv_phi4": cv_full,
        "min_phi4": float(np.min(full_clamped)) if full_clamped else 0.0,
        "max_phi4": float(np.max(full_clamped)) if full_clamped else 0.0,
        "mean_raw_phi4": float(np.mean(full_raw)) if full_raw else 0.0,
        "mean_phi4_alt_states": float(np.mean(alt_states)) if alt_states else 0.0,
        "mean_phi4_hom_states": float(np.mean(hom_states)) if hom_states else 0.0,
        "pos_full_states": pos_full_states,
        "mip_counts": dict(mip_counter),
        "mean_win_phi": mean_win,
        "mean_win_size": float(np.mean(win_sizes)) if win_sizes else 0.0,
        "pos_win_states": pos_win_states,
        "full_win_states": full_win_states,
        "tie_states": tie_states,
        "incl_H1": node_inclusions[0] / denom if pos_win_states > 0 else 0.0,
        "incl_A": node_inclusions[1] / denom if pos_win_states > 0 else 0.0,
        "incl_H2": node_inclusions[2] / denom if pos_win_states > 0 else 0.0,
        "incl_O": node_inclusions[3] / denom if pos_win_states > 0 else 0.0,
        "incl_human": (node_inclusions[0] + node_inclusions[2]) / (2.0 * denom) if pos_win_states > 0 else 0.0,
        "incl_ai_out": (node_inclusions[1] + node_inclusions[3]) / (2.0 * denom) if pos_win_states > 0 else 0.0,
    }


def _eval_phi_structure_task(args: tuple[str, float, float, float]) -> dict:
    """Evaluate exact IIT 4.0 phi_structure() (ANALYTICAL relations) across 16 states."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    rule, b, m, eps = args
    tpm = build_ring_tpm(rule, b, m, eps)
    net = pyphi.Network(tpm, node_labels=NODE_LABELS)

    d_counts = []
    r_counts = []
    sum_phi_d = []
    sum_phi_r = []
    big_phis = []
    phi_s_list = []
    unreachable = 0
    errors = []

    for state in ALL_STATES:
        try:
            sub = pyphi.Subsystem(net, state, ALL_NODES)
            s = new_big_phi.sia(sub)
            ps = new_big_phi.phi_structure(
                sub,
                sia=s,
                relations_kwargs={"relation_computation": "ANALYTICAL"},
            )
            phi_s_list.append(max(0.0, float(s.phi)))
            d_counts.append(len(ps.distinctions))
            r_counts.append(len(ps.relations))
            sum_phi_d.append(float(ps.sum_phi_distinctions))
            sum_phi_r.append(float(ps.sum_phi_relations))
            big_phis.append(float(ps.big_phi))
        except pyphi_exc.StateUnreachableError:
            unreachable += 1
        except Exception as exc:
            errors.append(f"{state}: {type(exc).__name__}: {exc}")

    return {
        "rule": rule,
        "family": rule_family(rule),
        "b": b,
        "m": m,
        "eps": eps,
        "evaluated_states": len(d_counts),
        "unreachable_states": unreachable,
        "mean_phi_s": float(np.mean(phi_s_list)) if phi_s_list else 0.0,
        "mean_D": float(np.mean(d_counts)) if d_counts else 0.0,
        "std_D": float(np.std(d_counts)) if d_counts else 0.0,
        "max_D": int(np.max(d_counts)) if d_counts else 0,
        "mean_R": float(np.mean(r_counts)) if r_counts else 0.0,
        "std_R": float(np.std(r_counts)) if r_counts else 0.0,
        "max_R": int(np.max(r_counts)) if r_counts else 0,
        "mean_sum_phi_d": float(np.mean(sum_phi_d)) if sum_phi_d else 0.0,
        "mean_sum_phi_r": float(np.mean(sum_phi_r)) if sum_phi_r else 0.0,
        "mean_big_phi": float(np.mean(big_phis)) if big_phis else 0.0,
        "errors": errors,
    }


def hash_pyphi_tree() -> dict[str, str]:
    pyphi_root = Path(pyphi.__file__).resolve().parent
    digests = {}
    for p in sorted(pyphi_root.rglob("*.py")):
        rel = str(p.relative_to(pyphi_root))
        digests[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return digests


def run_controls(quick: bool = False) -> dict:
    """Run Controls C1 (disconnected baselines) and C2 (node-relabeling invariance)."""
    # C1: independent noise (P=0.5) and disconnected self-copy (eps=0.05)
    tpm_indep = np.full((16, 4), 0.5, dtype=float)
    tpm_self = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        for i in range(4):
            s = (idx >> i) & 1
            tpm_self[idx, i] = (1.0 - 0.10) * s + 0.05

    c1_max_indep = 0.0
    c1_max_self = 0.0
    net_indep = pyphi.Network(tpm_indep, node_labels=NODE_LABELS)
    net_self = pyphi.Network(tpm_self, node_labels=NODE_LABELS)
    for state in ALL_STATES:
        r1 = new_big_phi.sia(pyphi.Subsystem(net_indep, state, ALL_NODES))
        r2 = new_big_phi.sia(pyphi.Subsystem(net_self, state, ALL_NODES))
        c1_max_indep = max(c1_max_indep, max(0.0, float(r1.phi)))
        c1_max_self = max(c1_max_self, max(0.0, float(r2.phi)))
    c1_pass = (c1_max_indep < 1e-12) and (c1_max_self < 1e-12)

    # C2: cyclic rotation (1,2,3,0) and reversal (3,2,1,0)
    rot_perm = (1, 2, 3, 0)
    rev_perm = (3, 2, 1, 0)
    c2_rules = ALL_RULES if not quick else ("NOT", "XOR", "COPY", "MAJ")
    c2_bs = (0.0, 1.0) if not quick else (0.0,)
    c2_pairs = 0
    c2_clamped_asym = 0
    c2_max_clamped_diff = 0.0
    c2_raw_asym = 0
    c2_max_raw_diff = 0.0

    for rule in c2_rules:
        for b in c2_bs:
            tpm0 = build_ring_tpm(rule, b, 0.25, 0.05)
            net0 = pyphi.Network(tpm0, node_labels=NODE_LABELS)
            for perm in (rot_perm, rev_perm):
                tpm_p = permute_tpm(tpm0, perm)
                net_p = pyphi.Network(tpm_p, node_labels=NODE_LABELS)
                for state in ALL_STATES:
                    c2_pairs += 1
                    p_state = tuple(state[old_i] for old_i in perm)
                    r0 = new_big_phi.sia(pyphi.Subsystem(net0, state, ALL_NODES))
                    rp = new_big_phi.sia(pyphi.Subsystem(net_p, p_state, ALL_NODES))
                    raw_diff = abs(float(r0.phi) - float(rp.phi))
                    clamped_diff = abs(max(0.0, float(r0.phi)) - max(0.0, float(rp.phi)))
                    if clamped_diff > c2_max_clamped_diff:
                        c2_max_clamped_diff = clamped_diff
                    if clamped_diff > 1e-9:
                        c2_clamped_asym += 1
                    if raw_diff > c2_max_raw_diff:
                        c2_max_raw_diff = raw_diff
                    if raw_diff > 1e-9:
                        c2_raw_asym += 1

    c2_pass = c2_clamped_asym == 0

    return {
        "C1": {
            "pass": c1_pass,
            "max_phi4_indep": c1_max_indep,
            "max_phi4_self_copy": c1_max_self,
        },
        "C2": {
            "pass": c2_pass,
            "paired_checks": c2_pairs,
            "clamped_asymmetries": c2_clamped_asym,
            "max_clamped_diff": c2_max_clamped_diff,
            "raw_asymmetries": c2_raw_asym,
            "max_raw_diff": c2_max_raw_diff,
        },
    }


def run_pyphi_defect_audit(network_rows: list[dict], c2_info: dict) -> dict:
    """Reproduce and log exact PyPhi 4.0 upstream defects (read-only)."""
    defects = {}

    # D1: Bijective-subset StateUnreachableError on exact permutation TPMs (NOT & COPY at b=0, m=0, eps=0)
    d1_details = {}
    for rule in ("NOT", "COPY"):
        tpm = build_ring_tpm(rule, 0.0, 0.0, 0.0)
        # Verify full 16x16 state-by-state TPM is an exact permutation matrix
        sbs = np.zeros((16, 16), dtype=float)
        for idx in range(16):
            nxt = sum(int(round(tpm[idx, i])) << i for i in range(4))
            sbs[idx, nxt] = 1.0
        is_bijection = bool(np.all(sbs.sum(axis=0) == 1.0) and np.all(sbs.sum(axis=1) == 1.0))
        row = next(r for r in network_rows if r["rule"] == rule and r["b"] == 0.0 and r["m"] == 0.0 and r["eps"] == 0.0)
        d1_details[rule] = {
            "is_exact_permutation_matrix": is_bijection,
            "full_unreachable": row["full_unreachable"],
            "subset_unreachable": row["subset_unreachable"],
            "subset_calls": 16 * 10,
        }
    defects["D1_bijective_subset_unreachable"] = {
        "reproduced": any(v["subset_unreachable"] > 0 for v in d1_details.values()),
        "location": "pyphi/validate.py:121-132; pyphi/subsystem.py:110-111",
        "details": d1_details,
    }

    # D2: Negative raw sia.phi
    total_neg = sum(r["neg_raw_count"] for r in network_rows)
    total_calls = sum(r["total_sia_calls"] for r in network_rows)
    min_raw = min((r["min_raw_phi"] for r in network_rows), default=0.0)
    defects["D2_negative_raw_sia_phi"] = {
        "reproduced": total_neg > 0,
        "location": "pyphi/new_big_phi/__init__.py:310-370",
        "negative_count": total_neg,
        "total_sia_calls": total_calls,
        "min_raw_phi": min_raw,
    }

    # D3: Raw signed sia.phi relabeling asymmetries (from C2)
    defects["D3_raw_relabeling_asymmetry"] = {
        "reproduced": c2_info["raw_asymmetries"] > 0,
        "location": "pyphi/new_big_phi/__init__.py:310-370; pyphi/partition.py",
        "raw_asymmetries": c2_info["raw_asymmetries"],
        "paired_checks": c2_info["paired_checks"],
        "max_raw_diff": c2_info["max_raw_diff"],
        "clamped_asymmetries": c2_info["clamped_asymmetries"],
    }

    # D4: _cut_matrices(4, symmetric=True) asymmetry
    mats = list(pyphi_partition._cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for mat in mats if not np.array_equal(mat, mat.T))
    defects["D4_cut_matrices_symmetric_flag"] = {
        "reproduced": asym_mats > 0,
        "location": "pyphi/partition.py:721-745",
        "asymmetric_count": asym_mats,
        "total_matrices": len(mats),
    }

    # D5: StateUnreachableError pickle message doubling
    err = pyphi_exc.StateUnreachableError((0, 1, 0, 1))
    unpickled = pickle.loads(pickle.dumps(err))
    doubled = str(unpickled) != str(err)
    defects["D5_state_unreachable_pickle_doubling"] = {
        "reproduced": doubled,
        "location": "pyphi/exceptions.py:13-19",
        "original_str": str(err),
        "unpickled_str": str(unpickled),
    }

    # D6: VALIDATE_SUBSYSTEM_STATES = False bypassed by _backward_tpm
    d6_bypassed = False
    d6_exc_msg = ""
    prev_val = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        tpm_not = build_ring_tpm("NOT", 0.0, 0.0, 0.0)
        net_not = pyphi.Network(tpm_not, node_labels=NODE_LABELS)
        # Try subset (0, 1) on state (0, 0, 0, 0) where subset state is unreachable
        for st in ALL_STATES:
            try:
                pyphi.Subsystem(net_not, st, (0, 1))
            except pyphi_exc.StateUnreachableError as e:
                d6_bypassed = True
                d6_exc_msg = str(e)
                break
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = prev_val
    defects["D6_validate_flag_bypassed_by_backward_tpm"] = {
        "reproduced": d6_bypassed,
        "location": "pyphi/subsystem.py:110-113; pyphi/tpm.py:699",
        "error_message": d6_exc_msg,
    }

    # D7: NullSystemIrreducibilityAnalysis.to_json() KeyError, deepcopy(Subsystem), graphillion CONCRETE
    d7 = {}
    # 7a: NullSystemIrreducibilityAnalysis.to_json()
    try:
        null_sia = new_big_phi.NullSystemIrreducibilityAnalysis()
        null_sia.to_json()
        d7["null_sia_to_json_error"] = None
    except Exception as e:
        d7["null_sia_to_json_error"] = f"{type(e).__name__}: {e}"

    # 7b: copy.deepcopy(Subsystem) stripping ExplicitTPM
    try:
        tpm_not = build_ring_tpm("NOT", 0.0, 0.0, 0.05)
        net_not = pyphi.Network(tpm_not, node_labels=NODE_LABELS)
        sub0 = pyphi.Subsystem(net_not, (0, 1, 0, 1), ALL_NODES)
        sub_copy = copy.deepcopy(sub0)
        new_big_phi.sia(sub_copy)
        d7["deepcopy_subsystem_error"] = None
    except Exception as e:
        d7["deepcopy_subsystem_error"] = f"{type(e).__name__}: {e}"

    # 7c: Default CONCRETE relation_computation fails on graphillion stub, ANALYTICAL succeeds
    try:
        tpm_not = build_ring_tpm("NOT", 0.0, 0.0, 0.05)
        net_not = pyphi.Network(tpm_not, node_labels=NODE_LABELS)
        sub0 = pyphi.Subsystem(net_not, (0, 1, 0, 1), ALL_NODES)
        s0 = new_big_phi.sia(sub0)
        new_big_phi.phi_structure(sub0, sia=s0)
        d7["concrete_relations_error"] = None
    except Exception as e:
        d7["concrete_relations_error"] = f"{type(e).__name__}: {e}"

    # 7d: jsonify.dumps(sia) warnings
    with warnings.catch_warnings(record=True) as wlist:
        warnings.simplefilter("always")
        try:
            tpm_not = build_ring_tpm("NOT", 0.0, 0.0, 0.05)
            net_not = pyphi.Network(tpm_not, node_labels=NODE_LABELS)
            sub0 = pyphi.Subsystem(net_not, (0, 1, 0, 1), ALL_NODES)
            s0 = new_big_phi.sia(sub0)
            _ = pyphi_jsonify.dumps(s0)
            d7["jsonify_sia_warnings"] = [str(w.message) for w in wlist]
        except Exception as e:
            d7["jsonify_sia_warnings"] = [f"EXCEPTION {type(e).__name__}: {e}"]

    defects["D7_serialization_deepcopy_and_relations"] = {
        "reproduced": any(
            [
                d7["null_sia_to_json_error"] is not None,
                d7["deepcopy_subsystem_error"] is not None,
                d7["concrete_relations_error"] is not None,
            ]
        ),
        "location": "pyphi/new_big_phi/__init__.py:159-168; pyphi/relations.py:232,359,385; pyphi/tpm.py",
        "details": d7,
    }

    # D8: Dead-code GENERAL partition filter in new_big_phi/__init__.py:352
    import inspect
    src_lines, start_line = inspect.getsourcelines(new_big_phi.sia)
    has_general_dead = any('if partitions == "GENERAL":' in ln for ln in src_lines)
    defects["D8_dead_code_general_partitions"] = {
        "reproduced": has_general_dead,
        "location": "pyphi/new_big_phi/__init__.py:352",
    }

    # D9: State-value relabeling (gauge-symmetry) violation in clamped sia.phi
    # On n=4 ring, NOT and COPY at (b=0, m=0.5, eps=0.05) are exact gauge conjugates
    # under g(x) = (x0, 1-x1, x2, 1-x3) (max TPM error <= 1.11e-16), yet PyPhi returns
    # different clamped Phi_4 values due to tie-breaking in system_intrinsic_information().
    tpm_not_50 = build_ring_tpm("NOT", 0.0, 0.5, 0.05)
    tpm_copy_50 = build_ring_tpm("COPY", 0.0, 0.5, 0.05)
    net_not_50 = pyphi.Network(tpm_not_50, node_labels=NODE_LABELS)
    net_copy_50 = pyphi.Network(tpm_copy_50, node_labels=NODE_LABELS)
    gauge_clamped_diffs = []
    for st in ALL_STATES:
        gst = (st[0], 1 - st[1], st[2], 1 - st[3])
        p_n = max(0.0, float(new_big_phi.sia(pyphi.Subsystem(net_not_50, st, ALL_NODES)).phi))
        p_c = max(0.0, float(new_big_phi.sia(pyphi.Subsystem(net_copy_50, gst, ALL_NODES)).phi))
        gauge_clamped_diffs.append(abs(p_n - p_c))
    d9_violated = sum(1 for d in gauge_clamped_diffs if d > 1e-9)
    defects["D9_state_value_gauge_symmetry_violation"] = {
        "reproduced": d9_violated > 0,
        "location": "pyphi/new_big_phi/__init__.py:370",
        "violated_states": d9_violated,
        "total_states": 16,
        "max_clamped_diff": max(gauge_clamped_diffs),
        "example_not_0000_clamped": max(0.0, float(new_big_phi.sia(pyphi.Subsystem(net_not_50, (0, 0, 0, 0), ALL_NODES)).phi)),
        "example_copy_0101_clamped": max(0.0, float(new_big_phi.sia(pyphi.Subsystem(net_copy_50, (0, 1, 0, 1), ALL_NODES)).phi)),
    }

    # Verify unused graphillion.py stub disclosure
    graphillion_path = Path("/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py")
    graphillion_info = {
        "exists": graphillion_path.exists(),
        "path": str(graphillion_path),
        "size_bytes": graphillion_path.stat().st_size if graphillion_path.exists() else 0,
        "sha256": hashlib.sha256(graphillion_path.read_bytes()).hexdigest() if graphillion_path.exists() else None,
    }

    return {
        "defects": defects,
        "reproduced_count": sum(1 for d in defects.values() if d["reproduced"]),
        "total_checked": len(defects),
        "graphillion_stub": graphillion_info,
    }


def evaluate_hypotheses(network_rows: list[dict], ps_rows: list[dict]) -> dict:
    """Score pre-registered hypotheses H1-H6 from exact numerical outputs."""
    alt_rows = [r for r in network_rows if r["family"] == "ALT"]
    sync_rows = [r for r in network_rows if r["family"] == "SYNC"]

    # H1: ALT grand-mean Phi_4 / SYNC grand-mean Phi_4 >= 1.25
    alt_mean_phi4 = float(np.mean([r["mean_phi4"] for r in alt_rows]))
    sync_mean_phi4 = float(np.mean([r["mean_phi4"] for r in sync_rows]))
    h1_ratio = alt_mean_phi4 / sync_mean_phi4 if sync_mean_phi4 > 0 else float("inf")
    h1_supported = h1_ratio >= 1.25

    # H2: Zero-inertia duality at b=0, m=0 across eps; inertia divergence >= 10% at b=0, eps=0.05, m in {0.25, 0.50}
    def get_row(rule, b, m, eps):
        return next(r for r in network_rows if r["rule"] == rule and r["b"] == b and r["m"] == m and r["eps"] == eps)

    duality_diffs = {}
    for eps in EPS_VALUES:
        p_not = get_row("NOT", 0.0, 0.0, eps)["mean_phi4"]
        p_copy = get_row("COPY", 0.0, 0.0, eps)["mean_phi4"]
        duality_diffs[str(eps)] = {
            "NOT": p_not,
            "COPY": p_copy,
            "abs_diff": abs(p_not - p_copy),
        }
    duality_holds = all(v["abs_diff"] < 1e-9 for v in duality_diffs.values())

    inertia_divs = {}
    for m in (0.25, 0.50):
        p_not = get_row("NOT", 0.0, m, 0.05)["mean_phi4"]
        p_copy = get_row("COPY", 0.0, m, 0.05)["mean_phi4"]
        denom = max(p_not, p_copy)
        rel_diff = abs(p_not - p_copy) / denom if denom > 0 else 0.0
        inertia_divs[str(m)] = {
            "NOT": p_not,
            "COPY": p_copy,
            "rel_diff": rel_diff,
        }
    inertia_breaks = all(v["rel_diff"] >= 0.10 for v in inertia_divs.values())
    h2_supported = duality_holds and inertia_breaks

    # H3: Lower CV in ALT than SYNC at eps=0.05 AND NOT (b=0, m=0.25, eps=0.05) alt states > hom states
    alt_cv_005 = float(np.mean([r["cv_phi4"] for r in alt_rows if r["eps"] == 0.05]))
    sync_cv_005 = float(np.mean([r["cv_phi4"] for r in sync_rows if r["eps"] == 0.05]))
    not_m025 = get_row("NOT", 0.0, 0.25, 0.05)
    h3_part1 = alt_cv_005 < sync_cv_005
    h3_part2 = not_m025["mean_phi4_alt_states"] > not_m025["mean_phi4_hom_states"]
    h3_supported = h3_part1 and h3_part2

    # H4: Richer Phi-structure on primary eps=0.05 slice (mean |D| ALT > SYNC AND mean |R| ALT > SYNC)
    ps_005 = [r for r in ps_rows if r["eps"] == 0.05]
    ps_alt = [r for r in ps_005 if r["family"] == "ALT"]
    ps_sync = [r for r in ps_005 if r["family"] == "SYNC"]
    mean_d_alt = float(np.mean([r["mean_D"] for r in ps_alt]))
    mean_d_sync = float(np.mean([r["mean_D"] for r in ps_sync]))
    mean_r_alt = float(np.mean([r["mean_R"] for r in ps_alt]))
    mean_r_sync = float(np.mean([r["mean_R"] for r in ps_sync]))
    h4_supported = (mean_d_alt > mean_d_sync) and (mean_r_alt > mean_r_sync)

    # H5: Bidirectional cross-coupling b=0 -> b=1 at m=0, eps=0.05 increases XOR, XNOR, MAJ and decreases NOT, COPY
    h5_deltas = {}
    for rule in ALL_RULES:
        p0 = get_row(rule, 0.0, 0.0, 0.05)["mean_phi4"]
        p1 = get_row(rule, 1.0, 0.0, 0.05)["mean_phi4"]
        h5_deltas[rule] = {"b0": p0, "b1": p1, "delta": p1 - p0}
    h5_inc = all(h5_deltas[r]["delta"] > 1e-9 for r in ("XOR", "XNOR", "MAJ"))
    h5_dec = all(h5_deltas[r]["delta"] < -1e-9 for r in ("NOT", "COPY"))
    h5_supported = h5_inc and h5_dec

    # H6: Balanced 2-2 MIP share strictly larger in ALT than SYNC AND human vs AI/out inclusion within +-5pp across all 6 rules
    def mip_totals(rows):
        c = Counter()
        for r in rows:
            for k, v in r["mip_counts"].items():
                c[k] += v
        total = sum(c.values())
        return c, total

    alt_mips, alt_mip_tot = mip_totals(alt_rows)
    sync_mips, sync_mip_tot = mip_totals(sync_rows)
    alt_22_share = alt_mips.get("2-2", 0) / alt_mip_tot if alt_mip_tot > 0 else 0.0
    sync_22_share = sync_mips.get("2-2", 0) / sync_mip_tot if sync_mip_tot > 0 else 0.0
    alt_13_share = alt_mips.get("1-3", 0) / alt_mip_tot if alt_mip_tot > 0 else 0.0
    sync_13_share = sync_mips.get("1-3", 0) / sync_mip_tot if sync_mip_tot > 0 else 0.0

    incl_by_rule = {}
    max_incl_gap_pp = 0.0
    for rule in ALL_RULES:
        r_rows = [r for r in network_rows if r["rule"] == rule and r["pos_win_states"] > 0]
        h_mean = float(np.mean([r["incl_human"] for r in r_rows])) if r_rows else 0.0
        a_mean = float(np.mean([r["incl_ai_out"] for r in r_rows])) if r_rows else 0.0
        gap_pp = abs(h_mean - a_mean) * 100.0
        max_incl_gap_pp = max(max_incl_gap_pp, gap_pp)
        incl_by_rule[rule] = {"human": h_mean, "ai_out": a_mean, "gap_pp": gap_pp}

    h6_supported = (alt_22_share > sync_22_share) and (max_incl_gap_pp <= 5.0)

    return {
        "H1": {
            "supported": h1_supported,
            "alt_mean_phi4": alt_mean_phi4,
            "sync_mean_phi4": sync_mean_phi4,
            "ratio": h1_ratio,
        },
        "H2": {
            "supported": h2_supported,
            "duality_holds": duality_holds,
            "inertia_breaks": inertia_breaks,
            "duality_diffs": duality_diffs,
            "inertia_divs": inertia_divs,
        },
        "H3": {
            "supported": h3_supported,
            "alt_cv_eps005": alt_cv_005,
            "sync_cv_eps005": sync_cv_005,
            "cv_part_holds": h3_part1,
            "not_m025_alt_states_phi4": not_m025["mean_phi4_alt_states"],
            "not_m025_hom_states_phi4": not_m025["mean_phi4_hom_states"],
            "state_peak_holds": h3_part2,
        },
        "H4": {
            "supported": h4_supported,
            "mean_D_alt": mean_d_alt,
            "mean_D_sync": mean_d_sync,
            "mean_R_alt": mean_r_alt,
            "mean_R_sync": mean_r_sync,
        },
        "H5": {
            "supported": h5_supported,
            "deltas": h5_deltas,
            "parity_consensus_increased": h5_inc,
            "ring_1input_decreased": h5_dec,
        },
        "H6": {
            "supported": h6_supported,
            "alt_22_share": alt_22_share,
            "sync_22_share": sync_22_share,
            "alt_13_share": alt_13_share,
            "sync_13_share": sync_13_share,
            "alt_mip_counts": dict(alt_mips),
            "sync_mip_counts": dict(sync_mips),
            "max_incl_gap_pp": max_incl_gap_pp,
            "incl_by_rule": incl_by_rule,
        },
    }


def run_quick() -> None:
    """Fast deterministic CI reproduction check (< 45 s)."""
    t0 = time.perf_counter()

    def full_state_stats(rule: str, b: float, m: float, eps: float) -> tuple[float, float, float]:
        tpm = build_ring_tpm(rule, b, m, eps)
        net = pyphi.Network(tpm, node_labels=NODE_LABELS)
        vals = {}
        for st in ALL_STATES:
            res = new_big_phi.sia(pyphi.Subsystem(net, st, ALL_NODES))
            vals["".join(str(bit) for bit in st)] = max(0.0, float(res.phi))
        mean_v = float(np.mean(list(vals.values())))
        alt_v = float(np.mean([vals["0101"], vals["1010"]]))
        hom_v = float(np.mean([vals["0000"], vals["1111"]]))
        return mean_v, alt_v, hom_v

    anchors = [
        ("NOT", 0.0, 0.0, 0.05),
        ("COPY", 0.0, 0.0, 0.05),
        ("NOT", 0.0, 0.25, 0.05),
        ("COPY", 0.0, 0.25, 0.05),
        ("XOR", 0.0, 0.0, 0.05),
        ("XOR", 1.0, 0.0, 0.05),
        ("MAJ", 1.0, 0.0, 0.05),
        ("AND", 1.0, 0.0, 0.05),
    ]
    for rule, b, m, eps in anchors:
        mv, av, hv = full_state_stats(rule, b, m, eps)
        print(f"ANCHOR {rule} b={b} m={m} eps={eps}: phi4={mv:.6f} alt={av:.6f} hom={hv:.6f}")

    # Exact phi_structure anchor (ANALYTICAL relations): NOT vs MAJ at b=0.5, m=0.0, eps=0.05, state=0101
    for rule, b_val in (("NOT", 0.0), ("MAJ", 0.5)):
        tpm = build_ring_tpm(rule, b_val, 0.0, 0.05)
        net = pyphi.Network(tpm, node_labels=NODE_LABELS)
        sub = pyphi.Subsystem(net, (0, 1, 0, 1), ALL_NODES)
        s = new_big_phi.sia(sub)
        ps = new_big_phi.phi_structure(sub, sia=s, relations_kwargs={"relation_computation": "ANALYTICAL"})
        print(
            f"PHISTRUCT {rule} b={b_val} m=0.0 state=0101: "
            f"phi_s={max(0.0, float(s.phi)):.6f} D={len(ps.distinctions)} R={len(ps.relations)} "
            f"big_phi={float(ps.big_phi):.6f}"
        )

    # D9 gauge-symmetry violation reproducer: NOT (0,0,0,0) vs COPY (0,1,0,1) at b=0, m=0.5, eps=0.05
    n_not = pyphi.Network(build_ring_tpm("NOT", 0.0, 0.5, 0.05), node_labels=NODE_LABELS)
    n_copy = pyphi.Network(build_ring_tpm("COPY", 0.0, 0.5, 0.05), node_labels=NODE_LABELS)
    p_not = max(0.0, float(new_big_phi.sia(pyphi.Subsystem(n_not, (0, 0, 0, 0), ALL_NODES)).phi))
    p_copy = max(0.0, float(new_big_phi.sia(pyphi.Subsystem(n_copy, (0, 1, 0, 1), ALL_NODES)).phi))
    print(f"D9 GAUGE: NOT(0000)={p_not:.6f} vs COPY(0101)={p_copy:.6f} diff={abs(p_not - p_copy):.6f}")

    # C1 baseline check
    tpm_indep = np.full((16, 4), 0.5, dtype=float)
    net_indep = pyphi.Network(tpm_indep, node_labels=NODE_LABELS)
    c1_val = max(0.0, float(new_big_phi.sia(pyphi.Subsystem(net_indep, (0, 1, 0, 1), ALL_NODES)).phi))
    print(f"C1 CHECK: indep_phi4={c1_val:.6f} PASS={c1_val < 1e-12}")

    elapsed = time.perf_counter() - t0
    print(f"QUICK OK ({elapsed:.2f}s)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Coupled Oscillator Alternation (n=4) exact IIT 4.0 study")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI reproduction check (< 45s)")
    args = parser.parse_args()

    if args.quick:
        run_quick()
        return

    jobs = max(1, min(2, args.jobs))
    t0 = time.perf_counter()
    study_dir = Path(__file__).resolve().parent
    results_dir = study_dir / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    pre_hashes = hash_pyphi_tree()

    # 1. Full 162-network sia() grid (all 16 states, all 11 subsets >= 2)
    net_tasks = [
        (rule, b, m, eps)
        for rule in ALL_RULES
        for b in B_VALUES
        for m in M_VALUES
        for eps in EPS_VALUES
    ]
    print(f"Running {len(net_tasks)} networks (sia across 16 states x 11 subsets) with jobs={jobs}...", flush=True)
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        network_rows = list(ex.map(_eval_network_task, net_tasks))
    t1 = time.perf_counter()
    print(f"Finished 162-network sia grid in {t1 - t0:.2f}s.", flush=True)

    # 2. Exact phi_structure() slice (36 primary eps=0.05 + 12 deterministic eps=0.0 = 48 networks)
    ps_tasks = [
        (rule, b, m, 0.05)
        for rule in ALL_RULES
        for b in B_VALUES
        for m in (0.0, 0.25)
    ] + [
        (rule, b, 0.0, 0.0)
        for rule in ALL_RULES
        for b in (0.0, 1.0)
    ]
    print(f"Running {len(ps_tasks)} networks x 16 states = {len(ps_tasks)*16} exact phi_structure() calls...", flush=True)
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        ps_rows = list(ex.map(_eval_phi_structure_task, ps_tasks))
    t2 = time.perf_counter()
    print(f"Finished phi_structure slice in {t2 - t1:.2f}s.", flush=True)

    # 3. Controls C1 & C2
    controls = run_controls(quick=False)

    # 4. PyPhi defect audit
    audit = run_pyphi_defect_audit(network_rows, controls["C2"])

    # 5. Control C3: PyPhi integrity
    post_hashes = hash_pyphi_tree()
    modified_files = [k for k in set(pre_hashes) | set(post_hashes) if pre_hashes.get(k) != post_hashes.get(k)]
    controls["C3"] = {
        "pass": len(modified_files) == 0,
        "pyphi_file_count": len(pre_hashes),
        "modified_files": modified_files,
    }

    # 6. Evaluate H1-H6
    hypotheses = evaluate_hypotheses(network_rows, ps_rows)

    # Per-rule summary
    rule_summary = {}
    for rule in ALL_RULES:
        rr = [r for r in network_rows if r["rule"] == rule]
        pr = [r for r in ps_rows if r["rule"] == rule and r["eps"] == 0.05]
        rule_summary[rule] = {
            "family": rule_family(rule),
            "mean_phi4": float(np.mean([r["mean_phi4"] for r in rr])),
            "mean_win_phi": float(np.mean([r["mean_win_phi"] for r in rr])),
            "mean_cv_eps005": float(np.mean([r["cv_phi4"] for r in rr if r["eps"] == 0.05])),
            "full_win_rate": float(sum(r["full_win_states"] for r in rr)) / max(1, sum(r["pos_win_states"] for r in rr)),
            "mean_D_eps005": float(np.mean([r["mean_D"] for r in pr])),
            "mean_R_eps005": float(np.mean([r["mean_R"] for r in pr])),
            "mean_big_phi_eps005": float(np.mean([r["mean_big_phi"] for r in pr])),
        }

    total_time = time.perf_counter() - t0
    summary = {
        "study": "coupled_oscillator_alternation_n4",
        "n_nodes": 4,
        "node_labels": list(NODE_LABELS),
        "networks_evaluated": len(network_rows),
        "total_sia_calls": sum(r["total_sia_calls"] for r in network_rows),
        "phi_structure_networks": len(ps_rows),
        "phi_structure_states_evaluated": sum(r["evaluated_states"] for r in ps_rows),
        "elapsed_seconds": total_time,
        "controls": controls,
        "hypotheses": hypotheses,
        "rule_summary": rule_summary,
        "pyphi_audit_summary": {
            "reproduced_count": audit["reproduced_count"],
            "total_checked": audit["total_checked"],
        },
    }

    # Write JSON and CSV outputs
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (results_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    net_fieldnames = [
        "rule", "family", "b", "m", "eps",
        "reachable_full_states", "full_unreachable", "subset_unreachable", "total_sia_calls",
        "neg_raw_count", "min_raw_phi", "mean_phi4", "std_phi4", "cv_phi4",
        "min_phi4", "max_phi4", "mean_raw_phi4",
        "mean_phi4_alt_states", "mean_phi4_hom_states",
        "pos_full_states", "mip_counts",
        "mean_win_phi", "mean_win_size", "pos_win_states", "full_win_states", "tie_states",
        "incl_H1", "incl_A", "incl_H2", "incl_O", "incl_human", "incl_ai_out",
    ]
    with (results_dir / "networks.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=net_fieldnames)
        w.writeheader()
        for r in network_rows:
            row_out = dict(r)
            row_out["mip_counts"] = json.dumps(r["mip_counts"], sort_keys=True)
            w.writerow(row_out)

    ps_fieldnames = [
        "rule", "family", "b", "m", "eps",
        "evaluated_states", "unreachable_states",
        "mean_phi_s", "mean_D", "std_D", "max_D",
        "mean_R", "std_R", "max_R",
        "mean_sum_phi_d", "mean_sum_phi_r", "mean_big_phi", "errors",
    ]
    with (results_dir / "phi_structure.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ps_fieldnames)
        w.writeheader()
        for r in ps_rows:
            row_out = dict(r)
            row_out["errors"] = json.dumps(r["errors"])
            w.writerow(row_out)

    print(f"COMPLETE in {total_time:.2f}s")
    print("CONTROLS:", json.dumps({k: v["pass"] for k, v in controls.items()}))
    print("HYPOTHESES:", json.dumps({k: v["supported"] for k, v in hypotheses.items()}))
    print("AUDIT:", f"{audit['reproduced_count']}/{audit['total_checked']} reproduced")


if __name__ == "__main__":
    main()
