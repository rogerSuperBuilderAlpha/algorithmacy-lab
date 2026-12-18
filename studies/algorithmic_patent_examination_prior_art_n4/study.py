#!/usr/bin/env python3
"""AI-Assisted Patent Examination & Prior-Art Triad (n = 4) — Exact IIT 4.0 Study.

Evaluates 4-node binary Markov networks X = (I, E, A, B):
  0: I (Inventor / Applicant)
  1: E (Patent Examiner)
  2: A (AI Prior-Art Screener)
  3: B (Appeal Board)

Control parameters:
  s in {0.0, 0.25, 0.50, 0.75, 1.0}  -- AI screening deference
  r in {0.0, 0.25, 0.50, 0.75, 1.0}  -- Applicant appeal / amendment channel
  rule in {AND, XOR, MAJ}            -- Coordination rule
  eps                                -- Symmetric binary flip noise

Outputs (in full mode):
  results/grid_results.csv
  results/summary.json
  results/pyphi_audit.json

Usage:
  python studies/algorithmic_patent_examination_prior_art_n4/study.py --jobs 2
  python studies/algorithmic_patent_examination_prior_art_n4/study.py --quick
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import inspect
import itertools
import json
import multiprocessing as mp
import os
import pathlib
import pickle
import sys
import time
from typing import Any

os.environ["PYPHI_WELCOME_OFF"] = "true"

import numpy as np
import pyphi
from pyphi import convert, exceptions, new_big_phi, tpm as pyphi_tpm

pyphi.config.PROGRESS_BARS = False
pyphi.config.VALIDATE_SUBSYSTEM_STATES = False

NODE_LABELS = ("I", "E", "A", "B")
RULES = ("AND", "XOR", "MAJ")
GRID_VALS = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_VALS = (0.01, 0.05, 0.15, 0.30, 0.50)
CORNERS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
SUBSETS_GE2 = [
    comb
    for k in (2, 3, 4)
    for comb in itertools.combinations(range(4), k)
]
ALL_STATES = [tuple((idx >> i) & 1 for i in range(4)) for idx in range(16)]
POS_TOL = 1e-6
TIE_TOL = 1e-6

STUDY_DIR = pathlib.Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def pyphi_source_sha256() -> tuple[str, int]:
    """Compute SHA-256 over all .py files in site-packages/pyphi/."""
    pyphi_dir = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(pyphi_dir.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(pyphi_dir)).encode("utf-8"))
        h.update(f.read_bytes())
    return h.hexdigest(), len(files)


def gate(u: int, v: int, self_val: int, rule: str) -> float:
    if rule == "AND":
        return 1.0 if (u and v) else 0.0
    if rule == "XOR":
        return 1.0 if (u ^ v) else 0.0
    if rule == "MAJ":
        return 1.0 if (u + v + self_val) >= 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(s: float, r: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build (16, 4) state-by-node TPM in PyPhi LOLI order and exact structural CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (x_i, x_e, x_a, x_b) in enumerate(ALL_STATES):
        p_i = (1.0 - r) * float(x_i) + r * gate(x_e, x_b, x_i, rule)
        p_e = (1.0 - s) * gate(x_i, x_b, x_e, rule) + s * gate(x_a, x_b, x_e, rule)
        p_a = (1.0 - s) * gate(x_e, x_i, x_a, rule) + s * gate(x_e, x_b, x_a, rule)
        p_b = (1.0 - r) * gate(x_e, x_a, x_b, rule) + r * gate(x_i, x_e, x_b, rule)
        for col, p in enumerate((p_i, p_e, p_a, p_b)):
            tpm[idx, col] = (1.0 - eps) * p + eps * (1.0 - p)

    cm = np.zeros((4, 4), dtype=int)
    for src in range(4):
        bit = 1 << src
        for dst in range(4):
            depends = False
            for idx in range(16):
                if abs(tpm[idx, dst] - tpm[idx ^ bit, dst]) > 1e-12:
                    depends = True
                    break
            if depends:
                cm[src, dst] = 1
    return tpm, cm


def subset_label(sub: tuple[int, ...], labels: tuple[str, ...] = NODE_LABELS) -> str:
    return "{" + ",".join(labels[i] for i in sorted(sub)) + "}"


def permute_system(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel old node i -> new position perm[i]."""
    n = len(perm)
    inv_perm = [0] * n
    for old_i, new_i in enumerate(perm):
        inv_perm[new_i] = old_i

    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = [(new_idx >> j) & 1 for j in range(n)]
        old_state = [new_state[perm[old_i]] for old_i in range(n)]
        old_idx = sum(bit << old_i for old_i, bit in enumerate(old_state))
        for new_j in range(n):
            new_tpm[new_idx, new_j] = tpm[old_idx, inv_perm[new_j]]

    new_cm = np.zeros_like(cm)
    for old_src in range(n):
        for old_dst in range(n):
            new_cm[perm[old_src], perm[old_dst]] = cm[old_src, old_dst]
    return new_tpm, new_cm


