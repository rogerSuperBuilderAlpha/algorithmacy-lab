#!/usr/bin/env python3
"""Exact IIT 4.0 study: Two-Step Delayed Governance Pipeline (n = 5).

Models a 5-node temporal-delay architecture {H, A, M1, M2, O} where M1 and M2
act as 1-step and 2-step state-holding memory registers (audit log / delayed
feedback buffer) between algorithmic intermediary A and human governor H.

Usage:
    /workspace/obgs-venv/bin/python studies/feedback_delay_memory_register_n5/run_study.py --jobs 2
    /workspace/obgs-venv/bin/python studies/feedback_delay_memory_register_n5/run_study.py --quick
"""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import itertools
import json
import pickle
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import numpy as np
import pyphi
from pyphi import Subsystem, convert, exceptions, jsonify, new_big_phi, partition

# Pin PyPhi runtime configuration as required.
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H", "A", "M1", "M2", "O")
N_NODES = 5
ALL_SUBSETS = [
    combo
    for r in range(2, N_NODES + 1)
    for combo in itertools.combinations(range(N_NODES), r)
]
REGIMES = ("delay_0", "delay_1", "delay_2", "delay_2_leaky")
RULES = ("AND", "XOR", "MAJ")
LEAKY_REG_EPS = 0.20

# 60 unique (regime, rule, c, eps) configurations:
# - Coupling sweep at eps=0.05: c in {0.4, 0.7, 1.0} (36 networks)
# - Noise sweep at c=1.0: eps in {0.0, 0.15} (24 networks)
CONDITIONS = (
    (0.4, 0.05),
    (0.7, 0.05),
    (1.0, 0.05),
    (1.0, 0.0),
    (1.0, 0.15),
)

PERM_C2 = (2, 4, 0, 3, 1)  # old index i -> new index PERM_C2[i]


