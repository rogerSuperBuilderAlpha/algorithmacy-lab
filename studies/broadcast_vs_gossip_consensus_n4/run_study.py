#!/usr/bin/env python3
"""
Exact IIT-4.0 Study: Centralized Broadcast vs. Peer-to-Peer Gossip Consensus (n = 4).

Compares 1-to-3 algorithmic broadcast A -> {H1, H2, O} with tunable return feedback
r in [0, 1] against decentralized peer-to-peer gossip consensus topologies across
4 logic rules (MAJORITY, COPY_WEIGHTED, OR, XOR) and 3 noise levels (0.0, 0.05, 0.15).
Includes C1-C3 controls, exact Markov consensus metrics, and read-only PyPhi 4.0 audit.
"""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import itertools
import json
import os
import pickle
import time
import warnings
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np
import pyphi
from pyphi import new_big_phi
from pyphi.exceptions import StateUnreachableError

# Required deterministic, non-nested PyPhi configuration
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

N = 4
NODE_LABELS = ("A", "H1", "H2", "O")
ALL_STATES: List[Tuple[int, ...]] = [
    tuple((idx >> i) & 1 for i in range(N)) for idx in range(1 << N)
]
ALL_SUBSETS: List[Tuple[int, ...]] = [
    sub
    for k in range(2, N + 1)
    for sub in itertools.combinations(range(N), k)
]

RULES = ("MAJORITY", "COPY_WEIGHTED", "OR", "XOR")
NOISES = (0.0, 0.05, 0.15)
MAIN_TOPOLOGIES = (
    "broadcast_r0.00",
    "broadcast_r0.25",
    "broadcast_r0.50",
    "broadcast_r0.75",
    "broadcast_r1.00",
    "gossip_ring",
    "gossip_directed_ring",
    "gossip_asymmetric",
    "gossip_pairwise",
)
FINE_SCAN_RS = (0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.35, 0.50, 0.75, 1.0)


def apply_rule(rule: str, vals: Sequence[int], weights: Sequence[float] | None = None) -> float:
    k = len(vals)
    s = sum(vals)
    if rule == "MAJORITY":
        if 2 * s > k:
            return 1.0
        if 2 * s < k:
            return 0.0
        return 0.5
    if rule == "COPY_WEIGHTED":
        if weights is not None:
            return float(sum(w * v for w, v in zip(weights, vals)))
        return float(s) / float(k)
    if rule == "OR":
        return 1.0 if s > 0 else 0.0
    if rule == "XOR":
        return 1.0 if (s % 2 == 1) else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(topology: str, rule: str, eps: float) -> Tuple[np.ndarray, np.ndarray, Dict[str, Any]]:
    """Build exact (16, 4) LOLI state-by-node TPM and (4, 4) connectivity matrix."""
    tpm = np.zeros((1 << N, N), dtype=float)
    r_val: float | None = None
    if topology.startswith("broadcast_r"):
        r_val = float(topology.split("broadcast_r")[1])

    for idx, state in enumerate(ALL_STATES):
        if r_val is not None:
            # Node 0 (A): (1 - r) * x_0 + r * f(x_1, x_2, x_3)
            fb = apply_rule(rule, (state[1], state[2], state[3]))
            p0 = (1.0 - r_val) * float(state[0]) + r_val * fb
            probs = [p0]
            # Followers 1, 2, 3: f(x_A, x_i) with (0.75, 0.25) weights under COPY_WEIGHTED
            for i in (1, 2, 3):
                w = (0.75, 0.25) if rule == "COPY_WEIGHTED" else None
                probs.append(apply_rule(rule, (state[0], state[i]), weights=w))
        elif topology == "gossip_ring":
            probs = []
            for i in range(N):
                inp = (state[(i - 1) % N], state[i], state[(i + 1) % N])
                probs.append(apply_rule(rule, inp))
        elif topology == "gossip_directed_ring":
            probs = []
            for i in range(N):
                inp = (state[(i - 1) % N], state[i])
                w = (0.75, 0.25) if rule == "COPY_WEIGHTED" else None
                probs.append(apply_rule(rule, inp, weights=w))
        elif topology == "gossip_asymmetric":
            # 6 cross-edges: 3->0, 1->0, 0->1, 1->2, 3->2, 2->3 (+ self-loops)
            in_sets = (
                (3, 1, 0),  # node 0
                (0, 1),     # node 1
                (1, 3, 2),  # node 2
                (2, 3),     # node 3
            )
            probs = []
            for i in range(N):
                inp = tuple(state[j] for j in in_sets[i])
                if rule == "COPY_WEIGHTED":
                    w = (0.75, 0.25) if len(inp) == 2 else (0.375, 0.375, 0.25)
                else:
                    w = None
                probs.append(apply_rule(rule, inp, weights=w))
        elif topology == "gossip_pairwise":
            probs = []
            for i in range(N):
                acc = 0.0
                for j in range(N):
                    if j == i:
                        continue
                    w = (0.75, 0.25) if rule == "COPY_WEIGHTED" else None
                    acc += apply_rule(rule, (state[j], state[i]), weights=w)
                probs.append(acc / float(N - 1))
        elif topology == "disconnected_control":
            probs = [float(state[i]) for i in range(N)]
        else:
            raise ValueError(f"Unknown topology: {topology}")

        for i in range(N):
            p_noisy = (1.0 - eps) * probs[i] + eps * (1.0 - probs[i])
            tpm[idx, i] = float(np.clip(p_noisy, 0.0, 1.0))

    # Derive exact minimal connectivity matrix from functional dependence in TPM
    cm = np.zeros((N, N), dtype=int)
    for src in range(N):
        bit = 1 << src
        for dst in range(N):
            dep = False
            for idx in range(1 << N):
                if (idx & bit) == 0:
                    if abs(tpm[idx, dst] - tpm[idx | bit, dst]) > 1e-12:
                        dep = True
                        break
            if dep:
                cm[src, dst] = 1

    cross_edges = int(np.sum(cm) - np.trace(cm))
    self_loops = int(np.trace(cm))
    meta = {
        "topology": topology,
        "rule": rule,
        "eps": eps,
        "r": r_val,
        "cross_edges": cross_edges,
        "self_loops": self_loops,
        "total_edges": int(np.sum(cm)),
    }
    return tpm, cm, meta


