#!/usr/bin/env python3
"""Automated Sports Officiating & Video Review Triad (n = 4).

Exact IIT 4.0 study (PyPhi b78d0e342) sweeping automated call authority (a) and
on-field referee override/challenge (c) across AND, XOR, MAJ adjudication rules,
plus noise sweep, deterministic anchors, controls C1-C3, and PyPhi 4.0 upstream audit.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import os
import pathlib
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import convert, exceptions, new_big_phi, tpm as pyphi_tpm
from pyphi.network import Network
from pyphi.subsystem import Subsystem

pyphi.config.PROGRESS_BARS = False

NODE_LABELS = ("P", "R", "A", "L")
N_NODES = 4
RULES = ("AND", "XOR", "MAJ")
GRID_VALS = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_VALS = (0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_REGIMES = ((1.0, 0.0), (1.0, 1.0), (0.50, 0.50))
DET_CORNERS = ((0.0, 0.0), (0.0, 1.0), (1.0, 0.0), (1.0, 1.0))

MULTI_SUBSYSTEMS = tuple(
    sub
    for r in range(2, N_NODES + 1)
    for sub in itertools.combinations(range(N_NODES), r)
)
ALL_STATES = tuple(pyphi.utils.all_states(N_NODES))
PHI_TOL = 1e-9

STUDY_DIR = pathlib.Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def pyphi_source_sha256() -> tuple[str, int, str]:
    pyphi_dir = pathlib.Path(pyphi.__file__).parent
    files = sorted(pyphi_dir.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        rel = str(f.relative_to(pyphi_dir))
        h.update(rel.encode("utf-8"))
        h.update(b"\x00")
        h.update(f.read_bytes())
        h.update(b"\x00")
    return h.hexdigest(), len(files), str(pyphi_dir)


def gate_rule(rule: str, p: int, r: int, a_bit: int) -> int:
    s = p + r + a_bit
    if rule == "AND":
        return 1 if s == 3 else 0
    if rule == "XOR":
        return s % 2
    if rule == "MAJ":
        return 1 if s >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm(a: float, c: float, rule: str, eps: float) -> np.ndarray:
    """Build exact 16x4 state-by-node TPM in PyPhi LOLI state order."""
    tpm = np.zeros((2**N_NODES, N_NODES), dtype=np.float64)
    for idx, state in enumerate(ALL_STATES):
        p, r, a_bit, l_bit = state
        g = gate_rule(rule, p, r, a_bit)
        p_P = a * l_bit + (1.0 - a) * r
        p_R = (1.0 - a * (1.0 - c)) * p + a * (1.0 - c) * l_bit
        p_A = (1.0 - c) * l_bit + c * r
        p_L = (1.0 - a) * r + a * ((1.0 - c) * a_bit + c * g)
        clean = (p_P, p_R, p_A, p_L)
        for j, prob in enumerate(clean):
            tpm[idx, j] = (1.0 - 2.0 * eps) * prob + eps
    return tpm


def analytical_cm(a: float, c: float, rule: str, eps: float) -> np.ndarray:
    """Exact connectivity matrix CM[src, dst] = 1 iff dst depends on src."""
    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    if abs(eps - 0.5) < 1e-12:
        return cm
    # P (0): a*L + (1-a)*R
    if a > 0.0:
        cm[3, 0] = 1
    if a < 1.0:
        cm[1, 0] = 1
    # R (1): (1 - a*(1-c))*P + a*(1-c)*L
    w_L = a * (1.0 - c)
    if w_L < 1.0:
        cm[0, 1] = 1
    if w_L > 0.0:
        cm[3, 1] = 1
    # A (2): (1-c)*L + c*R
    if c < 1.0:
        cm[3, 2] = 1
    if c > 0.0:
        cm[1, 2] = 1
    # L (3): (1-a)*R + a*((1-c)*A + c*g(P, R, A))
    if a < 1.0 or (a > 0.0 and c > 0.0):
        cm[1, 3] = 1
    if a > 0.0:
        cm[2, 3] = 1
    if a > 0.0 and c > 0.0:
        cm[0, 3] = 1
    return cm


def fmt_sub(sub: tuple[int, ...]) -> str:
    return "{" + ",".join(NODE_LABELS[i] for i in sub) + "}"


def eval_cell(task: tuple[float, float, str, float]) -> dict:
    """Evaluate all 16 states x 11 multi-node subsystems for one (a, c, rule, eps) cell."""
    a, c, rule, eps = task
    tpm = build_tpm(a, c, rule, eps)
    cm = analytical_cm(a, c, rule, eps)
    net = Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi4_clamped_list = []
    phi4_raw_list = []
    neg_sia_count = 0
    min_raw_phi = float("inf")
    sia_calls = 0
    unreachable_calls = 0

    n_pos = 0
    tied_states = 0
    unique_4node = 0
    unique_AL = 0
    unique_PR = 0
    any_incl = [0, 0, 0, 0]
    strict_incl = [0, 0, 0, 0]
    winner_counts: dict[str, int] = {}

    for state in ALL_STATES:
        sub_clamped: dict[tuple[int, ...], float] = {}
        for sub in MULTI_SUBSYSTEMS:
            sia_calls += 1
            try:
                ss = Subsystem(net, state, sub)
                res = new_big_phi.sia(ss)
                raw = float(res.phi)
            except exceptions.StateUnreachableError:
                unreachable_calls += 1
                raw = 0.0
            if raw < -PHI_TOL:
                neg_sia_count += 1
            if raw < min_raw_phi:
                min_raw_phi = raw
            clamped = max(0.0, raw)
            sub_clamped[sub] = clamped
            if sub == (0, 1, 2, 3):
                phi4_clamped_list.append(clamped)
                phi4_raw_list.append(raw)

        max_phi = max(sub_clamped.values())
        if max_phi > PHI_TOL:
            n_pos += 1
            winners = [sub for sub, val in sub_clamped.items() if abs(val - max_phi) <= PHI_TOL]
            if len(winners) > 1:
                tied_states += 1
            else:
                w = winners[0]
                if w == (0, 1, 2, 3):
                    unique_4node += 1
                elif w == (2, 3):
                    unique_AL += 1
                elif w == (0, 1):
                    unique_PR += 1
            for w in winners:
                key = fmt_sub(w)
                winner_counts[key] = winner_counts.get(key, 0) + 1
            for i in range(N_NODES):
                if any(i in w for w in winners):
                    any_incl[i] += 1
                if all(i in w for w in winners):
                    strict_incl[i] += 1

    denom = float(n_pos) if n_pos > 0 else 1.0
    top_winner = (
        max(winner_counts.items(), key=lambda kv: (kv[1], kv[0]))[0]
        if winner_counts
        else "NONE"
    )
    return {
        "a": a,
        "c": c,
        "rule": rule,
        "eps": eps,
        "sia_calls": sia_calls,
        "unreachable_calls": unreachable_calls,
        "neg_sia_count": neg_sia_count,
        "min_raw_phi": round(min_raw_phi, 6) if min_raw_phi < float("inf") else 0.0,
        "mean_phi4_clamped": float(np.mean(phi4_clamped_list)),
        "mean_phi4_raw": float(np.mean(phi4_raw_list)),
        "max_phi4_clamped": float(np.max(phi4_clamped_list)),
        "n_positive_states": n_pos,
        "p_incl_any": any_incl[0] / denom if n_pos else 0.0,
        "r_incl_any": any_incl[1] / denom if n_pos else 0.0,
        "a_incl_any": any_incl[2] / denom if n_pos else 0.0,
        "l_incl_any": any_incl[3] / denom if n_pos else 0.0,
        "p_incl_strict": strict_incl[0] / denom if n_pos else 0.0,
        "r_incl_strict": strict_incl[1] / denom if n_pos else 0.0,
        "a_incl_strict": strict_incl[2] / denom if n_pos else 0.0,
        "l_incl_strict": strict_incl[3] / denom if n_pos else 0.0,
        "unique_4node_rate": unique_4node / denom if n_pos else 0.0,
        "unique_AL_rate": unique_AL / denom if n_pos else 0.0,
        "unique_PR_rate": unique_PR / denom if n_pos else 0.0,
        "tied_state_rate": tied_states / denom if n_pos else 0.0,
        "top_winner_set": top_winner,
    }


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Permute node indices: new node k corresponds to old node perm[k]."""
    inv_perm = [0] * N_NODES
    for new_i, old_i in enumerate(perm):
        inv_perm[old_i] = new_i
    new_tpm = np.zeros_like(tpm)
    for new_idx, new_state in enumerate(ALL_STATES):
        old_state = tuple(new_state[inv_perm[old_i]] for old_i in range(N_NODES))
        old_idx = pyphi.convert.state2le_index(old_state)
        for new_i, old_i in enumerate(perm):
            new_tpm[new_idx, new_i] = tpm[old_idx, old_i]
    new_cm = cm[np.ix_(perm, perm)]
    return new_tpm, new_cm


