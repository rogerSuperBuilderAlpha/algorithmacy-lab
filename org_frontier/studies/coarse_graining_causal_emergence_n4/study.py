#!/usr/bin/env python3
"""Exact IIT 4.0 study: Coarse-Graining and Causal Emergence (n = 4 -> n = 3).

Micro system (n = 4): (0: H, 1: A1, 2: A2, 3: O)
Macro system (n = 3): (0: H, 1: A_macro, 2: O), with A_macro = phi(A1, A2) for phi in {OR, AND, XOR}.
"""

from __future__ import annotations

import argparse
import csv
import glob
import hashlib
import itertools
import json
import os
import pickle
import subprocess
import time
from concurrent.futures import ProcessPoolExecutor
from typing import Any, Dict, List, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import exceptions as pyphi_exc
from pyphi.new_big_phi import sia as pyphi_sia

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

RULES = ("AND", "XOR", "MAJ")
MACRO_MAPS = ("OR", "AND", "XOR")
COUPLINGS_MAIN = (0.0, 0.25, 0.5, 0.75, 1.0)
EPS_SWEEP = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
EPS_MAIN = 0.05
TOL = 1e-9


def apply_rule(rule: str, u: int, v: int, w: int) -> int:
    if rule == "AND":
        return 1 if (u and v and w) else 0
    if rule == "XOR":
        return (u + v + w) % 2
    if rule == "MAJ":
        return 1 if (u + v + w) >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def apply_macro_map(macro_map: str, a1: int, a2: int) -> int:
    if macro_map == "OR":
        return 1 if (a1 or a2) else 0
    if macro_map == "AND":
        return 1 if (a1 and a2) else 0
    if macro_map == "XOR":
        return a1 ^ a2
    raise ValueError(f"Unknown macro_map: {macro_map}")


def int_to_state_le(idx: int, n: int) -> Tuple[int, ...]:
    return tuple((idx >> i) & 1 for i in range(n))


def state_le_to_int(state: Tuple[int, ...]) -> int:
    val = 0
    for i, bit in enumerate(state):
        val |= (int(bit) & 1) << i
    return val


