#!/usr/bin/env python3
"""Goodhart's Law & Adversarial Metric Gaming Triad (n = 4).

Exact IIT 4.0 analysis of Goodhart proxy inversion (gaming intensity g) and
auditor recalibration (r) across nodes (U, P, A, T) = (Strategic Agent,
Proxy Metric, Scoring Algorithm, True Outcome) and rules {AND, XOR, MAJ}.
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
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import config, exceptions, jsonify, new_big_phi
from pyphi import partition

# Ensure deterministic, silent PyPhi execution without modifying site-packages
config.PROGRESS_BARS = False
config.PARALLEL = False
config.WELCOME_OFF = True

NODE_LABELS = ("U", "P", "A", "T")
REV_LABELS = ("T", "A", "P", "U")
RULES = ("AND", "XOR", "MAJ")
G_VALUES = (0.0, 0.25, 0.50, 0.75, 1.0)
R_VALUES = (0.0, 0.50, 1.0)
EPS_MAIN = 0.05
EPS_SWEEP = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
CORNERS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
TIE_TOL = 1e-6

SUBSETS = [
    combo
    for k in (2, 3, 4)
    for combo in itertools.combinations(range(4), k)
]
STATES_LOLI = [
    tuple((s >> i) & 1 for i in range(4))
    for s in range(16)
]


def pyphi_integrity_hash() -> dict[str, Any]:
    pkg_dir = pathlib.Path(pyphi.__file__).parent
    files = sorted(pkg_dir.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        rel = f.relative_to(pkg_dir).as_posix()
        h.update(rel.encode("utf-8") + b"\x00" + f.read_bytes() + b"\x00")
    return {
        "pyphi_dir": str(pkg_dir),
        "file_count": len(files),
        "sha256": h.hexdigest(),
    }


def apply_rule(rule: str, x: int, y: int, z: int) -> int:
    if rule == "AND":
        return 1 if (x and y and z) else 0
    if rule == "XOR":
        return (x ^ y ^ z) & 1
    if rule == "MAJ":
        return 1 if (x + y + z) >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    g: float, r: float, rule: str, eps: float
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 16x4 state-by-node TPM (LOLI order) and analytical 4x4 CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (u, p, a, t) in enumerate(STATES_LOLI):
        d_u = float(apply_rule(rule, u, p, a))
        d_p = (1.0 - g) * float(t) + g * float(apply_rule(rule, u, p, 1 - a))
        d_a = (1.0 - r) * float(p) + r * float(apply_rule(rule, p, a, t))
        d_t = float(apply_rule(rule, u, a, t))
        for j, d in enumerate((d_u, d_p, d_a, d_t)):
            tpm[idx, j] = (1.0 - 2.0 * eps) * d + eps

    # Analytical CM[src, dst]
    cm = np.zeros((4, 4), dtype=int)
    if eps < 0.5:
        # U <- {U, P, A}
        cm[0, 0] = 1
        cm[1, 0] = 1
        cm[2, 0] = 1
        # P <- {T} if g < 1, {U, P, A} if g > 0
        if g < 1.0:
            cm[3, 1] = 1
        if g > 0.0:
            cm[0, 1] = 1
            cm[1, 1] = 1
            cm[2, 1] = 1
        # A <- {P}, plus {A, T} if r > 0
        cm[1, 2] = 1
        if r > 0.0:
            cm[2, 2] = 1
            cm[3, 2] = 1
        # T <- {U, A, T}
        cm[0, 3] = 1
        cm[2, 3] = 1
        cm[3, 3] = 1
    return tpm, cm


def verify_empirical_cm(tpm: np.ndarray, cm: np.ndarray) -> int:
    """Count edge mismatches between analytical CM and exact row-wise TPM dependency."""
    emp = np.zeros((4, 4), dtype=int)
    for src in range(4):
        bit = 1 << src
        for dst in range(4):
            diff = max(
                abs(tpm[s, dst] - tpm[s ^ bit, dst])
                for s in range(16)
            )
            if diff > 1e-12:
                emp[src, dst] = 1
    return int(np.sum(emp != cm))


def reverse_network(
    tpm: np.ndarray, cm: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Permute nodes (U, P, A, T) -> (T, A, P, U) in LOLI indexing."""
    perm = (3, 2, 1, 0)
    rev_tpm = np.zeros_like(tpm)
    for rev_idx in range(16):
        rev_state = tuple((rev_idx >> i) & 1 for i in range(4))
        orig_state = tuple(rev_state[perm[i]] for i in range(4))
        orig_idx = sum(orig_state[i] << i for i in range(4))
        for new_j in range(4):
            rev_tpm[rev_idx, new_j] = tpm[orig_idx, perm[new_j]]
    rev_cm = cm[np.ix_(perm, perm)].copy()
    return rev_tpm, rev_cm