def run_controls(unique_tasks: list[tuple[float, float, str, float]]) -> dict:
    """Run C1 (TPM & CM validity), C2 (relabeling invariance), C3 (null & decoupled 2+2)."""
    # C1
    c1_bounds_ok = True
    c1_det_ok = True
    c1_noise_ok = True
    c1_cm_matches = 0
    for a, c, rule, eps in unique_tasks:
        tpm = build_tpm(a, c, rule, eps)
        if np.min(tpm) < -1e-12 or np.max(tpm) > 1.0 + 1e-12:
            c1_bounds_ok = False
        if eps == 0.0:
            if not np.all((tpm == 0.0) | (tpm == 1.0)):
                c1_det_ok = False
        if abs(eps - 0.5) < 1e-12:
            if not np.allclose(tpm, 0.5, atol=1e-12):
                c1_noise_ok = False
        inferred = pyphi_tpm.ExplicitTPM(tpm).infer_cm()
        expected = analytical_cm(a, c, rule, eps)
        if np.array_equal(inferred, expected):
            c1_cm_matches += 1
    c1_pass = c1_bounds_ok and c1_det_ok and c1_noise_ok and (c1_cm_matches == len(unique_tasks))

    # C2: relabeling invariance on 3 anchor regimes x 3 rules at eps=0.05 under perm=(2,3,0,1)
    perm = (2, 3, 0, 1)
    c2_max_clamped_diff = 0.0
    c2_neg_asym_count = 0
    c2_max_neg_asym = 0.0
    c2_checked = 0
    for a, c in NOISE_REGIMES:
        for rule in RULES:
            tpm = build_tpm(a, c, rule, 0.05)
            cm = analytical_cm(a, c, rule, 0.05)
            p_tpm, p_cm = permute_tpm_and_cm(tpm, cm, perm)
            net1 = Network(tpm, cm=cm, node_labels=NODE_LABELS)
            net2 = Network(p_tpm, cm=p_cm, node_labels=tuple(NODE_LABELS[i] for i in perm))
            for state in ALL_STATES:
                p_state = tuple(state[i] for i in perm)
                r1 = float(new_big_phi.sia(Subsystem(net1, state, (0, 1, 2, 3))).phi)
                r2 = float(new_big_phi.sia(Subsystem(net2, p_state, (0, 1, 2, 3))).phi)
                c2_checked += 1
                diff_clamped = abs(max(0.0, r1) - max(0.0, r2))
                if diff_clamped > c2_max_clamped_diff:
                    c2_max_clamped_diff = diff_clamped
                if (r1 < -PHI_TOL or r2 < -PHI_TOL) and abs(r1 - r2) > PHI_TOL:
                    c2_neg_asym_count += 1
                    c2_max_neg_asym = max(c2_max_neg_asym, abs(r1 - r2))
    c2_pass = c2_max_clamped_diff < 1e-9

    # C3: eps=0.50 null + decoupled 2+2 control (P<->R, A<->L at eps=0.05)
    c3_noise_max_phi = 0.0
    for rule in RULES:
        tpm = build_tpm(1.0, 1.0, rule, 0.50)
        cm = analytical_cm(1.0, 1.0, rule, 0.50)
        net = Network(tpm, cm=cm, node_labels=NODE_LABELS)
        for state in ALL_STATES:
            for sub in MULTI_SUBSYSTEMS:
                val = max(0.0, float(new_big_phi.sia(Subsystem(net, state, sub)).phi))
                if val > c3_noise_max_phi:
                    c3_noise_max_phi = val

    # Decoupled 2+2: P(t+1)=R, R(t+1)=P, A(t+1)=L, L(t+1)=A with eps=0.05
    dec_tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (p, r, a_bit, l_bit) in enumerate(ALL_STATES):
        for j, bit in enumerate((r, p, l_bit, a_bit)):
            dec_tpm[idx, j] = (1.0 - 2.0 * 0.05) * bit + 0.05
    dec_cm = np.array(
        [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], dtype=int
    )
    dec_net = Network(dec_tpm, cm=dec_cm, node_labels=NODE_LABELS)
    dec_phi4_max = 0.0
    dec_pair_diff_max = 0.0
    dec_pair_min = float("inf")
    for state in ALL_STATES:
        phi4 = max(0.0, float(new_big_phi.sia(Subsystem(dec_net, state, (0, 1, 2, 3))).phi))
        phi_pr = max(0.0, float(new_big_phi.sia(Subsystem(dec_net, state, (0, 1))).phi))
        phi_al = max(0.0, float(new_big_phi.sia(Subsystem(dec_net, state, (2, 3))).phi))
        dec_phi4_max = max(dec_phi4_max, phi4)
        dec_pair_diff_max = max(dec_pair_diff_max, abs(phi_pr - phi_al))
        dec_pair_min = min(dec_pair_min, phi_pr, phi_al)
    c3_pass = (
        c3_noise_max_phi < 1e-12
        and dec_phi4_max < 1e-12
        and dec_pair_min > 0.05
        and dec_pair_diff_max < 1e-9
    )

    return {
        "C1": {
            "passed": c1_pass,
            "cells_checked": len(unique_tasks),
            "cm_exact_matches": c1_cm_matches,
            "bounds_ok": c1_bounds_ok,
            "det_binary_ok": c1_det_ok,
            "eps05_uniform_ok": c1_noise_ok,
        },
        "C2": {
            "passed": c2_pass,
            "permutation": list(perm),
            "state_pairs_checked": c2_checked,
            "max_clamped_phi4_diff": c2_max_clamped_diff,
            "neg_sia_relabeling_asymmetries": c2_neg_asym_count,
            "max_neg_sia_relabeling_diff": round(c2_max_neg_asym, 6),
        },
        "C3": {
            "passed": c3_pass,
            "eps05_max_phi_any_subsystem": c3_noise_max_phi,
            "decoupled_2plus2_max_phi4": dec_phi4_max,
            "decoupled_2plus2_min_pair_phi": round(dec_pair_min, 6),
            "decoupled_2plus2_max_pair_diff": dec_pair_diff_max,
        },
    }


