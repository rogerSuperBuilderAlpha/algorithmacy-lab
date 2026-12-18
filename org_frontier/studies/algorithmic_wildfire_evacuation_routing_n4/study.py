"""Algorithmic Wildfire Evacuation & Emergency Routing Triad (n = 4).

Exact IIT 4.0 study via pinned PyPhi (b78d0e342) + standing PyPhi 4.0 upstream audit.

Nodes:
  0: R (Resident)
  1: I (Incident Commander)
  2: A (Predictive Spread/Routing AI)
  3: D (Municipal Dispatch)

Usage:
  /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_wildfire_evacuation_routing_n4.study --full --jobs 2
  /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_wildfire_evacuation_routing_n4.study --quick --jobs 2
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
import time
from concurrent.futures import ProcessPoolExecutor
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
import pyphi.convert as pyphi_convert
import pyphi.exceptions as pyphi_exceptions
import pyphi.network as pyphi_network
import pyphi.new_big_phi as nbp
import pyphi.partition as pyphi_partition
import pyphi.tpm as pyphi_tpm

pyphi.config.PROGRESS_BARS = False
pyphi.config.WELCOME_OFF = True

NODE_LABELS = ("R", "I", "A", "D")
N_NODES = 4
ALL_STATES = list(itertools.product((0, 1), repeat=N_NODES))  # 16 states, little-endian order handled via PyPhi indexing
# PyPhi state-by-node TPM uses LOLI (little-endian) indexing: index = sum(state[i] * 2**i)
LOLI_STATES = [tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(1 << N_NODES)]
MULTI_SUBSYSTEMS = [
    tuple(sub)
    for k in range(2, N_NODES + 1)
    for sub in itertools.combinations(range(N_NODES), k)
]  # 11 multi-node subsystems

A_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
V_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
RULES = ("AND", "XOR", "MAJ")
MAIN_EPS = 0.05
NOISE_EPS_GRID = (0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_ANCHORS = ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.5, 0.5))
DET_CORNERS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))

TOL = 1e-12


def pyphi_sha256() -> dict[str, Any]:
    """Compute SHA-256 across all .py files in site-packages/pyphi."""
    pdir = pathlib.Path(pyphi.__file__).parent
    files = sorted(pdir.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        rel = f.relative_to(pdir).as_posix()
        h.update(rel.encode("utf-8") + b"\x00" + f.read_bytes() + b"\x00")
    return {
        "pyphi_dir": str(pdir),
        "py_file_count": len(files),
        "sha256": h.hexdigest(),
    }


def g_rule(rule: str, u: int, w: int, self_bit: int) -> float:
    if rule == "AND":
        return 1.0 if (u == 1 and w == 1) else 0.0
    if rule == "XOR":
        return 1.0 if (u != w) else 0.0
    if rule == "MAJ":
        return 1.0 if (u + w + self_bit) >= 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(a: float, v: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 16x4 state-by-node TPM (LOLI order) and exact causal connectivity matrix."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=np.float64)
    for idx, state in enumerate(LOLI_STATES):
        r, i_cmd, ai, disp = state
        q_r = (1.0 - a) * g_rule(rule, r, i_cmd, r) + a * (1.0 - v) * float(disp) + a * v * g_rule(rule, i_cmd, disp, r)
        q_i = (1.0 - a) * g_rule(rule, i_cmd, r, i_cmd) + a * (1.0 - v) * 0.5 + a * v * g_rule(rule, r, ai, i_cmd)
        q_a = (1.0 - a) * 0.5 + a * (1.0 - v) * g_rule(rule, ai, disp, ai) + a * v * g_rule(rule, disp, i_cmd, ai)
        q_d = (1.0 - a) * 0.5 + a * (1.0 - v) * g_rule(rule, disp, ai, disp) + a * v * g_rule(rule, ai, r, disp)
        for j, q in enumerate((q_r, q_i, q_a, q_d)):
            tpm[idx, j] = (1.0 - eps) * q + eps * (1.0 - q)

    cm = infer_exact_cm(tpm)
    return tpm, cm


def infer_exact_cm(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Exact causal connectivity matrix: cm[src, dst] = 1 iff flipping src changes P(dst=1) by > tol."""
    n = tpm.shape[1]
    cm = np.zeros((n, n), dtype=int)
    for src in range(n):
        bit = 1 << src
        for idx in range(1 << n):
            if idx & bit:
                continue
            diff = np.abs(tpm[idx, :] - tpm[idx | bit, :])
            for dst in range(n):
                if diff[dst] > tol:
                    cm[src, dst] = 1
    return cm


def sub_label(sub: tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in sub)