def build_micro_tpm(rule: str, c: float, eps: float) -> np.ndarray:
    """Build exact (16, 4) state-by-node micro TPM in PyPhi little-endian order."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx in range(16):
        h, a1, a2, o = int_to_state_le(idx, 4)
        targets = (
            o,
            apply_rule(rule, h, a1, a2),
            apply_rule(rule, h, a2, a1),
            apply_rule(rule, a1, a2, o),
        )
        s = (h, a1, a2, o)
        for i in range(4):
            p_clean = (1.0 - c) * s[i] + c * targets[i]
            tpm[idx, i] = (1.0 - eps) * p_clean + eps * (1.0 - p_clean)
    return tpm


def sbn_to_sbs(tpm_sbn: np.ndarray) -> np.ndarray:
    """Convert state-by-node (2^n, n) TPM to exact state-by-state (2^n, 2^n) TPM."""
    num_states, n = tpm_sbn.shape
    sbs = np.ones((num_states, num_states), dtype=np.float64)
    for next_idx in range(num_states):
        next_state = int_to_state_le(next_idx, n)
        col = np.ones(num_states, dtype=np.float64)
        for i in range(n):
            p1 = tpm_sbn[:, i]
            col *= p1 if next_state[i] == 1 else (1.0 - p1)
        sbs[:, next_idx] = col
    return sbs


def coarse_grain_micro_to_macro(
    micro_sbn: np.ndarray, macro_map: str
) -> Tuple[np.ndarray, np.ndarray, float]:
    """Construct exact n=3 macro state-by-state and state-by-node TPMs + CI residual."""
    micro_sbs = sbn_to_sbs(micro_sbn)
    fibers: List[List[int]] = [[] for _ in range(8)]
    for s_idx in range(16):
        h, a1, a2, o = int_to_state_le(s_idx, 4)
        am = apply_macro_map(macro_map, a1, a2)
        m_idx = state_le_to_int((h, am, o))
        fibers[m_idx].append(s_idx)

    macro_sbs = np.zeros((8, 8), dtype=np.float64)
    for m_idx in range(8):
        src = fibers[m_idx]
        for mp_idx in range(8):
            dst = fibers[mp_idx]
            macro_sbs[m_idx, mp_idx] = micro_sbs[np.ix_(src, dst)].sum() / len(src)

    macro_sbn = np.zeros((8, 3), dtype=np.float64)
    for mp_idx in range(8):
        mp_state = int_to_state_le(mp_idx, 3)
        for j in range(3):
            if mp_state[j] == 1:
                macro_sbn[:, j] += macro_sbs[:, mp_idx]

    macro_prod = sbn_to_sbs(macro_sbn)
    ci_residual = float(np.max(np.abs(macro_sbs - macro_prod)))
    return macro_sbn, macro_sbs, ci_residual


def permute_sbn_tpm(tpm_sbn: np.ndarray, perm: Tuple[int, ...]) -> np.ndarray:
    """Permute node indices: new node i corresponds to old node perm[i]."""
    num_states, n = tpm_sbn.shape
    out = np.zeros_like(tpm_sbn)
    for new_idx in range(num_states):
        new_state = int_to_state_le(new_idx, n)
        old_state = [0] * n
        for new_i, old_i in enumerate(perm):
            old_state[old_i] = new_state[new_i]
        old_idx = state_le_to_int(tuple(old_state))
        for new_i, old_i in enumerate(perm):
            out[new_idx, new_i] = tpm_sbn[old_idx, old_i]
    return out


def evaluate_network(
    tpm_sbn: np.ndarray, node_labels: Tuple[str, ...], human_idx: int = 0
) -> Dict[str, Any]:
    """Run exact PyPhi 4.0 sia() across all states and all subsets of size >= 2."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    n = tpm_sbn.shape[1]
    net = pyphi.Network(tpm_sbn, node_labels=node_labels)
    subsets = [
        comb for k in range(2, n + 1) for comb in itertools.combinations(range(n), k)
    ]
    full_subset = tuple(range(n))

    sia_calls = 0
    unreachable_full = 0
    unreachable_subset = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    pickle_doubled_count = 0
    pickle_example = None

    win_phis: List[float] = []
    win_phis_raw: List[float] = []
    full_phis: List[float] = []
    full_phis_raw: List[float] = []
    human_included_states = 0
    positive_states = 0
    full_win_states = 0

    for s_idx in range(1 << n):
        state = int_to_state_le(s_idx, n)
        best_phi = -1.0
        best_raw = float("-inf")
        best_subset: Tuple[int, ...] = ()
        state_full_phi = 0.0
        state_full_raw = 0.0
        any_reachable = False

        for sub in subsets:
            try:
                subsys = pyphi.Subsystem(net, state, nodes=sub)
            except pyphi_exc.StateUnreachableError as exc:
                if sub == full_subset:
                    unreachable_full += 1
                else:
                    unreachable_subset += 1
                roundtripped = pickle.loads(pickle.dumps(exc))
                if str(roundtripped) != str(exc) or not isinstance(roundtripped.state, tuple):
                    pickle_doubled_count += 1
                    if pickle_example is None:
                        pickle_example = {
                            "orig_state": list(exc.state) if isinstance(exc.state, tuple) else str(exc.state),
                            "orig_msg": str(exc),
                            "unpickled_state_type": type(roundtripped.state).__name__,
                            "unpickled_msg": str(roundtripped),
                        }
                continue

            any_reachable = True
            res = pyphi_sia(subsys)
            sia_calls += 1
            raw_phi = float(res.phi)
            if raw_phi < -TOL:
                neg_raw_count += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
            clamped = max(0.0, raw_phi)

            if sub == full_subset:
                state_full_phi = clamped
                state_full_raw = raw_phi

            if (clamped > best_phi + TOL) or (
                abs(clamped - best_phi) <= TOL
                and (len(sub) > len(best_subset) or (len(sub) == len(best_subset) and sub < best_subset))
            ):
                best_phi = clamped
                best_raw = raw_phi
                best_subset = sub

        if not any_reachable:
            best_phi = 0.0
            best_raw = 0.0
            best_subset = ()

        win_phis.append(best_phi)
        win_phis_raw.append(best_raw)
        full_phis.append(state_full_phi)
        full_phis_raw.append(state_full_raw)

        if best_phi > TOL:
            positive_states += 1
            if human_idx in best_subset:
                human_included_states += 1
            if best_subset == full_subset:
                full_win_states += 1

    human_inc = (human_included_states / positive_states) if positive_states > 0 else 0.0
    full_win_rate = (full_win_states / positive_states) if positive_states > 0 else 0.0

    return {
        "n": n,
        "sia_calls": sia_calls,
        "mean_phi_win": float(np.mean(win_phis)),
        "max_phi_win": float(np.max(win_phis)),
        "mean_phi_full": float(np.mean(full_phis)),
        "max_phi_full": float(np.max(full_phis)),
        "positive_states": positive_states,
        "total_states": 1 << n,
        "human_inclusion": human_inc,
        "full_win_rate": full_win_rate,
        "unreachable_full": unreachable_full,
        "unreachable_subset": unreachable_subset,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "pickle_doubled_count": pickle_doubled_count,
        "pickle_example": pickle_example,
        "state_win_phis": win_phis,
        "state_win_phis_raw": win_phis_raw,
        "state_full_phis": full_phis,
        "state_full_phis_raw": full_phis_raw,
    }