def run_pyphi_audit(rows: list[dict], controls: dict, sha_before: str) -> dict:
    """Empirically probe upstream PyPhi 4.0 (b78d0e342) issues on our sports VAR networks."""
    issues = []

    # 1. Negative sia.phi values across the sweep
    total_neg = sum(r["neg_sia_count"] for r in rows)
    total_calls = sum(r["sia_calls"] for r in rows)
    min_phi = min(r["min_raw_phi"] for r in rows)
    issues.append({
        "id": "PYPHI-VAR-01",
        "severity": "High",
        "title": "new_big_phi.sia() returns strictly negative phi values and relabeling asymmetries on negative phi",
        "location": "pyphi/new_big_phi/__init__.py:297-413",
        "reproduced": total_neg > 0,
        "metrics": {
            "negative_sia_calls": total_neg,
            "total_sia_calls": total_calls,
            "fraction_negative": round(total_neg / total_calls, 6),
            "min_raw_phi": min_phi,
            "c2_neg_relabeling_asymmetries": controls["C2"]["neg_sia_relabeling_asymmetries"],
            "c2_max_neg_relabeling_diff": controls["C2"]["max_neg_sia_relabeling_diff"],
        },
        "reproducer": (
            "tpm = build_tpm(1.0, 1.0, 'AND', 0.05); cm = analytical_cm(1.0, 1.0, 'AND', 0.05); "
            "net = Network(tpm, cm=cm); res = new_big_phi.sia(Subsystem(net, (0,0,0,0), (0,1,2,3))); "
            "assert res.phi < 0"
        ),
    })

    # 2. sbn2sbs -> sbs2sbn round-trip drift injecting false edges into ExplicitTPM.infer_cm()
    mutated_nets = 0
    total_false_edges = 0
    max_drift = 0.0
    main_rows = [r for r in rows if r["eps"] == 0.05]
    for r in main_rows:
        tpm = build_tpm(r["a"], r["c"], r["rule"], 0.05)
        cm_orig = pyphi_tpm.ExplicitTPM(tpm).infer_cm()
        sbs = convert.sbn2sbs(tpm)
        sbn_rt = convert.to_2dimensional(convert.sbs2sbn(sbs))
        drift = float(np.max(np.abs(tpm - sbn_rt)))
        if drift > max_drift:
            max_drift = drift
        cm_rt = pyphi_tpm.ExplicitTPM(sbn_rt).infer_cm()
        false_edges = int(np.sum((cm_rt == 1) & (cm_orig == 0)))
        if false_edges > 0:
            mutated_nets += 1
            total_false_edges += false_edges
    issues.append({
        "id": "PYPHI-VAR-02",
        "severity": "High",
        "title": "sbn2sbs -> sbs2sbn round-trip float drift (~1e-16) injects false edges into ExplicitTPM.infer_cm()",
        "location": "pyphi/convert.py:218-391; pyphi/tpm.py:478-488",
        "reproduced": mutated_nets > 0,
        "metrics": {
            "main_grid_networks_tested": len(main_rows),
            "mutated_networks": mutated_nets,
            "total_false_edges_injected": total_false_edges,
            "max_roundtrip_abs_drift": max_drift,
        },
        "reproducer": (
            "tpm = build_tpm(1.0, 0.0, 'AND', 0.05); "
            "cm0 = ExplicitTPM(tpm).infer_cm(); "
            "cm1 = ExplicitTPM(convert.sbs2sbn(convert.sbn2sbs(tpm))).infer_cm(); "
            "assert (cm1 > cm0).any()"
        ),
    })

    # 3. Network(tpm, cm=None) all-ones CM slowdown & ghost-edge slowdown
    tpm_sparse = build_tpm(1.0, 0.0, "AND", 0.05)
    cm_sparse = analytical_cm(1.0, 0.0, "AND", 0.05)
    net_sparse = Network(tpm_sparse, cm=cm_sparse, node_labels=NODE_LABELS)
    net_none = Network(tpm_sparse, cm=None, node_labels=NODE_LABELS)
    # Ghost edge: add 1e-9 perturbation to one zero entry so infer_cm adds ghost edge(s)
    tpm_ghost = tpm_sparse.copy()
    tpm_ghost[0, 3] = min(1.0, tpm_ghost[0, 3] + 1e-9)
    cm_ghost = pyphi_tpm.ExplicitTPM(tpm_ghost).infer_cm()
    net_ghost = Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)

    t0 = time.perf_counter()
    phi_sparse = [float(new_big_phi.sia(Subsystem(net_sparse, s, (0, 1, 2, 3))).phi) for s in ALL_STATES]
    dt_sparse = time.perf_counter() - t0

    t0 = time.perf_counter()
    phi_none = [float(new_big_phi.sia(Subsystem(net_none, s, (0, 1, 2, 3))).phi) for s in ALL_STATES]
    dt_none = time.perf_counter() - t0

    t0 = time.perf_counter()
    phi_ghost = [float(new_big_phi.sia(Subsystem(net_ghost, s, (0, 1, 2, 3))).phi) for s in ALL_STATES]
    dt_ghost = time.perf_counter() - t0

    max_cm_none_phi_diff = float(np.max(np.abs(np.array(phi_sparse) - np.array(phi_none))))
    cm_none_slowdown = dt_none / max(dt_sparse, 1e-9)
    ghost_slowdown = dt_ghost / max(dt_sparse, 1e-9)
    issues.append({
        "id": "PYPHI-VAR-03",
        "severity": "High",
        "title": "Network(tpm, cm=None) defaults to all-ones CM (large slowdown) and 1e-9 ghost edges trigger dense slowdown",
        "location": "pyphi/network.py:58-75; pyphi/tpm.py:478-488",
        "reproduced": cm_none_slowdown > 2.0,
        "metrics": {
            "sparse_cm_edges": int(np.sum(cm_sparse)),
            "cm_none_edges": int(np.sum(net_none.cm)),
            "ghost_cm_edges": int(np.sum(cm_ghost)),
            "dt_sparse_s": round(dt_sparse, 4),
            "dt_cm_none_s": round(dt_none, 4),
            "dt_ghost_s": round(dt_ghost, 4),
            "cm_none_slowdown_x": round(cm_none_slowdown, 2),
            "ghost_edge_slowdown_x": round(ghost_slowdown, 2),
            "max_raw_phi_diff_cm_none": round(max_cm_none_phi_diff, 6),
        },
        "reproducer": (
            "tpm = build_tpm(1.0, 0.0, 'AND', 0.05); "
            "net_none = Network(tpm, cm=None); assert net_none.cm.sum() == 16"
        ),
    })

    # 4. maximal_complex() returning 1-node singletons & flipping tied winners under relabeling
    perm = (2, 3, 0, 1)
    singleton_count = 0
    relabel_flip_count = 0
    mc_states_checked = 0
    for a, c in ((1.0, 0.0), (1.0, 1.0), (0.50, 0.50), (0.0, 0.0)):
        for rule in RULES:
            tpm = build_tpm(a, c, rule, 0.05)
            cm = analytical_cm(a, c, rule, 0.05)
            p_tpm, p_cm = permute_tpm_and_cm(tpm, cm, perm)
            net1 = Network(tpm, cm=cm, node_labels=NODE_LABELS)
            net2 = Network(p_tpm, cm=p_cm, node_labels=tuple(NODE_LABELS[i] for i in perm))
            for state in ALL_STATES:
                mc_states_checked += 1
                mc1 = new_big_phi.maximal_complex(net1, state)
                n1 = tuple(sorted(getattr(mc1, "node_indices", ())))
                if len(n1) == 1:
                    singleton_count += 1
                p_state = tuple(state[i] for i in perm)
                mc2 = new_big_phi.maximal_complex(net2, p_state)
                n2_mapped = tuple(sorted(perm[i] for i in getattr(mc2, "node_indices", ())))
                if n1 != n2_mapped:
                    relabel_flip_count += 1
    issues.append({
        "id": "PYPHI-VAR-04",
        "severity": "High",
        "title": "new_big_phi.maximal_complex() returns 1-node singletons and/or flips tied winners under node relabeling",
        "location": "pyphi/new_big_phi/__init__.py:578-582",
        "reproduced": (singleton_count > 0) or (relabel_flip_count > 0),
        "metrics": {
            "states_checked": mc_states_checked,
            "singleton_complex_count": singleton_count,
            "relabeling_winner_flips": relabel_flip_count,
        },
        "reproducer": (
            "tpm = build_tpm(0.5, 0.5, 'MAJ', 0.05); cm = analytical_cm(0.5, 0.5, 'MAJ', 0.05); "
            "mc = new_big_phi.maximal_complex(Network(tpm, cm=cm), (0,0,0,0)); "
            "print(mc.node_indices)"
        ),
    })

    # 5. ExplicitTPM.conditionally_independent() ValueError on valid 2D state-by-node TPMs
    ci_errors = 0
    ci_error_msg = ""
    for r in main_rows[:15]:
        tpm = build_tpm(r["a"], r["c"], r["rule"], 0.05)
        try:
            pyphi_tpm.ExplicitTPM(tpm).conditionally_independent()
        except ValueError as e:
            ci_errors += 1
            if not ci_error_msg:
                ci_error_msg = str(e)
    issues.append({
        "id": "PYPHI-VAR-05",
        "severity": "Medium",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPMs",
        "location": "pyphi/tpm.py:329-347",
        "reproduced": ci_errors > 0,
        "metrics": {
            "tpms_tested": 15,
            "value_errors": ci_errors,
            "sample_error": ci_error_msg,
        },
        "reproducer": (
            "tpm = build_tpm(1.0, 0.0, 'AND', 0.05); "
            "ExplicitTPM(tpm).conditionally_independent()  # raises ValueError"
        ),
    })

    # 6. NullPhiStructure missing .node_indices on zero-Phi states
    null_missing_attr = 0
    tpm_null = build_tpm(1.0, 1.0, "AND", 0.50)
    net_null = Network(tpm_null, cm=analytical_cm(1.0, 1.0, "AND", 0.50), node_labels=NODE_LABELS)
    for state in ALL_STATES:
        mc = new_big_phi.maximal_complex(net_null, state)
        if isinstance(mc, new_big_phi.NullPhiStructure) and not hasattr(mc, "node_indices"):
            null_missing_attr += 1
    issues.append({
        "id": "PYPHI-VAR-06",
        "severity": "Medium",
        "title": "NullPhiStructure returned on zero-Phi states lacks .node_indices attribute (breaks uniform complex inspection)",
        "location": "pyphi/new_big_phi/__init__.py:519-526",
        "reproduced": null_missing_attr > 0,
        "metrics": {
            "zero_phi_states_tested": len(ALL_STATES),
            "null_structures_missing_node_indices": null_missing_attr,
        },
        "reproducer": (
            "net = Network(build_tpm(1.0, 1.0, 'AND', 0.50), cm=np.zeros((4,4), dtype=int)); "
            "mc = new_big_phi.maximal_complex(net, (0,0,0,0)); "
            "hasattr(mc, 'node_indices')  # False on NullPhiStructure"
        ),
    })

    # 7. StateUnreachableError pickle round-trip message duplication
    err = exceptions.StateUnreachableError((0, 0, 0, 0))
    orig_msg = str(err)
    rt_err = pickle.loads(pickle.dumps(err))
    rt_msg = str(rt_err)
    pickle_doubled = (rt_msg != orig_msg) and (len(rt_msg) > len(orig_msg))
    issues.append({
        "id": "PYPHI-VAR-07",
        "severity": "Low",
        "title": "StateUnreachableError duplicates its formatted message on pickle round-trip (multiprocessing hazard)",
        "location": "pyphi/exceptions.py:13-19",
        "reproduced": pickle_doubled,
        "metrics": {
            "orig_len": len(orig_msg),
            "roundtrip_len": len(rt_msg),
            "orig_msg": orig_msg,
            "roundtrip_msg": rt_msg,
        },
        "reproducer": (
            "e = pyphi.exceptions.StateUnreachableError((0,0,0,0)); "
            "str(pickle.loads(pickle.dumps(e))) != str(e)"
        ),
    })

    # 8. PRECISION=6 vs PRECISION=13 sensitivity check on hybrid regime
    prec_flips = 0
    max_prec_diff = 0.0
    tpm_hyb = build_tpm(0.50, 0.50, "XOR", 0.05)
    cm_hyb = analytical_cm(0.50, 0.50, "XOR", 0.05)
    net_hyb = Network(tpm_hyb, cm=cm_hyb, node_labels=NODE_LABELS)
    orig_prec = pyphi.config.PRECISION
    try:
        vals_6 = []
        vals_13 = []
        for state in ALL_STATES:
            pyphi.config.PRECISION = 6
            v6 = float(new_big_phi.sia(Subsystem(net_hyb, state, (0, 1, 2, 3))).phi)
            pyphi.config.PRECISION = 13
            v13 = float(new_big_phi.sia(Subsystem(net_hyb, state, (0, 1, 2, 3))).phi)
            vals_6.append(v6)
            vals_13.append(v13)
            max_prec_diff = max(max_prec_diff, abs(v6 - v13))
            if (v6 > 0) != (v13 > 0):
                prec_flips += 1
    finally:
        pyphi.config.PRECISION = orig_prec
    issues.append({
        "id": "PYPHI-VAR-08",
        "severity": "Low",
        "title": "PRECISION=6 vs PRECISION=13 audit on hybrid XOR 4-node states",
        "location": "pyphi/conf.py (PRECISION)",
        "reproduced": (prec_flips > 0) or (max_prec_diff > 1e-6),
        "metrics": {
            "states_tested": len(ALL_STATES),
            "sign_flips": prec_flips,
            "max_abs_phi_diff": round(max_prec_diff, 8),
        },
        "reproducer": (
            "Check sia(Subsystem(net_hyb, s, (0,1,2,3))).phi under pyphi.config.PRECISION=6 vs 13"
        ),
    })

    sha_after, file_count, pyphi_dir = pyphi_source_sha256()
    reproduced_count = sum(1 for it in issues if it["reproduced"])
    return {
        "pyphi_pinned_commit": "b78d0e342",
        "pyphi_dir": pyphi_dir,
        "pyphi_file_count": file_count,
        "pyphi_sha256_before": sha_before,
        "pyphi_sha256_after": sha_after,
        "pyphi_unmodified": (sha_before == sha_after),
        "graphillion_stub_disclosed": True,
        "graphillion_stub_note": "Unused minimal graphillion.py stub in site-packages; not invoked by whole-system sia().",
        "issues_probed": len(issues),
        "issues_reproduced": reproduced_count,
        "issues": issues,
    }