def evaluate_network_exact(
    tpm: np.ndarray,
    cm: np.ndarray | None,
    labels: tuple[str, ...] = NODE_LABELS,
) -> dict[str, Any]:
    """Run exact IIT 4.0 sia() over all 16 states and all 11 subsets of size >= 2."""
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    phi4_raw_list: list[float] = []
    phi4_clamped_list: list[float] = []
    max_phi_list: list[float] = []
    n_neg_sia = 0
    min_phi_any = float("inf")
    min_phi_example: dict[str, Any] | None = None
    total_sia_calls = 0

    n_pos = 0
    unique_4node = 0
    unique_eab = 0
    unique_ieb = 0
    incl_any = {lbl: 0 for lbl in labels}
    incl_strict = {lbl: 0 for lbl in labels}
    winner_counts: dict[str, int] = {}
    state_winners: list[list[str]] = []

    n_unreachable = 0
    for state in ALL_STATES:
        sub_phis: dict[tuple[int, ...], float] = {}
        state_unreachable = False
        for sub in SUBSETS_GE2:
            try:
                subsystem = pyphi.Subsystem(net, state, sub)
            except exceptions.StateUnreachableError:
                state_unreachable = True
                break
            res = new_big_phi.sia(subsystem)
            val = float(res.phi)
            total_sia_calls += 1
            sub_phis[sub] = val
            if val < -1e-12:
                n_neg_sia += 1
            if val < min_phi_any:
                min_phi_any = val
                min_phi_example = {
                    "state": list(state),
                    "subset": subset_label(sub, labels),
                    "phi": val,
                }

        if state_unreachable:
            n_unreachable += 1
            state_winners.append([])
            continue

        p4 = sub_phis[(0, 1, 2, 3)]
        phi4_raw_list.append(p4)
        phi4_clamped_list.append(max(0.0, p4))

        best_phi = max(sub_phis.values())
        max_phi_list.append(max(0.0, best_phi))

        if best_phi > POS_TOL:
            n_pos += 1
            winners = [
                sub for sub, val in sub_phis.items() if best_phi - val <= TIE_TOL
            ]
            w_labels = sorted(
                "{" + ",".join(sorted(labels[i] for i in sub)) + "}"
                for sub in winners
            )
            state_winners.append(w_labels)
            if len(w_labels) == 1:
                w0 = w_labels[0]
                winner_counts[w0] = winner_counts.get(w0, 0) + 1
                if w0 == "{A,B,E,I}":
                    unique_4node += 1
                if w0 == "{A,B,E}":
                    unique_eab += 1
                if w0 == "{B,E,I}":
                    unique_ieb += 1
            else:
                tie_key = "TIE(" + "|".join(w_labels) + ")"
                winner_counts[tie_key] = winner_counts.get(tie_key, 0) + 1

            for lbl in labels:
                in_count = sum(1 for sub in winners if lbl in {labels[i] for i in sub})
                if in_count > 0:
                    incl_any[lbl] += 1
                if in_count == len(winners):
                    incl_strict[lbl] += 1
        else:
            state_winners.append([])

    denom = float(n_pos) if n_pos > 0 else 1.0
    top_winner_subset = "NONE"
    top_winner_share = 0.0
    if n_pos > 0 and winner_counts:
        top_winner_subset, top_cnt = max(
            winner_counts.items(), key=lambda kv: (kv[1], kv[0])
        )
        top_winner_share = top_cnt / denom

    return {
        "total_sia_calls": total_sia_calls,
        "n_unreachable_states": n_unreachable,
        "mean_phi4_clamped": float(np.mean(phi4_clamped_list)) if phi4_clamped_list else 0.0,
        "mean_phi4_raw": float(np.mean(phi4_raw_list)) if phi4_raw_list else 0.0,
        "mean_max_phi": float(np.mean(max_phi_list)) if max_phi_list else 0.0,
        "min_phi_any": float(min_phi_any) if min_phi_any != float("inf") else 0.0,
        "min_phi_example": min_phi_example,
        "n_neg_sia": n_neg_sia,
        "n_positive_states": n_pos,
        "unique_4node_rate": (unique_4node / denom) if n_pos > 0 else 0.0,
        "unique_EAB_rate": (unique_eab / denom) if n_pos > 0 else 0.0,
        "unique_IEB_rate": (unique_ieb / denom) if n_pos > 0 else 0.0,
        "incl_I_any": (incl_any.get("I", 0) / denom) if n_pos > 0 else 0.0,
        "incl_E_any": (incl_any.get("E", 0) / denom) if n_pos > 0 else 0.0,
        "incl_A_any": (incl_any.get("A", 0) / denom) if n_pos > 0 else 0.0,
        "incl_B_any": (incl_any.get("B", 0) / denom) if n_pos > 0 else 0.0,
        "incl_I_strict": (incl_strict.get("I", 0) / denom) if n_pos > 0 else 0.0,
        "incl_A_strict": (incl_strict.get("A", 0) / denom) if n_pos > 0 else 0.0,
        "top_winner_subset": top_winner_subset,
        "top_winner_share": float(top_winner_share),
        "winner_counts": winner_counts,
        "state_winners": state_winners,
    }


def _eval_task(task: tuple[str, str, float, float, float]) -> dict[str, Any]:
    regime, rule, s, r, eps = task
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
    tpm, cm = build_tpm_and_cm(s, r, rule, eps)
    res = evaluate_network_exact(tpm, cm)
    res.update(
        {
            "regime": regime,
            "rule": rule,
            "s": s,
            "r": r,
            "eps": eps,
            "cm_edges": int(cm.sum()),
        }
    )
    return res


