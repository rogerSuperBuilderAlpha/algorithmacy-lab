#!/usr/bin/env python3
"""Automated Public Benefits Eligibility & Fair-Hearing Triad (n = 4) — Exact IIT 4.0 Study.

Nodes:
  0: C (Claimant / Citizen)
  1: W (Human Caseworker)
  2: E (Automated Eligibility Engine)
  3: B (Appeals / Audit Board)

Parameters:
  d in {0.0, 0.25, 0.50, 0.75, 1.0}  Automated denial / routing delegation
  h in {0.0, 0.25, 0.50, 0.75, 1.0}  Statutory fair-hearing appeal coupling
  rule in {"AND", "XOR", "MAJ"}
  eps in {0.01, 0.05, 0.15, 0.30, 0.50} (main grid at eps = 0.05; deterministic anchors at eps = 0.0)
"""

from __future__ import annotations

import argparse
import csv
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

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import compute, config, convert, exceptions, new_big_phi, tpm as pyphi_tpm

NODE_LABELS = ("C", "W", "E", "B")
RULES = ("AND", "XOR", "MAJ")
D_VALUES = (0.0, 0.25, 0.50, 0.75, 1.0)
H_VALUES = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_EPS_VALUES = (0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_ANCHORS = ((0.0, 0.0), (1.0, 0.0), (0.5, 0.5), (1.0, 1.0))
DET_ANCHORS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (0.5, 0.5), (1.0, 1.0))
MULTI_SUBSETS = tuple(
    subset
    for r in (2, 3, 4)
    for subset in itertools.combinations(range(4), r)
)
TIE_TOL = 1e-9
POS_TOL = 1e-9


def configure_pyphi(precision: int = 13) -> None:
    config.PROGRESS_BARS = False
    config.PARALLEL = False
    config.PRECISION = precision


def pyphi_source_sha256() -> tuple[int, str]:
    root = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(root)).encode())
        h.update(b"\x00")
        h.update(f.read_bytes())
        h.update(b"\x00")
    return len(files), h.hexdigest()


def gate(rule: str, bits: tuple[int, ...]) -> int:
    k = len(bits)
    s = sum(bits)
    if rule == "AND":
        return 1 if s == k else 0
    if rule == "XOR":
        return s % 2
    if rule == "MAJ":
        return 1 if s >= (k + 1) // 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def eta(bit: int, eps: float) -> float:
    return (1.0 - eps) if bit == 1 else eps


