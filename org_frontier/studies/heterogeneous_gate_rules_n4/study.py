#!/usr/bin/env python3
"""Heterogeneous Node Logic Rules in Algorithmic Organizations (n = 4).

Tests all 3^4 = 81 heterogeneous node-rule combinations (r_H, r_A, r_C, r_I) in
{AND, XOR, MAJ}^4 on a fixed, strongly connected, asymmetric 4-node organizational
graph (every node has 3 distinct inputs; trivial automorphism group), plus a
6-corner noise sweep across eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50} (111
unique 4-node networks total), exact IIT 4.0 sia() across all 11 multi-node
subsets x 16 states, controls C1-C3, and an upstream PyPhi 4.0 software audit.
"""

from __future__ import annotations

import argparse
import hashlib
import inspect
import itertools
import json
import math
import os
import pathlib
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")
os.environ.setdefault("PYPHI_PROGRESS_BARS", "false")

import numpy as np
import pyphi
from pyphi import config
from pyphi.exceptions import StateUnreachableError
from pyphi.new_big_phi import maximal_complex, sia
from pyphi.subsystem import Subsystem

config.WELCOME_OFF = True
config.PROGRESS_BARS = False

NODES = ("H", "A", "C", "I")
RULES = ("AND", "XOR", "MAJ")
MAIN_EPS = 0.05
NOISE_LEVELS = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)

# Fixed 3-input strongly connected asymmetric 4-node graph:
#   H (0): inputs (H, A, I) -> out-degree 4 (feeds H, A, C, I), self=1
#   A (1): inputs (H, C, I) -> out-degree 3 (feeds H, C, I),    self=0
#   C (2): inputs (C, H, A) -> out-degree 2 (feeds A, C),       self=1
#   I (3): inputs (I, H, A) -> out-degree 3 (feeds H, A, I),    self=1
INPUTS: tuple[tuple[int, int, int], ...] = (
    (0, 1, 3),  # H <- (H, A, I)
    (0, 2, 3),  # A <- (H, C, I)
    (2, 0, 1),  # C <- (C, H, A)
    (3, 0, 1),  # I <- (I, H, A)
)

CM = np.array(
    [
        [1, 1, 1, 1],  # H -> H, A, C, I
        [1, 0, 1, 1],  # A -> H, C, I
        [0, 1, 1, 0],  # C -> A, C
        [1, 1, 0, 1],  # I -> H, A, I
    ],
    dtype=int,
)

FOCAL_CORNERS: tuple[tuple[str, str, str, str], ...] = (
    ("AND", "AND", "AND", "AND"),
    ("XOR", "XOR", "XOR", "XOR"),
    ("MAJ", "MAJ", "MAJ", "MAJ"),
    ("XOR", "AND", "AND", "AND"),
    ("AND", "XOR", "AND", "AND"),
    ("MAJ", "XOR", "MAJ", "MAJ"),
)

# All 11 multi-node subsets of (0, 1, 2, 3)
MULTI_NODE_SUBSETS: tuple[tuple[int, ...], ...] = tuple(
    sub
    for k in (2, 3, 4)
    for sub in itertools.combinations(range(4), k)
)

ALL_STATES: tuple[tuple[int, int, int, int], ...] = tuple(
    tuple((idx >> b) & 1 for b in range(4)) for idx in range(16)
)


def apply_rule(rule: str, x1: int, x2: int, x3: int) -> int:
    s = x1 + x2 + x3
    if rule == "AND":
        return 1 if s == 3 else 0
    if rule == "XOR":
        return s & 1
    if rule == "MAJ":
        return 1 if s >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm(rule_tuple: tuple[str, str, str, str], eps: float) -> np.ndarray:
    """Build 16x4 state-by-node TPM in PyPhi little-endian state order."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx, state in enumerate(ALL_STATES):
        for v in range(4):
            i1, i2, i3 = INPUTS[v]
            det = apply_rule(rule_tuple[v], state[i1], state[i2], state[i3])
            tpm[idx, v] = (1.0 - eps) * det + eps * (1.0 - det)
    return tpm


def reverse_tpm_and_cm(tpm: np.ndarray, cm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Reverse node order (0,1,2,3) -> (3,2,1,0)."""
    perm = (3, 2, 1, 0)
    rev_cm = cm[np.ix_(perm, perm)].copy()
    rev_tpm = np.zeros_like(tpm)
    for new_idx, new_state in enumerate(ALL_STATES):
        old_state = tuple(new_state[3 - i] for i in range(4))
        old_idx = sum(old_state[b] << b for b in range(4))
        for new_v in range(4):
            old_v = perm[new_v]
            rev_tpm[new_idx, new_v] = tpm[old_idx, old_v]
    return rev_tpm, rev_cm


def pyphi_site_packages_hash() -> dict[str, Any]:
    pyphi_dir = pathlib.Path(pyphi.__file__).resolve().parent
    py_files = sorted(pyphi_dir.rglob("*.py"))
    h = hashlib.sha256()
    for p in py_files:
        rel = p.relative_to(pyphi_dir).as_posix()
        h.update(rel.encode())
        h.update(b"\0")
        h.update(p.read_bytes())
        h.update(b"\0")
    return {
        "pyphi_dir": str(pyphi_dir),
        "py_file_count": len(py_files),
        "combined_sha256": h.hexdigest(),
    }


