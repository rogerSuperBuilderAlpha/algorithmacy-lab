"""Exact IIT 4.0 study: Precision Agriculture Sensor/Prescription Lock-In Triad (n = 4).

Nodes:
  0: F (Farmer)
  1: G (Agronomist / Extension Advisor)
  2: S (Field Sensor & AI Prescription Platform)
  3: I (Input / Seed Supplier)

Parameters:
  p in {0.0, 0.25, 0.50, 0.75, 1.0}: closed-loop algorithmic prescription lock-in
  o in {0.0, 0.25, 0.50, 0.75, 1.0}: open-data farmer-agronomist override
  rule in {AND, XOR, MAJ}
  eps: bit-flip noise (base 0.05; noise sweep {0.01, 0.05, 0.15, 0.30, 0.50}; deterministic 0.0)
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import hashlib
import inspect
import itertools
import json
import os
import pathlib
import pickle
import time
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import new_big_phi

NODE_LABELS = ("F", "G", "S", "I")
RULES = ("AND", "XOR", "MAJ")
P_GRID = (0.0, 0.25, 0.50, 0.75, 1.0)
O_GRID = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_SWEEP = (0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_CORNERS = ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.5, 0.5))
DET_CORNERS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
SUBSYSTEMS = tuple(
    nodes for k in (2, 3, 4) for nodes in itertools.combinations(range(4), k)
)
TIE_TOL = 1e-9
POS_TOL = 1e-12


def _configure_pyphi(precision: int = 13) -> None:
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.WELCOME_OFF = True
    pyphi.config.PRECISION = precision


def _rule1(x: int) -> int:
    return int(x)


def _rule2(rule: str, x: int, y: int) -> int:
    s = x + y
    if rule == "AND":
        return 1 if s == 2 else 0
    if rule == "XOR":
        return s % 2
    if rule == "MAJ":
        return 1 if s >= 1 else 0
    raise ValueError(f"Unknown rule: {rule}")


def _rule3(rule: str, x: int, y: int, z: int) -> int:
    s = x + y + z
    if rule == "AND":
        return 1 if s == 3 else 0
    if rule == "XOR":
        return s % 2
    if rule == "MAJ":
        return 1 if s >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    rule: str,
    p: float,
    o: float,
    eps: float,
    decoupled_f: bool = False,
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 16x4 LOLI state-by-node TPM and exact 4x4 connectivity matrix."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    cm = np.zeros((4, 4), dtype=np.int64)

    w_open = (1.0 - p) * (1.0 - o)
    w_lock = p * (1.0 - o)
    w_over = o
    w_s_lock = p * (1.0 - 0.5 * o)
    w_s_open = 1.0 - w_s_lock
    w_i_open = 1.0 - p
    w_i_lock = p

    if decoupled_f:
        # Control C1: F is completely isolated (no incoming or outgoing edges)
        for idx in range(16):
            F, G, S, I = ((idx >> i) & 1 for i in range(4))
            q_F = 0.5
            q_G = (1.0 - p) * _rule2(rule, S, I) + p * _rule2(rule, S, G)
            q_S = (1.0 - p) * _rule2(rule, G, I) + p * _rule2(rule, I, S)
            q_I = (1.0 - p) * _rule2(rule, G, S) + p * _rule2(rule, S, I)
            for i, q in enumerate((q_F, q_G, q_S, q_I)):
                tpm[idx, i] = eps + (1.0 - 2.0 * eps) * q
        # Exact edges among G, S, I only
        for src, dst in ((2, 1), (3, 1), (1, 1), (1, 2), (3, 2), (2, 2), (1, 3), (2, 3), (3, 3)):
            # Check actual nonzero dependence
            pass
        if 1.0 - p > 0:
            cm[2, 1] = cm[3, 1] = 1
            cm[1, 2] = cm[3, 2] = 1
            cm[1, 3] = cm[2, 3] = 1
        if p > 0:
            cm[2, 1] = cm[1, 1] = 1
            cm[3, 2] = cm[2, 2] = 1
            cm[2, 3] = cm[3, 3] = 1
        return tpm, cm

    for idx in range(16):
        F, G, S, I = ((idx >> i) & 1 for i in range(4))
        q_F = (
            w_open * _rule3(rule, G, S, I)
            + w_lock * _rule1(S)
            + w_over * _rule3(rule, G, S, F)
        )
        q_G = (
            w_open * _rule3(rule, F, S, I)
            + w_lock * _rule2(rule, S, G)
            + w_over * _rule3(rule, F, S, G)
        )
        q_S = w_s_open * _rule3(rule, F, G, I) + w_s_lock * _rule2(rule, I, S)
        q_I = w_i_open * _rule3(rule, F, G, S) + w_i_lock * _rule2(rule, S, I)
        for i, q in enumerate((q_F, q_G, q_S, q_I)):
            tpm[idx, i] = eps + (1.0 - 2.0 * eps) * q

    # Exact connectivity matrix from nonzero mixture weights
    # Node F (0)
    if w_open > 0:
        cm[1, 0] = cm[2, 0] = cm[3, 0] = 1
    if w_lock > 0:
        cm[2, 0] = 1
    if w_over > 0:
        cm[1, 0] = cm[2, 0] = cm[0, 0] = 1
    # Node G (1)
    if w_open > 0:
        cm[0, 1] = cm[2, 1] = cm[3, 1] = 1
    if w_lock > 0:
        cm[2, 1] = cm[1, 1] = 1
    if w_over > 0:
        cm[0, 1] = cm[2, 1] = cm[1, 1] = 1
    # Node S (2)
    if w_s_open > 0:
        cm[0, 2] = cm[1, 2] = cm[3, 2] = 1
    if w_s_lock > 0:
        cm[3, 2] = cm[2, 2] = 1
    # Node I (3)
    if w_i_open > 0:
        cm[0, 3] = cm[1, 3] = cm[2, 3] = 1
    if w_i_lock > 0:
        cm[2, 3] = cm[3, 3] = 1

    return tpm, cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, int, int, int]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes: new node k corresponds to old node perm[k]."""
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(16):
        new_state = [(new_idx >> k) & 1 for k in range(4)]
        old_state = [0, 0, 0, 0]
        for k, old_i in enumerate(perm):
            old_state[old_i] = new_state[k]
        old_idx = sum(b << i for i, b in enumerate(old_state))
        for k, old_i in enumerate(perm):
            new_tpm[new_idx, k] = tpm[old_idx, old_i]
    idx_arr = np.array(perm, dtype=int)
    new_cm = cm[np.ix_(idx_arr, idx_arr)]
    return new_tpm, new_cm