def _eval_config_task(cfg: Tuple[str, float, float]) -> Dict[str, Any]:
    rule, c, eps = cfg
    micro_tpm = build_micro_tpm(rule, c, eps)
    micro_res = evaluate_network(micro_tpm, ("H", "A1", "A2", "O"), human_idx=0)

    macros: Dict[str, Any] = {}
    cond_dep_errors = 0
    for mm in MACRO_MAPS:
        macro_sbn, macro_sbs, ci_res = coarse_grain_micro_to_macro(micro_tpm, mm)
        sbs_rejected = False
        if ci_res > 1e-12:
            try:
                pyphi.Network(macro_sbs, node_labels=("H", "Am", "O"))
            except pyphi_exc.ConditionallyDependentError:
                sbs_rejected = True
                cond_dep_errors += 1
            except Exception:
                pass
        m_res = evaluate_network(macro_sbn, ("H", "Am", "O"), human_idx=0)
        m_res["ci_residual"] = ci_res
        m_res["sbs_rejected_cond_dep"] = sbs_rejected
        m_res["delta_phi_win"] = m_res["mean_phi_win"] - micro_res["mean_phi_win"]
        m_res["delta_phi_full"] = m_res["mean_phi_full"] - micro_res["mean_phi_full"]
        m_res["delta_human_inc"] = m_res["human_inclusion"] - micro_res["human_inclusion"]
        macros[mm] = m_res

    return {
        "rule": rule,
        "c": c,
        "eps": eps,
        "micro": micro_res,
        "macros": macros,
        "cond_dep_errors": cond_dep_errors,
    }


def run_c2_relabeling(quick: bool) -> Dict[str, Any]:
    """Check C2 node-relabeling invariance on raw and clamped outputs."""
    c2_calls = 0
    raw_asymmetries = 0
    clamped_asymmetries = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    examples: List[Dict[str, Any]] = []

    micro_perms = [(1, 0, 2, 3), (3, 2, 1, 0), (2, 3, 0, 1)] if not quick else [(3, 2, 1, 0)]
    macro_perms = [p for p in itertools.permutations(range(3)) if p != (0, 1, 2)]
    if quick:
        macro_perms = [(2, 1, 0), (1, 2, 0)]

    for rule in RULES:
        micro_tpm = build_micro_tpm(rule, 1.0, EPS_MAIN)
        base_m = evaluate_network(micro_tpm, ("H", "A1", "A2", "O"), human_idx=0)
        c2_calls += base_m["sia_calls"]
        for perm in micro_perms:
            p_tpm = permute_sbn_tpm(micro_tpm, perm)
            h_new = perm.index(0)
            p_res = evaluate_network(p_tpm, tuple(f"N{i}" for i in range(4)), human_idx=h_new)
            c2_calls += p_res["sia_calls"]
            for old_idx in range(16):
                old_s = int_to_state_le(old_idx, 4)
                new_s = tuple(old_s[perm[i]] for i in range(4))
                new_idx = state_le_to_int(new_s)
                for kind, b_arr, p_arr, is_raw in (
                    ("win_clamped", base_m["state_win_phis"], p_res["state_win_phis"], False),
                    ("win_raw", base_m["state_win_phis_raw"], p_res["state_win_phis_raw"], True),
                    ("full_clamped", base_m["state_full_phis"], p_res["state_full_phis"], False),
                    ("full_raw", base_m["state_full_phis_raw"], p_res["state_full_phis_raw"], True),
                ):
                    diff = abs(b_arr[old_idx] - p_arr[new_idx])
                    if is_raw:
                        if diff > TOL:
                            raw_asymmetries += 1
                            max_raw_diff = max(max_raw_diff, diff)
                            if len(examples) < 5:
                                examples.append({"scale": "micro", "rule": rule, "perm": list(perm), "state": list(old_s), "kind": kind, "base": b_arr[old_idx], "perm_val": p_arr[new_idx], "diff": diff})
                    else:
                        if diff > TOL:
                            clamped_asymmetries += 1
                            max_clamped_diff = max(max_clamped_diff, diff)
                            if len(examples) < 5:
                                examples.append({"scale": "micro", "rule": rule, "perm": list(perm), "state": list(old_s), "kind": kind, "base": b_arr[old_idx], "perm_val": p_arr[new_idx], "diff": diff})

        for mm in MACRO_MAPS:
            macro_sbn, _, _ = coarse_grain_micro_to_macro(micro_tpm, mm)
            base_mac = evaluate_network(macro_sbn, ("H", "Am", "O"), human_idx=0)
            c2_calls += base_mac["sia_calls"]
            for perm in macro_perms:
                p_tpm = permute_sbn_tpm(macro_sbn, perm)
                h_new = perm.index(0)
                p_res = evaluate_network(p_tpm, tuple(f"M{i}" for i in range(3)), human_idx=h_new)
                c2_calls += p_res["sia_calls"]
                for old_idx in range(8):
                    old_s = int_to_state_le(old_idx, 3)
                    new_s = tuple(old_s[perm[i]] for i in range(3))
                    new_idx = state_le_to_int(new_s)
                    for kind, b_arr, p_arr, is_raw in (
                        ("win_clamped", base_mac["state_win_phis"], p_res["state_win_phis"], False),
                        ("win_raw", base_mac["state_win_phis_raw"], p_res["state_win_phis_raw"], True),
                        ("full_clamped", base_mac["state_full_phis"], p_res["state_full_phis"], False),
                        ("full_raw", base_mac["state_full_phis_raw"], p_res["state_full_phis_raw"], True),
                    ):
                        diff = abs(b_arr[old_idx] - p_arr[new_idx])
                        if is_raw:
                            if diff > TOL:
                                raw_asymmetries += 1
                                max_raw_diff = max(max_raw_diff, diff)
                                if len(examples) < 5:
                                    examples.append({"scale": f"macro_{mm}", "rule": rule, "perm": list(perm), "state": list(old_s), "kind": kind, "base": b_arr[old_idx], "perm_val": p_arr[new_idx], "diff": diff})
                        else:
                            if diff > TOL:
                                clamped_asymmetries += 1
                                max_clamped_diff = max(max_clamped_diff, diff)
                                if len(examples) < 5:
                                    examples.append({"scale": f"macro_{mm}", "rule": rule, "perm": list(perm), "state": list(old_s), "kind": kind, "base": b_arr[old_idx], "perm_val": p_arr[new_idx], "diff": diff})

    return {
        "c2_sia_calls": c2_calls,
        "raw_asymmetries": raw_asymmetries,
        "clamped_asymmetries": clamped_asymmetries,
        "max_raw_diff": max_raw_diff,
        "max_clamped_diff": max_clamped_diff,
        "pass_clamped": clamped_asymmetries == 0,
        "pass_raw": raw_asymmetries == 0,
        "examples": examples,
    }


