#!/usr/bin/env python3
"""Algorithmic herding vs. personalization in a 4-node recommender system under exact IIT-4.0 PyPhi.

Nodes: {U1 (0), U2 (1), R (2), C (3)}
  - U1, U2: User 1 and User 2 binary content/choice states
  - R: Recommender algorithmic curation state
  - C: Shared Trend / Popularity Feed state

Parametric family:
  p in [0, 1]: personalization (weight on direct user-history/user-signal vs shared trend)
  h in [0, 1]: popularity / herding feedback (weight on shared trend amplification)
  eps in [0, 0.5]: exploration noise injected into algorithmic nodes R and C

Structural boundary controls:
  - B1_exogenous_broadcast: (p=0, h=0, eps=0)
  - B2_herding_lockstep:    (p=0, h=1, eps=0)
  - B3_siloed_dyads:        U1'=r, R'=u1, U2'=c, C'=u2
  - B4_balanced_tetradic:   U1'=r, R'=u1 XOR c, C'=u2 XOR r, U2'=c

Environment:
  /workspace/obgs-venv/bin/python (PyPhi pinned b78d0e342, one-file graphillion stub).
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import os
import pickle
import time
import warnings
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi.direction import Direction
from pyphi.exceptions import StateUnreachableError
from pyphi.models.subsystem import SystemStateSpecification
import pyphi.new_big_phi as nbp

pyphi.config.WELCOME_OFF = True
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
pyphi.config.VALIDATE_SUBSYSTEM_STATES = False

NODE_LABELS = ("U1", "U2", "R", "C")
ALL_STATES = [
    ((idx >> 0) & 1, (idx >> 1) & 1, (idx >> 2) & 1, (idx >> 3) & 1)
    for idx in range(16)
]
SUBSETS: List[Tuple[int, ...]] = [
    s
    for k in (2, 3, 4)
    for s in itertools.combinations(range(4), k)
]
SUBSET_NAMES: Dict[Tuple[int, ...], str] = {
    s: "".join(NODE_LABELS[i] for i in s) for s in SUBSETS
}
SUBSET_SIZES: Dict[str, int] = {
    SUBSET_NAMES[s]: len(s) for s in SUBSETS
}
TIE_TOL = 1e-9

P_GRID = [0.0, 0.25, 0.5, 0.75, 1.0]
H_GRID = [0.0, 0.25, 0.5, 0.75, 1.0]
EPS_GRID = [0.0, 0.05, 0.15, 0.30]

QUICK_P = [0.0, 0.5, 1.0]
QUICK_H = [0.0, 0.5, 1.0]
QUICK_EPS = [0.0, 0.15]


def maj3(a: int, b: int, c: int) -> int:
    return 1 if (a + b + c) >= 2 else 0


def build_parametric_tpm(p: float, h: float, eps: float) -> np.ndarray:
    """State-by-node TPM of shape (16, 4) in PyPhi little-endian state order."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (u1, u2, r, c) in enumerate(ALL_STATES):
        m = maj3(u1, u2, r)
        q_u1 = (1.0 - h) * (0.5 * p * u1 + (1.0 - 0.5 * p) * r) + h * c
        q_u2 = (1.0 - h) * (0.5 * p * u2 + (1.0 - 0.5 * p) * r) + h * c
        q_r = p * m + (1.0 - p) * c
        q_c = h * m + (1.0 - h) * c
        tpm[idx, 0] = q_u1
        tpm[idx, 1] = q_u2
        tpm[idx, 2] = (1.0 - eps) * q_r + eps * 0.5
        tpm[idx, 3] = (1.0 - eps) * q_c + eps * 0.5
    return tpm


def build_siloed_dyads_tpm() -> np.ndarray:
    """B3_siloed_dyads: U1'=r, R'=u1, U2'=c, C'=u2."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (u1, u2, r, c) in enumerate(ALL_STATES):
        tpm[idx, 0] = float(r)
        tpm[idx, 1] = float(c)
        tpm[idx, 2] = float(u1)
        tpm[idx, 3] = float(u2)
    return tpm


def build_balanced_tetradic_tpm() -> np.ndarray:
    """B4_balanced_tetradic: U1'=r, R'=u1 XOR c, C'=u2 XOR r, U2'=c."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (u1, u2, r, c) in enumerate(ALL_STATES):
        tpm[idx, 0] = float(r)
        tpm[idx, 1] = float(c)
        tpm[idx, 2] = float(u1 ^ c)
        tpm[idx, 3] = float(u2 ^ r)
    return tpm


def state_by_node_to_sbs(tpm_sbn: np.ndarray) -> np.ndarray:
    """Convert (16, 4) state-by-node TPM to (16, 16) state-by-state transition matrix."""
    P = np.ones((16, 16), dtype=np.float64)
    for s_next, bits in enumerate(ALL_STATES):
        col = np.ones(16, dtype=np.float64)
        for i, b in enumerate(bits):
            col *= tpm_sbn[:, i] if b == 1 else (1.0 - tpm_sbn[:, i])
        P[:, s_next] = col
    return P


def tarjan_scc(adj: List[List[int]]) -> List[List[int]]:
    n = len(adj)
    index = 0
    indices = [-1] * n
    lowlink = [0] * n
    stack: List[int] = []
    on_stack = [False] * n
    sccs: List[List[int]] = []

    def strongconnect(v: int) -> None:
        nonlocal index
        indices[v] = index
        lowlink[v] = index
        index += 1
        stack.append(v)
        on_stack[v] = True
        for w in adj[v]:
            if indices[w] == -1:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif on_stack[w]:
                lowlink[v] = min(lowlink[v], indices[w])
        if lowlink[v] == indices[v]:
            comp = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                comp.append(w)
                if w == v:
                    break
            sccs.append(sorted(comp))

    for v in range(n):
        if indices[v] == -1:
            strongconnect(v)
    return sccs


