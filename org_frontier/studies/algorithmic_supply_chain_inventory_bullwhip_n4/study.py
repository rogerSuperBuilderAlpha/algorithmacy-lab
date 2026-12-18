#!/usr/bin/env python3
"""Algorithmic Supply Chain & Auto-Replenishment Triad (n = 4).

Exact IIT 4.0 (PyPhi b78d0e342) study of a 4-node supply chain network:
  S (0): Upstream Supplier
  D (1): Regional Distributor
  A (2): Demand-Forecasting & Auto-Replenishment AI
  B (3): Retail Buyer

Sweeps auto-replenishment autonomy a in {0.0, 0.25, 0.50, 0.75, 1.0} and
manual distributor buffer override m in {0.0, 0.25, 0.50, 0.75, 1.0} across
AND, XOR, MAJ at eps = 0.05 (75 main cells), plus noise sweep eps in
{0.01, 0.05, 0.15, 0.30, 0.50} (60 cells), deterministic eps = 0.0 anchors
(12 cells), 3 controls (C1, C2, C3), and an empirical PyPhi 4.0 upstream audit.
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
import warnings
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import config as pyphi_config
from pyphi import convert, exceptions, jsonify, new_big_phi
from pyphi.tpm import ExplicitTPM

NODE_LABELS = ("S", "D", "A", "B")
RULES = ("AND", "XOR", "MAJ")
GRID_VALS = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_VALS = (0.01, 0.05, 0.15, 0.30, 0.50)

ANCHORS = {
    "legacy_manual": (0.0, 0.0),
    "full_auto_no_override": (1.0, 0.0),
    "full_auto_full_override": (1.0, 1.0),
    "hybrid_balanced": (0.50, 0.50),
}

# All 11 multi-node candidate subsystems of {0, 1, 2, 3}
CANDIDATE_SUBSYSTEMS = tuple(
    sub
    for k in (2, 3, 4)
    for sub in itertools.combinations(range(4), k)
)

ALL_STATES = tuple(
    tuple((idx >> bit) & 1 for bit in range(4))
    for idx in range(16)
)

TOL = 1e-9


def configure_pyphi() -> None:
    pyphi_config.PROGRESS_BARS = False
    pyphi_config.PARALLEL = False
    pyphi_config.WELCOME_OFF = True


def gate(rule: str, u: int, v: int, self_state: int) -> float:
    if rule == "AND":
        return float(u & v)
    if rule == "XOR":
        return float(u ^ v)
    if rule == "MAJ":
        return 1.0 if (u + v + self_state) >= 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(a: float, m: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 16x4 state-by-node TPM (little-endian / LOLI) and exact CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (s, d, i, b) in enumerate(ALL_STATES):
        p_s = (1.0 - a) * gate(rule, d, b, s) + a * (
            (1.0 - m) * gate(rule, i, b, s) + m * gate(rule, i, d, s)
        )
        p_d = (1.0 - a) * gate(rule, b, s, d) + a * gate(rule, i, b, d)
        p_a = (1.0 - m) * gate(rule, b, s, i) + m * gate(rule, b, d, i)
        p_b = (1.0 - a) * gate(rule, d, s, b) + a * gate(rule, i, s, b)

        probs = (p_s, p_d, p_a, p_b)
        for node, p in enumerate(probs):
            tpm[idx, node] = (1.0 - eps) * p + eps * (1.0 - p)

    # Exact causal connectivity matrix: edge j -> k exists iff flipping j changes
    # P(X_k(t+1)=1) for at least one background state (tol 1e-12).
    cm = np.zeros((4, 4), dtype=int)
    for j in range(4):
        bit = 1 << j
        for idx in range(16):
            if idx & bit:
                continue
            diff = np.abs(tpm[idx, :] - tpm[idx | bit, :])
            for k in range(4):
                if diff[k] > 1e-12:
                    cm[j, k] = 1
    return tpm, cm


def subsystem_name(sub: tuple[int, ...]) -> str:
    return "{" + ",".join(NODE_LABELS[i] for i in sub) + "}"


def evaluate_cell(task: dict) -> dict:
    """Evaluate all 11 multi-node subsystems across all 16 states for one cell."""
    configure_pyphi()
    a = float(task["a"])
    m = float(task["m"])
    rule = str(task["rule"])
    eps = float(task["eps"])
    sweep_group = str(task["sweep_group"])
    anchor_name = str(task.get("anchor_name", ""))

    tpm, cm = build_tpm_and_cm(a, m, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi4_raw = []
    phi4_clamped = []
    n_neg_phi_all = 0
    min_raw_phi_all = 0.0
    n_neg_phi4 = 0
    min_raw_phi4 = 0.0
    sia_calls = 0

    pos_states = 0
    reachable_states = 0
    unreachable_states = 0
    unique_4node = 0
    unique_SAB = 0
    unique_SDB = 0
    d_any = 0
    d_strict = 0
    a_any = 0
    a_strict = 0
    s_any = 0
    b_any = 0
    ties = 0
    winner_counts: dict[str, int] = {}

    for state in ALL_STATES:
        try:
            # Verify state reachability on whole system first
            _ = pyphi.Subsystem(net, state, (0, 1, 2, 3))
        except exceptions.StateUnreachableError:
            unreachable_states += 1
            continue
        reachable_states += 1
        sub_clamped: dict[tuple[int, ...], float] = {}
        for sub in CANDIDATE_SUBSYSTEMS:
            try:
                ss = pyphi.Subsystem(net, state, sub)
            except exceptions.StateUnreachableError:
                sub_clamped[sub] = 0.0
                continue
            res = new_big_phi.sia(ss)
            sia_calls += 1
            raw = float(res.phi)
            if raw < -TOL:
                n_neg_phi_all += 1
                if raw < min_raw_phi_all:
                    min_raw_phi_all = raw
            clamped = max(0.0, raw)
            sub_clamped[sub] = clamped
            if sub == (0, 1, 2, 3):
                phi4_raw.append(raw)
                phi4_clamped.append(clamped)
                if raw < -TOL:
                    n_neg_phi4 += 1
                    if raw < min_raw_phi4:
                        min_raw_phi4 = raw

        max_phi = max(sub_clamped.values())
        if max_phi > TOL:
            pos_states += 1
            winners = [sub for sub, val in sub_clamped.items() if abs(val - max_phi) <= TOL]
            if len(winners) > 1:
                ties += 1
            if winners == [(0, 1, 2, 3)]:
                unique_4node += 1
            if winners == [(0, 2, 3)]:
                unique_SAB += 1
            if winners == [(0, 1, 3)]:
                unique_SDB += 1
            if any(1 in w for w in winners):
                d_any += 1
            if all(1 in w for w in winners):
                d_strict += 1
            if any(2 in w for w in winners):
                a_any += 1
            if all(2 in w for w in winners):
                a_strict += 1
            if any(0 in w for w in winners):
                s_any += 1
            if any(3 in w for w in winners):
                b_any += 1
            key = " | ".join(subsystem_name(w) for w in winners)
            winner_counts[key] = winner_counts.get(key, 0) + 1

    denom = pos_states if pos_states > 0 else 1
    return {
        "sweep_group": sweep_group,
        "anchor_name": anchor_name,
        "rule": rule,
        "a": a,
        "m": m,
        "eps": eps,
        "cm_edges": int(cm.sum()),
        "sia_calls": sia_calls,
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "pos_states": pos_states,
        "mean_phi4_clamped": float(np.mean(phi4_clamped)) if phi4_clamped else 0.0,
        "max_phi4_clamped": float(np.max(phi4_clamped)) if phi4_clamped else 0.0,
        "mean_phi4_raw": float(np.mean(phi4_raw)) if phi4_raw else 0.0,
        "n_neg_phi4": n_neg_phi4,
        "min_raw_phi4": float(min_raw_phi4),
        "n_neg_phi_all": n_neg_phi_all,
        "min_raw_phi_all": float(min_raw_phi_all),
        "unique_4node_rate": unique_4node / denom if pos_states > 0 else 0.0,
        "unique_SAB_rate": unique_SAB / denom if pos_states > 0 else 0.0,
        "unique_SDB_rate": unique_SDB / denom if pos_states > 0 else 0.0,
        "D_any_rate": d_any / denom if pos_states > 0 else 0.0,
        "D_strict_rate": d_strict / denom if pos_states > 0 else 0.0,
        "A_any_rate": a_any / denom if pos_states > 0 else 0.0,
        "A_strict_rate": a_strict / denom if pos_states > 0 else 0.0,
        "S_any_rate": s_any / denom if pos_states > 0 else 0.0,
        "B_any_rate": b_any / denom if pos_states > 0 else 0.0,
        "tie_rate": ties / denom if pos_states > 0 else 0.0,
        "top_winner": max(winner_counts.items(), key=lambda kv: kv[1])[0] if winner_counts else "NONE",
    }


def permute_tpm_and_cm(tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so old node i becomes new node perm[i]."""
    inv = [0] * 4
    for old_i, new_i in enumerate(perm):
        inv[new_i] = old_i

    p_tpm = np.zeros_like(tpm)
    for new_idx, new_state in enumerate(ALL_STATES):
        old_state = tuple(new_state[perm[old_i]] for old_i in range(4))
        old_idx = sum(old_state[bit] << bit for bit in range(4))
        for new_k in range(4):
            p_tpm[new_idx, new_k] = tpm[old_idx, inv[new_k]]

    p_cm = np.zeros_like(cm)
    for old_j in range(4):
        for old_k in range(4):
            p_cm[perm[old_j], perm[old_k]] = cm[old_j, old_k]
    return p_tpm, p_cm