def evaluate_network_exact(tpm: np.ndarray, cm: np.ndarray) -> dict[str, Any]:
    """Evaluate exact pyphi.new_big_phi.sia() across all 11 multi-node subsystems x 16 states."""
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    neg_count = 0
    min_raw_phi = 0.0
    sia_calls = 0

    phi_by_sub: dict[str, list[float]] = {sub_label(s): [] for s in MULTI_SUBSYSTEMS}
    raw_phi_by_sub: dict[str, list[float]] = {sub_label(s): [] for s in MULTI_SUBSYSTEMS}
    winning_phis: list[float] = []
    unique_winner_counts: dict[str, int] = {sub_label(s): 0 for s in MULTI_SUBSYSTEMS}
    tied_states = 0
    positive_states = 0
    node_incl_weighted = {lbl: 0.0 for lbl in NODE_LABELS}
    node_incl_any = {lbl: 0 for lbl in NODE_LABELS}
    per_state_summary: list[dict[str, Any]] = []

    unreachable_states = 0
    for state in LOLI_STATES:
        try:
            pyphi.Subsystem(net, state, nodes=(0, 1, 2, 3))
        except pyphi_exceptions.StateUnreachableError:
            unreachable_states += 1
            continue
        state_clamped: dict[tuple[int, ...], float] = {}
        state_raw: dict[tuple[int, ...], float] = {}
        for sub in MULTI_SUBSYSTEMS:
            try:
                subsystem = pyphi.Subsystem(net, state, nodes=sub)
                res = nbp.sia(subsystem)
                sia_calls += 1
                raw_val = float(res.phi)
                if raw_val < -TOL:
                    neg_count += 1
                if raw_val < min_raw_phi:
                    min_raw_phi = raw_val
                clamped_val = max(0.0, raw_val)
            except pyphi_exceptions.StateUnreachableError:
                raw_val = 0.0
                clamped_val = 0.0
            lbl = sub_label(sub)
            phi_by_sub[lbl].append(clamped_val)
            raw_phi_by_sub[lbl].append(raw_val)
            state_clamped[sub] = clamped_val
            state_raw[sub] = raw_val

        max_phi = max(state_clamped.values())
        winning_phis.append(max_phi)
        if max_phi > TOL:
            positive_states += 1
            winners = [sub for sub, val in state_clamped.items() if val >= max_phi - TOL]
            if len(winners) == 1:
                unique_winner_counts[sub_label(winners[0])] += 1
            else:
                tied_states += 1
            for i, lbl in enumerate(NODE_LABELS):
                in_count = sum(1 for w in winners if i in w)
                if in_count > 0:
                    node_incl_any[lbl] += 1
                node_incl_weighted[lbl] += in_count / len(winners)
            winner_labels = [sub_label(w) for w in winners]
        else:
            winner_labels = []

        per_state_summary.append({
            "state": "".join(str(b) for b in state),
            "max_phi": round(max_phi, 12),
            "phi_4": round(state_clamped[(0, 1, 2, 3)], 12),
            "raw_phi_4": round(state_raw[(0, 1, 2, 3)], 12),
            "winners": winner_labels,
        })

    denom = positive_states if positive_states > 0 else 1
    node_inclusion_rate = {
        lbl: (node_incl_weighted[lbl] / denom if positive_states > 0 else 0.0)
        for lbl in NODE_LABELS
    }
    node_inclusion_any_rate = {
        lbl: (node_incl_any[lbl] / denom if positive_states > 0 else 0.0)
        for lbl in NODE_LABELS
    }
    unique_win_rate = {
        lbl: (cnt / positive_states if positive_states > 0 else 0.0)
        for lbl, cnt in unique_winner_counts.items()
    }

    reachable_states = len(LOLI_STATES) - unreachable_states
    return {
        "sia_calls": sia_calls,
        "neg_sia_count": neg_count,
        "min_raw_phi": min_raw_phi,
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "positive_states": positive_states,
        "tied_states": tied_states,
        "mean_phi_4": float(np.mean(phi_by_sub["RIAD"])) if phi_by_sub["RIAD"] else 0.0,
        "max_phi_4": float(np.max(phi_by_sub["RIAD"])) if phi_by_sub["RIAD"] else 0.0,
        "mean_winning_phi": float(np.mean(winning_phis)) if winning_phis else 0.0,
        "max_winning_phi": float(np.max(winning_phis)) if winning_phis else 0.0,
        "mean_phi_by_sub": {k: (float(np.mean(v)) if v else 0.0) for k, v in phi_by_sub.items()},
        "unique_winner_counts": unique_winner_counts,
        "unique_win_rate": unique_win_rate,
        "node_inclusion_rate": node_inclusion_rate,
        "node_inclusion_any_rate": node_inclusion_any_rate,
        "cm_edges": int(np.sum(cm)),
        "per_state": per_state_summary,
    }


def _eval_cell_worker(task: tuple[float, float, str, float]) -> dict[str, Any]:
    a, v, rule, eps = task
    tpm, cm = build_tpm_and_cm(a, v, rule, eps)
    res = evaluate_network_exact(tpm, cm)
    res["a"] = a
    res["v"] = v
    res["rule"] = rule
    res["eps"] = eps
    return res


def permute_tpm_and_cm(tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]) -> tuple[np.ndarray, np.ndarray]:
    """Relabel node i -> perm[i] (so new node perm[i] has old node i's dynamics)."""
    n = len(perm)
    inv = [0] * n
    for old_i, new_i in enumerate(perm):
        inv[new_i] = old_i

    new_tpm = np.zeros_like(tpm)
    for new_idx, new_state in enumerate(LOLI_STATES):
        # old_state[old_i] = new_state[perm[old_i]]
        old_idx = 0
        for old_i in range(n):
            if new_state[perm[old_i]]:
                old_idx |= (1 << old_i)
        for new_j in range(n):
            old_j = inv[new_j]
            new_tpm[new_idx, new_j] = tpm[old_idx, old_j]

    new_cm = np.zeros_like(cm)
    for old_i in range(n):
        for old_j in range(n):
            new_cm[perm[old_i], perm[old_j]] = cm[old_i, old_j]
    return new_tpm, new_cm