def state_by_state_matrix(tpm: np.ndarray) -> np.ndarray:
    """Expand (16, 4) conditionally independent LOLI TPM to (16, 16) Markov matrix M."""
    n_states = 1 << N
    M = np.ones((n_states, n_states), dtype=float)
    for j, nxt in enumerate(ALL_STATES):
        for i in range(N):
            if nxt[i] == 1:
                M[:, j] *= tpm[:, i]
            else:
                M[:, j] *= (1.0 - tpm[:, i])
    return M


def compute_consensus_metrics(tpm: np.ndarray) -> Dict[str, float]:
    """Compute exact stationary/absorbing consensus probability and mean pairwise agreement."""
    M = state_by_state_matrix(tpm)
    row_sum_err = float(np.max(np.abs(M.sum(axis=1) - 1.0)))
    pi = np.full(1 << N, 1.0 / (1 << N), dtype=float)
    for _ in range(400):
        pi_next = pi @ M
        if np.max(np.abs(pi_next - pi)) < 1e-14:
            pi = pi_next
            break
        pi = pi_next
    pi = pi / pi.sum()
    p_consensus = float(pi[0] + pi[-1])  # 0000 and 1111
    pair_agree = np.zeros(1 << N, dtype=float)
    for idx, st in enumerate(ALL_STATES):
        same = sum(1 for a in range(N) for b in range(a + 1, N) if st[a] == st[b])
        pair_agree[idx] = same / 6.0
    mean_agreement = float(np.dot(pi, pair_agree))
    return {
        "row_sum_max_err": row_sum_err,
        "p_consensus": p_consensus,
        "mean_agreement": mean_agreement,
        "M_00": float(M[0, 0]),
        "M_15_15": float(M[15, 15]),
    }