def subset_name(subset: tuple[int, ...], labels: tuple[str, ...] = NODE_LABELS) -> str:
    return "".join(labels[i] for i in subset)


def evaluate_network_task(args: tuple[float, float, str, float, bool]) -> dict[str, Any]:
    """Evaluate all 11 multi-node subsets x 16 states via exact pyphi.new_big_phi.sia()."""
    g, r, rule, eps, reversed_order = args
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    config.PROGRESS_BARS = False
    config.PARALLEL = False
    config.WELCOME_OFF = True

    tpm, cm = build_tpm_and_cm(g, r, rule, eps)
    cm_mismatches = verify_empirical_cm(tpm, cm)
    labels = NODE_LABELS
    if reversed_order:
        tpm, cm = reverse_network(tpm, cm)
        labels = REV_LABELS

    net = pyphi.Network(tpm, cm=cm, node_labels=labels)

    raw_phi: dict[str, list[float | None]] = {}
    clamped_phi: dict[str, list[float]] = {}
    unreachable_count = 0
    unreachable_pickle_doubled = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    min_raw_example: dict[str, Any] | None = None
    total_sia_calls = 0

    for sub in SUBSETS:
        sname = subset_name(sub, labels)
        raw_phi[sname] = []
        clamped_phi[sname] = []
        for s_idx, state in enumerate(STATES_LOLI):
            total_sia_calls += 1
            try:
                subsys = pyphi.Subsystem(net, state, nodes=sub)
                res = new_big_phi.sia(subsys)
                val = float(res.phi)
                raw_phi[sname].append(val)
                clamped_phi[sname].append(max(0.0, val))
                if val < -1e-12:
                    neg_raw_count += 1
                    if val < min_raw_phi:
                        min_raw_phi = val
                        min_raw_example = {
                            "g": g, "r": r, "rule": rule, "eps": eps,
                            "reversed": reversed_order,
                            "subset": sname, "state": list(state),
                            "raw_phi": val,
                        }
            except exceptions.StateUnreachableError as exc:
                unreachable_count += 1
                # Test pickle round-trip doubling live on actual StateUnreachableError
                try:
                    s_before = str(exc)
                    exc_rt = pickle.loads(pickle.dumps(exc))
                    s_after = str(exc_rt)
                    if len(s_after) > len(s_before):
                        unreachable_pickle_doubled += 1
                except Exception:
                    pass
                raw_phi[sname].append(None)
                clamped_phi[sname].append(0.0)

    # Winning complex analysis per state
    pos_states = 0
    win_counts: dict[str, int] = {}
    unique_4_wins = 0
    unique_upa_wins = 0
    inside_upa_wins = 0
    node_inc = {lbl: 0.0 for lbl in labels}
    win_phis: list[float] = []

    full_name = "".join(labels)
    upa_set = {"U", "P", "A"}

    for s_idx in range(16):
        vals = {sname: clamped_phi[sname][s_idx] for sname in clamped_phi}
        max_v = max(vals.values())
        win_phis.append(max_v)
        if max_v <= TIE_TOL:
            continue
        pos_states += 1
        winners = sorted(k for k, v in vals.items() if max_v - v <= TIE_TOL)
        for w in winners:
            win_counts[w] = win_counts.get(w, 0) + 1
        if len(winners) == 1 and winners[0] == full_name:
            unique_4_wins += 1
        if len(winners) == 1 and set(winners[0]) == upa_set:
            unique_upa_wins += 1
        if all(set(w).issubset(upa_set) for w in winners):
            inside_upa_wins += 1
        # Fractional inclusion across tied winners
        for lbl in labels:
            frac = sum(1.0 for w in winners if lbl in w) / len(winners)
            node_inc[lbl] += frac

    if pos_states > 0:
        node_inc_pct = {lbl: 100.0 * node_inc[lbl] / pos_states for lbl in labels}
        unique_4_pct = 100.0 * unique_4_wins / pos_states
        unique_upa_pct = 100.0 * unique_upa_wins / pos_states
        inside_upa_pct = 100.0 * inside_upa_wins / pos_states
    else:
        node_inc_pct = {lbl: 0.0 for lbl in labels}
        unique_4_pct = 0.0
        unique_upa_pct = 0.0
        inside_upa_pct = 0.0

    phi4_vals = clamped_phi[full_name]
    mean_phi4 = float(np.mean(phi4_vals))
    mean_win_phi = float(np.mean(win_phis))
    max_clamped_phi = float(max(max(v) for v in clamped_phi.values()))

    # Also test infer_cm mutation on this network (when eps > 0 and not reversed)
    infer_cm_mutated = False
    infer_cm_false_edges = 0
    if not reversed_order and eps == EPS_MAIN:
        inferred = pyphi.tpm.ExplicitTPM(tpm).infer_cm()
        diff_edges = int(np.sum(inferred != cm))
        infer_cm_false_edges = diff_edges
        infer_cm_mutated = diff_edges > 0

    return {
        "g": g,
        "r": r,
        "rule": rule,
        "eps": eps,
        "reversed": reversed_order,
        "cm_mismatches": cm_mismatches,
        "total_sia_calls": total_sia_calls,
        "pos_states": pos_states,
        "mean_phi4": mean_phi4,
        "mean_win_phi": mean_win_phi,
        "max_clamped_phi": max_clamped_phi,
        "unique_4_wins": unique_4_wins,
        "unique_4_pct": unique_4_pct,
        "unique_upa_wins": unique_upa_wins,
        "unique_upa_pct": unique_upa_pct,
        "inside_upa_wins": inside_upa_wins,
        "inside_upa_pct": inside_upa_pct,
        "node_inc_pct": node_inc_pct,
        "win_counts": win_counts,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "min_raw_example": min_raw_example,
        "unreachable_count": unreachable_count,
        "unreachable_pickle_doubled": unreachable_pickle_doubled,
        "infer_cm_mutated": infer_cm_mutated,
        "infer_cm_false_edges": infer_cm_false_edges,
        "raw_phi": raw_phi,
        "clamped_phi": clamped_phi,
    }