def stationary_cesaro_uniform(P: np.ndarray) -> Tuple[np.ndarray, int, float]:
    """Exact Cesaro-limit stationary distribution from uniform initial state pi_0 = 1/16."""
    n = P.shape[0]
    adj = [[j for j in range(n) if P[i, j] > 1e-15] for i in range(n)]
    sccs = tarjan_scc(adj)

    closed_classes: List[List[int]] = []
    transient: List[int] = []
    for comp in sccs:
        comp_set = set(comp)
        is_closed = all(all(j in comp_set for j in adj[i]) for i in comp)
        if is_closed:
            closed_classes.append(comp)
        else:
            transient.extend(comp)
    transient.sort()

    class_pis: List[np.ndarray] = []
    for comp in closed_classes:
        m = len(comp)
        subP = P[np.ix_(comp, comp)]
        if m == 1:
            class_pis.append(np.array([1.0], dtype=np.float64))
        else:
            A = subP.T - np.eye(m)
            A[-1, :] = 1.0
            b = np.zeros(m, dtype=np.float64)
            b[-1] = 1.0
            try:
                pi_c = np.linalg.solve(A, b)
            except np.linalg.LinAlgError:
                _, _, vh = np.linalg.svd(subP.T - np.eye(m))
                pi_c = np.abs(vh[-1])
                pi_c /= pi_c.sum()
            pi_c = np.maximum(pi_c, 0.0)
            pi_c /= pi_c.sum()
            class_pis.append(pi_c)

    k = len(closed_classes)
    pi0 = np.full(n, 1.0 / n, dtype=np.float64)
    class_weights = np.zeros(k, dtype=np.float64)
    for c_idx, comp in enumerate(closed_classes):
        class_weights[c_idx] += pi0[comp].sum()

    if transient:
        Q = P[np.ix_(transient, transient)]
        R = np.zeros((len(transient), k), dtype=np.float64)
        for c_idx, comp in enumerate(closed_classes):
            R[:, c_idx] = P[np.ix_(transient, comp)].sum(axis=1)
        F = np.linalg.solve(np.eye(len(transient)) - Q, R)
        class_weights += pi0[transient] @ F

    pi = np.zeros(n, dtype=np.float64)
    for c_idx, comp in enumerate(closed_classes):
        pi[comp] = class_weights[c_idx] * class_pis[c_idx]
    pi = np.maximum(pi, 0.0)
    pi /= pi.sum()
    resid = float(np.sum(np.abs(pi @ P - pi)))
    return pi, k, resid


def check_tpm_symmetries(tpm: np.ndarray) -> Tuple[float, float]:
    """Return (max_u1u2_err, max_spinflip_err) on the (16, 4) TPM."""
    max_swap = 0.0
    max_flip = 0.0
    for idx, (u1, u2, r, c) in enumerate(ALL_STATES):
        idx_swap = u2 + 2 * u1 + 4 * r + 8 * c
        err_swap = max(
            abs(tpm[idx, 0] - tpm[idx_swap, 1]),
            abs(tpm[idx, 1] - tpm[idx_swap, 0]),
            abs(tpm[idx, 2] - tpm[idx_swap, 2]),
            abs(tpm[idx, 3] - tpm[idx_swap, 3]),
        )
        if err_swap > max_swap:
            max_swap = err_swap

        idx_flip = (1 - u1) + 2 * (1 - u2) + 4 * (1 - r) + 8 * (1 - c)
        err_flip = float(np.max(np.abs((1.0 - tpm[idx]) - tpm[idx_flip])))
        if err_flip > max_flip:
            max_flip = err_flip
    return float(max_swap), float(max_flip)


def classify_mip(sia_obj: Any) -> Tuple[str, int]:
    """Return (compact partition string, number of parts)."""
    part = getattr(sia_obj, "partition", None)
    if part is None:
        return "None", 0
    parts = getattr(part, "parts", None)
    n_parts = len(parts) if parts is not None else 2
    s = str(part).replace("\n", " | ")
    if len(s) > 160:
        s = s[:157] + "..."
    return s, n_parts


def inspect_system_state_ties(
    subsys: pyphi.Subsystem, default_sia: Any, eval_spread: bool
) -> Dict[str, Any]:
    """Check if whole-system intrinsic information has tied cause/effect states."""
    ii_c = subsys.intrinsic_information(
        Direction.CAUSE,
        mechanism=subsys.node_indices,
        purview=subsys.node_indices,
    )
    ii_e = subsys.intrinsic_information(
        Direction.EFFECT,
        mechanism=subsys.node_indices,
        purview=subsys.node_indices,
    )
    c_ties = list(getattr(ii_c, "ties", (ii_c,)))
    e_ties = list(getattr(ii_e, "ties", (ii_e,)))
    n_c = len(c_ties)
    n_e = len(e_ties)
    n_pairs = n_c * n_e
    out: Dict[str, Any] = {
        "n_cause_ties": n_c,
        "n_effect_ties": n_e,
        "n_tied_pairs": n_pairs,
        "phi_min": float(default_sia.phi),
        "phi_max": float(default_sia.phi),
        "phi_spread": 0.0,
        "sign_flip_across_ties": False,
    }
    if eval_spread and 1 < n_pairs <= 8:
        phis = []
        for ct in c_ties:
            for et in e_ties:
                spec = SystemStateSpecification(cause=ct, effect=et)
                s = nbp.sia(subsys, system_state=spec)
                phis.append(float(s.phi))
        pmin = min(phis)
        pmax = max(phis)
        out["phi_min"] = pmin
        out["phi_max"] = pmax
        out["phi_spread"] = float(pmax - pmin)
        out["sign_flip_across_ties"] = (pmin <= 1e-12) and (pmax > 1e-9)
    return out


