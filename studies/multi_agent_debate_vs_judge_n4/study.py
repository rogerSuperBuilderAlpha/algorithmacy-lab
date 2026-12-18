#!/usr/bin/env python3
"""Exact IIT-4.0 study: Adversarial Multi-Agent Debate vs Independent Judge (n = 4).

Nodes (n = 4, LOLI little-endian state indexing):
    0: H  (Human Judge)
    1: A1 (AI Agent 1)
    2: A2 (AI Agent 2)
    3: O  (Decision Outcome)

Usage:
    /workspace/obgs-venv/bin/python studies/multi_agent_debate_vs_judge_n4/study.py --jobs 2
    /workspace/obgs-venv/bin/python studies/multi_agent_debate_vs_judge_n4/study.py --quick --jobs 2
"""

from __future__ import annotations

import argparse
import concurrent.futures
import copy
import csv
import hashlib
import itertools
import json
import os
import pickle
import time
import warnings
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

# Ensure __pyphi_cache__ exists in cwd before importing pyphi (see D8 audit).
Path("__pyphi_cache__").mkdir(exist_ok=True)

import numpy as np
import pyphi
from pyphi import new_big_phi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H", "A1", "A2", "O")
ALL_STATES = list(itertools.product((0, 1), repeat=4))
CANDIDATE_SUBSETS = [
    subset
    for r in range(2, 5)
    for subset in itertools.combinations(range(4), r)
]
RULES = ("XOR", "MAJ", "AND")
D_GRID = (0.0, 0.25, 0.50, 0.75, 1.0)
F_GRID = (0.0, 0.25, 0.50, 0.75, 1.0)
EPS_SWEEP = (0.0, 0.02, 0.05, 0.10, 0.20)
TIE_TOL = 1e-9


def state_index_loli(state: tuple[int, ...]) -> int:
    """Convert binary tuple (s0, s1, s2, s3) to LOLI little-endian index."""
    return sum(bit << i for i, bit in enumerate(state))


def index_to_state_loli(idx: int, n: int = 4) -> tuple[int, ...]:
    """Convert LOLI little-endian index to binary state tuple."""
    return tuple((idx >> i) & 1 for i in range(n))


def eval_judge_rule(rule: str, a1: int, a2: int, o: int) -> int:
    if rule == "XOR":
        return (a1 + a2 + o) % 2
    if rule == "MAJ":
        return 1 if (a1 + a2 + o) >= 2 else 0
    if rule == "AND":
        return 1 if (a1 == 1 and a2 == 1 and o == 1) else 0
    raise ValueError(f"Unknown rule: {rule}")


def channel_weights(d: float, f: float) -> tuple[float, float, float]:
    """Piecewise-linear channel weights (w_d, w_f, w_O) summing to 1."""
    if d + f <= 1.0:
        return d, f, 1.0 - d - f
    total = d + f
    return d / total, f / total, 0.0


def build_tpm(regime: str, rule: str, d: float, f: float, eps: float) -> np.ndarray:
    """Build exact 16x4 state-by-node TPM in LOLI indexing."""
    w_d, w_f, w_o = channel_weights(d, f)
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx in range(16):
        h, a1, a2, o = index_to_state_loli(idx, 4)

        # Node 0 (H): Judge aggregates (A1, A2, O)
        p_h = float(eval_judge_rule(rule, a1, a2, o))

        # Node 3 (O): Outcome reflects Judge H
        p_o = float(h)

        # Nodes 1 & 2 (A1, A2): Debate + Judge Feedback + Outcome Feedback
        if regime == "independent" or d == 0.0:
            c1, c2 = 0.0, 0.0
        elif regime == "adversarial":
            c1 = float(1 - a2)
            c2 = float(1 - a1)
        elif regime == "cooperative":
            c1 = float(a2)
            c2 = float(a1)
        elif regime == "adversarial_xor":
            xor_val = float(a1 ^ a2)
            c1, c2 = xor_val, xor_val
        else:
            raise ValueError(f"Unknown regime: {regime}")

        p_a1 = w_d * c1 + w_f * float(h) + w_o * float(o)
        p_a2 = w_d * c2 + w_f * float(h) + w_o * float(o)

        raw = (p_h, p_a1, p_a2, p_o)
        for j, p in enumerate(raw):
            tpm[idx, j] = (1.0 - eps) * p + eps * (1.0 - p)
    return tpm


def permute_tpm(tpm: np.ndarray, perm: tuple[int, ...]) -> np.ndarray:
    """Permute node indices: new node k corresponds to old node perm[k]."""
    n = len(perm)
    out = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = index_to_state_loli(new_idx, n)
        old_state = [0] * n
        for k, old_k in enumerate(perm):
            old_state[old_k] = new_state[k]
        old_idx = state_index_loli(tuple(old_state))
        for k, old_k in enumerate(perm):
            out[new_idx, k] = tpm[old_idx, old_k]
    return out


def format_mip_cut(sia_obj: Any) -> str:
    """Extract a canonical string representation of the MIP cut."""
    cut = getattr(sia_obj, "cut", None)
    if cut is None:
        return "NONE"
    return str(cut).replace("\n", " ")