def run_controls(all_rows: dict[tuple[str, float, float, float], dict[str, Any]]) -> dict[str, Any]:
    """Run C1 (eps=0.50 null), C2 (relabeling invariance), and C3 (deterministic TPM/CM)."""
    # C1: Uniform noise null at eps=0.50
    c1_max_abs = 0.0
    c1_checked = 0
    for rule in RULES:
        tpm, cm = build_tpm_and_cm(0.50, 0.50, rule, 0.50)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        for state in ALL_STATES:
            for sub in SUBSETS_GE2:
                val = abs(float(new_big_phi.sia(pyphi.Subsystem(net, state, sub)).phi))
                c1_max_abs = max(c1_max_abs, val)
                c1_checked += 1
    c1_pass = c1_max_abs <= 1e-9

    # C2: Node-relabeling invariance (0,1,2,3) -> (2,0,3,1)
    perm = (2, 0, 3, 1)
    inv_perm = [0] * 4
    for old_i, new_i in enumerate(perm):
        inv_perm[new_i] = old_i
    perm_labels = tuple(NODE_LABELS[inv_perm[j]] for j in range(4))

    c2_cases = [
        ("AND", 1.0, 1.0, 0.05),
        ("XOR", 1.0, 1.0, 0.05),
        ("MAJ", 0.50, 0.50, 0.05),
    ]
    c2_max_phi_diff = 0.0
    c2_winner_mismatches = 0
    c2_details = []
    for rule, s, r, eps in c2_cases:
        tpm, cm = build_tpm_and_cm(s, r, rule, eps)
        base = all_rows.get((rule, s, r, eps)) or evaluate_network_exact(tpm, cm)
        p_tpm, p_cm = permute_system(tpm, cm, perm)
        permuted = evaluate_network_exact(p_tpm, p_cm, labels=perm_labels)
        phi_diff = abs(base["mean_phi4_clamped"] - permuted["mean_phi4_clamped"])
        c2_max_phi_diff = max(c2_max_phi_diff, phi_diff)

        # Match each base state to its permuted state
        mismatches = 0
        for idx, state in enumerate(ALL_STATES):
            p_state = tuple(state[inv_perm[j]] for j in range(4))
            p_idx = sum(bit << j for j, bit in enumerate(p_state))
            if base["state_winners"][idx] != permuted["state_winners"][p_idx]:
                mismatches += 1
        c2_winner_mismatches += mismatches
        c2_details.append(
            {
                "rule": rule,
                "s": s,
                "r": r,
                "eps": eps,
                "phi4_diff": phi_diff,
                "winner_mismatches": mismatches,
            }
        )
    c2_pass = (c2_max_phi_diff <= 1e-6) and (c2_winner_mismatches == 0)

    # C3: Deterministic eps=0.0 TPM binary exactness & structural CM == infer_cm
    c3_nonbinary = 0
    c3_cm_mismatches = 0
    c3_isolation_ok = True
    for rule in RULES:
        for s, r in CORNERS:
            tpm, cm = build_tpm_and_cm(s, r, rule, 0.0)
            if not np.all((tpm == 0.0) | (tpm == 1.0)):
                c3_nonbinary += 1
            inferred = pyphi_tpm.ExplicitTPM(tpm).infer_cm()
            if not np.array_equal(cm, inferred):
                c3_cm_mismatches += 1
            if (s, r) == (1.0, 0.0):
                # I (node 0) must have 0 edges to/from {1,2,3}
                if cm[0, 1:].sum() != 0 or cm[1:, 0].sum() != 0:
                    c3_isolation_ok = False
            if (s, r) == (0.0, 1.0):
                # A (node 2) must have 0 outgoing edges to {0,1,3}
                if cm[2, 0] != 0 or cm[2, 1] != 0 or cm[2, 3] != 0:
                    c3_isolation_ok = False
    c3_pass = (c3_nonbinary == 0) and (c3_cm_mismatches == 0) and c3_isolation_ok

    return {
        "C1": {
            "pass": c1_pass,
            "max_abs_phi": c1_max_abs,
            "sia_calls_checked": c1_checked,
        },
        "C2": {
            "pass": c2_pass,
            "perm": list(perm),
            "max_phi4_diff": c2_max_phi_diff,
            "winner_mismatches": c2_winner_mismatches,
            "details": c2_details,
        },
        "C3": {
            "pass": c3_pass,
            "nonbinary_tpms": c3_nonbinary,
            "cm_infer_mismatches": c3_cm_mismatches,
            "corner_isolation_ok": c3_isolation_ok,
        },
    }


def _loc(obj: Any) -> str:
    src = inspect.getsourcefile(obj) or "unknown"
    rel = src.split("site-packages/")[-1]
    lines, start = inspect.getsourcelines(obj)
    return f"{rel}:{start}-{start + len(lines) - 1}"


