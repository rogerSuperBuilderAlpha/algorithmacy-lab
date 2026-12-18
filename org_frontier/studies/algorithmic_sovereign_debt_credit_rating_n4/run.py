#!/usr/bin/env python3
"""Exact IIT 4.0 sweep and PyPhi 4.0 upstream audit for the
Algorithmic Sovereign Debt Credit Rating & Bond Market Triad (n = 4).

Nodes (0, 1, 2, 3) = (M, N, A, I):
  M (0): Finance Ministry
  N (1): Rating Analyst
  A (2): Quantitative Risk Model
  I (3): Institutional Bond Investor

Usage:
  python -m org_frontier.studies.algorithmic_sovereign_debt_credit_rating_n4.run --jobs 2
  python -m org_frontier.studies.algorithmic_sovereign_debt_credit_rating_n4.run --quick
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
from pyphi import convert, exceptions, new_big_phi, partition, tpm as pyphi_tpm

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_NAMES = ("M", "N", "A", "I")
N_NODES = 4
ALL_STATES = [tuple((s >> i) & 1 for i in range(N_NODES)) for s in range(1 << N_NODES)]
MULTI_SUBSYSTEMS = [
    sub
    for k in range(2, N_NODES + 1)
    for sub in itertools.combinations(range(N_NODES), k)
]
RULES = ("AND", "XOR", "MAJ")
GRID_VALS = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_VALS = (0.01, 0.05, 0.15, 0.30, 0.50)
ANCHOR_CORNERS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
TIE_TOL = 1e-12


def pyphi_tree_hash() -> dict[str, Any]:
    root = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(root)).encode("utf-8"))
        h.update(b"\x00")
        h.update(f.read_bytes())
        h.update(b"\x00")
    return {
        "root": str(root),
        "py_file_count": len(files),
        "combined_sha256": h.hexdigest(),
    }


def src_ref(obj: Any) -> str:
    root_parent = pathlib.Path(pyphi.__file__).resolve().parent.parent
    f = pathlib.Path(inspect.getsourcefile(obj)).resolve().relative_to(root_parent)
    lines, start = inspect.getsourcelines(obj)
    return f"{f}:{start}-{start + len(lines) - 1}"


def apply_rule(rule: str, x: int, y: int, self_bit: int) -> int:
    if rule == "AND":
        return 1 if (x & y) else 0
    if rule == "XOR":
        return 1 if (x ^ y) else 0
    if rule == "MAJ":
        return 1 if (x + y + self_bit) >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def corner_bits(state: tuple[int, int, int, int], rule: str) -> dict[tuple[int, int], tuple[int, int, int, int]]:
    m, n, a, i = state
    return {
        (0, 0): (n, m, m, n),
        (1, 0): (i, a, i, a),
        (0, 1): (
            apply_rule(rule, n, i, m),
            apply_rule(rule, m, i, n),
            m,
            apply_rule(rule, m, n, i),
        ),
        (1, 1): (
            apply_rule(rule, n, i, m),
            apply_rule(rule, m, a, n),
            apply_rule(rule, n, i, a),
            apply_rule(rule, m, a, i),
        ),
    }


def build_tpm_and_cm(a: float, d: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build exact state-by-node TPM (little-endian order, shape (16, 4)) and exact analytical CM."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=np.float64)
    w00 = (1.0 - a) * (1.0 - d)
    w10 = a * (1.0 - d)
    w01 = (1.0 - a) * d
    w11 = a * d
    for idx, st in enumerate(ALL_STATES):
        cb = corner_bits(st, rule)
        for j in range(N_NODES):
            p = w00 * cb[(0, 0)][j] + w10 * cb[(1, 0)][j] + w01 * cb[(0, 1)][j] + w11 * cb[(1, 1)][j]
            tpm[idx, j] = (1.0 - eps) * p + eps * (1.0 - p)

    # Exact analytical connectivity matrix: edge u -> v exists iff flipping u changes P(v=1)
    # for at least one background state (strictly above 1e-12).
    cm = np.zeros((N_NODES, N_NODES), dtype=np.int64)
    for u in range(N_NODES):
        bit = 1 << u
        for s in range(1 << N_NODES):
            if s & bit:
                continue
            diff = np.abs(tpm[s | bit] - tpm[s])
            for v in range(N_NODES):
                if diff[v] > 1e-12:
                    cm[u, v] = 1
    return tpm, cm


def sub_label(sub: tuple[int, ...]) -> str:
    return "".join(NODE_NAMES[i] for i in sub)


def evaluate_cell(task: tuple[float, float, str, float]) -> dict[str, Any]:
    a, d, rule, eps = task
    tpm, cm = build_tpm_and_cm(a, d, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_NAMES)

    reachable_states = 0
    unreachable_states = 0
    unreachable_pickle_doubled = 0
    sia_calls = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    min_raw_detail: dict[str, Any] | None = None

    phi4_vals: list[float] = []
    max_phi_vals: list[float] = []
    pos_phi_states = 0
    unique_winners: dict[str, int] = {}
    tied_states = 0
    node_inc_sum = [0.0] * N_NODES
    strict_node_inc = [0] * N_NODES

    for st in ALL_STATES:
        try:
            _probe_sub = pyphi.Subsystem(net, st, (0, 1, 2, 3))
            pyphi.validate.state_reachable(_probe_sub)
        except exceptions.StateUnreachableError as err:
            unreachable_states += 1
            s1 = str(err)
            s2 = str(pickle.loads(pickle.dumps(err)))
            if len(s2) > len(s1):
                unreachable_pickle_doubled += 1
            continue

        reachable_states += 1
        state_sub_phis: dict[tuple[int, ...], float] = {}
        for sub in MULTI_SUBSYSTEMS:
            try:
                subsys = pyphi.Subsystem(net, st, sub)
            except exceptions.StateUnreachableError as sub_err:
                s1 = str(sub_err)
                s2 = str(pickle.loads(pickle.dumps(sub_err)))
                if len(s2) > len(s1):
                    unreachable_pickle_doubled += 1
                state_sub_phis[sub] = 0.0
                continue
            sia_res = new_big_phi.sia(subsys)
            sia_calls += 1
            raw_phi = float(sia_res.phi)
            if raw_phi < -TIE_TOL:
                neg_raw_count += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
                    min_raw_detail = {
                        "state": list(st),
                        "subsystem": sub_label(sub),
                        "raw_phi": raw_phi,
                    }
            clamped = max(0.0, raw_phi)
            state_sub_phis[sub] = clamped

        phi4 = state_sub_phis[(0, 1, 2, 3)]
        phi4_vals.append(phi4)
        best_phi = max(state_sub_phis.values())
        max_phi_vals.append(best_phi)

        if best_phi > TIE_TOL:
            pos_phi_states += 1
            winners = [sub for sub, val in state_sub_phis.items() if abs(val - best_phi) <= TIE_TOL]
            if len(winners) == 1:
                w = winners[0]
                lbl = sub_label(w)
                unique_winners[lbl] = unique_winners.get(lbl, 0) + 1
                for k in w:
                    strict_node_inc[k] += 1
                    node_inc_sum[k] += 1.0
            else:
                tied_states += 1
                for w in winners:
                    for k in w:
                        node_inc_sum[k] += 1.0 / len(winners)

    denom = pos_phi_states if pos_phi_states > 0 else 1
    node_inclusion = {
        NODE_NAMES[k]: (node_inc_sum[k] / denom if pos_phi_states > 0 else 0.0)
        for k in range(N_NODES)
    }
    strict_inclusion = {
        NODE_NAMES[k]: (strict_node_inc[k] / denom if pos_phi_states > 0 else 0.0)
        for k in range(N_NODES)
    }

    return {
        "a": a,
        "d": d,
        "rule": rule,
        "eps": eps,
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "unreachable_pickle_doubled": unreachable_pickle_doubled,
        "sia_calls": sia_calls,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "min_raw_detail": min_raw_detail,
        "mean_phi_4": float(np.mean(phi4_vals)) if phi4_vals else 0.0,
        "mean_max_phi": float(np.mean(max_phi_vals)) if max_phi_vals else 0.0,
        "pos_phi_states": pos_phi_states,
        "tied_states": tied_states,
        "unique_winners": unique_winners,
        "node_inclusion": node_inclusion,
        "strict_node_inclusion": strict_inclusion,
        "cm_edges": int(cm.sum()),
    }


def permute_tpm_and_cm(tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]) -> tuple[np.ndarray, np.ndarray]:
    """Relabel old node i -> new index perm.index(i), i.e. new node j corresponds to old node perm[j]."""
    new_tpm = np.zeros_like(tpm)
    for new_idx, new_st in enumerate(ALL_STATES):
        old_st = [0] * N_NODES
        for new_j, old_i in enumerate(perm):
            old_st[old_i] = new_st[new_j]
        old_idx = sum(old_st[i] << i for i in range(N_NODES))
        for new_j, old_i in enumerate(perm):
            new_tpm[new_idx, new_j] = tpm[old_idx, old_i]
    new_cm = np.zeros_like(cm)
    for nu, ou in enumerate(perm):
        for nv, ov in enumerate(perm):
            new_cm[nu, nv] = cm[ou, ov]
    return new_tpm, new_cm


def run_controls(quick: bool) -> dict[str, Any]:
    # C1: Decoupled null
    c1_tpm = np.full((1 << N_NODES, N_NODES), 0.5, dtype=np.float64)
    c1_cm = np.zeros((N_NODES, N_NODES), dtype=np.int64)
    c1_net = pyphi.Network(c1_tpm, cm=c1_cm, node_labels=NODE_NAMES)
    c1_max_phi = 0.0
    c1_evals = 0
    for st in ALL_STATES:
        for sub in MULTI_SUBSYSTEMS:
            val = max(0.0, float(new_big_phi.sia(pyphi.Subsystem(c1_net, st, sub)).phi))
            c1_evals += 1
            if val > c1_max_phi:
                c1_max_phi = val
    c1_pass = c1_max_phi <= TIE_TOL

    # C2: Node-relabeling invariance (reverse (0,1,2,3) -> (3,2,1,0))
    perm = (3, 2, 1, 0)
    c2_cells = [((1.0, 1.0), r) for r in RULES] if quick else [
        (corner, r) for corner in ((0.0, 1.0), (1.0, 1.0)) for r in RULES
    ]
    c2_max_tpm_iso_err = 0.0
    c2_raw_asym_count = 0
    c2_max_raw_asym = 0.0
    c2_max_raw_detail: dict[str, Any] | None = None
    c2_clamped_asym_count = 0
    c2_max_clamped_asym = 0.0
    c2_max_clamped_detail: dict[str, Any] | None = None
    c2_evals = 0

    for (a, d), rule in c2_cells:
        tpm, cm = build_tpm_and_cm(a, d, rule, 0.05)
        rtpm, rcm = permute_tpm_and_cm(tpm, cm, perm)
        # Verify round-trip isomorphism
        btpm, bcm = permute_tpm_and_cm(rtpm, rcm, perm)
        iso_err = float(np.max(np.abs(btpm - tpm))) + float(np.max(np.abs(bcm - cm)))
        c2_max_tpm_iso_err = max(c2_max_tpm_iso_err, iso_err)

        net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_NAMES)
        net2 = pyphi.Network(rtpm, cm=rcm, node_labels=("I", "A", "N", "M"))
        for st in ALL_STATES:
            rst = tuple(st[p] for p in perm)
            for sub in MULTI_SUBSYSTEMS:
                rsub = tuple(sorted(perm.index(i) for i in sub))
                phi1 = float(new_big_phi.sia(pyphi.Subsystem(net1, st, sub)).phi)
                phi2 = float(new_big_phi.sia(pyphi.Subsystem(net2, rst, rsub)).phi)
                c2_evals += 1
                raw_diff = abs(phi1 - phi2)
                if raw_diff > TIE_TOL:
                    c2_raw_asym_count += 1
                    if raw_diff > c2_max_raw_asym:
                        c2_max_raw_asym = raw_diff
                        c2_max_raw_detail = {
                            "a": a, "d": d, "rule": rule, "state": list(st),
                            "subsystem": sub_label(sub), "phi_orig": phi1, "phi_rev": phi2, "diff": raw_diff,
                        }
                c_diff = abs(max(0.0, phi1) - max(0.0, phi2))
                if c_diff > TIE_TOL:
                    c2_clamped_asym_count += 1
                    if c_diff > c2_max_clamped_asym:
                        c2_max_clamped_asym = c_diff
                        c2_max_clamped_detail = {
                            "a": a, "d": d, "rule": rule, "state": list(st),
                            "subsystem": sub_label(sub), "phi_orig": max(0.0, phi1), "phi_rev": max(0.0, phi2), "diff": c_diff,
                        }

    # C3: eps = 0.50 collapse
    c3_corners = ((1.0, 1.0),) if quick else ANCHOR_CORNERS
    c3_max_phi = 0.0
    c3_evals = 0
    for a, d in c3_corners:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(a, d, rule, 0.50)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_NAMES)
            for st in ALL_STATES:
                for sub in MULTI_SUBSYSTEMS:
                    val = max(0.0, float(new_big_phi.sia(pyphi.Subsystem(net, st, sub)).phi))
                    c3_evals += 1
                    if val > c3_max_phi:
                        c3_max_phi = val
    c3_pass = c3_max_phi <= TIE_TOL

    return {
        "C1_decoupled_null": {
            "pass": c1_pass,
            "evals": c1_evals,
            "max_clamped_phi": c1_max_phi,
        },
        "C2_relabeling_invariance": {
            "tpm_isomorphism_pass": c2_max_tpm_iso_err == 0.0,
            "max_tpm_iso_err": c2_max_tpm_iso_err,
            "evals": c2_evals,
            "raw_asym_count": c2_raw_asym_count,
            "max_raw_asym": c2_max_raw_asym,
            "max_raw_detail": c2_max_raw_detail,
            "clamped_asym_count": c2_clamped_asym_count,
            "max_clamped_asym": c2_max_clamped_asym,
            "max_clamped_detail": c2_max_clamped_detail,
        },
        "C3_eps_050_collapse": {
            "pass": c3_pass,
            "evals": c3_evals,
            "max_clamped_phi": c3_max_phi,
        },
    }


def run_pyphi_audit(main_grid_results: list[dict[str, Any]], det_results: list[dict[str, Any]], controls: dict[str, Any], quick: bool) -> dict[str, Any]:
    findings: list[dict[str, Any]] = []

    # 1. Negative raw sia.phi
    total_neg = sum(r["neg_raw_count"] for r in main_grid_results)
    total_sia = sum(r["sia_calls"] for r in main_grid_results)
    worst_cell = min(main_grid_results, key=lambda r: r["min_raw_phi"])
    findings.append({
        "id": "PYPHI-SOV-01",
        "title": "Negative raw sia.phi values returned by pyphi.new_big_phi.sia()",
        "reproduced": total_neg > 0,
        "location": src_ref(new_big_phi.sia),
        "evidence": {
            "negative_calls": total_neg,
            "total_calls": total_sia,
            "min_raw_phi": worst_cell["min_raw_phi"],
            "worst_cell": {
                "a": worst_cell["a"], "d": worst_cell["d"], "rule": worst_cell["rule"],
                "detail": worst_cell["min_raw_detail"],
            },
        },
    })

    # 2. C2 Node-relabeling asymmetries
    c2 = controls["C2_relabeling_invariance"]
    findings.append({
        "id": "PYPHI-SOV-02",
        "title": "Node-relabeling invariance breaks in pyphi.new_big_phi.sia() under exact TPM isomorphism",
        "reproduced": c2["raw_asym_count"] > 0 or c2["clamped_asym_count"] > 0,
        "location": src_ref(new_big_phi.sia),
        "evidence": {
            "evals": c2["evals"],
            "max_tpm_iso_err": c2["max_tpm_iso_err"],
            "raw_asym_count": c2["raw_asym_count"],
            "max_raw_asym": c2["max_raw_asym"],
            "max_raw_detail": c2["max_raw_detail"],
            "clamped_asym_count": c2["clamped_asym_count"],
            "max_clamped_asym": c2["max_clamped_asym"],
            "max_clamped_detail": c2["max_clamped_detail"],
        },
    })

    # 3. sbn2sbs -> sbs2sbn float drift mutating ExplicitTPM.infer_cm()
    cells_to_check = [(r["a"], r["d"], r["rule"], r["eps"]) for r in main_grid_results]
    mutated_nets = 0
    false_edges_total = 0
    max_rt_drift = 0.0
    for a, d, rule, eps in cells_to_check:
        tpm, _ = build_tpm_and_cm(a, d, rule, eps)
        cm_before = pyphi_tpm.ExplicitTPM(tpm).infer_cm()
        rt_tpm_md = convert.sbs2sbn(convert.sbn2sbs(tpm))
        rt_tpm = convert.to_2dimensional(rt_tpm_md)
        drift = float(np.max(np.abs(rt_tpm - tpm)))
        if drift > max_rt_drift:
            max_rt_drift = drift
        cm_after = pyphi_tpm.ExplicitTPM(rt_tpm).infer_cm()
        diff_edges = int(np.sum(cm_after != cm_before))
        if diff_edges > 0:
            mutated_nets += 1
            false_edges_total += diff_edges
    findings.append({
        "id": "PYPHI-SOV-03",
        "title": "sbn2sbs -> sbs2sbn floating-point round-trip drift mutates ExplicitTPM.infer_cm()",
        "reproduced": mutated_nets > 0,
        "location": f"{src_ref(convert.sbn2sbs)}; {src_ref(convert.sbs2sbn)}; {src_ref(pyphi_tpm.ExplicitTPM.infer_cm)}",
        "evidence": {
            "checked_networks": len(cells_to_check),
            "mutated_networks": mutated_nets,
            "total_false_edges": false_edges_total,
            "max_roundtrip_drift": max_rt_drift,
        },
    })

    # 4. Network(tpm, cm=None) slowdown & raw drift vs explicit cm
    sp_tpm, sp_cm = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    net_explicit = pyphi.Network(sp_tpm, cm=sp_cm, node_labels=NODE_NAMES)
    net_none = pyphi.Network(sp_tpm, cm=None, node_labels=NODE_NAMES)
    states_bench = ALL_STATES[:4] if quick else ALL_STATES
    t0 = time.perf_counter()
    phis_exp = [float(new_big_phi.sia(pyphi.Subsystem(net_explicit, st, (0, 1, 2, 3))).phi) for st in states_bench]
    t_exp = time.perf_counter() - t0
    t1 = time.perf_counter()
    phis_none = [float(new_big_phi.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi) for st in states_bench]
    t_none = time.perf_counter() - t1
    slowdown = t_none / max(t_exp, 1e-9)
    max_cm_raw_drift = max(abs(x - y) for x, y in zip(phis_exp, phis_none))
    findings.append({
        "id": "PYPHI-SOV-04",
        "title": "Network(tpm, cm=None) defaults to all-ones CM causing major slowdown and raw sia.phi drift",
        "reproduced": slowdown > 2.0,
        "location": src_ref(pyphi.Network.__init__),
        "evidence": {
            "cell": "(1.0, 0.0, XOR, eps=0.05)",
            "states_timed": len(states_bench),
            "explicit_cm_sec": round(t_exp, 4),
            "cm_none_sec": round(t_none, 4),
            "slowdown_ratio": round(slowdown, 2),
            "max_raw_phi_drift": max_cm_raw_drift,
        },
    })

    # 5. 1e-9 ghost edge in TPM mutating infer_cm() and slowing down sia()
    ghost_tpm = sp_tpm.copy()
    ghost_tpm[1, 2] = np.clip(ghost_tpm[1, 2] + 1e-9, 0.0, 1.0)
    ghost_cm = pyphi_tpm.ExplicitTPM(ghost_tpm).infer_cm()
    ghost_extra_edges = int(np.sum(ghost_cm) - np.sum(sp_cm))
    net_ghost = pyphi.Network(ghost_tpm, cm=ghost_cm, node_labels=NODE_NAMES)
    t2 = time.perf_counter()
    _ = [float(new_big_phi.sia(pyphi.Subsystem(net_ghost, st, (0, 1, 2, 3))).phi) for st in states_bench]
    t_ghost = time.perf_counter() - t2
    ghost_slowdown = t_ghost / max(t_exp, 1e-9)
    findings.append({
        "id": "PYPHI-SOV-05",
        "title": "Single 1e-9 TPM perturbation triggers false edge in ExplicitTPM.infer_cm() and slows sia()",
        "reproduced": ghost_extra_edges > 0,
        "location": src_ref(pyphi_tpm.ExplicitTPM.infer_cm),
        "evidence": {
            "extra_edges_inferred": ghost_extra_edges,
            "explicit_cm_sec": round(t_exp, 4),
            "ghost_cm_sec": round(t_ghost, 4),
            "slowdown_ratio": round(ghost_slowdown, 2),
        },
    })

    # 6. NullPhiStructure missing .node_indices
    null_missing_count = 0
    for _st in ALL_STATES:
        ps = new_big_phi.NullPhiStructure()
        if isinstance(ps, new_big_phi.NullPhiStructure) and not hasattr(ps, "node_indices"):
            null_missing_count += 1
    findings.append({
        "id": "PYPHI-SOV-06",
        "title": "NullPhiStructure lacks .node_indices attribute present on PhiStructure",
        "reproduced": null_missing_count > 0,
        "location": src_ref(new_big_phi.NullPhiStructure),
        "evidence": {
            "states_checked": len(ALL_STATES),
            "missing_node_indices_count": null_missing_count,
        },
    })

    # 7. ExplicitTPM.conditionally_independent() ValueError on valid state-by-node TPM
    ci_err = None
    try:
        pyphi_tpm.ExplicitTPM(sp_tpm).conditionally_independent()
    except Exception as exc:
        ci_err = f"{type(exc).__name__}: {exc}"
    findings.append({
        "id": "PYPHI-SOV-07",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPM",
        "reproduced": ci_err is not None,
        "location": src_ref(pyphi_tpm.ExplicitTPM.conditionally_independent),
        "evidence": {"error": ci_err},
    })

    # 8. StateUnreachableError pickle message doubling
    err = exceptions.StateUnreachableError((0, 1, 0, 1))
    s_before = str(err)
    s_after = str(pickle.loads(pickle.dumps(err)))
    live_doubled = sum(r["unreachable_pickle_doubled"] for r in det_results)
    findings.append({
        "id": "PYPHI-SOV-08",
        "title": "StateUnreachableError doubles its error message upon pickle round-trip",
        "reproduced": len(s_after) > len(s_before),
        "location": src_ref(exceptions.StateUnreachableError),
        "evidence": {
            "len_before": len(s_before),
            "len_after": len(s_after),
            "msg_before": s_before,
            "msg_after": s_after,
            "live_eps0_unreachable_doubled": live_doubled,
        },
    })

    # 9. partition._cut_matrices(4, symmetric=True) asymmetry
    mats = list(partition._cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    findings.append({
        "id": "PYPHI-SOV-09",
        "title": "pyphi.partition._cut_matrices(4, symmetric=True) returns asymmetric cut matrices",
        "reproduced": asym_mats > 0,
        "location": src_ref(partition._cut_matrices),
        "evidence": {
            "total_matrices": len(mats),
            "asymmetric_matrices": asym_mats,
        },
    })

    # 10. maximal_complex() singleton returns & relabeling flips
    perm = (3, 2, 1, 0)
    mc_singletons = 0
    mc_flips = 0
    mc_checked = 0
    for rule in RULES:
        tpm_r, cm_r = build_tpm_and_cm(1.0, 1.0, rule, 0.05)
        rtpm_r, rcm_r = permute_tpm_and_cm(tpm_r, cm_r, perm)
        n1 = pyphi.Network(tpm_r, cm=cm_r, node_labels=NODE_NAMES)
        n2 = pyphi.Network(rtpm_r, cm=rcm_r, node_labels=("I", "A", "N", "M"))
        for st in (ALL_STATES[:4] if quick else ALL_STATES):
            rst = tuple(st[p] for p in perm)
            mc1 = new_big_phi.maximal_complex(n1, st)
            mc2 = new_big_phi.maximal_complex(n2, rst)
            mc_checked += 1
            idx1 = tuple(mc1.node_indices) if hasattr(mc1, "node_indices") else ()
            idx2_raw = tuple(mc2.node_indices) if hasattr(mc2, "node_indices") else ()
            idx2_mapped = tuple(sorted(perm[j] for j in idx2_raw))
            if len(idx1) == 1:
                mc_singletons += 1
            if idx1 != idx2_mapped:
                mc_flips += 1
    findings.append({
        "id": "PYPHI-SOV-10",
        "title": "pyphi.new_big_phi.maximal_complex() returns 1-node singletons and/or flips under node reversal",
        "reproduced": (mc_singletons > 0 or mc_flips > 0),
        "location": src_ref(new_big_phi.maximal_complex),
        "evidence": {
            "states_checked": mc_checked,
            "singleton_returns": mc_singletons,
            "relabeling_flips": mc_flips,
        },
    })

    reproduced_count = sum(1 for f in findings if f["reproduced"])
    return {
        "reproduced_count": reproduced_count,
        "total_probes": len(findings),
        "findings": findings,
    }


def evaluate_hypotheses(
    main_grid: list[dict[str, Any]],
    noise_map: dict[tuple[float, float, str, float], dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    mg = {(r["a"], r["d"], r["rule"]): r for r in main_grid}

    # H1: (1.0, 0.0, eps=0.05) -> {A, I} uniquely wins 16/16 across AND, XOR, MAJ; M=N=0.0%; mean_phi_4 == 0
    h1_details = {}
    h1_ok = True
    for r in RULES:
        c = mg[(1.0, 0.0, r)]
        ai_wins = c["unique_winners"].get("AI", 0)
        ok = (
            ai_wins == 16
            and c["node_inclusion"]["M"] == 0.0
            and c["node_inclusion"]["N"] == 0.0
            and c["mean_phi_4"] <= TIE_TOL
        )
        h1_details[r] = {
            "AI_unique_wins": ai_wins,
            "pos_phi_states": c["pos_phi_states"],
            "M_inc": c["node_inclusion"]["M"],
            "N_inc": c["node_inclusion"]["N"],
            "mean_phi_4": c["mean_phi_4"],
            "pass": ok,
        }
        h1_ok = h1_ok and ok

    # H2: (1.0, 1.0, eps=0.05) -> M >= 0.50 and N >= 0.50 across AND, XOR, MAJ
    h2_details = {}
    h2_ok = True
    for r in RULES:
        c = mg[(1.0, 1.0, r)]
        ok = c["node_inclusion"]["M"] >= 0.50 - TIE_TOL and c["node_inclusion"]["N"] >= 0.50 - TIE_TOL
        h2_details[r] = {
            "M_inc": c["node_inclusion"]["M"],
            "N_inc": c["node_inclusion"]["N"],
            "pos_phi_states": c["pos_phi_states"],
            "pass": ok,
        }
        h2_ok = h2_ok and ok

    # H3: (1.0, 1.0, eps=0.05) -> XOR >= 50% unique 4-node wins & strictly highest mean_phi_4; AND & MAJ < 50%
    h3_details = {}
    for r in RULES:
        c = mg[(1.0, 1.0, r)]
        w4 = c["unique_winners"].get("MNAI", 0)
        frac4 = w4 / c["pos_phi_states"] if c["pos_phi_states"] > 0 else 0.0
        h3_details[r] = {
            "unique_4node_wins": w4,
            "pos_phi_states": c["pos_phi_states"],
            "unique_4node_frac": frac4,
            "mean_phi_4": c["mean_phi_4"],
        }
    h3_ok = (
        h3_details["XOR"]["unique_4node_frac"] >= 0.50 - TIE_TOL
        and h3_details["XOR"]["mean_phi_4"] > h3_details["AND"]["mean_phi_4"]
        and h3_details["XOR"]["mean_phi_4"] > h3_details["MAJ"]["mean_phi_4"]
        and h3_details["AND"]["unique_4node_frac"] < 0.50
        and h3_details["MAJ"]["unique_4node_frac"] < 0.50
    )

    # H4: main-grid mean clamped Phi_4: XOR > AND > MAJ; (0,0) {M,N} 16/16 all rules; (0,1) XOR {M,N,I} 100% pos states
    rule_means = {
        r: float(np.mean([c["mean_phi_4"] for c in main_grid if c["rule"] == r]))
        for r in RULES
    }
    order_ok = rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"]
    manual_mn = {r: mg[(0.0, 0.0, r)]["unique_winners"].get("MN", 0) for r in RULES}
    manual_ok = all(v == 16 for v in manual_mn.values())
    c01_xor = mg[(0.0, 1.0, "XOR")]
    triad_wins = c01_xor["unique_winners"].get("MNI", 0)
    triad_ok = c01_xor["pos_phi_states"] > 0 and triad_wins == c01_xor["pos_phi_states"]
    h4_ok = order_ok and manual_ok and triad_ok

    # H5: Monotonic noise decay on 12 curves
    curves_ok = 0
    non_monotonic = []
    curve_summaries = {}
    for a, d in ANCHOR_CORNERS:
        for r in RULES:
            vals = [noise_map[(a, d, r, eps)]["mean_max_phi"] for eps in NOISE_VALS]
            mono = all(vals[i] >= vals[i + 1] - TIE_TOL for i in range(len(vals) - 1)) and vals[-1] <= TIE_TOL
            key = f"({a},{d},{r})"
            curve_summaries[key] = {"vals": vals, "monotonic": mono}
            if mono:
                curves_ok += 1
            else:
                non_monotonic.append({"curve": key, "vals": vals})
    h5_ok = curves_ok == len(ANCHOR_CORNERS) * len(RULES)

    # H6: >= 6 distinct PyPhi 4.0 defects reproduced
    h6_ok = audit["reproduced_count"] >= 6

    return {
        "H1": {"supported": h1_ok, "details": h1_details},
        "H2": {"supported": h2_ok, "details": h2_details},
        "H3": {"supported": h3_ok, "details": h3_details},
        "H4": {
            "supported": h4_ok,
            "rule_mean_phi_4": rule_means,
            "order_ok": order_ok,
            "manual_MN_wins": manual_mn,
            "manual_ok": manual_ok,
            "triad_01_XOR_MNI_wins": triad_wins,
            "triad_01_XOR_pos_states": c01_xor["pos_phi_states"],
            "triad_ok": triad_ok,
        },
        "H5": {
            "supported": h5_ok,
            "monotonic_curves": curves_ok,
            "total_curves": len(ANCHOR_CORNERS) * len(RULES),
            "non_monotonic": non_monotonic,
            "curves": curve_summaries,
        },
        "H6": {
            "supported": h6_ok,
            "reproduced_count": audit["reproduced_count"],
            "total_probes": audit["total_probes"],
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (<= 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification mode (< 45 s)")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))

    t_start = time.perf_counter()
    hash_before = pyphi_tree_hash()

    if args.quick:
        # Quick mode verifies the 4 anchor corners x 3 rules at eps=0.05 (12 cells), controls, and core PyPhi audit
        tasks = [(a, d, r, 0.05) for a, d in ANCHOR_CORNERS for r in RULES]
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(evaluate_cell, tasks))
        det_results = [evaluate_cell((1.0, 1.0, "AND", 0.0))]
        controls = run_controls(quick=True)
        audit = run_pyphi_audit(results, det_results, controls, quick=True)
        hash_after = pyphi_tree_hash()
        elapsed = time.perf_counter() - t_start

        rmap = {(r["a"], r["d"], r["rule"]): r for r in results}
        print(f"PYPHI_INTEGRITY: before={hash_before['combined_sha256'][:16]} after={hash_after['combined_sha256'][:16]} files={hash_after['py_file_count']} unchanged={hash_before['combined_sha256'] == hash_after['combined_sha256']}")
        print(f"C1_DECOUPLED_NULL: PASS={controls['C1_decoupled_null']['pass']} max_phi={controls['C1_decoupled_null']['max_clamped_phi']:.6f}")
        print(f"C2_RELABELING_ISO: PASS={controls['C2_relabeling_invariance']['tpm_isomorphism_pass']} raw_asym={controls['C2_relabeling_invariance']['raw_asym_count']} clamped_asym={controls['C2_relabeling_invariance']['clamped_asym_count']}")
        print(f"C3_EPS050_COLLAPSE: PASS={controls['C3_eps_050_collapse']['pass']} max_phi={controls['C3_eps_050_collapse']['max_clamped_phi']:.6f}")
        for r in RULES:
            c10 = rmap[(1.0, 0.0, r)]
            c11 = rmap[(1.0, 1.0, r)]
            c00 = rmap[(0.0, 0.0, r)]
            c01 = rmap[(0.0, 1.0, r)]
            print(
                f"ANCHOR {r}: (0,0) MN={c00['unique_winners'].get('MN',0)}/16 | "
                f"(1,0) AI={c10['unique_winners'].get('AI',0)}/16 M={c10['node_inclusion']['M']:.2f} N={c10['node_inclusion']['N']:.2f} | "
                f"(0,1) MNI={c01['unique_winners'].get('MNI',0)}/{c01['pos_phi_states']} | "
                f"(1,1) MNAI={c11['unique_winners'].get('MNAI',0)}/{c11['pos_phi_states']} phi4={c11['mean_phi_4']:.6f} M={c11['node_inclusion']['M']:.4f} N={c11['node_inclusion']['N']:.4f}"
            )
        print(f"PYPHI_AUDIT: reproduced={audit['reproduced_count']}/{audit['total_probes']}")
        print(f"QUICK_COMPLETE elapsed_sec={elapsed:.2f}")
        return

    # Full run: 75 main-grid cells + 48 additional noise cells + 12 deterministic eps=0.0 cells = 135 unique cells
    main_tasks = [(a, d, r, 0.05) for a in GRID_VALS for d in GRID_VALS for r in RULES]
    noise_extra_tasks = [
        (a, d, r, eps)
        for a, d in ANCHOR_CORNERS
        for r in RULES
        for eps in NOISE_VALS
        if eps != 0.05
    ]
    det_tasks = [(a, d, r, 0.0) for a, d in ANCHOR_CORNERS for r in RULES]
    all_tasks = main_tasks + noise_extra_tasks + det_tasks

    with ProcessPoolExecutor(max_workers=jobs) as ex:
        all_results = list(ex.map(evaluate_cell, all_tasks))

    main_grid = all_results[: len(main_tasks)]
    noise_extra = all_results[len(main_tasks) : len(main_tasks) + len(noise_extra_tasks)]
    det_results = all_results[len(main_tasks) + len(noise_extra_tasks) :]

    noise_map: dict[tuple[float, float, str, float], dict[str, Any]] = {}
    for r in main_grid:
        if (r["a"], r["d"]) in ANCHOR_CORNERS:
            noise_map[(r["a"], r["d"], r["rule"], r["eps"])] = r
    for r in noise_extra:
        noise_map[(r["a"], r["d"], r["rule"], r["eps"])] = r

    controls = run_controls(quick=False)
    audit = run_pyphi_audit(main_grid, det_results, controls, quick=False)
    verdicts = evaluate_hypotheses(main_grid, noise_map, audit)
    hash_after = pyphi_tree_hash()
    elapsed = time.perf_counter() - t_start

    out_dir = pathlib.Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    summary = {
        "study": "algorithmic_sovereign_debt_credit_rating_n4",
        "nodes": list(NODE_NAMES),
        "unique_cells": len(all_results),
        "total_sweep_sia_calls": sum(r["sia_calls"] for r in all_results),
        "elapsed_sec": round(elapsed, 2),
        "pyphi_integrity": {
            "before": hash_before,
            "after": hash_after,
            "unchanged": hash_before["combined_sha256"] == hash_after["combined_sha256"],
        },
        "controls": controls,
        "verdicts": verdicts,
        "main_grid": main_grid,
        "noise_extra": noise_extra,
        "det_corners": det_results,
    }

    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2))

    print(f"FULL_RUN_COMPLETE cells={len(all_results)} sia_calls={summary['total_sweep_sia_calls']} elapsed_sec={elapsed:.2f}")
    print(f"PYPHI_UNCHANGED={summary['pyphi_integrity']['unchanged']} sha256={hash_after['combined_sha256']}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{hk}: {'SUPPORTED' if verdicts[hk]['supported'] else 'REFUTED'}")


if __name__ == "__main__":
    main()