def evaluate_network(task: dict[str, Any]) -> dict[str, Any]:
    """Evaluate all 16 states and 11 candidate subsets for one network."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    regime = task["regime"]
    rule = task["rule"]
    d = float(task["d"])
    f = float(task["f"])
    eps = float(task["eps"])
    run_c2 = bool(task.get("run_c2", False))

    tpm = build_tpm(regime, rule, d, f, eps)
    net = pyphi.Network(tpm, node_labels=NODE_LABELS)

    full_phi_clamped = []
    full_phi_raw = []
    win_phi_list = []
    win_sizes = []
    node_inc = {lbl: 0.0 for lbl in NODE_LABELS}
    ai_dyad_wins = 0.0
    full_sys_wins = 0.0
    ho_dyad_wins = 0.0
    triad_wins = 0.0
    zero_win_states = 0
    tie_states = 0

    sia_calls = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    unreachable_count = 0
    unreachable_pickle_doublings = 0
    mip_counts: dict[str, int] = {}
    win_subset_counts: dict[str, int] = {}
    neg_example: dict[str, Any] | None = None

    for idx in range(16):
        state = index_to_state_loli(idx, 4)
        best_phi = 0.0
        best_subsets: list[tuple[int, ...]] = []

        for subset in CANDIDATE_SUBSETS:
            sia_calls += 1
            try:
                sub = pyphi.Subsystem(net, state, subset)
                sia_res = new_big_phi.sia(sub)
                raw_phi = float(sia_res.phi)
            except pyphi.exceptions.StateUnreachableError as exc:
                unreachable_count += 1
                try:
                    rt = pickle.loads(pickle.dumps(exc))
                    if len(rt.args) != len(exc.args):
                        unreachable_pickle_doublings += 1
                except Exception:
                    pass
                raw_phi = 0.0
                sia_res = None

            if raw_phi < -1e-12:
                neg_raw_count += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
                    neg_example = {
                        "regime": regime,
                        "rule": rule,
                        "d": d,
                        "f": f,
                        "eps": eps,
                        "state": list(state),
                        "subset": list(subset),
                        "raw_phi": raw_phi,
                    }

            clamped_phi = max(0.0, raw_phi)

            if subset == (0, 1, 2, 3):
                full_phi_raw.append(raw_phi)
                full_phi_clamped.append(clamped_phi)
                if sia_res is not None and clamped_phi > TIE_TOL:
                    cut_str = format_mip_cut(sia_res)
                    mip_counts[cut_str] = mip_counts.get(cut_str, 0) + 1

            if clamped_phi > best_phi + TIE_TOL:
                best_phi = clamped_phi
                best_subsets = [subset]
            elif best_phi > TIE_TOL and abs(clamped_phi - best_phi) <= TIE_TOL:
                best_subsets.append(subset)

        win_phi_list.append(best_phi)
        if not best_subsets or best_phi <= TIE_TOL:
            zero_win_states += 1
            win_sizes.append(0.0)
            win_subset_counts["NONE"] = win_subset_counts.get("NONE", 0) + 1
        else:
            if len(best_subsets) > 1:
                tie_states += 1
            w = 1.0 / len(best_subsets)
            win_sizes.append(float(np.mean([len(s) for s in best_subsets])))
            for s in best_subsets:
                key = ",".join(NODE_LABELS[i] for i in s)
                win_subset_counts[key] = win_subset_counts.get(key, 0) + w
                for i in s:
                    node_inc[NODE_LABELS[i]] += w
                if s == (1, 2):
                    ai_dyad_wins += w
                elif s == (0, 1, 2, 3):
                    full_sys_wins += w
                elif s == (0, 3):
                    ho_dyad_wins += w
                elif len(s) == 3:
                    triad_wins += w

    # C2: A1 <-> A2 node-relabeling symmetry check on full 4-node subsystem
    c2_checked = 0
    c2_raw_asym = 0
    c2_clamped_asym = 0
    c2_max_raw_diff = 0.0
    c2_max_clamped_diff = 0.0
    c2_tpm_max_diff = 0.0
    if run_c2:
        perm = (0, 2, 1, 3)  # swap A1 <-> A2
        tpm_p = permute_tpm(tpm, perm)
        c2_tpm_max_diff = float(np.max(np.abs(tpm - tpm_p)))
        net_p = pyphi.Network(tpm_p, node_labels=("H", "A2", "A1", "O"))
        for idx in range(16):
            state = index_to_state_loli(idx, 4)
            state_p = (state[0], state[2], state[1], state[3])
            c2_checked += 1
            sia_calls += 1
            try:
                sub_p = pyphi.Subsystem(net_p, state_p, (0, 1, 2, 3))
                raw_p = float(new_big_phi.sia(sub_p).phi)
            except pyphi.exceptions.StateUnreachableError:
                raw_p = 0.0
            raw_orig = full_phi_raw[idx]
            clamped_orig = full_phi_clamped[idx]
            clamped_p = max(0.0, raw_p)
            rdiff = abs(raw_orig - raw_p)
            cdiff = abs(clamped_orig - clamped_p)
            if rdiff > c2_max_raw_diff:
                c2_max_raw_diff = rdiff
            if cdiff > c2_max_clamped_diff:
                c2_max_clamped_diff = cdiff
            if rdiff > TIE_TOL:
                c2_raw_asym += 1
            if cdiff > TIE_TOL:
                c2_clamped_asym += 1

    return {
        "regime": regime,
        "rule": rule,
        "d": d,
        "f": f,
        "eps": eps,
        "mean_phi4": float(np.mean(full_phi_clamped)),
        "max_phi4": float(np.max(full_phi_clamped)),
        "mean_phi4_raw": float(np.mean(full_phi_raw)),
        "mean_win_phi": float(np.mean(win_phi_list)),
        "max_win_phi": float(np.max(win_phi_list)),
        "mean_win_size": float(np.mean(win_sizes)),
        "p_H": node_inc["H"] / 16.0,
        "p_A1": node_inc["A1"] / 16.0,
        "p_A2": node_inc["A2"] / 16.0,
        "p_O": node_inc["O"] / 16.0,
        "p_ai_dyad": ai_dyad_wins / 16.0,
        "p_full_sys": full_sys_wins / 16.0,
        "p_ho_dyad": ho_dyad_wins / 16.0,
        "p_triad": triad_wins / 16.0,
        "zero_win_states": zero_win_states,
        "tie_states": tie_states,
        "sia_calls": sia_calls,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "neg_example": neg_example,
        "unreachable_count": unreachable_count,
        "unreachable_pickle_doublings": unreachable_pickle_doublings,
        "top_mip_cuts": sorted(mip_counts.items(), key=lambda kv: -kv[1])[:3],
        "win_subset_counts": win_subset_counts,
        "c2_checked": c2_checked,
        "c2_raw_asym": c2_raw_asym,
        "c2_clamped_asym": c2_clamped_asym,
        "c2_max_raw_diff": c2_max_raw_diff,
        "c2_max_clamped_diff": c2_max_clamped_diff,
        "c2_tpm_max_diff": c2_tpm_max_diff,
    }


def hash_pyphi_tree() -> dict[str, str]:
    pyphi_dir = Path(pyphi.__file__).resolve().parent
    hashes: dict[str, str] = {}
    for p in sorted(pyphi_dir.rglob("*.py")):
        rel = str(p.relative_to(pyphi_dir))
        hashes[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return hashes


def run_controls_c1_c3() -> dict[str, Any]:
    """Run C1 (disconnected + feedforward null) and C3 (analytical TPM checks)."""
    # C1a: Disconnected 4-node network (P = 0.5)
    tpm_disc = np.full((16, 4), 0.5, dtype=np.float64)
    net_disc = pyphi.Network(tpm_disc, node_labels=NODE_LABELS)
    disc_phis = [
        max(0.0, float(new_big_phi.sia(pyphi.Subsystem(net_disc, s, (0, 1, 2, 3))).phi))
        for s in ALL_STATES
    ]

    # C1b: Strictly feedforward DAG: A1, A2 = independent coin flips (0.5),
    # H = XOR(A1, A2) (eps=0.05), O = H (eps=0.05), no feedback edges.
    tpm_ff = np.zeros((16, 4), dtype=np.float64)
    for idx in range(16):
        h, a1, a2, o = index_to_state_loli(idx, 4)
        p_h = float(a1 ^ a2)
        p_o = float(h)
        tpm_ff[idx, 0] = 0.95 * p_h + 0.05 * (1.0 - p_h)
        tpm_ff[idx, 1] = 0.5
        tpm_ff[idx, 2] = 0.5
        tpm_ff[idx, 3] = 0.95 * p_o + 0.05 * (1.0 - p_o)
    net_ff = pyphi.Network(tpm_ff, node_labels=NODE_LABELS)
    ff_phis = [
        max(0.0, float(new_big_phi.sia(pyphi.Subsystem(net_ff, s, (0, 1, 2, 3))).phi))
        for s in ALL_STATES
    ]
    c1_pass = (max(disc_phis) < 1e-12) and (max(ff_phis) < 1e-12)

    # C3: Analytical boundary checks
    c3_errors: list[str] = []
    max_d0_equiv_diff = 0.0
    for rule in RULES:
        for f in F_GRID:
            t_ind = build_tpm("independent", rule, 0.0, f, 0.05)
            t_adv = build_tpm("adversarial", rule, 0.0, f, 0.05)
            t_coop = build_tpm("cooperative", rule, 0.0, f, 0.05)
            t_xor = build_tpm("adversarial_xor", rule, 0.0, f, 0.05)
            for t in (t_ind, t_adv, t_coop, t_xor):
                if t.shape != (16, 4) or float(np.min(t)) < 0.0 or float(np.max(t)) > 1.0:
                    c3_errors.append(f"bounds error for {rule}, f={f}")
            diff = max(
                float(np.max(np.abs(t_ind - t_adv))),
                float(np.max(np.abs(t_ind - t_coop))),
                float(np.max(np.abs(t_ind - t_xor))),
            )
            max_d0_equiv_diff = max(max_d0_equiv_diff, diff)

        # Corner (d=1, f=0, eps=0) adversarial: A1'=1-A2, A2'=1-A1
        t_adv10 = build_tpm("adversarial", rule, 1.0, 0.0, 0.0)
        t_coop10 = build_tpm("cooperative", rule, 1.0, 0.0, 0.0)
        t_adv11 = build_tpm("adversarial", rule, 1.0, 1.0, 0.0)
        for idx in range(16):
            h, a1, a2, o = index_to_state_loli(idx, 4)
            if abs(t_adv10[idx, 1] - (1 - a2)) > 1e-12 or abs(t_adv10[idx, 2] - (1 - a1)) > 1e-12:
                c3_errors.append(f"adv(1,0) mismatch at idx={idx}")
            if abs(t_coop10[idx, 1] - a2) > 1e-12 or abs(t_coop10[idx, 2] - a1) > 1e-12:
                c3_errors.append(f"coop(1,0) mismatch at idx={idx}")
            if abs(t_adv11[idx, 1] - (0.5 * (1 - a2) + 0.5 * h)) > 1e-12:
                c3_errors.append(f"adv(1,1) mismatch at idx={idx}")

    c3_pass = (len(c3_errors) == 0) and (max_d0_equiv_diff < 1e-12)
    return {
        "C1_pass": c1_pass,
        "C1_disc_max_phi4": float(max(disc_phis)),
        "C1_ff_max_phi4": float(max(ff_phis)),
        "C3_pass": c3_pass,
        "C3_max_d0_equiv_diff": max_d0_equiv_diff,
        "C3_errors": c3_errors,
    }


def run_pyphi_upstream_audit(results: list[dict[str, Any]]) -> dict[str, Any]:
    """Read-only PyPhi 4.0 upstream defect audit with exact file:line citations."""
    pyphi_dir = Path(pyphi.__file__).resolve().parent

    total_sia_calls = sum(r["sia_calls"] for r in results)
    total_neg_raw = sum(r["neg_raw_count"] for r in results)
    min_raw_phi = min((r["min_raw_phi"] for r in results), default=0.0)
    neg_examples = [r["neg_example"] for r in results if r["neg_example"] is not None]
    worst_neg = min(neg_examples, key=lambda x: x["raw_phi"]) if neg_examples else None

    total_c2_checked = sum(r["c2_checked"] for r in results)
    total_c2_raw_asym = sum(r["c2_raw_asym"] for r in results)
    total_c2_clamped_asym = sum(r["c2_clamped_asym"] for r in results)
    max_c2_raw_diff = max((r["c2_max_raw_diff"] for r in results), default=0.0)
    max_c2_clamped_diff = max((r["c2_max_clamped_diff"] for r in results), default=0.0)

    total_unreachable = sum(r["unreachable_count"] for r in results)
    total_pickle_doublings = sum(r["unreachable_pickle_doublings"] for r in results)

    # D3b: Test VALIDATE_SUBSYSTEM_STATES = False bypass in _backward_tpm
    d3b_bypassed = False
    d3b_error = None
    old_val_flag = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        tpm_det = build_tpm("adversarial", "AND", 1.0, 0.0, 0.0)
        net_det = pyphi.Network(tpm_det, node_labels=NODE_LABELS)
        for s in ALL_STATES:
            try:
                _ = pyphi.Subsystem(net_det, s, (0, 1, 2, 3))
            except pyphi.exceptions.StateUnreachableError as exc:
                d3b_bypassed = True
                d3b_error = f"{type(exc).__name__} on state {s}"
                break
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = old_val_flag

    # D4: _cut_matrices(4, symmetric=True) asymmetry
    cut_mats = list(pyphi.partition._cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in cut_mats if not np.array_equal(m, m.T))

    # D5a: NullSystemIrreducibilityAnalysis.to_json() KeyError: '_ties'
    d5a_keyerror = False
    d5a_msg = ""
    try:
        null_sia = new_big_phi.NullSystemIrreducibilityAnalysis()
        _ = null_sia.to_json()
    except Exception as exc:
        d5a_keyerror = isinstance(exc, KeyError)
        d5a_msg = f"{type(exc).__name__}: {exc}"

    # D5b: jsonify.dumps(sia) tie-dropping warning
    d5b_warnings = 0
    tpm_sample = build_tpm("adversarial", "XOR", 0.5, 0.5, 0.05)
    net_sample = pyphi.Network(tpm_sample, node_labels=NODE_LABELS)
    sub_sample = pyphi.Subsystem(net_sample, (0, 0, 0, 0), (0, 1, 2, 3))
    sia_sample = new_big_phi.sia(sub_sample)
    with warnings.catch_warnings(record=True) as wlist:
        warnings.simplefilter("always")
        try:
            _ = pyphi.jsonify.dumps(sia_sample)
        except Exception:
            pass
        d5b_warnings = len(wlist)

    # D6: Dead-code branch for partitions == "GENERAL" in new_big_phi/__init__.py
    nbp_path = pyphi_dir / "new_big_phi" / "__init__.py"
    nbp_lines = nbp_path.read_text().splitlines()
    d6_line = None
    for idx, line in enumerate(nbp_lines, start=1):
        if 'partitions == "GENERAL"' in line:
            d6_line = idx
            break

    # D7: copy.deepcopy(Subsystem) stripping ExplicitTPM subclass
    d7_crashed = False
    d7_msg = ""
    try:
        sub_copy = copy.deepcopy(sub_sample)
        _ = new_big_phi.sia(sub_copy)
    except Exception as exc:
        d7_crashed = True
        d7_msg = f"{type(exc).__name__}: {exc}"

    # D8: Locate __pyphi_cache__/config mkdir without parents=True
    d8_ref = None
    for p in sorted(pyphi_dir.rglob("*.py")):
        txt = p.read_text(errors="ignore")
        if "mkdir(" in txt:
            for idx, line in enumerate(txt.splitlines(), start=1):
                if ".mkdir(" in line and "parents=True" not in line:
                    rel = str(p.relative_to(pyphi_dir))
                    if "cache" in rel or "conf" in rel:
                        d8_ref = f"pyphi/{rel}:{idx} -> {line.strip()}"
                        break
        if d8_ref:
            break

    # Graphillion stub disclosure
    stub_path = Path("/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py")
    stub_exists = stub_path.exists()
    stub_size = stub_path.stat().st_size if stub_exists else 0

    defects = {
        "D1_negative_raw_sia_phi": {
            "reproduced": total_neg_raw > 0,
            "count": total_neg_raw,
            "min_raw_phi": min_raw_phi,
            "worst_example": worst_neg,
            "location": "pyphi/new_big_phi/__init__.py (sia)",
        },
        "D2_raw_relabeling_asymmetry": {
            "reproduced": total_c2_raw_asym > 0,
            "raw_asym_count": total_c2_raw_asym,
            "checked_pairs": total_c2_checked,
            "max_raw_diff": max_c2_raw_diff,
            "clamped_asym_count": total_c2_clamped_asym,
            "max_clamped_diff": max_c2_clamped_diff,
            "location": "pyphi/new_big_phi/__init__.py (sia partition tie-breaking)",
        },
        "D3a_unreachable_state_pickle_doubling": {
            "reproduced": total_pickle_doublings > 0,
            "live_unreachable_count": total_unreachable,
            "pickle_doublings": total_pickle_doublings,
            "location": "pyphi/exceptions.py:13-19 (StateUnreachableError.__init__)",
        },
        "D3b_validate_subsystem_states_bypass": {
            "reproduced": d3b_bypassed,
            "detail": d3b_error,
            "location": "pyphi/subsystem.py:110-113 & pyphi/tpm.py:699 (_backward_tpm)",
        },
        "D4_cut_matrices_asymmetry_n4": {
            "reproduced": asym_mats > 0,
            "asymmetric": asym_mats,
            "total": len(cut_mats),
            "location": "pyphi/partition.py:721-745 (_cut_matrices)",
        },
        "D5a_null_sia_to_json_keyerror": {
            "reproduced": d5a_keyerror,
            "detail": d5a_msg,
            "location": "pyphi/new_big_phi/__init__.py:159-165 (NullSystemIrreducibilityAnalysis.to_json)",
        },
        "D5b_jsonify_dumps_tie_warning": {
            "reproduced": d5b_warnings > 0,
            "warning_count": d5b_warnings,
            "location": "pyphi/jsonify.py:186",
        },
        "D6_dead_code_general_partition": {
            "reproduced": d6_line is not None,
            "line": d6_line,
            "location": f"pyphi/new_big_phi/__init__.py:{d6_line}",
        },
        "D7_deepcopy_subsystem_strips_explicit_tpm": {
            "reproduced": d7_crashed,
            "detail": d7_msg,
            "location": "pyphi/subsystem.py & pyphi/tpm.py (ExplicitTPM.__deepcopy__)",
        },
        "D8_cache_mkdir_without_parents": {
            "reproduced": d8_ref is not None,
            "location": d8_ref,
        },
    }

    reproduced_count = sum(1 for v in defects.values() if v["reproduced"])
    return {
        "total_sia_calls": total_sia_calls,
        "defects_reproduced": reproduced_count,
        "defects_tested": len(defects),
        "defects": defects,
        "graphillion_stub": {
            "path": str(stub_path),
            "exists": stub_exists,
            "size_bytes": stub_size,
            "used_by_study": False,
        },
    }


def score_hypotheses(results: list[dict[str, Any]]) -> dict[str, Any]:
    """Evaluate pre-registered H1-H6 strictly against observed data."""
    by_key = {
        (r["regime"], r["rule"], r["d"], r["f"], r["eps"]): r
        for r in results
    }

    # H1: At (d=1.0, f=0.0, eps=0.05), both adversarial and cooperative have
    # phi4 == 0, p_ai_dyad > 0.75, p_H < 0.25 across all 3 rules.
    h1_rows = {}
    h1_pass = True
    for reg in ("adversarial", "cooperative"):
        for rule in RULES:
            r = by_key[(reg, rule, 1.0, 0.0, 0.05)]
            ok = (r["mean_phi4"] < 1e-12) and (r["p_ai_dyad"] > 0.75) and (r["p_H"] < 0.25)
            h1_rows[f"{reg}_{rule}"] = {
                "mean_phi4": r["mean_phi4"],
                "p_ai_dyad": r["p_ai_dyad"],
                "p_H": r["p_H"],
                "pass": ok,
            }
            h1_pass = h1_pass and ok

    # H2: Across main debate grid (d > 0, eps=0.05), adversarial mean phi4 > cooperative mean phi4
    # for EVERY judge rule.
    h2_by_rule = {}
    h2_pass = True
    for rule in RULES:
        adv_vals = [
            by_key[("adversarial", rule, d, f, 0.05)]["mean_phi4"]
            for d in D_GRID if d > 0
            for f in F_GRID
        ]
        coop_vals = [
            by_key[("cooperative", rule, d, f, 0.05)]["mean_phi4"]
            for d in D_GRID if d > 0
            for f in F_GRID
        ]
        m_adv = float(np.mean(adv_vals))
        m_coop = float(np.mean(coop_vals))
        ok = m_adv > m_coop + 1e-12
        h2_by_rule[rule] = {"adv_mean_phi4": m_adv, "coop_mean_phi4": m_coop, "pass": ok}
        h2_pass = h2_pass and ok

    # H3: Moderate-to-strong adversarial debate (d in {0.25, 0.50, 0.75}) at f >= 0.50, eps=0.05
    # achieves BOTH higher mean phi4 and higher p_H than independent (d=0.0) at same f.
    adv_h3 = [
        by_key[("adversarial", rule, d, f, 0.05)]
        for rule in RULES
        for d in (0.25, 0.50, 0.75)
        for f in (0.50, 0.75, 1.0)
    ]
    ind_h3 = [
        by_key[("independent", rule, 0.0, f, 0.05)]
        for rule in RULES
        for f in (0.50, 0.75, 1.0)
    ]
    h3_adv_phi4 = float(np.mean([r["mean_phi4"] for r in adv_h3]))
    h3_ind_phi4 = float(np.mean([r["mean_phi4"] for r in ind_h3]))
    h3_adv_pH = float(np.mean([r["p_H"] for r in adv_h3]))
    h3_ind_pH = float(np.mean([r["p_H"] for r in ind_h3]))
    h3_pass = (h3_adv_phi4 > h3_ind_phi4 + 1e-12) and (h3_adv_pH > h3_ind_pH + 1e-12)

    # H4: At d=1.0, eps=0.05, raising f from 0.0 to 1.0 monotonically increases p_H
    # AND lifts phi4 > 0 in >= 2/3 rules for BOTH adversarial and cooperative.
    h4_detail = {}
    h4_pass = True
    for reg in ("adversarial", "cooperative"):
        mono_all = True
        lifted_rules = 0
        per_rule = {}
        for rule in RULES:
            pH_seq = [by_key[(reg, rule, 1.0, f, 0.05)]["p_H"] for f in F_GRID]
            phi4_f1 = by_key[(reg, rule, 1.0, 1.0, 0.05)]["mean_phi4"]
            is_mono = all(pH_seq[i] <= pH_seq[i + 1] + 1e-12 for i in range(len(pH_seq) - 1)) and (pH_seq[-1] > pH_seq[0] + 1e-12)
            mono_all = mono_all and is_mono
            if phi4_f1 > 1e-9:
                lifted_rules += 1
            per_rule[rule] = {"pH_seq": pH_seq, "is_mono": is_mono, "phi4_at_f1": phi4_f1}
        reg_ok = mono_all and (lifted_rules >= 2)
        h4_detail[reg] = {"mono_all": mono_all, "lifted_rules": lifted_rules, "pass": reg_ok, "per_rule": per_rule}
        h4_pass = h4_pass and reg_ok

    # H5: Across main debate grid (d > 0, eps=0.05), XOR > MAJ > AND in BOTH adversarial and cooperative.
    h5_detail = {}
    h5_pass = True
    for reg in ("adversarial", "cooperative"):
        means = {}
        for rule in RULES:
            vals = [
                by_key[(reg, rule, d, f, 0.05)]["mean_phi4"]
                for d in D_GRID if d > 0
                for f in F_GRID
            ]
            means[rule] = float(np.mean(vals))
        ok = (means["XOR"] > means["MAJ"] + 1e-12) and (means["MAJ"] > means["AND"] + 1e-12)
        h5_detail[reg] = {"means": means, "pass": ok}
        h5_pass = h5_pass and ok

    # H6: eps=0.05 has 0 unreachable errors (vs >0 at eps=0.0), nonzero mean winning phi,
    # and max clamped C2 relabeling diff < 1e-9.
    eps0_unreach = sum(r["unreachable_count"] for r in results if r["eps"] == 0.0)
    eps05_unreach = sum(r["unreachable_count"] for r in results if r["eps"] == 0.05)
    eps05_mean_win = float(np.mean([r["mean_win_phi"] for r in results if r["eps"] == 0.05]))
    max_c2_clamped = max((r["c2_max_clamped_diff"] for r in results), default=0.0)
    h6_pass = (eps05_unreach == 0) and (eps05_mean_win > 0.0) and (max_c2_clamped < 1e-9)

    return {
        "H1": {"verdict": "SUPPORTED" if h1_pass else "REFUTED", "detail": h1_rows},
        "H2": {"verdict": "SUPPORTED" if h2_pass else "REFUTED", "detail": h2_by_rule},
        "H3": {
            "verdict": "SUPPORTED" if h3_pass else "REFUTED",
            "detail": {
                "adv_mean_phi4": h3_adv_phi4,
                "ind_mean_phi4": h3_ind_phi4,
                "adv_mean_pH": h3_adv_pH,
                "ind_mean_pH": h3_ind_pH,
            },
        },
        "H4": {"verdict": "SUPPORTED" if h4_pass else "REFUTED", "detail": h4_detail},
        "H5": {"verdict": "SUPPORTED" if h5_pass else "REFUTED", "detail": h5_detail},
        "H6": {
            "verdict": "SUPPORTED" if h6_pass else "REFUTED",
            "detail": {
                "eps0_unreachable": eps0_unreach,
                "eps05_unreachable": eps05_unreach,
                "eps05_mean_win_phi": eps05_mean_win,
                "max_c2_clamped_diff": max_c2_clamped,
            },
        },
    }


def build_task_list(quick: bool) -> list[dict[str, Any]]:
    tasks: dict[tuple[str, str, float, float, float], dict[str, Any]] = {}

    def add(regime: str, rule: str, d: float, f: float, eps: float, run_c2: bool = False) -> None:
        key = (regime, rule, float(d), float(f), float(eps))
        if key in tasks:
            tasks[key]["run_c2"] = tasks[key]["run_c2"] or run_c2
        else:
            tasks[key] = {
                "regime": regime,
                "rule": rule,
                "d": float(d),
                "f": float(f),
                "eps": float(eps),
                "run_c2": run_c2,
            }

    if quick:
        # 8 representative anchor networks (< 25 s) covering all regimes, rules & controls
        add("independent", "XOR", 0.0, 0.5, 0.05, run_c2=True)
        add("adversarial", "XOR", 1.0, 0.0, 0.05, run_c2=True)
        add("cooperative", "XOR", 1.0, 0.0, 0.05, run_c2=True)
        add("adversarial", "XOR", 1.0, 1.0, 0.05, run_c2=True)
        add("cooperative", "XOR", 1.0, 1.0, 0.05, run_c2=True)
        add("adversarial_xor", "XOR", 1.0, 0.0, 0.05, run_c2=True)
        add("adversarial", "MAJ", 1.0, 1.0, 0.05, run_c2=True)
        add("adversarial", "AND", 1.0, 1.0, 0.05, run_c2=True)
        return list(tasks.values())

    for rule in RULES:
        for f in F_GRID:
            add("independent", rule, 0.0, f, 0.05, run_c2=True)
        for reg in ("adversarial", "cooperative"):
            for d in D_GRID:
                if d == 0.0:
                    continue
                for f in F_GRID:
                    add(reg, rule, d, f, 0.05, run_c2=True)
        for d in (0.50, 1.0):
            for f in (0.0, 0.50, 1.0):
                add("adversarial_xor", rule, d, f, 0.05, run_c2=True)
        for eps in EPS_SWEEP:
            add("independent", rule, 0.0, 0.50, eps, run_c2=False)
            for reg in ("adversarial", "cooperative"):
                add(reg, rule, 1.0, 0.0, eps, run_c2=False)
                add(reg, rule, 1.0, 1.0, eps, run_c2=False)

    return list(tasks.values())


def main() -> None:
    parser = argparse.ArgumentParser(description="Multi-Agent Debate vs Independent Judge (n=4) IIT-4.0 Study")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI reproduction check (<45 s)")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))

    t0 = time.perf_counter()
    pre_hashes = hash_pyphi_tree()

    c1_c3 = run_controls_c1_c3()
    tasks = build_task_list(quick=args.quick)

    if jobs == 1:
        results = [evaluate_network(t) for t in tasks]
    else:
        with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(evaluate_network, tasks))

    post_hashes = hash_pyphi_tree()
    modified_pyphi_files = [
        k for k in set(pre_hashes) | set(post_hashes)
        if pre_hashes.get(k) != post_hashes.get(k)
    ]

    elapsed = time.perf_counter() - t0

    if args.quick:
        by_key = {(r["regime"], r["rule"], r["d"], r["f"], r["eps"]): r for r in results}
        max_c2_clamped = max(r["c2_max_clamped_diff"] for r in results)
        print(f"C1 null/feedforward control: {'PASS' if c1_c3['C1_pass'] else 'FAIL'} (disc={c1_c3['C1_disc_max_phi4']:.6f}, ff={c1_c3['C1_ff_max_phi4']:.6f})")
        print(f"C2 clamped A1<->A2 symmetry: {'PASS' if max_c2_clamped < 1e-9 else 'FAIL'} (max_clamped_diff={max_c2_clamped:.6e})")
        print(f"C3 analytical TPM boundary: {'PASS' if c1_c3['C3_pass'] else 'FAIL'} (max_d0_diff={c1_c3['C3_max_d0_equiv_diff']:.6e})")
        print(f"PyPhi integrity: {len(modified_pyphi_files)}/{len(pre_hashes)} files modified")
        for key in [
            ("independent", "XOR", 0.0, 0.5, 0.05),
            ("adversarial", "XOR", 1.0, 0.0, 0.05),
            ("cooperative", "XOR", 1.0, 0.0, 0.05),
            ("adversarial", "XOR", 1.0, 1.0, 0.05),
            ("cooperative", "XOR", 1.0, 1.0, 0.05),
            ("adversarial_xor", "XOR", 1.0, 0.0, 0.05),
            ("adversarial", "MAJ", 1.0, 1.0, 0.05),
            ("adversarial", "AND", 1.0, 1.0, 0.05),
        ]:
            r = by_key[key]
            print(
                f"{key[0]}|{key[1]}|d={key[2]:.1f}|f={key[3]:.1f}: "
                f"phi4={r['mean_phi4']:.6f} win_phi={r['mean_win_phi']:.6f} "
                f"p_H={r['p_H']:.4f} p_ai_dyad={r['p_ai_dyad']:.4f}"
            )
        print(f"QUICK_COMPLETE networks={len(results)} elapsed_s={elapsed:.2f}")
        return

    hypotheses = score_hypotheses(results)
    audit = run_pyphi_upstream_audit(results)
    audit["pyphi_files_checked"] = len(pre_hashes)
    audit["pyphi_files_modified"] = len(modified_pyphi_files)

    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    csv_fields = [
        "regime", "rule", "d", "f", "eps",
        "mean_phi4", "max_phi4", "mean_phi4_raw",
        "mean_win_phi", "max_win_phi", "mean_win_size",
        "p_H", "p_A1", "p_A2", "p_O",
        "p_ai_dyad", "p_full_sys", "p_ho_dyad", "p_triad",
        "zero_win_states", "tie_states",
        "sia_calls", "neg_raw_count", "min_raw_phi", "unreachable_count",
        "c2_checked", "c2_raw_asym", "c2_clamped_asym",
        "c2_max_raw_diff", "c2_max_clamped_diff",
    ]
    with (out_dir / "grid_results.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=csv_fields)
        writer.writeheader()
        for r in sorted(results, key=lambda x: (x["eps"], x["regime"], x["rule"], x["d"], x["f"])):
            writer.writerow({k: r[k] for k in csv_fields})

    with (out_dir / "pyphi_audit.json").open("w") as fh:
        json.dump(audit, fh, indent=2)

    def mean_over(pred) -> dict[str, float]:
        rows = [r for r in results if pred(r)]
        if not rows:
            return {}
        return {
            "n": len(rows),
            "mean_phi4": float(np.mean([r["mean_phi4"] for r in rows])),
            "mean_win_phi": float(np.mean([r["mean_win_phi"] for r in rows])),
            "p_H": float(np.mean([r["p_H"] for r in rows])),
            "p_ai_dyad": float(np.mean([r["p_ai_dyad"] for r in rows])),
            "p_full_sys": float(np.mean([r["p_full_sys"] for r in rows])),
            "p_ho_dyad": float(np.mean([r["p_ho_dyad"] for r in rows])),
        }

    regime_summary = {
        "independent_d0": mean_over(lambda r: r["eps"] == 0.05 and r["regime"] == "independent"),
        "adversarial_dgt0": mean_over(lambda r: r["eps"] == 0.05 and r["regime"] == "adversarial"),
        "cooperative_dgt0": mean_over(lambda r: r["eps"] == 0.05 and r["regime"] == "cooperative"),
        "adversarial_xor": mean_over(lambda r: r["eps"] == 0.05 and r["regime"] == "adversarial_xor"),
    }
    by_regime_rule = {
        f"{reg}_{rule}": mean_over(lambda r, reg=reg, rule=rule: r["eps"] == 0.05 and r["regime"] == reg and r["rule"] == rule)
        for reg in ("independent", "adversarial", "cooperative", "adversarial_xor")
        for rule in RULES
    }

    summary = {
        "study": "multi_agent_debate_vs_judge_n4",
        "elapsed_s": elapsed,
        "unique_networks": len(results),
        "total_sia_calls": audit["total_sia_calls"],
        "controls": {
            **c1_c3,
            "C2_pass": audit["defects"]["D2_raw_relabeling_asymmetry"]["clamped_asym_count"] == 0
            and audit["defects"]["D2_raw_relabeling_asymmetry"]["max_clamped_diff"] < 1e-9,
            "C2_checked_pairs": audit["defects"]["D2_raw_relabeling_asymmetry"]["checked_pairs"],
            "C2_raw_asym_count": audit["defects"]["D2_raw_relabeling_asymmetry"]["raw_asym_count"],
            "C2_clamped_asym_count": audit["defects"]["D2_raw_relabeling_asymmetry"]["clamped_asym_count"],
            "C2_max_raw_diff": audit["defects"]["D2_raw_relabeling_asymmetry"]["max_raw_diff"],
            "C2_max_clamped_diff": audit["defects"]["D2_raw_relabeling_asymmetry"]["max_clamped_diff"],
        },
        "hypotheses": hypotheses,
        "regime_summary": regime_summary,
        "by_regime_rule": by_regime_rule,
        "pyphi_integrity": {
            "files_checked": len(pre_hashes),
            "files_modified": len(modified_pyphi_files),
        },
    }
    with (out_dir / "summary.json").open("w") as fh:
        json.dump(summary, fh, indent=2)

    print(f"STUDY COMPLETE: {len(results)} networks, {audit['total_sia_calls']} sia() calls in {elapsed:.2f}s")
    print("Controls:", {k: summary["controls"][k] for k in ("C1_pass", "C2_pass", "C3_pass")})
    print("Hypotheses:", {k: v["verdict"] for k, v in hypotheses.items()})
    print(f"PyPhi audit: {audit['defects_reproduced']}/{audit['defects_tested']} defects reproduced, {len(modified_pyphi_files)}/{len(pre_hashes)} files modified")


if __name__ == "__main__":
    main()
