#!/usr/bin/env python3
"""Exact IIT 4.0 study: Algorithmic Electric Grid Demand-Response & Automated Load-Shedding (n = 4).

Nodes:
  0: H - Household Prosumer
  1: G - Utility Grid Operator
  2: A - Automated Load-Shedding AI
  3: R - Regional ISO / Regulator

Run full study:
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_electric_grid_demand_response_n4.study --jobs 2

Run quick CI verification (< 45 s):
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_electric_grid_demand_response_n4.study --quick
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
import time
from concurrent.futures import ProcessPoolExecutor
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import convert, exceptions, new_big_phi, partition
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H", "G", "A", "R")
RULES = ("AND", "XOR", "MAJ")
GRID_LEVELS = (0.0, 0.25, 0.50, 0.75, 1.0)
ANCHOR_CORNERS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
NOISE_LEVELS = (0.01, 0.05, 0.15, 0.30, 0.50)
MULTI_SUBSYSTEMS = tuple(
    sub
    for k in range(2, 5)
    for sub in itertools.combinations(range(4), k)
)
SUBSYSTEM_NAMES = {
    sub: "".join(NODE_LABELS[i] for i in sub) for sub in MULTI_SUBSYSTEMS
}
TIE_TOL = 1e-9
PHI_POS_TOL = 1e-9


def pyphi_tree_sha256() -> dict[str, Any]:
    """Compute combined SHA-256 across all site-packages/pyphi/**/*.py files."""
    root = pathlib.Path(inspect.getfile(pyphi)).parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(root)).encode("utf-8"))
        h.update(b"\0")
        h.update(f.read_bytes())
    return {
        "pyphi_dir": str(root),
        "file_count": len(files),
        "sha256": h.hexdigest(),
    }


def apply_rule(rule: str, bits: tuple[int, ...]) -> int:
    k = len(bits)
    s = sum(bits)
    if rule == "AND":
        return 1 if s == k else 0
    if rule == "XOR":
        return s % 2
    if rule == "MAJ":
        return 1 if s >= (k + 1) // 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    a: float, o: float, rule: str, eps: float
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact little-endian (16, 4) state-by-node TPM and structural (4, 4) CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx in range(16):
        h, g, a_node, r = convert.le_index2state(idx, 4)
        q_h = (1.0 - a) * g + a * (
            (1.0 - o) * a_node + o * apply_rule(rule, (g, a_node))
        )
        q_g = (1.0 - o) * ((1.0 - a) * h + a * r) + o * apply_rule(rule, (h, r))
        q_a = (1.0 - a) * 0.5 + a * (
            (1.0 - o) * r + o * apply_rule(rule, (r, h, g))
        )
        q_r = (1.0 - a) * (
            (1.0 - o) * 0.5 + o * apply_rule(rule, (h, g))
        ) + a * ((1.0 - o) * a_node + o * apply_rule(rule, (a_node, g)))
        for j, q in enumerate((q_h, q_g, q_a, q_r)):
            tpm[idx, j] = (1.0 - 2.0 * eps) * q + eps

    cm = infer_structural_cm(tpm)
    return tpm, cm


def infer_structural_cm(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Exact structural CM: CM[i, j] = 1 iff flipping source bit i changes P(X_j'=1)."""
    cm = np.zeros((4, 4), dtype=np.int64)
    for i in range(4):
        bit = 1 << i
        for idx in range(16):
            if idx & bit:
                continue
            diff = np.abs(tpm[idx ^ bit] - tpm[idx])
            for j in range(4):
                if diff[j] > tol:
                    cm[i, j] = 1
    return cm