def build_tpm_and_cm(
    d: float,
    h: float,
    rule: str,
    eps: float,
    decouple_c: bool = False,
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 16x4 state-by-node TPM (LOLI state ordering) and exact causal-support CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx in range(16):
        c, w, e, b = convert.le_index2state(idx, 4)
        if decouple_c:
            p_c = eta(c, eps)
            p_w = (
                (1.0 - d) * (1.0 - h) * eta(gate(rule, (w, e)), eps)
                + (1.0 - d) * h * eta(gate(rule, (w, b)), eps)
                + d * (1.0 - h) * eta(gate(rule, (w, e)), eps)
                + d * h * eta(gate(rule, (w, e, b)), eps)
            )
            p_e = (
                (1.0 - d) * (1.0 - h) * eta(gate(rule, (w, e)), eps)
                + (1.0 - d) * h * eta(gate(rule, (w, e, b)), eps)
                + d * (1.0 - h) * eta(gate(rule, (e, b)), eps)
                + d * h * eta(gate(rule, (e, b)), eps)
            )
            p_b = (
                (1.0 - d) * (1.0 - h) * eta(gate(rule, (w, b)), eps)
                + (1.0 - d) * h * eta(gate(rule, (w, b)), eps)
                + d * (1.0 - h) * eta(gate(rule, (e, b)), eps)
                + d * h * eta(gate(rule, (w, e)), eps)
            )
        else:
            p_c = (
                (1.0 - d) * (1.0 - h) * eta(gate(rule, (c, w)), eps)
                + (1.0 - d) * h * eta(gate(rule, (c, w, b)), eps)
                + d * (1.0 - h) * eta(gate(rule, (c, e)), eps)
                + d * h * eta(gate(rule, (c, e, b)), eps)
            )
            p_w = (
                (1.0 - d) * (1.0 - h) * eta(gate(rule, (c, w, e)), eps)
                + (1.0 - d) * h * eta(gate(rule, (c, w, b)), eps)
                + d * (1.0 - h) * eta(gate(rule, (w, e)), eps)
                + d * h * eta(gate(rule, (w, e, b)), eps)
            )
            p_e = (
                (1.0 - d) * (1.0 - h) * eta(gate(rule, (c, w, e)), eps)
                + (1.0 - d) * h * eta(gate(rule, (w, e, b)), eps)
                + d * (1.0 - h) * eta(gate(rule, (e, b)), eps)
                + d * h * eta(gate(rule, (e, b)), eps)
            )
            p_b = (
                (1.0 - d) * (1.0 - h) * eta(gate(rule, (w, b)), eps)
                + (1.0 - d) * h * eta(gate(rule, (c, w, b)), eps)
                + d * (1.0 - h) * eta(gate(rule, (e, b)), eps)
                + d * h * eta(gate(rule, (c, w, e)), eps)
            )
        tpm[idx] = (p_c, p_w, p_e, p_b)

    cm = infer_exact_cm(tpm)
    return tpm, cm


def infer_exact_cm(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Exact nonzero causal-support matrix: cm[i, j] = 1 iff flipping node i changes P(X_j'=1)."""
    cm = np.zeros((4, 4), dtype=int)
    for i in range(4):
        bit_mask = 1 << i
        for idx in range(16):
            flipped = idx ^ bit_mask
            diff = np.abs(tpm[idx] - tpm[flipped])
            for j in range(4):
                if diff[j] > tol:
                    cm[i, j] = 1
    return cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, int, int, int]
) -> tuple[np.ndarray, np.ndarray]:
    """Permute nodes so new node k corresponds to old node perm[k]."""
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(16):
        new_state = convert.le_index2state(new_idx, 4)
        old_state = [0, 0, 0, 0]
        for k, old_k in enumerate(perm):
            old_state[old_k] = new_state[k]
        old_idx = convert.state2le_index(tuple(old_state))
        for k, old_k in enumerate(perm):
            new_tpm[new_idx, k] = tpm[old_idx, old_k]
    new_cm = np.zeros_like(cm)
    for i_new, i_old in enumerate(perm):
        for j_new, j_old in enumerate(perm):
            new_cm[i_new, j_new] = cm[i_old, j_old]
    return new_tpm, new_cm


def subset_label(subset: tuple[int, ...], labels: tuple[str, ...] = NODE_LABELS) -> str:
    return "".join(labels[i] for i in subset)


def evaluate_cell(task: dict[str, Any]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 multi-node subsets for a single cell."""
    configure_pyphi(precision=task.get("precision", 13))
    d = float(task["d"])
    h = float(task["h"])
    rule = str(task["rule"])
    eps = float(task["eps"])
    tag = str(task["tag"])
    decouple_c = bool(task.get("decouple_c", False))
    perm = task.get("perm", None)

    tpm, cm = build_tpm_and_cm(d, h, rule, eps, decouple_c=decouple_c)
    labels = NODE_LABELS
    if perm is not None:
        perm = tuple(perm)
        tpm, cm = permute_tpm_and_cm(tpm, cm, perm)
        labels = tuple(NODE_LABELS[i] for i in perm)

    net = pyphi.Network(tpm, cm=cm, node_labels=labels)

    sia_calls = 0
    reachable_states = 0
    unreachable_states = 0
    positive_states = 0
    negative_sia_count = 0
    min_raw_phi = 0.0
    max_raw_phi_4 = 0.0
    phi4_clamped_list: list[float] = []
    phi4_raw_list: list[float] = []
    max_sub_phi_list: list[float] = []

    unique_4node_wins = 0
    tied_4node_wins = 0
    unique_eb_wins = 0
    tied_eb_wins = 0
    unique_cwe_wins = 0
    unique_cwb_wins = 0
    unique_ceb_wins = 0
    tie_states = 0

    # Node inclusion across positive states:
    # strict = node is in EVERY tied winning complex on that state
    # any_win = node is in AT LEAST ONE tied winning complex on that state
    incl_strict = {lbl: 0 for lbl in NODE_LABELS}
    incl_any = {lbl: 0 for lbl in NODE_LABELS}
    winner_counts: dict[str, int] = {}
    state_details: list[dict[str, Any]] = []

    for idx in range(16):
        state = convert.le_index2state(idx, 4)
        sub_phis: dict[tuple[int, ...], float] = {}
        try:
            for subset in MULTI_SUBSETS:
                sub = pyphi.Subsystem(net, state, nodes=subset)
                res = new_big_phi.sia(sub)
                sia_calls += 1
                raw = float(res.phi)
                if raw < -1e-12:
                    negative_sia_count += 1
                    if raw < min_raw_phi:
                        min_raw_phi = raw
                sub_phis[subset] = raw
        except exceptions.StateUnreachableError:
            unreachable_states += 1
            continue

        reachable_states += 1
        raw_phi4 = sub_phis[(0, 1, 2, 3)]
        clamped_phi4 = max(0.0, raw_phi4)
        phi4_raw_list.append(raw_phi4)
        phi4_clamped_list.append(clamped_phi4)
        if raw_phi4 > max_raw_phi_4:
            max_raw_phi_4 = raw_phi4

        clamped_map = {s: max(0.0, v) for s, v in sub_phis.items()}
        best_phi = max(clamped_map.values())
        max_sub_phi_list.append(best_phi)

        if best_phi > POS_TOL:
            positive_states += 1
            winners = sorted(
                [s for s, v in clamped_map.items() if abs(v - best_phi) <= TIE_TOL]
            )
            winner_labels = sorted(
                ["".join(sorted(labels[i] for i in s)) for s in winners]
            )
            win_key = "|".join(winner_labels)
            winner_counts[win_key] = winner_counts.get(win_key, 0) + 1
            if len(winners) > 1:
                tie_states += 1

            # Canonicalize winner sets in original C/W/E/B names
            win_sets = [frozenset(labels[i] for i in s) for s in winners]
            if len(win_sets) == 1:
                ws = win_sets[0]
                if ws == frozenset({"C", "W", "E", "B"}):
                    unique_4node_wins += 1
                elif ws == frozenset({"E", "B"}):
                    unique_eb_wins += 1
                elif ws == frozenset({"C", "W", "E"}):
                    unique_cwe_wins += 1
                elif ws == frozenset({"C", "W", "B"}):
                    unique_cwb_wins += 1
                elif ws == frozenset({"C", "E", "B"}):
                    unique_ceb_wins += 1
            else:
                if frozenset({"C", "W", "E", "B"}) in win_sets:
                    tied_4node_wins += 1
                if frozenset({"E", "B"}) in win_sets:
                    tied_eb_wins += 1

            for lbl in NODE_LABELS:
                if all(lbl in ws for ws in win_sets):
                    incl_strict[lbl] += 1
                if any(lbl in ws for ws in win_sets):
                    incl_any[lbl] += 1

            if task.get("keep_state_details", False):
                state_details.append(
                    {
                        "state": list(state),
                        "phi4_raw": raw_phi4,
                        "phi4_clamped": clamped_phi4,
                        "best_phi": best_phi,
                        "winners": winner_labels,
                    }
                )
        elif task.get("keep_state_details", False):
            state_details.append(
                {
                    "state": list(state),
                    "phi4_raw": raw_phi4,
                    "phi4_clamped": clamped_phi4,
                    "best_phi": best_phi,
                    "winners": [],
                }
            )

    denom = positive_states if positive_states > 0 else 1
    mean_phi4_clamped = float(np.mean(phi4_clamped_list)) if phi4_clamped_list else 0.0
    mean_phi4_raw = float(np.mean(phi4_raw_list)) if phi4_raw_list else 0.0
    mean_best_phi = float(np.mean(max_sub_phi_list)) if max_sub_phi_list else 0.0
    max_best_phi = float(np.max(max_sub_phi_list)) if max_sub_phi_list else 0.0

    return {
        "tag": tag,
        "rule": rule,
        "d": d,
        "h": h,
        "eps": eps,
        "decouple_c": decouple_c,
        "perm": list(perm) if perm is not None else None,
        "cm_edges": int(cm.sum()),
        "sia_calls": sia_calls,
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "positive_states": positive_states,
        "tie_states": tie_states,
        "negative_sia_count": negative_sia_count,
        "min_raw_phi": min_raw_phi,
        "mean_phi4_clamped": mean_phi4_clamped,
        "mean_phi4_raw": mean_phi4_raw,
        "max_phi4_raw": max_raw_phi_4,
        "mean_best_phi": mean_best_phi,
        "max_best_phi": max_best_phi,
        "unique_4node_wins": unique_4node_wins,
        "tied_4node_wins": tied_4node_wins,
        "unique_eb_wins": unique_eb_wins,
        "tied_eb_wins": tied_eb_wins,
        "unique_cwe_wins": unique_cwe_wins,
        "unique_cwb_wins": unique_cwb_wins,
        "unique_ceb_wins": unique_ceb_wins,
        "pct_4node_unique": (100.0 * unique_4node_wins / denom) if positive_states else 0.0,
        "pct_eb_unique": (100.0 * unique_eb_wins / denom) if positive_states else 0.0,
        "incl_C_strict": (100.0 * incl_strict["C"] / denom) if positive_states else 0.0,
        "incl_W_strict": (100.0 * incl_strict["W"] / denom) if positive_states else 0.0,
        "incl_E_strict": (100.0 * incl_strict["E"] / denom) if positive_states else 0.0,
        "incl_B_strict": (100.0 * incl_strict["B"] / denom) if positive_states else 0.0,
        "incl_C_any": (100.0 * incl_any["C"] / denom) if positive_states else 0.0,
        "incl_W_any": (100.0 * incl_any["W"] / denom) if positive_states else 0.0,
        "incl_E_any": (100.0 * incl_any["E"] / denom) if positive_states else 0.0,
        "incl_B_any": (100.0 * incl_any["B"] / denom) if positive_states else 0.0,
        "winner_counts": winner_counts,
        "state_details": state_details,
    }


def _src_loc(obj: Any) -> str:
    try:
        src_file = inspect.getsourcefile(obj)
        _, start_line = inspect.getsourcelines(obj)
        if src_file:
            p = pathlib.Path(src_file)
            parts = p.parts
            if "pyphi" in parts:
                rel = "/".join(parts[parts.index("pyphi") :])
                return f"{rel}:{start_line}"
        return f"{src_file}:{start_line}"
    except Exception:
        return "unknown"


def run_pyphi_audit(
    main_rows: list[dict[str, Any]], quick: bool = False
) -> dict[str, Any]:
    """Actively audit pinned PyPhi 4.0 on this study's actual networks."""
    configure_pyphi(precision=13)
    issues: list[dict[str, Any]] = []

    # 1. Negative sia.phi values across actual study runs
    neg_total = sum(r["negative_sia_count"] for r in main_rows)
    worst_row = min(main_rows, key=lambda r: r["min_raw_phi"])
    issues.append(
        {
            "id": "PYPHI-WEL-01",
            "title": "new_big_phi.sia() returns negative phi values on valid non-degenerate subsystems",
            "severity": "medium",
            "reproduced": neg_total > 0,
            "location": _src_loc(new_big_phi.sia),
            "metrics": {
                "negative_sia_calls_in_grid": neg_total,
                "min_raw_phi": worst_row["min_raw_phi"],
                "worst_cell": {
                    "rule": worst_row["rule"],
                    "d": worst_row["d"],
                    "h": worst_row["h"],
                    "eps": worst_row["eps"],
                },
            },
            "minimal_reproducer": (
                f"build_tpm_and_cm(d={worst_row['d']}, h={worst_row['h']}, "
                f"rule='{worst_row['rule']}', eps={worst_row['eps']}); "
                "new_big_phi.sia(Subsystem(net, state, subset)).phi < 0"
            ),
        }
    )

    # 2. PRECISION=6 vs PRECISION=13 numerical drift & sign/MIP sensitivity
    max_prec_drift = 0.0
    prec_sign_flips = 0
    prec_checked = 0
    prec_example = None
    sample_cells = (
        [("XOR", 0.5, 0.5), ("AND", 0.5, 0.5), ("MAJ", 0.5, 0.5)]
        if quick
        else [
            ("XOR", 0.25, 0.25),
            ("XOR", 0.5, 0.5),
            ("AND", 0.25, 0.75),
            ("AND", 0.5, 0.5),
            ("MAJ", 0.5, 0.5),
            ("MAJ", 0.75, 0.25),
        ]
    )
    for rule, d, h in sample_cells:
        tpm, cm = build_tpm_and_cm(d, h, rule, 0.05)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        states_to_check = range(8) if quick else range(16)
        for idx in states_to_check:
            st = convert.le_index2state(idx, 4)
            configure_pyphi(precision=13)
            phi13 = float(new_big_phi.sia(pyphi.Subsystem(net, st)).phi)
            configure_pyphi(precision=6)
            phi6 = float(new_big_phi.sia(pyphi.Subsystem(net, st)).phi)
            prec_checked += 1
            drift = abs(phi13 - phi6)
            if drift > max_prec_drift:
                max_prec_drift = drift
                prec_example = {
                    "rule": rule,
                    "d": d,
                    "h": h,
                    "state": list(st),
                    "phi13": phi13,
                    "phi6": phi6,
                    "abs_diff": drift,
                }
            if (phi13 > 1e-9) != (phi6 > 1e-9):
                prec_sign_flips += 1
    configure_pyphi(precision=13)
    issues.append(
        {
            "id": "PYPHI-WEL-02",
            "title": "Default PRECISION=6 induces measurable Phi drift and/or sign flips vs PRECISION=13",
            "severity": "high" if (prec_sign_flips > 0 or max_prec_drift > 1e-3) else "low",
            "reproduced": max_prec_drift > 1e-6,
            "location": _src_loc(config),
            "metrics": {
                "states_checked": prec_checked,
                "max_abs_drift": max_prec_drift,
                "sign_flips": prec_sign_flips,
                "worst_example": prec_example,
            },
            "minimal_reproducer": (
                "Compare new_big_phi.sia(Subsystem(net, st)).phi under "
                "config.PRECISION=6 vs config.PRECISION=13 on (rule, d, h, eps=0.05)"
            ),
        }
    )

    # 3. cm=None vs explicit cm slowdown and Phi drift on sparse corner (d=1.0, h=0.0)
    tpm_sp, cm_sp = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    net_explicit = pyphi.Network(tpm_sp, cm=cm_sp, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_sp, cm=None, node_labels=NODE_LABELS)
    n_bench = 4 if quick else 8
    t0 = time.perf_counter()
    phis_exp = [
        float(new_big_phi.sia(pyphi.Subsystem(net_explicit, convert.le_index2state(i, 4))).phi)
        for i in range(n_bench)
    ]
    t_exp = time.perf_counter() - t0
    t0 = time.perf_counter()
    phis_none = [
        float(new_big_phi.sia(pyphi.Subsystem(net_none, convert.le_index2state(i, 4))).phi)
        for i in range(n_bench)
    ]
    t_none = time.perf_counter() - t0
    cm_none_max_drift = max(abs(a - b) for a, b in zip(phis_exp, phis_none))
    cm_none_slowdown = t_none / max(t_exp, 1e-9)
    issues.append(
        {
            "id": "PYPHI-WEL-03",
            "title": "Network(..., cm=None) defaults to fully-connected CM instead of inferring causal support, causing major slowdown",
            "severity": "high" if cm_none_slowdown > 5.0 else "medium",
            "reproduced": cm_none_slowdown > 2.0 or int(net_none.cm.sum()) > int(cm_sp.sum()),
            "location": _src_loc(pyphi.Network.__init__),
            "metrics": {
                "explicit_cm_edges": int(cm_sp.sum()),
                "cm_none_edges": int(net_none.cm.sum()),
                "t_explicit_s": round(t_exp, 5),
                "t_cm_none_s": round(t_none, 5),
                "slowdown_ratio": round(cm_none_slowdown, 3),
                "max_abs_phi_drift": cm_none_max_drift,
            },
            "minimal_reproducer": (
                "tpm, cm = build_tpm_and_cm(1.0, 0.0, 'XOR', 0.05); "
                "Network(tpm, cm=None).cm.sum() == 16 vs exact causal support 8"
            ),
        }
    )

    # 4. Ghost-edge slowdown (adding all-ones cm to sparse (1.0, 0.0) MAJ network)
    tpm_maj, cm_maj = build_tpm_and_cm(1.0, 0.0, "MAJ", 0.05)
    net_maj_exact = pyphi.Network(tpm_maj, cm=cm_maj, node_labels=NODE_LABELS)
    net_maj_ghost = pyphi.Network(tpm_maj, cm=np.ones((4, 4), dtype=int), node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    for i in range(n_bench):
        new_big_phi.sia(pyphi.Subsystem(net_maj_exact, convert.le_index2state(i, 4)))
    t_m_exp = time.perf_counter() - t0
    t0 = time.perf_counter()
    for i in range(n_bench):
        new_big_phi.sia(pyphi.Subsystem(net_maj_ghost, convert.le_index2state(i, 4)))
    t_m_ghost = time.perf_counter() - t0
    ghost_slowdown = t_m_ghost / max(t_m_exp, 1e-9)
    issues.append(
        {
            "id": "PYPHI-WEL-04",
            "title": "Ghost edges in connectivity matrix trigger severe partition-evaluation slowdown without changing TPM",
            "severity": "medium",
            "reproduced": ghost_slowdown > 2.0,
            "location": _src_loc(new_big_phi.sia),
            "metrics": {
                "exact_cm_edges": int(cm_maj.sum()),
                "ghost_cm_edges": 16,
                "t_exact_s": round(t_m_exp, 5),
                "t_ghost_s": round(t_m_ghost, 5),
                "slowdown_ratio": round(ghost_slowdown, 3),
            },
            "minimal_reproducer": (
                "tpm, cm = build_tpm_and_cm(1.0, 0.0, 'MAJ', 0.05); "
                "compare sia() wall time with exact cm (8 edges) vs np.ones((4,4))"
            ),
        }
    )

    # 5. maximal_complex() singleton selection & relabeling tie-order bias
    singleton_wins = 0
    mc_checked = 0
    relabel_flips = 0
    mc_example = None
    relabel_example = None
    perm = (2, 0, 3, 1)  # (E, C, B, W)
    mc_cells = (
        [("MAJ", 1.0, 0.0), ("AND", 1.0, 0.0)]
        if quick
        else [("MAJ", 1.0, 0.0), ("AND", 1.0, 0.0), ("XOR", 1.0, 0.0), ("MAJ", 0.5, 0.5)]
    )
    for rule, d, h in mc_cells:
        tpm, cm = build_tpm_and_cm(d, h, rule, 0.05)
        net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        tpm2, cm2 = permute_tpm_and_cm(tpm, cm, perm)
        labels2 = tuple(NODE_LABELS[i] for i in perm)
        net2 = pyphi.Network(tpm2, cm=cm2, node_labels=labels2)
        n_st = 8 if quick else 16
        for idx in range(n_st):
            st1 = convert.le_index2state(idx, 4)
            st2 = tuple(st1[i] for i in perm)
            mc1 = new_big_phi.maximal_complex(net1, st1)
            mc2 = new_big_phi.maximal_complex(net2, st2)
            mc_checked += 1
            idx1 = getattr(mc1, "node_indices", ()) if not isinstance(mc1, new_big_phi.NullPhiStructure) else ()
            idx2 = getattr(mc2, "node_indices", ()) if not isinstance(mc2, new_big_phi.NullPhiStructure) else ()
            nodes1 = frozenset(NODE_LABELS[i] for i in idx1)
            nodes2 = frozenset(labels2[i] for i in idx2)
            if len(nodes1) == 1 and float(mc1.phi) > 1e-9:
                singleton_wins += 1
                if mc_example is None:
                    mc_example = {
                        "rule": rule,
                        "d": d,
                        "h": h,
                        "state": list(st1),
                        "singleton_node": sorted(nodes1),
                        "phi": float(mc1.phi),
                    }
            if nodes1 != nodes2 and (float(mc1.phi) > 1e-9 or float(mc2.phi) > 1e-9):
                relabel_flips += 1
                if relabel_example is None:
                    relabel_example = {
                        "rule": rule,
                        "d": d,
                        "h": h,
                        "state": list(st1),
                        "orig_winner": sorted(nodes1),
                        "orig_phi": float(mc1.phi),
                        "perm_winner": sorted(nodes2),
                        "perm_phi": float(mc2.phi),
                    }
    issues.append(
        {
            "id": "PYPHI-WEL-05",
            "title": "new_big_phi.maximal_complex() returns 1-node singletons and exhibits node-order tie-breaking bias under relabeling",
            "severity": "high" if (singleton_wins > 0 or relabel_flips > 0) else "low",
            "reproduced": singleton_wins > 0 or relabel_flips > 0,
            "location": _src_loc(new_big_phi.maximal_complex),
            "metrics": {
                "states_checked": mc_checked,
                "singleton_wins": singleton_wins,
                "relabel_winner_flips": relabel_flips,
                "singleton_example": mc_example,
                "relabel_flip_example": relabel_example,
            },
            "minimal_reproducer": (
                "Compare new_big_phi.maximal_complex(net, st) against permuted "
                "node order (E, C, B, W) on (MAJ, d=1.0, h=0.0, eps=0.05)"
            ),
        }
    )

    # 6. sbn2sbs -> sbs2sbn round-trip float drift mutates infer_cm()
    rt_max_drift = 0.0
    rt_networks_mutated = 0
    rt_false_edges = 0
    rt_checked = 0
    for rule in RULES:
        d_list = (0.0, 0.5, 1.0) if quick else D_VALUES
        h_list = (0.0, 0.5, 1.0) if quick else H_VALUES
        for d in d_list:
            for h in h_list:
                tpm, cm_orig = build_tpm_and_cm(d, h, rule, 0.05)
                tpm_md = convert.to_multidimensional(tpm)
                sbs = convert.state_by_node2state_by_state(tpm_md)
                sbn_rt = convert.state_by_state2state_by_node(sbs)
                drift = float(np.max(np.abs(tpm_md - sbn_rt)))
                if drift > rt_max_drift:
                    rt_max_drift = drift
                cm_inferred_orig = pyphi_tpm.ExplicitTPM(tpm_md).infer_cm()
                cm_inferred_rt = pyphi_tpm.ExplicitTPM(sbn_rt).infer_cm()
                rt_checked += 1
                diff_edges = int(np.sum(cm_inferred_rt != cm_inferred_orig))
                if diff_edges > 0:
                    rt_networks_mutated += 1
                    rt_false_edges += diff_edges
    issues.append(
        {
            "id": "PYPHI-WEL-06",
            "title": "state_by_node2state_by_state -> state_by_state2state_by_node round-trip drift causes infer_cm() to inject false edges",
            "severity": "high" if rt_networks_mutated > 0 else "low",
            "reproduced": rt_networks_mutated > 0,
            "location": f"{_src_loc(convert.state_by_state2state_by_node)} & {_src_loc(pyphi_tpm.ExplicitTPM.infer_cm)}",
            "metrics": {
                "networks_checked": rt_checked,
                "max_roundtrip_drift": rt_max_drift,
                "networks_with_mutated_cm": rt_networks_mutated,
                "total_false_edges_injected": rt_false_edges,
            },
            "minimal_reproducer": (
                "tpm, _ = build_tpm_and_cm(1.0, 0.0, 'XOR', 0.05); "
                "sbn_rt = convert.state_by_state2state_by_node(convert.state_by_node2state_by_state(tpm)); "
                "ExplicitTPM(...).infer_cm()(sbn_rt) != ExplicitTPM(...).infer_cm()(tpm)"
            ),
        }
    )

    # 7. ExplicitTPM.conditionally_independent() fails on valid 2D SBN TPM
    tpm_ci, _ = build_tpm_and_cm(0.5, 0.5, "XOR", 0.05)
    ci_err = None
    try:
        pyphi_tpm.ExplicitTPM(tpm_ci).conditionally_independent()
    except Exception as exc:
        ci_err = f"{type(exc).__name__}: {exc}"
    issues.append(
        {
            "id": "PYPHI-WEL-07",
            "title": "ExplicitTPM(2d_sbn).conditionally_independent() raises ValueError instead of accepting 2D state-by-node TPMs",
            "severity": "medium",
            "reproduced": ci_err is not None,
            "location": _src_loc(pyphi_tpm.ExplicitTPM.conditionally_independent),
            "metrics": {"error": ci_err, "tpm_shape": list(tpm_ci.shape)},
            "minimal_reproducer": (
                "tpm, _ = build_tpm_and_cm(0.5, 0.5, 'XOR', 0.05); "
                "pyphi.tpm.ExplicitTPM(tpm).conditionally_independent()"
            ),
        }
    )

    # 8. StateUnreachableError message doubles after pickle round-trip
    exc_orig = exceptions.StateUnreachableError((0, 0, 0, 0))
    msg_before = str(exc_orig)
    exc_unpickled = pickle.loads(pickle.dumps(exc_orig))
    msg_after = str(exc_unpickled)
    issues.append(
        {
            "id": "PYPHI-WEL-08",
            "title": "StateUnreachableError doubles its error message after pickle round-trip (affecting multiprocessing workers)",
            "severity": "low",
            "reproduced": msg_before != msg_after,
            "location": _src_loc(exceptions.StateUnreachableError),
            "metrics": {
                "msg_before": msg_before,
                "msg_after": msg_after,
            },
            "minimal_reproducer": (
                "e = pyphi.exceptions.StateUnreachableError((0,0,0,0)); "
                "str(pickle.loads(pickle.dumps(e))) != str(e)"
            ),
        }
    )

    # 9. NullPhiStructure lacks node_indices attribute (breaks duck-typing with SystemIrreducibilityAnalysis)
    null_ps = new_big_phi.NullPhiStructure()
    null_attr_err = None
    try:
        _ = null_ps.node_indices
    except Exception as exc:
        null_attr_err = f"{type(exc).__name__}: {exc}"
    issues.append(
        {
            "id": "PYPHI-WEL-09",
            "title": "NullPhiStructure returned by maximal_complex() lacks .node_indices, breaking duck-typing with SystemIrreducibilityAnalysis",
            "severity": "medium",
            "reproduced": null_attr_err is not None,
            "location": _src_loc(new_big_phi.NullPhiStructure),
            "metrics": {"error": null_attr_err},
            "minimal_reproducer": "pyphi.new_big_phi.NullPhiStructure().node_indices  # raises AttributeError",
        }
    )

    reproduced_count = sum(1 for it in issues if it["reproduced"])
    return {
        "pyphi_pinned_commit": "b78d0e342",
        "reproduced_count": reproduced_count,
        "total_checks": len(issues),
        "issues": issues,
    }


def run_study(jobs: int = 2, quick: bool = False, write_outputs: bool = True) -> dict[str, Any]:
    t_start = time.perf_counter()
    n_py_before, sha_before = pyphi_source_sha256()
    jobs = max(1, min(jobs, 2))

    # Build task list
    tasks: list[dict[str, Any]] = []
    if quick:
        # Compact CI subset: corners + center for all 3 rules at eps=0.05,
        # plus eps=0.50 collapse control, C1 decoupled control, C2 relabeling control
        quick_dh = ((0.0, 0.0), (1.0, 0.0), (0.5, 0.5), (1.0, 1.0))
        for rule in RULES:
            for d, h in quick_dh:
                tasks.append(
                    {
                        "tag": "main",
                        "rule": rule,
                        "d": d,
                        "h": h,
                        "eps": 0.05,
                        "keep_state_details": (d, h) in ((1.0, 0.0), (1.0, 1.0)),
                    }
                )
            # C1 control: C decoupled at (0.5, 0.5)
            tasks.append(
                {"tag": "ctrl_C1", "rule": rule, "d": 0.5, "h": 0.5, "eps": 0.05, "decouple_c": True}
            )
            # C2 control: relabeling at (1.0, 1.0)
            tasks.append(
                {
                    "tag": "ctrl_C2",
                    "rule": rule,
                    "d": 1.0,
                    "h": 1.0,
                    "eps": 0.05,
                    "perm": (2, 0, 3, 1),
                    "keep_state_details": True,
                }
            )
            # C3 control: eps = 0.50 collapse at (0.5, 0.5)
            tasks.append({"tag": "ctrl_C3", "rule": rule, "d": 0.5, "h": 0.5, "eps": 0.50})
    else:
        # 1. Main 75-cell grid at eps = 0.05
        for rule in RULES:
            for d in D_VALUES:
                for h in H_VALUES:
                    tasks.append(
                        {
                            "tag": "main",
                            "rule": rule,
                            "d": d,
                            "h": h,
                            "eps": 0.05,
                            "keep_state_details": (d, h) in ((0.0, 0.0), (1.0, 0.0), (0.5, 0.5), (1.0, 1.0)),
                        }
                    )
        # 2. Noise sweep (48 non-overlapping cells; eps=0.05 reused from main)
        for rule in RULES:
            for d, h in NOISE_ANCHORS:
                for eps in NOISE_EPS_VALUES:
                    if abs(eps - 0.05) < 1e-12:
                        continue
                    tasks.append({"tag": "noise", "rule": rule, "d": d, "h": h, "eps": eps})
        # 3. Deterministic anchors (15 cells at eps = 0.0)
        for rule in RULES:
            for d, h in DET_ANCHORS:
                tasks.append({"tag": "det", "rule": rule, "d": d, "h": h, "eps": 0.0})
        # 4. Control C1: C decoupled (9 cells)
        for rule in RULES:
            for d, h in ((0.0, 0.0), (0.5, 0.5), (1.0, 1.0)):
                tasks.append(
                    {"tag": "ctrl_C1", "rule": rule, "d": d, "h": h, "eps": 0.05, "decouple_c": True}
                )
        # 5. Control C2: Node relabeling (9 cells)
        for rule in RULES:
            for d, h in ((0.0, 0.0), (0.5, 0.5), (1.0, 1.0)):
                tasks.append(
                    {
                        "tag": "ctrl_C2",
                        "rule": rule,
                        "d": d,
                        "h": h,
                        "eps": 0.05,
                        "perm": (2, 0, 3, 1),
                        "keep_state_details": True,
                    }
                )

    if jobs == 1:
        results = [evaluate_cell(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(evaluate_cell, tasks))

    main_rows = [r for r in results if r["tag"] == "main"]
    noise_rows = [r for r in results if r["tag"] == "noise"]
    det_rows = [r for r in results if r["tag"] == "det"]
    c1_rows = [r for r in results if r["tag"] == "ctrl_C1"]
    c2_rows = [r for r in results if r["tag"] == "ctrl_C2"]
    c3_rows = (
        [r for r in results if r["tag"] == "ctrl_C3"]
        if quick
        else [r for r in noise_rows if abs(r["eps"] - 0.50) < 1e-12]
    )

    # Index main rows by (rule, d, h)
    main_by_key = {(r["rule"], r["d"], r["h"]): r for r in main_rows}

    # --- Controls ---
    c1_max_c_incl = max((r["incl_C_any"] for r in c1_rows), default=0.0)
    c1_max_phi4 = max((r["max_phi4_raw"] for r in c1_rows), default=0.0)
    c1_pass = (c1_max_c_incl == 0.0) and (abs(c1_max_phi4) <= 1e-12)

    c2_max_phi4_diff = 0.0
    c2_winner_mismatches = 0
    c2_pairs_checked = 0
    for r_perm in c2_rows:
        r_orig = main_by_key[(r_perm["rule"], r_perm["d"], r_perm["h"])]
        perm = tuple(r_perm["perm"])
        orig_by_state = {tuple(sd["state"]): sd for sd in r_orig["state_details"]}
        for sd_p in r_perm["state_details"]:
            # Map permuted state back to original C,W,E,B coordinates
            st_p = sd_p["state"]
            st_orig = [0, 0, 0, 0]
            for k, old_k in enumerate(perm):
                st_orig[old_k] = st_p[k]
            sd_o = orig_by_state[tuple(st_orig)]
            diff = abs(sd_p["phi4_clamped"] - sd_o["phi4_clamped"])
            if diff > c2_max_phi4_diff:
                c2_max_phi4_diff = diff
            if sd_p["winners"] != sd_o["winners"]:
                c2_winner_mismatches += 1
            c2_pairs_checked += 1
    c2_pass = (c2_max_phi4_diff <= 1e-9) and (c2_winner_mismatches == 0)

    c3_max_phi = max((r["max_best_phi"] for r in c3_rows), default=0.0)
    c3_pass = c3_max_phi <= 1e-12

    # --- PyPhi 4.0 Upstream Audit ---
    audit = run_pyphi_audit(main_rows, quick=quick)

    # --- Evaluate H1-H6 ---
    # H1: At (d=1.0, h=0.0, eps=0.05), C and W have 0.0% inclusion (any) and {E,B} is unique winner on 100% of positive states in all 3 rules
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        r = main_by_key[(rule, 1.0, 0.0)]
        ok = (
            r["positive_states"] > 0
            and r["incl_C_any"] == 0.0
            and r["incl_W_any"] == 0.0
            and abs(r["pct_eb_unique"] - 100.0) <= 1e-9
        )
        h1_details[rule] = {
            "positive_states": r["positive_states"],
            "incl_C_any": r["incl_C_any"],
            "incl_W_any": r["incl_W_any"],
            "pct_eb_unique": r["pct_eb_unique"],
            "pass": ok,
        }
        h1_ok = h1_ok and ok

    # H2: At d=1.0, eps=0.05, h=0.0 -> h=1.0 raises C inclusion (any) from 0.0% to >= 50.0% in every rule
    h2_details = {}
    h2_ok = True
    for rule in RULES:
        r0 = main_by_key[(rule, 1.0, 0.0)]
        r1 = main_by_key[(rule, 1.0, 1.0)]
        ok = (
            r0["incl_C_any"] == 0.0
            and r1["positive_states"] > 0
            and r1["incl_C_any"] >= 50.0
        )
        h2_details[rule] = {
            "h0_incl_C_any": r0["incl_C_any"],
            "h1_incl_C_any": r1["incl_C_any"],
            "h1_incl_C_strict": r1["incl_C_strict"],
            "h1_positive_states": r1["positive_states"],
            "pass": ok,
        }
        h2_ok = h2_ok and ok

    # H3: At (d=1.0, h=1.0, eps=0.05), full 4-node {C,W,E,B} is unique winner on >= 25.0% of positive states in >= 2 of 3 rules
    h3_details = {}
    h3_rules_passing = 0
    for rule in RULES:
        r1 = main_by_key[(rule, 1.0, 1.0)]
        ok = r1["positive_states"] > 0 and r1["pct_4node_unique"] >= 25.0
        if ok:
            h3_rules_passing += 1
        h3_details[rule] = {
            "positive_states": r1["positive_states"],
            "unique_4node_wins": r1["unique_4node_wins"],
            "pct_4node_unique": r1["pct_4node_unique"],
            "winner_counts": r1["winner_counts"],
            "pass": ok,
        }
    h3_ok = h3_rules_passing >= 2

    # H4: Mean clamped Phi_4 across main grid strictly orders XOR > AND > MAJ
    mean_phi4_by_rule = {
        rule: float(np.mean([r["mean_phi4_clamped"] for r in main_rows if r["rule"] == rule]))
        for rule in RULES
    }
    h4_ok = (
        mean_phi4_by_rule["XOR"] > mean_phi4_by_rule["AND"]
        and mean_phi4_by_rule["AND"] > mean_phi4_by_rule["MAJ"]
    )

    # H5: Monotonic noise decay across eps in {0.01, 0.05, 0.15, 0.30, 0.50} pooled over 4 anchors
    h5_details: dict[str, Any] = {}
    h5_ok = True
    if not quick:
        noise_all = noise_rows + [
            r for r in main_rows if (r["d"], r["h"]) in NOISE_ANCHORS
        ]
        for rule in RULES:
            curve = []
            for eps in NOISE_EPS_VALUES:
                vals = [
                    r["mean_phi4_clamped"]
                    for r in noise_all
                    if r["rule"] == rule and abs(r["eps"] - eps) < 1e-12
                ]
                curve.append(float(np.mean(vals)))
            monotone = all(curve[i] >= curve[i + 1] - 1e-12 for i in range(len(curve) - 1)) and (
                curve[0] > curve[-1]
            )
            zero_end = abs(curve[-1]) <= 1e-12
            ok = monotone and zero_end
            h5_details[rule] = {
                "eps_values": list(NOISE_EPS_VALUES),
                "mean_phi4_clamped": curve,
                "monotone": monotone,
                "zero_at_050": zero_end,
                "pass": ok,
            }
            h5_ok = h5_ok and ok
    else:
        h5_ok = False
        h5_details = {"note": "skipped in --quick mode"}

    # H6: >= 5 distinct upstream PyPhi 4.0 issues reproduced
    h6_ok = audit["reproduced_count"] >= 5

    n_py_after, sha_after = pyphi_source_sha256()
    sha_unchanged = (n_py_before == n_py_after) and (sha_before == sha_after)

    total_sia_calls = sum(r["sia_calls"] for r in results)
    elapsed_s = time.perf_counter() - t_start

    summary = {
        "study": "algorithmic_welfare_benefits_eligibility_n4",
        "mode": "quick" if quick else "full",
        "elapsed_s": round(elapsed_s, 3),
        "pyphi_integrity": {
            "py_file_count_before": n_py_before,
            "py_file_count_after": n_py_after,
            "sha256_before": sha_before,
            "sha256_after": sha_after,
            "unchanged": sha_unchanged,
            "graphillion_stub_disclosed": True,
        },
        "scale": {
            "total_cells": len(results),
            "main_cells": len(main_rows),
            "noise_extra_cells": len(noise_rows),
            "det_anchor_cells": len(det_rows),
            "c1_cells": len(c1_rows),
            "c2_cells": len(c2_rows),
            "total_exact_sia_calls": total_sia_calls,
        },
        "controls": {
            "C1_decoupled_C": {
                "pass": c1_pass,
                "max_incl_C_any": c1_max_c_incl,
                "max_phi4_raw": c1_max_phi4,
            },
            "C2_relabeling_invariance": {
                "pass": c2_pass,
                "pairs_checked": c2_pairs_checked,
                "max_phi4_diff": c2_max_phi4_diff,
                "winner_mismatches": c2_winner_mismatches,
            },
            "C3_eps050_collapse": {
                "pass": c3_pass,
                "max_best_phi": c3_max_phi,
            },
        },
        "hypotheses": {
            "H1": {"supported": h1_ok, "details": h1_details},
            "H2": {"supported": h2_ok, "details": h2_details},
            "H3": {"supported": h3_ok, "rules_passing": h3_rules_passing, "details": h3_details},
            "H4": {"supported": h4_ok, "mean_phi4_by_rule": mean_phi4_by_rule},
            "H5": {"supported": h5_ok, "details": h5_details},
            "H6": {
                "supported": h6_ok,
                "reproduced_count": audit["reproduced_count"],
                "total_checks": audit["total_checks"],
            },
        },
        "det_anchors_summary": [
            {
                "rule": r["rule"],
                "d": r["d"],
                "h": r["h"],
                "reachable_states": r["reachable_states"],
                "unreachable_states": r["unreachable_states"],
                "positive_states": r["positive_states"],
                "mean_phi4_clamped": r["mean_phi4_clamped"],
                "pct_4node_unique": r["pct_4node_unique"],
                "pct_eb_unique": r["pct_eb_unique"],
                "incl_C_any": r["incl_C_any"],
            }
            for r in det_rows
        ],
    }

    if write_outputs and not quick:
        out_dir = pathlib.Path(__file__).resolve().parent / "results"
        out_dir.mkdir(parents=True, exist_ok=True)
        csv_fields = [
            "tag",
            "rule",
            "d",
            "h",
            "eps",
            "decouple_c",
            "cm_edges",
            "sia_calls",
            "reachable_states",
            "unreachable_states",
            "positive_states",
            "tie_states",
            "negative_sia_count",
            "min_raw_phi",
            "mean_phi4_clamped",
            "mean_phi4_raw",
            "max_phi4_raw",
            "mean_best_phi",
            "max_best_phi",
            "unique_4node_wins",
            "tied_4node_wins",
            "unique_eb_wins",
            "tied_eb_wins",
            "unique_cwe_wins",
            "unique_cwb_wins",
            "unique_ceb_wins",
            "pct_4node_unique",
            "pct_eb_unique",
            "incl_C_strict",
            "incl_W_strict",
            "incl_E_strict",
            "incl_B_strict",
            "incl_C_any",
            "incl_W_any",
            "incl_E_any",
            "incl_B_any",
        ]
        with open(out_dir / "grid_results.csv", "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=csv_fields)
            writer.writeheader()
            for r in results:
                writer.writerow({k: r[k] for k in csv_fields})
        with open(out_dir / "summary.json", "w") as f:
            json.dump(summary, f, indent=2)
        with open(out_dir / "pyphi_audit.json", "w") as f:
            json.dump(audit, f, indent=2)

    # Print deterministic CI-friendly summary lines
    print(f"STUDY: algorithmic_welfare_benefits_eligibility_n4 ({'QUICK' if quick else 'FULL'})")
    print(f"PYPHI_SHA256_UNCHANGED: {sha_unchanged} ({n_py_after} files)")
    print(f"SCALE: {len(results)} cells, {total_sia_calls} exact sia calls")
    print(f"C1_DECOUPLED_C: {'PASS' if c1_pass else 'FAIL'} (max_incl_C={c1_max_c_incl:.1f}%, max_phi4={c1_max_phi4:.6f})")
    print(f"C2_RELABELING: {'PASS' if c2_pass else 'FAIL'} (pairs={c2_pairs_checked}, max_diff={c2_max_phi4_diff:.2e}, mismatches={c2_winner_mismatches})")
    print(f"C3_EPS050_COLLAPSE: {'PASS' if c3_pass else 'FAIL'} (max_phi={c3_max_phi:.6f})")
    print(f"H1_AUTOMATED_EXPULSION: {'SUPPORTED' if h1_ok else 'REFUTED'}")
    print(f"H2_FAIR_HEARING_RESTORES_C: {'SUPPORTED' if h2_ok else 'REFUTED'}")
    print(f"H3_FULL_4NODE_REINTEGRATION: {'SUPPORTED' if h3_ok else 'REFUTED'} ({h3_rules_passing}/3 rules >=25%)")
    print(
        f"H4_RULE_ORDERING: {'SUPPORTED' if h4_ok else 'REFUTED'} "
        f"(XOR={mean_phi4_by_rule['XOR']:.6f}, AND={mean_phi4_by_rule['AND']:.6f}, MAJ={mean_phi4_by_rule['MAJ']:.6f})"
    )
    if not quick:
        print(f"H5_MONOTONE_NOISE_DECAY: {'SUPPORTED' if h5_ok else 'REFUTED'}")
    print(f"H6_PYPHI_AUDIT: {'SUPPORTED' if h6_ok else 'REFUTED'} ({audit['reproduced_count']}/{audit['total_checks']} reproduced)")
    print(f"{'QUICK OK' if quick else 'FULL OK'} ({elapsed_s:.2f}s)")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Automated Public Benefits Eligibility & Fair-Hearing Triad (n=4)")
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI subset (<40s)")
    args = parser.parse_args()
    run_study(jobs=args.jobs, quick=args.quick, write_outputs=not args.quick)


if __name__ == "__main__":
    main()
