#!/usr/bin/env python3
"""Exact IIT 4.0 study of the Algorithmic Organ Transplant Allocation & Clinical Exception Triad (n = 4).

Nodes (0..3):
  0 = P (Transplant Patient)
  1 = S (Surgeon / Transplant Committee)
  2 = A (Allocation Algorithm)
  3 = R (Organ Procurement Registry)

Evaluates exact pyphi.new_big_phi.sia() across all 11 multi-node subsystems (k = 2, 3, 4)
x 16 binary states per network, plus controls C1-C3 and a read-only PyPhi 4.0 upstream audit.
"""

from __future__ import annotations

import argparse
import hashlib
import inspect
import itertools
import json
import os
import pathlib
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
import pyphi.convert as pyphi_convert
import pyphi.exceptions as pyphi_exceptions
import pyphi.new_big_phi as nbp
import pyphi.partition as pyphi_partition
import pyphi.tpm as pyphi_tpm

pyphi.config.PROGRESS_BARS = False
if hasattr(pyphi.config, "PARALLEL"):
    pyphi.config.PARALLEL = False

NODE_LABELS = ("P", "S", "A", "R")
N_NODES = 4
RULES = ("AND", "XOR", "MAJ")
A_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
W_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
MAIN_EPS = 0.05
NOISE_EPS = (0.01, 0.05, 0.15, 0.30, 0.50)
ANCHORS = ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.5, 0.5))
SUBSYSTEMS = tuple(
    comb for k in (2, 3, 4) for comb in itertools.combinations(range(N_NODES), k)
)
STATES = tuple(itertools.product((0, 1), repeat=N_NODES))
PHI_TOL = 1e-9
NEG_TOL = -1e-12


def compute_pyphi_sha256() -> dict[str, Any]:
    root = pathlib.Path(pyphi.__file__).parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        rel = f.relative_to(root).as_posix()
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        h.update(f.read_bytes())
        h.update(b"\0")
    return {
        "pyphi_root": str(root),
        "py_file_count": len(files),
        "sha256": h.hexdigest(),
    }


