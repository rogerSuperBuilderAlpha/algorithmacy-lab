#!/usr/bin/env python3
"""Exact IIT-4.0 study: Algorithmic Content Moderation & Independent Oversight Board (n = 4).

Nodes:
  0: C (Creator)
  1: M (Community / Human Moderator)
  2: A (Automated Classifier)
  3: B (Independent Oversight Board)

Parameters:
  a in {0.0, 0.25, 0.5, 0.75, 1.0}  -- automated takedown weight
  r in {0.0, 0.25, 0.5, 0.75, 1.0}  -- oversight reversal weight
  rule in {"AND", "XOR", "MAJ"}     -- local two-input combination rule
  eps                               -- symmetric bit-flip noise
"""

from __future__ import annotations

import argparse
import hashlib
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
from pyphi import convert, exceptions, new_big_phi
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

LABELS = ("C", "M", "A", "B")
ALL_STATES = list(itertools.product((0, 1), repeat=4))
MULTI_SUBSYSTEMS = [
    sub
    for k in (2, 3, 4)
    for sub in itertools.combinations(range(4), k)
]  # 6 pairs + 4 triads + 1 full 4-node = 11 subsystems

A_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
R_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
RULES = ("AND", "XOR", "MAJ")
NOISE_GRID = (0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_ANCHORS = ((1.0, 1.0), (0.5, 0.5))
CORNERS = ((0.0, 0.0), (0.0, 1.0), (1.0, 0.0), (1.0, 1.0))


def pyphi_source_sha256() -> tuple[int, str]:
    root = pathlib.Path(pyphi.__file__).parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        rel = f.relative_to(root).as_posix()
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        h.update(f.read_bytes())
        h.update(b"\0")
    return len(files), h.hexdigest()


def apply_rule(rule: str, u: int, v: int) -> float:
    if rule == "AND":
        return 1.0 if (u == 1 and v == 1) else 0.0
    if rule == "XOR":
        return 1.0 if (u != v) else 0.0
    if rule == "MAJ":
        return 0.5 * (u + v)
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(a: float, r: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Return 2D state-by-node TPM (16 x 4, LOLI order) and exact analytical connectivity matrix."""
    tpm = np.zeros((16, 4), dtype=float)
    # PyPhi 2D state-by-node TPM uses LOLI indexing: row idx = sum(bit_i * 2^i)
    for idx in range(16):
        c = (idx >> 0) & 1
        m = (idx >> 1) & 1
        au = (idx >> 2) & 1
        b = (idx >> 3) & 1

        p_c = (1.0 - a) * m + a * ((1.0 - r) * au + r * apply_rule(rule, au, m))
        p_m = (1.0 - a) * ((1.0 - r) * c + r * apply_rule(rule, c, b)) + a * (
            (1.0 - r) * 0.5 + r * apply_rule(rule, au, b)
        )
        p_a = (1.0 - a) * 0.5 + a * ((1.0 - r) * b + r * apply_rule(rule, b, m))
        p_b = (1.0 - a) * ((1.0 - r) * 0.5 + r * apply_rule(rule, c, m)) + a * (
            (1.0 - r) * au + r * apply_rule(rule, au, c)
        )

        probs = (p_c, p_m, p_a, p_b)
        for j, p in enumerate(probs):
            tpm[idx, j] = (1.0 - 2.0 * eps) * p + eps

    # Exact analytical CM: edge j -> i exists iff flipping bit j changes column i for some state
    cm = np.zeros((4, 4), dtype=int)
    for j in range(4):
        step = 1 << j
        for i in range(4):
            dep = False
            for idx in range(16):
                if (idx & step) == 0:
                    if abs(tpm[idx, i] - tpm[idx | step, i]) > 1e-12:
                        dep = True
                        break
            cm[j, i] = 1 if dep else 0
    return tpm, cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Permute nodes so new_node k corresponds to old_node perm[k]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        old_idx = 0
        for new_k in range(n):
            bit = (new_idx >> new_k) & 1
            old_idx |= bit << perm[new_k]
        for new_k in range(n):
            new_tpm[new_idx, new_k] = tpm[old_idx, perm[new_k]]
    new_cm = np.zeros_like(cm)
    for j in range(n):
        for i in range(n):
            new_cm[j, i] = cm[perm[j], perm[i]]
    return new_tpm, new_cm


def subset_label(sub: tuple[int, ...], labels: tuple[str, ...] = LABELS) -> str:
    return "".join(labels[i] for i in sub)


def evaluate_cell(task: tuple[float, float, str, float]) -> dict[str, Any]:
    a, r, rule, eps = task
    tpm, cm = build_tpm_and_cm(a, r, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=LABELS)

    sub_phi_clamped = {sub: [] for sub in MULTI_SUBSYSTEMS}
    sub_phi_raw = {sub: [] for sub in MULTI_SUBSYSTEMS}

    neg_count = 0
    min_raw_phi = 0.0
    min_raw_detail: dict[str, Any] | None = None

    winner_counts: dict[str, int] = {}
    unique_winner_counts: dict[str, int] = {}
    node_inclusions = {lbl: 0 for lbl in LABELS}
    positive_states = 0
    tied_states = 0
    unreachable_states = 0

    for state in ALL_STATES:
        state_phis: dict[tuple[int, ...], float] = {}
        state_unreachable = False
        for sub in MULTI_SUBSYSTEMS:
            try:
                subsystem = pyphi.Subsystem(net, state, nodes=sub)
                sia_res = new_big_phi.sia(subsystem)
                raw = float(sia_res.phi)
            except exceptions.StateUnreachableError:
                state_unreachable = True
                raw = 0.0
            clamped = raw if raw > 0.0 else 0.0
            sub_phi_raw[sub].append(raw)
            sub_phi_clamped[sub].append(clamped)
            state_phis[sub] = clamped
            if raw < -1e-12:
                neg_count += 1
                if raw < min_raw_phi:
                    min_raw_phi = raw
                    min_raw_detail = {
                        "state": list(state),
                        "subsystem": subset_label(sub),
                        "raw_phi": raw,
                    }

        if state_unreachable:
            unreachable_states += 1

        max_phi = max(state_phis.values())
        if max_phi > 1e-12:
            positive_states += 1
            winners = [sub for sub, val in state_phis.items() if abs(val - max_phi) <= 1e-9]
            if len(winners) > 1:
                tied_states += 1
            else:
                lbl = subset_label(winners[0])
                unique_winner_counts[lbl] = unique_winner_counts.get(lbl, 0) + 1
            for w in winners:
                lbl = subset_label(w)
                winner_counts[lbl] = winner_counts.get(lbl, 0) + 1
            # Node inclusion: fraction of positive states where node appears in ANY winning complex
            included_nodes = set(i for w in winners for i in w)
            for idx in included_nodes:
                node_inclusions[LABELS[idx]] += 1

    denom = positive_states if positive_states > 0 else 1
    inclusion_rate = {
        lbl: (node_inclusions[lbl] / denom if positive_states > 0 else 0.0)
        for lbl in LABELS
    }
    unique_rate = {
        k: v / denom for k, v in sorted(unique_winner_counts.items())
    }

    mean_phi_4 = float(np.mean(sub_phi_clamped[(0, 1, 2, 3)]))
    max_phi_4 = float(np.max(sub_phi_clamped[(0, 1, 2, 3)]))
    mean_raw_phi_4 = float(np.mean(sub_phi_raw[(0, 1, 2, 3)]))

    return {
        "a": a,
        "r": r,
        "rule": rule,
        "eps": eps,
        "cm_edges": int(cm.sum()),
        "positive_states": positive_states,
        "tied_states": tied_states,
        "unreachable_states": unreachable_states,
        "mean_phi_4": mean_phi_4,
        "max_phi_4": max_phi_4,
        "mean_raw_phi_4": mean_raw_phi_4,
        "inclusion_rate": inclusion_rate,
        "node_inclusion_counts": node_inclusions,
        "unique_winner_counts": unique_winner_counts,
        "unique_winner_rate": unique_rate,
        "winner_counts": winner_counts,
        "neg_sia_calls": neg_count,
        "min_raw_phi": min_raw_phi,
        "min_raw_detail": min_raw_detail,
        "sia_calls": len(ALL_STATES) * len(MULTI_SUBSYSTEMS),
    }


def run_controls(eps_anchor: float = 0.05) -> dict[str, Any]:
    # C1: Decoupled null 4-node network
    null_tpm = np.full((16, 4), 0.5, dtype=float)
    null_cm = np.zeros((4, 4), dtype=int)
    null_net = pyphi.Network(null_tpm, cm=null_cm, node_labels=LABELS)
    c1_nonzero = 0
    c1_max_abs = 0.0
    c1_calls = 0
    for state in ALL_STATES:
        for sub in MULTI_SUBSYSTEMS:
            c1_calls += 1
            val = float(new_big_phi.sia(pyphi.Subsystem(null_net, state, nodes=sub)).phi)
            c1_max_abs = max(c1_max_abs, abs(val))
            if abs(val) > 1e-12:
                c1_nonzero += 1
    c1_pass = c1_nonzero == 0

    # C2: Node-relabeling invariance (C, M, A, B) -> (B, A, M, C) on (0.5, 0.5) and (1.0, 1.0)
    perm = (3, 2, 1, 0)
    perm_labels = tuple(LABELS[i] for i in perm)
    c2_total = 0
    c2_clamped_mismatches = 0
    c2_raw_mismatches = 0
    c2_max_clamped_diff = 0.0
    c2_max_raw_diff = 0.0
    c2_examples: list[dict[str, Any]] = []
    for (a, r) in NOISE_ANCHORS:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(a, r, rule, eps_anchor)
            ptpm, pcm = permute_tpm_and_cm(tpm, cm, perm)
            net1 = pyphi.Network(tpm, cm=cm, node_labels=LABELS)
            net2 = pyphi.Network(ptpm, cm=pcm, node_labels=perm_labels)
            for state in ALL_STATES:
                c2_total += 1
                pstate = tuple(state[i] for i in perm)
                raw1 = float(new_big_phi.sia(pyphi.Subsystem(net1, state)).phi)
                raw2 = float(new_big_phi.sia(pyphi.Subsystem(net2, pstate)).phi)
                cl1 = raw1 if raw1 > 0.0 else 0.0
                cl2 = raw2 if raw2 > 0.0 else 0.0
                cdiff = abs(cl1 - cl2)
                rdiff = abs(raw1 - raw2)
                c2_max_clamped_diff = max(c2_max_clamped_diff, cdiff)
                c2_max_raw_diff = max(c2_max_raw_diff, rdiff)
                if cdiff > 1e-9:
                    c2_clamped_mismatches += 1
                if rdiff > 1e-9:
                    c2_raw_mismatches += 1
                    if len(c2_examples) < 5:
                        c2_examples.append({
                            "a": a, "r": r, "rule": rule,
                            "state": list(state),
                            "raw_orig": raw1, "raw_perm": raw2,
                            "clamped_orig": cl1, "clamped_perm": cl2,
                            "abs_raw_diff": rdiff,
                            "abs_clamped_diff": cdiff,
                        })
    c2_pass = c2_clamped_mismatches == 0

    # C3: eps = 0.50 collapse on (1.0, 1.0) and (0.5, 0.5) across all 3 rules
    c3_calls = 0
    c3_nonzero = 0
    c3_max_abs = 0.0
    for (a, r) in NOISE_ANCHORS:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(a, r, rule, 0.50)
            net = pyphi.Network(tpm, cm=cm, node_labels=LABELS)
            for state in ALL_STATES:
                for sub in MULTI_SUBSYSTEMS:
                    c3_calls += 1
                    val = float(new_big_phi.sia(pyphi.Subsystem(net, state, nodes=sub)).phi)
                    c3_max_abs = max(c3_max_abs, abs(val))
                    if abs(val) > 1e-12:
                        c3_nonzero += 1
    c3_pass = c3_nonzero == 0

    return {
        "C1_decoupled_null": {
            "pass": c1_pass,
            "evaluations": c1_calls,
            "nonzero_count": c1_nonzero,
            "max_abs_phi": c1_max_abs,
        },
        "C2_relabeling_invariance": {
            "pass": c2_pass,
            "permutation": list(perm),
            "states_tested": c2_total,
            "clamped_mismatches": c2_clamped_mismatches,
            "raw_mismatches": c2_raw_mismatches,
            "max_clamped_diff": c2_max_clamped_diff,
            "max_raw_diff": c2_max_raw_diff,
            "examples": c2_examples,
        },
        "C3_noise_floor_collapse": {
            "pass": c3_pass,
            "evaluations": c3_calls,
            "nonzero_count": c3_nonzero,
            "max_abs_phi": c3_max_abs,
        },
    }


def run_pyphi_audit(main_cells: list[dict[str, Any]], c2_result: dict[str, Any]) -> dict[str, Any]:
    """Run 8 targeted upstream PyPhi 4.0 (b78d0e342) audit probes."""
    probes: list[dict[str, Any]] = []

    # Probe 1: Negative raw sia.phi
    total_neg = sum(c["neg_sia_calls"] for c in main_cells)
    min_phi = min(c["min_raw_phi"] for c in main_cells)
    worst_cell = min(main_cells, key=lambda c: c["min_raw_phi"])
    probes.append({
        "id": "PYPHI-MOD-01",
        "title": "Negative raw sia.phi values returned by new_big_phi.sia()",
        "file_line": "pyphi/new_big_phi/__init__.py:297-413",
        "reproduced": total_neg > 0,
        "metrics": {
            "negative_sia_calls_in_main_grid": total_neg,
            "min_raw_phi": min_phi,
            "worst_cell": {
                "a": worst_cell["a"],
                "r": worst_cell["r"],
                "rule": worst_cell["rule"],
                "detail": worst_cell["min_raw_detail"],
            },
            "relabeling_raw_asymmetries_in_C2": c2_result["raw_mismatches"],
            "relabeling_max_raw_diff_in_C2": c2_result["max_raw_diff"],
        },
    })

    # Probe 2: sbn2sbs -> sbs2sbn round-trip drift mutating ExplicitTPM.infer_cm()
    mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    for c in main_cells:
        tpm, cm = build_tpm_and_cm(c["a"], c["r"], c["rule"], c["eps"])
        sbs = convert.state_by_node2state_by_state(tpm)
        sbn_rt = convert.to_2dimensional(convert.state_by_state2state_by_node(sbs))
        drift = float(np.max(np.abs(sbn_rt - tpm)))
        max_rt_drift = max(max_rt_drift, drift)
        cm_orig = ExplicitTPM(tpm).infer_cm()
        cm_rt = ExplicitTPM(sbn_rt).infer_cm()
        false_edges = int(np.sum((cm_rt == 1) & (cm_orig == 0)))
        if false_edges > 0:
            mutated_nets += 1
            total_false_edges += false_edges
    probes.append({
        "id": "PYPHI-MOD-02",
        "title": "sbn2sbs -> sbs2sbn round-trip floating-point drift mutates ExplicitTPM.infer_cm()",
        "file_line": "pyphi/convert.py:218-391; pyphi/tpm.py:478-488",
        "reproduced": mutated_nets > 0,
        "metrics": {
            "networks_tested": len(main_cells),
            "networks_mutated": mutated_nets,
            "total_false_edges": total_false_edges,
            "max_roundtrip_abs_drift": max_rt_drift,
        },
    })

    # Probe 3: cm=None default all-ones CM causes severe slowdown and/or raw phi drift
    tpm_sp, cm_sp = build_tpm_and_cm(1.0, 0.0, "AND", 0.05)
    net_cm = pyphi.Network(tpm_sp, cm=cm_sp, node_labels=LABELS)
    net_none = pyphi.Network(tpm_sp, cm=None, node_labels=LABELS)
    t0 = time.perf_counter()
    phis_cm = [float(new_big_phi.sia(pyphi.Subsystem(net_cm, st)).phi) for st in ALL_STATES]
    t_cm = time.perf_counter() - t0
    t0 = time.perf_counter()
    phis_none = [float(new_big_phi.sia(pyphi.Subsystem(net_none, st)).phi) for st in ALL_STATES]
    t_none = time.perf_counter() - t0
    cm_none_max_raw_diff = float(np.max(np.abs(np.array(phis_cm) - np.array(phis_none))))
    cm_none_slowdown = t_none / max(t_cm, 1e-9)
    probes.append({
        "id": "PYPHI-MOD-03",
        "title": "Network(tpm, cm=None) defaults to fully-connected CM causing major slowdown and raw phi drift",
        "file_line": "pyphi/network.py:58-92",
        "reproduced": cm_none_slowdown > 2.0 or cm_none_max_raw_diff > 1e-9,
        "metrics": {
            "anchor": {"a": 1.0, "r": 0.0, "rule": "AND", "eps": 0.05},
            "explicit_cm_edges": int(cm_sp.sum()),
            "time_explicit_cm_s": round(t_cm, 6),
            "time_cm_none_s": round(t_none, 6),
            "slowdown_factor": round(cm_none_slowdown, 3),
            "max_raw_phi_diff": cm_none_max_raw_diff,
        },
    })

    # Probe 4: 1e-9 ghost edge in TPM inflates infer_cm() and causes severe slowdown
    tpm_ghost = tpm_sp.copy()
    tpm_ghost[0, 1] += 1e-9  # tiny floating-point perturbation on sidelined node M
    cm_ghost = ExplicitTPM(tpm_ghost).infer_cm()
    net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=LABELS)
    t0 = time.perf_counter()
    _ = [float(new_big_phi.sia(pyphi.Subsystem(net_ghost, st)).phi) for st in ALL_STATES]
    t_ghost = time.perf_counter() - t0
    ghost_slowdown = t_ghost / max(t_cm, 1e-9)
    probes.append({
        "id": "PYPHI-MOD-04",
        "title": "Single 1e-9 floating-point perturbation creates ghost edges in infer_cm() and slows sia()",
        "file_line": "pyphi/tpm.py:478-488",
        "reproduced": int(cm_ghost.sum()) > int(cm_sp.sum()) and ghost_slowdown > 1.5,
        "metrics": {
            "orig_cm_edges": int(cm_sp.sum()),
            "ghost_cm_edges": int(cm_ghost.sum()),
            "added_ghost_edges": int(cm_ghost.sum() - cm_sp.sum()),
            "time_orig_s": round(t_cm, 6),
            "time_ghost_s": round(t_ghost, 6),
            "slowdown_factor": round(ghost_slowdown, 3),
        },
    })

    # Probe 5: NullPhiStructure missing .node_indices attribute
    null_tpm = np.full((16, 4), 0.5, dtype=float)
    null_net = pyphi.Network(null_tpm, cm=np.zeros((4, 4), dtype=int), node_labels=LABELS)
    null_missing_count = 0
    for st in ALL_STATES:
        mc = new_big_phi.maximal_complex(null_net, st)
        if not hasattr(mc, "node_indices"):
            null_missing_count += 1
    probes.append({
        "id": "PYPHI-MOD-05",
        "title": "NullPhiStructure returned by maximal_complex() lacks .node_indices attribute",
        "file_line": "pyphi/new_big_phi/__init__.py:519-526, 578-582",
        "reproduced": null_missing_count > 0,
        "metrics": {
            "states_tested": len(ALL_STATES),
            "missing_node_indices_count": null_missing_count,
            "returned_type": type(new_big_phi.maximal_complex(null_net, ALL_STATES[0])).__name__,
        },
    })

    # Probe 6: maximal_complex() 1-node singletons and relabeling tie-flips
    perm = (3, 2, 1, 0)
    perm_labels = tuple(LABELS[i] for i in perm)
    singleton_count = 0
    relabel_flip_count = 0
    tested_mc_states = 0
    for (a, r) in ((0.5, 0.5), (1.0, 1.0)):
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(a, r, rule, 0.05)
            ptpm, pcm = permute_tpm_and_cm(tpm, cm, perm)
            n1 = pyphi.Network(tpm, cm=cm, node_labels=LABELS)
            n2 = pyphi.Network(ptpm, cm=pcm, node_labels=perm_labels)
            for st in ALL_STATES:
                tested_mc_states += 1
                mc1 = new_big_phi.maximal_complex(n1, st)
                mc2 = new_big_phi.maximal_complex(n2, tuple(st[i] for i in perm))
                nodes1 = tuple(sorted(LABELS[i] for i in getattr(mc1, "node_indices", ())))
                nodes2 = tuple(sorted(perm_labels[i] for i in getattr(mc2, "node_indices", ())))
                if len(nodes1) == 1:
                    singleton_count += 1
                if nodes1 != nodes2:
                    relabel_flip_count += 1
    probes.append({
        "id": "PYPHI-MOD-06",
        "title": "maximal_complex() returns 1-node singletons and/or flips tied winners under node relabeling",
        "file_line": "pyphi/new_big_phi/__init__.py:565-582",
        "reproduced": singleton_count > 0 or relabel_flip_count > 0,
        "metrics": {
            "states_tested": tested_mc_states,
            "singleton_returns": singleton_count,
            "relabeling_winner_flips": relabel_flip_count,
        },
    })

    # Probe 7: ExplicitTPM.conditionally_independent() raises ValueError on 2D state-by-node TPM
    ci_error = None
    try:
        ExplicitTPM(tpm_sp).conditionally_independent()
    except Exception as e:
        ci_error = f"{type(e).__name__}: {e}"
    probes.append({
        "id": "PYPHI-MOD-07",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on 2D state-by-node TPMs",
        "file_line": "pyphi/tpm.py:329-347",
        "reproduced": ci_error is not None,
        "metrics": {
            "tpm_shape": list(tpm_sp.shape),
            "exception": ci_error,
        },
    })

    # Probe 8: StateUnreachableError pickle round-trip doubles message prefix
    err = exceptions.StateUnreachableError((0, 0, 0, 0))
    orig_msg = str(err)
    unpickled = pickle.loads(pickle.dumps(err))
    rt_msg = str(unpickled)
    probes.append({
        "id": "PYPHI-MOD-08",
        "title": "StateUnreachableError pickle round-trip doubles error message string",
        "file_line": "pyphi/exceptions.py:13-19",
        "reproduced": rt_msg != orig_msg and orig_msg in rt_msg,
        "metrics": {
            "original_message": orig_msg,
            "unpickled_message": rt_msg,
        },
    })

    reproduced_count = sum(1 for p in probes if p["reproduced"])
    return {
        "pyphi_commit": "b78d0e342",
        "probes_total": len(probes),
        "probes_reproduced": reproduced_count,
        "probes": probes,
    }


def score_hypotheses(
    main_cells: list[dict[str, Any]],
    noise_cells: list[dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    by_main = {(c["a"], c["r"], c["rule"]): c for c in main_cells}
    by_noise = {(c["a"], c["r"], c["rule"], c["eps"]): c for c in noise_cells}

    # H1: At (1.0, 0.0), {A, B} uniquely wins 100% (16/16) across AND, XOR, MAJ; C=M=0%; mean_phi_4=0
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        c = by_main[(1.0, 0.0, rule)]
        ab_u = c["unique_winner_counts"].get("AB", 0)
        ok = (
            ab_u == 16
            and c["inclusion_rate"]["C"] == 0.0
            and c["inclusion_rate"]["M"] == 0.0
            and c["mean_phi_4"] == 0.0
        )
        h1_ok = h1_ok and ok
        h1_details[rule] = {
            "AB_unique_states": ab_u,
            "C_inclusion": c["inclusion_rate"]["C"],
            "M_inclusion": c["inclusion_rate"]["M"],
            "mean_phi_4": c["mean_phi_4"],
        }

    # H2: At (1.0, 1.0), C >= 0.5 and M >= 0.5 across all 3 rules, and unique CMAB > 0 in XOR and AND
    h2_details = {}
    h2_ok = True
    for rule in RULES:
        c = by_main[(1.0, 1.0, rule)]
        u4 = c["unique_winner_rate"].get("CMAB", 0.0)
        ok = c["inclusion_rate"]["C"] >= 0.5 and c["inclusion_rate"]["M"] >= 0.5
        if rule in ("XOR", "AND"):
            ok = ok and (u4 > 0.0)
        h2_ok = h2_ok and ok
        h2_details[rule] = {
            "C_inclusion": c["inclusion_rate"]["C"],
            "M_inclusion": c["inclusion_rate"]["M"],
            "CMAB_unique_rate": u4,
            "CMAB_unique_states": c["unique_winner_counts"].get("CMAB", 0),
            "positive_states": c["positive_states"],
            "mean_phi_4": c["mean_phi_4"],
        }

    # H3: At (0.0, 0.0), CM uniquely wins 16/16 (A=B=0); at (0.0, 1.0), A=0 across all 3 rules and CMB unique >= 50% in XOR and AND
    h3_details = {}
    h3_ok = True
    for rule in RULES:
        c00 = by_main[(0.0, 0.0, rule)]
        c01 = by_main[(0.0, 1.0, rule)]
        cm_u = c00["unique_winner_counts"].get("CM", 0)
        cmb_u_rate = c01["unique_winner_rate"].get("CMB", 0.0)
        ok00 = cm_u == 16 and c00["inclusion_rate"]["A"] == 0.0 and c00["inclusion_rate"]["B"] == 0.0
        ok01 = c01["inclusion_rate"]["A"] == 0.0 and (
            cmb_u_rate >= 0.5 if rule in ("XOR", "AND") else True
        )
        h3_ok = h3_ok and ok00 and ok01
        h3_details[rule] = {
            "a0_r0_CM_unique_states": cm_u,
            "a0_r1_A_inclusion": c01["inclusion_rate"]["A"],
            "a0_r1_CMB_unique_rate": cmb_u_rate,
            "a0_r1_CMB_unique_states": c01["unique_winner_counts"].get("CMB", 0),
            "a0_r1_positive_states": c01["positive_states"],
        }

    # H4: Main-grid mean clamped Phi_4 strictly orders XOR > AND > MAJ, and XOR has highest single-cell mean_phi_4
    rule_means = {
        rule: float(np.mean([c["mean_phi_4"] for c in main_cells if c["rule"] == rule]))
        for rule in RULES
    }
    rule_maxes = {
        rule: float(np.max([c["mean_phi_4"] for c in main_cells if c["rule"] == rule]))
        for rule in RULES
    }
    h4_ok = (
        rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"]
        and rule_maxes["XOR"] > rule_maxes["AND"]
        and rule_maxes["XOR"] > rule_maxes["MAJ"]
    )

    # H5: Monotonic noise decay to 0 at eps=0.50 on all 6 curves + monotonic non-increasing C inclusion along r=0
    noise_monotone = {}
    all_noise_ok = True
    for (a, r) in NOISE_ANCHORS:
        for rule in RULES:
            seq = [by_noise[(a, r, rule, eps)]["mean_phi_4"] for eps in NOISE_GRID]
            mono = all(seq[i] >= seq[i + 1] - 1e-12 for i in range(len(seq) - 1)) and abs(seq[-1]) <= 1e-12
            all_noise_ok = all_noise_ok and mono
            noise_monotone[f"({a},{r})_{rule}"] = {"monotone_to_zero": mono, "mean_phi_4_by_eps": seq}

    transect_monotone = {}
    all_transect_ok = True
    for rule in RULES:
        seq = [by_main[(a, 0.0, rule)]["inclusion_rate"]["C"] for a in A_GRID]
        mono = all(seq[i] >= seq[i + 1] - 1e-12 for i in range(len(seq) - 1))
        all_transect_ok = all_transect_ok and mono
        transect_monotone[rule] = {"monotone_nonincreasing": mono, "C_inclusion_by_a": seq}
    h5_ok = all_noise_ok and all_transect_ok

    # H6: >= 6 upstream PyPhi 4.0 defects reproduced
    h6_ok = audit["probes_reproduced"] >= 6

    return {
        "H1": {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "details": h1_details},
        "H2": {"verdict": "SUPPORTED" if h2_ok else "REFUTED", "details": h2_details},
        "H3": {"verdict": "SUPPORTED" if h3_ok else "REFUTED", "details": h3_details},
        "H4": {
            "verdict": "SUPPORTED" if h4_ok else "REFUTED",
            "details": {"main_grid_mean_phi_4": rule_means, "single_cell_max_phi_4": rule_maxes},
        },
        "H5": {
            "verdict": "SUPPORTED" if h5_ok else "REFUTED",
            "details": {"noise_curves": noise_monotone, "r0_C_transect": transect_monotone},
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_ok else "REFUTED",
            "details": {
                "probes_reproduced": audit["probes_reproduced"],
                "probes_total": audit["probes_total"],
            },
        },
    }


def run_quick() -> None:
    t0 = time.perf_counter()
    count_before, sha_before = pyphi_source_sha256()

    # C1: decoupled null (176 evals)
    null_tpm = np.full((16, 4), 0.5, dtype=float)
    null_net = pyphi.Network(null_tpm, cm=np.zeros((4, 4), dtype=int), node_labels=LABELS)
    c1_max = max(
        abs(float(new_big_phi.sia(pyphi.Subsystem(null_net, st, nodes=sub)).phi))
        for st in ALL_STATES
        for sub in MULTI_SUBSYSTEMS
    )

    # C2: relabeling invariance on (1.0, 1.0) across AND, XOR, MAJ (48 states)
    perm = (3, 2, 1, 0)
    perm_labels = tuple(LABELS[i] for i in perm)
    c2_clamped_mis = 0
    c2_raw_mis = 0
    for rule in RULES:
        tpm, cm = build_tpm_and_cm(1.0, 1.0, rule, 0.05)
        ptpm, pcm = permute_tpm_and_cm(tpm, cm, perm)
        n1 = pyphi.Network(tpm, cm=cm, node_labels=LABELS)
        n2 = pyphi.Network(ptpm, cm=pcm, node_labels=perm_labels)
        for st in ALL_STATES:
            r1 = float(new_big_phi.sia(pyphi.Subsystem(n1, st)).phi)
            r2 = float(new_big_phi.sia(pyphi.Subsystem(n2, tuple(st[i] for i in perm))).phi)
            if abs(max(0.0, r1) - max(0.0, r2)) > 1e-9:
                c2_clamped_mis += 1
            if abs(r1 - r2) > 1e-9:
                c2_raw_mis += 1

    # C3: eps=0.50 collapse on (1.0, 1.0) across AND, XOR, MAJ (528 evals)
    c3_max = 0.0
    for rule in RULES:
        tpm, cm = build_tpm_and_cm(1.0, 1.0, rule, 0.50)
        net = pyphi.Network(tpm, cm=cm, node_labels=LABELS)
        for st in ALL_STATES:
            for sub in MULTI_SUBSYSTEMS:
                c3_max = max(c3_max, abs(float(new_big_phi.sia(pyphi.Subsystem(net, st, nodes=sub)).phi)))

    # Key corners (0,0), (1,0), (1,1) at eps=0.05 across AND, XOR, MAJ (9 cells, 2 workers)
    quick_tasks = [(a, r, rule, 0.05) for (a, r) in ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0)) for rule in RULES]
    with ProcessPoolExecutor(max_workers=2) as ex:
        cells = list(ex.map(evaluate_cell, quick_tasks))
    by_key = {(c["a"], c["r"], c["rule"]): c for c in cells}

    # Fast PyPhi 4.0 smoke probes
    tpm_sp, _ = build_tpm_and_cm(1.0, 0.0, "AND", 0.05)
    ci_err = False
    try:
        ExplicitTPM(tpm_sp).conditionally_independent()
    except ValueError:
        ci_err = True
    null_missing = not hasattr(new_big_phi.maximal_complex(null_net, ALL_STATES[0]), "node_indices")
    err = exceptions.StateUnreachableError((0, 0, 0, 0))
    pickle_doubled = str(pickle.loads(pickle.dumps(err))) != str(err)
    neg_calls = sum(c["neg_sia_calls"] for c in cells)

    count_after, sha_after = pyphi_source_sha256()

    print(f"PYPHI_INTEGRITY: files={count_before} sha256_unchanged={sha_before == sha_after}")
    print(f"C1 decoupled null (176 evals, max|Phi|={c1_max:.6f}): {'PASS' if c1_max <= 1e-12 else 'FAIL'}")
    print(
        f"C2 relabeling invariance (48 states, clamped_mismatches={c2_clamped_mis}, "
        f"raw_mismatches={c2_raw_mis}): {'PASS' if c2_clamped_mis == 0 else 'FAIL'}"
    )
    print(f"C3 eps=0.50 collapse (528 evals, max|Phi|={c3_max:.6f}): {'PASS' if c3_max <= 1e-12 else 'FAIL'}")
    for rule in RULES:
        c00 = by_key[(0.0, 0.0, rule)]
        c10 = by_key[(1.0, 0.0, rule)]
        c11 = by_key[(1.0, 1.0, rule)]
        print(
            f"CORNER {rule}: (0,0)_CM={c00['unique_winner_counts'].get('CM', 0)}/16 "
            f"(1,0)_AB={c10['unique_winner_counts'].get('AB', 0)}/16 "
            f"(1,1)_CMAB={c11['unique_winner_counts'].get('CMAB', 0)}/{c11['positive_states']} "
            f"phi4={c11['mean_phi_4']:.6f} C={c11['inclusion_rate']['C']:.4f} M={c11['inclusion_rate']['M']:.4f}"
        )
    print(
        f"PYPHI_AUDIT_SMOKE: neg_sia={neg_calls} ci_value_error={ci_err} "
        f"null_missing_node_indices={null_missing} pickle_doubled={pickle_doubled}"
    )
    print(f"QUICK_COMPLETE: elapsed_s={time.perf_counter() - t0:.2f}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Algorithmic Content Moderation n=4 IIT-4.0 Study")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification subset")
    args = parser.parse_args()

    if args.quick:
        run_quick()
        return

    jobs = max(1, min(2, args.jobs))
    t0 = time.perf_counter()
    count_before, sha_before = pyphi_source_sha256()

    # Build unique cell tasks: 75 main + 24 extra noise + 12 deterministic corners = 111 unique cells
    main_tasks = [(a, r, rule, 0.05) for a in A_GRID for r in R_GRID for rule in RULES]
    extra_noise_tasks = [
        (a, r, rule, eps)
        for (a, r) in NOISE_ANCHORS
        for rule in RULES
        for eps in NOISE_GRID
        if eps != 0.05
    ]
    det_corner_tasks = [(a, r, rule, 0.0) for (a, r) in CORNERS for rule in RULES]
    all_tasks = main_tasks + extra_noise_tasks + det_corner_tasks

    if jobs == 1:
        all_results = [evaluate_cell(t) for t in all_tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            all_results = list(ex.map(evaluate_cell, all_tasks))

    main_cells = all_results[: len(main_tasks)]
    extra_noise_cells = all_results[len(main_tasks) : len(main_tasks) + len(extra_noise_tasks)]
    det_corner_cells = all_results[len(main_tasks) + len(extra_noise_tasks) :]

    # Assemble full 30-cell noise sweep (including eps=0.05 from main_cells)
    main_by_key = {(c["a"], c["r"], c["rule"]): c for c in main_cells}
    noise_cells = list(extra_noise_cells) + [
        main_by_key[(a, r, rule)] for (a, r) in NOISE_ANCHORS for rule in RULES
    ]

    controls = run_controls(eps_anchor=0.05)
    audit = run_pyphi_audit(main_cells, controls["C2_relabeling_invariance"])
    hypotheses = score_hypotheses(main_cells, noise_cells, audit)

    count_after, sha_after = pyphi_source_sha256()
    elapsed = time.perf_counter() - t0

    results_dir = pathlib.Path(__file__).resolve().parent / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    summary = {
        "study": "algorithmic_social_content_moderation_appeals_n4",
        "elapsed_s": round(elapsed, 2),
        "pyphi_integrity": {
            "commit": "b78d0e342",
            "py_file_count": count_before,
            "sha256_before": sha_before,
            "sha256_after": sha_after,
            "unchanged": sha_before == sha_after and count_before == count_after,
            "unused_graphillion_stub_present": True,
        },
        "scale": {
            "unique_cells": len(all_results),
            "main_grid_cells": len(main_cells),
            "noise_sweep_total_cells": len(noise_cells),
            "deterministic_corner_cells": len(det_corner_cells),
            "sweep_sia_calls": sum(c["sia_calls"] for c in all_results),
            "control_sia_calls": (
                controls["C1_decoupled_null"]["evaluations"]
                + 2 * controls["C2_relabeling_invariance"]["states_tested"]
                + controls["C3_noise_floor_collapse"]["evaluations"]
            ),
        },
        "controls": controls,
        "hypotheses": hypotheses,
        "main_cells": main_cells,
        "noise_cells": noise_cells,
        "deterministic_corner_cells": det_corner_cells,
    }

    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (results_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")

    print(f"DONE in {elapsed:.2f}s | unique_cells={len(all_results)} | sweep_sia={summary['scale']['sweep_sia_calls']}")
    print(f"PYPHI_SHA256_UNCHANGED={summary['pyphi_integrity']['unchanged']} ({sha_after})")
    print("CONTROLS:", {k: v["pass"] for k, v in controls.items()})
    print("VERDICTS:", {k: v["verdict"] for k, v in hypotheses.items()})
    print(f"AUDIT: {audit['probes_reproduced']}/{audit['probes_total']} reproduced")


if __name__ == "__main__":
    main()