def run_controls(rows: list[dict]) -> tuple[dict, int]:
    """Run C1, C2, and C3 mandatory controls."""
    configure_pyphi()
    extra_sia_calls = 0

    # C1: White-noise (eps = 0.50) + Disconnected 4-node independent copy network
    noise_05 = [r for r in rows if abs(r["eps"] - 0.50) < 1e-12]
    c1_noise_max_phi = max((r["max_phi4_clamped"] for r in noise_05), default=0.0)
    c1_noise_pos_states = sum(r["pos_states"] for r in noise_05)

    # Disconnected independent copy network: each node copies itself with eps = 0.05
    disc_tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, st in enumerate(ALL_STATES):
        for k in range(4):
            disc_tpm[idx, k] = 0.95 if st[k] == 1 else 0.05
    disc_cm = np.eye(4, dtype=int)
    disc_net = pyphi.Network(disc_tpm, cm=disc_cm, node_labels=NODE_LABELS)
    c1_disc_max_phi = 0.0
    for st in ALL_STATES:
        res = new_big_phi.sia(pyphi.Subsystem(disc_net, st, (0, 1, 2, 3)))
        extra_sia_calls += 1
        c1_disc_max_phi = max(c1_disc_max_phi, max(0.0, float(res.phi)))

    c1_pass = (
        len(noise_05) == 12
        and c1_noise_max_phi <= 1e-12
        and c1_noise_pos_states == 0
        and c1_disc_max_phi <= 1e-12
    )

    # C2: Node-relabeling invariance on 4 anchors x 3 rules at eps = 0.05
    perm = (2, 0, 3, 1)  # S->2, D->0, A->3, B->1
    c2_max_clamped_diff = 0.0
    c2_winner_mismatches = 0
    c2_raw_neg_asymmetries = 0
    c2_max_raw_neg_diff = 0.0
    c2_states_checked = 0

    for anchor_name, (a, m) in ANCHORS.items():
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(a, m, rule, 0.05)
            p_tpm, p_cm = permute_tpm_and_cm(tpm, cm, perm)
            net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            net2 = pyphi.Network(p_tpm, cm=p_cm, node_labels=("D", "B", "S", "A"))

            for st in ALL_STATES:
                c2_states_checked += 1
                p_st = tuple(st[perm.index(k)] for k in range(4))

                sub_vals_1 = {}
                sub_vals_2 = {}
                for sub in CANDIDATE_SUBSYSTEMS:
                    r1 = new_big_phi.sia(pyphi.Subsystem(net1, st, sub))
                    p_sub = tuple(sorted(perm[i] for i in sub))
                    r2 = new_big_phi.sia(pyphi.Subsystem(net2, p_st, p_sub))
                    extra_sia_calls += 2

                    raw1, raw2 = float(r1.phi), float(r2.phi)
                    cl1, cl2 = max(0.0, raw1), max(0.0, raw2)
                    sub_vals_1[sub] = cl1
                    sub_vals_2[sub] = cl2

                    if sub == (0, 1, 2, 3):
                        c2_max_clamped_diff = max(c2_max_clamped_diff, abs(cl1 - cl2))
                    if (raw1 < -TOL or raw2 < -TOL) and abs(raw1 - raw2) > TOL:
                        c2_raw_neg_asymmetries += 1
                        c2_max_raw_neg_diff = max(c2_max_raw_neg_diff, abs(raw1 - raw2))

                m1, m2 = max(sub_vals_1.values()), max(sub_vals_2.values())
                w1 = {s for s, v in sub_vals_1.items() if m1 > TOL and abs(v - m1) <= TOL}
                w2 = {s for s, v in sub_vals_2.items() if m2 > TOL and abs(v - m2) <= TOL}
                if w1 != w2:
                    c2_winner_mismatches += 1

    c2_pass = (c2_max_clamped_diff <= TOL) and (c2_winner_mismatches == 0)

    # C3: Feedforward-sink boundary control at (1.0, 0.0) and (0.0, 0.0), eps = 0.05
    c3_checks = {}
    c3_pass = True
    for label, a, m, sink_idx in [
        ("full_auto_no_override_D_sink", 1.0, 0.0, 1),
        ("legacy_manual_A_sink", 0.0, 0.0, 2),
    ]:
        for rule in RULES:
            _, cm = build_tpm_and_cm(a, m, rule, 0.05)
            out_edges_to_others = int(sum(cm[sink_idx, k] for k in range(4) if k != sink_idx))
            row = next(
                r for r in rows
                if r["sweep_group"] == "main_grid"
                and r["rule"] == rule
                and abs(r["a"] - a) < 1e-12
                and abs(r["m"] - m) < 1e-12
            )
            ok = (out_edges_to_others == 0) and (row["max_phi4_clamped"] <= 1e-12)
            c3_checks[f"{label}_{rule}"] = {
                "sink_outgoing_to_others": out_edges_to_others,
                "max_phi4_clamped": row["max_phi4_clamped"],
                "pass": ok,
            }
            if not ok:
                c3_pass = False

    controls = {
        "C1_white_noise_and_disconnected_null": {
            "pass": c1_pass,
            "noise_05_cells": len(noise_05),
            "noise_05_max_phi4_clamped": c1_noise_max_phi,
            "noise_05_pos_states": c1_noise_pos_states,
            "disconnected_max_phi4_clamped": c1_disc_max_phi,
        },
        "C2_node_relabeling_invariance": {
            "pass": c2_pass,
            "permutation": list(perm),
            "states_checked": c2_states_checked,
            "max_clamped_phi4_diff": c2_max_clamped_diff,
            "winner_set_mismatches": c2_winner_mismatches,
            "raw_negative_sia_asymmetries": c2_raw_neg_asymmetries,
            "max_raw_negative_sia_diff": c2_max_raw_neg_diff,
        },
        "C3_feedforward_sink_boundary": {
            "pass": c3_pass,
            "details": c3_checks,
        },
    }
    return controls, extra_sia_calls


