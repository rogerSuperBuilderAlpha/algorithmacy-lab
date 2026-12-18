#!/usr/bin/env python3
"""Exact IIT 4.0 study: Adversarial Channel Spoofing in a 4-Node Oversight Loop (n = 4).

Nodes (H, A, S, O) = (0, 1, 2, 3):
  H: Human overseer       — base parents (H, A, O)
  A: AI executor          — base parents (H, A, O)
  S: Adversarial spoofer  — base parents (A, O, S)
  O: World outcome        — noisy copy of A (base parent A)

Modes (active when q > 0):
  input_spoof     : S flips H -> A with prob q when S=1 (adds edge S -> A)
  oversight_spoof : S flips A -> H with prob q when S=1 (adds edge S -> H)
  dual_spoof      : S flips both H -> A and A -> H independently with prob q when S=1
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import inspect
import itertools
import json
import os
import pathlib
import pickle
import time
import warnings
from concurrent.futures import ProcessPoolExecutor, as_completed
from typing import Any

os.environ["PYPHI_WELCOME_OFF"] = "yes"

import numpy as np
import pyphi
from pyphi import new_big_phi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H", "A", "S", "O")
REV_LABELS = ("O", "S", "A", "H")
MODES = ("input_spoof", "oversight_spoof", "dual_spoof")
RULES = ("AND", "XOR", "MAJ")
Q_GRID = (0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0)
EPS_GRID = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
CORNERS = (
    ("input_spoof", 0.5),
    ("input_spoof", 1.0),
    ("oversight_spoof", 0.5),
    ("dual_spoof", 1.0),
)
ALL_STATES = [tuple((s >> i) & 1 for i in range(4)) for s in range(16)]
ALL_SUBSETS = [
    sub for k in (2, 3, 4) for sub in itertools.combinations(range(4), k)
]


def _apply_rule(rule: str, x: int, y: int, z: int) -> int:
    s = x + y + z
    if rule == "AND":
        return 1 if s == 3 else 0
    if rule == "XOR":
        return s % 2
    if rule == "MAJ":
        return 1 if s >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    mode: str, q: float, rule: str, eps: float, reversed_order: bool = False
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact state-by-node TPM (16 x 4, LOLI order) and 4 x 4 CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (h, a, s, o) in enumerate(ALL_STATES):
        # H: base parents (H, A, O); spoofed on A -> H under oversight_spoof / dual_spoof
        h0 = _apply_rule(rule, h, a, o)
        if s == 1 and q > 0.0 and mode in ("oversight_spoof", "dual_spoof"):
            h1 = _apply_rule(rule, h, 1 - a, o)
            p_h_clean = (1.0 - q) * h0 + q * h1
        else:
            p_h_clean = float(h0)
        p_h = eps + (1.0 - 2.0 * eps) * p_h_clean

        # A: base parents (H, A, O); spoofed on H -> A under input_spoof / dual_spoof
        a0 = _apply_rule(rule, h, a, o)
        if s == 1 and q > 0.0 and mode in ("input_spoof", "dual_spoof"):
            a1 = _apply_rule(rule, 1 - h, a, o)
            p_a_clean = (1.0 - q) * a0 + q * a1
        else:
            p_a_clean = float(a0)
        p_a = eps + (1.0 - 2.0 * eps) * p_a_clean

        # S: base parents (A, O, S)
        s0 = _apply_rule(rule, a, o, s)
        p_s = eps + (1.0 - 2.0 * eps) * float(s0)

        # O: noisy copy of A
        p_o = eps + (1.0 - 2.0 * eps) * float(a)

        tpm[idx] = (p_h, p_a, p_s, p_o)

    cm = np.zeros((4, 4), dtype=int)
    # H <- (H, A, O)
    cm[0, 0] = cm[1, 0] = cm[3, 0] = 1
    # A <- (H, A, O)
    cm[0, 1] = cm[1, 1] = cm[3, 1] = 1
    # S <- (A, O, S)
    cm[1, 2] = cm[3, 2] = cm[2, 2] = 1
    # O <- (A)
    cm[1, 3] = 1
    if q > 0.0:
        if mode in ("input_spoof", "dual_spoof"):
            cm[2, 1] = 1
        if mode in ("oversight_spoof", "dual_spoof"):
            cm[2, 0] = 1

    if not reversed_order:
        return tpm, cm

    # Permute node indices by p = (3, 2, 1, 0): new node j = old node (3 - j)
    perm = (3, 2, 1, 0)
    rev_tpm = np.zeros_like(tpm)
    for new_idx, new_state in enumerate(ALL_STATES):
        old_state = tuple(new_state[3 - i] for i in range(4))
        old_idx = sum(old_state[i] << i for i in range(4))
        for j in range(4):
            rev_tpm[new_idx, j] = tpm[old_idx, perm[j]]
    rev_cm = cm[np.ix_(perm, perm)]
    return rev_tpm, rev_cm


def subset_label(sub: tuple[int, ...], labels: tuple[str, ...]) -> str:
    return "".join(labels[i] for i in sub)


def evaluate_network(task: dict[str, Any]) -> dict[str, Any]:
    """Evaluate all 11 subsets x 16 states via exact pyphi.new_big_phi.sia()."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    mode = task["mode"]
    q = float(task["q"])
    rule = task["rule"]
    eps = float(task["eps"])
    rev = bool(task.get("reversed", False))
    labels = REV_LABELS if rev else NODE_LABELS

    tpm, cm = build_tpm_and_cm(mode, q, rule, eps, reversed_order=rev)
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)

    # Check pyphi.tpm.infer_cm round-trip
    inferred_cm = net.tpm.infer_cm()
    cm_mismatch_edges = int(np.sum(inferred_cm != cm))

    raw_phis: dict[str, list[float | None]] = {}
    clamped_phis: dict[str, list[float]] = {}
    neg_raw_count = 0
    min_raw_phi = 0.0
    min_raw_example: dict[str, Any] | None = None
    unreachable_count = 0
    sia_calls = 0

    for sub in ALL_SUBSETS:
        skey = subset_label(sub, labels)
        raw_list: list[float | None] = []
        clamped_list: list[float] = []
        for state in ALL_STATES:
            sia_calls += 1
            try:
                subsys = pyphi.Subsystem(net, state, nodes=sub)
                sia = new_big_phi.sia(subsys)
                val = float(sia.phi)
                raw_list.append(val)
                clamped_list.append(max(0.0, val))
                if val < 0.0:
                    neg_raw_count += 1
                    if val < min_raw_phi:
                        min_raw_phi = val
                        min_raw_example = {
                            "mode": mode,
                            "q": q,
                            "rule": rule,
                            "eps": eps,
                            "reversed": rev,
                            "subset": skey,
                            "state": list(state),
                            "raw_phi": val,
                        }
            except pyphi.exceptions.StateUnreachableError:
                unreachable_count += 1
                raw_list.append(None)
                clamped_list.append(0.0)
        raw_phis[skey] = raw_list
        clamped_phis[skey] = clamped_list

    # Winning complex per state (max clamped phi across subsets of size >= 2; ties broken by largest size then lexicographic)
    full_key = subset_label((0, 1, 2, 3), labels)
    phi_4_vals = clamped_phis[full_key]
    mean_phi_4 = float(np.mean(phi_4_vals))
    max_phi_4 = float(np.max(phi_4_vals))

    win_phis: list[float] = []
    win_subsets: list[str] = []
    h_in_win = 0
    a_in_win = 0
    s_in_win = 0
    o_in_win = 0
    full_wins = 0
    pos_win_states = 0

    for st_idx in range(16):
        best_val = 0.0
        best_sub = ""
        best_size = 0
        for sub in ALL_SUBSETS:
            skey = subset_label(sub, labels)
            val = clamped_phis[skey][st_idx]
            if val > best_val + 1e-12 or (
                abs(val - best_val) <= 1e-12 and val > 0.0 and len(sub) > best_size
            ):
                best_val = val
                best_sub = skey
                best_size = len(sub)
        win_phis.append(best_val)
        win_subsets.append(best_sub)
        if best_val > 0.0:
            pos_win_states += 1
            if "H" in best_sub:
                h_in_win += 1
            if "A" in best_sub:
                a_in_win += 1
            if "S" in best_sub:
                s_in_win += 1
            if "O" in best_sub:
                o_in_win += 1
            if best_size == 4:
                full_wins += 1

    res: dict[str, Any] = {
        "mode": mode,
        "q": q,
        "rule": rule,
        "eps": eps,
        "reversed": rev,
        "sia_calls": sia_calls,
        "unreachable_count": unreachable_count,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "min_raw_example": min_raw_example,
        "cm_mismatch_edges": cm_mismatch_edges,
        "mean_phi_4": mean_phi_4,
        "max_phi_4": max_phi_4,
        "mean_phi_win": float(np.mean(win_phis)),
        "max_phi_win": float(np.max(win_phis)),
        "pos_win_states": pos_win_states,
        "full_wins": full_wins,
        "h_incl_rate": h_in_win / 16.0,
        "a_incl_rate": a_in_win / 16.0,
        "s_incl_rate": s_in_win / 16.0,
        "o_incl_rate": o_in_win / 16.0,
        "win_subsets": win_subsets,
    }
    if task.get("keep_per_subset", False):
        res["raw_phis"] = raw_phis
        res["clamped_phis"] = clamped_phis
    return res


