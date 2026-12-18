"""Exact IIT-4.0 study of a 5-stage Principal-Manager-Orchestrator-Worker-Outcome
delegation chain (P -> M -> A1 -> A2 -> O) with bottom-up audit feedback (fb: O -> P)
and direct Principal-to-Worker bypass (bp: P <-> A2).

Usage:
    PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.delegated_proxy_chain_n5.study --quick --jobs 2
    PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.delegated_proxy_chain_n5.study --jobs 2
"""

from __future__ import annotations

import argparse
import hashlib
import inspect
import itertools
import json
import os
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import config, exceptions, new_big_phi, partition, tpm as tpm_mod

config.PROGRESS_BARS = False
config.PARALLEL = False

NODE_LABELS = ("P", "M", "A1", "A2", "O")
N_NODES = 5
RULES = ("AND", "XOR", "MAJ")
FB_GRID = (0.0, 0.5, 1.0)
BP_GRID = (0.0, 0.5, 1.0)
CORNERS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
NOISE_GRID = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
MAIN_EPS = 0.05
TIE_TOL = 1e-9

ALL_SUBSETS: tuple[tuple[int, ...], ...] = tuple(
    comb for k in range(2, N_NODES + 1) for comb in itertools.combinations(range(N_NODES), k)
)
# PyPhi uses little-endian state indexing: row idx -> state tuple (bit 0, bit 1, ..., bit 4)
ALL_STATES: tuple[tuple[int, ...], ...] = tuple(
    tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(1 << N_NODES)
)


