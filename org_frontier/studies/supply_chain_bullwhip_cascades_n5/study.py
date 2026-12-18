#!/usr/bin/env python3
"""Multi-Tier Supply Chain & Algorithmic Inventory Amplification (n = 5).

Exact IIT 4.0 (PyPhi 4.0) study of a 5-node supply chain (C, R, D, M, F):
  0: C (Consumer)
  1: R (Retailer)
  2: D (Distributor)
  3: M (Manufacturer)
  4: F (Shared Demand-Forecast Platform)

Topologies:
  - Serial_Chain:          C <-> R <-> D <-> M; F decoupled (P(F'=1)=0.5)
  - Platform_Broadcast:    C <-> R <-> D <-> M + C -> F + F -> {R, D, M} (strength beta)
  - Closed_Loop_Platform:  C <-> R <-> D <-> M + F <-> {C, R, D, M} (strength beta)
  - Bypass_Direct:         Platform_Broadcast + C <-> M direct shortcut

Controls:
  - C1: Decoupled F (Serial_Chain and beta = 0.0) => exact Phi_5 = 0.0
  - C2: Open one-way serial chain DAG (C -> R -> D -> M, no feedback, F decoupled) => exact Phi_k = 0.0 for all k >= 2
  - C3: Node-relabeling invariance (C,R,D,M,F) -> (F,M,D,R,C) on positive-Phi_5 states (<= 1e-12)

Standing PyPhi 4.0 Upstream Audit (H6):
  Logs reproducible issues with exact installed source file/line references to results/pyphi_audit.json.
"""

from __future__ import annotations

import argparse
import csv
import inspect
import json
import math
import os
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from itertools import combinations
from pathlib import Path
from typing import Any

os.environ["PYPHI_WELCOME_OFF"] = "yes"

import numpy as np
import pyphi
from pyphi import new_big_phi as nbp
from pyphi import tpm as pyphi_tpm

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("C", "R", "D", "M", "F")
N_NODES = 5

TOPOLOGIES = (
    "Serial_Chain",
    "Platform_Broadcast",
    "Closed_Loop_Platform",
    "Bypass_Direct",
)
PLATFORM_TOPOLOGIES = (
    "Platform_Broadcast",
    "Closed_Loop_Platform",
    "Bypass_Direct",
)
RULES = ("AND", "XOR", "MAJ")
BETAS = (0.0, 0.25, 0.5, 0.75, 1.0)
EPSILONS = (0.05, 0.15)

# 8 canonical bullwhip probe states (C, R, D, M, F)
CANONICAL_STATES: tuple[tuple[int, int, int, int, int], ...] = (
    (0, 0, 0, 0, 0),  # all-calm equilibrium
    (1, 1, 1, 1, 1),  # full-chain synchronized surge
    (1, 0, 0, 0, 0),  # consumer demand shock
    (1, 1, 0, 0, 1),  # downstream surge + platform alert (bullwhip wave front)
    (0, 0, 1, 1, 0),  # upstream backlog after consumer calms (bullwhip tail)
    (1, 0, 1, 0, 1),  # alternating bullwhip oscillation A
    (0, 1, 0, 1, 0),  # alternating bullwhip oscillation B (dual of A)
    (0, 0, 0, 0, 1),  # false-positive platform alert (phantom shock)
)

QUICK_STATES: tuple[tuple[int, int, int, int, int], ...] = (
    (0, 0, 0, 0, 0),
    (1, 0, 1, 0, 1),
)

ALL_32_STATES: tuple[tuple[int, int, int, int, int], ...] = tuple(
    tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(2**N_NODES)
)

ALL_SUBSETS_GE2: tuple[tuple[int, ...], ...] = tuple(
    comb for k in range(2, N_NODES + 1) for comb in combinations(range(N_NODES), k)
)

# Reversal permutation: (C, R, D, M, F) -> (F, M, D, R, C)
RELABEL_PERM = (4, 3, 2, 1, 0)


def apply_rule(rule: str, vals: tuple[int, ...]) -> int:
    k = len(vals)
    if k == 0:
        raise ValueError("Empty input tuple")
    if k == 1:
        return int(vals[0])
    s = sum(vals)
    if rule == "AND":
        return 1 if s == k else 0
    if rule == "XOR":
        return s % 2
    if rule == "MAJ":
        return 1 if s >= math.ceil(k / 2) else 0
    raise ValueError(f"Unknown rule: {rule}")


def noisy(bit: int, eps: float) -> float:
    return (1.0 - eps) if bit == 1 else eps


def local_parents(topology: str) -> dict[int, tuple[int, ...]]:
    if topology == "Serial_Chain_Open":
        return {0: (), 1: (0,), 2: (1,), 3: (2,), 4: ()}
    if topology in ("Serial_Chain", "Platform_Broadcast", "Closed_Loop_Platform"):
        return {0: (1,), 1: (0, 2), 2: (1, 3), 3: (2,), 4: ()}
    if topology == "Bypass_Direct":
        return {0: (1, 3), 1: (0, 2), 2: (1, 3), 3: (2, 0), 4: ()}
    raise ValueError(f"Unknown topology: {topology}")


def platform_targets(topology: str) -> tuple[int, ...]:
    if topology in ("Serial_Chain", "Serial_Chain_Open"):
        return ()
    if topology in ("Platform_Broadcast", "Bypass_Direct"):
        return (1, 2, 3)  # R, D, M
    if topology == "Closed_Loop_Platform":
        return (0, 1, 2, 3)  # C, R, D, M
    raise ValueError(f"Unknown topology: {topology}")


def platform_parents(topology: str) -> tuple[int, ...]:
    if topology in ("Serial_Chain", "Serial_Chain_Open"):
        return ()
    if topology in ("Platform_Broadcast", "Bypass_Direct"):
        return (0,)  # F observes C
    if topology == "Closed_Loop_Platform":
        return (0, 1, 2, 3)  # F aggregates C, R, D, M
    raise ValueError(f"Unknown topology: {topology}")