def run_pyphi_audit(
    main_rows: list[dict[str, Any]],
    quick: bool = False,
) -> dict[str, Any]:
    """Audit PyPhi 4.0 (b78d0e342) upstream issues encountered on this study's networks."""
    issues: list[dict[str, Any]] = []

    # Issue 1: Negative sia.phi values
    neg_count = sum(r["n_neg_sia"] for r in main_rows)
    worst_row = min(main_rows, key=lambda r: r["min_phi_any"])
    issues.append(
        {
            "id": "PYPHI-PAT-01",
            "title": "Exact IIT 4.0 sia() returns negative phi values on valid stochastic subsystems",
            "severity": "high",
            "reproduced": neg_count > 0,
            "source_location": _loc(new_big_phi.sia),
            "observed": {
                "negative_sia_calls_in_sweep": neg_count,
                "min_phi_observed": worst_row["min_phi_any"],
                "worst_example": {
                    "rule": worst_row["rule"],
                    "s": worst_row["s"],
                    "r": worst_row["r"],
                    "eps": worst_row["eps"],
                    **(worst_row["min_phi_example"] or {}),
                },
            },
            "minimal_reproducer": (
                "tpm, cm = build_tpm_and_cm(s=1.0, r=1.0, rule='XOR', eps=0.05); "
                "net = pyphi.Network(tpm, cm=cm); "
                "min(float(new_big_phi.sia(pyphi.Subsystem(net, st, sub)).phi) "
                "for st in ALL_STATES for sub in SUBSETS_GE2)"
            ),
        }
    )

    # Issue 2: sbn2sbs -> sbs2sbn floating-point round-trip drift injecting false edges into infer_cm()
    rt_configs = (
        [(rule, s, r) for rule in RULES for s in GRID_VALS for r in GRID_VALS]
        if not quick
        else [(rule, s, r) for rule in RULES for s, r in CORNERS]
    )
    mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    for rule, s, r in rt_configs:
        tpm, _ = build_tpm_and_cm(s, r, rule, 0.05)
        cm_orig = pyphi_tpm.ExplicitTPM(tpm).infer_cm()
        rt_tpm = convert.to_2dimensional(convert.sbs2sbn(convert.sbn2sbs(tpm)))
        drift = float(np.max(np.abs(rt_tpm - tpm)))
        max_rt_drift = max(max_rt_drift, drift)
        cm_rt = pyphi_tpm.ExplicitTPM(rt_tpm).infer_cm()
        false_edges = int(np.sum((cm_rt == 1) & (cm_orig == 0)))
        if false_edges > 0:
            mutated_nets += 1
            total_false_edges += false_edges
    issues.append(
        {
            "id": "PYPHI-PAT-02",
            "title": "sbn2sbs -> sbs2sbn round-trip floating-point drift injects false edges into ExplicitTPM.infer_cm()",
            "severity": "high",
            "reproduced": mutated_nets > 0,
            "source_location": f"{_loc(convert.sbn2sbs)}; {_loc(pyphi_tpm.ExplicitTPM.infer_cm)}",
            "observed": {
                "networks_tested": len(rt_configs),
                "networks_mutated": mutated_nets,
                "total_false_edges_injected": total_false_edges,
                "max_roundtrip_abs_drift": max_rt_drift,
            },
            "minimal_reproducer": (
                "tpm, _ = build_tpm_and_cm(1.0, 0.0, 'AND', 0.05); "
                "cm0 = pyphi.tpm.ExplicitTPM(tpm).infer_cm(); "
                "cm1 = pyphi.tpm.ExplicitTPM(pyphi.convert.sbs2sbn(pyphi.convert.sbn2sbs(tpm))).infer_cm(); "
                "int(((cm1 == 1) & (cm0 == 0)).sum())"
            ),
        }
    )

    # Issue 3: cm=None slowdown and potential sia.phi drift vs explicit structural cm
    cm_none_cases = [("AND", 1.0, 0.0), ("XOR", 1.0, 0.0), ("MAJ", 0.0, 1.0)]
    t_explicit = 0.0
    t_none = 0.0
    max_cm_phi_diff = 0.0
    for rule, s, r in cm_none_cases:
        tpm, cm = build_tpm_and_cm(s, r, rule, 0.05)
        net_exp = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
        test_states = ALL_STATES[:4] if quick else ALL_STATES[:8]
        t0 = time.perf_counter()
        vals_exp = [
            float(new_big_phi.sia(pyphi.Subsystem(net_exp, st, (0, 1, 2, 3))).phi)
            for st in test_states
        ]
        t_explicit += time.perf_counter() - t0

        t0 = time.perf_counter()
        vals_none = [
            float(new_big_phi.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi)
            for st in test_states
        ]
        t_none += time.perf_counter() - t0
        for a, b in zip(vals_exp, vals_none):
            max_cm_phi_diff = max(max_cm_phi_diff, abs(a - b))
    slowdown = (t_none / t_explicit) if t_explicit > 0 else 0.0
    issues.append(
        {
            "id": "PYPHI-PAT-03",
            "title": "Passing cm=None defaults to a fully connected CM, causing severe slowdown and/or sia.phi drift on sparse networks",
            "severity": "medium",
            "reproduced": (slowdown >= 2.0) or (max_cm_phi_diff > 1e-6),
            "source_location": _loc(pyphi.Network.__init__),
            "observed": {
                "cases_tested": len(cm_none_cases),
                "explicit_cm_seconds": round(t_explicit, 4),
                "cm_none_seconds": round(t_none, 4),
                "slowdown_factor": round(slowdown, 3),
                "max_abs_phi_diff": max_cm_phi_diff,
            },
            "minimal_reproducer": (
                "tpm, cm = build_tpm_and_cm(1.0, 0.0, 'AND', 0.05); "
                "compare new_big_phi.sia on pyphi.Network(tpm, cm=cm) vs pyphi.Network(tpm, cm=None)"
            ),
        }
    )

    # Issue 4: maximal_complex() returning 1-node singletons and flipping tied winners under relabeling
    perm = (2, 0, 3, 1)
    inv_perm = [0] * 4
    for old_i, new_i in enumerate(perm):
        inv_perm[new_i] = old_i
    perm_labels = tuple(NODE_LABELS[inv_perm[j]] for j in range(4))

    mc_cases = [("AND", 1.0, 0.0), ("XOR", 1.0, 1.0), ("MAJ", 1.0, 0.0), ("MAJ", 0.50, 0.50)]
    if quick:
        mc_cases = [("AND", 1.0, 0.0), ("XOR", 1.0, 1.0)]
    singletons = 0
    relabel_flips = 0
    mc_states_checked = 0
    for rule, s, r in mc_cases:
        tpm, cm = build_tpm_and_cm(s, r, rule, 0.05)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        p_tpm, p_cm = permute_system(tpm, cm, perm)
        p_net = pyphi.Network(p_tpm, cm=p_cm, node_labels=perm_labels)
        states_sub = ALL_STATES[:4] if quick else ALL_STATES
        for st in states_sub:
            mc_states_checked += 1
            mc = new_big_phi.maximal_complex(net, st)
            mc_idx = getattr(mc, "node_indices", ())
            mc_nodes = tuple(sorted(NODE_LABELS[i] for i in mc_idx))
            if len(mc_nodes) == 1:
                singletons += 1
            p_st = tuple(st[inv_perm[j]] for j in range(4))
            pmc = new_big_phi.maximal_complex(p_net, p_st)
            pmc_idx = getattr(pmc, "node_indices", ())
            pmc_nodes = tuple(sorted(perm_labels[i] for i in pmc_idx))
            if mc_nodes != pmc_nodes:
                relabel_flips += 1
    issues.append(
        {
            "id": "PYPHI-PAT-04",
            "title": "new_big_phi.maximal_complex() returns 1-node singletons and flips tied winners under node relabeling",
            "severity": "high",
            "reproduced": (singletons > 0) or (relabel_flips > 0),
            "source_location": _loc(new_big_phi.maximal_complex),
            "observed": {
                "states_checked": mc_states_checked,
                "singleton_complexes_returned": singletons,
                "relabeling_winner_flips": relabel_flips,
            },
            "minimal_reproducer": (
                "tpm, cm = build_tpm_and_cm(1.0, 0.0, 'AND', 0.05); "
                "net = pyphi.Network(tpm, cm=cm, node_labels=('I','E','A','B')); "
                "new_big_phi.maximal_complex(net, (0,0,0,0)).node_indices"
            ),
        }
    )

    # Issue 5: ExplicitTPM.conditionally_independent() ValueError on valid 2D state-by-node TPMs
    ci_error: str | None = None
    try:
        tpm0, _ = build_tpm_and_cm(1.0, 0.0, "AND", 0.05)
        pyphi_tpm.ExplicitTPM(tpm0).conditionally_independent()
    except Exception as exc:
        ci_error = f"{type(exc).__name__}: {exc}"
    issues.append(
        {
            "id": "PYPHI-PAT-05",
            "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPMs",
            "severity": "medium",
            "reproduced": ci_error is not None,
            "source_location": _loc(pyphi_tpm.ExplicitTPM.conditionally_independent),
            "observed": {
                "exception": ci_error,
            },
            "minimal_reproducer": (
                "tpm, _ = build_tpm_and_cm(1.0, 0.0, 'AND', 0.05); "
                "pyphi.tpm.ExplicitTPM(tpm).conditionally_independent()"
            ),
        }
    )

    # Issue 6: NullPhiStructure missing .node_indices on zero-phi states
    tpm_null, cm_null = build_tpm_and_cm(0.50, 0.50, "AND", 0.50)
    net_null = pyphi.Network(tpm_null, cm=cm_null, node_labels=NODE_LABELS)
    ps_null = new_big_phi.maximal_complex(net_null, (0, 0, 0, 0))
    is_null_ps = isinstance(ps_null, new_big_phi.NullPhiStructure)
    has_node_indices = hasattr(ps_null, "node_indices")
    issues.append(
        {
            "id": "PYPHI-PAT-06",
            "title": "NullPhiStructure returned by maximal_complex() on zero-phi states omits .node_indices",
            "severity": "low",
            "reproduced": is_null_ps and (not has_node_indices),
            "source_location": f"{_loc(new_big_phi.NullPhiStructure)}; {_loc(new_big_phi.maximal_complex)}",
            "observed": {
                "returned_type": type(ps_null).__name__,
                "has_node_indices": has_node_indices,
            },
            "minimal_reproducer": (
                "tpm, cm = build_tpm_and_cm(0.5, 0.5, 'AND', 0.5); "
                "ps = new_big_phi.maximal_complex(pyphi.Network(tpm, cm=cm), (0,0,0,0)); "
                "hasattr(ps, 'node_indices')"
            ),
        }
    )

    # Issue 7: StateUnreachableError pickle round-trip duplicates message
    orig_err = exceptions.StateUnreachableError((0, 0, 0, 0))
    unpickled_err = pickle.loads(pickle.dumps(orig_err))
    msg_orig = str(orig_err)
    msg_unpickled = str(unpickled_err)
    issues.append(
        {
            "id": "PYPHI-PAT-07",
            "title": "StateUnreachableError duplicates its message when unpickled (breaks multiprocessing worker error reporting)",
            "severity": "low",
            "reproduced": msg_unpickled != msg_orig,
            "source_location": _loc(exceptions.StateUnreachableError),
            "observed": {
                "original_str": msg_orig,
                "unpickled_str": msg_unpickled,
            },
            "minimal_reproducer": (
                "import pickle, pyphi; e = pyphi.exceptions.StateUnreachableError((0,0,0,0)); "
                "str(pickle.loads(pickle.dumps(e)))"
            ),
        }
    )

    # Issue 8: PRECISION = 6 vs PRECISION = 13 sensitivity on sia.phi
    orig_prec = pyphi.config.PRECISION
    prec_max_diff = 0.0
    prec_sign_flips = 0
    prec_cases = [("AND", 0.50, 0.50, 0.05), ("XOR", 0.50, 0.50, 0.05), ("MAJ", 0.50, 0.50, 0.05)]
    try:
        for rule, s, r, eps in prec_cases:
            tpm, cm = build_tpm_and_cm(s, r, rule, eps)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            states_sub = ALL_STATES[:4] if quick else ALL_STATES
            for st in states_sub:
                pyphi.config.PRECISION = 6
                v6 = float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi)
                pyphi.config.PRECISION = 13
                v13 = float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi)
                prec_max_diff = max(prec_max_diff, abs(v6 - v13))
                if (v6 > 0) != (v13 > 0):
                    prec_sign_flips += 1
    finally:
        pyphi.config.PRECISION = orig_prec
    issues.append(
        {
            "id": "PYPHI-PAT-08",
            "title": "Default pyphi.config.PRECISION=6 shifts sia.phi relative to PRECISION=13",
            "severity": "low",
            "reproduced": (prec_max_diff > 1e-7) or (prec_sign_flips > 0),
            "source_location": _loc(new_big_phi.integration_value),
            "observed": {
                "max_abs_diff_prec6_vs_13": prec_max_diff,
                "positivity_sign_flips": prec_sign_flips,
            },
            "minimal_reproducer": (
                "Compare new_big_phi.sia().phi on (s=0.5, r=0.5, eps=0.05) with pyphi.config.PRECISION=6 vs 13"
            ),
        }
    )

    reproduced_count = sum(1 for item in issues if item["reproduced"])
    return {
        "pyphi_commit_pin": "b78d0e342",
        "issues_probed": len(issues),
        "issues_reproduced": reproduced_count,
        "issues": issues,
    }


