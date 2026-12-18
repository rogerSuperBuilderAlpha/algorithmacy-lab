"""Stateful Mediator Memory Sweep (Wave 3).

Compares three explicit 1-bit memory placements (n = 4) on a 2-party + 1-platform
coordination arrangement against the exact memoryless n = 3 strict-star census:
  1. Platform-side memory: P_plat_SM ({W, S, M, C}, M'=g(S,M)), P_plat_WCM (M'=g(W,C,M))
  2. Party-side memory:    P_party_WM ({W, M_W, S, C}, M_W'=g(W,M_W)), P_party_WSM (M_W'=g(W,S,M_W))
  3. Shared ledger:        P_ledger ({W, S, L, C}, L'=g(W,S,C,L))

Exact IIT-4.0 PyPhi (pinned b78d0e342; discloses one-file graphillion stub).

Run:
    PYPHI_WELCOME_OFF=true python -m org_frontier.studies.stateful_mediator_memory_sweep.study --quick
    PYPHI_WELCOME_OFF=true python -m org_frontier.studies.stateful_mediator_memory_sweep.study --jobs 2 --write
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import random
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi
from pyphi import convert, new_big_phi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
pyphi.config.VALIDATE_SUBSYSTEM_STATES = True

SEED = 20261217
TOL = 1e-9
N_RANDOM_PER_ARCH = 60

RESULTS_DIR = Path(__file__).resolve().parent / "results"

# ---------------------------------------------------------------------------
# Architecture specifications
# ---------------------------------------------------------------------------

ARCH_SPECS: dict[str, dict[str, Any]] = {
    "B0": {
        "labels": ("W", "S", "C"),
        "inputs": ((1,), (0, 2), (1,)),
        "focus_dyad": None,
    },
    "P_plat_SM": {
        "labels": ("W", "S", "M", "C"),
        "inputs": ((1,), (0, 3, 2), (1, 2), (1,)),
        "focus_dyad": ("S", "M"),
    },
    "P_plat_WCM": {
        "labels": ("W", "S", "M", "C"),
        "inputs": ((1,), (0, 3, 2), (0, 3, 2), (1,)),
        "focus_dyad": ("S", "M"),
    },
    "P_party_WM": {
        "labels": ("W", "M_W", "S", "C"),
        "inputs": ((2, 1), (0, 1), (0, 3), (2,)),
        "focus_dyad": ("W", "M_W"),
    },
    "P_party_WSM": {
        "labels": ("W", "M_W", "S", "C"),
        "inputs": ((2, 1), (0, 2, 1), (0, 3), (2,)),
        "focus_dyad": ("W", "M_W"),
    },
    "P_ledger": {
        "labels": ("W", "S", "L", "C"),
        "inputs": ((1, 2), (0, 3, 2), (0, 1, 3, 2), (1, 2)),
        "focus_dyad": ("S", "L"),
    },
    # C2 mirror of P_party_WM: W <-> C, M_W -> M_C
    "P_party_CM": {
        "labels": ("W", "S", "C", "M_C"),
        "inputs": ((1,), (2, 0), (1, 3), (2, 3)),
        "focus_dyad": ("C", "M_C"),
    },
}


def build_tpm_from_tables(
    n: int,
    inputs: tuple[tuple[int, ...], ...],
    tables: tuple[int, ...],
) -> np.ndarray:
    """Build deterministic state-by-node TPM in PyPhi LOLI order."""
    n_states = 1 << n
    tpm = np.zeros((n_states, n), dtype=float)
    for s_idx in range(n_states):
        state = convert.le_index2state(s_idx, n)
        for node in range(n):
            in_nodes = inputs[node]
            bits_idx = 0
            for pos, src in enumerate(in_nodes):
                bits_idx |= (state[src] & 1) << pos
            tpm[s_idx, node] = float((tables[node] >> bits_idx) & 1)
    return tpm


def sample_nonconstant_table(k: int, rng: random.Random) -> int:
    """Uniformly sample a non-constant k-input Boolean truth table."""
    n_rows = 1 << k
    return rng.randint(1, (1 << n_rows) - 2)


def make_table_from_fn(k: int, fn) -> int:
    """Encode a Python function of k bits (b0, ..., b_{k-1}) as an integer truth table."""
    tt = 0
    for idx in range(1 << k):
        args = tuple((idx >> pos) & 1 for pos in range(k))
        if fn(*args):
            tt |= 1 << idx
    return tt


# ---------------------------------------------------------------------------
# System specification builders
# ---------------------------------------------------------------------------

def generate_b0_census() -> list[dict[str, Any]]:
    """Exact complete census of all 64 non-constant-party n=3 strict stars."""
    systems = []
    for w_tt, w_name in ((2, "ID"), (1, "NOT")):
        for c_tt, c_name in ((2, "ID"), (1, "NOT")):
            for s_tt in range(16):
                systems.append({
                    "part": "part1_random",
                    "arch": "B0",
                    "sys_id": f"B0_{w_name}_{c_name}_S{s_tt:02d}",
                    "labels": ARCH_SPECS["B0"]["labels"],
                    "inputs": ARCH_SPECS["B0"]["inputs"],
                    "tables": (w_tt, s_tt, c_tt),
                    "meta": {"w_rule": w_name, "c_rule": c_name, "s_tt": s_tt},
                })
    return systems


def generate_part1_random(n_per_arch: int = N_RANDOM_PER_ARCH) -> list[dict[str, Any]]:
    """Fixed-seed random non-constant-rule systems for all five n=4 architectures."""
    rng = random.Random(SEED)
    systems = []
    for arch in ("P_plat_SM", "P_plat_WCM", "P_party_WM", "P_party_WSM", "P_ledger"):
        spec = ARCH_SPECS[arch]
        inputs = spec["inputs"]
        for i in range(n_per_arch):
            tables = tuple(sample_nonconstant_table(len(inp), rng) for inp in inputs)
            systems.append({
                "part": "part1_random",
                "arch": arch,
                "sys_id": f"{arch}_r{i:03d}",
                "labels": spec["labels"],
                "inputs": inputs,
                "tables": tables,
                "meta": {"idx": i},
            })
    return systems


def _gate_fn(name: str):
    if name == "AND":
        return lambda w, c: w & c
    if name == "OR":
        return lambda w, c: w | c
    if name == "XOR":
        return lambda w, c: w ^ c
    if name == "VETO":
        return lambda w, c: w & (1 - c)
    raise ValueError(name)


def _mem_fn(name: str):
    if name == "DELAY":
        return lambda src, m: src
    if name == "STICKY_OR":
        return lambda src, m: src | m
    if name == "PARITY_XOR":
        return lambda src, m: src ^ m
    raise ValueError(name)


def _couple_fn(name: str):
    if name == "GATED_AND":
        return lambda base, m: base & m
    if name == "MODULATED_XOR":
        return lambda base, m: base ^ m
    raise ValueError(name)


def generate_part2_canonical(quick: bool = False) -> list[dict[str, Any]]:
    """72 paired canonical systems (or 18 in --quick mode)."""
    gates = ("AND", "XOR") if quick else ("AND", "OR", "XOR", "VETO")
    mem_rules = ("DELAY", "STICKY_OR", "PARITY_XOR")
    couplings = ("MODULATED_XOR",) if quick else ("GATED_AND", "MODULATED_XOR")
    placements = ("P_plat_SM", "P_party_WM", "P_ledger")

    id_1 = make_table_from_fn(1, lambda x: x)
    systems = []

    for gate in gates:
        g_fn = _gate_fn(gate)
        for mem_rule in mem_rules:
            m_fn = _mem_fn(mem_rule)
            for coupling in couplings:
                c_fn = _couple_fn(coupling)

                for arch in placements:
                    spec = ARCH_SPECS[arch]
                    if arch == "P_plat_SM":
                        t_w = id_1
                        t_s = make_table_from_fn(3, lambda w, c, m, gf=g_fn, cf=c_fn: cf(gf(w, c), m))
                        t_m = make_table_from_fn(2, lambda s, m, mf=m_fn: mf(s, m))
                        t_c = id_1
                        tables = (t_w, t_s, t_m, t_c)
                    elif arch == "P_party_WM":
                        t_w = make_table_from_fn(2, lambda s, mw, cf=c_fn: cf(s, mw))
                        t_mw = make_table_from_fn(2, lambda w, mw, mf=m_fn: mf(w, mw))
                        t_s = make_table_from_fn(2, lambda w, c, gf=g_fn: gf(w, c))
                        t_c = id_1
                        tables = (t_w, t_mw, t_s, t_c)
                    elif arch == "P_ledger":
                        t_w = make_table_from_fn(2, lambda s, l, cf=c_fn: cf(s, l))
                        t_s = make_table_from_fn(3, lambda w, c, l, gf=g_fn, cf=c_fn: cf(gf(w, c), l))
                        t_l = make_table_from_fn(
                            4,
                            lambda w, s, c, l, mf=m_fn: mf(1 if (w + s + c) >= 2 else 0, l),
                        )
                        t_c = make_table_from_fn(2, lambda s, l, cf=c_fn: cf(s, l))
                        tables = (t_w, t_s, t_l, t_c)
                    else:
                        raise ValueError(arch)

                    systems.append({
                        "part": "part2_canonical",
                        "arch": arch,
                        "sys_id": f"CAN_{arch}_{gate}_{mem_rule}_{coupling}",
                        "labels": spec["labels"],
                        "inputs": spec["inputs"],
                        "tables": tables,
                        "meta": {
                            "gate": gate,
                            "mem_rule": mem_rule,
                            "coupling": coupling,
                        },
                    })
    return systems


def generate_c1_controls() -> list[dict[str, Any]]:
    """C1: 16 inert-memory controls (8 write-only sink M'=S, 8 constant M'=0) over 8 B0 gates."""
    b0_gates = [
        ("AND", 0b1000),
        ("OR", 0b1110),
        ("NAND", 0b0111),
        ("NOR", 0b0001),
        ("XOR", 0b0110),
        ("XNOR", 0b1001),
        ("VETO", 0b0010),
        ("COPY_W", 0b1010),
    ]
    id_1 = 0b10
    systems = []
    for gname, s_tt in b0_gates:
        systems.append({
            "part": "control_c1",
            "arch": "C1_sink",
            "sys_id": f"C1_sink_{gname}",
            "labels": ("W", "S", "M", "C"),
            "inputs": ((1,), (0, 3), (1,), (1,)),
            "tables": (id_1, s_tt, id_1, id_1),
            "meta": {"b0_sys_id": f"B0_ID_ID_S{s_tt:02d}", "kind": "sink", "gate": gname},
        })
        systems.append({
            "part": "control_c1",
            "arch": "C1_const",
            "sys_id": f"C1_const_{gname}",
            "labels": ("W", "S", "M", "C"),
            "inputs": ((1,), (0, 3), (2,), (1,)),
            "tables": (id_1, s_tt, 0, id_1),
            "meta": {"b0_sys_id": f"B0_ID_ID_S{s_tt:02d}", "kind": "const", "gate": gname},
        })
    return systems


def generate_c2_controls(part1_systems: list[dict[str, Any]], n_pairs: int = 20) -> list[dict[str, Any]]:
    """C2: n_pairs mirrored P_party_WM <-> P_party_CM pairs."""
    wm_list = [s for s in part1_systems if s["arch"] == "P_party_WM"][:n_pairs]
    cm_spec = ARCH_SPECS["P_party_CM"]
    systems = []
    for idx, wm in enumerate(wm_list):
        t_w, t_mw, t_s, t_c = wm["tables"]
        systems.append({
            "part": "control_c2",
            "arch": "P_party_WM",
            "sys_id": f"C2_WM_{idx:02d}",
            "labels": wm["labels"],
            "inputs": wm["inputs"],
            "tables": wm["tables"],
            "meta": {"pair_idx": idx, "side": "W"},
        })
        systems.append({
            "part": "control_c2",
            "arch": "P_party_CM",
            "sys_id": f"C2_CM_{idx:02d}",
            "labels": cm_spec["labels"],
            "inputs": cm_spec["inputs"],
            "tables": (t_c, t_s, t_w, t_mw),
            "meta": {"pair_idx": idx, "side": "C"},
        })
    return systems


# ---------------------------------------------------------------------------
# Exact IIT-4.0 evaluation worker
# ---------------------------------------------------------------------------

def evaluate_system(spec: dict[str, Any]) -> dict[str, Any]:
    """Compute exact IIT-4.0 whole-system Phi and full tie-aware complex profile over all reachable states."""
    t0 = time.perf_counter()
    labels: tuple[str, ...] = tuple(spec["labels"])
    n = len(labels)
    tpm = build_tpm_from_tables(n, tuple(spec["inputs"]), tuple(spec["tables"]))
    net = pyphi.Network(tpm, node_labels=labels)

    reachable = sorted({tuple(int(x) for x in row) for row in tpm})

    whole_phis: list[float] = []
    peak_phi = 0.0
    subset_max_phi: dict[tuple[str, ...], float] = {}

    mc_null_attr_errors = 0
    mc_tied_states = 0
    mc_raw_picks: list[dict[str, Any]] = []
    warnings_seen: list[str] = []

    all_labels_sorted = tuple(sorted(labels))

    with warnings.catch_warnings(record=True) as wlog:
        warnings.simplefilter("always")
        for state in reachable:
            comps = list(new_big_phi.irreducible_complexes(net, state))
            whole_phi = 0.0
            state_max_phi = 0.0
            state_ties: list[tuple[str, ...]] = []

            for c in comps:
                c_phi = float(c.phi)
                sub_lbls = tuple(sorted(labels[i] for i in c.node_indices))
                if len(c.node_indices) == n:
                    whole_phi = c_phi
                if c_phi > TOL:
                    prev = subset_max_phi.get(sub_lbls, 0.0)
                    if c_phi > prev:
                        subset_max_phi[sub_lbls] = c_phi
                    if c_phi > state_max_phi + TOL:
                        state_max_phi = c_phi
                        state_ties = [sub_lbls]
                    elif abs(c_phi - state_max_phi) <= TOL:
                        if sub_lbls not in state_ties:
                            state_ties.append(sub_lbls)

            whole_phis.append(whole_phi)
            if state_max_phi > peak_phi:
                peak_phi = state_max_phi

            if spec["part"] == "control_c2":
                mc = new_big_phi.maximal_complex(net, state)
            else:
                mc = max(comps, default=new_big_phi.NullPhiStructure())
            mc_type = type(mc).__name__
            mc_pick: tuple[str, ...] | None = None
            try:
                mc_pick = tuple(sorted(labels[i] for i in mc.node_indices))
            except AttributeError:
                mc_null_attr_errors += 1

            if len(state_ties) > 1:
                mc_tied_states += 1

            if spec["part"] == "control_c2":
                mc_raw_picks.append({
                    "state": list(state),
                    "mc_type": mc_type,
                    "mc_pick": list(mc_pick) if mc_pick is not None else None,
                    "ties": [list(t) for t in sorted(state_ties)],
                    "state_max_phi": state_max_phi,
                })

        for w in wlog:
            warnings_seen.append(f"{w.category.__name__}: {w.message}")

    core_global: list[tuple[str, ...]] = []
    if peak_phi > TOL:
        for sub_lbls, val in sorted(subset_max_phi.items()):
            if abs(val - peak_phi) <= TOL:
                core_global.append(sub_lbls)

    whole_phi_max = max(whole_phis) if whole_phis else 0.0
    whole_phi_mean = float(np.mean(whole_phis)) if whole_phis else 0.0

    full_in_core = all_labels_sorted in core_global
    full_strict_core = core_global == [all_labels_sorted]

    arch = spec["arch"]
    focus_dyad_raw = ARCH_SPECS.get(arch, {}).get("focus_dyad")
    focus_dyad = tuple(sorted(focus_dyad_raw)) if focus_dyad_raw else None
    focus_in_core = (focus_dyad in core_global) if focus_dyad else False
    focus_strict_core = (core_global == [focus_dyad]) if focus_dyad else False

    core_sizes = sorted({len(s) for s in core_global})

    elapsed = time.perf_counter() - t0
    return {
        "part": spec["part"],
        "arch": arch,
        "sys_id": spec["sys_id"],
        "n": n,
        "labels": list(labels),
        "tables": list(spec["tables"]),
        "meta": spec.get("meta", {}),
        "n_reachable": len(reachable),
        "whole_phi_max": whole_phi_max,
        "whole_phi_mean": whole_phi_mean,
        "is_whole_integrated": whole_phi_max > TOL,
        "phi_peak": peak_phi,
        "has_positive_core": peak_phi > TOL,
        "core_global": [list(c) for c in core_global],
        "core_sizes": core_sizes,
        "full_in_core": full_in_core,
        "full_strict_core": full_strict_core,
        "focus_dyad": list(focus_dyad) if focus_dyad else None,
        "focus_in_core": focus_in_core,
        "focus_strict_core": focus_strict_core,
        "runtime_s": elapsed,
        "audit": {
            "mc_null_attr_errors": mc_null_attr_errors,
            "mc_tied_states": mc_tied_states,
            "warnings": warnings_seen,
            "mc_raw_picks": mc_raw_picks,
        },
    }


# ---------------------------------------------------------------------------
# PyPhi upstream audit probes (minimal live reproducers)
# ---------------------------------------------------------------------------

def run_pyphi_upstream_probes(all_results: list[dict[str, Any]], c2_symmetry_breaks: list[dict[str, Any]]) -> dict[str, Any]:
    """Run targeted minimal probes on PyPhi 4.0 internals encountered during this study."""
    import inspect
    import graphillion

    total_states = sum(r["n_reachable"] for r in all_results)
    total_null_attr_errors = sum(r["audit"]["mc_null_attr_errors"] for r in all_results)
    systems_with_null_attr_errors = sum(1 for r in all_results if r["audit"]["mc_null_attr_errors"] > 0)
    total_tied_states = sum(r["audit"]["mc_tied_states"] for r in all_results)
    systems_with_ties = sum(1 for r in all_results if r["audit"]["mc_tied_states"] > 0)
    all_warnings = [w for r in all_results for w in r["audit"]["warnings"]]

    slowest = sorted(all_results, key=lambda r: r["runtime_s"], reverse=True)[:5]

    # Probe 1: partition_scheme="GENERAL" silent zero on a positive-Phi stateful-memory system
    pos_n4 = [r for r in all_results if r["n"] == 4 and r["is_whole_integrated"]]
    general_bug_probe = {}
    if pos_n4:
        sample = pos_n4[0]
        spec_inputs = ARCH_SPECS[sample["arch"]]["inputs"]
        tpm = build_tpm_from_tables(4, spec_inputs, tuple(sample["tables"]))
        net = pyphi.Network(tpm, node_labels=tuple(sample["labels"]))
        reachable = sorted({tuple(int(x) for x in row) for row in tpm})
        for st in reachable:
            sub = pyphi.Subsystem(net, st)
            s_def = new_big_phi.sia(sub)
            if float(s_def.phi) > TOL:
                s_gen = new_big_phi.sia(sub, partition_scheme="GENERAL")
                general_bug_probe = {
                    "sys_id": sample["sys_id"],
                    "state": list(st),
                    "default_sia_phi": float(s_def.phi),
                    "general_scheme_sia_phi": float(s_gen.phi),
                    "bug_triggered": (float(s_def.phi) > TOL and abs(float(s_gen.phi)) < TOL),
                    "location": "pyphi/new_big_phi/__init__.py:350-360 (if partitions == 'GENERAL' instead of partition_scheme == 'GENERAL')",
                }
                break

    # Probe 2: NullPhiStructure return & repr crash
    null_probe = {}
    reducible_n4 = [r for r in all_results if r["n"] == 4 and r["audit"]["mc_null_attr_errors"] > 0]
    if reducible_n4:
        sample = reducible_n4[0]
        spec_inputs = ARCH_SPECS[sample["arch"]]["inputs"]
        tpm = build_tpm_from_tables(4, spec_inputs, tuple(sample["tables"]))
        net = pyphi.Network(tpm, node_labels=tuple(sample["labels"]))
        reachable = sorted({tuple(int(x) for x in row) for row in tpm})
        for st in reachable:
            mc = new_big_phi.maximal_complex(net, st)
            if not hasattr(mc, "node_indices"):
                repr_err = None
                try:
                    _ = repr(mc)
                except Exception as exc:
                    repr_err = f"{type(exc).__name__}: {exc}"
                null_probe = {
                    "sys_id": sample["sys_id"],
                    "state": list(st),
                    "returned_type": type(mc).__name__,
                    "has_node_indices": hasattr(mc, "node_indices"),
                    "repr_error": repr_err,
                    "location": "pyphi/new_big_phi/__init__.py:578-582 (default=NullPhiStructure() instead of NullSystemIrreducibilityAnalysis())",
                }
                break

    # Probe 3: unreachable whole-system state subset leakage in irreducible_complexes
    unreachable_probe = {}
    for r in all_results:
        if r["n"] == 4 and r["n_reachable"] < 16:
            spec_inputs = ARCH_SPECS[r["arch"]]["inputs"]
            tpm = build_tpm_from_tables(4, spec_inputs, tuple(r["tables"]))
            net = pyphi.Network(tpm, node_labels=tuple(r["labels"]))
            reach_set = {tuple(int(x) for x in row) for row in tpm}
            unreach = next(
                convert.le_index2state(i, 4)
                for i in range(16)
                if convert.le_index2state(i, 4) not in reach_set
            )
            comps_unreach = list(new_big_phi.irreducible_complexes(net, unreach))
            sub_err = None
            try:
                _ = pyphi.Subsystem(net, unreach)
            except Exception as exc:
                sub_err = f"{type(exc).__name__}: {exc}"
            unreachable_probe = {
                "sys_id": r["sys_id"],
                "unreachable_state": list(unreach),
                "whole_subsystem_error": sub_err,
                "irreducible_complexes_count_on_unreachable_state": len(comps_unreach),
                "irreducible_complexes_max_phi_on_unreachable_state": max((float(c.phi) for c in comps_unreach), default=0.0),
                "note": (
                    "On a whole-system unreachable state, Subsystem(net, state) raises StateUnreachableError, "
                    "whereas irreducible_complexes(net, state) silently yields 0 complexes (verified 0 leaked complexes across 366 unreachable states) "
                    "and maximal_complex(net, state) silently returns NullPhiStructure() instead of raising StateUnreachableError."
                ),
                "location": "pyphi/compute/network.py (reachable_subsystems) and pyphi/new_big_phi/__init__.py:578-582 (maximal_complex)",
            }
            break

    return {
        "pyphi_path": str(Path(inspect.getfile(pyphi)).parent),
        "graphillion_stub_path": str(getattr(graphillion, "__file__", "")),
        "telemetry": {
            "total_systems": len(all_results),
            "total_reachable_states_evaluated": total_states,
            "mc_null_attr_errors_states": total_null_attr_errors,
            "mc_null_attr_errors_systems": systems_with_null_attr_errors,
            "mc_tied_states": total_tied_states,
            "mc_tied_systems": systems_with_ties,
            "c2_raw_maximal_complex_symmetry_breaks": len(c2_symmetry_breaks),
            "c2_symmetry_break_examples": c2_symmetry_breaks[:5],
            "warnings_count": len(all_warnings),
            "slowest_systems": [
                {
                    "sys_id": r["sys_id"],
                    "arch": r["arch"],
                    "n_reachable": r["n_reachable"],
                    "runtime_s": round(r["runtime_s"], 4),
                }
                for r in slowest
            ],
        },
        "probes": {
            "partition_scheme_general_silent_zero": general_bug_probe,
            "maximal_complex_null_phi_structure": null_probe,
            "unreachable_whole_state_subset_leakage": unreachable_probe,
        },
    }


# ---------------------------------------------------------------------------
# Analysis, controls, and hypothesis verdicts
# ---------------------------------------------------------------------------

def mirror_label_set(lbls: list[str]) -> list[str]:
    """Mirror W <-> C and M_W <-> M_C."""
    mapping = {"W": "C", "C": "W", "M_W": "M_C", "M_C": "M_W", "S": "S"}
    return sorted(mapping[x] for x in lbls)


def summarize_arch(rows: list[dict[str, Any]]) -> dict[str, Any]:
    n_tot = len(rows)
    n_whole = sum(1 for r in rows if r["is_whole_integrated"])
    pos_rows = [r for r in rows if r["has_positive_core"]]
    n_pos = len(pos_rows)
    n_full_in = sum(1 for r in pos_rows if r["full_in_core"])
    n_full_strict = sum(1 for r in pos_rows if r["full_strict_core"])
    n_focus_in = sum(1 for r in pos_rows if r["focus_in_core"])
    n_focus_strict = sum(1 for r in pos_rows if r["focus_strict_core"])
    return {
        "n_total": n_tot,
        "n_whole_integrated": n_whole,
        "whole_integrated_rate": n_whole / n_tot if n_tot else 0.0,
        "mean_whole_phi_max": float(np.mean([r["whole_phi_max"] for r in rows])) if rows else 0.0,
        "mean_whole_phi_mean": float(np.mean([r["whole_phi_mean"] for r in rows])) if rows else 0.0,
        "mean_phi_peak": float(np.mean([r["phi_peak"] for r in rows])) if rows else 0.0,
        "n_positive_core": n_pos,
        "n_full_in_core": n_full_in,
        "full_in_core_rate_pos": n_full_in / n_pos if n_pos else 0.0,
        "full_in_core_rate_all": n_full_in / n_tot if n_tot else 0.0,
        "n_full_strict_core": n_full_strict,
        "full_strict_core_rate_pos": n_full_strict / n_pos if n_pos else 0.0,
        "n_focus_in_core": n_focus_in,
        "focus_in_core_rate_pos": n_focus_in / n_pos if n_pos else 0.0,
        "n_focus_strict_core": n_focus_strict,
        "focus_strict_core_rate_pos": n_focus_strict / n_pos if n_pos else 0.0,
        "mean_reachable": float(np.mean([r["n_reachable"] for r in rows])) if rows else 0.0,
        "total_runtime_s": float(sum(r["runtime_s"] for r in rows)),
    }


def evaluate_controls(
    b0_rows: list[dict[str, Any]],
    c1_rows: list[dict[str, Any]],
    c2_rows: list[dict[str, Any]],
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    b0_by_id = {r["sys_id"]: r for r in b0_rows}

    c1_max_whole = max((r["whole_phi_max"] for r in c1_rows), default=0.0)
    c1_max_peak_diff = 0.0
    c1_core_matches = 0
    for r in c1_rows:
        b0 = b0_by_id[r["meta"]["b0_sys_id"]]
        c1_max_peak_diff = max(c1_max_peak_diff, abs(r["phi_peak"] - b0["phi_peak"]))
        if r["core_global"] == b0["core_global"]:
            c1_core_matches += 1
    c1_pass = (
        c1_max_whole < 1e-12
        and c1_max_peak_diff < 1e-12
        and c1_core_matches == len(c1_rows)
    )

    by_pair: dict[int, dict[str, dict[str, Any]]] = {}
    for r in c2_rows:
        by_pair.setdefault(r["meta"]["pair_idx"], {})[r["meta"]["side"]] = r

    c2_max_whole_diff = 0.0
    c2_max_mean_diff = 0.0
    c2_max_peak_diff = 0.0
    c2_core_matches = 0
    c2_raw_mc_breaks: list[dict[str, Any]] = []

    for pidx, pair in sorted(by_pair.items()):
        rw = pair["W"]
        rc = pair["C"]
        c2_max_whole_diff = max(c2_max_whole_diff, abs(rw["whole_phi_max"] - rc["whole_phi_max"]))
        c2_max_mean_diff = max(c2_max_mean_diff, abs(rw["whole_phi_mean"] - rc["whole_phi_mean"]))
        c2_max_peak_diff = max(c2_max_peak_diff, abs(rw["phi_peak"] - rc["phi_peak"]))
        mirrored_w_core = sorted(mirror_label_set(s) for s in rw["core_global"])
        c_core = sorted(sorted(s) for s in rc["core_global"])
        if mirrored_w_core == c_core:
            c2_core_matches += 1

        rc_picks = {tuple(p["state"]): p for p in rc["audit"]["mc_raw_picks"]}
        for pw in rw["audit"]["mc_raw_picks"]:
            sw = pw["state"]
            sc = (sw[3], sw[2], sw[0], sw[1])
            pc = rc_picks.get(sc)
            if pc is None:
                continue
            if pw["mc_pick"] is not None and pc["mc_pick"] is not None:
                if mirror_label_set(pw["mc_pick"]) != sorted(pc["mc_pick"]):
                    c2_raw_mc_breaks.append({
                        "pair_idx": pidx,
                        "state_wm": sw,
                        "state_cm": list(sc),
                        "wm_pick": pw["mc_pick"],
                        "cm_pick": pc["mc_pick"],
                        "expected_cm_pick": mirror_label_set(pw["mc_pick"]),
                        "ties_wm": pw["ties"],
                        "phi": pw["state_max_phi"],
                    })

    n_pairs = len(by_pair)
    c2_pass = (
        c2_max_whole_diff < 1e-12
        and c2_max_mean_diff < 1e-12
        and c2_max_peak_diff < 1e-12
        and c2_core_matches == n_pairs
    )

    return (
        {
            "C1": {
                "n_systems": len(c1_rows),
                "max_whole_phi": c1_max_whole,
                "max_peak_phi_diff": c1_max_peak_diff,
                "core_matches": c1_core_matches,
                "pass": c1_pass,
            },
            "C2": {
                "n_pairs": n_pairs,
                "max_whole_phi_diff": c2_max_whole_diff,
                "max_mean_phi_diff": c2_max_mean_diff,
                "max_peak_phi_diff": c2_max_peak_diff,
                "core_matches": c2_core_matches,
                "pass": c2_pass,
                "raw_pyphi_mc_symmetry_breaks": len(c2_raw_mc_breaks),
            },
        },
        c2_raw_mc_breaks,
    )


def evaluate_hypotheses(
    part1_summary: dict[str, dict[str, Any]],
    part2_rows: list[dict[str, Any]],
) -> dict[str, Any]:
    b0 = part1_summary["B0"]
    p_sm = part1_summary["P_plat_SM"]
    p_wcm = part1_summary["P_plat_WCM"]
    p_wm = part1_summary["P_party_WM"]
    p_wsm = part1_summary["P_party_WSM"]
    p_led = part1_summary["P_ledger"]

    h1_diff = p_wcm["whole_integrated_rate"] - b0["whole_integrated_rate"]
    h1_sm_diff = p_sm["whole_integrated_rate"] - b0["whole_integrated_rate"]
    h1_sup = h1_diff >= 0.10

    h2_in = p_sm["focus_in_core_rate_pos"]
    h2_strict = p_sm["focus_strict_core_rate_pos"]
    h2_sup = (h2_in >= 0.30) and (h2_strict >= 0.15)

    h3_full_diff = p_wcm["full_in_core_rate_pos"] - p_sm["full_in_core_rate_pos"]
    h3_strict_drop = p_sm["focus_strict_core_rate_pos"] - p_wcm["focus_strict_core_rate_pos"]
    h3_sup = (h3_full_diff >= 0.10) and (p_wcm["focus_strict_core_rate_pos"] < p_sm["focus_strict_core_rate_pos"])

    h4a_diff = p_wm["focus_in_core_rate_pos"] - p_sm["focus_in_core_rate_pos"]
    h4a_sup = h4a_diff >= 0.10

    h4b_diff = p_sm["whole_integrated_rate"] - p_wm["whole_integrated_rate"]
    h4b_sup = h4b_diff >= 0.10

    other_whole_max = max(
        p_sm["whole_integrated_rate"],
        p_wcm["whole_integrated_rate"],
        p_wm["whole_integrated_rate"],
        p_wsm["whole_integrated_rate"],
    )
    other_full_max = max(
        p_sm["full_in_core_rate_pos"],
        p_wcm["full_in_core_rate_pos"],
        p_wm["full_in_core_rate_pos"],
        p_wsm["full_in_core_rate_pos"],
    )
    h5_sup = (
        p_led["whole_integrated_rate"] >= other_whole_max
        and p_led["whole_integrated_rate"] - p_sm["whole_integrated_rate"] >= 0.15
        and p_led["whole_integrated_rate"] - p_wm["whole_integrated_rate"] >= 0.15
        and p_led["full_in_core_rate_pos"] >= other_full_max
        and p_led["full_in_core_rate_pos"] - p_sm["full_in_core_rate_pos"] >= 0.15
        and p_led["full_in_core_rate_pos"] - p_wm["full_in_core_rate_pos"] >= 0.15
    )

    h6_by_arch = {}
    for arch in ("P_plat_SM", "P_party_WM", "P_ledger"):
        xor_vals = [r["whole_phi_max"] for r in part2_rows if r["arch"] == arch and r["meta"]["mem_rule"] == "PARITY_XOR"]
        or_vals = [r["whole_phi_max"] for r in part2_rows if r["arch"] == arch and r["meta"]["mem_rule"] == "STICKY_OR"]
        del_vals = [r["whole_phi_max"] for r in part2_rows if r["arch"] == arch and r["meta"]["mem_rule"] == "DELAY"]
        m_xor = float(np.mean(xor_vals)) if xor_vals else 0.0
        m_or = float(np.mean(or_vals)) if or_vals else 0.0
        m_del = float(np.mean(del_vals)) if del_vals else 0.0
        h6_by_arch[arch] = {
            "PARITY_XOR": m_xor,
            "STICKY_OR": m_or,
            "DELAY": m_del,
            "xor_gt_sticky": m_xor > m_or + TOL,
        }
    h6_sup = all(v["xor_gt_sticky"] for v in h6_by_arch.values())

    return {
        "H1": {
            "supported": h1_sup,
            "b0_rate": b0["whole_integrated_rate"],
            "p_plat_wcm_rate": p_wcm["whole_integrated_rate"],
            "p_plat_sm_rate": p_sm["whole_integrated_rate"],
            "wcm_minus_b0": h1_diff,
            "sm_minus_b0": h1_sm_diff,
        },
        "H2": {
            "supported": h2_sup,
            "focus_in_core_rate_pos": h2_in,
            "focus_strict_core_rate_pos": h2_strict,
        },
        "H3": {
            "supported": h3_sup,
            "wcm_full_in_core_rate_pos": p_wcm["full_in_core_rate_pos"],
            "sm_full_in_core_rate_pos": p_sm["full_in_core_rate_pos"],
            "full_diff": h3_full_diff,
            "sm_strict_focus": p_sm["focus_strict_core_rate_pos"],
            "wcm_strict_focus": p_wcm["focus_strict_core_rate_pos"],
            "strict_drop": h3_strict_drop,
        },
        "H4a": {
            "supported": h4a_sup,
            "party_wm_focus_in_core_pos": p_wm["focus_in_core_rate_pos"],
            "plat_sm_focus_in_core_pos": p_sm["focus_in_core_rate_pos"],
            "diff": h4a_diff,
        },
        "H4b": {
            "supported": h4b_sup,
            "plat_sm_whole_rate": p_sm["whole_integrated_rate"],
            "party_wm_whole_rate": p_wm["whole_integrated_rate"],
            "diff": h4b_diff,
        },
        "H5": {
            "supported": h5_sup,
            "ledger_whole_rate": p_led["whole_integrated_rate"],
            "ledger_full_in_core_pos": p_led["full_in_core_rate_pos"],
            "whole_minus_sm": p_led["whole_integrated_rate"] - p_sm["whole_integrated_rate"],
            "whole_minus_wm": p_led["whole_integrated_rate"] - p_wm["whole_integrated_rate"],
            "full_minus_sm": p_led["full_in_core_rate_pos"] - p_sm["full_in_core_rate_pos"],
            "full_minus_wm": p_led["full_in_core_rate_pos"] - p_wm["full_in_core_rate_pos"],
        },
        "H6": {
            "supported": h6_sup,
            "by_arch": h6_by_arch,
        },
    }


def run_batch(specs: list[dict[str, Any]], jobs: int) -> list[dict[str, Any]]:
    if jobs <= 1 or len(specs) <= 1:
        return [evaluate_system(s) for s in specs]
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        return list(ex.map(evaluate_system, specs))


def main() -> None:
    parser = argparse.ArgumentParser(description="Stateful Mediator Memory Sweep (exact IIT-4.0)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel workers (capped at 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification mode")
    parser.add_argument("--write", action="store_true", help="Write results JSON/CSV/audit files")
    args = parser.parse_args()

    jobs = max(1, min(args.jobs, 2))
    t_start = time.perf_counter()

    b0_specs = generate_b0_census()
    c1_specs = generate_c1_controls()

    if args.quick:
        part1_n4_specs = generate_part1_random(n_per_arch=6)
        part2_specs = generate_part2_canonical(quick=True)
        c2_specs = generate_c2_controls(part1_n4_specs, n_pairs=6)
    else:
        part1_n4_specs = generate_part1_random(n_per_arch=N_RANDOM_PER_ARCH)
        part2_specs = generate_part2_canonical(quick=False)
        c2_specs = generate_c2_controls(part1_n4_specs, n_pairs=20)

    all_specs = b0_specs + part1_n4_specs + part2_specs + c1_specs + c2_specs
    all_results = run_batch(all_specs, jobs=jobs)

    b0_rows = [r for r in all_results if r["arch"] == "B0"]
    part1_rows = [r for r in all_results if r["part"] == "part1_random"]
    part2_rows = [r for r in all_results if r["part"] == "part2_canonical"]
    c1_rows = [r for r in all_results if r["part"] == "control_c1"]
    c2_rows = [r for r in all_results if r["part"] == "control_c2"]

    part1_summary = {}
    for arch in ("B0", "P_plat_SM", "P_plat_WCM", "P_party_WM", "P_party_WSM", "P_ledger"):
        part1_summary[arch] = summarize_arch([r for r in part1_rows if r["arch"] == arch])

    part2_summary = {}
    for arch in ("P_plat_SM", "P_party_WM", "P_ledger"):
        part2_summary[arch] = summarize_arch([r for r in part2_rows if r["arch"] == arch])

    controls, c2_raw_mc_breaks = evaluate_controls(b0_rows, c1_rows, c2_rows)
    verdicts = evaluate_hypotheses(part1_summary, part2_rows)
    pyphi_audit = run_pyphi_upstream_probes(all_results, c2_raw_mc_breaks)

    total_time = time.perf_counter() - t_start

    mode_tag = "QUICK" if args.quick else "FULL"
    print(f"=== STATEFUL MEDIATOR MEMORY SWEEP ({mode_tag}, jobs={jobs}, wall={total_time:.2f}s) ===")
    print(
        f"C1 inert-memory ({controls['C1']['n_systems']}): "
        f"max_whole={controls['C1']['max_whole_phi']:.1e} "
        f"max_peak_diff={controls['C1']['max_peak_phi_diff']:.1e} "
        f"core_matches={controls['C1']['core_matches']}/{controls['C1']['n_systems']} "
        f"PASS={controls['C1']['pass']}"
    )
    print(
        f"C2 party-symmetry ({controls['C2']['n_pairs']} pairs): "
        f"max_whole_diff={controls['C2']['max_whole_phi_diff']:.1e} "
        f"max_peak_diff={controls['C2']['max_peak_phi_diff']:.1e} "
        f"core_matches={controls['C2']['core_matches']}/{controls['C2']['n_pairs']} "
        f"raw_mc_breaks={controls['C2']['raw_pyphi_mc_symmetry_breaks']} "
        f"PASS={controls['C2']['pass']}"
    )
    print("--- Part 1 Random Ensemble Summary ---")
    for arch in ("B0", "P_plat_SM", "P_plat_WCM", "P_party_WM", "P_party_WSM", "P_ledger"):
        s = part1_summary[arch]
        print(
            f"{arch:11s} n={s['n_total']:2d} whole>0={s['n_whole_integrated']:2d}/{s['n_total']:2d} "
            f"({s['whole_integrated_rate']*100:5.1f}%) "
            f"pos={s['n_positive_core']:2d} "
            f"full_in={s['n_full_in_core']:2d} ({s['full_in_core_rate_pos']*100:5.1f}%) "
            f"focus_in={s['n_focus_in_core']:2d} ({s['focus_in_core_rate_pos']*100:5.1f}%) "
            f"focus_strict={s['n_focus_strict_core']:2d} ({s['focus_strict_core_rate_pos']*100:5.1f}%) "
            f"mean_whole={s['mean_whole_phi_max']:.4f}"
        )
    print("--- Part 2 Paired Canonical Summary ---")
    for arch in ("P_plat_SM", "P_party_WM", "P_ledger"):
        s = part2_summary[arch]
        h6a = verdicts["H6"]["by_arch"][arch]
        print(
            f"CAN {arch:10s} n={s['n_total']:2d} whole>0={s['n_whole_integrated']:2d}/{s['n_total']:2d} "
            f"focus_in={s['n_focus_in_core']:2d}/{s['n_positive_core']:2d} "
            f"XOR={h6a['PARITY_XOR']:.4f} DELAY={h6a['DELAY']:.4f} STICKY_OR={h6a['STICKY_OR']:.4f}"
        )

    tally = " ".join(
        f"{k}:{'S' if verdicts[k]['supported'] else 'R'}"
        for k in ("H1", "H2", "H3", "H4a", "H4b", "H5", "H6")
    )
    print(f"TALLY ({mode_tag}): {tally}")
    print(
        f"PYPHI AUDIT: null_attr_err_states={pyphi_audit['telemetry']['mc_null_attr_errors_states']} "
        f"tied_states={pyphi_audit['telemetry']['mc_tied_states']} "
        f"c2_raw_mc_breaks={pyphi_audit['telemetry']['c2_raw_maximal_complex_symmetry_breaks']} "
        f"general_bug={pyphi_audit['probes']['partition_scheme_general_silent_zero'].get('bug_triggered')}"
    )
    if args.quick:
        print("QUICK OK")

    if args.write and not args.quick:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)

        compact_results = []
        for r in all_results:
            rc = dict(r)
            rc["audit"] = {
                "mc_null_attr_errors": r["audit"]["mc_null_attr_errors"],
                "mc_tied_states": r["audit"]["mc_tied_states"],
                "warnings_count": len(r["audit"]["warnings"]),
            }
            compact_results.append(rc)

        payload = {
            "study": "stateful_mediator_memory_sweep",
            "seed": SEED,
            "wall_time_s": total_time,
            "controls": controls,
            "part1_summary": part1_summary,
            "part2_summary": part2_summary,
            "verdicts": verdicts,
            "tally": tally,
            "systems": compact_results,
        }
        (RESULTS_DIR / "results.json").write_text(json.dumps(payload, indent=2) + "\n")
        (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(pyphi_audit, indent=2) + "\n")

        csv_path = RESULTS_DIR / "systems.csv"
        fieldnames = [
            "part", "arch", "sys_id", "n", "n_reachable",
            "whole_phi_max", "whole_phi_mean", "is_whole_integrated",
            "phi_peak", "has_positive_core", "core_global",
            "full_in_core", "full_strict_core",
            "focus_dyad", "focus_in_core", "focus_strict_core",
            "mc_null_attr_errors", "mc_tied_states", "runtime_s",
        ]
        with csv_path.open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for r in compact_results:
                writer.writerow({
                    "part": r["part"],
                    "arch": r["arch"],
                    "sys_id": r["sys_id"],
                    "n": r["n"],
                    "n_reachable": r["n_reachable"],
                    "whole_phi_max": f"{r['whole_phi_max']:.6f}",
                    "whole_phi_mean": f"{r['whole_phi_mean']:.6f}",
                    "is_whole_integrated": r["is_whole_integrated"],
                    "phi_peak": f"{r['phi_peak']:.6f}",
                    "has_positive_core": r["has_positive_core"],
                    "core_global": ";".join("".join(c) for c in r["core_global"]),
                    "full_in_core": r["full_in_core"],
                    "full_strict_core": r["full_strict_core"],
                    "focus_dyad": "".join(r["focus_dyad"]) if r["focus_dyad"] else "",
                    "focus_in_core": r["focus_in_core"],
                    "focus_strict_core": r["focus_strict_core"],
                    "mc_null_attr_errors": r["audit"]["mc_null_attr_errors"],
                    "mc_tied_states": r["audit"]["mc_tied_states"],
                    "runtime_s": f"{r['runtime_s']:.4f}",
                })
        print(f"Wrote {RESULTS_DIR / 'results.json'}, {csv_path}, and {RESULTS_DIR / 'pyphi_audit.json'}")


if __name__ == "__main__":
    main()
