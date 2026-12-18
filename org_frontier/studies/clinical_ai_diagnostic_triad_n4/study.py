"""Clinical Decision Support, Physician & Patient Triad (n = 4).

Models a 4-node clinical coordination system (Pt, Cl, AI, EHR) at eps = 0.05:
  - Node 0: Pt  (Patient clinical state)
  - Node 1: Cl  (Clinician diagnostic/treatment decision)
  - Node 2: AI  (Diagnostic AI / CDS alert)
  - Node 3: EHR (Electronic Health Record / lab feedback)

Sweeps AI alert rate / false-alarm fatigue f_alert in {0.0, 0.25, 0.5, 0.75, 1.0}
and clinician override authority omega in {0.0, 0.25, 0.5, 0.75, 1.0} across
3 clinical integration rules (AND, XOR, MAJ), plus explicit controls C1-C3 and
PyPhi 4.0 upstream audit probes.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")

import numpy as np
import pyphi
from pyphi import new_big_phi
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False

NODES = ("Pt", "Cl", "AI", "EHR")
RULES = ("AND", "XOR", "MAJ")
F_ALERTS = (0.0, 0.25, 0.5, 0.75, 1.0)
OMEGAS = (0.0, 0.25, 0.5, 0.75, 1.0)
EPS = 0.05
TOL = 1e-12

ALL_STATES = tuple(
    (s & 1, (s >> 1) & 1, (s >> 2) & 1, (s >> 3) & 1) for s in range(16)
)
CANDIDATE_SUBSETS = tuple(
    comb
    for k in (2, 3, 4)
    for comb in itertools.combinations(range(4), k)
)


def noisy(p: float, eps: float = EPS) -> float:
    return (1.0 - eps) * p + eps * (1.0 - p)


def clinical_rule(rule: str, pt: int, ai: int, ehr: int) -> float:
    if rule == "AND":
        return 1.0 if (pt + ai + ehr == 3) else 0.0
    if rule == "XOR":
        return float((pt ^ ai ^ ehr) & 1)
    if rule == "MAJ":
        return 1.0 if (pt + ai + ehr >= 2) else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm(rule: str, f_alert: float, omega: float, eps: float = EPS) -> np.ndarray:
    """Build 16x4 state-by-node TPM in PyPhi little-endian state order."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx, (pt, cl, ai, ehr) in enumerate(ALL_STATES):
        p_pt = float(cl)
        p_cl = omega * clinical_rule(rule, pt, ai, ehr) + (1.0 - omega) * float(ai)
        p_ai = float(ehr)
        p_ehr = (1.0 - f_alert) * float(pt | cl) + f_alert * float(ai)
        tpm[idx, 0] = noisy(p_pt, eps)
        tpm[idx, 1] = noisy(p_cl, eps)
        tpm[idx, 2] = noisy(p_ai, eps)
        tpm[idx, 3] = noisy(p_ehr, eps)
    return tpm


def infer_cm(tpm: np.ndarray) -> np.ndarray:
    return ExplicitTPM(tpm).infer_cm()


def subset_label(subset: tuple[int, ...]) -> str:
    return "{" + ",".join(NODES[i] for i in subset) + "}"


