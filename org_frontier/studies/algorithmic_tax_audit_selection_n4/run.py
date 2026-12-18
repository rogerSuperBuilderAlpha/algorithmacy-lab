#!/usr/bin/env python3
"""Exact IIT-4.0 study: Algorithmic Tax Audit Selection & Compliance Triad (n = 4).

Nodes (n = 4):
  0: T - Taxpayer
  1: E - Revenue Auditor
  2: A - Risk-Scoring Selection Engine
  3: O - Independent Appeals Officer

Parameters:
  a in {0.0, 0.25, 0.5, 0.75, 1.0}  (automated selection weight)
  r in {0.0, 0.25, 0.5, 0.75, 1.0}  (appeals override weight)
  rule in {AND, XOR, MAJ}
  eps = 0.05 (main grid, 75 cells), plus noise sweep eps in {0.01, 0.05, 0.15, 0.30, 0.50}
  and deterministic corners eps = 0.0 on 4 institutional anchors (135 unique cells total).
"""

import argparse
import hashlib
import itertools
import json
import os
import pickle
import site
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ["PYPHI_WELCOME_OFF"] = "true"

import numpy as np
import pyphi
pyphi.config.PROGRESS_BARS = False
from pyphi import Network, Subsystem, convert
from pyphi.exceptions import StateUnreachableError
from pyphi.new_big_phi import maximal_complex, sia
from pyphi.partition import _cut_matrices
from pyphi.tpm import ExplicitTPM

NODE_LABELS = ("T", "E", "A", "O")
ALL_STATES = list(itertools.product((0, 1), repeat=4))
MULTI_SUBSYSTEMS = [
    sub
    for k in (2, 3, 4)
    for sub in itertools.combinations(range(4), k)
]  # 11 multi-node subsystems
MAIN_A = (0.0, 0.25, 0.5, 0.75, 1.0)
MAIN_R = (0.0, 0.25, 0.5, 0.75, 1.0)
RULES = ("AND", "XOR", "MAJ")
ANCHORS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
NOISE_GRID = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
TOL = 1e-9


def hash_pyphi_tree():
    """Return (file_count, combined_sha256) across all site-packages/pyphi/**/*.py."""
    pyphi_root = Path(pyphi.__file__).resolve().parent
    py_files = sorted(pyphi_root.rglob("*.py"))
    lines = []
    for p in py_files:
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        rel = p.relative_to(pyphi_root).as_posix()
        lines.append(f"{h}  {rel}\n")
    combined = hashlib.sha256("".join(lines).encode("utf-8")).hexdigest()
    # Also compute xargs sha256sum | sha256sum compatible hash for cross-check
    abs_lines = []
    for p in sorted(pyphi_root.rglob("*.py"), key=lambda x: str(x)):
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        abs_lines.append(f"{h}  {p}\n")
    abs_combined = hashlib.sha256("".join(abs_lines).encode("utf-8")).hexdigest()
    return len(py_files), combined, abs_combined


def g2(rule: str, u: int, v: int) -> float:
    if rule == "AND":
        return 1.0 if (u and v) else 0.0
    if rule == "XOR":
        return float(u ^ v)
    if rule == "MAJ":
        return 0.5 * (u + v)
    raise ValueError(f"Unknown rule: {rule}")