def apply_rule(rule: str, u: int, v: int, w: int) -> int:
    s = u + v + w
    if rule == "AND":
        return 1 if s == 3 else 0
    if rule == "XOR":
        return s % 2
    if rule == "MAJ":
        return 1 if s >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    regime: str, rule: str, c: float, eps: float
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 32x5 state-by-node TPM (LOLI order) and 5x5 connectivity matrix."""
    tpm = np.zeros((2**N_NODES, N_NODES), dtype=float)
    eps_reg = LEAKY_REG_EPS if regime == "delay_2_leaky" else eps

    for idx in range(2**N_NODES):
        s_H, s_A, s_M1, s_M2, s_O = convert.le_index2state(idx, N_NODES)

        if regime == "delay_0":
            fb = s_A
        elif regime == "delay_1":
            fb = s_M1
        elif regime in ("delay_2", "delay_2_leaky"):
            fb = s_M2
        else:
            raise ValueError(f"Unknown regime: {regime}")

        y_H = apply_rule(rule, fb, s_O, s_H)
        y_A = apply_rule(rule, s_H, s_O, s_A)
        y_O = apply_rule(rule, s_A, s_H, s_O)

        p_H = (1.0 - 2.0 * eps) * (c * y_H + (1.0 - c) * s_H) + eps
        p_A = (1.0 - 2.0 * eps) * (c * y_A + (1.0 - c) * s_A) + eps
        p_O = (1.0 - 2.0 * eps) * (c * y_O + (1.0 - c) * s_O) + eps

        if regime == "delay_0":
            p_M1 = (1.0 - 2.0 * eps) * s_M1 + eps
            p_M2 = (1.0 - 2.0 * eps) * s_M2 + eps
        elif regime == "delay_1":
            p_M1 = (1.0 - 2.0 * eps_reg) * (c * s_A + (1.0 - c) * s_M1) + eps_reg
            p_M2 = (1.0 - 2.0 * eps) * s_M2 + eps
        else:
            p_M1 = (1.0 - 2.0 * eps_reg) * (c * s_A + (1.0 - c) * s_M1) + eps_reg
            p_M2 = (1.0 - 2.0 * eps_reg) * (c * s_M1 + (1.0 - c) * s_M2) + eps_reg

        tpm[idx] = [p_H, p_A, p_M1, p_M2, p_O]

    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    for i in range(N_NODES):
        cm[i, i] = 1
    if c > 0.0:
        cm[0, 1] = 1  # H -> A
        cm[4, 1] = 1  # O -> A
        cm[1, 4] = 1  # A -> O
        cm[0, 4] = 1  # H -> O
        cm[4, 0] = 1  # O -> H
        if regime == "delay_0":
            cm[1, 0] = 1  # A -> H
        elif regime == "delay_1":
            cm[1, 2] = 1  # A -> M1
            cm[2, 0] = 1  # M1 -> H
            if c == 1.0:
                cm[2, 2] = 0
        else:
            cm[1, 2] = 1  # A -> M1
            cm[2, 3] = 1  # M1 -> M2
            cm[3, 0] = 1  # M2 -> H
            if c == 1.0:
                cm[2, 2] = 0
                cm[3, 3] = 0

    return tpm, cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Permute node indices: old node i becomes new node perm[i]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(2**n):
        new_state = convert.le_index2state(new_idx, n)
        old_state = tuple(new_state[perm[i]] for i in range(n))
        old_idx = convert.state2le_index(old_state)
        for old_i in range(n):
            new_tpm[new_idx, perm[old_i]] = tpm[old_idx, old_i]
    new_cm = np.zeros_like(cm)
    for i in range(n):
        for j in range(n):
            new_cm[perm[i], perm[j]] = cm[i, j]
    return new_tpm, new_cm


def evaluate_network(task: tuple[str, str, float, float]) -> dict[str, Any]:
    """Evaluate all 32 states and all 26 subsets of size >= 2 for one n=5 network."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    regime, rule, c, eps = task
    t0 = time.perf_counter()

    tpm, cm = build_tpm_and_cm(regime, rule, c, eps)
    network = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi5_vals = []
    phi_win_vals = []
    win_sizes = []
    full_wins = 0
    pos_states = 0
    node_inc_pos = np.zeros(N_NODES, dtype=float)
    node_inc_all = np.zeros(N_NODES, dtype=float)
    reg_any_pos = 0.0
    reg_only_no_H_pos = 0.0
    winning_complex_counts: dict[str, int] = {}

    n_sia_calls = 0
    n_unreachable = 0
    n_negative_raw = 0
    min_raw_phi = 0.0
    n_unreachable_pickle_doubled = 0

    for state_idx in range(2**N_NODES):
        state = convert.le_index2state(state_idx, N_NODES)
        best_phi = 0.0
        best_subsets: list[tuple[int, ...]] = []
        phi5_state = 0.0

        for subset in ALL_SUBSETS:
            n_sia_calls += 1
            try:
                sub = Subsystem(network, state, subset)
                res = new_big_phi.sia(sub)
                raw_phi = float(res.phi)
            except exceptions.StateUnreachableError as exc:
                n_unreachable += 1
                try:
                    unpickled = pickle.loads(pickle.dumps(exc))
                    if len(str(unpickled)) > len(str(exc)):
                        n_unreachable_pickle_doubled += 1
                except Exception:
                    pass
                raw_phi = 0.0

            if raw_phi < -1e-12:
                n_negative_raw += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi

            clamped = max(0.0, raw_phi)
            if len(subset) == N_NODES:
                phi5_state = clamped

            if clamped > best_phi + 1e-9:
                best_phi = clamped
                best_subsets = [subset]
            elif clamped > 1e-12 and abs(clamped - best_phi) <= 1e-9:
                best_subsets.append(subset)

        phi5_vals.append(phi5_state)
        phi_win_vals.append(best_phi)

        if best_phi > 1e-12 and best_subsets:
            pos_states += 1
            w_weight = 1.0 / len(best_subsets)
            win_sizes.append(float(np.mean([len(s) for s in best_subsets])))
            if any(len(s) == N_NODES for s in best_subsets):
                full_wins += 1
            for s in best_subsets:
                label = "{" + ",".join(NODE_LABELS[i] for i in s) + "}"
                winning_complex_counts[label] = winning_complex_counts.get(label, 0) + 1
                for i in s:
                    node_inc_pos[i] += w_weight
                    node_inc_all[i] += w_weight
                if (2 in s) or (3 in s):
                    reg_any_pos += w_weight
                    if 0 not in s:
                        reg_only_no_H_pos += w_weight
        else:
            win_sizes.append(0.0)

    elapsed = time.perf_counter() - t0
    denom_pos = float(pos_states) if pos_states > 0 else 1.0

    return {
        "regime": regime,
        "rule": rule,
        "c": c,
        "eps": eps,
        "mean_phi_5": float(np.mean(phi5_vals)),
        "max_phi_5": float(np.max(phi5_vals)),
        "mean_phi_win": float(np.mean(phi_win_vals)),
        "max_phi_win": float(np.max(phi_win_vals)),
        "pos_states": pos_states,
        "full_5_wins": full_wins,
        "full_5_win_rate": full_wins / 32.0,
        "mean_win_size_pos": float(np.mean([w for w in win_sizes if w > 0])) if pos_states > 0 else 0.0,
        "inc_H_pos": float(node_inc_pos[0] / denom_pos) if pos_states > 0 else 0.0,
        "inc_A_pos": float(node_inc_pos[1] / denom_pos) if pos_states > 0 else 0.0,
        "inc_M1_pos": float(node_inc_pos[2] / denom_pos) if pos_states > 0 else 0.0,
        "inc_M2_pos": float(node_inc_pos[3] / denom_pos) if pos_states > 0 else 0.0,
        "inc_O_pos": float(node_inc_pos[4] / denom_pos) if pos_states > 0 else 0.0,
        "inc_reg_any_pos": float(reg_any_pos / denom_pos) if pos_states > 0 else 0.0,
        "inc_reg_no_H_pos": float(reg_only_no_H_pos / denom_pos) if pos_states > 0 else 0.0,
        "inc_H_all": float(node_inc_all[0] / 32.0),
        "inc_A_all": float(node_inc_all[1] / 32.0),
        "inc_M1_all": float(node_inc_all[2] / 32.0),
        "inc_M2_all": float(node_inc_all[3] / 32.0),
        "inc_O_all": float(node_inc_all[4] / 32.0),
        "winning_complex_counts": winning_complex_counts,
        "n_sia_calls": n_sia_calls,
        "n_unreachable": n_unreachable,
        "n_unreachable_pickle_doubled": n_unreachable_pickle_doubled,
        "n_negative_raw": n_negative_raw,
        "min_raw_phi": min_raw_phi,
        "elapsed_s": elapsed,
    }


