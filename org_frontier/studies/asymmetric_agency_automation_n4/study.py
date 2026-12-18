#!/usr/bin/env python3
"""Exact IIT 4.0 study: Human-AI Delegation Spectrum & Automation Complacency (n = 4).

Nodes: (0: H, 1: A, 2: P, 3: C)
  H = Human Operator
  A = AI Agent
  P = Platform
  C = Client

Usage:
  python -m org_frontier.studies.asymmetric_agency_automation_n4.study --jobs 2
  python -m org_frontier.studies.asymmetric_agency_automation_n4.study --quick
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import os
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ["PYPHI_WELCOME_OFF"] = "yes"

import numpy as np
import pyphi
from pyphi.network import Network
from pyphi.new_big_phi import sia
from pyphi.subsystem import Subsystem
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H", "A", "P", "C")
ALL_STATES = tuple(itertools.product((0, 1), repeat=4))
NONTRIVIAL_SUBSETS = tuple(
    s for k in (2, 3, 4) for s in itertools.combinations(range(4), k)
)

RULES = ("AND", "XOR", "MAJ")
D_GRID = (0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0)
V_GRID = (0.0, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0)
AUDIT_V_LADDER = (0.0, 1e-6, 1e-4, 1e-2)
DEFAULT_EPS = 0.05

POS_TOL = 1e-12
TIE_TOL = 1e-9

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def subset_name(subset: tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in subset)


def f_rule_2(rule: str, x: int, c: int, p: int) -> float:
    if rule == "AND":
        return float(x & c)
    if rule == "XOR":
        return float(x ^ c)
    if rule == "MAJ":
        return float((x + p + c) >= 2)
    raise ValueError(f"Unknown rule: {rule}")


def f_rule_3(rule: str, h: int, a: int, c: int) -> float:
    if rule == "AND":
        return float(h & a & c)
    if rule == "XOR":
        return float(h ^ a ^ c)
    if rule == "MAJ":
        return float((h + a + c) >= 2)
    raise ValueError(f"Unknown rule: {rule}")


def apply_noise(p: float, eps: float) -> float:
    return (1.0 - eps) * p + eps * (1.0 - p)


def build_tpm(
    rule: str,
    d: float,
    v: float,
    eps: float = DEFAULT_EPS,
    decoupled_c: bool = False,
) -> np.ndarray:
    """Build multidimensional state-by-node TPM of shape (2, 2, 2, 2, 4)."""
    tpm = np.zeros((2, 2, 2, 2, 4), dtype=np.float64)
    for h, a, p, c in ALL_STATES:
        p_h_clean = (1.0 - v) * float(a) + v * float(c)
        p_a_clean = float(c)
        p_p_clean = (
            (1.0 - d) * f_rule_2(rule, h, c, p)
            + d * (1.0 - v) * f_rule_2(rule, a, c, p)
            + d * v * f_rule_3(rule, h, a, c)
        )
        p_c_clean = 0.5 if decoupled_c else float(p)

        tpm[h, a, p, c, 0] = apply_noise(p_h_clean, eps)
        tpm[h, a, p, c, 1] = apply_noise(p_a_clean, eps)
        tpm[h, a, p, c, 2] = apply_noise(p_p_clean, eps)
        tpm[h, a, p, c, 3] = 0.5 if decoupled_c else apply_noise(p_c_clean, eps)
    return tpm


def permute_tpm(tpm: np.ndarray, perm: tuple[int, ...]) -> np.ndarray:
    """Relabel nodes so new node k corresponds to old node perm[k]."""
    out = np.zeros_like(tpm)
    for new_state in ALL_STATES:
        old_state = [0, 0, 0, 0]
        for new_idx, old_idx in enumerate(perm):
            old_state[old_idx] = new_state[new_idx]
        old_t = tuple(old_state)
        for new_idx, old_idx in enumerate(perm):
            out[new_state][new_idx] = tpm[old_t][old_idx]
    return out


def evaluate_cell(task: dict[str, Any]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 non-trivial subsets for a single (rule, d, v) cell."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.PRECISION = int(task.get("precision", 13))

    rule = task["rule"]
    d = float(task["d"])
    v = float(task["v"])
    eps = float(task.get("eps", DEFAULT_EPS))
    decoupled_c = bool(task.get("decoupled_c", False))
    perm = task.get("perm")
    use_inferred_cm = bool(task.get("use_inferred_cm", True))

    t0 = time.perf_counter()
    tpm = build_tpm(rule, d, v, eps=eps, decoupled_c=decoupled_c)
    if perm is not None:
        tpm = permute_tpm(tpm, tuple(perm))

    etpm = ExplicitTPM(tpm)
    cm = etpm.infer_cm() if use_inferred_cm else None
    net = Network(tpm, cm=cm, node_labels=NODE_LABELS)

    whole_phi_by_state: list[float] = []
    apc_phi_by_state: list[float] = []
    hpc_phi_by_state: list[float] = []

    pos_system_states = 0
    h_in_top_any_count = 0
    h_in_top_all_count = 0
    c_in_top_any_count = 0
    apc_unique_count = 0
    hpc_unique_count = 0
    hapc_unique_count = 0
    tie_state_count = 0
    neg_sia_count = 0
    min_neg_sia = 0.0
    neg_sia_examples: list[dict[str, Any]] = []

    for state in ALL_STATES:
        phis: dict[tuple[int, ...], float] = {}
        for sub in NONTRIVIAL_SUBSETS:
            res = sia(Subsystem(net, state, sub))
            val = float(res.phi)
            phis[sub] = val
            if val < -POS_TOL:
                neg_sia_count += 1
                if val < min_neg_sia:
                    min_neg_sia = val
                if len(neg_sia_examples) < 3:
                    neg_sia_examples.append(
                        {"state": list(state), "subset": subset_name(sub), "phi": val}
                    )

        whole_phi_by_state.append(phis[(0, 1, 2, 3)])
        apc_phi_by_state.append(phis[(1, 2, 3)])
        hpc_phi_by_state.append(phis[(0, 2, 3)])

        max_phi = max(phis.values())
        if max_phi > POS_TOL:
            pos_system_states += 1
            top_ties = [s for s, val in phis.items() if val >= max_phi - TIE_TOL]
            if len(top_ties) >= 2:
                tie_state_count += 1
            if any(0 in s for s in top_ties):
                h_in_top_any_count += 1
            if all(0 in s for s in top_ties):
                h_in_top_all_count += 1
            if any(3 in s for s in top_ties):
                c_in_top_any_count += 1
            if len(top_ties) == 1:
                w = top_ties[0]
                if w == (1, 2, 3):
                    apc_unique_count += 1
                elif w == (0, 2, 3):
                    hpc_unique_count += 1
                elif w == (0, 1, 2, 3):
                    hapc_unique_count += 1

    elapsed = time.perf_counter() - t0

    def stats(arr: list[float]) -> dict[str, float | int]:
        pos = [x for x in arr if x > POS_TOL]
        neg = [x for x in arr if x < -POS_TOL]
        return {
            "max": max(arr),
            "min": min(arr),
            "mean_all": float(np.mean(arr)),
            "mean_pos": float(np.mean(pos)) if pos else 0.0,
            "mean_clamped": float(np.mean([max(0.0, x) for x in arr])),
            "pos_states": len(pos),
            "neg_states": len(neg),
        }

    w_stats = stats(whole_phi_by_state)
    apc_stats = stats(apc_phi_by_state)
    hpc_stats = stats(hpc_phi_by_state)

    denom = pos_system_states if pos_system_states > 0 else 1

    return {
        "rule": rule,
        "d": d,
        "v": v,
        "eps": eps,
        "decoupled_c": decoupled_c,
        "perm": list(perm) if perm is not None else None,
        "cm_edges": int(np.sum(net.cm)),
        "h_out_degree": int(np.sum(net.cm[0, :])),
        "a_out_degree": int(np.sum(net.cm[1, :])),
        "elapsed_s": elapsed,
        "pos_system_states": pos_system_states,
        "whole_phi_max": w_stats["max"],
        "whole_phi_min": w_stats["min"],
        "whole_phi_mean_pos": w_stats["mean_pos"],
        "whole_phi_mean_clamped": w_stats["mean_clamped"],
        "whole_pos_states": w_stats["pos_states"],
        "whole_neg_states": w_stats["neg_states"],
        "apc_phi_max": apc_stats["max"],
        "apc_phi_mean_pos": apc_stats["mean_pos"],
        "hpc_phi_max": hpc_stats["max"],
        "hpc_phi_mean_pos": hpc_stats["mean_pos"],
        "h_in_top_any_rate": h_in_top_any_count / denom if pos_system_states else 0.0,
        "h_in_top_all_rate": h_in_top_all_count / denom if pos_system_states else 0.0,
        "c_in_top_any_rate": c_in_top_any_count / denom if pos_system_states else 0.0,
        "apc_unique_rate": apc_unique_count / denom if pos_system_states else 0.0,
        "hpc_unique_rate": hpc_unique_count / denom if pos_system_states else 0.0,
        "hapc_unique_rate": hapc_unique_count / denom if pos_system_states else 0.0,
        "tie_state_count": tie_state_count,
        "neg_sia_count": neg_sia_count,
        "min_neg_sia": min_neg_sia,
        "neg_sia_examples": neg_sia_examples,
        "whole_phi_by_state": whole_phi_by_state,
        "apc_phi_by_state": apc_phi_by_state,
        "hpc_phi_by_state": hpc_phi_by_state,
    }


def run_pyphi_audit(quick: bool = False) -> dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream issue probes as v -> 0."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.PRECISION = 13

    audit: dict[str, Any] = {
        "pyphi_file": pyphi.__file__,
        "default_precision": 13,
        "probes": {},
        "issues": [],
    }

    # Probe 1: cm=None vs infer_cm() at (d=1.0, v=0.0)
    cm_none_rows = []
    for rule in RULES:
        tpm = build_tpm(rule, d=1.0, v=0.0, eps=DEFAULT_EPS)
        cm_inf = ExplicitTPM(tpm).infer_cm()
        net_none = Network(tpm, cm=None, node_labels=NODE_LABELS)
        net_inf = Network(tpm, cm=cm_inf, node_labels=NODE_LABELS)

        t0 = time.perf_counter()
        phis_none = [float(sia(Subsystem(net_none, s, (0, 1, 2, 3))).phi) for s in ALL_STATES]
        t_none = time.perf_counter() - t0

        t0 = time.perf_counter()
        phis_inf = [float(sia(Subsystem(net_inf, s, (0, 1, 2, 3))).phi) for s in ALL_STATES]
        t_inf = time.perf_counter() - t0

        ratio = t_none / max(t_inf, 1e-9)
        cm_none_rows.append(
            {
                "rule": rule,
                "t_cm_none_s": t_none,
                "t_infer_cm_s": t_inf,
                "slowdown_ratio": ratio,
                "max_pos_phi_none": max(phis_none),
                "min_phi_none": min(phis_none),
                "neg_states_cm_none": sum(1 for x in phis_none if x < -POS_TOL),
                "max_pos_phi_inf": max(phis_inf),
                "min_phi_inf": min(phis_inf),
                "h_out_degree_inferred": int(np.sum(cm_inf[0, :])),
            }
        )
    audit["probes"]["cm_none_vs_infer_cm_v0"] = cm_none_rows

    # Probe 2: Ghost edge timing & infer_cm() sensitivity across v in {0, 1e-6, 1e-4, 1e-2}
    ghost_rows = []
    probe_rules = ("AND",) if quick else RULES
    for rule in probe_rules:
        for v in AUDIT_V_LADDER:
            tpm = build_tpm(rule, d=1.0, v=v, eps=DEFAULT_EPS)
            cm_inf = ExplicitTPM(tpm).infer_cm()
            net = Network(tpm, cm=cm_inf, node_labels=NODE_LABELS)
            t0 = time.perf_counter()
            phis = [float(sia(Subsystem(net, s, (0, 1, 2, 3))).phi) for s in ALL_STATES]
            dt = time.perf_counter() - t0
            ghost_rows.append(
                {
                    "rule": rule,
                    "v": v,
                    "h_to_p_edge_inferred": int(cm_inf[0, 2]),
                    "elapsed_16_states_s": dt,
                    "max_phi": max(phis),
                    "min_phi": min(phis),
                    "pos_states": sum(1 for x in phis if x > POS_TOL),
                    "neg_states": sum(1 for x in phis if x < -POS_TOL),
                }
            )
    audit["probes"]["ghost_edge_ladder"] = ghost_rows

    # Probe 3: backward_tpm() rounding noise on read-only H node at (d=1.0, v=0.0)
    # Compare {A, P, C} inside 4-node network (with read-only H) vs standalone 3-node {A, P, C}
    btpm_rows = []
    for rule in RULES:
        tpm4 = build_tpm(rule, d=1.0, v=0.0, eps=DEFAULT_EPS)
        cm4 = ExplicitTPM(tpm4).infer_cm()
        net4 = Network(tpm4, cm=cm4, node_labels=NODE_LABELS)

        # Standalone 3-node {A, P, C} TPM (exact slice at H=0 since H has no outgoing edges)
        tpm3 = tpm4[0, :, :, :, 1:].copy()
        cm3 = ExplicitTPM(tpm3).infer_cm()
        net3 = Network(tpm3, cm=cm3, node_labels=("A", "P", "C"))

        max_diff_all = 0.0
        max_diff_pos = 0.0
        max_diff_neg = 0.0
        max_btpm_ulp = 0.0
        worst_case = None
        for a, p, c in itertools.product((0, 1), repeat=3):
            sub3 = Subsystem(net3, (a, p, c), (0, 1, 2))
            phi3 = float(sia(sub3).phi)
            for h in (0, 1):
                sub4 = Subsystem(net4, (h, a, p, c), (1, 2, 3))
                phi4 = float(sia(sub4).phi)
                btpm_diff = float(
                    np.max(
                        np.abs(
                            np.asarray(sub4.proper_cause_tpm)
                            - np.asarray(sub3.proper_cause_tpm)
                        )
                    )
                )
                if btpm_diff > max_btpm_ulp:
                    max_btpm_ulp = btpm_diff
                diff = abs(phi4 - phi3)
                if diff > max_diff_all:
                    max_diff_all = diff
                    worst_case = {
                        "state_4": [h, a, p, c],
                        "phi_in_4node": phi4,
                        "phi_standalone_3node": phi3,
                        "abs_diff": diff,
                        "btpm_max_diff": btpm_diff,
                    }
                if phi3 > POS_TOL or phi4 > POS_TOL:
                    max_diff_pos = max(max_diff_pos, diff)
                if phi3 < -POS_TOL or phi4 < -POS_TOL:
                    max_diff_neg = max(max_diff_neg, diff)
        btpm_rows.append(
            {
                "rule": rule,
                "max_btpm_diff": max_btpm_ulp,
                "max_phi_diff_all": max_diff_all,
                "max_phi_diff_pos": max_diff_pos,
                "max_phi_diff_neg": max_diff_neg,
                "worst_case": worst_case,
            }
        )
    audit["probes"]["backward_tpm_readonly_H_v0"] = btpm_rows

    # Probe 4: PRECISION = 6 vs 13 sensitivity at d=1.0, v in {1e-2, 1e-4, 1e-6}
    prec_rows = []
    prec_vs = (1e-4, 1e-6) if quick else (1e-2, 1e-4, 1e-6)
    for rule in probe_rules:
        for v in prec_vs:
            tpm = build_tpm(rule, d=1.0, v=v, eps=DEFAULT_EPS)
            cm = ExplicitTPM(tpm).infer_cm()
            net = Network(tpm, cm=cm, node_labels=NODE_LABELS)

            pyphi.config.PRECISION = 13
            res13 = [sia(Subsystem(net, s, (0, 1, 2, 3))) for s in ALL_STATES]
            pyphi.config.PRECISION = 6
            res6 = [sia(Subsystem(net, s, (0, 1, 2, 3))) for s in ALL_STATES]
            pyphi.config.PRECISION = 13

            max_rel_err = 0.0
            max_abs_err = 0.0
            mip_switches = 0
            worst = None
            for s, r6, r13 in zip(ALL_STATES, res6, res13):
                p6, p13 = float(r6.phi), float(r13.phi)
                abs_err = abs(p6 - p13)
                rel_err = (abs_err / abs(p13)) if abs(p13) > 1e-15 else (0.0 if abs_err <= 1e-15 else None)
                if str(r6.partition) != str(r13.partition):
                    mip_switches += 1
                if abs_err > max_abs_err:
                    max_abs_err = abs_err
                if rel_err is not None and rel_err > max_rel_err:
                    max_rel_err = rel_err
                    worst = {
                        "state": list(s),
                        "phi_p6": p6,
                        "phi_p13": p13,
                        "rel_err": rel_err,
                        "mip_p6": str(r6.partition),
                        "mip_p13": str(r13.partition),
                    }
            prec_rows.append(
                {
                    "rule": rule,
                    "v": v,
                    "max_abs_err": max_abs_err,
                    "max_rel_err": max_rel_err,
                    "mip_switches": mip_switches,
                    "worst_state": worst,
                }
            )
    audit["probes"]["precision_6_vs_13"] = prec_rows

    # Probe 5: Node-relabeling permutation invariance on negative sia.phi states
    perm = (2, 3, 0, 1)  # (H, A, P, C) -> (P, C, H, A)
    perm_rows = []
    for rule in RULES:
        tpm_orig = build_tpm(rule, d=0.5, v=0.5, eps=DEFAULT_EPS)
        tpm_perm = permute_tpm(tpm_orig, perm)
        net_orig = Network(tpm_orig, cm=ExplicitTPM(tpm_orig).infer_cm(), node_labels=NODE_LABELS)
        net_perm = Network(tpm_perm, cm=ExplicitTPM(tpm_perm).infer_cm(), node_labels=NODE_LABELS)

        max_pos_diff = 0.0
        max_neg_diff = 0.0
        neg_breaks = 0
        worst_neg = None
        for s in ALL_STATES:
            s_perm = tuple(s[perm[k]] for k in range(4))
            p_orig = float(sia(Subsystem(net_orig, s, (0, 1, 2, 3))).phi)
            p_perm = float(sia(Subsystem(net_perm, s_perm, (0, 1, 2, 3))).phi)
            diff = abs(p_orig - p_perm)
            if p_orig > POS_TOL or p_perm > POS_TOL:
                max_pos_diff = max(max_pos_diff, diff)
            if p_orig < -POS_TOL or p_perm < -POS_TOL:
                if diff > 1e-9:
                    neg_breaks += 1
                if diff > max_neg_diff:
                    max_neg_diff = diff
                    worst_neg = {
                        "state_orig": list(s),
                        "phi_orig": p_orig,
                        "phi_perm": p_perm,
                        "abs_diff": diff,
                    }
        perm_rows.append(
            {
                "rule": rule,
                "max_pos_diff": max_pos_diff,
                "max_neg_diff": max_neg_diff,
                "neg_symmetry_breaks": neg_breaks,
                "worst_neg_break": worst_neg,
            }
        )
    audit["probes"]["permutation_invariance_d05_v05"] = perm_rows

    # Synthesize structured upstream issue candidates
    max_slowdown = max(r["slowdown_ratio"] for r in cm_none_rows)
    any_neg_cm_none = sum(r["neg_states_cm_none"] for r in cm_none_rows)
    if max_slowdown >= 5.0 or any_neg_cm_none > 0:
        audit["issues"].append(
            {
                "id": "PYPHI-AUTO-01",
                "severity": "High",
                "title": "Network(tpm, cm=None) defaults to all-ones CM, defeating is_strong() and generating spurious negative sia.phi on read-only rubber-stamp nodes",
                "file_line": "pyphi/network.py:94-106; pyphi/new_big_phi/__init__.py:330-332",
                "evidence": {
                    "max_slowdown_ratio": max_slowdown,
                    "neg_states_with_cm_none_at_v0": any_neg_cm_none,
                    "rows": cm_none_rows,
                },
                "minimal_reproducer": "tpm = build_tpm('AND', d=1.0, v=0.0, eps=0.05); Network(tpm, cm=None) vs Network(tpm, cm=ExplicitTPM(tpm).infer_cm())",
            }
        )

    max_btpm_phi_diff = max(r["max_phi_diff_all"] for r in btpm_rows)
    max_btpm_ulp = max(r["max_btpm_diff"] for r in btpm_rows)
    if max_btpm_phi_diff > 1e-12 or max_btpm_ulp > 0.0:
        audit["issues"].append(
            {
                "id": "PYPHI-AUTO-02",
                "severity": "High" if max_btpm_phi_diff > 1e-6 else "Medium",
                "title": "backward_tpm() marginalization of a strictly read-only sink node (v=0) introduces floating-point ULP drift in proper_cause_tpm",
                "file_line": "pyphi/tpm.py:675-709",
                "evidence": {
                    "max_btpm_ulp_diff": max_btpm_ulp,
                    "max_phi_diff_all": max_btpm_phi_diff,
                    "rows": btpm_rows,
                },
                "minimal_reproducer": "Compare sia(Subsystem(net4_v0, (h,a,p,c), (1,2,3))) vs standalone 3-node net3 at (a,p,c)",
            }
        )

    max_prec_rel = max((r["max_rel_err"] for r in prec_rows if r["max_rel_err"] is not None), default=0.0)
    total_mip_switches = sum(r["mip_switches"] for r in prec_rows)
    if max_prec_rel > 0.10 or total_mip_switches > 0:
        audit["issues"].append(
            {
                "id": "PYPHI-AUTO-03",
                "severity": "High",
                "title": "Fixed-decimal PRECISION=6 quantizes vanishing O(v) normalized_phi at v=1e-4..1e-6, causing >10% phi error and MIP partition switches",
                "file_line": "pyphi/new_big_phi/__init__.py:290-295; pyphi/conf.py (PRECISION)",
                "evidence": {
                    "max_rel_err": max_prec_rel,
                    "total_mip_switches": total_mip_switches,
                    "rows": prec_rows,
                },
                "minimal_reproducer": "Evaluate sia(Subsystem(net, state, (0,1,2,3))) at d=1.0, v=1e-4/1e-6 with PRECISION=6 vs 13",
            }
        )

    total_neg_breaks = sum(r["neg_symmetry_breaks"] for r in perm_rows)
    max_neg_break = max((r["max_neg_diff"] for r in perm_rows), default=0.0)
    if total_neg_breaks > 0:
        audit["issues"].append(
            {
                "id": "PYPHI-AUTO-04",
                "severity": "High",
                "title": "Negative sia.phi breaks node-permutation invariance due to partition-order-dependent short-circuiting",
                "file_line": "pyphi/new_big_phi/__init__.py:350-415",
                "evidence": {
                    "total_neg_symmetry_breaks": total_neg_breaks,
                    "max_neg_diff": max_neg_break,
                    "rows": perm_rows,
                },
                "minimal_reproducer": "Relabel (H,A,P,C)->(P,C,H,A) at d=0.5, v=0.5 and compare negative sia.phi states",
            }
        )

    # Also log ghost-edge exact inequality behavior in infer_cm()
    v1e6_rows = [r for r in ghost_rows if r["v"] == 1e-6]
    v0_rows = [r for r in ghost_rows if r["v"] == 0.0]
    if v1e6_rows and v0_rows:
        t_v1e6 = float(np.mean([r["elapsed_16_states_s"] for r in v1e6_rows]))
        t_v0 = float(np.mean([r["elapsed_16_states_s"] for r in v0_rows]))
        if t_v1e6 / max(t_v0, 1e-9) >= 10.0:
            audit["issues"].append(
                {
                    "id": "PYPHI-AUTO-05",
                    "severity": "Medium",
                    "title": "ExplicitTPM.infer_edge() uses exact float !=, so v=1e-6 ghost causal weight triggers full 4-node partition search for O(1e-6) phi",
                    "file_line": "pyphi/tpm.py:470-489",
                    "evidence": {
                        "mean_t_v1e6_s": t_v1e6,
                        "mean_t_v0_s": t_v0,
                        "slowdown_ratio": t_v1e6 / max(t_v0, 1e-9),
                        "rows": ghost_rows,
                    },
                    "minimal_reproducer": "Compare infer_cm() and sia() timing at d=1.0, v=0.0 vs v=1e-6",
                }
            )

    return audit


def check_controls(
    by_key: dict[tuple[str, float, float], dict[str, Any]],
    decoupled_cells: dict[str, dict[str, Any]],
    perm_audit_rows: list[dict[str, Any]],
) -> dict[str, Any]:
    # C1: (0.0, 1.0) vs (1.0, 0.0) symmetry
    c1_max_diff = 0.0
    c1_bad = []
    for r in RULES:
        human_only = by_key[(r, 0.0, 1.0)]
        ai_only = by_key[(r, 1.0, 0.0)]
        if human_only["whole_phi_max"] > POS_TOL or ai_only["whole_phi_max"] > POS_TOL:
            c1_bad.append(f"{r}: whole_phi_max > 0")
        if ai_only["h_in_top_any_rate"] > 0.0:
            c1_bad.append(f"{r}: H in top at (1,0)")
        # Compare positive {H,P,C} states at (0,1) vs {A,P,C} states at (1,0)
        # Note: state (h,a,p,c) in (0,1) maps to (a,h,p,c) in (1,0)
        for idx, (h, a, p, c) in enumerate(ALL_STATES):
            swapped_idx = ALL_STATES.index((a, h, p, c))
            v_hpc = human_only["hpc_phi_by_state"][idx]
            v_apc = ai_only["apc_phi_by_state"][swapped_idx]
            if v_hpc > POS_TOL or v_apc > POS_TOL:
                c1_max_diff = max(c1_max_diff, abs(v_hpc - v_apc))
    c1_pass = (c1_max_diff < 1e-12) and (len(c1_bad) == 0)

    # C2: Decoupled C
    c2_max_whole = max(cell["whole_phi_max"] for cell in decoupled_cells.values())
    c2_max_c_rate = max(cell["c_in_top_any_rate"] for cell in decoupled_cells.values())
    c2_pass = (c2_max_whole <= POS_TOL) and (c2_max_c_rate == 0.0)

    # C3: Permutation invariance on positive states
    c3_max_pos_diff = max(r["max_pos_diff"] for r in perm_audit_rows)
    c3_pass = c3_max_pos_diff < 1e-12

    return {
        "C1": {"pass": c1_pass, "max_pos_triad_diff": c1_max_diff, "issues": c1_bad},
        "C2": {"pass": c2_pass, "max_whole_phi": c2_max_whole, "max_c_inclusion": c2_max_c_rate},
        "C3": {"pass": c3_pass, "max_pos_perm_diff": c3_max_pos_diff},
    }


def score_hypotheses(
    by_key: dict[tuple[str, float, float], dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    verdicts: dict[str, Any] = {}

    # H1: At d=1.0, reducing v from 1.0 -> 0.0 monotonically reduces H inclusion to 0.0%,
    # and at (1.0, 0.0) APC captures 100% of positive states as unique winner in all 3 rules.
    h1_details = {}
    h1_ok = True
    for r in RULES:
        rates = [by_key[(r, 1.0, v)]["h_in_top_any_rate"] for v in reversed(V_GRID)]
        monotone = all(rates[i] >= rates[i + 1] - 1e-12 for i in range(len(rates) - 1))
        apc_v0 = by_key[(r, 1.0, 0.0)]["apc_unique_rate"]
        h_v0 = by_key[(r, 1.0, 0.0)]["h_in_top_any_rate"]
        rule_ok = monotone and (h_v0 == 0.0) and (abs(apc_v0 - 1.0) < 1e-12)
        h1_ok = h1_ok and rule_ok
        h1_details[r] = {
            "h_inclusion_v1_to_v0": rates,
            "monotone": monotone,
            "h_inclusion_v0": h_v0,
            "apc_unique_v0": apc_v0,
        }
    verdicts["H1"] = {"supported": h1_ok, "verdict": "S" if h1_ok else "R", "details": h1_details}

    # H2: At d=1.0, v*_XOR < v*_AND and mean_pos_phi4(XOR) > mean_pos_phi4(AND) for v in {0.1,0.2,0.3,0.5}
    def v_star(rule: str) -> float | None:
        for v in V_GRID:
            if by_key[(rule, 1.0, v)]["h_in_top_any_rate"] >= 0.5:
                return v
        return None

    v_xor = v_star("XOR")
    v_and = v_star("AND")
    v_maj = v_star("MAJ")
    interior_vs = (0.1, 0.2, 0.3, 0.5)
    xor_beats_and_phi4 = all(
        by_key[("XOR", 1.0, v)]["whole_phi_mean_pos"]
        > by_key[("AND", 1.0, v)]["whole_phi_mean_pos"]
        for v in interior_vs
    )
    h2_ok = (v_xor is not None) and (v_and is not None) and (v_xor < v_and) and xor_beats_and_phi4
    verdicts["H2"] = {
        "supported": h2_ok,
        "verdict": "S" if h2_ok else "R",
        "details": {
            "v_star_XOR": v_xor,
            "v_star_AND": v_and,
            "v_star_MAJ": v_maj,
            "xor_mean_pos_phi4_interior": {
                str(v): by_key[("XOR", 1.0, v)]["whole_phi_mean_pos"] for v in interior_vs
            },
            "and_mean_pos_phi4_interior": {
                str(v): by_key[("AND", 1.0, v)]["whole_phi_mean_pos"] for v in interior_vs
            },
            "xor_beats_and_all_interior": xor_beats_and_phi4,
        },
    }

    # H3: At v=1.0, d=0.5 has hapc_unique_rate < 0.5 in >=2/3 rules AND max_phi4(0.5,1.0) < max_phi4(1.0,1.0) in 3/3 rules
    h3_subcore_rules = []
    h3_max_lower_rules = []
    h3_details = {}
    for r in RULES:
        c05 = by_key[(r, 0.5, 1.0)]
        c10 = by_key[(r, 1.0, 1.0)]
        subcore = c05["hapc_unique_rate"] < 0.5
        lower_max = c05["whole_phi_max"] < c10["whole_phi_max"]
        if subcore:
            h3_subcore_rules.append(r)
        if lower_max:
            h3_max_lower_rules.append(r)
        h3_details[r] = {
            "d05_hapc_unique_rate": c05["hapc_unique_rate"],
            "d10_hapc_unique_rate": c10["hapc_unique_rate"],
            "d05_whole_phi_max": c05["whole_phi_max"],
            "d10_whole_phi_max": c10["whole_phi_max"],
            "d05_whole_phi_mean_pos": c05["whole_phi_mean_pos"],
            "d10_whole_phi_mean_pos": c10["whole_phi_mean_pos"],
        }
    h3_ok = (len(h3_subcore_rules) >= 2) and (len(h3_max_lower_rules) == 3)
    verdicts["H3"] = {
        "supported": h3_ok,
        "verdict": "S" if h3_ok else "R",
        "details": {
            "subcore_rules": h3_subcore_rules,
            "lower_max_rules": h3_max_lower_rules,
            "by_rule": h3_details,
        },
    }

    # H4: At (d=0.0, v=0.0), whole_pos_states >= 8 (50%) in 3/3 rules AND mean_pos_phi4 > (1.0, 0.0)
    h4_details = {}
    h4_ok = True
    for r in RULES:
        c00 = by_key[(r, 0.0, 0.0)]
        c10 = by_key[(r, 1.0, 0.0)]
        ok = (c00["whole_pos_states"] >= 8) and (
            c00["whole_phi_mean_pos"] > c10["whole_phi_mean_pos"]
        )
        h4_ok = h4_ok and ok
        h4_details[r] = {
            "d0_v0_whole_pos_states": c00["whole_pos_states"],
            "d0_v0_whole_phi_max": c00["whole_phi_max"],
            "d0_v0_whole_phi_mean_pos": c00["whole_phi_mean_pos"],
            "d0_v0_hapc_unique_rate": c00["hapc_unique_rate"],
            "d1_v0_whole_phi_mean_pos": c10["whole_phi_mean_pos"],
        }
    verdicts["H4"] = {"supported": h4_ok, "verdict": "S" if h4_ok else "R", "details": h4_details}

    # H5: Across (d in {0.6, 0.8, 1.0}, v in {0.1, 0.2, 0.3}), MAJ mean apc_unique_rate >= XOR + 0.20
    sub_ds = (0.6, 0.8, 1.0)
    sub_vs = (0.1, 0.2, 0.3)
    mean_apc = {}
    for r in RULES:
        vals = [by_key[(r, d, v)]["apc_unique_rate"] for d in sub_ds for v in sub_vs]
        mean_apc[r] = float(np.mean(vals))
    h5_diff = mean_apc["MAJ"] - mean_apc["XOR"]
    h5_ok = h5_diff >= 0.20
    verdicts["H5"] = {
        "supported": h5_ok,
        "verdict": "S" if h5_ok else "R",
        "details": {
            "mean_apc_unique_rate": mean_apc,
            "maj_minus_xor": h5_diff,
        },
    }

    # H6: At least 2 distinct PyPhi upstream anomalies reproduced
    h6_ok = len(audit["issues"]) >= 2
    verdicts["H6"] = {
        "supported": h6_ok,
        "verdict": "S" if h6_ok else "R",
        "details": {
            "num_issues": len(audit["issues"]),
            "issue_ids": [x["id"] for x in audit["issues"]],
        },
    }

    return verdicts


def run_quick() -> None:
    t0 = time.perf_counter()
    # Deterministic quick slice: controls + key boundary points
    quick_points = (
        (0.0, 1.0),
        (1.0, 0.0),
        (0.0, 0.0),
        (0.5, 1.0),
        (1.0, 1.0),
        (1.0, 0.1),
    )
    tasks = [{"rule": r, "d": d, "v": v} for r in RULES for (d, v) in quick_points]
    cells = [evaluate_cell(t) for t in tasks]
    by_key = {(c["rule"], c["d"], c["v"]): c for c in cells}

    decoupled = {
        r: evaluate_cell({"rule": r, "d": 0.5, "v": 0.5, "decoupled_c": True})
        for r in RULES
    }
    audit = run_pyphi_audit(quick=True)
    controls = check_controls(
        by_key, decoupled, audit["probes"]["permutation_invariance_d05_v05"]
    )

    elapsed = time.perf_counter() - t0
    print(f"C1 human-only vs full-AI symmetry (max_diff={controls['C1']['max_pos_triad_diff']:.2e}): {'PASS' if controls['C1']['pass'] else 'FAIL'}")
    print(f"C2 decoupled C control (max_whole={controls['C2']['max_whole_phi']:.2e}, c_incl={controls['C2']['max_c_inclusion']:.2f}): {'PASS' if controls['C2']['pass'] else 'FAIL'}")
    print(f"C3 node-relabeling invariance (max_pos_diff={controls['C3']['max_pos_perm_diff']:.2e}): {'PASS' if controls['C3']['pass'] else 'FAIL'}")
    for r in RULES:
        c00 = by_key[(r, 0.0, 0.0)]
        c05 = by_key[(r, 0.5, 1.0)]
        c10 = by_key[(r, 1.0, 1.0)]
        c1v01 = by_key[(r, 1.0, 0.1)]
        c1v0 = by_key[(r, 1.0, 0.0)]
        print(
            f"RULE={r} "
            f"d1v0_apc={c1v0['apc_unique_rate']:.3f} "
            f"d1v01_H={c1v01['h_in_top_any_rate']:.3f} "
            f"d05v1_phi4max={c05['whole_phi_max']:.6f} "
            f"d1v1_phi4max={c10['whole_phi_max']:.6f} "
            f"d0v0_pos={c00['whole_pos_states']}/16 "
            f"d0v0_phi4max={c00['whole_phi_max']:.6f}"
        )
    print(f"PYPHI_AUDIT issues={len(audit['issues'])} ids={','.join(x['id'] for x in audit['issues'])}")
    print(f"QUICK OK ({elapsed:.2f}s)")


def run_full(jobs: int = 2) -> None:
    t0 = time.perf_counter()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # 147 main grid cells + 9 extra near-rubber-stamp ladder cells (v=1e-6, 1e-4, 1e-2 at d=1.0) + 3 decoupled C controls
    main_tasks = [
        {"rule": r, "d": d, "v": v, "kind": "grid"}
        for r in RULES
        for d in D_GRID
        for v in V_GRID
    ]
    ladder_tasks = [
        {"rule": r, "d": 1.0, "v": v, "kind": "ladder"}
        for r in RULES
        for v in (1e-6, 1e-4, 1e-2)
    ]
    decoupled_tasks = [
        {"rule": r, "d": 0.5, "v": 0.5, "decoupled_c": True, "kind": "control_c2"}
        for r in RULES
    ]
    all_tasks = main_tasks + ladder_tasks + decoupled_tasks

    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(evaluate_cell, all_tasks))
    else:
        results = [evaluate_cell(t) for t in all_tasks]

    main_cells = results[: len(main_tasks)]
    ladder_cells = results[len(main_tasks) : len(main_tasks) + len(ladder_tasks)]
    decoupled_list = results[len(main_tasks) + len(ladder_tasks) :]

    by_key = {(c["rule"], c["d"], c["v"]): c for c in main_cells}
    decoupled_cells = {c["rule"]: c for c in decoupled_list}

    audit = run_pyphi_audit(quick=False)
    controls = check_controls(
        by_key, decoupled_cells, audit["probes"]["permutation_invariance_d05_v05"]
    )
    verdicts = score_hypotheses(by_key, audit)

    # Aggregate negative sia.phi stats across full 147-cell sweep
    total_sia_calls = len(main_cells) * 16 * len(NONTRIVIAL_SUBSETS)
    total_neg_sia = sum(c["neg_sia_count"] for c in main_cells)
    cells_with_neg = sum(1 for c in main_cells if c["neg_sia_count"] > 0)
    worst_neg_sia = min(c["min_neg_sia"] for c in main_cells)
    total_tie_states = sum(c["tie_state_count"] for c in main_cells)

    audit["sweep_totals"] = {
        "main_cells": len(main_cells),
        "total_sia_calls": total_sia_calls,
        "total_neg_sia_calls": total_neg_sia,
        "cells_with_neg_sia": cells_with_neg,
        "worst_neg_sia": worst_neg_sia,
        "total_tie_states": total_tie_states,
    }

    # Save CSV
    csv_cols = [
        "kind",
        "rule",
        "d",
        "v",
        "cm_edges",
        "h_out_degree",
        "pos_system_states",
        "whole_phi_max",
        "whole_phi_min",
        "whole_phi_mean_pos",
        "whole_phi_mean_clamped",
        "whole_pos_states",
        "whole_neg_states",
        "apc_phi_max",
        "apc_phi_mean_pos",
        "hpc_phi_max",
        "hpc_phi_mean_pos",
        "h_in_top_any_rate",
        "h_in_top_all_rate",
        "apc_unique_rate",
        "hpc_unique_rate",
        "hapc_unique_rate",
        "tie_state_count",
        "neg_sia_count",
        "min_neg_sia",
    ]
    csv_path = RESULTS_DIR / "grid_results.csv"
    with csv_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_cols)
        w.writeheader()
        for kind, grp in (("grid", main_cells), ("ladder", ladder_cells)):
            for c in grp:
                row = {"kind": kind}
                for col in csv_cols[1:]:
                    row[col] = c[col]
                w.writerow(row)

    elapsed = time.perf_counter() - t0
    summary = {
        "study": "asymmetric_agency_automation_n4",
        "elapsed_s": elapsed,
        "jobs": jobs,
        "eps": DEFAULT_EPS,
        "grid_shape": {"rules": list(RULES), "d": list(D_GRID), "v": list(V_GRID)},
        "total_cells_evaluated": len(all_tasks),
        "total_main_sia_calls": total_sia_calls,
        "controls": controls,
        "verdicts": verdicts,
        "sweep_totals": audit["sweep_totals"],
        "ladder_summary": [
            {
                "rule": c["rule"],
                "v": c["v"],
                "whole_phi_max": c["whole_phi_max"],
                "whole_pos_states": c["whole_pos_states"],
                "h_in_top_any_rate": c["h_in_top_any_rate"],
                "apc_unique_rate": c["apc_unique_rate"],
                "neg_sia_count": c["neg_sia_count"],
                "min_neg_sia": c["min_neg_sia"],
            }
            for c in ladder_cells
        ],
    }

    (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    tally = ", ".join(f"{k} {v['verdict']}" for k, v in verdicts.items())
    print(f"FULL RUN COMPLETE in {elapsed:.1f}s ({len(all_tasks)} cells, {total_sia_calls} main sia calls)")
    print(f"Controls: C1={'PASS' if controls['C1']['pass'] else 'FAIL'}, C2={'PASS' if controls['C2']['pass'] else 'FAIL'}, C3={'PASS' if controls['C3']['pass'] else 'FAIL'}")
    print(f"Tally: {tally}")
    print(f"PyPhi issues found: {len(audit['issues'])} ({', '.join(x['id'] for x in audit['issues'])})")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--quick", action="store_true")
    args = ap.parse_args()
    if args.quick:
        run_quick()
    else:
        run_full(jobs=min(max(args.jobs, 1), 2))


if __name__ == "__main__":
    main()