def _eval_network_worker(task: tuple[tuple[str, str, str, str], float]) -> dict[str, Any]:
    """Evaluate one 4-node network across all 16 states x 11 multi-node subsets."""
    rule_tuple, eps = task
    tpm = build_tpm(rule_tuple, eps)
    net = pyphi.Network(tpm, cm=CM, node_labels=NODES)

    total_sia_calls = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    min_raw_example: dict[str, Any] | None = None
    unreachable_states = 0
    pickle_doubled_count = 0

    phi4_values: list[float] = []
    pos_phi_states = 0
    unique_4node_wins = 0
    strict_inclusion_counts = [0, 0, 0, 0]
    tie_weighted_inclusion = [0.0, 0.0, 0.0, 0.0]
    winner_counts: dict[str, int] = {}

    for state in ALL_STATES:
        state_phis: dict[tuple[int, ...], float] = {}
        state_unreachable = False
        for subset in MULTI_NODE_SUBSETS:
            try:
                sub = Subsystem(net, state, subset)
            except StateUnreachableError as exc:
                state_unreachable = True
                unreachable_states += 1
                # Check pickle doubling on live StateUnreachableError
                msg_before = str(exc)
                msg_after = str(pickle.loads(pickle.dumps(exc)))
                if len(msg_after) > len(msg_before):
                    pickle_doubled_count += 1
                break
            res = sia(sub)
            total_sia_calls += 1
            raw_phi = float(res.phi)
            if raw_phi < -1e-12:
                neg_raw_count += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
                    min_raw_example = {
                        "rules": list(rule_tuple),
                        "eps": eps,
                        "state": list(state),
                        "subset": [NODES[i] for i in subset],
                        "raw_phi": raw_phi,
                    }
            state_phis[subset] = max(0.0, raw_phi)

        if state_unreachable:
            continue

        phi4_values.append(state_phis[(0, 1, 2, 3)])
        max_phi = max(state_phis.values())
        if max_phi > 1e-12:
            pos_phi_states += 1
            winners = [sub for sub, val in state_phis.items() if abs(val - max_phi) <= 1e-12]
            if len(winners) == 1 and winners[0] == (0, 1, 2, 3):
                unique_4node_wins += 1
            for v in range(4):
                if all(v in w for w in winners):
                    strict_inclusion_counts[v] += 1
                tie_weighted_inclusion[v] += sum(1 for w in winners if v in w) / len(winners)
            for w in winners:
                key = "".join(NODES[i] for i in w)
                winner_counts[key] = winner_counts.get(key, 0) + 1

    reachable_states = len(phi4_values)
    mean_phi4 = float(sum(phi4_values) / reachable_states) if reachable_states > 0 else 0.0
    max_phi4 = float(max(phi4_values)) if reachable_states > 0 else 0.0
    unique_4node_rate = (unique_4node_wins / pos_phi_states) if pos_phi_states > 0 else 0.0
    strict_inclusion = {
        NODES[v]: (strict_inclusion_counts[v] / pos_phi_states) if pos_phi_states > 0 else 0.0
        for v in range(4)
    }
    mean_inclusion = {
        NODES[v]: (tie_weighted_inclusion[v] / pos_phi_states) if pos_phi_states > 0 else 0.0
        for v in range(4)
    }

    return {
        "rules": list(rule_tuple),
        "rule_key": "-".join(rule_tuple),
        "eps": eps,
        "xor_count": sum(1 for r in rule_tuple if r == "XOR"),
        "and_count": sum(1 for r in rule_tuple if r == "AND"),
        "maj_count": sum(1 for r in rule_tuple if r == "MAJ"),
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "pos_phi_states": pos_phi_states,
        "mean_phi4": mean_phi4,
        "max_phi4": max_phi4,
        "unique_4node_wins": unique_4node_wins,
        "unique_4node_rate": unique_4node_rate,
        "strict_inclusion": strict_inclusion,
        "mean_inclusion": mean_inclusion,
        "winner_counts": winner_counts,
        "total_sia_calls": total_sia_calls,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "min_raw_example": min_raw_example,
        "pickle_doubled_count": pickle_doubled_count,
    }