def run_control_c2() -> dict[str, Any]:
    """C2: Node-relabeling invariance across all 12 (regime, rule) networks at (c=1.0, eps=0.05)."""
    clamped_asym = 0
    max_clamped_diff = 0.0
    raw_asym = 0
    max_raw_diff = 0.0
    total_pairs = 0
    worst_raw_case = None

    for regime in REGIMES:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(regime, rule, 1.0, 0.05)
            p_tpm, p_cm = permute_tpm_and_cm(tpm, cm, PERM_C2)
            net_orig = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            p_labels = tuple(NODE_LABELS[PERM_C2.index(j)] for j in range(N_NODES))
            net_perm = pyphi.Network(p_tpm, cm=p_cm, node_labels=p_labels)

            for idx in range(2**N_NODES):
                st = convert.le_index2state(idx, N_NODES)
                p_st = tuple(st[PERM_C2.index(j)] for j in range(N_NODES))
                r1 = float(new_big_phi.sia(Subsystem(net_orig, st, range(N_NODES))).phi)
                r2 = float(new_big_phi.sia(Subsystem(net_perm, p_st, range(N_NODES))).phi)
                total_pairs += 1
                rd = abs(r1 - r2)
                cd = abs(max(0.0, r1) - max(0.0, r2))
                if rd > 1e-9:
                    raw_asym += 1
                    if rd > max_raw_diff:
                        max_raw_diff = rd
                        worst_raw_case = {
                            "regime": regime,
                            "rule": rule,
                            "state": st,
                            "raw_orig": r1,
                            "raw_perm": r2,
                            "diff": rd,
                        }
                if cd > 1e-9:
                    clamped_asym += 1
                    if cd > max_clamped_diff:
                        max_clamped_diff = cd

    return {
        "passed": clamped_asym == 0,
        "total_pairs": total_pairs,
        "clamped_asymmetries": clamped_asym,
        "max_clamped_diff": max_clamped_diff,
        "raw_asymmetries": raw_asym,
        "max_raw_diff": max_raw_diff,
        "worst_raw_case": worst_raw_case,
    }