def reverse_tpm_and_cm(tpm: np.ndarray, cm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Permute nodes (0, 1, 2, 3) -> (3, 2, 1, 0) exactly."""
    perm = (3, 2, 1, 0)
    rev_tpm = np.zeros_like(tpm)
    for new_idx in range(16):
        new_state = convert.le_index2state(new_idx, 4)
        # new_state[k] corresponds to old node perm[k]
        old_state = tuple(new_state[perm.index(i)] for i in range(4))
        old_idx = convert.state2le_index(old_state)
        for k in range(4):
            rev_tpm[new_idx, k] = tpm[old_idx, perm[k]]
    rev_cm = cm[np.ix_(perm, perm)].copy()
    return rev_tpm, rev_cm


def _worker_eval_cell(task: tuple[float, float, str, float]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 multi-node subsystems for one (a, o, rule, eps) cell."""
    a, o, rule, eps = task
    tpm, cm = build_tpm_and_cm(a, o, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    reachable_states = 0
    unreachable_states = 0
    unreachable_messages: list[str] = []
    positive_states = 0
    sia_calls = 0
    negative_raw_calls = 0
    min_raw_phi = 0.0
    min_raw_detail: dict[str, Any] | None = None

    phi4_sum = 0.0
    max_phi_sum = 0.0
    strict_node_wins = [0, 0, 0, 0]
    any_node_wins = [0, 0, 0, 0]
    unique_winner_counts: dict[str, int] = {}
    tied_states = 0

    for idx in range(16):
        state = convert.le_index2state(idx, 4)
        sub_raw: dict[tuple[int, ...], float] = {}
        sub_clamped: dict[tuple[int, ...], float] = {}
        state_reachable = True
        for sub in MULTI_SUBSYSTEMS:
            try:
                subsystem = pyphi.Subsystem(net, state, sub)
            except exceptions.StateUnreachableError as exc:
                state_reachable = False
                unreachable_messages.append(str(exc))
                break
            res = new_big_phi.sia(subsystem)
            sia_calls += 1
            raw_val = float(res.phi)
            clamped_val = max(0.0, raw_val)
            sub_raw[sub] = raw_val
            sub_clamped[sub] = clamped_val
            if raw_val < -1e-12:
                negative_raw_calls += 1
                if raw_val < min_raw_phi:
                    min_raw_phi = raw_val
                    min_raw_detail = {
                        "state": list(state),
                        "subsystem": SUBSYSTEM_NAMES[sub],
                        "raw_phi": raw_val,
                    }

        if not state_reachable:
            unreachable_states += 1
            continue

        reachable_states += 1
        phi4 = sub_clamped[(0, 1, 2, 3)]
        phi4_sum += phi4
        best_phi = max(sub_clamped.values())
        max_phi_sum += best_phi

        if best_phi > PHI_POS_TOL:
            positive_states += 1
            winners = [
                sub for sub, val in sub_clamped.items() if best_phi - val <= TIE_TOL
            ]
            if len(winners) == 1:
                wname = SUBSYSTEM_NAMES[winners[0]]
                unique_winner_counts[wname] = unique_winner_counts.get(wname, 0) + 1
            else:
                tied_states += 1
            for i in range(4):
                if all(i in w for w in winners):
                    strict_node_wins[i] += 1
                if any(i in w for w in winners):
                    any_node_wins[i] += 1

    denom_reach = reachable_states if reachable_states > 0 else 1
    denom_pos = positive_states if positive_states > 0 else 1
    return {
        "a": a,
        "o": o,
        "rule": rule,
        "eps": eps,
        "cm_edges": int(cm.sum()),
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "unreachable_messages": unreachable_messages[:3],
        "positive_states": positive_states,
        "tied_states": tied_states,
        "sia_calls": sia_calls,
        "negative_raw_calls": negative_raw_calls,
        "min_raw_phi": min_raw_phi,
        "min_raw_detail": min_raw_detail,
        "mean_phi4": phi4_sum / denom_reach,
        "mean_max_phi": max_phi_sum / denom_reach,
        "node_inclusion_strict": {
            NODE_LABELS[i]: (strict_node_wins[i] / denom_pos if positive_states > 0 else 0.0)
            for i in range(4)
        },
        "node_inclusion_any": {
            NODE_LABELS[i]: (any_node_wins[i] / denom_pos if positive_states > 0 else 0.0)
            for i in range(4)
        },
        "unique_winner_counts": unique_winner_counts,
        "unique_4node_rate_pos": (
            unique_winner_counts.get("HGAR", 0) / denom_pos if positive_states > 0 else 0.0
        ),
        "unique_4node_rate_reach": unique_winner_counts.get("HGAR", 0) / denom_reach,
        "unique_AR_rate_reach": unique_winner_counts.get("AR", 0) / denom_reach,
        "unique_HG_rate_reach": unique_winner_counts.get("HG", 0) / denom_reach,
        "unique_HGR_rate_reach": unique_winner_counts.get("HGR", 0) / denom_reach,
    }


def _worker_raise_unreachable(task: tuple[float, float, str]) -> dict[str, Any]:
    """Trigger StateUnreachableError inside a worker process to verify pickle doubling."""
    a, o, rule = task
    tpm, cm = build_tpm_and_cm(a, o, rule, 0.0)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    for idx in range(16):
        state = convert.le_index2state(idx, 4)
        try:
            pyphi.Subsystem(net, state, (0, 1, 2, 3))
        except exceptions.StateUnreachableError as exc:
            orig_msg = str(exc)
            # Re-raise so ProcessPoolExecutor pickles it across the boundary
            raise exc
    return {"unreachable_found": False}


def run_control_c1() -> dict[str, Any]:
    """C1: Decoupled null (all P=0.5, CM=0), 16 states x 11 subsystems."""
    tpm = np.full((16, 4), 0.5, dtype=np.float64)
    cm = np.zeros((4, 4), dtype=np.int64)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    max_clamped = 0.0
    max_abs_raw = 0.0
    calls = 0
    for idx in range(16):
        state = convert.le_index2state(idx, 4)
        for sub in MULTI_SUBSYSTEMS:
            res = new_big_phi.sia(pyphi.Subsystem(net, state, sub))
            calls += 1
            raw_v = float(res.phi)
            max_abs_raw = max(max_abs_raw, abs(raw_v))
            max_clamped = max(max_clamped, max(0.0, raw_v))
    return {
        "calls": calls,
        "max_clamped_phi": max_clamped,
        "max_abs_raw_phi": max_abs_raw,
        "passed": max_clamped == 0.0 and calls == 176,
    }


def _worker_c2_pair(task: tuple[float, float, str, float]) -> dict[str, Any]:
    """C2: Exact node reversal (H,G,A,R) -> (R,A,G,H) on one anchor cell."""
    a, o, rule, eps = task
    tpm, cm = build_tpm_and_cm(a, o, rule, eps)
    rev_tpm, rev_cm = reverse_tpm_and_cm(tpm, cm)

    # Verify exact isomorphism by reversing back
    back_tpm, back_cm = reverse_tpm_and_cm(rev_tpm, rev_cm)
    tpm_iso_err = float(np.max(np.abs(tpm - back_tpm)))
    cm_iso_err = int(np.max(np.abs(cm - back_cm)))

    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    rev_net = pyphi.Network(rev_tpm, cm=rev_cm, node_labels=tuple(reversed(NODE_LABELS)))

    perm = (3, 2, 1, 0)
    raw_asym = 0
    clamped_asym = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    worst_raw: dict[str, Any] | None = None
    worst_clamped: dict[str, Any] | None = None
    comparisons = 0

    for idx in range(16):
        state = convert.le_index2state(idx, 4)
        rev_state = tuple(state[p] for p in perm)
        for sub in MULTI_SUBSYSTEMS:
            rev_sub = tuple(sorted(perm.index(i) for i in sub))
            phi_orig = float(new_big_phi.sia(pyphi.Subsystem(net, state, sub)).phi)
            phi_rev = float(new_big_phi.sia(pyphi.Subsystem(rev_net, rev_state, rev_sub)).phi)
            comparisons += 1

            raw_diff = abs(phi_orig - phi_rev)
            c_orig = max(0.0, phi_orig)
            c_rev = max(0.0, phi_rev)
            clamped_diff = abs(c_orig - c_rev)

            if raw_diff > 1e-9:
                raw_asym += 1
                if raw_diff > max_raw_diff:
                    max_raw_diff = raw_diff
                    worst_raw = {
                        "a": a, "o": o, "rule": rule, "eps": eps,
                        "state": list(state),
                        "subsystem": SUBSYSTEM_NAMES[sub],
                        "phi_orig": phi_orig,
                        "phi_rev": phi_rev,
                        "diff": raw_diff,
                    }
            if clamped_diff > 1e-9:
                clamped_asym += 1
                if clamped_diff > max_clamped_diff:
                    max_clamped_diff = clamped_diff
                    worst_clamped = {
                        "a": a, "o": o, "rule": rule, "eps": eps,
                        "state": list(state),
                        "subsystem": SUBSYSTEM_NAMES[sub],
                        "phi_orig": phi_orig,
                        "phi_rev": phi_rev,
                        "clamped_diff": clamped_diff,
                    }

    return {
        "a": a, "o": o, "rule": rule, "eps": eps,
        "tpm_iso_err": tpm_iso_err,
        "cm_iso_err": cm_iso_err,
        "comparisons": comparisons,
        "raw_asym": raw_asym,
        "clamped_asym": clamped_asym,
        "max_raw_diff": max_raw_diff,
        "max_clamped_diff": max_clamped_diff,
        "worst_raw": worst_raw,
        "worst_clamped": worst_clamped,
    }


def run_pyphi_audit(
    cells_main: list[dict[str, Any]],
    cells_all: list[dict[str, Any]],
    c2_results: list[dict[str, Any]],
    quick: bool = False,
) -> dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream audit probes with exact file:line citations."""
    issues: list[dict[str, Any]] = []

    # PYPHI-GRID-01: Negative raw sia.phi
    total_sia_calls = sum(c["sia_calls"] for c in cells_all)
    total_neg_calls = sum(c["negative_raw_calls"] for c in cells_all)
    min_cell = min(cells_all, key=lambda c: c["min_raw_phi"])
    issues.append({
        "id": "PYPHI-GRID-01",
        "title": "Negative raw sia.phi returned by pyphi.new_big_phi.sia()",
        "file_line": "pyphi/new_big_phi/__init__.py:297-413",
        "reproduced": total_neg_calls > 0,
        "evidence": {
            "total_sweep_sia_calls": total_sia_calls,
            "negative_raw_calls": total_neg_calls,
            "min_raw_phi": min_cell["min_raw_phi"],
            "worst_cell": {
                "a": min_cell["a"], "o": min_cell["o"],
                "rule": min_cell["rule"], "eps": min_cell["eps"],
                "detail": min_cell["min_raw_detail"],
            },
        },
    })

    # PYPHI-GRID-02: C2 node-relabeling asymmetry
    total_c2_comp = sum(r["comparisons"] for r in c2_results)
    total_raw_asym = sum(r["raw_asym"] for r in c2_results)
    total_clamped_asym = sum(r["clamped_asym"] for r in c2_results)
    max_raw_diff = max((r["max_raw_diff"] for r in c2_results), default=0.0)
    max_clamped_diff = max((r["max_clamped_diff"] for r in c2_results), default=0.0)
    worst_raw = max(
        (r["worst_raw"] for r in c2_results if r["worst_raw"] is not None),
        key=lambda x: x["diff"],
        default=None,
    )
    worst_clamped = max(
        (r["worst_clamped"] for r in c2_results if r["worst_clamped"] is not None),
        key=lambda x: x["clamped_diff"],
        default=None,
    )
    issues.append({
        "id": "PYPHI-GRID-02",
        "title": "Node-relabeling asymmetry under exact graph isomorphism (H,G,A,R)->(R,A,G,H)",
        "file_line": "pyphi/new_big_phi/__init__.py:297-413",
        "reproduced": total_raw_asym > 0 or total_clamped_asym > 0,
        "evidence": {
            "comparisons": total_c2_comp,
            "max_tpm_iso_err": max(r["tpm_iso_err"] for r in c2_results),
            "raw_asymmetries": total_raw_asym,
            "max_raw_diff": max_raw_diff,
            "worst_raw": worst_raw,
            "clamped_asymmetries": total_clamped_asym,
            "max_clamped_diff": max_clamped_diff,
            "worst_clamped": worst_clamped,
        },
    })

    # PYPHI-GRID-03: sbn2sbs -> sbs2sbn float drift mutating ExplicitTPM.infer_cm()
    mutated_networks = 0
    false_edges_total = 0
    max_roundtrip_err = 0.0
    checked_cells = cells_main if not quick else cells_main[:12]
    for c in checked_cells:
        tpm, cm = build_tpm_and_cm(c["a"], c["o"], c["rule"], c["eps"])
        sbs = convert.state_by_node2state_by_state(tpm)
        sbn_back = convert.to_2dimensional(convert.state_by_state2state_by_node(sbs))
        err = float(np.max(np.abs(tpm - sbn_back)))
        max_roundtrip_err = max(max_roundtrip_err, err)
        inferred_orig = ExplicitTPM(tpm).infer_cm()
        inferred_back = ExplicitTPM(sbn_back).infer_cm()
        false_edges = int(np.sum((inferred_back == 1) & (inferred_orig == 0)))
        if false_edges > 0:
            mutated_networks += 1
            false_edges_total += false_edges
    issues.append({
        "id": "PYPHI-GRID-03",
        "title": "sbn2sbs -> sbs2sbn ~1e-16 round-trip float drift mutates ExplicitTPM.infer_cm()",
        "file_line": "pyphi/convert.py:218-391; pyphi/tpm.py:478-488",
        "reproduced": mutated_networks > 0,
        "evidence": {
            "networks_checked": len(checked_cells),
            "networks_mutated": mutated_networks,
            "false_edges_injected": false_edges_total,
            "max_roundtrip_abs_err": max_roundtrip_err,
        },
    })

    # PYPHI-GRID-04: Network(tpm, cm=None) slowdown & raw phi drift on sparse (1.0, 0.0, XOR, 0.05)
    tpm_sp, cm_sp = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    t0 = time.perf_counter()
    net_explicit = pyphi.Network(tpm_sp, cm=cm_sp, node_labels=NODE_LABELS)
    phis_explicit = [
        float(new_big_phi.sia(pyphi.Subsystem(net_explicit, convert.le_index2state(i, 4), (0, 1, 2, 3))).phi)
        for i in range(16)
    ]
    dt_explicit = time.perf_counter() - t0

    t0 = time.perf_counter()
    net_none = pyphi.Network(tpm_sp, cm=None, node_labels=NODE_LABELS)
    phis_none = [
        float(new_big_phi.sia(pyphi.Subsystem(net_none, convert.le_index2state(i, 4), (0, 1, 2, 3))).phi)
        for i in range(16)
    ]
    dt_none = time.perf_counter() - t0
    slowdown_cm_none = dt_none / max(dt_explicit, 1e-9)
    max_raw_drift_cm_none = float(np.max(np.abs(np.array(phis_explicit) - np.array(phis_none))))
    issues.append({
        "id": "PYPHI-GRID-04",
        "title": "Network(tpm, cm=None) defaults to all-ones CM, causing severe slowdown and raw sia.phi drift",
        "file_line": "pyphi/network.py:98-106; pyphi/tpm.py:478-488",
        "reproduced": slowdown_cm_none > 2.0,
        "evidence": {
            "explicit_cm_edges": int(cm_sp.sum()),
            "none_cm_edges": int(net_none.cm.sum()),
            "explicit_sec": round(dt_explicit, 4),
            "cm_none_sec": round(dt_none, 4),
            "slowdown_factor": round(slowdown_cm_none, 2),
            "max_raw_phi_drift": max_raw_drift_cm_none,
        },
    })

    # PYPHI-GRID-05: 1e-9 ghost edge sensitivity in ExplicitTPM.infer_cm()
    tpm_ghost = tpm_sp.copy()
    tpm_ghost[1, 3] = min(1.0, tpm_ghost[1, 3] + 1e-9)  # H=1 -> R ghost perturbation
    cm_ghost = ExplicitTPM(tpm_ghost).infer_cm()
    ghost_added_edges = int(cm_ghost.sum() - cm_sp.sum())
    t0 = time.perf_counter()
    net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
    for i in range(16):
        new_big_phi.sia(pyphi.Subsystem(net_ghost, convert.le_index2state(i, 4), (0, 1, 2, 3)))
    dt_ghost = time.perf_counter() - t0
    ghost_slowdown = dt_ghost / max(dt_explicit, 1e-9)
    issues.append({
        "id": "PYPHI-GRID-05",
        "title": "Single 1e-9 ghost perturbation injects false edge in ExplicitTPM.infer_cm() and slows sia()",
        "file_line": "pyphi/tpm.py:478-488",
        "reproduced": ghost_added_edges > 0,
        "evidence": {
            "base_edges": int(cm_sp.sum()),
            "ghost_edges": int(cm_ghost.sum()),
            "false_edges_added": ghost_added_edges,
            "base_sec": round(dt_explicit, 4),
            "ghost_sec": round(dt_ghost, 4),
            "slowdown_factor": round(ghost_slowdown, 2),
        },
    })

    # PYPHI-GRID-06: maximal_complex() 1-node singletons & relabeling flips
    singletons = 0
    relabel_flips = 0
    mc_checked = 0
    null_mc_returns = 0
    mc_anchors = [(0.0, 0.0, "AND"), (1.0, 0.0, "XOR"), (1.0, 1.0, "MAJ")]
    for a, o, rule in mc_anchors:
        tpm_m, cm_m = build_tpm_and_cm(a, o, rule, 0.05)
        rev_tpm_m, rev_cm_m = reverse_tpm_and_cm(tpm_m, cm_m)
        net_m = pyphi.Network(tpm_m, cm=cm_m, node_labels=NODE_LABELS)
        rev_net_m = pyphi.Network(rev_tpm_m, cm=rev_cm_m, node_labels=tuple(reversed(NODE_LABELS)))
        perm = (3, 2, 1, 0)
        states_to_check = range(16) if not quick else range(4)
        for idx in states_to_check:
            st = convert.le_index2state(idx, 4)
            rev_st = tuple(st[p] for p in perm)
            mc1 = new_big_phi.maximal_complex(net_m, st)
            mc2 = new_big_phi.maximal_complex(rev_net_m, rev_st)
            mc_checked += 1
            idx1 = tuple(getattr(mc1, "node_indices", ()))
            idx2 = tuple(getattr(mc2, "node_indices", ()))
            if not hasattr(mc1, "node_indices"):
                null_mc_returns += 1
            if len(idx1) == 1:
                singletons += 1
            mapped_mc1 = tuple(sorted(perm.index(i) for i in idx1))
            if mapped_mc1 != tuple(sorted(idx2)):
                relabel_flips += 1
    issues.append({
        "id": "PYPHI-GRID-06",
        "title": "maximal_complex() returns 1-node singletons and/or flips winners under node relabeling",
        "file_line": "pyphi/new_big_phi/__init__.py:578",
        "reproduced": singletons > 0 or relabel_flips > 0,
        "evidence": {
            "states_checked": mc_checked,
            "singleton_wins": singletons,
            "relabeling_flips": relabel_flips,
            "null_phi_structure_returns": null_mc_returns,
        },
    })

    # PYPHI-GRID-07: NullPhiStructure missing .node_indices
    null_ps = new_big_phi.NullPhiStructure()
    has_node_indices = hasattr(null_ps, "node_indices")
    issues.append({
        "id": "PYPHI-GRID-07",
        "title": "NullPhiStructure lacks .node_indices attribute expected on PhiStructure",
        "file_line": "pyphi/new_big_phi/__init__.py:519-526",
        "reproduced": not has_node_indices,
        "evidence": {
            "has_node_indices": has_node_indices,
            "phi": float(null_ps.phi),
            "live_maximal_complex_null_returns": null_mc_returns,
        },
    })

    # PYPHI-GRID-08: ExplicitTPM.conditionally_independent() ValueError on valid TPM
    ci_error_type = None
    ci_error_msg = None
    try:
        ExplicitTPM(tpm_sp).conditionally_independent()
    except Exception as exc:
        ci_error_type = type(exc).__name__
        ci_error_msg = str(exc)
    issues.append({
        "id": "PYPHI-GRID-08",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid state-by-node TPM",
        "file_line": "pyphi/tpm.py:329-347",
        "reproduced": ci_error_type == "ValueError",
        "evidence": {
            "exception_type": ci_error_type,
            "message": ci_error_msg,
        },
    })

    # PYPHI-GRID-09: StateUnreachableError pickle message doubling (direct + ProcessPoolExecutor)
    err = exceptions.StateUnreachableError((0, 0, 0, 1))
    orig_len = len(str(err))
    unpickled = pickle.loads(pickle.dumps(err))
    unpickled_len = len(str(unpickled))
    live_pool_doubled = False
    live_pool_msg = None
    with ProcessPoolExecutor(max_workers=1) as pool:
        fut = pool.submit(_worker_raise_unreachable, (1.0, 0.0, "AND"))
        try:
            fut.result()
        except exceptions.StateUnreachableError as exc:
            live_pool_msg = str(exc)
            live_pool_doubled = len(live_pool_msg) > orig_len
    issues.append({
        "id": "PYPHI-GRID-09",
        "title": "StateUnreachableError duplicates its message on pickle / ProcessPoolExecutor transfer",
        "file_line": "pyphi/exceptions.py:13-19",
        "reproduced": unpickled_len > orig_len and live_pool_doubled,
        "evidence": {
            "orig_len": orig_len,
            "unpickled_len": unpickled_len,
            "orig_msg": str(err),
            "unpickled_msg": str(unpickled),
            "live_pool_doubled": live_pool_doubled,
            "live_pool_len": len(live_pool_msg) if live_pool_msg else 0,
        },
    })

    # PYPHI-GRID-10: partition._cut_matrices(4, symmetric=True) asymmetry
    mats = list(partition._cut_matrices(4, symmetric=True))
    asymmetric_count = sum(1 for m in mats if not np.array_equal(m, m.T))
    issues.append({
        "id": "PYPHI-GRID-10",
        "title": "partition._cut_matrices(4, symmetric=True) returns asymmetric cut matrices",
        "file_line": "pyphi/partition.py:721",
        "reproduced": asymmetric_count > 0,
        "evidence": {
            "total_matrices": len(mats),
            "asymmetric_matrices": asymmetric_count,
        },
    })

    reproduced_count = sum(1 for item in issues if item["reproduced"])
    return {
        "total_probes": len(issues),
        "reproduced_count": reproduced_count,
        "issues": issues,
    }


def evaluate_hypotheses(
    cells_by_key: dict[tuple[float, float, str, float], dict[str, Any]],
    audit: dict[str, Any],
    quick: bool = False,
) -> dict[str, Any]:
    """Evaluate pre-registered H1-H6 verdicts strictly from exact results."""
    # H1: At (1.0, 0.0, 0.05), {A, R} uniquely wins 16/16 across AND, XOR, MAJ,
    # H=0, G=0, mean_phi4 == 0
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        c = cells_by_key[(1.0, 0.0, rule, 0.05)]
        ok = (
            c["unique_winner_counts"].get("AR", 0) == 16
            and c["node_inclusion_strict"]["H"] == 0.0
            and c["node_inclusion_strict"]["G"] == 0.0
            and c["mean_phi4"] == 0.0
        )
        h1_details[rule] = {
            "unique_AR": c["unique_winner_counts"].get("AR", 0),
            "reachable": c["reachable_states"],
            "H_incl": c["node_inclusion_strict"]["H"],
            "G_incl": c["node_inclusion_strict"]["G"],
            "mean_phi4": c["mean_phi4"],
            "pass": ok,
        }
        h1_ok = h1_ok and ok

    # H2: At (1.0, 1.0, 0.05), both H and G > 50% in AND, XOR, MAJ
    h2_details = {}
    h2_ok = True
    for rule in RULES:
        c = cells_by_key[(1.0, 1.0, rule, 0.05)]
        h_in = c["node_inclusion_strict"]["H"]
        g_in = c["node_inclusion_strict"]["G"]
        ok = h_in > 0.50 and g_in > 0.50
        h2_details[rule] = {"H_incl": h_in, "G_incl": g_in, "positive_states": c["positive_states"], "pass": ok}
        h2_ok = h2_ok and ok

    # H3: At (1.0, 1.0, 0.05), XOR unique 4-node >= 80% of pos states, AND & MAJ < 50%
    h3_details = {}
    for rule in RULES:
        c = cells_by_key[(1.0, 1.0, rule, 0.05)]
        h3_details[rule] = {
            "unique_4node_rate_pos": c["unique_4node_rate_pos"],
            "unique_4node_count": c["unique_winner_counts"].get("HGAR", 0),
            "positive_states": c["positive_states"],
            "mean_phi4": c["mean_phi4"],
        }
    h3_ok = (
        h3_details["XOR"]["unique_4node_rate_pos"] >= 0.80
        and h3_details["AND"]["unique_4node_rate_pos"] < 0.50
        and h3_details["MAJ"]["unique_4node_rate_pos"] < 0.50
    )

    # H4: Main-grid mean clamped phi4 orders XOR > AND > MAJ, and o=0.0 H incl monotonically decreases 100% -> 0%
    if not quick:
        rule_mean_phi4 = {}
        o0_mono = {}
        for rule in RULES:
            vals = [
                cells_by_key[(a, o, rule, 0.05)]["mean_phi4"]
                for a in GRID_LEVELS
                for o in GRID_LEVELS
            ]
            rule_mean_phi4[rule] = float(np.mean(vals))
            seq = [cells_by_key[(a, 0.0, rule, 0.05)]["node_inclusion_strict"]["H"] for a in GRID_LEVELS]
            mono = (
                abs(seq[0] - 1.0) < 1e-12
                and abs(seq[-1] - 0.0) < 1e-12
                and all(seq[i] >= seq[i + 1] - 1e-12 for i in range(len(seq) - 1))
            )
            o0_mono[rule] = {"seq": seq, "monotone": mono}
        order_ok = rule_mean_phi4["XOR"] > rule_mean_phi4["AND"] > rule_mean_phi4["MAJ"]
        h4_ok = order_ok and all(v["monotone"] for v in o0_mono.values())
        h4_details = {"rule_mean_phi4": rule_mean_phi4, "order_ok": order_ok, "o0_mono": o0_mono}
    else:
        h4_ok = None
        h4_details = {"note": "full-grid check skipped in --quick"}

    # H5: Noise monotonicity across 12 anchor curves
    if not quick:
        curves = {}
        h5_ok = True
        for a, o in ANCHOR_CORNERS:
            for rule in RULES:
                seq = [cells_by_key[(a, o, rule, eps)]["mean_max_phi"] for eps in NOISE_LEVELS]
                mono = (
                    all(seq[i] >= seq[i + 1] - 1e-9 for i in range(len(seq) - 1))
                    and seq[-1] == 0.0
                )
                key = f"({a},{o})_{rule}"
                curves[key] = {"seq": seq, "monotone": mono}
                h5_ok = h5_ok and mono
        h5_details = {
            "total_curves": len(curves),
            "monotone_curves": sum(1 for v in curves.values() if v["monotone"]),
            "curves": curves,
        }
    else:
        h5_ok = None
        h5_details = {"note": "full noise sweep skipped in --quick"}

    # H6: >= 6 reproduced upstream PyPhi 4.0 defects
    h6_ok = audit["reproduced_count"] >= 6
    h6_details = {
        "reproduced_count": audit["reproduced_count"],
        "total_probes": audit["total_probes"],
    }

    return {
        "H1": {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "details": h1_details},
        "H2": {"verdict": "SUPPORTED" if h2_ok else "REFUTED", "details": h2_details},
        "H3": {"verdict": "SUPPORTED" if h3_ok else "REFUTED", "details": h3_details},
        "H4": {"verdict": ("SUPPORTED" if h4_ok else "REFUTED") if h4_ok is not None else "SKIPPED_QUICK", "details": h4_details},
        "H5": {"verdict": ("SUPPORTED" if h5_ok else "REFUTED") if h5_ok is not None else "SKIPPED_QUICK", "details": h5_details},
        "H6": {"verdict": "SUPPORTED" if h6_ok else "REFUTED", "details": h6_details},
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Electric Grid Demand-Response IIT 4.0 Study (n=4)")
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (default: 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification subset (< 45 s)")
    args = parser.parse_args()

    t_start = time.perf_counter()
    sha_before = pyphi_tree_sha256()

    # Build unique cell list
    if args.quick:
        # 12 anchor cells at eps=0.05 + 3 at eps=0.50 = 15 cells
        tasks: list[tuple[float, float, str, float]] = []
        for a, o in ANCHOR_CORNERS:
            for rule in RULES:
                tasks.append((a, o, rule, 0.05))
        for rule in RULES:
            tasks.append((1.0, 1.0, rule, 0.50))
    else:
        task_set: set[tuple[float, float, str, float]] = set()
        # 75 main-grid cells at eps = 0.05
        for a in GRID_LEVELS:
            for o in GRID_LEVELS:
                for rule in RULES:
                    task_set.add((a, o, rule, 0.05))
        # Noise sweep on 4 anchors x 3 rules x 5 eps (48 new unique cells)
        for a, o in ANCHOR_CORNERS:
            for rule in RULES:
                for eps in NOISE_LEVELS:
                    task_set.add((a, o, rule, eps))
        # Deterministic corners at eps = 0.0 (12 unique cells)
        for a, o in ANCHOR_CORNERS:
            for rule in RULES:
                task_set.add((a, o, rule, 0.0))
        tasks = sorted(task_set)

    jobs = max(1, min(args.jobs, 2))
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        cell_results = list(pool.map(_worker_eval_cell, tasks))

    cells_by_key = {
        (c["a"], c["o"], c["rule"], c["eps"]): c for c in cell_results
    }
    cells_main = [c for c in cell_results if c["eps"] == 0.05]

    # Controls
    c1 = run_control_c1()
    c2_tasks = [
        (a, o, rule, 0.05)
        for a, o in (ANCHOR_CORNERS if not args.quick else ((1.0, 0.0), (1.0, 1.0)))
        for rule in RULES
    ]
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        c2_results = list(pool.map(_worker_c2_pair, c2_tasks))

    c3_cells = [c for c in cell_results if c["eps"] == 0.50]
    c3 = {
        "cells_checked": len(c3_cells),
        "max_mean_max_phi": max((c["mean_max_phi"] for c in c3_cells), default=0.0),
        "max_cm_edges": max((c["cm_edges"] for c in c3_cells), default=0),
        "passed": len(c3_cells) > 0 and all(c["mean_max_phi"] == 0.0 and c["cm_edges"] == 0 for c in c3_cells),
    }

    audit = run_pyphi_audit(cells_main, cell_results, c2_results, quick=args.quick)
    hypotheses = evaluate_hypotheses(cells_by_key, audit, quick=args.quick)

    sha_after = pyphi_tree_sha256()
    pyphi_immutable = sha_before["sha256"] == sha_after["sha256"] and sha_before["file_count"] == 77

    elapsed = time.perf_counter() - t_start

    summary = {
        "study": "algorithmic_electric_grid_demand_response_n4",
        "mode": "quick" if args.quick else "full",
        "elapsed_sec": round(elapsed, 2),
        "unique_cells": len(cell_results),
        "total_sweep_sia_calls": sum(c["sia_calls"] for c in cell_results),
        "pyphi_integrity": {
            "file_count": sha_before["file_count"],
            "sha256_before": sha_before["sha256"],
            "sha256_after": sha_after["sha256"],
            "immutable": pyphi_immutable,
        },
        "controls": {
            "C1_decoupled_null": c1,
            "C2_node_relabeling": {
                "anchors_checked": len(c2_results),
                "total_comparisons": sum(r["comparisons"] for r in c2_results),
                "max_tpm_iso_err": max(r["tpm_iso_err"] for r in c2_results),
                "raw_asymmetries": sum(r["raw_asym"] for r in c2_results),
                "max_raw_diff": max(r["max_raw_diff"] for r in c2_results),
                "clamped_asymmetries": sum(r["clamped_asym"] for r in c2_results),
                "max_clamped_diff": max(r["max_clamped_diff"] for r in c2_results),
                "clamped_invariant": sum(r["clamped_asym"] for r in c2_results) == 0,
            },
            "C3_noise_collapse": c3,
        },
        "hypotheses": hypotheses,
        "pyphi_audit_summary": {
            "reproduced_count": audit["reproduced_count"],
            "total_probes": audit["total_probes"],
        },
    }

    if not args.quick:
        out_dir = pathlib.Path(__file__).resolve().parent / "results"
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (out_dir / "cells.json").write_text(json.dumps(cell_results, indent=2) + "\n")
        (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    # Crisp stdout summary (used by ci/reproduce.py)
    print(f"MODE: {'quick' if args.quick else 'full'} | CELLS: {len(cell_results)} | SIA_CALLS: {summary['total_sweep_sia_calls']} | ELAPSED: {elapsed:.2f}s")
    print(f"PYPHI_INTEGRITY: files={sha_before['file_count']} immutable={pyphi_immutable} sha256={sha_before['sha256'][:16]}")
    print(f"C1_DECOUPLED_NULL: calls={c1['calls']} max_clamped={c1['max_clamped_phi']:.6f} PASS={c1['passed']}")
    c2s = summary["controls"]["C2_node_relabeling"]
    print(f"C2_RELABELING: comp={c2s['total_comparisons']} tpm_err={c2s['max_tpm_iso_err']:.1f} raw_asym={c2s['raw_asymmetries']} clamped_asym={c2s['clamped_asymmetries']}")
    print(f"C3_NOISE_COLLAPSE: cells={c3['cells_checked']} max_phi={c3['max_mean_max_phi']:.6f} PASS={c3['passed']}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{hk}: {hypotheses[hk]['verdict']}")
    print(f"PYPHI_AUDIT: reproduced={audit['reproduced_count']}/{audit['total_probes']}")
    # Anchor exact values for CI pinning
    for rule in RULES:
        c10 = cells_by_key[(1.0, 0.0, rule, 0.05)]
        c11 = cells_by_key[(1.0, 1.0, rule, 0.05)]
        print(
            f"ANCHOR_{rule}: (1,0)_AR={c10['unique_winner_counts'].get('AR', 0)}/16 "
            f"(1,1)_H={c11['node_inclusion_strict']['H']:.4f} "
            f"(1,1)_G={c11['node_inclusion_strict']['G']:.4f} "
            f"(1,1)_4node={c11['unique_4node_rate_pos']:.4f} "
            f"(1,1)_phi4={c11['mean_phi4']:.6f}"
        )


if __name__ == "__main__":
    main()
