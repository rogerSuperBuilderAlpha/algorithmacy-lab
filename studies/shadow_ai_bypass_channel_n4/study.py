#!/usr/bin/env python3
"""Exact IIT 4.0 study: Shadow AI & Unauthorized Bypass Channel (n = 4).

Nodes (little-endian bit index s = H + 2*A_off + 4*A_sh + 8*O):
  0: H          (Human operator)
  1: A_official (Sanctioned official AI with institutional oversight/audit loop)
  2: A_shadow   (Unsanctioned shadow AI adopted by H, feeding O directly)
  3: O          (Organizational outcome / decision node)

Parameters:
  p_shadow in {0.0, 0.25, 0.5, 0.75, 1.0}  (shadow AI bypass adoption strength)
  v        in {0.0, 0.25, 0.5, 0.75, 1.0}  (official audit visibility into A_shadow)
  rule     in {MAJ, OR, AND, XOR}
  eps      in {0.0, 0.05, 0.15}

Run full study:
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python studies/shadow_ai_bypass_channel_n4/study.py --jobs 2

Run fast CI check (< 45 s):
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python studies/shadow_ai_bypass_channel_n4/study.py --quick --jobs 2
"""

from __future__ import annotations

import argparse
import concurrent.futures
import copy
import csv
import hashlib
import itertools
import json
import math
import os
import pickle
import time
import warnings
from collections import Counter
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import exceptions as pyphi_exceptions
from pyphi import jsonify as pyphi_jsonify
from pyphi import new_big_phi
from pyphi import partition as pyphi_partition
from pyphi import validate as pyphi_validate

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

STUDY_DIR = Path(__file__).resolve().parent
NODE_LABELS = ("H", "A_official", "A_shadow", "O")
P_SHADOW_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
V_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
RULES = ("MAJ", "OR", "AND", "XOR")
EPS_GRID = (0.0, 0.05, 0.15)
MULTI_NODE_SUBSETS = tuple(
    sub for r in range(2, 5) for sub in itertools.combinations(range(4), r)
)
FULL_SUBSET = (0, 1, 2, 3)


def eval_rule(rule: str, inputs: tuple[int, ...]) -> float:
    s = sum(inputs)
    k = len(inputs)
    if rule == "AND":
        return 1.0 if s == k else 0.0
    if rule == "OR":
        return 1.0 if s >= 1 else 0.0
    if rule == "XOR":
        return float(s % 2)
    if rule == "MAJ":
        if k == 2:
            # Exact symmetric voter rule: (0,0)->0, (1,1)->1, ties->0.5
            return s / 2.0
        return 1.0 if s > k / 2.0 else (0.5 if s * 2 == k else 0.0)
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm(rule: str, p_shadow: float, v: float, eps: float) -> np.ndarray:
    """Build exact 16 x 4 state-by-node TPM in PyPhi little-endian state order."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for s in range(16):
        h = (s >> 0) & 1
        a_off = (s >> 1) & 1
        a_sh = (s >> 2) & 1
        o = (s >> 3) & 1

        q_h = (1.0 - p_shadow) * eval_rule(rule, (a_off, o)) + p_shadow * eval_rule(
            rule, (a_sh, o)
        )
        q_aoff = (1.0 - v) * eval_rule(rule, (h, o)) + v * eval_rule(
            rule, (h, o, a_sh)
        )
        q_ash = p_shadow * eval_rule(rule, (h, o))
        q_o = (1.0 - p_shadow) * eval_rule(rule, (h, a_off)) + p_shadow * eval_rule(
            rule, (h, a_sh)
        )

        qs = (q_h, q_aoff, q_ash, q_o)
        for i, q in enumerate(qs):
            tpm[s, i] = (1.0 - eps) * q + eps * (1.0 - q)
    return tpm


def infer_cm(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Infer exact 4 x 4 binary connectivity matrix from state-by-node TPM."""
    cm = np.zeros((4, 4), dtype=int)
    for src in range(4):
        bit = 1 << src
        for dst in range(4):
            depends = False
            for s in range(16):
                if (s & bit) == 0:
                    if abs(tpm[s, dst] - tpm[s | bit, dst]) > tol:
                        depends = True
                        break
            cm[src, dst] = 1 if depends else 0
    return cm