def evaluate_cell(task: Dict[str, Any]) -> Dict[str, Any]:
    """Evaluate a single cell across all 16 states and all 11 subsets >= 2 nodes."""
    t0 = time.perf_counter()
    cell_id = task["cell_id"]
    kind = task["kind"]
    p = task["p"]
    h = task["h"]
    eps = task["eps"]
    quick = bool(task.get("quick", False))

    if kind == "parametric":
        tpm = build_parametric_tpm(p, h, eps)
        swap_err, flip_err = check_tpm_symmetries(tpm)
    elif kind == "B3_siloed_dyads":
        tpm = build_siloed_dyads_tpm()
        swap_err, flip_err = float("nan"), float("nan")
    elif kind == "B4_balanced_tetradic":
        tpm = build_balanced_tetradic_tpm()
        swap_err, flip_err = float("nan"), float("nan")
    else:
        raise ValueError(f"Unknown cell kind: {kind}")

    P = state_by_node_to_sbs(tpm)
    max_row_err = float(np.max(np.abs(P.sum(axis=1) - 1.0)))
    pi, n_closed, pi_resid = stationary_cesaro_uniform(P)
    reachable_mask = P.sum(axis=0) > 1e-15

    caught_warnings: List[str] = []
    state_rows: List[Dict[str, Any]] = []
    neg_phi_events: List[Dict[str, Any]] = []
    mc_tie_drops: List[Dict[str, Any]] = []
    unreachable_bypasses: List[Dict[str, Any]] = []
    tie_spread_events: List[Dict[str, Any]] = []
    total_tied_states = 0
    max_tied_pairs = 1
    tie_spread_checked = 0
    mc_checked = 0

    with warnings.catch_warnings(record=True) as wlist:
        warnings.simplefilter("always")
        net = pyphi.Network(tpm, node_labels=NODE_LABELS)

        for idx, state in enumerate(ALL_STATES):
            subset_phis: Dict[str, float] = {}
            whole_mip_str = "None"
            whole_mip_parts = 0
            whole_tie_info: Dict[str, Any] = {"n_tied_pairs": 1, "phi_spread": 0.0}
            state_unreachable_raised = False

            for sub in SUBSETS:
                sname = SUBSET_NAMES[sub]
                try:
                    subsys = pyphi.Subsystem(net, state, sub)
                except StateUnreachableError as exc:
                    subset_phis[sname] = 0.0
                    if not state_unreachable_raised:
                        state_unreachable_raised = True
                        unreachable_bypasses.append({
                            "cell_id": cell_id,
                            "state": list(state),
                            "subset": sname,
                            "validate_flag": bool(pyphi.config.VALIDATE_SUBSYSTEM_STATES),
                            "error": str(exc),
                        })
                    continue

                sia_obj = nbp.sia(subsys)
                phi_val = float(sia_obj.phi)
                subset_phis[sname] = phi_val

                if phi_val < -1e-12:
                    neg_phi_events.append({
                        "cell_id": cell_id,
                        "state": list(state),
                        "subset": sname,
                        "phi": phi_val,
                    })

                if len(sub) == 4:
                    whole_mip_str, whole_mip_parts = classify_mip(sia_obj)
                    if not quick:
                        eval_sp = tie_spread_checked < 4
                        whole_tie_info = inspect_system_state_ties(subsys, sia_obj, eval_spread=eval_sp)
                        if whole_tie_info["n_tied_pairs"] > 1:
                            total_tied_states += 1
                            if eval_sp and whole_tie_info["n_tied_pairs"] <= 8:
                                tie_spread_checked += 1
                            if whole_tie_info["n_tied_pairs"] > max_tied_pairs:
                                max_tied_pairs = whole_tie_info["n_tied_pairs"]
                        if whole_tie_info["phi_spread"] > 1e-9:
                            tie_spread_events.append({
                                "cell_id": cell_id,
                                "state": list(state),
                                "n_cause_ties": whole_tie_info["n_cause_ties"],
                                "n_effect_ties": whole_tie_info["n_effect_ties"],
                                "phi_min": whole_tie_info["phi_min"],
                                "phi_max": whole_tie_info["phi_max"],
                                "phi_spread": whole_tie_info["phi_spread"],
                                "sign_flip": whole_tie_info["sign_flip_across_ties"],
                            })

            top_phi = max(subset_phis.values())
            if top_phi > TIE_TOL:
                top_ties = sorted(
                    k for k, v in subset_phis.items() if (top_phi - v) <= TIE_TOL
                )
            else:
                top_ties = []

            # Audit pyphi.new_big_phi.maximal_complex() on up to 2 tied reachable states per cell (full mode)
            if (not quick) and len(top_ties) > 1 and reachable_mask[idx] and mc_checked < 2:
                mc_checked += 1
                try:
                    mc = nbp.maximal_complex(net, state)
                    mc_phi = float(getattr(mc, "phi", 0.0))
                    mc_nodes = getattr(getattr(mc, "subsystem", None), "node_indices", None)
                    mc_subset = "".join(NODE_LABELS[i] for i in mc_nodes) if mc_nodes is not None else "None"
                    if mc_phi > TIE_TOL:
                        mc_tie_drops.append({
                            "cell_id": cell_id,
                            "state": list(state),
                            "top_phi": top_phi,
                            "top_ties": top_ties,
                            "mc_returned_subset": mc_subset,
                            "mc_returned_phi": mc_phi,
                        })
                except Exception:
                    pass

            state_rows.append({
                "cell_id": cell_id,
                "kind": kind,
                "p": p,
                "h": h,
                "eps": eps,
                "state_idx": idx,
                "state": "".join(str(b) for b in state),
                "u1_eq_u2": int(state[0] == state[1]),
                "all_agree": int(state[0] == state[1] == state[2] == state[3]),
                "reachable": int(reachable_mask[idx]),
                "unreachable_error": int(state_unreachable_raised),
                "pi": float(pi[idx]),
                "whole_phi": subset_phis["U1U2RC"],
                "top_phi": float(top_phi),
                "top_ties": "|".join(top_ties),
                "n_top_ties": len(top_ties),
                "max_top_size": max((SUBSET_SIZES[t] for t in top_ties), default=0),
                "is_unique_whole": int(top_ties == ["U1U2RC"]),
                "is_whole_in_ties": int("U1U2RC" in top_ties),
                "whole_mip_parts": whole_mip_parts,
                "whole_mip": whole_mip_str,
                "n_tied_system_states": whole_tie_info.get("n_tied_pairs", 1),
                "whole_tie_spread": whole_tie_info.get("phi_spread", 0.0),
                "subset_phis": subset_phis,
            })

        for w in wlist:
            caught_warnings.append(f"{w.category.__name__}: {w.message}")

    # Audit PyPhi symmetry on parametric cells
    sym_violations: List[Dict[str, Any]] = []
    if kind == "parametric":
        by_idx = {r["state_idx"]: r for r in state_rows}
        for idx, (u1, u2, r, c) in enumerate(ALL_STATES):
            idx_swap = u2 + 2 * u1 + 4 * r + 8 * c
            if idx < idx_swap:
                dw = abs(by_idx[idx]["whole_phi"] - by_idx[idx_swap]["whole_phi"])
                dt = abs(by_idx[idx]["top_phi"] - by_idx[idx_swap]["top_phi"])
                if dw > 1e-9 or dt > 1e-9:
                    sym_violations.append({
                        "cell_id": cell_id,
                        "symmetry": "U1<->U2",
                        "state_a": by_idx[idx]["state"],
                        "state_b": by_idx[idx_swap]["state"],
                        "whole_phi_a": by_idx[idx]["whole_phi"],
                        "whole_phi_b": by_idx[idx_swap]["whole_phi"],
                        "top_phi_a": by_idx[idx]["top_phi"],
                        "top_phi_b": by_idx[idx_swap]["top_phi"],
                    })
            idx_flip = (1 - u1) + 2 * (1 - u2) + 4 * (1 - r) + 8 * (1 - c)
            if idx < idx_flip:
                dw = abs(by_idx[idx]["whole_phi"] - by_idx[idx_flip]["whole_phi"])
                dt = abs(by_idx[idx]["top_phi"] - by_idx[idx_flip]["top_phi"])
                if dw > 1e-9 or dt > 1e-9:
                    sym_violations.append({
                        "cell_id": cell_id,
                        "symmetry": "spin_flip",
                        "state_a": by_idx[idx]["state"],
                        "state_b": by_idx[idx_flip]["state"],
                        "whole_phi_a": by_idx[idx]["whole_phi"],
                        "whole_phi_b": by_idx[idx_flip]["whole_phi"],
                        "top_phi_a": by_idx[idx]["top_phi"],
                        "top_phi_b": by_idx[idx_flip]["top_phi"],
                    })

    # Aggregate cell summary
    whole_phis = np.array([r["whole_phi"] for r in state_rows], dtype=np.float64)
    top_phis = np.array([r["top_phi"] for r in state_rows], dtype=np.float64)
    pis = np.array([r["pi"] for r in state_rows], dtype=np.float64)
    u1_eq_u2 = np.array([r["u1_eq_u2"] for r in state_rows], dtype=np.float64)
    all_agree = np.array([r["all_agree"] for r in state_rows], dtype=np.float64)

    mean_whole = float(whole_phis.mean())
    pi_whole = float(np.dot(pis, whole_phis))
    mean_top = float(top_phis.mean())
    pi_top = float(np.dot(pis, top_phis))
    n_pos_whole = int(np.sum(whole_phis > TIE_TOL))
    n_pos_top = int(np.sum(top_phis > TIE_TOL))
    n_unique_whole = int(sum(r["is_unique_whole"] for r in state_rows))
    n_whole_in_ties = int(sum(r["is_whole_in_ties"] for r in state_rows))
    n_dyad_only_top = int(
        sum(
            1
            for r in state_rows
            if r["top_ties"]
            and all(SUBSET_SIZES[t] == 2 for t in r["top_ties"].split("|"))
        )
    )
    n_u1r_u2r_only = int(
        sum(
            1
            for r in state_rows
            if r["top_ties"]
            and all(t in ("U1R", "U2R") for t in r["top_ties"].split("|"))
        )
    )
    n_rc_in_ties = int(
        sum(1 for r in state_rows if "RC" in (r["top_ties"].split("|") if r["top_ties"] else []))
    )

    tie_counts: Dict[str, int] = {}
    for r in state_rows:
        k_tie = r["top_ties"] if r["top_ties"] else "NONE"
        tie_counts[k_tie] = tie_counts.get(k_tie, 0) + 1

    elapsed = time.perf_counter() - t0
    cell_summary = {
        "cell_id": cell_id,
        "kind": kind,
        "p": p,
        "h": h,
        "eps": eps,
        "mean_whole_phi": mean_whole,
        "max_whole_phi": float(whole_phis.max()),
        "min_whole_phi": float(whole_phis.min()),
        "pi_whole_phi": pi_whole,
        "pi_over_uniform_whole": (pi_whole / mean_whole) if mean_whole > 1e-9 else None,
        "mean_top_phi": mean_top,
        "max_top_phi": float(top_phis.max()),
        "pi_top_phi": pi_top,
        "n_pos_whole_states": n_pos_whole,
        "n_pos_top_states": n_pos_top,
        "n_unique_whole_states": n_unique_whole,
        "n_whole_in_ties_states": n_whole_in_ties,
        "n_dyad_only_top_states": n_dyad_only_top,
        "n_u1r_u2r_only_states": n_u1r_u2r_only,
        "n_rc_in_ties_states": n_rc_in_ties,
        "pi_u1_eq_u2": float(np.dot(pis, u1_eq_u2)),
        "pi_all_agree": float(np.dot(pis, all_agree)),
        "n_reachable_states": int(reachable_mask.sum()),
        "n_unreachable_errors": len(unreachable_bypasses),
        "n_closed_classes": n_closed,
        "max_row_err": max_row_err,
        "pi_resid": pi_resid,
        "tpm_swap_err": None if math.isnan(swap_err) else swap_err,
        "tpm_flip_err": None if math.isnan(flip_err) else flip_err,
        "n_neg_phi_events": len(neg_phi_events),
        "n_sym_violations": len(sym_violations),
        "n_mc_tie_drops": len(mc_tie_drops),
        "n_tied_whole_states": total_tied_states,
        "max_tied_system_pairs": max_tied_pairs,
        "n_tie_spread_events": len(tie_spread_events),
        "top_ties_histogram": tie_counts,
        "elapsed_s": elapsed,
    }
    return {
        "cell": cell_summary,
        "states": state_rows,
        "audit": {
            "neg_phi_events": neg_phi_events,
            "sym_violations": sym_violations,
            "mc_tie_drops": mc_tie_drops,
            "unreachable_bypasses": unreachable_bypasses,
            "tie_spread_events": tie_spread_events,
            "warnings": sorted(set(caught_warnings)),
        },
    }