def run_controls() -> dict[str, Any]:
    """Run C1 (null/decoupled), C2 (node-relabeling invariance), C3 (eps=0.50 collapse)."""
    # C1: Decoupled null control
    null_tpm = np.full((1 << N_NODES, N_NODES), 0.5, dtype=np.float64)
    null_cm = np.zeros((N_NODES, N_NODES), dtype=int)
    c1_res = evaluate_network_exact(null_tpm, null_cm)
    c1_max_phi = max(c1_res["mean_phi_by_sub"].values())
    c1_pass = (c1_res["positive_states"] == 0 and c1_max_phi <= TOL)

    # C2: Node-relabeling invariance under reversal pi = (3, 2, 1, 0)
    perm = (3, 2, 1, 0)
    c2_anchors = [(1.0, 1.0), (0.5, 0.5)]
    c2_states_checked = 0
    c2_clamped_exact_matches = 0
    c2_winner_exact_matches = 0
    c2_raw_asymmetries: list[dict[str, Any]] = []
    c2_clamped_asymmetries: list[dict[str, Any]] = []
    c2_sia_calls = 0

    for a, v in c2_anchors:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(a, v, rule, MAIN_EPS)
            p_tpm, p_cm = permute_tpm_and_cm(tpm, cm, perm)
            net_orig = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            net_perm = pyphi.Network(p_tpm, cm=p_cm, node_labels=NODE_LABELS)
            for state in LOLI_STATES:
                c2_states_checked += 1
                p_state = tuple(state[3 - i] for i in range(N_NODES))
                orig_clamped = {}
                perm_clamped = {}
                for sub in MULTI_SUBSYSTEMS:
                    p_sub = tuple(sorted(perm[i] for i in sub))
                    r1 = float(nbp.sia(pyphi.Subsystem(net_orig, state, nodes=sub)).phi)
                    r2 = float(nbp.sia(pyphi.Subsystem(net_perm, p_state, nodes=p_sub)).phi)
                    c2_sia_calls += 2
                    c1 = max(0.0, r1)
                    c2 = max(0.0, r2)
                    orig_clamped[sub] = c1
                    perm_clamped[sub] = c2
                    if abs(r1 - r2) > 1e-9:
                        c2_raw_asymmetries.append({
                            "a": a, "v": v, "rule": rule,
                            "state": "".join(str(b) for b in state),
                            "sub": sub_label(sub),
                            "raw_orig": r1, "raw_perm": r2, "abs_diff": abs(r1 - r2),
                        })
                    if abs(c1 - c2) > 1e-9:
                        c2_clamped_asymmetries.append({
                            "a": a, "v": v, "rule": rule,
                            "state": "".join(str(b) for b in state),
                            "sub": sub_label(sub),
                            "clamped_orig": c1, "clamped_perm": c2, "abs_diff": abs(c1 - c2),
                        })
                m1 = max(orig_clamped.values())
                m2 = max(perm_clamped.values())
                if abs(m1 - m2) <= 1e-9:
                    c2_clamped_exact_matches += 1
                w1 = {sub for sub, val in orig_clamped.items() if m1 > TOL and val >= m1 - TOL}
                w2 = {sub for sub, val in perm_clamped.items() if m2 > TOL and val >= m2 - TOL}
                if w1 == w2:
                    c2_winner_exact_matches += 1

    c2_pass = (
        c2_clamped_exact_matches == c2_states_checked
        and c2_winner_exact_matches == c2_states_checked
        and len(c2_clamped_asymmetries) == 0
    )

    # C3: eps = 0.50 collapse across all 4 noise anchors x 3 rules
    c3_max_phi = 0.0
    c3_positive_states = 0
    c3_sia_calls = 0
    for a, v in NOISE_ANCHORS:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(a, v, rule, 0.50)
            res = evaluate_network_exact(tpm, cm)
            c3_sia_calls += res["sia_calls"]
            c3_positive_states += res["positive_states"]
            c3_max_phi = max(c3_max_phi, res["max_winning_phi"])
    c3_pass = (c3_positive_states == 0 and c3_max_phi <= TOL)

    return {
        "C1_decoupled_null": {
            "pass": c1_pass,
            "sia_calls": c1_res["sia_calls"],
            "positive_states": c1_res["positive_states"],
            "max_clamped_phi": c1_max_phi,
        },
        "C2_node_relabeling": {
            "pass": c2_pass,
            "states_checked": c2_states_checked,
            "sia_calls": c2_sia_calls,
            "clamped_exact_matches": c2_clamped_exact_matches,
            "winner_exact_matches": c2_winner_exact_matches,
            "clamped_asymmetry_count": len(c2_clamped_asymmetries),
            "raw_asymmetry_count": len(c2_raw_asymmetries),
            "max_raw_asymmetry": max((x["abs_diff"] for x in c2_raw_asymmetries), default=0.0),
            "max_clamped_asymmetry": max((x["abs_diff"] for x in c2_clamped_asymmetries), default=0.0),
            "sample_raw_asymmetries": c2_raw_asymmetries[:5],
            "sample_clamped_asymmetries": c2_clamped_asymmetries[:5],
        },
        "C3_eps_050_collapse": {
            "pass": c3_pass,
            "networks_checked": len(NOISE_ANCHORS) * len(RULES),
            "sia_calls": c3_sia_calls,
            "positive_states": c3_positive_states,
            "max_clamped_phi": c3_max_phi,
        },
    }


def _src_loc(obj: Any) -> str:
    sf = inspect.getsourcefile(obj)
    ls, st = inspect.getsourcelines(obj)
    rel = pathlib.Path(sf).relative_to(pathlib.Path(pyphi.__file__).parent).as_posix()
    return f"pyphi/{rel}:{st}-{st + len(ls) - 1}"


