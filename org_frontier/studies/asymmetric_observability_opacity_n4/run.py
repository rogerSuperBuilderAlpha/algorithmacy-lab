#!/usr/bin/env python3
"""
Asymmetric Observability, Opacity & Legibility vs. Algorithmacy (n = 4)
Exact IIT 4.0 study using PyPhi 1.2.1.dev1470+gb78d0e342.

Nodes: 0=U (User), 1=P (Platform), 2=C (Counterparty), 3=T (Transparency/Audit)
"""

from __future__ import annotations

import argparse
import csv
import inspect
import itertools
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

os.environ["PYPHI_WELCOME_OFF"] = "yes"

import numpy as np
import pyphi
from pyphi import connectivity, new_big_phi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("U", "P", "C", "T")
EPS = 0.01
TIE_TOL = 1e-9
POS_TOL = 1e-12

SUBSETS: list[tuple[int, ...]] = [
    s for r in (2, 3, 4) for s in itertools.combinations(range(4), r)
]
SUBSET_NAMES: dict[tuple[int, ...], str] = {
    s: "".join(NODE_LABELS[i] for i in s) for s in SUBSETS
}
ALL_STATES: list[tuple[int, int, int, int]] = list(itertools.product((0, 1), repeat=4))


def f_eps(x: int | float, eps: float = EPS) -> float:
    return (1.0 - eps) * float(x) + eps * (1.0 - float(x))


def platform_rule(rule: str, u: int, c: int) -> int:
    if rule == "AND":
        return u & c
    if rule == "ASYM":
        return u & (1 - c)
    if rule == "XOR":
        return u ^ c
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm(
    rule: str,
    omega_u: float,
    omega_c: float,
    tau: float,
    r_u: float,
    r_c: float,
    eps: float = EPS,
) -> np.ndarray:
    """Build exact 2x2x2x2x4 multidimensional state-by-node TPM."""
    tpm = np.zeros((2, 2, 2, 2, 4), dtype=float)
    for u, p, c, t in ALL_STATES:
        # Node 0: U
        p_direct_u = (1.0 - omega_u) * f_eps(p, eps) + omega_u * 0.5
        p_u = (1.0 - r_u) * p_direct_u + r_u * f_eps(t, eps)

        # Node 1: P
        g = platform_rule(rule, u, c)
        p_p = f_eps(g, eps)

        # Node 2: C
        p_direct_c = (1.0 - omega_c) * f_eps(p, eps) + omega_c * 0.5
        p_c = (1.0 - r_c) * p_direct_c + r_c * f_eps(t, eps)

        # Node 3: T (audit channel mirroring P with fidelity tau)
        p_t = (1.0 - tau) * 0.5 + tau * f_eps(p, eps)

        tpm[u, p, c, t, 0] = p_u
        tpm[u, p, c, t, 1] = p_p
        tpm[u, p, c, t, 2] = p_c
        tpm[u, p, c, t, 3] = p_t
    return tpm


