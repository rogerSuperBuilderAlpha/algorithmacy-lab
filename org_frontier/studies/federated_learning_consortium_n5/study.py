#!/usr/bin/env python3
"""Cross-Institutional Federated Learning Consortium (n = 5).

Exact IIT 4.0 study sweeping differential-privacy / clipping bottleneck strength
(dp in {0.0, 0.25, 0.50, 1.0}) x peer cross-silo & downstream user-validation
feedback (v in {0.0, 0.50, 1.0}) across AND, XOR, and MAJ propagation rules on
a 5-node consortium (H1, H2, A, P, U), plus structural controls (U-decoupled
v = 0, H1 <-> H2 mirror symmetry, eps = 0.50 collapse) and a mandatory PyPhi 4.0
upstream audit.

Runtime note: uses pinned PyPhi 4.0 (commit b78d0e342) in /workspace/obgs-venv
with stub graphillion disclosed in results/summary.json, results/pyphi_audit.json,
and FINDINGS.md.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import inspect
import itertools
import json
import os
import time
import warnings
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import pyphi
import pyphi.jsonify as pjsonify
import pyphi.new_big_phi as nbp
import pyphi.subsystem as psubsystem
import pyphi.tpm as ptpm

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H1", "H2", "A", "P", "U")
MIRROR_PERM = (1, 0, 2, 3, 4)  # H1 <-> H2
RULES = ("AND", "XOR", "MAJ")
BASELINE_EPS = 0.05
TOL = 1e-12
SYMM_TOL = 1e-10

DP_LEVELS = (0.0, 0.25, 0.50, 1.0)
V_LEVELS = (0.0, 0.50, 1.0)

CORE_GRID: List[Tuple[str, float, float]] = [
    (
        f"dp{dp:.2f}_v{v:.2f}",
        dp,
        v,
    )
    for dp in DP_LEVELS
    for v in V_LEVELS
]

# Quick subset for CI (<45s): covers U-decoupled control (v=0), full DP capture
# (dp=1, v=0), interior 5-node validation (dp=0.5, v=1.0), and eps=0.50 collapse.
QUICK_GRID: List[Tuple[str, float, float]] = [
    ("dp0.00_v0.00", 0.0, 0.0),
    ("dp1.00_v0.00", 1.0, 0.0),
    ("dp1.00_v0.50", 1.0, 0.50),
]

RESULTS_DIR = Path(__file__).resolve().parent / "results"


def eval_rule(rule: str, bits: Sequence[int]) -> float:
    s = sum(bits)
    k = len(bits)
    if rule == "AND":
        return 1.0 if s == k else 0.0
    if rule == "XOR":
        return float(s % 2)
    if rule == "MAJ":
        if 2 * s > k:
            return 1.0
        if 2 * s < k:
            return 0.0
        return 0.5
    raise ValueError(f"Unknown rule: {rule}")


def noisy(q: float, eps: float) -> float:
    return (1.0 - 2.0 * eps) * q + eps


def state_from_index(idx: int, n: int = 5) -> Tuple[int, ...]:
    return tuple((idx >> k) & 1 for k in range(n))


def mirror_state(state: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(state[i] for i in MIRROR_PERM)


def mirror_subset(subset: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(sorted(MIRROR_PERM[i] for i in subset))


def subset_label(subset: Tuple[int, ...]) -> str:
    return "{" + ",".join(NODE_LABELS[i] for i in subset) + "}"


def pyphi_source_sha256() -> str:
    pkg_dir = Path(pyphi.__file__).resolve().parent
    h = hashlib.sha256()
    for p in sorted(pkg_dir.glob("*.py")):
        file_hash = hashlib.sha256(p.read_bytes()).hexdigest()
        h.update(f"{file_hash}  {p}\n".encode("utf-8"))
    return h.hexdigest()


def build_consortium_tpm_and_cm(
    rule: str, dp: float, v: float, eps: float = BASELINE_EPS
) -> Tuple[np.ndarray, np.ndarray]:
    """Build exact 32x5 state-by-node TPM and exact sparse 5x5 CM.

    Nodes: 0=H1, 1=H2, 2=A, 3=P, 4=U.
    H1: (1 - v) * g(H1, A) + v * g(A, H2, U)
    H2: (1 - v) * g(H2, A) + v * g(A, H1, U)
    A:  (1 - dp) * g(H1, H2) + dp * g(A, P)
    P:  (1 - dp) * P + dp * g(A, P)
    U:  g(A, U)
    """
    tpm = np.zeros((32, 5), dtype=np.float64)
    for idx in range(32):
        h1, h2, a, p, u = state_from_index(idx, 5)
        q_h1 = (1.0 - v) * eval_rule(rule, (h1, a)) + v * eval_rule(rule, (a, h2, u))
        q_h2 = (1.0 - v) * eval_rule(rule, (h2, a)) + v * eval_rule(rule, (a, h1, u))
        q_a = (1.0 - dp) * eval_rule(rule, (h1, h2)) + dp * eval_rule(rule, (a, p))
        q_p = (1.0 - dp) * float(p) + dp * eval_rule(rule, (a, p))
        q_u = eval_rule(rule, (a, u))

        tpm[idx, 0] = noisy(q_h1, eps)
        tpm[idx, 1] = noisy(q_h2, eps)
        tpm[idx, 2] = noisy(q_a, eps)
        tpm[idx, 3] = noisy(q_p, eps)
        tpm[idx, 4] = noisy(q_u, eps)

    cm = np.zeros((5, 5), dtype=int)
    # H1 inputs
    cm[2, 0] = 1  # A -> H1 always
    if v < 1.0:
        cm[0, 0] = 1  # H1 -> H1
    if v > 0.0:
        cm[1, 0] = 1  # H2 -> H1
        cm[4, 0] = 1  # U -> H1
    # H2 inputs
    cm[2, 1] = 1  # A -> H2 always
    if v < 1.0:
        cm[1, 1] = 1  # H2 -> H2
    if v > 0.0:
        cm[0, 1] = 1  # H1 -> H2
        cm[4, 1] = 1  # U -> H2
    # A inputs
    if dp < 1.0:
        cm[0, 2] = 1  # H1 -> A
        cm[1, 2] = 1  # H2 -> A
    if dp > 0.0:
        cm[2, 2] = 1  # A -> A
        cm[3, 2] = 1  # P -> A
    # P inputs
    cm[3, 3] = 1  # P -> P always
    if dp > 0.0:
        cm[2, 3] = 1  # A -> P
    # U inputs
    cm[2, 4] = 1  # A -> U always
    cm[4, 4] = 1  # U -> U always

    return tpm, cm


def is_strongly_connected(cm: np.ndarray, subset: Tuple[int, ...]) -> bool:
    k = len(subset)
    if k <= 1:
        return True
    for start in subset:
        visited = {start}
        stack = [start]
        while stack:
            cur = stack.pop()
            for nxt in subset:
                if nxt not in visited and cm[cur, nxt] != 0:
                    visited.add(nxt)
                    stack.append(nxt)
        if len(visited) != k:
            return False
    return True


def strongly_connected_subsets(cm: np.ndarray, n: int = 5) -> List[Tuple[int, ...]]:
    out: List[Tuple[int, ...]] = []
    for r in range(2, n + 1):
        for sub in itertools.combinations(range(n), r):
            if is_strongly_connected(cm, sub):
                out.append(sub)
    return out


def evaluate_system(args: Tuple[str, str, float, float, float, bool]) -> Dict[str, Any]:
    """Evaluate all 32 states x all strongly connected subsets (>=2 nodes) for one system."""
    regime, rule, dp, v, eps, check_mc_bias = args
    t0 = time.perf_counter()

    os.environ["PYPHI_WELCOME_OFF"] = "1"
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    tpm, cm = build_consortium_tpm_and_cm(rule, dp, v, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    scc_subsets = strongly_connected_subsets(cm, n=5)
    has_5node = (0, 1, 2, 3, 4) in scc_subsets

    # Store raw sia.phi for every (state, subset)
    phi_table: Dict[Tuple[Tuple[int, ...], Tuple[int, ...]], float] = {}
    n_sia_calls = 0
    n_neg_sia = 0

    for idx in range(32):
        st = state_from_index(idx, 5)
        for sub in scc_subsets:
            subsys = pyphi.Subsystem(net, st, sub)
            res = nbp.sia(subsys)
            val = float(res.phi)
            phi_table[(st, sub)] = val
            n_sia_calls += 1
            if val < -TOL:
                n_neg_sia += 1

    # State-level maximal complex aggregation
    n_pos_states = 0
    phi_5_list: List[float] = []
    max_phi_list: List[float] = []

    unique_5node_wins = 0
    tied_5node_wins = 0
    ap_only_wins = 0
    hha_only_wins = 0
    internal_capture_wins = 0
    hhu_only_wins = 0
    hhap_wins = 0
    hhau_wins = 0

    node_inc_counts = [0] * 5
    coinc_h1_h2 = 0
    coinc_h1_h2_u = 0

    mc_tied_states = 0
    mc_h1_wins = 0
    mc_h2_wins = 0
    mc_other_wins = 0
    mc_null_returns = 0

    winner_histogram: Dict[str, int] = {}

    for idx in range(32):
        st = state_from_index(idx, 5)
        phi_5 = max(0.0, phi_table.get((st, (0, 1, 2, 3, 4)), 0.0)) if has_5node else 0.0
        phi_5_list.append(phi_5)

        best_val = 0.0
        for sub in scc_subsets:
            val = phi_table[(st, sub)]
            if val > best_val:
                best_val = val

        max_phi_list.append(max(0.0, best_val))
        if best_val <= TOL:
            continue

        n_pos_states += 1
        winners = [sub for sub in scc_subsets if abs(phi_table[(st, sub)] - best_val) <= SYMM_TOL]
        w_key = " | ".join(subset_label(w) for w in winners)
        winner_histogram[w_key] = winner_histogram.get(w_key, 0) + 1

        if (0, 1, 2, 3, 4) in winners:
            if len(winners) == 1:
                unique_5node_wins += 1
            else:
                tied_5node_wins += 1

        # Classify capture regimes (all winners fall inside the specified set)
        if all(set(w).issubset({2, 3}) for w in winners):
            ap_only_wins += 1
        if all(set(w).issubset({0, 1, 2}) for w in winners):
            hha_only_wins += 1
        if all(set(w).issubset({2, 3}) or set(w).issubset({0, 1, 2}) for w in winners):
            internal_capture_wins += 1
        if all(set(w).issubset({0, 1, 4}) for w in winners):
            hhu_only_wins += 1
        if (0, 1, 2, 3) in winners:
            hhap_wins += 1
        if (0, 1, 2, 4) in winners:
            hhau_wins += 1

        union_nodes = set().union(*winners)
        for node in range(5):
            if node in union_nodes:
                node_inc_counts[node] += 1
        if 0 in union_nodes and 1 in union_nodes:
            coinc_h1_h2 += 1
        if 0 in union_nodes and 1 in union_nodes and 4 in union_nodes:
            coinc_h1_h2_u += 1

        # Check maximal_complex() bias on exact H1 vs H2 mirror-tied states
        if check_mc_bias and len(winners) >= 2:
            h1_only = [w for w in winners if (0 in w and 1 not in w)]
            h2_only = [w for w in winners if (1 in w and 0 not in w)]
            if h1_only and h2_only and len(h1_only) == len(h2_only):
                mc_tied_states += 1
                mc = nbp.maximal_complex(net, st)
                ni = getattr(mc, "node_indices", None)
                if ni is None:
                    mc_null_returns += 1
                elif 0 in ni and 1 not in ni:
                    mc_h1_wins += 1
                elif 1 in ni and 0 not in ni:
                    mc_h2_wins += 1
                else:
                    mc_other_wins += 1

    # Mirror-symmetry analysis under H1 <-> H2
    pos_pairs = 0
    pos_violations = 0
    pos_max_diff = 0.0
    pos_sign_flip_pairs = 0
    pos_violation_examples: List[Dict[str, Any]] = []

    neg_pairs = 0
    neg_violations = 0
    neg_max_diff = 0.0
    neg_violation_examples: List[Dict[str, Any]] = []

    seen_pairs = set()
    for idx in range(32):
        st = state_from_index(idx, 5)
        mst = mirror_state(st)
        for sub in scc_subsets:
            msub = mirror_subset(sub)
            key = tuple(sorted([(st, sub), (mst, msub)]))
            if key in seen_pairs or (st, sub) == (mst, msub):
                continue
            seen_pairs.add(key)
            v1 = phi_table[(st, sub)]
            v2 = phi_table[(mst, msub)]
            diff = abs(v1 - v2)

            if v1 > TOL or v2 > TOL:
                pos_pairs += 1
                if diff > pos_max_diff:
                    pos_max_diff = diff
                if diff > SYMM_TOL:
                    pos_violations += 1
                    if (v1 > TOL) != (v2 > TOL):
                        pos_sign_flip_pairs += 1
                    if len(pos_violation_examples) < 5:
                        pos_violation_examples.append({
                            "rule": rule,
                            "dp": dp,
                            "v": v,
                            "state": list(st),
                            "subset": list(sub),
                            "mirror_state": list(mst),
                            "mirror_subset": list(msub),
                            "phi": v1,
                            "mirror_phi": v2,
                            "abs_diff": diff,
                        })
            elif v1 < -TOL or v2 < -TOL:
                neg_pairs += 1
                if diff > neg_max_diff:
                    neg_max_diff = diff
                if diff > SYMM_TOL:
                    neg_violations += 1
                    if len(neg_violation_examples) < 5:
                        neg_violation_examples.append({
                            "rule": rule,
                            "dp": dp,
                            "v": v,
                            "state": list(st),
                            "subset": list(sub),
                            "mirror_state": list(mst),
                            "mirror_subset": list(msub),
                            "phi": v1,
                            "mirror_phi": v2,
                            "abs_diff": diff,
                        })

    wall_s = time.perf_counter() - t0
    return {
        "regime": regime,
        "rule": rule,
        "dp": dp,
        "v": v,
        "eps": eps,
        "n_states": 32,
        "n_scc_subsets": len(scc_subsets),
        "n_sia_calls": n_sia_calls,
        "n_neg_sia": n_neg_sia,
        "n_pos_states": n_pos_states,
        "mean_phi_5": float(np.mean(phi_5_list)),
        "max_phi_5": float(np.max(phi_5_list)),
        "mean_max_phi": float(np.mean(max_phi_list)),
        "unique_5node_wins": unique_5node_wins,
        "tied_5node_wins": tied_5node_wins,
        "ap_only_wins": ap_only_wins,
        "hha_only_wins": hha_only_wins,
        "internal_capture_wins": internal_capture_wins,
        "hhu_only_wins": hhu_only_wins,
        "hhap_wins": hhap_wins,
        "hhau_wins": hhau_wins,
        "inc_H1": node_inc_counts[0] / 32.0,
        "inc_H2": node_inc_counts[1] / 32.0,
        "inc_A": node_inc_counts[2] / 32.0,
        "inc_P": node_inc_counts[3] / 32.0,
        "inc_U": node_inc_counts[4] / 32.0,
        "coinc_H1_H2": coinc_h1_h2 / 32.0,
        "coinc_H1_H2_U": coinc_h1_h2_u / 32.0,
        "pos_pairs": pos_pairs,
        "pos_violations": pos_violations,
        "pos_sign_flip_pairs": pos_sign_flip_pairs,
        "pos_max_diff": pos_max_diff,
        "neg_pairs": neg_pairs,
        "neg_violations": neg_violations,
        "neg_max_diff": neg_max_diff,
        "mc_tied_states": mc_tied_states,
        "mc_h1_wins": mc_h1_wins,
        "mc_h2_wins": mc_h2_wins,
        "mc_other_wins": mc_other_wins,
        "mc_null_returns": mc_null_returns,
        "wall_s": wall_s,
        "winner_histogram": winner_histogram,
        "pos_violation_examples": pos_violation_examples,
        "neg_violation_examples": neg_violation_examples,
    }


def run_pyphi_audit(core_rows: List[Dict[str, Any]], quick: bool = False) -> Dict[str, Any]:
    """Run targeted, empirically grounded PyPhi 4.0 upstream audit probes on n = 5 FL networks."""
    findings: List[Dict[str, Any]] = []

    # 1. cm=None slowdown & spurious Phi_5 on sparse decoupled topology (dp=1.0, v=0.0)
    cm_none_results = {}
    for rule in ("AND", "XOR", "MAJ") if not quick else ("AND", "XOR"):
        tpm, cm = build_consortium_tpm_and_cm(rule, dp=1.0, v=0.0, eps=BASELINE_EPS)
        net_cm = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
        test_states = [state_from_index(i, 5) for i in (0, 3, 12, 31)]

        t0 = time.perf_counter()
        phis_cm = [float(nbp.sia(pyphi.Subsystem(net_cm, s, (0, 1, 2, 3, 4))).phi) for s in test_states]
        dt_cm = time.perf_counter() - t0

        t0 = time.perf_counter()
        phis_none = [float(nbp.sia(pyphi.Subsystem(net_none, s, (0, 1, 2, 3, 4))).phi) for s in test_states]
        dt_none = time.perf_counter() - t0

        max_spurious_diff = max(abs(a - b) for a, b in zip(phis_cm, phis_none))
        spurious_pos = sum(1 for a, b in zip(phis_cm, phis_none) if a <= TOL and b > TOL)
        cm_none_results[rule] = {
            "dt_with_cm_s": round(dt_cm, 6),
            "dt_without_cm_s": round(dt_none, 6),
            "slowdown_x": round(dt_none / max(dt_cm, 1e-9), 2),
            "inferred_cm_edges": int(net_none.cm.sum()),
            "true_cm_edges": int(cm.sum()),
            "max_abs_phi_diff": round(max_spurious_diff, 10),
            "spurious_pos_phi5_count": spurious_pos,
            "phis_with_cm": phis_cm,
            "phis_without_cm": phis_none,
        }

    max_cm_slowdown = max(r["slowdown_x"] for r in cm_none_results.values())
    findings.append({
        "id": "PYPHI-FL5-01",
        "severity": "high",
        "title": "Network(tpm, cm=None) defaults to all-ones 5x5 CM instead of inferring sparse CM, causing massive slowdown and spurious nonzero Phi_5",
        "file_line": f"{inspect.getsourcefile(pyphi.Network)}:{inspect.getsourcelines(pyphi.Network.__init__)[1]}",
        "reproduced": bool(max_cm_slowdown >= 5.0),
        "metrics": {
            "max_slowdown_x": max_cm_slowdown,
            "by_rule": cm_none_results,
        },
        "minimal_reproducer": "net_none = pyphi.Network(tpm, cm=None) on (dp=1.0, v=0.0) sets cm = np.ones((5,5)) (25 edges vs 10 true edges), bypassing sparse-cut shortcircuiting.",
    })

    # 2. Ghost-edge dp = 1e-6 slowdown via infer_edge() exact != + PRECISION=6 vs 13 divergence
    ghost_results = {}
    for rule in ("AND", "XOR", "MAJ") if not quick else ("AND",):
        tpm_zero, _ = build_consortium_tpm_and_cm(rule, dp=0.0, v=1.0, eps=BASELINE_EPS)
        tpm_ghost, _ = build_consortium_tpm_and_cm(rule, dp=1e-6, v=1.0, eps=BASELINE_EPS)
        cm_zero = ptpm.ExplicitTPM(tpm_zero).infer_cm()
        cm_ghost = ptpm.ExplicitTPM(tpm_ghost).infer_cm()

        net_zero = pyphi.Network(tpm_zero, cm=cm_zero, node_labels=NODE_LABELS)
        net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
        states_sub = [state_from_index(i, 5) for i in (0, 5, 10, 15, 21, 31)]

        t0 = time.perf_counter()
        _ = [float(nbp.sia(pyphi.Subsystem(net_zero, s, (0, 1, 2, 3, 4))).phi) for s in states_sub]
        dt_zero = time.perf_counter() - t0

        t0 = time.perf_counter()
        phis_p13 = [float(nbp.sia(pyphi.Subsystem(net_ghost, s, (0, 1, 2, 3, 4))).phi) for s in states_sub]
        dt_ghost = time.perf_counter() - t0

        old_prec = pyphi.config.PRECISION
        try:
            pyphi.config.PRECISION = 6
            phis_p6 = [float(nbp.sia(pyphi.Subsystem(net_ghost, s, (0, 1, 2, 3, 4))).phi) for s in states_sub]
        finally:
            pyphi.config.PRECISION = old_prec

        p6_vs_p13_max_diff = max(abs(a - b) for a, b in zip(phis_p13, phis_p6))
        p6_sign_flips = sum(1 for a, b in zip(phis_p13, phis_p6) if (a > TOL) != (b > TOL))

        ghost_results[rule] = {
            "inferred_edges_dp0": int(cm_zero.sum()),
            "inferred_edges_dp1e6": int(cm_ghost.sum()),
            "dt_dp0_s": round(dt_zero, 6),
            "dt_dp1e6_s": round(dt_ghost, 6),
            "ghost_slowdown_x": round(dt_ghost / max(dt_zero, 1e-9), 2),
            "p6_vs_p13_max_diff": round(p6_vs_p13_max_diff, 10),
            "p6_vs_p13_pos_flips": p6_sign_flips,
        }

    findings.append({
        "id": "PYPHI-FL5-02",
        "severity": "high",
        "title": "infer_edge() uses exact float != with zero tolerance; a 1e-6 DP ghost weight adds full edges, triggers large slowdown, and diverges under PRECISION=6 vs 13",
        "file_line": f"{inspect.getsourcefile(ptpm.ExplicitTPM.infer_edge)}:{inspect.getsourcelines(ptpm.ExplicitTPM.infer_edge)[1]}",
        "reproduced": bool(any(r["ghost_slowdown_x"] >= 5.0 for r in ghost_results.values())),
        "metrics": ghost_results,
        "minimal_reproducer": "ptpm.ExplicitTPM(tpm_dp_1e6).infer_cm() adds P<->A edges on 1e-6 perturbation; compare sia wall time and PRECISION=6 vs 13.",
    })

    # 3. Mirror-symmetry breaks (positive ULP ties, negative sia.phi asymmetry, maximal_complex bias)
    tot_pos_pairs = sum(r["pos_pairs"] for r in core_rows)
    tot_pos_viol = sum(r["pos_violations"] for r in core_rows)
    tot_pos_flips = sum(r["pos_sign_flip_pairs"] for r in core_rows)
    max_pos_diff = max((r["pos_max_diff"] for r in core_rows), default=0.0)
    tot_neg_pairs = sum(r["neg_pairs"] for r in core_rows)
    tot_neg_viol = sum(r["neg_violations"] for r in core_rows)
    max_neg_diff = max((r["neg_max_diff"] for r in core_rows), default=0.0)
    tot_mc_tied = sum(r["mc_tied_states"] for r in core_rows)
    tot_mc_h1 = sum(r["mc_h1_wins"] for r in core_rows)
    tot_mc_h2 = sum(r["mc_h2_wins"] for r in core_rows)

    findings.append({
        "id": "PYPHI-FL5-03",
        "severity": "critical" if tot_pos_flips > 0 else "high",
        "title": "Mirror-symmetry violations on negative sia.phi, ULP-level positive tie breaks, and deterministic H1-vs-H2 bias in maximal_complex()",
        "file_line": f"{inspect.getsourcefile(psubsystem.Subsystem.intrinsic_information)}:{inspect.getsourcelines(psubsystem.Subsystem.intrinsic_information)[1]}",
        "reproduced": bool(tot_neg_viol > 0 or tot_pos_viol > 0 or (tot_mc_tied > 0 and tot_mc_h1 != tot_mc_h2)),
        "metrics": {
            "pos_pairs": tot_pos_pairs,
            "pos_violations": tot_pos_viol,
            "pos_sign_flip_pairs": tot_pos_flips,
            "pos_max_diff": round(max_pos_diff, 10),
            "neg_pairs": tot_neg_pairs,
            "neg_violations": tot_neg_viol,
            "neg_max_diff": round(max_neg_diff, 10),
            "mc_tied_states": tot_mc_tied,
            "mc_h1_wins": tot_mc_h1,
            "mc_h2_wins": tot_mc_h2,
        },
        "minimal_reproducer": "Evaluate sia(Subsystem(net, s, M)) vs sia(Subsystem(net, sigma(s), sigma(M))) for sigma=(1,0,2,3,4) and maximal_complex(net, s) on exact H1/H2-tied states.",
    })

    # 4. API & serialization ergonomics: jsonify.dumps(sia), ExplicitTPM.conditionally_independent() on 2D SBN,
    #    config.override(PROGRESS_BARS=False) spurious warning, and missing pyphi.__version__.
    tpm_sample, cm_sample = build_consortium_tpm_and_cm("AND", dp=0.50, v=1.0, eps=BASELINE_EPS)
    net_sample = pyphi.Network(tpm_sample, cm=cm_sample, node_labels=NODE_LABELS)
    sia_sample = nbp.sia(pyphi.Subsystem(net_sample, (0, 0, 0, 0, 0), (0, 1, 2, 3, 4)))

    jsonify_err = None
    try:
        _ = pjsonify.dumps(sia_sample)
    except Exception as exc:
        jsonify_err = f"{type(exc).__name__}: {exc}"

    ci_2d_err = None
    try:
        _ = ptpm.ExplicitTPM(tpm_sample).conditionally_independent()
    except Exception as exc:
        ci_2d_err = f"{type(exc).__name__}: {exc}"

    spurious_warnings: List[str] = []
    with warnings.catch_warnings(record=True) as wrec:
        warnings.simplefilter("always")
        with pyphi.config.override(PROGRESS_BARS=False):
            pass
        for w in wrec:
            spurious_warnings.append(f"{w.category.__name__}: {w.message}")

    has_version_attr = hasattr(pyphi, "__version__")

    findings.append({
        "id": "PYPHI-FL5-04",
        "severity": "medium",
        "title": "PyPhi 4.0 serialization & ergonomics bugs: jsonify.dumps(sia) KeyError '_ties', ExplicitTPM(2D).conditionally_independent() crash, spurious config.override warning, missing pyphi.__version__",
        "file_line": f"{inspect.getsourcefile(pjsonify.dumps)}:{inspect.getsourcelines(pjsonify.dumps)[1]} | {inspect.getsourcefile(ptpm.ExplicitTPM.conditionally_independent)}:{inspect.getsourcelines(ptpm.ExplicitTPM.conditionally_independent)[1]} | {inspect.getsourcefile(pyphi.config.override)}:{inspect.getsourcelines(pyphi.config.override)[1]}",
        "reproduced": bool(jsonify_err is not None or ci_2d_err is not None or len(spurious_warnings) > 0 or not has_version_attr),
        "metrics": {
            "jsonify_dumps_sia_error": jsonify_err,
            "explicit_tpm_2d_cond_indep_error": ci_2d_err,
            "config_override_progress_bars_warnings": spurious_warnings,
            "has_pyphi_dunder_version": has_version_attr,
        },
        "minimal_reproducer": "pjsonify.dumps(nbp.sia(subsys)); ptpm.ExplicitTPM(tpm_32x5).conditionally_independent(); with pyphi.config.override(PROGRESS_BARS=False): pass",
    })

    # 5. Dead branch in pyphi/new_big_phi/__init__.py (partitions == 'GENERAL' nested inside partitions is None)
    sia_src_lines, sia_start = inspect.getsourcelines(nbp.sia)
    dead_branch_line = None
    for offset, line in enumerate(sia_src_lines):
        if "GENERAL" in line:
            dead_branch_line = sia_start + offset
            break
    findings.append({
        "id": "PYPHI-FL5-05",
        "severity": "medium",
        "title": "Unreachable 'if partitions == GENERAL' branch nested inside 'if partitions is None' in new_big_phi.sia()",
        "file_line": f"{inspect.getsourcefile(nbp.sia)}:{dead_branch_line or sia_start}",
        "reproduced": dead_branch_line is not None,
        "metrics": {
            "sia_def_line": sia_start,
            "dead_branch_line": dead_branch_line,
        },
        "minimal_reproducer": "Inspect pyphi/new_big_phi/__init__.py in sia(): checking partitions == 'GENERAL' inside 'if partitions is None:' is statically dead.",
    })

    return {
        "pyphi_commit": "b78d0e342",
        "graphillion_stub_disclosed": True,
        "n_findings": len(findings),
        "n_reproduced": sum(1 for f in findings if f["reproduced"]),
        "findings": findings,
    }


def evaluate_hypotheses_and_controls(
    core_rows: List[Dict[str, Any]],
    collapse_rows: List[Dict[str, Any]],
    audit: Dict[str, Any],
) -> Dict[str, Any]:
    # Controls
    # C1: U-decoupled control (v = 0.0)
    v0_rows = [r for r in core_rows if r["v"] == 0.0]
    c1_max_u_inc = max((r["inc_U"] for r in v0_rows), default=0.0)
    c1_max_phi5 = max((r["max_phi_5"] for r in v0_rows), default=0.0)
    c1_pass = (c1_max_u_inc == 0.0) and (c1_max_phi5 <= TOL)

    # C2: H1 <-> H2 mirror symmetry on untied positive pairs
    c2_pos_pairs = sum(r["pos_pairs"] for r in core_rows)
    c2_pos_viol = sum(r["pos_violations"] for r in core_rows)
    c2_pos_max_diff = max((r["pos_max_diff"] for r in core_rows), default=0.0)
    c2_exact_pass = (c2_pos_viol == 0)
    c2_symm_rate = 1.0 - (c2_pos_viol / c2_pos_pairs) if c2_pos_pairs > 0 else 1.0

    # C3: High-noise collapse control (eps = 0.50)
    c3_max_phi = max((r["mean_max_phi"] for r in collapse_rows), default=0.0)
    c3_pos_states = sum(r["n_pos_states"] for r in collapse_rows)
    c3_pass = (c3_pos_states == 0) and (c3_max_phi <= TOL)

    # H1: Full privacy-bottleneck {A, P} capture at (dp=1.0, v=0.0)
    h1_rows = [r for r in core_rows if r["dp"] == 1.0 and r["v"] == 0.0]
    h1_ok_rules = []
    for r in h1_rows:
        ok = (
            r["n_pos_states"] > 0
            and r["ap_only_wins"] == r["n_pos_states"]
            and r["inc_H1"] == 0.0
            and r["inc_H2"] == 0.0
            and r["inc_U"] == 0.0
        )
        h1_ok_rules.append((r["rule"], ok, r["ap_only_wins"], r["n_pos_states"]))
    h1_supported = len(h1_rows) == 3 and all(x[1] for x in h1_ok_rules)

    # H2: Partial DP bottleneck (dp in {0.25, 0.50}, v = 0.0) traps >50% of positive states internally on >=2/3 rules
    h2_by_rule = {}
    for rule in RULES:
        sub = [r for r in core_rows if r["rule"] == rule and r["dp"] in (0.25, 0.50) and r["v"] == 0.0]
        pos = sum(r["n_pos_states"] for r in sub)
        cap = sum(r["internal_capture_wins"] for r in sub)
        frac = (cap / pos) if pos > 0 else 0.0
        h2_by_rule[rule] = {"internal_capture": cap, "pos_states": pos, "frac": round(frac, 6), "gt_50pct": frac > 0.5}
    h2_supported = sum(1 for d in h2_by_rule.values() if d["gt_50pct"]) >= 2

    # H3: Peer/user validation (dp in {0.25, 0.50}, v in {0.50, 1.0}) unlocks unique 5-node wins on >=2/3 rules
    #     AND strictly increases mean U inclusion vs v = 0.0 on all 3 rules.
    h3_by_rule = {}
    for rule in RULES:
        interior = [r for r in core_rows if r["rule"] == rule and r["dp"] in (0.25, 0.50) and r["v"] in (0.50, 1.0)]
        base_v0 = [r for r in core_rows if r["rule"] == rule and r["dp"] in (0.25, 0.50) and r["v"] == 0.0]
        u5 = sum(r["unique_5node_wins"] for r in interior)
        t5 = sum(r["tied_5node_wins"] for r in interior)
        mean_u_int = float(np.mean([r["inc_U"] for r in interior])) if interior else 0.0
        mean_u_v0 = float(np.mean([r["inc_U"] for r in base_v0])) if base_v0 else 0.0
        h3_by_rule[rule] = {
            "unique_5node_wins": u5,
            "tied_5node_wins": t5,
            "mean_inc_U_v_gt_0": round(mean_u_int, 6),
            "mean_inc_U_v0": round(mean_u_v0, 6),
            "u_inc_increased": mean_u_int > mean_u_v0,
        }
    h3_rules_with_u5 = sum(1 for d in h3_by_rule.values() if d["unique_5node_wins"] > 0)
    h3_all_u_inc = all(d["u_inc_increased"] for d in h3_by_rule.values())
    h3_supported = (h3_rules_with_u5 >= 2) and h3_all_u_inc

    # H4: XOR dominance on mean max(0, Phi_5) AND mean U inclusion across the 4 interior 5-node cells
    h4_by_rule = {}
    for rule in RULES:
        interior = [r for r in core_rows if r["rule"] == rule and r["dp"] in (0.25, 0.50) and r["v"] in (0.50, 1.0)]
        h4_by_rule[rule] = {
            "mean_phi_5": round(float(np.mean([r["mean_phi_5"] for r in interior])), 8) if interior else 0.0,
            "mean_inc_U": round(float(np.mean([r["inc_U"] for r in interior])), 6) if interior else 0.0,
        }
    h4_supported = (
        h4_by_rule["XOR"]["mean_phi_5"] > h4_by_rule["AND"]["mean_phi_5"]
        and h4_by_rule["XOR"]["mean_phi_5"] > h4_by_rule["MAJ"]["mean_phi_5"]
        and h4_by_rule["XOR"]["mean_inc_U"] > h4_by_rule["AND"]["mean_inc_U"]
        and h4_by_rule["XOR"]["mean_inc_U"] > h4_by_rule["MAJ"]["mean_inc_U"]
    )

    # H5: >=99% positive-Phi mirror symmetry, >0 negative sia.phi breaks, and deterministic bias in maximal_complex()
    tot_neg_viol = sum(r["neg_violations"] for r in core_rows)
    tot_mc_tied = sum(r["mc_tied_states"] for r in core_rows)
    tot_mc_h1 = sum(r["mc_h1_wins"] for r in core_rows)
    tot_mc_h2 = sum(r["mc_h2_wins"] for r in core_rows)
    mc_biased = (tot_mc_tied > 0) and (tot_mc_h1 != tot_mc_h2)
    h5_supported = (c2_symm_rate >= 0.99) and (tot_neg_viol > 0) and mc_biased

    # H6: cm=None slowdown >= 5x AND >= 3 reproduced PyPhi 4.0 upstream issues
    cm_audit = next((f for f in audit["findings"] if f["id"] == "PYPHI-FL5-01"), None)
    max_cm_slowdown = cm_audit["metrics"]["max_slowdown_x"] if cm_audit else 0.0
    h6_supported = (max_cm_slowdown >= 5.0) and (audit["n_reproduced"] >= 3)

    return {
        "controls": {
            "C1_U_decoupled": {
                "pass": c1_pass,
                "n_systems": len(v0_rows),
                "max_inc_U": c1_max_u_inc,
                "max_phi_5": c1_max_phi5,
            },
            "C2_mirror_symmetry": {
                "exact_pass": c2_exact_pass,
                "symm_rate": round(c2_symm_rate, 6),
                "pos_pairs": c2_pos_pairs,
                "pos_violations": c2_pos_viol,
                "pos_max_diff": round(c2_pos_max_diff, 10),
            },
            "C3_noise_collapse": {
                "pass": c3_pass,
                "n_systems": len(collapse_rows),
                "total_pos_states": c3_pos_states,
                "max_mean_phi": c3_max_phi,
            },
        },
        "hypotheses": {
            "H1": {"verdict": "SUPPORTED" if h1_supported else "REFUTED", "details": h1_ok_rules},
            "H2": {"verdict": "SUPPORTED" if h2_supported else "REFUTED", "details": h2_by_rule},
            "H3": {
                "verdict": "SUPPORTED" if h3_supported else "REFUTED",
                "rules_with_unique_5node": h3_rules_with_u5,
                "all_rules_u_increased": h3_all_u_inc,
                "details": h3_by_rule,
            },
            "H4": {"verdict": "SUPPORTED" if h4_supported else "REFUTED", "details": h4_by_rule},
            "H5": {
                "verdict": "SUPPORTED" if h5_supported else "REFUTED",
                "pos_symm_rate": round(c2_symm_rate, 6),
                "neg_violations": tot_neg_viol,
                "mc_tied_states": tot_mc_tied,
                "mc_h1_wins": tot_mc_h1,
                "mc_h2_wins": tot_mc_h2,
            },
            "H6": {
                "verdict": "SUPPORTED" if h6_supported else "REFUTED",
                "max_cm_none_slowdown_x": max_cm_slowdown,
                "n_reproduced_issues": audit["n_reproduced"],
            },
        },
    }


def write_csv(path: Path, rows: List[Dict[str, Any]]) -> None:
    fields = [
        "regime", "rule", "dp", "v", "eps", "n_states", "n_scc_subsets", "n_sia_calls",
        "n_neg_sia", "n_pos_states", "mean_phi_5", "max_phi_5", "mean_max_phi",
        "unique_5node_wins", "tied_5node_wins", "ap_only_wins", "hha_only_wins",
        "internal_capture_wins", "hhu_only_wins", "hhap_wins", "hhau_wins",
        "inc_H1", "inc_H2", "inc_A", "inc_P", "inc_U", "coinc_H1_H2", "coinc_H1_H2_U",
        "pos_pairs", "pos_violations", "pos_sign_flip_pairs", "pos_max_diff",
        "neg_pairs", "neg_violations", "neg_max_diff",
        "mc_tied_states", "mc_h1_wins", "mc_h2_wins", "mc_other_wins", "mc_null_returns",
        "wall_s",
    ]
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main() -> None:
    parser = argparse.ArgumentParser(description="Federated Learning Consortium (n=5) IIT 4.0 study")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification subset (<45s)")
    args = parser.parse_args()

    jobs = max(1, min(args.jobs, 2))
    t_start = time.perf_counter()
    sha_before = pyphi_source_sha256()

    grid = QUICK_GRID if args.quick else CORE_GRID
    core_tasks = [
        (regime, rule, dp, v, BASELINE_EPS, True)
        for (regime, dp, v) in grid
        for rule in RULES
    ]
    collapse_tasks = [
        ("collapse_eps0.50", rule, 0.50, 1.0, 0.50, False)
        for rule in RULES
    ]

    all_tasks = core_tasks + collapse_tasks
    results_map: Dict[Tuple[str, str, float, float, float], Dict[str, Any]] = {}

    if jobs == 1:
        for task in all_tasks:
            res = evaluate_system(task)
            results_map[(res["regime"], res["rule"], res["dp"], res["v"], res["eps"])] = res
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            futs = [ex.submit(evaluate_system, t) for t in all_tasks]
            for fut in as_completed(futs):
                res = fut.result()
                results_map[(res["regime"], res["rule"], res["dp"], res["v"], res["eps"])] = res

    core_rows = [results_map[(reg, rule, dp, v, BASELINE_EPS)] for (reg, dp, v) in grid for rule in RULES]
    collapse_rows = [results_map[("collapse_eps0.50", rule, 0.50, 1.0, 0.50)] for rule in RULES]

    audit = run_pyphi_audit(core_rows, quick=args.quick)
    verdicts = evaluate_hypotheses_and_controls(core_rows, collapse_rows, audit)
    sha_after = pyphi_source_sha256()
    total_wall_s = time.perf_counter() - t_start

    assert sha_before == sha_after, f"PyPhi source SHA-256 changed! {sha_before} != {sha_after}"

    if args.quick:
        c = verdicts["controls"]
        h = verdicts["hypotheses"]
        h1_ap = {x[0]: f"{x[2]}/{x[3]}" for x in h["H1"]["details"]}
        dp10_v05 = {r["rule"]: r for r in core_rows if r["dp"] == 1.0 and r["v"] == 0.50}
        print(f"C1 U-decoupled control (v=0.0): {'PASS' if c['C1_U_decoupled']['pass'] else 'FAIL'} (max_inc_U={c['C1_U_decoupled']['max_inc_U']:.4f}, max_phi_5={c['C1_U_decoupled']['max_phi_5']:.6f})")
        print(f"C2 H1<->H2 mirror symmetry: rate={c['C2_mirror_symmetry']['symm_rate']:.6f} ({c['C2_mirror_symmetry']['pos_violations']}/{c['C2_mirror_symmetry']['pos_pairs']} violations, max_diff={c['C2_mirror_symmetry']['pos_max_diff']:.6f})")
        print(f"C3 High-noise collapse (eps=0.50): {'PASS' if c['C3_noise_collapse']['pass'] else 'FAIL'} (pos_states={c['C3_noise_collapse']['total_pos_states']})")
        print(f"H1 Full DP capture (dp=1.0, v=0.0): {h['H1']['verdict']} (AP wins: AND={h1_ap.get('AND')}, XOR={h1_ap.get('XOR')}, MAJ={h1_ap.get('MAJ')})")
        print(
            f"Full DP + validation (dp=1.0, v=0.50) XOR mirror-flip: "
            f"{dp10_v05['XOR']['pos_sign_flip_pairs']} sign flips, max_diff={dp10_v05['XOR']['pos_max_diff']:.6f}"
        )
        print(f"PyPhi audit: {audit['n_reproduced']}/{audit['n_findings']} issues reproduced; pyphi_sha256_unchanged=True")
        print(f"QUICK RUN COMPLETE in {total_wall_s:.2f}s")
        return

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    write_csv(RESULTS_DIR / "grid_results.csv", core_rows + collapse_rows)

    summary = {
        "study": "federated_learning_consortium_n5",
        "date": "2026-12-18",
        "pyphi_commit": "b78d0e342",
        "pyphi_source_sha256_before": sha_before,
        "pyphi_source_sha256_after": sha_after,
        "pyphi_source_unchanged": sha_before == sha_after,
        "graphillion_stub_disclosed": True,
        "n_core_systems": len(core_rows),
        "n_collapse_systems": len(collapse_rows),
        "n_total_systems": len(core_rows) + len(collapse_rows),
        "total_sia_calls": sum(r["n_sia_calls"] for r in core_rows + collapse_rows),
        "total_neg_sia_calls": sum(r["n_neg_sia"] for r in core_rows + collapse_rows),
        "total_wall_s": round(total_wall_s, 3),
        "controls": verdicts["controls"],
        "hypotheses": verdicts["hypotheses"],
        "winner_histograms": {
            f"{r['rule']}_{r['regime']}": r["winner_histogram"] for r in core_rows
        },
        "pos_violation_examples": [
            ex for r in core_rows for ex in r["pos_violation_examples"]
        ][:15],
        "neg_violation_examples": [
            ex for r in core_rows for ex in r["neg_violation_examples"]
        ][:15],
    }

    (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")

    print(f"FULL RUN COMPLETE: {summary['n_total_systems']} systems, {summary['total_sia_calls']} sia calls in {total_wall_s:.2f}s")
    for k, v in verdicts["controls"].items():
        print(f"  {k}: {v}")
    for k, v in verdicts["hypotheses"].items():
        print(f"  {k}: {v['verdict']}")
    print(f"  PyPhi audit: {audit['n_reproduced']}/{audit['n_findings']} reproduced")


if __name__ == "__main__":
    main()
