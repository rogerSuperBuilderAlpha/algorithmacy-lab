"""Hierarchical Two-Tier Governance & Middle-Management Bypass (n = 5).

Exact IIT 4.0 (pyphi.new_big_phi.sia) study of a 5-node 3-layer organizational
hierarchy: (W1, W2, A, M, B) = two frontline workers, Algorithmic Coordinator A,
Middle Manager M, and Oversight Board B.

Sweeps middle-management bypass b in {0.0, 0.50, 1.0} x board escalation
coupling e in {0.0, 0.50, 1.0} x rule in {AND, XOR, MAJ} at eps = 0.05,
plus noise sweep eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50} on the 4 corners,
controls C1-C3, and a PyPhi 4.0 (b78d0e342) n = 5 upstream defect audit.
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
from pyphi import new_big_phi, partition
from pyphi.exceptions import ConditionallyDependentError, StateUnreachableError
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("W1", "W2", "A", "M", "B")
N_NODES = 5
RULES = ("AND", "XOR", "MAJ")
MAIN_B = (0.0, 0.5, 1.0)
MAIN_E = (0.0, 0.5, 1.0)
MAIN_EPS = 0.05
NOISE_EPS = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
CORNERS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
TOL = 1e-9

# All 26 multi-node subsets (|S| >= 2)
ALL_SUBSETS: tuple[tuple[int, ...], ...] = tuple(
    comb
    for k in range(2, N_NODES + 1)
    for comb in itertools.combinations(range(N_NODES), k)
)
# All 32 states in PyPhi little-endian state order (index = sum(s[i] * 2**i))
ALL_STATES: tuple[tuple[int, ...], ...] = tuple(
    tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(1 << N_NODES)
)


def pyphi_tree_sha256() -> tuple[int, str]:
    """Compute file count and combined SHA-256 across all site-packages/pyphi/**/*.py."""
    root = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(root)).encode("utf-8"))
        h.update(f.read_bytes())
    return len(files), h.hexdigest()


def agg(rule: str, xs: tuple[int, ...]) -> float:
    k = len(xs)
    s = sum(xs)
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
    b: float, e: float, rule: str, eps: float
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 2^5 x 5 state-by-node TPM (little-endian) and analytic CM."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    for idx, (w1, w2, a, m, bd) in enumerate(ALL_STATES):
        p_w1 = (1.0 - e) * agg(rule, (w2, a)) + e * agg(rule, (w2, a, bd))
        p_w2 = (1.0 - e) * agg(rule, (w1, a)) + e * agg(rule, (w1, a, bd))
        f_a_b0 = agg(rule, (w1, w2, m))
        f_a_b1 = (1.0 - e) * agg(rule, (w1, w2)) + e * agg(rule, (w1, w2, bd))
        p_a = (1.0 - b) * f_a_b0 + b * f_a_b1
        f_m_act = (1.0 - e) * float(a) + e * agg(rule, (a, bd))
        p_m = (1.0 - b) * f_m_act + b * float(m)
        p_b = (1.0 - b) * float(m) + b * float(a)

        raw = (p_w1, p_w2, p_a, p_m, p_b)
        for i, p in enumerate(raw):
            tpm[idx, i] = (1.0 - 2.0 * eps) * p + eps

    # Analytic CM derived from exact functional dependence (zero when eps == 0.5)
    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    if abs(eps - 0.5) > 1e-15:
        # W1 depends on W2, A, and B if e > 0
        cm[1, 0] = 1
        cm[2, 0] = 1
        if e > 0.0:
            cm[4, 0] = 1
        # W2 depends on W1, A, and B if e > 0
        cm[0, 1] = 1
        cm[2, 1] = 1
        if e > 0.0:
            cm[4, 1] = 1
        # A depends on W1, W2; M if b < 1; B if b > 0 and e > 0
        cm[0, 2] = 1
        cm[1, 2] = 1
        if b < 1.0:
            cm[3, 2] = 1
        if b > 0.0 and e > 0.0:
            cm[4, 2] = 1
        # M depends on A if b < 1; B if b < 1 and e > 0; M if b > 0
        if b < 1.0:
            cm[2, 3] = 1
            if e > 0.0:
                cm[4, 3] = 1
        if b > 0.0:
            cm[3, 3] = 1
        # B depends on M if b < 1; A if b > 0
        if b < 1.0:
            cm[3, 4] = 1
        if b > 0.0:
            cm[2, 4] = 1

    return tpm, cm


def empirical_cm_from_tpm(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Exact empirical functional dependence matrix from state-by-node TPM."""
    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    for src in range(N_NODES):
        bit = 1 << src
        for dst in range(N_NODES):
            dep = False
            for idx in range(1 << N_NODES):
                if (idx & bit) == 0:
                    if abs(tpm[idx, dst] - tpm[idx | bit, dst]) > tol:
                        dep = True
                        break
            cm[src, dst] = 1 if dep else 0
    return cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new index i corresponds to old index perm[i]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = [(new_idx >> i) & 1 for i in range(n)]
        old_state = [0] * n
        for new_i, old_i in enumerate(perm):
            old_state[old_i] = new_state[new_i]
        old_idx = sum(old_state[j] << j for j in range(n))
        for new_i, old_i in enumerate(perm):
            new_tpm[new_idx, new_i] = tpm[old_idx, old_i]
    new_cm = np.zeros_like(cm)
    for i_new, i_old in enumerate(perm):
        for j_new, j_old in enumerate(perm):
            new_cm[i_new, j_new] = cm[i_old, j_old]
    return new_tpm, new_cm