def build_tasks(quick: bool) -> List[Dict[str, Any]]:
    ps = QUICK_P if quick else P_GRID
    hs = QUICK_H if quick else H_GRID
    epss = QUICK_EPS if quick else EPS_GRID
    tasks: List[Dict[str, Any]] = []
    for eps in epss:
        for p in ps:
            for h in hs:
                tasks.append({
                    "cell_id": f"p{p:.2f}_h{h:.2f}_e{eps:.2f}",
                    "kind": "parametric",
                    "p": p,
                    "h": h,
                    "eps": eps,
                    "quick": quick,
                })
    tasks.append({"cell_id": "B3_siloed_dyads", "kind": "B3_siloed_dyads", "p": -1.0, "h": -1.0, "eps": 0.0, "quick": quick})
    tasks.append({"cell_id": "B4_balanced_tetradic", "kind": "B4_balanced_tetradic", "p": -1.0, "h": -1.0, "eps": 0.0, "quick": quick})
    return tasks


def score_controls_and_hypotheses(
    cells: List[Dict[str, Any]],
    states: List[Dict[str, Any]],
    quick: bool,
) -> Dict[str, Any]:
    by_id = {c["cell_id"]: c for c in cells}
    states_by_cell: Dict[str, List[Dict[str, Any]]] = {}
    for s in states:
        states_by_cell.setdefault(s["cell_id"], []).append(s)

    b1 = by_id["p0.00_h0.00_e0.00"]
    b3 = by_id["B3_siloed_dyads"]
    b4 = by_id["B4_balanced_tetradic"]
    c1_b1 = (b1["max_whole_phi"] <= 1e-12) and (b1["max_top_phi"] <= 1e-12)
    b3_ties_ok = all(r["top_ties"] == "U1R|U2C" for r in states_by_cell["B3_siloed_dyads"])
    c1_b3 = (b3["max_whole_phi"] <= 1e-12) and b3_ties_ok
    c1_b4 = (b4["n_pos_whole_states"] == 16) and (b4["n_unique_whole_states"] == 16)
    c1_pass = c1_b1 and c1_b3 and c1_b4

    param_cells = [c for c in cells if c["kind"] == "parametric"]
    max_tpm_swap = max(c["tpm_swap_err"] for c in param_cells)
    max_tpm_flip = max(c["tpm_flip_err"] for c in param_cells)
    c2_tpm_pass = (max_tpm_swap < 1e-14) and (max_tpm_flip < 1e-14)
    total_pyphi_sym_viol = sum(c["n_sym_violations"] for c in param_cells)

    max_row_err = max(c["max_row_err"] for c in cells)
    max_pi_resid = max(c["pi_resid"] for c in cells)
    c3_pass = (max_row_err < 1e-14) and (max_pi_resid < 1e-12)

    controls = {
        "C1_boundary_controls": {
            "pass": c1_pass,
            "B1_exogenous_broadcast_pass": c1_b1,
            "B3_siloed_dyads_pass": c1_b3,
            "B4_balanced_tetradic_pass": c1_b4,
            "B3_top_phi": b3["mean_top_phi"],
            "B4_mean_whole_phi": b4["mean_whole_phi"],
        },
        "C2_tpm_symmetries": {
            "pass": c2_tpm_pass,
            "max_tpm_swap_err": max_tpm_swap,
            "max_tpm_flip_err": max_tpm_flip,
            "pyphi_symmetry_violations": total_pyphi_sym_viol,
        },
        "C3_markov_stationarity": {
            "pass": c3_pass,
            "max_row_err": max_row_err,
            "max_pi_resid": max_pi_resid,
        },
    }

    h0_cells = [c for c in param_cells if abs(c["h"]) < 1e-12]
    h0_all_zero = all(c["max_whole_phi"] <= 1e-12 for c in h0_cells)
    p1_h0_e0 = by_id["p1.00_h0.00_e0.00"]
    p1_h0_pos = p1_h0_e0["n_pos_top_states"]
    p1_h0_dyad_frac = (p1_h0_e0["n_u1r_u2r_only_states"] / p1_h0_pos) if p1_h0_pos > 0 else 0.0
    h1_pass = h0_all_zero and (p1_h0_e0["n_whole_in_ties_states"] == 0) and (p1_h0_dyad_frac >= 0.5)

    b2 = by_id["p0.00_h1.00_e0.00"]
    b2_all_le3 = all(r["max_top_size"] <= 3 for r in states_by_cell["p0.00_h1.00_e0.00"] if r["top_phi"] > TIE_TOL)
    h2_pass = (abs(b2["pi_whole_phi"]) <= 1e-12) and (b2["n_unique_whole_states"] == 0) and b2_all_le3

    interior_e0 = [
        c for c in param_cells
        if abs(c["eps"]) < 1e-12 and (0.0 < c["p"] < 1.0) and (0.0 < c["h"] < 1.0)
    ]
    corners_e0 = [
        by_id[f"p{pp:.2f}_h{hh:.2f}_e0.00"]
        for pp in (0.0, 1.0) for hh in (0.0, 1.0)
    ]
    peak_int = max(interior_e0, key=lambda c: c["mean_whole_phi"])
    max_corner = max(c["mean_whole_phi"] for c in corners_e0)
    h3_margin = peak_int["mean_whole_phi"] - max_corner
    h3_pass = (h3_margin >= 0.05) and (peak_int["n_unique_whole_states"] >= 4)

    herding_e0 = by_id["p0.00_h1.00_e0.00"]["pi_whole_phi"]
    herding_e05 = by_id.get("p0.00_h1.00_e0.05", {}).get("pi_whole_phi")
    herding_e15 = by_id["p0.00_h1.00_e0.15"]["pi_whole_phi"]
    best_rescue = max(v for v in (herding_e05, herding_e15) if v is not None)
    h4_gain = best_rescue - herding_e0
    h4_pass = h4_gain >= 0.01

    if quick:
        h5_verdict = "NOT_SCORED_QUICK"
        h5_detail: Dict[str, Any] = {"note": "Quick mode uses 2 eps values only"}
    else:
        int_coords = [(p, h) for p in (0.25, 0.5, 0.75) for h in (0.25, 0.5, 0.75)]
        mono_violations = []
        for pp, hh in int_coords:
            vals = [by_id[f"p{pp:.2f}_h{hh:.2f}_e{ee:.2f}"]["mean_whole_phi"] for ee in EPS_GRID]
            for i in range(len(vals) - 1):
                if vals[i + 1] > vals[i] + 1e-9:
                    mono_violations.append({"p": pp, "h": hh, "eps_pair": [EPS_GRID[i], EPS_GRID[i + 1]], "vals": [vals[i], vals[i + 1]]})
        peak_p, peak_h = peak_int["p"], peak_int["h"]
        v0 = by_id[f"p{peak_p:.2f}_h{peak_h:.2f}_e0.00"]["mean_whole_phi"]
        v30 = by_id[f"p{peak_p:.2f}_h{peak_h:.2f}_e0.30"]["mean_whole_phi"]
        drop_frac = (v0 - v30) / v0 if v0 > 1e-12 else 0.0
        h5_pass = (len(mono_violations) == 0) and (drop_frac >= 0.50)
        h5_verdict = "SUPPORTED" if h5_pass else "REFUTED"
        h5_detail = {
            "n_interior_series": len(int_coords),
            "n_monotonicity_violations": len(mono_violations),
            "violations": mono_violations[:10],
            "peak_cell": peak_int["cell_id"],
            "peak_e0_mean_whole": v0,
            "peak_e30_mean_whole": v30,
            "peak_drop_frac": drop_frac,
        }

    if quick:
        h6_verdict = "NOT_SCORED_QUICK"
        h6_detail: Dict[str, Any] = {"note": "Quick mode omits eps=0.05"}
    else:
        herd_low_eps = [
            c for c in param_cells
            if abs(c["h"] - 1.0) < 1e-12 and c["eps"] in (0.0, 0.05)
        ]
        all_lockstep_gt75 = all(c["pi_u1_eq_u2"] > 0.75 for c in herd_low_eps)
        pos_herd_ratios = [c["pi_over_uniform_whole"] for c in herd_low_eps if c["pi_over_uniform_whole"] is not None]
        all_herd_ratio_lt50 = (len(pos_herd_ratios) > 0) and all(r < 0.50 for r in pos_herd_ratios)
        mid_cell = by_id["p0.50_h0.50_e0.05"]
        mid_ratio = mid_cell["pi_over_uniform_whole"]
        mid_ok = (mid_ratio is not None) and (mid_ratio >= 0.75)
        h6_pass = all_lockstep_gt75 and all_herd_ratio_lt50 and mid_ok
        h6_verdict = "SUPPORTED" if h6_pass else "REFUTED"
        h6_detail = {
            "n_herding_low_eps_cells": len(herd_low_eps),
            "min_pi_u1_eq_u2_at_h1": min(c["pi_u1_eq_u2"] for c in herd_low_eps),
            "all_lockstep_gt_0.75": all_lockstep_gt75,
            "herding_pos_ratios": [
                {"cell_id": c["cell_id"], "ratio": c["pi_over_uniform_whole"]}
                for c in herd_low_eps if c["pi_over_uniform_whole"] is not None
            ],
            "all_herding_ratio_lt_0.50": all_herd_ratio_lt50,
            "mid_cell_p0.50_h0.50_e0.05_ratio": mid_ratio,
            "mid_cell_pi_u1_eq_u2": mid_cell["pi_u1_eq_u2"],
        }

    hypotheses = {
        "H1": {
            "verdict": "SUPPORTED" if h1_pass else "REFUTED",
            "h0_all_zero_whole_phi": h0_all_zero,
            "n_h0_cells": len(h0_cells),
            "p1_h0_e0_n_whole_in_ties": p1_h0_e0["n_whole_in_ties_states"],
            "p1_h0_e0_n_pos_top_states": p1_h0_pos,
            "p1_h0_e0_n_u1r_u2r_only_states": p1_h0_e0["n_u1r_u2r_only_states"],
            "p1_h0_e0_dyad_frac": p1_h0_dyad_frac,
            "p1_h0_e0_top_ties_histogram": p1_h0_e0["top_ties_histogram"],
        },
        "H2": {
            "verdict": "SUPPORTED" if h2_pass else "REFUTED",
            "b2_pi_whole_phi": b2["pi_whole_phi"],
            "b2_mean_whole_phi": b2["mean_whole_phi"],
            "b2_n_unique_whole_states": b2["n_unique_whole_states"],
            "b2_all_pos_top_size_le3": b2_all_le3,
            "b2_top_ties_histogram": b2["top_ties_histogram"],
        },
        "H3": {
            "verdict": "SUPPORTED" if h3_pass else "REFUTED",
            "peak_interior_cell": peak_int["cell_id"],
            "peak_interior_mean_whole_phi": peak_int["mean_whole_phi"],
            "peak_interior_n_unique_whole_states": peak_int["n_unique_whole_states"],
            "peak_interior_n_whole_in_ties_states": peak_int["n_whole_in_ties_states"],
            "max_corner_mean_whole_phi": max_corner,
            "margin_over_corners": h3_margin,
        },
        "H4": {
            "verdict": "SUPPORTED" if h4_pass else "REFUTED",
            "herding_e0_pi_whole_phi": herding_e0,
            "herding_e05_pi_whole_phi": herding_e05,
            "herding_e15_pi_whole_phi": herding_e15,
            "best_rescue_gain": h4_gain,
        },
        "H5": {"verdict": h5_verdict, **h5_detail},
        "H6": {"verdict": h6_verdict, **h6_detail},
    }
    return {"controls": controls, "hypotheses": hypotheses}