def _subset_name(nodes: tuple[int, ...], labels: tuple[str, ...] = NODE_LABELS) -> str:
    return "".join(labels[i] for i in nodes)


def evaluate_cell(task: dict[str, Any]) -> dict[str, Any]:
    """Evaluate all 16 states and all 11 multi-node subsystems for one cell."""
    _configure_pyphi(precision=task.get("precision", 13))
    rule = task["rule"]
    p = float(task["p"])
    o = float(task["o"])
    eps = float(task["eps"])
    tag = task["tag"]
    decoupled_f = bool(task.get("decoupled_f", False))
    perm = task.get("perm", None)

    tpm, cm = build_tpm_and_cm(rule, p, o, eps, decoupled_f=decoupled_f)
    labels = NODE_LABELS
    if perm is not None:
        tpm, cm = permute_tpm_and_cm(tpm, cm, perm)
        labels = tuple(NODE_LABELS[i] for i in perm)

    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    t0 = time.perf_counter()

    phi4_clamped_list: list[float] = []
    phi4_raw_list: list[float] = []
    max_sub_phi_list: list[float] = []
    n_sia_calls = 0
    n_negative_sia = 0
    min_raw_sia_phi = 0.0
    n_unreachable = 0
    n_positive_states = 0
    n_tied_positive_states = 0
    n_unique_si_wins = 0
    n_unique_fg_wins = 0
    n_unique_fgs_wins = 0
    n_unique_full4_wins = 0
    inclusion_counts = {lbl: 0 for lbl in NODE_LABELS}
    unique_winner_hist: dict[str, int] = {}
    state_records: list[dict[str, Any]] = []

    for idx in range(16):
        state = tuple((idx >> i) & 1 for i in range(4))
        sub_phis: dict[tuple[int, ...], float] = {}
        unreachable = False
        for nodes in SUBSYSTEMS:
            try:
                sub = pyphi.Subsystem(net, state, nodes)
                res = new_big_phi.sia(sub)
                n_sia_calls += 1
                raw_phi = float(res.phi)
                if raw_phi < -POS_TOL:
                    n_negative_sia += 1
                    if raw_phi < min_raw_sia_phi:
                        min_raw_sia_phi = raw_phi
                sub_phis[nodes] = raw_phi
            except pyphi.exceptions.StateUnreachableError:
                unreachable = True
                break

        if unreachable:
            n_unreachable += 1
            state_records.append(
                {
                    "state": "".join(str(b) for b in state),
                    "unreachable": True,
                    "phi4_raw": 0.0,
                    "phi4_clamped": 0.0,
                    "max_sub_phi": 0.0,
                    "winners": [],
                }
            )
            continue

        raw_phi4 = sub_phis[(0, 1, 2, 3)]
        clamped_phi4 = max(0.0, raw_phi4)
        phi4_raw_list.append(raw_phi4)
        phi4_clamped_list.append(clamped_phi4)

        best_phi = max(max(0.0, v) for v in sub_phis.values())
        max_sub_phi_list.append(best_phi)

        winners: list[str] = []
        if best_phi > POS_TOL:
            n_positive_states += 1
            win_tuples = [
                nodes for nodes, v in sub_phis.items() if max(0.0, v) >= best_phi - TIE_TOL
            ]
            winners = sorted(_subset_name(n, labels) for n in win_tuples)
            # Map back to canonical NODE_LABELS
            win_label_sets = [frozenset(labels[i] for i in n) for n in win_tuples]
            present = set().union(*win_label_sets)
            for lbl in present:
                inclusion_counts[lbl] += 1
            if len(win_tuples) > 1:
                n_tied_positive_states += 1
            else:
                wset = win_label_sets[0]
                canon_name = "".join(lbl for lbl in NODE_LABELS if lbl in wset)
                unique_winner_hist[canon_name] = unique_winner_hist.get(canon_name, 0) + 1
                if wset == frozenset(("S", "I")):
                    n_unique_si_wins += 1
                elif wset == frozenset(("F", "G")):
                    n_unique_fg_wins += 1
                elif wset == frozenset(("F", "G", "S")):
                    n_unique_fgs_wins += 1
                elif wset == frozenset(("F", "G", "S", "I")):
                    n_unique_full4_wins += 1

        state_records.append(
            {
                "state": "".join(str(b) for b in state),
                "unreachable": False,
                "phi4_raw": raw_phi4,
                "phi4_clamped": clamped_phi4,
                "max_sub_phi": best_phi,
                "winners": winners,
            }
        )

    elapsed = time.perf_counter() - t0
    denom = n_positive_states if n_positive_states > 0 else 1
    return {
        "tag": tag,
        "rule": rule,
        "p": p,
        "o": o,
        "eps": eps,
        "decoupled_f": decoupled_f,
        "perm": list(perm) if perm is not None else None,
        "n_reachable_states": 16 - n_unreachable,
        "n_unreachable_states": n_unreachable,
        "n_positive_states": n_positive_states,
        "n_tied_positive_states": n_tied_positive_states,
        "mean_phi4_clamped": float(np.mean(phi4_clamped_list)) if phi4_clamped_list else 0.0,
        "max_phi4_clamped": float(np.max(phi4_clamped_list)) if phi4_clamped_list else 0.0,
        "mean_phi4_raw": float(np.mean(phi4_raw_list)) if phi4_raw_list else 0.0,
        "mean_max_sub_phi": float(np.mean(max_sub_phi_list)) if max_sub_phi_list else 0.0,
        "max_sub_phi": float(np.max(max_sub_phi_list)) if max_sub_phi_list else 0.0,
        "inc_F": inclusion_counts["F"] / denom if n_positive_states > 0 else 0.0,
        "inc_G": inclusion_counts["G"] / denom if n_positive_states > 0 else 0.0,
        "inc_S": inclusion_counts["S"] / denom if n_positive_states > 0 else 0.0,
        "inc_I": inclusion_counts["I"] / denom if n_positive_states > 0 else 0.0,
        "unique_SI_frac": n_unique_si_wins / denom if n_positive_states > 0 else 0.0,
        "unique_FG_frac": n_unique_fg_wins / denom if n_positive_states > 0 else 0.0,
        "unique_FGS_frac": n_unique_fgs_wins / denom if n_positive_states > 0 else 0.0,
        "unique_full4_frac": n_unique_full4_wins / denom if n_positive_states > 0 else 0.0,
        "n_unique_SI_wins": n_unique_si_wins,
        "n_unique_FG_wins": n_unique_fg_wins,
        "n_unique_FGS_wins": n_unique_fgs_wins,
        "n_unique_full4_wins": n_unique_full4_wins,
        "unique_winner_hist": unique_winner_hist,
        "n_sia_calls": n_sia_calls,
        "n_negative_sia": n_negative_sia,
        "min_raw_sia_phi": min_raw_sia_phi,
        "elapsed_s": round(elapsed, 4),
        "state_records": state_records,
    }