def run_control_c3() -> dict[str, Any]:
    """C3: Uniform independent noise null baseline (c=0.0, eps=0.5)."""
    tpm = np.full((2**N_NODES, N_NODES), 0.5, dtype=float)
    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    max_phi = 0.0
    calls = 0
    for idx in range(2**N_NODES):
        st = convert.le_index2state(idx, N_NODES)
        for subset in ALL_SUBSETS:
            calls += 1
            val = max(0.0, float(new_big_phi.sia(Subsystem(net, st, subset)).phi))
            if val > max_phi:
                max_phi = val
    return {"passed": max_phi <= 1e-12, "max_phi": max_phi, "calls": calls}


def hash_pyphi_tree(pyphi_dir: Path) -> dict[str, str]:
    hashes = {}
    for p in sorted(pyphi_dir.rglob("*.py")):
        rel = str(p.relative_to(pyphi_dir))
        hashes[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return hashes


def run_pyphi_audit(rows: list[dict[str, Any]], c2: dict[str, Any]) -> dict[str, Any]:
    """Read-only PyPhi 4.0 upstream defect audit with exact file:line references."""
    pyphi_dir = Path(pyphi.__file__).resolve().parent
    graphillion_path = pyphi_dir.parent / "graphillion.py"

    def find_line(rel_path: str, needle: str) -> int | None:
        fp = pyphi_dir / rel_path
        if not fp.exists():
            return None
        for lineno, line in enumerate(fp.read_text(encoding="utf-8").splitlines(), 1):
            if needle in line:
                return lineno
        return None

    total_neg = sum(r["n_negative_raw"] for r in rows)
    min_raw = min((r["min_raw_phi"] for r in rows), default=0.0)
    total_unreach = sum(r["n_unreachable"] for r in rows)
    total_pickle_dbl = sum(r["n_unreachable_pickle_doubled"] for r in rows)

    mats = list(partition._cut_matrices(5, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))

    tpm_det, cm_det = build_tpm_and_cm("delay_2", "AND", 1.0, 0.0)
    net_det = pyphi.Network(tpm_det, cm=cm_det, node_labels=NODE_LABELS)
    d5_reproduced = False
    d5_count = 0
    old_flag = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        for idx in range(2**N_NODES):
            st = convert.le_index2state(idx, N_NODES)
            try:
                Subsystem(net_det, st, range(N_NODES))
            except exceptions.StateUnreachableError:
                d5_count += 1
                d5_reproduced = True
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = old_flag

    d6_line = find_line("new_big_phi/__init__.py", 'if partitions == "GENERAL":')
    if d6_line is None:
        d6_line = find_line("new_big_phi/__init__.py", "GENERAL")

    d7_reproduced = False
    d7_error = None
    try:
        null_sia = new_big_phi.NullSystemIrreducibilityAnalysis()
        null_sia.to_json()
    except Exception as exc:
        d7_reproduced = isinstance(exc, KeyError) and "'_ties'" in str(exc)
        d7_error = f"{type(exc).__name__}: {exc}"

    tpm_s, cm_s = build_tpm_and_cm("delay_2", "XOR", 1.0, 0.05)
    net_s = pyphi.Network(tpm_s, cm=cm_s, node_labels=NODE_LABELS)
    sub_s = Subsystem(net_s, (0, 0, 0, 0, 0), range(N_NODES))
    d8_reproduced = False
    d8_error = None
    try:
        sub_copy = copy.deepcopy(sub_s)
        new_big_phi.sia(sub_copy)
    except Exception as exc:
        d8_reproduced = isinstance(exc, AttributeError) and "condition_tpm" in str(exc)
        d8_error = f"{type(exc).__name__}: {exc}"

    tpm_clean, cm_clean = build_tpm_and_cm("delay_2", "XOR", 1.0, 0.05)
    net_inferred_clean = pyphi.Network(tpm_clean, node_labels=NODE_LABELS)
    rng = np.random.default_rng(42)
    tpm_pert = np.clip(tpm_clean + rng.uniform(-1e-9, 1e-9, size=tpm_clean.shape), 0.0, 1.0)
    net_inferred_pert = pyphi.Network(tpm_pert, node_labels=NODE_LABELS)
    edges_clean = int(net_inferred_clean.cm.sum())
    edges_pert = int(net_inferred_pert.cm.sum())
    t_c0 = time.perf_counter()
    phi_clean = float(new_big_phi.sia(Subsystem(net_inferred_clean, (1, 0, 1, 0, 1), range(N_NODES))).phi)
    t_clean = time.perf_counter() - t_c0
    t_p0 = time.perf_counter()
    phi_pert = float(new_big_phi.sia(Subsystem(net_inferred_pert, (1, 0, 1, 0, 1), range(N_NODES))).phi)
    t_pert = time.perf_counter() - t_p0
    d9_reproduced = edges_pert > edges_clean

    d10_line = find_line("jsonify.py", "ties")
    sia_sample = new_big_phi.sia(sub_s)
    json_str = jsonify.dumps(sia_sample)

    return {
        "pyphi_dir": str(pyphi_dir),
        "graphillion_stub_present": graphillion_path.exists(),
        "graphillion_stub_bytes": graphillion_path.stat().st_size if graphillion_path.exists() else 0,
        "defects": {
            "D1_negative_raw_sia_phi": {
                "reproduced": total_neg > 0,
                "count": total_neg,
                "min_raw_phi": min_raw,
                "location": f"new_big_phi/__init__.py:{find_line('new_big_phi/__init__.py', 'def sia(')}",
            },
            "D2_raw_relabeling_asymmetry": {
                "reproduced": c2["raw_asymmetries"] > 0,
                "count": c2["raw_asymmetries"],
                "total_pairs": c2["total_pairs"],
                "max_raw_diff": c2["max_raw_diff"],
                "worst_case": c2["worst_raw_case"],
            },
            "D3_state_unreachable_and_pickle_doubling": {
                "reproduced": total_unreach > 0 and total_pickle_dbl > 0,
                "unreachable_count": total_unreach,
                "pickle_doubled_count": total_pickle_dbl,
                "locations": [
                    f"validate.py:{find_line('validate.py', 'StateUnreachableError')}",
                    f"exceptions.py:{find_line('exceptions.py', 'class StateUnreachableError')}",
                ],
            },
            "D4_cut_matrices_symmetric_flag_broken": {
                "reproduced": asym_mats > 0,
                "asymmetric_count": asym_mats,
                "total_matrices": len(mats),
                "location": f"partition.py:{find_line('partition.py', 'def _cut_matrices')}",
            },
            "D5_validate_subsystem_states_false_bypassed": {
                "reproduced": d5_reproduced,
                "unreachable_raised_with_flag_false": d5_count,
                "locations": [
                    f"subsystem.py:{find_line('subsystem.py', 'VALIDATE_SUBSYSTEM_STATES')}",
                    f"tpm.py:{find_line('tpm.py', 'StateUnreachableError')}",
                ],
            },
            "D6_dead_code_general_partitions": {
                "reproduced": d6_line is not None,
                "location": f"new_big_phi/__init__.py:{d6_line}",
            },
            "D7_null_sia_to_json_keyerror": {
                "reproduced": d7_reproduced,
                "error": d7_error,
                "location": f"new_big_phi/__init__.py:{find_line('new_big_phi/__init__.py', 'class NullSystemIrreducibilityAnalysis')}",
            },
            "D8_deepcopy_subsystem_strips_explicit_tpm": {
                "reproduced": d8_reproduced,
                "error": d8_error,
                "location": f"subsystem.py:{find_line('subsystem.py', 'class Subsystem')}",
            },
            "D9_1e9_tpm_perturbation_ghost_edges": {
                "reproduced": d9_reproduced,
                "edges_clean": edges_clean,
                "edges_perturbed": edges_pert,
                "ghost_edges_added": edges_pert - edges_clean,
                "time_clean_s": t_clean,
                "time_perturbed_s": t_pert,
                "slowdown_x": t_pert / t_clean if t_clean > 0 else None,
                "raw_phi_clean": phi_clean,
                "raw_phi_perturbed": phi_pert,
                "raw_phi_drift": abs(phi_pert - phi_clean),
                "location": f"tpm.py:{find_line('tpm.py', 'infer_cm')}",
            },
        },
        "jsonify_sample_len": len(json_str),
        "jsonify_ties_line": d10_line,
    }


def evaluate_hypotheses(rows: list[dict[str, Any]]) -> dict[str, Any]:
    def filt(**kw):
        return [r for r in rows if all(r[k] == v for k, v in kw.items())]

    def mean(xs):
        return float(np.mean(xs)) if xs else 0.0

    mw0 = mean([r["mean_phi_win"] for r in filt(regime="delay_0")])
    mw1 = mean([r["mean_phi_win"] for r in filt(regime="delay_1")])
    mw2 = mean([r["mean_phi_win"] for r in filt(regime="delay_2")])
    mw2l = mean([r["mean_phi_win"] for r in filt(regime="delay_2_leaky")])
    h1_pass = (mw0 > mw1) and (mw1 > mw2)

    max_p5_01 = max(r["max_phi_5"] for r in rows if r["regime"] in ("delay_0", "delay_1"))
    p5_d2_c1_e05 = mean([r["mean_phi_5"] for r in filt(regime="delay_2", c=1.0, eps=0.05)])
    full5_rate_d2 = mean([r["full_5_win_rate"] for r in filt(regime="delay_2")])
    h2_pass = (max_p5_01 <= 1e-12) and (p5_d2_c1_e05 > 0.01) and (full5_rate_d2 < 0.25)

    reg_inc_d2 = mean([r["inc_reg_any_pos"] for r in filt(regime="delay_2")])
    inc_H_d0 = mean([r["inc_H_pos"] for r in filt(regime="delay_0")])
    inc_H_d2 = mean([r["inc_H_pos"] for r in filt(regime="delay_2")])
    h3_drop = inc_H_d0 - inc_H_d2
    h3_pass = (reg_inc_d2 > 0.30) and (h3_drop >= 0.10)

    p5_d2 = mean([r["mean_phi_5"] for r in filt(regime="delay_2")])
    p5_d2l = mean([r["mean_phi_5"] for r in filt(regime="delay_2_leaky")])
    reg_inc_d2l = mean([r["inc_reg_any_pos"] for r in filt(regime="delay_2_leaky")])
    p5_reduction = (p5_d2 - p5_d2l) / p5_d2 if p5_d2 > 0 else 0.0
    h4_pass = (p5_reduction >= 0.50) and (mw2l < mw2) and (reg_inc_d2l < reg_inc_d2)

    p5_d2_xor = mean([r["mean_phi_5"] for r in filt(regime="delay_2", rule="XOR")])
    p5_d2_and = mean([r["mean_phi_5"] for r in filt(regime="delay_2", rule="AND")])
    p5_d2_maj = mean([r["mean_phi_5"] for r in filt(regime="delay_2", rule="MAJ")])
    h5_pass = (p5_d2_xor > p5_d2_and > p5_d2_maj) and (
        p5_d2_and == 0.0 or p5_d2_xor >= 2.0 * p5_d2_and
    )

    h6_details = {}
    h6_pass = True
    for reg in REGIMES:
        v04 = mean([r["mean_phi_win"] for r in filt(regime=reg, eps=0.05, c=0.4)])
        v07 = mean([r["mean_phi_win"] for r in filt(regime=reg, eps=0.05, c=0.7)])
        v10 = mean([r["mean_phi_win"] for r in filt(regime=reg, eps=0.05, c=1.0)])
        mono = (v04 < v07) and (v07 < v10)
        h6_details[reg] = {"c04": v04, "c07": v07, "c10": v10, "monotone": mono}
        if not mono:
            h6_pass = False

    return {
        "H1": {
            "supported": h1_pass,
            "mean_phi_win_delay_0": mw0,
            "mean_phi_win_delay_1": mw1,
            "mean_phi_win_delay_2": mw2,
            "mean_phi_win_delay_2_leaky": mw2l,
        },
        "H2": {
            "supported": h2_pass,
            "max_phi_5_delay_0_1": max_p5_01,
            "mean_phi_5_delay_2_c1_e05": p5_d2_c1_e05,
            "full_5_win_rate_delay_2": full5_rate_d2,
        },
        "H3": {
            "supported": h3_pass,
            "inc_reg_any_pos_delay_2": reg_inc_d2,
            "inc_H_pos_delay_0": inc_H_d0,
            "inc_H_pos_delay_2": inc_H_d2,
            "inc_H_drop_pp": h3_drop * 100.0,
        },
        "H4": {
            "supported": h4_pass,
            "mean_phi_5_delay_2": p5_d2,
            "mean_phi_5_delay_2_leaky": p5_d2l,
            "phi_5_reduction_frac": p5_reduction,
            "mean_phi_win_delay_2": mw2,
            "mean_phi_win_delay_2_leaky": mw2l,
            "inc_reg_any_pos_delay_2": reg_inc_d2,
            "inc_reg_any_pos_delay_2_leaky": reg_inc_d2l,
        },
        "H5": {
            "supported": h5_pass,
            "delay_2_phi_5_XOR": p5_d2_xor,
            "delay_2_phi_5_AND": p5_d2_and,
            "delay_2_phi_5_MAJ": p5_d2_maj,
            "xor_to_and_ratio": p5_d2_xor / p5_d2_and if p5_d2_and > 0 else None,
        },
        "H6": {
            "supported": h6_pass,
            "by_regime": h6_details,
        },
    }


def run_quick() -> None:
    """Fast deterministic CI reproduction check (< 45 s)."""
    t0 = time.perf_counter()
    # 1. Exact full-32-state reproduction of key regimes on AND (c=1.0, eps=0.05)
    for regime in ("delay_0", "delay_2", "delay_2_leaky"):
        r = evaluate_network((regime, "AND", 1.0, 0.05))
        print(
            f"QUICK {r['regime']} {r['rule']} c={r['c']} eps={r['eps']} "
            f"phi5={r['mean_phi_5']:.6f} phi_win={r['mean_phi_win']:.6f} "
            f"full5={r['full_5_wins']}/32 inc_H={r['inc_H_pos']:.4f} "
            f"inc_reg={r['inc_reg_any_pos']:.4f}"
        )
    # 2. Exact 4-state Phi_5 check on delay_2 and delay_2_leaky XOR (c=1.0, eps=0.05)
    spot_states = (0, 10, 21, 31)
    for regime in ("delay_2", "delay_2_leaky"):
        tpm, cm = build_tpm_and_cm(regime, "XOR", 1.0, 0.05)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        vals = [
            max(0.0, float(new_big_phi.sia(Subsystem(net, convert.le_index2state(i, N_NODES), range(N_NODES))).phi))
            for i in spot_states
        ]
        print(f"QUICK {regime} XOR c=1.0 eps=0.05 spot4_mean_phi5={float(np.mean(vals)):.6f} spot4_max_phi5={float(np.max(vals)):.6f}")
    # 3. C3 independent null baseline spot-check (4 states x 26 subsets = 104 calls)
    tpm_null = np.full((2**N_NODES, N_NODES), 0.5, dtype=float)
    net_null = pyphi.Network(tpm_null, cm=np.zeros((N_NODES, N_NODES), dtype=int), node_labels=NODE_LABELS)
    max_null = 0.0
    for idx in spot_states:
        st = convert.le_index2state(idx, N_NODES)
        for subset in ALL_SUBSETS:
            v = max(0.0, float(new_big_phi.sia(Subsystem(net_null, st, subset)).phi))
            if v > max_null:
                max_null = v
    print(f"QUICK C3_null passed={max_null <= 1e-12} max_phi={max_null:.6f}")
    print(f"QUICK elapsed_s={time.perf_counter() - t0:.2f}")

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (<= 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI reproduction check")
    args = parser.parse_args()

    if args.quick:
        run_quick()
        return

    jobs = max(1, min(2, args.jobs))
    out_dir = Path(__file__).resolve().parent
    pyphi_dir = Path(pyphi.__file__).resolve().parent

    t_start = time.perf_counter()
    hashes_before = hash_pyphi_tree(pyphi_dir)

    tasks = [
        (regime, rule, c, eps)
        for regime in REGIMES
        for rule in RULES
        for (c, eps) in CONDITIONS
    ]
    print(f"Running {len(tasks)} exact n=5 networks with jobs={jobs}...", flush=True)

    rows: list[dict[str, Any]] = []
    if jobs == 1:
        for i, task in enumerate(tasks, 1):
            r = evaluate_network(task)
            rows.append(r)
            if i % 6 == 0 or i == len(tasks):
                print(
                    f"[{i}/{len(tasks)}] {r['regime']} {r['rule']} c={r['c']} eps={r['eps']} "
                    f"phi5={r['mean_phi_5']:.6f} phi_win={r['mean_phi_win']:.6f} "
                    f"({time.perf_counter() - t_start:.1f}s)",
                    flush=True,
                )
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            futs = {ex.submit(evaluate_network, t): t for t in tasks}
            done = 0
            for fut in as_completed(futs):
                r = fut.result()
                rows.append(r)
                done += 1
                if done % 6 == 0 or done == len(tasks):
                    print(
                        f"[{done}/{len(tasks)}] {r['regime']} {r['rule']} c={r['c']} eps={r['eps']} "
                        f"phi5={r['mean_phi_5']:.6f} phi_win={r['mean_phi_win']:.6f} "
                        f"({time.perf_counter() - t_start:.1f}s)",
                        flush=True,
                    )

    reg_idx = {r: i for i, r in enumerate(REGIMES)}
    rule_idx = {r: i for i, r in enumerate(RULES)}
    cond_idx = {c: i for i, c in enumerate(CONDITIONS)}
    rows.sort(key=lambda x: (reg_idx[x["regime"]], rule_idx[x["rule"]], cond_idx[(x["c"], x["eps"])]))

    d0 = [r for r in rows if r["regime"] == "delay_0"]
    d1 = [r for r in rows if r["regime"] == "delay_1"]
    c1 = {
        "passed": (
            max(r["max_phi_5"] for r in d0) <= 1e-12
            and max(r["inc_M1_pos"] for r in d0) == 0.0
            and max(r["inc_M2_pos"] for r in d0) == 0.0
            and max(r["max_phi_5"] for r in d1) <= 1e-12
            and max(r["inc_M2_pos"] for r in d1) == 0.0
        ),
        "delay_0_max_phi_5": max(r["max_phi_5"] for r in d0),
        "delay_0_max_inc_M1": max(r["inc_M1_pos"] for r in d0),
        "delay_0_max_inc_M2": max(r["inc_M2_pos"] for r in d0),
        "delay_1_max_phi_5": max(r["max_phi_5"] for r in d1),
        "delay_1_max_inc_M2": max(r["inc_M2_pos"] for r in d1),
    }

    print("Running C2 node-relabeling control...", flush=True)
    c2 = run_control_c2()
    print("Running C3 independent null control...", flush=True)
    c3 = run_control_c3()
    print("Running PyPhi 4.0 upstream defect audit...", flush=True)
    audit = run_pyphi_audit(rows, c2)
    hypotheses = evaluate_hypotheses(rows)

    hashes_after = hash_pyphi_tree(pyphi_dir)
    pyphi_files_modified = sum(1 for k, v in hashes_before.items() if hashes_after.get(k) != v)
    audit["pyphi_files_checked"] = len(hashes_before)
    audit["pyphi_files_modified"] = pyphi_files_modified

    total_elapsed = time.perf_counter() - t_start
    total_sia_calls = sum(r["n_sia_calls"] for r in rows) + 2 * c2["total_pairs"] + c3["calls"]

    summary = {
        "study": "feedback_delay_memory_register_n5",
        "n_nodes": N_NODES,
        "node_labels": list(NODE_LABELS),
        "n_networks": len(rows),
        "total_sia_calls": total_sia_calls,
        "total_elapsed_s": total_elapsed,
        "hypotheses": hypotheses,
        "controls": {"C1": c1, "C2": c2, "C3": c3},
        "pyphi_audit": audit,
        "networks": rows,
    }

    json_path = out_dir / "results.json"
    json_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    csv_path = out_dir / "results.csv"
    csv_fields = [
        "regime", "rule", "c", "eps",
        "mean_phi_5", "max_phi_5", "mean_phi_win", "max_phi_win",
        "pos_states", "full_5_wins", "full_5_win_rate", "mean_win_size_pos",
        "inc_H_pos", "inc_A_pos", "inc_M1_pos", "inc_M2_pos", "inc_O_pos",
        "inc_reg_any_pos", "inc_reg_no_H_pos",
        "n_sia_calls", "n_unreachable", "n_negative_raw", "min_raw_phi", "elapsed_s",
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in csv_fields})

    print(f"DONE in {total_elapsed:.2f}s | total_sia_calls={total_sia_calls}", flush=True)
    print("Controls:", {k: v["passed"] for k, v in summary["controls"].items()})
    print("Hypotheses:", {k: v["supported"] for k, v in hypotheses.items()})
    print(f"PyPhi files modified: {pyphi_files_modified}/{len(hashes_before)}")


if __name__ == "__main__":
    main()
