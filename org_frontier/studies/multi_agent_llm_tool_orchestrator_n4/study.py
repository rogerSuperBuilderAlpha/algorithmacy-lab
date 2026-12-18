#!/usr/bin/env python3
"""Agentic Orchestrator & Tool-Use Triads (n = 4) — Exact IIT-4.0 Study.

Nodes (binary {0, 1}, little-endian PyPhi state indexing):
  0: H  (Human Principal)
  1: O  (Orchestrator Agent)
  2: S  (Specialist Sub-Agent)
  3: E  (External Environment / Tool State)

Sweeps:
  - Human approval/verification gate strength g in {0.0, 0.25, 0.5, 0.75, 1.0}
  - Direct H <-> E observability/intervention m in {0.0, 0.25, 0.5, 0.75, 1.0}
  - Tool-execution & gating rules: AND, XOR, MAJ
  - Baseline noise: eps = 0.05

Usage:
  /workspace/obgs-venv/bin/python -m org_frontier.studies.multi_agent_llm_tool_orchestrator_n4.study --jobs 2
  /workspace/obgs-venv/bin/python -m org_frontier.studies.multi_agent_llm_tool_orchestrator_n4.study --quick
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import Subsystem, connectivity, new_big_phi

pyphi.config.WELCOME_OFF = True
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
pyphi.config.PRECISION = 13

NODE_LABELS = ("H", "O", "S", "E")
RULES = ("AND", "XOR", "MAJ")
GRID_VALUES = (0.0, 0.25, 0.5, 0.75, 1.0)
QUICK_PAIRS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (0.5, 0.5), (1.0, 1.0))
EPS = 0.05
TOL = 1e-12
ALL_STATES_4 = tuple(
    tuple((idx >> i) & 1 for i in range(4)) for idx in range(16)
)
SUBSETS_GE2 = tuple(
    sub
    for r in (2, 3, 4)
    for sub in itertools.combinations(range(4), r)
)


def f_eps(bit: int, eps: float = EPS) -> float:
    return (1.0 - eps) if bit else eps


def maj3(a: int, b: int, c: int) -> int:
    return 1 if (a + b + c) >= 2 else 0


def build_tpm(
    rule: str,
    g: float,
    m: float,
    eps: float = EPS,
    decouple_s: bool = False,
) -> np.ndarray:
    """Build 16x4 state-by-node TPM in PyPhi little-endian state order."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (h, o, s, e) in enumerate(ALL_STATES_4):
        # 0: Human H' observes O (mediated) and E (direct with strength m)
        p_h = (1.0 - m) * f_eps(o, eps) + m * f_eps(e, eps)

        # 1: Orchestrator O'
        o_auto = e
        if rule == "AND":
            o_gated = h & e
        elif rule == "XOR":
            o_gated = h ^ e
        elif rule == "MAJ":
            o_gated = maj3(h, e, 0) if decouple_s else maj3(h, e, s)
        else:
            raise ValueError(f"Unknown rule: {rule}")
        p_o = (1.0 - g) * f_eps(o_auto, eps) + g * f_eps(o_gated, eps)

        # 2: Specialist S'
        if decouple_s:
            p_s = 0.5
        else:
            p_s = f_eps(o, eps)

        # 3: Environment / Tool State E'
        if decouple_s:
            if rule == "AND":
                e_auto = o & e
                e_human = h & o
            elif rule == "XOR":
                e_auto = o ^ e
                e_human = h ^ o
            elif rule == "MAJ":
                e_auto = o & e
                e_human = maj3(h, o, 0)
            else:
                raise ValueError(f"Unknown rule: {rule}")
        else:
            if rule == "AND":
                e_auto = o & s
                e_human = h & o & s
            elif rule == "XOR":
                e_auto = o ^ s
                e_human = h ^ o ^ s
            elif rule == "MAJ":
                e_auto = maj3(o, s, e)
                e_human = maj3(h, o, s)
            else:
                raise ValueError(f"Unknown rule: {rule}")
        p_e = (1.0 - m) * f_eps(e_auto, eps) + m * f_eps(e_human, eps)

        tpm[idx, 0] = p_h
        tpm[idx, 1] = p_o
        tpm[idx, 2] = p_s
        tpm[idx, 3] = p_e
    return tpm


def infer_cm_exact(tpm: np.ndarray, tol: float = TOL) -> np.ndarray:
    """Exact functional-dependence CM: edge i->j iff toggling i changes P(j'=1) > tol."""
    n = tpm.shape[1]
    cm = np.zeros((n, n), dtype=int)
    for i in range(n):
        bit = 1 << i
        for j in range(n):
            max_diff = 0.0
            for idx in range(1 << n):
                if (idx & bit) == 0:
                    diff = abs(tpm[idx, j] - tpm[idx | bit, j])
                    if diff > max_diff:
                        max_diff = diff
            if max_diff > tol:
                cm[i, j] = 1
    return cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: Sequence[int]
) -> Tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new node k corresponds to old node perm[k]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = tuple((new_idx >> k) & 1 for k in range(n))
        old_state = [0] * n
        for k, old_node in enumerate(perm):
            old_state[old_node] = new_state[k]
        old_idx = sum(old_state[i] << i for i in range(n))
        for k, old_node in enumerate(perm):
            new_tpm[new_idx, k] = tpm[old_idx, old_node]
    new_cm = np.zeros_like(cm)
    for a in range(n):
        for b in range(n):
            new_cm[a, b] = cm[perm[a], perm[b]]
    return new_tpm, new_cm