def g3(rule: str, u: int, v: int, w: int) -> float:
    if rule == "AND":
        return 1.0 if (u and v and w) else 0.0
    if rule == "XOR":
        return float(u ^ v ^ w)
    if rule == "MAJ":
        return 1.0 if (u + v + w) >= 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def infer_exact_cm(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Exact connectivity matrix from 2D LOLI state-by-node TPM."""
    n = tpm.shape[1]
    cm = np.zeros((n, n), dtype=int)
    for src in range(n):
        bit = 1 << src
        for idx in range(1 << n):
            if idx & bit:
                continue
            diff = np.abs(tpm[idx] - tpm[idx | bit])
            for dst in range(n):
                if diff[dst] > tol:
                    cm[src, dst] = 1
    return cm


def build_tpm_and_cm(a: float, r: float, rule: str, eps: float):
    """Build 16x4 LOLI state-by-node TPM and exact 4x4 CM."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        T = (idx >> 0) & 1
        E = (idx >> 1) & 1
        A = (idx >> 2) & 1
        O = (idx >> 3) & 1

        p_T = (
            (1.0 - a) * (1.0 - r) * g2(rule, T, E)
            + (1.0 - a) * r * g3(rule, T, E, O)
            + a * r * g2(rule, T, O)
            + a * (1.0 - r) * 0.5
        )
        p_E = (
            (1.0 - a) * (1.0 - r) * g2(rule, E, T)
            + a * (1.0 - r) * g2(rule, E, A)
            + (1.0 - a) * r * g3(rule, E, T, O)
            + a * r * g3(rule, E, A, O)
        )
        p_A = (
            (1.0 - a) * 0.5
            + a * (1.0 - r) * g2(rule, A, E)
            + a * r * g3(rule, A, E, T)
        )
        p_O = (
            (1.0 - r) * 0.5
            + r * (1.0 - a) * g3(rule, O, T, E)
            + r * a * g3(rule, O, T, A)
        )
        raw = np.array([p_T, p_E, p_A, p_O], dtype=float)
        tpm[idx] = (1.0 - 2.0 * eps) * raw + eps

    cm = infer_exact_cm(tpm)
    return tpm, cm


def sub_name(nodes) -> str:
    return "".join(NODE_LABELS[i] for i in nodes)


def evaluate_network(tpm: np.ndarray, cm: np.ndarray, labels=NODE_LABELS):
    """Run exact pyphi.new_big_phi.sia across all 11 multi-node subsystems x 16 states."""
    net = Network(tpm, cm=cm, node_labels=labels)
    phi4_vals = []
    max_phi_vals = []
    pos_states = 0
    unique_wins = {}
    tie_states = 0
    node_inc_counts = [0, 0, 0, 0]
    neg_count = 0
    unreachable_count = 0
    min_raw_phi = 0.0
    neg_example = None
    per_state = []

    for state in ALL_STATES:
        sub_clamped = {}
        sub_raw = {}
        for nodes in MULTI_SUBSYSTEMS:
            try:
                sub = Subsystem(net, state, nodes)
                res = sia(sub)
                raw_p = float(res.phi)
            except StateUnreachableError:
                unreachable_count += 1
                raw_p = 0.0
            sub_raw[nodes] = raw_p
            if raw_p < -TOL:
                neg_count += 1
                if raw_p < min_raw_phi:
                    min_raw_phi = raw_p
                    neg_example = {
                        "state": list(state),
                        "nodes": list(nodes),
                        "raw_phi": raw_p,
                    }
            sub_clamped[nodes] = max(0.0, raw_p)

        phi4 = sub_clamped[(0, 1, 2, 3)]
        phi4_vals.append(phi4)
        best_phi = max(sub_clamped.values())
        max_phi_vals.append(best_phi)

        if best_phi > TOL:
            pos_states += 1
            winners = [n for n, v in sub_clamped.items() if abs(v - best_phi) <= TOL]
            if len(winners) == 1:
                wname = sub_name(winners[0])
                unique_wins[wname] = unique_wins.get(wname, 0) + 1
            else:
                tie_states += 1
            # Node inclusion: node appears in winning complex (union over ties)
            in_any = set()
            for w in winners:
                in_any.update(w)
            for i in in_any:
                node_inc_counts[i] += 1
            per_state.append({
                "state": list(state),
                "max_phi": best_phi,
                "phi_4": phi4,
                "winners": [list(w) for w in winners],
                "raw_phi_4": sub_raw[(0, 1, 2, 3)],
            })
        else:
            per_state.append({
                "state": list(state),
                "max_phi": 0.0,
                "phi_4": 0.0,
                "winners": [],
                "raw_phi_4": sub_raw[(0, 1, 2, 3)],
            })

    node_inc_pct = {
        NODE_LABELS[i]: (100.0 * node_inc_counts[i] / pos_states if pos_states > 0 else 0.0)
        for i in range(4)
    }
    unique_win_pct = {
        k: (100.0 * v / pos_states if pos_states > 0 else 0.0)
        for k, v in sorted(unique_wins.items())
    }
    return {
        "mean_phi_4": float(np.mean(phi4_vals)),
        "mean_max_phi": float(np.mean(max_phi_vals)),
        "max_phi_overall": float(np.max(max_phi_vals)),
        "positive_states": pos_states,
        "tie_states": tie_states,
        "unique_wins": unique_wins,
        "unique_win_pct": unique_win_pct,
        "node_inclusion_counts": {NODE_LABELS[i]: node_inc_counts[i] for i in range(4)},
        "node_inclusion_pct": node_inc_pct,
        "negative_sia_count": neg_count,
        "unreachable_sia_count": unreachable_count,
        "min_raw_phi": float(min_raw_phi),
        "neg_example": neg_example,
        "cm_edges": int(cm.sum()),
        "per_state": per_state,
    }


def eval_cell_worker(task):
    a, r, rule, eps = task
    tpm, cm = build_tpm_and_cm(a, r, rule, eps)
    res = evaluate_network(tpm, cm)
    res.pop("per_state")
    return {
        "a": a,
        "r": r,
        "rule": rule,
        "eps": eps,
        **res,
    }


def reverse_tpm_and_cm(tpm: np.ndarray, cm: np.ndarray):
    """Reverse node order (0,1,2,3) -> (3,2,1,0) preserving exact dynamics."""
    perm = (3, 2, 1, 0)
    rev_tpm = np.zeros_like(tpm)
    for new_idx in range(16):
        # new state s' has bit k = s'[k] corresponding to old node perm[k]
        old_idx = 0
        for new_k, old_k in enumerate(perm):
            bit = (new_idx >> new_k) & 1
            old_idx |= bit << old_k
        for new_k, old_k in enumerate(perm):
            rev_tpm[new_idx, new_k] = tpm[old_idx, old_k]
    rev_cm = cm[np.ix_(perm, perm)]
    return rev_tpm, rev_cm


def run_control_c1():
    tpm = np.full((16, 4), 0.5, dtype=float)
    cm = np.zeros((4, 4), dtype=int)
    res = evaluate_network(tpm, cm)
    passed = (res["max_phi_overall"] == 0.0) and (res["positive_states"] == 0)
    return {
        "passed": passed,
        "sia_calls": 176,
        "max_clamped_phi": res["max_phi_overall"],
        "positive_states": res["positive_states"],
    }


def run_control_c2(cases):
    """Node-relabeling invariance (T,E,A,O) -> (O,A,E,T)."""
    perm = (3, 2, 1, 0)
    total_states = 0
    clamped_phi_matches = 0
    winner_set_matches = 0
    max_clamped_diff = 0.0
    raw_asym_count = 0
    max_raw_diff = 0.0
    clamped_mismatches = []

    for a, r, rule, eps in cases:
        tpm, cm = build_tpm_and_cm(a, r, rule, eps)
        rev_tpm, rev_cm = reverse_tpm_and_cm(tpm, cm)
        net1 = Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net2 = Network(rev_tpm, cm=rev_cm, node_labels=tuple(reversed(NODE_LABELS)))

        for s in ALL_STATES:
            total_states += 1
            s_rev = tuple(s[i] for i in perm)
            # Compare all 11 subsystems
            sub1_c, sub2_c = {}, {}
            for nodes in MULTI_SUBSYSTEMS:
                r1 = float(sia(Subsystem(net1, s, nodes)).phi)
                mapped_nodes = tuple(sorted(3 - i for i in nodes))
                r2 = float(sia(Subsystem(net2, s_rev, mapped_nodes)).phi)
                raw_diff = abs(r1 - r2)
                if raw_diff > TOL:
                    raw_asym_count += 1
                    if raw_diff > max_raw_diff:
                        max_raw_diff = raw_diff
                sub1_c[nodes] = max(0.0, r1)
                sub2_c[nodes] = max(0.0, r2)

            b1 = max(sub1_c.values())
            b2 = max(sub2_c.values())
            diff = abs(b1 - b2)
            if diff > max_clamped_diff:
                max_clamped_diff = diff
            w1 = sorted(n for n, v in sub1_c.items() if b1 > TOL and abs(v - b1) <= TOL)
            w2 = sorted(n for n, v in sub2_c.items() if b2 > TOL and abs(v - b2) <= TOL)
            if diff <= TOL:
                clamped_phi_matches += 1
            if w1 == w2:
                winner_set_matches += 1
            else:
                clamped_mismatches.append({
                    "case": [a, r, rule, eps],
                    "state": list(s),
                    "b1": b1,
                    "b2": b2,
                    "w1": [list(x) for x in w1],
                    "w2": [list(x) for x in w2],
                })

    passed = (clamped_phi_matches == total_states) and (winner_set_matches == total_states)
    return {
        "passed": passed,
        "total_states": total_states,
        "clamped_phi_matches": clamped_phi_matches,
        "winner_set_matches": winner_set_matches,
        "max_clamped_diff": float(max_clamped_diff),
        "raw_asym_count": raw_asym_count,
        "max_raw_diff": float(max_raw_diff),
        "clamped_mismatches": clamped_mismatches[:10],
    }


def run_pyphi_audit(all_cells, c2_cases, full: bool = True):
    """Run targeted PyPhi 4.0 upstream audit probes and return structured dict."""
    audit = {}

    # 1. Negative raw sia.phi across sweep
    total_neg = sum(c["negative_sia_count"] for c in all_cells)
    min_raw = min((c["min_raw_phi"] for c in all_cells), default=0.0)
    worst_cell = min(all_cells, key=lambda c: c["min_raw_phi"])
    audit["PYPHI_TAX_01_negative_sia_phi"] = {
        "reproduced": total_neg > 0,
        "location": "pyphi/new_big_phi/__init__.py:297-413",
        "total_negative_calls": total_neg,
        "total_sweep_calls": len(all_cells) * 176,
        "min_raw_phi": float(min_raw),
        "worst_cell": {
            "a": worst_cell["a"],
            "r": worst_cell["r"],
            "rule": worst_cell["rule"],
            "eps": worst_cell["eps"],
            "example": worst_cell["neg_example"],
        },
    }

    # 2. sbn2sbs -> sbs2sbn round-trip drift mutating ExplicitTPM.infer_cm()
    main_cells = [c for c in all_cells if abs(c["eps"] - 0.05) < 1e-12]
    mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    sample_rt = None
    probe_list = main_cells if full else main_cells[:12]
    for c in probe_list:
        tpm, cm_true = build_tpm_and_cm(c["a"], c["r"], c["rule"], c["eps"])
        rt = convert.to_2dimensional(convert.sbs2sbn(convert.sbn2sbs(tpm)))
        drift = float(np.max(np.abs(rt - tpm)))
        if drift > max_rt_drift:
            max_rt_drift = drift
        cm_orig = ExplicitTPM(tpm).infer_cm()
        cm_rt = ExplicitTPM(rt).infer_cm()
        false_edges = int(np.sum((cm_rt == 1) & (cm_orig == 0)))
        if false_edges > 0:
            mutated_nets += 1
            total_false_edges += false_edges
            if sample_rt is None:
                sample_rt = {
                    "a": c["a"],
                    "r": c["r"],
                    "rule": c["rule"],
                    "drift": drift,
                    "orig_edges": int(cm_orig.sum()),
                    "rt_edges": int(cm_rt.sum()),
                    "false_edges": false_edges,
                }
    audit["PYPHI_TAX_02_sbn2sbs_roundtrip_infer_cm"] = {
        "reproduced": mutated_nets > 0,
        "location": "pyphi/convert.py:218-391; pyphi/tpm.py:478-488",
        "networks_tested": len(probe_list),
        "networks_mutated": mutated_nets,
        "total_false_edges": total_false_edges,
        "max_float_drift": max_rt_drift,
        "sample": sample_rt,
    }

    # 3. cm=None slowdown and raw/clamped drift
    tpm_a, cm_a = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    t0 = time.perf_counter()
    net_cm = Network(tpm_a, cm=cm_a, node_labels=NODE_LABELS)
    phis_cm = [float(sia(Subsystem(net_cm, s, (0, 1, 2, 3))).phi) for s in ALL_STATES]
    t_cm = time.perf_counter() - t0

    t0 = time.perf_counter()
    net_none = Network(tpm_a, cm=None, node_labels=NODE_LABELS)
    phis_none = [float(sia(Subsystem(net_none, s, (0, 1, 2, 3))).phi) for s in ALL_STATES]
    t_none = time.perf_counter() - t0
    max_phi_drift = float(np.max(np.abs(np.array(phis_cm) - np.array(phis_none))))
    audit["PYPHI_TAX_03_cm_none_slowdown_and_drift"] = {
        "reproduced": (t_none / max(t_cm, 1e-9)) > 2.0,
        "location": "pyphi/network.py:58-75; pyphi/tpm.py:478-488",
        "anchor": {"a": 1.0, "r": 0.0, "rule": "XOR", "eps": 0.05},
        "time_explicit_cm_s": round(t_cm, 4),
        "time_cm_none_s": round(t_none, 4),
        "slowdown_factor": round(t_none / max(t_cm, 1e-9), 2),
        "max_raw_phi_drift": max_phi_drift,
    }

    # 4. 1e-9 ghost edge slowdown via infer_cm
    if full:
        tpm_ghost = tpm_a.copy()
        tpm_ghost[1, 0] += 1e-9  # tiny 1e-9 perturbation on uncoupled node T
        cm_ghost = ExplicitTPM(tpm_ghost).infer_cm()
        t0 = time.perf_counter()
        net_ghost = Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
        _ = [float(sia(Subsystem(net_ghost, s, (0, 1, 2, 3))).phi) for s in ALL_STATES]
        t_ghost = time.perf_counter() - t0
        audit["PYPHI_TAX_04_ghost_edge_1e9_slowdown"] = {
            "reproduced": (t_ghost / max(t_cm, 1e-9)) > 2.0 and int(cm_ghost.sum()) > int(cm_a.sum()),
            "location": "pyphi/tpm.py:478-488",
            "true_edges": int(cm_a.sum()),
            "inferred_ghost_edges": int(cm_ghost.sum()),
            "time_explicit_cm_s": round(t_cm, 4),
            "time_ghost_cm_s": round(t_ghost, 4),
            "slowdown_factor": round(t_ghost / max(t_cm, 1e-9), 2),
        }

    # 5. NullPhiStructure missing .node_indices
    tpm_zero = np.full((16, 4), 0.5, dtype=float)
    net_zero = Network(tpm_zero, cm=np.zeros((4, 4), dtype=int), node_labels=NODE_LABELS)
    missing_count = 0
    for s in ALL_STATES:
        ps = maximal_complex(net_zero, s)
        if not hasattr(ps, "node_indices"):
            missing_count += 1
    audit["PYPHI_TAX_05_null_phi_structure_missing_node_indices"] = {
        "reproduced": missing_count == 16,
        "location": "pyphi/new_big_phi/__init__.py:519-526",
        "zero_phi_states_tested": 16,
        "missing_node_indices_count": missing_count,
        "type_returned": type(ps).__name__,
    }

    # 6. maximal_complex() 1-node singletons & relabeling flips
    if full:
        perm = (3, 2, 1, 0)
        singleton_count = 0
        flip_count = 0
        mc_states = 0
        for a, r, rule, eps in c2_cases:
            tpm, cm = build_tpm_and_cm(a, r, rule, eps)
            rev_tpm, rev_cm = reverse_tpm_and_cm(tpm, cm)
            net1 = Network(tpm, cm=cm, node_labels=NODE_LABELS)
            net2 = Network(rev_tpm, cm=rev_cm, node_labels=tuple(reversed(NODE_LABELS)))
            for s in ALL_STATES:
                mc_states += 1
                s_rev = tuple(s[i] for i in perm)
                mc1 = maximal_complex(net1, s)
                mc2 = maximal_complex(net2, s_rev)
                idx1 = tuple(sorted(mc1.node_indices)) if hasattr(mc1, "node_indices") else ()
                idx2_mapped = tuple(sorted(3 - i for i in mc2.node_indices)) if hasattr(mc2, "node_indices") else ()
                if len(idx1) == 1:
                    singleton_count += 1
                if idx1 != idx2_mapped:
                    flip_count += 1
        audit["PYPHI_TAX_06_maximal_complex_singletons_and_flips"] = {
            "reproduced": (singleton_count > 0) or (flip_count > 0),
            "location": "pyphi/new_big_phi/__init__.py:578-582",
            "states_tested": mc_states,
            "one_node_singletons": singleton_count,
            "relabeling_winner_flips": flip_count,
        }

    # 7. ExplicitTPM.conditionally_independent() ValueError on 2D state-by-node TPM
    ci_error = None
    try:
        ExplicitTPM(tpm_a).conditionally_independent()
    except Exception as e:
        ci_error = f"{type(e).__name__}: {e}"
    audit["PYPHI_TAX_07_conditionally_independent_value_error"] = {
        "reproduced": ci_error is not None and ci_error.startswith("ValueError"),
        "location": "pyphi/tpm.py:329-347",
        "error": ci_error,
    }

    # 8. StateUnreachableError pickle message doubling
    err = StateUnreachableError((0, 0, 0, 0))
    orig_msg = str(err)
    rt_err = pickle.loads(pickle.dumps(err))
    rt_msg = str(rt_err)
    audit["PYPHI_TAX_08_state_unreachable_pickle_doubling"] = {
        "reproduced": (rt_msg != orig_msg) and (orig_msg in rt_msg),
        "location": "pyphi/exceptions.py:13-19",
        "original_message": orig_msg,
        "unpickled_message": rt_msg,
    }

    # 9. _cut_matrices(4, symmetric=True) yielding asymmetric matrices
    mats = list(_cut_matrices(4, symmetric=True))
    asym = sum(1 for m in mats if not np.array_equal(m, m.T))
    audit["PYPHI_TAX_09_cut_matrices_symmetric_asymmetry"] = {
        "reproduced": asym > 0,
        "location": "pyphi/partition.py:721-745",
        "total_matrices": len(mats),
        "asymmetric_matrices": asym,
    }

    return audit


def score_hypotheses(cells_by_key, audit, sha_match):
    """Score H1-H6 strictly against pre-registered hypotheses.md criteria."""
    # H1: (a=1.0, r=0.0, eps=0.05) -> {E, A} unique win >= 80%, T=O=0%, mean_phi_4 == 0
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        c = cells_by_key[(1.0, 0.0, rule, 0.05)]
        ea_pct = c["unique_win_pct"].get("EA", 0.0)
        t_inc = c["node_inclusion_pct"]["T"]
        o_inc = c["node_inclusion_pct"]["O"]
        p4 = c["mean_phi_4"]
        ok = (ea_pct >= 80.0) and (t_inc == 0.0) and (o_inc == 0.0) and (p4 <= TOL)
        h1_ok = h1_ok and ok
        h1_details[rule] = {
            "EA_unique_pct": round(ea_pct, 2),
            "T_inc_pct": round(t_inc, 2),
            "O_inc_pct": round(o_inc, 2),
            "mean_phi_4": round(p4, 6),
            "ok": ok,
        }

    # H2: (a=1.0, r=1.0, eps=0.05) -> T >= 50% all 3 rules AND XOR unique 4-node >= 80% (> AND, MAJ)
    h2_details = {}
    for rule in RULES:
        c = cells_by_key[(1.0, 1.0, rule, 0.05)]
        h2_details[rule] = {
            "T_inc_pct": round(c["node_inclusion_pct"]["T"], 2),
            "TEAO_unique_pct": round(c["unique_win_pct"].get("TEAO", 0.0), 2),
            "mean_phi_4": round(c["mean_phi_4"], 6),
            "mean_max_phi": round(c["mean_max_phi"], 6),
            "unique_win_pct": {k: round(v, 2) for k, v in c["unique_win_pct"].items()},
        }
    h2_ok = (
        all(h2_details[r]["T_inc_pct"] >= 50.0 for r in RULES)
        and h2_details["XOR"]["TEAO_unique_pct"] >= 80.0
        and h2_details["XOR"]["TEAO_unique_pct"] > h2_details["AND"]["TEAO_unique_pct"]
        and h2_details["XOR"]["TEAO_unique_pct"] > h2_details["MAJ"]["TEAO_unique_pct"]
    )

    # H3: (0.0, 0.0, 0.05) -> TE unique 100% (A=O=0%) AND (0.0, 1.0, 0.05) -> TEO unique >= 80% (A=0%)
    h3_details = {"corner_00": {}, "corner_01": {}}
    h3_ok = True
    for rule in RULES:
        c00 = cells_by_key[(0.0, 0.0, rule, 0.05)]
        te_pct = c00["unique_win_pct"].get("TE", 0.0)
        ok00 = (
            abs(te_pct - 100.0) < 1e-6
            and c00["node_inclusion_pct"]["A"] == 0.0
            and c00["node_inclusion_pct"]["O"] == 0.0
        )
        h3_details["corner_00"][rule] = {
            "TE_unique_pct": round(te_pct, 2),
            "A_inc_pct": round(c00["node_inclusion_pct"]["A"], 2),
            "O_inc_pct": round(c00["node_inclusion_pct"]["O"], 2),
            "ok": ok00,
        }
        c01 = cells_by_key[(0.0, 1.0, rule, 0.05)]
        teo_pct = c01["unique_win_pct"].get("TEO", 0.0)
        ok01 = (teo_pct >= 80.0) and (c01["node_inclusion_pct"]["A"] == 0.0)
        h3_details["corner_01"][rule] = {
            "TEO_unique_pct": round(teo_pct, 2),
            "A_inc_pct": round(c01["node_inclusion_pct"]["A"], 2),
            "unique_win_pct": {k: round(v, 2) for k, v in c01["unique_win_pct"].items()},
            "ok": ok01,
        }
        h3_ok = h3_ok and ok00 and ok01

    # H4: Main grid mean_phi_4 strictly XOR > AND > MAJ AND along r=0.0, T inclusion non-increasing in a
    rule_means = {}
    for rule in RULES:
        vals = [cells_by_key[(a, r, rule, 0.05)]["mean_phi_4"] for a in MAIN_A for r in MAIN_R]
        rule_means[rule] = float(np.mean(vals))
    order_ok = rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"]
    mono_r0 = {}
    mono_ok = True
    for rule in RULES:
        seq = [round(cells_by_key[(a, 0.0, rule, 0.05)]["node_inclusion_pct"]["T"], 2) for a in MAIN_A]
        is_mono = all(seq[i] >= seq[i + 1] - 1e-6 for i in range(len(seq) - 1))
        mono_r0[rule] = {"T_seq_r0": seq, "monotonic_non_increasing": is_mono}
        mono_ok = mono_ok and is_mono
    h4_ok = order_ok and mono_ok
    h4_details = {
        "main_grid_mean_phi_4": {k: round(v, 6) for k, v in rule_means.items()},
        "strict_order_XOR_gt_AND_gt_MAJ": order_ok,
        "r0_taxpayer_expulsion": mono_r0,
    }

    # H5: All 12 anchor noise curves monotonically non-increasing over eps in NOISE_GRID and == 0 at eps=0.50
    h5_curves = {}
    h5_ok = True
    for a, r in ANCHORS:
        for rule in RULES:
            seq = [cells_by_key[(a, r, rule, eps)]["mean_max_phi"] for eps in NOISE_GRID]
            is_mono = all(seq[i] >= seq[i + 1] - 1e-9 for i in range(len(seq) - 1))
            zero_end = seq[-1] == 0.0
            ok = is_mono and zero_end
            h5_ok = h5_ok and ok
            h5_curves[f"a={a}_r={r}_{rule}"] = {
                "mean_max_phi": [round(x, 6) for x in seq],
                "monotonic": is_mono,
                "zero_at_0.50": zero_end,
            }
    h5_details = {
        "curves_total": len(h5_curves),
        "curves_passed": sum(1 for v in h5_curves.values() if v["monotonic"] and v["zero_at_0.50"]),
        "curves": h5_curves,
    }

    # H6: >= 6 distinct PyPhi 4.0 defects reproduced with pyphi tree unmodified
    reproduced_count = sum(1 for v in audit.values() if v.get("reproduced"))
    h6_ok = sha_match and (reproduced_count >= 6)
    h6_details = {
        "pyphi_sha_unmodified": sha_match,
        "probes_total": len(audit),
        "probes_reproduced": reproduced_count,
    }

    return {
        "H1": {"supported": h1_ok, "details": h1_details},
        "H2": {"supported": h2_ok, "details": h2_details},
        "H3": {"supported": h3_ok, "details": h3_details},
        "H4": {"supported": h4_ok, "details": h4_details},
        "H5": {"supported": h5_ok, "details": h5_details},
        "H6": {"supported": h6_ok, "details": h6_details},
    }


def run_quick():
    t_start = time.perf_counter()
    n_files_pre, sha_pre, abs_sha_pre = hash_pyphi_tree()

    c1 = run_control_c1()
    # C3 spot check on (1.0, 1.0) across all 3 rules
    c3_max = 0.0
    for rule in RULES:
        tpm, cm = build_tpm_and_cm(1.0, 1.0, rule, 0.50)
        res = evaluate_network(tpm, cm)
        c3_max = max(c3_max, res["max_phi_overall"])
    c3_ok = c3_max == 0.0

    # 4 institutional anchors at eps=0.05 across all 3 rules (12 cells)
    anchor_cells = {}
    for a, r in ANCHORS:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(a, r, rule, 0.05)
            res = evaluate_network(tpm, cm)
            res.pop("per_state")
            anchor_cells[(a, r, rule)] = res

    # C2 spot check on (1.0, 1.0, XOR, 0.05)
    c2 = run_control_c2([(1.0, 1.0, "XOR", 0.05)])

    # Fast audit spot checks
    tpm_a, cm_a = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    rt = convert.to_2dimensional(convert.sbs2sbn(convert.sbn2sbs(tpm_a)))
    false_edges = int(np.sum((ExplicitTPM(rt).infer_cm() == 1) & (ExplicitTPM(tpm_a).infer_cm() == 0)))
    ps_null = maximal_complex(Network(np.full((16, 4), 0.5), cm=np.zeros((4, 4), dtype=int)), (0, 0, 0, 0))
    null_missing = not hasattr(ps_null, "node_indices")
    ci_valerr = False
    try:
        ExplicitTPM(tpm_a).conditionally_independent()
    except ValueError:
        ci_valerr = True
    err_orig = StateUnreachableError((0, 0, 0, 0))
    err_doubled = str(pickle.loads(pickle.dumps(err_orig))) != str(err_orig)
    mats = list(_cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))

    n_files_post, sha_post, _ = hash_pyphi_tree()
    sha_ok = (n_files_pre == n_files_post == 77) and (sha_pre == sha_post)
    elapsed = time.perf_counter() - t_start

    # CI pins the relative-path digest. The absolute-path digest embeds the
    # install prefix, so it differs on every machine and cannot be the check.
    print(f"PYPHI_INTEGRITY: files={n_files_post} unmodified={sha_ok} sha256={sha_pre[:16]}")
    print(f"C1_NULL: passed={c1['passed']} max_phi={c1['max_clamped_phi']:.6f}")
    print(f"C2_RELABEL_XOR11: passed={c2['passed']} matched={c2['clamped_phi_matches']}/{c2['total_states']} max_diff={c2['max_clamped_diff']:.6e}")
    print(f"C3_NOISE_COLLAPSE: passed={c3_ok} max_phi={c3_max:.6f}")
    for rule in RULES:
        c00 = anchor_cells[(0.0, 0.0, rule)]
        c10 = anchor_cells[(1.0, 0.0, rule)]
        c01 = anchor_cells[(0.0, 1.0, rule)]
        c11 = anchor_cells[(1.0, 1.0, rule)]
        print(
            f"ANCHOR_{rule}: "
            f"(0,0)_TE={c00['unique_win_pct'].get('TE', 0.0):.2f}% "
            f"(1,0)_EA={c10['unique_win_pct'].get('EA', 0.0):.2f}%_T={c10['node_inclusion_pct']['T']:.2f}% "
            f"(0,1)_TEO={c01['unique_win_pct'].get('TEO', 0.0):.2f}% "
            f"(1,1)_T={c11['node_inclusion_pct']['T']:.2f}%_TEAO={c11['unique_win_pct'].get('TEAO', 0.0):.2f}%_phi4={c11['mean_phi_4']:.6f}"
        )
    print(
        f"PYPHI_AUDIT_QUICK: rt_false_edges={false_edges} null_missing_node_indices={null_missing} "
        f"ci_value_error={ci_valerr} pickle_doubled={err_doubled} asym_cut_mats={asym_mats}/{len(mats)}"
    )
    print(f"QUICK_OK elapsed={elapsed:.2f}s")