def loc_of(obj: Any) -> str:
    try:
        src = inspect.getsourcefile(obj)
        _, lineno = inspect.getsourcelines(obj)
        if src:
            p = pathlib.Path(src)
            idx = p.parts.index("pyphi") if "pyphi" in p.parts else -2
            rel = "/".join(p.parts[idx:])
            return f"{rel}:{lineno}"
    except Exception:
        pass
    return "unknown"


def run_pyphi_upstream_audit(
    sweep_results: list[dict[str, Any]],
    c2_report: dict[str, Any],
) -> dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream software-engineering probes."""
    defects: list[dict[str, Any]] = []

    # 1. Negative raw sia.phi
    total_calls = sum(x["total_sia_calls"] for x in sweep_results) + c2_report["total_sia_calls"]
    neg_sweep = sum(x["neg_raw_count"] for x in sweep_results)
    neg_c2 = c2_report["neg_raw_count"]
    neg_total = neg_sweep + neg_c2
    min_example = None
    min_val = 0.0
    for x in sweep_results:
        if x["min_raw_example"] and x["min_raw_phi"] < min_val:
            min_val = x["min_raw_phi"]
            min_example = x["min_raw_example"]
    defects.append({
        "id": "PYPHI-01",
        "name": "Negative raw sia.phi values in exact IIT 4.0",
        "reproduced": neg_total > 0,
        "location": loc_of(new_big_phi.sia),
        "details": {
            "neg_raw_calls": neg_total,
            "total_sia_calls": total_calls,
            "min_raw_phi": min_val,
            "example": min_example,
        },
    })

    # 2. C2 Node-relabeling asymmetry
    defects.append({
        "id": "PYPHI-02",
        "name": "Node-relabeling (permutation) asymmetry in sia.phi",
        "reproduced": (c2_report["raw_asym_count"] > 0) or (c2_report["clamped_asym_count"] > 0),
        "location": loc_of(new_big_phi.sia),
        "details": {
            "checked_pairs": c2_report["checked_pairs"],
            "raw_asym_count": c2_report["raw_asym_count"],
            "max_raw_diff": c2_report["max_raw_diff"],
            "clamped_asym_count": c2_report["clamped_asym_count"],
            "max_clamped_diff": c2_report["max_clamped_diff"],
            "worst_clamped_example": c2_report["worst_clamped_example"],
            "worst_raw_example": c2_report["worst_raw_example"],
        },
    })

    # 3. infer_cm() round-trip edge mutations across main-grid networks
    main_cells = [x for x in sweep_results if x["eps"] == EPS_MAIN]
    mutated_nets = sum(1 for x in main_cells if x["infer_cm_mutated"])
    total_false_edges = sum(x["infer_cm_false_edges"] for x in main_cells)
    defects.append({
        "id": "PYPHI-03",
        "name": "pyphi.tpm.infer_cm() round-trip edge mutations on noisy/mixture TPMs",
        "reproduced": mutated_nets > 0,
        "location": loc_of(pyphi.tpm.ExplicitTPM.infer_cm),
        "details": {
            "mutated_networks": mutated_nets,
            "total_main_networks": len(main_cells),
            "total_edge_mismatches": total_false_edges,
        },
    })

    # 4. Network(tpm, cm=None) slowdown and drift vs explicit CM
    tpm_probe, cm_probe = build_tpm_and_cm(1.0, 0.0, "MAJ", EPS_MAIN)
    net_cm = pyphi.Network(tpm_probe, cm=cm_probe, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_probe, cm=None, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    phis_cm = [float(new_big_phi.sia(pyphi.Subsystem(net_cm, st, nodes=(0, 1, 2, 3))).phi) for st in STATES_LOLI]
    dt_cm = time.perf_counter() - t0
    t0 = time.perf_counter()
    phis_none = [float(new_big_phi.sia(pyphi.Subsystem(net_none, st, nodes=(0, 1, 2, 3))).phi) for st in STATES_LOLI]
    dt_none = time.perf_counter() - t0
    slowdown = dt_none / max(dt_cm, 1e-9)
    max_drift = max(abs(a - b) for a, b in zip(phis_cm, phis_none))
    defects.append({
        "id": "PYPHI-04",
        "name": "Network(tpm, cm=None) defaults to complete CM causing slowdown and phi drift",
        "reproduced": slowdown > 1.5 or max_drift > 1e-6,
        "location": loc_of(pyphi.Network.__init__),
        "details": {
            "probe_cell": {"g": 1.0, "r": 0.0, "rule": "MAJ", "eps": EPS_MAIN},
            "time_explicit_cm_s": dt_cm,
            "time_cm_none_s": dt_none,
            "slowdown_factor": slowdown,
            "max_raw_phi_drift": max_drift,
        },
    })

    # 5. 1e-9 ghost-edge sensitivity in infer_cm() and sia()
    tpm_ghost = tpm_probe.copy()
    # Add 1e-9 perturbation from T (bit 3) into U, P, A
    for s_idx in range(16):
        if (s_idx >> 3) & 1:
            for j in (0, 1, 2):
                tpm_ghost[s_idx, j] = min(1.0, tpm_ghost[s_idx, j] + 1e-9)
    cm_ghost = pyphi.tpm.ExplicitTPM(tpm_ghost).infer_cm()
    added_ghost_edges = int(np.sum((cm_ghost == 1) & (cm_probe == 0)))
    net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    _ = [float(new_big_phi.sia(pyphi.Subsystem(net_ghost, st, nodes=(0, 1, 2, 3))).phi) for st in STATES_LOLI]
    dt_ghost = time.perf_counter() - t0
    ghost_slowdown = dt_ghost / max(dt_cm, 1e-9)
    defects.append({
        "id": "PYPHI-05",
        "name": "1e-9 floating-point ghost edge triggers full infer_cm() edge creation and sia() slowdown",
        "reproduced": added_ghost_edges > 0,
        "location": loc_of(pyphi.tpm.ExplicitTPM.infer_cm),
        "details": {
            "added_ghost_edges": added_ghost_edges,
            "time_clean_s": dt_cm,
            "time_ghost_s": dt_ghost,
            "ghost_slowdown_factor": ghost_slowdown,
        },
    })

    # 6. maximal_complex() singleton returns, relabeling flips, and NullPhiStructure hazard
    mc_singletons = 0
    mc_nulls = 0
    mc_null_attr_err = False
    mc_relabel_flips = 0
    mc_checked = 0
    for rule in RULES:
        tpm_m, cm_m = build_tpm_and_cm(1.0, 1.0, rule, EPS_MAIN)
        net_m = pyphi.Network(tpm_m, cm=cm_m, node_labels=NODE_LABELS)
        rtpm_m, rcm_m = reverse_network(tpm_m, cm_m)
        rnet_m = pyphi.Network(rtpm_m, cm=rcm_m, node_labels=REV_LABELS)
        for st in STATES_LOLI:
            mc_checked += 1
            res1 = new_big_phi.maximal_complex(net_m, st)
            rst = (st[3], st[2], st[1], st[0])
            res2 = new_big_phi.maximal_complex(rnet_m, rst)
            if type(res1).__name__ == "NullPhiStructure":
                mc_nulls += 1
                if not mc_null_attr_err:
                    try:
                        _ = res1.node_indices
                    except AttributeError:
                        mc_null_attr_err = True
            else:
                lbls1 = set(res1.node_labels.indices2labels(res1.node_indices))
                if len(lbls1) == 1:
                    mc_singletons += 1
                if type(res2).__name__ != "NullPhiStructure":
                    lbls2 = set(res2.node_labels.indices2labels(res2.node_indices))
                    if lbls1 != lbls2:
                        mc_relabel_flips += 1
                else:
                    mc_relabel_flips += 1
    defects.append({
        "id": "PYPHI-06",
        "name": "maximal_complex() returns 1-node singletons, flips under relabeling, and exposes NullPhiStructure AttributeError",
        "reproduced": (mc_singletons > 0) or (mc_relabel_flips > 0) or mc_null_attr_err,
        "location": loc_of(new_big_phi.maximal_complex),
        "details": {
            "states_checked": mc_checked,
            "singletons": mc_singletons,
            "null_phi_structures": mc_nulls,
            "null_node_indices_attribute_error": mc_null_attr_err,
            "relabeling_flips": mc_relabel_flips,
        },
    })

    # 7. StateUnreachableError pickle doubling (live from eps=0.0 sweep)
    total_unreach = sum(x["unreachable_count"] for x in sweep_results)
    total_doubled = sum(x["unreachable_pickle_doubled"] for x in sweep_results)
    defects.append({
        "id": "PYPHI-07",
        "name": "StateUnreachableError doubles error message on pickle/unpickle in multiprocessing",
        "reproduced": total_doubled > 0,
        "location": loc_of(exceptions.StateUnreachableError),
        "details": {
            "live_unreachable_events": total_unreach,
            "pickle_doubled_events": total_doubled,
        },
    })

    # 8. ExplicitTPM.conditionally_independent() on valid state-by-node & state-by-state TPM
    ci_sbn_err = None
    ci_sbn_val = None
    ci_sbs_err = None
    ci_sbs_val = None
    try:
        ci_sbn_val = bool(pyphi.tpm.ExplicitTPM(tpm_probe).conditionally_independent())
    except Exception as exc:
        ci_sbn_err = f"{type(exc).__name__}: {exc}"
    try:
        sbs = pyphi.convert.state_by_node2state_by_state(tpm_probe)
        ci_sbs_val = bool(pyphi.tpm.ExplicitTPM(sbs).conditionally_independent())
    except Exception as exc:
        ci_sbs_err = f"{type(exc).__name__}: {exc}"
    defects.append({
        "id": "PYPHI-08",
        "name": "ExplicitTPM.conditionally_independent() rejects or misclassifies valid state-by-node TPM",
        "reproduced": (ci_sbn_val is False) or (ci_sbn_err is not None) or (ci_sbs_val is False) or (ci_sbs_err is not None),
        "location": loc_of(pyphi.tpm.ExplicitTPM.conditionally_independent),
        "details": {
            "sbn_result": ci_sbn_val,
            "sbn_error": ci_sbn_err,
            "sbs_result": ci_sbs_val,
            "sbs_error": ci_sbs_err,
        },
    })

    # 9. _cut_matrices(4, symmetric=True) asymmetry
    cmats = list(partition._cut_matrices(4, symmetric=True))
    asym_cuts = sum(1 for m in cmats if not np.array_equal(m, m.T))
    defects.append({
        "id": "PYPHI-09",
        "name": "_cut_matrices(4, symmetric=True) emits asymmetric cut matrices",
        "reproduced": asym_cuts > 0,
        "location": loc_of(partition._cut_matrices),
        "details": {
            "total_cut_matrices": len(cmats),
            "asymmetric_cut_matrices": asym_cuts,
        },
    })

    # 10. jsonify.dumps(sia) warnings / tie-dropping
    tpm_j, cm_j = build_tpm_and_cm(1.0, 1.0, "XOR", EPS_MAIN)
    net_j = pyphi.Network(tpm_j, cm=cm_j, node_labels=NODE_LABELS)
    sia_j = new_big_phi.sia(pyphi.Subsystem(net_j, (0, 0, 0, 0), nodes=(0, 1, 2, 3)))
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        try:
            dumped = jsonify.dumps(sia_j)
            j_err = None
            j_len = len(dumped)
        except Exception as exc:
            j_err = f"{type(exc).__name__}: {exc}"
            j_len = 0
    warn_msgs = [f"{w.category.__name__}: {w.message}" for w in caught]
    defects.append({
        "id": "PYPHI-10",
        "name": "jsonify.dumps(sia) emits PyPhiWarning / serialization anomalies",
        "reproduced": len(warn_msgs) > 0 or j_err is not None,
        "location": loc_of(jsonify.dumps),
        "details": {
            "warning_count": len(warn_msgs),
            "warnings_sample": warn_msgs[:3],
            "error": j_err,
            "json_length": j_len,
        },
    })

    reproduced_count = sum(1 for d in defects if d["reproduced"])
    return {
        "reproduced_count": reproduced_count,
        "total_probes": len(defects),
        "defects": defects,
    }


def run_quick(jobs: int) -> None:
    """Fast CI verification mode (< 20 s): 3 key corners x 3 rules at eps=0.05."""
    t0 = time.perf_counter()
    tasks = [
        (g, r, rule, EPS_MAIN, False)
        for (g, r) in ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0))
        for rule in RULES
    ]
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        res = list(ex.map(evaluate_network_task, tasks))
    elapsed = time.perf_counter() - t0
    by_key = {(x["g"], x["r"], x["rule"]): x for x in res}
    print(f"QUICK_COMPLETE networks={len(res)} elapsed_s={elapsed:.2f}")
    for (g, r) in ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0)):
        for rule in RULES:
            x = by_key[(g, r, rule)]
            print(
                f"CELL g={g:.2f} r={r:.2f} rule={rule} "
                f"phi4={x['mean_phi4']:.6f} win_phi={x['mean_win_phi']:.6f} "
                f"T_inc={x['node_inc_pct']['T']:.2f}% "
                f"u4={x['unique_4_pct']:.2f}% uUPA={x['unique_upa_pct']:.2f}%"
            )


def run_full(jobs: int) -> None:
    t0 = time.perf_counter()
    hash_before = pyphi_integrity_hash()

    # Build deduplicated list of sweep networks:
    # 45 main-grid cells + 72 noise-sweep cells (12 overlap at eps=0.05) = 105 unique
    task_set: set[tuple[float, float, str, float, bool]] = set()
    for g in G_VALUES:
        for r in R_VALUES:
            for rule in RULES:
                task_set.add((g, r, rule, EPS_MAIN, False))
    for g, r in CORNERS:
        for rule in RULES:
            for eps in EPS_SWEEP:
                task_set.add((g, r, rule, eps, False))

    sweep_tasks = sorted(task_set)
    c2_tasks = [
        (g, r, rule, EPS_MAIN, True)
        for (g, r) in CORNERS
        for rule in RULES
    ]

    with ProcessPoolExecutor(max_workers=jobs) as ex:
        sweep_results = list(ex.map(evaluate_network_task, sweep_tasks))
        c2_results = list(ex.map(evaluate_network_task, c2_tasks))

    by_key = {(x["g"], x["r"], x["rule"], x["eps"]): x for x in sweep_results}
    c2_by_key = {(x["g"], x["r"], x["rule"], x["eps"]): x for x in c2_results}

    # Evaluate Control C1: eps=0.50 null control
    c1_cells = [by_key[(g, r, rule, 0.50)] for (g, r) in CORNERS for rule in RULES]
    c1_max_phi = max(x["max_clamped_phi"] for x in c1_cells)
    c1_passed = c1_max_phi == 0.0

    # Evaluate Control C2: node-relabeling invariance
    c2_checked = 0
    c2_raw_asym = 0
    c2_max_raw_diff = 0.0
    c2_clamped_asym = 0
    c2_max_clamped_diff = 0.0
    worst_clamped_ex = None
    worst_raw_ex = None
    perm = (3, 2, 1, 0)
    for (g, r) in CORNERS:
        for rule in RULES:
            orig = by_key[(g, r, rule, EPS_MAIN)]
            rev = c2_by_key[(g, r, rule, EPS_MAIN)]
            for sub in SUBSETS:
                orig_sname = subset_name(sub, NODE_LABELS)
                rev_sub = tuple(sorted(perm[i] for i in sub))
                rev_sname = subset_name(rev_sub, REV_LABELS)
                for s_idx, st in enumerate(STATES_LOLI):
                    rev_st = (st[3], st[2], st[1], st[0])
                    rev_idx = sum(rev_st[i] << i for i in range(4))
                    c2_checked += 1
                    r1 = orig["raw_phi"][orig_sname][s_idx]
                    r2 = rev["raw_phi"][rev_sname][rev_idx]
                    c1v = orig["clamped_phi"][orig_sname][s_idx]
                    c2v = rev["clamped_phi"][rev_sname][rev_idx]
                    if r1 is not None and r2 is not None:
                        rdiff = abs(r1 - r2)
                        if rdiff > TIE_TOL:
                            c2_raw_asym += 1
                            if rdiff > c2_max_raw_diff:
                                c2_max_raw_diff = rdiff
                                worst_raw_ex = {
                                    "g": g, "r": r, "rule": rule,
                                    "orig_subset": orig_sname, "rev_subset": rev_sname,
                                    "state": list(st), "orig_raw": r1, "rev_raw": r2,
                                    "diff": rdiff,
                                }
                    cdiff = abs(c1v - c2v)
                    if cdiff > TIE_TOL:
                        c2_clamped_asym += 1
                        if cdiff > c2_max_clamped_diff:
                            c2_max_clamped_diff = cdiff
                            worst_clamped_ex = {
                                "g": g, "r": r, "rule": rule,
                                "orig_subset": orig_sname, "rev_subset": rev_sname,
                                "state": list(st), "orig_clamped": c1v, "rev_clamped": c2v,
                                "diff": cdiff,
                            }

    c2_report = {
        "total_sia_calls": sum(x["total_sia_calls"] for x in c2_results),
        "neg_raw_count": sum(x["neg_raw_count"] for x in c2_results),
        "checked_pairs": c2_checked,
        "raw_asym_count": c2_raw_asym,
        "max_raw_diff": c2_max_raw_diff,
        "clamped_asym_count": c2_clamped_asym,
        "max_clamped_diff": c2_max_clamped_diff,
        "worst_raw_example": worst_raw_ex,
        "worst_clamped_example": worst_clamped_ex,
        "clamped_invariant": c2_clamped_asym == 0,
    }

    # Run PyPhi 4.0 upstream audit
    audit = run_pyphi_upstream_audit(sweep_results, c2_report)

    hash_after = pyphi_integrity_hash()
    total_cm_mismatches = sum(x["cm_mismatches"] for x in sweep_results) + sum(
        x["cm_mismatches"] for x in c2_results
    )
    c3_passed = (hash_before["sha256"] == hash_after["sha256"]) and (total_cm_mismatches == 0)

    # Evaluate Hypotheses H1-H6
    # H1: at (1.0, 0.0, 0.05): T_inc == 0.0% for all 3 rules, inside_upa_pct == 100% for all 3 rules, unique_upa_pct >= 50% for XOR
    h1_cells = {rule: by_key[(1.0, 0.0, rule, EPS_MAIN)] for rule in RULES}
    h1_ok = (
        all(h1_cells[rule]["node_inc_pct"]["T"] == 0.0 for rule in RULES)
        and all(
            h1_cells[rule]["pos_states"] > 0 and h1_cells[rule]["inside_upa_pct"] == 100.0
            for rule in RULES
        )
        and h1_cells["XOR"]["unique_upa_pct"] >= 50.0
    )

    # H2: at (1.0, 1.0, 0.05): T_inc >= 50% for all 3 rules and mean_phi4 > 0 for all 3 rules
    h2_cells = {rule: by_key[(1.0, 1.0, rule, EPS_MAIN)] for rule in RULES}
    h2_ok = all(
        h2_cells[rule]["node_inc_pct"]["T"] >= 50.0 and h2_cells[rule]["mean_phi4"] > 0.0
        for rule in RULES
    )

    # H3: at (1.0, 1.0, 0.05): XOR strictly > AND and MAJ on both unique_4_pct and mean_phi4
    h3_ok = (
        h2_cells["XOR"]["unique_4_pct"] > h2_cells["AND"]["unique_4_pct"]
        and h2_cells["XOR"]["unique_4_pct"] > h2_cells["MAJ"]["unique_4_pct"]
        and h2_cells["XOR"]["mean_phi4"] > h2_cells["AND"]["mean_phi4"]
        and h2_cells["XOR"]["mean_phi4"] > h2_cells["MAJ"]["mean_phi4"]
    )

    # H4: main-grid mean_phi4 orders XOR > AND > MAJ AND (0.0, 0.0, 0.05) has T_inc >= 50% for all 3 rules
    main_phi4_by_rule = {
        rule: float(
            np.mean([by_key[(g, r, rule, EPS_MAIN)]["mean_phi4"] for g in G_VALUES for r in R_VALUES])
        )
        for rule in RULES
    }
    base_cells = {rule: by_key[(0.0, 0.0, rule, EPS_MAIN)] for rule in RULES}
    h4_ok = (
        main_phi4_by_rule["XOR"] > main_phi4_by_rule["AND"] > main_phi4_by_rule["MAJ"]
        and all(base_cells[rule]["node_inc_pct"]["T"] >= 50.0 for rule in RULES)
    )

    # H5: all 12 corner noise curves monotonically non-increasing and 0.0 at eps=0.50
    noise_curves = []
    monotonic_count = 0
    for (g, r) in CORNERS:
        for rule in RULES:
            vals = [by_key[(g, r, rule, eps)]["mean_win_phi"] for eps in EPS_SWEEP]
            mono = all(vals[i + 1] <= vals[i] + 1e-9 for i in range(len(vals) - 1)) and (vals[-1] == 0.0)
            if mono:
                monotonic_count += 1
            noise_curves.append({
                "g": g, "r": r, "rule": rule,
                "eps": list(EPS_SWEEP),
                "mean_win_phi": vals,
                "monotonic": mono,
            })
    h5_ok = monotonic_count == len(noise_curves)

    # H6: >= 7 reproduced upstream defects and unmodified site-packages/pyphi
    h6_ok = (audit["reproduced_count"] >= 7) and c3_passed

    # Strip huge per-state arrays before writing compact summary.json
    def compact(rec: dict[str, Any]) -> dict[str, Any]:
        return {k: v for k, v in rec.items() if k not in ("raw_phi", "clamped_phi")}

    elapsed = time.perf_counter() - t0
    summary = {
        "study": "adversarial_metric_gaming_n4",
        "elapsed_s": elapsed,
        "scale": {
            "unique_sweep_networks": len(sweep_results),
            "main_grid_networks": 45,
            "noise_sweep_cells": 72,
            "c2_reversed_networks": len(c2_results),
            "total_exact_sia_calls": sum(x["total_sia_calls"] for x in sweep_results) + c2_report["total_sia_calls"],
        },
        "controls": {
            "C1_max_noise_null": {"passed": c1_passed, "max_clamped_phi": c1_max_phi, "cells": len(c1_cells)},
            "C2_relabeling_invariance": c2_report,
            "C3_pyphi_integrity_and_cm": {
                "passed": c3_passed,
                "sha256_before": hash_before["sha256"],
                "sha256_after": hash_after["sha256"],
                "pyphi_file_count": hash_before["file_count"],
                "total_cm_mismatches": total_cm_mismatches,
            },
        },
        "hypotheses": {
            "H1": {"supported": h1_ok, "cells": {rule: compact(h1_cells[rule]) for rule in RULES}},
            "H2": {"supported": h2_ok, "cells": {rule: compact(h2_cells[rule]) for rule in RULES}},
            "H3": {"supported": h3_ok},
            "H4": {
                "supported": h4_ok,
                "main_grid_mean_phi4": main_phi4_by_rule,
                "baseline_00": {rule: compact(base_cells[rule]) for rule in RULES},
            },
            "H5": {"supported": h5_ok, "monotonic_curves": monotonic_count, "total_curves": len(noise_curves)},
            "H6": {
                "supported": h6_ok,
                "reproduced_count": audit["reproduced_count"],
                "total_probes": audit["total_probes"],
            },
        },
        "main_grid": [compact(by_key[(g, r, rule, EPS_MAIN)]) for g in G_VALUES for r in R_VALUES for rule in RULES],
        "noise_curves": noise_curves,
    }

    out_dir = pathlib.Path(__file__).parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")

    print(f"FULL_COMPLETE networks={len(sweep_results)} sia_calls={summary['scale']['total_exact_sia_calls']} elapsed_s={elapsed:.2f}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {hk}: {'SUPPORTED' if summary['hypotheses'][hk]['supported'] else 'REFUTED'}")
    print(f"  C1={c1_passed} C2_clamped_inv={c2_report['clamped_invariant']} (raw_asym={c2_report['raw_asym_count']}, clamped_asym={c2_report['clamped_asym_count']}) C3={c3_passed}")
    print(f"  PyPhi audit: {audit['reproduced_count']}/{audit['total_probes']} reproduced")


def main() -> None:
    parser = argparse.ArgumentParser(description="Goodhart's Law & Adversarial Metric Gaming Triad (n=4)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification subset")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = parser.parse_args()
    jobs = max(1, min(args.jobs, 2))
    if args.quick:
        run_quick(jobs)
    else:
        run_full(jobs)


if __name__ == "__main__":
    main()