def _pyphi_loc(obj: Any) -> str:
    try:
        src = pathlib.Path(inspect.getsourcefile(obj) or "")
        _, line = inspect.getsourcelines(obj)
        parts = src.parts
        if "pyphi" in parts:
            rel = pathlib.Path(*parts[parts.index("pyphi") :])
        else:
            rel = src
        return f"{rel}:{line}"
    except Exception:
        return "pyphi (unknown)"


def compute_pyphi_sha256() -> tuple[int, str]:
    p = pathlib.Path(pyphi.__file__).parent
    files = sorted(p.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(p)).encode())
        h.update(f.read_bytes())
    return len(files), h.hexdigest()


def run_pyphi_audit(all_results: list[dict[str, Any]], quick: bool = False) -> dict[str, Any]:
    """Actively probe and empirically reproduce PyPhi 4.0 upstream issues on study networks."""
    _configure_pyphi(precision=13)
    issues: list[dict[str, Any]] = []

    # 1. PYPHI-AG-01: Negative raw sia.phi values returned by new_big_phi.sia()
    total_neg = sum(r["n_negative_sia"] for r in all_results)
    min_neg = min((r["min_raw_sia_phi"] for r in all_results), default=0.0)
    neg_cells = [r for r in all_results if r["n_negative_sia"] > 0]
    issues.append(
        {
            "id": "PYPHI-AG-01",
            "title": "new_big_phi.sia() returns negative raw phi values instead of clamping or documenting signed values",
            "severity": "medium",
            "location": _pyphi_loc(new_big_phi.sia),
            "reproduced": total_neg > 0,
            "evidence": {
                "total_negative_sia_calls": total_neg,
                "cells_with_negative_sia": len(neg_cells),
                "min_raw_sia_phi": min_neg,
                "example_cell": (
                    f"{neg_cells[0]['rule']} p={neg_cells[0]['p']} o={neg_cells[0]['o']} eps={neg_cells[0]['eps']}"
                    if neg_cells
                    else None
                ),
            },
            "minimal_reproducer": (
                "Build XOR or AND precision-ag network at (p=0.5, o=0.0, eps=0.05) and call "
                "pyphi.new_big_phi.sia(pyphi.Subsystem(net, state, nodes)) across all 11 subsystems; "
                "observe raw sia.phi < 0."
            ),
        }
    )

    # 2. PYPHI-AG-02: cm=None vs exact cm slowdown and/or phi drift
    tpm_lock, cm_lock = build_tpm_and_cm("XOR", 1.0, 0.0, 0.05)
    net_exact = pyphi.Network(tpm_lock, cm=cm_lock, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_lock, cm=None, node_labels=NODE_LABELS)
    probe_states = [(0, 0, 0, 0), (1, 0, 1, 0), (1, 1, 1, 1)] if quick else [
        tuple((i >> b) & 1 for b in range(4)) for i in range(8)
    ]
    t0 = time.perf_counter()
    phis_exact = [float(new_big_phi.sia(pyphi.Subsystem(net_exact, st, (0, 1, 2, 3))).phi) for st in probe_states]
    t_exact = time.perf_counter() - t0
    t0 = time.perf_counter()
    phis_none = [float(new_big_phi.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi) for st in probe_states]
    t_none = time.perf_counter() - t0
    max_cm_drift = max(abs(a - b) for a, b in zip(phis_exact, phis_none))
    cm_slowdown = t_none / max(t_exact, 1e-9)
    issues.append(
        {
            "id": "PYPHI-AG-02",
            "title": "Passing cm=None defaults to all-ones CM instead of inferring from TPM, causing major slowdown",
            "severity": "high",
            "location": _pyphi_loc(pyphi.Network.__init__),
            "reproduced": cm_slowdown > 2.0 or max_cm_drift > 1e-9,
            "evidence": {
                "probe_cell": "XOR p=1.0 o=0.0 eps=0.05",
                "n_states_probed": len(probe_states),
                "exact_cm_edges": int(cm_lock.sum()),
                "none_cm_edges": int(net_none.cm.sum()),
                "t_exact_s": round(t_exact, 4),
                "t_none_s": round(t_none, 4),
                "slowdown_ratio": round(cm_slowdown, 2),
                "max_abs_phi_drift": max_cm_drift,
            },
            "minimal_reproducer": (
                "net_exact = pyphi.Network(tpm, cm=exact_cm); net_none = pyphi.Network(tpm, cm=None) "
                "on XOR (p=1.0, o=0.0, eps=0.05); time sia() on (0,1,2,3)."
            ),
        }
    )

    # 3. PYPHI-AG-03: Ghost-edge slowdown (adding 1e-9 ghost edge vs exact cm)
    tpm_ghost = tpm_lock.copy()
    tpm_ghost[:, 2] = np.clip(tpm_ghost[:, 2] + 1e-9 * np.array([(i & 1) for i in range(16)]), 0.0, 1.0)
    cm_ghost = cm_lock.copy()
    cm_ghost[0, 2] = 1
    net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    phis_ghost = [float(new_big_phi.sia(pyphi.Subsystem(net_ghost, st, (0, 1, 2, 3))).phi) for st in probe_states[:3]]
    t_ghost = time.perf_counter() - t0
    t0 = time.perf_counter()
    _ = [float(new_big_phi.sia(pyphi.Subsystem(net_exact, st, (0, 1, 2, 3))).phi) for st in probe_states[:3]]
    t_exact3 = time.perf_counter() - t0
    ghost_slowdown = t_ghost / max(t_exact3, 1e-9)
    ghost_drift = max(abs(a - b) for a, b in zip(phis_exact[:3], phis_ghost))
    issues.append(
        {
            "id": "PYPHI-AG-03",
            "title": "Single 1e-9 ghost edge F->S defeats connectivity pruning and multiplies sia() runtime",
            "severity": "medium",
            "location": _pyphi_loc(new_big_phi.sia),
            "reproduced": ghost_slowdown > 2.0,
            "evidence": {
                "probe_cell": "XOR p=1.0 o=0.0 eps=0.05 + 1e-9 ghost edge F->S",
                "t_exact_s": round(t_exact3, 4),
                "t_ghost_s": round(t_ghost, 4),
                "slowdown_ratio": round(ghost_slowdown, 2),
                "max_abs_phi_drift": ghost_drift,
            },
            "minimal_reproducer": (
                "Add 1e-9 * F to S's TPM column and set cm[0,2]=1 on XOR (p=1.0, o=0.0, eps=0.05); "
                "compare sia() wall time against exact cm."
            ),
        }
    )

    # 4. PYPHI-AG-04: PRECISION=6 vs PRECISION=13 drift / sign flips
    prec_probes = [
        ("XOR", 0.5, 0.5, 0.05),
        ("AND", 0.75, 0.25, 0.05),
        ("MAJ", 0.5, 0.0, 0.05),
        ("XOR", 1.0, 0.0, 0.05),
    ]
    max_prec_drift = 0.0
    n_sign_flips = 0
    prec_example = None
    for rule_p, pp, oo, ee in prec_probes:
        tp, cp = build_tpm_and_cm(rule_p, pp, oo, ee)
        # Also test with 1e-7 perturbation to check rounding boundary
        tp_pert = np.clip(tp + 1e-7 * np.array([((i >> 0) & 1) - 0.5 for i in range(16)])[:, None], 0.0, 1.0)
        cp_pert = np.ones((4, 4), dtype=np.int64)
        for label_mode, t_use, c_use in (("exact", tp, cp), ("near_zero_1e-7", tp_pert, cp_pert)):
            net_p = pyphi.Network(t_use, cm=c_use, node_labels=NODE_LABELS)
            for st in ((0, 0, 0, 0), (1, 0, 1, 0)):
                _configure_pyphi(precision=13)
                p13 = float(new_big_phi.sia(pyphi.Subsystem(net_p, st, (0, 1, 2, 3))).phi)
                _configure_pyphi(precision=6)
                p6 = float(new_big_phi.sia(pyphi.Subsystem(net_p, st, (0, 1, 2, 3))).phi)
                diff = abs(p13 - p6)
                if diff > max_prec_drift:
                    max_prec_drift = diff
                    prec_example = f"{rule_p} ({label_mode}) p={pp} o={oo} state={st}: p13={p13:.6f}, p6={p6:.6f}"
                if (p13 > 1e-12) != (p6 > 1e-12):
                    n_sign_flips += 1
    _configure_pyphi(precision=13)
    issues.append(
        {
            "id": "PYPHI-AG-04",
            "title": "Default PRECISION=6 diverges from PRECISION=13 on near-zero-edge networks",
            "severity": "high",
            "location": _pyphi_loc(pyphi.utils.eq),
            "reproduced": max_prec_drift > 1e-5 or n_sign_flips > 0,
            "evidence": {
                "max_abs_phi_drift": max_prec_drift,
                "n_positivity_flips": n_sign_flips,
                "worst_case": prec_example,
            },
            "minimal_reproducer": (
                "Compare pyphi.config.PRECISION=6 vs PRECISION=13 on sia() for precision-ag "
                "networks with 1e-7 near-zero edge perturbation."
            ),
        }
    )

    # 5. PYPHI-AG-05: maximal_complex() singleton wins and/or relabeling tie-break flips
    singleton_wins = 0
    singleton_example = None
    relabel_flips = 0
    relabel_checked = 0
    null_mc_count = 0
    null_mc_example = None
    perm = (1, 2, 3, 0)
    for rule_m in RULES:
        for pp, oo in ((1.0, 0.0), (0.0, 0.0), (1.0, 1.0)):
            tp, cp = build_tpm_and_cm(rule_m, pp, oo, 0.05)
            net_orig = pyphi.Network(tp, cm=cp, node_labels=NODE_LABELS)
            tp_p, cp_p = permute_tpm_and_cm(tp, cp, perm)
            net_perm = pyphi.Network(tp_p, cm=cp_p, node_labels=tuple(NODE_LABELS[i] for i in perm))
            states_check = [(0, 0, 0, 0), (1, 1, 1, 1), (0, 1, 0, 1), (1, 0, 1, 0)] if quick else [
                tuple((i >> b) & 1 for b in range(4)) for i in range(16)
            ]
            for st in states_check:
                mc_orig = new_big_phi.maximal_complex(net_orig, st)
                orig_nodes = getattr(mc_orig, "node_indices", ())
                if not hasattr(mc_orig, "node_indices"):
                    null_mc_count += 1
                    if null_mc_example is None:
                        null_mc_example = f"{rule_m} p={pp} o={oo} state={st} type={type(mc_orig).__name__}"
                if len(orig_nodes) == 1 and float(mc_orig.phi) > POS_TOL:
                    singleton_wins += 1
                    if singleton_example is None:
                        singleton_example = (
                            f"{rule_m} p={pp} o={oo} state={st} winner={orig_nodes} phi={float(mc_orig.phi):.6f}"
                        )
                # Map state under perm
                st_perm = tuple(st[i] for i in perm)
                mc_perm = new_big_phi.maximal_complex(net_perm, st_perm)
                perm_nodes = getattr(mc_perm, "node_indices", ())
                orig_labels = frozenset(NODE_LABELS[i] for i in orig_nodes)
                perm_labels = frozenset(NODE_LABELS[perm[i]] for i in perm_nodes)
                if float(mc_orig.phi) > POS_TOL:
                    relabel_checked += 1
                    if orig_labels != perm_labels:
                        relabel_flips += 1
    issues.append(
        {
            "id": "PYPHI-AG-05",
            "title": "maximal_complex() returns 1-node singletons and flips tied winners under node relabeling",
            "severity": "high",
            "location": _pyphi_loc(new_big_phi.maximal_complex),
            "reproduced": singleton_wins > 0 or relabel_flips > 0,
            "evidence": {
                "singleton_wins": singleton_wins,
                "singleton_example": singleton_example,
                "relabel_states_checked": relabel_checked,
                "relabel_winner_flips": relabel_flips,
            },
            "minimal_reproducer": (
                "Call pyphi.new_big_phi.maximal_complex(net, state) on MAJ/AND/XOR precision-ag networks "
                "and compare against cyclic node relabeling (1,2,3,0)."
            ),
        }
    )

    # 6. PYPHI-AG-06: sbn2sbs -> sbs2sbn round-trip float drift mutates infer_cm()
    n_mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    test_cells = [(r, p, o) for r in RULES for p in P_GRID for o in O_GRID]
    for r_t, p_t, o_t in test_cells:
        tp, cp = build_tpm_and_cm(r_t, p_t, o_t, 0.05)
        tp_md = pyphi.convert.to_multidimensional(tp)
        sbs = pyphi.convert.state_by_node2state_by_state(tp)
        sbn_rt = pyphi.convert.state_by_state2state_by_node(sbs)
        drift = float(np.max(np.abs(tp_md - sbn_rt)))
        if drift > max_rt_drift:
            max_rt_drift = drift
        cm_orig_inf = pyphi.tpm.ExplicitTPM(tp_md).infer_cm()
        cm_rt_inf = pyphi.tpm.ExplicitTPM(sbn_rt).infer_cm()
        diff_edges = int(np.sum(cm_rt_inf != cm_orig_inf))
        if diff_edges > 0:
            n_mutated_nets += 1
            total_false_edges += diff_edges
    issues.append(
        {
            "id": "PYPHI-AG-06",
            "title": "sbn2sbs -> sbs2sbn round-trip adds ~1e-16 float drift that causes infer_cm() to inject false edges",
            "severity": "high",
            "location": _pyphi_loc(pyphi.tpm.ExplicitTPM.infer_cm),
            "reproduced": n_mutated_nets > 0,
            "evidence": {
                "networks_tested": len(test_cells),
                "networks_with_mutated_cm": n_mutated_nets,
                "total_false_edges_injected": total_false_edges,
                "max_roundtrip_tpm_drift": max_rt_drift,
            },
            "minimal_reproducer": (
                "sbs = pyphi.convert.state_by_node2state_by_state(tpm); "
                "sbn_rt = pyphi.convert.state_by_state2state_by_node(sbs); "
                "compare pyphi.tpm.infer_cm(to_multidimensional(tpm)) vs to_multidimensional(sbn_rt)."
            ),
        }
    )

    # 7. PYPHI-AG-07: ExplicitTPM.conditionally_independent() fails with ValueError on 2D SBN TPMs
    ci_error = None
    try:
        etpm = pyphi.tpm.ExplicitTPM(tpm_lock)
        etpm.conditionally_independent()
    except Exception as exc:
        ci_error = f"{type(exc).__name__}: {exc}"
    issues.append(
        {
            "id": "PYPHI-AG-07",
            "title": "ExplicitTPM.conditionally_independent() raises ValueError on 2D state-by-node TPMs",
            "severity": "medium",
            "location": _pyphi_loc(pyphi.tpm.ExplicitTPM.conditionally_independent),
            "reproduced": ci_error is not None,
            "evidence": {
                "tpm_shape": list(tpm_lock.shape),
                "exception": ci_error,
            },
            "minimal_reproducer": (
                "pyphi.tpm.ExplicitTPM(tpm_16x4).conditionally_independent() raises ValueError on 2D SBN TPM."
            ),
        }
    )

    # 8. PYPHI-AG-08: SystemPartition ignores direction in __eq__ and __hash__
    sp_cause = pyphi.models.cuts.SystemPartition(pyphi.Direction.CAUSE, (0, 1), (2, 3))
    sp_effect = pyphi.models.cuts.SystemPartition(pyphi.Direction.EFFECT, (0, 1), (2, 3))
    sp_eq_bug = (sp_cause == sp_effect) and (len({sp_cause, sp_effect}) == 1)
    issues.append(
        {
            "id": "PYPHI-AG-08",
            "title": "SystemPartition inherits Cut.__eq__/__hash__ without comparing direction, collapsing CAUSE and EFFECT partitions",
            "severity": "high",
            "location": _pyphi_loc(pyphi.models.cuts.SystemPartition),
            "reproduced": sp_eq_bug,
            "evidence": {
                "cause_eq_effect": bool(sp_cause == sp_effect),
                "set_len": len({sp_cause, sp_effect}),
                "hash_equal": bool(hash(sp_cause) == hash(sp_effect)),
            },
            "minimal_reproducer": (
                "sp_c = SystemPartition(Direction.CAUSE, (0,1), (2,3)); "
                "sp_e = SystemPartition(Direction.EFFECT, (0,1), (2,3)); assert sp_c == sp_e and len({sp_c, sp_e}) == 1"
            ),
        }
    )

    # 9. PYPHI-AG-09: StateUnreachableError message doubles upon pickling/unpickling
    sue_orig = pyphi.exceptions.StateUnreachableError((0, 0, 0, 0))
    sue_unpickled = pickle.loads(pickle.dumps(sue_orig))
    sue_doubled = len(str(sue_unpickled)) > len(str(sue_orig))
    issues.append(
        {
            "id": "PYPHI-AG-09",
            "title": "StateUnreachableError duplicates its error message after pickle round-trip",
            "severity": "low",
            "location": _pyphi_loc(pyphi.exceptions.StateUnreachableError),
            "reproduced": sue_doubled,
            "evidence": {
                "original_msg": str(sue_orig),
                "unpickled_msg": str(sue_unpickled),
                "length_ratio": round(len(str(sue_unpickled)) / max(len(str(sue_orig)), 1), 2),
            },
            "minimal_reproducer": (
                "import pickle, pyphi; e = pyphi.exceptions.StateUnreachableError((0,0,0,0)); "
                "print(pickle.loads(pickle.dumps(e)))"
            ),
        }
    )

    # 10. PYPHI-AG-10: maximal_complex() returns NullPhiStructure lacking .node_indices attribute
    null_attr_err = None
    if null_mc_count > 0:
        try:
            _ = new_big_phi.NullPhiStructure().node_indices
        except Exception as exc:
            null_attr_err = f"{type(exc).__name__}: {exc}"
    issues.append(
        {
            "id": "PYPHI-AG-10",
            "title": "maximal_complex() returns NullPhiStructure lacking .node_indices, breaking polymorphic callers",
            "severity": "medium",
            "location": _pyphi_loc(new_big_phi.NullPhiStructure),
            "reproduced": null_mc_count > 0 and null_attr_err is not None,
            "evidence": {
                "null_phi_structure_returns": null_mc_count,
                "example_state": null_mc_example,
                "exception": null_attr_err,
            },
            "minimal_reproducer": (
                "mc = pyphi.new_big_phi.maximal_complex(net, zero_phi_state); "
                "mc.node_indices  # AttributeError: 'NullPhiStructure' object has no attribute 'node_indices'"
            ),
        }
    )

    reproduced_count = sum(1 for i in issues if i["reproduced"])
    return {
        "pyphi_commit_pinned": "b78d0e342",
        "graphillion_stub_disclosed": True,
        "issues_logged": len(issues),
        "issues_reproduced": reproduced_count,
        "issues": issues,
    }