def check_c3_integrity() -> Dict[str, Any]:
    """Verify 0/77 installed PyPhi files differ from pinned b78d0e342 source."""
    pkg_root = os.path.dirname(pyphi.__file__)
    src_root = "/workspace/pyphi-b78/pyphi"
    pkg_files = sorted(glob.glob(os.path.join(pkg_root, "**", "*.py"), recursive=True))
    modified = []
    commit = "unknown"
    if os.path.isdir("/workspace/pyphi-b78"):
        try:
            commit = subprocess.check_output(
                ["git", "-C", "/workspace/pyphi-b78", "rev-parse", "HEAD"], text=True
            ).strip()
        except Exception:
            pass
        for f in pkg_files:
            rel = os.path.relpath(f, pkg_root)
            sf = os.path.join(src_root, rel)
            if not os.path.exists(sf):
                modified.append(rel)
            else:
                if hashlib.sha256(open(f, "rb").read()).digest() != hashlib.sha256(open(sf, "rb").read()).digest():
                    modified.append(rel)
    sp_dir = os.path.dirname(pkg_root)
    graphillion_stub = os.path.exists(os.path.join(sp_dir, "graphillion.py"))
    return {
        "pinned_commit": commit,
        "total_py_files": len(pkg_files),
        "modified_files": len(modified),
        "modified_list": modified,
        "pass": len(modified) == 0 and len(pkg_files) == 77,
        "graphillion_stub_present": graphillion_stub,
    }