def subset_name(subset: tuple[int, ...]) -> str:
    return "{" + ",".join(NODE_LABELS[i] for i in subset) + "}"


def _eval_network_worker(task: tuple[float, float, str, float, bool]) -> dict[str, Any]:
    """Evaluate all 26 multi-node subsets x 32 states for one (b, e, rule, eps)."""
    b, e, rule, eps, reverse_nodes = task
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    tpm, cm = build_tpm_and_cm(b, e, rule, eps)
    emp_cm = empirical_cm_from_tpm(tpm)
    cm_mismatches = int(np.sum(cm != emp_cm))

    if reverse_nodes:
        perm = tuple(reversed(range(N_NODES)))
        tpm_use, cm_use = permute_tpm_and_cm(tpm, cm, perm)
        labels = tuple(NODE_LABELS[i] for i in perm)
    else:
        perm = tuple(range(N_NODES))
        tpm_use, cm_use = tpm, cm
        labels = NODE_LABELS

    net = pyphi.Network(tpm_use, cm=cm_use, node_labels=labels)

    # Evaluate all 26 subsets x 32 states with VALIDATE_SUBSYSTEM_STATES = False
    # so eps = 0.0 evaluates the exact same 32 states as eps > 0.
    old_val = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
    raw_phi = np.zeros((len(ALL_SUBSETS), len(ALL_STATES)), dtype=float)
    clamped_phi = np.zeros((len(ALL_SUBSETS), len(ALL_STATES)), dtype=float)
    neg_raw_count = 0
    min_raw_phi = 0.0
    min_raw_example: dict[str, Any] | None = None

    unreachable_calls = 0
    try:
        for s_idx, state in enumerate(ALL_STATES):
            for sub_idx, subset in enumerate(ALL_SUBSETS):
                try:
                    sub = pyphi.Subsystem(net, state, subset)
                except StateUnreachableError:
                    unreachable_calls += 1
                    raw_phi[sub_idx, s_idx] = 0.0
                    clamped_phi[sub_idx, s_idx] = 0.0
                    continue
                sia_res = new_big_phi.sia(sub)
                val = float(sia_res.phi)
                raw_phi[sub_idx, s_idx] = val
                if val < -TOL:
                    neg_raw_count += 1
                    if val < min_raw_phi:
                        min_raw_phi = val
                        min_raw_example = {
                            "b": b,
                            "e": e,
                            "rule": rule,
                            "eps": eps,
                            "subset": subset,
                            "state": state,
                            "raw_phi": val,
                        }
                clamped_phi[sub_idx, s_idx] = max(0.0, val)
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = old_val

    # If reversed, map raw_phi and clamped_phi back to canonical indexing for C2 comparison
    if reverse_nodes:
        sub_to_idx = {s: idx for idx, s in enumerate(ALL_SUBSETS)}
        raw_canon = np.zeros_like(raw_phi)
        clamped_canon = np.zeros_like(clamped_phi)
        for s_idx, rev_state in enumerate(ALL_STATES):
            canon_state = tuple(reversed(rev_state))
            canon_s_idx = sum(canon_state[i] << i for i in range(N_NODES))
            for sub_idx, rev_sub in enumerate(ALL_SUBSETS):
                canon_sub = tuple(sorted(N_NODES - 1 - i for i in rev_sub))
                canon_sub_idx = sub_to_idx[canon_sub]
                raw_canon[canon_sub_idx, canon_s_idx] = raw_phi[sub_idx, s_idx]
                clamped_canon[canon_sub_idx, canon_s_idx] = clamped_phi[sub_idx, s_idx]
        return {
            "b": b,
            "e": e,
            "rule": rule,
            "eps": eps,
            "raw_canon": raw_canon.tolist(),
            "clamped_canon": clamped_canon.tolist(),
        }

    # Summarize winning complexes and node inclusion rates
    pos_states = 0
    node_incl = np.zeros(N_NODES, dtype=float)
    unique_winner_counts: dict[str, int] = {}
    tie_states = 0
    full_idx = len(ALL_SUBSETS) - 1  # (0, 1, 2, 3, 4)

    for s_idx in range(len(ALL_STATES)):
        col = clamped_phi[:, s_idx]
        mval = float(np.max(col))
        if mval <= TOL:
            continue
        pos_states += 1
        winners = [ALL_SUBSETS[i] for i in range(len(ALL_SUBSETS)) if col[i] >= mval - TOL]
        if len(winners) == 1:
            wname = subset_name(winners[0])
            unique_winner_counts[wname] = unique_winner_counts.get(wname, 0) + 1
        else:
            tie_states += 1
        w_weight = 1.0 / len(winners)
        for w in winners:
            for node in w:
                node_incl[node] += w_weight

    if pos_states > 0:
        node_incl_pct = {
            NODE_LABELS[i]: round(100.0 * float(node_incl[i]) / pos_states, 4)
            for i in range(N_NODES)
        }
    else:
        node_incl_pct = {lbl: 0.0 for lbl in NODE_LABELS}

    mean_phi_by_subset = {
        subset_name(ALL_SUBSETS[i]): float(np.mean(clamped_phi[i, :]))
        for i in range(len(ALL_SUBSETS))
    }

    return {
        "b": b,
        "e": e,
        "rule": rule,
        "eps": eps,
        "cm_mismatches": cm_mismatches,
        "total_sia_calls": len(ALL_SUBSETS) * len(ALL_STATES) - unreachable_calls,
        "unreachable_calls": unreachable_calls,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "min_raw_example": min_raw_example,
        "pos_states": pos_states,
        "tie_states": tie_states,
        "node_inclusion_pct": node_incl_pct,
        "unique_winner_counts": unique_winner_counts,
        "mean_phi_5": float(np.mean(clamped_phi[full_idx, :])),
        "max_phi_5": float(np.max(clamped_phi[full_idx, :])),
        "max_clamped_phi_any": float(np.max(clamped_phi)),
        "mean_phi_by_subset": mean_phi_by_subset,
        "raw_phi": raw_phi.tolist(),
        "clamped_phi": clamped_phi.tolist(),
    }