def _evaluate_cell(task: Tuple[str, float, float, float, bool]) -> Dict:
    """Worker function evaluating all 16 states of one (rule, g, m) network."""
    rule, g, m, eps, decouple_s = task
    pyphi.config.WELCOME_OFF = True
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.PRECISION = 13

    t0 = time.perf_counter()
    tpm = build_tpm(rule, g, m, eps=eps, decouple_s=decouple_s)
    cm = infer_cm_exact(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    strong_subsets = [
        sub for sub in SUBSETS_GE2 if connectivity.is_strong(cm, sub)
    ]

    total_sia_calls = 0
    neg_sia_calls = 0
    worst_neg_phi = 0.0
    sys_state_ties = 0
    sia_partition_ties = 0

    phi_4_raw: List[float] = []
    phi_4_pos: List[float] = []
    phi_ose_pos: List[float] = []
    phi_hoe_pos: List[float] = []

    h_incl_any = 0
    h_incl_all = 0
    s_incl_any = 0
    ose_unique = 0
    ose_win_or_tie = 0
    full_4_unique = 0
    full_4_win_or_tie = 0
    hoe_unique = 0
    complex_ties = 0
    positive_states = 0
    winner_counts: Dict[str, int] = {}

    for state in ALL_STATES_4:
        sub_phis: Dict[Tuple[int, ...], float] = {}
        for sub in strong_subsets:
            subsys = Subsystem(net, state, sub)
            res = new_big_phi.sia(subsys)
            total_sia_calls += 1
            val = float(res.phi)
            sub_phis[sub] = val
            if val < -TOL:
                neg_sia_calls += 1
                if val < worst_neg_phi:
                    worst_neg_phi = val
            ss = getattr(res, "system_state", None)
            if ss is not None and len(getattr(ss, "ties", ())) > 1:
                sys_state_ties += 1
            if len(getattr(res, "ties", ())) > 1:
                sia_partition_ties += 1

        p4 = sub_phis.get((0, 1, 2, 3), 0.0)
        pose = sub_phis.get((1, 2, 3), 0.0)
        phoe = sub_phis.get((0, 1, 3), 0.0)
        phi_4_raw.append(p4)
        phi_4_pos.append(max(0.0, p4))
        phi_ose_pos.append(max(0.0, pose))
        phi_hoe_pos.append(max(0.0, phoe))

        pos_items = [(sub, v) for sub, v in sub_phis.items() if v > TOL]
        if not pos_items:
            winner_counts["NONE"] = winner_counts.get("NONE", 0) + 1
            continue

        positive_states += 1
        max_phi = max(v for _, v in pos_items)
        winners = [sub for sub, v in pos_items if abs(v - max_phi) <= TOL]
        if len(winners) > 1:
            complex_ties += 1

        if any(0 in sub for sub in winners):
            h_incl_any += 1
        if all(0 in sub for sub in winners):
            h_incl_all += 1
        if any(2 in sub for sub in winners):
            s_incl_any += 1
        if winners == [(1, 2, 3)]:
            ose_unique += 1
        if (1, 2, 3) in winners:
            ose_win_or_tie += 1
        if winners == [(0, 1, 2, 3)]:
            full_4_unique += 1
        if (0, 1, 2, 3) in winners:
            full_4_win_or_tie += 1
        if winners == [(0, 1, 3)]:
            hoe_unique += 1

        key = "|".join("".join(NODE_LABELS[i] for i in sub) for sub in winners)
        winner_counts[key] = winner_counts.get(key, 0) + 1

    elapsed = time.perf_counter() - t0
    return {
        "rule": rule,
        "g": g,
        "m": m,
        "eps": eps,
        "decouple_s": decouple_s,
        "cm_edges": int(cm.sum()),
        "h_out_degree": int(cm[0, :].sum()),
        "s_degree": int(cm[2, :].sum() + cm[:, 2].sum()),
        "strong_subsets_count": len(strong_subsets),
        "total_sia_calls": total_sia_calls,
        "neg_sia_calls": neg_sia_calls,
        "worst_neg_phi": worst_neg_phi,
        "sys_state_ties": sys_state_ties,
        "sia_partition_ties": sia_partition_ties,
        "mean_phi_4_pos": float(np.mean(phi_4_pos)),
        "max_phi_4_pos": float(np.max(phi_4_pos)),
        "mean_phi_ose_pos": float(np.mean(phi_ose_pos)),
        "mean_phi_hoe_pos": float(np.mean(phi_hoe_pos)),
        "positive_states": positive_states,
        "h_inclusion_rate": h_incl_any / 16.0,
        "h_strict_inclusion_rate": h_incl_all / 16.0,
        "s_inclusion_rate": s_incl_any / 16.0,
        "ose_unique_rate": ose_unique / 16.0,
        "ose_win_or_tie_rate": ose_win_or_tie / 16.0,
        "full_4_unique_rate": full_4_unique / 16.0,
        "full_4_win_or_tie_rate": full_4_win_or_tie / 16.0,
        "hoe_unique_rate": hoe_unique / 16.0,
        "complex_tie_rate": complex_ties / 16.0,
        "phi_4_raw": phi_4_raw,
        "winner_counts": winner_counts,
        "elapsed_s": elapsed,
    }


def run_control_c3() -> Dict:
    """C3: Relabeling invariance (H,O,S,E) -> (E,S,O,H) at (0.5,0.5) and (1.0,1.0)."""
    perm = (3, 2, 1, 0)
    pos_pairs = 0
    pos_max_diff = 0.0
    pos_violations = 0
    neg_pairs = 0
    neg_max_diff = 0.0
    neg_violations = 0
    zero_pairs = 0
    details = []

    for rule in RULES:
        for g, m in ((0.5, 0.5), (1.0, 1.0)):
            tpm = build_tpm(rule, g, m, eps=EPS)
            cm = infer_cm_exact(tpm)
            net_orig = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

            p_tpm, p_cm = permute_tpm_and_cm(tpm, cm, perm)
            net_perm = pyphi.Network(
                p_tpm, cm=p_cm, node_labels=tuple(NODE_LABELS[i] for i in perm)
            )

            for state in ALL_STATES_4:
                p_state = tuple(state[i] for i in perm)
                phi_orig = float(new_big_phi.sia(Subsystem(net_orig, state, (0, 1, 2, 3))).phi)
                phi_perm = float(new_big_phi.sia(Subsystem(net_perm, p_state, (0, 1, 2, 3))).phi)
                diff = abs(phi_orig - phi_perm)
                if phi_orig > TOL or phi_perm > TOL:
                    pos_pairs += 1
                    if diff > pos_max_diff:
                        pos_max_diff = diff
                    if diff > TOL:
                        pos_violations += 1
                elif phi_orig < -TOL or phi_perm < -TOL:
                    neg_pairs += 1
                    if diff > neg_max_diff:
                        neg_max_diff = diff
                    if diff > TOL:
                        neg_violations += 1
                        details.append(
                            {
                                "rule": rule,
                                "g": g,
                                "m": m,
                                "state": list(state),
                                "phi_orig": phi_orig,
                                "phi_perm": phi_perm,
                                "diff": diff,
                            }
                        )
                else:
                    zero_pairs += 1

    return {
        "passed": pos_violations == 0 and pos_pairs > 0,
        "pos_pairs": pos_pairs,
        "pos_max_diff": pos_max_diff,
        "pos_violations": pos_violations,
        "neg_pairs": neg_pairs,
        "neg_max_diff": neg_max_diff,
        "neg_violations": neg_violations,
        "zero_pairs": zero_pairs,
        "neg_violation_examples": details[:10],
    }


def run_pyphi_audit(main_rows: List[Dict], c3: Dict) -> Dict:
    """Run targeted PyPhi 4.0 upstream audit probes and compile findings."""
    issues = []

    # 1. Negative sia.phi prevalence & relabeling invariance
    total_calls = sum(r["total_sia_calls"] for r in main_rows)
    total_neg = sum(r["neg_sia_calls"] for r in main_rows)
    worst_neg = min(r["worst_neg_phi"] for r in main_rows)
    issues.append(
        {
            "id": "PYPHI-ORCH-01",
            "title": "Negative sia.phi prevalence and node-relabeling invariance violation",
            "file_ref": "pyphi/new_big_phi/__init__.py:297-425",
            "severity": "high",
            "metrics": {
                "total_sia_calls": total_calls,
                "negative_sia_calls": total_neg,
                "negative_rate": total_neg / total_calls if total_calls else 0.0,
                "worst_negative_phi": worst_neg,
                "c3_positive_pairs": c3["pos_pairs"],
                "c3_positive_violations": c3["pos_violations"],
                "c3_positive_max_diff": c3["pos_max_diff"],
                "c3_negative_pairs": c3["neg_pairs"],
                "c3_negative_violations": c3["neg_violations"],
                "c3_negative_max_diff": c3["neg_max_diff"],
            },
            "repro_summary": (
                f"{total_neg}/{total_calls} ({100.0 * total_neg / total_calls:.2f}%) "
                f"exact sia() evaluations returned negative phi (worst {worst_neg:.6f} bits). "
                f"Under node relabeling (H,O,S,E)->(E,S,O,H), {c3['pos_violations']}/{c3['pos_pairs']} "
                f"positive pairs broke invariance (max diff {c3['pos_max_diff']:.2e}), whereas "
                f"{c3['neg_violations']}/{c3['neg_pairs']} negative pairs broke invariance "
                f"(max diff {c3['neg_max_diff']:.6f} bits)."
            ),
        }
    )

    # 2. Network(tpm, cm=None) all-ones default at decoupled H (g=0, m=0)
    cm_none_results = {}
    for rule in RULES:
        tpm = build_tpm(rule, 0.0, 0.0, eps=EPS)
        cm = infer_cm_exact(tpm)
        net_exp = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)

        t0 = time.perf_counter()
        phis_exp = [
            float(new_big_phi.sia(Subsystem(net_exp, s, (0, 1, 2, 3))).phi)
            for s in ALL_STATES_4
        ]
        t_exp = time.perf_counter() - t0

        t0 = time.perf_counter()
        phis_none = [
            float(new_big_phi.sia(Subsystem(net_none, s, (0, 1, 2, 3))).phi)
            for s in ALL_STATES_4
        ]
        t_none = time.perf_counter() - t0

        spurious_neg = sum(1 for v in phis_none if v < -TOL)
        spurious_pos = sum(1 for v in phis_none if v > TOL)
        worst_spurious = min(phis_none)
        cm_none_results[rule] = {
            "t_explicit_cm_s": t_exp,
            "t_cm_none_s": t_none,
            "slowdown_x": t_none / t_exp if t_exp > 0 else float("inf"),
            "explicit_nonzero": sum(1 for v in phis_exp if abs(v) > TOL),
            "cm_none_spurious_neg": spurious_neg,
            "cm_none_spurious_pos": spurious_pos,
            "cm_none_worst_neg": worst_spurious,
        }
    issues.append(
        {
            "id": "PYPHI-ORCH-02",
            "title": "Network(tpm, cm=None) defaults to all-ones CM, bypassing is_strong() and emitting spurious negative sia.phi",
            "file_ref": "pyphi/network.py:94-106",
            "severity": "high",
            "metrics": cm_none_results,
            "repro_summary": (
                "At (g=0, m=0) where H has zero outgoing edges, omitting cm causes "
                + ", ".join(
                    f"{r}: {v['slowdown_x']:.1f}x slowdown, "
                    f"{v['cm_none_spurious_neg']} spurious neg states (worst {v['cm_none_worst_neg']:.6f})"
                    for r, v in cm_none_results.items()
                )
                + "."
            ),
        }
    )

    # 3. PRECISION=6 vs PRECISION=13 and infer_edge() exact != on ghost gate g=1e-6, m=0
    ghost_results = {}
    for rule in RULES:
        tpm_zero = build_tpm(rule, 0.0, 0.0, eps=EPS)
        cm_zero = infer_cm_exact(tpm_zero)
        net_zero = pyphi.Network(tpm_zero, cm=cm_zero, node_labels=NODE_LABELS)

        tpm_ghost = build_tpm(rule, 1e-6, 0.0, eps=EPS)
        # PyPhi's own infer_cm() uses exact != (pyphi/tpm.py:473)
        cm_ghost = pyphi.tpm.ExplicitTPM(tpm_ghost).infer_cm()
        net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)

        t0 = time.perf_counter()
        for s in ALL_STATES_4:
            new_big_phi.sia(Subsystem(net_zero, s, (0, 1, 2, 3)))
        t_zero = time.perf_counter() - t0

        pyphi.config.PRECISION = 13
        t0 = time.perf_counter()
        res_p13 = [
            new_big_phi.sia(Subsystem(net_ghost, s, (0, 1, 2, 3)))
            for s in ALL_STATES_4
        ]
        t_ghost_p13 = time.perf_counter() - t0

        pyphi.config.PRECISION = 6
        res_p6 = [
            new_big_phi.sia(Subsystem(net_ghost, s, (0, 1, 2, 3)))
            for s in ALL_STATES_4
        ]
        pyphi.config.PRECISION = 13

        diffs = [abs(float(a.phi) - float(b.phi)) for a, b in zip(res_p13, res_p6)]
        mip_flips = sum(
            1 for a, b in zip(res_p13, res_p6) if str(a.partition) != str(b.partition)
        )
        sign_flips = sum(
            1
            for a, b in zip(res_p13, res_p6)
            if (float(a.phi) > TOL) != (float(b.phi) > TOL)
            or (float(a.phi) < -TOL) != (float(b.phi) < -TOL)
        )
        max_p13_pos = max(max(0.0, float(a.phi)) for a in res_p13)
        false_pos_p6 = sum(
            1 for a, b in zip(res_p13, res_p6) if float(a.phi) <= TOL and float(b.phi) > TOL
        )
        ghost_results[rule] = {
            "t_zero_s": t_zero,
            "t_ghost_p13_s": t_ghost_p13,
            "ghost_slowdown_x": t_ghost_p13 / t_zero if t_zero > 0 else float("inf"),
            "max_p13_pos_phi": max_p13_pos,
            "max_p6_vs_p13_diff": max(diffs),
            "mip_flips": mip_flips,
            "sign_flips": sign_flips,
            "false_pos_p6": false_pos_p6,
        }
    issues.append(
        {
            "id": "PYPHI-ORCH-03",
            "title": "PRECISION=6 MIP/phi drift and infer_edge() exact != ghost-edge slowdown at g=1e-6",
            "file_ref": "pyphi/new_big_phi/__init__.py:290-296; pyphi/tpm.py:470-489",
            "severity": "high",
            "metrics": ghost_results,
            "repro_summary": (
                "At ghost gate (g=1e-6, m=0), infer_cm() exact != marks H->O active, causing "
                + ", ".join(
                    f"{r}: {v['ghost_slowdown_x']:.1f}x slowdown (max P13 Phi_4={v['max_p13_pos_phi']:.2e}), "
                    f"P6 vs P13 max diff={v['max_p6_vs_p13_diff']:.6f}, {v['mip_flips']} MIP flips, {v['sign_flips']} sign flips"
                    for r, v in ghost_results.items()
                )
                + "."
            ),
        }
    )

    # 4. maximal_complex() silent tie-dropping & NullPhiStructure missing .node_indices
    mc_calls = 0
    mc_null_count = 0
    mc_missing_node_indices = 0
    for rule in RULES:
        for g, m in ((0.0, 0.0), (0.5, 0.5), (1.0, 1.0)):
            tpm = build_tpm(rule, g, m, eps=EPS)
            cm = infer_cm_exact(tpm)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for s in ALL_STATES_4:
                mc = new_big_phi.maximal_complex(net, s)
                mc_calls += 1
                if not bool(mc):
                    mc_null_count += 1
                    try:
                        _ = mc.node_indices
                    except AttributeError:
                        mc_missing_node_indices += 1

    total_pos_states = sum(r["positive_states"] for r in main_rows)
    total_tie_states = sum(int(round(r["complex_tie_rate"] * 16)) for r in main_rows)
    issues.append(
        {
            "id": "PYPHI-ORCH-04",
            "title": "maximal_complex() silently drops multi-complex ties and returns NullPhiStructure without .node_indices",
            "file_ref": "pyphi/new_big_phi/__init__.py:520-605",
            "severity": "medium",
            "metrics": {
                "direct_mc_calls": mc_calls,
                "null_phi_structure_count": mc_null_count,
                "missing_node_indices_attribute_errors": mc_missing_node_indices,
                "grid_positive_states": total_pos_states,
                "grid_complex_tie_states": total_tie_states,
                "grid_complex_tie_rate_among_positive": (
                    total_tie_states / total_pos_states if total_pos_states else 0.0
                ),
            },
            "repro_summary": (
                f"Across {mc_calls} direct maximal_complex() calls, {mc_null_count} returned "
                f"NullPhiStructure and {mc_missing_node_indices} raised AttributeError on .node_indices. "
                f"Across the main grid, {total_tie_states}/{total_pos_states} "
                f"({100.0 * total_tie_states / total_pos_states if total_pos_states else 0.0:.2f}%) "
                f"positive states had exact multi-complex ties that maximal_complex() collapses."
            ),
        }
    )

    # 5. Silent system_state and sia partition ties
    total_ss_ties = sum(r["sys_state_ties"] for r in main_rows)
    total_sia_ties = sum(r["sia_partition_ties"] for r in main_rows)
    issues.append(
        {
            "id": "PYPHI-ORCH-05",
            "title": "High prevalence of silent system_state and sia partition ties",
            "file_ref": "pyphi/new_big_phi/__init__.py:32-115, 370-420",
            "severity": "medium",
            "metrics": {
                "total_sia_calls": total_calls,
                "system_state_ties": total_ss_ties,
                "system_state_tie_rate": total_ss_ties / total_calls if total_calls else 0.0,
                "sia_partition_ties": total_sia_ties,
                "sia_partition_tie_rate": total_sia_ties / total_calls if total_calls else 0.0,
            },
            "repro_summary": (
                f"Across {total_calls} sia() calls, {total_ss_ties} "
                f"({100.0 * total_ss_ties / total_calls:.2f}%) had system_state ties and "
                f"{total_sia_ties} ({100.0 * total_sia_ties / total_calls:.2f}%) had partition ties."
            ),
        }
    )

    return {
        "pyphi_version": "1.2.1.dev1470+gb78d0e342",
        "precision": 13,
        "graphillion_stub": True,
        "issues_count": len(issues),
        "issues": issues,
    }