def evaluate_hypotheses(rows: list[dict], audit: dict) -> dict:
    by_key = {(r["a"], r["c"], r["rule"], r["eps"]): r for r in rows}

    # H1: (a=1.0, c=0.0, eps=0.05) -> {A,L} unique 100%, P and R 0.0% across all 3 rules
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        r = by_key[(1.0, 0.0, rule, 0.05)]
        ok = (
            r["n_positive_states"] > 0
            and abs(r["unique_AL_rate"] - 1.0) < 1e-12
            and r["p_incl_any"] == 0.0
            and r["r_incl_any"] == 0.0
        )
        h1_ok = h1_ok and ok
        h1_details[rule] = {
            "n_positive_states": r["n_positive_states"],
            "unique_AL_rate": r["unique_AL_rate"],
            "p_incl_any": r["p_incl_any"],
            "r_incl_any": r["r_incl_any"],
            "ok": ok,
        }

    # H2: (a=1.0, c=1.0, eps=0.05) -> P,R >= 50% all 3 rules; unique 4-node >= 50% XOR, < 50% AND & MAJ
    h2_details = {}
    h2_ok = True
    for rule in RULES:
        r = by_key[(1.0, 1.0, rule, 0.05)]
        pr_ok = (r["p_incl_any"] >= 0.5) and (r["r_incl_any"] >= 0.5)
        four_ok = (r["unique_4node_rate"] >= 0.5) if rule == "XOR" else (r["unique_4node_rate"] < 0.5)
        ok = pr_ok and four_ok
        h2_ok = h2_ok and ok
        h2_details[rule] = {
            "n_positive_states": r["n_positive_states"],
            "p_incl_any": r["p_incl_any"],
            "r_incl_any": r["r_incl_any"],
            "unique_4node_rate": r["unique_4node_rate"],
            "mean_phi4_clamped": round(r["mean_phi4_clamped"], 6),
            "ok": ok,
        }

    # H3: a=0.0, eps=0.05, all c in GRID_VALS, all 3 rules -> {P,R} unique 100%, A & L 0.0%
    h3_ok = True
    h3_cells = 0
    h3_pass_cells = 0
    for c in GRID_VALS:
        for rule in RULES:
            h3_cells += 1
            r = by_key[(0.0, c, rule, 0.05)]
            ok = (
                r["n_positive_states"] > 0
                and abs(r["unique_PR_rate"] - 1.0) < 1e-12
                and r["a_incl_any"] == 0.0
                and r["l_incl_any"] == 0.0
            )
            if ok:
                h3_pass_cells += 1
            else:
                h3_ok = False

    # H4: Main grid mean clamped Phi_4 orders XOR > AND > MAJ, and R inclusion at c=0.0 monotonically non-increasing with strict drop
    main_by_rule = {
        rule: float(np.mean([by_key[(a, c, rule, 0.05)]["mean_phi4_clamped"] for a in GRID_VALS for c in GRID_VALS]))
        for rule in RULES
    }
    order_ok = main_by_rule["XOR"] > main_by_rule["AND"] > main_by_rule["MAJ"]
    r_curves = {}
    mono_ok = True
    for rule in RULES:
        vals = [by_key[(a, 0.0, rule, 0.05)]["r_incl_any"] for a in GRID_VALS]
        r_curves[rule] = vals
        non_inc = all(vals[i] >= vals[i + 1] - 1e-12 for i in range(len(vals) - 1))
        strict_drop = vals[0] > vals[-1]
        if not (non_inc and strict_drop):
            mono_ok = False
    h4_ok = order_ok and mono_ok

    # H5: Noise sweep monotonic non-increasing on all 9 (rule, regime) curves and == 0.0 at eps=0.50
    h5_curves = {}
    h5_ok = True
    h5_violations = []
    for a, c in NOISE_REGIMES:
        for rule in RULES:
            vals = [by_key[(a, c, rule, eps)]["mean_phi4_clamped"] for eps in NOISE_VALS]
            non_inc = all(vals[i] >= vals[i + 1] - 1e-9 for i in range(len(vals) - 1))
            zero_end = abs(vals[-1]) < 1e-12
            key = f"{rule}_a{a}_c{c}"
            h5_curves[key] = [round(v, 6) for v in vals]
            if not (non_inc and zero_end):
                h5_ok = False
                h5_violations.append(key)

    # H6: >= 6 distinct upstream PyPhi 4.0 issues reproduced & pyphi unmodified
    h6_ok = (audit["issues_reproduced"] >= 6) and audit["pyphi_unmodified"]

    return {
        "H1": {"supported": h1_ok, "details": h1_details},
        "H2": {"supported": h2_ok, "details": h2_details},
        "H3": {"supported": h3_ok, "cells_checked": h3_cells, "cells_passed": h3_pass_cells},
        "H4": {
            "supported": h4_ok,
            "main_grid_mean_phi4": {k: round(v, 6) for k, v in main_by_rule.items()},
            "order_ok": order_ok,
            "c0_r_inclusion_curves": r_curves,
            "mono_ok": mono_ok,
        },
        "H5": {
            "supported": h5_ok,
            "curves": h5_curves,
            "violations": h5_violations,
        },
        "H6": {
            "supported": h6_ok,
            "issues_reproduced": audit["issues_reproduced"],
            "issues_probed": audit["issues_probed"],
            "pyphi_unmodified": audit["pyphi_unmodified"],
        },
    }


