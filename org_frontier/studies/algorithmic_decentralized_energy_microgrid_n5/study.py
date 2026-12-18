#!/usr/bin/env python3
"""Exact IIT-4.0 study of a 5-node Peer-to-Peer Community Microgrid Trading Consortium.

Nodes (indices 0..4):
  0: P1 (Prosumer 1)
  1: P2 (Prosumer 2, mirror-symmetric peer to P1)
  2: M  (Local Market-Clearing Algorithm)
  3: S  (Shared Community Storage)
  4: U  (Distribution Utility Regulator)

Sweep:
  market-clearing opacity m in {0.0, 0.5, 1.0}
  bilateral peer-to-peer trading b in {0.0, 0.5, 1.0}
  logic rules in {AND, XOR, MAJ}
  base noise eps = 0.05 (27 main systems)
  + 6 C1 U-decoupled controls
  + 6 C3 eps = 0.50 collapse controls
  Total: 39 exact n = 5 systems.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import hashlib
import inspect
import itertools
import json
import os
import pathlib
import time
from typing import Any, Dict, List, Sequence, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import Network, Subsystem, config, convert
from pyphi.new_big_phi import maximal_complex, sia

config.WELCOME_OFF = True
config.PARALLEL = False
config.PROGRESS_BARS = False

NODES: Tuple[str, ...] = ("P1", "P2", "M", "S", "U")
N_NODES = 5
RULES: Tuple[str, ...] = ("AND", "XOR", "MAJ")
M_GRID: Tuple[float, ...] = (0.0, 0.5, 1.0)
B_GRID: Tuple[float, ...] = (0.0, 0.5, 1.0)
BASE_EPS = 0.05
TIE_TOL = 1e-9

# Precompute all 32 states in PyPhi little-endian order
ALL_STATES: Tuple[Tuple[int, ...], ...] = tuple(
    tuple(int(bit) for bit in convert.le_index2state(idx, N_NODES))
    for idx in range(1 << N_NODES)
)


def pyphi_tree_sha256() -> Tuple[int, str]:
    root = pathlib.Path(pyphi.__file__).parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(root)).encode("utf-8"))
        h.update(f.read_bytes())
    return len(files), h.hexdigest()


def apply_rule(rule: str, xs: Sequence[int]) -> int:
    if rule == "AND":
        return 1 if all(xs) else 0
    if rule == "XOR":
        return int(sum(xs) % 2)
    if rule == "MAJ":
        return 1 if (2 * sum(xs) >= len(xs)) else 0
    raise ValueError(f"Unknown rule: {rule}")


def noisy(target: int, eps: float) -> float:
    return (1.0 - eps) if target == 1 else eps


def build_tpm_and_cm(
    m: float,
    b: float,
    rule: str,
    eps: float = BASE_EPS,
    decouple_u: bool = False,
) -> Tuple[np.ndarray, np.ndarray]:
    """Build exact 32x5 state-by-node TPM (little-endian) and exact 5x5 binary CM."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=np.float64)
    for idx, (p1, p2, ms, ss, u) in enumerate(ALL_STATES):
        r_ms_ss = noisy(apply_rule(rule, (ms, ss)), eps)
        p_p1 = (1.0 - b) * r_ms_ss + b * noisy(p2, eps)
        p_p2 = (1.0 - b) * r_ms_ss + b * noisy(p1, eps)

        if decouple_u:
            r_m = noisy(apply_rule(rule, (p1, p2, ss)), eps)
            p_m = (1.0 - m) * r_m + m * noisy(ss, eps)
            p_u = noisy(u, eps)
        else:
            r_m = noisy(apply_rule(rule, (p1, p2, ss, u)), eps)
            p_m = (1.0 - m) * r_m + m * noisy(ss, eps)
            p_u = (1.0 - m) * r_ms_ss + m * noisy(u, eps)

        r_s = noisy(apply_rule(rule, (p1, p2, ms)), eps)
        p_s = (1.0 - m) * r_s + m * noisy(ms, eps)

        tpm[idx, 0] = p_p1
        tpm[idx, 1] = p_p2
        tpm[idx, 2] = p_m
        tpm[idx, 3] = p_s
        tpm[idx, 4] = p_u

    # Exact connectivity matrix from functional dependence in TPM
    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    if eps != 0.5:
        for i in range(N_NODES):
            bit = 1 << i
            for j in range(N_NODES):
                depends = False
                for idx in range(1 << N_NODES):
                    if idx & bit:
                        continue
                    if abs(tpm[idx, j] - tpm[idx | bit, j]) > 1e-12:
                        depends = True
                        break
                if depends:
                    cm[i, j] = 1
    return tpm, cm


def is_strongly_connected(cm: np.ndarray, subset: Tuple[int, ...]) -> bool:
    """Return True iff induced subgraph on subset is strongly connected."""
    k = len(subset)
    if k <= 1:
        return False
    # Forward reachability from subset[0]
    for reverse in (False, True):
        visited = {0}
        stack = [0]
        while stack:
            u = stack.pop()
            for v in range(k):
                if v in visited:
                    continue
                edge = cm[subset[v], subset[u]] if reverse else cm[subset[u], subset[v]]
                if edge:
                    visited.add(v)
                    stack.append(v)
        if len(visited) != k:
            return False
    return True


def subset_label(subset: Tuple[int, ...]) -> str:
    return "{" + ",".join(NODES[i] for i in subset) + "}"


def swap_p1_p2_state(state: Tuple[int, ...]) -> Tuple[int, ...]:
    return (state[1], state[0], state[2], state[3], state[4])


def swap_p1_p2_subset(subset: Tuple[int, ...]) -> Tuple[int, ...]:
    mapped = []
    for i in subset:
        if i == 0:
            mapped.append(1)
        elif i == 1:
            mapped.append(0)
        else:
            mapped.append(i)
    return tuple(sorted(mapped))


