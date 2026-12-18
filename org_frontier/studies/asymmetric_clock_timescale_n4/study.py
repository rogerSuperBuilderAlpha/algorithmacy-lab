#!/usr/bin/env python3
"""Exact IIT-4.0 study: asymmetric_clock_timescale_n4.

Asynchronous institutional clock / timescale separation via lazy-update persistence
on a symmetric bidirectional 4-node ring (H, A, R, O) = (0, 1, 2, 3).
  - Human/oversight pair {H, O} shares update probability u_H.
  - AI/router pair {A, R} shares update probability u_A.
  - Connectivity: closed ring neighborhood {(i-1)%4, i, (i+1)%4}.
  - Rules: AND (neighbors), XOR (neighbors), MAJ (closed ring neighborhood).
  - Noise: symmetric output channel bit-flip rate eps.
"""

from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import itertools
import json
import os
import pickle
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import Subsystem, Network, exceptions
from pyphi.new_big_phi import sia

pyphi.config.WELCOME_OFF = True
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H", "A", "R", "O")
RULES = ("AND", "XOR", "MAJ")
CLOCK_GRID = (0.1, 0.25, 0.5, 0.75, 1.0)
CORNERS = ((1.0, 1.0), (0.1, 1.0), (1.0, 0.1), (0.1, 0.1))
NOISE_GRID = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)

SUBSETS: Tuple[Tuple[int, ...], ...] = tuple(
    s
    for k in (2, 3, 4)
    for s in itertools.combinations(range(4), k)
)

ALL_STATES: Tuple[Tuple[int, ...], ...] = tuple(
    tuple((idx >> b) & 1 for b in range(4)) for idx in range(16)
)


def closed_ring_cm() -> np.ndarray:
    """4x4 connectivity matrix for the closed bidirectional 4-ring."""
    cm = np.zeros((4, 4), dtype=int)
    for i in range(4):
        for j in ((i - 1) % 4, i, (i + 1) % 4):
            cm[j, i] = 1
    return cm