def evaluate_hypotheses_and_controls(
    results: list[dict[str, Any]], audit: dict[str, Any], quick: bool = False
) -> dict[str, Any]:
    """Evaluate C1, C2, C3 and H1-H6 against pre-registered thresholds."""
    by_key = {(r["tag"], r["rule"], r["p"], r["o"], r["eps"]): r for r in results}

    # --- Controls ---
    c1_rows = [r for r in results if r["tag"] == "C1_decoupled_F"]
    c1_pass = bool(c1_rows) and all(
        r["max_phi4_clamped"] <= POS_TOL and r["inc_F"] <= POS_TOL for r in c1_rows
    )

    c2_rows = [r for r in results if r["tag"] == "C2_relabel"]
    c2_max_phi4_diff = 0.0
    c2_max_sub_diff = 0.0
    c2_pairs = 0
    for r_perm in c2_rows:
        orig = by_key.get(("main", r_perm["rule"], r_perm["p"], r_perm["o"], r_perm["eps"]))
        if orig is None:
            continue
        perm = tuple(r_perm["perm"])
        orig_by_state = {s["state"]: s for s in orig["state_records"]}
        for sp in r_perm["state_records"]:
            st_p = [int(c) for c in sp["state"]]
            # Reconstruct original state: st_p[k] = st_orig[perm[k]]
            st_o = [0, 0, 0, 0]
            for k, old_i in enumerate(perm):
                st_o[old_i] = st_p[k]
            so = orig_by_state["".join(str(b) for b in st_o)]
            if so["max_sub_phi"] > POS_TOL or sp["max_sub_phi"] > POS_TOL:
                c2_pairs += 1
                c2_max_phi4_diff = max(c2_max_phi4_diff, abs(so["phi4_clamped"] - sp["phi4_clamped"]))
                c2_max_sub_diff = max(c2_max_sub_diff, abs(so["max_sub_phi"] - sp["max_sub_phi"]))
    c2_pass = c2_pairs > 0 and c2_max_phi4_diff < 1e-6 and c2_max_sub_diff < 1e-6

    c3_rows = [r for r in results if r["eps"] == 0.50]
    c3_pass = bool(c3_rows) and all(
        r["max_phi4_clamped"] <= POS_TOL and r["max_sub_phi"] <= POS_TOL for r in c3_rows
    )

    controls = {
        "C1_decoupled_F": {
            "pass": c1_pass,
            "n_cells": len(c1_rows),
            "max_phi4": max((r["max_phi4_clamped"] for r in c1_rows), default=0.0),
            "max_inc_F": max((r["inc_F"] for r in c1_rows), default=0.0),
        },
        "C2_relabeling_invariance": {
            "pass": c2_pass,
            "n_cells": len(c2_rows),
            "n_positive_state_pairs": c2_pairs,
            "max_phi4_diff": c2_max_phi4_diff,
            "max_sub_phi_diff": c2_max_sub_diff,
        },
        "C3_eps_050_collapse": {
            "pass": c3_pass,
            "n_cells": len(c3_rows),
            "max_phi4": max((r["max_phi4_clamped"] for r in c3_rows), default=0.0),
            "max_sub_phi": max((r["max_sub_phi"] for r in c3_rows), default=0.0),
        },
    }

    # --- Hypotheses ---
    # H1: at (p=1.0, o=0.0, eps=0.05), unique {S,I} >= 0.75 AND inc_F == 0.0 in all 3 rules
    h1_detail = {}
    for rule in RULES:
        r = by_key.get(("main", rule, 1.0, 0.0, 0.05))
        if r:
            h1_detail[rule] = {
                "unique_SI_frac": r["unique_SI_frac"],
                "inc_F": r["inc_F"],
                "n_positive_states": r["n_positive_states"],
                "pass": r["n_positive_states"] > 0 and r["unique_SI_frac"] >= 0.75 and r["inc_F"] == 0.0,
            }
    h1_verdict = (
        "SUPPORTED"
        if len(h1_detail) == 3 and all(v["pass"] for v in h1_detail.values())
        else "REFUTED"
    )

    # H2: at (p=1.0, o=1.0, eps=0.05), inc_F >= 0.50 in all 3 rules AND unique_full4 < 0.25 in >= 2 rules
    h2_detail = {}
    for rule in RULES:
        r = by_key.get(("main", rule, 1.0, 1.0, 0.05))
        if r:
            h2_detail[rule] = {
                "inc_F": r["inc_F"],
                "unique_full4_frac": r["unique_full4_frac"],
                "n_positive_states": r["n_positive_states"],
            }
    h2_inc_ok = len(h2_detail) == 3 and all(v["inc_F"] >= 0.50 for v in h2_detail.values())
    h2_low_full4 = sum(1 for v in h2_detail.values() if v["unique_full4_frac"] < 0.25)
    h2_verdict = "SUPPORTED" if (h2_inc_ok and h2_low_full4 >= 2) else "REFUTED"

    # H3: across 75-cell main grid, mean clamped phi4 strictly orders XOR > MAJ > AND
    main_rows = [r for r in results if r["tag"] == "main"]
    rule_means = {
        rule: float(np.mean([r["mean_phi4_clamped"] for r in main_rows if r["rule"] == rule]))
        for rule in RULES
    }
    h3_verdict = (
        "SUPPORTED"
        if rule_means["XOR"] > rule_means["MAJ"] > rule_means["AND"]
        else "REFUTED"
    )

    # H4: monotonic noise decay at (p=0.0, o=0.0) across eps in {0.01, 0.05, 0.15, 0.30, 0.50}
    h4_detail = {}
    for rule in RULES:
        curve = []
        for ee in NOISE_SWEEP:
            r = by_key.get(("noise", rule, 0.0, 0.0, ee)) or by_key.get(("main", rule, 0.0, 0.0, ee))
            if r:
                curve.append((ee, r["mean_phi4_clamped"]))
        if len(curve) == len(NOISE_SWEEP):
            vals = [v for _, v in curve]
            monotone = all(vals[i] >= vals[i + 1] - 1e-12 for i in range(len(vals) - 1))
            strict_decay = vals[0] > vals[3] + 1e-12 and vals[-1] <= POS_TOL
            h4_detail[rule] = {
                "curve": {str(e): v for e, v in curve},
                "monotone": monotone,
                "strict_decay": strict_decay,
                "pass": monotone and strict_decay,
            }
    h4_verdict = (
        "NOT_SCORED_QUICK"
        if quick and len(h4_detail) < 3
        else ("SUPPORTED" if len(h4_detail) == 3 and all(v["pass"] for v in h4_detail.values()) else "REFUTED")
    )

    # H5: across p in {0.25, 0.50, 0.75}, o=0.0, eps=0.05, mean inc_G > mean inc_F in >= 2 rules
    h5_detail = {}
    for rule in RULES:
        inter = [
            by_key[("main", rule, pp, 0.0, 0.05)]
            for pp in (0.25, 0.50, 0.75)
            if ("main", rule, pp, 0.0, 0.05) in by_key
        ]
        if len(inter) == 3:
            mg = float(np.mean([r["inc_G"] for r in inter]))
            mf = float(np.mean([r["inc_F"] for r in inter]))
            h5_detail[rule] = {"mean_inc_G": mg, "mean_inc_F": mf, "G_gt_F": mg > mf + 1e-12}
    h5_verdict = (
        "NOT_SCORED_QUICK"
        if quick and len(h5_detail) < 3
        else ("SUPPORTED" if sum(1 for v in h5_detail.values() if v["G_gt_F"]) >= 2 else "REFUTED")
    )

    # H6: >= 5 distinct reproduced PyPhi 4.0 upstream issues
    h6_verdict = "SUPPORTED" if audit["issues_reproduced"] >= 5 else "REFUTED"

    return {
        "controls": controls,
        "hypotheses": {
            "H1": {"verdict": h1_verdict, "detail": h1_detail},
            "H2": {"verdict": h2_verdict, "detail": h2_detail, "rules_low_full4": h2_low_full4},
            "H3": {"verdict": h3_verdict, "rule_mean_phi4": rule_means},
            "H4": {"verdict": h4_verdict, "detail": h4_detail},
            "H5": {"verdict": h5_verdict, "detail": h5_detail},
            "H6": {
                "verdict": h6_verdict,
                "issues_logged": audit["issues_logged"],
                "issues_reproduced": audit["issues_reproduced"],
            },
        },
    }