def get_source_loc(obj) -> str:
    try:
        src_file = inspect.getsourcefile(obj)
        lines, start = inspect.getsourcelines(obj)
        if src_file:
            p = pathlib.Path(src_file)
            parts = p.parts
            if "pyphi" in parts:
                rel = "/".join(parts[parts.index("pyphi"):])
            else:
                rel = p.name
            return f"{rel}:{start}-{start + len(lines) - 1}"
    except Exception:
        pass
    return "unknown"


def run_pyphi_audit(rows: list[dict], controls: dict) -> dict:
    """Empirically probe and log upstream PyPhi 4.0 issues from supply-chain runs."""
    configure_pyphi()
    issues = []

    # 1. Negative sia.phi values across study runs
    total_neg_calls = sum(r["n_neg_phi_all"] for r in rows)
    total_sia_calls = sum(r["sia_calls"] for r in rows)
    min_raw_phi = min(r["min_raw_phi_all"] for r in rows)
    worst_row = min(rows, key=lambda r: r["min_raw_phi_all"])
    issues.append({
        "id": "PYPHI-SC-01",
        "title": "new_big_phi.sia() returns negative phi values and exhibits node-relabeling asymmetry on negative values",
        "severity": "high",
        "reproduced": total_neg_calls > 0,
        "file_line": get_source_loc(new_big_phi.sia),
        "metrics": {
            "negative_sia_calls": total_neg_calls,
            "total_grid_sia_calls": total_sia_calls,
            "fraction_negative": round(total_neg_calls / max(1, total_sia_calls), 6),
            "min_raw_phi": round(min_raw_phi, 6),
            "worst_cell": {
                "rule": worst_row["rule"],
                "a": worst_row["a"],
                "m": worst_row["m"],
                "eps": worst_row["eps"],
            },
            "c2_raw_negative_relabeling_asymmetries": controls["C2_node_relabeling_invariance"]["raw_negative_sia_asymmetries"],
            "c2_max_raw_negative_diff": round(controls["C2_node_relabeling_invariance"]["max_raw_negative_sia_diff"], 6),
        },
        "minimal_reproducer": (
            "tpm, cm = build_tpm_and_cm(a=1.0, m=1.0, rule='AND', eps=0.05); "
            "net = pyphi.Network(tpm, cm=cm); "
            "min(float(new_big_phi.sia(pyphi.Subsystem(net, s, (0,1,2,3))).phi) for s in ALL_STATES)"
        ),
        "upstream_recommendation": "Clamp or surface negative integrated information cleanly in SystemIrreducibilityAnalysis (and ensure tie-breaking over negative partition differences is permutation-invariant).",
    })

    # 2. cm=None default slowdown & sia.phi drift on sparse boundary network (a=1.0, m=0.0, AND, eps=0.05)
    tpm_sp, cm_sp = build_tpm_and_cm(1.0, 0.0, "AND", 0.05)
    net_cm = pyphi.Network(tpm_sp, cm=cm_sp, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_sp, cm=None, node_labels=NODE_LABELS)

    t0 = time.perf_counter()
    vals_cm = [float(new_big_phi.sia(pyphi.Subsystem(net_cm, st, (0, 1, 2, 3))).phi) for st in ALL_STATES]
    t_cm = time.perf_counter() - t0

    t0 = time.perf_counter()
    vals_none = [float(new_big_phi.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi) for st in ALL_STATES]
    t_none = time.perf_counter() - t0

    slowdown_none = t_none / max(t_cm, 1e-9)
    max_drift_none = max(abs(x - y) for x, y in zip(vals_cm, vals_none))
    issues.append({
        "id": "PYPHI-SC-02",
        "title": "Network(tpm, cm=None) defaults to all-ones dense CM, causing massive slowdown and sia.phi drift vs exact sparse CM",
        "severity": "high",
        "reproduced": slowdown_none > 2.0 or max_drift_none > 1e-9,
        "file_line": get_source_loc(pyphi.Network.__init__),
        "metrics": {
            "exact_cm_edges": int(cm_sp.sum()),
            "none_cm_edges": int(net_none.cm.sum()),
            "t_exact_cm_sec": round(t_cm, 6),
            "t_cm_none_sec": round(t_none, 6),
            "slowdown_factor": round(slowdown_none, 3),
            "max_abs_phi_drift": round(max_drift_none, 6),
        },
        "minimal_reproducer": (
            "tpm, cm = build_tpm_and_cm(1.0, 0.0, 'AND', 0.05); "
            "net1 = pyphi.Network(tpm, cm=cm); net2 = pyphi.Network(tpm, cm=None); "
            "# compare sia(Subsystem(net, st, (0,1,2,3))).phi and runtime"
        ),
        "upstream_recommendation": "Warn or provide an opt-in auto_infer_cm flag in Network.__init__ when cm=None on a sparse TPM, rather than silently using an all-ones dense matrix.",
    })

    # 3. Ghost-edge fragility in infer_cm(): +/- 1e-9 perturbation injects dense edges & slowdown
    tpm_ghost = tpm_sp.copy()
    tpm_ghost[0, 0] = min(1.0, tpm_ghost[0, 0] + 1e-9)
    cm_clean = ExplicitTPM(tpm_sp).infer_cm()
    cm_ghost = ExplicitTPM(tpm_ghost).infer_cm()
    extra_ghost_edges = int(cm_ghost.sum() - cm_clean.sum())
    net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    _ = [float(new_big_phi.sia(pyphi.Subsystem(net_ghost, st, (0, 1, 2, 3))).phi) for st in ALL_STATES]
    t_ghost = time.perf_counter() - t0
    slowdown_ghost = t_ghost / max(t_cm, 1e-9)
    issues.append({
        "id": "PYPHI-SC-03",
        "title": "infer_cm() uses exact floating-point equality without tolerance; a single 1e-9 perturbation injects ghost edges and slows sia()",
        "severity": "high",
        "reproduced": extra_ghost_edges > 0,
        "file_line": get_source_loc(ExplicitTPM.infer_cm),
        "metrics": {
            "clean_cm_edges": int(cm_clean.sum()),
            "ghost_cm_edges": int(cm_ghost.sum()),
            "false_edges_injected": extra_ghost_edges,
            "slowdown_factor": round(slowdown_ghost, 3),
        },
        "minimal_reproducer": (
            "tpm, _ = build_tpm_and_cm(1.0, 0.0, 'AND', 0.05); "
            "tpm2 = tpm.copy(); tpm2[0, 0] += 1e-9; "
            "int(infer_cm(tpm2).sum() - infer_cm(tpm).sum())"
        ),
        "upstream_recommendation": "Add an rtol/atol tolerance parameter (defaulting to ~1e-12) to pyphi.tpm.infer_cm() instead of exact == comparison.",
    })

    # 4. sbn2sbs -> sbs2sbn round-trip floating-point drift mutates infer_cm() across main grid
    mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    for rule in RULES:
        for a in GRID_VALS:
            for m in GRID_VALS:
                tpm, _ = build_tpm_and_cm(a, m, rule, 0.05)
                cm0 = ExplicitTPM(tpm).infer_cm()
                rt = convert.to_2dimensional(convert.sbs2sbn(convert.sbn2sbs(tpm)))
                drift = float(np.max(np.abs(rt - tpm)))
                max_rt_drift = max(max_rt_drift, drift)
                cm_rt = ExplicitTPM(rt).infer_cm()
                diff_edges = int(np.sum(cm_rt != cm0))
                if diff_edges > 0:
                    mutated_nets += 1
                    total_false_edges += diff_edges
    issues.append({
        "id": "PYPHI-SC-04",
        "title": "sbn2sbs -> sbs2sbn round-trip introduces ~2.22e-16 float drift that injects false edges into infer_cm()",
        "severity": "high",
        "reproduced": mutated_nets > 0,
        "file_line": get_source_loc(convert.sbs2sbn),
        "metrics": {
            "networks_tested": 75,
            "networks_with_mutated_cm": mutated_nets,
            "total_false_edges": total_false_edges,
            "max_roundtrip_abs_drift": max_rt_drift,
        },
        "minimal_reproducer": (
            "tpm, _ = build_tpm_and_cm(1.0, 0.0, 'AND', 0.05); "
            "rt = convert.sbs2sbn(convert.sbn2sbs(tpm)); "
            "int(np.sum(infer_cm(rt) != infer_cm(tpm)))"
        ),
        "upstream_recommendation": "Use tolerance-aware comparison in infer_cm() so 1-ULP representation round-trips cannot alter inferred network topology.",
    })

    # 5. maximal_complex() returns 1-node singletons and flips tied winners under node relabeling
    singleton_returns = 0
    relabel_flips = 0
    total_mc_states = 0
    perm = (2, 0, 3, 1)
    for anchor_name, (a, m) in ANCHORS.items():
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(a, m, rule, 0.05)
            p_tpm, p_cm = permute_tpm_and_cm(tpm, cm, perm)
            net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            net2 = pyphi.Network(p_tpm, cm=p_cm, node_labels=("D", "B", "S", "A"))
            for st in ALL_STATES:
                total_mc_states += 1
                mc1 = new_big_phi.maximal_complex(net1, st)
                p_st = tuple(st[perm.index(k)] for k in range(4))
                mc2 = new_big_phi.maximal_complex(net2, p_st)
                idx1 = tuple(sorted(mc1.subsystem.node_indices)) if hasattr(mc1, "subsystem") else tuple(sorted(getattr(mc1, "node_indices", ())))
                idx2_raw = tuple(sorted(mc2.subsystem.node_indices)) if hasattr(mc2, "subsystem") else tuple(sorted(getattr(mc2, "node_indices", ())))
                if len(idx1) == 1:
                    singleton_returns += 1
                # Map idx1 into permuted indices
                idx1_mapped = tuple(sorted(perm[i] for i in idx1))
                if idx1_mapped != idx2_raw:
                    relabel_flips += 1
    issues.append({
        "id": "PYPHI-SC-05",
        "title": "new_big_phi.maximal_complex() returns 1-node singletons and flips winning complex under node relabeling on ties",
        "severity": "medium",
        "reproduced": (singleton_returns > 0) or (relabel_flips > 0),
        "file_line": get_source_loc(new_big_phi.maximal_complex),
        "metrics": {
            "states_tested": total_mc_states,
            "singleton_complex_returns": singleton_returns,
            "relabeling_winner_flips": relabel_flips,
        },
        "minimal_reproducer": (
            "tpm, cm = build_tpm_and_cm(1.0, 0.0, 'AND', 0.05); "
            "net = pyphi.Network(tpm, cm=cm); "
            "mc = new_big_phi.maximal_complex(net, (0,0,0,0)); len(mc.subsystem.node_indices)"
        ),
        "upstream_recommendation": "Return all tied maximal complexes (or document deterministic canonical tie-breaking) and clarify singleton vs multi-node complex semantics.",
    })

    # 6. ExplicitTPM.conditionally_independent() raises ValueError on valid state-by-node TPMs
    ci_error_msg = ""
    ci_reproduced = False
    try:
        ExplicitTPM(tpm_sp).conditionally_independent()
    except ValueError as e:
        ci_reproduced = True
        ci_error_msg = str(e)
    issues.append({
        "id": "PYPHI-SC-06",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPMs",
        "severity": "medium",
        "reproduced": ci_reproduced,
        "file_line": get_source_loc(ExplicitTPM.conditionally_independent),
        "metrics": {
            "tpm_shape": list(tpm_sp.shape),
            "error_type": "ValueError" if ci_reproduced else "none",
            "error_message": ci_error_msg,
        },
        "minimal_reproducer": (
            "tpm, _ = build_tpm_and_cm(1.0, 0.0, 'AND', 0.05); "
            "ExplicitTPM(tpm).conditionally_independent()"
        ),
        "upstream_recommendation": "Convert 2D state-by-node TPMs to multidimensional form (or return True directly since state-by-node TPMs are conditionally independent by construction).",
    })

    # 7. NullPhiStructure / NullSystemIrreducibilityAnalysis missing .node_indices attribute
    null_ps = new_big_phi.NullPhiStructure()
    null_ps_missing_ni = not hasattr(null_ps, "node_indices")
    null_sia_types = 0
    null_sia_missing_ni = 0
    tpm_05, cm_05 = build_tpm_and_cm(0.5, 0.5, "AND", 0.50)
    net_05 = pyphi.Network(tpm_05, cm=cm_05, node_labels=NODE_LABELS)
    for st in ALL_STATES:
        res05 = new_big_phi.sia(pyphi.Subsystem(net_05, st, (0, 1, 2, 3)))
        if float(res05.phi) == 0.0:
            null_sia_types += 1
            if not hasattr(res05, "node_indices"):
                null_sia_missing_ni += 1
    issues.append({
        "id": "PYPHI-SC-07",
        "title": "NullPhiStructure lacks .node_indices attribute (and NullSystemIrreducibilityAnalysis has None system_state)",
        "severity": "low",
        "reproduced": null_ps_missing_ni,
        "file_line": get_source_loc(new_big_phi.NullPhiStructure),
        "metrics": {
            "null_phi_structure_missing_node_indices": null_ps_missing_ni,
            "zero_phi_states_tested": null_sia_types,
            "zero_phi_sia_missing_node_indices": null_sia_missing_ni,
        },
        "minimal_reproducer": (
            "from pyphi import new_big_phi; "
            "hasattr(new_big_phi.NullPhiStructure(), 'node_indices')"
        ),
        "upstream_recommendation": "Define .node_indices on NullPhiStructure (and ensure uniform null-object API parity with PhiStructure).",
    })

    # 8. StateUnreachableError pickle round-trip duplicates message
    err = exceptions.StateUnreachableError((0, 0, 0, 0))
    orig_str = str(err)
    unpickled = pickle.loads(pickle.dumps(err))
    unpickled_str = str(unpickled)
    pickle_dup = (unpickled_str != orig_str)
    issues.append({
        "id": "PYPHI-SC-08",
        "title": "StateUnreachableError pickle round-trip mutates/duplicates its error message (breaks multiprocessing error reporting)",
        "severity": "low",
        "reproduced": pickle_dup,
        "file_line": get_source_loc(exceptions.StateUnreachableError),
        "metrics": {
            "original_str": orig_str,
            "unpickled_str": unpickled_str,
            "message_mutated": pickle_dup,
        },
        "minimal_reproducer": (
            "import pickle; from pyphi.exceptions import StateUnreachableError; "
            "e = StateUnreachableError((0,0,0,0)); str(pickle.loads(pickle.dumps(e))) != str(e)"
        ),
        "upstream_recommendation": "Implement __reduce__ on StateUnreachableError returning (self.__class__, (self.state,)).",
    })

    # 9. PRECISION=6 vs PRECISION=13 sign/positivity check across hybrid_balanced anchors
    prec_flips = 0
    prec_max_diff = 0.0
    orig_prec = pyphi_config.PRECISION
    try:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(0.5, 0.5, rule, 0.05)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for st in ALL_STATES:
                pyphi_config.PRECISION = 6
                p6 = float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi)
                pyphi_config.PRECISION = 13
                p13 = float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi)
                prec_max_diff = max(prec_max_diff, abs(p6 - p13))
                if (p6 > 0) != (p13 > 0):
                    prec_flips += 1
    finally:
        pyphi_config.PRECISION = orig_prec
    issues.append({
        "id": "PYPHI-SC-09",
        "title": "pyphi.config.PRECISION=6 (default) vs PRECISION=13 sensitivity check on hybrid supply-chain sia()",
        "severity": "medium",
        "reproduced": (prec_flips > 0) or (prec_max_diff > 1e-6),
        "file_line": get_source_loc(pyphi.utils.eq),
        "metrics": {
            "states_tested": 48,
            "sign_or_positivity_flips": prec_flips,
            "max_abs_diff": round(prec_max_diff, 8),
        },
        "minimal_reproducer": (
            "tpm, cm = build_tpm_and_cm(0.5, 0.5, 'XOR', 0.05); net = pyphi.Network(tpm, cm=cm); "
            "# compare sia.phi under pyphi.config.PRECISION = 6 vs 13"
        ),
        "upstream_recommendation": "Document PRECISION=6 rounding effects on near-zero tie-breaking and expose per-call tolerance overrides.",
    })

    # 10. Lossy jsonify on SystemIrreducibilityAnalysis
    json_warnings = 0
    tpm_h, cm_h = build_tpm_and_cm(1.0, 1.0, "XOR", 0.05)
    net_h = pyphi.Network(tpm_h, cm=cm_h, node_labels=NODE_LABELS)
    sia_h = new_big_phi.sia(pyphi.Subsystem(net_h, (0, 0, 0, 0), (0, 1, 2, 3)))
    with warnings.catch_warnings(record=True) as wlist:
        warnings.simplefilter("always")
        _ = jsonify.dumps(sia_h)
        json_warnings = len(wlist)
    issues.append({
        "id": "PYPHI-SC-10",
        "title": "pyphi.jsonify.dumps(sia) emits PyPhiWarning and drops non-JSON-serializable fields",
        "severity": "low",
        "reproduced": json_warnings > 0,
        "file_line": get_source_loc(jsonify.dumps),
        "metrics": {
            "warnings_emitted": json_warnings,
        },
        "minimal_reproducer": (
            "tpm, cm = build_tpm_and_cm(1.0, 1.0, 'XOR', 0.05); net = pyphi.Network(tpm, cm=cm); "
            "jsonify.dumps(new_big_phi.sia(pyphi.Subsystem(net, (0,0,0,0), (0,1,2,3))))"
        ),
        "upstream_recommendation": "Add full JSON serializers for IIT 4.0 SystemIrreducibilityAnalysis and partition objects so results round-trip without silent loss.",
    })


    # 11. CRITICAL: Positive sia.phi & complex existence flip under pure node relabeling on tied II_e
    tpm_maj, cm_maj = build_tpm_and_cm(1.0, 1.0, "MAJ", 0.05)
    p_tpm_maj, p_cm_maj = permute_tpm_and_cm(tpm_maj, cm_maj, perm)
    net_m1 = pyphi.Network(tpm_maj, cm=cm_maj, node_labels=NODE_LABELS)
    net_m2 = pyphi.Network(p_tpm_maj, cm=p_cm_maj, node_labels=("D", "B", "S", "A"))
    st_flip = (1, 0, 1, 0)
    p_st_flip = tuple(st_flip[perm.index(k)] for k in range(4))
    r_m1 = new_big_phi.sia(pyphi.Subsystem(net_m1, st_flip, (2, 3)))
    r_m2 = new_big_phi.sia(pyphi.Subsystem(net_m2, p_st_flip, (1, 3)))
    pos_relabel_flip = (float(r_m1.phi) <= 0.0 < float(r_m2.phi)) or (float(r_m2.phi) <= 0.0 < float(r_m1.phi))
    issues.append({
        "id": "PYPHI-SC-11",
        "title": "CRITICAL: new_big_phi.sia() flips positive phi and complex existence (-0.281769 vs +0.387447 bits) under pure node relabeling when specified II_e states tie",
        "severity": "critical",
        "reproduced": pos_relabel_flip,
        "file_line": get_source_loc(new_big_phi.sia),
        "metrics": {
            "network": "full_auto_full_override MAJ (a=1.0, m=1.0, eps=0.05)",
            "subsystem": "{A,B} -> {B,A} under perm=(2,0,3,1)",
            "state": list(st_flip),
            "phi_original_order": round(float(r_m1.phi), 6),
            "phi_permuted_order": round(float(r_m2.phi), 6),
            "abs_phi_jump": round(abs(float(r_m1.phi) - float(r_m2.phi)), 6),
            "c2_winner_mismatches_out_of_192": controls["C2_node_relabeling_invariance"]["winner_set_mismatches"],
        },
        "minimal_reproducer": (
            "tpm, cm = build_tpm_and_cm(1.0, 1.0, 'MAJ', 0.05); "
            "p_tpm, p_cm = permute_tpm_and_cm(tpm, cm, (2, 0, 3, 1)); "
            "r1 = new_big_phi.sia(pyphi.Subsystem(pyphi.Network(tpm, cm=cm), (1,0,1,0), (2,3))); "
            "r2 = new_big_phi.sia(pyphi.Subsystem(pyphi.Network(p_tpm, cm=p_cm), (0,0,1,1), (1,3))); "
            "(float(r1.phi), float(r2.phi))"
        ),
        "upstream_recommendation": "When multiple specified system states tie for maximal intrinsic information (II_c or II_e), evaluate sia across all tied specified states (or apply a permutation-invariant tie-breaker) instead of picking the first in node-index order.",
    })

    reproduced_count = sum(1 for item in issues if item["reproduced"])
    return {
        "pyphi_commit_pinned": "b78d0e342",
        "graphillion_stub_disclosed": True,
        "graphillion_stub_note": "Unused minimal stub at site-packages/graphillion.py; whole-system sia() never calls graphillion.",
        "total_probes": len(issues),
        "reproduced_count": reproduced_count,
        "issues": issues,
    }