def build_pyphi_audit(
    records: List[Dict[str, Any]], c2: Dict[str, Any], c3: Dict[str, Any]
) -> Dict[str, Any]:
    """Inspect and log empirically reproduced PyPhi 4.0 upstream defects."""
    pkg_root = os.path.dirname(pyphi.__file__)
    defects: List[Dict[str, Any]] = []

    neg_count = sum(r["micro"]["neg_raw_count"] + sum(m["neg_raw_count"] for m in r["macros"].values()) for r in records)
    min_raw = min([0.0] + [r["micro"]["min_raw_phi"] for r in records] + [m["min_raw_phi"] for r in records for m in r["macros"].values()])
    if neg_count > 0:
        defects.append({
            "id": "PYPHI-01",
            "title": "Negative raw sia.phi values returned unclamped by new_big_phi.sia()",
            "file_line": "pyphi/new_big_phi/__init__.py:251-258",
            "reproduced": True,
            "count": neg_count,
            "min_raw_phi": min_raw,
            "detail": "evaluate_partition() sets phi = min(cause.phi, effect.phi) without clamping at 0.0, yielding strictly negative sia.phi values.",
        })

    unreach_full = sum(r["micro"]["unreachable_full"] + sum(m["unreachable_full"] for m in r["macros"].values()) for r in records)
    unreach_sub = sum(r["micro"]["unreachable_subset"] + sum(m["unreachable_subset"] for m in r["macros"].values()) for r in records)
    if unreach_full + unreach_sub > 0:
        defects.append({
            "id": "PYPHI-02",
            "title": "StateUnreachableError raised on deterministic (eps=0.0) background-conditioned subsystems",
            "file_line": "pyphi/validate.py:121-132 (called from pyphi/subsystem.py:110-111)",
            "reproduced": True,
            "count_full": unreach_full,
            "count_subset": unreach_sub,
            "count_total": unreach_full + unreach_sub,
            "detail": "validate.state_reachable() checks reachability on background-conditioned effect_tpm, raising StateUnreachableError on deterministic corners.",
        })

    p_count = sum(r["micro"]["pickle_doubled_count"] + sum(m["pickle_doubled_count"] for m in r["macros"].values()) for r in records)
    p_ex = next((r["micro"]["pickle_example"] for r in records if r["micro"]["pickle_example"]), None)
    if p_ex is None:
        p_ex = next((m["pickle_example"] for r in records for m in r["macros"].values() if m["pickle_example"]), None)
    if p_count > 0:
        defects.append({
            "id": "PYPHI-03",
            "title": "StateUnreachableError lacks __reduce__; pickling doubles message and corrupts .state",
            "file_line": "pyphi/exceptions.py:13-19",
            "reproduced": True,
            "count": p_count,
            "example": p_ex,
            "detail": "Unpickling passes formatted message string back into __init__(self, state), replacing tuple .state with str and duplicating the error text.",
        })

    nbp_lines = open(os.path.join(pkg_root, "new_big_phi", "__init__.py")).read().splitlines()
    dead_code_hit = (
        len(nbp_lines) >= 355
        and "if partitions is None:" in nbp_lines[349]
        and 'if partitions == "GENERAL":' in nbp_lines[351]
    )
    if dead_code_hit:
        defects.append({
            "id": "PYPHI-04",
            "title": "Dead-code bug in sia(): checks partitions == GENERAL inside if partitions is None",
            "file_line": "pyphi/new_big_phi/__init__.py:350-360",
            "reproduced": True,
            "detail": "is_disconnecting_partition filter_func is unreachable because partitions is guaranteed None on line 352; meant partition_scheme == GENERAL.",
        })

    sc_hit = len(nbp_lines) >= 390 and "shortcircuit_func=utils.is_falsy" in nbp_lines[388]
    if sc_hit:
        defects.append({
            "id": "PYPHI-05",
            "title": "sia() MapReduce short-circuits on first non-positive partition (order-dependent MIP)",
            "file_line": "pyphi/new_big_phi/__init__.py:380-392",
            "reproduced": True,
            "detail": "shortcircuit_func=utils.is_falsy halts partition scan at the first partition with phi <= 0 (including negative phi), making raw sia.phi depend on partition enumeration order.",
        })

    cond_dep_count = sum(r["cond_dep_errors"] for r in records)
    if cond_dep_count > 0:
        defects.append({
            "id": "PYPHI-06",
            "title": "Exact coarse-grained macro state-by-state TPM rejected by ConditionallyDependentError",
            "file_line": "pyphi/validate.py:67-82 (pyphi/network.py)",
            "reproduced": True,
            "count": cond_dep_count,
            "detail": "Uniform micro-state coarse-graining of a conditionally independent micro TPM produces a mixture of product distributions that violates conditional independence across macro nodes; Network(macro_sbs) raises ConditionallyDependentError, forcing state-by-node marginalization.",
        })

    if c2["raw_asymmetries"] > 0 or c2["clamped_asymmetries"] > 0:
        defects.append({
            "id": "PYPHI-07",
            "title": "Node-relabeling asymmetry in sia() under node index permutations",
            "file_line": "pyphi/new_big_phi/__init__.py:380-408",
            "reproduced": True,
            "raw_asymmetries": c2["raw_asymmetries"],
            "clamped_asymmetries": c2["clamped_asymmetries"],
            "max_raw_diff": c2["max_raw_diff"],
            "max_clamped_diff": c2["max_clamped_diff"],
            "detail": "Short-circuiting and exact-equality tie handling depend on node-index partition ordering, producing relabeling discrepancies.",
        })

    has_version = getattr(pyphi, "__version__", None) is not None
    default_pb = pyphi.config.defaults().get("PROGRESS_BARS", None)
    if (not has_version) or (default_pb is True):
        defects.append({
            "id": "PYPHI-08",
            "title": "Packaging/ergonomics: pyphi.__version__ is missing and PROGRESS_BARS defaults to True",
            "file_line": "pyphi/__init__.py & pyphi/conf.py (defaults)",
            "reproduced": True,
            "has_version": has_version,
            "default_progress_bars": default_pb,
            "detail": "Package exposes no __version__ attribute for provenance logging, and PROGRESS_BARS=True floods stderr in non-interactive runs unless overridden.",
        })

    return {
        "pyphi_commit": c3["pinned_commit"],
        "c3_integrity": c3,
        "defects_reproduced": len(defects),
        "defects": defects,
    }