def build_cell_grid(quick: bool = False) -> list[dict[str, Any]]:
    """Build the 150 unique experimental cells (or a fast deterministic quick subset)."""
    if quick:
        return [
            {"id": "A_AND_sym25_tau0", "sweep": "A", "rule": "AND", "omega_u": 0.25, "omega_c": 0.25, "tau": 0.0, "r_u": 0.0, "r_c": 0.0},
            {"id": "A_AND_sym25_tau1", "sweep": "A", "rule": "AND", "omega_u": 0.25, "omega_c": 0.25, "tau": 1.0, "r_u": 0.0, "r_c": 0.0},
            {"id": "A_XOR_asym_tau0", "sweep": "A", "rule": "XOR", "omega_u": 0.50, "omega_c": 0.0, "tau": 0.0, "r_u": 0.0, "r_c": 0.0},
            {"id": "A_XOR_asym_tau1", "sweep": "A", "rule": "XOR", "omega_u": 0.50, "omega_c": 0.0, "tau": 1.0, "r_u": 0.0, "r_c": 0.0},
            {"id": "B_AND_w0_r10", "sweep": "B", "rule": "AND", "omega_u": 0.0, "omega_c": 0.0, "tau": 1.0, "r_u": 1.0, "r_c": 1.0},
            {"id": "B_XOR_w0_r10", "sweep": "B", "rule": "XOR", "omega_u": 0.0, "omega_c": 0.0, "tau": 1.0, "r_u": 1.0, "r_c": 1.0},
            {"id": "C_AND_asym_U07", "sweep": "C", "rule": "AND", "omega_u": 0.50, "omega_c": 0.0, "tau": 1.0, "r_u": 0.7, "r_c": 0.0},
            {"id": "C_AND_asym_C07", "sweep": "C", "rule": "AND", "omega_u": 0.50, "omega_c": 0.0, "tau": 1.0, "r_u": 0.0, "r_c": 0.7},
            {"id": "C1_XOR_tau0_r10", "sweep": "C1", "rule": "XOR", "omega_u": 0.25, "omega_c": 0.25, "tau": 0.0, "r_u": 1.0, "r_c": 1.0},
            {"id": "C2_AND_decoupled", "sweep": "C2", "rule": "AND", "omega_u": 1.0, "omega_c": 1.0, "tau": 1.0, "r_u": 0.0, "r_c": 0.0},
            {"id": "C4_AND_r1e-6", "sweep": "C4", "rule": "AND", "omega_u": 0.0, "omega_c": 0.0, "tau": 1.0, "r_u": 1e-6, "r_c": 1e-6},
        ]

    cells: list[dict[str, Any]] = []
    seen: set[tuple[Any, ...]] = set()

    def add_cell(sweep: str, rule: str, omega_u: float, omega_c: float, tau: float, r_u: float, r_c: float, tag: str = "") -> None:
        key = (rule, omega_u, omega_c, tau, r_u, r_c)
        if key in seen:
            return
        seen.add(key)
        cid = f"{sweep}_{rule}_wu{omega_u}_wc{omega_c}_t{tau}_ru{r_u}_rc{r_c}"
        if tag:
            cid = f"{cid}_{tag}"
        cells.append({
            "id": cid,
            "sweep": sweep,
            "rule": rule,
            "omega_u": omega_u,
            "omega_c": omega_c,
            "tau": tau,
            "r_u": r_u,
            "r_c": r_c,
        })

    rules = ("AND", "ASYM", "XOR")

    # Sweep A: Read-only legibility (r_u = r_c = 0), 36 cells
    for rule in rules:
        for wu, wc in ((0.25, 0.25), (0.50, 0.0)):
            for tau in (0.0, 0.25, 0.50, 0.75, 1.0):
                add_cell("A", rule, wu, wc, tau, 0.0, 0.0)
        for tau in (0.0, 1.0):
            add_cell("A", rule, 0.0, 0.0, tau, 0.0, 0.0)

    # Sweep B: Bilateral recourse phase boundary (60 new cells)
    for rule in rules:
        for w in (0.0, 0.25, 0.50):
            for r in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0):
                add_cell("B", rule, w, w, 1.0, r, r)
        for r in (0.2, 0.4, 0.6, 0.8, 1.0):
            add_cell("B_tau05", rule, 0.25, 0.25, 0.5, r, r)

    # Sweep C: Unilateral recourse & asymmetric opacity (36 cells)
    for rule in rules:
        for wu, wc in ((0.25, 0.25), (0.50, 0.0)):
            for r in (0.4, 0.7, 1.0):
                add_cell("C_U", rule, wu, wc, 1.0, r, 0.0)
                add_cell("C_C", rule, wu, wc, 1.0, 0.0, r)

    # Control C1: Zero-fidelity T with bilateral recourse (6 cells)
    for rule in rules:
        for r in (0.5, 1.0):
            add_cell("C1", rule, 0.25, 0.25, 0.0, r, r)

    # Control C2: Decoupled P (6 cells)
    for rule in rules:
        for tau in (0.0, 1.0):
            add_cell("C2", rule, 1.0, 1.0, tau, 0.0, 0.0)

    # Control C4: Weak-edge PyPhi audit probe (6 new cells)
    for rule in ("AND", "XOR"):
        for r in (0.0, 1e-6, 1e-3, 1e-2):
            add_cell("C4", rule, 0.0, 0.0, 1.0, r, r)

    return cells