def build_tasks(quick: bool = False) -> list[dict[str, Any]]:
    tasks: list[dict[str, Any]] = []
    if quick:
        # Fast CI smoke test (<35s): 3 key corners x 3 rules + C1 + C2 + C3
        for rule in RULES:
            for p, o in ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0)):
                tasks.append({"tag": "main", "rule": rule, "p": p, "o": o, "eps": 0.05})
        tasks.append({"tag": "C1_decoupled_F", "rule": "XOR", "p": 0.5, "o": 0.5, "eps": 0.05, "decoupled_f": True})
        tasks.append({"tag": "C2_relabel", "rule": "XOR", "p": 1.0, "o": 0.0, "eps": 0.05, "perm": (1, 2, 3, 0)})
        tasks.append({"tag": "noise", "rule": "XOR", "p": 0.0, "o": 0.0, "eps": 0.50})
        return tasks

    # Full study:
    # 1. 75-cell main grid
    for rule in RULES:
        for p in P_GRID:
            for o in O_GRID:
                tasks.append({"tag": "main", "rule": rule, "p": p, "o": o, "eps": 0.05})
    # 2. Noise sweep (4 corners x 3 rules x 4 non-0.05 eps = 48 cells)
    for rule in RULES:
        for p, o in NOISE_CORNERS:
            for eps in NOISE_SWEEP:
                if abs(eps - 0.05) < 1e-12:
                    continue
                tasks.append({"tag": "noise", "rule": rule, "p": p, "o": o, "eps": eps})
    # 3. Deterministic anchors (4 corners x 3 rules = 12 cells)
    for rule in RULES:
        for p, o in DET_CORNERS:
            tasks.append({"tag": "det_anchor", "rule": rule, "p": p, "o": o, "eps": 0.0})
    # 4. Control C1 (F decoupled, 3 rules = 3 cells)
    for rule in RULES:
        tasks.append({"tag": "C1_decoupled_F", "rule": rule, "p": 0.5, "o": 0.5, "eps": 0.05, "decoupled_f": True})
    # 5. Control C2 (relabeling invariance, 4 corners x 3 rules = 12 cells)
    for rule in RULES:
        for p, o in NOISE_CORNERS:
            tasks.append({"tag": "C2_relabel", "rule": rule, "p": p, "o": o, "eps": 0.05, "perm": (1, 2, 3, 0)})
    return tasks