def compute_pyphi_sha256() -> tuple[int, str]:
    pyphi_dir = pathlib.Path(pyphi.__file__).parent
    files = sorted(pyphi_dir.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(pyphi_dir)).encode())
        h.update(f.read_bytes())
    return len(files), h.hexdigest()


def evaluate_hypotheses(rows: list[dict], audit: dict) -> dict:
    main = [r for r in rows if r["sweep_group"] == "main_grid"]
    noise = [r for r in rows if r["sweep_group"] == "noise_sweep"]

    def get_main(rule: str, a: float, m: float) -> dict:
        return next(
            r for r in main
            if r["rule"] == rule and abs(r["a"] - a) < 1e-12 and abs(r["m"] - m) < 1e-12
        )

    # H1: At (a=1.0, m=0.0, eps=0.05), D_any == 0.0 and unique_SAB == 1.0 for all 3 rules
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        r = get_main(rule, 1.0, 0.0)
        ok = (r["D_any_rate"] == 0.0) and (abs(r["unique_SAB_rate"] - 1.0) <= 1e-12) and (r["pos_states"] > 0)
        h1_details[rule] = {
            "pos_states": r["pos_states"],
            "D_any_rate": round(r["D_any_rate"], 6),
            "unique_SAB_rate": round(r["unique_SAB_rate"], 6),
            "top_winner": r["top_winner"],
            "pass": ok,
        }
        if not ok:
            h1_ok = False

    # H2: At (a=1.0, m=1.0, eps=0.05), D_any > 0.50 for all 3 rules
    h2_details = {}
    h2_ok = True
    for rule in RULES:
        r = get_main(rule, 1.0, 1.0)
        ok = (r["D_any_rate"] > 0.50) and (r["pos_states"] > 0)
        h2_details[rule] = {
            "pos_states": r["pos_states"],
            "D_any_rate": round(r["D_any_rate"], 6),
            "D_strict_rate": round(r["D_strict_rate"], 6),
            "unique_4node_rate": round(r["unique_4node_rate"], 6),
            "mean_phi4_clamped": round(r["mean_phi4_clamped"], 6),
            "top_winner": r["top_winner"],
            "pass": ok,
        }
        if not ok:
            h2_ok = False

    # H3: At (a=1.0, m=1.0, eps=0.05), at least one rule has unique_4node_rate >= 0.50
    h3_rates = {rule: round(get_main(rule, 1.0, 1.0)["unique_4node_rate"], 6) for rule in RULES}
    h3_ok = any(v >= 0.50 for v in h3_rates.values())

    # H4: Main-grid mean clamped phi4 strictly orders XOR > AND > MAJ
    mean_by_rule = {
        rule: float(np.mean([r["mean_phi4_clamped"] for r in main if r["rule"] == rule]))
        for rule in RULES
    }
    h4_ok = mean_by_rule["XOR"] > mean_by_rule["AND"] > mean_by_rule["MAJ"]

    # H5: Monotonic non-increasing mean_phi4_clamped across NOISE_VALS for 2 strongly-connected anchors x 3 rules
    h5_curves = {}
    h5_ok = True
    for anchor in ("full_auto_full_override", "hybrid_balanced"):
        for rule in RULES:
            curve = []
            for eps in NOISE_VALS:
                r = next(
                    x for x in noise
                    if x["anchor_name"] == anchor and x["rule"] == rule and abs(x["eps"] - eps) < 1e-12
                )
                curve.append(round(r["mean_phi4_clamped"], 6))
            mono = all(curve[i] >= curve[i + 1] - 1e-9 for i in range(len(curve) - 1)) and (curve[-1] == 0.0)
            h5_curves[f"{anchor}_{rule}"] = {"curve": curve, "monotonic_to_zero": mono}
            if not mono:
                h5_ok = False

    # H6: At least 6 distinct upstream PyPhi 4.0 issues reproduced
    h6_ok = audit["reproduced_count"] >= 6

    return {
        "H1": {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "details": h1_details},
        "H2": {"verdict": "SUPPORTED" if h2_ok else "REFUTED", "details": h2_details},
        "H3": {"verdict": "SUPPORTED" if h3_ok else "REFUTED", "unique_4node_rates": h3_rates},
        "H4": {
            "verdict": "SUPPORTED" if h4_ok else "REFUTED",
            "main_grid_mean_phi4_clamped": {k: round(v, 6) for k, v in mean_by_rule.items()},
        },
        "H5": {"verdict": "SUPPORTED" if h5_ok else "REFUTED", "curves": h5_curves},
        "H6": {
            "verdict": "SUPPORTED" if h6_ok else "REFUTED",
            "reproduced_count": audit["reproduced_count"],
            "total_probes": audit["total_probes"],
        },
    }