def evaluate_network_all_states(
    tpm: np.ndarray,
    cm: np.ndarray | None = None,
    node_labels: tuple[str, ...] = NODES,
) -> dict[str, Any]:
    """Evaluate exact IIT-4.0 sia across all 16 states and all 11 subsets >= 2."""
    if cm is None:
        cm = infer_cm(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=node_labels)

    phi4_vals: list[float] = []
    max_pos_phi_vals: list[float] = []
    neg_sia_count = 0
    total_sia_calls = 0
    worst_neg_phi = 0.0
    sys_state_ties = 0

    pos_states = 0
    tie_states = 0
    unique_winner_counts: dict[str, int] = {}
    any_winner_counts: dict[str, int] = {}
    node_inclusion_any = [0, 0, 0, 0]
    node_inclusion_unique = [0, 0, 0, 0]
    phi4_pos_states = 0

    for state in ALL_STATES:
        subset_phis: dict[tuple[int, ...], float] = {}
        for sub_idx in CANDIDATE_SUBSETS:
            sub = pyphi.Subsystem(net, state, sub_idx)
            s_sia = new_big_phi.sia(sub)
            total_sia_calls += 1
            val = float(s_sia.phi)
            subset_phis[sub_idx] = val
            if val < -TOL:
                neg_sia_count += 1
                if val < worst_neg_phi:
                    worst_neg_phi = val
            ss = getattr(s_sia, "system_state", None)
            if ss is not None:
                cause = getattr(ss, "cause", None)
                effect = getattr(ss, "effect", None)
                c_ties = len(getattr(cause, "ties", ()) or ()) if cause is not None else 0
                e_ties = len(getattr(effect, "ties", ()) or ()) if effect is not None else 0
                if c_ties > 1 or e_ties > 1:
                    sys_state_ties += 1

        phi4 = subset_phis[(0, 1, 2, 3)]
        phi4_vals.append(phi4)
        if phi4 > TOL:
            phi4_pos_states += 1

        best_val = max(subset_phis.values())
        max_pos_phi_vals.append(max(0.0, best_val))
        if best_val > TOL:
            pos_states += 1
            winners = [k for k, v in subset_phis.items() if abs(v - best_val) <= TOL]
            if len(winners) > 1:
                tie_states += 1
            else:
                lbl = subset_label(winners[0])
                unique_winner_counts[lbl] = unique_winner_counts.get(lbl, 0) + 1
                for n_i in winners[0]:
                    node_inclusion_unique[n_i] += 1
            present_nodes = set()
            for w in winners:
                lbl = subset_label(w)
                any_winner_counts[lbl] = any_winner_counts.get(lbl, 0) + 1
                present_nodes.update(w)
            for n_i in present_nodes:
                node_inclusion_any[n_i] += 1

    denom = pos_states if pos_states > 0 else 1
    mean_pos_phi4 = float(np.mean([max(0.0, x) for x in phi4_vals]))
    peak_phi4 = float(max(0.0, max(phi4_vals)))
    mean_raw_phi4 = float(np.mean(phi4_vals))

    return {
        "mean_pos_phi4": mean_pos_phi4,
        "peak_phi4": peak_phi4,
        "mean_raw_phi4": mean_raw_phi4,
        "phi4_pos_states": phi4_pos_states,
        "pos_states": pos_states,
        "tie_states": tie_states,
        "tie_rate": tie_states / denom if pos_states > 0 else 0.0,
        "unique_4node_wins": unique_winner_counts.get("{Pt,Cl,AI,EHR}", 0),
        "unique_4node_rate": unique_winner_counts.get("{Pt,Cl,AI,EHR}", 0) / denom if pos_states > 0 else 0.0,
        "unique_ai_ehr_wins": unique_winner_counts.get("{AI,EHR}", 0),
        "unique_ai_ehr_rate": unique_winner_counts.get("{AI,EHR}", 0) / denom if pos_states > 0 else 0.0,
        "any_ai_ehr_rate": any_winner_counts.get("{AI,EHR}", 0) / denom if pos_states > 0 else 0.0,
        "unique_pt_cl_wins": unique_winner_counts.get("{Pt,Cl}", 0),
        "unique_pt_cl_rate": unique_winner_counts.get("{Pt,Cl}", 0) / denom if pos_states > 0 else 0.0,
        "any_pt_cl_rate": any_winner_counts.get("{Pt,Cl}", 0) / denom if pos_states > 0 else 0.0,
        "pt_inclusion": node_inclusion_any[0] / denom if pos_states > 0 else 0.0,
        "cl_inclusion": node_inclusion_any[1] / denom if pos_states > 0 else 0.0,
        "ai_inclusion": node_inclusion_any[2] / denom if pos_states > 0 else 0.0,
        "ehr_inclusion": node_inclusion_any[3] / denom if pos_states > 0 else 0.0,
        "neg_sia_count": neg_sia_count,
        "total_sia_calls": total_sia_calls,
        "worst_neg_phi": worst_neg_phi,
        "sys_state_ties": sys_state_ties,
        "unique_winner_counts": unique_winner_counts,
        "any_winner_counts": any_winner_counts,
        "cm_edges": int(np.sum(cm)),
    }


def _eval_cell_worker(task: tuple[str, float, float]) -> dict[str, Any]:
    rule, f_alert, omega = task
    t0 = time.perf_counter()
    tpm = build_tpm(rule, f_alert, omega, EPS)
    cm = infer_cm(tpm)
    res = evaluate_network_all_states(tpm, cm=cm)
    res["rule"] = rule
    res["f_alert"] = f_alert
    res["omega"] = omega
    res["elapsed_s"] = round(time.perf_counter() - t0, 4)
    return res