def _trigger_unreachable_in_worker(task: tuple[float, float, str]) -> dict[str, Any]:
    """Run VALIDATE_SUBSYSTEM_STATES=True on eps=0.0 network inside worker to catch live StateUnreachableError."""
    b, e, rule = task
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = True
    tpm, cm = build_tpm_and_cm(b, e, rule, 0.0)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    unreachable_states = 0
    first_exc_str = None
    first_exc_pickled_str = None
    first_state = None
    for state in ALL_STATES:
        try:
            pyphi.Subsystem(net, state, tuple(range(N_NODES)))
        except StateUnreachableError as exc:
            unreachable_states += 1
            if first_exc_str is None:
                first_state = state
                first_exc_str = str(exc)
                # Pickle round-trip simulates cross-process exception propagation
                rt = pickle.loads(pickle.dumps(exc))
                first_exc_pickled_str = str(rt)
    return {
        "b": b,
        "e": e,
        "rule": rule,
        "unreachable_states": unreachable_states,
        "first_state": first_state,
        "str_before_pickle": first_exc_str,
        "str_after_pickle": first_exc_pickled_str,
        "doubled": (
            first_exc_str is not None
            and first_exc_pickled_str is not None
            and len(first_exc_pickled_str) > len(first_exc_str)
        ),
    }


def _raise_unreachable_worker(task: tuple[float, float, str, tuple[int, ...]]) -> None:
    """Deliberately let StateUnreachableError propagate across ProcessPoolExecutor."""
    b, e, rule, state = task
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = True
    tpm, cm = build_tpm_and_cm(b, e, rule, 0.0)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    pyphi.Subsystem(net, state, tuple(range(N_NODES)))