def check_mirror_tpm_cm(tpm: np.ndarray, cm: np.ndarray) -> Tuple[float, bool]:
    max_diff = 0.0
    for idx, st in enumerate(ALL_STATES):
        swapped_st = swap_p1_p2_state(st)
        swapped_idx = convert.state2le_index(swapped_st)
        row = tpm[idx]
        srow = tpm[swapped_idx]
        swapped_row = np.array([srow[1], srow[0], srow[2], srow[3], srow[4]])
        diff = float(np.max(np.abs(row - swapped_row)))
        if diff > max_diff:
            max_diff = diff
    perm = [1, 0, 2, 3, 4]
    cm_swapped = cm[np.ix_(perm, perm)]
    cm_ok = bool(np.array_equal(cm, cm_swapped))
    return max_diff, cm_ok


def evaluate_cell(task: Dict[str, Any]) -> Dict[str, Any]:
    """Evaluate one n = 5 system across all 32 states."""
    t0 = time.perf_counter()
    cell_id = task["cell_id"]
    kind = task["kind"]
    m = task["m"]
    b = task["b"]
    rule = task["rule"]
    eps = task["eps"]
    decouple_u = task["decouple_u"]
    check_mc_bias = task.get("check_mc_bias", False)

    tpm, cm = build_tpm_and_cm(m=m, b=b, rule=rule, eps=eps, decouple_u=decouple_u)
    tpm_sym_diff, cm_sym_ok = check_mirror_tpm_cm(tpm, cm)

    net = Network(tpm, cm=cm, node_labels=NODES)

    # Candidate multi-node subsets (|S| >= 2) that are strongly connected in cm
    all_multi_subsets: List[Tuple[int, ...]] = [
        sub for k in range(2, N_NODES + 1) for sub in itertools.combinations(range(N_NODES), k)
    ]
    sc_subsets = [sub for sub in all_multi_subsets if is_strongly_connected(cm, sub)]
    full_tuple = tuple(range(N_NODES))

    sia_calls = 0
    phi5_raw: List[float] = []
    phi5_clamped: List[float] = []
    neg_phi_count = 0
    min_raw_phi = 0.0

    # Per-state subset phi dictionary (for C2 mirror check)
    subset_phi_by_state: Dict[Tuple[int, ...], Dict[Tuple[int, ...], float]] = {}

    positive_states = 0
    unique_5_wins = 0
    unique_ms_wins = 0
    p1p2_win_or_tie = 0
    exact_tie_states = 0
    node_inclusions = {n: 0 for n in NODES}
    winning_complex_counts: Dict[str, int] = {}

    mc_p1_only_wins = 0
    mc_p2_only_wins = 0
    mc_singleton_wins = 0
    mc_tie_count = 0

    for st in ALL_STATES:
        st_phis: Dict[Tuple[int, ...], float] = {}

        # Always compute exact whole-system sia for full 5-node system
        sub5 = Subsystem(net, st, full_tuple)
        res5 = sia(sub5)
        sia_calls += 1
        raw5 = float(res5.phi)
        st_phis[full_tuple] = raw5
        phi5_raw.append(raw5)
        phi5_clamped.append(max(0.0, raw5))
        if raw5 < -TIE_TOL:
            neg_phi_count += 1
            if raw5 < min_raw_phi:
                min_raw_phi = raw5

        # Evaluate all other strongly-connected multi-node subsets
        for sub in sc_subsets:
            if sub == full_tuple:
                continue
            s_obj = Subsystem(net, st, sub)
            r = sia(s_obj)
            sia_calls += 1
            raw = float(r.phi)
            st_phis[sub] = raw
            if raw < -TIE_TOL:
                neg_phi_count += 1
                if raw < min_raw_phi:
                    min_raw_phi = raw

        subset_phi_by_state[st] = st_phis

        # Determine winning multi-node complex(es) (clamped > TIE_TOL)
        best_phi = max((max(0.0, v) for v in st_phis.values()), default=0.0)
        if best_phi > TIE_TOL:
            positive_states += 1
            winners = sorted([s for s, v in st_phis.items() if max(0.0, v) >= best_phi - TIE_TOL])
            if len(winners) > 1:
                exact_tie_states += 1
            if len(winners) == 1 and winners[0] == full_tuple:
                unique_5_wins += 1
            if len(winners) == 1 and winners[0] == (2, 3):
                unique_ms_wins += 1
            if (0, 1) in winners:
                p1p2_win_or_tie += 1
            # Node inclusion: node appears in at least one winning complex (or fractional? We track both exact-any and strict-all; standard is union/any winning complex)
            included_nodes = set()
            for w in winners:
                for idx in w:
                    included_nodes.add(NODES[idx])
            for n in included_nodes:
                node_inclusions[n] += 1

            w_key = " | ".join(subset_label(w) for w in winners)
            winning_complex_counts[w_key] = winning_complex_counts.get(w_key, 0) + 1

            if check_mc_bias and len(winners) > 1:
                # Check PyPhi's own maximal_complex() on tied states
                mc = maximal_complex(net, st)
                mc_nodes = tuple(sorted(mc.node_indices)) if mc is not None and hasattr(mc, "node_indices") else ()
                mc_tie_count += 1
                if len(mc_nodes) == 1:
                    mc_singleton_wins += 1
                elif 0 in mc_nodes and 1 not in mc_nodes:
                    mc_p1_only_wins += 1
                elif 1 in mc_nodes and 0 not in mc_nodes:
                    mc_p2_only_wins += 1

    # C2 mirror-symmetry check across all evaluated (state, subset) pairs
    pos_sym_pairs = 0
    pos_sym_breaks = 0
    max_pos_sym_diff = 0.0
    neg_sym_pairs = 0
    neg_sym_breaks = 0
    max_neg_sym_diff = 0.0
    sign_flip_breaks = 0
    example_breaks: List[Dict[str, Any]] = []

    seen_pairs = set()
    for st in ALL_STATES:
        sw_st = swap_p1_p2_state(st)
        for sub, val in subset_phi_by_state[st].items():
            sw_sub = swap_p1_p2_subset(sub)
            if sw_sub not in subset_phi_by_state[sw_st]:
                continue
            pair_key = tuple(sorted([(st, sub), (sw_st, sw_sub)]))
            if pair_key in seen_pairs:
                continue
            seen_pairs.add(pair_key)
            val2 = subset_phi_by_state[sw_st][sw_sub]
            diff = abs(val - val2)
            if val > TIE_TOL or val2 > TIE_TOL:
                pos_sym_pairs += 1
                if diff > 1e-6:
                    pos_sym_breaks += 1
                    if diff > max_pos_sym_diff:
                        max_pos_sym_diff = diff
                    if (val > TIE_TOL) != (val2 > TIE_TOL):
                        sign_flip_breaks += 1
                    if len(example_breaks) < 3:
                        example_breaks.append({
                            "state_a": list(st),
                            "subset_a": list(sub),
                            "phi_a": round(val, 9),
                            "state_b": list(sw_st),
                            "subset_b": list(sw_sub),
                            "phi_b": round(val2, 9),
                            "abs_diff": round(diff, 9),
                            "kind": "positive_or_sign_flip",
                        })
            elif val < -TIE_TOL or val2 < -TIE_TOL:
                neg_sym_pairs += 1
                if diff > 1e-6:
                    neg_sym_breaks += 1
                    if diff > max_neg_sym_diff:
                        max_neg_sym_diff = diff
                    if len(example_breaks) < 5:
                        example_breaks.append({
                            "state_a": list(st),
                            "subset_a": list(sub),
                            "phi_a": round(val, 9),
                            "state_b": list(sw_st),
                            "subset_b": list(sw_sub),
                            "phi_b": round(val2, 9),
                            "abs_diff": round(diff, 9),
                            "kind": "negative",
                        })

    elapsed = time.perf_counter() - t0
    denom = positive_states if positive_states > 0 else 1

    return {
        "cell_id": cell_id,
        "kind": kind,
        "m": m,
        "b": b,
        "rule": rule,
        "eps": eps,
        "decouple_u": decouple_u,
        "n_edges": int(np.sum(cm)),
        "n_sc_subsets": len(sc_subsets),
        "sia_calls": sia_calls,
        "elapsed_s": round(elapsed, 3),
        "tpm_sym_max_diff": tpm_sym_diff,
        "cm_sym_ok": cm_sym_ok,
        "mean_phi5_clamped": float(np.mean(phi5_clamped)),
        "max_phi5_clamped": float(np.max(phi5_clamped)),
        "mean_phi5_raw": float(np.mean(phi5_raw)),
        "positive_states": positive_states,
        "unique_5_wins": unique_5_wins,
        "unique_5_win_pct": 100.0 * unique_5_wins / denom if positive_states > 0 else 0.0,
        "unique_ms_wins": unique_ms_wins,
        "unique_ms_win_pct": 100.0 * unique_ms_wins / denom if positive_states > 0 else 0.0,
        "p1p2_win_or_tie": p1p2_win_or_tie,
        "p1p2_win_or_tie_pct": 100.0 * p1p2_win_or_tie / denom if positive_states > 0 else 0.0,
        "exact_tie_states": exact_tie_states,
        "inc_P1_pct": 100.0 * node_inclusions["P1"] / denom if positive_states > 0 else 0.0,
        "inc_P2_pct": 100.0 * node_inclusions["P2"] / denom if positive_states > 0 else 0.0,
        "inc_M_pct": 100.0 * node_inclusions["M"] / denom if positive_states > 0 else 0.0,
        "inc_S_pct": 100.0 * node_inclusions["S"] / denom if positive_states > 0 else 0.0,
        "inc_U_pct": 100.0 * node_inclusions["U"] / denom if positive_states > 0 else 0.0,
        "neg_phi_count": neg_phi_count,
        "min_raw_phi": min_raw_phi,
        "pos_sym_pairs": pos_sym_pairs,
        "pos_sym_breaks": pos_sym_breaks,
        "max_pos_sym_diff": max_pos_sym_diff,
        "sign_flip_breaks": sign_flip_breaks,
        "neg_sym_pairs": neg_sym_pairs,
        "neg_sym_breaks": neg_sym_breaks,
        "max_neg_sym_diff": max_neg_sym_diff,
        "example_breaks": example_breaks,
        "winning_complex_counts": winning_complex_counts,
        "mc_tie_count": mc_tie_count,
        "mc_p1_only_wins": mc_p1_only_wins,
        "mc_p2_only_wins": mc_p2_only_wins,
        "mc_singleton_wins": mc_singleton_wins,
    }