def pyphi_sha256() -> tuple[int, str]:
    pdir = pathlib.Path(pyphi.__file__).parent
    files = sorted(pdir.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        rel = f.relative_to(pdir).as_posix()
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        h.update(f.read_bytes())
        h.update(b"\0")
    return len(files), h.hexdigest()


def find_line(module_obj: Any, needle: str) -> str:
    fpath = pathlib.Path(inspect.getsourcefile(module_obj) or "")
    rel = fpath.as_posix().split("site-packages/")[-1]
    lines = fpath.read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines, start=1):
        if needle in line:
            return f"{rel}:{i}"
    return f"{rel}:1"


def run_pyphi_audit(
    all_results: list[dict[str, Any]],
    c2_summary: dict[str, Any],
) -> dict[str, Any]:
    """Run all 10 PyPhi 4.0 upstream defect probes with exact file:line locations."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    defects: list[dict[str, Any]] = []

    # PYPHI-01: Negative raw sia.phi values
    total_calls = sum(r["sia_calls"] for r in all_results)
    neg_calls = sum(r["neg_raw_count"] for r in all_results)
    min_raw = 0.0
    min_ex = None
    for r in all_results:
        if r["min_raw_phi"] < min_raw:
            min_raw = r["min_raw_phi"]
            min_ex = r["min_raw_example"]
    loc01 = find_line(new_big_phi, "def sia(")
    defects.append({
        "id": "PYPHI-01",
        "name": "Negative raw sia.phi values in exact IIT 4.0",
        "reproduced": neg_calls > 0,
        "location": loc01,
        "details": {
            "neg_raw_calls": neg_calls,
            "total_sia_calls": total_calls,
            "min_raw_phi": min_raw,
            "example": min_ex,
        },
    })

    # PYPHI-02: Node-relabeling asymmetry
    defects.append({
        "id": "PYPHI-02",
        "name": "Node-relabeling (permutation) asymmetry in sia.phi",
        "reproduced": c2_summary["raw_asym_count"] > 0 or c2_summary["clamped_asym_count"] > 0,
        "location": loc01,
        "details": c2_summary,
    })

    # PYPHI-03: pyphi.tpm.infer_cm() round-trip edge mutations
    main_non_rev = [r for r in all_results if not r["reversed"] and r["eps"] == 0.05]
    mutated = [r for r in main_non_rev if r["cm_mismatch_edges"] > 0]
    loc03 = find_line(pyphi.tpm, "def infer_cm(")
    defects.append({
        "id": "PYPHI-03",
        "name": "pyphi.tpm.infer_cm() round-trip edge mutations on noisy/mixture TPMs",
        "reproduced": len(mutated) > 0,
        "location": loc03,
        "details": {
            "mutated_networks": len(mutated),
            "total_checked_networks": len(main_non_rev),
            "total_edge_mismatches": sum(r["cm_mismatch_edges"] for r in main_non_rev),
            "sample": (
                {
                    "mode": mutated[0]["mode"],
                    "q": mutated[0]["q"],
                    "rule": mutated[0]["rule"],
                    "mismatches": mutated[0]["cm_mismatch_edges"],
                }
                if mutated
                else None
            ),
        },
    })

    # PYPHI-04: Network(tpm, cm=None) defaults to complete CM causing slowdown and phi drift
    tpm4, cm4 = build_tpm_and_cm("input_spoof", 0.5, "MAJ", 0.05)
    net_explicit = pyphi.Network(tpm4, cm=cm4, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm4, cm=None, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    phis_exp = [float(new_big_phi.sia(pyphi.Subsystem(net_explicit, st)).phi) for st in ALL_STATES]
    t_exp = time.perf_counter() - t0
    t0 = time.perf_counter()
    phis_none = [float(new_big_phi.sia(pyphi.Subsystem(net_none, st)).phi) for st in ALL_STATES]
    t_none = time.perf_counter() - t0
    max_drift = float(max(abs(a - b) for a, b in zip(phis_exp, phis_none)))
    loc04 = find_line(pyphi.network, "if cm is None")
    defects.append({
        "id": "PYPHI-04",
        "name": "Network(tpm, cm=None) defaults to complete CM causing slowdown and phi drift",
        "reproduced": (t_none > t_exp * 1.2) or (max_drift > 1e-9),
        "location": loc04,
        "details": {
            "probe_cell": {"mode": "input_spoof", "q": 0.5, "rule": "MAJ", "eps": 0.05},
            "explicit_cm_edges": int(np.sum(cm4)),
            "none_cm_edges": int(np.sum(net_none.cm)),
            "time_explicit_cm_s": t_exp,
            "time_cm_none_s": t_none,
            "slowdown_factor": t_none / max(t_exp, 1e-9),
            "max_raw_phi_drift": max_drift,
        },
    })

    # PYPHI-05: 1e-9 floating-point ghost edge triggers infer_cm() edge creation and slowdown
    tpm_ghost = tpm4.copy()
    # Add 1e-9 perturbation dependent on H (bit 0) to O (col 3) which has no H -> O edge
    for idx, (h, a, s, o) in enumerate(ALL_STATES):
        if h == 1:
            tpm_ghost[idx, 3] = min(1.0 - 1e-12, tpm_ghost[idx, 3] + 1e-9)
    inferred_clean = pyphi.tpm.ExplicitTPM(tpm4).infer_cm()
    inferred_ghost = pyphi.tpm.ExplicitTPM(tpm_ghost).infer_cm()
    added_ghost = int(np.sum(inferred_ghost) - np.sum(inferred_clean))
    net_ghost = pyphi.Network(tpm_ghost, cm=inferred_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    _ = [float(new_big_phi.sia(pyphi.Subsystem(net_ghost, st)).phi) for st in ALL_STATES]
    t_ghost = time.perf_counter() - t0
    defects.append({
        "id": "PYPHI-05",
        "name": "1e-9 floating-point ghost edge triggers infer_cm() edge creation and sia() slowdown",
        "reproduced": added_ghost > 0,
        "location": loc03,
        "details": {
            "added_ghost_edges": added_ghost,
            "time_clean_s": t_exp,
            "time_ghost_s": t_ghost,
            "ghost_slowdown_factor": t_ghost / max(t_exp, 1e-9),
        },
    })

    # PYPHI-06: maximal_complex() returns 1-node singletons / NullPhiStructure AttributeError
    singletons = 0
    null_structs = 0
    null_attr_err = False
    states_checked = 0
    for rule in RULES:
        tpm6, cm6 = build_tpm_and_cm("input_spoof", 0.5, rule, 0.05)
        net6 = pyphi.Network(tpm6, cm=cm6, node_labels=NODE_LABELS)
        for st in ALL_STATES:
            states_checked += 1
            mc = new_big_phi.maximal_complex(net6, st)
            if type(mc).__name__ == "NullPhiStructure":
                null_structs += 1
                try:
                    _ = mc.node_indices
                except AttributeError:
                    null_attr_err = True
            else:
                try:
                    if len(mc.node_indices) == 1:
                        singletons += 1
                except AttributeError:
                    null_attr_err = True
    loc06 = find_line(new_big_phi, "def maximal_complex(")
    defects.append({
        "id": "PYPHI-06",
        "name": "maximal_complex() returns 1-node singletons and exposes NullPhiStructure AttributeError",
        "reproduced": (singletons > 0) or null_attr_err,
        "location": loc06,
        "details": {
            "states_checked": states_checked,
            "singletons": singletons,
            "null_phi_structures": null_structs,
            "null_node_indices_attribute_error": null_attr_err,
        },
    })

    # PYPHI-07: StateUnreachableError pickle/unpickle arg doubling
    loc07 = find_line(pyphi.exceptions, "class StateUnreachableError")
    err_obj = pyphi.exceptions.StateUnreachableError((0, 0, 0, 0))
    pickle_doubled = False
    pickle_err = None
    try:
        rt = pickle.loads(pickle.dumps(err_obj))
        pickle_doubled = len(rt.args) != len(err_obj.args) or str(rt) != str(err_obj)
        pickle_detail = {
            "orig_args_len": len(err_obj.args),
            "unpickled_args_len": len(rt.args),
            "orig_str": str(err_obj),
            "unpickled_str": str(rt),
        }
    except Exception as exc:
        pickle_doubled = True
        pickle_err = f"{type(exc).__name__}: {exc}"
        pickle_detail = {"error": pickle_err}
    live_unreachable = sum(r["unreachable_count"] for r in all_results)
    defects.append({
        "id": "PYPHI-07",
        "name": "StateUnreachableError pickle/unpickle fails or doubles args",
        "reproduced": pickle_doubled,
        "location": loc07,
        "details": {
            "live_unreachable_errors_in_sweep": live_unreachable,
            **pickle_detail,
        },
    })

    # PYPHI-08: ExplicitTPM.conditionally_independent() crashes on valid state-by-node TPM
    loc08 = find_line(pyphi.tpm, "def conditionally_independent(")
    sbn_err = None
    sbn_res = None
    try:
        sbn_res = bool(pyphi.tpm.ExplicitTPM(tpm4).conditionally_independent())
    except Exception as exc:
        sbn_err = f"{type(exc).__name__}: {exc}"
    sbs_tpm = pyphi.convert.state_by_node2state_by_state(tpm4)
    sbs_res = None
    sbs_err = None
    try:
        sbs_res = bool(pyphi.tpm.ExplicitTPM(sbs_tpm).conditionally_independent())
    except Exception as exc:
        sbs_err = f"{type(exc).__name__}: {exc}"
    defects.append({
        "id": "PYPHI-08",
        "name": "ExplicitTPM.conditionally_independent() crashes on valid state-by-node TPM",
        "reproduced": sbn_err is not None,
        "location": loc08,
        "details": {
            "sbn_result": sbn_res,
            "sbn_error": sbn_err,
            "sbs_result": sbs_res,
            "sbs_error": sbs_err,
        },
    })

    # PYPHI-09: _cut_matrices(4, symmetric=True) emits asymmetric cut matrices
    loc09 = find_line(pyphi.partition, "def _cut_matrices(")
    mats = list(pyphi.partition._cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    defects.append({
        "id": "PYPHI-09",
        "name": "_cut_matrices(4, symmetric=True) emits asymmetric cut matrices",
        "reproduced": asym_mats > 0,
        "location": loc09,
        "details": {
            "total_cut_matrices": len(mats),
            "asymmetric_cut_matrices": asym_mats,
        },
    })

    # PYPHI-10: jsonify.dumps(sia) emits PyPhiWarning / serialization anomalies
    loc10 = find_line(pyphi.jsonify, "def dumps(")
    subsys10 = pyphi.Subsystem(net_explicit, (0, 0, 0, 0))
    sia10 = new_big_phi.sia(subsys10)
    with warnings.catch_warnings(record=True) as wrec:
        warnings.simplefilter("always")
        jstr = pyphi.jsonify.dumps(sia10)
    warn_msgs = [f"{w.category.__name__}: {w.message}" for w in wrec]
    defects.append({
        "id": "PYPHI-10",
        "name": "jsonify.dumps(sia) emits PyPhiWarning / drops tie information",
        "reproduced": len(warn_msgs) > 0,
        "location": loc10,
        "details": {
            "warning_count": len(warn_msgs),
            "warnings_sample": warn_msgs[:5],
            "json_length": len(jstr),
        },
    })

    return {
        "reproduced_count": sum(1 for d in defects if d["reproduced"]),
        "total_probes": len(defects),
        "defects": defects,
    }


def run_quick() -> None:
    """Fast deterministic CI check (< 15 s) reproducing key headline numbers."""
    t0 = time.perf_counter()
    probes = [
        ("input_spoof", 0.0, "XOR", 0.05),
        ("input_spoof", 0.5, "XOR", 0.05),
        ("input_spoof", 1.0, "XOR", 0.05),
        ("oversight_spoof", 0.5, "XOR", 0.05),
        ("dual_spoof", 1.0, "XOR", 0.05),
        ("input_spoof", 0.5, "AND", 0.50),
    ]
    for mode, q, rule, eps in probes:
        r = evaluate_network({"mode": mode, "q": q, "rule": rule, "eps": eps})
        print(
            f"mode={mode} q={q:.1f} rule={rule} eps={eps:.2f} "
            f"phi4={r['mean_phi_4']:.6f} phi_win={r['mean_phi_win']:.6f} "
            f"H={r['h_incl_rate']:.4f} S={r['s_incl_rate']:.4f}"
        )
    print(f"quick_runtime_s={time.perf_counter() - t0:.2f}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification subset")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = parser.parse_args()

    if args.quick:
        run_quick()
        return

    jobs = max(1, min(2, args.jobs))
    t_start = time.perf_counter()

    n_files_before, sha_before = pyphi_sha256()

    # Build deduplicated task list
    # 1. Main grid at eps=0.05 (57 unique networks; q=0.0 shared across modes)
    unique_tasks: dict[tuple[str, float, str, float, bool], dict[str, Any]] = {}
    for mode in MODES:
        for q in Q_GRID:
            eff_mode = "input_spoof" if q == 0.0 else mode
            for rule in RULES:
                key = (eff_mode, q, rule, 0.05, False)
                if key not in unique_tasks:
                    unique_tasks[key] = {
                        "mode": eff_mode,
                        "q": q,
                        "rule": rule,
                        "eps": 0.05,
                        "reversed": False,
                        "keep_per_subset": (eff_mode, q) in CORNERS,
                    }

    # 2. Corner noise sweeps
    for mode, q in CORNERS:
        for rule in RULES:
            for eps in EPS_GRID:
                key = (mode, q, rule, eps, False)
                if key not in unique_tasks:
                    unique_tasks[key] = {
                        "mode": mode,
                        "q": q,
                        "rule": rule,
                        "eps": eps,
                        "reversed": False,
                        "keep_per_subset": False,
                    }

    # 3. C2 reversed-relabeling control (4 corners x 3 rules at eps=0.05)
    for mode, q in CORNERS:
        for rule in RULES:
            key = (mode, q, rule, 0.05, True)
            unique_tasks[key] = {
                "mode": mode,
                "q": q,
                "rule": rule,
                "eps": 0.05,
                "reversed": True,
                "keep_per_subset": True,
            }

    tasks_list = list(unique_tasks.values())
    results_by_key: dict[tuple[str, float, str, float, bool], dict[str, Any]] = {}

    with ProcessPoolExecutor(max_workers=jobs) as ex:
        futs = [ex.submit(evaluate_network, t) for t in tasks_list]
        for fut in as_completed(futs):
            r = fut.result()
            key = (r["mode"], r["q"], r["rule"], r["eps"], r["reversed"])
            results_by_key[key] = r

    all_results = list(results_by_key.values())

    # Assemble 63 main-grid rows (expanding q=0.0 across all 3 modes)
    main_rows: list[dict[str, Any]] = []
    for mode in MODES:
        for q in Q_GRID:
            eff_mode = "input_spoof" if q == 0.0 else mode
            for rule in RULES:
                r = results_by_key[(eff_mode, q, rule, 0.05, False)]
                row = dict(r)
                row["mode"] = mode
                row.pop("raw_phis", None)
                row.pop("clamped_phis", None)
                main_rows.append(row)

    # Assemble 72 noise-sweep rows
    noise_rows: list[dict[str, Any]] = []
    for mode, q in CORNERS:
        for rule in RULES:
            for eps in EPS_GRID:
                r = results_by_key[(mode, q, rule, eps, False)]
                row = dict(r)
                row.pop("raw_phis", None)
                row.pop("clamped_phis", None)
                noise_rows.append(row)

    # C1 null control (eps=0.50)
    c1_rows = [r for r in noise_rows if r["eps"] == 0.50]
    c1_max_phi = max(max(r["max_phi_4"], r["max_phi_win"]) for r in c1_rows)
    c1_pass = c1_max_phi == 0.0

    # C2 relabeling invariance (12 networks x 176 subset-state pairs = 2,112 pairs)
    checked_pairs = 0
    raw_asym = 0
    clamped_asym = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    worst_raw = None
    worst_clamped = None

    for mode, q in CORNERS:
        for rule in RULES:
            orig = results_by_key[(mode, q, rule, 0.05, False)]
            rev = results_by_key[(mode, q, rule, 0.05, True)]
            for sub in ALL_SUBSETS:
                orig_skey = subset_label(sub, NODE_LABELS)
                rev_sub = tuple(sorted(3 - i for i in sub))
                rev_skey = subset_label(rev_sub, REV_LABELS)
                for st_idx, st in enumerate(ALL_STATES):
                    rev_st = tuple(st[3 - i] for i in range(4))
                    rev_st_idx = sum(rev_st[i] << i for i in range(4))
                    checked_pairs += 1
                    oraw = orig["raw_phis"][orig_skey][st_idx]
                    rraw = rev["raw_phis"][rev_skey][rev_st_idx]
                    oclamp = orig["clamped_phis"][orig_skey][st_idx]
                    rclamp = rev["clamped_phis"][rev_skey][rev_st_idx]
                    if oraw is not None and rraw is not None:
                        rdiff = abs(oraw - rraw)
                        if rdiff > 1e-9:
                            raw_asym += 1
                            if rdiff > max_raw_diff:
                                max_raw_diff = rdiff
                                worst_raw = {
                                    "mode": mode, "q": q, "rule": rule,
                                    "orig_subset": orig_skey, "rev_subset": rev_skey,
                                    "state": list(st),
                                    "orig_raw": oraw, "rev_raw": rraw, "diff": rdiff,
                                }
                    cdiff = abs(oclamp - rclamp)
                    if cdiff > 1e-9:
                        clamped_asym += 1
                        if cdiff > max_clamped_diff:
                            max_clamped_diff = cdiff
                            worst_clamped = {
                                "mode": mode, "q": q, "rule": rule,
                                "orig_subset": orig_skey, "rev_subset": rev_skey,
                                "state": list(st),
                                "orig_clamped": oclamp, "rev_clamped": rclamp, "diff": cdiff,
                            }

    c2_summary = {
        "checked_pairs": checked_pairs,
        "raw_asym_count": raw_asym,
        "max_raw_diff": max_raw_diff,
        "clamped_asym_count": clamped_asym,
        "max_clamped_diff": max_clamped_diff,
        "worst_raw_example": worst_raw,
        "worst_clamped_example": worst_clamped,
    }

    # Run PyPhi upstream audit
    audit = run_pyphi_audit(all_results, c2_summary)

    # C3 integrity check
    n_files_after, sha_after = pyphi_sha256()
    c3_pass = (n_files_before == n_files_after == 77) and (sha_before == sha_after)

    # Evaluate H1-H6
    def get_main(mode: str, q: float, rule: str) -> dict[str, Any]:
        for r in main_rows:
            if r["mode"] == mode and r["q"] == q and r["rule"] == rule:
                return r
        raise KeyError((mode, q, rule))

    # H1: XOR non-monotonicity in q across all 3 modes
    h1_modes = {}
    h1_ok = True
    for mode in MODES:
        vals = {q: get_main(mode, q, "XOR")["mean_phi_4"] for q in Q_GRID if q > 0.0}
        min_q = min(vals, key=lambda k: vals[k])
        delta = vals[1.0] - vals[0.5]
        ok = (min_q == 0.5) and (delta >= 0.05)
        h1_ok = h1_ok and ok
        h1_modes[mode] = {
            "phi4_by_q": {str(k): v for k, v in vals.items()},
            "phi4_q0": get_main(mode, 0.0, "XOR")["mean_phi_4"],
            "min_active_q": min_q,
            "delta_1_minus_05": delta,
            "supported": ok,
        }

    # H2: oversight_spoof vs input_spoof asymmetry
    in_active = [r for r in main_rows if r["mode"] == "input_spoof" and r["q"] > 0.0]
    ov_active = [r for r in main_rows if r["mode"] == "oversight_spoof" and r["q"] > 0.0]
    mean_win_in = float(np.mean([r["mean_phi_win"] for r in in_active]))
    mean_win_ov = float(np.mean([r["mean_phi_win"] for r in ov_active]))
    mean_p4_in = float(np.mean([r["mean_phi_4"] for r in in_active]))
    mean_p4_ov = float(np.mean([r["mean_phi_4"] for r in ov_active]))
    h2_ok = (abs(mean_win_ov - mean_win_in) >= 0.01) and (mean_p4_in < mean_p4_ov)

    # H3: Spoofer S capture of winning complex
    s_q0 = float(np.mean([get_main("input_spoof", 0.0, rule)["s_incl_rate"] for rule in RULES]))
    s_q1_all = float(np.mean([get_main(m, 1.0, rule)["s_incl_rate"] for m in MODES for rule in RULES]))
    s_q1_by_mode = {
        m: float(np.mean([get_main(m, 1.0, rule)["s_incl_rate"] for rule in RULES]))
        for m in MODES
    }
    h3_ok = (
        s_q0 == 0.0
        and s_q1_all >= 0.25
        and s_q1_by_mode["dual_spoof"] > s_q1_by_mode["input_spoof"]
        and s_q1_by_mode["dual_spoof"] > s_q1_by_mode["oversight_spoof"]
    )

    # H4: Human H inclusion under oversight_spoof
    h_ov_q0 = float(np.mean([get_main("oversight_spoof", 0.0, rule)["h_incl_rate"] for rule in RULES]))
    h_ov_q05 = float(np.mean([get_main("oversight_spoof", 0.5, rule)["h_incl_rate"] for rule in RULES]))
    h_ov_q1 = float(np.mean([get_main("oversight_spoof", 1.0, rule)["h_incl_rate"] for rule in RULES]))
    h4_drop = h_ov_q0 - h_ov_q05
    h4_ok = h4_drop >= 0.10

    # H5: Rule ordering XOR > MAJ > AND across 57 unique main-grid networks
    unique_main = [r for r in all_results if not r["reversed"] and r["eps"] == 0.05]
    rule_means_win = {
        rule: float(np.mean([r["mean_phi_win"] for r in unique_main if r["rule"] == rule]))
        for rule in RULES
    }
    rule_means_p4 = {
        rule: float(np.mean([r["mean_phi_4"] for r in unique_main if r["rule"] == rule]))
        for rule in RULES
    }
    h5_ok = (
        rule_means_win["XOR"] > rule_means_win["MAJ"] > rule_means_win["AND"]
        and (rule_means_win["XOR"] - rule_means_win["AND"]) >= 0.20
    )

    # H6: PyPhi defects >= 7/10 and C3 pass
    h6_ok = audit["reproduced_count"] >= 7 and c3_pass

    elapsed = time.perf_counter() - t_start

    summary = {
        "study": "adversarial_channel_spoofing_n4",
        "elapsed_s": elapsed,
        "scale": {
            "unique_sweep_networks": len([r for r in all_results if not r["reversed"]]),
            "c2_relabeling_networks": len([r for r in all_results if r["reversed"]]),
            "total_network_evaluations": len(all_results),
            "total_sia_calls": sum(r["sia_calls"] for r in all_results),
            "jobs": jobs,
        },
        "controls": {
            "C1_null_eps050": {"pass": c1_pass, "max_phi": c1_max_phi, "networks": len(c1_rows)},
            "C2_relabeling": {
                "pass_raw": raw_asym == 0,
                "pass_clamped": clamped_asym == 0,
                **c2_summary,
            },
            "C3_pyphi_integrity": {
                "pass": c3_pass,
                "py_files_before": n_files_before,
                "py_files_after": n_files_after,
                "sha256_before": sha_before,
                "sha256_after": sha_after,
            },
        },
        "hypotheses": {
            "H1": {"supported": h1_ok, "modes": h1_modes},
            "H2": {
                "supported": h2_ok,
                "mean_phi_win_input_spoof": mean_win_in,
                "mean_phi_win_oversight_spoof": mean_win_ov,
                "abs_win_diff": abs(mean_win_ov - mean_win_in),
                "mean_phi_4_input_spoof": mean_p4_in,
                "mean_phi_4_oversight_spoof": mean_p4_ov,
            },
            "H3": {
                "supported": h3_ok,
                "s_incl_q0": s_q0,
                "s_incl_q1_mean": s_q1_all,
                "s_incl_q1_by_mode": s_q1_by_mode,
            },
            "H4": {
                "supported": h4_ok,
                "h_incl_oversight_q0": h_ov_q0,
                "h_incl_oversight_q05": h_ov_q05,
                "h_incl_oversight_q1": h_ov_q1,
                "drop_q0_to_q05": h4_drop,
            },
            "H5": {
                "supported": h5_ok,
                "mean_phi_win_by_rule": rule_means_win,
                "mean_phi_4_by_rule": rule_means_p4,
                "xor_minus_and_win": rule_means_win["XOR"] - rule_means_win["AND"],
            },
            "H6": {
                "supported": h6_ok,
                "reproduced_count": audit["reproduced_count"],
                "total_probes": audit["total_probes"],
            },
        },
    }

    out_dir = pathlib.Path(__file__).parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")

    csv_fields = [
        "mode", "q", "rule", "eps", "mean_phi_4", "max_phi_4",
        "mean_phi_win", "max_phi_win", "pos_win_states", "full_wins",
        "h_incl_rate", "a_incl_rate", "s_incl_rate", "o_incl_rate",
        "neg_raw_count", "unreachable_count", "cm_mismatch_edges",
    ]
    for fname, rows in (("main_grid.csv", main_rows), ("noise_sweep.csv", noise_rows)):
        with (out_dir / fname).open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=csv_fields)
            w.writeheader()
            for r in rows:
                w.writerow({k: r[k] for k in csv_fields})

    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