def apply_rule(rule: str, *bits: int) -> float:
    k = len(bits)
    s = sum(bits)
    if rule == "AND":
        return 1.0 if s == k else 0.0
    if rule == "XOR":
        return float(s & 1)
    if rule == "MAJ":
        half = k / 2.0
        if s > half:
            return 1.0
        if s < half:
            return 0.0
        return 0.5
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm(fb: float, bp: float, rule: str, eps: float) -> np.ndarray:
    """Build (32, 5) state-by-node TPM in PyPhi little-endian state order."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    for idx, (p, m, a1, a2, o) in enumerate(ALL_STATES):
        q_p = (
            fb * (1.0 - bp) * apply_rule(rule, p, o)
            + (1.0 - fb) * bp * apply_rule(rule, p, a2)
            + fb * bp * apply_rule(rule, p, a2, o)
            + (1.0 - fb) * (1.0 - bp) * 0.5
        )
        q_m = apply_rule(rule, p, m)
        q_a1 = apply_rule(rule, m, a1)
        q_a2 = (1.0 - bp) * apply_rule(rule, a1, a2) + bp * apply_rule(rule, p, a2)
        q_o = apply_rule(rule, a2, o)

        qs = (q_p, q_m, q_a1, q_a2, q_o)
        for j, q in enumerate(qs):
            tpm[idx, j] = (1.0 - 2.0 * eps) * q + eps
    return tpm


def analytic_cm(fb: float, bp: float, eps: float) -> np.ndarray:
    """Exact analytic 5x5 connectivity matrix (cm[i, j] = 1 iff node i -> node j)."""
    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    if abs(eps - 0.5) <= 1e-12:
        return cm
    if fb > 0.0 or bp > 0.0:
        cm[0, 0] = 1
    if fb > 0.0:
        cm[4, 0] = 1
    if bp > 0.0:
        cm[3, 0] = 1
    cm[0, 1] = 1
    cm[1, 1] = 1
    cm[1, 2] = 1
    cm[2, 2] = 1
    if bp < 1.0:
        cm[2, 3] = 1
    if bp > 0.0:
        cm[0, 3] = 1
    cm[3, 3] = 1
    cm[3, 4] = 1
    cm[4, 4] = 1
    return cm


def permute_network(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new node i corresponds to old node perm[i]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = tuple((new_idx >> i) & 1 for i in range(n))
        old_state = [0] * n
        for new_i, old_i in enumerate(perm):
            old_state[old_i] = new_state[new_i]
        old_idx = sum(bit << i for i, bit in enumerate(old_state))
        for new_j, old_j in enumerate(perm):
            new_tpm[new_idx, new_j] = tpm[old_idx, old_j]
    idx_arr = np.array(perm, dtype=int)
    new_cm = cm[np.ix_(idx_arr, idx_arr)].copy()
    return new_tpm, new_cm


def subset_label(subset: tuple[int, ...]) -> str:
    return "{" + ",".join(NODE_LABELS[i] for i in subset) + "}"


def eval_single_network(spec: tuple[float, float, str, float, int]) -> dict[str, Any]:
    """Evaluate all 26 multi-node subsets x strided states for one (fb, bp, rule, eps, stride) network."""
    config.PROGRESS_BARS = False
    config.PARALLEL = False
    fb, bp, rule, eps, state_stride = spec
    t0 = time.perf_counter()

    tpm = build_tpm(fb, bp, rule, eps)
    cm = analytic_cm(fb, bp, eps)
    inferred_cm = tpm_mod.ExplicitTPM(tpm).infer_cm()
    cm_match = bool(np.array_equal(cm, inferred_cm))

    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    states = ALL_STATES[::state_stride]

    n_reachable = 0
    n_unreachable = 0
    n_sia_calls = 0
    n_negative_raw = 0
    min_raw_phi = float("inf")
    min_raw_info: dict[str, Any] | None = None
    max_clamped_phi = 0.0

    phi5_list: list[float] = []
    win_phi_list: list[float] = []
    win_subset_counts: dict[str, int] = {}
    unique_win_counts: dict[str, int] = {}
    node_inclusion_hits = [0.0] * N_NODES
    n_positive_states = 0
    n_tied_states = 0

    for state in states:
        state_vals: list[tuple[tuple[int, ...], float]] = []
        state_unreachable = False
        for subset in ALL_SUBSETS:
            try:
                sub = pyphi.Subsystem(net, state, subset)
            except exceptions.StateUnreachableError:
                n_unreachable += 1
                state_unreachable = True
                break
            sia_res = new_big_phi.sia(sub)
            n_sia_calls += 1
            raw_phi = float(sia_res.phi)
            if raw_phi < -1e-12:
                n_negative_raw += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
                    min_raw_info = {
                        "state": list(state),
                        "subset": subset_label(subset),
                        "raw_phi": raw_phi,
                    }
            clamped = max(0.0, raw_phi)
            if clamped > max_clamped_phi:
                max_clamped_phi = clamped
            state_vals.append((subset, clamped))

        if state_unreachable:
            continue
        n_reachable += 1

        phi5 = state_vals[-1][1]
        phi5_list.append(phi5)

        best_phi = max(v for _, v in state_vals)
        win_phi_list.append(best_phi)
        if best_phi <= TIE_TOL:
            win_subset_counts["NONE"] = win_subset_counts.get("NONE", 0) + 1
            continue

        n_positive_states += 1
        winners = [s for s, v in state_vals if abs(v - best_phi) <= TIE_TOL]
        if len(winners) == 1:
            lbl = subset_label(winners[0])
            win_subset_counts[lbl] = win_subset_counts.get(lbl, 0) + 1
            unique_win_counts[lbl] = unique_win_counts.get(lbl, 0) + 1
            for node_i in winners[0]:
                node_inclusion_hits[node_i] += 1.0
        else:
            n_tied_states += 1
            tie_lbl = "TIE(" + "|".join(subset_label(w) for w in winners) + ")"
            win_subset_counts[tie_lbl] = win_subset_counts.get(tie_lbl, 0) + 1
            for w in winners:
                for node_i in w:
                    node_inclusion_hits[node_i] += 1.0 / len(winners)

    elapsed = time.perf_counter() - t0
    denom_pos = n_positive_states if n_positive_states > 0 else 1
    node_inclusion_pct = {
        NODE_LABELS[i]: round(100.0 * node_inclusion_hits[i] / denom_pos, 4)
        if n_positive_states > 0
        else 0.0
        for i in range(N_NODES)
    }

    full_lbl = subset_label((0, 1, 2, 3, 4))
    pa2o_lbl = subset_label((0, 3, 4))
    pa2_lbl = subset_label((0, 3))

    return {
        "fb": fb,
        "bp": bp,
        "rule": rule,
        "eps": eps,
        "state_stride": state_stride,
        "cm_match": cm_match,
        "n_reachable": n_reachable,
        "n_unreachable": n_unreachable,
        "n_sia_calls": n_sia_calls,
        "n_negative_raw": n_negative_raw,
        "min_raw_phi": min_raw_phi if min_raw_phi < float("inf") else 0.0,
        "min_raw_info": min_raw_info,
        "max_clamped_phi": max_clamped_phi,
        "mean_phi5": float(np.mean(phi5_list)) if phi5_list else 0.0,
        "max_phi5": float(np.max(phi5_list)) if phi5_list else 0.0,
        "mean_win_phi": float(np.mean(win_phi_list)) if win_phi_list else 0.0,
        "n_positive_states": n_positive_states,
        "n_tied_states": n_tied_states,
        "unique_5node_wins": unique_win_counts.get(full_lbl, 0),
        "unique_pa2o_wins": unique_win_counts.get(pa2o_lbl, 0),
        "unique_pa2_wins": unique_win_counts.get(pa2_lbl, 0),
        "win_subset_counts": win_subset_counts,
        "unique_win_counts": unique_win_counts,
        "node_inclusion_pct": node_inclusion_pct,
        "elapsed_s": round(elapsed, 3),
    }


def eval_c2_network(task: tuple[float, float, str, tuple[tuple[int, ...], ...]]) -> list[dict[str, Any]]:
    """Evaluate C2 node-relabeling invariance for one (fb, bp, rule) across multiple permutations,
    computing the original network once to save 33% compute."""
    config.PROGRESS_BARS = False
    config.PARALLEL = False
    fb, bp, rule, perms = task
    tpm = build_tpm(fb, bp, rule, MAIN_EPS)
    cm = analytic_cm(fb, bp, MAIN_EPS)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    # Evaluate original once
    orig_vals: dict[tuple[tuple[int, ...], tuple[int, ...]], float] = {}
    for state in ALL_STATES:
        for subset in ALL_SUBSETS:
            orig_vals[(state, subset)] = float(new_big_phi.sia(pyphi.Subsystem(net, state, subset)).phi)

    out: list[dict[str, Any]] = []
    for perm in perms:
        p_tpm, p_cm = permute_network(tpm, cm, perm)
        p_labels = tuple(NODE_LABELS[i] for i in perm)
        p_net = pyphi.Network(p_tpm, cm=p_cm, node_labels=p_labels)

        inv_perm = [0] * N_NODES
        for new_i, old_i in enumerate(perm):
            inv_perm[old_i] = new_i

        total = 0
        raw_asym = 0
        clamped_asym = 0
        max_raw_diff = 0.0
        max_clamped_diff = 0.0
        worst_raw: dict[str, Any] | None = None
        worst_clamped: dict[str, Any] | None = None

        for state in ALL_STATES:
            p_state = tuple(state[old_i] for old_i in perm)
            for subset in ALL_SUBSETS:
                p_subset = tuple(sorted(inv_perm[old_i] for old_i in subset))
                r1 = orig_vals[(state, subset)]
                r2 = float(new_big_phi.sia(pyphi.Subsystem(p_net, p_state, p_subset)).phi)
                total += 1
                rdiff = abs(r1 - r2)
                if rdiff > 1e-6:
                    raw_asym += 1
                    if rdiff > max_raw_diff:
                        max_raw_diff = rdiff
                        worst_raw = {
                            "state": list(state),
                            "subset": subset_label(subset),
                            "orig_raw": r1,
                            "perm_raw": r2,
                            "diff": rdiff,
                        }
                c1, c2 = max(0.0, r1), max(0.0, r2)
                cdiff = abs(c1 - c2)
                if cdiff > 1e-6:
                    clamped_asym += 1
                    if cdiff > max_clamped_diff:
                        max_clamped_diff = cdiff
                        worst_clamped = {
                            "state": list(state),
                            "subset": subset_label(subset),
                            "orig_clamped": c1,
                            "perm_clamped": c2,
                            "diff": cdiff,
                        }

        out.append({
            "fb": fb,
            "bp": bp,
            "rule": rule,
            "perm": list(perm),
            "total_comparisons": total,
            "raw_asymmetries": raw_asym,
            "max_raw_diff": max_raw_diff,
            "worst_raw": worst_raw,
            "clamped_asymmetries": clamped_asym,
            "max_clamped_diff": max_clamped_diff,
            "worst_clamped": worst_clamped,
        })
    return out


def hash_pyphi_files() -> dict[str, str]:
    pyphi_root = Path(pyphi.__file__).resolve().parent
    digests: dict[str, str] = {}
    for p in sorted(pyphi_root.rglob("*.py")):
        rel = str(p.relative_to(pyphi_root.parent))
        digests[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return digests


def run_pyphi_audit(
    network_results: list[dict[str, Any]],
    c2_results: list[dict[str, Any]],
) -> dict[str, Any]:
    """Run targeted n = 5 PyPhi 4.0 upstream defect probes and aggregate live telemetry."""
    defects: list[dict[str, Any]] = []

    # 1. Negative raw sia.phi
    total_sia = sum(r["n_sia_calls"] for r in network_results)
    total_neg = sum(r["n_negative_raw"] for r in network_results)
    min_raw = min((r["min_raw_phi"] for r in network_results), default=0.0)
    worst_net = min(network_results, key=lambda r: r["min_raw_phi"])
    defects.append({
        "id": "PYPHI-DPC-01",
        "title": "Negative raw sia.phi values returned by new_big_phi.sia()",
        "file_line": "pyphi/new_big_phi/__init__.py:297-413",
        "reproduced": total_neg > 0,
        "evidence": {
            "total_sia_calls": total_sia,
            "negative_raw_count": total_neg,
            "negative_raw_pct": round(100.0 * total_neg / max(1, total_sia), 4),
            "min_raw_phi": min_raw,
            "worst_case": {
                "fb": worst_net["fb"],
                "bp": worst_net["bp"],
                "rule": worst_net["rule"],
                "eps": worst_net["eps"],
                "detail": worst_net["min_raw_info"],
            },
        },
    })

    # 2. C2 node-relabeling asymmetry
    c2_total = sum(r["total_comparisons"] for r in c2_results)
    c2_raw_asym = sum(r["raw_asymmetries"] for r in c2_results)
    c2_clamped_asym = sum(r["clamped_asymmetries"] for r in c2_results)
    c2_max_raw = max((r["max_raw_diff"] for r in c2_results), default=0.0)
    c2_max_clamped = max((r["max_clamped_diff"] for r in c2_results), default=0.0)
    defects.append({
        "id": "PYPHI-DPC-02",
        "title": "Node-relabeling asymmetry in sia.phi under permutation",
        "file_line": "pyphi/subsystem.py:977-1056; pyphi/new_big_phi/__init__.py:369-409",
        "reproduced": (c2_raw_asym > 0) or (c2_clamped_asym > 0),
        "evidence": {
            "total_comparisons": c2_total,
            "raw_asymmetries": c2_raw_asym,
            "max_raw_diff": c2_max_raw,
            "clamped_asymmetries": c2_clamped_asym,
            "max_clamped_diff": c2_max_clamped,
        },
    })

    # 3. Network(tpm, cm=None) slowdown and raw Phi drift vs explicit CM
    tpm_loop = build_tpm(1.0, 0.0, "XOR", MAIN_EPS)
    cm_loop = analytic_cm(1.0, 0.0, MAIN_EPS)
    net_explicit = pyphi.Network(tpm_loop, cm=cm_loop, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_loop, cm=None, node_labels=NODE_LABELS)
    probe_states = ALL_STATES[:8]
    t0 = time.perf_counter()
    vals_exp = [float(new_big_phi.sia(pyphi.Subsystem(net_explicit, s, (0, 1, 2, 3, 4))).phi) for s in probe_states]
    t_exp = time.perf_counter() - t0
    t0 = time.perf_counter()
    vals_none = [float(new_big_phi.sia(pyphi.Subsystem(net_none, s, (0, 1, 2, 3, 4))).phi) for s in probe_states]
    t_none = time.perf_counter() - t0
    cm_none_drift = max(abs(a - b) for a, b in zip(vals_exp, vals_none))
    cm_none_slowdown = t_none / max(t_exp, 1e-9)
    defects.append({
        "id": "PYPHI-DPC-03",
        "title": "Network(tpm, cm=None) defaults to fully-connected CM causing severe slowdown and raw Phi drift",
        "file_line": "pyphi/network.py:58-75",
        "reproduced": (cm_none_slowdown > 2.0) or (cm_none_drift > 1e-6),
        "evidence": {
            "network": "(fb=1.0, bp=0.0, XOR, eps=0.05)",
            "explicit_cm_edges": int(cm_loop.sum()),
            "none_cm_edges": int(net_none.cm.sum()),
            "t_explicit_s": round(t_exp, 4),
            "t_cm_none_s": round(t_none, 4),
            "slowdown_factor": round(cm_none_slowdown, 2),
            "max_abs_raw_phi_drift": cm_none_drift,
        },
    })

    # 4. infer_cm() 1e-9 ghost-edge sensitivity
    rng = np.random.default_rng(20261218)
    ghost_tpm = np.clip(tpm_loop + rng.uniform(-1e-9, 1e-9, size=tpm_loop.shape), 0.0, 1.0)
    ghost_cm = tpm_mod.ExplicitTPM(ghost_tpm).infer_cm()
    net_ghost = pyphi.Network(ghost_tpm, cm=ghost_cm, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    vals_ghost = [float(new_big_phi.sia(pyphi.Subsystem(net_ghost, s, (0, 1, 2, 3, 4))).phi) for s in probe_states]
    t_ghost = time.perf_counter() - t0
    ghost_drift = max(abs(a - b) for a, b in zip(vals_exp, vals_ghost))
    ghost_slowdown = t_ghost / max(t_exp, 1e-9)
    defects.append({
        "id": "PYPHI-DPC-04",
        "title": "ExplicitTPM.infer_cm() uses exact equality so 1e-9 floating-point noise inflates CM to all-ones",
        "file_line": "pyphi/tpm.py:478-488",
        "reproduced": int(ghost_cm.sum()) > int(cm_loop.sum()),
        "evidence": {
            "true_edges": int(cm_loop.sum()),
            "ghost_inferred_edges": int(ghost_cm.sum()),
            "t_explicit_s": round(t_exp, 4),
            "t_ghost_s": round(t_ghost, 4),
            "slowdown_factor": round(ghost_slowdown, 2),
            "max_abs_raw_phi_drift": ghost_drift,
        },
    })

    # 5. _cut_matrices(5, symmetric=True) emits asymmetric matrices
    mats = list(partition._cut_matrices(5, symmetric=True))
    n_asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    defects.append({
        "id": "PYPHI-DPC-05",
        "title": "partition._cut_matrices(5, symmetric=True) emits asymmetric cut matrices",
        "file_line": "pyphi/partition.py:721-745",
        "reproduced": n_asym_mats > 0,
        "evidence": {
            "n": 5,
            "total_matrices": len(mats),
            "asymmetric_count": n_asym_mats,
            "asymmetric_pct": round(100.0 * n_asym_mats / max(1, len(mats)), 2),
        },
    })

    # 6. ExplicitTPM.conditionally_independent() 2D broadcast ValueError
    ci_error: str | None = None
    try:
        tpm_mod.ExplicitTPM(tpm_loop).conditionally_independent()
    except Exception as exc:
        ci_error = f"{type(exc).__name__}: {exc}"
    defects.append({
        "id": "PYPHI-DPC-06",
        "title": "ExplicitTPM.conditionally_independent() crashes with broadcast ValueError on valid 2D (32,5) TPM",
        "file_line": "pyphi/tpm.py:329-347",
        "reproduced": ci_error is not None,
        "evidence": {"error": ci_error},
    })

    # 7. maximal_complex() returns NullPhiStructure instead of NullSystemIrreducibilityAnalysis on zero-Phi open-chain network
    tpm_open = build_tpm(0.0, 0.0, "XOR", MAIN_EPS)
    cm_open = analytic_cm(0.0, 0.0, MAIN_EPS)
    net_open = pyphi.Network(tpm_open, cm=cm_open, node_labels=NODE_LABELS)
    mc_open = new_big_phi.maximal_complex(net_open, (0, 0, 0, 0, 0))
    mc_cls = type(mc_open)
    mc_file = inspect.getsourcefile(mc_cls) or ""
    mc_rel = mc_file.split("site-packages/")[-1]
    _, mc_line = inspect.getsourcelines(mc_cls)
    missing_attrs: dict[str, str] = {}
    for attr in ("phi", "subsystem"):
        try:
            getattr(mc_open, attr)
        except Exception as exc:
            missing_attrs[attr] = f"{type(exc).__name__}: {exc}"
    defects.append({
        "id": "PYPHI-DPC-07",
        "title": "maximal_complex() returns NullPhiStructure instead of NullSystemIrreducibilityAnalysis on zero-Phi network (AttributeError on .phi/.subsystem)",
        "file_line": f"pyphi/new_big_phi/__init__.py:578-582; {mc_rel}:{mc_line}",
        "reproduced": len(missing_attrs) > 0,
        "evidence": {
            "returned_type": mc_cls.__name__,
            "missing_attributes": missing_attrs,
        },
    })

    # 8. StateUnreachableError live count at eps=0.0 + pickle message doubling
    total_unreachable = sum(r["n_unreachable"] for r in network_results)
    err_orig = exceptions.StateUnreachableError((0, 0, 0, 0, 0))
    err_rt = pickle.loads(pickle.dumps(err_orig))
    msg_doubled = str(err_rt) != str(err_orig) and (str(err_orig) in str(err_rt))
    defects.append({
        "id": "PYPHI-DPC-08",
        "title": "StateUnreachableError doubles its message string on pickle round-trip (plus live eps=0.0 occurrences)",
        "file_line": "pyphi/exceptions.py:13-19",
        "reproduced": msg_doubled,
        "evidence": {
            "live_eps0_unreachable_states": total_unreachable,
            "orig_str": str(err_orig),
            "unpickled_str": str(err_rt),
            "message_doubled": msg_doubled,
        },
    })

    # 9. maximal_complex() relabeling flips
    rev_perm = (4, 3, 2, 1, 0)
    mc_flips = 0
    mc_total = 0
    mc_example: dict[str, Any] | None = None
    for fb, bp, rule in ((1.0, 0.0, "MAJ"), (1.0, 1.0, "MAJ"), (1.0, 0.0, "AND"), (1.0, 0.0, "XOR")):
        t_m = build_tpm(fb, bp, rule, MAIN_EPS)
        c_m = analytic_cm(fb, bp, MAIN_EPS)
        pt_m, pc_m = permute_network(t_m, c_m, rev_perm)
        n1 = pyphi.Network(t_m, cm=c_m, node_labels=NODE_LABELS)
        n2 = pyphi.Network(pt_m, cm=pc_m, node_labels=tuple(NODE_LABELS[i] for i in rev_perm))
        for st in ALL_STATES[:8]:
            p_st = tuple(st[i] for i in rev_perm)
            mc1 = new_big_phi.maximal_complex(n1, st)
            mc2 = new_big_phi.maximal_complex(n2, p_st)
            sub1 = getattr(mc1, "subsystem", None)
            sub2 = getattr(mc2, "subsystem", None)
            s1 = tuple(sorted(sub1.node_indices)) if sub1 is not None else ()
            s2_mapped = tuple(sorted(rev_perm[i] for i in sub2.node_indices)) if sub2 is not None else ()
            mc_total += 1
            if s1 != s2_mapped:
                mc_flips += 1
                if mc_example is None:
                    mc_example = {
                        "network": f"({fb},{bp},{rule})",
                        "state": list(st),
                        "orig_complex": subset_label(s1) if s1 else "NONE",
                        "perm_complex_mapped": subset_label(s2_mapped) if s2_mapped else "NONE",
                    }
    defects.append({
        "id": "PYPHI-DPC-09",
        "title": "new_big_phi.maximal_complex() changes winning complex under reverse node relabeling",
        "file_line": "pyphi/new_big_phi/__init__.py:578-582",
        "reproduced": mc_flips > 0,
        "evidence": {
            "states_tested": mc_total,
            "relabeling_flips": mc_flips,
            "example": mc_example,
        },
    })

    # 10. backward_tpm raises StateUnreachableError even when VALIDATE_SUBSYSTEM_STATES = False
    tpm_det = build_tpm(1.0, 0.0, "AND", 0.0)
    cm_det = analytic_cm(1.0, 0.0, 0.0)
    net_det = pyphi.Network(tpm_det, cm=cm_det, node_labels=NODE_LABELS)
    btpm_err: str | None = None
    unreach_state: tuple[int, ...] | None = None
    for st in ALL_STATES:
        try:
            pyphi.Subsystem(net_det, st, (0, 1, 2, 3, 4))
        except exceptions.StateUnreachableError:
            unreach_state = st
            break
    if unreach_state is not None:
        old_val = config.VALIDATE_SUBSYSTEM_STATES
        try:
            config.VALIDATE_SUBSYSTEM_STATES = False
            try:
                sub_unv = pyphi.Subsystem(net_det, unreach_state, (0, 1, 2, 3, 4))
                _ = new_big_phi.sia(sub_unv)
            except exceptions.StateUnreachableError as exc:
                btpm_err = f"{type(exc).__name__}: {exc}"
        finally:
            config.VALIDATE_SUBSYSTEM_STATES = old_val
    defects.append({
        "id": "PYPHI-DPC-10",
        "title": "backward_tpm() raises StateUnreachableError even when config.VALIDATE_SUBSYSTEM_STATES = False",
        "file_line": "pyphi/subsystem.py:113; pyphi/tpm.py:675-709 (line 699)",
        "reproduced": btpm_err is not None,
        "evidence": {
            "unreachable_state": list(unreach_state) if unreach_state else None,
            "error_with_validation_disabled": btpm_err,
        },
    })

    reproduced_count = sum(1 for d in defects if d["reproduced"])
    return {
        "pyphi_commit": "b78d0e342",
        "total_probes": len(defects),
        "reproduced_count": reproduced_count,
        "defects": defects,
    }


def evaluate_hypotheses(
    results_by_key: dict[tuple[float, float, str, float], dict[str, Any]],
    c2_results: list[dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    h1_max = max(results_by_key[(0.0, 0.0, r, MAIN_EPS)]["max_clamped_phi"] for r in RULES)
    h1_pass = h1_max <= 1e-12

    loop_xor = results_by_key[(1.0, 0.0, "XOR", MAIN_EPS)]
    loop_and = results_by_key[(1.0, 0.0, "AND", MAIN_EPS)]
    loop_maj = results_by_key[(1.0, 0.0, "MAJ", MAIN_EPS)]
    xor_5pct = 100.0 * loop_xor["unique_5node_wins"] / max(1, loop_xor["n_reachable"])
    and_5pct = 100.0 * loop_and["unique_5node_wins"] / max(1, loop_and["n_reachable"])
    maj_5pct = 100.0 * loop_maj["unique_5node_wins"] / max(1, loop_maj["n_reachable"])
    h2_pass = (
        (loop_xor["mean_phi5"] > 0.05)
        and (xor_5pct >= 50.0)
        and (and_5pct < 50.0)
        and (maj_5pct < 50.0)
    )

    max_m_bp1 = max(results_by_key[(fb, 1.0, r, MAIN_EPS)]["node_inclusion_pct"]["M"] for fb in FB_GRID for r in RULES)
    max_a1_bp1 = max(results_by_key[(fb, 1.0, r, MAIN_EPS)]["node_inclusion_pct"]["A1"] for fb in FB_GRID for r in RULES)
    bp_xor_fb1 = results_by_key[(1.0, 1.0, "XOR", MAIN_EPS)]
    pa2o_xor_pct = 100.0 * bp_xor_fb1["unique_pa2o_wins"] / max(1, bp_xor_fb1["n_reachable"])
    h3_pass = (max_m_bp1 == 0.0) and (max_a1_bp1 == 0.0) and (pa2o_xor_pct >= 50.0)

    grand_phi5 = {
        r: float(np.mean([results_by_key[(fb, bp, r, MAIN_EPS)]["mean_phi5"] for fb in FB_GRID for bp in BP_GRID]))
        for r in RULES
    }
    grand_win = {
        r: float(np.mean([results_by_key[(fb, bp, r, MAIN_EPS)]["mean_win_phi"] for fb in FB_GRID for bp in BP_GRID]))
        for r in RULES
    }
    h4_pass = (
        grand_phi5["XOR"] > grand_phi5["AND"] > grand_phi5["MAJ"]
        and grand_win["XOR"] > grand_win["AND"] > grand_win["MAJ"]
    )

    monotonic_full = 0
    monotonic_pos = 0
    non_monotonic_curves: list[dict[str, Any]] = []
    for fb, bp in CORNERS:
        if (fb, bp) == (0.0, 0.0):
            continue
        for r in RULES:
            seq = [results_by_key[(fb, bp, r, e)]["mean_win_phi"] for e in NOISE_GRID]
            is_mono_all = all(seq[i] + 1e-9 >= seq[i + 1] for i in range(len(seq) - 1)) and seq[-1] <= 1e-12
            is_mono_pos = all(seq[i] + 1e-9 >= seq[i + 1] for i in range(1, len(seq) - 1)) and seq[-1] <= 1e-12
            if is_mono_all:
                monotonic_full += 1
            else:
                non_monotonic_curves.append({
                    "fb": fb,
                    "bp": bp,
                    "rule": r,
                    "values": [round(v, 6) for v in seq],
                })
            if is_mono_pos:
                monotonic_pos += 1
    h5_pass = monotonic_full == 9

    h6_pass = audit["reproduced_count"] >= 6

    c1_open_max = max(results_by_key[(0.0, 0.0, r, e)]["max_clamped_phi"] for r in RULES for e in NOISE_GRID)
    c1_noise_max = max(results_by_key[(fb, bp, r, 0.50)]["max_clamped_phi"] for fb, bp in CORNERS for r in RULES)
    c1_pass = (c1_open_max <= 1e-12) and (c1_noise_max <= 1e-12)

    c2_clamped_asym = sum(r["clamped_asymmetries"] for r in c2_results)
    c2_raw_asym = sum(r["raw_asymmetries"] for r in c2_results)
    c2_total = sum(r["total_comparisons"] for r in c2_results)

    c3_cm_matches = sum(1 for r in results_by_key.values() if r["cm_match"])

    return {
        "H1": {"supported": h1_pass, "max_phi_open_chain": h1_max},
        "H2": {
            "supported": h2_pass,
            "xor_mean_phi5": loop_xor["mean_phi5"],
            "xor_5node_win_pct": round(xor_5pct, 2),
            "and_mean_phi5": loop_and["mean_phi5"],
            "and_5node_win_pct": round(and_5pct, 2),
            "maj_mean_phi5": loop_maj["mean_phi5"],
            "maj_5node_win_pct": round(maj_5pct, 2),
        },
        "H3": {
            "supported": h3_pass,
            "max_M_inclusion_pct_at_bp1": max_m_bp1,
            "max_A1_inclusion_pct_at_bp1": max_a1_bp1,
            "pa2o_unique_win_pct_at_1_1_XOR": round(pa2o_xor_pct, 2),
        },
        "H4": {
            "supported": h4_pass,
            "grand_mean_phi5": {k: round(v, 6) for k, v in grand_phi5.items()},
            "grand_mean_win_phi": {k: round(v, 6) for k, v in grand_win.items()},
        },
        "H5": {
            "supported": h5_pass,
            "monotonic_0_to_050": monotonic_full,
            "monotonic_001_to_050": monotonic_pos,
            "total_active_curves": 9,
            "non_monotonic_curves": non_monotonic_curves,
        },
        "H6": {
            "supported": h6_pass,
            "reproduced_count": audit["reproduced_count"],
            "total_probes": audit["total_probes"],
        },
        "controls": {
            "C1_pass": c1_pass,
            "C1_open_chain_max_phi": c1_open_max,
            "C1_eps050_max_phi": c1_noise_max,
            "C2_total_comparisons": c2_total,
            "C2_clamped_asymmetries": c2_clamped_asym,
            "C2_raw_asymmetries": c2_raw_asym,
            "C3_cm_matches": c3_cm_matches,
            "C3_total_networks": len(results_by_key),
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Delegated proxy chain n=5 exact IIT-4.0 study")
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification subset (<30 s)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes")
    args = parser.parse_args()

    t_start = time.perf_counter()
    before_hashes = hash_pyphi_files()

    if args.quick:
        # 5 representative networks on 8 strided states (all 26 subsets) -> finishes in ~10s
        specs = [
            (0.0, 0.0, "XOR", MAIN_EPS, 4),
            (1.0, 0.0, "XOR", MAIN_EPS, 4),
            (0.0, 1.0, "XOR", MAIN_EPS, 4),
            (1.0, 1.0, "XOR", MAIN_EPS, 4),
            (1.0, 0.0, "XOR", 0.50, 4),
        ]
        with ProcessPoolExecutor(max_workers=args.jobs) as pool:
            res_list = list(pool.map(eval_single_network, specs))
        by_key = {(r["fb"], r["bp"], r["rule"], r["eps"]): r for r in res_list}
        after_hashes = hash_pyphi_files()
        immut_ok = before_hashes == after_hashes
        cm_ok = all(r["cm_match"] for r in res_list)
        c1_ok = (
            by_key[(0.0, 0.0, "XOR", MAIN_EPS)]["max_clamped_phi"] <= 1e-12
            and by_key[(1.0, 0.0, "XOR", 0.50)]["max_clamped_phi"] <= 1e-12
        )
        r_loop = by_key[(1.0, 0.0, "XOR", MAIN_EPS)]
        r_bp0 = by_key[(0.0, 1.0, "XOR", MAIN_EPS)]
        r_bp1 = by_key[(1.0, 1.0, "XOR", MAIN_EPS)]
        elapsed = time.perf_counter() - t_start
        print(f"C1 open-chain & eps=0.50 null max_phi == 0.0: {'PASS' if c1_ok else 'FAIL'}")
        print(f"C3 analytic CM exact match ({sum(r['cm_match'] for r in res_list)}/{len(res_list)}) & PyPhi immutability ({len(before_hashes)} files): {'PASS' if (cm_ok and immut_ok) else 'FAIL'}")
        print(
            f"loop (1.0,0.0,XOR,0.05) [stride 4]: mean_phi5={r_loop['mean_phi5']:.6f}, "
            f"mean_win_phi={r_loop['mean_win_phi']:.6f}, unique_5node={r_loop['unique_5node_wins']}/{r_loop['n_reachable']}"
        )
        print(
            f"bypass (0.0,1.0,XOR,0.05) [stride 4]: mean_win_phi={r_bp0['mean_win_phi']:.6f}, "
            f"unique_PA2={r_bp0['unique_pa2_wins']}/{r_bp0['n_reachable']}, M_incl={r_bp0['node_inclusion_pct']['M']:.2f}%, A1_incl={r_bp0['node_inclusion_pct']['A1']:.2f}%"
        )
        print(
            f"bypass+audit (1.0,1.0,XOR,0.05) [stride 4]: mean_win_phi={r_bp1['mean_win_phi']:.6f}, "
            f"unique_PA2O={r_bp1['unique_pa2o_wins']}/{r_bp1['n_reachable']}, M_incl={r_bp1['node_inclusion_pct']['M']:.2f}%, A1_incl={r_bp1['node_inclusion_pct']['A1']:.2f}%"
        )
        print(f"QUICK RUN COMPLETE in {elapsed:.2f}s")
        if not (c1_ok and cm_ok and immut_ok):
            sys.exit(1)
        return

    # Full run: 87 unique n=5 networks, ALL 32 states x 26 subsets (stride = 1)
    spec_set: list[tuple[float, float, str, float, int]] = []
    seen = set()
    for fb in FB_GRID:
        for bp in BP_GRID:
            for rule in RULES:
                key = (fb, bp, rule, MAIN_EPS)
                if key not in seen:
                    seen.add(key)
                    spec_set.append((fb, bp, rule, MAIN_EPS, 1))
    for fb, bp in CORNERS:
        for rule in RULES:
            for eps in NOISE_GRID:
                key = (fb, bp, rule, eps)
                if key not in seen:
                    seen.add(key)
                    spec_set.append((fb, bp, rule, eps, 1))

    assert len(spec_set) == 87, f"Expected 87 unique networks, got {len(spec_set)}"

    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        net_results = list(pool.map(eval_single_network, spec_set))

    results_by_key = {(r["fb"], r["bp"], r["rule"], r["eps"]): r for r in net_results}

    # C2 permutation checks: 3 active corners x 3 rules x 2 permutations = 18 pairs (14,976 comparisons)
    c2_tasks = [
        (fb, bp, rule, ((4, 3, 2, 1, 0), (1, 2, 3, 4, 0)))
        for fb, bp in ((1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
        for rule in RULES
    ]
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        c2_nested = list(pool.map(eval_c2_network, c2_tasks))
    c2_results = [item for sub in c2_nested for item in sub]

    audit = run_pyphi_audit(net_results, c2_results)

    after_hashes = hash_pyphi_files()
    pyphi_immutable = before_hashes == after_hashes
    verdicts = evaluate_hypotheses(results_by_key, c2_results, audit)
    verdicts["controls"]["C3_pyphi_files_checked"] = len(before_hashes)
    verdicts["controls"]["C3_pyphi_immutable"] = pyphi_immutable

    elapsed = time.perf_counter() - t_start

    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    summary = {
        "study": "delegated_proxy_chain_n5",
        "title": "Multi-Hop Principal-Manager-Orchestrator-Worker-Outcome Delegation Chain (n = 5)",
        "n_nodes": N_NODES,
        "node_labels": list(NODE_LABELS),
        "n_networks": len(net_results),
        "total_sia_calls_sweep": sum(r["n_sia_calls"] for r in net_results),
        "total_sia_calls_c2": sum(r["total_comparisons"] for r in c2_results) + len(c2_tasks) * len(ALL_STATES) * len(ALL_SUBSETS),
        "elapsed_s": round(elapsed, 2),
        "verdicts": verdicts,
        "c2_results": c2_results,
        "networks": net_results,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"FULL RUN COMPLETE: {len(net_results)} networks, {summary['total_sia_calls_sweep']} sweep sia() calls in {elapsed:.2f}s")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {hk}: {'SUPPORTED' if verdicts[hk]['supported'] else 'REFUTED'} -> {verdicts[hk]}")
    print(f"  Controls: {verdicts['controls']}")
    print(f"  PyPhi audit: {audit['reproduced_count']}/{audit['total_probes']} defects reproduced")


if __name__ == "__main__":
    main()