def build_task_list(quick: bool = False) -> List[Dict[str, Any]]:
    tasks: List[Dict[str, Any]] = []
    if quick:
        # Representative subset covering all 3 rules + all 3 controls in <25s
        for rule, m, b in [
            ("AND", 0.0, 0.0),
            ("XOR", 0.0, 0.0),
            ("AND", 1.0, 0.0),
            ("XOR", 1.0, 0.0),
            ("MAJ", 1.0, 0.0),
            ("MAJ", 1.0, 1.0),
        ]:
            tasks.append({
                "cell_id": f"main_{rule}_m{m:.1f}_b{b:.1f}",
                "kind": "main",
                "m": m,
                "b": b,
                "rule": rule,
                "eps": BASE_EPS,
                "decouple_u": False,
                "check_mc_bias": False,
            })
        tasks.append({
            "cell_id": "c1_AND_m0.0_b0.0",
            "kind": "c1_u_decoupled",
            "m": 0.0,
            "b": 0.0,
            "rule": "AND",
            "eps": BASE_EPS,
            "decouple_u": True,
            "check_mc_bias": False,
        })
        tasks.append({
            "cell_id": "c3_AND_m0.0_b0.0",
            "kind": "c3_eps050",
            "m": 0.0,
            "b": 0.0,
            "rule": "AND",
            "eps": 0.50,
            "decouple_u": False,
            "check_mc_bias": False,
        })
        return tasks

    # Full 39-system suite
    for rule in RULES:
        for m in M_GRID:
            for b in B_GRID:
                tasks.append({
                    "cell_id": f"main_{rule}_m{m:.1f}_b{b:.1f}",
                    "kind": "main",
                    "m": m,
                    "b": b,
                    "rule": rule,
                    "eps": BASE_EPS,
                    "decouple_u": False,
                    "check_mc_bias": True,
                })
    for rule in RULES:
        for (m, b) in [(0.0, 0.0), (0.5, 0.5)]:
            tasks.append({
                "cell_id": f"c1_{rule}_m{m:.1f}_b{b:.1f}",
                "kind": "c1_u_decoupled",
                "m": m,
                "b": b,
                "rule": rule,
                "eps": BASE_EPS,
                "decouple_u": True,
                "check_mc_bias": False,
            })
    for rule in RULES:
        for (m, b) in [(0.0, 0.0), (0.5, 0.5)]:
            tasks.append({
                "cell_id": f"c3_{rule}_m{m:.1f}_b{b:.1f}",
                "kind": "c3_eps050",
                "m": m,
                "b": b,
                "rule": rule,
                "eps": 0.50,
                "decouple_u": False,
                "check_mc_bias": False,
            })
    return tasks