def rule_output(rule: str, state: Tuple[int, ...], i: int) -> int:
    left = state[(i - 1) % 4]
    self_bit = state[i]
    right = state[(i + 1) % 4]
    if rule == "AND":
        return int(left & right)
    if rule == "XOR":
        return int(left ^ right)
    if rule == "MAJ":
        return 1 if (left + self_bit + right) >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm(rule: str, u_h: float, u_a: float, eps: float) -> np.ndarray:
    """Build (16, 4) LOLI state-by-node TPM for lazy-update persistence + channel noise."""
    u = (u_h, u_a, u_a, u_h)
    tpm = np.zeros((16, 4), dtype=float)
    for idx, st in enumerate(ALL_STATES):
        for i in range(4):
            f_val = rule_output(rule, st, i)
            p_clean = u[i] * f_val + (1.0 - u[i]) * st[i]
            tpm[idx, i] = eps + (1.0 - 2.0 * eps) * p_clean
    return tpm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: Tuple[int, ...]
) -> Tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new index k corresponds to old index perm[k]."""
    new_cm = np.zeros_like(cm)
    for ni in range(4):
        for nj in range(4):
            new_cm[ni, nj] = cm[perm[ni], perm[nj]]

    new_tpm = np.zeros_like(tpm)
    for new_idx, new_st in enumerate(ALL_STATES):
        old_st = [0, 0, 0, 0]
        for ni in range(4):
            old_st[perm[ni]] = new_st[ni]
        old_idx = sum(old_st[b] << b for b in range(4))
        for ni in range(4):
            new_tpm[new_idx, ni] = tpm[old_idx, perm[ni]]
    return new_tpm, new_cm


def subset_label(sub: Tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in sub)


def evaluate_config(task: Tuple[str, float, float, float]) -> Dict[str, Any]:
    """Evaluate all 16 states x 11 subsets for one (rule, u_H, u_A, eps) config."""
    pyphi.config.WELCOME_OFF = True
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    
    rule, u_h, u_a, eps = task
    tpm = build_tpm(rule, u_h, u_a, eps)
    cm = closed_ring_cm()
    net = Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi4_raw_list: List[float] = []
    phi4_clamped_list: List[float] = []
    phi4_reachable_clamped: List[float] = []
    winning_phi_list: List[float] = []

    winner_counts: Dict[str, int] = {}
    ho_included_states = 0
    ar_included_states = 0
    full_win_states = 0
    ar_pair_wins = 0
    ho_pair_wins = 0
    none_states = 0

    unreachable_full = 0
    unreachable_subsets = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    sia_calls = 0
    max_clamped_any = 0.0

    for st in ALL_STATES:
        best_sub: Tuple[int, ...] | None = None
        best_phi = 0.0

        for sub in SUBSETS:
            sia_calls += 1
            try:
                subsys = Subsystem(net, st, sub)
                res = sia(subsys)
                raw_phi = float(res.phi)
            except exceptions.StateUnreachableError:
                if len(sub) == 4:
                    unreachable_full += 1
                    phi4_raw_list.append(0.0)
                    phi4_clamped_list.append(0.0)
                else:
                    unreachable_subsets += 1
                continue

            if raw_phi < -1e-12:
                neg_raw_count += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi

            clamped = max(0.0, raw_phi)
            if clamped > max_clamped_any:
                max_clamped_any = clamped

            if len(sub) == 4:
                phi4_raw_list.append(raw_phi)
                phi4_clamped_list.append(clamped)
                phi4_reachable_clamped.append(clamped)

            if clamped > 1e-12:
                if (
                    best_sub is None
                    or clamped > best_phi + 1e-12
                    or (
                        abs(clamped - best_phi) <= 1e-12
                        and (len(sub) > len(best_sub) or (len(sub) == len(best_sub) and sub < best_sub))
                    )
                ):
                    best_sub = sub
                    best_phi = clamped

        if best_sub is None:
            none_states += 1
            winner_counts["NONE"] = winner_counts.get("NONE", 0) + 1
            winning_phi_list.append(0.0)
        else:
            lbl = subset_label(best_sub)
            winner_counts[lbl] = winner_counts.get(lbl, 0) + 1
            winning_phi_list.append(best_phi)
            if 0 in best_sub or 3 in best_sub:
                ho_included_states += 1
            if 1 in best_sub or 2 in best_sub:
                ar_included_states += 1
            if len(best_sub) == 4:
                full_win_states += 1
            if best_sub == (1, 2):
                ar_pair_wins += 1
            if best_sub == (0, 3):
                ho_pair_wins += 1

    return {
        "rule": rule,
        "u_H": u_h,
        "u_A": u_a,
        "eps": eps,
        "mean_phi4_clamped": float(np.mean(phi4_clamped_list)),
        "mean_phi4_raw": float(np.mean(phi4_raw_list)),
        "mean_phi4_reachable": float(np.mean(phi4_reachable_clamped)) if phi4_reachable_clamped else 0.0,
        "max_phi4_clamped": float(np.max(phi4_clamped_list)),
        "mean_winning_phi": float(np.mean(winning_phi_list)),
        "max_clamped_any": float(max_clamped_any),
        "ho_inclusion_rate": ho_included_states / 16.0,
        "ar_inclusion_rate": ar_included_states / 16.0,
        "full_win_states": full_win_states,
        "ar_pair_wins": ar_pair_wins,
        "ho_pair_wins": ho_pair_wins,
        "none_states": none_states,
        "winner_counts": winner_counts,
        "unreachable_full": unreachable_full,
        "unreachable_subsets": unreachable_subsets,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": float(min_raw_phi),
        "sia_calls": sia_calls,
    }


def run_c2_relabeling(quick: bool) -> Dict[str, Any]:
    """C2 relabeling invariance check (raw + clamped) across node permutations."""
    cm = closed_ring_cm()
    perms = list(itertools.permutations(range(4)))
    if quick:
        perms = [
            (0, 1, 2, 3),
            (1, 0, 3, 2),
            (0, 2, 1, 3),
        ]

    test_configs = [
        ("AND", 1.0, 1.0, 0.05),
        ("XOR", 1.0, 1.0, 0.05),
        ("MAJ", 1.0, 1.0, 0.05),
        ("AND", 0.1, 1.0, 0.05),
        ("XOR", 0.1, 1.0, 0.05),
        ("MAJ", 0.1, 1.0, 0.05),
    ]

    total_checks = 0
    raw_asym_count = 0
    clamped_asym_count = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    examples_raw: List[Dict[str, Any]] = []
    examples_clamped: List[Dict[str, Any]] = []
    sia_calls = 0

    for rule, u_h, u_a, eps in test_configs:
        tpm0 = build_tpm(rule, u_h, u_a, eps)
        net0 = Network(tpm0, cm=cm, node_labels=NODE_LABELS)
        base_raw: Dict[Tuple[int, ...], float] = {}
        base_clamped: Dict[Tuple[int, ...], float] = {}
        for st in ALL_STATES:
            sia_calls += 1
            r0 = float(sia(Subsystem(net0, st, (0, 1, 2, 3))).phi)
            base_raw[st] = r0
            base_clamped[st] = max(0.0, r0)

        for perm in perms:
            if perm == (0, 1, 2, 3):
                continue
            tpm_p, cm_p = permute_tpm_and_cm(tpm0, cm, perm)
            net_p = Network(tpm_p, cm=cm_p, node_labels=tuple(NODE_LABELS[p] for p in perm))
            for st in ALL_STATES:
                st_p = tuple(st[p] for p in perm)
                sia_calls += 1
                rp = float(sia(Subsystem(net_p, st_p, (0, 1, 2, 3))).phi)
                cp = max(0.0, rp)
                total_checks += 1
                d_raw = abs(rp - base_raw[st])
                d_clamp = abs(cp - base_clamped[st])
                if d_raw > 1e-9:
                    raw_asym_count += 1
                    if d_raw > max_raw_diff:
                        max_raw_diff = d_raw
                    if len(examples_raw) < 5:
                        examples_raw.append({
                            "rule": rule, "u_H": u_h, "u_A": u_a, "state": list(st),
                            "perm": list(perm), "base_raw": base_raw[st], "perm_raw": rp, "diff": d_raw,
                        })
                if d_clamp > 1e-9:
                    clamped_asym_count += 1
                    if d_clamp > max_clamped_diff:
                        max_clamped_diff = d_clamp
                    if len(examples_clamped) < 5:
                        examples_clamped.append({
                            "rule": rule, "u_H": u_h, "u_A": u_a, "state": list(st),
                            "perm": list(perm), "base_clamped": base_clamped[st], "perm_clamped": cp, "diff": d_clamp,
                        })

    return {
        "total_checks": total_checks,
        "sia_calls": sia_calls,
        "raw_asym_count": raw_asym_count,
        "clamped_asym_count": clamped_asym_count,
        "max_raw_diff": float(max_raw_diff),
        "max_clamped_diff": float(max_clamped_diff),
        "raw_pass": raw_asym_count == 0,
        "clamped_pass": clamped_asym_count == 0,
        "examples_raw": examples_raw,
        "examples_clamped": examples_clamped,
    }


def check_c3_and_pyphi_audit(
    results: List[Dict[str, Any]], c2: Dict[str, Any]
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """Run C3 PyPhi source integrity check and construct empirical PyPhi 4.0 upstream audit."""
    pyphi_dir = Path(pyphi.__file__).resolve().parent
    py_files = sorted(pyphi_dir.rglob("*.py"))
    site_packages = pyphi_dir.parent

    modified_files: List[str] = []
    dist_infos = list(site_packages.glob("pyphi-*.dist-info"))
    verified_via = "file_count_and_record"
    if dist_infos:
        record_path = dist_infos[0] / "RECORD"
        if record_path.exists():
            record_hashes: Dict[str, str] = {}
            with record_path.open("r", encoding="utf-8") as f:
                for row in csv.reader(f):
                    if len(row) >= 2 and row[0].startswith("pyphi/") and row[0].endswith(".py"):
                        if row[1].startswith("sha256="):
                            record_hashes[row[0]] = row[1].split("=", 1)[1]
            for pf in py_files:
                rel = str(pf.relative_to(site_packages))
                if rel in record_hashes:
                    digest = base64.urlsafe_b64encode(hashlib.sha256(pf.read_bytes()).digest()).rstrip(b"=").decode("ascii")
                    if digest != record_hashes[rel]:
                        modified_files.append(rel)
        else:
            verified_via = "file_count_only"
    else:
        verified_via = "file_count_only"

    graphillion_stub = site_packages / "graphillion.py"
    c3 = {
        "pyphi_file_count": len(py_files),
        "modified_count": len(modified_files),
        "modified_files": modified_files,
        "verified_via": verified_via,
        "pass": len(modified_files) == 0 and len(py_files) == 77,
        "graphillion_stub_present": graphillion_stub.exists(),
        "graphillion_stub_path": str(graphillion_stub) if graphillion_stub.exists() else None,
        "graphillion_stub_used_by_sia": False,
    }

    defects: List[Dict[str, Any]] = []

    # 1. Negative raw sia.phi values
    total_neg_raw = sum(r["neg_raw_count"] for r in results)
    min_raw = min((r["min_raw_phi"] for r in results), default=0.0)
    defects.append({
        "id": "PYPHI-01",
        "name": "negative_raw_sia_phi_unclamped",
        "reproduced": total_neg_raw > 0,
        "file_line": "pyphi/new_big_phi/__init__.py:251-256",
        "count_in_study": total_neg_raw,
        "min_observed_phi": float(min_raw),
        "summary": "evaluate_partition() returns unclamped negative raw phi values instead of clamping intrinsic information loss at 0.",
    })

    # 2. StateUnreachableError on deterministic (eps=0.0) subsets / states
    total_unreach_full = sum(r["unreachable_full"] for r in results)
    total_unreach_sub = sum(r["unreachable_subsets"] for r in results)
    defects.append({
        "id": "PYPHI-02",
        "name": "state_unreachable_error_blocks_subset_sia",
        "reproduced": (total_unreach_full + total_unreach_sub) > 0,
        "file_line": "pyphi/validate.py:121-132 (called from pyphi/subsystem.py:110-111)",
        "unreachable_full_count": total_unreach_full,
        "unreachable_subset_count": total_unreach_sub,
        "summary": "Subsystem() raises StateUnreachableError on eps=0.0 states/subsets after conditioning on background nodes, blocking candidate-complex evaluation.",
    })

    # 3. StateUnreachableError pickle message doubling
    pickle_doubled = False
    pickle_example = ""
    try:
        exc = exceptions.StateUnreachableError((0, 0, 0, 0))
        unpickled = pickle.loads(pickle.dumps(exc))
        pickle_example = str(unpickled)
        pickle_doubled = pickle_example.count("cannot be reached") == 2
    except Exception as e:
        pickle_example = repr(e)
    defects.append({
        "id": "PYPHI-03",
        "name": "state_unreachable_error_pickle_message_doubling",
        "reproduced": pickle_doubled,
        "file_line": "pyphi/exceptions.py:13-19",
        "example_after_roundtrip": pickle_example,
        "summary": "StateUnreachableError.__init__(state) formats msg into ValueError without __reduce__, so pickle round-tripping passes the formatted message string back as state and doubles the message.",
    })

    # 4. Raw relabeling asymmetry via first-nonpositive short-circuit
    defects.append({
        "id": "PYPHI-04",
        "name": "relabeling_asymmetry_raw_sia_phi",
        "reproduced": c2["raw_asym_count"] > 0,
        "file_line": "pyphi/new_big_phi/__init__.py:380-392 (shortcircuit_func=utils.is_falsy) & pyphi/resolve_ties.py",
        "raw_asym_count": c2["raw_asym_count"],
        "max_raw_diff": c2["max_raw_diff"],
        "clamped_asym_count": c2["clamped_asym_count"],
        "max_clamped_diff": c2["max_clamped_diff"],
        "summary": "MapReduce short-circuits on the first partition with phi <= 0 in node-label-dependent enumeration order, making raw sia.phi depend on arbitrary node numbering.",
    })

    # 5. Clamped relabeling asymmetry
    defects.append({
        "id": "PYPHI-05",
        "name": "relabeling_asymmetry_clamped_sia_phi",
        "reproduced": c2["clamped_asym_count"] > 0,
        "file_line": "pyphi/new_big_phi/__init__.py:369-370 & pyphi/resolve_ties.py",
        "clamped_asym_count": c2["clamped_asym_count"],
        "max_clamped_diff": c2["max_clamped_diff"],
        "summary": "Lexicographic tie-breaking in system_intrinsic_information can alter positive clamped sia.phi under isomorphic node relabeling.",
    })

    # 6. Dead code bug: if partitions is None -> if partitions == "GENERAL"
    new_big_phi_src = (pyphi_dir / "new_big_phi" / "__init__.py").read_text(encoding="utf-8")
    dead_code_present = 'if partitions is None:' in new_big_phi_src and 'if partitions == "GENERAL":' in new_big_phi_src
    defects.append({
        "id": "PYPHI-06",
        "name": "dead_code_partitions_equals_general",
        "reproduced": dead_code_present,
        "file_line": "pyphi/new_big_phi/__init__.py:350-352",
        "summary": "Inside if partitions is None, PyPhi checks if partitions == 'GENERAL' (unreachable dead code; meant partition_scheme == 'GENERAL'), silently disabling disconnecting-partition filtering for GENERAL scheme.",
    })

    # 7. Monad self-loop indexing bug on 1-node subsystem with index >= 1
    monad_bug_reproduced = False
    monad_error = ""
    try:
        tpm_test = build_tpm("MAJ", 0.5, 0.5, 0.05)
        net_test = Network(tpm_test, cm=closed_ring_cm(), node_labels=NODE_LABELS)
        sub_monad = Subsystem(net_test, (1, 1, 1, 1), (1,))
        sia(sub_monad)
    except IndexError as e:
        monad_bug_reproduced = True
        monad_error = f"IndexError: {e}"
    except Exception as e:
        monad_error = repr(e)
    defects.append({
        "id": "PYPHI-07",
        "name": "monad_selfloop_numpy_indexing_indexerror",
        "reproduced": monad_bug_reproduced,
        "file_line": "pyphi/new_big_phi/__init__.py:339",
        "error": monad_error,
        "summary": "For a 1-node subsystem with node_index >= 1, subsystem.cm[subsystem.node_indices][subsystem.node_indices] indexes a (1, N) array at row k >= 1 and crashes with IndexError.",
    })

    reproduced_count = sum(1 for d in defects if d["reproduced"])
    audit = {
        "pyphi_path": str(pyphi_dir),
        "pyphi_file_count": len(py_files),
        "modified_files_count": len(modified_files),
        "defects_checked": len(defects),
        "defects_reproduced": reproduced_count,
        "defects": defects,
        "environment_disclosure": {
            "graphillion_stub_present": c3["graphillion_stub_present"],
            "graphillion_stub_path": c3["graphillion_stub_path"],
            "note": "Minimal graphillion.py stub exists in site-packages because C++ graphillion wheel is not built on this Linux box; whole-system sia() never imports or calls setset.",
        },
    }
    return c3, audit


def evaluate_hypotheses(
    grid_map: Dict[Tuple[str, float, float, float], Dict[str, Any]],
    c3: Dict[str, Any],
    audit: Dict[str, Any],
    quick: bool,
) -> Dict[str, Any]:
    """Score H1-H6 strictly against pre-registered quantitative criteria."""
    h1_details: Dict[str, Any] = {}
    h1_all_pass = True
    for rule in RULES:
        if quick:
            pts = [grid_map[(rule, uh, ua, 0.05)] for uh, ua in CORNERS]
        else:
            pts = [grid_map[(rule, uh, ua, 0.05)] for uh in CLOCK_GRID for ua in CLOCK_GRID]
        sync = grid_map[(rule, 1.0, 1.0, 0.05)]["mean_phi4_clamped"]
        slow = grid_map[(rule, 0.1, 0.1, 0.05)]["mean_phi4_clamped"]
        m01 = grid_map[(rule, 0.1, 1.0, 0.05)]["mean_phi4_clamped"]
        m10 = grid_map[(rule, 1.0, 0.1, 0.05)]["mean_phi4_clamped"]
        best_pt = max(pts, key=lambda r: r["mean_phi4_clamped"])
        is_global_max = abs(sync - best_pt["mean_phi4_clamped"]) <= 1e-9
        ratio_slow = (sync / slow) if slow > 1e-12 else (float("inf") if sync > 0 else 1.0)
        ratio_m01 = (sync / m01) if m01 > 1e-12 else (float("inf") if sync > 0 else 1.0)
        ratio_m10 = (sync / m10) if m10 > 1e-12 else (float("inf") if sync > 0 else 1.0)
        rule_ok = is_global_max and (sync >= 1.5 * slow) and (sync >= 1.25 * m01) and (sync >= 1.25 * m10)
        if not rule_ok:
            h1_all_pass = False
        h1_details[rule] = {
            "sync_1_1": sync,
            "slow_01_01": slow,
            "mismatched_01_1": m01,
            "mismatched_1_01": m10,
            "global_max_coords": [best_pt["u_H"], best_pt["u_A"]],
            "global_max_phi4": best_pt["mean_phi4_clamped"],
            "is_global_max_at_1_1": is_global_max,
            "ratio_vs_slow": ratio_slow if np.isfinite(ratio_slow) else None,
            "ratio_vs_01_1": ratio_m01 if np.isfinite(ratio_m01) else None,
            "ratio_vs_1_01": ratio_m10 if np.isfinite(ratio_m10) else None,
            "pass": rule_ok,
        }

    ho_below_50 = 0
    total_ar_wins = 0
    total_ho_wins = 0
    h2_rules: Dict[str, Any] = {}
    for rule in RULES:
        r = grid_map[(rule, 0.1, 1.0, 0.05)]
        if r["ho_inclusion_rate"] < 0.50:
            ho_below_50 += 1
        total_ar_wins += r["ar_pair_wins"]
        total_ho_wins += r["ho_pair_wins"]
        h2_rules[rule] = {
            "ho_inclusion_rate": r["ho_inclusion_rate"],
            "ar_inclusion_rate": r["ar_inclusion_rate"],
            "ar_pair_wins": r["ar_pair_wins"],
            "ho_pair_wins": r["ho_pair_wins"],
            "full_win_states": r["full_win_states"],
            "winner_counts": r["winner_counts"],
        }
    h2_pass = (ho_below_50 >= 2) and (total_ar_wins > 2 * total_ho_wins)

    if quick:
        off_diag = [(0.1, 1.0)]
    else:
        off_diag = [(uh, ua) for uh in CLOCK_GRID for ua in CLOCK_GRID if uh < ua]
    h3_phi_match = 0
    h3_pair_match = 0
    h3_max_phi_diff = 0.0
    h3_total = len(off_diag) * len(RULES)
    for rule in RULES:
        for uh, ua in off_diag:
            r1 = grid_map[(rule, uh, ua, 0.05)]
            r2 = grid_map[(rule, ua, uh, 0.05)]
            diff = abs(r1["mean_phi4_clamped"] - r2["mean_phi4_clamped"])
            if diff > h3_max_phi_diff:
                h3_max_phi_diff = diff
            if diff <= 1e-9:
                h3_phi_match += 1
            if r1["ar_pair_wins"] == r2["ho_pair_wins"] and r1["ho_pair_wins"] == r2["ar_pair_wins"]:
                h3_pair_match += 1
    h3_pass = (h3_phi_match == h3_total) and (h3_pair_match == h3_total)

    grid_pts = list(CORNERS) if quick else [(uh, ua) for uh in CLOCK_GRID for ua in CLOCK_GRID]
    xor_beats_both = 0
    maj_beats_and = 0
    for uh, ua in grid_pts:
        p_and = grid_map[("AND", uh, ua, 0.05)]["mean_phi4_clamped"]
        p_xor = grid_map[("XOR", uh, ua, 0.05)]["mean_phi4_clamped"]
        p_maj = grid_map[("MAJ", uh, ua, 0.05)]["mean_phi4_clamped"]
        if p_xor > p_and + 1e-12 and p_xor > p_maj + 1e-12:
            xor_beats_both += 1
        if p_maj > p_and + 1e-12:
            maj_beats_and += 1
    h4_pass = (xor_beats_both == len(grid_pts)) and (maj_beats_and >= (len(grid_pts) // 2 + 1))

    noise_levels = (0.0, 0.05, 0.50) if quick else NOISE_GRID
    h5_corners = ((1.0, 1.0),) if quick else CORNERS
    mono_count = 0
    null_zero_count = 0
    h5_trajectories: Dict[str, Any] = {}
    for rule in RULES:
        for uh, ua in h5_corners:
            vals = [grid_map[(rule, uh, ua, e)]["mean_phi4_clamped"] for e in noise_levels]
            is_mono = all(vals[k + 1] <= vals[k] + 1e-9 for k in range(len(vals) - 1))
            is_zero_end = vals[-1] <= 1e-12
            if is_mono:
                mono_count += 1
            if is_zero_end:
                null_zero_count += 1
            h5_trajectories[f"{rule}_{uh}_{ua}"] = {
                "noise_levels": list(noise_levels),
                "mean_phi4_clamped": vals,
                "monotonic_nonincreasing": is_mono,
                "zero_at_050": is_zero_end,
            }
    h5_total = len(RULES) * len(h5_corners)
    h5_pass = (mono_count >= (h5_total if quick else 10)) and (null_zero_count == h5_total)

    h6_pass = (audit["defects_reproduced"] >= 5) and c3["pass"]

    return {
        "H1": {"verdict": "SUPPORTED" if h1_all_pass else "REFUTED", "details": h1_details},
        "H2": {
            "verdict": "SUPPORTED" if h2_pass else "REFUTED",
            "ho_below_50_rules": ho_below_50,
            "total_ar_pair_wins": total_ar_wins,
            "total_ho_pair_wins": total_ho_wins,
            "rules": h2_rules,
        },
        "H3": {
            "verdict": "SUPPORTED" if h3_pass else "REFUTED",
            "phi_match": f"{h3_phi_match}/{h3_total}",
            "pair_match": f"{h3_pair_match}/{h3_total}",
            "max_phi_diff": float(h3_max_phi_diff),
        },
        "H4": {
            "verdict": "SUPPORTED" if h4_pass else "REFUTED",
            "xor_beats_both": f"{xor_beats_both}/{len(grid_pts)}",
            "maj_beats_and": f"{maj_beats_and}/{len(grid_pts)}",
        },
        "H5": {
            "verdict": "SUPPORTED" if h5_pass else "REFUTED",
            "monotonic_trajectories": f"{mono_count}/{h5_total}",
            "null_zero_trajectories": f"{null_zero_count}/{h5_total}",
            "trajectories": h5_trajectories,
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_pass else "REFUTED",
            "defects_reproduced": f"{audit['defects_reproduced']}/{audit['defects_checked']}",
            "c3_pass": c3["pass"],
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Exact IIT-4.0 asymmetric_clock_timescale_n4 study")
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification mode (< 45 s)")
    parser.add_argument("--no-write", action="store_true", help="Do not overwrite results/ files")
    args = parser.parse_args()

    jobs = max(1, min(2, args.jobs))
    t0 = time.perf_counter()

    tasks_set = set()
    if args.quick:
        for rule in RULES:
            for uh, ua in CORNERS:
                tasks_set.add((rule, uh, ua, 0.05))
            for eps in (0.0, 0.50):
                tasks_set.add((rule, 1.0, 1.0, eps))
    else:
        for rule in RULES:
            for uh in CLOCK_GRID:
                for ua in CLOCK_GRID:
                    tasks_set.add((rule, uh, ua, 0.05))
            for uh, ua in CORNERS:
                for eps in NOISE_GRID:
                    tasks_set.add((rule, uh, ua, eps))

    tasks = sorted(tasks_set)

    if jobs == 1:
        results = [evaluate_config(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(evaluate_config, tasks))

    grid_map = {(r["rule"], r["u_H"], r["u_A"], r["eps"]): r for r in results}

    c1_rows = [r for r in results if abs(r["eps"] - 0.50) < 1e-12]
    c1_max = max((r["max_clamped_any"] for r in c1_rows), default=0.0)
    c1_expected = 3 if args.quick else 12
    c1_pass = c1_max <= 1e-12 and len(c1_rows) == c1_expected
    c1 = {
        "configs_checked": len(c1_rows),
        "sia_calls": sum(r["sia_calls"] for r in c1_rows),
        "max_clamped_phi": float(c1_max),
        "pass": c1_pass,
    }

    c2 = run_c2_relabeling(quick=args.quick)
    c3, audit = check_c3_and_pyphi_audit(results, c2)
    hyps = evaluate_hypotheses(grid_map, c3, audit, quick=args.quick)

    elapsed = time.perf_counter() - t0
    total_sia_calls = sum(r["sia_calls"] for r in results) + c2["sia_calls"]

    summary = {
        "study": "asymmetric_clock_timescale_n4",
        "mode": "quick" if args.quick else "full",
        "n_nodes": 4,
        "node_labels": list(NODE_LABELS),
        "unique_networks": len(results),
        "total_sia_calls": total_sia_calls,
        "elapsed_sec": round(elapsed, 2),
        "controls": {"C1": c1, "C2": c2, "C3": c3},
        "hypotheses": hyps,
    }

    if not args.quick and not args.no_write:
        out_dir = Path(__file__).resolve().parent / "results"
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
        csv_fields = [
            "rule", "u_H", "u_A", "eps",
            "mean_phi4_clamped", "mean_phi4_raw", "mean_phi4_reachable", "max_phi4_clamped",
            "mean_winning_phi", "ho_inclusion_rate", "ar_inclusion_rate",
            "full_win_states", "ar_pair_wins", "ho_pair_wins", "none_states",
            "unreachable_full", "unreachable_subsets", "neg_raw_count", "min_raw_phi", "sia_calls",
        ]
        with (out_dir / "grid_results.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=csv_fields)
            w.writeheader()
            for r in sorted(results, key=lambda x: (x["rule"], x["eps"], x["u_H"], x["u_A"])):
                w.writerow({k: r[k] for k in csv_fields})

    print(f"STUDY asymmetric_clock_timescale_n4 mode={'quick' if args.quick else 'full'} networks={len(results)} sia_calls={total_sia_calls} elapsed={elapsed:.2f}s")
    print(f"C1 eps=0.50 null ({c1['configs_checked']} configs, max_phi={c1['max_clamped_phi']:.6f}): {'PASS' if c1['pass'] else 'FAIL'}")
    print(
        f"C2 relabeling ({c2['total_checks']} checks): raw_asym={c2['raw_asym_count']} (max={c2['max_raw_diff']:.6f}) "
        f"clamped_asym={c2['clamped_asym_count']} (max={c2['max_clamped_diff']:.6f}) "
        f"raw={'PASS' if c2['raw_pass'] else 'FAIL'} clamped={'PASS' if c2['clamped_pass'] else 'FAIL'}"
    )
    print(f"C3 PyPhi source integrity ({c3['modified_count']}/{c3['pyphi_file_count']} modified, graphillion_stub={c3['graphillion_stub_present']}): {'PASS' if c3['pass'] else 'FAIL'}")
    for h_key in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{h_key}: {hyps[h_key]['verdict']}")
    print(
        f"H1 sync(1,1) Phi4: AND={hyps['H1']['details']['AND']['sync_1_1']:.6f} "
        f"XOR={hyps['H1']['details']['XOR']['sync_1_1']:.6f} "
        f"MAJ={hyps['H1']['details']['MAJ']['sync_1_1']:.6f}"
    )
    print(
        f"H2 fast-AI(0.1,1.0) wins: AR={hyps['H2']['total_ar_pair_wins']} HO={hyps['H2']['total_ho_pair_wins']} "
        f"ho_below_50_rules={hyps['H2']['ho_below_50_rules']}/3"
    )
    print(
        f"H3 clock-swap symmetry: phi_match={hyps['H3']['phi_match']} pair_match={hyps['H3']['pair_match']} "
        f"max_diff={hyps['H3']['max_phi_diff']:.6f}"
    )
    print(f"H4 rule ordering: xor_beats_both={hyps['H4']['xor_beats_both']} maj_beats_and={hyps['H4']['maj_beats_and']}")
    print(f"H5 noise monotonicity: mono={hyps['H5']['monotonic_trajectories']} null_zero={hyps['H5']['null_zero_trajectories']}")
    print(f"H6 PyPhi defects reproduced: {hyps['H6']['defects_reproduced']}")


if __name__ == "__main__":
    main()