def run_pyphi_audit(
    main_results: dict[tuple[float, float, str], dict[str, Any]],
    all_results: list[dict[str, Any]],
    c2_summary: dict[str, Any],
    jobs: int,
) -> dict[str, Any]:
    """Run targeted PyPhi 4.0 (b78d0e342) n = 5 upstream defect probes."""
    audit: dict[str, Any] = {}

    # 1. Negative raw sia.phi
    total_calls = sum(r["total_sia_calls"] for r in all_results)
    total_neg = sum(r["neg_raw_count"] for r in all_results)
    worst = min(
        (r["min_raw_example"] for r in all_results if r["min_raw_example"] is not None),
        key=lambda x: x["raw_phi"],
        default=None,
    )
    audit["D1_negative_raw_sia_phi"] = {
        "file_line": "pyphi/new_big_phi/__init__.py:297-413",
        "reproduced": total_neg > 0,
        "negative_calls": total_neg,
        "total_calls": total_calls,
        "fraction": round(total_neg / total_calls, 6) if total_calls else 0.0,
        "min_raw_phi": worst["raw_phi"] if worst else 0.0,
        "example": worst,
    }

    # 2. Node-relabeling asymmetry (from C2)
    audit["D2_node_relabeling_asymmetry"] = {
        "file_line": "pyphi/new_big_phi/__init__.py:297-413",
        "reproduced": (c2_summary["raw_asym_count"] > 0) or (c2_summary["clamped_asym_count"] > 0),
        **c2_summary,
    }

    # 3. ExplicitTPM.infer_cm() false-edge mutations across 27 main-grid networks
    mutated_nets = 0
    total_false_edges = 0
    total_missing_edges = 0
    infer_example = None
    for (b, e, rule), _ in sorted(main_results.items()):
        tpm, cm = build_tpm_and_cm(b, e, rule, MAIN_EPS)
        inferred = ExplicitTPM(tpm).infer_cm()
        false_edges = int(np.sum((inferred == 1) & (cm == 0)))
        missing_edges = int(np.sum((inferred == 0) & (cm == 1)))
        if false_edges > 0 or missing_edges > 0:
            mutated_nets += 1
            total_false_edges += false_edges
            total_missing_edges += missing_edges
            if infer_example is None:
                infer_example = {
                    "b": b,
                    "e": e,
                    "rule": rule,
                    "false_edges": false_edges,
                    "missing_edges": missing_edges,
                }
    audit["D3_infer_cm_mutations"] = {
        "file_line": "pyphi/tpm.py:478-488",
        "reproduced": mutated_nets > 0,
        "mutated_networks": mutated_nets,
        "tested_networks": len(main_results),
        "total_false_edges": total_false_edges,
        "total_missing_edges": total_missing_edges,
        "example": infer_example,
    }

    # 4. Network(tpm, cm=None) slowdown and Phi drift on (b=1.0, e=0.0, XOR, eps=0.05)
    tpm_sp, cm_sp = build_tpm_and_cm(1.0, 0.0, "XOR", MAIN_EPS)
    net_explicit = pyphi.Network(tpm_sp, cm=cm_sp, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_sp, cm=None, node_labels=NODE_LABELS)
    probe_states = ALL_STATES[:8]
    t0 = time.perf_counter()
    phis_exp = [
        float(new_big_phi.sia(pyphi.Subsystem(net_explicit, st, tuple(range(N_NODES)))).phi)
        for st in probe_states
    ]
    t_exp = time.perf_counter() - t0
    t0 = time.perf_counter()
    phis_none = [
        float(new_big_phi.sia(pyphi.Subsystem(net_none, st, tuple(range(N_NODES)))).phi)
        for st in probe_states
    ]
    t_none = time.perf_counter() - t0
    max_drift_none = max(abs(a - b) for a, b in zip(phis_exp, phis_none))
    speedup_none = (t_none / t_exp) if t_exp > 0 else 0.0
    audit["D4_cm_none_slowdown_and_drift"] = {
        "file_line": "pyphi/network.py:58-75",
        "reproduced": (speedup_none > 1.5) or (max_drift_none > TOL),
        "explicit_cm_edges": int(np.sum(cm_sp)),
        "cm_none_edges": int(np.sum(net_none.cm)),
        "t_explicit_s": round(t_exp, 4),
        "t_cm_none_s": round(t_none, 4),
        "slowdown_ratio": round(speedup_none, 3),
        "max_phi_drift": round(max_drift_none, 6),
    }

    # 5. 1e-9 ghost edge perturbation slowdown & infer_cm false edges
    tpm_ghost = tpm_sp.copy()
    # Perturb isolated node M's dependence on B by 1e-9
    for idx in range(1 << N_NODES):
        if (idx >> 4) & 1:
            tpm_ghost[idx, 3] = np.clip(tpm_ghost[idx, 3] + 1e-9, 0.0, 1.0)
    cm_ghost = ExplicitTPM(tpm_ghost).infer_cm()
    false_ghost_edges = int(np.sum((cm_ghost == 1) & (cm_sp == 0)))
    net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    _ = [
        float(new_big_phi.sia(pyphi.Subsystem(net_ghost, st, tuple(range(N_NODES)))).phi)
        for st in probe_states
    ]
    t_ghost = time.perf_counter() - t0
    ghost_ratio = (t_ghost / t_exp) if t_exp > 0 else 0.0
    audit["D5_ghost_edge_1e9"] = {
        "file_line": "pyphi/tpm.py:478-488",
        "reproduced": (false_ghost_edges > 0) or (ghost_ratio > 1.5),
        "false_edges_added": false_ghost_edges,
        "t_explicit_s": round(t_exp, 4),
        "t_ghost_s": round(t_ghost, 4),
        "slowdown_ratio": round(ghost_ratio, 3),
    }

    # 6. maximal_complex() singletons, NullPhiStructure, and relabeling flips
    # Probe (0.0, 1.0, MAJ, 0.05) and (1.0, 1.0, AND, 0.05) on 8 states each
    mc_singletons = 0
    mc_nulls = 0
    mc_flips = 0
    mc_tested = 0
    perm_rev = tuple(reversed(range(N_NODES)))
    for b_p, e_p, rule_p in ((0.0, 1.0, "MAJ"), (1.0, 1.0, "AND"), (0.0, 0.0, "MAJ")):
        tpm_p, cm_p = build_tpm_and_cm(b_p, e_p, rule_p, MAIN_EPS)
        tpm_r, cm_r = permute_tpm_and_cm(tpm_p, cm_p, perm_rev)
        net_p = pyphi.Network(tpm_p, cm=cm_p, node_labels=NODE_LABELS)
        net_r = pyphi.Network(tpm_r, cm=cm_r, node_labels=tuple(reversed(NODE_LABELS)))
        for st in ALL_STATES[:8]:
            mc_tested += 1
            mc1 = new_big_phi.maximal_complex(net_p, st)
            st_r = tuple(reversed(st))
            mc2 = new_big_phi.maximal_complex(net_r, st_r)
            if isinstance(mc1, new_big_phi.NullPhiStructure) or getattr(mc1, "node_indices", None) is None:
                mc_nulls += 1
                n1 = ()
            else:
                n1 = tuple(sorted(mc1.node_indices))
                if len(n1) == 1:
                    mc_singletons += 1
            if isinstance(mc2, new_big_phi.NullPhiStructure) or getattr(mc2, "node_indices", None) is None:
                n2 = ()
            else:
                n2 = tuple(sorted(N_NODES - 1 - i for i in mc2.node_indices))
            if n1 != n2:
                mc_flips += 1
    audit["D6_maximal_complex_defects"] = {
        "file_line": "pyphi/new_big_phi/__init__.py:578-582",
        "reproduced": (mc_singletons > 0) or (mc_nulls > 0) or (mc_flips > 0),
        "tested_states": mc_tested,
        "singleton_returns": mc_singletons,
        "null_phi_structure_returns": mc_nulls,
        "relabeling_flips": mc_flips,
    }

    # 7. ExplicitTPM.conditionally_independent() raises instead of returning False
    sbs = np.full((4, 4), 0.25)
    sbs[0] = [0.5, 0.0, 0.0, 0.5]  # correlated (not conditionally independent)
    ci_raised = False
    ci_exc_name = None
    try:
        ExplicitTPM(sbs).conditionally_independent()
    except ConditionallyDependentError as exc:
        ci_raised = True
        ci_exc_name = type(exc).__name__
    audit["D7_conditionally_independent_raises"] = {
        "file_line": "pyphi/tpm.py:329-347",
        "reproduced": ci_raised,
        "exception_raised": ci_exc_name,
    }

    # 8. StateUnreachableError live count & ProcessPoolExecutor pickle doubling on eps=0.0
    unreach_tasks = [(b, e, r) for (b, e) in CORNERS for r in RULES]
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        unreach_rows = list(ex.map(_trigger_unreachable_in_worker, unreach_tasks))
    total_unreach = sum(r["unreachable_states"] for r in unreach_rows)
    doubled_rows = [r for r in unreach_rows if r["doubled"]]
    # Also verify live cross-process exception propagation doubling
    live_prop_doubled = False
    live_prop_msg = None
    first_hit = next((r for r in unreach_rows if r["first_state"] is not None), None)
    if first_hit is not None:
        with ProcessPoolExecutor(max_workers=1) as ex:
            fut = ex.submit(
                _raise_unreachable_worker,
                (first_hit["b"], first_hit["e"], first_hit["rule"], first_hit["first_state"]),
            )
            try:
                fut.result()
            except StateUnreachableError as exc:
                live_prop_msg = str(exc)
                live_prop_doubled = len(live_prop_msg) > len(first_hit["str_before_pickle"])
    audit["D8_state_unreachable_pickle_doubling"] = {
        "file_line": "pyphi/exceptions.py:13-19",
        "reproduced": (total_unreach > 0) and (len(doubled_rows) > 0 or live_prop_doubled),
        "live_unreachable_states_across_12_eps0_nets": total_unreach,
        "networks_with_unreachable_states": sum(1 for r in unreach_rows if r["unreachable_states"] > 0),
        "pickle_doubled_count": len(doubled_rows),
        "live_processpool_propagation_doubled": live_prop_doubled,
        "sample_before": first_hit["str_before_pickle"] if first_hit else None,
        "sample_after_processpool": live_prop_msg,
    }

    # 9. _cut_matrices(5, symmetric=True) asymmetry
    mats = list(partition._cut_matrices(N_NODES, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    audit["D9_cut_matrices_n5_asymmetry"] = {
        "file_line": "pyphi/partition.py:721-745",
        "reproduced": asym_mats > 0,
        "asymmetric_count": asym_mats,
        "total_matrices": len(mats),
    }

    # 10. NullPhiStructure AttributeError on standard PhiStructure attributes
    null_obj = new_big_phi.NullPhiStructure()
    missing_attrs = []
    for attr in ("subsystem", "system_state", "sia"):
        try:
            getattr(null_obj, attr)
        except AttributeError:
            missing_attrs.append(attr)
    audit["D10_null_phi_structure_attrs"] = {
        "file_line": "pyphi/new_big_phi/__init__.py:519-526",
        "reproduced": len(missing_attrs) > 0,
        "missing_attributes": missing_attrs,
    }

    reproduced_count = sum(1 for v in audit.values() if v.get("reproduced"))
    audit["summary"] = {
        "reproduced_count": reproduced_count,
        "total_probed": 10,
    }
    return audit


def run_quick(jobs: int) -> None:
    """Fast CI-reproducible check (< 30 s with --jobs 2)."""
    t0 = time.perf_counter()
    count_before, sha_before = pyphi_tree_sha256()

    # Evaluate 4 representative networks across all 26 subsets x 32 states (< 15 s on 2 cores)
    quick_tasks = [
        (1.0, 0.0, "XOR", MAIN_EPS, False),
        (0.0, 1.0, "AND", MAIN_EPS, False),
        (0.0, 1.0, "MAJ", MAIN_EPS, False),
        (0.0, 1.0, "XOR", 0.50, False),
    ]
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        rows = list(ex.map(_eval_network_worker, quick_tasks))

    by_key = {(r["b"], r["e"], r["rule"], r["eps"]): r for r in rows}
    cm_mm = sum(r["cm_mismatches"] for r in rows)
    c1_max = by_key[(0.0, 1.0, "XOR", 0.50)]["max_clamped_phi_any"]
    r10_xor = by_key[(1.0, 0.0, "XOR", MAIN_EPS)]
    r01_and = by_key[(0.0, 1.0, "AND", MAIN_EPS)]
    r01_maj = by_key[(0.0, 1.0, "MAJ", MAIN_EPS)]

    mats = list(partition._cut_matrices(N_NODES, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))

    count_after, sha_after = pyphi_tree_sha256()
    elapsed = time.perf_counter() - t0

    print(f"C1_QUICK eps=0.50 max_clamped_phi={c1_max:.6f}: {'PASS' if c1_max <= 1e-12 else 'FAIL'}")
    print(f"C3_QUICK cm_mismatches={cm_mm} pyphi_files={count_before}/{count_after} sha_match={sha_before == sha_after}: {'PASS' if cm_mm == 0 and sha_before == sha_after else 'FAIL'}")
    print(
        f"CORNER (1.0,0.0,XOR) M_incl={r10_xor['node_inclusion_pct']['M']:.2f}% "
        f"B_incl={r10_xor['node_inclusion_pct']['B']:.2f}% "
        f"W1_incl={r10_xor['node_inclusion_pct']['W1']:.2f}%"
    )
    print(
        f"CORNER (0.0,1.0,AND) mean_phi_5={r01_and['mean_phi_5']:.6f} "
        f"M_incl={r01_and['node_inclusion_pct']['M']:.2f}% "
        f"B_incl={r01_and['node_inclusion_pct']['B']:.2f}%"
    )
    print(
        f"CORNER (0.0,1.0,MAJ) mean_phi_5={r01_maj['mean_phi_5']:.6f} "
        f"M_incl={r01_maj['node_inclusion_pct']['M']:.2f}% "
        f"B_incl={r01_maj['node_inclusion_pct']['B']:.2f}%"
    )
    print(f"PYPHI_AUDIT_QUICK cut_matrices_n5_asymmetric={asym_mats}/{len(mats)}")
    print(f"QUICK OK elapsed={elapsed:.2f}s")


def run_full(jobs: int) -> None:
    t0 = time.perf_counter()
    out_dir = pathlib.Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    count_before, sha_before = pyphi_tree_sha256()

    # Build unique network task list (27 main-grid + 60 additional noise-sweep = 87)
    task_set: list[tuple[float, float, str, float, bool]] = []
    seen: set[tuple[float, float, str, float]] = set()
    for b in MAIN_B:
        for e in MAIN_E:
            for rule in RULES:
                key = (b, e, rule, MAIN_EPS)
                if key not in seen:
                    seen.add(key)
                    task_set.append((b, e, rule, MAIN_EPS, False))
    for b, e in CORNERS:
        for rule in RULES:
            for eps in NOISE_EPS:
                key = (b, e, rule, eps)
                if key not in seen:
                    seen.add(key)
                    task_set.append((b, e, rule, eps, False))

    assert len(task_set) == 87, f"Expected 87 unique networks, got {len(task_set)}"

    print(f"Running {len(task_set)} unique n=5 networks (26 subsets x 32 states each) with --jobs {jobs}...")
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        all_results = list(ex.map(_eval_network_worker, task_set))

    by_key = {(r["b"], r["e"], r["rule"], r["eps"]): r for r in all_results}
    main_results = {
        (b, e, r): by_key[(b, e, r, MAIN_EPS)]
        for b in MAIN_B
        for e in MAIN_E
        for r in RULES
    }

    # Control C2: Node-relabeling invariance on 12 corner-rule main-grid networks
    c2_tasks = [(b, e, r, MAIN_EPS, True) for (b, e) in CORNERS for r in RULES]
    print(f"Running Control C2 node-relabeling invariance on {len(c2_tasks)} networks...")
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        c2_rev_results = list(ex.map(_eval_network_worker, c2_tasks))

    raw_asym_count = 0
    clamped_asym_count = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    c2_total_pairs = 0
    c2_clamped_examples: list[dict[str, Any]] = []
    c2_raw_examples: list[dict[str, Any]] = []

    for rev in c2_rev_results:
        orig = by_key[(rev["b"], rev["e"], rev["rule"], rev["eps"])]
        raw_o = np.array(orig["raw_phi"])
        raw_r = np.array(rev["raw_canon"])
        clp_o = np.array(orig["clamped_phi"])
        clp_r = np.array(rev["clamped_canon"])

        d_raw = np.abs(raw_o - raw_r)
        d_clp = np.abs(clp_o - clp_r)
        c2_total_pairs += int(d_raw.size)

        raw_mask = d_raw > TOL
        clp_mask = d_clp > TOL
        raw_asym_count += int(np.sum(raw_mask))
        clamped_asym_count += int(np.sum(clp_mask))

        if float(np.max(d_raw)) > max_raw_diff:
            max_raw_diff = float(np.max(d_raw))
        if float(np.max(d_clp)) > max_clamped_diff:
            max_clamped_diff = float(np.max(d_clp))

        if np.any(clp_mask) and len(c2_clamped_examples) < 5:
            sub_i, st_i = np.unravel_index(int(np.argmax(d_clp)), d_clp.shape)
            c2_clamped_examples.append(
                {
                    "b": rev["b"],
                    "e": rev["e"],
                    "rule": rev["rule"],
                    "subset": subset_name(ALL_SUBSETS[int(sub_i)]),
                    "state": ALL_STATES[int(st_i)],
                    "orig_clamped": float(clp_o[sub_i, st_i]),
                    "rev_clamped": float(clp_r[sub_i, st_i]),
                    "diff": float(d_clp[sub_i, st_i]),
                }
            )
        if np.any(raw_mask) and len(c2_raw_examples) < 5:
            sub_i, st_i = np.unravel_index(int(np.argmax(d_raw)), d_raw.shape)
            c2_raw_examples.append(
                {
                    "b": rev["b"],
                    "e": rev["e"],
                    "rule": rev["rule"],
                    "subset": subset_name(ALL_SUBSETS[int(sub_i)]),
                    "state": ALL_STATES[int(st_i)],
                    "orig_raw": float(raw_o[sub_i, st_i]),
                    "rev_raw": float(raw_r[sub_i, st_i]),
                    "diff": float(d_raw[sub_i, st_i]),
                }
            )

    c2_summary = {
        "tested_networks": len(c2_tasks),
        "total_subset_state_pairs": c2_total_pairs,
        "raw_asym_count": raw_asym_count,
        "max_raw_diff": round(max_raw_diff, 6),
        "clamped_asym_count": clamped_asym_count,
        "max_clamped_diff": round(max_clamped_diff, 6),
        "clamped_examples": c2_clamped_examples,
        "raw_examples": c2_raw_examples,
    }

    # PyPhi 4.0 upstream audit
    print("Running PyPhi 4.0 n=5 upstream defect audit...")
    pyphi_audit = run_pyphi_audit(main_results, all_results, c2_summary, jobs)

    # Controls C1 & C3
    c1_max = max(
        by_key[(b, e, r, 0.50)]["max_clamped_phi_any"]
        for (b, e) in CORNERS
        for r in RULES
    )
    c1_pass = c1_max <= 1e-12

    total_cm_mismatches = sum(r["cm_mismatches"] for r in all_results)
    count_after, sha_after = pyphi_tree_sha256()
    c3_pass = (total_cm_mismatches == 0) and (sha_before == sha_after) and (count_before == count_after)

    # Evaluate H1-H6
    # H1: (1.0, 0.0, 0.05): M=0%, B=0% across all rules, {W1,W2,A} uniquely wins >= 80% under XOR
    h1_mb_zero = all(
        main_results[(1.0, 0.0, r)]["node_inclusion_pct"]["M"] == 0.0
        and main_results[(1.0, 0.0, r)]["node_inclusion_pct"]["B"] == 0.0
        for r in RULES
    )
    r10_xor = main_results[(1.0, 0.0, "XOR")]
    h1_xor_w1w2a_pct = (
        100.0 * r10_xor["unique_winner_counts"].get("{W1,W2,A}", 0) / r10_xor["pos_states"]
        if r10_xor["pos_states"] > 0
        else 0.0
    )
    h1_supported = h1_mb_zero and (h1_xor_w1w2a_pct >= 80.0)

    # H2: (1.0, 1.0, 0.05): M=0% all rules, B >= 50% all rules, {W1,W2,A,B} uniquely wins >= 80% under XOR
    h2_m_zero = all(
        main_results[(1.0, 1.0, r)]["node_inclusion_pct"]["M"] == 0.0 for r in RULES
    )
    h2_b_ge50 = all(
        main_results[(1.0, 1.0, r)]["node_inclusion_pct"]["B"] >= 50.0 for r in RULES
    )
    r11_xor = main_results[(1.0, 1.0, "XOR")]
    h2_xor_quad_pct = (
        100.0 * r11_xor["unique_winner_counts"].get("{W1,W2,A,B}", 0) / r11_xor["pos_states"]
        if r11_xor["pos_states"] > 0
        else 0.0
    )
    h2_supported = h2_m_zero and h2_b_ge50 and (h2_xor_quad_pct >= 80.0)

    # H3: (0.0, 1.0, 0.05): XOR >= 50% unique 5-node & mean_phi_5 > AND, MAJ; AND & MAJ < 50% unique 5-node
    def full5_pct(res: dict[str, Any]) -> float:
        if res["pos_states"] == 0:
            return 0.0
        return 100.0 * res["unique_winner_counts"].get("{W1,W2,A,M,B}", 0) / res["pos_states"]

    r01_xor = main_results[(0.0, 1.0, "XOR")]
    r01_and = main_results[(0.0, 1.0, "AND")]
    r01_maj = main_results[(0.0, 1.0, "MAJ")]
    h3_xor_pct = full5_pct(r01_xor)
    h3_and_pct = full5_pct(r01_and)
    h3_maj_pct = full5_pct(r01_maj)
    h3_supported = (
        h3_xor_pct >= 50.0
        and r01_xor["mean_phi_5"] > r01_and["mean_phi_5"]
        and r01_xor["mean_phi_5"] > r01_maj["mean_phi_5"]
        and h3_and_pct < 50.0
        and h3_maj_pct < 50.0
    )

    # H4: Main-grid mean clamped Phi_5 orders XOR > AND > MAJ AND at (0.5, 1.0, XOR) M_incl >= 25%
    grid_mean_phi5 = {
        r: float(np.mean([main_results[(b, e, r)]["mean_phi_5"] for b in MAIN_B for e in MAIN_E]))
        for r in RULES
    }
    m_incl_half_xor = main_results[(0.5, 1.0, "XOR")]["node_inclusion_pct"]["M"]
    h4_supported = (
        grid_mean_phi5["XOR"] > grid_mean_phi5["AND"] > grid_mean_phi5["MAJ"]
        and m_incl_half_xor >= 25.0
    )

    # H5: Monotonic noise decay across all 12 corner-rule curves
    noise_curves: dict[str, dict[str, Any]] = {}
    mono_pass_count = 0
    for b, e in CORNERS:
        for r in RULES:
            vals = [by_key[(b, e, r, eps)]["mean_phi_5"] for eps in NOISE_EPS]
            is_mono = all(vals[i] >= vals[i + 1] - TOL for i in range(len(vals) - 1)) and (
                vals[-1] <= 1e-12
            )
            if is_mono:
                mono_pass_count += 1
            noise_curves[f"b={b},e={e},{r}"] = {
                "eps": list(NOISE_EPS),
                "mean_phi_5": [round(v, 6) for v in vals],
                "monotonic_to_zero": is_mono,
            }
    h5_supported = mono_pass_count == 12

    # H6: >= 8 upstream PyPhi 4.0 defects reproduced
    h6_repro = pyphi_audit["summary"]["reproduced_count"]
    h6_supported = h6_repro >= 8

    elapsed = time.perf_counter() - t0

    # Strip large raw/clamped matrices before saving summary.json
    compact_main = {}
    for (b, e, r), res in sorted(main_results.items()):
        compact_main[f"b={b},e={e},{r}"] = {
            k: v for k, v in res.items() if k not in ("raw_phi", "clamped_phi", "mean_phi_by_subset")
        }

    summary = {
        "study": "hierarchical_two_tier_governance_n5",
        "n_nodes": N_NODES,
        "node_labels": list(NODE_LABELS),
        "unique_networks": len(all_results),
        "total_sia_calls": sum(r["total_sia_calls"] for r in all_results) + c2_total_pairs,
        "main_sweep_sia_calls": sum(r["total_sia_calls"] for r in all_results),
        "c2_relabeling_sia_calls": c2_total_pairs,
        "elapsed_seconds": round(elapsed, 2),
        "controls": {
            "C1_noise_floor": {"pass": c1_pass, "max_clamped_phi_at_eps_0.50": c1_max},
            "C2_relabeling_audit": {
                "clamped_pass": c2_summary["clamped_asym_count"] == 0,
                "raw_pass": c2_summary["raw_asym_count"] == 0,
                **c2_summary,
            },
            "C3_cm_and_pyphi_integrity": {
                "pass": c3_pass,
                "cm_mismatches": total_cm_mismatches,
                "pyphi_file_count_before": count_before,
                "pyphi_file_count_after": count_after,
                "pyphi_sha256_before": sha_before,
                "pyphi_sha256_after": sha_after,
            },
        },
        "hypotheses": {
            "H1": {
                "verdict": "SUPPORTED" if h1_supported else "REFUTED",
                "m_b_zero_all_rules": h1_mb_zero,
                "xor_w1w2a_unique_pct": round(h1_xor_w1w2a_pct, 4),
                "corner_1_0_inclusion": {
                    r: main_results[(1.0, 0.0, r)]["node_inclusion_pct"] for r in RULES
                },
            },
            "H2": {
                "verdict": "SUPPORTED" if h2_supported else "REFUTED",
                "m_zero_all_rules": h2_m_zero,
                "b_ge50_all_rules": h2_b_ge50,
                "xor_w1w2ab_unique_pct": round(h2_xor_quad_pct, 4),
                "corner_1_1_inclusion": {
                    r: main_results[(1.0, 1.0, r)]["node_inclusion_pct"] for r in RULES
                },
            },
            "H3": {
                "verdict": "SUPPORTED" if h3_supported else "REFUTED",
                "corner_0_1_full5_unique_pct": {
                    "XOR": round(h3_xor_pct, 4),
                    "AND": round(h3_and_pct, 4),
                    "MAJ": round(h3_maj_pct, 4),
                },
                "corner_0_1_mean_phi_5": {
                    "XOR": round(r01_xor["mean_phi_5"], 6),
                    "AND": round(r01_and["mean_phi_5"], 6),
                    "MAJ": round(r01_maj["mean_phi_5"], 6),
                },
            },
            "H4": {
                "verdict": "SUPPORTED" if h4_supported else "REFUTED",
                "main_grid_mean_phi_5": {r: round(grid_mean_phi5[r], 6) for r in RULES},
                "partial_bypass_0.5_1.0_xor_m_incl_pct": m_incl_half_xor,
            },
            "H5": {
                "verdict": "SUPPORTED" if h5_supported else "REFUTED",
                "monotonic_curves": f"{mono_pass_count}/12",
                "noise_curves": noise_curves,
            },
            "H6": {
                "verdict": "SUPPORTED" if h6_supported else "REFUTED",
                "reproduced_count": h6_repro,
                "total_probed": 10,
            },
        },
        "main_grid": compact_main,
    }

    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (out_dir / "pyphi_audit.json").write_text(
        json.dumps(pyphi_audit, indent=2) + "\n", encoding="utf-8"
    )

    print(f"\nDONE in {elapsed:.2f}s | networks={len(all_results)} | total_sia_calls={summary['total_sia_calls']}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {hk}: {summary['hypotheses'][hk]['verdict']}")
    print(f"  C1={c1_pass} | C2_clamped={c2_summary['clamped_asym_count']==0} (raw_asym={c2_summary['raw_asym_count']}, clamped_asym={c2_summary['clamped_asym_count']}) | C3={c3_pass}")
    print(f"  PyPhi audit: {h6_repro}/10 reproduced")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Hierarchical Two-Tier Governance & Middle-Management Bypass (n=5)"
    )
    parser.add_argument("--quick", action="store_true", help="Run fast CI subset (<30s)")
    parser.add_argument("--jobs", type=int, default=2, help="Worker processes (max 2)")
    args = parser.parse_args()
    jobs = max(1, min(args.jobs, 2))
    if args.quick:
        run_quick(jobs)
    else:
        run_full(jobs)


if __name__ == "__main__":
    main()