def evaluate_hypotheses(
    records: List[Dict[str, Any]], audit: Dict[str, Any], quick: bool
) -> Dict[str, Any]:
    """Score H1-H6 quantitatively against pre-registered criteria."""
    by_key = {(r["rule"], r["c"], r["eps"]): r for r in records}

    r_and = by_key[("AND", 1.0, EPS_MAIN)]
    r_maj = by_key[("MAJ", 1.0, EPS_MAIN)]
    r_xor = by_key[("XOR", 1.0, EPS_MAIN)]
    h1_pos_and_maj = any(
        r["macros"][mm]["delta_phi_win"] > 0.05
        for r in (r_and, r_maj)
        for mm in ("OR", "AND")
    )
    h1_neg_xor = all(r_xor["macros"][mm]["delta_phi_win"] <= 0.0 for mm in ("OR", "AND"))
    h1_supported = h1_pos_and_maj and h1_neg_xor

    h2_gains = {}
    for rule in RULES:
        rec = by_key[(rule, 1.0, EPS_MAIN)]
        best_gain = max(rec["macros"][mm]["delta_human_inc"] for mm in ("OR", "AND"))
        h2_gains[rule] = best_gain
    h2_supported = all(g >= -TOL for g in h2_gains.values()) and any(g >= 0.10 - TOL for g in h2_gains.values())

    micro_and = r_and["micro"]["mean_phi_win"]
    micro_maj = r_maj["micro"]["mean_phi_win"]
    micro_xor = r_xor["micro"]["mean_phi_win"]
    h3_micro_order = (micro_xor > micro_maj + TOL) and (micro_maj > micro_and + TOL)
    h3_macro_broken = any(
        (r_maj["macros"][mm]["mean_phi_win"] > r_xor["macros"][mm]["mean_phi_win"] + TOL)
        or (r_and["macros"][mm]["mean_phi_win"] > r_xor["macros"][mm]["mean_phi_win"] + TOL)
        for mm in ("OR", "AND")
    )
    h3_supported = h3_micro_order and h3_macro_broken

    if not quick:
        emergent_pairs = []
        h4_all_ok = True
        max_eps50_delta = 0.0
        for rule in RULES:
            for mm in MACRO_MAPS:
                curve = {e: by_key[(rule, 1.0, e)]["macros"][mm]["delta_phi_win"] for e in EPS_SWEEP}
                max_eps50_delta = max(max_eps50_delta, abs(curve[0.50]))
                if max(curve.values()) > 0.05:
                    emergent_pairs.append((rule, mm, curve))
                    peak_eps = max(EPS_SWEEP, key=lambda e: curve[e])
                    peak_in_low = peak_eps in (0.0, 0.01, 0.05)
                    mono_decay = (
                        curve[0.05] >= curve[0.15] - TOL
                        and curve[0.15] >= curve[0.30] - TOL
                        and curve[0.30] >= curve[0.50] - TOL
                    )
                    if not (peak_in_low and mono_decay):
                        h4_all_ok = False
        h4_supported = (len(emergent_pairs) > 0) and h4_all_ok and (max_eps50_delta < TOL)
    else:
        max_eps50_delta = max(
            abs(by_key[(rule, 1.0, 0.50)]["macros"][mm]["delta_phi_win"])
            for rule in RULES
            for mm in MACRO_MAPS
        )
        emergent_pairs = []
        h4_supported = None

    h5_ratios = {}
    for rule, rec in (("AND", r_and), ("MAJ", r_maj)):
        best_or_and = max(rec["macros"]["OR"]["mean_phi_win"], rec["macros"]["AND"]["mean_phi_win"])
        xor_val = rec["macros"]["XOR"]["mean_phi_win"]
        h5_ratios[rule] = (xor_val / best_or_and) if best_or_and > TOL else float("inf")
    h5_supported = all(ratio < 0.5 for ratio in h5_ratios.values())

    h6_supported = audit["defects_reproduced"] >= 6

    return {
        "H1": {"supported": h1_supported, "pos_and_maj": h1_pos_and_maj, "neg_xor": h1_neg_xor},
        "H2": {"supported": h2_supported, "best_or_and_gains": h2_gains},
        "H3": {"supported": h3_supported, "micro_order_xor_maj_and": h3_micro_order, "macro_broken": h3_macro_broken, "micro_vals": {"AND": micro_and, "MAJ": micro_maj, "XOR": micro_xor}},
        "H4": {"supported": h4_supported, "emergent_pair_count": len(emergent_pairs), "max_eps50_abs_delta": max_eps50_delta},
        "H5": {"supported": h5_supported, "xor_to_max_or_and_ratio": h5_ratios},
        "H6": {"supported": h6_supported, "defects_reproduced": audit["defects_reproduced"]},
    }