def _c2_relabeling_worker(rule_tuple: tuple[str, str, str, str]) -> dict[str, Any]:
    """Run C2 node-reversal invariance check on one network at eps=0.05."""
    tpm = build_tpm(rule_tuple, MAIN_EPS)
    rev_tpm, rev_cm = reverse_tpm_and_cm(tpm, CM)
    net_orig = pyphi.Network(tpm, cm=CM, node_labels=NODES)
    net_rev = pyphi.Network(rev_tpm, cm=rev_cm, node_labels=NODES[::-1])

    paired_calls = 0
    raw_asym_count = 0
    max_raw_diff = 0.0
    clamped_asym_count = 0
    max_clamped_diff = 0.0
    worst_clamped_example: dict[str, Any] | None = None
    worst_raw_example: dict[str, Any] | None = None

    for state in ALL_STATES:
        rev_state = state[::-1]
        for subset in MULTI_NODE_SUBSETS:
            rev_subset = tuple(sorted(3 - i for i in subset))
            r1 = float(sia(Subsystem(net_orig, state, subset)).phi)
            r2 = float(sia(Subsystem(net_rev, rev_state, rev_subset)).phi)
            paired_calls += 1
            raw_diff = abs(r1 - r2)
            c1, c2 = max(0.0, r1), max(0.0, r2)
            clamped_diff = abs(c1 - c2)
            if raw_diff > 1e-9:
                raw_asym_count += 1
                if raw_diff > max_raw_diff:
                    max_raw_diff = raw_diff
                    worst_raw_example = {
                        "rules": list(rule_tuple),
                        "state": list(state),
                        "subset": [NODES[i] for i in subset],
                        "orig_raw": r1,
                        "rev_raw": r2,
                        "abs_diff": raw_diff,
                    }
            if clamped_diff > 1e-9:
                clamped_asym_count += 1
                if clamped_diff > max_clamped_diff:
                    max_clamped_diff = clamped_diff
                    worst_clamped_example = {
                        "rules": list(rule_tuple),
                        "state": list(state),
                        "subset": [NODES[i] for i in subset],
                        "orig_clamped": c1,
                        "rev_clamped": c2,
                        "abs_diff": clamped_diff,
                    }

    # Also test maximal_complex() on original vs reversed across all 16 states
    from pyphi.new_big_phi import NullPhiStructure
    mc_singletons = 0
    mc_null_attr_errors = 0
    mc_relabel_flips = 0
    for state in ALL_STATES:
        rev_state = state[::-1]
        mc1 = maximal_complex(net_orig, state)
        mc2 = maximal_complex(net_rev, rev_state)
        for mc in (mc1, mc2):
            if isinstance(mc, NullPhiStructure):
                try:
                    _ = mc.node_indices
                except AttributeError:
                    mc_null_attr_errors += 1
            elif getattr(mc, "node_indices", None) is not None:
                if len(mc.node_indices) == 1:
                    mc_singletons += 1
        labels1 = (
            tuple(sorted(NODES[i] for i in mc1.node_indices))
            if (not isinstance(mc1, NullPhiStructure) and getattr(mc1, "node_indices", None) is not None)
            else ()
        )
        rev_nodes = NODES[::-1]
        labels2 = (
            tuple(sorted(rev_nodes[i] for i in mc2.node_indices))
            if (not isinstance(mc2, NullPhiStructure) and getattr(mc2, "node_indices", None) is not None)
            else ()
        )
        if labels1 != labels2:
            mc_relabel_flips += 1

    return {
        "rule_key": "-".join(rule_tuple),
        "paired_calls": paired_calls,
        "raw_asym_count": raw_asym_count,
        "max_raw_diff": max_raw_diff,
        "clamped_asym_count": clamped_asym_count,
        "max_clamped_diff": max_clamped_diff,
        "worst_raw_example": worst_raw_example,
        "worst_clamped_example": worst_clamped_example,
        "mc_singletons": mc_singletons,
        "mc_null_attr_errors": mc_null_attr_errors,
        "mc_relabel_flips": mc_relabel_flips,
    }


def _loc(obj: Any) -> str:
    try:
        src_file = inspect.getsourcefile(obj)
        _, start_line = inspect.getsourcelines(obj)
        if src_file:
            p = pathlib.Path(src_file)
            parts = p.parts
            if "pyphi" in parts:
                idx = parts.index("pyphi")
                rel = "/".join(parts[idx:])
            else:
                rel = p.name
            return f"{rel}:{start_line}"
    except Exception:
        pass
    return "unknown"


def _find_line(module_file: str, needle: str) -> str:
    p = pathlib.Path(module_file)
    parts = p.parts
    rel = "/".join(parts[parts.index("pyphi") :]) if "pyphi" in parts else p.name
    for lineno, line in enumerate(p.read_text().splitlines(), 1):
        if needle in line:
            return f"{rel}:{lineno}"
    return f"{rel}:?"


def run_c1_control() -> dict[str, Any]:
    """C1: Analytic TPM verification, strong connectivity, trivial automorphism group, 81 unique TPMs."""
    max_err_0 = 0.0
    max_err_05 = 0.0
    max_err_50 = 0.0
    all_tuples = list(itertools.product(RULES, repeat=4))
    seen_hashes: set[str] = set()
    for rt in all_tuples:
        tpm0 = build_tpm(rt, 0.0)
        tpm05 = build_tpm(rt, 0.05)
        tpm50 = build_tpm(rt, 0.50)
        seen_hashes.add(hashlib.sha256(tpm05.tobytes()).hexdigest())
        for idx, state in enumerate(ALL_STATES):
            for v in range(4):
                i1, i2, i3 = INPUTS[v]
                det = apply_rule(rt[v], state[i1], state[i2], state[i3])
                max_err_0 = max(max_err_0, abs(tpm0[idx, v] - det))
                exp05 = 0.95 * det + 0.05 * (1.0 - det)
                max_err_05 = max(max_err_05, abs(tpm05[idx, v] - exp05))
                max_err_50 = max(max_err_50, abs(tpm50[idx, v] - 0.5))

    # Strong connectivity via reachability matrix (CM + I)^3 > 0
    reach = np.linalg.matrix_power(CM + np.eye(4, dtype=int), 3)
    strongly_connected = bool(np.all(reach > 0))

    # Automorphism group size of CM
    automorphisms = []
    for perm in itertools.permutations(range(4)):
        if np.array_equal(CM[np.ix_(perm, perm)], CM):
            automorphisms.append(perm)

    passed = (
        max_err_0 < 1e-12
        and max_err_05 < 1e-12
        and max_err_50 < 1e-12
        and strongly_connected
        and len(automorphisms) == 1
        and len(seen_hashes) == 81
    )
    return {
        "passed": passed,
        "max_err_eps_0": max_err_0,
        "max_err_eps_005": max_err_05,
        "max_err_eps_050": max_err_50,
        "strongly_connected": strongly_connected,
        "automorphism_group_size": len(automorphisms),
        "unique_main_grid_tpms": len(seen_hashes),
    }