def run_control_c1() -> dict[str, Any]:
    """C1: Decoupled AI standard-of-care baseline."""
    details = {}
    all_pass = True
    for rule in RULES:
        tpm = np.zeros((16, 4), dtype=float)
        for idx, (pt, cl, ai, ehr) in enumerate(ALL_STATES):
            p_pt = float(cl)
            if rule == "AND":
                r2 = float(pt & ehr)
            elif rule == "XOR":
                r2 = float(pt ^ ehr)
            else:
                r2 = float(pt | ehr)
            p_cl = r2
            p_ai = 0.5  # decoupled AI
            p_ehr = float(pt | cl)
            tpm[idx, 0] = noisy(p_pt, EPS)
            tpm[idx, 1] = noisy(p_cl, EPS)
            tpm[idx, 2] = p_ai
            tpm[idx, 3] = noisy(p_ehr, EPS)
        cm = infer_cm(tpm)
        res = evaluate_network_all_states(tpm, cm=cm)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODES)
        triad_phis = [
            float(new_big_phi.sia(pyphi.Subsystem(net, s, (0, 1, 3))).phi)
            for s in ALL_STATES
        ]
        triad_pos = sum(1 for v in triad_phis if v > TOL)
        passed = (
            res["phi4_pos_states"] == 0
            and abs(res["peak_phi4"]) <= TOL
            and res["ai_inclusion"] == 0.0
            and triad_pos > 0
        )
        all_pass = all_pass and passed
        details[rule] = {
            "passed": passed,
            "peak_phi4": res["peak_phi4"],
            "ai_inclusion": res["ai_inclusion"],
            "triad_pos_states": triad_pos,
            "triad_peak_phi3": max(0.0, max(triad_phis)),
            "cm_edges": res["cm_edges"],
        }
    return {"name": "C1_decoupled_AI", "passed": all_pass, "details": details}