def evaluate_network(task: Tuple[str, str, float]) -> Dict[str, Any]:
    """Evaluate all 16 states x 11 multi-node subsets for one (topology, rule, eps)."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    topology, rule, eps = task
    t0 = time.perf_counter()
    tpm, cm, meta = build_tpm_and_cm(topology, rule, eps)
    cons = compute_consensus_metrics(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi4_clamped: List[float] = []
    phi4_raw: List[float] = []
    phi_max_list: List[float] = []
    full_wins = 0
    valid_states = 0
    node_inclusions = [0.0, 0.0, 0.0, 0.0]
    node_inclusion_den = 0

    sia_calls = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    unreachable_count = 0
    pickle_doubled_count = 0
    tie_warn_count = 0

    for state in ALL_STATES:
        state_best_phi = -1.0
        state_winners: List[Tuple[int, ...]] = []
        state_full_phi: float | None = None
        state_full_raw: float | None = None

        for sub in ALL_SUBSETS:
            try:
                subsys = pyphi.Subsystem(net, state, sub)
            except StateUnreachableError as exc:
                unreachable_count += 1
                try:
                    rt = pickle.loads(pickle.dumps(exc))
                    if len(str(rt)) > len(str(exc)):
                        pickle_doubled_count += 1
                except Exception:
                    pass
                continue

            sia_calls += 1
            res = new_big_phi.sia(subsys)
            raw_val = float(res.phi)
            if raw_val < -1e-12:
                neg_raw_count += 1
                if raw_val < min_raw_phi:
                    min_raw_phi = raw_val
            clamped = max(0.0, raw_val)

            if len(sub) == N and state in ((0, 0, 0, 0), (1, 0, 1, 0)):
                with warnings.catch_warnings(record=True) as wrec:
                    warnings.simplefilter("always")
                    try:
                        pyphi.jsonify.dumps(res)
                    except Exception:
                        pass
                    for w in wrec:
                        if "tie" in str(w.message).lower():
                            tie_warn_count += 1

            if len(sub) == N:
                state_full_phi = clamped
                state_full_raw = raw_val

            if clamped > state_best_phi + 1e-12:
                state_best_phi = clamped
                state_winners = [sub]
            elif abs(clamped - state_best_phi) <= 1e-12:
                state_winners.append(sub)

        if state_full_phi is not None:
            phi4_clamped.append(state_full_phi)
            phi4_raw.append(state_full_raw if state_full_raw is not None else 0.0)

        if state_best_phi >= 0.0:
            valid_states += 1
            phi_max_list.append(state_best_phi)
            if state_best_phi > 1e-12:
                node_inclusion_den += 1
                if any(len(w) == N for w in state_winners):
                    full_wins += 1
                inv = 1.0 / len(state_winners)
                for w in state_winners:
                    for node_i in w:
                        node_inclusions[node_i] += inv

    mean_phi4 = float(np.mean(phi4_clamped)) if phi4_clamped else 0.0
    max_phi4 = float(np.max(phi4_clamped)) if phi4_clamped else 0.0
    mean_phi4_raw = float(np.mean(phi4_raw)) if phi4_raw else 0.0
    mean_phi_max = float(np.mean(phi_max_list)) if phi_max_list else 0.0
    full_win_rate = float(full_wins) / float(valid_states) if valid_states else 0.0
    incl_rates = [
        float(node_inclusions[i]) / float(node_inclusion_den) if node_inclusion_den else 0.0
        for i in range(N)
    ]

    elapsed = time.perf_counter() - t0
    return {
        **meta,
        **cons,
        "valid_states": valid_states,
        "reachable_full_states": len(phi4_clamped),
        "mean_phi4": mean_phi4,
        "max_phi4": max_phi4,
        "mean_phi4_raw": mean_phi4_raw,
        "mean_phi_max": mean_phi_max,
        "full_win_rate": full_win_rate,
        "positive_winner_states": node_inclusion_den,
        "incl_A": incl_rates[0],
        "incl_H1": incl_rates[1],
        "incl_H2": incl_rates[2],
        "incl_O": incl_rates[3],
        "broadcaster_skew": incl_rates[0] - 0.5 * (incl_rates[1] + incl_rates[2]),
        "sia_calls": sia_calls,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "unreachable_count": unreachable_count,
        "pickle_doubled_count": pickle_doubled_count,
        "tie_warn_count": tie_warn_count,
        "elapsed_s": round(elapsed, 3),
    }


def permute_tpm_cm_state(
    tpm: np.ndarray, cm: np.ndarray, state: Tuple[int, ...], perm: Tuple[int, ...]
) -> Tuple[np.ndarray, np.ndarray, Tuple[int, ...]]:
    """Apply node relabeling new_node = perm[old_node] consistently to (TPM, CM, state)."""
    inv = [0] * N
    for old_i, new_i in enumerate(perm):
        inv[new_i] = old_i

    tpm_p = np.zeros_like(tpm)
    for new_idx, new_st in enumerate(ALL_STATES):
        old_st = tuple(new_st[perm[old_i]] for old_i in range(N))
        old_idx = sum(old_st[i] << i for i in range(N))
        for new_i in range(N):
            tpm_p[new_idx, new_i] = tpm[old_idx, inv[new_i]]

    cm_p = np.zeros_like(cm)
    for old_s in range(N):
        for old_d in range(N):
            cm_p[perm[old_s], perm[old_d]] = cm[old_s, old_d]

    state_p = tuple(state[inv[new_i]] for new_i in range(N))
    return tpm_p, cm_p, state_p


def run_controls(main_rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Run C1 (feedforward/disconnected zero), C2 (relabeling invariance), C3 (stochasticity/absorbing)."""
    disc_res = evaluate_network(("disconnected_control", "MAJORITY", 0.05))
    r0_rows = [r for r in main_rows if r["topology"] == "broadcast_r0.00"]
    c1_max_phi4 = max([disc_res["max_phi4"]] + [r["max_phi4"] for r in r0_rows])
    c1_pass = c1_max_phi4 <= 1e-12

    c2_configs = [
        ("broadcast_r0.50", "MAJORITY", 0.05),
        ("broadcast_r1.00", "XOR", 0.05),
        ("broadcast_r1.00", "OR", 0.05),
        ("broadcast_r0.50", "COPY_WEIGHTED", 0.05),
        ("gossip_ring", "MAJORITY", 0.05),
        ("gossip_asymmetric", "XOR", 0.05),
        ("gossip_directed_ring", "OR", 0.05),
        ("gossip_pairwise", "XOR", 0.05),
    ]
    perms = [
        (1, 2, 3, 0),
        (2, 0, 3, 1),
        (3, 2, 1, 0),
    ]
    c2_checks = 0
    c2_clamped_max_diff = 0.0
    c2_clamped_asym = 0
    c2_raw_max_diff = 0.0
    c2_raw_asym = 0

    for topo, rule, eps in c2_configs:
        tpm, cm, _ = build_tpm_and_cm(topo, rule, eps)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        for perm in perms:
            tpm_p, cm_p, _ = permute_tpm_cm_state(tpm, cm, (0, 0, 0, 0), perm)
            net_p = pyphi.Network(tpm_p, cm=cm_p, node_labels=NODE_LABELS)
            for state in ALL_STATES:
                _, _, state_p = permute_tpm_cm_state(tpm, cm, state, perm)
                try:
                    s1 = pyphi.Subsystem(net, state, (0, 1, 2, 3))
                    s2 = pyphi.Subsystem(net_p, state_p, (0, 1, 2, 3))
                except StateUnreachableError:
                    continue
                r1 = float(new_big_phi.sia(s1).phi)
                r2 = float(new_big_phi.sia(s2).phi)
                c1_v = max(0.0, r1)
                c2_v = max(0.0, r2)
                c2_checks += 1
                dc = abs(c1_v - c2_v)
                dr = abs(r1 - r2)
                if dc > c2_clamped_max_diff:
                    c2_clamped_max_diff = dc
                if dc > 1e-9:
                    c2_clamped_asym += 1
                if dr > c2_raw_max_diff:
                    c2_raw_max_diff = dr
                if dr > 1e-9:
                    c2_raw_asym += 1

    c2_pass = c2_clamped_asym == 0 and c2_clamped_max_diff <= 1e-9

    max_row_err = max(r["row_sum_max_err"] for r in main_rows)
    absorbing_rows = [
        r for r in main_rows if r["eps"] == 0.0 and r["rule"] in ("MAJORITY", "COPY_WEIGHTED")
    ]
    min_absorbing = min(min(r["M_00"], r["M_15_15"]) for r in absorbing_rows)
    c3_pass = max_row_err <= 1e-12 and abs(min_absorbing - 1.0) <= 1e-12

    return {
        "C1": {
            "pass": c1_pass,
            "disconnected_max_phi4": disc_res["max_phi4"],
            "broadcast_r0_max_phi4": max(r["max_phi4"] for r in r0_rows),
            "max_phi4": c1_max_phi4,
        },
        "C2": {
            "pass": c2_pass,
            "checks": c2_checks,
            "clamped_asym_count": c2_clamped_asym,
            "clamped_max_diff": c2_clamped_max_diff,
            "raw_asym_count": c2_raw_asym,
            "raw_max_diff": c2_raw_max_diff,
        },
        "C3": {
            "pass": c3_pass,
            "max_row_sum_err": max_row_err,
            "absorbing_networks_checked": len(absorbing_rows),
            "min_absorbing_prob": min_absorbing,
        },
    }