def verify_pickle_bug_reproducer() -> Dict[str, Any]:
    """Minimal self-contained reproducer for StateUnreachableError pickle message doubling."""
    exc = StateUnreachableError((1, 0, 0, 0))
    orig = str(exc)
    unpickled = pickle.loads(pickle.dumps(exc))
    after = str(unpickled)
    return {
        "file": "pyphi/exceptions.py:15-19",
        "original_str": orig,
        "after_pickle_roundtrip_str": after,
        "doubled": after != orig and orig in after,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Algorithmic herding vs personalization n=4 IIT-4.0 study")
    parser.add_argument("--jobs", type=int, default=2, help="Worker processes (max 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI reproduction subset (<30s)")
    parser.add_argument("--no-write", action="store_true", help="Do not overwrite results/ files")
    parser.add_argument("--out-dir", type=str, default=None, help="Output directory (default: ./results)")
    args = parser.parse_args()

    jobs = max(1, min(2, args.jobs))
    study_dir = Path(__file__).resolve().parent
    out_dir = Path(args.out_dir) if args.out_dir else (study_dir / "results")

    tasks = build_tasks(args.quick)
    t_start = time.perf_counter()

    results = []
    if jobs == 1:
        for t in tasks:
            results.append(evaluate_cell(t))
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            futs = [ex.submit(evaluate_cell, t) for t in tasks]
            for fut in as_completed(futs):
                results.append(fut.result())

    order = {t["cell_id"]: i for i, t in enumerate(tasks)}
    results.sort(key=lambda r: order[r["cell"]["cell_id"]])

    cells = [r["cell"] for r in results]
    states = [s for r in results for s in r["states"]]
    total_elapsed = time.perf_counter() - t_start

    scored = score_controls_and_hypotheses(cells, states, args.quick)

    all_neg = [e for r in results for e in r["audit"]["neg_phi_events"]]
    all_sym = [e for r in results for e in r["audit"]["sym_violations"]]
    all_mc_drops = [e for r in results for e in r["audit"]["mc_tie_drops"]]
    all_unreach = [e for r in results for e in r["audit"]["unreachable_bypasses"]]
    all_tie_spread = [e for r in results for e in r["audit"]["tie_spread_events"]]
    all_warnings = sorted({w for r in results for w in r["audit"]["warnings"]})
    slowest_cells = sorted(cells, key=lambda c: c["elapsed_s"], reverse=True)[:10]

    pyphi_audit = {
        "pyphi_file": pyphi.__file__,
        "pyphi_precision": int(pyphi.config.PRECISION),
        "validate_subsystem_states_config": bool(pyphi.config.VALIDATE_SUBSYSTEM_STATES),
        "clear_subsystem_caches": bool(pyphi.config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA),
        "total_cells": len(cells),
        "total_states": len(states),
        "total_elapsed_s": total_elapsed,
        "counts": {
            "negative_phi_events": len(all_neg),
            "negative_phi_cells": len({e["cell_id"] for e in all_neg}),
            "min_negative_phi": min((e["phi"] for e in all_neg), default=0.0),
            "pyphi_symmetry_violations": len(all_sym),
            "pyphi_symmetry_violation_cells": len({e["cell_id"] for e in all_sym}),
            "maximal_complex_tie_drops_sampled": len(all_mc_drops),
            "maximal_complex_tie_drop_cells": len({e["cell_id"] for e in all_mc_drops}),
            "validate_flag_bypass_unreachable_states": len(all_unreach),
            "validate_flag_bypass_cells": len({e["cell_id"] for e in all_unreach}),
            "tied_whole_system_states": sum(c["n_tied_whole_states"] for c in cells),
            "system_state_tie_spread_events": len(all_tie_spread),
            "system_state_tie_sign_flips": sum(1 for e in all_tie_spread if e["sign_flip"]),
            "max_system_state_tie_spread": max((e["phi_spread"] for e in all_tie_spread), default=0.0),
            "warnings_count": len(all_warnings),
        },
        "state_unreachable_pickle_bug": verify_pickle_bug_reproducer(),
        "warnings": all_warnings,
        "slowest_cells": [
            {
                "cell_id": c["cell_id"],
                "elapsed_s": round(c["elapsed_s"], 4),
                "n_tied_whole_states": c["n_tied_whole_states"],
                "max_tied_system_pairs": c["max_tied_system_pairs"],
            }
            for c in slowest_cells
        ],
        "sample_negative_phi_events": all_neg[:20],
        "sample_symmetry_violations": all_sym[:20],
        "sample_mc_tie_drops": all_mc_drops[:20],
        "sample_unreachable_bypasses": all_unreach[:20],
        "sample_tie_spread_events": sorted(all_tie_spread, key=lambda e: e["phi_spread"], reverse=True)[:20],
    }

    if not args.no_write:
        out_dir.mkdir(parents=True, exist_ok=True)
        summary_payload = {
            "mode": "quick" if args.quick else "full",
            "n_cells": len(cells),
            "n_states": len(states),
            "total_elapsed_s": total_elapsed,
            "controls": scored["controls"],
            "hypotheses": scored["hypotheses"],
            "pyphi_audit_counts": pyphi_audit["counts"],
        }
        (out_dir / "summary.json").write_text(json.dumps(summary_payload, indent=2) + "\n")
        (out_dir / "pyphi_audit.json").write_text(json.dumps(pyphi_audit, indent=2) + "\n")

        cell_fields = [
            "cell_id", "kind", "p", "h", "eps",
            "mean_whole_phi", "max_whole_phi", "min_whole_phi", "pi_whole_phi",
            "pi_over_uniform_whole", "mean_top_phi", "max_top_phi", "pi_top_phi",
            "n_pos_whole_states", "n_pos_top_states", "n_unique_whole_states",
            "n_whole_in_ties_states", "n_dyad_only_top_states", "n_u1r_u2r_only_states",
            "n_rc_in_ties_states", "pi_u1_eq_u2", "pi_all_agree", "n_reachable_states",
            "n_unreachable_errors", "n_closed_classes", "max_row_err", "pi_resid",
            "n_neg_phi_events", "n_sym_violations", "n_mc_tie_drops",
            "n_tied_whole_states", "n_tie_spread_events", "elapsed_s",
        ]
        with (out_dir / "cells.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cell_fields, extrasaction="ignore")
            w.writeheader()
            for c in cells:
                w.writerow(c)

        state_fields = [
            "cell_id", "kind", "p", "h", "eps", "state_idx", "state",
            "u1_eq_u2", "all_agree", "reachable", "unreachable_error", "pi",
            "whole_phi", "top_phi", "top_ties", "n_top_ties", "max_top_size",
            "is_unique_whole", "is_whole_in_ties", "whole_mip_parts", "whole_mip",
            "n_tied_system_states", "whole_tie_spread",
        ] + [f"phi_{SUBSET_NAMES[s]}" for s in SUBSETS]
        with (out_dir / "states.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=state_fields)
            w.writeheader()
            for r in states:
                row = {k: r[k] for k in state_fields if k in r}
                for s in SUBSETS:
                    sn = SUBSET_NAMES[s]
                    row[f"phi_{sn}"] = r["subset_phis"][sn]
                w.writerow(row)

    c = scored["controls"]
    h = scored["hypotheses"]
    print(f"MODE: {'quick' if args.quick else 'full'} | cells={len(cells)} | states={len(states)} | elapsed={total_elapsed:.2f}s")
    print(f"C1 boundary controls: {'PASS' if c['C1_boundary_controls']['pass'] else 'FAIL'} (B1={c['C1_boundary_controls']['B1_exogenous_broadcast_pass']}, B3={c['C1_boundary_controls']['B3_siloed_dyads_pass']}, B4={c['C1_boundary_controls']['B4_balanced_tetradic_pass']})")
    print(f"C2 TPM symmetries: {'PASS' if c['C2_tpm_symmetries']['pass'] else 'FAIL'} (max_swap={c['C2_tpm_symmetries']['max_tpm_swap_err']:.2e}, max_flip={c['C2_tpm_symmetries']['max_tpm_flip_err']:.2e}, pyphi_sym_viol={c['C2_tpm_symmetries']['pyphi_symmetry_violations']})")
    print(f"C3 Markov stationarity: {'PASS' if c['C3_markov_stationarity']['pass'] else 'FAIL'} (max_row={c['C3_markov_stationarity']['max_row_err']:.2e}, max_pi_resid={c['C3_markov_stationarity']['max_pi_resid']:.2e})")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{hk}: {h[hk]['verdict']}")
    print("PYPHI AUDIT:", json.dumps(pyphi_audit["counts"]))


if __name__ == "__main__":
    main()
