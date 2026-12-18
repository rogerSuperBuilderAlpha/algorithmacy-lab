#!/usr/bin/env python3
"""Exact IIT-4.0 study: Air Traffic Flow Management & Automated Conflict-Resolution Triad (n = 4).

Nodes (P, C, A, D) = (0, 1, 2, 3):
  P: Flight Crew / Pilot
  C: Air Traffic Controller
  A: Automated Conflict-Resolution System
  D: Airline Dispatch / Flow Center

Sweep:
  - Main grid: a in {0.0, 0.25, 0.5, 0.75, 1.0} x v in {0.0, 0.25, 0.5, 0.75, 1.0}
    x rule in {AND, XOR, MAJ} at eps = 0.05 (75 cells)
  - Noise sweep: eps in {0.01, 0.05, 0.15, 0.30, 0.50} on anchors (1.0, 1.0) and (0.5, 0.5)
    across 3 rules (24 additional cells)
  - Deterministic corners: eps = 0.0 at (a, v) in {(0,0), (0,1), (1,0), (1,1)} x 3 rules (12 cells)
  - Controls: C1 decoupled null, C2 relabeling invariance (6 anchor cells), C3 eps = 0.50 collapse
  - Standing PyPhi 4.0 upstream audit (H6)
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
import site
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import compute, convert, exceptions, new_big_phi
from pyphi.network import Network
from pyphi.subsystem import Subsystem
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

LABELS = ("P", "C", "A", "D")
ALL_STATES = list(itertools.product((0, 1), repeat=4))
MULTI_SUBSETS = [
    sub for k in (2, 3, 4) for sub in itertools.combinations(range(4), k)
]
GRID_A = (0.0, 0.25, 0.5, 0.75, 1.0)
GRID_V = (0.0, 0.25, 0.5, 0.75, 1.0)
RULES = ("AND", "XOR", "MAJ")
NOISE_EPS = (0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_ANCHORS = ((1.0, 1.0), (0.5, 0.5))
CORNERS = ((0.0, 0.0), (0.0, 1.0), (1.0, 0.0), (1.0, 1.0))
TIE_TOL = 1e-9


def compute_pyphi_sha256() -> dict[str, Any]:
    sp = next(p for p in site.getsitepackages() if (pathlib.Path(p) / "pyphi").exists())
    pyphi_dir = pathlib.Path(sp) / "pyphi"
    files = sorted(pyphi_dir.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        rel = f.relative_to(pyphi_dir).as_posix()
        h.update(rel.encode() + b"\0" + f.read_bytes() + b"\0")
    return {
        "pyphi_dir": str(pyphi_dir),
        "file_count": len(files),
        "combined_sha256": h.hexdigest(),
    }


def op2(rule: str, x: int, y: int) -> float:
    if rule == "AND":
        return float(x & y)
    if rule == "XOR":
        return float(x ^ y)
    if rule == "MAJ":
        return 0.5 * (x + y)
    raise ValueError(f"Unknown rule: {rule}")


def op3(rule: str, x: int, y: int, z: int) -> float:
    if rule == "AND":
        return float(x & y & z)
    if rule == "XOR":
        return float(x ^ y ^ z)
    if rule == "MAJ":
        return 1.0 if (x + y + z) >= 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_sbn(a: float, v: float, rule: str, eps: float) -> np.ndarray:
    """Build 16x4 state-by-node TPM in PyPhi little-endian state order."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        # PyPhi little-endian: bit i is node i
        P = (idx >> 0) & 1
        C = (idx >> 1) & 1
        A = (idx >> 2) & 1
        D = (idx >> 3) & 1

        p_P = (1.0 - a) * op2(rule, P, C) + a * ((1.0 - v) * A + v * op3(rule, P, C, A))
        p_C = (1.0 - a) * op2(rule, P, C) + a * ((1.0 - v) * A + v * op3(rule, P, C, D))
        p_A = (1.0 - a) * 0.5 + a * ((1.0 - v) * op2(rule, A, D) + v * op3(rule, C, A, D))
        p_D = (1.0 - a) * 0.5 + a * ((1.0 - v) * op2(rule, A, D) + v * op3(rule, P, A, D))

        raw = (p_P, p_C, p_A, p_D)
        for i in range(4):
            tpm[idx, i] = (1.0 - 2.0 * eps) * raw[i] + eps
    return tpm