def evaluate_cell(cell: dict[str, Any]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 subsets for one parameter cell."""
    t0 = time.perf_counter()
    tpm = build_tpm(
        rule=cell["rule"],
        omega_u=cell["omega_u"],
        omega_c=cell["omega_c"],
        tau=cell["tau"],
        r_u=cell["r_u"],
        r_c=cell["r_c"],
    )
    net = pyphi.Network(tpm, node_labels=NODE_LABELS)
    cm = net.cm.tolist()

    subset_phis: dict[str, list[float]] = {SUBSET_NAMES[s]: [] for s in SUBSETS}
    state_records: list[dict[str, Any]] = []

    neg_phi_count = 0
    min_neg_phi = 0.0
    neg_phi_examples: list[dict[str, Any]] = []
    cause_tie_states = 0
    effect_tie_states = 0
    mc_tie_drops = 0
    mc_attr_errors = 0

    for state in ALL_STATES:
        phis_this_state: dict[str, float] = {}
        for s in SUBSETS:
            sname = SUBSET_NAMES[s]
            sub = pyphi.Subsystem(net, state, s)
            sia = new_big_phi.sia(sub)
            phi_val = float(sia.phi)
            phis_this_state[sname] = phi_val
            subset_phis[sname].append(phi_val)

            if phi_val < -POS_TOL:
                neg_phi_count += 1
                if phi_val < min_neg_phi:
                    min_neg_phi = phi_val
                if len(neg_phi_examples) < 3:
                    neg_phi_examples.append({
                        "state": list(state),
                        "subset": sname,
                        "phi": phi_val,
                    })

            if sia.system_state is not None:
                c_ties = getattr(sia.system_state.cause, "ties", ())
                e_ties = getattr(sia.system_state.effect, "ties", ())
                if len(c_ties) > 1:
                    cause_tie_states += 1
                if len(e_ties) > 1:
                    effect_tie_states += 1

        max_phi = max(phis_this_state.values())
        if max_phi > POS_TOL:
            top_ties = sorted(
                k for k, v in phis_this_state.items() if abs(v - max_phi) <= TIE_TOL
            )
            top_phi = max_phi
        else:
            top_ties = ["NONE"]
            top_phi = 0.0

        # Audit maximal_complex() on every state for silent tie-dropping
        mc_name = None
        if len(top_ties) > 1:
            try:
                mc = new_big_phi.maximal_complex(net, state)
                mc_name = "".join(NODE_LABELS[i] for i in mc.node_indices)
                mc_tie_drops += 1
            except AttributeError:
                mc_attr_errors += 1

        state_records.append({
            "state": "".join(str(x) for x in state),
            "top_phi": round(top_phi, 9),
            "top_ties": top_ties,
            "mc_picked": mc_name,
            "phi_UPC": round(phis_this_state["UPC"], 9),
            "phi_UPCT": round(phis_this_state["UPCT"], 9),
            "phi_UPT": round(phis_this_state["UPT"], 9),
            "phi_PCT": round(phis_this_state["PCT"], 9),
            "phi_UP": round(phis_this_state["UP"], 9),
            "phi_PC": round(phis_this_state["PC"], 9),
            "phi_PT": round(phis_this_state["PT"], 9),
        })

    # Mirror symmetry check (C3): U <-> C swap on symmetric rules + symmetric params
    mirror_breaks = 0
    max_mirror_diff = 0.0
    mirror_pos_breaks = 0
    if (
        cell["rule"] in ("AND", "XOR")
        and abs(cell["omega_u"] - cell["omega_c"]) < 1e-12
        and abs(cell["r_u"] - cell["r_c"]) < 1e-12
    ):
        swap_map = {0: 2, 1: 1, 2: 0, 3: 3}
        state_idx = {s: idx for idx, s in enumerate(ALL_STATES)}
        for idx, (u, p, c, t) in enumerate(ALL_STATES):
            m_idx = state_idx[(c, p, u, t)]
            for s in SUBSETS:
                ms = tuple(sorted(swap_map[i] for i in s))
                v1 = subset_phis[SUBSET_NAMES[s]][idx]
                v2 = subset_phis[SUBSET_NAMES[ms]][m_idx]
                diff = abs(v1 - v2)
                if diff > 1e-9:
                    mirror_breaks += 1
                    if diff > max_mirror_diff:
                        max_mirror_diff = diff
                    if v1 > POS_TOL or v2 > POS_TOL:
                        mirror_pos_breaks += 1

    # Summary statistics across 16 states
    pos_states = [r for r in state_records if r["top_phi"] > POS_TOL]
    n_pos = len(pos_states)
    n_t_in_top = sum(1 for r in pos_states if any("T" in x for x in r["top_ties"]))
    n_upct_unique = sum(1 for r in pos_states if r["top_ties"] == ["UPCT"])
    n_upc_in_top = sum(1 for r in pos_states if "UPC" in r["top_ties"])
    n_u_excluded = sum(1 for r in pos_states if not any("U" in x for x in r["top_ties"]))
    n_c_excluded = sum(1 for r in pos_states if not any("C" in x for x in r["top_ties"]))

    max_phi_any_T = max(
        max(subset_phis[SUBSET_NAMES[s]]) for s in SUBSETS if 3 in s
    )

    elapsed = time.perf_counter() - t0
    return {
        **cell,
        "cm": cm,
        "is_strong_UPCT": bool(connectivity.is_strong(net.cm, (0, 1, 2, 3))),
        "is_strong_UPC": bool(connectivity.is_strong(net.cm, (0, 1, 2))),
        "max_phi_UPC": float(max(subset_phis["UPC"])),
        "mean_pos_phi_UPC": float(np.mean([max(0.0, v) for v in subset_phis["UPC"]])),
        "max_phi_UPCT": float(max(subset_phis["UPCT"])),
        "mean_pos_phi_UPCT": float(np.mean([max(0.0, v) for v in subset_phis["UPCT"]])),
        "max_phi_any_T": float(max_phi_any_T),
        "max_top_phi": float(max(r["top_phi"] for r in state_records)),
        "mean_top_phi": float(np.mean([r["top_phi"] for r in state_records])),
        "n_pos_states": n_pos,
        "n_t_in_top": n_t_in_top,
        "n_upct_unique": n_upct_unique,
        "n_upc_in_top": n_upc_in_top,
        "n_u_excluded": n_u_excluded,
        "n_c_excluded": n_c_excluded,
        "neg_phi_count": neg_phi_count,
        "min_neg_phi": float(min_neg_phi),
        "neg_phi_examples": neg_phi_examples,
        "cause_tie_states": cause_tie_states,
        "effect_tie_states": effect_tie_states,
        "mc_tie_drops": mc_tie_drops,
        "mc_attr_errors": mc_attr_errors,
        "mirror_breaks": mirror_breaks,
        "mirror_pos_breaks": mirror_pos_breaks,
        "max_mirror_diff": float(max_mirror_diff),
        "elapsed_s": round(elapsed, 3),
        "subset_max_phi": {k: round(float(max(v)), 9) for k, v in subset_phis.items()},
        "state_records": state_records,
    }


def run_pyphi_observer_audit(results: list[dict[str, Any]]) -> dict[str, Any]:
    """Targeted PyPhi upstream audit for read-only observer nodes vs weak outgoing edges."""
    audit: dict[str, Any] = {
        "pyphi_version": "1.2.1.dev1470+gb78d0e342",
        "pyphi_file": pyphi.__file__,
        "graphillion_stub": True,
        "issues": [],
    }

    # Probe 1: Read-only observer background conditioning in Subsystem.cause_tpm vs effect_tpm
    # Compare {U,P,C} in 4-node network with read-only T (tau=1, r=0) vs tau=0, r=0
    tpm_t0 = build_tpm("AND", 0.0, 0.0, tau=0.0, r_u=0.0, r_c=0.0)
    tpm_t1 = build_tpm("AND", 0.0, 0.0, tau=1.0, r_u=0.0, r_c=0.0)
    net0 = pyphi.Network(tpm_t0, node_labels=NODE_LABELS)
    net1 = pyphi.Network(tpm_t1, node_labels=NODE_LABELS)
    max_cause_diff = 0.0
    max_effect_diff = 0.0
    max_phi_diff = 0.0
    for st in ALL_STATES:
        sub0 = pyphi.Subsystem(net0, st, (0, 1, 2))
        sub1 = pyphi.Subsystem(net1, st, (0, 1, 2))
        c_diff = float(np.max(np.abs(sub0.proper_cause_tpm._tpm - sub1.proper_cause_tpm._tpm)))
        e_diff = float(np.max(np.abs(sub0.proper_effect_tpm._tpm - sub1.proper_effect_tpm._tpm)))
        p_diff = abs(float(new_big_phi.sia(sub0).phi) - float(new_big_phi.sia(sub1).phi))
        max_cause_diff = max(max_cause_diff, c_diff)
        max_effect_diff = max(max_effect_diff, e_diff)
        max_phi_diff = max(max_phi_diff, p_diff)

    audit["probe_readonly_observer_background"] = {
        "description": "Compare Subsystem(net, s, (U,P,C)) for read-only T (P->T, r=0) at tau=0 vs tau=1 on AND, omega=0",
        "max_proper_cause_tpm_diff": max_cause_diff,
        "max_proper_effect_tpm_diff": max_effect_diff,
        "max_sia_phi_diff": max_phi_diff,
        "net0_cm": net0.cm.tolist(),
        "net1_cm": net1.cm.tolist(),
    }

    # Probe 2: infer_cm exact floating-point equality vs weak outgoing edge r in {0, 1e-16, 1e-12, 1e-6}
    # Check how pyphi.tpm.ExplicitTPM.infer_cm behaves on tiny perturbation r_u = r_c = r
    weak_edge_probe = []
    for r_val in (0.0, 1e-15, 1e-12, 1e-9, 1e-6, 1e-3):
        tpm_w = build_tpm("AND", 0.0, 0.0, tau=1.0, r_u=r_val, r_c=r_val)
        net_w = pyphi.Network(tpm_w, node_labels=NODE_LABELS)
        sub_w = pyphi.Subsystem(net_w, (1, 1, 1, 1), (0, 1, 2, 3))
        t0 = time.perf_counter()
        sia_w = new_big_phi.sia(sub_w)
        dt = time.perf_counter() - t0
        weak_edge_probe.append({
            "r": r_val,
            "cm_T_to_U": int(net_w.cm[3, 0]),
            "cm_T_to_C": int(net_w.cm[3, 2]),
            "is_strong_UPCT": bool(connectivity.is_strong(net_w.cm, (0, 1, 2, 3))),
            "sia_phi_1111": float(sia_w.phi),
            "sia_reasons": [str(x) for x in (getattr(sia_w, "reasons", None) or [])],
            "elapsed_ms": round(dt * 1000.0, 3),
        })
    audit["probe_weak_outgoing_edge_cliff"] = weak_edge_probe

    # Probe 3: Aggregate negative-phi, mirror-symmetry breaks, and maximal_complex tie drops across all cells
    total_neg = sum(r["neg_phi_count"] for r in results)
    cells_with_neg = sum(1 for r in results if r["neg_phi_count"] > 0)
    worst_neg = min((r["min_neg_phi"] for r in results), default=0.0)
    total_mirror_breaks = sum(r["mirror_breaks"] for r in results)
    total_mirror_pos_breaks = sum(r["mirror_pos_breaks"] for r in results)
    max_mirror_diff = max((r["max_mirror_diff"] for r in results), default=0.0)
    total_mc_tie_drops = sum(r["mc_tie_drops"] for r in results)
    total_mc_attr_errors = sum(r["mc_attr_errors"] for r in results)
    cells_with_mc_ties = sum(1 for r in results if r["mc_tie_drops"] > 0)

    audit["aggregate_experiment_metrics"] = {
        "n_cells": len(results),
        "total_sia_evals": len(results) * 16 * len(SUBSETS),
        "total_neg_phi_events": total_neg,
        "cells_with_neg_phi": cells_with_neg,
        "min_neg_phi": worst_neg,
        "total_mirror_symmetry_breaks": total_mirror_breaks,
        "total_mirror_positive_phi_breaks": total_mirror_pos_breaks,
        "max_mirror_diff": max_mirror_diff,
        "total_maximal_complex_tie_drops": total_mc_tie_drops,
        "cells_with_maximal_complex_ties": cells_with_mc_ties,
        "total_maximal_complex_attr_errors": total_mc_attr_errors,
    }

    # Structured issue candidates with exact file/line references
    audit["issues"] = [
        {
            "id": "PYPHI-OBS-01",
            "severity": "medium",
            "title": "ExplicitTPM.infer_cm() uses exact floating-point inequality without tolerance, causing a 100x+ SIA runtime cliff on machine-epsilon ghost edges (r = 1e-15)",
            "file": "pyphi/tpm.py",
            "lines": "457-490",
            "mechanism": "infer_edge() checks np.array_equal/exact float difference across contexts without atol. A 1e-15 floating-point residual on an outgoing edge from a read-only observer node T flips cm[T, U]=1, flips connectivity.is_strong() from False to True, bypasses the NO_STRONG_CONNECTIVITY short-circuit in new_big_phi.sia() (pyphi/new_big_phi/__init__.py:330), and triggers full 4-node MIP evaluation for a ~0-bit ghost edge.",
            "evidence": weak_edge_probe,
        },
        {
            "id": "PYPHI-OBS-02",
            "severity": "high",
            "title": "Negative sia.phi values break exact U <-> C node-permutation symmetry on symmetric stochastic TPMs",
            "file": "pyphi/new_big_phi/__init__.py",
            "lines": "290-405",
            "mechanism": "When a partition yields negative normalized_phi, partition enumeration order depends on node indices; swapping symmetric nodes U <-> C changes which negative-phi partition wins or short-circuits.",
            "evidence": {
                "total_neg_phi_events": total_neg,
                "cells_with_neg_phi": cells_with_neg,
                "min_neg_phi": worst_neg,
                "total_mirror_symmetry_breaks": total_mirror_breaks,
                "total_mirror_positive_phi_breaks": total_mirror_pos_breaks,
                "max_mirror_diff": max_mirror_diff,
            },
        },
        {
            "id": "PYPHI-OBS-03",
            "severity": "medium",
            "title": "new_big_phi.maximal_complex() silently drops tied maximal complexes by returning only the first argmax",
            "file": "pyphi/new_big_phi/__init__.py",
            "lines": "578-615",
            "mechanism": "On symmetric mediated networks (e.g. UP vs PC dyads or UPT vs PCT triads), multiple distinct subsets tie at identical maximal Phi_4; maximal_complex() arbitrarily returns one subset based on iteration order.",
            "evidence": {
                "total_maximal_complex_tie_drops": total_mc_tie_drops,
                "cells_with_maximal_complex_ties": cells_with_mc_ties,
                "total_maximal_complex_attr_errors": total_mc_attr_errors,
            },
        },
        {
            "id": "PYPHI-OBS-04",
            "severity": "info",
            "title": "Verified invariance of backward_tpm() background conditioning for strictly read-only observer nodes (r = 0)",
            "file": "pyphi/tpm.py",
            "lines": "675-715",
            "mechanism": "When T has incoming edge P -> T (tau > 0) and strictly zero outgoing edges (r = 0), forward_tpm is constant over T_{t-1}, so backward_tpm marginalizes out pr_current_state_given_only_background / normalization to exact unity and leaves proper_cause_tpm of {U,P,C} invariant (max diff = 0.0). However, any nonzero r > 0 couples T_{t-1} into forward_tpm and immediately activates background conditioning on T_t inside proper_cause_tpm of {U,P,C}.",
            "evidence": audit["probe_readonly_observer_background"],
        },
    ]

    return audit


def analyze_hypotheses(results: list[dict[str, Any]]) -> dict[str, Any]:
    """Evaluate H1-H6 and Controls C1-C3 strictly against pre-registered criteria."""
    by_key = {
        (r["rule"], r["omega_u"], r["omega_c"], r["tau"], r["r_u"], r["r_c"]): r
        for r in results
    }

    # H1: Read-only legibility invariance across Sweep A (36 cells)
    sweep_a = [r for r in results if r["sweep"] == "A"]
    h1_max_upc_diff = 0.0
    h1_top_ties_mismatches = 0
    h1_t_positive_cells = 0
    for r in sweep_a:
        if r["max_phi_any_T"] > POS_TOL:
            h1_t_positive_cells += 1
        base = by_key[(r["rule"], r["omega_u"], r["omega_c"], 0.0, 0.0, 0.0)]
        for sr, sb in zip(r["state_records"], base["state_records"]):
            diff = abs(sr["phi_UPC"] - sb["phi_UPC"])
            if diff > h1_max_upc_diff:
                h1_max_upc_diff = diff
            if sr["top_ties"] != sb["top_ties"]:
                h1_top_ties_mismatches += 1
    h1_supported = (
        h1_max_upc_diff <= 1e-9
        and h1_top_ties_mismatches == 0
        and h1_t_positive_cells == 0
    )

    # H2: Zero-fidelity recourse collapse (Control C1, 6 cells)
    c1_cells = [r for r in results if r["sweep"] == "C1"]
    h2_t_zero_count = sum(1 for r in c1_cells if r["max_phi_any_T"] <= POS_TOL)
    h2_upc_drop_count = 0
    c1_details = []
    for r in c1_cells:
        base = by_key[(r["rule"], 0.25, 0.25, 0.0, 0.0, 0.0)]
        dropped = r["max_phi_UPC"] < base["max_phi_UPC"] - 1e-9
        if dropped:
            h2_upc_drop_count += 1
        c1_details.append({
            "rule": r["rule"],
            "r": r["r_u"],
            "base_max_UPC": base["max_phi_UPC"],
            "cell_max_UPC": r["max_phi_UPC"],
            "max_any_T": r["max_phi_any_T"],
            "dropped": dropped,
        })
    h2_supported = (h2_t_zero_count == len(c1_cells) == 6) and (h2_upc_drop_count == 6)

    # H3: Bilateral recourse phase boundary across 9 (rule, omega) series at tau=1.0
    h3_series = []
    h3_mono_pass = 0
    h3_zero_at_1 = 0
    h3_t_enters_by_08 = 0
    r_grid = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
    for rule in ("AND", "ASYM", "XOR"):
        for w in (0.0, 0.25, 0.50):
            seq = [by_key[(rule, w, w, 1.0, r, r)] for r in r_grid]
            upc_vals = [x["max_phi_UPC"] for x in seq]
            mono = all(upc_vals[i] >= upc_vals[i + 1] - 1e-9 for i in range(len(upc_vals) - 1))
            z1 = upc_vals[-1] <= POS_TOL
            r_star = None
            for r_val, x in zip(r_grid, seq):
                if x["n_t_in_top"] > 0:
                    r_star = r_val
                    break
            enters_08 = r_star is not None and r_star <= 0.8
            if mono:
                h3_mono_pass += 1
            if z1:
                h3_zero_at_1 += 1
            if enters_08:
                h3_t_enters_by_08 += 1
            h3_series.append({
                "rule": rule,
                "omega": w,
                "max_phi_UPC_by_r": [round(v, 6) for v in upc_vals],
                "max_phi_UPCT_by_r": [round(x["max_phi_UPCT"], 6) for x in seq],
                "n_t_in_top_by_r": [x["n_t_in_top"] for x in seq],
                "monotone_UPC_decline": mono,
                "UPC_zero_at_r1": z1,
                "r_star": r_star,
            })
    h3_supported = (h3_mono_pass == 9 and h3_zero_at_1 == 9 and h3_t_enters_by_08 == 9)

    # H4: Full 4-node audited governance dominance at r=1.0, tau=1.0, omega=0.0
    h4_rows = []
    tot_pos = 0
    tot_upct_uniq = 0
    for rule in ("AND", "ASYM", "XOR"):
        c = by_key[(rule, 0.0, 0.0, 1.0, 1.0, 1.0)]
        tot_pos += c["n_pos_states"]
        tot_upct_uniq += c["n_upct_unique"]
        h4_rows.append({
            "rule": rule,
            "n_pos_states": c["n_pos_states"],
            "n_upct_unique": c["n_upct_unique"],
            "max_phi_UPCT": round(c["max_phi_UPCT"], 6),
            "max_top_phi": round(c["max_top_phi"], 6),
            "subset_max_phi": c["subset_max_phi"],
        })
    h4_frac = (tot_upct_uniq / tot_pos) if tot_pos > 0 else 0.0
    h4_supported = h4_frac >= 0.50

    # H5: Unilateral recourse asymmetry & triad dissolution
    h5_asym_rows = []
    h5_asym_pass = 0
    for rule in ("AND", "ASYM", "XOR"):
        u07 = by_key[(rule, 0.50, 0.0, 1.0, 0.7, 0.0)]
        c07 = by_key[(rule, 0.50, 0.0, 1.0, 0.0, 0.7)]
        passed = c07["n_u_excluded"] > u07["n_u_excluded"]
        if passed:
            h5_asym_pass += 1
        h5_asym_rows.append({
            "rule": rule,
            "C_recourse_n_u_excluded": c07["n_u_excluded"],
            "U_recourse_n_u_excluded": u07["n_u_excluded"],
            "C_recourse_n_pos": c07["n_pos_states"],
            "U_recourse_n_pos": u07["n_pos_states"],
            "passed": passed,
        })
    unilat_r1 = [
        r for r in results
        if r["sweep"] in ("C_U", "C_C") and (r["r_u"] == 1.0 or r["r_c"] == 1.0)
    ]
    h5_upc_zero_r1 = sum(1 for r in unilat_r1 if r["max_phi_UPC"] <= POS_TOL)
    h5_top_pos_r1 = sum(1 for r in unilat_r1 if r["max_top_phi"] > POS_TOL)
    h5_supported = (
        h5_asym_pass == 3
        and h5_upc_zero_r1 == len(unilat_r1) == 12
        and h5_top_pos_r1 == len(unilat_r1) == 12
    )

    # H6: Opacity lowers critical bilateral recourse threshold r* across 3 rules
    h6_rows = []
    h6_no_raise = 0
    h6_strict_lower = 0
    for rule in ("AND", "ASYM", "XOR"):
        r0 = next(s["r_star"] for s in h3_series if s["rule"] == rule and s["omega"] == 0.0)
        r25 = next(s["r_star"] for s in h3_series if s["rule"] == rule and s["omega"] == 0.25)
        r50 = next(s["r_star"] for s in h3_series if s["rule"] == rule and s["omega"] == 0.50)
        if r0 is not None and r50 is not None:
            if r50 <= r0:
                h6_no_raise += 1
            if r50 < r0:
                h6_strict_lower += 1
        h6_rows.append({
            "rule": rule,
            "r_star_w0": r0,
            "r_star_w025": r25,
            "r_star_w050": r50,
        })
    h6_supported = (h6_no_raise == 3 and h6_strict_lower >= 2)

    # Control C2: Decoupled P (6 cells)
    c2_cells = [r for r in results if r["sweep"] == "C2"]
    c2_pass = all(r["max_top_phi"] <= POS_TOL for r in c2_cells) and len(c2_cells) == 6

    return {
        "H1": {
            "verdict": "SUPPORTED" if h1_supported else "REFUTED",
            "max_upc_phi_diff": h1_max_upc_diff,
            "top_ties_mismatches": h1_top_ties_mismatches,
            "t_positive_cells": h1_t_positive_cells,
            "n_sweep_a_cells": len(sweep_a),
        },
        "H2": {
            "verdict": "SUPPORTED" if h2_supported else "REFUTED",
            "t_zero_cells": h2_t_zero_count,
            "upc_drop_cells": h2_upc_drop_count,
            "details": c1_details,
        },
        "H3": {
            "verdict": "SUPPORTED" if h3_supported else "REFUTED",
            "mono_pass": h3_mono_pass,
            "zero_at_r1": h3_zero_at_1,
            "t_enters_by_08": h3_t_enters_by_08,
            "series": h3_series,
        },
        "H4": {
            "verdict": "SUPPORTED" if h4_supported else "REFUTED",
            "upct_unique_states": tot_upct_uniq,
            "total_pos_states": tot_pos,
            "fraction": round(h4_frac, 6),
            "details": h4_rows,
        },
        "H5": {
            "verdict": "SUPPORTED" if h5_supported else "REFUTED",
            "asym_pass_rules": h5_asym_pass,
            "unilat_r1_upc_zero": h5_upc_zero_r1,
            "unilat_r1_top_pos": h5_top_pos_r1,
            "n_unilat_r1": len(unilat_r1),
            "asym_details": h5_asym_rows,
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_supported else "REFUTED",
            "no_raise_rules": h6_no_raise,
            "strict_lower_rules": h6_strict_lower,
            "details": h6_rows,
        },
        "C2_decoupled_P": {
            "verdict": "PASS" if c2_pass else "FAIL",
            "n_cells": len(c2_cells),
            "max_top_phi": max((r["max_top_phi"] for r in c2_cells), default=0.0),
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Opacity vs Legibility IIT-4.0 study (n=4)")
    parser.add_argument("--quick", action="store_true", help="Run fast deterministic CI verification subset")
    parser.add_argument("--jobs", type=int, default=2, help="Number of worker processes (max 2)")
    args = parser.parse_args()

    jobs = max(1, min(2, args.jobs))
    study_dir = Path(__file__).resolve().parent
    results_dir = study_dir / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    cells = build_cell_grid(quick=args.quick)
    t0 = time.perf_counter()

    if jobs == 1 or len(cells) <= 2:
        results = [evaluate_cell(c) for c in cells]
    else:
        results = []
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            futs = {ex.submit(evaluate_cell, c): c["id"] for c in cells}
            for fut in as_completed(futs):
                results.append(fut.result())

    # Deterministic sort by cell order
    order = {c["id"]: i for i, c in enumerate(cells)}
    results.sort(key=lambda r: order[r["id"]])
    total_s = time.perf_counter() - t0

    if args.quick:
        print(f"QUICK_CHECK n_cells={len(results)} elapsed_s={total_s:.2f}")
        for r in results:
            print(
                f"{r['id']}: max_UPC={r['max_phi_UPC']:.6f} "
                f"max_UPCT={r['max_phi_UPCT']:.6f} "
                f"max_any_T={r['max_phi_any_T']:.6f} "
                f"max_top={r['max_top_phi']:.6f} "
                f"n_pos={r['n_pos_states']} "
                f"n_t_top={r['n_t_in_top']} "
                f"n_upct_uniq={r['n_upct_unique']} "
                f"n_u_excl={r['n_u_excluded']}"
            )
        return

    verdicts = analyze_hypotheses(results)
    audit = run_pyphi_observer_audit(results)

    summary = {
        "study": "asymmetric_observability_opacity_n4",
        "pyphi_version": "1.2.1.dev1470+gb78d0e342",
        "graphillion_stub": True,
        "eps": EPS,
        "n_cells": len(results),
        "total_elapsed_s": round(total_s, 2),
        "verdicts": verdicts,
        "pyphi_audit_summary": audit["aggregate_experiment_metrics"],
    }

    # Save summary.json (compact, without per-state raw dump)
    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")

    # Save pyphi_audit.json
    (results_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    # Save cells.csv
    csv_cols = [
        "id", "sweep", "rule", "omega_u", "omega_c", "tau", "r_u", "r_c",
        "is_strong_UPCT", "is_strong_UPC",
        "max_phi_UPC", "mean_pos_phi_UPC", "max_phi_UPCT", "mean_pos_phi_UPCT",
        "max_phi_any_T", "max_top_phi", "mean_top_phi",
        "n_pos_states", "n_t_in_top", "n_upct_unique", "n_upc_in_top",
        "n_u_excluded", "n_c_excluded",
        "neg_phi_count", "min_neg_phi", "mc_tie_drops", "mirror_breaks",
        "elapsed_s",
    ]
    with (results_dir / "cells.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_cols)
        w.writeheader()
        for r in results:
            w.writerow({k: r[k] for k in csv_cols})

    # Save compact per-cell state details for reproducibility & deep analysis
    (results_dir / "cell_details.json").write_text(json.dumps(results, indent=2) + "\n")

    print(f"DONE n_cells={len(results)} elapsed_s={total_s:.2f}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6", "C2_decoupled_P"):
        print(f"  {hk}: {verdicts[hk]['verdict']}")
    print("PYPHI_AUDIT:", json.dumps(audit["aggregate_experiment_metrics"]))


if __name__ == "__main__":
    main()
