#!/usr/bin/env python3
"""Run exact IIT-4.0 n=5 study: Algorithmic River-Basin Water Allocation & Compact Governance."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import pathlib
import pickle
import sys
import time
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import Network, Subsystem, convert, exceptions, partition
from pyphi.new_big_phi import NullPhiStructure, maximal_complex, sia
from pyphi.tpm import ExplicitTPM

STUDY_DIR = pathlib.Path(__file__).resolve().parent
if str(STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(STUDY_DIR))

from model import (
    ALL_STATES,
    MAIN_GRID_POINTS,
    N_NODES,
    NODE_LABELS,
    NOISE_ANCHORS,
    NOISE_LEVELS,
    RULES,
    TIE_TOL,
    build_tpm_and_cm,
    evaluate_network,
    permute_tpm_and_cm,
    pyphi_tree_sha256,
)

pyphi.config.PROGRESS_BARS = False


def _eval_task(args: tuple[float, float, str, float]) -> dict[str, Any]:
    g, f, rule, eps = args
    return evaluate_network(g, f, rule, eps)


def _phi5_chunk(args: tuple[float, float, str, float, int, int]) -> list[float]:
    g, f, rule, eps, start, end = args
    tpm, cm = build_tpm_and_cm(g, f, rule, eps)
    net = Network(tpm, cm=cm, node_labels=NODE_LABELS)
    return [max(0.0, float(sia(Subsystem(net, s, range(N_NODES))).phi)) for s in ALL_STATES[start:end]]


def run_controls(main_map: dict[tuple[float, float, str], dict[str, Any]], noise_map: dict[tuple[float, float, str, float], dict[str, Any]]) -> dict[str, Any]:
    # C1: Decoupled node A at g = 0.0
    c1_cells = []
    c1_pass = True
    for (g, f, rule), cell in sorted(main_map.items()):
        if g == 0.0:
            cm = np.array(cell["cm"])
            a_edges = int(cm[:, 2].sum() + cm[2, :].sum())
            ok = (a_edges == 0) and (cell["node_inclusion"]["A"] == 0.0) and (cell["mean_phi5_clamped"] == 0.0)
            c1_pass = c1_pass and ok
            c1_cells.append({
                "g": g, "f": f, "rule": rule,
                "A_edges": a_edges,
                "A_inclusion": cell["node_inclusion"]["A"],
                "mean_phi5_clamped": cell["mean_phi5_clamped"],
                "ok": ok,
            })

    # C2: U <-> D mirror symmetry and full reversal (4,3,2,1,0) on anchors
    swap_perm = (1, 0, 2, 3, 4)
    rev_perm = (4, 3, 2, 1, 0)
    c2_records = []
    c2_tpm_exact = True
    swap_breaks = []
    rev_breaks = []

    for g, f in NOISE_ANCHORS:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(g, f, rule, 0.05)
            tpm_swap, cm_swap = permute_tpm_and_cm(tpm, cm, swap_perm)
            tpm_rev, cm_rev = permute_tpm_and_cm(tpm, cm, rev_perm)
            tpm_diff = float(np.max(np.abs(tpm - tpm_swap)))
            if tpm_diff > 0.0:
                c2_tpm_exact = False

            net_orig = Network(tpm, cm=cm, node_labels=NODE_LABELS)
            net_swap = Network(tpm_swap, cm=cm_swap, node_labels=tuple(NODE_LABELS[i] for i in swap_perm))
            net_rev = Network(tpm_rev, cm=cm_rev, node_labels=tuple(NODE_LABELS[i] for i in rev_perm))

            max_swap_raw = 0.0
            max_swap_clamped = 0.0
            swap_mismatch = 0
            max_rev_raw = 0.0
            max_rev_clamped = 0.0
            rev_mismatch = 0

            for state in ALL_STATES:
                s_swap = tuple(state[i] for i in swap_perm)
                s_rev = tuple(state[i] for i in rev_perm)
                r0 = float(sia(Subsystem(net_orig, state, range(N_NODES))).phi)
                r_sw = float(sia(Subsystem(net_swap, s_swap, range(N_NODES))).phi)
                r_rv = float(sia(Subsystem(net_rev, s_rev, range(N_NODES))).phi)

                d_sw_raw = abs(r0 - r_sw)
                d_sw_cl = abs(max(0.0, r0) - max(0.0, r_sw))
                if d_sw_raw > max_swap_raw:
                    max_swap_raw = d_sw_raw
                if d_sw_cl > max_swap_clamped:
                    max_swap_clamped = d_sw_cl
                if d_sw_raw > 1e-9:
                    swap_mismatch += 1
                    swap_breaks.append({
                        "g": g, "f": f, "rule": rule,
                        "state": list(state), "phi_orig": r0, "phi_swap": r_sw, "abs_diff": d_sw_raw,
                    })

                d_rv_raw = abs(r0 - r_rv)
                d_rv_cl = abs(max(0.0, r0) - max(0.0, r_rv))
                if d_rv_raw > max_rev_raw:
                    max_rev_raw = d_rv_raw
                if d_rv_cl > max_rev_clamped:
                    max_rev_clamped = d_rv_cl
                if d_rv_raw > 1e-9:
                    rev_mismatch += 1
                    rev_breaks.append({
                        "g": g, "f": f, "rule": rule,
                        "state": list(state), "phi_orig": r0, "phi_rev": r_rv, "abs_diff": d_rv_raw,
                    })

            c2_records.append({
                "g": g, "f": f, "rule": rule,
                "max_tpm_swap_diff": tpm_diff,
                "swap_mismatches": swap_mismatch,
                "max_swap_raw_diff": max_swap_raw,
                "max_swap_clamped_diff": max_swap_clamped,
                "rev_mismatches": rev_mismatch,
                "max_rev_raw_diff": max_rev_raw,
                "max_rev_clamped_diff": max_rev_clamped,
            })

    # C3: eps = 0.50 collapse
    c3_cells = []
    c3_pass = True
    for (g, f, rule, eps), cell in sorted(noise_map.items()):
        if eps == 0.50:
            ok = (cell["mean_phi5_clamped"] == 0.0) and (cell["pos_states_any"] == 0)
            c3_pass = c3_pass and ok
            c3_cells.append({
                "g": g, "f": f, "rule": rule, "eps": eps,
                "mean_phi5_clamped": cell["mean_phi5_clamped"],
                "pos_states_any": cell["pos_states_any"],
                "ok": ok,
            })

    return {
        "C1_decoupled_A": {"passed": c1_pass, "cells_checked": len(c1_cells), "cells": c1_cells},
        "C2_permutation_symmetry": {
            "tpm_exact_invariant": c2_tpm_exact,
            "total_states_checked": len(c2_records) * 32,
            "swap_raw_mismatches": len(swap_breaks),
            "rev_raw_mismatches": len(rev_breaks),
            "max_swap_clamped_diff": max((r["max_swap_clamped_diff"] for r in c2_records), default=0.0),
            "max_rev_clamped_diff": max((r["max_rev_clamped_diff"] for r in c2_records), default=0.0),
            "records": c2_records,
            "swap_break_examples": swap_breaks[:10],
            "rev_break_examples": rev_breaks[:10],
        },
        "C3_noise_collapse": {"passed": c3_pass, "cells_checked": len(c3_cells), "cells": c3_cells},
    }


def run_pyphi_audit(
    all_cells: list[dict[str, Any]],
    main_map: dict[tuple[float, float, str], dict[str, Any]],
    controls: dict[str, Any],
) -> dict[str, Any]:
    issues: list[dict[str, Any]] = []

    # Probe 1: cm=None slowdown and drift on sparse n=5 networks
    probe_states = [(0, 0, 0, 0, 0), (1, 0, 1, 0, 1), (0, 1, 1, 1, 0), (1, 1, 1, 1, 1)]
    cm_none_results = []
    for (g, f, rule) in [(1.0, 0.0, "XOR"), (0.0, 0.0, "XOR")]:
        tpm, cm = build_tpm_and_cm(g, f, rule, 0.05)
        net_exp = Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_none = Network(tpm, cm=None, node_labels=NODE_LABELS)
        t0 = time.perf_counter()
        vals_exp = [float(sia(Subsystem(net_exp, s, range(N_NODES))).phi) for s in probe_states]
        dt_exp = time.perf_counter() - t0
        t1 = time.perf_counter()
        vals_none = [float(sia(Subsystem(net_none, s, range(N_NODES))).phi) for s in probe_states]
        dt_none = time.perf_counter() - t1
        max_drift = max(abs(a - b) for a, b in zip(vals_exp, vals_none))
        cm_none_results.append({
            "g": g, "f": f, "rule": rule,
            "explicit_edges": int(cm.sum()),
            "dt_explicit_s": round(dt_exp, 6),
            "dt_none_s": round(dt_none, 6),
            "slowdown_x": round(dt_none / max(dt_exp, 1e-9), 2),
            "max_abs_phi_drift": max_drift,
        })
    max_slowdown = max(r["slowdown_x"] for r in cm_none_results)
    issues.append({
        "id": "PYPHI-WB-01",
        "title": "Network(tpm, cm=None) defaults to all-ones 5x5 cm causing severe n=5 slowdown",
        "location": "pyphi/network.py (Network.__init__ cm default)",
        "reproduced": max_slowdown > 2.0,
        "max_slowdown_x": max_slowdown,
        "details": cm_none_results,
    })

    # Probe 2: Negative raw sia.phi values across sweep
    total_neg = sum(c["neg_sia_calls"] for c in all_cells)
    total_calls = sum(c["sia_calls"] for c in all_cells)
    worst_cell = min(all_cells, key=lambda c: c["min_raw_phi"])
    issues.append({
        "id": "PYPHI-WB-02",
        "title": "pyphi.new_big_phi.sia() returns negative raw phi values",
        "location": "pyphi/new_big_phi/__init__.py:297-413",
        "reproduced": total_neg > 0,
        "neg_sia_calls": total_neg,
        "total_sweep_sia_calls": total_calls,
        "min_raw_phi": worst_cell["min_raw_phi"],
        "worst_example": {
            "g": worst_cell["g"], "f": worst_cell["f"], "rule": worst_cell["rule"], "eps": worst_cell["eps"],
            **(worst_cell["min_raw_example"] or {}),
        },
    })

    # Probe 3: sbn2sbs -> sbs2sbn round-trip drift mutating infer_cm()
    mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    for (g, f, rule) in sorted(main_map.keys()):
        tpm, _ = build_tpm_and_cm(g, f, rule, 0.05)
        rt = convert.to_2dimensional(convert.sbs2sbn(convert.sbn2sbs(tpm)))
        drift = float(np.max(np.abs(tpm - rt)))
        if drift > max_rt_drift:
            max_rt_drift = drift
        cm_orig = ExplicitTPM(tpm).infer_cm()
        cm_rt = ExplicitTPM(rt).infer_cm()
        diff_edges = int(np.sum(cm_rt != cm_orig))
        if diff_edges > 0:
            mutated_nets += 1
            total_false_edges += diff_edges
    issues.append({
        "id": "PYPHI-WB-03",
        "title": "sbn2sbs -> sbs2sbn floating-point drift mutates ExplicitTPM.infer_cm()",
        "location": "pyphi/convert.py:218-391; pyphi/tpm.py:478-488",
        "reproduced": mutated_nets > 0,
        "mutated_networks": mutated_nets,
        "networks_tested": len(main_map),
        "total_false_edges": total_false_edges,
        "max_roundtrip_abs_drift": max_rt_drift,
    })

    # Probe 4: _cut_matrices(5, symmetric=True) yields asymmetric matrices
    mats = list(partition._cut_matrices(5, symmetric=True))
    asym_count = sum(1 for m in mats if not np.array_equal(m, m.T))
    issues.append({
        "id": "PYPHI-WB-04",
        "title": "partition._cut_matrices(5, symmetric=True) yields asymmetric cut matrices",
        "location": "pyphi/partition.py:721",
        "reproduced": asym_count > 0,
        "asymmetric_count": asym_count,
        "total_matrices": len(mats),
        "asymmetric_fraction": round(asym_count / max(len(mats), 1), 6),
    })

    # Probe 5: NullPhiStructure missing .node_indices on zero-Phi states
    tpm_zero, cm_zero = build_tpm_and_cm(1.0, 1.0, "XOR", 0.50)
    net_zero = Network(tpm_zero, cm=cm_zero, node_labels=NODE_LABELS)
    null_missing = 0
    for state in ALL_STATES:
        mc = maximal_complex(net_zero, state)
        if isinstance(mc, NullPhiStructure) and not hasattr(mc, "node_indices"):
            null_missing += 1
    issues.append({
        "id": "PYPHI-WB-05",
        "title": "NullPhiStructure returned by maximal_complex() lacks .node_indices attribute",
        "location": "pyphi/new_big_phi/__init__.py:519-526",
        "reproduced": null_missing > 0,
        "missing_count": null_missing,
        "states_tested": len(ALL_STATES),
    })

    # Probe 6: maximal_complex() singletons and U <-> D / reversal winner flips
    swap_perm = (1, 0, 2, 3, 4)
    singletons = 0
    swap_flips = 0
    mc_states_tested = 0
    flip_examples = []
    for g, f in NOISE_ANCHORS:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(g, f, rule, 0.05)
            tpm_sw, cm_sw = permute_tpm_and_cm(tpm, cm, swap_perm)
            net_o = Network(tpm, cm=cm, node_labels=NODE_LABELS)
            net_s = Network(tpm_sw, cm=cm_sw, node_labels=tuple(NODE_LABELS[i] for i in swap_perm))
            for state in ALL_STATES[:16]:  # 16 states x 6 networks = 96 states
                mc_states_tested += 1
                s_sw = tuple(state[i] for i in swap_perm)
                mc_o = maximal_complex(net_o, state)
                mc_s = maximal_complex(net_s, s_sw)
                nodes_o = tuple(sorted(mc_o.node_indices)) if hasattr(mc_o, "node_indices") else ()
                nodes_s_mapped = tuple(sorted(swap_perm[i] for i in mc_s.node_indices)) if hasattr(mc_s, "node_indices") else ()
                if len(nodes_o) == 1:
                    singletons += 1
                if nodes_o != nodes_s_mapped:
                    swap_flips += 1
                    if len(flip_examples) < 5:
                        flip_examples.append({
                            "g": g, "f": f, "rule": rule, "state": list(state),
                            "orig_nodes": list(nodes_o), "swap_mapped_nodes": list(nodes_s_mapped),
                        })
    issues.append({
        "id": "PYPHI-WB-06",
        "title": "maximal_complex() returns 1-node singletons and/or flips winners under U<->D symmetry",
        "location": "pyphi/new_big_phi/__init__.py:578-582",
        "reproduced": (singletons > 0) or (swap_flips > 0) or (controls["C2_permutation_symmetry"]["swap_raw_mismatches"] > 0),
        "singletons": singletons,
        "mc_swap_winner_flips": swap_flips,
        "mc_states_tested": mc_states_tested,
        "sia_c2_swap_raw_mismatches": controls["C2_permutation_symmetry"]["swap_raw_mismatches"],
        "sia_c2_rev_raw_mismatches": controls["C2_permutation_symmetry"]["rev_raw_mismatches"],
        "flip_examples": flip_examples,
    })

    # Probe 7: conditionally_independent() ValueError on valid state-by-node TPM
    tpm_ci, _ = build_tpm_and_cm(1.0, 1.0, "XOR", 0.05)
    ci_error = None
    try:
        ExplicitTPM(tpm_ci).conditionally_independent()
    except Exception as exc:
        ci_error = f"{type(exc).__name__}: {exc}"
    issues.append({
        "id": "PYPHI-WB-07",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPM",
        "location": "pyphi/tpm.py:329-347",
        "reproduced": ci_error is not None,
        "error": ci_error,
    })

    # Probe 8: StateUnreachableError pickle message doubling
    err_orig = exceptions.StateUnreachableError((0, 0, 0, 0, 0))
    err_rt = pickle.loads(pickle.dumps(err_orig))
    issues.append({
        "id": "PYPHI-WB-08",
        "title": "StateUnreachableError doubles its error message upon pickle round-trip",
        "location": "pyphi/exceptions.py:13-19",
        "reproduced": str(err_rt) != str(err_orig),
        "original_str": str(err_orig),
        "unpickled_str": str(err_rt),
    })

    reproduced_count = sum(1 for item in issues if item["reproduced"])
    return {
        "reproduced_count": reproduced_count,
        "total_probes": len(issues),
        "issues": issues,
    }


def evaluate_hypotheses(
    main_map: dict[tuple[float, float, str], dict[str, Any]],
    noise_map: dict[tuple[float, float, str, float], dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    # H1: (1.0, 0.0) lock-in
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        c = main_map[(1.0, 0.0, rule)]
        ok = (
            c["unique_AB_rate"] >= 0.80
            and c["node_inclusion"]["U"] == 0.0
            and c["node_inclusion"]["D"] == 0.0
            and c["node_inclusion"]["E"] == 0.0
            and c["mean_phi5_clamped"] == 0.0
        )
        h1_ok = h1_ok and ok
        h1_details[rule] = {
            "unique_AB_rate": c["unique_AB_rate"],
            "U": c["node_inclusion"]["U"],
            "D": c["node_inclusion"]["D"],
            "E": c["node_inclusion"]["E"],
            "mean_phi5_clamped": c["mean_phi5_clamped"],
            "ok": ok,
        }

    # H2: (1.0, 1.0) stakeholder recovery >= 50% for U, D, E across all 3 rules
    h2_details = {}
    h2_ok = True
    for rule in RULES:
        c = main_map[(1.0, 1.0, rule)]
        ok = (
            c["node_inclusion"]["U"] >= 0.50
            and c["node_inclusion"]["D"] >= 0.50
            and c["node_inclusion"]["E"] >= 0.50
        )
        h2_ok = h2_ok and ok
        h2_details[rule] = {
            "U": c["node_inclusion"]["U"],
            "D": c["node_inclusion"]["D"],
            "E": c["node_inclusion"]["E"],
            "unique_5node_rate": c["unique_5node_rate"],
            "mean_phi5_clamped": c["mean_phi5_clamped"],
            "ok": ok,
        }

    # H3: g=0.0 boundary + XOR 5-node integration > 0.05 & higher unique 5-node rate at (1.0, 1.0) and (0.5, 1.0)
    g0_ok = all(
        main_map[(0.0, f, rule)]["node_inclusion"]["A"] == 0.0
        and main_map[(0.0, f, rule)]["mean_phi5_clamped"] == 0.0
        for f in (0.0, 0.5, 1.0)
        for rule in RULES
    )
    h3_anchors = {}
    h3_anchors_ok = True
    for anchor in NOISE_ANCHORS:
        g, f = anchor
        c_xor = main_map[(g, f, "XOR")]
        c_and = main_map[(g, f, "AND")]
        c_maj = main_map[(g, f, "MAJ")]
        ok = (
            c_xor["mean_phi5_clamped"] > 0.05
            and c_xor["unique_5node_rate"] > c_and["unique_5node_rate"]
            and c_xor["unique_5node_rate"] > c_maj["unique_5node_rate"]
        )
        h3_anchors_ok = h3_anchors_ok and ok
        h3_anchors[f"({g},{f})"] = {
            "XOR_phi5": c_xor["mean_phi5_clamped"],
            "AND_phi5": c_and["mean_phi5_clamped"],
            "MAJ_phi5": c_maj["mean_phi5_clamped"],
            "XOR_u5": c_xor["unique_5node_rate"],
            "AND_u5": c_and["unique_5node_rate"],
            "MAJ_u5": c_maj["unique_5node_rate"],
            "ok": ok,
        }

    # H4: Main-grid mean clamped Phi_5 strictly orders XOR > AND > MAJ
    rule_means = {
        rule: float(np.mean([main_map[(g, f, rule)]["mean_phi5_clamped"] for g, f in MAIN_GRID_POINTS]))
        for rule in RULES
    }
    h4_ok = rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"]

    # H5: Monotonic noise decay across all 6 anchor x rule curves to 0.0 at eps = 0.50
    h5_curves = {}
    h5_ok = True
    for g, f in NOISE_ANCHORS:
        for rule in RULES:
            vals = [noise_map[(g, f, rule, eps)]["mean_phi5_clamped"] for eps in NOISE_LEVELS]
            mono = all(vals[i] >= vals[i + 1] - 1e-9 for i in range(len(vals) - 1)) and vals[-1] == 0.0
            h5_ok = h5_ok and mono
            h5_curves[f"({g},{f})_{rule}"] = {"values": vals, "monotonic_to_zero": mono}

    # H6: >= 6 reproduced PyPhi 4.0 upstream defects
    h6_ok = audit["reproduced_count"] >= 6

    return {
        "H1": {"verdict": "supported" if h1_ok else "refuted", "details": h1_details},
        "H2": {"verdict": "supported" if h2_ok else "refuted", "details": h2_details},
        "H3": {"verdict": "supported" if (g0_ok and h3_anchors_ok) else "refuted", "g0_ok": g0_ok, "anchors": h3_anchors},
        "H4": {"verdict": "supported" if h4_ok else "refuted", "main_grid_mean_phi5": rule_means},
        "H5": {"verdict": "supported" if h5_ok else "refuted", "curves": h5_curves},
        "H6": {"verdict": "supported" if h6_ok else "refuted", "reproduced_count": audit["reproduced_count"], "total_probes": audit["total_probes"]},
    }


def run_quick() -> None:
    """Fast deterministic CI check (< 45 s) reproducing key exact n=5 published anchors."""
    t0 = time.perf_counter()
    full_anchors = [
        (1.0, 0.0, "XOR", 0.05),
        (1.0, 0.0, "AND", 0.05),
        (1.0, 0.0, "MAJ", 0.05),
        (0.0, 0.0, "XOR", 0.05),
        (1.0, 1.0, "XOR", 0.50),
    ]
    with concurrent.futures.ProcessPoolExecutor(max_workers=2) as ex:
        results = list(ex.map(_eval_task, full_anchors))
    for c in results:
        inc = c["node_inclusion"]
        print(
            f"g={c['g']:.2f} f={c['f']:.2f} rule={c['rule']} eps={c['eps']:.2f} "
            f"phi5={c['mean_phi5_clamped']:.6f} u5={c['unique_5node_rate']:.4f} "
            f"uAB={c['unique_AB_rate']:.4f} U={inc['U']:.4f} D={inc['D']:.4f} "
            f"A={inc['A']:.4f} B={inc['B']:.4f} E={inc['E']:.4f}"
        )
    # Exact 32-state whole-system Phi_5 on (1.0, 1.0, XOR, 0.05) in parallel (2 workers)
    with concurrent.futures.ProcessPoolExecutor(max_workers=2) as ex:
        chunks = [(1.0, 1.0, "XOR", 0.05, 0, 16), (1.0, 1.0, "XOR", 0.05, 16, 32)]
        phi5_vals = [v for part in ex.map(_phi5_chunk, chunks) for v in part]
    print(f"g=1.00 f=1.00 rule=XOR eps=0.05 whole_system_phi5={np.mean(phi5_vals):.6f} pos_states={sum(p > TIE_TOL for p in phi5_vals)}/32")
    mats = list(partition._cut_matrices(5, symmetric=True))
    asym = sum(1 for m in mats if not np.array_equal(m, m.T))
    print(f"audit cut_matrices_n5_asym={asym}/{len(mats)} elapsed={time.perf_counter() - t0:.2f}s")


def main() -> None:
    parser = argparse.ArgumentParser(description="Algorithmic River-Basin Water Allocation (n=5) exact IIT-4.0 study")
    parser.add_argument("--quick", action="store_true", help="Run fast deterministic CI verification subset")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = parser.parse_args()

    if args.quick:
        run_quick()
        return

    jobs = max(1, min(2, args.jobs))
    t0 = time.perf_counter()
    sha_before = pyphi_tree_sha256()

    # Build deduplicated list of unique (g, f, rule, eps) networks
    tasks: list[tuple[float, float, str, float]] = []
    seen = set()
    for g, f in MAIN_GRID_POINTS:
        for rule in RULES:
            key = (g, f, rule, 0.05)
            if key not in seen:
                seen.add(key)
                tasks.append(key)
    for g, f in NOISE_ANCHORS:
        for rule in RULES:
            for eps in NOISE_LEVELS:
                key = (g, f, rule, eps)
                if key not in seen:
                    seen.add(key)
                    tasks.append(key)

    print(f"Running {len(tasks)} unique exact n=5 networks ({len(tasks) * 832} sia calls) with --jobs {jobs}...", flush=True)
    with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
        results = list(ex.map(_eval_task, tasks))

    by_key = {(r["g"], r["f"], r["rule"], r["eps"]): r for r in results}
    main_map = {(g, f, rule): by_key[(g, f, rule, 0.05)] for g, f in MAIN_GRID_POINTS for rule in RULES}
    noise_map = {
        (g, f, rule, eps): by_key[(g, f, rule, eps)]
        for g, f in NOISE_ANCHORS
        for rule in RULES
        for eps in NOISE_LEVELS
    }

    print("Running controls C1-C3...", flush=True)
    controls = run_controls(main_map, noise_map)

    print("Running PyPhi 4.0 upstream audit...", flush=True)
    audit = run_pyphi_audit(results, main_map, controls)

    hypotheses = evaluate_hypotheses(main_map, noise_map, audit)
    sha_after = pyphi_tree_sha256()
    elapsed = time.perf_counter() - t0

    results_dir = STUDY_DIR / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    # Strip per-state raw list from summary to keep JSON compact and clean
    compact_cells = [{k: v for k, v in r.items() if k != "phi5_raw_by_state"} for r in results]
    summary = {
        "study": "algorithmic_water_basin_allocation_n5",
        "n_nodes": N_NODES,
        "node_labels": list(NODE_LABELS),
        "unique_networks": len(results),
        "total_sweep_sia_calls": sum(r["sia_calls"] for r in results),
        "elapsed_seconds": round(elapsed, 2),
        "pyphi_integrity": {
            "before": sha_before,
            "after": sha_after,
            "unchanged": sha_before["sha256"] == sha_after["sha256"],
        },
        "hypotheses": hypotheses,
        "controls": controls,
        "cells": compact_cells,
    }

    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (results_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"Done in {elapsed:.2f}s. PyPhi SHA unchanged: {summary['pyphi_integrity']['unchanged']}")
    for hk, hv in hypotheses.items():
        print(f"  {hk}: {hv['verdict']}")
    print(f"  Controls: C1={controls['C1_decoupled_A']['passed']} C2_tpm={controls['C2_permutation_symmetry']['tpm_exact_invariant']} C3={controls['C3_noise_collapse']['passed']}")
    print(f"  Audit reproduced: {audit['reproduced_count']}/{audit['total_probes']}")


if __name__ == "__main__":
    main()