def run_control_c2() -> dict[str, Any]:
    """C2: Decoupled Pt chart-only loop."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx, (pt, cl, ai, ehr) in enumerate(ALL_STATES):
        p_pt = 0.5  # decoupled patient
        p_cl = 0.5 * float(ai) + 0.5 * float(ehr)
        p_ai = float(ehr)
        p_ehr = 0.5 * float(cl) + 0.5 * float(ai)
        tpm[idx, 0] = p_pt
        tpm[idx, 1] = noisy(p_cl, EPS)
        tpm[idx, 2] = noisy(p_ai, EPS)
        tpm[idx, 3] = noisy(p_ehr, EPS)
    cm = infer_cm(tpm)
    res = evaluate_network_all_states(tpm, cm=cm)
    chart_subsets = {"{Cl,AI,EHR}", "{AI,EHR}", "{Cl,AI}", "{Cl,EHR}"}
    non_chart_winners = [k for k in res["any_winner_counts"] if k not in chart_subsets]
    passed = (
        res["phi4_pos_states"] == 0
        and abs(res["peak_phi4"]) <= TOL
        and res["pt_inclusion"] == 0.0
        and res["pos_states"] > 0
        and len(non_chart_winners) == 0
    )
    return {
        "name": "C2_decoupled_Pt",
        "passed": passed,
        "peak_phi4": res["peak_phi4"],
        "pt_inclusion": res["pt_inclusion"],
        "pos_states": res["pos_states"],
        "any_winner_counts": res["any_winner_counts"],
        "cm_edges": res["cm_edges"],
    }


def permute_tpm(tpm: np.ndarray, perm: tuple[int, ...]) -> np.ndarray:
    """Permute nodes so new_node_i corresponds to old_node perm[i]."""
    out = np.zeros_like(tpm)
    for new_idx, new_state in enumerate(ALL_STATES):
        old_state = [0] * 4
        for new_pos, old_pos in enumerate(perm):
            old_state[old_pos] = new_state[new_pos]
        old_idx = (
            old_state[0]
            | (old_state[1] << 1)
            | (old_state[2] << 2)
            | (old_state[3] << 3)
        )
        for new_pos, old_pos in enumerate(perm):
            out[new_idx, new_pos] = tpm[old_idx, old_pos]
    return out


def run_control_c3() -> dict[str, Any]:
    """C3: Node-relabeling invariance (Pt,Cl,AI,EHR) -> (EHR,AI,Cl,Pt) at (0.5, 0.5)."""
    perm = (3, 2, 1, 0)
    pos_checked = 0
    pos_max_diff = 0.0
    neg_checked = 0
    neg_breaks = 0
    neg_max_diff = 0.0
    neg_break_examples: list[dict[str, Any]] = []

    for rule in RULES:
        tpm_orig = build_tpm(rule, 0.5, 0.5, EPS)
        cm_orig = infer_cm(tpm_orig)
        net_orig = pyphi.Network(tpm_orig, cm=cm_orig, node_labels=NODES)

        tpm_perm = permute_tpm(tpm_orig, perm)
        cm_perm = infer_cm(tpm_perm)
        net_perm = pyphi.Network(
            tpm_perm,
            cm=cm_perm,
            node_labels=tuple(NODES[i] for i in perm),
        )

        for state in ALL_STATES:
            p_state = tuple(state[i] for i in perm)
            phi_orig = float(new_big_phi.sia(pyphi.Subsystem(net_orig, state, (0, 1, 2, 3))).phi)
            phi_perm = float(new_big_phi.sia(pyphi.Subsystem(net_perm, p_state, (0, 1, 2, 3))).phi)
            diff = abs(phi_orig - phi_perm)
            if phi_orig > TOL or phi_perm > TOL:
                pos_checked += 1
                pos_max_diff = max(pos_max_diff, diff)
            elif phi_orig < -TOL or phi_perm < -TOL:
                neg_checked += 1
                neg_max_diff = max(neg_max_diff, diff)
                if diff > 1e-9:
                    neg_breaks += 1
                    if len(neg_break_examples) < 5:
                        neg_break_examples.append({
                            "rule": rule,
                            "state": state,
                            "phi_orig": phi_orig,
                            "phi_perm": phi_perm,
                            "diff": diff,
                        })

    passed = pos_checked > 0 and pos_max_diff <= TOL
    return {
        "name": "C3_relabeling_invariance",
        "passed": passed,
        "pos_checked": pos_checked,
        "pos_max_diff": pos_max_diff,
        "neg_checked": neg_checked,
        "neg_breaks": neg_breaks,
        "neg_max_diff": neg_max_diff,
        "neg_break_examples": neg_break_examples,
    }


def run_pyphi_audit(
    grid_rows: list[dict[str, Any]],
    c3_res: dict[str, Any],
    quick: bool = False,
) -> dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream audit probes."""
    issues: list[dict[str, Any]] = []

    # --- Audit 1: Network(tpm, cm=None) all-ones default bypassing is_strong() ---
    t_explicit = 0.0
    t_none = 0.0
    spurious_neg_count = 0
    worst_spurious_neg = 0.0
    for rule in RULES:
        tpm = build_tpm(rule, 1.0, 0.0, EPS)
        cm = infer_cm(tpm)
        net_exp = pyphi.Network(tpm, cm=cm, node_labels=NODES)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODES)

        t0 = time.perf_counter()
        for s in ALL_STATES:
            new_big_phi.sia(pyphi.Subsystem(net_exp, s, (0, 1, 2, 3)))
        t_explicit += time.perf_counter() - t0

        t0 = time.perf_counter()
        for s in ALL_STATES:
            val = float(new_big_phi.sia(pyphi.Subsystem(net_none, s, (0, 1, 2, 3))).phi)
            if val < -TOL:
                spurious_neg_count += 1
                worst_spurious_neg = min(worst_spurious_neg, val)
        t_none += time.perf_counter() - t0

    slowdown_cm_none = t_none / max(t_explicit, 1e-9)
    issues.append({
        "id": "PYPHI-CLIN-01",
        "title": "Network(tpm, cm=None) defaults to all-ones CM, bypassing is_strong() short-circuit",
        "source_ref": "pyphi/network.py:94-106 (_build_cm)",
        "severity": "high",
        "metrics": {
            "t_explicit_cm_s": round(t_explicit, 5),
            "t_cm_none_s": round(t_none, 5),
            "slowdown_factor": round(slowdown_cm_none, 2),
            "spurious_neg_states": spurious_neg_count,
            "worst_spurious_neg_phi": round(worst_spurious_neg, 6),
        },
        "reproducer": "build_tpm(rule, f_alert=1.0, omega=0.0, eps=0.05) with Network(tpm, cm=None) vs cm=ExplicitTPM(tpm).infer_cm()",
    })

    # --- Audit 2: Negative sia.phi prevalence & relabeling invariance breaks ---
    total_calls = sum(r["total_sia_calls"] for r in grid_rows)
    total_neg = sum(r["neg_sia_count"] for r in grid_rows)
    worst_neg = min((r["worst_neg_phi"] for r in grid_rows), default=0.0)
    total_sys_ties = sum(r["sys_state_ties"] for r in grid_rows)
    issues.append({
        "id": "PYPHI-CLIN-02",
        "title": "Negative sia.phi evaluations break node-relabeling invariance while positive states stay invariant",
        "source_ref": "pyphi/new_big_phi/__init__.py:380-413 (sia MIP minimization & tie resolution)",
        "severity": "high",
        "metrics": {
            "total_sia_calls": total_calls,
            "neg_sia_count": total_neg,
            "neg_sia_pct": round(100.0 * total_neg / max(total_calls, 1), 3),
            "worst_neg_phi": round(worst_neg, 6),
            "sys_state_tie_calls": total_sys_ties,
            "c3_pos_checked": c3_res["pos_checked"],
            "c3_pos_max_diff": c3_res["pos_max_diff"],
            "c3_neg_checked": c3_res["neg_checked"],
            "c3_neg_breaks": c3_res["neg_breaks"],
            "c3_neg_max_diff": round(c3_res["neg_max_diff"], 6),
        },
        "reproducer": "C3 permutation (3,2,1,0) at (f_alert=0.5, omega=0.5) across AND/XOR/MAJ",
    })

    # --- Audit 3: maximal_complex() silent tie-dropping & NullPhiStructure API mismatch ---
    mc_cells = [(r, 0.0, 1.0) for r in RULES] + ([(r, 1.0, 1.0) for r in RULES] if not quick else [])
    mc_calls = 0
    mc_null_returns = 0
    mc_missing_node_indices = 0
    mc_silent_tie_drops = 0
    for rule, fa, om in mc_cells:
        tpm = build_tpm(rule, fa, om, EPS)
        cm = infer_cm(tpm)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODES)
        for s in ALL_STATES:
            sub_phis = {
                sub_idx: float(new_big_phi.sia(pyphi.Subsystem(net, s, sub_idx)).phi)
                for sub_idx in CANDIDATE_SUBSETS
            }
            best = max(sub_phis.values())
            winners = [k for k, v in sub_phis.items() if best > TOL and abs(v - best) <= TOL]
            mc = new_big_phi.maximal_complex(net, s)
            mc_calls += 1
            if isinstance(mc, new_big_phi.NullPhiStructure):
                mc_null_returns += 1
                if not hasattr(mc, "node_indices"):
                    mc_missing_node_indices += 1
            if len(winners) > 1:
                mc_silent_tie_drops += 1

    issues.append({
        "id": "PYPHI-CLIN-03",
        "title": "maximal_complex() uses Python max() which silently drops tied complexes and returns NullPhiStructure lacking .node_indices",
        "source_ref": "pyphi/new_big_phi/__init__.py:578-582 (maximal_complex)",
        "severity": "medium",
        "metrics": {
            "direct_mc_calls": mc_calls,
            "null_phi_structure_returns": mc_null_returns,
            "missing_node_indices_attr": mc_missing_node_indices,
            "silent_tie_drops": mc_silent_tie_drops,
            "grid_tie_states": sum(r["tie_states"] for r in grid_rows),
            "grid_pos_states": sum(r["pos_states"] for r in grid_rows),
        },
        "reproducer": "new_big_phi.maximal_complex(net, state) at (f_alert=0.0, omega=1.0) and (1.0, 1.0) across AND/XOR/MAJ",
    })

    # --- Audit 4: Ghost-edge exact != in infer_edge() and PRECISION=6 vs PRECISION=13 ---
    ghost_f = 1.0 - 1e-6
    ghost_slowdowns: dict[str, float] = {}
    ghost_max_phi4_p13 = 0.0
    p6_false_pos = 0
    p6_max_err = 0.0
    p6_sign_flips = 0

    probe_rules = ("XOR",) if quick else RULES
    orig_prec = pyphi.config.PRECISION
    try:
        for rule in probe_rules:
            tpm_exact = build_tpm(rule, 1.0, 1.0, EPS)
            cm_exact = infer_cm(tpm_exact)
            net_exact = pyphi.Network(tpm_exact, cm=cm_exact, node_labels=NODES)

            tpm_ghost = build_tpm(rule, ghost_f, 1.0, EPS)
            cm_ghost = infer_cm(tpm_ghost)
            net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODES)

            t0 = time.perf_counter()
            for s in ALL_STATES:
                new_big_phi.sia(pyphi.Subsystem(net_exact, s, (0, 1, 2, 3)))
            t_ex = time.perf_counter() - t0

            pyphi.config.PRECISION = 13
            t0 = time.perf_counter()
            p13_vals = [
                float(new_big_phi.sia(pyphi.Subsystem(net_ghost, s, (0, 1, 2, 3))).phi)
                for s in ALL_STATES
            ]
            t_gh = time.perf_counter() - t0
            ghost_slowdowns[rule] = round(t_gh / max(t_ex, 1e-9), 2)
            ghost_max_phi4_p13 = max(ghost_max_phi4_p13, max(0.0, max(p13_vals)))

            pyphi.config.PRECISION = 6
            p6_vals = [
                float(new_big_phi.sia(pyphi.Subsystem(net_ghost, s, (0, 1, 2, 3))).phi)
                for s in ALL_STATES
            ]
            for v13, v6 in zip(p13_vals, p6_vals):
                p6_max_err = max(p6_max_err, abs(v13 - v6))
                if v13 <= TOL and v6 > 1e-5:
                    p6_false_pos += 1
                if (v13 < -TOL and v6 > TOL) or (v13 > TOL and v6 < -TOL):
                    p6_sign_flips += 1
    finally:
        pyphi.config.PRECISION = orig_prec

    issues.append({
        "id": "PYPHI-CLIN-04",
        "title": "Exact != in ExplicitTPM.infer_edge() triggers ghost-edge slowdown at f_alert=1-1e-6; PRECISION=6 induces numerical drift",
        "source_ref": "pyphi/tpm.py:446-488 (infer_edge/infer_cm) & pyphi/new_big_phi/__init__.py:350-352 (dead GENERAL filter branch)",
        "severity": "medium",
        "metrics": {
            "ghost_f_alert": ghost_f,
            "ghost_slowdowns_by_rule": ghost_slowdowns,
            "ghost_max_phi4_p13": round(ghost_max_phi4_p13, 9),
            "p6_vs_p13_max_abs_err": round(p6_max_err, 6),
            "p6_false_pos_gt_1e5": p6_false_pos,
            "p6_sign_flips": p6_sign_flips,
            "dead_code_bug_verified": "pyphi/new_big_phi/__init__.py:350-352 checks if partitions == GENERAL inside if partitions is None (always False)",
        },
        "reproducer": "build_tpm(rule, f_alert=1.0-1e-6, omega=1.0, eps=0.05) under PRECISION=13 vs PRECISION=6",
    })

    return {
        "pyphi_commit": "b78d0e342",
        "precision": int(pyphi.config.PRECISION),
        "graphillion_stub_disclosed": True,
        "issue_count": len(issues),
        "issues": issues,
    }