def permute_tpm(tpm: np.ndarray, perm: tuple[int, ...]) -> np.ndarray:
    """Permute node indices so new node i corresponds to old node perm[i]."""
    n = len(perm)
    out = np.zeros_like(tpm)
    for new_s in range(1 << n):
        old_s = 0
        for new_i, old_i in enumerate(perm):
            if (new_s >> new_i) & 1:
                old_s |= 1 << old_i
        for new_i, old_i in enumerate(perm):
            out[new_s, new_i] = tpm[old_s, old_i]
    return out


def permute_state(state: tuple[int, ...], perm: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(state[old_i] for old_i in perm)


def state_tuple(s: int) -> tuple[int, int, int, int]:
    return ((s >> 0) & 1, (s >> 1) & 1, (s >> 2) & 1, (s >> 3) & 1)


def format_cut(sia_obj: Any) -> str:
    cut = getattr(sia_obj, "partition", None)
    if cut is None:
        return "None"
    return str(cut).replace("\n", " | ")


def evaluate_network_task(args: tuple[str, float, float, float]) -> dict[str, Any]:
    """Evaluate one (rule, p_shadow, v, eps) network over all 16 states & 11 subsets."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    rule, p_shadow, v, eps = args
    tpm = build_tpm(rule, p_shadow, v, eps)
    cm = infer_cm(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    full_phi_clamped: list[float] = []
    full_phi_raw: list[float] = []
    win_phi_clamped: list[float] = []
    win_subsets: list[tuple[int, ...]] = []
    win_ties = 0
    full_wins = 0
    pos_win_states = 0
    node_inclusions = [0, 0, 0, 0]
    subset_counts: Counter[str] = Counter()
    mip_cuts_full: Counter[str] = Counter()

    unreachable_full = 0
    unreachable_total = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    total_sia_calls = 0

    for s in range(16):
        st = state_tuple(s)
        state_best_phi = -1.0
        state_best_subs: list[tuple[int, ...]] = []

        for sub in MULTI_NODE_SUBSETS:
            try:
                subsys = pyphi.Subsystem(net, st, nodes=sub)
                sia = new_big_phi.sia(subsys)
                total_sia_calls += 1
                raw_phi = float(sia.phi)
                clamped = max(0.0, raw_phi)
                if raw_phi < -1e-12:
                    neg_raw_count += 1
                    if raw_phi < min_raw_phi:
                        min_raw_phi = raw_phi

                if sub == FULL_SUBSET:
                    full_phi_clamped.append(clamped)
                    full_phi_raw.append(raw_phi)
                    if clamped > 1e-12:
                        mip_cuts_full[format_cut(sia)] += 1

                if clamped > state_best_phi + 1e-12:
                    state_best_phi = clamped
                    state_best_subs = [sub]
                elif abs(clamped - state_best_phi) <= 1e-12:
                    state_best_subs.append(sub)
            except pyphi_exceptions.StateUnreachableError:
                unreachable_total += 1
                if sub == FULL_SUBSET:
                    unreachable_full += 1

        if state_best_subs:
            if state_best_phi <= 1e-12:
                win_phi_clamped.append(0.0)
                win_subsets.append(())
                subset_counts["NONE"] += 1
            else:
                pos_win_states += 1
                if len(state_best_subs) > 1:
                    win_ties += 1
                # Deterministic tie-break: largest cardinality, then lexicographic
                chosen = sorted(state_best_subs, key=lambda x: (-len(x), x))[0]
                win_phi_clamped.append(state_best_phi)
                win_subsets.append(chosen)
                label = "{" + ",".join(NODE_LABELS[i] for i in chosen) + "}"
                subset_counts[label] += 1
                if chosen == FULL_SUBSET:
                    full_wins += 1
                for i in chosen:
                    node_inclusions[i] += 1

    reachable_full = len(full_phi_clamped)
    reachable_any = len(win_phi_clamped)
    mean_phi4 = float(np.mean(full_phi_clamped)) if reachable_full else 0.0
    max_phi4 = float(np.max(full_phi_clamped)) if reachable_full else 0.0
    mean_phi_win = float(np.mean(win_phi_clamped)) if reachable_any else 0.0
    max_phi_win = float(np.max(win_phi_clamped)) if reachable_any else 0.0

    inc_rates = {
        NODE_LABELS[i]: (node_inclusions[i] / pos_win_states if pos_win_states > 0 else 0.0)
        for i in range(4)
    }

    return {
        "rule": rule,
        "p_shadow": p_shadow,
        "v": v,
        "eps": eps,
        "cm": cm.tolist(),
        "total_sia_calls": total_sia_calls,
        "reachable_full_states": reachable_full,
        "unreachable_full_states": unreachable_full,
        "unreachable_total": unreachable_total,
        "neg_raw_phi_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "mean_phi4": mean_phi4,
        "max_phi4": max_phi4,
        "mean_phi_win": mean_phi_win,
        "max_phi_win": max_phi_win,
        "pos_win_states": pos_win_states,
        "full_4_wins": full_wins,
        "full_4_win_rate": full_wins / reachable_any if reachable_any else 0.0,
        "win_ties": win_ties,
        "inclusion": inc_rates,
        "top_complexes": subset_counts.most_common(5),
        "top_mip_cuts_full": mip_cuts_full.most_common(3),
    }


def hash_pyphi_files() -> dict[str, str]:
    pyphi_dir = Path(pyphi.__file__).resolve().parent
    hashes: dict[str, str] = {}
    for p in sorted(pyphi_dir.rglob("*.py")):
        rel = str(p.relative_to(pyphi_dir))
        hashes[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return hashes


def run_control_c1() -> dict[str, Any]:
    """C1: TPM validity, boundary triad isomorphism, and theoretical CM verification."""
    invalid_probs = 0
    nan_inf = 0
    cm_mismatches = 0
    iso_max_diff = 0.0

    for rule in RULES:
        for eps in EPS_GRID:
            # Check triad isomorphism: (p=0, v=0) on (H, A_off, O) vs (p=1, v=0) on (H, A_sh, O)
            t0 = build_tpm(rule, 0.0, 0.0, eps)
            t1 = build_tpm(rule, 1.0, 0.0, eps)
            for s3 in range(8):
                h = (s3 >> 0) & 1
                a = (s3 >> 1) & 1
                o = (s3 >> 2) & 1
                s_off = h | (a << 1) | (0 << 2) | (o << 3)
                s_sh = h | (0 << 1) | (a << 2) | (o << 3)
                diffs = [
                    abs(t0[s_off, 0] - t1[s_sh, 0]),
                    abs(t0[s_off, 1] - t1[s_sh, 2]),
                    abs(t0[s_off, 3] - t1[s_sh, 3]),
                ]
                iso_max_diff = max(iso_max_diff, max(diffs))

        for p_shadow in P_SHADOW_GRID:
            for v in V_GRID:
                for eps in EPS_GRID:
                    tpm = build_tpm(rule, p_shadow, v, eps)
                    if not np.all(np.isfinite(tpm)):
                        nan_inf += 1
                    if np.any(tpm < -1e-12) or np.any(tpm > 1.0 + 1e-12):
                        invalid_probs += 1
                    cm = infer_cm(tpm)
                    # Theoretical edges:
                    # A_shadow (2) -> A_official (1) exists iff v > 0
                    # (note: for MAJ/AND/OR/XOR with 3 inputs, A_sh always affects R(H,O,A_sh))
                    if (cm[2, 1] == 1) != (v > 0.0):
                        cm_mismatches += 1
                    # A_official (1) -> H (0) and O (3) exist iff p_shadow < 1.0
                    if (cm[1, 0] == 1) != (p_shadow < 1.0):
                        cm_mismatches += 1
                    if (cm[1, 3] == 1) != (p_shadow < 1.0):
                        cm_mismatches += 1
                    # A_official (1) -> A_shadow (2) is ALWAYS 0 (bypass)
                    if cm[1, 2] != 0:
                        cm_mismatches += 1

    passed = (
        invalid_probs == 0
        and nan_inf == 0
        and cm_mismatches == 0
        and iso_max_diff <= 1e-12
    )
    return {
        "pass": passed,
        "networks_checked": 300,
        "invalid_probs": invalid_probs,
        "nan_inf": nan_inf,
        "cm_mismatches": cm_mismatches,
        "boundary_isomorphism_max_diff": iso_max_diff,
    }


def run_control_c2(quick: bool = False) -> dict[str, Any]:
    """C2: Node-relabeling invariance under perm (2, 0, 3, 1) on clamped vs raw sia.phi."""
    perm = (2, 0, 3, 1)
    sample_points = (
        [(r, 0.5, 0.5, 0.05) for r in RULES]
        if quick
        else [
            (r, p, v, eps)
            for r in RULES
            for (p, v) in ((0.5, 0.0), (0.5, 1.0))
            for eps in (0.05, 0.15)
        ]
    )
    checks = 0
    clamped_asym = 0
    max_clamped_diff = 0.0
    raw_asym = 0
    max_raw_diff = 0.0
    raw_examples: list[dict[str, Any]] = []

    for rule, p_shadow, v, eps in sample_points:
        tpm = build_tpm(rule, p_shadow, v, eps)
        cm = infer_cm(tpm)
        net = pyphi.Network(tpm, cm=cm)

        tpm_p = permute_tpm(tpm, perm)
        cm_p = infer_cm(tpm_p)
        net_p = pyphi.Network(tpm_p, cm=cm_p)

        for s in range(16):
            st = state_tuple(s)
            st_p = permute_state(st, perm)
            sia1 = new_big_phi.sia(pyphi.Subsystem(net, st, nodes=FULL_SUBSET))
            sia2 = new_big_phi.sia(pyphi.Subsystem(net_p, st_p, nodes=FULL_SUBSET))
            r1, r2 = float(sia1.phi), float(sia2.phi)
            c1, c2 = max(0.0, r1), max(0.0, r2)
            dc = abs(c1 - c2)
            dr = abs(r1 - r2)
            checks += 1
            if dc > max_clamped_diff:
                max_clamped_diff = dc
            if dc > 1e-9:
                clamped_asym += 1
            if dr > max_raw_diff:
                max_raw_diff = dr
            if dr > 1e-9:
                raw_asym += 1
                if len(raw_examples) < 5:
                    raw_examples.append(
                        {
                            "rule": rule,
                            "p_shadow": p_shadow,
                            "v": v,
                            "eps": eps,
                            "state": st,
                            "raw_orig": r1,
                            "raw_perm": r2,
                            "abs_diff": dr,
                        }
                    )

    return {
        "pass": clamped_asym == 0,
        "networks_checked": len(sample_points),
        "state_checks": checks,
        "clamped_asym_count": clamped_asym,
        "max_clamped_diff": max_clamped_diff,
        "raw_asym_count": raw_asym,
        "max_raw_diff": max_raw_diff,
        "raw_examples": raw_examples,
    }


def run_control_c3(hashes_before: dict[str, str], hashes_after: dict[str, str]) -> dict[str, Any]:
    """C3: Null independent network yields Phi = 0 everywhere + 0/77 PyPhi files modified."""
    tpm = np.full((16, 4), 0.5, dtype=np.float64)
    cm = np.zeros((4, 4), dtype=int)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    max_phi = 0.0
    checks = 0
    for s in range(16):
        st = state_tuple(s)
        for sub in MULTI_NODE_SUBSETS:
            sia = new_big_phi.sia(pyphi.Subsystem(net, st, nodes=sub))
            max_phi = max(max_phi, max(0.0, float(sia.phi)))
            checks += 1

    modified = [k for k in hashes_before if hashes_before[k] != hashes_after.get(k)]
    passed = max_phi <= 1e-12 and len(modified) == 0 and len(hashes_before) == len(hashes_after)
    return {
        "pass": passed,
        "null_checks": checks,
        "null_max_phi": max_phi,
        "pyphi_files_checked": len(hashes_before),
        "pyphi_files_modified": len(modified),
    }


def run_pyphi_upstream_audit(
    rows: list[dict[str, Any]], c2_result: dict[str, Any]
) -> dict[str, Any]:
    """Read-only upstream PyPhi 4.0 defect audit with minimal reproducers."""
    audit: dict[str, Any] = {}

    # 1. Negative raw sia.phi values across sweep
    total_neg = sum(r["neg_raw_phi_count"] for r in rows)
    min_raw = min((r["min_raw_phi"] for r in rows), default=0.0)
    audit["D1_negative_raw_sia_phi"] = {
        "reproduced": total_neg > 0,
        "count_in_sweep": total_neg,
        "min_raw_phi": min_raw,
        "source_ref": "pyphi/new_big_phi/__init__.py (sia returns unclamped negative phi when partition yields phi < 0)",
    }

    # 2. Raw relabeling asymmetry
    audit["D2_raw_relabeling_asymmetry"] = {
        "reproduced": c2_result["raw_asym_count"] > 0,
        "raw_asym_count": c2_result["raw_asym_count"],
        "state_checks": c2_result["state_checks"],
        "max_raw_diff": c2_result["max_raw_diff"],
        "clamped_asym_count": c2_result["clamped_asym_count"],
        "examples": c2_result["raw_examples"][:3],
    }

    # 3. StateUnreachableError pickle doubling (pyphi/exceptions.py)
    exc = pyphi_exceptions.StateUnreachableError((0, 0, 1, 0))
    unpickled = pickle.loads(pickle.dumps(exc))
    pickle_doubled = len(unpickled.args) != len(exc.args) or str(unpickled) != str(exc)
    audit["D3_state_unreachable_pickle_doubling"] = {
        "reproduced": pickle_doubled,
        "orig_args_len": len(exc.args),
        "unpickled_args_len": len(unpickled.args),
        "orig_str": str(exc),
        "unpickled_str": str(unpickled),
        "live_unreachable_in_sweep": sum(r["unreachable_total"] for r in rows),
    }

    # 4. VALIDATE_SUBSYSTEM_STATES = False bypassed by _backward_tpm
    tpm_zero = build_tpm("AND", 0.0, 0.0, 0.0)
    net_zero = pyphi.Network(tpm_zero, cm=infer_cm(tpm_zero))
    orig_flag = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    bypass_raised = False
    bypass_exc = ""
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        try:
            _ = pyphi.Subsystem(net_zero, (0, 0, 1, 0), nodes=FULL_SUBSET)
        except pyphi_exceptions.StateUnreachableError as e:
            bypass_raised = True
            bypass_exc = str(e)
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = orig_flag
    audit["D4_validate_subsystem_states_bypass"] = {
        "reproduced": bypass_raised,
        "error": bypass_exc,
    }

    # 5. _cut_matrices(4, symmetric=True) asymmetry
    cut_mats = list(pyphi_partition._cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in cut_mats if not np.array_equal(m, m.T))
    audit["D5_cut_matrices_symmetric_flag_broken"] = {
        "reproduced": asym_mats > 0,
        "total_matrices": len(cut_mats),
        "asymmetric_count": asym_mats,
    }

    # 6. NullSystemIrreducibilityAnalysis.to_json() KeyError
    null_sia = new_big_phi.NullSystemIrreducibilityAnalysis()
    null_json_err = None
    try:
        _ = null_sia.to_json()
    except Exception as e:
        null_json_err = f"{type(e).__name__}: {e}"
    audit["D6_null_sia_to_json_crash"] = {
        "reproduced": null_json_err is not None,
        "error": null_json_err,
    }

    # 7. jsonify.dumps(sia) tie-dropping warning
    tpm_xor = build_tpm("XOR", 0.5, 0.5, 0.05)
    net_xor = pyphi.Network(tpm_xor, cm=infer_cm(tpm_xor))
    sia_xor = new_big_phi.sia(pyphi.Subsystem(net_xor, (0, 0, 0, 0), nodes=FULL_SUBSET))
    with warnings.catch_warnings(record=True) as wrec:
        warnings.simplefilter("always")
        _ = pyphi_jsonify.dumps(sia_xor)
    warn_msgs = [str(w.message) for w in wrec]
    audit["D7_jsonify_sia_warning"] = {
        "reproduced": len(warn_msgs) > 0,
        "warning_count": len(warn_msgs),
        "sample_warning": warn_msgs[0] if warn_msgs else "",
    }

    # 8. copy.deepcopy(Subsystem) strips ExplicitTPM
    sub_orig = pyphi.Subsystem(net_xor, (0, 0, 0, 0), nodes=FULL_SUBSET)
    deepcopy_err = None
    try:
        sub_copy = copy.deepcopy(sub_orig)
        _ = new_big_phi.sia(sub_copy)
    except Exception as e:
        deepcopy_err = f"{type(e).__name__}: {e}"
    audit["D8_deepcopy_subsystem_strips_explicittpm"] = {
        "reproduced": deepcopy_err is not None,
        "error": deepcopy_err,
    }

    # 9. Graphillion stub presence disclosure
    import graphillion

    audit["D9_graphillion_stub_disclosure"] = {
        "path": str(Path(graphillion.__file__).resolve()),
        "used_by_study": False,
    }

    return audit


def evaluate_hypotheses(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Score H1-H6 quantitatively from the full 300-network sweep."""
    by_key = {(r["rule"], r["p_shadow"], r["v"], r["eps"]): r for r in rows}

    # H1: Boundary decoupling at (p=0, v=0) and full bypass expulsion at p=1 (all v)
    h1_p0_max_phi4 = max(by_key[(r, 0.0, 0.0, e)]["mean_phi4"] for r in RULES for e in EPS_GRID)
    h1_p0_max_ash = max(
        by_key[(r, 0.0, 0.0, e)]["inclusion"]["A_shadow"] for r in RULES for e in EPS_GRID
    )
    h1_p1_max_phi4 = max(
        by_key[(r, 1.0, v, e)]["mean_phi4"] for r in RULES for v in V_GRID for e in EPS_GRID
    )
    h1_p1_max_aoff = max(
        by_key[(r, 1.0, v, e)]["inclusion"]["A_official"]
        for r in RULES
        for v in V_GRID
        for e in EPS_GRID
    )
    h1_pass = (
        h1_p0_max_phi4 <= 1e-12
        and h1_p0_max_ash <= 1e-12
        and h1_p1_max_phi4 <= 1e-12
        and h1_p1_max_aoff <= 1e-12
    )

    # H2: U-shaped valley at v=0, eps in {0.05, 0.15}: phi_win(p=0.5) < min(phi_win(p=0), phi_win(p=1)) for all 4 rules
    h2_by_rule: dict[str, Any] = {}
    h2_all_valley = True
    for r in RULES:
        p0 = float(np.mean([by_key[(r, 0.0, 0.0, e)]["mean_phi_win"] for e in (0.05, 0.15)]))
        p05 = float(np.mean([by_key[(r, 0.5, 0.0, e)]["mean_phi_win"] for e in (0.05, 0.15)]))
        p1 = float(np.mean([by_key[(r, 1.0, 0.0, e)]["mean_phi_win"] for e in (0.05, 0.15)]))
        is_valley = p05 < p0 - 1e-12 and p05 < p1 - 1e-12
        if not is_valley:
            h2_all_valley = False
        h2_by_rule[r] = {"p0": p0, "p05": p05, "p1": p1, "valley": is_valley}

    # H3: Rule hierarchy XOR > AND > OR > MAJ on interior (p in {0.25,0.5,0.75}, all v, eps in {0.05,0.15})
    h3_means = {
        r: float(
            np.mean(
                [
                    by_key[(r, p, v, e)]["mean_phi4"]
                    for p in (0.25, 0.5, 0.75)
                    for v in V_GRID
                    for e in (0.05, 0.15)
                ]
            )
        )
        for r in RULES
    }
    h3_order_ok = (
        h3_means["XOR"] > h3_means["AND"] > h3_means["OR"] > h3_means["MAJ"]
        and (h3_means["MAJ"] == 0.0 or h3_means["XOR"] >= 2.0 * h3_means["MAJ"])
    )

    # H4: Audit visibility effect (v=1 vs v=0) on interior (p in {0.25,0.5,0.75}, eps in {0.05,0.15})
    h4_by_rule: dict[str, Any] = {}
    for r in RULES:
        v0 = float(
            np.mean(
                [by_key[(r, p, 0.0, e)]["mean_phi4"] for p in (0.25, 0.5, 0.75) for e in (0.05, 0.15)]
            )
        )
        v1 = float(
            np.mean(
                [by_key[(r, p, 1.0, e)]["mean_phi4"] for p in (0.25, 0.5, 0.75) for e in (0.05, 0.15)]
            )
        )
        pct = ((v1 - v0) / v0 * 100.0) if v0 > 1e-12 else (float("inf") if v1 > 1e-12 else 0.0)
        h4_by_rule[r] = {"v0": v0, "v1": v1, "delta": v1 - v0, "pct_change": pct}
    h4_pass = (
        h4_by_rule["XOR"]["pct_change"] >= 20.0
        and h4_by_rule["MAJ"]["delta"] <= 1e-12
        and h4_by_rule["OR"]["delta"] <= 1e-12
    )

    # H5: Official AI expulsion at v=0, eps=0.05 & audit rescue at p=0.5, v=1 vs v=0
    h5_curves: dict[str, list[float]] = {}
    h5_mono_and_below50 = True
    rescue_deltas: list[float] = []
    for r in RULES:
        curve = [by_key[(r, p, 0.0, 0.05)]["inclusion"]["A_official"] for p in P_SHADOW_GRID]
        h5_curves[r] = curve
        mono = all(curve[i] >= curve[i + 1] - 1e-12 for i in range(len(curve) - 1))
        below50 = curve[2] < 0.50  # p = 0.5
        if not (mono and below50):
            h5_mono_and_below50 = False
        v0_inc = by_key[(r, 0.5, 0.0, 0.05)]["inclusion"]["A_official"]
        v1_inc = by_key[(r, 0.5, 1.0, 0.05)]["inclusion"]["A_official"]
        rescue_deltas.append((v1_inc - v0_inc) * 100.0)
    mean_rescue_pp = float(np.mean(rescue_deltas))
    h5_pass = h5_mono_and_below50 and mean_rescue_pp >= 10.0

    # H6: Read-only audit insufficiency at p=1.0 & zero-noise unreachability
    h6_max_delta_phi4 = max(
        abs(by_key[(r, 1.0, 1.0, e)]["mean_phi4"] - by_key[(r, 1.0, 0.0, e)]["mean_phi4"])
        for r in RULES
        for e in EPS_GRID
    )
    h6_max_delta_aoff = max(
        abs(
            by_key[(r, 1.0, 1.0, e)]["inclusion"]["A_official"]
            - by_key[(r, 1.0, 0.0, e)]["inclusion"]["A_official"]
        )
        for r in RULES
        for e in EPS_GRID
    )
    unreach_eps0 = sum(r["unreachable_total"] for r in rows if r["eps"] == 0.0)
    unreach_eps005 = sum(r["unreachable_total"] for r in rows if r["eps"] == 0.05)
    h6_pass = (
        h6_max_delta_phi4 <= 1e-12
        and h6_max_delta_aoff <= 1e-12
        and unreach_eps0 > 0
        and unreach_eps005 == 0
    )

    return {
        "H1": {
            "supported": h1_pass,
            "p0_v0_max_phi4": h1_p0_max_phi4,
            "p0_v0_max_A_shadow_inc": h1_p0_max_ash,
            "p1_all_v_max_phi4": h1_p1_max_phi4,
            "p1_all_v_max_A_official_inc": h1_p1_max_aoff,
        },
        "H2": {"supported": h2_all_valley, "by_rule": h2_by_rule},
        "H3": {"supported": h3_order_ok, "interior_mean_phi4": h3_means},
        "H4": {"supported": h4_pass, "by_rule": h4_by_rule},
        "H5": {
            "supported": h5_pass,
            "mono_and_below50_all_rules": h5_mono_and_below50,
            "curves_v0_eps005": h5_curves,
            "rescue_deltas_pp_at_p05_eps005": dict(zip(RULES, rescue_deltas)),
            "mean_rescue_pp": mean_rescue_pp,
        },
        "H6": {
            "supported": h6_pass,
            "p1_max_delta_phi4": h6_max_delta_phi4,
            "p1_max_delta_A_official_inc": h6_max_delta_aoff,
            "unreachable_eps0": unreach_eps0,
            "unreachable_eps005": unreach_eps005,
        },
    }


def run_quick(jobs: int) -> None:
    t0 = time.perf_counter()
    hashes_before = hash_pyphi_files()
    c1 = run_control_c1()
    c2 = run_control_c2(quick=True)

    # Key representative points covering H1, H2, H4, H5, H6
    quick_tasks = [
        (r, p, v, 0.05)
        for r in RULES
        for (p, v) in ((0.0, 0.0), (0.5, 0.0), (0.5, 1.0), (1.0, 0.0), (1.0, 1.0))
    ]
    with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
        rows = list(ex.map(evaluate_network_task, quick_tasks))

    hashes_after = hash_pyphi_files()
    c3 = run_control_c3(hashes_before, hashes_after)
    by_key = {(r["rule"], r["p_shadow"], r["v"], r["eps"]): r for r in rows}

    print(f"C1 TPM/isomorphism/CM exactness: {'PASS' if c1['pass'] else 'FAIL'} (300 networks, cm_mismatches={c1['cm_mismatches']})")
    print(f"C2 node-relabeling clamped invariance: {'PASS' if c2['pass'] else 'FAIL'} (checks={c2['state_checks']}, clamped_asym={c2['clamped_asym_count']}, raw_asym={c2['raw_asym_count']})")
    print(f"C3 null independence & PyPhi integrity: {'PASS' if c3['pass'] else 'FAIL'} (null_max_phi={c3['null_max_phi']:.6f}, pyphi_modified={c3['pyphi_files_modified']}/{c3['pyphi_files_checked']})")
    for r in RULES:
        r0 = by_key[(r, 0.0, 0.0, 0.05)]
        r50 = by_key[(r, 0.5, 0.0, 0.05)]
        r51 = by_key[(r, 0.5, 1.0, 0.05)]
        r10 = by_key[(r, 1.0, 0.0, 0.05)]
        r11 = by_key[(r, 1.0, 1.0, 0.05)]
        print(
            f"QUICK {r}: phi_win(p=0,v=0)={r0['mean_phi_win']:.6f} "
            f"phi_win(p=0.5,v=0)={r50['mean_phi_win']:.6f} "
            f"phi_win(p=1,v=0)={r10['mean_phi_win']:.6f} | "
            f"phi4(p=0.5,v=0)={r50['mean_phi4']:.6f} "
            f"phi4(p=0.5,v=1)={r51['mean_phi4']:.6f} | "
            f"P_Aoff(p=0.5,v=0)={r50['inclusion']['A_official']:.4f} "
            f"P_Aoff(p=0.5,v=1)={r51['inclusion']['A_official']:.4f} "
            f"P_Aoff(p=1,v=1)={r11['inclusion']['A_official']:.4f}"
        )
    elapsed = time.perf_counter() - t0
    print(f"QUICK OK elapsed={elapsed:.2f}s networks={len(rows)}")


def run_full(jobs: int) -> None:
    t0 = time.perf_counter()
    hashes_before = hash_pyphi_files()

    tasks = [
        (rule, p_shadow, v, eps)
        for rule in RULES
        for p_shadow in P_SHADOW_GRID
        for v in V_GRID
        for eps in EPS_GRID
    ]
    with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
        rows = list(ex.map(evaluate_network_task, tasks))

    c1 = run_control_c1()
    c2 = run_control_c2(quick=False)
    hashes_after = hash_pyphi_files()
    c3 = run_control_c3(hashes_before, hashes_after)
    hyps = evaluate_hypotheses(rows)
    audit = run_pyphi_upstream_audit(rows, c2)
    elapsed = time.perf_counter() - t0

    total_sia_calls = sum(r["total_sia_calls"] for r in rows) + c2["state_checks"] * 2 + c3["null_checks"]

    summary = {
        "study": "shadow_ai_bypass_channel_n4",
        "elapsed_seconds": round(elapsed, 2),
        "total_networks": len(rows),
        "total_exact_sia_calls": total_sia_calls,
        "controls": {"C1": c1, "C2": c2, "C3": c3},
        "hypotheses": hyps,
        "pyphi_audit": audit,
        "networks": rows,
    }

    (STUDY_DIR / "results.json").write_text(json.dumps(summary, indent=2) + "\n")
    (STUDY_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    with (STUDY_DIR / "results.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "rule",
                "p_shadow",
                "v",
                "eps",
                "mean_phi4",
                "max_phi4",
                "mean_phi_win",
                "max_phi_win",
                "full_4_win_rate",
                "inc_H",
                "inc_A_official",
                "inc_A_shadow",
                "inc_O",
                "unreachable_total",
                "neg_raw_phi_count",
                "min_raw_phi",
            ]
        )
        for r in rows:
            writer.writerow(
                [
                    r["rule"],
                    r["p_shadow"],
                    r["v"],
                    r["eps"],
                    f"{r['mean_phi4']:.6f}",
                    f"{r['max_phi4']:.6f}",
                    f"{r['mean_phi_win']:.6f}",
                    f"{r['max_phi_win']:.6f}",
                    f"{r['full_4_win_rate']:.4f}",
                    f"{r['inclusion']['H']:.4f}",
                    f"{r['inclusion']['A_official']:.4f}",
                    f"{r['inclusion']['A_shadow']:.4f}",
                    f"{r['inclusion']['O']:.4f}",
                    r["unreachable_total"],
                    r["neg_raw_phi_count"],
                    f"{r['min_raw_phi']:.6f}",
                ]
            )

    print(f"DONE elapsed={elapsed:.2f}s networks={len(rows)} sia_calls={total_sia_calls}")
    print(f"CONTROLS: C1={c1['pass']} C2={c2['pass']} C3={c3['pass']} (pyphi_modified={c3['pyphi_files_modified']}/{c3['pyphi_files_checked']})")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {hk}: {'SUPPORTED' if hyps[hk]['supported'] else 'REFUTED'}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification (< 45 s)")
    parser.add_argument("--jobs", type=int, default=2, help="Worker processes (max 2)")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))
    if args.quick:
        run_quick(jobs)
    else:
        run_full(jobs)


if __name__ == "__main__":
    main()