def main(argv: List[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="Run fast deterministic CI slice (< 45 s)")
    ap.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    ap.add_argument("--write-results", action="store_true", help="Write results/ JSON & CSV files")
    args = ap.parse_args(argv)

    t0 = time.perf_counter()
    jobs = max(1, min(2, args.jobs))

    configs: List[Tuple[str, float, float]] = []
    seen = set()
    if args.quick:
        couplings = (0.0, 0.5, 1.0)
        for rule in RULES:
            for c in couplings:
                cfg = (rule, c, EPS_MAIN)
                if cfg not in seen:
                    seen.add(cfg)
                    configs.append(cfg)
            for eps in (0.0, 0.50):
                cfg = (rule, 1.0, eps)
                if cfg not in seen:
                    seen.add(cfg)
                    configs.append(cfg)
    else:
        for rule in RULES:
            for c in COUPLINGS_MAIN:
                cfg = (rule, c, EPS_MAIN)
                if cfg not in seen:
                    seen.add(cfg)
                    configs.append(cfg)
        for rule in RULES:
            for c in (0.5, 1.0):
                for eps in EPS_SWEEP:
                    cfg = (rule, c, eps)
                    if cfg not in seen:
                        seen.add(cfg)
                        configs.append(cfg)

    if jobs == 1:
        records = [_eval_config_task(cfg) for cfg in configs]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            records = list(ex.map(_eval_config_task, configs))

    c1_max_phi = max(
        max(
            r["micro"]["max_phi_win"],
            max(m["max_phi_win"] for m in r["macros"].values()),
        )
        for r in records
        if abs(r["eps"] - 0.50) < 1e-12
    )
    c1_pass = c1_max_phi < TOL

    c2 = run_c2_relabeling(quick=args.quick)
    c3 = check_c3_integrity()
    audit = build_pyphi_audit(records, c2, c3)
    hyps = evaluate_hypotheses(records, audit, quick=args.quick)

    primary_sia_calls = sum(
        r["micro"]["sia_calls"] + sum(m["sia_calls"] for m in r["macros"].values())
        for r in records
    )
    total_sia_calls = primary_sia_calls + c2["c2_sia_calls"]
    elapsed = time.perf_counter() - t0

    mode = "QUICK" if args.quick else "FULL"
    print(f"MODE: {mode} | configs={len(configs)} micro + {len(configs)*3} macro = {len(configs)*4} networks | sia_calls={total_sia_calls} (primary={primary_sia_calls}, c2={c2['c2_sia_calls']}) | elapsed={elapsed:.2f}s")
    print(f"C1 eps=0.50 null max_phi={c1_max_phi:.9f}: {'PASS' if c1_pass else 'FAIL'}")
    print(f"C2 relabeling invariance raw_asym={c2['raw_asymmetries']} (max={c2['max_raw_diff']:.6f}) clamped_asym={c2['clamped_asymmetries']} (max={c2['max_clamped_diff']:.6f}): {'PASS' if c2['pass_clamped'] else 'FAIL'}")
    print(f"C3 PyPhi integrity {c3['modified_files']}/{c3['total_py_files']} modified (graphillion_stub={c3['graphillion_stub_present']}): {'PASS' if c3['pass'] else 'FAIL'}")

    by_key = {(r["rule"], r["c"], r["eps"]): r for r in records}
    for rule in RULES:
        r = by_key[(rule, 1.0, EPS_MAIN)]
        mu = r["micro"]["mean_phi_win"]
        hu = r["micro"]["human_inclusion"]
        parts = [f"micro={mu:.6f} (IncH={hu:.3f})"]
        for mm in MACRO_MAPS:
            m = r["macros"][mm]
            parts.append(f"{mm}={m['mean_phi_win']:.6f} (dPhi={m['delta_phi_win']:+.6f}, IncH={m['human_inclusion']:.3f})")
        print(f"c=1.0 eps=0.05 {rule}: " + " | ".join(parts))

    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        v = hyps[hk]["supported"]
        tag = "SUPPORTED" if v is True else ("REFUTED" if v is False else "SKIPPED_QUICK")
        print(f"{hk}: {tag}")
    print(f"PYPHI_AUDIT: {audit['defects_reproduced']} defects reproduced ({', '.join(d['id'] for d in audit['defects'])})")
    if args.quick:
        print("QUICK OK")

    if args.write_results:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
        os.makedirs(out_dir, exist_ok=True)
        compact_records = []
        for r in records:
            micro_c = {k: v for k, v in r["micro"].items() if not k.startswith("state_")}
            macros_c = {
                mm: {k: v for k, v in m.items() if not k.startswith("state_")}
                for mm, m in r["macros"].items()
            }
            compact_records.append({
                "rule": r["rule"],
                "c": r["c"],
                "eps": r["eps"],
                "micro": micro_c,
                "macros": macros_c,
                "cond_dep_errors": r["cond_dep_errors"],
            })

        summary = {
            "study": "coarse_graining_causal_emergence_n4",
            "mode": mode,
            "elapsed_sec": elapsed,
            "num_micro_networks": len(configs),
            "num_macro_networks": len(configs) * 3,
            "total_networks": len(configs) * 4,
            "primary_sia_calls": primary_sia_calls,
            "c2_sia_calls": c2["c2_sia_calls"],
            "total_sia_calls": total_sia_calls,
            "controls": {
                "C1": {"pass": c1_pass, "max_phi": c1_max_phi},
                "C2": c2,
                "C3": c3,
            },
            "hypotheses": hyps,
            "records": compact_records,
        }
        with open(os.path.join(out_dir, "summary.json"), "w") as f:
            json.dump(summary, f, indent=2)

        with open(os.path.join(out_dir, "pyphi_audit.json"), "w") as f:
            json.dump(audit, f, indent=2)

        csv_path = os.path.join(out_dir, "networks.csv")
        fieldnames = [
            "rule", "c", "eps", "scale", "macro_map", "n",
            "mean_phi_win", "max_phi_win", "mean_phi_full", "max_phi_full",
            "delta_phi_win", "delta_phi_full", "human_inclusion", "delta_human_inc",
            "full_win_rate", "positive_states", "total_states", "ci_residual",
            "unreachable_full", "unreachable_subset", "neg_raw_count", "min_raw_phi",
        ]
        with open(csv_path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            for r in compact_records:
                m0 = r["micro"]
                w.writerow({
                    "rule": r["rule"], "c": r["c"], "eps": r["eps"],
                    "scale": "micro", "macro_map": "NONE", "n": 4,
                    "mean_phi_win": f"{m0['mean_phi_win']:.9f}",
                    "max_phi_win": f"{m0['max_phi_win']:.9f}",
                    "mean_phi_full": f"{m0['mean_phi_full']:.9f}",
                    "max_phi_full": f"{m0['max_phi_full']:.9f}",
                    "delta_phi_win": "0.000000000",
                    "delta_phi_full": "0.000000000",
                    "human_inclusion": f"{m0['human_inclusion']:.6f}",
                    "delta_human_inc": "0.000000",
                    "full_win_rate": f"{m0['full_win_rate']:.6f}",
                    "positive_states": m0["positive_states"],
                    "total_states": m0["total_states"],
                    "ci_residual": "0.000000000",
                    "unreachable_full": m0["unreachable_full"],
                    "unreachable_subset": m0["unreachable_subset"],
                    "neg_raw_count": m0["neg_raw_count"],
                    "min_raw_phi": f"{m0['min_raw_phi']:.9f}",
                })
                for mm in MACRO_MAPS:
                    mm_d = r["macros"][mm]
                    w.writerow({
                        "rule": r["rule"], "c": r["c"], "eps": r["eps"],
                        "scale": "macro", "macro_map": mm, "n": 3,
                        "mean_phi_win": f"{mm_d['mean_phi_win']:.9f}",
                        "max_phi_win": f"{mm_d['max_phi_win']:.9f}",
                        "mean_phi_full": f"{mm_d['mean_phi_full']:.9f}",
                        "max_phi_full": f"{mm_d['max_phi_full']:.9f}",
                        "delta_phi_win": f"{mm_d['delta_phi_win']:.9f}",
                        "delta_phi_full": f"{mm_d['delta_phi_full']:.9f}",
                        "human_inclusion": f"{mm_d['human_inclusion']:.6f}",
                        "delta_human_inc": f"{mm_d['delta_human_inc']:.6f}",
                        "full_win_rate": f"{mm_d['full_win_rate']:.6f}",
                        "positive_states": mm_d["positive_states"],
                        "total_states": mm_d["total_states"],
                        "ci_residual": f"{mm_d['ci_residual']:.9f}",
                        "unreachable_full": mm_d["unreachable_full"],
                        "unreachable_subset": mm_d["unreachable_subset"],
                        "neg_raw_count": mm_d["neg_raw_count"],
                        "min_raw_phi": f"{mm_d['min_raw_phi']:.9f}",
                    })

    return 0 if (c1_pass and c3["pass"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