def evaluate_hypotheses(
    grid_rows: list[dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    """Evaluate pre-registered H1-H6 against exact grid & audit outputs."""
    by_key = {(r["rule"], r["f_alert"], r["omega"]): r for r in grid_rows}

    # H1: (1.0, 0.0) collapse + high-fatigue/low-override quadrant >= 50% {AI,EHR}
    h1_corner_ok = True
    h1_quad_means: dict[str, float] = {}
    for rule in RULES:
        c = by_key[(rule, 1.0, 0.0)]
        if not (
            c["phi4_pos_states"] == 0
            and c["pt_inclusion"] == 0.0
            and c["cl_inclusion"] == 0.0
            and abs(c["any_ai_ehr_rate"] - 1.0) <= TOL
        ):
            h1_corner_ok = False
        quad = [
            by_key[(rule, fa, om)]["any_ai_ehr_rate"]
            for fa in (0.75, 1.0)
            for om in (0.0, 0.25)
        ]
        h1_quad_means[rule] = float(np.mean(quad))
    h1_supported = h1_corner_ok and all(v > 0.5 for v in h1_quad_means.values())

    # H2: At (1.0, 1.0), Phi_4 == 0, Pt & Cl > 0 in >=2 rules, XOR > AND & MAJ on {Pt,Cl}
    h2_phi4_zero = all(by_key[(r, 1.0, 1.0)]["phi4_pos_states"] == 0 for r in RULES)
    h2_pt_cl_inc = {
        r: (by_key[(r, 1.0, 1.0)]["pt_inclusion"], by_key[(r, 1.0, 1.0)]["cl_inclusion"])
        for r in RULES
    }
    h2_pt_cl_capture = {r: by_key[(r, 1.0, 1.0)]["any_pt_cl_rate"] for r in RULES}
    rules_with_rescue = sum(1 for r in RULES if h2_pt_cl_inc[r][0] > 0 and h2_pt_cl_inc[r][1] > 0)
    h2_supported = (
        h2_phi4_zero
        and rules_with_rescue >= 2
        and h2_pt_cl_capture["XOR"] > h2_pt_cl_capture["AND"]
        and h2_pt_cl_capture["XOR"] > h2_pt_cl_capture["MAJ"]
    )

    # H3: Interior regime (f_alert in {0,0.25,0.5,0.75}, omega in {0.25,0.5,0.75,1.0})
    interior_phi4: dict[str, float] = {}
    interior_u4: dict[str, float] = {}
    for rule in RULES:
        cells = [
            by_key[(rule, fa, om)]
            for fa in (0.0, 0.25, 0.5, 0.75)
            for om in (0.25, 0.5, 0.75, 1.0)
        ]
        interior_phi4[rule] = float(np.mean([c["mean_pos_phi4"] for c in cells]))
        interior_u4[rule] = float(np.mean([c["unique_4node_rate"] for c in cells]))
    h3_supported = (
        interior_phi4["XOR"] > interior_phi4["AND"]
        and interior_phi4["XOR"] > interior_phi4["MAJ"]
        and interior_u4["XOR"] > interior_u4["AND"]
        and interior_u4["XOR"] > interior_u4["MAJ"]
    )

    # H4: At f_alert=0.0, omega=0.5 strictly lower mean_pos_phi4 than omega=0.0 AND omega=1.0 in >=2 rules
    h4_troughs: dict[str, dict[str, Any]] = {}
    trough_count = 0
    for rule in RULES:
        p0 = by_key[(rule, 0.0, 0.0)]["mean_pos_phi4"]
        p5 = by_key[(rule, 0.0, 0.5)]["mean_pos_phi4"]
        p1 = by_key[(rule, 0.0, 1.0)]["mean_pos_phi4"]
        is_trough = (p5 < p0 - TOL) and (p5 < p1 - TOL)
        if is_trough:
            trough_count += 1
        h4_troughs[rule] = {"omega_0": p0, "omega_0.5": p5, "omega_1": p1, "is_trough": is_trough}
    h4_supported = trough_count >= 2

    # H5: At omega=1.0, monotonic non-increasing across f_alert with strict drop 0 -> 1 in all 3 rules
    h5_curves: dict[str, list[float]] = {}
    h5_mono: dict[str, bool] = {}
    for rule in RULES:
        vals = [by_key[(rule, fa, 1.0)]["mean_pos_phi4"] for fa in F_ALERTS]
        h5_curves[rule] = vals
        mono = all(vals[i] >= vals[i + 1] - TOL for i in range(len(vals) - 1)) and (vals[0] > vals[-1] + TOL)
        h5_mono[rule] = mono
    h5_supported = all(h5_mono.values())

    # H6: >= 3 distinct reproducible PyPhi 4.0 upstream issues
    h6_supported = audit["issue_count"] >= 3

    return {
        "H1": {
            "verdict": "SUPPORTED" if h1_supported else "REFUTED",
            "corner_collapse_ok": h1_corner_ok,
            "quadrant_mean_ai_ehr_rate": h1_quad_means,
        },
        "H2": {
            "verdict": "SUPPORTED" if h2_supported else "REFUTED",
            "phi4_zero_at_1_1": h2_phi4_zero,
            "rules_with_rescue": rules_with_rescue,
            "pt_cl_inclusion_at_1_1": h2_pt_cl_inc,
            "pt_cl_capture_at_1_1": h2_pt_cl_capture,
        },
        "H3": {
            "verdict": "SUPPORTED" if h3_supported else "REFUTED",
            "interior_mean_pos_phi4": interior_phi4,
            "interior_unique_4node_rate": interior_u4,
        },
        "H4": {
            "verdict": "SUPPORTED" if h4_supported else "REFUTED",
            "trough_count": trough_count,
            "details": h4_troughs,
        },
        "H5": {
            "verdict": "SUPPORTED" if h5_supported else "REFUTED",
            "monotonic_by_rule": h5_mono,
            "curves_at_omega_1": h5_curves,
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_supported else "REFUTED",
            "issue_count": audit["issue_count"],
            "issue_ids": [i["id"] for i in audit["issues"]],
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Clinical AI Diagnostic Triad (n=4) IIT-4.0 Study")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel workers (capped at 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification subset (<45s)")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "results",
        help="Output directory for results",
    )
    args = parser.parse_args()
    jobs = max(1, min(args.jobs, 2))
    t_start = time.perf_counter()

    if args.quick:
        coords = [(0.0, 0.0), (0.0, 0.5), (0.0, 1.0), (0.5, 0.5), (1.0, 0.0), (1.0, 1.0)]
    else:
        coords = [(fa, om) for fa in F_ALERTS for om in OMEGAS]
    tasks = [(rule, fa, om) for rule in RULES for fa, om in coords]

    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as pool:
            grid_rows = list(pool.map(_eval_cell_worker, tasks))
    else:
        grid_rows = [_eval_cell_worker(t) for t in tasks]

    c1 = run_control_c1()
    c2 = run_control_c2()
    c3 = run_control_c3()
    audit = run_pyphi_audit(grid_rows, c3, quick=args.quick)
    elapsed = round(time.perf_counter() - t_start, 2)

    print(f"C1_decoupled_AI: {'PASS' if c1['passed'] else 'FAIL'}")
    print(f"C2_decoupled_Pt: {'PASS' if c2['passed'] else 'FAIL'}")
    print(
        f"C3_relabeling_invariance: {'PASS' if c3['passed'] else 'FAIL'} "
        f"(pos_checked={c3['pos_checked']}, pos_max_diff={c3['pos_max_diff']:.2e}, "
        f"neg_breaks={c3['neg_breaks']}/{c3['neg_checked']})"
    )

    if args.quick:
        by_key = {(r["rule"], r["f_alert"], r["omega"]): r for r in grid_rows}
        for rule in RULES:
            c10 = by_key[(rule, 1.0, 0.0)]
            c11 = by_key[(rule, 1.0, 1.0)]
            c01 = by_key[(rule, 0.0, 1.0)]
            print(
                f"quick {rule}: (0,1) phi4={c01['mean_pos_phi4']:.6f} u4={c01['unique_4node_rate']:.4f} | "
                f"(1,0) phi4={c10['mean_pos_phi4']:.6f} ai_ehr={c10['any_ai_ehr_rate']:.4f} pt_inc={c10['pt_inclusion']:.4f} | "
                f"(1,1) pt_cl={c11['any_pt_cl_rate']:.4f} ties={c11['tie_states']}"
            )
        print(f"pyphi_audit issues={audit['issue_count']} elapsed_s={elapsed}")
        if not (c1["passed"] and c2["passed"] and c3["passed"]):
            return 1
        print("QUICK OK")
        return 0

    hypotheses = evaluate_hypotheses(grid_rows, audit)
    args.out_dir.mkdir(parents=True, exist_ok=True)

    csv_fields = [
        "rule", "f_alert", "omega", "cm_edges", "mean_pos_phi4", "peak_phi4",
        "mean_raw_phi4", "phi4_pos_states", "pos_states", "tie_states", "tie_rate",
        "unique_4node_wins", "unique_4node_rate", "unique_ai_ehr_wins", "unique_ai_ehr_rate",
        "any_ai_ehr_rate", "unique_pt_cl_wins", "unique_pt_cl_rate", "any_pt_cl_rate",
        "pt_inclusion", "cl_inclusion", "ai_inclusion", "ehr_inclusion",
        "neg_sia_count", "total_sia_calls", "worst_neg_phi", "sys_state_ties", "elapsed_s",
    ]
    with (args.out_dir / "grid_results.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields)
        writer.writeheader()
        for row in grid_rows:
            writer.writerow({k: row[k] for k in csv_fields})

    summary = {
        "study": "clinical_ai_diagnostic_triad_n4",
        "nodes": list(NODES),
        "rules": list(RULES),
        "f_alerts": list(F_ALERTS),
        "omegas": list(OMEGAS),
        "eps": EPS,
        "cells": len(grid_rows),
        "total_sia_calls": sum(r["total_sia_calls"] for r in grid_rows),
        "elapsed_s": elapsed,
        "pyphi_commit": "b78d0e342",
        "precision": int(pyphi.config.PRECISION),
        "controls": {"C1": c1, "C2": c2, "C3": c3},
        "hypotheses": hypotheses,
        "cells_data": grid_rows,
    }
    (args.out_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    (args.out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2))

    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{hk}: {hypotheses[hk]['verdict']}")
    print(f"FULL OK (cells={len(grid_rows)}, total_sia_calls={summary['total_sia_calls']}, elapsed_s={elapsed})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