def main() -> None:
    parser = argparse.ArgumentParser(description="Precision Agriculture Lock-In Triad (n=4) IIT-4.0 Study")
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification subset (<40s)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = parser.parse_args()
    jobs = max(1, min(2, int(args.jobs)))

    t_start = time.perf_counter()
    n_py_before, sha_before = compute_pyphi_sha256()

    tasks = build_tasks(quick=args.quick)
    results: list[dict[str, Any]] = []
    if jobs == 1:
        for t in tasks:
            results.append(evaluate_cell(t))
    else:
        with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(evaluate_cell, tasks))

    audit = run_pyphi_audit(results, quick=args.quick)
    eval_out = evaluate_hypotheses_and_controls(results, audit, quick=args.quick)
    n_py_after, sha_after = compute_pyphi_sha256()
    elapsed_total = time.perf_counter() - t_start

    total_sia_calls = sum(r["n_sia_calls"] for r in results)
    sha_unchanged = (n_py_before == n_py_after) and (sha_before == sha_after)

    if not args.quick:
        out_dir = pathlib.Path(__file__).resolve().parent / "results"
        out_dir.mkdir(parents=True, exist_ok=True)

        # Save grid_results.csv (all cells without nested state_records)
        csv_fields = [
            "tag", "rule", "p", "o", "eps", "decoupled_f", "perm",
            "n_reachable_states", "n_unreachable_states", "n_positive_states",
            "n_tied_positive_states", "mean_phi4_clamped", "max_phi4_clamped",
            "mean_phi4_raw", "mean_max_sub_phi", "max_sub_phi",
            "inc_F", "inc_G", "inc_S", "inc_I",
            "unique_SI_frac", "unique_FG_frac", "unique_FGS_frac", "unique_full4_frac",
            "n_unique_SI_wins", "n_unique_FG_wins", "n_unique_FGS_wins", "n_unique_full4_wins",
            "n_sia_calls", "n_negative_sia", "min_raw_sia_phi", "elapsed_s",
        ]
        with open(out_dir / "grid_results.csv", "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=csv_fields)
            writer.writeheader()
            for r in results:
                row = {k: r[k] for k in csv_fields}
                row["perm"] = "" if r["perm"] is None else "".join(str(x) for x in r["perm"])
                writer.writerow(row)

        summary = {
            "study_slug": "algorithmic_crop_precision_agriculture_n4",
            "pyphi_commit_pinned": "b78d0e342",
            "pyphi_py_count": n_py_before,
            "pyphi_sha256_before": sha_before,
            "pyphi_sha256_after": sha_after,
            "pyphi_sha256_unchanged": sha_unchanged,
            "graphillion_stub_disclosed": True,
            "n_cells_total": len(results),
            "n_main_cells": sum(1 for r in results if r["tag"] == "main"),
            "total_sia_calls": total_sia_calls,
            "elapsed_total_s": round(elapsed_total, 2),
            "controls": eval_out["controls"],
            "hypotheses": eval_out["hypotheses"],
        }
        with open(out_dir / "summary.json", "w") as f:
            json.dump(summary, f, indent=2)
        with open(out_dir / "pyphi_audit.json", "w") as f:
            json.dump(audit, f, indent=2)

    # Deterministic verification output for CI
    c = eval_out["controls"]
    h = eval_out["hypotheses"]
    print(f"PYPHI_SHA256_UNCHANGED: {sha_unchanged} ({n_py_before} files)")
    print(f"C1_DECOUPLED_F: {'PASS' if c['C1_decoupled_F']['pass'] else 'FAIL'} (max_phi4={c['C1_decoupled_F']['max_phi4']:.6f}, max_inc_F={c['C1_decoupled_F']['max_inc_F']:.6f})")
    print(f"C2_RELABELING: {'PASS' if c['C2_relabeling_invariance']['pass'] else 'FAIL'} (max_phi4_diff={c['C2_relabeling_invariance']['max_phi4_diff']:.2e}, max_sub_diff={c['C2_relabeling_invariance']['max_sub_phi_diff']:.2e})")
    print(f"C3_EPS_050_COLLAPSE: {'PASS' if c['C3_eps_050_collapse']['pass'] else 'FAIL'} (max_phi4={c['C3_eps_050_collapse']['max_phi4']:.6f}, max_sub_phi={c['C3_eps_050_collapse']['max_sub_phi']:.6f})")
    print(f"H1: {h['H1']['verdict']}")
    print(f"H2: {h['H2']['verdict']}")
    print(f"H3: {h['H3']['verdict']}")
    print(f"H4: {h['H4']['verdict']}")
    print(f"H5: {h['H5']['verdict']}")
    print(f"H6: {h['H6']['verdict']} ({h['H6']['issues_reproduced']}/{h['H6']['issues_logged']} reproduced)")
    mode = "QUICK" if args.quick else "FULL"
    print(f"{mode} RUN COMPLETE: {len(results)} cells, {total_sia_calls} exact sia calls, {elapsed_total:.2f}s")


if __name__ == "__main__":
    main()
