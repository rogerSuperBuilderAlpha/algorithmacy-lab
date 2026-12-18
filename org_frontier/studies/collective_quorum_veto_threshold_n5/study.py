#!/usr/bin/env python3
"""Exact IIT 4.0 study: Collective k-of-3 Human Quorum Veto vs. Algorithmic Proposer (n = 5).

Nodes: (H1, H2, H3, A, O) = indices (0, 1, 2, 3, 4).
Quorum rules:
  - k1_OR      : Q(H1, H2, H3) = 1 if (H1 + H2 + H3) >= 1 else 0
  - k2_MAJ     : Q(H1, H2, H3) = 1 if (H1 + H2 + H3) >= 2 else 0
  - k3_AND     : Q(H1, H2, H3) = 1 if (H1 + H2 + H3) == 3 else 0
  - PARITY_XOR : Q(H1, H2, H3) = (H1 + H2 + H3) % 2

Noiseless update:
  p_H1 = p_H2 = p_H3 = p_A = O
  p_O  = a * A + (1 - a) * Q(H1, H2, H3)
Noisy update (symmetric bit-flip noise eps in [0, 0.5]):
  P(X_i^{t+1} = 1 | s^t) = (1 - 2 * eps) * p_i(s^t) + eps
"""

from __future__ import annotations

import argparse
import hashlib
import inspect
import json
import os
import pathlib
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import convert, exceptions, new_big_phi, partition, tpm as pyphi_tpm

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H1", "H2", "H3", "A", "O")
REV_NODE_LABELS = ("O", "A", "H3", "H2", "H1")
QUORUMS = ("k1_OR", "k2_MAJ", "k3_AND", "PARITY_XOR")
AUTHORITIES = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_AUTHORITIES = (0.0, 0.50, 1.0)
NOISE_GRID = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
MAIN_EPS = 0.05
TIE_TOL = 1e-9

ALL_MULTI_SUBSETS: tuple[tuple[int, ...], ...] = tuple(
    tuple(i for i in range(5) if (mask >> i) & 1)
    for mask in range(1, 32)
    if bin(mask).count("1") >= 2
)


def pyphi_site_sha256() -> tuple[int, str]:
    p = pathlib.Path(pyphi.__file__).parent
    files = sorted(p.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(p)).encode())
        h.update(f.read_bytes())
    return len(files), h.hexdigest()


def pyphi_source_loc(obj: Any) -> str:
    try:
        _, line = inspect.getsourcelines(obj)
        src_file = inspect.getsourcefile(obj) or ""
        rel = src_file.split("site-packages/")[-1]
        return f"{rel}:{line}"
    except Exception as exc:
        return f"unknown ({exc!r})"


def quorum_fn(quorum: str, h1: int, h2: int, h3: int) -> int:
    total = h1 + h2 + h3
    if quorum == "k1_OR":
        return 1 if total >= 1 else 0
    if quorum == "k2_MAJ":
        return 1 if total >= 2 else 0
    if quorum == "k3_AND":
        return 1 if total == 3 else 0
    if quorum == "PARITY_XOR":
        return total % 2
    raise ValueError(f"Unknown quorum rule: {quorum}")


def build_tpm_and_cm(
    quorum: str, a: float, eps: float, reversed_nodes: bool = False
) -> tuple[np.ndarray, np.ndarray]:
    mat = np.zeros((32, 5), dtype=float)
    for idx in range(32):
        st = convert.le_index2state(idx, 5)
        if reversed_nodes:
            # Order is (O, A, H3, H2, H1)
            ot, at, h3, h2, h1 = st
        else:
            h1, h2, h3, at, ot = st
        q = quorum_fn(quorum, h1, h2, h3)
        p_o = a * float(at) + (1.0 - a) * float(q)
        if reversed_nodes:
            p_vec = (p_o, float(ot), float(ot), float(ot), float(ot))
        else:
            p_vec = (float(ot), float(ot), float(ot), float(ot), p_o)
        mat[idx] = [(1.0 - 2.0 * eps) * pi + eps for pi in p_vec]

    cm = np.zeros((5, 5), dtype=int)
    if eps < 0.5:
        if reversed_nodes:
            # O=0, A=1, H3=2, H2=3, H1=4
            for j in (1, 2, 3, 4):
                cm[0, j] = 1
            if a > 0.0:
                cm[1, 0] = 1
            if a < 1.0:
                for j in (2, 3, 4):
                    cm[j, 0] = 1
        else:
            # H1=0, H2=1, H3=2, A=3, O=4
            for j in (0, 1, 2, 3):
                cm[4, j] = 1
            if a > 0.0:
                cm[3, 4] = 1
            if a < 1.0:
                for j in (0, 1, 2):
                    cm[j, 4] = 1
    return mat, cm


def subset_key(nodes: tuple[int, ...], labels: tuple[str, ...] = NODE_LABELS) -> str:
    return ",".join(labels[i] for i in nodes)