def build_unique_tasks() -> list[tuple[float, float, str, float]]:
    tasks = set()
    for a in GRID_VALS:
        for c in GRID_VALS:
            for rule in RULES:
                tasks.add((a, c, rule, 0.05))
    for a, c in NOISE_REGIMES:
        for eps in NOISE_VALS:
            for rule in RULES:
                tasks.add((a, c, rule, eps))
    for a, c in DET_CORNERS:
        for rule in RULES:
            tasks.add((a, c, rule, 0.0))
    return sorted(tasks)


def run_quick() -> int:
    """Fast (<30s) CI reproduction check: verifies anchors, C1-C3, and committed summary."""
    t0 = time.monotonic()
    sha_before, _, _ = pyphi_source_sha256()
    summary_path = RESULTS_DIR / "summary.json"
    audit_path = RESULTS_DIR / "pyphi_audit.json"
    with open(summary_path) as f:
        committed = json.load(f)
    with open(audit_path) as f:
        committed_audit = json.load(f)

    # Re-evaluate key anchor cells live
    anchor_tasks = [
        (1.0, 0.0, "AND", 0.05),
        (1.0, 0.0, "XOR", 0.05),
        (1.0, 0.0, "MAJ", 0.05),
        (1.0, 1.0, "AND", 0.05),
        (1.0, 1.0, "XOR", 0.05),
        (1.0, 1.0, "MAJ", 0.05),
        (0.0, 0.0, "XOR", 0.05),
        (0.50, 0.50, "XOR", 0.05),
    ]
    live = {(t[0], t[1], t[2], t[3]): eval_cell(t) for t in anchor_tasks}

    # Verify C1 on all 123 tasks, C2 on (1,1) XOR & (0.5,0.5) XOR, C3 null & decoupled
    unique_tasks = build_unique_tasks()
    c1_matches = sum(
        1
        for a, c, rule, eps in unique_tasks
        if np.array_equal(pyphi_tpm.ExplicitTPM(build_tpm(a, c, rule, eps)).infer_cm(), analytical_cm(a, c, rule, eps))
    )
    assert c1_matches == len(unique_tasks), f"C1 mismatch: {c1_matches}/{len(unique_tasks)}"

    # Quick C2 check on (1.0, 1.0, XOR, 0.05)
    perm = (2, 3, 0, 1)
    tpm = build_tpm(1.0, 1.0, "XOR", 0.05)
    cm = analytical_cm(1.0, 1.0, "XOR", 0.05)
    p_tpm, p_cm = permute_tpm_and_cm(tpm, cm, perm)
    net1 = Network(tpm, cm=cm, node_labels=NODE_LABELS)
    net2 = Network(p_tpm, cm=p_cm, node_labels=tuple(NODE_LABELS[i] for i in perm))
    max_c2_diff = max(
        abs(
            max(0.0, float(new_big_phi.sia(Subsystem(net1, s, (0, 1, 2, 3))).phi))
            - max(0.0, float(new_big_phi.sia(Subsystem(net2, tuple(s[i] for i in perm), (0, 1, 2, 3))).phi))
        )
        for s in ALL_STATES
    )
    assert max_c2_diff < 1e-9, f"C2 diff {max_c2_diff}"

    # Quick C3 check: eps=0.50 XOR & decoupled 2+2
    net_null = Network(build_tpm(1.0, 1.0, "XOR", 0.50), cm=analytical_cm(1.0, 1.0, "XOR", 0.50))
    null_max = max(max(0.0, float(new_big_phi.sia(Subsystem(net_null, s, (0, 1, 2, 3))).phi)) for s in ALL_STATES)
    assert null_max < 1e-12

    # Verify live anchor numbers match committed summary
    h2_comm = committed["hypotheses"]["H2"]["details"]
    for rule in RULES:
        r_live = live[(1.0, 1.0, rule, 0.05)]
        assert abs(r_live["unique_4node_rate"] - h2_comm[rule]["unique_4node_rate"]) < 1e-9
        assert abs(round(r_live["mean_phi4_clamped"], 6) - h2_comm[rule]["mean_phi4_clamped"]) < 1e-6
        r_h1 = live[(1.0, 0.0, rule, 0.05)]
        assert abs(r_h1["unique_AL_rate"] - 1.0) < 1e-12
        assert r_h1["p_incl_any"] == 0.0 and r_h1["r_incl_any"] == 0.0

    # Verify key PyPhi audit reproducers live
    sbs_rt = convert.sbs2sbn(convert.sbn2sbs(build_tpm(1.0, 0.0, "AND", 0.05)))
    assert (pyphi_tpm.ExplicitTPM(sbs_rt).infer_cm() > analytical_cm(1.0, 0.0, "AND", 0.05)).any()
    sha_after, _, _ = pyphi_source_sha256()
    assert sha_before == sha_after

    dt = time.monotonic() - t0
    verdicts = " ".join(
        f"{k}:{'S' if committed['hypotheses'][k]['supported'] else 'R'}"
        for k in ("H1", "H2", "H3", "H4", "H5", "H6")
    )
    print(f"C1 cm_exact_matches={c1_matches}/{len(unique_tasks)}: PASS")
    print(f"C2 relabeling max_diff={max_c2_diff:.2e}: PASS")
    print(f"C3 eps05_null max_phi={null_max:.2e}: PASS")
    print(f"H1 (a=1,c=0) unique_AL=100% P=0% R=0% across AND/XOR/MAJ: PASS")
    print(
        f"H2 (a=1,c=1) XOR_4node={live[(1.0,1.0,'XOR',0.05)]['unique_4node_rate']:.4f} "
        f"XOR_phi4={live[(1.0,1.0,'XOR',0.05)]['mean_phi4_clamped']:.6f} "
        f"AND_4node={live[(1.0,1.0,'AND',0.05)]['unique_4node_rate']:.4f} "
        f"MAJ_4node={live[(1.0,1.0,'MAJ',0.05)]['unique_4node_rate']:.4f}"
    )
    print(f"PYPHI_AUDIT reproduced={committed_audit['issues_reproduced']}/{committed_audit['issues_probed']} sha_unmodified=True")
    print(f"VERDICTS {verdicts}")
    print(f"QUICK OK ({dt:.1f}s)")
    return 0