def score_hypotheses(
    row_map: dict[tuple[str, float, float, float], dict[str, Any]],
    main_rows: list[dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    """Evaluate H1-H6 strictly against the pre-registered criteria in hypotheses.md."""
    # H1: At (s=1.0, r=0.0, eps=0.05), I inclusion == 0.0% AND unique {E,A,B} >= 75% across all 3 rules
    h1_per_rule = {}
    for rule in RULES:
        row = row_map[(rule, 1.0, 0.0, 0.05)]
        h1_per_rule[rule] = {
            "incl_I_any": row["incl_I_any"],
            "unique_EAB_rate": row["unique_EAB_rate"],
            "n_positive_states": row["n_positive_states"],
            "top_winner_subset": row["top_winner_subset"],
            "top_winner_share": row["top_winner_share"],
        }
    h1_ok = all(
        d["incl_I_any"] == 0.0 and d["unique_EAB_rate"] >= 0.75
        for d in h1_per_rule.values()
    )

    # H2: At (s=0.0, r=1.0, eps=0.05), A inclusion == 0.0% AND unique {I,E,B} >= 75% across all 3 rules
    h2_per_rule = {}
    for rule in RULES:
        row = row_map[(rule, 0.0, 1.0, 0.05)]
        h2_per_rule[rule] = {
            "incl_A_any": row["incl_A_any"],
            "unique_IEB_rate": row["unique_IEB_rate"],
            "n_positive_states": row["n_positive_states"],
            "top_winner_subset": row["top_winner_subset"],
            "top_winner_share": row["top_winner_share"],
        }
    h2_ok = all(
        d["incl_A_any"] == 0.0 and d["unique_IEB_rate"] >= 0.75
        for d in h2_per_rule.values()
    )

    # H3: At (s=1.0, r=1.0, eps=0.05), I inclusion >= 50% for all 3 rules, >=1 rule has unique 4-node >= 50%, MAJ < 25%
    h3_per_rule = {}
    for rule in RULES:
        row = row_map[(rule, 1.0, 1.0, 0.05)]
        h3_per_rule[rule] = {
            "incl_I_any": row["incl_I_any"],
            "incl_I_strict": row["incl_I_strict"],
            "unique_4node_rate": row["unique_4node_rate"],
            "mean_phi4_clamped": row["mean_phi4_clamped"],
            "n_positive_states": row["n_positive_states"],
            "top_winner_subset": row["top_winner_subset"],
            "top_winner_share": row["top_winner_share"],
        }
    h3_ok = (
        all(d["incl_I_any"] >= 0.50 for d in h3_per_rule.values())
        and any(d["unique_4node_rate"] >= 0.50 for d in h3_per_rule.values())
        and (h3_per_rule["MAJ"]["unique_4node_rate"] < 0.25)
    )

    # H4: Main grid mean clamped Phi_4 orders XOR > AND > MAJ
    grid_means = {
        rule: float(
            np.mean([r["mean_phi4_clamped"] for r in main_rows if r["rule"] == rule])
        )
        for rule in RULES
    }
    h4_ok = grid_means["XOR"] > grid_means["AND"] > grid_means["MAJ"]

    # H5: Monotonic non-increasing mean_phi4_clamped across eps in {0.01,0.05,0.15,0.30,0.50} to 0.0
    noise_curves = {}
    monotonic_curves = 0
    total_curves = 0
    for anchor_name, (s, r) in (("full_1_1", (1.0, 1.0)), ("hybrid_05_05", (0.50, 0.50))):
        for rule in RULES:
            total_curves += 1
            vals = [row_map[(rule, s, r, eps)]["mean_phi4_clamped"] for eps in NOISE_VALS]
            mono = all(vals[i] >= vals[i + 1] - 1e-6 for i in range(len(vals) - 1)) and (
                abs(vals[-1]) <= 1e-9
            )
            if mono:
                monotonic_curves += 1
            noise_curves[f"{anchor_name}_{rule}"] = {
                "eps": list(NOISE_VALS),
                "mean_phi4_clamped": vals,
                "monotonic_to_zero": mono,
            }
    h5_ok = monotonic_curves == total_curves

    # H6: At least 6 distinct reproducible PyPhi 4.0 upstream issues logged
    h6_ok = audit["issues_reproduced"] >= 6

    return {
        "H1": {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "per_rule": h1_per_rule},
        "H2": {"verdict": "SUPPORTED" if h2_ok else "REFUTED", "per_rule": h2_per_rule},
        "H3": {"verdict": "SUPPORTED" if h3_ok else "REFUTED", "per_rule": h3_per_rule},
        "H4": {"verdict": "SUPPORTED" if h4_ok else "REFUTED", "grid_mean_phi4_clamped": grid_means},
        "H5": {
            "verdict": "SUPPORTED" if h5_ok else "REFUTED",
            "monotonic_curves": monotonic_curves,
            "total_curves": total_curves,
            "curves": noise_curves,
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_ok else "REFUTED",
            "issues_reproduced": audit["issues_reproduced"],
            "issues_probed": audit["issues_probed"],
        },
    }


def run_quick() -> int:
    t0 = time.perf_counter()
    sha_before, n_files = pyphi_source_sha256()

    # Evaluate key anchor cells: (1,0), (0,1), (1,1), (0.5,0.5) at eps=0.05 across all 3 rules
    quick_tasks = [
        ("quick_anchor", rule, s, r, 0.05)
        for rule in RULES
        for (s, r) in ((1.0, 0.0), (0.0, 1.0), (1.0, 1.0), (0.50, 0.50))
    ]
    rows = [_eval_task(t) for t in quick_tasks]
    row_map = {(r["rule"], r["s"], r["r"], r["eps"]): r for r in rows}

    controls = run_controls(row_map)
    audit = run_pyphi_audit(rows, quick=True)
    sha_after, _ = pyphi_source_sha256()
    assert sha_before == sha_after, "PyPhi source hash changed!"

    print(f"PYPHI_SHA256_UNCHANGED: {sha_before == sha_after} ({n_files} files)")
    print(f"C1_NULL_PASS: {controls['C1']['pass']} (max_abs_phi={controls['C1']['max_abs_phi']:.9f})")
    print(f"C2_RELABEL_PASS: {controls['C2']['pass']} (max_phi4_diff={controls['C2']['max_phi4_diff']:.9f}, mismatches={controls['C2']['winner_mismatches']})")
    print(f"C3_DET_CM_PASS: {controls['C3']['pass']} (nonbinary={controls['C3']['nonbinary_tpms']}, cm_mismatches={controls['C3']['cm_infer_mismatches']})")
    for label, (s, r) in (("CORNER_1_0", (1.0, 0.0)), ("CORNER_0_1", (0.0, 1.0)), ("CORNER_1_1", (1.0, 1.0))):
        for rule in RULES:
            row = row_map[(rule, s, r, 0.05)]
            print(
                f"{label}_{rule}: phi4={row['mean_phi4_clamped']:.6f} "
                f"incl_I={row['incl_I_any']:.4f} incl_A={row['incl_A_any']:.4f} "
                f"u4={row['unique_4node_rate']:.4f} uEAB={row['unique_EAB_rate']:.4f} "
                f"uIEB={row['unique_IEB_rate']:.4f} top={row['top_winner_subset']}"
            )
    print(f"PYPHI_AUDIT_QUICK: reproduced={audit['issues_reproduced']}/{audit['issues_probed']}")
    print(f"QUICK_OK elapsed={time.perf_counter() - t0:.2f}s")
    return 0


def run_full(jobs: int) -> int:
    t0 = time.perf_counter()
    jobs = max(1, min(jobs, 2))
    sha_before, n_files = pyphi_source_sha256()

    tasks: list[tuple[str, str, float, float, float]] = []
    # 1. Main 5x5 grid at eps=0.05 (75 cells)
    for rule in RULES:
        for s in GRID_VALS:
            for r in GRID_VALS:
                tasks.append(("main_grid", rule, s, r, 0.05))
    # 2. Noise sweep non-overlapping cells (24 cells)
    for rule in RULES:
        for s, r in ((1.0, 1.0), (0.50, 0.50)):
            for eps in NOISE_VALS:
                if eps == 0.05:
                    continue
                tasks.append(("noise_sweep", rule, s, r, eps))
    # 3. Deterministic eps=0.0 corners (12 cells)
    for rule in RULES:
        for s, r in CORNERS:
            tasks.append(("det_corner", rule, s, r, 0.0))

    if jobs == 1:
        all_rows_list = [_eval_task(t) for t in tasks]
    else:
        with mp.Pool(processes=jobs) as pool:
            all_rows_list = pool.map(_eval_task, tasks)

    row_map = {(r["rule"], r["s"], r["r"], r["eps"]): r for r in all_rows_list}
    main_rows = [r for r in all_rows_list if r["regime"] == "main_grid"]
    det_rows = [r for r in all_rows_list if r["regime"] == "det_corner"]

    controls = run_controls(row_map)
    audit = run_pyphi_audit(all_rows_list, quick=False)
    hypotheses = score_hypotheses(row_map, main_rows, audit)

    sha_after, _ = pyphi_source_sha256()
    if sha_before != sha_after:
        raise RuntimeError(f"PyPhi SHA-256 changed: {sha_before} != {sha_after}")

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Write grid_results.csv
    csv_fields = [
        "regime",
        "rule",
        "s",
        "r",
        "eps",
        "cm_edges",
        "mean_phi4_clamped",
        "mean_phi4_raw",
        "mean_max_phi",
        "min_phi_any",
        "n_neg_sia",
        "n_positive_states",
        "unique_4node_rate",
        "unique_EAB_rate",
        "unique_IEB_rate",
        "incl_I_any",
        "incl_E_any",
        "incl_A_any",
        "incl_B_any",
        "incl_I_strict",
        "incl_A_strict",
        "top_winner_subset",
        "top_winner_share",
    ]
    csv_path = RESULTS_DIR / "grid_results.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields)
        writer.writeheader()
        for row in all_rows_list:
            writer.writerow({k: row[k] for k in csv_fields})

    # Write pyphi_audit.json
    audit_path = RESULTS_DIR / "pyphi_audit.json"
    with audit_path.open("w", encoding="utf-8") as f:
        json.dump(audit, f, indent=2)

    # Write summary.json
    total_sia_calls = sum(r["total_sia_calls"] for r in all_rows_list) + controls["C1"]["sia_calls_checked"]
    summary = {
        "study": "algorithmic_patent_examination_prior_art_n4",
        "nodes": list(NODE_LABELS),
        "environment": {
            "python": sys.version.split()[0],
            "pyphi_commit_pin": "b78d0e342",
            "pyphi_py_file_count": n_files,
            "pyphi_sha256_before": sha_before,
            "pyphi_sha256_after": sha_after,
            "pyphi_unmodified": sha_before == sha_after,
            "graphillion_stub_present_unused": True,
            "jobs": jobs,
            "elapsed_seconds": round(time.perf_counter() - t0, 2),
        },
        "scale": {
            "unique_systems": len(all_rows_list),
            "main_grid_cells": len(main_rows),
            "noise_sweep_extra_cells": sum(1 for r in all_rows_list if r["regime"] == "noise_sweep"),
            "det_corner_cells": len(det_rows),
            "total_sweep_sia_calls": sum(r["total_sia_calls"] for r in all_rows_list),
            "total_sia_calls_incl_c1": total_sia_calls,
        },
        "controls": controls,
        "hypotheses": hypotheses,
        "det_corners_eps0": [
            {
                "rule": r["rule"],
                "s": r["s"],
                "r": r["r"],
                "mean_phi4_clamped": r["mean_phi4_clamped"],
                "n_positive_states": r["n_positive_states"],
                "unique_4node_rate": r["unique_4node_rate"],
                "unique_EAB_rate": r["unique_EAB_rate"],
                "unique_IEB_rate": r["unique_IEB_rate"],
                "incl_I_any": r["incl_I_any"],
                "incl_A_any": r["incl_A_any"],
                "top_winner_subset": r["top_winner_subset"],
                "top_winner_share": r["top_winner_share"],
            }
            for r in det_rows
        ],
        "pyphi_audit_summary": {
            "issues_probed": audit["issues_probed"],
            "issues_reproduced": audit["issues_reproduced"],
            "reproduced_ids": [i["id"] for i in audit["issues"] if i["reproduced"]],
        },
    }
    summary_path = RESULTS_DIR / "summary.json"
    with summary_path.open("w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print(f"FULL_RUN_COMPLETE elapsed={summary['environment']['elapsed_seconds']}s")
    print(f"Systems={len(all_rows_list)}, SweepSIA={summary['scale']['total_sweep_sia_calls']}")
    print(f"Controls: C1={controls['C1']['pass']} C2={controls['C2']['pass']} C3={controls['C3']['pass']}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {hk}: {hypotheses[hk]['verdict']}")
    print(f"PyPhi audit: {audit['issues_reproduced']}/{audit['issues_probed']} reproduced")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    ap.add_argument("--quick", action="store_true", help="Fast CI verification mode (<45s)")
    args = ap.parse_args(argv)
    if args.quick:
        return run_quick()
    return run_full(args.jobs)


if __name__ == "__main__":
    raise SystemExit(main())