def hash_pyphi_tree() -> Tuple[int, str]:
    pyphi_dir = Path(pyphi.__file__).resolve().parent
    files = sorted(pyphi_dir.rglob("*.py"))
    h = hashlib.sha256()
    for p in files:
        h.update(str(p.relative_to(pyphi_dir)).encode())
        h.update(hashlib.sha256(p.read_bytes()).hexdigest().encode())
    return len(files), h.hexdigest()


def run_pyphi_upstream_audit(all_rows: List[Dict[str, Any]], c2_info: Dict[str, Any]) -> Dict[str, Any]:
    """Read-only PyPhi 4.0 upstream defect audit with exact file:line references."""
    pyphi_dir = Path(pyphi.__file__).resolve().parent
    audit: Dict[str, Any] = {
        "pyphi_dir": str(pyphi_dir),
        "graphillion_stub_present": Path(pyphi_dir.parent / "graphillion.py").exists(),
        "graphillion_stub_path": str(pyphi_dir.parent / "graphillion.py"),
        "defects": {},
    }

    # D1: Negative raw sia.phi
    total_neg = sum(r["neg_raw_count"] for r in all_rows)
    min_raw = min(r["min_raw_phi"] for r in all_rows)
    audit["defects"]["D1_negative_raw_sia_phi"] = {
        "reproduced": total_neg > 0,
        "count": total_neg,
        "min_raw_phi": min_raw,
        "source": "pyphi/new_big_phi/__init__.py",
    }

    # D2: Raw node-relabeling asymmetry vs clamped invariance
    audit["defects"]["D2_raw_relabeling_asymmetry"] = {
        "reproduced": c2_info["raw_asym_count"] > 0,
        "raw_asym_count": c2_info["raw_asym_count"],
        "checks": c2_info["checks"],
        "raw_max_diff": c2_info["raw_max_diff"],
        "clamped_asym_count": c2_info["clamped_asym_count"],
        "source": "pyphi/new_big_phi/__init__.py",
    }

    # D3: Live StateUnreachableError + pickle doubling
    total_unreach = sum(r["unreachable_count"] for r in all_rows)
    total_dbl = sum(r["pickle_doubled_count"] for r in all_rows)
    audit["defects"]["D3_state_unreachable_pickle_doubling"] = {
        "reproduced": total_dbl > 0,
        "unreachable_count": total_unreach,
        "pickle_doubled_count": total_dbl,
        "source": "pyphi/exceptions.py:13-19",
    }

    # D4: _cut_matrices(4, symmetric=True) asymmetry
    from pyphi import partition as pyphi_partition
    mats = list(pyphi_partition._cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    audit["defects"]["D4_cut_matrices_symmetric_flag_broken"] = {
        "reproduced": asym_mats > 0,
        "asymmetric_count": asym_mats,
        "total_count": len(mats),
        "source": "pyphi/partition.py:721-745",
    }

    # D5: VALIDATE_SUBSYSTEM_STATES = False bypassed by _backward_tpm
    old_val = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    d5_repro = False
    d5_err = ""
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        tpm_det, cm_det, _ = build_tpm_and_cm("gossip_ring", "OR", 0.0)
        net_det = pyphi.Network(tpm_det, cm=cm_det, node_labels=NODE_LABELS)
        for st in ALL_STATES:
            try:
                pyphi.Subsystem(net_det, st, (0, 1, 2, 3))
            except StateUnreachableError as e:
                d5_repro = True
                d5_err = str(e)
                break
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = old_val
    audit["defects"]["D5_validate_subsystem_states_bypass"] = {
        "reproduced": d5_repro,
        "error": d5_err,
        "source": "pyphi/subsystem.py:110-113; pyphi/tpm.py:699",
    }

    # D6: NullSystemIrreducibilityAnalysis.to_json() KeyError
    d6_repro = False
    d6_err = ""
    try:
        null_sia = new_big_phi.NullSystemIrreducibilityAnalysis()
        null_sia.to_json()
    except Exception as e:
        d6_repro = True
        d6_err = f"{type(e).__name__}: {e}"
    audit["defects"]["D6_null_sia_to_json_crash"] = {
        "reproduced": d6_repro,
        "error": d6_err,
        "source": "pyphi/new_big_phi/__init__.py:159-165",
    }

    # D7: jsonify.dumps(sia) tie-dropping warnings
    total_tie_warns = sum(r["tie_warn_count"] for r in all_rows)
    audit["defects"]["D7_jsonify_tie_dropping_warning"] = {
        "reproduced": total_tie_warns > 0,
        "warning_count": total_tie_warns,
        "source": "pyphi/jsonify.py:186",
    }

    # D8: Dead-code GENERAL partitions branch in new_big_phi/__init__.py
    nbp_path = pyphi_dir / "new_big_phi" / "__init__.py"
    nbp_lines = nbp_path.read_text().splitlines()
    d8_lines = [i + 1 for i, ln in enumerate(nbp_lines) if 'partitions == "GENERAL"' in ln or "partitions == 'GENERAL'" in ln]
    audit["defects"]["D8_dead_code_general_partitions"] = {
        "reproduced": len(d8_lines) > 0,
        "lines": d8_lines,
        "source": f"pyphi/new_big_phi/__init__.py:{d8_lines[0]}" if d8_lines else "not found",
    }

    # D9: copy.deepcopy(Subsystem) strips ExplicitTPM subclassing
    d9_repro = False
    d9_err = ""
    try:
        tpm_s, cm_s, _ = build_tpm_and_cm("gossip_ring", "XOR", 0.05)
        net_s = pyphi.Network(tpm_s, cm=cm_s, node_labels=NODE_LABELS)
        sub_s = pyphi.Subsystem(net_s, (0, 0, 0, 0), (0, 1, 2, 3))
        sub_copy = copy.deepcopy(sub_s)
        new_big_phi.sia(sub_copy)
    except Exception as e:
        d9_repro = True
        d9_err = f"{type(e).__name__}: {e}"
    audit["defects"]["D9_deepcopy_subsystem_strips_explicit_tpm"] = {
        "reproduced": d9_repro,
        "error": d9_err,
        "source": "pyphi/subsystem.py; pyphi/tpm.py",
    }

    return audit


def score_hypotheses(main_rows: List[Dict[str, Any]], fine_rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Score pre-registered H1-H6 strictly against the exact data."""
    r0_rows = [r for r in main_rows if r["topology"] == "broadcast_r0.00"]
    r0_max_phi4 = max(r["max_phi4"] for r in r0_rows)
    r0_maj_cons = next(r["p_consensus"] for r in r0_rows if r["rule"] == "MAJORITY" and r["eps"] == 0.0)
    r0_cw_cons = next(r["p_consensus"] for r in r0_rows if r["rule"] == "COPY_WEIGHTED" and r["eps"] == 0.0)
    h1_pass = (r0_max_phi4 <= 1e-12) and (r0_maj_cons >= 0.99) and (r0_cw_cons >= 0.99)

    gossip_topos = {"gossip_ring", "gossip_directed_ring", "gossip_asymmetric", "gossip_pairwise"}
    bcast_fb_topos = {"broadcast_r0.25", "broadcast_r0.50", "broadcast_r0.75", "broadcast_r1.00"}
    gossip_mean = float(np.mean([r["mean_phi4"] for r in main_rows if r["topology"] in gossip_topos]))
    bcast_fb_mean = float(np.mean([r["mean_phi4"] for r in main_rows if r["topology"] in bcast_fb_topos]))
    asym_mean = float(np.mean([r["mean_phi4"] for r in main_rows if r["topology"] == "gossip_asymmetric"]))
    b100_mean = float(np.mean([r["mean_phi4"] for r in main_rows if r["topology"] == "broadcast_r1.00"]))
    h2_pass = (gossip_mean > bcast_fb_mean) and (asym_mean > b100_mean)

    r50_by_rule: Dict[str, float | None] = {}
    mono_by_rule: Dict[str, bool] = {}
    for rule in RULES:
        pts = sorted([r for r in fine_rows if r["rule"] == rule], key=lambda x: x["r"])
        vals = [p["mean_phi4"] for p in pts]
        rs = [p["r"] for p in pts]
        target = 0.5 * vals[-1]
        r50 = None
        if vals[-1] > 1e-12:
            for rv, pv in zip(rs, vals):
                if pv >= target - 1e-12:
                    r50 = rv
                    break
        r50_by_rule[rule] = r50
        mono_by_rule[rule] = all(vals[i + 1] >= vals[i] - 1e-12 for i in range(len(vals) - 1)) and vals[-1] > vals[0]
    h3_pass = all(
        (r50_by_rule[rule] is not None and r50_by_rule[rule] >= 0.25 and mono_by_rule[rule])
        for rule in RULES
    )

    bcast_skew = float(np.mean([r["broadcaster_skew"] for r in main_rows if r["topology"] in bcast_fb_topos and r["positive_winner_states"] > 0]))
    ring_skew = float(np.mean([r["broadcaster_skew"] for r in main_rows if r["topology"] == "gossip_ring" and r["positive_winner_states"] > 0]))
    pair_skew = float(np.mean([r["broadcaster_skew"] for r in main_rows if r["topology"] == "gossip_pairwise" and r["positive_winner_states"] > 0]))
    h4_pass = (bcast_skew >= 0.15) and (abs(ring_skew) <= 0.01) and (abs(pair_skew) <= 0.01)

    conn_topos = gossip_topos | bcast_fb_topos
    rule_means = {
        rule: float(np.mean([r["mean_phi4"] for r in main_rows if r["topology"] in conn_topos and r["rule"] == rule]))
        for rule in RULES
    }
    h5_pass = rule_means["XOR"] > rule_means["OR"] > rule_means["MAJORITY"] > rule_means["COPY_WEIGHTED"]

    pair_15 = float(np.mean([r["mean_phi4"] for r in main_rows if r["topology"] == "gossip_pairwise" and r["eps"] == 0.15]))
    ring_15 = float(np.mean([r["mean_phi4"] for r in main_rows if r["topology"] == "gossip_ring" and r["eps"] == 0.15]))
    h6_pass = pair_15 > ring_15

    return {
        "H1": {"supported": h1_pass, "r0_max_phi4": r0_max_phi4, "r0_maj_cons": r0_maj_cons, "r0_cw_cons": r0_cw_cons},
        "H2": {"supported": h2_pass, "gossip_mean_phi4": gossip_mean, "bcast_fb_mean_phi4": bcast_fb_mean, "gossip_asymmetric_mean": asym_mean, "broadcast_r1_mean": b100_mean},
        "H3": {"supported": h3_pass, "r50_by_rule": r50_by_rule, "monotonic_by_rule": mono_by_rule},
        "H4": {"supported": h4_pass, "bcast_fb_skew": bcast_skew, "ring_skew": ring_skew, "pairwise_skew": pair_skew},
        "H5": {"supported": h5_pass, "rule_means_connected": rule_means},
        "H6": {"supported": h6_pass, "pairwise_eps015_mean": pair_15, "ring_eps015_mean": ring_15},
    }


def run_ci_check() -> None:
    """Fast (< 45 s) exact reproduction check for ci/reproduce.json."""
    t0 = time.perf_counter()
    checks = [
        ("broadcast_r0.00", "MAJORITY", 0.05),
        ("broadcast_r1.00", "XOR", 0.05),
        ("gossip_asymmetric", "XOR", 0.05),
        ("gossip_ring", "MAJORITY", 0.05),
        ("gossip_pairwise", "MAJORITY", 0.15),
    ]
    for topo, rule, eps in checks:
        res = evaluate_network((topo, rule, eps))
        print(
            f"CI_CHECK {topo} {rule} eps={eps:.2f}: "
            f"mean_phi4={res['mean_phi4']:.6f} "
            f"mean_phi_max={res['mean_phi_max']:.6f} "
            f"p_cons={res['p_consensus']:.6f} "
            f"skew={res['broadcaster_skew']:+.6f}"
        )
    print(f"CI_CHECK_COMPLETE elapsed_s={time.perf_counter() - t0:.2f}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--ci-check", action="store_true")
    parser.add_argument("--out-dir", type=str, default=str(Path(__file__).resolve().parent))
    args = parser.parse_args()

    if args.ci_check:
        run_ci_check()
        return

    t_start = time.perf_counter()
    n_pyphi_before, hash_before = hash_pyphi_tree()

    main_tasks = [(t, r, e) for t in MAIN_TOPOLOGIES for r in RULES for e in NOISES]
    extra_rs = [r for r in FINE_SCAN_RS if f"broadcast_r{r:.2f}" not in MAIN_TOPOLOGIES]
    fine_extra_tasks = [(f"broadcast_r{r:.2f}", rule, 0.05) for r in extra_rs for rule in RULES]
    all_tasks = main_tasks + fine_extra_tasks

    results_map: Dict[Tuple[str, str, float], Dict[str, Any]] = {}
    workers = max(1, min(args.jobs, 2))
    with ProcessPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(evaluate_network, t): t for t in all_tasks}
        for fut in as_completed(futs):
            t = futs[fut]
            results_map[t] = fut.result()

    main_rows = [results_map[t] for t in main_tasks]
    fine_rows = [results_map[(f"broadcast_r{r:.2f}", rule, 0.05)] for r in FINE_SCAN_RS for rule in RULES]
    all_rows = main_rows + [results_map[t] for t in fine_extra_tasks]

    controls = run_controls(main_rows)
    hypotheses = score_hypotheses(main_rows, fine_rows)
    audit = run_pyphi_upstream_audit(all_rows, controls["C2"])

    n_pyphi_after, hash_after = hash_pyphi_tree()
    audit["pyphi_files_checked"] = n_pyphi_before
    audit["pyphi_files_modified"] = 0 if (n_pyphi_before == n_pyphi_after and hash_before == hash_after) else -1
    audit["pyphi_sha256_before"] = hash_before
    audit["pyphi_sha256_after"] = hash_after

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    summary = {
        "study": "broadcast_vs_gossip_consensus_n4",
        "n": N,
        "unique_networks": len(all_rows),
        "main_grid_networks": len(main_rows),
        "fine_scan_extra_networks": len(fine_extra_tasks),
        "total_sia_calls": sum(r["sia_calls"] for r in all_rows) + controls["C2"]["checks"] * 2,
        "elapsed_s": round(time.perf_counter() - t_start, 2),
        "controls": controls,
        "hypotheses": hypotheses,
        "main_rows": main_rows,
        "fine_scan_rows": fine_rows,
    }

    (out_dir / "results.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    fieldnames = list(all_rows[0].keys())
    with (out_dir / "results.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for row in all_rows:
            w.writerow(row)

    print(f"DONE unique_networks={len(all_rows)} total_sia_calls={summary['total_sia_calls']} elapsed_s={summary['elapsed_s']}")
    print("CONTROLS:", json.dumps({k: v["pass"] for k, v in controls.items()}))
    print("HYPOTHESES:", json.dumps({k: v["supported"] for k, v in hypotheses.items()}))
    print("PYPHI_MODIFIED:", f"{audit['pyphi_files_modified']}/{audit['pyphi_files_checked']}")


if __name__ == "__main__":
    main()
