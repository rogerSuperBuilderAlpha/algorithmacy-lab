#!/usr/bin/env python3
"""Exact IIT 4.0 study: Algorithmic Emergency 911 Dispatch & AI Voice Triage Triad (n = 4).

Nodes:
  0: C (Caller)
  1: D (Human Dispatcher)
  2: A (AI Voice/Priority Triage)
  3: R (First Responder Unit)

Parameters:
  a in {0.0, 0.25, 0.50, 0.75, 1.0}  (AI triage automation)
  o in {0.0, 0.25, 0.50, 0.75, 1.0}  (responder field override)
  rule in {AND, XOR, MAJ}
  eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}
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
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import convert, exceptions, partition, tpm as pyphi_tpm
from pyphi.new_big_phi import NullPhiStructure, maximal_complex, sia

pyphi.config.PARALLEL = False
pyphi.config.PROGRESS_BARS = False

NODE_LABELS = ("C", "D", "A", "R")
RULES = ("AND", "XOR", "MAJ")
GRID_VALS = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_VALS = (0.01, 0.05, 0.15, 0.30, 0.50)
ANCHORS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
STATES_4 = tuple(itertools.product((0, 1), repeat=4))
SUBSYSTEMS_4 = tuple(
    sub for r in range(2, 5) for sub in itertools.combinations(range(4), r)
)
TOL = 1e-9


def pyphi_tree_sha256() -> tuple[int, str]:
    root = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        rel = f.relative_to(root).as_posix()
        h.update(rel.encode("utf-8"))
        h.update(b"\x00")
        h.update(f.read_bytes())
        h.update(b"\x00")
    return len(files), h.hexdigest()


def f_rule(rule: str, vals: tuple[int, ...]) -> float:
    k = len(vals)
    s = sum(vals)
    if rule == "AND":
        return 1.0 if s == k else 0.0
    if rule == "XOR":
        return float(s % 2)
    if rule == "MAJ":
        if s * 2 > k:
            return 1.0
        if s * 2 < k:
            return 0.0
        return 0.5
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    a: float, o: float, rule: str, eps: float
) -> tuple[np.ndarray, np.ndarray]:
    """Build 2x2x2x2x4 state-by-node TPM (little-endian indexing via pyphi.convert) and exact binary CM."""
    tpm = np.zeros((2, 2, 2, 2, 4), dtype=np.float64)
    for c, d, ai, r in STATES_4:
        p_c = (1.0 - o) * ((1.0 - a) * d + a * 0.5) + o * f_rule(rule, (d, r))
        p_d = (1.0 - a) * ((1.0 - o) * c + o * f_rule(rule, (c, r))) + a * (
            (1.0 - o) * 0.5 + o * f_rule(rule, (c, ai, r))
        )
        p_a = (1.0 - a) * 0.5 + a * ((1.0 - o) * r + o * f_rule(rule, (c, d, r)))
        p_r = (1.0 - a) * ((1.0 - o) * 0.5 + o * f_rule(rule, (c, d))) + a * (
            (1.0 - o) * ai + o * f_rule(rule, (d, ai))
        )
        raw = (p_c, p_d, p_a, p_r)
        for j, p in enumerate(raw):
            tpm[c, d, ai, r, j] = (1.0 - 2.0 * eps) * p + eps

    # Exact structural connectivity matrix: cm[i, j] = 1 iff node i affects node j
    cm = np.zeros((4, 4), dtype=np.int64)
    for i in range(4):
        for j in range(4):
            s0 = [slice(None)] * 4
            s1 = [slice(None)] * 4
            s0[i] = 0
            s1[i] = 1
            diff = np.max(np.abs(tpm[tuple(s1) + (j,)] - tpm[tuple(s0) + (j,)]))
            if diff > 1e-12:
                cm[i, j] = 1
    return tpm, cm


def sub_label(sub: tuple[int, ...], labels: tuple[str, ...] = NODE_LABELS) -> str:
    return "".join(labels[i] for i in sub)


def evaluate_cell(task: tuple[float, float, str, float]) -> dict[str, Any]:
    a, o, rule, eps = task
    pyphi.config.PARALLEL = False
    pyphi.config.PROGRESS_BARS = False
    tpm, cm = build_tpm_and_cm(a, o, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    reachable_states = 0
    unreachable_states = 0
    positive_phi_states = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    min_raw_info: dict[str, Any] | None = None
    total_sia_calls = 0
    live_pickle_doubling: list[dict[str, Any]] = []

    phi4_clamped_list: list[float] = []
    phi4_raw_list: list[float] = []
    max_phi_clamped_list: list[float] = []
    unique_winner_counts: dict[str, int] = {}
    tie_count = 0
    node_inclusion_pos: dict[str, int] = {lbl: 0 for lbl in NODE_LABELS}
    node_inclusion_all: dict[str, int] = {lbl: 0 for lbl in NODE_LABELS}

    for state in STATES_4:
        sub_raw: dict[tuple[int, ...], float] = {}
        sub_clamped: dict[tuple[int, ...], float] = {}
        state_unreachable = False
        for sub in SUBSYSTEMS_4:
            try:
                subsystem = pyphi.Subsystem(net, state, sub)
            except exceptions.StateUnreachableError as err:
                state_unreachable = True
                # Check pickle doubling on real unreachable exception
                raw_msg = str(err)
                rt_err = pickle.loads(pickle.dumps(err))
                rt_msg = str(rt_err)
                if len(rt_msg) > len(raw_msg) and len(live_pickle_doubling) < 2:
                    live_pickle_doubling.append(
                        {
                            "state": list(state),
                            "orig_len": len(raw_msg),
                            "roundtrip_len": len(rt_msg),
                            "orig_msg": raw_msg,
                            "roundtrip_msg": rt_msg,
                        }
                    )
                break
            res = sia(subsystem)
            total_sia_calls += 1
            raw_val = float(res.phi)
            clamped_val = raw_val if raw_val > TOL else 0.0
            sub_raw[sub] = raw_val
            sub_clamped[sub] = clamped_val
            if raw_val < -TOL:
                neg_raw_count += 1
                if raw_val < min_raw_phi:
                    min_raw_phi = raw_val
                    min_raw_info = {
                        "a": a,
                        "o": o,
                        "rule": rule,
                        "eps": eps,
                        "state": list(state),
                        "subsystem": sub_label(sub),
                        "raw_phi": raw_val,
                    }

        if state_unreachable:
            unreachable_states += 1
            continue

        reachable_states += 1
        phi4_raw_list.append(sub_raw[(0, 1, 2, 3)])
        phi4_clamped_list.append(sub_clamped[(0, 1, 2, 3)])
        best_phi = max(sub_clamped.values())
        max_phi_clamped_list.append(best_phi)

        if best_phi > TOL:
            positive_phi_states += 1
            winners = [s for s, v in sub_clamped.items() if abs(v - best_phi) <= TOL]
            if len(winners) == 1:
                w_lbl = sub_label(winners[0])
                unique_winner_counts[w_lbl] = unique_winner_counts.get(w_lbl, 0) + 1
            else:
                tie_count += 1
            union_nodes = set().union(*winners)
            for idx in union_nodes:
                node_inclusion_pos[NODE_LABELS[idx]] += 1
                node_inclusion_all[NODE_LABELS[idx]] += 1

    denom_reach = max(reachable_states, 1)
    denom_pos = max(positive_phi_states, 1)

    return {
        "a": a,
        "o": o,
        "rule": rule,
        "eps": eps,
        "cm_edges": int(cm.sum()),
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "positive_phi_states": positive_phi_states,
        "total_sia_calls": total_sia_calls,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "min_raw_info": min_raw_info,
        "mean_phi4_clamped": float(np.mean(phi4_clamped_list)) if phi4_clamped_list else 0.0,
        "mean_phi4_raw": float(np.mean(phi4_raw_list)) if phi4_raw_list else 0.0,
        "mean_max_phi_clamped": float(np.mean(max_phi_clamped_list)) if max_phi_clamped_list else 0.0,
        "max_max_phi_clamped": float(np.max(max_phi_clamped_list)) if max_phi_clamped_list else 0.0,
        "unique_winner_counts": unique_winner_counts,
        "tie_count": tie_count,
        "inclusion_over_pos": {
            lbl: (node_inclusion_pos[lbl] / positive_phi_states if positive_phi_states > 0 else 0.0)
            for lbl in NODE_LABELS
        },
        "inclusion_over_reachable": {
            lbl: (node_inclusion_all[lbl] / denom_reach if reachable_states > 0 else 0.0)
            for lbl in NODE_LABELS
        },
        "unique_4node_over_pos": (
            unique_winner_counts.get("CDAR", 0) / positive_phi_states if positive_phi_states > 0 else 0.0
        ),
        "unique_4node_over_reachable": (
            unique_winner_counts.get("CDAR", 0) / denom_reach if reachable_states > 0 else 0.0
        ),
        "live_pickle_doubling": live_pickle_doubling,
    }


def run_control_c1() -> dict[str, Any]:
    tpm = np.full((2, 2, 2, 2, 4), 0.5, dtype=np.float64)
    cm = np.zeros((4, 4), dtype=np.int64)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    max_clamped = 0.0
    max_abs_raw = 0.0
    evals = 0
    for state in STATES_4:
        for sub in SUBSYSTEMS_4:
            res = sia(pyphi.Subsystem(net, state, sub))
            evals += 1
            raw = float(res.phi)
            clamped = raw if raw > TOL else 0.0
            max_clamped = max(max_clamped, clamped)
            max_abs_raw = max(max_abs_raw, abs(raw))
    return {
        "evals": evals,
        "max_clamped_phi": max_clamped,
        "max_abs_raw_phi": max_abs_raw,
        "passed": max_clamped <= TOL,
    }


def reverse_tpm_and_cm(tpm: np.ndarray, cm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    # Reverse node order (0, 1, 2, 3) -> (3, 2, 1, 0)
    rev_tpm = np.transpose(tpm, (3, 2, 1, 0, 4))[..., ::-1].copy()
    rev_cm = cm[::-1, ::-1].copy()
    return rev_tpm, rev_cm


def run_control_c2(anchors: tuple[tuple[float, float], ...] = ANCHORS) -> dict[str, Any]:
    rev_labels = NODE_LABELS[::-1]
    max_tpm_iso_err = 0.0
    total_pairs = 0
    raw_asym_count = 0
    clamped_asym_count = 0
    max_raw_asym = 0.0
    max_clamped_asym = 0.0
    worst_raw: dict[str, Any] | None = None
    worst_clamped: dict[str, Any] | None = None
    winner_flip_states = 0
    total_anchor_states = 0

    for a, o in anchors:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(a, o, rule, 0.05)
            rev_tpm, rev_cm = reverse_tpm_and_cm(tpm, cm)
            # Verify exact TPM isomorphism
            for state in STATES_4:
                rstate = state[::-1]
                for j in range(4):
                    err = abs(float(tpm[state + (j,)]) - float(rev_tpm[rstate + (3 - j,)]))
                    if err > max_tpm_iso_err:
                        max_tpm_iso_err = err

            net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            net2 = pyphi.Network(rev_tpm, cm=rev_cm, node_labels=rev_labels)

            for state in STATES_4:
                total_anchor_states += 1
                rstate = state[::-1]
                c1_map: dict[frozenset[str], float] = {}
                c2_map: dict[frozenset[str], float] = {}
                for sub in SUBSYSTEMS_4:
                    rsub = tuple(sorted(3 - i for i in sub))
                    val1 = float(sia(pyphi.Subsystem(net1, state, sub)).phi)
                    val2 = float(sia(pyphi.Subsystem(net2, rstate, rsub)).phi)
                    total_pairs += 1

                    c1 = val1 if val1 > TOL else 0.0
                    c2 = val2 if val2 > TOL else 0.0
                    label_set = frozenset(NODE_LABELS[i] for i in sub)
                    c1_map[label_set] = c1
                    c2_map[label_set] = c2

                    raw_diff = abs(val1 - val2)
                    clamped_diff = abs(c1 - c2)
                    if raw_diff > 1e-9:
                        raw_asym_count += 1
                        if raw_diff > max_raw_asym:
                            max_raw_asym = raw_diff
                            worst_raw = {
                                "a": a,
                                "o": o,
                                "rule": rule,
                                "state": list(state),
                                "subsystem": sub_label(sub),
                                "orig_raw": val1,
                                "rev_raw": val2,
                                "abs_diff": raw_diff,
                            }
                    if clamped_diff > 1e-9:
                        clamped_asym_count += 1
                        if clamped_diff > max_clamped_asym:
                            max_clamped_asym = clamped_diff
                            worst_clamped = {
                                "a": a,
                                "o": o,
                                "rule": rule,
                                "state": list(state),
                                "subsystem": sub_label(sub),
                                "orig_clamped": c1,
                                "rev_clamped": c2,
                                "abs_diff": clamped_diff,
                            }

                b1 = max(c1_map.values())
                b2 = max(c2_map.values())
                w1 = {k for k, v in c1_map.items() if abs(v - b1) <= TOL} if b1 > TOL else set()
                w2 = {k for k, v in c2_map.items() if abs(v - b2) <= TOL} if b2 > TOL else set()
                if w1 != w2:
                    winner_flip_states += 1

    return {
        "total_pairs": total_pairs,
        "total_anchor_states": total_anchor_states,
        "max_tpm_iso_err": max_tpm_iso_err,
        "raw_asym_count": raw_asym_count,
        "max_raw_asym": max_raw_asym,
        "worst_raw": worst_raw,
        "clamped_asym_count": clamped_asym_count,
        "max_clamped_asym": max_clamped_asym,
        "worst_clamped": worst_clamped,
        "winner_flip_states": winner_flip_states,
        "passed": (max_tpm_iso_err == 0.0 and clamped_asym_count == 0),
    }


def src_loc(obj: Any) -> str:
    f = inspect.getsourcefile(obj)
    lines, start = inspect.getsourcelines(obj)
    rel = f.split("site-packages/")[-1] if f else "unknown"
    return f"{rel}:{start}-{start + len(lines) - 1}"


def run_pyphi_audit(
    sweep_cells: list[dict[str, Any]], c2_res: dict[str, Any]
) -> dict[str, Any]:
    issues: list[dict[str, Any]] = []

    # 1. Negative raw sia.phi
    total_neg = sum(c["neg_raw_count"] for c in sweep_cells)
    total_calls = sum(c["total_sia_calls"] for c in sweep_cells)
    min_cell = min(sweep_cells, key=lambda c: c["min_raw_phi"])
    issues.append(
        {
            "id": "PYPHI-911-01",
            "title": "Negative raw sia.phi values returned by pyphi.new_big_phi.sia()",
            "location": src_loc(sia),
            "reproduced": total_neg > 0,
            "evidence": {
                "negative_calls": total_neg,
                "total_sweep_calls": total_calls,
                "min_raw_phi": min_cell["min_raw_phi"],
                "worst_case": min_cell["min_raw_info"],
            },
        }
    )

    # 2. C2 node-relabeling asymmetry
    issues.append(
        {
            "id": "PYPHI-911-02",
            "title": "Node-relabeling asymmetry in sia.phi under exact TPM isomorphism",
            "location": src_loc(sia),
            "reproduced": c2_res["raw_asym_count"] > 0 or c2_res["clamped_asym_count"] > 0,
            "evidence": {
                "total_pairs": c2_res["total_pairs"],
                "max_tpm_iso_err": c2_res["max_tpm_iso_err"],
                "raw_asym_count": c2_res["raw_asym_count"],
                "max_raw_asym": c2_res["max_raw_asym"],
                "worst_raw": c2_res["worst_raw"],
                "clamped_asym_count": c2_res["clamped_asym_count"],
                "max_clamped_asym": c2_res["max_clamped_asym"],
                "worst_clamped": c2_res["worst_clamped"],
                "winner_flip_states": c2_res["winner_flip_states"],
            },
        }
    )

    # 3. sbn2sbs -> sbs2sbn float drift mutating ExplicitTPM.infer_cm()
    mutated_nets = 0
    total_false_edges = 0
    max_drift = 0.0
    main_grid_count = 0
    for a in GRID_VALS:
        for o in GRID_VALS:
            for rule in RULES:
                main_grid_count += 1
                tpm, _ = build_tpm_and_cm(a, o, rule, 0.05)
                cm_orig = pyphi_tpm.ExplicitTPM(tpm).infer_cm()
                sbs = convert.sbn2sbs(tpm)
                sbn_rt = convert.sbs2sbn(sbs)
                drift = float(np.max(np.abs(tpm - sbn_rt)))
                max_drift = max(max_drift, drift)
                cm_rt = pyphi_tpm.ExplicitTPM(sbn_rt).infer_cm()
                false_edges = int(np.sum((cm_rt == 1) & (cm_orig == 0)))
                if false_edges > 0:
                    mutated_nets += 1
                    total_false_edges += false_edges
    issues.append(
        {
            "id": "PYPHI-911-03",
            "title": "sbn2sbs -> sbs2sbn floating-point drift mutates ExplicitTPM.infer_cm()",
            "location": f"{src_loc(convert.sbn2sbs)}; {src_loc(convert.sbs2sbn)}; {src_loc(pyphi_tpm.ExplicitTPM.infer_cm)}",
            "reproduced": mutated_nets > 0,
            "evidence": {
                "main_grid_networks_tested": main_grid_count,
                "mutated_networks": mutated_nets,
                "total_false_edges": total_false_edges,
                "max_roundtrip_drift": max_drift,
            },
        }
    )

    # 4. Network(tpm, cm=None) dense-CM slowdown & raw drift on sparse (1.0, 0.0, XOR, 0.05)
    tpm_sp, cm_sp = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    net_cm = pyphi.Network(tpm_sp, cm=cm_sp, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_sp, cm=None, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    vals_cm = [float(sia(pyphi.Subsystem(net_cm, st, (0, 1, 2, 3))).phi) for st in STATES_4]
    t_cm = time.perf_counter() - t0
    t0 = time.perf_counter()
    vals_none = [float(sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi) for st in STATES_4]
    t_none = time.perf_counter() - t0
    max_none_drift = float(np.max(np.abs(np.array(vals_cm) - np.array(vals_none))))
    slowdown_none = t_none / max(t_cm, 1e-9)
    issues.append(
        {
            "id": "PYPHI-911-04",
            "title": "Network(tpm, cm=None) defaults to all-ones dense CM causing severe slowdown and raw drift",
            "location": src_loc(pyphi.Network.__init__),
            "reproduced": slowdown_none > 2.0,
            "evidence": {
                "anchor": "(a=1.0, o=0.0, XOR, eps=0.05)",
                "explicit_cm_edges": int(cm_sp.sum()),
                "default_cm_edges": int(net_none.cm.sum()),
                "explicit_cm_sec": round(t_cm, 6),
                "cm_none_sec": round(t_none, 6),
                "slowdown_x": round(slowdown_none, 2),
                "max_raw_phi_drift": max_none_drift,
            },
        }
    )

    # 5. 1e-9 ghost edge slowdown
    tpm_ghost = tpm_sp.copy()
    tpm_ghost[1, :, :, :, 2] = np.clip(tpm_ghost[1, :, :, :, 2] + 1e-9, 0.0, 1.0)
    cm_ghost = pyphi_tpm.ExplicitTPM(tpm_ghost).infer_cm()
    net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    _ = [float(sia(pyphi.Subsystem(net_ghost, st, (0, 1, 2, 3))).phi) for st in STATES_4]
    t_ghost = time.perf_counter() - t0
    slowdown_ghost = t_ghost / max(t_cm, 1e-9)
    issues.append(
        {
            "id": "PYPHI-911-05",
            "title": "Single 1e-9 TPM perturbation triggers infer_cm() ghost edge and slowdown",
            "location": src_loc(pyphi_tpm.ExplicitTPM.infer_cm),
            "reproduced": int(cm_ghost.sum()) > int(cm_sp.sum()),
            "evidence": {
                "orig_cm_edges": int(cm_sp.sum()),
                "ghost_cm_edges": int(cm_ghost.sum()),
                "orig_sec": round(t_cm, 6),
                "ghost_sec": round(t_ghost, 6),
                "slowdown_x": round(slowdown_ghost, 2),
            },
        }
    )

    # 6. NullPhiStructure missing .node_indices
    null_missing_count = 0
    tpm_null = np.full((2, 2, 2, 2, 4), 0.5, dtype=np.float64)
    net_null = pyphi.Network(tpm_null, cm=np.zeros((4, 4), dtype=np.int64), node_labels=NODE_LABELS)
    sample_err = ""
    for st in STATES_4:
        mc = maximal_complex(net_null, st)
        if isinstance(mc, NullPhiStructure):
            try:
                _ = mc.node_indices
            except AttributeError as e:
                null_missing_count += 1
                sample_err = str(e)
    issues.append(
        {
            "id": "PYPHI-911-06",
            "title": "NullPhiStructure returned by maximal_complex() lacks .node_indices attribute",
            "location": src_loc(NullPhiStructure),
            "reproduced": null_missing_count == 16,
            "evidence": {
                "states_tested": 16,
                "attribute_errors": null_missing_count,
                "sample_error": sample_err,
            },
        }
    )

    # 7. ExplicitTPM.conditionally_independent() ValueError on state-by-node TPM
    ci_err = None
    try:
        pyphi_tpm.ExplicitTPM(tpm_sp).conditionally_independent()
    except ValueError as e:
        ci_err = str(e)
    issues.append(
        {
            "id": "PYPHI-911-07",
            "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid state-by-node TPM",
            "location": src_loc(pyphi_tpm.ExplicitTPM.conditionally_independent),
            "reproduced": ci_err is not None,
            "evidence": {"error": ci_err},
        }
    )

    # 8. StateUnreachableError pickle round-trip message doubling
    err = exceptions.StateUnreachableError((0, 0, 0, 0))
    orig_msg = str(err)
    rt_msg = str(pickle.loads(pickle.dumps(err)))
    live_examples = [
        ex for c in sweep_cells for ex in c.get("live_pickle_doubling", [])
    ]
    issues.append(
        {
            "id": "PYPHI-911-08",
            "title": "StateUnreachableError doubles its error message upon pickle round-trip",
            "location": src_loc(exceptions.StateUnreachableError),
            "reproduced": len(rt_msg) > len(orig_msg),
            "evidence": {
                "orig_len": len(orig_msg),
                "roundtrip_len": len(rt_msg),
                "orig_msg": orig_msg,
                "roundtrip_msg": rt_msg,
                "live_eps0_examples_captured": len(live_examples),
                "live_sample": live_examples[0] if live_examples else None,
            },
        }
    )

    # 9. _cut_matrices(4, symmetric=True) asymmetry
    mats = list(partition._cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    issues.append(
        {
            "id": "PYPHI-911-09",
            "title": "pyphi.partition._cut_matrices(4, symmetric=True) yields asymmetric matrices",
            "location": src_loc(partition._cut_matrices),
            "reproduced": asym_mats > 0,
            "evidence": {
                "total_matrices": len(mats),
                "asymmetric_matrices": asym_mats,
            },
        }
    )

    # 10. maximal_complex() 1-node singletons / relabeling winner flips on (1, 1) anchors
    singleton_count = 0
    mc_relabel_flips = 0
    mc_tested = 0
    for rule in RULES:
        tpm_a, cm_a = build_tpm_and_cm(1.0, 1.0, rule, 0.05)
        rtpm_a, rcm_a = reverse_tpm_and_cm(tpm_a, cm_a)
        n1 = pyphi.Network(tpm_a, cm=cm_a, node_labels=NODE_LABELS)
        n2 = pyphi.Network(rtpm_a, cm=rcm_a, node_labels=NODE_LABELS[::-1])
        for st in STATES_4:
            mc_tested += 1
            m1 = maximal_complex(n1, st)
            m2 = maximal_complex(n2, st[::-1])
            s1 = frozenset(NODE_LABELS[i] for i in m1.node_indices) if not isinstance(m1, NullPhiStructure) else frozenset()
            s2 = frozenset(NODE_LABELS[::-1][i] for i in m2.node_indices) if not isinstance(m2, NullPhiStructure) else frozenset()
            if len(s1) == 1:
                singleton_count += 1
            if s1 != s2:
                mc_relabel_flips += 1
    issues.append(
        {
            "id": "PYPHI-911-10",
            "title": "maximal_complex() returns 1-node singletons or flips winners under exact node relabeling",
            "location": src_loc(maximal_complex),
            "reproduced": (singleton_count > 0 or mc_relabel_flips > 0),
            "evidence": {
                "states_tested": mc_tested,
                "singleton_returns": singleton_count,
                "relabel_flips": mc_relabel_flips,
            },
        }
    )

    reproduced_count = sum(1 for x in issues if x["reproduced"])
    return {
        "reproduced_count": reproduced_count,
        "total_probes": len(issues),
        "issues": issues,
    }


def evaluate_hypotheses(
    cells_by_key: dict[tuple[float, float, str, float], dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    # H1: (1.0, 0.0, eps=0.05) {A, R} uniquely wins 16/16 across all 3 rules, C=D=0%, phi4=0,
    # and along o=0.0, C and D inclusion decreases monotonically from 100% at a=0.0 to 0% at a=1.0.
    h1_corners_ok = True
    h1_mono_ok = True
    h1_details: dict[str, Any] = {}
    for rule in RULES:
        c10 = cells_by_key[(1.0, 0.0, rule, 0.05)]
        ar_wins = c10["unique_winner_counts"].get("AR", 0)
        c_inc = c10["inclusion_over_reachable"]["C"]
        d_inc = c10["inclusion_over_reachable"]["D"]
        p4 = c10["mean_phi4_clamped"]
        ok = (ar_wins == 16 and c_inc == 0.0 and d_inc == 0.0 and p4 <= TOL)
        if not ok:
            h1_corners_ok = False
        c_curve = [cells_by_key[(a, 0.0, rule, 0.05)]["inclusion_over_reachable"]["C"] for a in GRID_VALS]
        d_curve = [cells_by_key[(a, 0.0, rule, 0.05)]["inclusion_over_reachable"]["D"] for a in GRID_VALS]
        mono_c = (c_curve[0] == 1.0 and c_curve[-1] == 0.0 and all(c_curve[i] >= c_curve[i + 1] - TOL for i in range(4)))
        mono_d = (d_curve[0] == 1.0 and d_curve[-1] == 0.0 and all(d_curve[i] >= d_curve[i + 1] - TOL for i in range(4)))
        if not (mono_c and mono_d):
            h1_mono_ok = False
        h1_details[rule] = {
            "ar_unique_wins": ar_wins,
            "c_inc_10": c_inc,
            "d_inc_10": d_inc,
            "mean_phi4_10": p4,
            "c_curve_o0": c_curve,
            "d_curve_o0": d_curve,
        }
    h1_supported = h1_corners_ok and h1_mono_ok

    # H2: (1.0, 1.0, eps=0.05) C and D >= 50% over positive-Phi states across all 3 rules
    h2_details: dict[str, Any] = {}
    h2_supported = True
    for rule in RULES:
        c11 = cells_by_key[(1.0, 1.0, rule, 0.05)]
        c_inc = c11["inclusion_over_pos"]["C"]
        d_inc = c11["inclusion_over_pos"]["D"]
        ok = (c11["positive_phi_states"] > 0 and c_inc >= 0.50 - TOL and d_inc >= 0.50 - TOL)
        if not ok:
            h2_supported = False
        h2_details[rule] = {
            "pos_states": c11["positive_phi_states"],
            "c_inc_pos": c_inc,
            "d_inc_pos": d_inc,
        }

    # H3: (1.0, 1.0, eps=0.05) XOR >= 80% unique 4-node over pos states and mean_phi4 >= 0.30;
    # AND and MAJ < 25% unique 4-node over pos states
    c11_xor = cells_by_key[(1.0, 1.0, "XOR", 0.05)]
    c11_and = cells_by_key[(1.0, 1.0, "AND", 0.05)]
    c11_maj = cells_by_key[(1.0, 1.0, "MAJ", 0.05)]
    h3_supported = (
        c11_xor["unique_4node_over_pos"] >= 0.80 - TOL
        and c11_xor["mean_phi4_clamped"] >= 0.30 - TOL
        and c11_and["unique_4node_over_pos"] < 0.25
        and c11_maj["unique_4node_over_pos"] < 0.25
    )
    h3_details = {
        "XOR": {
            "unique_4node_over_pos": c11_xor["unique_4node_over_pos"],
            "mean_phi4_clamped": c11_xor["mean_phi4_clamped"],
            "unique_winners": c11_xor["unique_winner_counts"],
        },
        "AND": {
            "unique_4node_over_pos": c11_and["unique_4node_over_pos"],
            "mean_phi4_clamped": c11_and["mean_phi4_clamped"],
            "unique_winners": c11_and["unique_winner_counts"],
        },
        "MAJ": {
            "unique_4node_over_pos": c11_maj["unique_4node_over_pos"],
            "mean_phi4_clamped": c11_maj["mean_phi4_clamped"],
            "unique_winners": c11_maj["unique_winner_counts"],
        },
    }

    # H4: Main-grid mean clamped phi4 XOR > AND > MAJ; at (0.0, 1.0, 0.05) A=0% across all rules and CDR >= 80% under XOR
    grid_phi4_by_rule: dict[str, float] = {}
    for rule in RULES:
        vals = [
            cells_by_key[(a, o, rule, 0.05)]["mean_phi4_clamped"]
            for a in GRID_VALS
            for o in GRID_VALS
        ]
        grid_phi4_by_rule[rule] = float(np.mean(vals))
    order_ok = grid_phi4_by_rule["XOR"] > grid_phi4_by_rule["AND"] > grid_phi4_by_rule["MAJ"]
    a_zero_ok = all(
        cells_by_key[(0.0, 1.0, rule, 0.05)]["inclusion_over_reachable"]["A"] == 0.0
        for rule in RULES
    )
    c01_xor = cells_by_key[(0.0, 1.0, "XOR", 0.05)]
    cdr_xor_frac = (
        c01_xor["unique_winner_counts"].get("CDR", 0) / c01_xor["positive_phi_states"]
        if c01_xor["positive_phi_states"] > 0
        else 0.0
    )
    h4_supported = order_ok and a_zero_ok and (cdr_xor_frac >= 0.80 - TOL)
    h4_details = {
        "main_grid_mean_phi4": grid_phi4_by_rule,
        "a_zero_at_01": a_zero_ok,
        "xor_01_cdr_over_pos": cdr_xor_frac,
        "01_winners": {
            r: cells_by_key[(0.0, 1.0, r, 0.05)]["unique_winner_counts"] for r in RULES
        },
    }

    # H5: All 12 noise curves monotonically non-increasing and collapse to 0.0 at eps=0.50
    h5_curves: dict[str, list[float]] = {}
    h5_non_mono: list[str] = []
    h5_collapse_ok = True
    for a, o in ANCHORS:
        for rule in RULES:
            key = f"a={a},o={o},{rule}"
            curve = [cells_by_key[(a, o, rule, e)]["mean_max_phi_clamped"] for e in NOISE_VALS]
            h5_curves[key] = curve
            if not all(curve[i] >= curve[i + 1] - TOL for i in range(len(curve) - 1)):
                h5_non_mono.append(key)
            if curve[-1] > TOL:
                h5_collapse_ok = False
    h5_supported = (len(h5_non_mono) == 0) and h5_collapse_ok

    # H6: >= 6 distinct upstream PyPhi 4.0 defects reproduced
    h6_supported = audit["reproduced_count"] >= 6

    return {
        "H1": {"verdict": "SUPPORTED" if h1_supported else "REFUTED", "details": h1_details},
        "H2": {"verdict": "SUPPORTED" if h2_supported else "REFUTED", "details": h2_details},
        "H3": {"verdict": "SUPPORTED" if h3_supported else "REFUTED", "details": h3_details},
        "H4": {"verdict": "SUPPORTED" if h4_supported else "REFUTED", "details": h4_details},
        "H5": {
            "verdict": "SUPPORTED" if h5_supported else "REFUTED",
            "details": {
                "curves": h5_curves,
                "non_monotonic_curves": h5_non_mono,
                "collapse_at_050_ok": h5_collapse_ok,
            },
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_supported else "REFUTED",
            "details": {
                "reproduced_count": audit["reproduced_count"],
                "total_probes": audit["total_probes"],
            },
        },
    }


def run_quick() -> None:
    t0 = time.perf_counter()
    c1 = run_control_c1()
    print(f"C1_decoupled_null evals={c1['evals']} max_clamped_phi={c1['max_clamped_phi']:.6f} pass={c1['passed']}")
    quick_tasks = [
        (0.0, 0.0, "XOR", 0.05),
        (1.0, 0.0, "AND", 0.05),
        (1.0, 0.0, "XOR", 0.05),
        (1.0, 0.0, "MAJ", 0.05),
        (0.0, 1.0, "XOR", 0.05),
        (1.0, 1.0, "AND", 0.05),
        (1.0, 1.0, "XOR", 0.05),
        (1.0, 1.0, "MAJ", 0.05),
        (1.0, 1.0, "XOR", 0.50),
    ]
    for task in quick_tasks:
        res = evaluate_cell(task)
        a, o, rule, eps = task
        print(
            f"cell a={a:.2f} o={o:.2f} rule={rule} eps={eps:.2f} "
            f"mean_phi4={res['mean_phi4_clamped']:.6f} "
            f"mean_max_phi={res['mean_max_phi_clamped']:.6f} "
            f"pos={res['positive_phi_states']} "
            f"C_pos={res['inclusion_over_pos']['C']:.4f} "
            f"D_pos={res['inclusion_over_pos']['D']:.4f} "
            f"u4_pos={res['unique_4node_over_pos']:.4f}"
        )
    print(f"quick_elapsed_sec={time.perf_counter() - t0:.2f}")


def run_full(jobs: int) -> None:
    jobs = min(max(1, jobs), 2)
    t_start = time.perf_counter()
    pre_count, pre_sha = pyphi_tree_sha256()

    tasks_set: set[tuple[float, float, str, float]] = set()
    # 75 main grid
    for a in GRID_VALS:
        for o in GRID_VALS:
            for rule in RULES:
                tasks_set.add((a, o, rule, 0.05))
    # 48 noise sweep extras
    for a, o in ANCHORS:
        for rule in RULES:
            for eps in NOISE_VALS:
                tasks_set.add((a, o, rule, eps))
    # 12 deterministic corners
    for a, o in ANCHORS:
        for rule in RULES:
            tasks_set.add((a, o, rule, 0.0))

    tasks = sorted(tasks_set)
    print(f"Running {len(tasks)} unique 4-node networks with jobs={jobs}...", flush=True)

    with ProcessPoolExecutor(max_workers=jobs) as ex:
        sweep_cells = list(ex.map(evaluate_cell, tasks))

    cells_by_key = {(c["a"], c["o"], c["rule"], c["eps"]): c for c in sweep_cells}
    c1_res = run_control_c1()
    c2_res = run_control_c2(ANCHORS)
    c3_max = max(
        cells_by_key[(a, o, rule, 0.50)]["max_max_phi_clamped"]
        for a, o in ANCHORS
        for rule in RULES
    )
    c3_evals = sum(
        cells_by_key[(a, o, rule, 0.50)]["total_sia_calls"]
        for a, o in ANCHORS
        for rule in RULES
    )
    c3_res = {"evals": c3_evals, "max_clamped_phi": c3_max, "passed": c3_max <= TOL}

    audit = run_pyphi_audit(sweep_cells, c2_res)
    verdicts = evaluate_hypotheses(cells_by_key, audit)

    post_count, post_sha = pyphi_tree_sha256()
    elapsed = time.perf_counter() - t_start

    out_dir = pathlib.Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    summary = {
        "study": "algorithmic_emergency_911_dispatch_triage_n4",
        "python_version": sys.version.split()[0],
        "pyphi_file_count_pre": pre_count,
        "pyphi_sha256_pre": pre_sha,
        "pyphi_file_count_post": post_count,
        "pyphi_sha256_post": post_sha,
        "pyphi_unmodified": (pre_count == post_count and pre_sha == post_sha),
        "unique_networks": len(sweep_cells),
        "total_sweep_sia_calls": sum(c["total_sia_calls"] for c in sweep_cells),
        "elapsed_sec": round(elapsed, 2),
        "controls": {"C1": c1_res, "C2": c2_res, "C3": c3_res},
        "hypotheses": verdicts,
        "cells": sweep_cells,
    }

    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")

    print(f"DONE in {elapsed:.2f}s | networks={len(sweep_cells)} | sweep_sia_calls={summary['total_sweep_sia_calls']}")
    print(f"PyPhi unmodified: {summary['pyphi_unmodified']} ({pre_count} files, sha256={pre_sha})")
    print(f"Controls: C1={c1_res['passed']} C2={c2_res['passed']} (raw_asym={c2_res['raw_asym_count']}, clamped_asym={c2_res['clamped_asym_count']}) C3={c3_res['passed']}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {hk}: {verdicts[hk]['verdict']}")
    print(f"PyPhi audit: {audit['reproduced_count']}/{audit['total_probes']} reproduced")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--quick", action="store_true", help="Run fast CI verification subset")
    p.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    args = p.parse_args()
    if args.quick:
        run_quick()
    else:
        run_full(args.jobs)


if __name__ == "__main__":
    main()