def evaluate_network_worker(task: dict[str, Any]) -> dict[str, Any]:
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    quorum: str = task["quorum"]
    a: float = float(task["a"])
    eps: float = float(task["eps"])
    reversed_nodes: bool = bool(task.get("reversed_nodes", False))
    state_indices: list[int] = list(task.get("state_indices", range(32)))
    store_per_call: bool = bool(task.get("store_per_call", False))

    labels = REV_NODE_LABELS if reversed_nodes else NODE_LABELS
    mat, cm = build_tpm_and_cm(quorum, a, eps, reversed_nodes=reversed_nodes)
    net = pyphi.Network(mat, cm=cm, node_labels=labels)

    t0 = time.perf_counter()
    total_calls = 0
    neg_calls = 0
    min_raw_phi = float("inf")
    min_raw_witness: dict[str, Any] | None = None
    unreachable_calls = 0
    unreachable_states = 0

    reachable_states = 0
    positive_phi_states = 0
    unique_ao_wins = 0
    unique_5node_wins = 0
    unique_4human_wins = 0

    phi5_vals: list[float] = []
    phi4_human_vals: list[float] = []
    phi_ao_vals: list[float] = []
    win_phi_vals: list[float] = []

    node_inc_sum = {lbl: 0.0 for lbl in labels}
    any_human_inc_sum = 0.0
    winner_counts: dict[str, int] = {}

    per_call: dict[str, dict[str, float]] = {}

    # Canonical subsets in current node indexing
    ao_set = frozenset((0, 1)) if reversed_nodes else frozenset((3, 4))
    full_set = frozenset((0, 1, 2, 3, 4))
    human4_set = frozenset((0, 2, 3, 4)) if reversed_nodes else frozenset((0, 1, 2, 4))
    human_indices = frozenset((2, 3, 4)) if reversed_nodes else frozenset((0, 1, 2))

    for s_idx in state_indices:
        state = convert.le_index2state(s_idx, 5)
        state_phi: dict[tuple[int, ...], float] = {}
        state_unreachable = False
        for sub_nodes in ALL_MULTI_SUBSETS:
            try:
                sub = pyphi.Subsystem(net, state, sub_nodes)
            except exceptions.StateUnreachableError:
                unreachable_calls += 1
                state_unreachable = True
                continue
            res = new_big_phi.sia(sub)
            raw_phi = float(res.phi)
            clamped_phi = max(0.0, raw_phi)
            total_calls += 1
            if raw_phi < 0.0:
                neg_calls += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
                    min_raw_witness = {
                        "quorum": quorum,
                        "a": a,
                        "eps": eps,
                        "reversed_nodes": reversed_nodes,
                        "state": list(state),
                        "subset": subset_key(sub_nodes, labels),
                        "raw_phi": raw_phi,
                    }
            state_phi[sub_nodes] = clamped_phi
            if store_per_call:
                canon_state = tuple(reversed(state)) if reversed_nodes else state
                canon_sub = tuple(sorted((4 - i) if reversed_nodes else i for i in sub_nodes))
                key = f"{''.join(str(b) for b in canon_state)}|{','.join(str(i) for i in canon_sub)}"
                per_call[key] = {"raw": raw_phi, "clamped": clamped_phi}

        if state_unreachable and not state_phi:
            unreachable_states += 1
            continue

        reachable_states += 1
        phi5_vals.append(state_phi.get(tuple(sorted(full_set)), 0.0))
        phi4_human_vals.append(state_phi.get(tuple(sorted(human4_set)), 0.0))
        phi_ao_vals.append(state_phi.get(tuple(sorted(ao_set)), 0.0))

        max_phi = max(state_phi.values()) if state_phi else 0.0
        win_phi_vals.append(max_phi)
        if max_phi > TIE_TOL:
            positive_phi_states += 1
            winners = [
                sub_nodes
                for sub_nodes, val in state_phi.items()
                if abs(val - max_phi) <= TIE_TOL
            ]
            m = len(winners)
            for w in winners:
                w_key = subset_key(w, labels)
                winner_counts[w_key] = winner_counts.get(w_key, 0) + 1
                for idx_i in w:
                    node_inc_sum[labels[idx_i]] += 1.0 / m
                if any(idx_i in human_indices for idx_i in w):
                    any_human_inc_sum += 1.0 / m
            if m == 1:
                w0 = frozenset(winners[0])
                if w0 == ao_set:
                    unique_ao_wins += 1
                elif w0 == full_set:
                    unique_5node_wins += 1
                elif w0 == human4_set:
                    unique_4human_wins += 1

    dt = time.perf_counter() - t0
    denom = float(positive_phi_states) if positive_phi_states > 0 else 1.0
    node_inc = {
        lbl: (node_inc_sum[lbl] / denom if positive_phi_states > 0 else 0.0)
        for lbl in NODE_LABELS
    }
    mean_human_inc = (node_inc["H1"] + node_inc["H2"] + node_inc["H3"]) / 3.0
    any_human_inc = any_human_inc_sum / denom if positive_phi_states > 0 else 0.0

    # C1 per-network check
    c1_ok = bool(
        mat.shape == (32, 5)
        and np.all(mat >= 0.0)
        and np.all(mat <= 1.0)
        and (eps != 0.5 or (np.allclose(mat, 0.5) and all(v == 0.0 for v in win_phi_vals)))
        and (a != 0.0 or reversed_nodes or int(cm[3, :].sum()) == 0)
        and (a != 1.0 or reversed_nodes or int(cm[0:3, :].sum()) == 0)
    )

    out: dict[str, Any] = {
        "quorum": quorum,
        "a": a,
        "eps": eps,
        "reversed_nodes": reversed_nodes,
        "elapsed_s": round(dt, 4),
        "total_calls": total_calls,
        "neg_calls": neg_calls,
        "min_raw_phi": min_raw_phi if min_raw_phi < float("inf") else 0.0,
        "min_raw_witness": min_raw_witness,
        "unreachable_calls": unreachable_calls,
        "unreachable_states": unreachable_states,
        "reachable_states": reachable_states,
        "positive_phi_states": positive_phi_states,
        "unique_ao_wins": unique_ao_wins,
        "unique_5node_wins": unique_5node_wins,
        "unique_4human_wins": unique_4human_wins,
        "mean_phi5": float(np.mean(phi5_vals)) if phi5_vals else 0.0,
        "mean_phi4_human": float(np.mean(phi4_human_vals)) if phi4_human_vals else 0.0,
        "mean_phi_ao": float(np.mean(phi_ao_vals)) if phi_ao_vals else 0.0,
        "mean_win_phi": float(np.mean(win_phi_vals)) if win_phi_vals else 0.0,
        "node_inclusion": node_inc,
        "mean_human_inclusion": mean_human_inc,
        "any_human_inclusion": any_human_inc,
        "winner_counts": winner_counts,
        "c1_ok": c1_ok,
    }
    if store_per_call:
        out["per_call"] = per_call
    return out