def run_pyphi_upstream_probes(
    all_results: list[dict[str, Any]],
    c2_results: list[dict[str, Any]],
    hash_before: dict[str, Any],
    hash_after: dict[str, Any],
    quick: bool = False,
) -> dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream software-engineering probes."""
    import pyphi.new_big_phi as nbp
    import pyphi.partition as part_mod
    import pyphi.network as net_mod
    import pyphi.tpm as tpm_mod
    import pyphi.exceptions as exc_mod

    # 1. Negative raw sia.phi
    total_sia = sum(r["total_sia_calls"] for r in all_results)
    neg_raw_total = sum(r["neg_raw_count"] for r in all_results)
    min_raw = min((r["min_raw_phi"] for r in all_results), default=0.0)
    min_ex = min(
        (r["min_raw_example"] for r in all_results if r["min_raw_example"] is not None),
        key=lambda x: x["raw_phi"],
        default=None,
    )

    # 2. C2 node-relabeling asymmetries
    c2_paired = sum(c["paired_calls"] for c in c2_results)
    c2_raw_asym = sum(c["raw_asym_count"] for c in c2_results)
    c2_max_raw = max((c["max_raw_diff"] for c in c2_results), default=0.0)
    c2_clamped_asym = sum(c["clamped_asym_count"] for c in c2_results)
    c2_max_clamped = max((c["max_clamped_diff"] for c in c2_results), default=0.0)

    # 3. infer_cm() round-trip mutations across 81 main-grid TPMs (or 6 in quick)
    probe_tuples = list(FOCAL_CORNERS) if quick else list(itertools.product(RULES, repeat=4))
    infer_mutated = 0
    infer_false_edges = 0
    infer_missing_edges = 0
    for rt in probe_tuples:
        tpm = build_tpm(rt, MAIN_EPS)
        inferred = tpm_mod.ExplicitTPM(tpm).infer_cm()
        if not np.array_equal(inferred, CM):
            infer_mutated += 1
            infer_false_edges += int(np.sum((inferred == 1) & (CM == 0)))
            infer_missing_edges += int(np.sum((inferred == 0) & (CM == 1)))

    # 4. Network(tpm, cm=None) slowdown & phi drift on focal (AND, XOR, AND, AND) at eps=0.05
    focal_rt = ("AND", "XOR", "AND", "AND")
    focal_tpm = build_tpm(focal_rt, MAIN_EPS)
    net_cm = pyphi.Network(focal_tpm, cm=CM, node_labels=NODES)
    net_none = pyphi.Network(focal_tpm, cm=None, node_labels=NODES)
    t0 = time.perf_counter()
    phis_cm = [max(0.0, float(sia(Subsystem(net_cm, s, (0, 1, 2, 3))).phi)) for s in ALL_STATES]
    dt_cm = time.perf_counter() - t0
    t1 = time.perf_counter()
    phis_none = [max(0.0, float(sia(Subsystem(net_none, s, (0, 1, 2, 3))).phi)) for s in ALL_STATES]
    dt_none = time.perf_counter() - t1
    cm_none_slowdown = dt_none / max(dt_cm, 1e-9)
    cm_none_max_drift = max(abs(a - b) for a, b in zip(phis_cm, phis_none))

    # 5. 1e-9 ghost-edge perturbation on infer_cm() & sia() slowdown
    # Perturb a single entry of a clean disconnected-from-C column (I does not depend on C) by 1e-9
    ghost_tpm = focal_tpm.copy()
    ghost_tpm[0, 3] = min(1.0, ghost_tpm[0, 3] + 1e-9)
    ghost_cm = tpm_mod.ExplicitTPM(ghost_tpm).infer_cm()
    ghost_false_edges = int(np.sum((ghost_cm == 1) & (CM == 0)))
    net_ghost = pyphi.Network(ghost_tpm, cm=None, node_labels=NODES)
    t2 = time.perf_counter()
    _ = [sia(Subsystem(net_ghost, s, (0, 1, 2, 3))) for s in ALL_STATES[:4]]
    dt_ghost = time.perf_counter() - t2
    t3 = time.perf_counter()
    _ = [sia(Subsystem(net_cm, s, (0, 1, 2, 3))) for s in ALL_STATES[:4]]
    dt_clean4 = time.perf_counter() - t3
    ghost_slowdown = dt_ghost / max(dt_clean4, 1e-9)

    # 6. maximal_complex() singletons, relabeling flips, NullPhiStructure
    mc_singletons = sum(c["mc_singletons"] for c in c2_results)
    mc_null_errors = sum(c["mc_null_attr_errors"] for c in c2_results)
    mc_flips = sum(c["mc_relabel_flips"] for c in c2_results)
    null_phi_ex = nbp.NullPhiStructure()
    null_has_subsystem_error = False
    try:
        _ = null_phi_ex.node_indices
    except AttributeError:
        null_has_subsystem_error = True

    # 7. ExplicitTPM.conditionally_independent() on valid state-by-node & state-by-state TPMs
    ci_false_neg = 0
    for rt in probe_tuples[:10]:
        tpm = build_tpm(rt, MAIN_EPS)
        sbs = pyphi.convert.sbn2sbs(tpm)
        if not tpm_mod.ExplicitTPM(sbs).conditionally_independent():
            ci_false_neg += 1
    ci_sbn_error = None
    try:
        res_sbn = tpm_mod.ExplicitTPM(focal_tpm).conditionally_independent()
        ci_sbn_error = f"returned {res_sbn}"
    except Exception as exc:
        ci_sbn_error = f"{type(exc).__name__}: {exc}"

    # 8. StateUnreachableError pickle doubling (live + direct probe)
    live_unreachable = sum(r["unreachable_states"] for r in all_results)
    live_pickle_doubled = sum(r["pickle_doubled_count"] for r in all_results)
    direct_err = StateUnreachableError((0, 0, 0, 0))
    direct_before = str(direct_err)
    direct_after = str(pickle.loads(pickle.dumps(direct_err)))
    direct_pickle_doubled = len(direct_after) > len(direct_before)

    # 9. _cut_matrices(4, symmetric=True) asymmetry
    cut_mats = list(part_mod._cut_matrices(4, symmetric=True))
    asym_cut_mats = sum(1 for m in cut_mats if not np.array_equal(m, m.T))

    # 10. site-packages integrity & graphillion stub
    site_unchanged = hash_before["combined_sha256"] == hash_after["combined_sha256"]

    defects_reproduced = 0
    defect_flags = {
        "D1_negative_raw_sia_phi": neg_raw_total > 0,
        "D2_c2_relabeling_asymmetry": (c2_raw_asym > 0) or (c2_clamped_asym > 0),
        "D3_infer_cm_false_edges": infer_mutated > 0,
        "D4_cm_none_slowdown_or_drift": (cm_none_slowdown > 1.5) or (cm_none_max_drift > 1e-6),
        "D5_ghost_edge_1e9": (ghost_false_edges > 0) or (ghost_slowdown > 1.5),
        "D6_maximal_complex_and_null_phi_structure": (
            mc_singletons > 0 or mc_flips > 0 or mc_null_errors > 0 or null_has_subsystem_error
        ),
        "D7_conditionally_independent_sbn_or_false_neg": (ci_false_neg > 0) or (ci_sbn_error is not None),
        "D8_state_unreachable_pickle_doubling": direct_pickle_doubled or (live_pickle_doubled > 0),
        "D9_symmetric_cut_matrices_asymmetry": asym_cut_mats > 0,
    }
    defects_reproduced = sum(1 for v in defect_flags.values() if v)

    return {
        "defects_reproduced": defects_reproduced,
        "total_probes": len(defect_flags),
        "defect_flags": defect_flags,
        "D1_negative_raw_sia_phi": {
            "neg_raw_count": neg_raw_total,
            "total_sia_calls": total_sia,
            "min_raw_phi": min_raw,
            "min_raw_example": min_ex,
            "location": _loc(nbp.sia),
        },
        "D2_c2_relabeling_asymmetry": {
            "paired_calls": c2_paired,
            "raw_asym_count": c2_raw_asym,
            "max_raw_diff": c2_max_raw,
            "clamped_asym_count": c2_clamped_asym,
            "max_clamped_diff": c2_max_clamped,
            "location": _loc(nbp.sia),
        },
        "D3_infer_cm_false_edges": {
            "tested_networks": len(probe_tuples),
            "mutated_networks": infer_mutated,
            "total_false_edges": infer_false_edges,
            "total_missing_edges": infer_missing_edges,
            "location": _loc(tpm_mod.ExplicitTPM.infer_cm),
        },
        "D4_cm_none_slowdown_or_drift": {
            "dt_cm_sec": dt_cm,
            "dt_none_sec": dt_none,
            "slowdown_ratio": cm_none_slowdown,
            "max_phi_drift": cm_none_max_drift,
            "location": _loc(net_mod.Network.__init__),
        },
        "D5_ghost_edge_1e9": {
            "ghost_false_edges": ghost_false_edges,
            "slowdown_ratio": ghost_slowdown,
            "location": _loc(tpm_mod.ExplicitTPM.infer_cm),
        },
        "D6_maximal_complex_and_null_phi_structure": {
            "mc_singletons": mc_singletons,
            "mc_relabel_flips": mc_flips,
            "mc_null_attr_errors": mc_null_errors,
            "null_phi_structure_missing_subsystem": null_has_subsystem_error,
            "location_mc": _loc(nbp.maximal_complex),
            "location_null": _loc(nbp.NullPhiStructure),
        },
        "D7_conditionally_independent": {
            "sbs_false_negatives": ci_false_neg,
            "sbn_direct_result": ci_sbn_error,
            "location": _loc(tpm_mod.ExplicitTPM.conditionally_independent),
        },
        "D8_state_unreachable_pickle_doubling": {
            "live_unreachable_states": live_unreachable,
            "live_pickle_doubled": live_pickle_doubled,
            "direct_pickle_doubled": direct_pickle_doubled,
            "direct_len_before": len(direct_before),
            "direct_len_after": len(direct_after),
            "location": _loc(exc_mod.StateUnreachableError),
        },
        "D9_symmetric_cut_matrices_asymmetry": {
            "total_matrices": len(cut_mats),
            "asymmetric_matrices": asym_cut_mats,
            "location": _loc(part_mod._cut_matrices),
        },
        "site_packages_integrity": {
            "before": hash_before,
            "after": hash_after,
            "unchanged": site_unchanged,
        },
        "graphillion_stub_disclosed": True,
    }


def _spearman(xs: list[float], ys: list[float]) -> float:
    n = len(xs)
    if n < 2:
        return 0.0

    def _ranks(vals: list[float]) -> list[float]:
        indexed = sorted(enumerate(vals), key=lambda t: t[1])
        ranks = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and indexed[j + 1][1] == indexed[i][1]:
                j += 1
            avg_rank = 0.5 * (i + j) + 1.0
            for k in range(i, j + 1):
                ranks[indexed[k][0]] = avg_rank
            i = j + 1
        return ranks

    rx, ry = _ranks(xs), _ranks(ys)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den_x = math.sqrt(sum((a - mx) ** 2 for a in rx))
    den_y = math.sqrt(sum((b - my) ** 2 for b in ry))
    return num / (den_x * den_y) if (den_x > 0 and den_y > 0) else 0.0


def evaluate_hypotheses(
    main_by_key: dict[str, dict[str, Any]],
    noise_by_key: dict[tuple[str, float], dict[str, Any]],
    audit: dict[str, Any],
    quick: bool = False,
) -> dict[str, Any]:
    """Score H1-H6 against pre-registered thresholds."""
    # H1: Homogeneous baseline ordering at eps=0.05
    p_xor = main_by_key["XOR-XOR-XOR-XOR"]["mean_phi4"]
    p_and = main_by_key["AND-AND-AND-AND"]["mean_phi4"]
    p_maj = main_by_key["MAJ-MAJ-MAJ-MAJ"]["mean_phi4"]
    u_xor = main_by_key["XOR-XOR-XOR-XOR"]["unique_4node_rate"]
    u_maj = main_by_key["MAJ-MAJ-MAJ-MAJ"]["unique_4node_rate"]
    h1_pass = (p_xor > p_and > p_maj) and (u_xor >= 0.75) and (u_maj <= 0.25)

    if quick:
        return {
            "H1": {
                "supported": h1_pass,
                "phi4_xor": p_xor,
                "phi4_and": p_and,
                "phi4_maj": p_maj,
                "unique_4node_xor": u_xor,
                "unique_4node_maj": u_maj,
            }
        }

    # H2: Monotonic scaling by XOR count k across all 81 tuples
    by_k: dict[int, list[float]] = {k: [] for k in range(5)}
    xs_k: list[float] = []
    ys_phi: list[float] = []
    for rec in main_by_key.values():
        k = rec["xor_count"]
        by_k[k].append(rec["mean_phi4"])
        xs_k.append(float(k))
        ys_phi.append(rec["mean_phi4"])
    mean_by_k = {k: float(sum(v) / len(v)) for k, v in by_k.items()}
    monotonic_k = all(mean_by_k[k] < mean_by_k[k + 1] for k in range(4))
    rho_k = _spearman(xs_k, ys_phi)
    h2_pass = monotonic_k and (rho_k >= 0.70)

    # H3: Single-XOR injection sufficiency in AND^4 and MAJ^4
    and_sites = {
        "H": main_by_key["XOR-AND-AND-AND"]["mean_phi4"],
        "A": main_by_key["AND-XOR-AND-AND"]["mean_phi4"],
        "C": main_by_key["AND-AND-XOR-AND"]["mean_phi4"],
        "I": main_by_key["AND-AND-AND-XOR"]["mean_phi4"],
    }
    maj_sites = {
        "H": main_by_key["XOR-MAJ-MAJ-MAJ"]["mean_phi4"],
        "A": main_by_key["MAJ-XOR-MAJ-MAJ"]["mean_phi4"],
        "C": main_by_key["MAJ-MAJ-XOR-MAJ"]["mean_phi4"],
        "I": main_by_key["MAJ-MAJ-MAJ-XOR"]["mean_phi4"],
    }
    and_lifts = sum(1 for v in and_sites.values() if v > p_and + 1e-12)
    maj_lifts = sum(1 for v in maj_sites.values() if v > p_maj + 1e-12)
    max_and_ratio = max(v / p_and for v in and_sites.values()) if p_and > 0 else None
    max_maj_ratio = (
        max(v / p_maj for v in maj_sites.values())
        if p_maj > 0
        else (None if max(maj_sites.values()) > 0 else 0.0)
    )
    doubled = (
        (max_and_ratio is not None and max_and_ratio >= 2.0)
        or (max_maj_ratio is None and max(maj_sites.values()) > 0)
        or (max_maj_ratio is not None and max_maj_ratio >= 2.0)
    )
    h3_pass = (and_lifts >= 3) and (maj_lifts >= 3) and doubled

    # H4: Positional asymmetry (Hub H/A vs peripheral C)
    hub_beats_c_and = max(and_sites["H"], and_sites["A"]) > and_sites["C"] + 1e-12
    hub_beats_c_maj = max(maj_sites["H"], maj_sites["A"]) > maj_sites["C"] + 1e-12
    marg_a_xor = sum(r["mean_phi4"] for r in main_by_key.values() if r["rules"][1] == "XOR") / 27.0
    marg_c_xor = sum(r["mean_phi4"] for r in main_by_key.values() if r["rules"][2] == "XOR") / 27.0
    marg_h_xor = sum(r["mean_phi4"] for r in main_by_key.values() if r["rules"][0] == "XOR") / 27.0
    marg_i_xor = sum(r["mean_phi4"] for r in main_by_key.values() if r["rules"][3] == "XOR") / 27.0
    a_vs_c_pct = ((marg_a_xor - marg_c_xor) / marg_c_xor * 100.0) if marg_c_xor > 0 else 0.0
    h4_pass = hub_beats_c_and and hub_beats_c_maj and (a_vs_c_pct >= 10.0)

    # H5: Noise decay across 6 focal corners
    zero_at_half = 0
    monotone_from_001 = 0
    noise_curves: dict[str, list[float]] = {}
    for rt in FOCAL_CORNERS:
        rk = "-".join(rt)
        vals = [noise_by_key[(rk, eps)]["mean_phi4"] for eps in NOISE_LEVELS]
        noise_curves[rk] = vals
        if vals[-1] <= 1e-12:
            zero_at_half += 1
        # Monotonically non-increasing for eps >= 0.01 (indices 1..5)
        if all(vals[i] >= vals[i + 1] - 1e-12 for i in range(1, len(vals) - 1)):
            monotone_from_001 += 1
    h5_pass = (zero_at_half == 6) and (monotone_from_001 >= 5)

    # H6: PyPhi 4.0 upstream audit
    h6_pass = (audit["defects_reproduced"] >= 7) and audit["site_packages_integrity"]["unchanged"]

    return {
        "H1": {
            "supported": h1_pass,
            "phi4_xor": p_xor,
            "phi4_and": p_and,
            "phi4_maj": p_maj,
            "unique_4node_xor": u_xor,
            "unique_4node_maj": u_maj,
        },
        "H2": {
            "supported": h2_pass,
            "mean_phi4_by_xor_count": mean_by_k,
            "strictly_monotonic": monotonic_k,
            "spearman_rho": rho_k,
        },
        "H3": {
            "supported": h3_pass,
            "and_baseline": p_and,
            "and_single_xor_sites": and_sites,
            "and_sites_lifted": and_lifts,
            "max_and_ratio": max_and_ratio,
            "maj_baseline": p_maj,
            "maj_single_xor_sites": maj_sites,
            "maj_sites_lifted": maj_lifts,
            "max_maj_ratio": max_maj_ratio,
        },
        "H4": {
            "supported": h4_pass,
            "hub_beats_c_and": hub_beats_c_and,
            "hub_beats_c_maj": hub_beats_c_maj,
            "marginal_mean_phi4_when_xor": {
                "H": marg_h_xor,
                "A": marg_a_xor,
                "C": marg_c_xor,
                "I": marg_i_xor,
            },
            "a_over_c_pct": a_vs_c_pct,
        },
        "H5": {
            "supported": h5_pass,
            "zero_at_eps_050": zero_at_half,
            "monotone_from_eps_001": monotone_from_001,
            "curves": noise_curves,
        },
        "H6": {
            "supported": h6_pass,
            "defects_reproduced": audit["defects_reproduced"],
            "total_probes": audit["total_probes"],
            "site_packages_unchanged": audit["site_packages_integrity"]["unchanged"],
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Heterogeneous gate rules n=4 IIT 4.0 study")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification subset (< 25 s)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = parser.parse_args()
    jobs = max(1, min(args.jobs, 2))

    t_start = time.perf_counter()
    hash_before = pyphi_site_packages_hash()
    c1 = run_c1_control()

    if args.quick:
        # Quick mode: 6 focal corners at eps=0.05 + 1 corner at eps=0.50 + C2 on 1 corner + targeted probes
        tasks = [(rt, MAIN_EPS) for rt in FOCAL_CORNERS] + [(("XOR", "XOR", "XOR", "XOR"), 0.50)]
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(_eval_network_worker, tasks))
            c2_results = list(ex.map(_c2_relabeling_worker, [("AND", "XOR", "AND", "AND")]))

        main_by_key = {r["rule_key"]: r for r in results if abs(r["eps"] - MAIN_EPS) < 1e-12}
        c3_null_zero = all(
            r["mean_phi4"] <= 1e-12 for r in results if abs(r["eps"] - 0.50) < 1e-12
        )
        hash_after = pyphi_site_packages_hash()
        audit = run_pyphi_upstream_probes(results, c2_results, hash_before, hash_after, quick=True)
        h_quick = evaluate_hypotheses(main_by_key, {}, audit, quick=True)
        elapsed = time.perf_counter() - t_start

        print(f"C1_PASS={c1['passed']} unique_tpms={c1['unique_main_grid_tpms']} aut_size={c1['automorphism_group_size']}")
        print(f"C3_NULL_ZERO={c3_null_zero} SITE_PACKAGES_UNCHANGED={audit['site_packages_integrity']['unchanged']}")
        print(
            f"H1_QUICK={h_quick['H1']['supported']} "
            f"XOR4={h_quick['H1']['phi4_xor']:.6f} "
            f"AND4={h_quick['H1']['phi4_and']:.6f} "
            f"MAJ4={h_quick['H1']['phi4_maj']:.6f}"
        )
        print(
            f"SINGLE_XOR_QUICK "
            f"H_AND={main_by_key['XOR-AND-AND-AND']['mean_phi4']:.6f} "
            f"A_AND={main_by_key['AND-XOR-AND-AND']['mean_phi4']:.6f} "
            f"A_MAJ={main_by_key['MAJ-XOR-MAJ-MAJ']['mean_phi4']:.6f}"
        )
        print(
            f"PYPHI_AUDIT_QUICK defects={audit['defects_reproduced']}/{audit['total_probes']} "
            f"cut_asym={audit['D9_symmetric_cut_matrices_asymmetry']['asymmetric_matrices']}/"
            f"{audit['D9_symmetric_cut_matrices_asymmetry']['total_matrices']}"
        )
        print(f"QUICK_RUN_COMPLETE elapsed_sec={elapsed:.2f}")
        return

    # Full run: 81 main-grid tuples at eps=0.05 + 30 additional noise-sweep cells = 111 unique networks
    all_main_tuples = list(itertools.product(RULES, repeat=4))
    tasks_set: list[tuple[tuple[str, str, str, str], float]] = []
    seen_tasks: set[tuple[tuple[str, str, str, str], float]] = set()
    for rt in all_main_tuples:
        key = (rt, MAIN_EPS)
        seen_tasks.add(key)
        tasks_set.append(key)
    for rt in FOCAL_CORNERS:
        for eps in NOISE_LEVELS:
            key = (rt, eps)
            if key not in seen_tasks:
                seen_tasks.add(key)
                tasks_set.append(key)

    with ProcessPoolExecutor(max_workers=jobs) as ex:
        all_results = list(ex.map(_eval_network_worker, tasks_set))
        c2_results = list(ex.map(_c2_relabeling_worker, FOCAL_CORNERS))

    main_by_key = {r["rule_key"]: r for r in all_results if abs(r["eps"] - MAIN_EPS) < 1e-12}
    noise_by_key = {(r["rule_key"], r["eps"]): r for r in all_results}

    c3_null_corners = [noise_by_key[("-".join(rt), 0.50)]["mean_phi4"] for rt in FOCAL_CORNERS]
    hash_after = pyphi_site_packages_hash()
    c3 = {
        "passed": all(v <= 1e-12 for v in c3_null_corners)
        and (hash_before["combined_sha256"] == hash_after["combined_sha256"]),
        "max_phi4_at_eps_050": max(c3_null_corners),
        "site_packages_unchanged": hash_before["combined_sha256"] == hash_after["combined_sha256"],
    }

    audit = run_pyphi_upstream_probes(all_results, c2_results, hash_before, hash_after, quick=False)
    hypotheses = evaluate_hypotheses(main_by_key, noise_by_key, audit, quick=False)

    # Top and bottom 10 networks in the 81-network main grid
    sorted_main = sorted(main_by_key.values(), key=lambda r: r["mean_phi4"], reverse=True)
    elapsed = time.perf_counter() - t_start

    summary = {
        "study": "heterogeneous_gate_rules_n4",
        "elapsed_sec": elapsed,
        "unique_networks": len(all_results),
        "main_grid_networks": len(main_by_key),
        "noise_sweep_cells": len(FOCAL_CORNERS) * len(NOISE_LEVELS),
        "total_sia_calls_sweep": sum(r["total_sia_calls"] for r in all_results),
        "total_sia_calls_c2": sum(c["paired_calls"] for c in c2_results) * 2,
        "controls": {
            "C1": c1,
            "C2": {
                "passed_clamped_invariance": sum(c["clamped_asym_count"] for c in c2_results) == 0,
                "paired_calls": sum(c["paired_calls"] for c in c2_results),
                "raw_asym_count": sum(c["raw_asym_count"] for c in c2_results),
                "max_raw_diff": max(c["max_raw_diff"] for c in c2_results),
                "clamped_asym_count": sum(c["clamped_asym_count"] for c in c2_results),
                "max_clamped_diff": max(c["max_clamped_diff"] for c in c2_results),
                "per_network": c2_results,
            },
            "C3": c3,
        },
        "hypotheses": hypotheses,
        "top_10_main_grid": [
            {
                "rule_key": r["rule_key"],
                "xor_count": r["xor_count"],
                "mean_phi4": r["mean_phi4"],
                "unique_4node_rate": r["unique_4node_rate"],
                "strict_inclusion": r["strict_inclusion"],
            }
            for r in sorted_main[:10]
        ],
        "bottom_10_main_grid": [
            {
                "rule_key": r["rule_key"],
                "xor_count": r["xor_count"],
                "mean_phi4": r["mean_phi4"],
                "unique_4node_rate": r["unique_4node_rate"],
                "strict_inclusion": r["strict_inclusion"],
            }
            for r in sorted_main[-10:]
        ],
        "all_networks": all_results,
    }

    out_dir = pathlib.Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2, allow_nan=False) + "\n")

    print(f"FULL_RUN_COMPLETE unique_networks={len(all_results)} elapsed_sec={elapsed:.2f}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {hk}: {'SUPPORTED' if hypotheses[hk]['supported'] else 'REFUTED'}")


if __name__ == "__main__":
    main()