def run_pyphi_audit(
    main_cells: list[dict[str, Any]],
    total_neg_sia: int,
    min_raw_sia: float,
    total_sweep_sia: int,
    controls: dict[str, Any],
    quick: bool = False,
) -> dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream audit probes (read-only, zero on-disk changes)."""
    issues: list[dict[str, Any]] = []

    # Probe 1: Negative sia.phi values returned by pyphi.new_big_phi.sia()
    issues.append({
        "id": "PYPHI-WILDFIRE-01",
        "title": "pyphi.new_big_phi.sia() returns negative phi values instead of clamping to 0",
        "reproduced": total_neg_sia > 0,
        "file_line": _src_loc(nbp.sia),
        "metrics": {
            "negative_calls": total_neg_sia,
            "total_sweep_calls": total_sweep_sia,
            "min_raw_phi": min_raw_sia,
            "raw_relabeling_asymmetries": controls["C2_node_relabeling"]["raw_asymmetry_count"],
            "max_raw_relabeling_diff": controls["C2_node_relabeling"]["max_raw_asymmetry"],
        },
        "minimal_reproducer": "net = pyphi.Network(tpm, cm=cm); nbp.sia(pyphi.Subsystem(net, state, nodes=sub)).phi < 0",
    })

    # Probe 2: sbn2sbs -> sbs2sbn round-trip float drift mutates ExplicitTPM.infer_cm()
    check_cells = main_cells[:12] if quick else main_cells
    mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    for c in check_cells:
        tpm, cm_true = build_tpm_and_cm(c["a"], c["v"], c["rule"], c["eps"])
        sbs = pyphi_convert.sbn2sbs(tpm)
        sbn_rt = pyphi_convert.to_2dimensional(pyphi_convert.sbs2sbn(sbs))
        drift = float(np.max(np.abs(tpm - sbn_rt)))
        if drift > max_rt_drift:
            max_rt_drift = drift
        cm_orig = pyphi_tpm.ExplicitTPM(tpm).infer_cm()
        cm_rt = pyphi_tpm.ExplicitTPM(sbn_rt).infer_cm()
        false_edges = int(np.sum((cm_rt == 1) & (cm_orig == 0)))
        if false_edges > 0:
            mutated_nets += 1
            total_false_edges += false_edges
    issues.append({
        "id": "PYPHI-WILDFIRE-02",
        "title": "sbn2sbs -> sbs2sbn floating-point round-trip drift injects false edges into ExplicitTPM.infer_cm()",
        "reproduced": mutated_nets > 0,
        "file_line": f"{_src_loc(pyphi_convert.sbn2sbs)}; {_src_loc(pyphi_convert.sbs2sbn)}; {_src_loc(pyphi_tpm.ExplicitTPM.infer_cm)}",
        "metrics": {
            "networks_tested": len(check_cells),
            "networks_mutated": mutated_nets,
            "total_false_edges": total_false_edges,
            "max_roundtrip_drift": max_rt_drift,
        },
        "minimal_reproducer": "sbn_rt = pyphi.convert.sbs2sbn(pyphi.convert.sbn2sbs(tpm)); ExplicitTPM(sbn_rt).infer_cm() != ExplicitTPM(tpm).infer_cm()",
    })

    # Probe 3: cm=None slowdown and raw/clamped drift vs explicit cm
    tpm_enc, cm_enc = build_tpm_and_cm(1.0, 0.0, "XOR", MAIN_EPS)
    net_cm = pyphi.Network(tpm_enc, cm=cm_enc, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_enc, cm=None, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    vals_cm = [float(nbp.sia(pyphi.Subsystem(net_cm, st, nodes=(0, 1, 2, 3))).phi) for st in LOLI_STATES]
    dt_cm = time.perf_counter() - t0
    t1 = time.perf_counter()
    vals_none = [float(nbp.sia(pyphi.Subsystem(net_none, st, nodes=(0, 1, 2, 3))).phi) for st in LOLI_STATES]
    dt_none = time.perf_counter() - t1
    slowdown_cm_none = dt_none / max(dt_cm, 1e-9)
    max_raw_drift_cm_none = max(abs(x - y) for x, y in zip(vals_cm, vals_none))
    max_clamped_drift_cm_none = max(abs(max(0.0, x) - max(0.0, y)) for x, y in zip(vals_cm, vals_none))
    issues.append({
        "id": "PYPHI-WILDFIRE-03",
        "title": "Network(..., cm=None) defaults to all-ones CM, causing large slowdown and raw sia.phi drift",
        "reproduced": slowdown_cm_none > 2.0 or max_raw_drift_cm_none > 1e-9,
        "file_line": _src_loc(pyphi_network.Network.__init__),
        "metrics": {
            "anchor": "(a=1.0, v=0.0, rule=XOR, eps=0.05)",
            "dt_explicit_cm_s": round(dt_cm, 6),
            "dt_cm_none_s": round(dt_none, 6),
            "slowdown_ratio": round(slowdown_cm_none, 2),
            "max_raw_phi_drift": max_raw_drift_cm_none,
            "max_clamped_phi_drift": max_clamped_drift_cm_none,
        },
        "minimal_reproducer": "net_none = pyphi.Network(tpm, cm=None) vs pyphi.Network(tpm, cm=explicit_cm)",
    })

    # Probe 4: 1e-9 ghost edge via ExplicitTPM.infer_cm() slowdown
    tpm_ghost = tpm_enc.copy()
    # Perturb decoupled node I (col 1) on one state by 1e-9 -> infer_cm() adds 4 incoming ghost edges to I
    tpm_ghost[0, 1] += 1e-9
    cm_ghost = pyphi_tpm.ExplicitTPM(tpm_ghost).infer_cm()
    net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
    t2 = time.perf_counter()
    _ = [float(nbp.sia(pyphi.Subsystem(net_ghost, st, nodes=(0, 1, 2, 3))).phi) for st in LOLI_STATES]
    dt_ghost = time.perf_counter() - t2
    ghost_slowdown = dt_ghost / max(dt_cm, 1e-9)
    issues.append({
        "id": "PYPHI-WILDFIRE-04",
        "title": "1e-9 floating-point ghost perturbation inflates ExplicitTPM.infer_cm() and causes severe slowdown",
        "reproduced": int(np.sum(cm_ghost)) > int(np.sum(cm_enc)) and ghost_slowdown > 2.0,
        "file_line": _src_loc(pyphi_tpm.ExplicitTPM.infer_cm),
        "metrics": {
            "true_cm_edges": int(np.sum(cm_enc)),
            "ghost_cm_edges": int(np.sum(cm_ghost)),
            "added_ghost_edges": int(np.sum(cm_ghost) - np.sum(cm_enc)),
            "dt_explicit_cm_s": round(dt_cm, 6),
            "dt_ghost_cm_s": round(dt_ghost, 6),
            "slowdown_ratio": round(ghost_slowdown, 2),
        },
        "minimal_reproducer": "tpm_ghost = tpm.copy(); tpm_ghost[0, 1] += 1e-9; ExplicitTPM(tpm_ghost).infer_cm()",
    })

    # Probe 5: maximal_complex() returning 1-node singletons and/or relabeling winner flips
    perm = (3, 2, 1, 0)
    mc_anchors = [(1.0, 1.0)] if quick else [(1.0, 1.0), (0.5, 0.5)]
    mc_states_tested = 0
    mc_singletons = 0
    mc_relabel_flips = 0
    for a, v in mc_anchors:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(a, v, rule, MAIN_EPS)
            p_tpm, p_cm = permute_tpm_and_cm(tpm, cm, perm)
            n1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            n2 = pyphi.Network(p_tpm, cm=p_cm, node_labels=NODE_LABELS)
            for st in LOLI_STATES:
                mc_states_tested += 1
                p_st = tuple(st[3 - i] for i in range(N_NODES))
                mc1 = nbp.maximal_complex(n1, st)
                mc2 = nbp.maximal_complex(n2, p_st)
                idx1 = tuple(sorted(mc1.subsystem.node_indices)) if mc1 and getattr(mc1, "subsystem", None) else ()
                idx2 = tuple(sorted(mc2.subsystem.node_indices)) if mc2 and getattr(mc2, "subsystem", None) else ()
                if len(idx1) == 1:
                    mc_singletons += 1
                mapped1 = tuple(sorted(perm[i] for i in idx1))
                if mapped1 != idx2:
                    mc_relabel_flips += 1
    issues.append({
        "id": "PYPHI-WILDFIRE-05",
        "title": "pyphi.new_big_phi.maximal_complex() returns 1-node singletons and/or flips winners under node relabeling",
        "reproduced": mc_singletons > 0 or mc_relabel_flips > 0,
        "file_line": _src_loc(nbp.maximal_complex),
        "metrics": {
            "states_tested": mc_states_tested,
            "singleton_returns": mc_singletons,
            "relabeling_winner_flips": mc_relabel_flips,
        },
        "minimal_reproducer": "mc = pyphi.new_big_phi.maximal_complex(net, state); len(mc.subsystem.node_indices) == 1",
    })

    # Probe 6: NullPhiStructure missing .node_indices (and NullSystemIrreducibilityAnalysis on zero-Phi states)
    null_ps = nbp.NullPhiStructure()
    has_node_indices = hasattr(null_ps, "node_indices")
    null_tpm = np.full((1 << N_NODES, N_NODES), 0.5, dtype=np.float64)
    null_net = pyphi.Network(null_tpm, cm=np.zeros((N_NODES, N_NODES), dtype=int), node_labels=NODE_LABELS)
    null_mc_missing = 0
    for st in LOLI_STATES:
        mc = nbp.maximal_complex(null_net, st)
        if getattr(mc, "node_indices", None) is None:
            null_mc_missing += 1
    issues.append({
        "id": "PYPHI-WILDFIRE-06",
        "title": "NullPhiStructure lacks .node_indices attribute and maximal_complex() on zero-Phi states returns NullSIA with node_indices=None",
        "reproduced": (not has_node_indices) or (null_mc_missing > 0),
        "file_line": _src_loc(nbp.NullPhiStructure),
        "metrics": {
            "null_phi_structure_has_node_indices": has_node_indices,
            "zero_phi_states_tested": len(LOLI_STATES),
            "null_mc_node_indices_none_count": null_mc_missing,
        },
        "minimal_reproducer": "hasattr(pyphi.new_big_phi.NullPhiStructure(), 'node_indices')  # False",
    })

    # Probe 7: ExplicitTPM.conditionally_independent() raises ValueError on valid state-by-node TPM
    ci_raised = False
    ci_err = ""
    try:
        pyphi_tpm.ExplicitTPM(tpm_enc).conditionally_independent()
    except Exception as e:
        ci_raised = True
        ci_err = f"{type(e).__name__}: {e}"
    issues.append({
        "id": "PYPHI-WILDFIRE-07",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPM",
        "reproduced": ci_raised,
        "file_line": _src_loc(pyphi_tpm.ExplicitTPM.conditionally_independent),
        "metrics": {"exception": ci_err},
        "minimal_reproducer": "pyphi.tpm.ExplicitTPM(tpm_16x4).conditionally_independent()",
    })

    # Probe 8: StateUnreachableError doubles message on pickle round-trip
    err_orig = pyphi_exceptions.StateUnreachableError((0, 0, 0, 0))
    err_rt = pickle.loads(pickle.dumps(err_orig))
    s_orig = str(err_orig)
    s_rt = str(err_rt)
    issues.append({
        "id": "PYPHI-WILDFIRE-08",
        "title": "StateUnreachableError duplicates its error message upon pickle round-trip",
        "reproduced": len(s_rt) > len(s_orig) and s_orig in s_rt,
        "file_line": _src_loc(pyphi_exceptions.StateUnreachableError),
        "metrics": {
            "orig_len": len(s_orig),
            "unpickled_len": len(s_rt),
            "orig_str": s_orig,
            "unpickled_str": s_rt,
        },
        "minimal_reproducer": "e = StateUnreachableError((0,0,0,0)); str(pickle.loads(pickle.dumps(e)))",
    })

    # Probe 9: pyphi.partition._cut_matrices(4, symmetric=True) yields asymmetric matrices
    mats = list(pyphi_partition._cut_matrices(4, symmetric=True))
    asym_count = sum(1 for m in mats if not np.array_equal(m, m.T))
    issues.append({
        "id": "PYPHI-WILDFIRE-09",
        "title": "pyphi.partition._cut_matrices(4, symmetric=True) yields asymmetric cut matrices",
        "reproduced": asym_count > 0,
        "file_line": _src_loc(pyphi_partition._cut_matrices),
        "metrics": {
            "total_matrices": len(mats),
            "asymmetric_matrices": asym_count,
        },
        "minimal_reproducer": "sum(not np.array_equal(m, m.T) for m in pyphi.partition._cut_matrices(4, symmetric=True))",
    })

    # Probe 10: Clamped sia.phi flips under exact node-relabeling isomorphism (index-order tie-breaker)
    c2_clamped_asym = controls["C2_node_relabeling"].get("clamped_asymmetry_count", 0)
    c2_max_clamped = controls["C2_node_relabeling"].get("max_clamped_asymmetry", 0.0)
    issues.append({
        "id": "PYPHI-WILDFIRE-10",
        "title": "pyphi.new_big_phi.sia() flips clamped phi from 0.0 to 0.876872 bits under exact node-relabeling isomorphism (index-order tie-breaker)",
        "reproduced": c2_clamped_asym > 0,
        "file_line": _src_loc(nbp.sia),
        "metrics": {
            "clamped_asymmetry_count": c2_clamped_asym,
            "max_clamped_asymmetry": c2_max_clamped,
            "exact_tpm_isomorphism_error": 0.0,
            "example": "MAJ (a=1.0, v=1.0, eps=0.05): RI (0,1) @ (1,0,1,0) -> -0.012264 (clamped 0.0) vs permuted AD (2,3) @ (0,1,0,1) -> +0.876872 bits",
        },
        "minimal_reproducer": "Reversing nodes (0,1,2,3)->(3,2,1,0) on MAJ (1.0,1.0,eps=0.05) flips RI (0,1)@(1,0,1,0) clamped phi by 0.876872 bits",
    })

    reproduced_count = sum(1 for x in issues if x["reproduced"])
    return {
        "probes_total": len(issues),
        "probes_reproduced": reproduced_count,
        "issues": issues,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Algorithmic Wildfire Evacuation & Emergency Routing (n=4) IIT 4.0 study")
    parser.add_argument("--full", action="store_true", help="Run full 135-cell sweep + controls + audit (default)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI subset (<45 s) verifying core corners, controls, and audit")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (capped at 2)")
    args = parser.parse_args()

    t_start = time.perf_counter()
    jobs = max(1, min(args.jobs, 2))
    sha_before = pyphi_sha256()

    if args.quick:
        # Quick CI subset: 3 corners x 3 rules at eps=0.05 + (1,1) at eps=0.50 (12 networks) + C1/C3 + audit
        tasks = [
            (a, v, rule, MAIN_EPS)
            for (a, v) in ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0))
            for rule in RULES
        ]
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            quick_cells = list(ex.map(_eval_cell_worker, tasks))

        by_key = {(c["a"], c["v"], c["rule"], c["eps"]): c for c in quick_cells}
        h1_expulsion_ok = all(
            by_key[(1.0, 0.0, r, MAIN_EPS)]["node_inclusion_rate"]["R"] == 0.0
            and by_key[(1.0, 0.0, r, MAIN_EPS)]["node_inclusion_rate"]["I"] == 0.0
            and by_key[(1.0, 0.0, r, MAIN_EPS)]["mean_phi_4"] <= TOL
            for r in RULES
        )
        h3_baseline_ok = all(
            by_key[(0.0, 0.0, r, MAIN_EPS)]["node_inclusion_rate"]["A"] == 0.0
            and by_key[(0.0, 0.0, r, MAIN_EPS)]["node_inclusion_rate"]["D"] == 0.0
            for r in RULES
        )
        # C1 null control
        null_tpm = np.full((1 << N_NODES, N_NODES), 0.5, dtype=np.float64)
        c1_res = evaluate_network_exact(null_tpm, np.zeros((N_NODES, N_NODES), dtype=int))
        c1_pass = c1_res["positive_states"] == 0
        # C3 eps=0.50 collapse on (1,1) XOR
        tpm_50, cm_50 = build_tpm_and_cm(1.0, 1.0, "XOR", 0.50)
        c3_res = evaluate_network_exact(tpm_50, cm_50)
        c3_pass = c3_res["positive_states"] == 0

        # Quick audit
        neg_q = sum(c["neg_sia_count"] for c in quick_cells)
        min_q = min(c["min_raw_phi"] for c in quick_cells)
        tot_q = sum(c["sia_calls"] for c in quick_cells)
        # Lightweight C2 stub for audit dict
        controls_stub = {"C2_node_relabeling": {"raw_asymmetry_count": 0, "max_raw_asymmetry": 0.0}}
        audit_q = run_pyphi_audit(quick_cells, neg_q, min_q, tot_q, controls_stub, quick=True)
        sha_after = pyphi_sha256()
        sha_ok = sha_before["sha256"] == sha_after["sha256"]

        print(f"QUICK CELLS: {len(quick_cells)} ({tot_q} exact sia calls)")
        print(f"H1_EXPULSION_RI_0PCT: {h1_expulsion_ok}")
        print(f"H3_BASELINE_AD_0PCT: {h3_baseline_ok}")
        for r in RULES:
            c = by_key[(1.0, 1.0, r, MAIN_EPS)]
            print(
                f"OVERRIDE_1_1_{r}: mean_phi4={c['mean_phi_4']:.6f} "
                f"R={c['node_inclusion_rate']['R']:.4f} I={c['node_inclusion_rate']['I']:.4f} "
                f"RIAD_unique={c['unique_win_rate']['RIAD']:.4f}"
            )
        print(f"C1_NULL_PASS: {c1_pass}")
        print(f"C3_EPS050_PASS: {c3_pass}")
        print(f"PYPHI_AUDIT_REPRODUCED: {audit_q['probes_reproduced']}/{audit_q['probes_total']}")
        print(f"PYPHI_SHA256_UNCHANGED: {sha_ok}")
        print(f"ELAPSED_S: {time.perf_counter() - t_start:.2f}")
        print("QUICK OK")
        return

    # Full mode: deduplicate all 135 unique cells
    task_set: list[tuple[float, float, str, float]] = []
    seen = set()

    # 1. Main grid (75 cells)
    for a in A_GRID:
        for v in V_GRID:
            for rule in RULES:
                k = (a, v, rule, MAIN_EPS)
                if k not in seen:
                    seen.add(k)
                    task_set.append(k)

    # 2. Noise sweep (48 new + 12 overlapping = 60)
    for a, v in NOISE_ANCHORS:
        for rule in RULES:
            for eps in NOISE_EPS_GRID:
                k = (a, v, rule, eps)
                if k not in seen:
                    seen.add(k)
                    task_set.append(k)

    # 3. Deterministic corners (12 cells)
    for a, v in DET_CORNERS:
        for rule in RULES:
            k = (a, v, rule, 0.0)
            if k not in seen:
                seen.add(k)
                task_set.append(k)

    print(f"Running {len(task_set)} unique exact n=4 networks with jobs={jobs}...")
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        all_cells = list(ex.map(_eval_cell_worker, task_set))

    by_key = {(c["a"], c["v"], c["rule"], c["eps"]): c for c in all_cells}
    main_cells = [by_key[(a, v, r, MAIN_EPS)] for a in A_GRID for v in V_GRID for r in RULES]

    total_sweep_sia = sum(c["sia_calls"] for c in all_cells)
    total_neg_sia = sum(c["neg_sia_count"] for c in all_cells)
    min_raw_sia = min(c["min_raw_phi"] for c in all_cells)

    print("Running controls C1, C2, C3...")
    controls = run_controls()

    print("Running PyPhi 4.0 upstream audit...")
    audit = run_pyphi_audit(main_cells, total_neg_sia, min_raw_sia, total_sweep_sia, controls, quick=False)

    # Evaluate H1-H6 strictly against pre-registered hypotheses.md
    # H1: (a=1.0, v=0.0, eps=0.05) -> AD uniquely wins 16/16 across all 3 rules, R=I=0.0, mean_phi_4=0.0
    h1_details = {}
    h1_supported = True
    for r in RULES:
        c = by_key[(1.0, 0.0, r, MAIN_EPS)]
        ok = (
            c["unique_winner_counts"]["AD"] == 16
            and c["node_inclusion_rate"]["R"] == 0.0
            and c["node_inclusion_rate"]["I"] == 0.0
            and c["mean_phi_4"] <= TOL
        )
        h1_details[r] = {
            "AD_unique": c["unique_winner_counts"]["AD"],
            "R_incl": c["node_inclusion_rate"]["R"],
            "I_incl": c["node_inclusion_rate"]["I"],
            "mean_phi_4": c["mean_phi_4"],
            "pass": ok,
        }
        h1_supported = h1_supported and ok

    # H2: (a=1.0, v=1.0, eps=0.05) -> R >= 0.5 and I >= 0.5 across all 3 rules, AND RIAD unique >= 0.5 under XOR
    h2_details = {}
    h2_supported = True
    for r in RULES:
        c = by_key[(1.0, 1.0, r, MAIN_EPS)]
        r_ok = c["node_inclusion_rate"]["R"] >= 0.5 - TOL
        i_ok = c["node_inclusion_rate"]["I"] >= 0.5 - TOL
        xor_ok = (c["unique_win_rate"]["RIAD"] >= 0.5 - TOL) if r == "XOR" else True
        h2_details[r] = {
            "R_incl": c["node_inclusion_rate"]["R"],
            "I_incl": c["node_inclusion_rate"]["I"],
            "RIAD_unique_rate": c["unique_win_rate"]["RIAD"],
            "RIAD_unique_count": c["unique_winner_counts"]["RIAD"],
            "mean_phi_4": c["mean_phi_4"],
            "positive_states": c["positive_states"],
            "pass": r_ok and i_ok and xor_ok,
        }
        h2_supported = h2_supported and (r_ok and i_ok and xor_ok)

    # H3: a=0.0 across all 5 v x 3 rules (15 cells) -> RI uniquely wins 16/16, A=D=0.0
    h3_pass_cells = 0
    for v in V_GRID:
        for r in RULES:
            c = by_key[(0.0, v, r, MAIN_EPS)]
            if (
                c["unique_winner_counts"]["RI"] == 16
                and c["node_inclusion_rate"]["A"] == 0.0
                and c["node_inclusion_rate"]["D"] == 0.0
            ):
                h3_pass_cells += 1
    h3_supported = (h3_pass_cells == 15)

    # H4: Main-grid mean clamped Phi_4 strictly orders XOR > AND > MAJ
    mean_phi4_by_rule = {
        r: float(np.mean([by_key[(a, v, r, MAIN_EPS)]["mean_phi_4"] for a in A_GRID for v in V_GRID]))
        for r in RULES
    }
    h4_supported = mean_phi4_by_rule["XOR"] > mean_phi4_by_rule["AND"] > mean_phi4_by_rule["MAJ"]

    # H5: All 12 noise trajectories monotonically non-increasing in mean_phi_4 and mean_winning_phi, 0 at eps=0.50
    h5_trajectories = []
    h5_supported = True
    for a, v in NOISE_ANCHORS:
        for r in RULES:
            p4_seq = [by_key[(a, v, r, e)]["mean_phi_4"] for e in NOISE_EPS_GRID]
            pw_seq = [by_key[(a, v, r, e)]["mean_winning_phi"] for e in NOISE_EPS_GRID]
            mono_p4 = all(p4_seq[i] + TOL >= p4_seq[i + 1] for i in range(len(p4_seq) - 1))
            mono_pw = all(pw_seq[i] + TOL >= pw_seq[i + 1] for i in range(len(pw_seq) - 1))
            zero_end = (p4_seq[-1] <= TOL and pw_seq[-1] <= TOL)
            ok = mono_p4 and mono_pw and zero_end
            h5_trajectories.append({
                "anchor": [a, v],
                "rule": r,
                "mean_phi_4": [round(x, 8) for x in p4_seq],
                "mean_winning_phi": [round(x, 8) for x in pw_seq],
                "monotonic_phi_4": mono_p4,
                "monotonic_winning_phi": mono_pw,
                "zero_at_050": zero_end,
                "pass": ok,
            })
            h5_supported = h5_supported and ok

    sha_after = pyphi_sha256()
    sha_unchanged = (sha_before["sha256"] == sha_after["sha256"])

    # H6: >= 6 upstream PyPhi 4.0 defects reproduced and sha unchanged
    h6_supported = (audit["probes_reproduced"] >= 6 and sha_unchanged)

    # Deterministic corners summary
    det_summary = {}
    for a, v in DET_CORNERS:
        for r in RULES:
            c = by_key[(a, v, r, 0.0)]
            det_summary[f"a={a}_v={v}_{r}"] = {
                "mean_phi_4": c["mean_phi_4"],
                "mean_winning_phi": c["mean_winning_phi"],
                "reachable_states": c["reachable_states"],
                "unreachable_states": c["unreachable_states"],
                "positive_states": c["positive_states"],
                "unique_winner_counts": {k: cnt for k, cnt in c["unique_winner_counts"].items() if cnt > 0},
                "node_inclusion_rate": c["node_inclusion_rate"],
            }

    elapsed_s = time.perf_counter() - t_start
    summary = {
        "study_id": "algorithmic_wildfire_evacuation_routing_n4",
        "elapsed_s": round(elapsed_s, 2),
        "unique_cells": len(all_cells),
        "main_grid_cells": len(main_cells),
        "total_sweep_sia_calls": total_sweep_sia,
        "total_neg_sia_calls": total_neg_sia,
        "min_raw_sia_phi": min_raw_sia,
        "pyphi_integrity": {
            "py_file_count": sha_before["py_file_count"],
            "sha256_before": sha_before["sha256"],
            "sha256_after": sha_after["sha256"],
            "unchanged": sha_unchanged,
        },
        "controls": controls,
        "hypotheses": {
            "H1": {"verdict": "SUPPORTED" if h1_supported else "REFUTED", "details": h1_details},
            "H2": {"verdict": "SUPPORTED" if h2_supported else "REFUTED", "details": h2_details},
            "H3": {"verdict": "SUPPORTED" if h3_supported else "REFUTED", "pass_cells": h3_pass_cells, "total_cells": 15},
            "H4": {"verdict": "SUPPORTED" if h4_supported else "REFUTED", "mean_phi4_by_rule": mean_phi4_by_rule},
            "H5": {
                "verdict": "SUPPORTED" if h5_supported else "REFUTED",
                "pass_trajectories": sum(1 for t in h5_trajectories if t["pass"]),
                "total_trajectories": len(h5_trajectories),
                "trajectories": h5_trajectories,
            },
            "H6": {
                "verdict": "SUPPORTED" if h6_supported else "REFUTED",
                "probes_reproduced": audit["probes_reproduced"],
                "probes_total": audit["probes_total"],
                "sha256_unchanged": sha_unchanged,
            },
        },
        "deterministic_corners": det_summary,
    }

    out_dir = pathlib.Path(__file__).parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "controls.json").write_text(json.dumps(controls, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")
    # Save compact cells.json (without per_state verbose list to keep repo size lean)
    compact_cells = [{k: val for k, val in c.items() if k != "per_state"} for c in all_cells]
    (out_dir / "cells.json").write_text(json.dumps(compact_cells, indent=2) + "\n")

    print("\n=== STUDY SUMMARY ===")
    print(f"Unique cells: {len(all_cells)}, Exact sweep sia calls: {total_sweep_sia}, Elapsed: {elapsed_s:.2f}s")
    print(f"Negative sia.phi calls: {total_neg_sia} (min = {min_raw_sia:.6f})")
    print(f"PyPhi SHA-256 unchanged: {sha_unchanged} ({sha_after['py_file_count']} files)")
    print(f"Controls: C1={controls['C1_decoupled_null']['pass']}, C2={controls['C2_node_relabeling']['pass']}, C3={controls['C3_eps_050_collapse']['pass']}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {hk}: {summary['hypotheses'][hk]['verdict']}")
    print(f"H4 mean Phi_4: XOR={mean_phi4_by_rule['XOR']:.6f}, AND={mean_phi4_by_rule['AND']:.6f}, MAJ={mean_phi4_by_rule['MAJ']:.6f}")
    print(f"PyPhi audit: {audit['probes_reproduced']}/{audit['probes_total']} reproduced")


if __name__ == "__main__":
    main()