def _raise_unreachable_in_worker(_: int) -> None:
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    mat, cm = build_tpm_and_cm("PARITY_XOR", 0.50, 0.0)
    net = pyphi.Network(mat, cm=cm, node_labels=NODE_LABELS)
    # State (1, 0, 0, 0, 0) is unreachable at eps=0 since H1=H2=H3=A=O(t-1)
    pyphi.Subsystem(net, (1, 0, 0, 0, 0), (0, 1, 2, 3, 4))


def run_pyphi_upstream_audit(
    sweep_results: list[dict[str, Any]],
    c2_audit: dict[str, Any],
    c3_audit: dict[str, Any],
    quick: bool = False,
) -> dict[str, Any]:
    """Run targeted n = 5 PyPhi 4.0 upstream software-engineering probes."""
    defects: dict[str, Any] = {}

    # D1: Negative raw sia.phi across sweep
    total_calls = sum(r["total_calls"] for r in sweep_results)
    neg_calls = sum(r["neg_calls"] for r in sweep_results)
    worst_neg = None
    for r in sweep_results:
        w = r.get("min_raw_witness")
        if w is not None and (worst_neg is None or w["raw_phi"] < worst_neg["raw_phi"]):
            worst_neg = w
    defects["D1_negative_raw_sia_phi"] = {
        "reproduced": neg_calls > 0,
        "file_line": pyphi_source_loc(new_big_phi.sia),
        "neg_calls": neg_calls,
        "total_calls": total_calls,
        "fraction": round(neg_calls / max(1, total_calls), 6),
        "min_raw_phi": worst_neg["raw_phi"] if worst_neg else 0.0,
        "witness": worst_neg,
    }

    # D2: C2 Node-relabeling asymmetry
    defects["D2_c2_relabeling_asymmetry"] = {
        "reproduced": c2_audit["raw_asymmetries"] > 0 or c2_audit["clamped_asymmetries"] > 0,
        "file_line": pyphi_source_loc(new_big_phi.sia),
        **c2_audit,
    }

    # D3: C3 De Morgan duality check
    defects["D3_c3_demorgan_duality"] = {
        "reproduced": c3_audit["raw_violations"] > 0 or c3_audit["clamped_violations"] > 0,
        "file_line": pyphi_source_loc(new_big_phi.sia),
        **c3_audit,
    }

    # D4: ExplicitTPM.infer_cm() round-trip mutations across 20 main-grid networks
    infer_mutated = 0
    false_edges_added = 0
    false_edges_dropped = 0
    infer_witness = None
    for q in QUORUMS:
        for a in AUTHORITIES:
            mat, cm = build_tpm_and_cm(q, a, MAIN_EPS)
            inferred = pyphi_tpm.ExplicitTPM(mat).infer_cm()
            if not np.array_equal(inferred, cm):
                infer_mutated += 1
                added = int(np.sum((inferred == 1) & (cm == 0)))
                dropped = int(np.sum((inferred == 0) & (cm == 1)))
                false_edges_added += added
                false_edges_dropped += dropped
                if infer_witness is None:
                    infer_witness = {
                        "quorum": q,
                        "a": a,
                        "eps": MAIN_EPS,
                        "true_edges": int(cm.sum()),
                        "inferred_edges": int(inferred.sum()),
                        "added": added,
                        "dropped": dropped,
                    }
    defects["D4_infer_cm_round_trip_mutation"] = {
        "reproduced": infer_mutated > 0,
        "file_line": pyphi_source_loc(pyphi_tpm.ExplicitTPM.infer_cm),
        "mutated_networks": infer_mutated,
        "tested_networks": len(QUORUMS) * len(AUTHORITIES),
        "false_edges_added": false_edges_added,
        "false_edges_dropped": false_edges_dropped,
        "witness": infer_witness,
    }

    # D5: Network(tpm, cm=None) slowdown & Phi drift vs explicit sparse CM
    mat_d5, cm_d5 = build_tpm_and_cm("PARITY_XOR", 0.0, MAIN_EPS)
    net_sparse = pyphi.Network(mat_d5, cm=cm_d5, node_labels=NODE_LABELS)
    net_none = pyphi.Network(mat_d5, cm=None, node_labels=NODE_LABELS)
    probe_states = [(0, 0, 0, 0, 0), (1, 0, 1, 0, 1)] if quick else [
        (0, 0, 0, 0, 0), (1, 0, 0, 0, 1), (1, 1, 0, 1, 0), (1, 1, 1, 1, 1)
    ]
    t0 = time.perf_counter()
    phi_sparse = [
        float(new_big_phi.sia(pyphi.Subsystem(net_sparse, st, (0, 1, 2, 3, 4))).phi)
        for st in probe_states
    ]
    t_sparse = time.perf_counter() - t0
    t0 = time.perf_counter()
    phi_none = [
        float(new_big_phi.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3, 4))).phi)
        for st in probe_states
    ]
    t_none = time.perf_counter() - t0
    max_drift = max(abs(a_v - b_v) for a_v, b_v in zip(phi_sparse, phi_none))
    slowdown = t_none / max(t_sparse, 1e-9)
    defects["D5_cm_none_slowdown_and_drift"] = {
        "reproduced": slowdown > 1.5 or max_drift > 1e-9,
        "file_line": pyphi_source_loc(pyphi.Network.__init__),
        "t_sparse_s": round(t_sparse, 4),
        "t_none_s": round(t_none, 4),
        "slowdown_x": round(slowdown, 3),
        "max_abs_phi_drift": max_drift,
        "sparse_edges": int(cm_d5.sum()),
        "none_cm_edges": int(net_none.cm.sum()),
    }

    # D6: 1e-9 ghost edge in TPM
    mat_d6, cm_d6 = build_tpm_and_cm("k2_MAJ", 1.0, MAIN_EPS)
    mat_ghost = mat_d6.copy()
    # Perturb O column by +1e-9 when H1=1
    for idx in range(32):
        h1, _, _, _, _ = convert.le_index2state(idx, 5)
        if h1 == 1:
            mat_ghost[idx, 4] = min(1.0, mat_ghost[idx, 4] + 1e-9)
    cm_ghost_inf = pyphi_tpm.ExplicitTPM(mat_ghost).infer_cm()
    cm_clean_inf = pyphi_tpm.ExplicitTPM(mat_d6).infer_cm()
    net_clean_g = pyphi.Network(mat_d6, cm=cm_d6, node_labels=NODE_LABELS)
    net_ghost_g = pyphi.Network(mat_ghost, cm=cm_ghost_inf, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    _ = new_big_phi.sia(pyphi.Subsystem(net_clean_g, (1, 0, 0, 1, 1), (0, 3, 4)))
    t_clean_g = time.perf_counter() - t0
    t0 = time.perf_counter()
    _ = new_big_phi.sia(pyphi.Subsystem(net_ghost_g, (1, 0, 0, 1, 1), (0, 3, 4)))
    t_ghost_g = time.perf_counter() - t0
    ghost_added = int(cm_ghost_inf.sum() - cm_d6.sum())
    defects["D6_1e9_ghost_edge"] = {
        "reproduced": ghost_added > 0,
        "file_line": pyphi_source_loc(pyphi_tpm.ExplicitTPM.infer_cm),
        "true_edges": int(cm_d6.sum()),
        "clean_inferred_edges": int(cm_clean_inf.sum()),
        "ghost_inferred_edges": int(cm_ghost_inf.sum()),
        "ghost_false_edges": ghost_added,
        "t_clean_s": round(t_clean_g, 5),
        "t_ghost_s": round(t_ghost_g, 5),
        "slowdown_x": round(t_ghost_g / max(t_clean_g, 1e-9), 3),
    }

    # D7: maximal_complex() singletons, NullPhiStructure AttributeError, and relabeling flips
    mc_tested = 0
    mc_singletons = 0
    mc_null_attr_errors = 0
    mc_relabel_flips = 0
    mc_states = [(1, 0, 1, 0, 1)] if quick else [
        (0, 0, 0, 0, 0), (1, 0, 0, 0, 1), (1, 1, 0, 1, 0), (0, 1, 1, 0, 1),
        (1, 0, 1, 1, 0), (1, 1, 1, 1, 1),
    ]
    for q in ("k2_MAJ",) if quick else QUORUMS:
        m_fwd, c_fwd = build_tpm_and_cm(q, 0.50, MAIN_EPS, reversed_nodes=False)
        m_rev, c_rev = build_tpm_and_cm(q, 0.50, MAIN_EPS, reversed_nodes=True)
        n_fwd = pyphi.Network(m_fwd, cm=c_fwd, node_labels=NODE_LABELS)
        n_rev = pyphi.Network(m_rev, cm=c_rev, node_labels=REV_NODE_LABELS)
        for st in mc_states:
            mc_tested += 1
            mc_f = new_big_phi.maximal_complex(n_fwd, st)
            mc_r = new_big_phi.maximal_complex(n_rev, tuple(reversed(st)))
            # Check NullPhiStructure AttributeError on .phi
            for mc_obj in (mc_f, mc_r):
                if isinstance(mc_obj, new_big_phi.NullPhiStructure):
                    try:
                        _ = mc_obj.phi
                    except AttributeError:
                        mc_null_attr_errors += 1
            # Extract node sets
            nodes_f = (
                tuple(sorted(NODE_LABELS[i] for i in mc_f.node_indices))
                if hasattr(mc_f, "node_indices") and mc_f.node_indices is not None
                else ()
            )
            nodes_r = (
                tuple(sorted(REV_NODE_LABELS[i] for i in mc_r.node_indices))
                if hasattr(mc_r, "node_indices") and mc_r.node_indices is not None
                else ()
            )
            if len(nodes_f) == 1:
                mc_singletons += 1
            if nodes_f != nodes_r:
                mc_relabel_flips += 1
    defects["D7_maximal_complex_anomalies"] = {
        "reproduced": (mc_singletons > 0 or mc_null_attr_errors > 0 or mc_relabel_flips > 0),
        "file_line": f"{pyphi_source_loc(new_big_phi.maximal_complex)} / {pyphi_source_loc(new_big_phi.NullPhiStructure)}",
        "tested_pairs": mc_tested,
        "singletons": mc_singletons,
        "null_phi_structure_attr_errors": mc_null_attr_errors,
        "relabeling_flips": mc_relabel_flips,
    }

    # D8: ExplicitTPM.conditionally_independent() check (crashes on 2D state-by-node TPM at pyphi/tpm.py:341)
    mat_d8, _ = build_tpm_and_cm("PARITY_XOR", 0.50, MAIN_EPS)
    etpm_sbn = pyphi_tpm.ExplicitTPM(mat_d8)
    ci_sbn_err = None
    ci_sbn = None
    try:
        ci_sbn = bool(etpm_sbn.conditionally_independent())
    except Exception as exc:
        ci_sbn_err = f"{type(exc).__name__}: {exc}"
    sbs = convert.state_by_node2state_by_state(mat_d8)
    ci_sbs_err = None
    ci_sbs = None
    try:
        ci_sbs = bool(pyphi_tpm.ExplicitTPM(sbs).conditionally_independent())
    except Exception as exc:
        ci_sbs_err = f"{type(exc).__name__}: {exc}"
    defects["D8_conditionally_independent"] = {
        "reproduced": (ci_sbn_err is not None) or (ci_sbs_err is not None) or (ci_sbn is False) or (ci_sbs is False),
        "file_line": f"{pyphi_source_loc(pyphi_tpm.ExplicitTPM.conditionally_independent)} (crash at pyphi/tpm.py:341)",
        "sbn_conditionally_independent": ci_sbn,
        "sbn_error": ci_sbn_err,
        "sbs_conditionally_independent": ci_sbs,
        "sbs_error": ci_sbs_err,
    }

    # D9: StateUnreachableError live count + pickle doubling across ProcessPoolExecutor
    live_unreachable = sum(r["unreachable_calls"] for r in sweep_results)
    err_orig_msg = ""
    err_unpickled_msg = ""
    err_pool_msg = ""
    pickle_doubled = False
    try:
        _raise_unreachable_in_worker(0)
    except exceptions.StateUnreachableError as exc:
        err_orig_msg = str(exc)
        try:
            unpickled = pickle.loads(pickle.dumps(exc))
            err_unpickled_msg = str(unpickled)
            pickle_doubled = len(err_unpickled_msg) > len(err_orig_msg)
        except Exception as p_exc:
            err_unpickled_msg = f"unpickle_error: {p_exc!r}"
            pickle_doubled = True
    try:
        with ProcessPoolExecutor(max_workers=1) as pool:
            pool.submit(_raise_unreachable_in_worker, 0).result()
    except Exception as pool_exc:
        err_pool_msg = str(pool_exc)
        if len(err_pool_msg) > len(err_orig_msg):
            pickle_doubled = True
    defects["D9_state_unreachable_pickle_doubling"] = {
        "reproduced": pickle_doubled or live_unreachable > 0,
        "file_line": pyphi_source_loc(exceptions.StateUnreachableError),
        "live_unreachable_calls": live_unreachable,
        "pickle_doubled": pickle_doubled,
        "orig_msg_len": len(err_orig_msg),
        "unpickled_msg_len": len(err_unpickled_msg),
        "pool_msg_len": len(err_pool_msg),
    }

    # D10: _cut_matrices(5, symmetric=True) asymmetry
    cm5 = list(partition._cut_matrices(5, symmetric=True))
    asym5 = sum(1 for m in cm5 if not np.array_equal(m, m.T))
    defects["D10_cut_matrices_n5_symmetric_asymmetry"] = {
        "reproduced": asym5 > 0,
        "file_line": pyphi_source_loc(partition._cut_matrices),
        "n": 5,
        "total_matrices": len(cm5),
        "asymmetric_matrices": asym5,
        "fraction_asymmetric": round(asym5 / max(1, len(cm5)), 6),
    }

    reproduced_count = sum(1 for d in defects.values() if d.get("reproduced"))
    return {
        "reproduced_count": reproduced_count,
        "total_probes": len(defects),
        "defects": defects,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Collective k-of-3 Human Quorum Veto vs. Algorithmic Proposer (n=5)"
    )
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (<= 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification mode (< 30s)")
    parser.add_argument("--no-write", action="store_true", help="Do not overwrite results/*.json")
    args = parser.parse_args()

    jobs = max(1, min(args.jobs, 2))
    t_start = time.perf_counter()

    n_pyphi_before, sha_before = pyphi_site_sha256()

    if args.quick:
        # Fast CI smoke mode (< 30s): all 4 quorums at a=0.0, a=1.0 (eps=0.05),
        # eps=0.50 boundary, plus a=0.50 on 4 representative states (fwd + rev for C2)
        tasks: list[dict[str, Any]] = []
        for q in QUORUMS:
            tasks.append({"tag": "main", "quorum": q, "a": 0.0, "eps": MAIN_EPS, "state_indices": [0, 7, 15, 24, 31], "store_per_call": (q in ("k1_OR", "k3_AND"))})
            tasks.append({"tag": "main", "quorum": q, "a": 1.0, "eps": MAIN_EPS})
            tasks.append({"tag": "noise", "quorum": q, "a": 0.50, "eps": 0.50})
            tasks.append({"tag": "c2_fwd", "quorum": q, "a": 0.50, "eps": MAIN_EPS, "state_indices": [0, 21], "store_per_call": True})
            tasks.append({"tag": "c2_rev", "quorum": q, "a": 0.50, "eps": MAIN_EPS, "reversed_nodes": True, "state_indices": [0, 21], "store_per_call": True})
    else:
        tasks = []
        # 20 main-grid cells (eps = 0.05)
        for q in QUORUMS:
            for a in AUTHORITIES:
                need_calls = (a == 0.50) or (q in ("k1_OR", "k3_AND"))
                tasks.append({
                    "tag": "main",
                    "quorum": q,
                    "a": a,
                    "eps": MAIN_EPS,
                    "store_per_call": need_calls,
                })
        # 60 additional noise-sweep cells (4 quorums x 3 authority levels x 5 non-0.05 eps)
        for q in QUORUMS:
            for a in NOISE_AUTHORITIES:
                for eps in NOISE_GRID:
                    if abs(eps - MAIN_EPS) < 1e-12:
                        continue
                    tasks.append({
                        "tag": "noise",
                        "quorum": q,
                        "a": a,
                        "eps": eps,
                    })
        # 4 C2 reversed-node networks (a = 0.50, eps = 0.05)
        for q in QUORUMS:
            tasks.append({
                "tag": "c2_rev",
                "quorum": q,
                "a": 0.50,
                "eps": MAIN_EPS,
                "reversed_nodes": True,
                "store_per_call": True,
            })

    results_by_idx: list[dict[str, Any] | None] = [None] * len(tasks)
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        fut_to_idx = {
            pool.submit(evaluate_network_worker, task): i
            for i, task in enumerate(tasks)
        }
        for fut in as_completed(fut_to_idx):
            idx = fut_to_idx[fut]
            res = fut.result()
            res["tag"] = tasks[idx]["tag"]
            results_by_idx[idx] = res

    all_results: list[dict[str, Any]] = [r for r in results_by_idx if r is not None]

    # Separate groups
    main_map: dict[tuple[str, float], dict[str, Any]] = {}
    noise_map: dict[tuple[str, float, float], dict[str, Any]] = {}
    c2_fwd_map: dict[str, dict[str, Any]] = {}
    c2_rev_map: dict[str, dict[str, Any]] = {}

    for r in all_results:
        tag = r["tag"]
        if tag == "main":
            main_map[(r["quorum"], r["a"])] = r
            if r["a"] in NOISE_AUTHORITIES:
                noise_map[(r["quorum"], r["a"], r["eps"])] = r
            if abs(r["a"] - 0.50) < 1e-12:
                c2_fwd_map[r["quorum"]] = r
        elif tag == "noise":
            noise_map[(r["quorum"], r["a"], r["eps"])] = r
        elif tag == "c2_fwd":
            c2_fwd_map[r["quorum"]] = r
        elif tag == "c2_rev":
            c2_rev_map[r["quorum"]] = r

    # C1: TPM, CM, and pure-noise boundary check
    c1_pass = all(r["c1_ok"] for r in all_results)

    # C2: Node-relabeling invariance audit
    c2_paired = 0
    c2_raw_asym = 0
    c2_clamped_asym = 0
    c2_max_raw_diff = 0.0
    c2_max_clamped_diff = 0.0
    for q in QUORUMS:
        fwd = c2_fwd_map[q]["per_call"]
        rev = c2_rev_map[q]["per_call"]
        for k, v_f in fwd.items():
            if k not in rev:
                continue
            v_r = rev[k]
            c2_paired += 1
            dr = abs(v_f["raw"] - v_r["raw"])
            dc = abs(v_f["clamped"] - v_r["clamped"])
            if dr > 1e-9:
                c2_raw_asym += 1
                c2_max_raw_diff = max(c2_max_raw_diff, dr)
            if dc > 1e-9:
                c2_clamped_asym += 1
                c2_max_clamped_diff = max(c2_max_clamped_diff, dc)
    c2_audit = {
        "paired_calls": c2_paired,
        "raw_asymmetries": c2_raw_asym,
        "max_raw_diff": c2_max_raw_diff,
        "clamped_asymmetries": c2_clamped_asym,
        "max_clamped_diff": c2_max_clamped_diff,
    }
    c2_pass = (c2_clamped_asym == 0)

    # C3: Exact De Morgan duality (k1_OR at state s vs k3_AND at 1-s)
    c3_a_vals = [0.0] if args.quick else list(AUTHORITIES)
    c3_max_tpm_diff = 0.0
    c3_paired = 0
    c3_raw_viol = 0
    c3_clamped_viol = 0
    c3_max_raw_diff = 0.0
    c3_max_clamped_diff = 0.0
    for a in c3_a_vals:
        m_or, _ = build_tpm_and_cm("k1_OR", a, MAIN_EPS)
        m_and, _ = build_tpm_and_cm("k3_AND", a, MAIN_EPS)
        for idx in range(32):
            flip_idx = 31 - idx
            diff = float(np.max(np.abs(m_or[idx] - (1.0 - m_and[flip_idx]))))
            c3_max_tpm_diff = max(c3_max_tpm_diff, diff)
        r_or = main_map[("k1_OR", a)]["per_call"]
        r_and = main_map[("k3_AND", a)]["per_call"]
        for k, v_or in r_or.items():
            st_str, sub_str = k.split("|")
            flip_st = "".join("1" if ch == "0" else "0" for ch in st_str)
            flip_k = f"{flip_st}|{sub_str}"
            if flip_k not in r_and:
                continue
            v_and = r_and[flip_k]
            c3_paired += 1
            dr = abs(v_or["raw"] - v_and["raw"])
            dc = abs(v_or["clamped"] - v_and["clamped"])
            if dr > 1e-9:
                c3_raw_viol += 1
                c3_max_raw_diff = max(c3_max_raw_diff, dr)
            if dc > 1e-9:
                c3_clamped_viol += 1
                c3_max_clamped_diff = max(c3_max_clamped_diff, dc)
    c3_audit = {
        "max_tpm_diff": c3_max_tpm_diff,
        "paired_calls": c3_paired,
        "raw_violations": c3_raw_viol,
        "max_raw_diff": c3_max_raw_diff,
        "clamped_violations": c3_clamped_viol,
        "max_clamped_diff": c3_max_clamped_diff,
    }
    c3_pass = (c3_max_tpm_diff <= 1e-15 and c3_clamped_viol == 0)

    # PyPhi 4.0 upstream audit
    pyphi_audit = run_pyphi_upstream_audit(all_results, c2_audit, c3_audit, quick=args.quick)

    n_pyphi_after, sha_after = pyphi_site_sha256()
    sha_unchanged = (n_pyphi_before == n_pyphi_after and sha_before == sha_after)

    if args.quick:
        dt_total = time.perf_counter() - t_start
        h1_quick = all(
            main_map[(q, 1.0)]["unique_ao_wins"] == 32
            and main_map[(q, 1.0)]["mean_human_inclusion"] == 0.0
            for q in QUORUMS
        )
        print(f"C1 TPM/CM/noise boundary check: {'PASS' if c1_pass else 'FAIL'}")
        print(
            f"C2 node-relabeling audit ({c2_paired} paired calls): "
            f"clamped_asym={c2_clamped_asym}, raw_asym={c2_raw_asym} ({'PASS' if c2_pass else 'ASYMMETRY_DETECTED'})"
        )
        print(
            f"C3 De Morgan duality (max |dTPM|={c3_max_tpm_diff:.2e}, {c3_paired} paired calls): "
            f"clamped_viol={c3_clamped_viol}, raw_viol={c3_raw_viol} ({'PASS' if c3_pass else 'FAIL'})"
        )
        print(f"H1 quick (a=1.0, eps=0.05): {{A,O}} wins 32/32 across all 4 quorums = {h1_quick}")
        print(
            f"PyPhi 4.0 audit: {pyphi_audit['reproduced_count']}/{pyphi_audit['total_probes']} probes reproduced; "
            f"site-packages/pyphi SHA-256 unchanged ({n_pyphi_after} files) = {sha_unchanged}"
        )
        print(f"QUICK OK in {dt_total:.2f}s")
        return 0 if (c1_pass and c3_pass and h1_quick and sha_unchanged) else 1

    # Full run: score H1-H6
    # H1: a = 1.0, eps = 0.05 -> {A, O} wins 32/32, human inclusion = 0.0, mean_phi5 = 0.0
    h1_supported = all(
        main_map[(q, 1.0)]["unique_ao_wins"] == 32
        and main_map[(q, 1.0)]["mean_human_inclusion"] == 0.0
        and main_map[(q, 1.0)]["mean_phi5"] == 0.0
        for q in QUORUMS
    )

    # H2: Quorum ordering of mean clamped Phi_5 across main grid AND at a = 0.50
    main_phi5_by_q = {
        q: float(np.mean([main_map[(q, a)]["mean_phi5"] for a in AUTHORITIES]))
        for q in QUORUMS
    }
    mid_phi5_by_q = {q: main_map[(q, 0.50)]["mean_phi5"] for q in QUORUMS}
    h2_main_order = (
        main_phi5_by_q["PARITY_XOR"] > main_phi5_by_q["k2_MAJ"]
        and main_phi5_by_q["k2_MAJ"] > max(main_phi5_by_q["k1_OR"], main_phi5_by_q["k3_AND"])
    )
    h2_mid_order = (
        mid_phi5_by_q["PARITY_XOR"] > mid_phi5_by_q["k2_MAJ"]
        and mid_phi5_by_q["k2_MAJ"] > max(mid_phi5_by_q["k1_OR"], mid_phi5_by_q["k3_AND"])
    )
    h2_supported = bool(h2_main_order and h2_mid_order)

    # H3: At a = 0.50 and a = 0.75, PARITY_XOR has strictly higher mean_human_inclusion
    # than k2_MAJ, k1_OR, k3_AND, and retains >= 0.50 at a = 0.50
    inc_50 = {q: main_map[(q, 0.50)]["mean_human_inclusion"] for q in QUORUMS}
    inc_75 = {q: main_map[(q, 0.75)]["mean_human_inclusion"] for q in QUORUMS}
    h3_supported = bool(
        inc_50["PARITY_XOR"] > max(inc_50["k2_MAJ"], inc_50["k1_OR"], inc_50["k3_AND"])
        and inc_75["PARITY_XOR"] > max(inc_75["k2_MAJ"], inc_75["k1_OR"], inc_75["k3_AND"])
        and inc_50["PARITY_XOR"] >= 0.50
    )

    # H4: At a = 0.0, eps = 0.05: A inclusion == 0.0, |Phi4(k1_OR) - Phi4(k3_AND)| <= 1e-9,
    # and Phi4(PARITY_XOR) > Phi4(k2_MAJ) > Phi4(k1_OR)
    phi4_a0 = {q: main_map[(q, 0.0)]["mean_phi4_human"] for q in QUORUMS}
    a_inc_a0 = {q: main_map[(q, 0.0)]["node_inclusion"]["A"] for q in QUORUMS}
    h4_supported = bool(
        all(a_inc_a0[q] == 0.0 for q in QUORUMS)
        and abs(phi4_a0["k1_OR"] - phi4_a0["k3_AND"]) <= 1e-9
        and phi4_a0["PARITY_XOR"] > phi4_a0["k2_MAJ"] > phi4_a0["k1_OR"]
    )

    # H5: Monotonic noise decay across all 12 curves (4 quorums x 3 authority levels)
    noise_curves: dict[str, dict[str, Any]] = {}
    monotonic_curves = 0
    for q in QUORUMS:
        for a in NOISE_AUTHORITIES:
            vals = [noise_map[(q, a, e)]["mean_win_phi"] for e in NOISE_GRID]
            is_mono = all(vals[i] >= vals[i + 1] - 1e-9 for i in range(len(vals) - 1))
            ends_zero = abs(vals[-1]) <= 1e-12
            ok = bool(is_mono and ends_zero)
            if ok:
                monotonic_curves += 1
            noise_curves[f"{q}|a={a:.2f}"] = {
                "eps": list(NOISE_GRID),
                "mean_win_phi": [round(v, 6) for v in vals],
                "mean_phi5": [round(noise_map[(q, a, e)]["mean_phi5"], 6) for e in NOISE_GRID],
                "monotonic": is_mono,
                "ends_zero": ends_zero,
            }
    h5_supported = (monotonic_curves == 12)

    # H6: >= 6 upstream PyPhi 4.0 defects reproduced & SHA-256 unchanged
    h6_supported = bool(pyphi_audit["reproduced_count"] >= 6 and sha_unchanged)

    # Strip large per_call dicts before saving summary.json
    clean_main = []
    for q in QUORUMS:
        for a in AUTHORITIES:
            r = dict(main_map[(q, a)])
            r.pop("per_call", None)
            clean_main.append(r)

    clean_noise = []
    for q in QUORUMS:
        for a in NOISE_AUTHORITIES:
            for e in NOISE_GRID:
                r = dict(noise_map[(q, a, e)])
                r.pop("per_call", None)
                clean_noise.append(r)

    dt_total = time.perf_counter() - t_start
    total_sia_calls = sum(r["total_calls"] for r in all_results)
    total_neg_calls = sum(r["neg_calls"] for r in all_results)

    summary = {
        "study": "collective_quorum_veto_threshold_n5",
        "elapsed_s": round(dt_total, 2),
        "jobs": jobs,
        "networks_evaluated": len(all_results),
        "main_grid_cells": len(clean_main),
        "noise_sweep_cells": len(clean_noise),
        "c2_reversed_networks": len(c2_rev_map),
        "total_exact_sia_calls": total_sia_calls,
        "total_negative_raw_sia_calls": total_neg_calls,
        "pyphi_site_files": n_pyphi_after,
        "pyphi_sha256_before": sha_before,
        "pyphi_sha256_after": sha_after,
        "pyphi_sha256_unchanged": sha_unchanged,
        "controls": {
            "C1_tpm_cm_boundary": {"pass": c1_pass},
            "C2_node_relabeling": {"pass": c2_pass, **c2_audit},
            "C3_demorgan_duality": {"pass": c3_pass, **c3_audit},
        },
        "hypotheses": {
            "H1": {"supported": h1_supported},
            "H2": {
                "supported": h2_supported,
                "main_grid_mean_phi5": {k: round(v, 6) for k, v in main_phi5_by_q.items()},
                "midpoint_a050_mean_phi5": {k: round(v, 6) for k, v in mid_phi5_by_q.items()},
                "main_order_ok": h2_main_order,
                "mid_order_ok": h2_mid_order,
            },
            "H3": {
                "supported": h3_supported,
                "mean_human_inclusion_a050": {k: round(v, 6) for k, v in inc_50.items()},
                "mean_human_inclusion_a075": {k: round(v, 6) for k, v in inc_75.items()},
            },
            "H4": {
                "supported": h4_supported,
                "a0_mean_phi4_human": {k: round(v, 6) for k, v in phi4_a0.items()},
                "a0_A_inclusion": a_inc_a0,
            },
            "H5": {
                "supported": h5_supported,
                "monotonic_curves": monotonic_curves,
                "total_curves": 12,
                "curves": noise_curves,
            },
            "H6": {
                "supported": h6_supported,
                "reproduced_count": pyphi_audit["reproduced_count"],
                "total_probes": pyphi_audit["total_probes"],
            },
        },
        "main_grid": clean_main,
        "noise_sweep": clean_noise,
    }

    if not args.no_write:
        res_dir = pathlib.Path(__file__).resolve().parent / "results"
        res_dir.mkdir(parents=True, exist_ok=True)
        (res_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (res_dir / "pyphi_audit.json").write_text(json.dumps(pyphi_audit, indent=2) + "\n")

    print(f"Completed {len(all_results)} n=5 networks ({total_sia_calls:,} exact sia() calls) in {dt_total:.2f}s")
    print(f"Controls: C1={c1_pass}, C2_clamped={c2_pass} (raw_asym={c2_raw_asym}, clamped_asym={c2_clamped_asym}), C3={c3_pass}")
    print(
        f"Hypotheses: H1={h1_supported}, H2={h2_supported}, H3={h3_supported}, "
        f"H4={h4_supported}, H5={h5_supported} ({monotonic_curves}/12), "
        f"H6={h6_supported} ({pyphi_audit['reproduced_count']}/{pyphi_audit['total_probes']})"
    )
    print(f"Main-grid mean Phi_5: {summary['hypotheses']['H2']['main_grid_mean_phi5']}")
    print(f"a=0.50 mean Phi_5:    {summary['hypotheses']['H2']['midpoint_a050_mean_phi5']}")
    print(f"a=0.50 human inc:     {summary['hypotheses']['H3']['mean_human_inclusion_a050']}")
    print(f"a=0.75 human inc:     {summary['hypotheses']['H3']['mean_human_inclusion_a075']}")
    print(f"a=0.00 mean Phi_4:    {summary['hypotheses']['H4']['a0_mean_phi4_human']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