def run_full(jobs: int):
    t_start = time.perf_counter()
    n_files_pre, sha_pre, abs_sha_pre = hash_pyphi_tree()
    study_dir = Path(__file__).resolve().parent
    results_dir = study_dir / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    # Build unique cell tasks: 75 main grid + noise sweep on 4 anchors + eps=0.0 corners = 135 unique cells
    task_set = set()
    for a in MAIN_A:
        for r in MAIN_R:
            for rule in RULES:
                task_set.add((a, r, rule, 0.05))
    for a, r in ANCHORS:
        for rule in RULES:
            for eps in NOISE_GRID:
                task_set.add((a, r, rule, eps))
    tasks = sorted(task_set)
    print(f"Planned unique cells: {len(tasks)} ({len(tasks) * 176} exact sia calls), jobs={jobs}")

    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            all_cells = list(ex.map(eval_cell_worker, tasks))
    else:
        all_cells = [eval_cell_worker(t) for t in tasks]

    cells_by_key = {(c["a"], c["r"], c["rule"], c["eps"]): c for c in all_cells}

    # Controls
    c1 = run_control_c1()
    c2_cases = [
        (1.0, 1.0, rule, 0.05) for rule in RULES
    ] + [
        (0.5, 0.5, rule, 0.05) for rule in RULES
    ]
    c2 = run_control_c2(c2_cases)
    c3_cells = [cells_by_key[(a, r, rule, 0.50)] for a, r in ANCHORS for rule in RULES]
    c3 = {
        "passed": all(c["max_phi_overall"] == 0.0 for c in c3_cells),
        "networks": len(c3_cells),
        "sia_calls": len(c3_cells) * 176,
        "max_clamped_phi": max(c["max_phi_overall"] for c in c3_cells),
    }

    # PyPhi 4.0 upstream audit
    audit = run_pyphi_audit(all_cells, c2_cases, full=True)

    n_files_post, sha_post, abs_sha_post = hash_pyphi_tree()
    sha_match = (n_files_pre == n_files_post == 77) and (sha_pre == sha_post)

    hypotheses = score_hypotheses(cells_by_key, audit, sha_match)
    elapsed = time.perf_counter() - t_start

    summary = {
        "study": "algorithmic_tax_audit_selection_n4",
        "elapsed_seconds": round(elapsed, 2),
        "unique_cells": len(all_cells),
        "sweep_sia_calls": len(all_cells) * 176,
        "pyphi_integrity": {
            "files_count": n_files_post,
            "pre_sha256_rel": sha_pre,
            "post_sha256_rel": sha_post,
            "pre_sha256_abs": abs_sha_pre,
            "post_sha256_abs": abs_sha_post,
            "unmodified": sha_match,
        },
        "controls": {"C1": c1, "C2": c2, "C3": c3},
        "hypotheses": hypotheses,
    }

    (results_dir / "cells.json").write_text(json.dumps(all_cells, indent=2))
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    (results_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2))

    print(f"DONE in {elapsed:.2f}s | cells={len(all_cells)} | sweep_sia={len(all_cells)*176}")
    print(f"PyPhi integrity: files={n_files_post} unmodified={sha_match} abs_sha={abs_sha_pre}")
    print(f"Controls: C1={c1['passed']} C2={c2['passed']} (raw_asym={c2['raw_asym_count']}, max_raw_diff={c2['max_raw_diff']:.6f}) C3={c3['passed']}")
    for h, info in hypotheses.items():
        print(f"  {h}: {'SUPPORTED' if info['supported'] else 'REFUTED'}")
    print("Audit probes reproduced:", sum(1 for v in audit.values() if v.get("reproduced")), "/", len(audit))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="Fast CI verification run (<45s)")
    ap.add_argument("--full", action="store_true", help="Full 135-cell sweep + controls + PyPhi audit")
    ap.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    args = ap.parse_args()
    jobs = max(1, min(args.jobs, 2))
    if args.quick:
        run_quick()
    else:
        run_full(jobs=jobs)


if __name__ == "__main__":
    main()