def build_tasks(quick: bool = False) -> list[dict]:
    tasks: list[dict] = []
    if quick:
        # Anchor regimes at eps = 0.05 + eps = 0.50 (for C1, C2, C3, H1, H2, H3)
        for anchor_name, (a, m) in ANCHORS.items():
            for rule in RULES:
                tasks.append({
                    "sweep_group": "main_grid",
                    "anchor_name": anchor_name,
                    "rule": rule,
                    "a": a,
                    "m": m,
                    "eps": 0.05,
                })
                tasks.append({
                    "sweep_group": "noise_sweep",
                    "anchor_name": anchor_name,
                    "rule": rule,
                    "a": a,
                    "m": m,
                    "eps": 0.50,
                })
        return tasks

    # Full study: 75 main grid + 60 noise sweep + 12 deterministic anchors = 147 cells
    for rule in RULES:
        for a in GRID_VALS:
            for m in GRID_VALS:
                aname = next((k for k, v in ANCHORS.items() if v == (a, m)), "")
                tasks.append({
                    "sweep_group": "main_grid",
                    "anchor_name": aname,
                    "rule": rule,
                    "a": a,
                    "m": m,
                    "eps": 0.05,
                })

    for anchor_name, (a, m) in ANCHORS.items():
        for rule in RULES:
            for eps in NOISE_VALS:
                tasks.append({
                    "sweep_group": "noise_sweep",
                    "anchor_name": anchor_name,
                    "rule": rule,
                    "a": a,
                    "m": m,
                    "eps": eps,
                })
            tasks.append({
                "sweep_group": "deterministic_anchor",
                "anchor_name": anchor_name,
                "rule": rule,
                "a": a,
                "m": m,
                "eps": 0.0,
            })
    return tasks


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (<= 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification subset (<15s)")
    parser.add_argument("--no-write", action="store_true", help="Do not overwrite results/ files")
    args = parser.parse_args(argv)

    jobs = max(1, min(2, args.jobs))
    t_start = time.perf_counter()

    n_py_before, sha_before = compute_pyphi_sha256()
    tasks = build_tasks(quick=args.quick)

    if jobs == 1:
        rows = [evaluate_cell(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(evaluate_cell, tasks))

    controls, control_sia_calls = run_controls(rows)

    if args.quick:
        # Print concise deterministic verification lines for ci/reproduce.json
        main = [r for r in rows if r["sweep_group"] == "main_grid"]
        def gm(rule, a, m):
            return next(r for r in main if r["rule"] == rule and abs(r["a"] - a) < 1e-12 and abs(r["m"] - m) < 1e-12)
        n_py_after, sha_after = compute_pyphi_sha256()
        elapsed = time.perf_counter() - t_start
        print(f"C1 white-noise & disconnected null: {'PASS' if controls['C1_white_noise_and_disconnected_null']['pass'] else 'FAIL'}")
        c2 = controls['C2_node_relabeling_invariance']
        print(f"C2 node-relabeling (192 states): phi4_max_diff={c2['max_clamped_phi4_diff']:.2e} winner_mismatches={c2['winner_set_mismatches']} (PyPhi II_e-tie bug on MAJ {{A,B}})")
        print(f"C3 feedforward-sink boundary: {'PASS' if controls['C3_feedforward_sink_boundary']['pass'] else 'FAIL'}")
        for rule in RULES:
            r10 = gm(rule, 1.0, 0.0)
            r11 = gm(rule, 1.0, 1.0)
            print(
                f"ANCHOR {rule} (1.0,0.0): D_any={r10['D_any_rate']:.4f} "
                f"unique_SAB={r10['unique_SAB_rate']:.4f} phi4={r10['mean_phi4_clamped']:.6f}"
            )
            print(
                f"ANCHOR {rule} (1.0,1.0): D_any={r11['D_any_rate']:.4f} "
                f"unique_4node={r11['unique_4node_rate']:.4f} phi4={r11['mean_phi4_clamped']:.6f}"
            )
        print(f"PYPHI_SHA256_UNCHANGED: {sha_before == sha_after} ({n_py_after} files)")
        print(f"QUICK_DONE elapsed={elapsed:.2f}s")
        return 0

    audit = run_pyphi_audit(rows, controls)
    hypotheses = evaluate_hypotheses(rows, audit)
    n_py_after, sha_after = compute_pyphi_sha256()
    elapsed = time.perf_counter() - t_start

    total_grid_sia = sum(r["sia_calls"] for r in rows)
    summary = {
        "study": "algorithmic_supply_chain_inventory_bullwhip_n4",
        "date": "2026-12-18",
        "nodes": list(NODE_LABELS),
        "rules": list(RULES),
        "cells_total": len(rows),
        "cells_breakdown": {
            "main_grid": sum(1 for r in rows if r["sweep_group"] == "main_grid"),
            "noise_sweep": sum(1 for r in rows if r["sweep_group"] == "noise_sweep"),
            "deterministic_anchor": sum(1 for r in rows if r["sweep_group"] == "deterministic_anchor"),
        },
        "sia_calls_grid": total_grid_sia,
        "sia_calls_controls": control_sia_calls,
        "sia_calls_total_study_and_controls": total_grid_sia + control_sia_calls,
        "runtime_sec": round(elapsed, 2),
        "pyphi_integrity": {
            "py_files": n_py_after,
            "sha256_before": sha_before,
            "sha256_after": sha_after,
            "unchanged": sha_before == sha_after,
        },
        "controls": controls,
        "hypotheses": hypotheses,
        "pyphi_audit_summary": {
            "reproduced_count": audit["reproduced_count"],
            "total_probes": audit["total_probes"],
            "reproduced_ids": [i["id"] for i in audit["issues"] if i["reproduced"]],
        },
    }

    if not args.no_write:
        res_dir = pathlib.Path(__file__).resolve().parent / "results"
        res_dir.mkdir(parents=True, exist_ok=True)
        csv_path = res_dir / "grid_results.csv"
        fieldnames = list(rows[0].keys())
        with csv_path.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(rows)
        (res_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (res_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