def _loc(obj: Any) -> str:
    try:
        f = inspect.getsourcefile(obj)
        lines, start = inspect.getsourcelines(obj)
        rel = f.split("site-packages/")[-1] if f and "site-packages/" in f else str(f)
        return f"{rel}:{start}-{start + len(lines) - 1}"
    except Exception:
        return "unknown"


def run_pyphi_audit(main_rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Empirically audit PyPhi 4.0 on the microgrid n = 5 networks."""
    issues: List[Dict[str, Any]] = []

    # 1. Mirror-symmetry violations & negative sia.phi from full sweep
    total_pos_pairs = sum(r["pos_sym_pairs"] for r in main_rows)
    total_pos_breaks = sum(r["pos_sym_breaks"] for r in main_rows)
    max_pos_diff = max((r["max_pos_sym_diff"] for r in main_rows), default=0.0)
    total_sign_flips = sum(r["sign_flip_breaks"] for r in main_rows)
    total_neg_pairs = sum(r["neg_sym_pairs"] for r in main_rows)
    total_neg_breaks = sum(r["neg_sym_breaks"] for r in main_rows)
    max_neg_diff = max((r["max_neg_sym_diff"] for r in main_rows), default=0.0)
    total_neg_phi = sum(r["neg_phi_count"] for r in main_rows)
    min_raw_phi = min((r["min_raw_phi"] for r in main_rows), default=0.0)
    sym_examples = []
    for r in main_rows:
        for ex in r["example_breaks"]:
            sym_examples.append({"cell_id": r["cell_id"], **ex})
            if len(sym_examples) >= 5:
                break
        if len(sym_examples) >= 5:
            break

    issues.append({
        "id": "PYPHI-MG5-01",
        "title": "Exact mirror-symmetry violations and negative sia.phi in n=5 whole-system sia()",
        "severity": "high" if (total_pos_breaks > 0 or total_neg_breaks > 0) else "info",
        "reproduced": bool(total_pos_breaks > 0 or total_neg_breaks > 0 or total_neg_phi > 0),
        "location": _loc(sia),
        "metrics": {
            "pos_sym_pairs": total_pos_pairs,
            "pos_sym_breaks": total_pos_breaks,
            "max_pos_sym_diff": round(max_pos_diff, 9),
            "sign_flip_breaks": total_sign_flips,
            "neg_sym_pairs": total_neg_pairs,
            "neg_sym_breaks": total_neg_breaks,
            "max_neg_sym_diff": round(max_neg_diff, 9),
            "total_neg_phi_calls": total_neg_phi,
            "min_raw_phi": round(min_raw_phi, 9),
        },
        "examples": sym_examples,
        "minimal_reproducer": (
            "Build mirror-symmetric n=5 microgrid TPM/CM (P1<->P2 invariant to 0.0), "
            "call pyphi.new_big_phi.sia(Subsystem(net, state, subset)) on mirror pairs (state, subset) "
            "and (swap_P1_P2(state), swap_P1_P2(subset)); observe sia.phi < 0 and/or |phi_a - phi_b| > 1e-6."
        ),
    })

    # 2. maximal_complex() singleton selection & relabeling/tie-breaking bias
    tpm_tie, cm_tie = build_tpm_and_cm(m=1.0, b=1.0, rule="AND", eps=BASE_EPS)
    net_tie = Network(tpm_tie, cm=cm_tie, node_labels=NODES)
    # Also test relabeling P1 <-> P2 on (m=1.0, b=1.0) and singleton behavior on (m=1.0, b=0.0)
    mc_tie_winners: Dict[str, int] = {}
    for st in ALL_STATES[:16]:
        mc = maximal_complex(net_tie, st)
        lbl = subset_label(tuple(sorted(mc.node_indices))) if mc is not None else "None"
        mc_tie_winners[lbl] = mc_tie_winners.get(lbl, 0) + 1

    # Permute node order: put M,S first then P1,P2,U to check relabeling sensitivity
    perm = [2, 3, 0, 1, 4]
    tpm_perm = np.zeros_like(tpm_tie)
    for idx, st in enumerate(ALL_STATES):
        st_perm = tuple(st[p] for p in perm)
        idx_perm = convert.state2le_index(st_perm)
        tpm_perm[idx_perm] = tpm_tie[idx, perm]
    cm_perm = cm_tie[np.ix_(perm, perm)]
    net_perm = Network(tpm_perm, cm=cm_perm, node_labels=tuple(NODES[p] for p in perm))
    inv_perm = {new_i: old_i for new_i, old_i in enumerate(perm)}
    relabel_flips = 0
    for st in ALL_STATES[:16]:
        mc1 = maximal_complex(net_tie, st)
        st_p = tuple(st[p] for p in perm)
        mc2 = maximal_complex(net_perm, st_p)
        set1 = tuple(sorted(mc1.node_indices)) if mc1 is not None else ()
        set2 = tuple(sorted(inv_perm[i] for i in mc2.node_indices)) if mc2 is not None else ()
        if set1 != set2:
            relabel_flips += 1

    # Check singleton selection in maximal_complex on (m=1.0, b=0.0, MAJ)
    tpm_sing, cm_sing = build_tpm_and_cm(m=1.0, b=0.0, rule="MAJ", eps=BASE_EPS)
    net_sing = Network(tpm_sing, cm=cm_sing, node_labels=NODES)
    sing_count = 0
    sing_example = None
    for st in ALL_STATES:
        mc = maximal_complex(net_sing, st)
        if mc is not None and len(mc.node_indices) == 1:
            sing_count += 1
            if sing_example is None:
                sing_example = {
                    "state": list(st),
                    "node": NODES[mc.node_indices[0]],
                    "phi": round(float(mc.phi), 6),
                }

    issues.append({
        "id": "PYPHI-MG5-02",
        "title": "maximal_complex() relabeling sensitivity on tied dyads and singleton complex selection",
        "severity": "medium",
        "reproduced": bool(relabel_flips > 0 or sing_count > 0),
        "location": _loc(maximal_complex),
        "metrics": {
            "m1_b1_AND_mc_winners_16states": mc_tie_winners,
            "relabel_flips_out_of_16": relabel_flips,
            "singleton_wins_m1_b0_MAJ_32states": sing_count,
            "singleton_example": sing_example,
            "sweep_mc_tie_count": sum(r["mc_tie_count"] for r in main_rows),
            "sweep_mc_p1_only": sum(r["mc_p1_only_wins"] for r in main_rows),
            "sweep_mc_p2_only": sum(r["mc_p2_only_wins"] for r in main_rows),
            "sweep_mc_singletons": sum(r["mc_singleton_wins"] for r in main_rows),
        },
        "minimal_reproducer": (
            "Call pyphi.new_big_phi.maximal_complex(net, state) on (m=1.0, b=1.0, AND) vs node-permuted "
            "[M,S,P1,P2,U] network, and on (m=1.0, b=0.0, MAJ); observe relabeling-dependent winner flips "
            "and/or size-1 singleton complexes returned as maximal_complex."
        ),
    })

    # 3. cm=None vs explicit cm slowdown and Phi drift
    tpm_sp, cm_sp = build_tpm_and_cm(m=1.0, b=0.0, rule="XOR", eps=BASE_EPS)
    net_exp = Network(tpm_sp, cm=cm_sp, node_labels=NODES)
    net_none = Network(tpm_sp, cm=None, node_labels=NODES)
    probe_states = ALL_STATES[:8]
    t0 = time.perf_counter()
    phis_exp = [float(sia(Subsystem(net_exp, st, tuple(range(N_NODES)))).phi) for st in probe_states]
    t_exp = time.perf_counter() - t0
    t0 = time.perf_counter()
    phis_none = [float(sia(Subsystem(net_none, st, tuple(range(N_NODES)))).phi) for st in probe_states]
    t_none = time.perf_counter() - t0
    cm_none_max_diff = max(abs(a - b) for a, b in zip(phis_exp, phis_none))
    cm_none_slowdown = t_none / max(t_exp, 1e-9)

    issues.append({
        "id": "PYPHI-MG5-03",
        "title": "cm=None dense-graph default causes severe slowdown and/or Phi drift on sparse n=5 networks",
        "severity": "high" if (cm_none_slowdown >= 5.0 or cm_none_max_diff > 1e-6) else "medium",
        "reproduced": bool(cm_none_slowdown >= 2.0 or cm_none_max_diff > 1e-6),
        "location": _loc(Network.__init__),
        "metrics": {
            "cell": "XOR_m1.0_b0.0",
            "n_states_probed": len(probe_states),
            "explicit_cm_s": round(t_exp, 4),
            "cm_none_s": round(t_none, 4),
            "slowdown_x": round(cm_none_slowdown, 2),
            "max_abs_phi_diff": round(cm_none_max_diff, 9),
        },
        "minimal_reproducer": (
            "Compare pyphi.new_big_phi.sia(Subsystem(Network(tpm, cm=cm), st)) vs "
            "Network(tpm, cm=None) on (XOR, m=1.0, b=0.0, n=5) across 8 states."
        ),
    })

    # 4. sbn2sbs -> sbs2sbn round-trip floating-point drift mutating infer_cm()
    networks_mutated = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    for rule in RULES:
        for m in M_GRID:
            for b in B_GRID:
                tpm_orig, cm_orig = build_tpm_and_cm(m=m, b=b, rule=rule, eps=BASE_EPS)
                sbs = convert.state_by_node2state_by_state(tpm_orig)
                sbn_rt = convert.state_by_state2state_by_node(sbs)
                sbn_rt_2d = convert.to_2dimensional(sbn_rt)
                drift = float(np.max(np.abs(tpm_orig - sbn_rt_2d)))
                if drift > max_rt_drift:
                    max_rt_drift = drift
                cm_inferred = pyphi.tpm.ExplicitTPM(sbn_rt).infer_cm()
                false_edges = int(np.sum((cm_inferred == 1) & (cm_orig == 0)))
                if false_edges > 0:
                    networks_mutated += 1
                    total_false_edges += false_edges

    issues.append({
        "id": "PYPHI-MG5-04",
        "title": "sbn2sbs -> sbs2sbn round-trip float drift injects false edges via infer_cm()",
        "severity": "high" if networks_mutated > 0 else "info",
        "reproduced": bool(networks_mutated > 0),
        "location": _loc(pyphi.tpm.ExplicitTPM.infer_cm),
        "metrics": {
            "main_networks_tested": 27,
            "networks_mutated": networks_mutated,
            "total_false_edges": total_false_edges,
            "max_roundtrip_tpm_drift": max_rt_drift,
        },
        "minimal_reproducer": (
            "sbn_rt = pyphi.convert.state_by_state2state_by_node(pyphi.convert.state_by_node2state_by_state(tpm)); "
            "cm_inf = pyphi.tpm.ExplicitTPM(sbn_rt).infer_cm() # injects false 1s where exact CM has 0s due to ~1e-16 float drift."
        ),
    })

    # 5. PRECISION = 6 vs PRECISION = 13 stability probe on n = 5 main cells
    prec_flips = 0
    prec_diffs = 0
    max_prec_diff = 0.0
    prec_example = None
    probe_cells = [("AND", 0.5, 0.5), ("XOR", 0.5, 0.5), ("MAJ", 0.5, 0.5), ("AND", 0.0, 0.0)]
    old_prec = config.PRECISION
    try:
        for rule, m, b in probe_cells:
            tpm_p, cm_p = build_tpm_and_cm(m=m, b=b, rule=rule, eps=BASE_EPS)
            net_p = Network(tpm_p, cm=cm_p, node_labels=NODES)
            for st in ALL_STATES[:8]:
                config.PRECISION = 13
                phi13 = float(sia(Subsystem(net_p, st, tuple(range(N_NODES)))).phi)
                config.PRECISION = 6
                phi6 = float(sia(Subsystem(net_p, st, tuple(range(N_NODES)))).phi)
                d = abs(phi13 - phi6)
                if d > 1e-6:
                    prec_diffs += 1
                    if d > max_prec_diff:
                        max_prec_diff = d
                        prec_example = {
                            "rule": rule, "m": m, "b": b, "state": list(st),
                            "phi13": round(phi13, 9), "phi6": round(phi6, 9), "abs_diff": round(d, 9),
                        }
                if (phi13 > TIE_TOL) != (phi6 > TIE_TOL):
                    prec_flips += 1
    finally:
        config.PRECISION = old_prec

    issues.append({
        "id": "PYPHI-MG5-05",
        "title": "PRECISION=6 vs PRECISION=13 stability audit on n=5 microgrid networks",
        "severity": "medium" if (prec_diffs > 0 or prec_flips > 0) else "info",
        "reproduced": bool(prec_diffs > 0 or prec_flips > 0),
        "location": "pyphi/conf.py (config.PRECISION)",
        "metrics": {
            "states_probed": len(probe_cells) * 8,
            "diff_gt_1e6_count": prec_diffs,
            "sign_flip_count": prec_flips,
            "max_abs_diff": round(max_prec_diff, 9),
            "example": prec_example,
        },
        "minimal_reproducer": (
            "Toggle pyphi.config.PRECISION between 13 and 6 on n=5 microgrid cells "
            "(AND/XOR/MAJ at m=0.5, b=0.5 and AND at m=0.0, b=0.0) across 8 states."
        ),
    })

    # 6. Ghost-edge (1e-12) slowdown on sparse m=1.0 network
    tpm_g, cm_g = build_tpm_and_cm(m=1.0, b=0.0, rule="XOR", eps=BASE_EPS)
    tpm_ghost = np.clip(tpm_g + 1e-12 * np.linspace(-1, 1, tpm_g.size).reshape(tpm_g.shape), 0.0, 1.0)
    cm_ghost = pyphi.tpm.ExplicitTPM(tpm_ghost).infer_cm()
    net_clean = Network(tpm_g, cm=cm_g, node_labels=NODES)
    net_ghost = Network(tpm_ghost, cm=cm_ghost, node_labels=NODES)
    t0 = time.perf_counter()
    for st in ALL_STATES[:6]:
        sia(Subsystem(net_clean, st, tuple(range(N_NODES))))
    t_clean = time.perf_counter() - t0
    t0 = time.perf_counter()
    for st in ALL_STATES[:6]:
        sia(Subsystem(net_ghost, st, tuple(range(N_NODES))))
    t_ghost = time.perf_counter() - t0
    ghost_slowdown = t_ghost / max(t_clean, 1e-9)

    issues.append({
        "id": "PYPHI-MG5-06",
        "title": "1e-12 ghost-edge perturbation inflates infer_cm() to complete graph and slows sia()",
        "severity": "high" if ghost_slowdown >= 5.0 else "medium",
        "reproduced": bool(int(np.sum(cm_ghost)) > int(np.sum(cm_g)) and ghost_slowdown >= 2.0),
        "location": _loc(pyphi.tpm.ExplicitTPM.infer_cm),
        "metrics": {
            "clean_edges": int(np.sum(cm_g)),
            "ghost_edges": int(np.sum(cm_ghost)),
            "clean_6states_s": round(t_clean, 4),
            "ghost_6states_s": round(t_ghost, 4),
            "slowdown_x": round(ghost_slowdown, 2),
        },
        "minimal_reproducer": (
            "Add 1e-12 perturbation to sparse (XOR, m=1.0, b=0.0) 32x5 TPM, infer_cm(), "
            "and time sia() across 6 states vs clean explicit CM."
        ),
    })

    # 7. ExplicitTPM.conditionally_independent() ValueError on 2D SBN TPM
    ci_err = None
    try:
        etpm = pyphi.tpm.ExplicitTPM(tpm_g)
        etpm.conditionally_independent()
    except Exception as exc:
        ci_err = f"{type(exc).__name__}: {exc}"

    issues.append({
        "id": "PYPHI-MG5-07",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D SBN TPMs",
        "severity": "medium",
        "reproduced": ci_err is not None,
        "location": _loc(pyphi.tpm.ExplicitTPM.conditionally_independent),
        "metrics": {
            "error": ci_err,
            "tpm_shape": list(tpm_g.shape),
        },
        "minimal_reproducer": (
            "pyphi.tpm.ExplicitTPM(tpm_32x5).conditionally_independent() "
            "# raises ValueError instead of converting/handling 2D SBN format."
        ),
    })

    reproduced_count = sum(1 for item in issues if item["reproduced"])
    return {
        "pyphi_pin": "b78d0e342",
        "total_probes": len(issues),
        "reproduced_count": reproduced_count,
        "issues": issues,
    }


def score_hypotheses(
    rows: List[Dict[str, Any]],
    audit: Dict[str, Any] | None,
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    main = [r for r in rows if r["kind"] == "main"]
    c1 = [r for r in rows if r["kind"] == "c1_u_decoupled"]
    c3 = [r for r in rows if r["kind"] == "c3_eps050"]

    by_key = {(r["rule"], r["m"], r["b"]): r for r in main}

    # Controls
    c1_max_phi5 = max((r["max_phi5_clamped"] for r in c1), default=0.0)
    c1_max_u_inc = max((r["inc_U_pct"] for r in c1), default=0.0)
    c1_pass = bool(c1) and (c1_max_phi5 <= TIE_TOL) and (c1_max_u_inc <= TIE_TOL)

    c2_max_tpm_diff = max((r["tpm_sym_max_diff"] for r in main), default=0.0)
    c2_all_cm_ok = all(r["cm_sym_ok"] for r in main)
    c2_pos_breaks = sum(r["pos_sym_breaks"] for r in main)
    c2_neg_breaks = sum(r["neg_sym_breaks"] for r in main)
    c2_pass = bool(main) and (c2_max_tpm_diff == 0.0) and c2_all_cm_ok

    c3_max_phi5 = max((r["max_phi5_clamped"] for r in c3), default=0.0)
    c3_pos_states = sum(r["positive_states"] for r in c3)
    c3_pass = bool(c3) and (c3_max_phi5 <= TIE_TOL) and (c3_pos_states == 0)

    controls = {
        "C1_u_decoupled": {
            "pass": c1_pass,
            "n_systems": len(c1),
            "max_phi5_clamped": c1_max_phi5,
            "max_U_inclusion_pct": c1_max_u_inc,
        },
        "C2_mirror_symmetry": {
            "pass": c2_pass,
            "n_systems": len(main),
            "max_tpm_sym_diff": c2_max_tpm_diff,
            "all_cm_sym_ok": c2_all_cm_ok,
            "pyphi_pos_sia_breaks": c2_pos_breaks,
            "pyphi_neg_sia_breaks": c2_neg_breaks,
        },
        "C3_eps050_collapse": {
            "pass": c3_pass,
            "n_systems": len(c3),
            "max_phi5_clamped": c3_max_phi5,
            "total_positive_states": c3_pos_states,
        },
    }

    verdicts: Dict[str, Any] = {}

    # H1: (m=1.0, b=0.0) -> {M,S} unique winner on 100% of positive states across all 3 rules, P1/P2/U = 0%
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        r = by_key.get((rule, 1.0, 0.0))
        if r is None:
            h1_ok = False
            continue
        ok = (
            r["positive_states"] > 0
            and abs(r["unique_ms_win_pct"] - 100.0) < 1e-6
            and r["inc_P1_pct"] == 0.0
            and r["inc_P2_pct"] == 0.0
            and r["inc_U_pct"] == 0.0
        )
        h1_details[rule] = {
            "positive_states": r["positive_states"],
            "unique_ms_win_pct": round(r["unique_ms_win_pct"], 2),
            "inc_P1_pct": round(r["inc_P1_pct"], 2),
            "inc_P2_pct": round(r["inc_P2_pct"], 2),
            "inc_U_pct": round(r["inc_U_pct"], 2),
            "ok": ok,
        }
        h1_ok = h1_ok and ok
    verdicts["H1"] = {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "details": h1_details}

    # H2: (m=1.0, b=1.0) -> 0% unique 5-node wins, P1 & P2 > 0%, {P1,P2} win/tie >= 50%, U == 0% across all 3 rules
    h2_details = {}
    h2_ok = True
    for rule in RULES:
        r = by_key.get((rule, 1.0, 1.0))
        if r is None:
            h2_ok = False
            continue
        ok = (
            r["positive_states"] > 0
            and r["unique_5_win_pct"] == 0.0
            and r["inc_P1_pct"] > 0.0
            and r["inc_P2_pct"] > 0.0
            and r["p1p2_win_or_tie_pct"] >= 50.0
            and r["inc_U_pct"] == 0.0
        )
        h2_details[rule] = {
            "unique_5_win_pct": round(r["unique_5_win_pct"], 2),
            "inc_P1_pct": round(r["inc_P1_pct"], 2),
            "inc_P2_pct": round(r["inc_P2_pct"], 2),
            "p1p2_win_or_tie_pct": round(r["p1p2_win_or_tie_pct"], 2),
            "inc_U_pct": round(r["inc_U_pct"], 2),
            "ok": ok,
        }
        h2_ok = h2_ok and ok
    verdicts["H2"] = {"verdict": "SUPPORTED" if h2_ok else "REFUTED", "details": h2_details}

    # H3: at m=0.5, raising b from 0.0 to 1.0 strictly decreases mean_phi5_clamped across all 3 rules AND 0% unique 5-node wins at (0.5, 1.0)
    h3_details = {}
    h3_ok = True
    for rule in RULES:
        r0 = by_key.get((rule, 0.5, 0.0))
        r1 = by_key.get((rule, 0.5, 1.0))
        if r0 is None or r1 is None:
            h3_ok = False
            continue
        ok = (r1["mean_phi5_clamped"] < r0["mean_phi5_clamped"]) and (r1["unique_5_win_pct"] == 0.0)
        h3_details[rule] = {
            "phi5_b0": round(r0["mean_phi5_clamped"], 6),
            "phi5_b1": round(r1["mean_phi5_clamped"], 6),
            "unique_5_win_pct_b1": round(r1["unique_5_win_pct"], 2),
            "ok": ok,
        }
        h3_ok = h3_ok and ok
    verdicts["H3"] = {"verdict": "SUPPORTED" if h3_ok else "REFUTED", "details": h3_details}

    # H4: across all 27 main cells, mean clamped Phi_5 strictly orders XOR > AND > MAJ
    rule_means = {}
    for rule in RULES:
        r_rows = [r["mean_phi5_clamped"] for r in main if r["rule"] == rule]
        rule_means[rule] = float(np.mean(r_rows)) if r_rows else 0.0
    h4_ok = rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"]
    verdicts["H4"] = {
        "verdict": "SUPPORTED" if h4_ok else "REFUTED",
        "details": {k: round(v, 6) for k, v in rule_means.items()},
    }

    # H5: U inclusion > 0% at (0.0, 0.0) for >= 2 rules, and 0.0% at m=1.0 for every b and every rule
    u_base_pos = 0
    base_u = {}
    for rule in RULES:
        r = by_key.get((rule, 0.0, 0.0))
        val = r["inc_U_pct"] if r is not None else 0.0
        base_u[rule] = round(val, 2)
        if val > 0.0:
            u_base_pos += 1
    m1_rows = [r for r in main if r["m"] == 1.0]
    m1_max_u = max((r["inc_U_pct"] for r in m1_rows), default=0.0)
    h5_ok = (u_base_pos >= 2) and (len(m1_rows) > 0) and (m1_max_u == 0.0)
    verdicts["H5"] = {
        "verdict": "SUPPORTED" if h5_ok else "REFUTED",
        "details": {
            "baseline_m0_b0_U_pct": base_u,
            "baseline_rules_gt0": u_base_pos,
            "m1_max_U_pct": round(m1_max_u, 2),
        },
    }

    # H6: PyPhi 4.0 audit reproduces >= 4 distinct issues
    if audit is not None:
        h6_ok = audit["reproduced_count"] >= 4
        verdicts["H6"] = {
            "verdict": "SUPPORTED" if h6_ok else "REFUTED",
            "details": {
                "reproduced_count": audit["reproduced_count"],
                "total_probes": audit["total_probes"],
            },
        }
    else:
        verdicts["H6"] = {"verdict": "SKIPPED_IN_QUICK", "details": {}}

    return controls, verdicts


def main() -> None:
    parser = argparse.ArgumentParser(description="Community Microgrid Peer n=5 IIT-4.0 study")
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (default: 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI reproduction subset (<35s)")
    parser.add_argument(
        "--output-dir",
        type=str,
        default=str(pathlib.Path(__file__).resolve().parent / "results"),
        help="Directory for results files",
    )
    args = parser.parse_args()

    t_start = time.perf_counter()
    n_py_before, sha_before = pyphi_tree_sha256()
    tasks = build_task_list(quick=args.quick)

    rows: List[Dict[str, Any]] = []
    if args.jobs <= 1:
        for t in tasks:
            rows.append(evaluate_cell(t))
    else:
        with concurrent.futures.ProcessPoolExecutor(max_workers=args.jobs) as ex:
            rows = list(ex.map(evaluate_cell, tasks))

    main_rows = [r for r in rows if r["kind"] == "main"]
    audit = None if args.quick else run_pyphi_audit(main_rows)
    controls, verdicts = score_hypotheses(rows, audit)
    n_py_after, sha_after = pyphi_tree_sha256()
    total_elapsed = time.perf_counter() - t_start
    total_sia_calls = sum(r["sia_calls"] for r in rows)

    pyphi_intact = (n_py_before == n_py_after) and (sha_before == sha_after)

    if not args.quick:
        out_dir = pathlib.Path(args.output_dir)
        out_dir.mkdir(parents=True, exist_ok=True)

        csv_fields = [
            "cell_id", "kind", "m", "b", "rule", "eps", "decouple_u",
            "n_edges", "n_sc_subsets", "sia_calls", "elapsed_s",
            "tpm_sym_max_diff", "cm_sym_ok",
            "mean_phi5_clamped", "max_phi5_clamped", "mean_phi5_raw",
            "positive_states", "unique_5_wins", "unique_5_win_pct",
            "unique_ms_wins", "unique_ms_win_pct",
            "p1p2_win_or_tie", "p1p2_win_or_tie_pct", "exact_tie_states",
            "inc_P1_pct", "inc_P2_pct", "inc_M_pct", "inc_S_pct", "inc_U_pct",
            "neg_phi_count", "min_raw_phi",
            "pos_sym_pairs", "pos_sym_breaks", "max_pos_sym_diff", "sign_flip_breaks",
            "neg_sym_pairs", "neg_sym_breaks", "max_neg_sym_diff",
        ]
        with open(out_dir / "grid_results.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=csv_fields)
            w.writeheader()
            for r in rows:
                w.writerow({k: r[k] for k in csv_fields})

        summary = {
            "study": "algorithmic_decentralized_energy_microgrid_n5",
            "pyphi_pin": "b78d0e342",
            "graphillion_stub_disclosed": True,
            "pyphi_py_count": n_py_before,
            "pyphi_sha256_before": sha_before,
            "pyphi_sha256_after": sha_after,
            "pyphi_intact": pyphi_intact,
            "n_systems": len(rows),
            "n_main_systems": len(main_rows),
            "total_sia_calls": total_sia_calls,
            "elapsed_s": round(total_elapsed, 2),
            "controls": controls,
            "verdicts": verdicts,
            "rows": rows,
        }
        with open(out_dir / "summary.json", "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2)

        if audit is not None:
            with open(out_dir / "pyphi_audit.json", "w", encoding="utf-8") as f:
                json.dump(audit, f, indent=2)

    # Compact deterministic stdout (used by ci/reproduce.py in --quick mode)
    mode = "QUICK" if args.quick else "FULL"
    print(f"STUDY: algorithmic_decentralized_energy_microgrid_n5 ({mode})")
    print(f"PYPHI_INTACT: {pyphi_intact} ({n_py_before} files, sha256={sha_before[:12]})")
    print(f"SCALE: {len(rows)} systems, {total_sia_calls} exact sia calls, {total_elapsed:.2f}s")
    print(
        f"CONTROLS: C1={'PASS' if controls['C1_u_decoupled']['pass'] else 'FAIL'} "
        f"C2={'PASS' if controls['C2_mirror_symmetry']['pass'] else 'FAIL'} "
        f"C3={'PASS' if controls['C3_eps050_collapse']['pass'] else 'FAIL'}"
    )
    for h_key in ("H1", "H2", "H3", "H4", "H5", "H6"):
        if args.quick and h_key in ("H2", "H3", "H4", "H5", "H6"):
            continue
        print(f"{h_key}: {verdicts[h_key]['verdict']}")
    if not args.quick and audit is not None:
        print(f"PYPHI_AUDIT: {audit['reproduced_count']}/{audit['total_probes']} reproduced")
    if args.quick:
        r_xor_00 = next(r for r in main_rows if r["rule"] == "XOR" and r["m"] == 0.0 and r["b"] == 0.0)
        r_and_10 = next(r for r in main_rows if r["rule"] == "AND" and r["m"] == 1.0 and r["b"] == 0.0)
        r_maj_11 = next(r for r in main_rows if r["rule"] == "MAJ" and r["m"] == 1.0 and r["b"] == 1.0)
        print(f"ANCHOR XOR(0.0,0.0) mean_phi5={r_xor_00['mean_phi5_clamped']:.6f} inc_U={r_xor_00['inc_U_pct']:.2f}%")
        print(f"ANCHOR AND(1.0,0.0) unique_ms={r_and_10['unique_ms_win_pct']:.2f}% inc_P1={r_and_10['inc_P1_pct']:.2f}%")
        print(f"ANCHOR MAJ(1.0,1.0) p1p2_win_or_tie={r_maj_11['p1p2_win_or_tie_pct']:.2f}% inc_U={r_maj_11['inc_U_pct']:.2f}%")
        print("QUICK OK")


if __name__ == "__main__":
    main()