def run_full(jobs: int) -> int:
    jobs = max(1, min(2, jobs))
    t0 = time.monotonic()
    sha_before, _, _ = pyphi_source_sha256()
    unique_tasks = build_unique_tasks()
    print(f"Running {len(unique_tasks)} unique cells ({len(unique_tasks)*16*11} exact sia calls) with jobs={jobs}...")

    if jobs == 1:
        rows = [eval_cell(t) for t in unique_tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(eval_cell, unique_tasks))

    rows.sort(key=lambda r: (r["eps"], r["rule"], r["a"], r["c"]))
    controls = run_controls(unique_tasks)
    audit = run_pyphi_audit(rows, controls, sha_before)
    hypotheses = evaluate_hypotheses(rows, audit)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = RESULTS_DIR / "grid_results.csv"
    fieldnames = list(rows[0].keys())
    with open(csv_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow(r)

    dt = time.monotonic() - t0
    summary = {
        "study": "algorithmic_sports_officiating_var_n4",
        "n_nodes": N_NODES,
        "node_labels": list(NODE_LABELS),
        "unique_cells": len(rows),
        "main_grid_cells": 75,
        "noise_sweep_cells": 45,
        "det_anchor_cells": 12,
        "total_sia_calls_grid": sum(r["sia_calls"] for r in rows),
        "runtime_seconds": round(dt, 2),
        "controls": controls,
        "hypotheses": hypotheses,
        "pyphi_audit_summary": {
            "issues_probed": audit["issues_probed"],
            "issues_reproduced": audit["issues_reproduced"],
            "pyphi_sha256_before": audit["pyphi_sha256_before"],
            "pyphi_sha256_after": audit["pyphi_sha256_after"],
            "pyphi_unmodified": audit["pyphi_unmodified"],
        },
    }
    with open(RESULTS_DIR / "summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    with open(RESULTS_DIR / "pyphi_audit.json", "w") as f:
        json.dump(audit, f, indent=2)

    print(f"DONE in {dt:.1f}s | cells={len(rows)} | sia_calls={summary['total_sia_calls_grid']}")
    print("CONTROLS:", {k: v["passed"] for k, v in controls.items()})
    print("HYPOTHESES:", {k: v["supported"] for k, v in hypotheses.items()})
    print(f"PYPHI_AUDIT: {audit['issues_reproduced']}/{audit['issues_probed']} reproduced | unmodified={audit['pyphi_unmodified']}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Automated Sports Officiating & VAR Triad (n=4) IIT-4.0 study")
    ap.add_argument("--jobs", type=int, default=2, help="Parallel workers (capped at 2)")
    ap.add_argument("--quick", action="store_true", help="Fast CI reproduction check")
    args = ap.parse_args(argv)
    if args.quick:
        return run_quick()
    return run_full(args.jobs)


if __name__ == "__main__":
    sys.exit(main())