def minimal_cm(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Exact minimal connectivity matrix cm[j, i] = 1 iff node j causally affects node i."""
    cm = np.zeros((4, 4), dtype=int)
    for j in range(4):
        bit = 1 << j
        for i in range(4):
            max_diff = 0.0
            for idx in range(16):
                if (idx & bit) == 0:
                    d = abs(float(tpm[idx, i]) - float(tpm[idx | bit, i]))
                    if d > max_diff:
                        max_diff = d
            if max_diff > tol:
                cm[j, i] = 1
    return cm


def permute_tpm_and_cm(tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes: new node k corresponds to old node perm[k]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        old_idx = 0
        for k in range(n):
            bit = (new_idx >> k) & 1
            old_idx |= bit << perm[k]
        for k in range(n):
            new_tpm[new_idx, k] = tpm[old_idx, perm[k]]
    new_cm = np.zeros_like(cm)
    for j in range(n):
        for i in range(n):
            new_cm[j, i] = cm[perm[j], perm[i]]
    return new_tpm, new_cm


def subset_label(sub: tuple[int, ...], labels: tuple[str, ...] = LABELS) -> str:
    return "".join(labels[i] for i in sub)


def evaluate_cell(task: dict[str, Any]) -> dict[str, Any]:
    """Evaluate exact IIT-4.0 sia() across all 11 multi-node subsystems x 16 states."""
    a = task["a"]
    v = task["v"]
    rule = task["rule"]
    eps = task["eps"]
    kind = task["kind"]
    perm = task.get("perm")

    if kind == "C1_null":
        tpm = np.full((16, 4), 0.5, dtype=float)
        cm = np.zeros((4, 4), dtype=int)
        labels = LABELS
    else:
        tpm = build_tpm_sbn(a, v, rule, eps)
        cm = minimal_cm(tpm)
        if perm is not None:
            tpm, cm = permute_tpm_and_cm(tpm, cm, perm)
            labels = tuple(LABELS[i] for i in perm)
        else:
            labels = LABELS

    net = Network(tpm, cm=cm, node_labels=labels)

    phi4_clamped = []
    phi4_raw = []
    neg_count = 0
    neg_min = 0.0
    neg_example = None
    unique_winner_counts: dict[str, int] = {}
    tied_states = 0
    zero_states = 0
    positive_states = 0
    unreachable_states = 0
    sia_calls = 0
    node_inclusions = [0.0, 0.0, 0.0, 0.0]
    state_details = []

    for idx in range(16):
        state = tuple((idx >> i) & 1 for i in range(4))
        sub_phis_clamped: dict[tuple[int, ...], float] = {}
        sub_phis_raw: dict[tuple[int, ...], float] = {}
        unreachable = False

        for sub in MULTI_SUBSETS:
            try:
                ss = Subsystem(net, state, sub)
            except exceptions.StateUnreachableError:
                unreachable = True
                break
            res = new_big_phi.sia(ss)
            sia_calls += 1
            raw_val = float(res.phi)
            clamped_val = max(0.0, raw_val)
            sub_phis_raw[sub] = raw_val
            sub_phis_clamped[sub] = clamped_val
            if raw_val < -1e-12:
                neg_count += 1
                if raw_val < neg_min:
                    neg_min = raw_val
                    neg_example = {
                        "state": list(state),
                        "subset": subset_label(sub, labels),
                        "raw_phi": raw_val,
                    }

        if unreachable:
            unreachable_states += 1
            state_details.append({
                "state": list(state),
                "unreachable": True,
                "phi4_raw": 0.0,
                "phi4_clamped": 0.0,
                "max_phi": 0.0,
                "winners": [],
            })
            continue

        phi4_raw.append(sub_phis_raw[(0, 1, 2, 3)])
        phi4_clamped.append(sub_phis_clamped[(0, 1, 2, 3)])

        max_phi = max(sub_phis_clamped.values())
        if max_phi <= TIE_TOL:
            zero_states += 1
            winners: list[tuple[int, ...]] = []
        else:
            positive_states += 1
            winners = [sub for sub, val in sub_phis_clamped.items() if max_phi - val <= TIE_TOL]
            if len(winners) == 1:
                wlab = subset_label(winners[0], labels)
                unique_winner_counts[wlab] = unique_winner_counts.get(wlab, 0) + 1
            else:
                tied_states += 1
            # Fractional inclusion across tied winners (equals 1 if unique winner contains node)
            for node_i in range(4):
                inc = sum(1 for w in winners if node_i in w) / len(winners)
                node_inclusions[node_i] += inc

        state_details.append({
            "state": list(state),
            "phi4_raw": sub_phis_raw[(0, 1, 2, 3)],
            "phi4_clamped": sub_phis_clamped[(0, 1, 2, 3)],
            "max_phi": max_phi,
            "winners": [subset_label(w, labels) for w in winners],
        })

    if positive_states > 0:
        inc_rates = {labels[i]: node_inclusions[i] / positive_states for i in range(4)}
    else:
        inc_rates = {labels[i]: 0.0 for i in range(4)}

    return {
        "kind": kind,
        "a": a,
        "v": v,
        "rule": rule,
        "eps": eps,
        "perm": list(perm) if perm is not None else None,
        "labels": list(labels),
        "cm_edges": int(cm.sum()),
        "mean_phi4_clamped": float(np.mean(phi4_clamped)) if phi4_clamped else 0.0,
        "max_phi4_clamped": float(np.max(phi4_clamped)) if phi4_clamped else 0.0,
        "mean_phi4_raw": float(np.mean(phi4_raw)) if phi4_raw else 0.0,
        "reachable_states": len(phi4_clamped),
        "unreachable_states": unreachable_states,
        "sia_calls": sia_calls,
        "positive_states": positive_states,
        "zero_states": zero_states,
        "tied_states": tied_states,
        "unique_winner_counts": unique_winner_counts,
        "unique_4node_rate": unique_winner_counts.get("".join(labels), 0) / positive_states if positive_states > 0 else 0.0,
        "node_inclusion": inc_rates,
        "neg_sia_count": neg_count,
        "neg_sia_min": neg_min,
        "neg_sia_example": neg_example,
        "state_details": state_details,
    }


def src_loc(obj: Any) -> str:
    try:
        fpath = inspect.getsourcefile(obj)
        _, lineno = inspect.getsourcelines(obj)
        if fpath and "pyphi" in fpath:
            rel = fpath.split("site-packages/")[-1]
            return f"{rel}:{lineno}"
        return f"{fpath}:{lineno}"
    except Exception as exc:
        return f"unavailable ({exc})"


def run_pyphi_audit(main_cells: list[dict[str, Any]], c2_results: list[dict[str, Any]]) -> dict[str, Any]:
    """Run empirically grounded PyPhi 4.0 upstream audit probes on this study's networks."""
    issues: list[dict[str, Any]] = []

    # 1. Negative raw sia.phi across sweep
    total_neg = sum(c["neg_sia_count"] for c in main_cells)
    worst_cell = min(main_cells, key=lambda c: c["neg_sia_min"])
    issues.append({
        "id": "PYPHI-ATFM-01",
        "title": "new_big_phi.sia() returns negative raw phi values",
        "reproduced": total_neg > 0,
        "location": src_loc(new_big_phi.sia),
        "metrics": {
            "main_grid_negative_calls": total_neg,
            "min_raw_phi": worst_cell["neg_sia_min"],
            "worst_cell": {
                "a": worst_cell["a"],
                "v": worst_cell["v"],
                "rule": worst_cell["rule"],
                "eps": worst_cell["eps"],
                "example": worst_cell["neg_sia_example"],
            },
        },
    })

    # 2. sbn2sbs -> sbs2sbn round-trip floating-point drift mutates infer_cm()
    mutated_nets = 0
    total_false_edges = 0
    max_rt_diff = 0.0
    for a in GRID_A:
        for v in GRID_V:
            for rule in RULES:
                tpm = build_tpm_sbn(a, v, rule, 0.05)
                cm_exact = minimal_cm(tpm)
                rt = convert.to_2dimensional(convert.sbs2sbn(convert.sbn2sbs(tpm)))
                diff = float(np.max(np.abs(rt - tpm)))
                if diff > max_rt_diff:
                    max_rt_diff = diff
                cm_rt = ExplicitTPM(rt).infer_cm()
                false_edges = int(np.sum((cm_rt == 1) & (cm_exact == 0)))
                if false_edges > 0:
                    mutated_nets += 1
                    total_false_edges += false_edges
    issues.append({
        "id": "PYPHI-ATFM-02",
        "title": "sbn2sbs -> sbs2sbn round-trip drift corrupts infer_cm() with false edges",
        "reproduced": mutated_nets > 0,
        "location": f"{src_loc(convert.sbn2sbs)} ; {src_loc(ExplicitTPM.infer_cm)}",
        "metrics": {
            "networks_tested": 75,
            "mutated_networks": mutated_nets,
            "total_false_edges": total_false_edges,
            "max_roundtrip_abs_diff": max_rt_diff,
        },
    })

    # 3. cm=None slowdown and raw sia.phi drift vs explicit minimal cm
    tpm_sparse = build_tpm_sbn(1.0, 0.0, "XOR", 0.05)
    cm_sparse = minimal_cm(tpm_sparse)
    net_cm = Network(tpm_sparse, cm=cm_sparse, node_labels=LABELS)
    net_none = Network(tpm_sparse, node_labels=LABELS)
    t0 = time.perf_counter()
    phis_cm = [float(new_big_phi.sia(Subsystem(net_cm, s, (0, 1, 2, 3))).phi) for s in ALL_STATES]
    dt_cm = time.perf_counter() - t0
    t0 = time.perf_counter()
    phis_none = [float(new_big_phi.sia(Subsystem(net_none, s, (0, 1, 2, 3))).phi) for s in ALL_STATES]
    dt_none = time.perf_counter() - t0
    max_cm_drift = float(max(abs(x - y) for x, y in zip(phis_cm, phis_none)))
    slowdown_cm_none = dt_none / max(dt_cm, 1e-9)
    issues.append({
        "id": "PYPHI-ATFM-03",
        "title": "Network(..., cm=None) defaults to full connectivity causing slowdown and raw sia.phi drift",
        "reproduced": slowdown_cm_none > 2.0 or max_cm_drift > 1e-9,
        "location": src_loc(Network.__init__),
        "metrics": {
            "cell": "(a=1.0, v=0.0, XOR, eps=0.05)",
            "explicit_cm_edges": int(cm_sparse.sum()),
            "default_cm_edges": int(net_none.cm.sum()),
            "dt_explicit_cm_s": round(dt_cm, 4),
            "dt_cm_none_s": round(dt_none, 4),
            "slowdown_factor": round(slowdown_cm_none, 2),
            "max_raw_phi_drift": max_cm_drift,
        },
    })

    # 4. Single 1e-9 ghost edge in TPM causes infer_cm() edge injection & slowdown
    tpm_ghost = tpm_sparse.copy()
    tpm_ghost[0, 2] = min(1.0, tpm_ghost[0, 2] + 1e-9)  # Perturb A's prob at state 0 by 1e-9
    cm_ghost = ExplicitTPM(tpm_ghost).infer_cm()
    net_ghost = Network(tpm_ghost, cm=cm_ghost, node_labels=LABELS)
    t0 = time.perf_counter()
    _ = [float(new_big_phi.sia(Subsystem(net_ghost, s, (0, 1, 2, 3))).phi) for s in ALL_STATES]
    dt_ghost = time.perf_counter() - t0
    ghost_slowdown = dt_ghost / max(dt_cm, 1e-9)
    issues.append({
        "id": "PYPHI-ATFM-04",
        "title": "1e-9 TPM perturbation injects false edges via infer_cm() causing severe slowdown",
        "reproduced": int(cm_ghost.sum()) > int(cm_sparse.sum()),
        "location": src_loc(ExplicitTPM.infer_cm),
        "metrics": {
            "clean_cm_edges": int(cm_sparse.sum()),
            "ghost_cm_edges": int(cm_ghost.sum()),
            "injected_edges": int(cm_ghost.sum() - cm_sparse.sum()),
            "dt_clean_s": round(dt_cm, 4),
            "dt_ghost_s": round(dt_ghost, 4),
            "slowdown_factor": round(ghost_slowdown, 2),
        },
    })

    # 5. NullPhiStructure missing .node_indices on zero-phi states
    tpm_zero = build_tpm_sbn(1.0, 1.0, "XOR", 0.50)
    net_zero = Network(tpm_zero, cm=minimal_cm(tpm_zero), node_labels=LABELS)
    missing_attr_states = 0
    null_cls_loc = "unknown"
    for s in ALL_STATES:
        mc = new_big_phi.maximal_complex(net_zero, s)
        if not hasattr(mc, "node_indices"):
            missing_attr_states += 1
            null_cls_loc = src_loc(type(mc))
    issues.append({
        "id": "PYPHI-ATFM-05",
        "title": "NullPhiStructure lacks .node_indices attribute present on PhiStructure",
        "reproduced": missing_attr_states > 0,
        "location": null_cls_loc,
        "metrics": {
            "states_tested": 16,
            "missing_node_indices_states": missing_attr_states,
        },
    })

    # 6. conditionally_independent() raises ValueError on 2D state-by-node TPM
    ci_err = None
    try:
        ExplicitTPM(tpm_sparse).conditionally_independent()
    except Exception as exc:
        ci_err = f"{type(exc).__name__}: {exc}"
    issues.append({
        "id": "PYPHI-ATFM-06",
        "title": "pyphi.tpm.conditionally_independent() raises ValueError on valid 2D state-by-node TPM",
        "reproduced": ci_err is not None and ci_err.startswith("ValueError"),
        "location": src_loc(ExplicitTPM.conditionally_independent),
        "metrics": {"error": ci_err},
    })

    # 7. StateUnreachableError pickle round-trip doubles message
    orig_err = exceptions.StateUnreachableError((0, 0, 0, 0))
    orig_msg = str(orig_err)
    unpickled_err = pickle.loads(pickle.dumps(orig_err))
    unpickled_msg = str(unpickled_err)
    issues.append({
        "id": "PYPHI-ATFM-07",
        "title": "StateUnreachableError pickle round-trip doubles error message",
        "reproduced": len(unpickled_msg) > len(orig_msg),
        "location": src_loc(exceptions.StateUnreachableError),
        "metrics": {
            "orig_len": len(orig_msg),
            "unpickled_len": len(unpickled_msg),
            "orig_msg": orig_msg,
            "unpickled_msg": unpickled_msg,
        },
    })

    # 8. maximal_complex() singletons and relabeling flips on anchor cells
    singleton_count = 0
    relabel_flips = 0
    states_checked = 0
    perm_rev = (3, 2, 1, 0)
    for a, v in NOISE_ANCHORS:
        for rule in RULES:
            tpm = build_tpm_sbn(a, v, rule, 0.05)
            cm = minimal_cm(tpm)
            net = Network(tpm, cm=cm, node_labels=LABELS)
            tpm_r, cm_r = permute_tpm_and_cm(tpm, cm, perm_rev)
            net_r = Network(tpm_r, cm=cm_r, node_labels=tuple(LABELS[i] for i in perm_rev))
            for idx in range(16):
                states_checked += 1
                s = tuple((idx >> i) & 1 for i in range(4))
                s_r = tuple(s[i] for i in perm_rev)
                mc = new_big_phi.maximal_complex(net, s)
                mc_r = new_big_phi.maximal_complex(net_r, s_r)
                nodes_orig = set(LABELS[i] for i in getattr(mc, "node_indices", ()))
                nodes_rev = set(LABELS[perm_rev[i]] for i in getattr(mc_r, "node_indices", ()))
                if len(nodes_orig) == 1:
                    singleton_count += 1
                if nodes_orig != nodes_rev:
                    relabel_flips += 1
    issues.append({
        "id": "PYPHI-ATFM-08",
        "title": "maximal_complex() returns 1-node singletons and/or flips winners under node relabeling",
        "reproduced": singleton_count > 0 or relabel_flips > 0,
        "location": src_loc(new_big_phi.maximal_complex),
        "metrics": {
            "states_checked": states_checked,
            "singleton_states": singleton_count,
            "relabel_flip_states": relabel_flips,
        },
    })

    # 9. _cut_matrices(4, symmetric=True) yields asymmetric matrices
    asymmetric_count = 0
    total_cut_mats = 0
    cut_loc = "unavailable"
    try:
        from pyphi.new_big_phi import system_cuts
        cut_loc = src_loc(system_cuts._cut_matrices)
        mats = list(system_cuts._cut_matrices(4, symmetric=True))
        total_cut_mats = len(mats)
        for m in mats:
            arr = np.asarray(m)
            if not np.array_equal(arr, arr.T):
                asymmetric_count += 1
    except Exception as exc:
        cut_loc = f"error: {exc}"
    issues.append({
        "id": "PYPHI-ATFM-09",
        "title": "system_cuts._cut_matrices(4, symmetric=True) yields asymmetric cut matrices",
        "reproduced": asymmetric_count > 0,
        "location": cut_loc,
        "metrics": {
            "total_matrices": total_cut_mats,
            "asymmetric_matrices": asymmetric_count,
        },
    })

    # Also log any C2 raw sia.phi relabeling asymmetries
    c2_raw_asym = sum(r["raw_asym_states"] for r in c2_results)
    c2_max_raw_diff = max((r["max_raw_diff"] for r in c2_results), default=0.0)
    c2_clamped_asym = sum(r["clamped_asym_states"] for r in c2_results)
    c2_max_clamped_diff = max((r["max_clamped_diff"] for r in c2_results), default=0.0)
    if c2_raw_asym > 0:
        issues.append({
            "id": "PYPHI-ATFM-10",
            "title": "new_big_phi.sia() raw phi breaks node-relabeling invariance on anchor cells",
            "reproduced": True,
            "location": src_loc(new_big_phi.sia),
            "metrics": {
                "states_tested": sum(r["states_tested"] for r in c2_results),
                "raw_asym_states": c2_raw_asym,
                "max_raw_diff": c2_max_raw_diff,
                "clamped_asym_states": c2_clamped_asym,
                "max_clamped_diff": c2_max_clamped_diff,
            },
        })

    reproduced_count = sum(1 for i in issues if i["reproduced"])
    return {
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "total_probes": len(issues),
        "reproduced_count": reproduced_count,
        "issues": issues,
    }


def evaluate_c2_pair(orig_cell: dict[str, Any], rev_cell: dict[str, Any]) -> dict[str, Any]:
    perm_rev = (3, 2, 1, 0)
    rev_by_state = {tuple(d["state"]): d for d in rev_cell["state_details"]}
    max_clamped_diff = 0.0
    max_raw_diff = 0.0
    clamped_asym_states = 0
    raw_asym_states = 0
    for d in orig_cell["state_details"]:
        s = tuple(d["state"])
        s_r = tuple(s[i] for i in perm_rev)
        dr = rev_by_state[s_r]
        cd = abs(d["phi4_clamped"] - dr["phi4_clamped"])
        rd = abs(d["phi4_raw"] - dr["phi4_raw"])
        if cd > max_clamped_diff:
            max_clamped_diff = cd
        if rd > max_raw_diff:
            max_raw_diff = rd
        if cd > 1e-12:
            clamped_asym_states += 1
        if rd > 1e-12:
            raw_asym_states += 1
    return {
        "a": orig_cell["a"],
        "v": orig_cell["v"],
        "rule": orig_cell["rule"],
        "eps": orig_cell["eps"],
        "states_tested": 16,
        "clamped_asym_states": clamped_asym_states,
        "max_clamped_diff": max_clamped_diff,
        "raw_asym_states": raw_asym_states,
        "max_raw_diff": max_raw_diff,
        "passed_clamped": clamped_asym_states == 0,
    }


def run_quick() -> None:
    t0 = time.perf_counter()
    sha = compute_pyphi_sha256()
    print(f"PYPHI_SHA256 {sha['file_count']} {sha['combined_sha256']}")

    # C1 null control
    c1 = evaluate_cell({"kind": "C1_null", "a": 0.0, "v": 0.0, "rule": "XOR", "eps": 0.5})
    c1_pass = c1["positive_states"] == 0 and c1["mean_phi4_clamped"] == 0.0
    print(f"C1_NULL: PASS={c1_pass} positive_states={c1['positive_states']} mean_phi4={c1['mean_phi4_clamped']:.6f}")

    # Key corners at eps = 0.05 across all 3 rules
    for rule in RULES:
        c_man = evaluate_cell({"kind": "quick", "a": 0.0, "v": 0.0, "rule": rule, "eps": 0.05})
        c_cap = evaluate_cell({"kind": "quick", "a": 1.0, "v": 0.0, "rule": rule, "eps": 0.05})
        c_vet = evaluate_cell({"kind": "quick", "a": 1.0, "v": 1.0, "rule": rule, "eps": 0.05})
        c_eps50 = evaluate_cell({"kind": "quick", "a": 1.0, "v": 1.0, "rule": rule, "eps": 0.50})
        print(
            f"CORNER {rule}: "
            f"manual_PC={c_man['unique_winner_counts'].get('PC', 0)}/16 "
            f"capture_AD={c_cap['unique_winner_counts'].get('AD', 0)}/16 "
            f"capture_P={c_cap['node_inclusion']['P']:.4f} "
            f"capture_C={c_cap['node_inclusion']['C']:.4f} "
            f"veto_P={c_vet['node_inclusion']['P']:.4f} "
            f"veto_C={c_vet['node_inclusion']['C']:.4f} "
            f"veto_4node={c_vet['unique_4node_rate']:.4f} "
            f"veto_phi4={c_vet['mean_phi4_clamped']:.6f} "
            f"eps50_pos={c_eps50['positive_states']}"
        )

    # C2 relabeling on (1.0, 1.0) XOR
    orig_xor = evaluate_cell({"kind": "quick", "a": 1.0, "v": 1.0, "rule": "XOR", "eps": 0.05})
    rev_xor = evaluate_cell({"kind": "quick", "a": 1.0, "v": 1.0, "rule": "XOR", "eps": 0.05, "perm": (3, 2, 1, 0)})
    c2_xor = evaluate_c2_pair(orig_xor, rev_xor)
    print(f"C2_RELABEL_XOR: PASS={c2_xor['passed_clamped']} max_clamped_diff={c2_xor['max_clamped_diff']:.2e}")

    # Quick PyPhi audit check: sbn2sbs->sbs2sbn + conditionally_independent + StateUnreachableError
    tpm = build_tpm_sbn(1.0, 0.0, "XOR", 0.05)
    cm_ex = minimal_cm(tpm)
    cm_rt = ExplicitTPM(convert.to_2dimensional(convert.sbs2sbn(convert.sbn2sbs(tpm)))).infer_cm()
    false_edges = int(np.sum((cm_rt == 1) & (cm_ex == 0)))
    unpickled_doubled = len(str(pickle.loads(pickle.dumps(exceptions.StateUnreachableError((0, 0, 0, 0)))))) > len(str(exceptions.StateUnreachableError((0, 0, 0, 0))))
    print(f"AUDIT_QUICK: sbn_rt_false_edges={false_edges} pickle_doubled={unpickled_doubled}")

    elapsed = time.perf_counter() - t0
    print(f"QUICK OK elapsed_s={elapsed:.2f}")


def run_full(jobs: int) -> None:
    t0 = time.perf_counter()
    out_dir = pathlib.Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    sha_before = compute_pyphi_sha256()

    tasks: list[dict[str, Any]] = []
    # 1. Main grid (75 cells)
    for rule in RULES:
        for a in GRID_A:
            for v in GRID_V:
                tasks.append({"kind": "main", "a": a, "v": v, "rule": rule, "eps": 0.05})
    # 2. Noise sweep (additional 24 cells where eps != 0.05)
    for rule in RULES:
        for a, v in NOISE_ANCHORS:
            for eps in NOISE_EPS:
                if abs(eps - 0.05) > 1e-9:
                    tasks.append({"kind": "noise", "a": a, "v": v, "rule": rule, "eps": eps})
    # 3. Deterministic corners eps = 0.0 (12 cells)
    for rule in RULES:
        for a, v in CORNERS:
            tasks.append({"kind": "det_corner", "a": a, "v": v, "rule": rule, "eps": 0.0})
    # 4. C1 decoupled null (1 cell)
    tasks.append({"kind": "C1_null", "a": 0.0, "v": 0.0, "rule": "NONE", "eps": 0.5})
    # 5. C2 relabeled anchor cells (6 cells)
    for rule in RULES:
        for a, v in NOISE_ANCHORS:
            tasks.append({"kind": "C2_relabel", "a": a, "v": v, "rule": rule, "eps": 0.05, "perm": (3, 2, 1, 0)})

    results: list[dict[str, Any]] = []
    if jobs <= 1:
        for tk in tasks:
            results.append(evaluate_cell(tk))
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            futs = [ex.submit(evaluate_cell, tk) for tk in tasks]
            for fut in as_completed(futs):
                results.append(fut.result())

    main_cells = [r for r in results if r["kind"] == "main"]
    noise_extra = [r for r in results if r["kind"] == "noise"]
    det_corners = [r for r in results if r["kind"] == "det_corner"]
    c1_cell = [r for r in results if r["kind"] == "C1_null"][0]
    c2_rev_cells = [r for r in results if r["kind"] == "C2_relabel"]

    main_by_key = {(r["rule"], r["a"], r["v"]): r for r in main_cells}
    noise_by_key = {(r["rule"], r["a"], r["v"], r["eps"]): r for r in noise_extra}
    for r in main_cells:
        if (r["a"], r["v"]) in NOISE_ANCHORS:
            noise_by_key[(r["rule"], r["a"], r["v"], r["eps"])] = r

    # Controls
    c1_pass = c1_cell["positive_states"] == 0 and c1_cell["mean_phi4_clamped"] == 0.0

    c2_pairs = []
    for rc in c2_rev_cells:
        orig = main_by_key[(rc["rule"], rc["a"], rc["v"])]
        c2_pairs.append(evaluate_c2_pair(orig, rc))
    c2_pass = all(p["passed_clamped"] for p in c2_pairs)

    c3_cells = [noise_by_key[(rule, a, v, 0.50)] for rule in RULES for a, v in NOISE_ANCHORS]
    c3_pass = all(c["positive_states"] == 0 and c["mean_phi4_clamped"] == 0.0 for c in c3_cells)

    # PyPhi 4.0 upstream audit
    audit = run_pyphi_audit(main_cells, c2_pairs)

    # Evaluate H1-H6
    # H1: (a=1.0, v=0.0, eps=0.05) -> {A, D} uniquely wins 16/16 across all 3 rules, P=C=0%, phi4=0
    h1_details = {}
    for rule in RULES:
        c = main_by_key[(rule, 1.0, 0.0)]
        h1_details[rule] = {
            "AD_unique_wins": c["unique_winner_counts"].get("AD", 0),
            "positive_states": c["positive_states"],
            "P_inc": c["node_inclusion"]["P"],
            "C_inc": c["node_inclusion"]["C"],
            "mean_phi4": c["mean_phi4_clamped"],
        }
    h1_supported = all(
        d["AD_unique_wins"] == 16 and d["P_inc"] == 0.0 and d["C_inc"] == 0.0 and d["mean_phi4"] == 0.0
        for d in h1_details.values()
    )

    # H2: (a=1.0, v=1.0, eps=0.05) -> P >= 0.5 and C >= 0.5 across all 3 rules
    h2_details = {}
    for rule in RULES:
        c = main_by_key[(rule, 1.0, 1.0)]
        h2_details[rule] = {
            "P_inc": c["node_inclusion"]["P"],
            "C_inc": c["node_inclusion"]["C"],
            "A_inc": c["node_inclusion"]["A"],
            "D_inc": c["node_inclusion"]["D"],
            "unique_4node_rate": c["unique_4node_rate"],
            "mean_phi4": c["mean_phi4_clamped"],
            "unique_winner_counts": c["unique_winner_counts"],
            "positive_states": c["positive_states"],
            "tied_states": c["tied_states"],
        }
    h2_supported = all(d["P_inc"] >= 0.5 and d["C_inc"] >= 0.5 for d in h2_details.values())

    # H3: at (a=1.0, v=1.0, eps=0.05), XOR unique 4-node == 1.0, AND < 1.0, MAJ < 1.0
    h3_supported = (
        abs(h2_details["XOR"]["unique_4node_rate"] - 1.0) < 1e-12
        and h2_details["AND"]["unique_4node_rate"] < 1.0
        and h2_details["MAJ"]["unique_4node_rate"] < 1.0
    )

    # H4: main-grid mean clamped phi4 orders XOR > AND > MAJ AND manual a=0.0 has 100% unique PC across all 15 cells
    rule_means = {
        rule: float(np.mean([main_by_key[(rule, a, v)]["mean_phi4_clamped"] for a in GRID_A for v in GRID_V]))
        for rule in RULES
    }
    manual_cells = [main_by_key[(rule, 0.0, v)] for rule in RULES for v in GRID_V]
    manual_pc_all = sum(
        1 for c in manual_cells
        if c["unique_winner_counts"].get("PC", 0) == 16 and c["node_inclusion"]["A"] == 0.0 and c["node_inclusion"]["D"] == 0.0
    )
    h4_supported = (rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"]) and (manual_pc_all == 15)

    # H5: monotonic noise decay on 6 curves (3 rules x 2 anchors) and 0.0 at eps=0.50
    noise_curves = {}
    h5_monotone_all = True
    for rule in RULES:
        for a, v in NOISE_ANCHORS:
            key = f"{rule}_a{a}_v{v}"
            vals = [noise_by_key[(rule, a, v, eps)]["mean_phi4_clamped"] for eps in NOISE_EPS]
            mono = all(vals[i] >= vals[i + 1] - 1e-12 for i in range(len(vals) - 1)) and (vals[-1] == 0.0)
            if not mono:
                h5_monotone_all = False
            noise_curves[key] = {"eps": list(NOISE_EPS), "mean_phi4": vals, "monotone_to_zero": mono}

    # H6: >= 6 reproduced PyPhi 4.0 upstream issues
    h6_supported = audit["reproduced_count"] >= 6

    sha_after = compute_pyphi_sha256()
    sha_unchanged = sha_before["combined_sha256"] == sha_after["combined_sha256"]

    elapsed = time.perf_counter() - t0
    summary = {
        "study_id": "algorithmic_air_traffic_flow_management_n4",
        "elapsed_s": round(elapsed, 2),
        "total_unique_cells": len(results),
        "total_sweep_sia_calls": sum(r["sia_calls"] for r in results),
        "pyphi_sha256_before": sha_before,
        "pyphi_sha256_after": sha_after,
        "pyphi_untouched_on_disk": sha_unchanged,
        "controls": {
            "C1_null": {"passed": c1_pass, "positive_states": c1_cell["positive_states"], "mean_phi4": c1_cell["mean_phi4_clamped"]},
            "C2_relabel": {"passed": c2_pass, "pairs": c2_pairs},
            "C3_eps50": {"passed": c3_pass, "cells_checked": len(c3_cells), "max_phi4": max(c["mean_phi4_clamped"] for c in c3_cells)},
        },
        "verdicts": {
            "H1": {"supported": h1_supported, "details": h1_details},
            "H2": {"supported": h2_supported, "details": h2_details},
            "H3": {"supported": h3_supported, "unique_4node_rates": {r: h2_details[r]["unique_4node_rate"] for r in RULES}},
            "H4": {"supported": h4_supported, "rule_mean_phi4": rule_means, "manual_pc_cells": manual_pc_all},
            "H5": {"supported": h5_monotone_all, "curves": noise_curves},
            "H6": {"supported": h6_supported, "reproduced_count": audit["reproduced_count"], "total_probes": audit["total_probes"]},
        },
        "det_corners": [
            {
                "rule": c["rule"], "a": c["a"], "v": c["v"], "eps": c["eps"],
                "mean_phi4_clamped": c["mean_phi4_clamped"],
                "unique_4node_rate": c["unique_4node_rate"],
                "unique_winner_counts": c["unique_winner_counts"],
                "node_inclusion": c["node_inclusion"],
            }
            for c in sorted(det_corners, key=lambda x: (x["rule"], x["a"], x["v"]))
        ],
    }

    with open(out_dir / "summary.json", "w") as f:
        json.dump(summary, f, indent=2)

    # Compact main_grid.json (without per-state verbose lists to keep repo size lean)
    compact_main = [
        {k: val for k, val in c.items() if k != "state_details"}
        for c in sorted(main_cells, key=lambda x: (x["rule"], x["a"], x["v"]))
    ]
    with open(out_dir / "main_grid.json", "w") as f:
        json.dump(compact_main, f, indent=2)

    with open(out_dir / "pyphi_audit.json", "w") as f:
        json.dump(audit, f, indent=2)

    print(f"DONE elapsed_s={elapsed:.2f} cells={len(results)} sia_calls={sum(r['sia_calls'] for r in results)}")
    print(f"PYPHI_UNTOUCHED={sha_unchanged} sha256={sha_after['combined_sha256']}")
    print(f"CONTROLS: C1={c1_pass} C2={c2_pass} C3={c3_pass}")
    print(f"VERDICTS: H1={h1_supported} H2={h2_supported} H3={h3_supported} H4={h4_supported} H5={h5_monotone_all} H6={h6_supported}")
    print(f"RULE_MEANS: XOR={rule_means['XOR']:.6f} AND={rule_means['AND']:.6f} MAJ={rule_means['MAJ']:.6f}")
    print(f"AUDIT: {audit['reproduced_count']}/{audit['total_probes']} reproduced")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=2, help="Max worker processes (cap 2)")
    ap.add_argument("--quick", action="store_true", help="Fast CI reproduction subset")
    args = ap.parse_args()
    if args.quick:
        run_quick()
    else:
        run_full(min(max(1, args.jobs), 2))


if __name__ == "__main__":
    main()