def build_tpm_and_cm(
    topology: str, beta: float, rule: str, eps: float
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 2^5 x 5 state-by-node TPM (LOLI state order) and exact binary CM."""
    loc = local_parents(topology)
    p_targets = set(platform_targets(topology))
    p_parents = platform_parents(topology)

    tpm = np.zeros((2**N_NODES, N_NODES), dtype=np.float64)
    for s_idx in range(2**N_NODES):
        state = tuple((s_idx >> i) & 1 for i in range(N_NODES))
        for i in range(4):
            l_par = loc[i]
            if len(l_par) == 0:
                p_loc = 0.5
            else:
                p_loc = noisy(apply_rule(rule, tuple(state[j] for j in l_par)), eps)
            if i in p_targets and beta > 0.0:
                plat_par = l_par + (4,)
                p_plat = noisy(apply_rule(rule, tuple(state[j] for j in plat_par)), eps)
                tpm[s_idx, i] = (1.0 - beta) * p_loc + beta * p_plat
            else:
                tpm[s_idx, i] = p_loc
        if len(p_parents) == 0:
            tpm[s_idx, 4] = 0.5
        else:
            tpm[s_idx, 4] = noisy(apply_rule(rule, tuple(state[j] for j in p_parents)), eps)

    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    for i in range(4):
        for j in loc[i]:
            cm[j, i] = 1
        if i in p_targets and beta > 0.0:
            cm[4, i] = 1
    for j in p_parents:
        cm[j, 4] = 1
    return tpm, cm


def permute_tpm_cm_state(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    n = len(perm)
    inv_perm = [0] * n
    for old_i, new_i in enumerate(perm):
        inv_perm[new_i] = old_i

    new_tpm = np.zeros_like(tpm)
    for new_s_idx in range(2**n):
        new_state = [(new_s_idx >> j) & 1 for j in range(n)]
        old_s_idx = 0
        for old_i in range(n):
            if new_state[perm[old_i]]:
                old_s_idx |= 1 << old_i
        for new_j in range(n):
            new_tpm[new_s_idx, new_j] = tpm[old_s_idx, inv_perm[new_j]]

    new_cm = np.zeros_like(cm)
    for old_i in range(n):
        for old_j in range(n):
            new_cm[perm[old_i], perm[old_j]] = cm[old_i, old_j]
    return new_tpm, new_cm


def permute_state(state: tuple[int, ...], perm: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * len(perm)
    for old_i, new_i in enumerate(perm):
        out[new_i] = state[old_i]
    return tuple(out)


def state_str(state: tuple[int, ...]) -> str:
    return "".join(str(b) for b in state)


def subset_str(nodes: tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in nodes)


def eval_sia_with_diagnostics(
    net: pyphi.Network, state: tuple[int, ...], nodes: tuple[int, ...]
) -> dict[str, Any]:
    t0 = time.perf_counter()
    sub = pyphi.Subsystem(net, state, nodes=nodes)
    res = nbp.sia(sub)
    dt_ms = (time.perf_counter() - t0) * 1000.0
    phi = float(res.phi)
    sys_state = getattr(res, "system_state", None)
    cause_ties = 0
    effect_ties = 0
    if sys_state is not None:
        for attr, target in (("cause", "cause"), ("effect", "effect")):
            spec = getattr(sys_state, attr, None)
            if spec is not None:
                ties = getattr(spec, "ties", None)
                if ties is not None and len(ties) > 1:
                    if target == "cause":
                        cause_ties = len(ties)
                    else:
                        effect_ties = len(ties)
    return {
        "phi": phi,
        "dt_ms": dt_ms,
        "is_neg": phi < -1e-12,
        "is_pos": phi > 1e-12,
        "cause_ties": cause_ties,
        "effect_ties": effect_ties,
    }


def _worker_grid_cell(task: dict[str, Any]) -> dict[str, Any]:
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    topology = task["topology"]
    beta = task["beta"]
    rule = task["rule"]
    eps = task["eps"]
    states = task["states"]

    tpm, cm = build_tpm_and_cm(topology, beta, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    rows = []
    for st in states:
        r5 = eval_sia_with_diagnostics(net, st, (0, 1, 2, 3, 4))
        r4 = eval_sia_with_diagnostics(net, st, (0, 1, 2, 3))
        rows.append(
            {
                "topology": topology,
                "beta": beta,
                "rule": rule,
                "eps": eps,
                "state": state_str(st),
                "phi5": r5["phi"],
                "phi5_pos": max(0.0, r5["phi"]),
                "phi4_ops": r4["phi"],
                "phi4_ops_pos": max(0.0, r4["phi"]),
                "phi5_neg_flag": int(r5["is_neg"]),
                "phi4_neg_flag": int(r4["is_neg"]),
                "phi5_ms": round(r5["dt_ms"], 3),
                "phi4_ms": round(r4["dt_ms"], 3),
                "cause_ties_5": r5["cause_ties"],
                "effect_ties_5": r5["effect_ties"],
            }
        )
    return {"task": task, "rows": rows}


def _worker_32state_network(task: dict[str, Any]) -> dict[str, Any]:
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    topology = task["topology"]
    beta = task["beta"]
    rule = task["rule"]
    eps = task["eps"]
    states = task["states"]

    tpm, cm = build_tpm_and_cm(topology, beta, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    rows = []
    total_sia_calls = 0
    neg_sia_calls = 0
    tie_calls = 0

    for st in states:
        sub_phis: dict[tuple[int, ...], float] = {}
        t0 = time.perf_counter()
        for nodes in ALL_SUBSETS_GE2:
            d = eval_sia_with_diagnostics(net, st, nodes)
            sub_phis[nodes] = d["phi"]
            total_sia_calls += 1
            if d["is_neg"]:
                neg_sia_calls += 1
            if d["cause_ties"] > 1 or d["effect_ties"] > 1:
                tie_calls += 1
        dt_ms = (time.perf_counter() - t0) * 1000.0

        phi5 = sub_phis[(0, 1, 2, 3, 4)]
        phi4_ops = sub_phis[(0, 1, 2, 3)]
        max_phi = max(sub_phis.values())
        if max_phi > 1e-12:
            winners = [nodes for nodes, val in sub_phis.items() if abs(val - max_phi) <= 1e-12]
        else:
            winners = []

        unique_5_win = int(len(winners) == 1 and winners[0] == (0, 1, 2, 3, 4))
        any_5_win = int((0, 1, 2, 3, 4) in winners)
        f_in_all_winners = int(len(winners) > 0 and all(4 in w for w in winners))
        f_in_any_winner = int(any(4 in w for w in winners))
        has_winner_tie = int(len(winners) > 1)

        sub5_winners = [w for w in winners if len(w) < 5]
        is_sub5_state = int(len(winners) > 0 and not any_5_win)
        rd_in_sub5 = int(is_sub5_state and any((1 in w or 2 in w) for w in sub5_winners))
        both_rd_in_sub5 = int(is_sub5_state and any((1 in w and 2 in w) for w in sub5_winners))
        cm_in_sub5 = int(is_sub5_state and any((0 in w and 3 in w) for w in sub5_winners))

        rows.append(
            {
                "topology": topology,
                "beta": beta,
                "rule": rule,
                "eps": eps,
                "state": state_str(st),
                "phi5": phi5,
                "phi5_pos": max(0.0, phi5),
                "phi4_ops": phi4_ops,
                "max_phi": max(0.0, max_phi),
                "n_winners": len(winners),
                "winners": "|".join(subset_str(w) for w in winners) if winners else "NONE",
                "unique_5_win": unique_5_win,
                "any_5_win": any_5_win,
                "f_in_all_winners": f_in_all_winners,
                "f_in_any_winner": f_in_any_winner,
                "has_winner_tie": has_winner_tie,
                "is_sub5_state": is_sub5_state,
                "rd_in_sub5": rd_in_sub5,
                "both_rd_in_sub5": both_rd_in_sub5,
                "cm_in_sub5": cm_in_sub5,
                "census_ms": round(dt_ms, 2),
            }
        )

    return {
        "topology": topology,
        "rule": rule,
        "rows": rows,
        "total_sia_calls": total_sia_calls,
        "neg_sia_calls": neg_sia_calls,
        "tie_calls": tie_calls,
    }


def _worker_c3_pair(task: dict[str, Any]) -> dict[str, Any]:
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    topo = task["topology"]
    beta = task["beta"]
    rule = task["rule"]
    states = task["states"]

    tpm, cm = build_tpm_and_cm(topo, beta, rule, 0.05)
    tpm_p, cm_p = permute_tpm_cm_state(tpm, cm, RELABEL_PERM)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    net_p = pyphi.Network(tpm_p, cm=cm_p)

    pos_checked = 0
    pos_max_diff = 0.0
    neg_checked = 0
    neg_broken = 0
    neg_max_diff = 0.0
    neg_examples = []

    for st in states:
        st_p = permute_state(st, RELABEL_PERM)
        phi_orig = float(nbp.sia(pyphi.Subsystem(net, st, nodes=(0, 1, 2, 3, 4))).phi)
        phi_perm = float(nbp.sia(pyphi.Subsystem(net_p, st_p, nodes=(0, 1, 2, 3, 4))).phi)
        diff = abs(phi_orig - phi_perm)
        if phi_orig > 1e-12 or phi_perm > 1e-12:
            pos_checked += 1
            pos_max_diff = max(pos_max_diff, diff)
        elif phi_orig < -1e-12 or phi_perm < -1e-12:
            neg_checked += 1
            if diff > 1e-12:
                neg_broken += 1
                neg_max_diff = max(neg_max_diff, diff)
                neg_examples.append(
                    {
                        "topology": topo,
                        "beta": beta,
                        "rule": rule,
                        "state": state_str(st),
                        "phi_orig": round(phi_orig, 6),
                        "phi_perm": round(phi_perm, 6),
                        "abs_diff": round(diff, 6),
                    }
                )
    return {
        "pos_checked": pos_checked,
        "pos_max_diff": pos_max_diff,
        "neg_checked": neg_checked,
        "neg_broken": neg_broken,
        "neg_max_diff": neg_max_diff,
        "neg_examples": neg_examples,
    }


def run_controls(quick: bool = False, jobs: int = 2) -> dict[str, Any]:
    """Run C1 (decoupled F), C2 (open serial chain DAG), C3 (relabeling invariance)."""
    # C1: Decoupled F => exact Phi_5 = 0.0
    c1_states = QUICK_STATES if quick else CANONICAL_STATES
    c1_checked = 0
    c1_max_abs_phi5 = 0.0
    for topo in TOPOLOGIES:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(topo, 0.0, rule, 0.05)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for st in c1_states:
                d = eval_sia_with_diagnostics(net, st, (0, 1, 2, 3, 4))
                c1_checked += 1
                c1_max_abs_phi5 = max(c1_max_abs_phi5, abs(d["phi"]))
    c1_pass = c1_max_abs_phi5 <= 1e-12

    # C2: Open serial chain DAG => exact Phi_k = 0 for all k >= 2
    c2_states = QUICK_STATES if quick else ALL_32_STATES
    c2_checked = 0
    c2_max_abs_phi = 0.0
    for rule in RULES:
        tpm, cm = build_tpm_and_cm("Serial_Chain_Open", 0.0, rule, 0.05)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        for st in c2_states:
            for nodes in ALL_SUBSETS_GE2:
                d = eval_sia_with_diagnostics(net, st, nodes)
                c2_checked += 1
                c2_max_abs_phi = max(c2_max_abs_phi, abs(d["phi"]))
    c2_pass = c2_max_abs_phi <= 1e-12

    # C3: Node-relabeling invariance (C,R,D,M,F) -> (F,M,D,R,C)
    c3_states = (QUICK_STATES[1],) if quick else CANONICAL_STATES
    c3_tasks = [
        {"topology": topo, "beta": 1.0, "rule": rule, "states": c3_states}
        for topo in PLATFORM_TOPOLOGIES
        for rule in RULES
    ]
    if not quick:
        # Also include beta=0.5 for Platform_Broadcast and Closed_Loop_Platform to catch mixed-coupling negative states
        for topo in ("Platform_Broadcast", "Closed_Loop_Platform"):
            for rule in RULES:
                c3_tasks.append({"topology": topo, "beta": 0.5, "rule": rule, "states": CANONICAL_STATES[:4]})

    pos_checked = 0
    pos_max_diff = 0.0
    neg_checked = 0
    neg_broken = 0
    neg_max_diff = 0.0
    neg_examples: list[dict[str, Any]] = []

    if jobs == 1:
        results = [_worker_c3_pair(t) for t in c3_tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(_worker_c3_pair, c3_tasks))

    for r in results:
        pos_checked += r["pos_checked"]
        pos_max_diff = max(pos_max_diff, r["pos_max_diff"])
        neg_checked += r["neg_checked"]
        neg_broken += r["neg_broken"]
        neg_max_diff = max(neg_max_diff, r["neg_max_diff"])
        neg_examples.extend(r["neg_examples"])

    neg_examples.sort(key=lambda x: -x["abs_diff"])
    c3_pass = pos_checked > 0 and pos_max_diff <= 1e-12

    return {
        "C1_decoupled_F": {
            "pass": c1_pass,
            "states_checked": c1_checked,
            "max_abs_phi5": c1_max_abs_phi5,
        },
        "C2_open_serial_DAG": {
            "pass": c2_pass,
            "subset_state_checks": c2_checked,
            "max_abs_phi": c2_max_abs_phi,
        },
        "C3_relabeling_invariance": {
            "pass": c3_pass,
            "positive_states_checked": pos_checked,
            "positive_max_abs_diff": pos_max_diff,
            "negative_states_checked": neg_checked,
            "negative_states_broken": neg_broken,
            "negative_max_abs_diff": neg_max_diff,
            "negative_examples": neg_examples[:5],
        },
    }


def _pyphi_source_loc(obj: Any) -> dict[str, Any]:
    try:
        src_file = inspect.getsourcefile(obj)
        lines, start_line = inspect.getsourcelines(obj)
        rel = src_file
        if src_file and "site-packages/" in src_file:
            rel = src_file.split("site-packages/", 1)[1]
        return {"file": rel, "start_line": start_line, "end_line": start_line + len(lines) - 1}
    except Exception as exc:
        return {"file": "unknown", "error": str(exc)}


def run_pyphi_audit(
    controls: dict[str, Any],
    grid_rows: list[dict[str, Any]],
    ref_rows: list[dict[str, Any]],
    quick: bool = False,
) -> dict[str, Any]:
    """Standing PyPhi 4.0 Upstream Audit at n = 5 (read-only; never modifies PyPhi on disk)."""
    cm_states = QUICK_STATES[:1] if quick else CANONICAL_STATES
    mc_states = QUICK_STATES[:1] if quick else CANONICAL_STATES[:4]
    ghost_states = QUICK_STATES[:1] if quick else CANONICAL_STATES[:2]

    # 1. PYPHI-SC-01: Network(tpm, cm=None) all-ones default at beta=0 / Serial_Chain
    t_explicit_total = 0.0
    t_none_total = 0.0
    spurious_neg_none = 0
    worst_neg_none = 0.0
    cm_none_calls = 0
    for topo in TOPOLOGIES:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(topo, 0.0, rule, 0.05)
            net_exp = pyphi.Network(tpm, cm=cm)
            net_none = pyphi.Network(tpm, cm=None)
            for st in cm_states:
                cm_none_calls += 1
                t0 = time.perf_counter()
                nbp.sia(pyphi.Subsystem(net_exp, st, nodes=(0, 1, 2, 3, 4)))
                t_explicit_total += time.perf_counter() - t0

                t0 = time.perf_counter()
                r_none = nbp.sia(pyphi.Subsystem(net_none, st, nodes=(0, 1, 2, 3, 4)))
                t_none_total += time.perf_counter() - t0

                if float(r_none.phi) < -1e-12:
                    spurious_neg_none += 1
                    worst_neg_none = min(worst_neg_none, float(r_none.phi))

    cm_none_slowdown = t_none_total / max(t_explicit_total, 1e-9)

    # 2. PYPHI-SC-02: Negative sia.phi prevalence & relabeling non-invariance
    grid_neg_5 = sum(r["phi5_neg_flag"] for r in grid_rows)
    grid_total_5 = len(grid_rows)
    worst_grid_neg = min((r["phi5"] for r in grid_rows), default=0.0)
    c3 = controls["C3_relabeling_invariance"]

    # 3. PYPHI-SC-03: maximal_complex() silent tie-dropping & NullPhiStructure
    mc_calls = 0
    mc_null_count = 0
    mc_missing_node_indices = 0
    mc_silent_tie_drops = 0
    mc_tie_examples = []

    ref_lookup = {(r["topology"], r["rule"], r["state"]): r for r in ref_rows}
    for topo in TOPOLOGIES:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(topo, 1.0, rule, 0.05)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for st in mc_states:
                mc_calls += 1
                mc = nbp.maximal_complex(net, st)
                tname = type(mc).__name__
                if "Null" in tname:
                    mc_null_count += 1
                if not hasattr(mc, "node_indices"):
                    mc_missing_node_indices += 1
                key = (topo, rule, state_str(st))
                if key in ref_lookup and ref_lookup[key]["has_winner_tie"]:
                    mc_silent_tie_drops += 1
                    if len(mc_tie_examples) < 5:
                        mc_tie_examples.append(
                            {
                                "topology": topo,
                                "rule": rule,
                                "state": state_str(st),
                                "tied_winners": ref_lookup[key]["winners"],
                                "maximal_complex_returned": str(getattr(mc, "node_indices", tname)),
                                "phi": round(float(getattr(mc, "phi", 0.0)), 6),
                            }
                        )

    # 4. PYPHI-SC-04: Ghost-edge beta = 1e-6 slowdown (exact != in infer_edge) & PRECISION=6 sensitivity
    t_zero = 0.0
    t_ghost = 0.0
    ghost_calls = 0
    ghost_max_phi = 0.0
    prec6_flips = 0
    prec6_max_err = 0.0
    prec6_false_pos = 0

    for topo in PLATFORM_TOPOLOGIES:
        for rule in RULES:
            tpm0, cm0 = build_tpm_and_cm(topo, 0.0, rule, 0.05)
            tpmg, cmg = build_tpm_and_cm(topo, 1e-6, rule, 0.05)
            net0 = pyphi.Network(tpm0, cm=cm0)
            netg = pyphi.Network(tpmg, cm=cmg)
            for st in ghost_states:
                ghost_calls += 1
                t0 = time.perf_counter()
                nbp.sia(pyphi.Subsystem(net0, st, nodes=(0, 1, 2, 3, 4)))
                t_zero += time.perf_counter() - t0

                t0 = time.perf_counter()
                rg13 = nbp.sia(pyphi.Subsystem(netg, st, nodes=(0, 1, 2, 3, 4)))
                t_ghost += time.perf_counter() - t0
                phi13 = float(rg13.phi)
                ghost_max_phi = max(ghost_max_phi, abs(phi13))

                with pyphi.config.override(PRECISION=6):
                    rg6 = nbp.sia(pyphi.Subsystem(netg, st, nodes=(0, 1, 2, 3, 4)))
                    phi6 = float(rg6.phi)
                err = abs(phi6 - phi13)
                if err > 1e-5:
                    prec6_flips += 1
                    prec6_max_err = max(prec6_max_err, err)
                if phi13 <= 1e-5 and phi6 > 1e-3:
                    prec6_false_pos += 1

    ghost_slowdown = t_ghost / max(t_zero, 1e-9)

    # 5. PYPHI-SC-05: system_state ties & n=5 partition-evaluation timing asymmetry
    pos_ms = [r["phi5_ms"] for r in grid_rows if r["phi5"] > 1e-12]
    nonpos_ms = [r["phi5_ms"] for r in grid_rows if r["phi5"] <= 1e-12]
    mean_pos_ms = sum(pos_ms) / max(len(pos_ms), 1)
    mean_nonpos_ms = sum(nonpos_ms) / max(len(nonpos_ms), 1)
    tie_grid_count = sum(1 for r in grid_rows if r["cause_ties_5"] > 1 or r["effect_ties_5"] > 1)

    issues = [
        {
            "id": "PYPHI-SC-01",
            "title": "Network(tpm, cm=None) defaults to all-ones CM, bypassing is_strong() on decoupled F",
            "location": _pyphi_source_loc(pyphi.Network.__init__),
            "severity": "high",
            "metrics": {
                "calls_compared": cm_none_calls,
                "explicit_cm_total_s": round(t_explicit_total, 4),
                "cm_none_total_s": round(t_none_total, 4),
                "slowdown_factor": round(cm_none_slowdown, 2),
                "spurious_negative_phi_states": spurious_neg_none,
                "worst_spurious_neg_phi": round(worst_neg_none, 6),
            },
            "reproducible": cm_none_slowdown >= 5.0 or spurious_neg_none > 0,
        },
        {
            "id": "PYPHI-SC-02",
            "title": "Negative sia.phi values break node-relabeling invariance at n = 5",
            "location": _pyphi_source_loc(nbp.sia),
            "severity": "high",
            "metrics": {
                "grid_phi5_calls": grid_total_5,
                "grid_negative_phi5_calls": grid_neg_5,
                "grid_negative_rate": round(grid_neg_5 / max(grid_total_5, 1), 4),
                "worst_grid_negative_phi5": round(worst_grid_neg, 6),
                "relabel_positive_checked": c3["positive_states_checked"],
                "relabel_positive_max_diff": c3["positive_max_abs_diff"],
                "relabel_negative_checked": c3["negative_states_checked"],
                "relabel_negative_broken": c3["negative_states_broken"],
                "relabel_negative_max_diff": round(c3["negative_max_abs_diff"], 6),
                "examples": c3["negative_examples"],
            },
            "reproducible": grid_neg_5 > 0 and c3["negative_states_broken"] > 0,
        },
        {
            "id": "PYPHI-SC-03",
            "title": "maximal_complex() returns NullPhiStructure (no .node_indices) and silently drops tied complexes",
            "location": _pyphi_source_loc(nbp.maximal_complex),
            "severity": "medium",
            "metrics": {
                "calls": mc_calls,
                "null_phi_structure_returns": mc_null_count,
                "missing_node_indices_attr": mc_missing_node_indices,
                "silent_tie_drops": mc_silent_tie_drops,
                "examples": mc_tie_examples,
            },
            "reproducible": mc_missing_node_indices > 0 or mc_silent_tie_drops > 0,
        },
        {
            "id": "PYPHI-SC-04",
            "title": "Ghost edge beta=1e-6 triggers full n=5 partition scan via exact != in infer_edge() and PRECISION=6 sensitivity",
            "location": _pyphi_source_loc(pyphi_tpm.ExplicitTPM.infer_edge),
            "severity": "medium",
            "metrics": {
                "calls_compared": ghost_calls,
                "beta0_total_s": round(t_zero, 4),
                "beta1e6_total_s": round(t_ghost, 4),
                "slowdown_factor": round(ghost_slowdown, 2),
                "ghost_max_abs_phi5_prec13": round(ghost_max_phi, 8),
                "prec6_flips_gt_1e5": prec6_flips,
                "prec6_max_abs_err": round(prec6_max_err, 6),
                "prec6_false_positives_gt_1e3": prec6_false_pos,
            },
            "reproducible": ghost_slowdown >= 5.0 or prec6_flips > 0,
        },
        {
            "id": "PYPHI-SC-05",
            "title": "n=5 positive-Phi partition scan vs early-exit timing asymmetry and system_state tie prevalence",
            "location": _pyphi_source_loc(nbp.sia),
            "severity": "low",
            "metrics": {
                "positive_phi5_mean_ms": round(mean_pos_ms, 2),
                "nonpositive_phi5_mean_ms": round(mean_nonpos_ms, 2),
                "pos_to_nonpos_time_ratio": round(mean_pos_ms / max(mean_nonpos_ms, 1e-6), 2),
                "grid_states_with_system_state_ties": tie_grid_count,
            },
            "reproducible": True,
        },
    ]

    confirmed_core = sum(1 for iss in issues[:4] if iss["reproducible"])
    return {
        "pyphi_version": getattr(pyphi, "__version__", "4.0-dev"),
        "pyphi_file": pyphi.__file__,
        "precision": pyphi.config.PRECISION,
        "graphillion_stub": True,
        "confirmed_core_issues": confirmed_core,
        "issues": issues,
    }


def evaluate_hypotheses(
    grid_rows: list[dict[str, Any]],
    ref_rows: list[dict[str, Any]],
    audit: dict[str, Any],
    quick: bool = False,
) -> dict[str, Any]:
    """Evaluate H1-H6 against exact numerical criteria."""
    def mean_phi5_pos(rows: list[dict[str, Any]]) -> float:
        return sum(r["phi5_pos"] for r in rows) / max(len(rows), 1)

    betas_used = (0.0, 1.0) if quick else BETAS

    # H1: Monotonic platform coupling gain at eps=0.05 across 9 (platform_topology, rule) pairs
    h1_details = {}
    h1_mono_and_max_at_1 = 0
    for topo in PLATFORM_TOPOLOGIES:
        for rule in RULES:
            curve = []
            for b in betas_used:
                sub = [
                    r
                    for r in grid_rows
                    if r["topology"] == topo and r["rule"] == rule and r["eps"] == 0.05 and abs(r["beta"] - b) < 1e-9
                ]
                curve.append(mean_phi5_pos(sub))
            is_mono = all(curve[i + 1] >= curve[i] - 1e-9 for i in range(len(curve) - 1))
            max_val = max(curve)
            max_at_1 = abs(curve[-1] - max_val) <= 1e-9 and max_val > 1e-9
            ok = is_mono and max_at_1
            if ok:
                h1_mono_and_max_at_1 += 1
            h1_details[f"{topo}|{rule}"] = {
                "curve": [round(v, 6) for v in curve],
                "monotonic": is_mono,
                "max_at_beta1": max_at_1,
                "pass": ok,
            }
    h1_verdict = "S" if h1_mono_and_max_at_1 >= 7 else "R"

    # H2: Closed_Loop_Platform dominance on reference slice (beta=1.0, eps=0.05)
    h2_details = {}
    h2_all_pass = True
    for rule in RULES:
        stats = {}
        for topo in TOPOLOGIES:
            sub = [r for r in ref_rows if r["topology"] == topo and r["rule"] == rule]
            stats[topo] = {
                "mean_phi5_pos": round(mean_phi5_pos(sub), 6),
                "unique_5_rate": round(sum(r["unique_5_win"] for r in sub) / max(len(sub), 1), 6),
                "pos_5_rate": round(sum(1 for r in sub if r["phi5"] > 1e-12) / max(len(sub), 1), 6),
                "f_in_all_rate": round(sum(r["f_in_all_winners"] for r in sub) / max(len(sub), 1), 6),
            }
        cl = stats["Closed_Loop_Platform"]
        pb = stats["Platform_Broadcast"]
        bd = stats["Bypass_Direct"]
        beats_phi = cl["mean_phi5_pos"] > pb["mean_phi5_pos"] and cl["mean_phi5_pos"] > bd["mean_phi5_pos"]
        beats_u5 = cl["unique_5_rate"] > pb["unique_5_rate"] and cl["unique_5_rate"] > bd["unique_5_rate"]
        ok = beats_phi and beats_u5
        if not ok:
            h2_all_pass = False
        h2_details[rule] = {"stats": stats, "beats_phi": beats_phi, "beats_u5": beats_u5, "pass": ok}
    h2_verdict = "S" if h2_all_pass else "R"

    # H3: Direct Bypass Disintermediation Effect (Bypass_Direct vs Platform_Broadcast)
    pb_all = [r for r in ref_rows if r["topology"] == "Platform_Broadcast"]
    bd_all = [r for r in ref_rows if r["topology"] == "Bypass_Direct"]
    pb_phi = mean_phi5_pos(pb_all)
    bd_phi = mean_phi5_pos(bd_all)
    phi_rel_gain = (bd_phi - pb_phi) / max(pb_phi, 1e-12)

    pb_sub5 = [r for r in pb_all if r["is_sub5_state"]]
    bd_sub5 = [r for r in bd_all if r["is_sub5_state"]]
    pb_rd_rate = sum(r["rd_in_sub5"] for r in pb_sub5) / max(len(pb_sub5), 1)
    bd_rd_rate = sum(r["rd_in_sub5"] for r in bd_sub5) / max(len(bd_sub5), 1)
    pb_cm_rate = sum(r["cm_in_sub5"] for r in pb_sub5) / max(len(pb_sub5), 1)
    bd_cm_rate = sum(r["cm_in_sub5"] for r in bd_sub5) / max(len(bd_sub5), 1)

    h3_verdict = "S" if (phi_rel_gain >= 0.20 and bd_rd_rate < pb_rd_rate) else "R"
    h3_details = {
        "pb_mean_phi5_pos": round(pb_phi, 6),
        "bd_mean_phi5_pos": round(bd_phi, 6),
        "phi_rel_gain_pct": round(phi_rel_gain * 100.0, 2),
        "pb_sub5_count": len(pb_sub5),
        "bd_sub5_count": len(bd_sub5),
        "pb_rd_in_sub5_rate": round(pb_rd_rate, 4),
        "bd_rd_in_sub5_rate": round(bd_rd_rate, 4),
        "pb_cm_in_sub5_rate": round(pb_cm_rate, 4),
        "bd_cm_in_sub5_rate": round(bd_cm_rate, 4),
    }

    # H4: Bullwhip Rule Hierarchy XOR > MAJ > AND across coupled grid cells (beta > 0)
    coupled = [r for r in grid_rows if r["topology"] in PLATFORM_TOPOLOGIES and r["beta"] > 0.0]
    rule_means = {}
    rule_pos_rates = {}
    for rule in RULES:
        sub = [r for r in coupled if r["rule"] == rule]
        rule_means[rule] = round(mean_phi5_pos(sub), 6)
        rule_pos_rates[rule] = round(sum(1 for r in sub if r["phi5"] > 1e-12) / max(len(sub), 1), 6)
    h4_ok = (
        rule_means["XOR"] > rule_means["MAJ"] > rule_means["AND"]
        and rule_pos_rates["XOR"] > rule_pos_rates["MAJ"] > rule_pos_rates["AND"]
    )
    h4_verdict = "S" if h4_ok else "R"

    # H5: Noise Attenuation (>40% drop) & Monotone Fragility (AND, MAJ drop % > XOR drop %)
    eps05 = [r for r in coupled if abs(r["eps"] - 0.05) < 1e-9]
    eps15 = [r for r in coupled if abs(r["eps"] - 0.15) < 1e-9]
    overall_05 = mean_phi5_pos(eps05)
    overall_15 = mean_phi5_pos(eps15) if eps15 else 0.0
    overall_drop_pct = (overall_05 - overall_15) / max(overall_05, 1e-12) * 100.0 if eps15 else 0.0
    rule_drops = {}
    for rule in RULES:
        m05 = mean_phi5_pos([r for r in eps05 if r["rule"] == rule])
        m15 = mean_phi5_pos([r for r in eps15 if r["rule"] == rule]) if eps15 else 0.0
        drop_pct = (m05 - m15) / max(m05, 1e-12) * 100.0 if eps15 else 0.0
        rule_drops[rule] = {
            "eps05": round(m05, 6),
            "eps15": round(m15, 6),
            "drop_pct": round(drop_pct, 2),
        }
    if eps15:
        h5_ok = (
            overall_drop_pct > 40.0
            and rule_drops["AND"]["drop_pct"] > rule_drops["XOR"]["drop_pct"]
            and rule_drops["MAJ"]["drop_pct"] > rule_drops["XOR"]["drop_pct"]
        )
        h5_verdict = "S" if h5_ok else "R"
    else:
        h5_verdict = "N"

    # H6: PyPhi 4.0 Upstream Audit (>= 3 confirmed core issues)
    h6_verdict = "S" if audit["confirmed_core_issues"] >= 3 else "R"

    return {
        "H1": {"verdict": h1_verdict, "passed_pairs": h1_mono_and_max_at_1, "total_pairs": 9, "details": h1_details},
        "H2": {"verdict": h2_verdict, "details": h2_details},
        "H3": {"verdict": h3_verdict, "details": h3_details},
        "H4": {"verdict": h4_verdict, "rule_means": rule_means, "rule_pos_rates": rule_pos_rates},
        "H5": {
            "verdict": h5_verdict,
            "overall_eps05": round(overall_05, 6),
            "overall_eps15": round(overall_15, 6),
            "overall_drop_pct": round(overall_drop_pct, 2),
            "rule_drops": rule_drops,
        },
        "H6": {"verdict": h6_verdict, "confirmed_core_issues": audit["confirmed_core_issues"]},
        "tally": f"H1 {h1_verdict}, H2 {h2_verdict}, H3 {h3_verdict}, H4 {h4_verdict}, H5 {h5_verdict}, H6 {h6_verdict}",
    }


def run_study(quick: bool = False, jobs: int = 2, write_outputs: bool = True) -> dict[str, Any]:
    t_start = time.perf_counter()
    jobs = max(1, min(int(jobs), 2))
    out_dir = Path(__file__).resolve().parent / "results"
    if write_outputs:
        out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Controls
    controls = run_controls(quick=quick, jobs=jobs)

    # 2. Parameter grid
    grid_states = QUICK_STATES if quick else CANONICAL_STATES
    grid_betas = (0.0, 1.0) if quick else BETAS
    grid_eps = (0.05,) if quick else EPSILONS

    tasks = []
    for topo in TOPOLOGIES:
        betas_for_topo = (0.0,) if topo == "Serial_Chain" else grid_betas
        for beta in betas_for_topo:
            for rule in RULES:
                for eps in grid_eps:
                    tasks.append(
                        {
                            "topology": topo,
                            "beta": beta,
                            "rule": rule,
                            "eps": eps,
                            "states": grid_states,
                        }
                    )

    grid_rows: list[dict[str, Any]] = []
    if jobs == 1:
        for t in tasks:
            grid_rows.extend(_worker_grid_cell(t)["rows"])
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            for res in ex.map(_worker_grid_cell, tasks):
                grid_rows.extend(res["rows"])

    topo_idx = {t: i for i, t in enumerate(TOPOLOGIES)}
    rule_idx = {r: i for i, r in enumerate(RULES)}
    grid_rows.sort(key=lambda r: (topo_idx[r["topology"]], r["eps"], r["beta"], rule_idx[r["rule"]], r["state"]))

    # 3. 32-state reference census (4 topologies x 3 rules at beta=1.0, eps=0.05)
    ref_states = QUICK_STATES if quick else ALL_32_STATES
    ref_tasks = [
        {"topology": topo, "beta": 1.0, "rule": rule, "eps": 0.05, "states": ref_states}
        for topo in TOPOLOGIES
        for rule in RULES
    ]
    ref_rows: list[dict[str, Any]] = []
    ref_sia_calls = 0
    ref_neg_calls = 0
    ref_tie_calls = 0

    if jobs == 1:
        for t in ref_tasks:
            res = _worker_32state_network(t)
            ref_rows.extend(res["rows"])
            ref_sia_calls += res["total_sia_calls"]
            ref_neg_calls += res["neg_sia_calls"]
            ref_tie_calls += res["tie_calls"]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            for res in ex.map(_worker_32state_network, ref_tasks):
                ref_rows.extend(res["rows"])
                ref_sia_calls += res["total_sia_calls"]
                ref_neg_calls += res["neg_sia_calls"]
                ref_tie_calls += res["tie_calls"]

    ref_rows.sort(key=lambda r: (topo_idx[r["topology"]], rule_idx[r["rule"]], r["state"]))

    # 4. PyPhi 4.0 Upstream Audit
    audit = run_pyphi_audit(controls, grid_rows, ref_rows, quick=quick)
    audit["reference_census_sia_calls"] = ref_sia_calls
    audit["reference_census_neg_calls"] = ref_neg_calls
    audit["reference_census_neg_rate"] = round(ref_neg_calls / max(ref_sia_calls, 1), 4)
    audit["reference_census_tie_calls"] = ref_tie_calls

    # 5. Evaluate Hypotheses (H1-H6)
    verdicts = evaluate_hypotheses(grid_rows, ref_rows, audit, quick=quick)

    elapsed_s = round(time.perf_counter() - t_start, 2)
    summary = {
        "study": "supply_chain_bullwhip_cascades_n5",
        "mode": "quick" if quick else "full",
        "jobs": jobs,
        "elapsed_s": elapsed_s,
        "unique_grid_networks": len(tasks),
        "grid_state_rows": len(grid_rows),
        "reference_networks": len(ref_tasks),
        "reference_state_rows": len(ref_rows),
        "reference_subset_sia_calls": ref_sia_calls,
        "controls": controls,
        "verdicts": verdicts,
    }

    if write_outputs and not quick:
        with open(out_dir / "summary.json", "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2)
        with open(out_dir / "pyphi_audit.json", "w", encoding="utf-8") as f:
            json.dump(audit, f, indent=2)
        if grid_rows:
            with open(out_dir / "grid_results.csv", "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=list(grid_rows[0].keys()))
                w.writeheader()
                w.writerows(grid_rows)
        if ref_rows:
            with open(out_dir / "reference_32state.csv", "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=list(ref_rows[0].keys()))
                w.writeheader()
                w.writerows(ref_rows)

    c1 = controls["C1_decoupled_F"]
    c2 = controls["C2_open_serial_DAG"]
    c3 = controls["C3_relabeling_invariance"]
    print(f"C1 decoupled F max|Phi_5|={c1['max_abs_phi5']:.6f} ({c1['states_checked']} states): {'PASS' if c1['pass'] else 'FAIL'}")
    print(f"C2 open serial DAG max|Phi|={c2['max_abs_phi']:.6f} ({c2['subset_state_checks']} checks): {'PASS' if c2['pass'] else 'FAIL'}")
    print(
        f"C3 relabeling positive max_diff={c3['positive_max_abs_diff']:.2e} "
        f"({c3['positive_states_checked']} pos, {c3['negative_states_broken']}/{c3['negative_states_checked']} neg broken): "
        f"{'PASS' if c3['pass'] else 'FAIL'}"
    )
    print(f"H1 monotonic coupling: {verdicts['H1']['passed_pairs']}/9 pairs -> {verdicts['H1']['verdict']}")
    for rule in RULES:
        st = verdicts["H2"]["details"][rule]["stats"]
        print(
            f"REF32 {rule}: CL={st['Closed_Loop_Platform']['mean_phi5_pos']:.6f} (u5={st['Closed_Loop_Platform']['unique_5_rate']:.4f}) "
            f"PB={st['Platform_Broadcast']['mean_phi5_pos']:.6f} (u5={st['Platform_Broadcast']['unique_5_rate']:.4f}) "
            f"BD={st['Bypass_Direct']['mean_phi5_pos']:.6f} (u5={st['Bypass_Direct']['unique_5_rate']:.4f})"
        )
    h3d = verdicts["H3"]["details"]
    print(
        f"H3 bypass vs broadcast: BD={h3d['bd_mean_phi5_pos']:.6f} PB={h3d['pb_mean_phi5_pos']:.6f} "
        f"gain={h3d['phi_rel_gain_pct']:.2f}% rd_sub5 PB={h3d['pb_rd_in_sub5_rate']:.4f} BD={h3d['bd_rd_in_sub5_rate']:.4f} -> {verdicts['H3']['verdict']}"
    )
    print(
        f"H4 rule hierarchy: XOR={verdicts['H4']['rule_means']['XOR']:.6f} "
        f"MAJ={verdicts['H4']['rule_means']['MAJ']:.6f} "
        f"AND={verdicts['H4']['rule_means']['AND']:.6f} -> {verdicts['H4']['verdict']}"
    )
    print(
        f"H5 noise drop: overall={verdicts['H5']['overall_drop_pct']:.2f}% "
        f"AND={verdicts['H5']['rule_drops']['AND']['drop_pct']:.2f}% "
        f"MAJ={verdicts['H5']['rule_drops']['MAJ']['drop_pct']:.2f}% "
        f"XOR={verdicts['H5']['rule_drops']['XOR']['drop_pct']:.2f}% -> {verdicts['H5']['verdict']}"
    )
    print(f"H6 PyPhi 4.0 audit: {audit['confirmed_core_issues']}/4 core issues confirmed -> {verdicts['H6']['verdict']}")
    print(f"tally: {verdicts['tally']}")
    if quick:
        print(f"QUICK OK ({elapsed_s:.2f}s)")
    else:
        print(f"FULL RUN COMPLETE in {elapsed_s:.2f}s")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Supply Chain Bullwhip Cascades (n=5) exact IIT 4.0 study")
    parser.add_argument("--quick", action="store_true", help="Fast deterministic verification slice (<45s)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = parser.parse_args()
    run_study(quick=args.quick, jobs=args.jobs, write_outputs=not args.quick)


if __name__ == "__main__":
    main()