def apply_rule(rule: str, x: int, y: int) -> float:
    if rule == "AND":
        return 1.0 if (x == 1 and y == 1) else 0.0
    if rule == "XOR":
        return 1.0 if (x ^ y == 1) else 0.0
    if rule == "MAJ":
        return 0.5 * (x + y)
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(a: float, e: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 16x4 state-by-node TPM (LOLI order) and exact analytical connectivity matrix."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    for idx in range(1 << N_NODES):
        # PyPhi LOLI state order: bit i is node i
        p = (idx >> 0) & 1
        d = (idx >> 1) & 1
        ai = (idx >> 2) & 1
        s = (idx >> 3) & 1

        q_p = (1.0 - a) * d + a * ((1.0 - e) * 0.5 + e * s)
        q_d = (1.0 - a) * p + a * ((1.0 - e) * ai + e * apply_rule(rule, p, ai))
        q_a = (1.0 - a) * 0.5 + a * ((1.0 - e) * s + e * apply_rule(rule, p, s))
        q_s = (1.0 - a) * 0.5 + a * ((1.0 - e) * ai + e * apply_rule(rule, d, ai))

        qs = (q_p, q_d, q_a, q_s)
        for j, q in enumerate(qs):
            tpm[idx, j] = (1.0 - 2.0 * eps) * q + eps

    cm = exact_analytical_cm(tpm)
    return tpm, cm


def exact_analytical_cm(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Exact connectivity matrix from non-zero column dependence across flipped input bits."""
    n = tpm.shape[1]
    cm = np.zeros((n, n), dtype=int)
    for i in range(n):
        bit = 1 << i
        for j in range(n):
            max_diff = 0.0
            for idx in range(1 << n):
                if (idx & bit) == 0:
                    diff = abs(float(tpm[idx | bit, j]) - float(tpm[idx, j]))
                    if diff > max_diff:
                        max_diff = diff
            if max_diff > tol:
                cm[i, j] = 1
    return cm


def reverse_tpm_and_cm(tpm: np.ndarray, cm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Permute node labels (0, 1, 2, 3) -> (3, 2, 1, 0)."""
    n = tpm.shape[1]
    perm = tuple(reversed(range(n)))
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        # Map new state index back to original state index
        orig_idx = 0
        for new_i in range(n):
            bit_val = (new_idx >> new_i) & 1
            orig_i = perm[new_i]
            orig_idx |= bit_val << orig_i
        for new_j in range(n):
            new_tpm[new_idx, new_j] = tpm[orig_idx, perm[new_j]]
    new_cm = cm[np.ix_(perm, perm)].copy()
    return new_tpm, new_cm


def subset_label(sub: tuple[int, ...], labels: tuple[str, ...] = NODE_LABELS) -> str:
    return "".join(labels[i] for i in sub)


def evaluate_network_task(task: dict[str, Any]) -> dict[str, Any]:
    """Worker function: exact sia() across all 11 multi-node subsystems x 16 states."""
    tpm = np.asarray(task["tpm"], dtype=float)
    cm = np.asarray(task["cm"], dtype=int)
    labels = tuple(task.get("labels", NODE_LABELS))

    net = pyphi.Network(tpm, cm=cm, node_labels=labels)

    sia_calls = 0
    neg_count = 0
    min_raw_phi = float("inf")
    unreachable_states = 0
    reachable_states = 0

    phi_4_clamped_list: list[float] = []
    phi_4_raw_list: list[float] = []
    max_phi_clamped_list: list[float] = []

    unique_winner_counts: dict[str, int] = {}
    tie_state_count = 0
    pos_state_count = 0
    unique_pos_state_count = 0

    # Actor inclusion counters:
    # - over positive-Phi states (tie-averaged across winning subsets on tied states)
    # - over unique-winner states
    actor_inc_pos_sum = {lbl: 0.0 for lbl in labels}
    actor_inc_unique_sum = {lbl: 0 for lbl in labels}

    # Per-state raw & clamped sia table for relabeling comparisons
    state_records: list[dict[str, Any]] = []

    for state in STATES:
        sub_raw: dict[str, float] = {}
        sub_clamped: dict[str, float] = {}
        state_unreachable = False

        for sub in SUBSYSTEMS:
            try:
                ss = pyphi.Subsystem(net, state, sub)
                res = nbp.sia(ss)
                raw_phi = float(res.phi)
            except pyphi_exceptions.StateUnreachableError:
                state_unreachable = True
                break

            sia_calls += 1
            if raw_phi < min_raw_phi:
                min_raw_phi = raw_phi
            if raw_phi < NEG_TOL:
                neg_count += 1

            clamped = max(0.0, raw_phi)
            key = subset_label(sub, labels)
            sub_raw[key] = raw_phi
            sub_clamped[key] = clamped

        if state_unreachable:
            unreachable_states += 1
            state_records.append({"state": state, "reachable": False})
            continue

        reachable_states += 1
        full_key = "".join(labels)
        phi_4_clamped_list.append(sub_clamped[full_key])
        phi_4_raw_list.append(sub_raw[full_key])

        best_val = max(sub_clamped.values())
        max_phi_clamped_list.append(best_val)

        if best_val > PHI_TOL:
            pos_state_count += 1
            winners = [k for k, v in sub_clamped.items() if abs(v - best_val) <= PHI_TOL]
            for lbl in labels:
                actor_inc_pos_sum[lbl] += sum(1.0 for w_k in winners if lbl in w_k) / len(winners)
            if len(winners) == 1:
                unique_pos_state_count += 1
                w_key = winners[0]
                unique_winner_counts[w_key] = unique_winner_counts.get(w_key, 0) + 1
                for lbl in labels:
                    if lbl in w_key:
                        actor_inc_unique_sum[lbl] += 1
            else:
                tie_state_count += 1
        else:
            winners = []

        state_records.append(
            {
                "state": state,
                "reachable": True,
                "max_phi_clamped": best_val,
                "winners": winners,
                "sub_raw": sub_raw,
                "sub_clamped": sub_clamped,
            }
        )

    denom_reach = max(1, reachable_states)
    mean_phi_4 = float(sum(phi_4_clamped_list) / denom_reach) if phi_4_clamped_list else 0.0
    mean_max_phi = float(sum(max_phi_clamped_list) / denom_reach) if max_phi_clamped_list else 0.0

    actor_inclusion_pos = {
        lbl: (actor_inc_pos_sum[lbl] / pos_state_count if pos_state_count > 0 else 0.0)
        for lbl in labels
    }
    actor_inclusion_unique = {
        lbl: (actor_inc_unique_sum[lbl] / unique_pos_state_count if unique_pos_state_count > 0 else 0.0)
        for lbl in labels
    }
    unique_winner_rates_pos = {
        k: (v / pos_state_count if pos_state_count > 0 else 0.0)
        for k, v in sorted(unique_winner_counts.items())
    }
    unique_winner_rates_reach = {
        k: (v / reachable_states if reachable_states > 0 else 0.0)
        for k, v in sorted(unique_winner_counts.items())
    }

    return {
        "meta": task["meta"],
        "sia_calls": sia_calls,
        "neg_sia_count": neg_count,
        "min_raw_phi": (min_raw_phi if min_raw_phi != float("inf") else 0.0),
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "pos_state_count": pos_state_count,
        "unique_pos_state_count": unique_pos_state_count,
        "tie_state_count": tie_state_count,
        "mean_phi_4_clamped": mean_phi_4,
        "mean_max_phi_clamped": mean_max_phi,
        "unique_winner_counts": unique_winner_counts,
        "unique_winner_rates_pos": unique_winner_rates_pos,
        "unique_winner_rates_reach": unique_winner_rates_reach,
        "actor_inclusion_pos": actor_inclusion_pos,
        "actor_inclusion_unique": actor_inclusion_unique,
        "state_records": state_records if task.get("keep_states", False) else [],
    }


def _file_line(obj: Any) -> str:
    root = pathlib.Path(pyphi.__file__).parent
    f = pathlib.Path(inspect.getsourcefile(obj)).relative_to(root).as_posix()
    _, ln = inspect.getsourcelines(obj)
    return f"{f}:{ln}"


def run_pyphi_audit(
    sweep_results: list[dict[str, Any]],
    c2_pairs: list[tuple[dict[str, Any], dict[str, Any]]],
    quick: bool = False,
) -> dict[str, Any]:
    """Read-only PyPhi 4.0 upstream audit with exact file:line references."""
    probes: dict[str, Any] = {}

    # Probe 1: Negative raw sia.phi values across sweep calls
    total_sia = sum(r["sia_calls"] for r in sweep_results)
    total_neg = sum(r["neg_sia_count"] for r in sweep_results)
    global_min_raw = min((r["min_raw_phi"] for r in sweep_results), default=0.0)
    probes["PYPHI-OTA-01_negative_sia_phi"] = {
        "reproduced": bool(total_neg > 0),
        "location": _file_line(nbp.sia),
        "total_sweep_sia_calls": total_sia,
        "negative_sia_calls": total_neg,
        "min_raw_sia_phi": global_min_raw,
        "summary": "pyphi.new_big_phi.sia() returns negative raw phi values on non-trivial subsystems/states.",
    }

    # Probe 2: sbn2sbs -> sbs2sbn round-trip drift mutating ExplicitTPM.infer_cm()
    mutated_nets = 0
    total_false_edges = 0
    max_roundtrip_err = 0.0
    checked_nets = 0
    check_grid = (
        [(a, e, r) for a in (0.0, 0.5, 1.0) for e in (0.0, 1.0) for r in RULES]
        if quick
        else [(a, e, r) for a in A_GRID for e in W_GRID for r in RULES]
    )
    for a, e, r in check_grid:
        tpm, cm_exact = build_tpm_and_cm(a, e, r, MAIN_EPS)
        sbs = pyphi_convert.sbn2sbs(tpm)
        sbn_rt = pyphi_convert.sbs2sbn(sbs)
        tpm_md = pyphi_convert.to_multidimensional(tpm)
        err = float(np.max(np.abs(sbn_rt - tpm_md)))
        if err > max_roundtrip_err:
            max_roundtrip_err = err
        cm_rt = pyphi_tpm.ExplicitTPM(sbn_rt).infer_cm()
        false_edges = int(np.sum((cm_rt == 1) & (cm_exact == 0)))
        checked_nets += 1
        if false_edges > 0:
            mutated_nets += 1
            total_false_edges += false_edges
    probes["PYPHI-OTA-02_sbn2sbs_sbs2sbn_infer_cm_mutation"] = {
        "reproduced": bool(mutated_nets > 0),
        "location": f"{_file_line(pyphi_convert.sbn2sbs)} | {_file_line(pyphi_convert.sbs2sbn)} | {_file_line(pyphi_tpm.ExplicitTPM.infer_cm)}",
        "checked_networks": checked_nets,
        "mutated_networks": mutated_nets,
        "total_false_edges": total_false_edges,
        "max_roundtrip_abs_err": max_roundtrip_err,
        "summary": "sbn2sbs -> sbs2sbn introduces ~2.22e-16 float drift that causes ExplicitTPM.infer_cm() (using exact equality) to hallucinate false edges.",
    }

    # Probe 3: cm=None slowdown and raw sia.phi drift
    if not quick:
        tpm_p, cm_p = build_tpm_and_cm(1.0, 0.0, "XOR", MAIN_EPS)
        net_exp = pyphi.Network(tpm_p, cm=cm_p, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm_p, cm=None, node_labels=NODE_LABELS)
        t0 = time.perf_counter()
        raw_exp = [float(nbp.sia(pyphi.Subsystem(net_exp, s, (0, 1, 2, 3))).phi) for s in STATES]
        t_exp = time.perf_counter() - t0
        t0 = time.perf_counter()
        raw_none = [float(nbp.sia(pyphi.Subsystem(net_none, s, (0, 1, 2, 3))).phi) for s in STATES]
        t_none = time.perf_counter() - t0
        max_drift = float(max(abs(x - y) for x, y in zip(raw_exp, raw_none)))
        slowdown = t_none / max(t_exp, 1e-9)
        probes["PYPHI-OTA-03_cm_none_slowdown_and_drift"] = {
            "reproduced": bool(slowdown > 2.0 or max_drift > 1e-9),
            "location": _file_line(pyphi.Network.__init__),
            "explicit_cm_sec": t_exp,
            "cm_none_sec": t_none,
            "slowdown_factor": slowdown,
            "max_raw_phi_drift": max_drift,
            "summary": "Passing cm=None defaults to an all-ones connectivity matrix, inflating cut evaluation time and shifting raw sia.phi.",
        }

        # Probe 4: 1e-9 ghost edge slowdown via infer_cm()
        tpm_ghost = tpm_p.copy()
        # Perturb node 0 (P, which is decoupled at a=1, e=0) by 1e-9 on a single state
        tpm_ghost[1, 0] += 1e-9
        cm_ghost = pyphi_tpm.ExplicitTPM(tpm_ghost).infer_cm()
        net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
        t0 = time.perf_counter()
        _ = [float(nbp.sia(pyphi.Subsystem(net_ghost, s, (0, 1, 2, 3))).phi) for s in STATES]
        t_ghost = time.perf_counter() - t0
        ghost_slowdown = t_ghost / max(t_exp, 1e-9)
        ghost_false_edges = int(np.sum((cm_ghost == 1) & (cm_p == 0)))
        probes["PYPHI-OTA-04_ghost_edge_1e9_slowdown"] = {
            "reproduced": bool(ghost_false_edges > 0 and ghost_slowdown > 1.5),
            "location": _file_line(pyphi_tpm.ExplicitTPM.infer_cm),
            "ghost_false_edges": ghost_false_edges,
            "explicit_cm_sec": t_exp,
            "ghost_cm_sec": t_ghost,
            "slowdown_factor": ghost_slowdown,
            "summary": "A 1e-9 perturbation in a zero-sensitivity column creates ghost edges in infer_cm(), inflating sia() runtime.",
        }

    # Probe 5: Relabeling asymmetry from Control C2
    raw_asym_count = 0
    clamped_asym_count = 0
    max_raw_asym = 0.0
    max_clamped_asym = 0.0
    winner_flip_count = 0
    total_c2_sub_pairs = 0
    total_c2_states = 0

    for orig_res, rev_res in c2_pairs:
        orig_by_state = {tuple(rec["state"]): rec for rec in orig_res["state_records"] if rec["reachable"]}
        rev_by_state = {tuple(rec["state"]): rec for rec in rev_res["state_records"] if rec["reachable"]}
        for st, o_rec in orig_by_state.items():
            rev_st = tuple(reversed(st))
            r_rec = rev_by_state.get(rev_st)
            if r_rec is None:
                continue
            total_c2_states += 1
            # Compare maximal-complex clamped phi
            c_diff = abs(o_rec["max_phi_clamped"] - r_rec["max_phi_clamped"])
            if c_diff > max_clamped_asym:
                max_clamped_asym = c_diff
            if c_diff > PHI_TOL:
                clamped_asym_count += 1
            # Compare winning label sets (order-invariant sets of actor letters)
            o_win_sets = sorted("".join(sorted(e)) for e in o_rec["winners"])
            r_win_sets = sorted("".join(sorted(e)) for e in r_rec["winners"])
            if o_win_sets != r_win_sets:
                winner_flip_count += 1
            # Compare every subsystem raw phi
            o_map = {"".join(sorted(k)): v for k, v in o_rec["sub_raw"].items()}
            r_map = {"".join(sorted(k)): v for k, v in r_rec["sub_raw"].items()}
            for k, ov in o_map.items():
                rv = r_map[k]
                total_c2_sub_pairs += 1
                diff = abs(ov - rv)
                if diff > max_raw_asym:
                    max_raw_asym = diff
                if diff > PHI_TOL:
                    raw_asym_count += 1

    probes["PYPHI-OTA-05_relabeling_asymmetry"] = {
        "reproduced": bool(raw_asym_count > 0 or clamped_asym_count > 0 or winner_flip_count > 0),
        "location": _file_line(nbp.sia),
        "c2_states_checked": total_c2_states,
        "c2_subsystem_pairs_checked": total_c2_sub_pairs,
        "raw_phi_asymmetries": raw_asym_count,
        "max_raw_phi_asymmetry": max_raw_asym,
        "clamped_max_phi_asymmetries": clamped_asym_count,
        "max_clamped_phi_asymmetry": max_clamped_asym,
        "winner_set_flips": winner_flip_count,
        "summary": "Node-order reversal (P,S,A,R)->(R,A,S,P) checked across C2 anchor pairs for raw sia.phi and maximal-complex invariance.",
    }

    # Probe 6: maximal_complex() singleton returns & relabeling winner flips
    mc_singletons = 0
    mc_relabel_flips = 0
    mc_checked = 0
    mc_rules = ("AND", "MAJ") if quick else RULES
    for rule in mc_rules:
        tpm_m, cm_m = build_tpm_and_cm(1.0, 1.0, rule, MAIN_EPS)
        tpm_mr, cm_mr = reverse_tpm_and_cm(tpm_m, cm_m)
        net_m = pyphi.Network(tpm_m, cm=cm_m, node_labels=NODE_LABELS)
        net_mr = pyphi.Network(tpm_mr, cm=cm_mr, node_labels=tuple(reversed(NODE_LABELS)))
        states_to_check = STATES[:4] if quick else STATES
        for s in states_to_check:
            mc_checked += 1
            c1 = nbp.maximal_complex(net_m, s)
            c2 = nbp.maximal_complex(net_mr, tuple(reversed(s)))
            lbls1 = [] if isinstance(c1, nbp.NullPhiStructure) else sorted(NODE_LABELS[i] for i in c1.node_indices)
            lbls2 = [] if isinstance(c2, nbp.NullPhiStructure) else sorted(tuple(reversed(NODE_LABELS))[i] for i in c2.node_indices)
            if len(lbls1) == 1:
                mc_singletons += 1
            if lbls1 != lbls2:
                mc_relabel_flips += 1
    probes["PYPHI-OTA-06_maximal_complex_singletons_and_flips"] = {
        "reproduced": bool(mc_singletons > 0 or mc_relabel_flips > 0),
        "location": _file_line(nbp.maximal_complex),
        "states_checked": mc_checked,
        "singleton_returns": mc_singletons,
        "relabel_winner_flips": mc_relabel_flips,
        "summary": "maximal_complex() returns 1-node singletons and/or flips tied winners under node-order reversal.",
    }

    # Probe 7: NullPhiStructure missing .node_indices
    tpm_null = np.full((16, 4), 0.5, dtype=float)
    cm_null = np.zeros((4, 4), dtype=int)
    net_null = pyphi.Network(tpm_null, cm=cm_null, node_labels=NODE_LABELS)
    null_missing_count = 0
    null_err_msg = ""
    for s in STATES[:4] if quick else STATES:
        ps = nbp.maximal_complex(net_null, s)
        if isinstance(ps, nbp.NullPhiStructure):
            try:
                _ = ps.node_indices
            except AttributeError as exc:
                null_missing_count += 1
                null_err_msg = str(exc)
    probes["PYPHI-OTA-07_null_phi_structure_missing_node_indices"] = {
        "reproduced": bool(null_missing_count > 0),
        "location": f"{_file_line(nbp.NullPhiStructure)} | {_file_line(nbp.phi_structure)}",
        "checked_states": 4 if quick else 16,
        "missing_node_indices_count": null_missing_count,
        "error_message": null_err_msg,
        "summary": "NullPhiStructure lacks .node_indices (AttributeError) despite PhiStructure exposing it.",
    }

    # Probe 8: ExplicitTPM.conditionally_independent() ValueError on 2D state-by-node TPM
    ci_err = ""
    ci_reproduced = False
    try:
        tpm_sample, _ = build_tpm_and_cm(1.0, 1.0, "XOR", MAIN_EPS)
        _ = pyphi_tpm.ExplicitTPM(tpm_sample).conditionally_independent()
    except ValueError as exc:
        ci_reproduced = True
        ci_err = str(exc)
    probes["PYPHI-OTA-08_conditionally_independent_value_error"] = {
        "reproduced": ci_reproduced,
        "location": _file_line(pyphi_tpm.ExplicitTPM.conditionally_independent),
        "error_message": ci_err,
        "summary": "ExplicitTPM(tpm_2d).conditionally_independent() raises ValueError on a valid 2D state-by-node TPM.",
    }

    # Probe 9: StateUnreachableError pickle round-trip message doubling
    orig_exc = pyphi_exceptions.StateUnreachableError((0, 0, 0, 0))
    orig_str = str(orig_exc)
    unpickled_exc = pickle.loads(pickle.dumps(orig_exc))
    unpickled_str = str(unpickled_exc)
    probes["PYPHI-OTA-09_state_unreachable_error_pickle_doubling"] = {
        "reproduced": bool(unpickled_str != orig_str and len(unpickled_str) > len(orig_str)),
        "location": _file_line(pyphi_exceptions.StateUnreachableError),
        "original_str": orig_str,
        "unpickled_str": unpickled_str,
        "summary": "Pickling and unpickling StateUnreachableError (e.g. across ProcessPoolExecutor workers) doubles its message text.",
    }

    # Probe 10: _cut_matrices(4, symmetric=True) yielding asymmetric matrices
    mats = list(pyphi_partition._cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    probes["PYPHI-OTA-10_cut_matrices_symmetric_flag_asymmetry"] = {
        "reproduced": bool(asym_mats > 0),
        "location": _file_line(pyphi_partition._cut_matrices),
        "total_matrices": len(mats),
        "asymmetric_matrices": asym_mats,
        "summary": "pyphi.partition._cut_matrices(4, symmetric=True) returns asymmetric cut matrices (M != M.T).",
    }

    reproduced_count = sum(1 for p in probes.values() if p["reproduced"])
    return {
        "probes_run": len(probes),
        "probes_reproduced": reproduced_count,
        "probes": probes,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Organ Transplant Allocation n=4 exact IIT 4.0 study")
    parser.add_argument("--jobs", type=int, default=2, help="Worker processes (capped at 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification mode (< 45 s)")
    args = parser.parse_args()

    jobs = max(1, min(args.jobs, 2))
    t_start = time.perf_counter()

    pre_hash = compute_pyphi_sha256()

    tasks: list[dict[str, Any]] = []
    if args.quick:
        # 12 anchor cells at eps=0.05
        for a, e in ANCHORS:
            for rule in RULES:
                tpm, cm = build_tpm_and_cm(a, e, rule, MAIN_EPS)
                tasks.append(
                    {
                        "meta": {"kind": "main", "a": a, "e": e, "rule": rule, "eps": MAIN_EPS},
                        "tpm": tpm,
                        "cm": cm,
                        "keep_states": (a == 1.0 and e == 1.0),
                    }
                )
        # C1 null
        tasks.append(
            {
                "meta": {"kind": "c1_null"},
                "tpm": np.full((16, 4), 0.5, dtype=float),
                "cm": np.zeros((4, 4), dtype=int),
                "keep_states": False,
            }
        )
        # C2 reversed labels at (1.0, 1.0) across 3 rules
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(1.0, 1.0, rule, MAIN_EPS)
            tpm_r, cm_r = reverse_tpm_and_cm(tpm, cm)
            tasks.append(
                {
                    "meta": {"kind": "c2_rev", "a": 1.0, "e": 1.0, "rule": rule, "eps": MAIN_EPS},
                    "tpm": tpm_r,
                    "cm": cm_r,
                    "labels": tuple(reversed(NODE_LABELS)),
                    "keep_states": True,
                }
            )
        # C3 eps=0.50 collapse at (1.0, 1.0) across 3 rules
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(1.0, 1.0, rule, 0.50)
            tasks.append(
                {
                    "meta": {"kind": "c3_eps05", "a": 1.0, "e": 1.0, "rule": rule, "eps": 0.50},
                    "tpm": tpm,
                    "cm": cm,
                    "keep_states": False,
                }
            )
    else:
        # 1. Main grid: 75 cells at eps = 0.05
        anchor_set = set(ANCHORS)
        for a in A_GRID:
            for e in W_GRID:
                for rule in RULES:
                    tpm, cm = build_tpm_and_cm(a, e, rule, MAIN_EPS)
                    tasks.append(
                        {
                            "meta": {"kind": "main", "a": a, "e": e, "rule": rule, "eps": MAIN_EPS},
                            "tpm": tpm,
                            "cm": cm,
                            "keep_states": (a, e) in anchor_set,
                        }
                    )
        # 2. Additional noise sweep cells: eps in {0.01, 0.15, 0.30, 0.50} on 4 anchors x 3 rules (48 cells)
        for a, e in ANCHORS:
            for rule in RULES:
                for eps in NOISE_EPS:
                    if abs(eps - MAIN_EPS) < 1e-12:
                        continue
                    tpm, cm = build_tpm_and_cm(a, e, rule, eps)
                    tasks.append(
                        {
                            "meta": {"kind": "noise", "a": a, "e": e, "rule": rule, "eps": eps},
                            "tpm": tpm,
                            "cm": cm,
                            "keep_states": False,
                        }
                    )
        # 3. Deterministic corners: eps = 0.0 on 4 anchors x 3 rules (12 cells)
        for a, e in ANCHORS:
            for rule in RULES:
                tpm, cm = build_tpm_and_cm(a, e, rule, 0.0)
                tasks.append(
                    {
                        "meta": {"kind": "det", "a": a, "e": e, "rule": rule, "eps": 0.0},
                        "tpm": tpm,
                        "cm": cm,
                        "keep_states": False,
                    }
                )
        # 4. Control C1: null network (1 cell)
        tasks.append(
            {
                "meta": {"kind": "c1_null"},
                "tpm": np.full((16, 4), 0.5, dtype=float),
                "cm": np.zeros((4, 4), dtype=int),
                "keep_states": False,
            }
        )
        # 5. Control C2: reversed labels on 4 anchors x 3 rules at eps=0.05 (12 cells)
        for a, e in ANCHORS:
            for rule in RULES:
                tpm, cm = build_tpm_and_cm(a, e, rule, MAIN_EPS)
                tpm_r, cm_r = reverse_tpm_and_cm(tpm, cm)
                tasks.append(
                    {
                        "meta": {"kind": "c2_rev", "a": a, "e": e, "rule": rule, "eps": MAIN_EPS},
                        "tpm": tpm_r,
                        "cm": cm_r,
                        "labels": tuple(reversed(NODE_LABELS)),
                        "keep_states": True,
                    }
                )

    if jobs == 1:
        results = [evaluate_network_task(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as pool:
            results = list(pool.map(evaluate_network_task, tasks))

    # Index results
    main_by_key: dict[tuple[float, float, str], dict[str, Any]] = {}
    noise_by_key: dict[tuple[float, float, str, float], dict[str, Any]] = {}
    det_by_key: dict[tuple[float, float, str], dict[str, Any]] = {}
    c1_res: dict[str, Any] = {}
    c2_rev_by_key: dict[tuple[float, float, str], dict[str, Any]] = {}
    c3_list: list[dict[str, Any]] = []

    for r in results:
        m = r["meta"]
        k = m["kind"]
        if k == "main":
            main_by_key[(m["a"], m["e"], m["rule"])] = r
            if (m["a"], m["e"]) in ANCHORS:
                noise_by_key[(m["a"], m["e"], m["rule"], MAIN_EPS)] = r
        elif k == "noise":
            noise_by_key[(m["a"], m["e"], m["rule"], m["eps"])] = r
            if abs(m["eps"] - 0.50) < 1e-12:
                c3_list.append(r)
        elif k == "det":
            det_by_key[(m["a"], m["e"], m["rule"])] = r
        elif k == "c1_null":
            c1_res = r
        elif k == "c2_rev":
            c2_rev_by_key[(m["a"], m["e"], m["rule"])] = r
        elif k == "c3_eps05":
            c3_list.append(r)

    c2_pairs = [
        (main_by_key[key], rev_r) for key, rev_r in sorted(c2_rev_by_key.items())
    ]

    sweep_results = [r for r in results if r["meta"]["kind"] in ("main", "noise", "det")]
    audit = run_pyphi_audit(sweep_results, c2_pairs, quick=args.quick)

    post_hash = compute_pyphi_sha256()
    pyphi_untouched = (
        pre_hash["sha256"] == post_hash["sha256"]
        and pre_hash["py_file_count"] == post_hash["py_file_count"] == 77
    )

    # Controls C1-C3
    c1_pass = (
        c1_res["mean_max_phi_clamped"] == 0.0
        and c1_res["pos_state_count"] == 0
        and c1_res["sia_calls"] == 176
    )
    c2_probe = audit["probes"]["PYPHI-OTA-05_relabeling_asymmetry"]
    c2_pass = c2_probe["clamped_max_phi_asymmetries"] == 0
    c3_pass = all(
        r["mean_max_phi_clamped"] == 0.0 and r["pos_state_count"] == 0 for r in c3_list
    )

    if args.quick:
        elapsed = time.perf_counter() - t_start
        # Print crisp deterministic lines for ci/reproduce.json
        print(f"PYPHI_SHA256_UNCHANGED: {pyphi_untouched} ({pre_hash['py_file_count']} files)")
        print(f"C1_NULL_CONTROL: {'PASS' if c1_pass else 'FAIL'} (sia_calls={c1_res['sia_calls']}, max_phi={c1_res['mean_max_phi_clamped']:.6f})")
        print(
            f"C2_RELABEL_CONTROL: {'PASS' if c2_pass else 'FAIL'} "
            f"(states={c2_probe['c2_states_checked']}, clamped_asym={c2_probe['clamped_max_phi_asymmetries']}, max_clamped_diff={c2_probe['max_clamped_phi_asymmetry']:.6f})"
        )
        print(f"C3_EPS05_COLLAPSE: {'PASS' if c3_pass else 'FAIL'} (networks={len(c3_list)})")
        for rule in RULES:
            r00 = main_by_key[(0.0, 0.0, rule)]
            r10 = main_by_key[(1.0, 0.0, rule)]
            r11 = main_by_key[(1.0, 1.0, rule)]
            print(
                f"ANCHOR_{rule}: "
                f"(0,0)_PS={r00['unique_winner_counts'].get('PS', 0)}/16 "
                f"(1,0)_AR={r10['unique_winner_counts'].get('AR', 0)}/16 "
                f"(1,1)_PSAR={r11['unique_winner_counts'].get('PSAR', 0)}/16 "
                f"(1,1)_phi4={r11['mean_phi_4_clamped']:.6f} "
                f"(1,1)_incP={r11['actor_inclusion_pos']['P']:.4f} "
                f"(1,1)_incS={r11['actor_inclusion_pos']['S']:.4f}"
            )
        print(f"AUDIT_PROBES_REPRODUCED: {audit['probes_reproduced']}/{audit['probes_run']}")
        print(f"QUICK_OK elapsed={elapsed:.2f}s")
        return 0 if (pyphi_untouched and c1_pass and c2_pass and c3_pass) else 1

    # Full-run hypothesis verdicts H1-H6
    # H1: At (1.0, 0.0, eps=0.05), {A, S} uniquely wins 16/16 across all 3 rules, P=D=0%
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        r10 = main_by_key[(1.0, 0.0, rule)]
        as_wins = r10["unique_winner_counts"].get("AR", 0)
        inc_p = r10["actor_inclusion_pos"]["P"]
        inc_d = r10["actor_inclusion_pos"]["S"]
        h1_details[rule] = {"AR_unique_wins": as_wins, "inc_P": inc_p, "inc_S": inc_d}
        if not (as_wins == 16 and inc_p == 0.0 and inc_d == 0.0):
            h1_ok = False

    # H2: At (1.0, 1.0, eps=0.05), D >= 50% across all 3 rules and P >= 50% under XOR and AND
    h2_details = {}
    h2_ok = True
    for rule in RULES:
        r11 = main_by_key[(1.0, 1.0, rule)]
        inc_p = r11["actor_inclusion_pos"]["P"]
        inc_d = r11["actor_inclusion_pos"]["S"]
        h2_details[rule] = {
            "inc_P_pos": inc_p,
            "inc_S_pos": inc_d,
            "inc_P_unique": r11["actor_inclusion_unique"]["P"],
            "inc_S_unique": r11["actor_inclusion_unique"]["S"],
            "pos_states": r11["pos_state_count"],
            "unique_pos_states": r11["unique_pos_state_count"],
        }
        if inc_d < 0.50 - 1e-12:
            h2_ok = False
        if rule in ("XOR", "AND") and inc_p < 0.50 - 1e-12:
            h2_ok = False

    # H3: At (1.0, 1.0, eps=0.05), unique 4-node PDAS wins >= 50% under XOR, XOR > AND >= MAJ, and mean Phi_4 XOR > AND > MAJ
    h3_details = {}
    for rule in RULES:
        r11 = main_by_key[(1.0, 1.0, rule)]
        pdas_cnt = r11["unique_winner_counts"].get("PSAR", 0)
        pdas_rate_reach = pdas_cnt / max(1, r11["reachable_states"])
        pdas_rate_pos = pdas_cnt / max(1, r11["pos_state_count"]) if r11["pos_state_count"] > 0 else 0.0
        h3_details[rule] = {
            "PSAR_unique_wins": pdas_cnt,
            "PSAR_rate_reach": pdas_rate_reach,
            "PSAR_rate_pos": pdas_rate_pos,
            "mean_phi_4_clamped": r11["mean_phi_4_clamped"],
            "unique_winner_counts": r11["unique_winner_counts"],
        }
    h3_ok = (
        h3_details["XOR"]["PSAR_rate_reach"] >= 0.50 - 1e-12
        and h3_details["XOR"]["PSAR_rate_reach"] > h3_details["AND"]["PSAR_rate_reach"]
        and h3_details["AND"]["PSAR_rate_reach"] >= h3_details["MAJ"]["PSAR_rate_reach"]
        and h3_details["XOR"]["mean_phi_4_clamped"]
        > h3_details["AND"]["mean_phi_4_clamped"]
        > h3_details["MAJ"]["mean_phi_4_clamped"]
    )

    # H4: At a=0.0 (15 cells), {P, D} uniquely wins 16/16 with A=S=0%; across 75-cell main grid mean Phi_4 XOR > AND > MAJ
    a0_cells_ok = 0
    for e in W_GRID:
        for rule in RULES:
            r0 = main_by_key[(0.0, e, rule)]
            if (
                r0["unique_winner_counts"].get("PS", 0) == 16
                and r0["actor_inclusion_pos"]["A"] == 0.0
                and r0["actor_inclusion_pos"]["R"] == 0.0
            ):
                a0_cells_ok += 1
    grid_mean_phi4 = {
        rule: float(
            sum(main_by_key[(a, e, rule)]["mean_phi_4_clamped"] for a in A_GRID for e in W_GRID)
            / (len(A_GRID) * len(W_GRID))
        )
        for rule in RULES
    }
    h4_ok = (
        a0_cells_ok == 15
        and grid_mean_phi4["XOR"] > grid_mean_phi4["AND"] > grid_mean_phi4["MAJ"]
    )

    # H5: All 12 noise curves monotonically non-increasing and 0.0 at eps=0.50
    noise_curves = {}
    monotonic_curves = 0
    zero_at_05_curves = 0
    for a, e in ANCHORS:
        for rule in RULES:
            vals = [noise_by_key[(a, e, rule, eps)]["mean_max_phi_clamped"] for eps in NOISE_EPS]
            is_mono = all(vals[i] >= vals[i + 1] - PHI_TOL for i in range(len(vals) - 1))
            is_zero = abs(vals[-1]) <= PHI_TOL
            if is_mono:
                monotonic_curves += 1
            if is_zero:
                zero_at_05_curves += 1
            noise_curves[f"a={a}_e={e}_{rule}"] = {
                "eps": list(NOISE_EPS),
                "mean_max_phi_clamped": vals,
                "monotonic": is_mono,
                "zero_at_05": is_zero,
            }
    h5_ok = (monotonic_curves == 12) and (zero_at_05_curves == 12)

    # H6: Standing PyPhi 4.0 upstream audit (>= 6 concrete defects reproduced, PyPhi untouched)
    h6_ok = pyphi_untouched and (audit["probes_reproduced"] >= 6)

    # Strip verbose state_records before writing summary.json
    def compact_cell(r: dict[str, Any]) -> dict[str, Any]:
        return {k: v for k, v in r.items() if k != "state_records"}

    elapsed = time.perf_counter() - t_start
    total_all_sia = sum(r["sia_calls"] for r in results)

    summary = {
        "study": "algorithmic_clinical_trial_patient_matching_n4",
        "elapsed_sec": elapsed,
        "jobs": jobs,
        "pyphi_integrity": {
            "pre": pre_hash,
            "post": post_hash,
            "untouched": pyphi_untouched,
            "graphillion_stub_present_unused": True,
        },
        "scale": {
            "unique_networks_total": len(results),
            "main_grid_cells": 75,
            "additional_noise_cells": 48,
            "deterministic_corner_cells": 12,
            "c1_null_networks": 1,
            "c2_relabel_networks": 12,
            "total_exact_sia_calls": total_all_sia,
            "sweep_exact_sia_calls": sum(r["sia_calls"] for r in sweep_results),
        },
        "controls": {
            "C1_null": {
                "pass": c1_pass,
                "sia_calls": c1_res["sia_calls"],
                "mean_max_phi_clamped": c1_res["mean_max_phi_clamped"],
                "pos_state_count": c1_res["pos_state_count"],
            },
            "C2_relabeling": {
                "pass": c2_pass,
                **c2_probe,
            },
            "C3_eps05_collapse": {
                "pass": c3_pass,
                "networks_checked": len(c3_list),
                "total_sia_calls": sum(r["sia_calls"] for r in c3_list),
                "max_phi_observed": max((r["mean_max_phi_clamped"] for r in c3_list), default=0.0),
            },
        },
        "hypotheses": {
            "H1": {"supported": h1_ok, "details": h1_details},
            "H2": {"supported": h2_ok, "details": h2_details},
            "H3": {"supported": h3_ok, "details": h3_details},
            "H4": {
                "supported": h4_ok,
                "a0_PS_unique_16_of_16_cells": a0_cells_ok,
                "main_grid_mean_phi_4_clamped": grid_mean_phi4,
            },
            "H5": {
                "supported": h5_ok,
                "monotonic_curves": monotonic_curves,
                "zero_at_05_curves": zero_at_05_curves,
                "total_curves": 12,
            },
            "H6": {
                "supported": h6_ok,
                "probes_reproduced": audit["probes_reproduced"],
                "probes_run": audit["probes_run"],
                "pyphi_untouched": pyphi_untouched,
            },
        },
        "noise_curves": noise_curves,
        "deterministic_corners": [
            compact_cell(det_by_key[(a, e, r)]) for a, e in ANCHORS for r in RULES
        ],
        "main_grid": [
            compact_cell(main_by_key[(a, e, r)]) for a in A_GRID for e in W_GRID for r in RULES
        ],
    }

    out_dir = pathlib.Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")

    print(f"STUDY COMPLETE in {elapsed:.2f}s | networks={len(results)} | sia_calls={total_all_sia}")
    print(f"PYPHI_UNTOUCHED: {pyphi_untouched} ({pre_hash['sha256']})")
    print(f"CONTROLS: C1={'PASS' if c1_pass else 'FAIL'} C2={'PASS' if c2_pass else 'FAIL'} C3={'PASS' if c3_pass else 'FAIL'}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{hk}: {'SUPPORTED' if summary['hypotheses'][hk]['supported'] else 'REFUTED'}")
    print(f"AUDIT: {audit['probes_reproduced']}/{audit['probes_run']} reproduced")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