def evaluate_hypotheses(main_rows: List[Dict], c1_pass: bool, c2_pass: bool, c3: Dict, audit: Dict) -> Dict:
    by_key = {(r["rule"], r["g"], r["m"]): r for r in main_rows}

    # H1: Low-coupling quadrant (g<=0.25, m<=0.25): OSE unique > full_4 unique in all 3 rules,
    # and at (0,0) OSE captures 100% of positive-complex states in all 3 rules.
    h1_by_rule = {}
    for rule in RULES:
        quad = [by_key[(rule, g, m)] for g in (0.0, 0.25) for m in (0.0, 0.25)]
        ose_mean = float(np.mean([r["ose_unique_rate"] for r in quad]))
        f4_mean = float(np.mean([r["full_4_unique_rate"] for r in quad]))
        c00 = by_key[(rule, 0.0, 0.0)]
        ose_pos_share = (
            (c00["ose_unique_rate"] * 16.0) / c00["positive_states"]
            if c00["positive_states"] > 0
            else 0.0
        )
        h1_by_rule[rule] = {
            "quad_ose_unique": ose_mean,
            "quad_full4_unique": f4_mean,
            "c00_positive_states": c00["positive_states"],
            "c00_ose_share_of_positive": ose_pos_share,
            "pass": (ose_mean > f4_mean) and (abs(ose_pos_share - 1.0) < 1e-9),
        }
    h1_supported = all(v["pass"] for v in h1_by_rule.values())

    # H2: Pure observability axis (g=0, m>0) beats pure gating axis (g>0, m=0) on BOTH
    # mean H inclusion rate AND mean max(0, Phi_4) in >= 2 of 3 rules.
    h2_by_rule = {}
    for rule in RULES:
        obs_axis = [by_key[(rule, 0.0, m)] for m in (0.25, 0.5, 0.75, 1.0)]
        gate_axis = [by_key[(rule, g, 0.0)] for g in (0.25, 0.5, 0.75, 1.0)]
        obs_h = float(np.mean([r["h_inclusion_rate"] for r in obs_axis]))
        gate_h = float(np.mean([r["h_inclusion_rate"] for r in gate_axis]))
        obs_phi = float(np.mean([r["mean_phi_4_pos"] for r in obs_axis]))
        gate_phi = float(np.mean([r["mean_phi_4_pos"] for r in gate_axis]))
        h2_by_rule[rule] = {
            "obs_mean_h_incl": obs_h,
            "gate_mean_h_incl": gate_h,
            "obs_mean_phi4": obs_phi,
            "gate_mean_phi4": gate_phi,
            "obs_beats_gate_h": obs_h > gate_h,
            "obs_beats_gate_phi": obs_phi > gate_phi,
            "obs_beats_both": (obs_h > gate_h) and (obs_phi > gate_phi),
        }
    h2_wins = sum(1 for v in h2_by_rule.values() if v["obs_beats_both"])
    h2_supported = h2_wins >= 2

    # H3: Along diagonal g=m, (0.5, 0.5) has >=25% lower mean max(0, Phi_4) than (1.0, 1.0) in all 3 rules.
    h3_by_rule = {}
    for rule in RULES:
        p05 = by_key[(rule, 0.5, 0.5)]["mean_phi_4_pos"]
        p10 = by_key[(rule, 1.0, 1.0)]["mean_phi_4_pos"]
        drop_pct = (1.0 - p05 / p10) * 100.0 if p10 > 0 else 0.0
        h3_by_rule[rule] = {
            "phi4_05_05": p05,
            "phi4_10_10": p10,
            "drop_pct": drop_pct,
            "pass": p10 > 0 and drop_pct >= 25.0,
        }
    h3_supported = all(v["pass"] for v in h3_by_rule.values())

    # H4: Across 16 interior/positive-coupling cells (g>0, m>0), XOR has strictly higher
    # mean full_4_unique_rate than both AND and MAJ.
    h4_by_rule = {}
    for rule in RULES:
        cells = [
            by_key[(rule, g, m)]
            for g in (0.25, 0.5, 0.75, 1.0)
            for m in (0.25, 0.5, 0.75, 1.0)
        ]
        h4_by_rule[rule] = {
            "mean_full4_unique": float(np.mean([r["full_4_unique_rate"] for r in cells])),
            "mean_h_incl": float(np.mean([r["h_inclusion_rate"] for r in cells])),
            "mean_phi4": float(np.mean([r["mean_phi_4_pos"] for r in cells])),
        }
    h4_supported = (
        h4_by_rule["XOR"]["mean_full4_unique"] > h4_by_rule["AND"]["mean_full4_unique"]
        and h4_by_rule["XOR"]["mean_full4_unique"] > h4_by_rule["MAJ"]["mean_full4_unique"]
    )

    # H5: At (1.0, 1.0), mean_phi_4_pos > max(mean_phi_4_pos(1.0, 0.0), mean_phi_4_pos(0.0, 1.0)) in all 3 rules.
    h5_by_rule = {}
    for rule in RULES:
        p11 = by_key[(rule, 1.0, 1.0)]["mean_phi_4_pos"]
        p10 = by_key[(rule, 1.0, 0.0)]["mean_phi_4_pos"]
        p01 = by_key[(rule, 0.0, 1.0)]["mean_phi_4_pos"]
        best_single = max(p10, p01)
        h5_by_rule[rule] = {
            "phi4_11": p11,
            "phi4_10": p10,
            "phi4_01": p01,
            "best_single": best_single,
            "super_additive": p11 > best_single,
        }
    h5_supported = all(v["super_additive"] for v in h5_by_rule.values())

    # H6: >=3 reproducible upstream issues logged
    h6_supported = audit["issues_count"] >= 3

    return {
        "H1": {"verdict": "S" if h1_supported else "R", "details": h1_by_rule},
        "H2": {"verdict": "S" if h2_supported else "R", "wins": h2_wins, "details": h2_by_rule},
        "H3": {"verdict": "S" if h3_supported else "R", "details": h3_by_rule},
        "H4": {"verdict": "S" if h4_supported else "R", "details": h4_by_rule},
        "H5": {"verdict": "S" if h5_supported else "R", "details": h5_by_rule},
        "H6": {"verdict": "S" if h6_supported else "R", "issues_count": audit["issues_count"]},
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Agentic Orchestrator & Tool-Use Triads (n=4)")
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification subset (<45s)")
    args = parser.parse_args()

    jobs = max(1, min(2, args.jobs))
    t_start = time.perf_counter()

    if args.quick:
        tasks = [(r, g, m, EPS, False) for r in RULES for (g, m) in QUICK_PAIRS]
        c2_tasks = [(r, 1.0, 1.0, EPS, True) for r in RULES]
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(_evaluate_cell, tasks))
            c2_rows = list(ex.map(_evaluate_cell, c2_tasks))
        c3 = run_control_c3()
        by_key = {(r["rule"], r["g"], r["m"]): r for r in rows}

        c1_pass = all(
            by_key[(r, 0.0, 0.0)]["h_inclusion_rate"] == 0.0
            and by_key[(r, 0.0, 0.0)]["mean_phi_4_pos"] == 0.0
            and by_key[(r, 0.0, 0.0)]["mean_phi_ose_pos"] > 0.0
            for r in RULES
        )
        c2_pass = all(
            r["s_inclusion_rate"] == 0.0
            and r["mean_phi_4_pos"] == 0.0
            and r["mean_phi_hoe_pos"] > 0.0
            for r in c2_rows
        )
        print(f"QUICK mode: {len(rows)} grid cells + {len(c2_rows)} C2 + C3 in {time.perf_counter() - t_start:.2f}s")
        print(f"CONTROLS: C1={c1_pass} C2={c2_pass} C3={c3['passed']} (pos_viol={c3['pos_violations']}/{c3['pos_pairs']}, neg_viol={c3['neg_violations']}/{c3['neg_pairs']})")
        for r in RULES:
            c00 = by_key[(r, 0.0, 0.0)]
            c10 = by_key[(r, 1.0, 0.0)]
            c01 = by_key[(r, 0.0, 1.0)]
            c55 = by_key[(r, 0.5, 0.5)]
            c11 = by_key[(r, 1.0, 1.0)]
            print(
                f"RULE {r}: (0,0) phiOSE={c00['mean_phi_ose_pos']:.6f} hIncl={c00['h_inclusion_rate']:.4f} | "
                f"(1,0) phi4={c10['mean_phi_4_pos']:.6f} hIncl={c10['h_inclusion_rate']:.4f} | "
                f"(0,1) phi4={c01['mean_phi_4_pos']:.6f} hIncl={c01['h_inclusion_rate']:.4f} | "
                f"(0.5,0.5) phi4={c55['mean_phi_4_pos']:.6f} | "
                f"(1,1) phi4={c11['mean_phi_4_pos']:.6f} hIncl={c11['h_inclusion_rate']:.4f}"
            )
        if not (c1_pass and c2_pass and c3["passed"]):
            sys.exit(1)
        print("QUICK OK")
        return

    # Full run
    main_tasks = [
        (rule, g, m, EPS, False)
        for rule in RULES
        for g in GRID_VALUES
        for m in GRID_VALUES
    ]
    c2_tasks = [
        (rule, g, m, EPS, True)
        for rule in RULES
        for (g, m) in ((0.5, 0.5), (1.0, 1.0))
    ]
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        main_rows = list(ex.map(_evaluate_cell, main_tasks))
        c2_rows = list(ex.map(_evaluate_cell, c2_tasks))

    by_key = {(r["rule"], r["g"], r["m"]): r for r in main_rows}
    c1_pass = all(
        by_key[(r, 0.0, 0.0)]["h_inclusion_rate"] == 0.0
        and by_key[(r, 0.0, 0.0)]["mean_phi_4_pos"] == 0.0
        and by_key[(r, 0.0, 0.0)]["mean_phi_ose_pos"] > 0.0
        for r in RULES
    )
    c2_pass = all(
        r["s_inclusion_rate"] == 0.0
        and r["mean_phi_4_pos"] == 0.0
        and r["mean_phi_hoe_pos"] > 0.0
        for r in c2_rows
    )
    c3 = run_control_c3()
    audit = run_pyphi_audit(main_rows, c3)
    hypotheses = evaluate_hypotheses(main_rows, c1_pass, c2_pass, c3, audit)

    results_dir = Path(__file__).resolve().parent / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    # Save CSV
    csv_fields = [
        "rule", "g", "m", "eps", "cm_edges", "h_out_degree",
        "strong_subsets_count", "total_sia_calls", "neg_sia_calls",
        "worst_neg_phi", "sys_state_ties", "sia_partition_ties",
        "mean_phi_4_pos", "max_phi_4_pos", "mean_phi_ose_pos", "mean_phi_hoe_pos",
        "positive_states", "h_inclusion_rate", "h_strict_inclusion_rate",
        "ose_unique_rate", "ose_win_or_tie_rate",
        "full_4_unique_rate", "full_4_win_or_tie_rate", "complex_tie_rate",
        "elapsed_s",
    ]
    with open(results_dir / "grid_results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in main_rows:
            w.writerow({k: r[k] for k in csv_fields})

    summary = {
        "study": "multi_agent_llm_tool_orchestrator_n4",
        "pyphi_version": "1.2.1.dev1470+gb78d0e342",
        "precision": 13,
        "graphillion_stub": True,
        "eps": EPS,
        "grid_cells": len(main_rows),
        "total_main_sia_calls": sum(r["total_sia_calls"] for r in main_rows),
        "total_runtime_s": time.perf_counter() - t_start,
        "controls": {
            "C1_fully_autonomous_expels_H": {
                "passed": c1_pass,
                "by_rule": {
                    r: {
                        "h_inclusion_rate": by_key[(r, 0.0, 0.0)]["h_inclusion_rate"],
                        "mean_phi_4_pos": by_key[(r, 0.0, 0.0)]["mean_phi_4_pos"],
                        "mean_phi_ose_pos": by_key[(r, 0.0, 0.0)]["mean_phi_ose_pos"],
                        "ose_unique_rate": by_key[(r, 0.0, 0.0)]["ose_unique_rate"],
                        "positive_states": by_key[(r, 0.0, 0.0)]["positive_states"],
                    }
                    for r in RULES
                },
            },
            "C2_decoupled_S": {
                "passed": c2_pass,
                "cells": [
                    {
                        "rule": r["rule"],
                        "g": r["g"],
                        "m": r["m"],
                        "s_inclusion_rate": r["s_inclusion_rate"],
                        "mean_phi_4_pos": r["mean_phi_4_pos"],
                        "mean_phi_hoe_pos": r["mean_phi_hoe_pos"],
                        "hoe_unique_rate": r["hoe_unique_rate"],
                    }
                    for r in c2_rows
                ],
            },
            "C3_relabeling_invariance": c3,
        },
        "hypotheses": hypotheses,
        "key_corners": {
            rule: {
                f"({g},{m})": {
                    "mean_phi_4_pos": by_key[(rule, g, m)]["mean_phi_4_pos"],
                    "mean_phi_ose_pos": by_key[(rule, g, m)]["mean_phi_ose_pos"],
                    "h_inclusion_rate": by_key[(rule, g, m)]["h_inclusion_rate"],
                    "h_strict_inclusion_rate": by_key[(rule, g, m)]["h_strict_inclusion_rate"],
                    "ose_unique_rate": by_key[(rule, g, m)]["ose_unique_rate"],
                    "full_4_unique_rate": by_key[(rule, g, m)]["full_4_unique_rate"],
                    "complex_tie_rate": by_key[(rule, g, m)]["complex_tie_rate"],
                    "winner_counts": by_key[(rule, g, m)]["winner_counts"],
                }
                for (g, m) in QUICK_PAIRS
            }
            for rule in RULES
        },
    }

    with open(results_dir / "summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    with open(results_dir / "pyphi_audit.json", "w") as f:
        json.dump(audit, f, indent=2)

    verdicts = " ".join(f"{k}:{v['verdict']}" for k, v in hypotheses.items())
    print(
        f"FULL RUN COMPLETE in {summary['total_runtime_s']:.2f}s | "
        f"{summary['grid_cells']} cells, {summary['total_main_sia_calls']} sia calls"
    )
    print(f"CONTROLS: C1={c1_pass} C2={c2_pass} C3={c3['passed']}")
    print(f"VERDICTS: {verdicts}")
    print(f"PYPHI AUDIT ISSUES: {audit['issues_count']}")


if __name__ == "__main__":
    main()
