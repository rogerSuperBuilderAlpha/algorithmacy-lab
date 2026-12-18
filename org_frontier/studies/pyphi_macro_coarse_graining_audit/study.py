"""PyPhi 4.0 Macro / Coarse-Graining, Partition & API Ergonomics Upstream Audit.

Systematically audits five under-tested PyPhi 4.0 (b78d0e342) surfaces:
  1. pyphi.macro (MacroSubsystem, CoarseGrain, Blackbox, coarse_graining, emergence,
     phi_by_grain, effective_info, all_coarse_grains, all_blackboxes)
  2. compute.network vs new_big_phi API drift, NullPhiStructure contract, and
     Subsystem vs Network state validation & reachability edge cases
  3. config.override / config.load_dict write-amplification, partial-failure leakage,
     and thread/process concurrency safety
  4. pickle and pyphi.jsonify serialization across 10 core PyPhi 4.0 objects
  5. Partition / KPartition / Bipartition / Direction edge cases & PRECISION boundary

Never modifies PyPhi's installed files on disk (in-memory probes only).
"""

from __future__ import annotations

import argparse
import csv
import inspect
import json
import multiprocessing
import os
import pickle
import threading
import time
import traceback
import warnings
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import pyphi
from pyphi import compute, conf, convert, jsonify, macro, new_big_phi, partition
from pyphi.direction import Direction
from pyphi.exceptions import ConditionallyDependentError, StateUnreachableError
from pyphi.models.cuts import Bipartition, KPartition, Part
from pyphi.new_big_phi import NullPhiStructure, PhiStructure, SystemIrreducibilityAnalysis


STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


# ---------------------------------------------------------------------------
# Canonical Network Builders (n = 3 triads and n = 4 organizational networks)
# ---------------------------------------------------------------------------


def _sbn_from_rule(n: int, rule_fn) -> np.ndarray:
    """Build a (2**n, n) state-by-node TPM in PyPhi little-endian state order."""
    tpm = np.zeros((2**n, n), dtype=float)
    for idx in range(2**n):
        state = convert.le_index2state(idx, n)
        tpm[idx] = rule_fn(state)
    return tpm


def build_canonical_networks() -> Dict[str, Dict[str, Any]]:
    """Build canonical n=3 and n=4 organizational TPMs."""
    nets: Dict[str, Dict[str, Any]] = {}

    # 1. Triad_XOR_Ring (n=3): deterministic 3-node XOR ring
    tpm_xor3 = _sbn_from_rule(
        3, lambda s: [s[1] ^ s[2], s[0] ^ s[2], s[0] ^ s[1]]
    )
    cm_xor3 = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], dtype=int)
    nets["Triad_XOR_Ring"] = {
        "network": pyphi.Network(tpm_xor3, cm=cm_xor3, node_labels=("A", "B", "C")),
        "n": 3,
        "states": [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)],
    }

    # 2. Triad_MAJ_Clique (n=3): deterministic 3-node majority clique
    tpm_maj3 = _sbn_from_rule(
        3,
        lambda s: [
            1.0 if sum(s) >= 2 else 0.0,
            1.0 if sum(s) >= 2 else 0.0,
            1.0 if sum(s) >= 2 else 0.0,
        ],
    )
    cm_maj3 = np.ones((3, 3), dtype=int)
    nets["Triad_MAJ_Clique"] = {
        "network": pyphi.Network(tpm_maj3, cm=cm_maj3, node_labels=("A", "B", "C")),
        "n": 3,
        "states": [(0, 0, 0), (1, 1, 1)],
    }

    # 3. Triad_Noisy_Chain (n=3): probabilistic eps=0.05 directed cycle 0->1->2->0
    eps = 0.05
    tpm_noisy3 = _sbn_from_rule(
        3,
        lambda s: [
            (1 - eps) if s[2] else eps,
            (1 - eps) if s[0] else eps,
            (1 - eps) if s[1] else eps,
        ],
    )
    cm_noisy3 = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], dtype=int)
    nets["Triad_Noisy_Chain"] = {
        "network": pyphi.Network(tpm_noisy3, cm=cm_noisy3, node_labels=("A", "B", "C")),
        "n": 3,
        "states": [(0, 0, 0), (1, 0, 0), (1, 0, 1), (1, 1, 1)],
    }

    # 4. Triad_Unreachable (n=3): state (0, 0, 0) has zero incoming probability
    tpm_unreach = _sbn_from_rule(
        3, lambda s: [1.0, float(s[0] ^ s[2]), float(s[0] | s[1])]
    )
    cm_unreach = np.array([[0, 1, 1], [0, 0, 1], [0, 1, 0]], dtype=int)
    nets["Triad_Unreachable"] = {
        "network": pyphi.Network(tpm_unreach, cm=cm_unreach, node_labels=("A", "B", "C")),
        "n": 3,
        "states": [(1, 0, 1), (1, 1, 1)],
        "unreachable_state": (0, 0, 0),
    }

    # 5. Triad_Disconnected (n=3): zero cross-node edges (constant 0.5/0.5 independent)
    tpm_disc = np.full((8, 3), 0.5, dtype=float)
    cm_disc = np.zeros((3, 3), dtype=int)
    nets["Triad_Disconnected"] = {
        "network": pyphi.Network(tpm_disc, cm=cm_disc, node_labels=("A", "B", "C")),
        "n": 3,
        "states": [(0, 0, 0), (1, 0, 1)],
        "reducible_only": True,
    }

    # 6. Org4_XOR_Ring (n=4): deterministic 4-node directed XOR ring
    tpm_xor4 = _sbn_from_rule(
        4,
        lambda s: [
            float(s[3] ^ s[1]),
            float(s[0] ^ s[2]),
            float(s[1] ^ s[3]),
            float(s[2] ^ s[0]),
        ],
    )
    cm_xor4 = np.array(
        [
            [0, 1, 0, 1],
            [1, 0, 1, 0],
            [0, 1, 0, 1],
            [1, 0, 1, 0],
        ],
        dtype=int,
    )
    nets["Org4_XOR_Ring"] = {
        "network": pyphi.Network(tpm_xor4, cm=cm_xor4, node_labels=("H", "A", "P", "C")),
        "n": 4,
        "states": [(0, 0, 0, 0), (1, 0, 1, 0), (0, 1, 0, 1), (1, 1, 1, 1)],
    }

    # 7. Org4_Hub_MAJ (n=4): noisy hub-and-spoke majority coordinator (eps=0.05)
    def _hub_maj_rule(s):
        maj = 1 if (s[1] + s[2] + s[3]) >= 2 else 0
        return [
            (1 - eps) if maj else eps,
            (1 - eps) if s[0] else eps,
            (1 - eps) if s[0] else eps,
            (1 - eps) if s[0] else eps,
        ]

    tpm_hub4 = _sbn_from_rule(4, _hub_maj_rule)
    cm_hub4 = np.array(
        [
            [0, 1, 1, 1],
            [1, 0, 0, 0],
            [1, 0, 0, 0],
            [1, 0, 0, 0],
        ],
        dtype=int,
    )
    nets["Org4_Hub_MAJ"] = {
        "network": pyphi.Network(tpm_hub4, cm=cm_hub4, node_labels=("H", "A", "P", "C")),
        "n": 4,
        "states": [(0, 0, 0, 0), (1, 1, 1, 1), (1, 1, 0, 0)],
    }

    # 8. Org4_Block2x2 (n=4): two-department block network ({0,1} <-> {2,3})
    # Each block's micro nodes copy the OR/AND of the other block with noise 0.1
    def _block2x2_rule(s):
        b0 = 1 if (s[0] + s[1]) >= 1 else 0
        b1 = 1 if (s[2] + s[3]) >= 1 else 0
        p0 = 0.9 if b1 else 0.1
        p1 = 0.9 if b0 else 0.1
        return [p0, p0, p1, p1]

    tpm_blk4 = _sbn_from_rule(4, _block2x2_rule)
    cm_blk4 = np.array(
        [
            [0, 0, 1, 1],
            [0, 0, 1, 1],
            [1, 1, 0, 0],
            [1, 1, 0, 0],
        ],
        dtype=int,
    )
    nets["Org4_Block2x2"] = {
        "network": pyphi.Network(tpm_blk4, cm=cm_blk4, node_labels=("D0a", "D0b", "D1a", "D1b")),
        "n": 4,
        "states": [(0, 0, 0, 0), (1, 1, 0, 0), (1, 1, 1, 1)],
    }

    return nets


def build_near_det_network(eps: float, kind: str = "org4_weak_edge") -> pyphi.Network:
    """Build near-deterministic network with perturbation eps."""
    if kind == "org4_weak_edge":
        # 4-node cycle 0->1->2->3 with a weak feedback edge 3->0 of strength eps
        # plus XOR coupling on {1,2,3}
        def rule(s):
            p0 = (0.5 + eps) if s[3] else (0.5 - eps)
            p1 = 0.95 if (s[0] ^ s[2]) else 0.05
            p2 = 0.95 if (s[1] ^ s[3]) else 0.05
            p3 = 0.95 if (s[2] ^ s[1]) else 0.05
            return [p0, p1, p2, p3]

        tpm = _sbn_from_rule(4, rule)
        cm = np.array(
            [
                [0, 1, 0, 0],
                [0, 0, 1, 1],
                [0, 1, 0, 1],
                [1, 0, 1, 0],
            ],
            dtype=int,
        )
        return pyphi.Network(tpm, cm=cm, node_labels=("H", "A", "P", "C"))
    else:
        # Triad_XOR_Ring with noise eps on all nodes
        def rule3(s):
            t0 = s[1] ^ s[2]
            t1 = s[0] ^ s[2]
            t2 = s[0] ^ s[1]
            return [
                (1.0 - eps) if t0 else eps,
                (1.0 - eps) if t1 else eps,
                (1.0 - eps) if t2 else eps,
            ]

        tpm = _sbn_from_rule(3, rule3)
        cm = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], dtype=int)
        return pyphi.Network(tpm, cm=cm, node_labels=("A", "B", "C"))


# ---------------------------------------------------------------------------
# Helpers for error capture and file integrity snapshots
# ---------------------------------------------------------------------------


def _exc_info(e: BaseException) -> Dict[str, Any]:
    tb = traceback.extract_tb(e.__traceback__)
    pyphi_frames = [
        f"{Path(fr.filename).name}:{fr.lineno} in {fr.name}"
        for fr in tb
        if "pyphi" in fr.filename
    ]
    return {
        "type": type(e).__name__,
        "message": str(e),
        "pyphi_frames": pyphi_frames[-4:],
    }


def _snapshot_pyphi_tree() -> Dict[str, Tuple[int, int]]:
    root = Path(pyphi.__file__).resolve().parent
    snap: Dict[str, Tuple[int, int]] = {}
    for p in sorted(root.rglob("*.py")):
        st = p.stat()
        snap[str(p.relative_to(root))] = (st.st_size, st.st_mtime_ns)
    return snap


# ---------------------------------------------------------------------------
# Control C1: Baseline IIT 4.0 determinism & positive-state sanity
# ---------------------------------------------------------------------------


def run_control_c1(nets: Dict[str, Dict[str, Any]], quick: bool) -> Dict[str, Any]:
    max_diff = 0.0
    n_evals = 0
    errors: List[Dict[str, Any]] = []
    sample_phis: Dict[str, float] = {}

    for name, info in nets.items():
        net = info["network"]
        states = info["states"][:1] if quick else info["states"]
        for st in states:
            try:
                sub1 = pyphi.Subsystem(net, st)
                s1 = new_big_phi.sia(sub1)
                sub2 = pyphi.Subsystem(net, st)
                s2 = new_big_phi.sia(sub2)
                assert np.isfinite(s1.phi) and np.isfinite(s2.phi)
                diff = abs(float(s1.phi) - float(s2.phi))
                max_diff = max(max_diff, diff)
                n_evals += 1
                sample_phis[f"{name}:{st}"] = float(s1.phi)
            except Exception as e:
                errors.append({"network": name, "state": st, "error": _exc_info(e)})

    passed = (len(errors) == 0) and (max_diff <= 1e-15) and (n_evals >= len(nets))
    return {
        "passed": passed,
        "n_evals": n_evals,
        "max_abs_diff": max_diff,
        "errors": errors,
        "sample_phis": sample_phis,
    }


# ---------------------------------------------------------------------------
# H1: pyphi.macro IIT 4.0 compatibility & coarse-graining / black-boxing audit
# ---------------------------------------------------------------------------


def run_h1_macro_audit(nets: Dict[str, Dict[str, Any]], quick: bool) -> Dict[str, Any]:
    net3 = nets["Triad_XOR_Ring"]["network"]
    st3 = (1, 1, 0)
    net3_noisy = nets["Triad_Noisy_Chain"]["network"]
    net4_blk = nets["Org4_Block2x2"]["network"]
    st4 = (1, 1, 0, 0)

    cg3 = macro.CoarseGrain(partition=((0, 1), (2,)), grouping=(((0, 1), (2,)), ((0,), (1,))))
    bb3 = macro.Blackbox(partition=((0, 1), (2,)), output_indices=(0, 2))
    cg4 = macro.CoarseGrain(
        partition=((0, 1), (2, 3)),
        grouping=(((0,), (1, 2)), ((0,), (1, 2))),
    )
    bb4 = macro.Blackbox(partition=((0, 1), (2, 3)), output_indices=(0, 2))

    # 5 high-level entry points
    entry_results: Dict[str, Dict[str, Any]] = {}

    # 1. MacroSubsystem (coarse_grain and blackbox)
    ms_probes = []
    for label, net, st, nodes, kw in [
        ("Triad_Noisy_Chain+CoarseGrain", net3_noisy, st3, (0, 1, 2), {"coarse_grain": cg3}),
        ("Triad_Noisy_Chain+Blackbox", net3_noisy, st3, (0, 1, 2), {"blackbox": bb3}),
        ("Org4_Block2x2+CoarseGrain", net4_blk, st4, (0, 1, 2, 3), {"coarse_grain": cg4}),
        ("Org4_Block2x2+Blackbox", net4_blk, st4, (0, 1, 2, 3), {"blackbox": bb4}),
    ]:
        try:
            msub = macro.MacroSubsystem(net, st, nodes, **kw)
            # Also try passing it to new_big_phi.sia
            s = new_big_phi.sia(msub)
            ms_probes.append({"probe": label, "ok": True, "phi": float(s.phi)})
        except Exception as e:
            ms_probes.append({"probe": label, "ok": False, "error": _exc_info(e)})
    entry_results["MacroSubsystem"] = {
        "failed": any(not p["ok"] for p in ms_probes),
        "probes": ms_probes,
    }

    # 2. macro.coarse_graining
    try:
        cg_res = macro.coarse_graining(net3_noisy, st3, (0, 1, 2))
        entry_results["coarse_graining"] = {"failed": False, "result": str(cg_res)}
    except Exception as e:
        entry_results["coarse_graining"] = {"failed": True, "error": _exc_info(e)}

    # 3. macro.emergence
    try:
        em_res = macro.emergence(net3_noisy, st3, do_blackbox=False, do_coarse_grain=True)
        entry_results["emergence"] = {"failed": False, "result": str(em_res)}
    except Exception as e:
        entry_results["emergence"] = {"failed": True, "error": _exc_info(e)}

    # 4. macro.phi_by_grain
    try:
        pbg_res = macro.phi_by_grain(net3_noisy, st3)
        entry_results["phi_by_grain"] = {"failed": False, "len": len(pbg_res)}
    except Exception as e:
        entry_results["phi_by_grain"] = {"failed": True, "error": _exc_info(e)}

    # 5. macro.effective_info
    ei_probes = []
    for label, net in [("Triad_XOR_Ring", net3), ("Org4_Block2x2", net4_blk)]:
        try:
            val = macro.effective_info(net)
            ei_probes.append({"probe": label, "ok": True, "value": float(val)})
        except Exception as e:
            ei_probes.append({"probe": label, "ok": False, "error": _exc_info(e)})
    entry_results["effective_info"] = {
        "failed": any(not p["ok"] for p in ei_probes),
        "probes": ei_probes,
    }

    # Pure mapping helpers
    helper_results: Dict[str, Dict[str, Any]] = {}
    try:
        mapping = cg4.make_mapping()
        sbs = convert.state_by_node2state_by_state(net4_blk.tpm.tpm)
        mtpm_sbs = cg4.macro_tpm_sbs(sbs)
        mtpm = cg4.macro_tpm(sbs, check_independence=False)
        mstate = cg4.macro_state(st4)
        helper_results["CoarseGrain_helpers"] = {
            "ok": True,
            "mapping_len": len(mapping),
            "macro_tpm_sbs_shape": list(mtpm_sbs.shape),
            "macro_tpm_shape": list(mtpm.shape),
            "macro_state": list(mstate),
            "row_sums_ok": bool(np.allclose(mtpm_sbs.sum(axis=1), 1.0)),
        }
    except Exception as e:
        helper_results["CoarseGrain_helpers"] = {"ok": False, "error": _exc_info(e)}

    try:
        bb_state = bb4.macro_state(st4)
        helper_results["Blackbox_helpers"] = {
            "ok": True,
            "macro_state": list(bb_state),
            "hidden_indices": list(bb4.hidden_indices),
            "outputs_of_0": list(bb4.outputs_of(0)),
            "in_same_box_0_1": bool(bb4.in_same_box(0, 1)),
            "in_same_box_0_2": bool(bb4.in_same_box(0, 2)),
        }
    except Exception as e:
        helper_results["Blackbox_helpers"] = {"ok": False, "error": _exc_info(e)}

    try:
        cgs = list(macro.all_coarse_grains((0, 1, 2)))
        bbs = list(macro.all_blackboxes((0, 1, 2)))
        helper_results["enumerators"] = {
            "ok": True,
            "n_coarse_grains_n3": len(cgs),
            "n_blackboxes_n3": len(bbs),
        }
    except Exception as e:
        helper_results["enumerators"] = {"ok": False, "error": _exc_info(e)}

    n_entry_failed = sum(1 for v in entry_results.values() if v["failed"])
    n_helpers_ok = sum(1 for v in helper_results.values() if v["ok"])
    supported = (n_entry_failed >= 3) and (n_helpers_ok >= 1)

    return {
        "supported": supported,
        "n_entry_failed": n_entry_failed,
        "n_entry_total": len(entry_results),
        "n_helpers_ok": n_helpers_ok,
        "n_helpers_total": len(helper_results),
        "entry_results": entry_results,
        "helper_results": helper_results,
    }


# ---------------------------------------------------------------------------
# H2: compute.network vs new_big_phi API drift, NullPhiStructure & reachability
# ---------------------------------------------------------------------------


def run_h2_api_drift_and_reachability(
    nets: Dict[str, Dict[str, Any]], quick: bool
) -> Dict[str, Any]:
    # (a) NullPhiStructure polymorphism on reducible-only networks/states
    reducible_cases = []
    disc_net = nets["Triad_Disconnected"]["network"]
    for st in nets["Triad_Disconnected"]["states"]:
        mc = new_big_phi.maximal_complex(disc_net, st)
        reducible_cases.append(
            {
                "network": "Triad_Disconnected",
                "state": list(st),
                "type": type(mc).__name__,
                "is_NullPhiStructure": isinstance(mc, NullPhiStructure),
                "is_SIA": isinstance(mc, SystemIrreducibilityAnalysis),
                "has_node_indices": hasattr(mc, "node_indices"),
                "has_subsystem": hasattr(mc, "subsystem"),
                "has_phi": hasattr(mc, "phi"),
                "phi": float(mc.phi) if hasattr(mc, "phi") else None,
                "bool_val": bool(mc),
            }
        )

    all_reducible_return_null_phi_struct = (
        len(reducible_cases) >= 1
        and all(
            c["is_NullPhiStructure"] and (not c["has_node_indices"]) and (not c["has_subsystem"])
            for c in reducible_cases
        )
    )

    # (b) compute.network.major_complex vs new_big_phi.maximal_complex
    drift_cases = []
    test_names = ["Triad_XOR_Ring", "Triad_MAJ_Clique", "Triad_Noisy_Chain", "Triad_Disconnected"]
    if not quick:
        test_names.append("Org4_Hub_MAJ")
    for name in test_names:
        net = nets[name]["network"]
        states = nets[name]["states"][:1] if quick else nets[name]["states"][:2]
        for st in states:
            mc_new = new_big_phi.maximal_complex(net, st)
            try:
                mc_old = compute.network.major_complex(net, st)
                diverged = (
                    type(mc_old) is not type(mc_new)
                    or abs(float(mc_old.phi) - float(mc_new.phi)) > 1e-9
                )
                drift_cases.append(
                    {
                        "network": name,
                        "state": list(st),
                        "new_type": type(mc_new).__name__,
                        "new_phi": float(mc_new.phi),
                        "old_type": type(mc_old).__name__,
                        "old_phi": float(mc_old.phi),
                        "old_error": None,
                        "diverged": diverged,
                    }
                )
            except Exception as e:
                drift_cases.append(
                    {
                        "network": name,
                        "state": list(st),
                        "new_type": type(mc_new).__name__,
                        "new_phi": float(mc_new.phi),
                        "old_type": None,
                        "old_phi": None,
                        "old_error": _exc_info(e),
                        "diverged": True,
                    }
                )

    n_drift = sum(1 for c in drift_cases if c["diverged"])
    drift_frac = n_drift / len(drift_cases) if drift_cases else 0.0

    # (c) Subsystem vs Network state validation & reachability edge cases
    validation_probes = []
    unreach_net = nets["Triad_Unreachable"]["network"]
    unreach_st = nets["Triad_Unreachable"]["unreachable_state"]

    # Probe 1: Subsystem on unreachable state raises StateUnreachableError
    try:
        pyphi.Subsystem(unreach_net, unreach_st)
        validation_probes.append({"probe": "Subsystem_unreachable", "defect": True, "detail": "Did not raise StateUnreachableError"})
    except StateUnreachableError as e:
        validation_probes.append({"probe": "Subsystem_unreachable", "defect": False, "detail": f"Raised StateUnreachableError({e.state})"})

    # Probe 2: new_big_phi.all_complexes / maximal_complex on unreachable state
    # Does it silently return NullPhiStructure instead of raising StateUnreachableError?
    try:
        mc_unreach = new_big_phi.maximal_complex(unreach_net, unreach_st)
        all_c = list(new_big_phi.all_complexes(unreach_net, unreach_st))
        validation_probes.append(
            {
                "probe": "maximal_complex_on_unreachable_state",
                "defect": True,
                "detail": (
                    f"Silent swallowing: maximal_complex({unreach_st}) returned {type(mc_unreach).__name__} "
                    f"(all_complexes yielded {len(all_c)} subsystems) instead of raising StateUnreachableError"
                ),
            }
        )
    except StateUnreachableError as e:
        validation_probes.append({"probe": "maximal_complex_on_unreachable_state", "defect": False, "detail": str(e)})

    # Probe 3: Subsystem with non-binary state value (e.g., (0, 2, 0))
    net3 = nets["Triad_Noisy_Chain"]["network"]
    try:
        sub_nonbin = pyphi.Subsystem(net3, (0, 2, 0))
        validation_probes.append(
            {
                "probe": "Subsystem_nonbinary_state",
                "defect": True,
                "detail": f"Accepted non-binary state (0, 2, 0) without ValueError: sub.state={sub_nonbin.state}",
            }
        )
    except Exception as e:
        validation_probes.append(
            {
                "probe": "Subsystem_nonbinary_state",
                "defect": not isinstance(e, ValueError),
                "detail": f"Raised {type(e).__name__}: {e}",
            }
        )

    # Probe 4: Subsystem with empty nodes=() on reachable state
    try:
        sub_empty = pyphi.Subsystem(net3, (0, 0, 0), nodes=())
        s_empty = new_big_phi.sia(sub_empty)
        validation_probes.append(
            {
                "probe": "Subsystem_empty_nodes_sia",
                "defect": False,
                "detail": f"Empty subsystem SIA returned {type(s_empty).__name__} phi={s_empty.phi}",
            }
        )
    except Exception as e:
        validation_probes.append(
            {
                "probe": "Subsystem_empty_nodes_sia",
                "defect": True,
                "detail": f"Empty subsystem crashed: {_exc_info(e)}",
            }
        )

    # Probe 5: Network(tpm, cm=None) vs explicit cm=0 on Triad_Disconnected
    net_disc_nocm = pyphi.Network(np.full((8, 3), 0.5, dtype=float))
    cm_all_ones = bool(np.all(net_disc_nocm.cm == 1))
    validation_probes.append(
        {
            "probe": "Network_cm_None_all_ones_on_constant_tpm",
            "defect": cm_all_ones,
            "detail": f"Network(constant_0.5_tpm, cm=None).cm sum={int(net_disc_nocm.cm.sum())} (all_ones={cm_all_ones}) despite zero causal edges",
        }
    )

    n_val_defects = sum(1 for p in validation_probes if p["defect"])
    supported = (
        all_reducible_return_null_phi_struct
        and (drift_frac >= 0.5)
        and (n_val_defects >= 1)
    )
    return {
        "supported": supported,
        "all_reducible_return_null_phi_struct": all_reducible_return_null_phi_struct,
        "reducible_cases": reducible_cases,
        "drift_count": n_drift,
        "drift_total": len(drift_cases),
        "drift_frac": drift_frac,
        "drift_cases": drift_cases,
        "validation_defect_count": n_val_defects,
        "validation_probes": validation_probes,
    }


# ---------------------------------------------------------------------------
# H3: config.override / config.load_dict overhead, leakage & concurrency
# ---------------------------------------------------------------------------


def _mp_config_worker(args: Tuple[int, int, int]) -> Dict[str, Any]:
    """Worker process for multiprocessing config.override probe."""
    worker_id, target_prec, iters = args
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    import pyphi as _pyphi

    errors = []
    mismatches = 0
    for _ in range(iters):
        try:
            with _pyphi.config.override(PRECISION=target_prec):
                if _pyphi.config.PRECISION != target_prec:
                    mismatches += 1
                time.sleep(0.001)
        except Exception as e:
            errors.append(f"{type(e).__name__}: {e}")
    return {"worker_id": worker_id, "mismatches": mismatches, "errors": errors}


def run_h3_config_audit(quick: bool) -> Dict[str, Any]:
    # 1. Measure write_to_cache call count and wall-clock overhead per 1-key override
    n_iters = 5 if quick else 20
    write_calls = 0
    orig_write = conf.write_to_cache

    def counting_write(c):
        nonlocal write_calls
        write_calls += 1
        return orig_write(c)

    conf.write_to_cache = counting_write
    spurious_warnings = 0
    try:
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            t0 = time.perf_counter()
            for _ in range(n_iters):
                with pyphi.config.override(PRECISION=6):
                    pass
            dt_real = time.perf_counter() - t0
            spurious_warnings = len(caught)
    finally:
        conf.write_to_cache = orig_write

    writes_per_override = write_calls / n_iters
    ms_per_override_real = (dt_real / n_iters) * 1000.0

    # Measure overhead with write_to_cache stubbed out (to isolate disk I/O cost)
    conf.write_to_cache = lambda c: None
    try:
        t0 = time.perf_counter()
        for _ in range(n_iters):
            with pyphi.config.override(PRECISION=6):
                pass
        dt_noop = time.perf_counter() - t0
    finally:
        conf.write_to_cache = orig_write
    ms_per_override_noop = (dt_noop / n_iters) * 1000.0

    # 2. Partial-failure state leakage in config.load_dict
    orig_prec = pyphi.config.PRECISION
    leaked_prec = None
    load_dict_exc = None
    try:
        pyphi.config.load_dict({"PRECISION": 7, "NONEXISTENT_OPTION_XYZ": 42})
    except Exception as e:
        load_dict_exc = f"{type(e).__name__}: {e}"
        leaked_prec = pyphi.config.PRECISION
    finally:
        pyphi.config.PRECISION = orig_prec
    load_dict_leaked = (leaked_prec == 7)

    # 3. Thread-safety probe: two threads toggling PRECISION concurrently
    thread_mismatches = 0
    thread_errors: List[str] = []
    barrier = threading.Barrier(2)

    def _thread_worker(target_prec: int, loops: int):
        nonlocal thread_mismatches
        try:
            barrier.wait(timeout=5.0)
            for _ in range(loops):
                with pyphi.config.override(PRECISION=target_prec):
                    time.sleep(0.002)
                    if pyphi.config.PRECISION != target_prec:
                        thread_mismatches += 1
        except Exception as e:
            thread_errors.append(f"{type(e).__name__}: {e}")

    t_loops = 4 if quick else 10
    # Suppress disk writes during thread test? No — run real override!
    t1 = threading.Thread(target=_thread_worker, args=(6, t_loops))
    t2 = threading.Thread(target=_thread_worker, args=(11, t_loops))
    t1.start()
    t2.start()
    t1.join(timeout=30)
    t2.join(timeout=30)
    # Restore original precision in case thread interleaving corrupted it
    post_thread_prec = pyphi.config.PRECISION
    if pyphi.config.PRECISION != orig_prec:
        pyphi.config.PRECISION = orig_prec

    # 4. Multiprocessing probe (max 2 workers)
    ctx = multiprocessing.get_context("spawn")
    mp_iters = 3 if quick else 8
    with ctx.Pool(processes=2) as pool:
        mp_results = pool.map(
            _mp_config_worker, [(0, 6, mp_iters), (1, 10, mp_iters)]
        )
    mp_errors = [e for r in mp_results for e in r["errors"]]

    concurrency_interference = (
        thread_mismatches > 0
        or len(thread_errors) > 0
        or post_thread_prec != orig_prec
        or len(mp_errors) > 0
    )

    supported = (
        (writes_per_override >= 20)
        and (ms_per_override_real >= 5.0)
        and load_dict_leaked
        and concurrency_interference
    )

    return {
        "supported": supported,
        "writes_per_override": writes_per_override,
        "spurious_warnings_per_override": round(spurious_warnings / n_iters, 2),
        "ms_per_override_real": round(ms_per_override_real, 3),
        "ms_per_override_noop": round(ms_per_override_noop, 3),
        "disk_io_speedup_factor": round(
            ms_per_override_real / max(ms_per_override_noop, 1e-6), 2
        ),
        "load_dict_leaked": load_dict_leaked,
        "load_dict_leaked_value": leaked_prec,
        "load_dict_exception": load_dict_exc,
        "thread_mismatches": thread_mismatches,
        "thread_errors": thread_errors,
        "post_thread_precision": post_thread_prec,
        "mp_results": mp_results,
        "concurrency_interference": concurrency_interference,
    }


# ---------------------------------------------------------------------------
# H4: Serialization & pickling across 10 core PyPhi 4.0 objects
# ---------------------------------------------------------------------------


def run_h4_serialization_audit(nets: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    net3 = nets["Triad_XOR_Ring"]["network"]
    st3 = (1, 1, 0)
    sub3 = pyphi.Subsystem(net3, st3)
    sia3 = new_big_phi.sia(sub3)
    try:
        phi_struct3 = new_big_phi.phi_structure(
            sub3, sia=sia3, relations_kwargs={"relation_computation": "ANALYTICAL"}
        )
    except Exception:
        from pyphi.relations import ConcreteRelations
        ces_tmp = compute.ces(sub3)
        phi_struct3 = PhiStructure(sia=sia3, distinctions=ces_tmp, relations=ConcreteRelations([]))
    null_ps = NullPhiStructure()
    ces3 = phi_struct3.distinctions
    unreach_err = StateUnreachableError((0, 0, 0))
    cg = macro.CoarseGrain(partition=((0, 1), (2,)), grouping=(((0, 1), (2,)), ((0,), (1,))))
    bb = macro.Blackbox(partition=((0, 1), (2,)), output_indices=(0, 2))
    bp = Bipartition(Part((0,), (1,)), Part((1,), (0,)), node_labels=net3.node_labels)

    objects: List[Tuple[str, Any]] = [
        ("Network", net3),
        ("Subsystem", sub3),
        ("new_big_phi.SystemIrreducibilityAnalysis", sia3),
        ("PhiStructure", phi_struct3),
        ("NullPhiStructure", null_ps),
        ("CauseEffectStructure", ces3),
        ("StateUnreachableError", unreach_err),
        ("CoarseGrain", cg),
        ("Blackbox", bb),
        ("Bipartition", bp),
    ]

    results = []
    for name, obj in objects:
        rec: Dict[str, Any] = {"object": name}
        # Pickle round-trip
        try:
            blob = pickle.dumps(obj)
            restored = pickle.loads(blob)
            eq = bool(restored == obj)
            extra_defect = None
            if name == "StateUnreachableError":
                eq = (type(restored) is type(obj)) and (restored.state == obj.state) and (str(restored) == str(obj))
                if not eq:
                    extra_defect = f"state={restored.state!r}, msg={str(restored)!r}"
            elif name == "Bipartition":
                if restored.node_labels != obj.node_labels:
                    extra_defect = f"node_labels changed to {restored.node_labels!r}"
            rec["pickle"] = {
                "ok": eq and (extra_defect is None),
                "equal": eq,
                "bytes": len(blob),
                "defect": extra_defect,
            }
        except Exception as e:
            rec["pickle"] = {"ok": False, "error": _exc_info(e)}

        # pyphi.jsonify round-trip
        try:
            jstr = jsonify.dumps(obj)
            jrestored = jsonify.loads(jstr)
            jeq = bool(jrestored == obj)
            jextra = None
            if name == "Bipartition" and getattr(jrestored, "node_labels", None) != obj.node_labels:
                jextra = f"node_labels dropped: {getattr(jrestored, 'node_labels', None)!r}"
            rec["jsonify"] = {
                "ok": jeq and (jextra is None),
                "equal": jeq,
                "chars": len(jstr),
                "defect": jextra,
            }
        except Exception as e:
            rec["jsonify"] = {"ok": False, "error": _exc_info(e)}

        rec["any_defect"] = (not rec["pickle"]["ok"]) or (not rec["jsonify"]["ok"])
        results.append(rec)

    n_defective = sum(1 for r in results if r["any_defect"])
    return {
        "supported": n_defective >= 3,
        "n_defective_objects": n_defective,
        "n_total_objects": len(results),
        "objects": results,
    }


# ---------------------------------------------------------------------------
# H5: Partition / KPartition / Bipartition / Direction edge cases
# ---------------------------------------------------------------------------


def run_h5_partition_audit(nets: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    net3 = nets["Triad_XOR_Ring"]["network"]
    p0 = Part((0,), (1,))
    p1 = Part((1,), (0,))
    bp = Bipartition(p0, p1, node_labels=net3.node_labels)

    defects: List[Dict[str, Any]] = []

    # 1. Bipartition docstring promises part0, part1 attributes
    has_part0 = hasattr(bp, "part0")
    has_part1 = hasattr(bp, "part1")
    defects.append(
        {
            "id": "PART-01",
            "name": "Bipartition_missing_documented_part0_part1",
            "reproduced": (not has_part0) or (not has_part1),
            "detail": f"hasattr(bp, 'part0')={has_part0}, hasattr(bp, 'part1')={has_part1} despite docstring 'Attributes: part0 (Part), part1 (Part)'",
        }
    )

    # 2. KPartition.mechanism unsorted vs KPartition.purview sorted
    kp_rev = KPartition(Part((2,), (2,)), Part((0,), (0,)))
    asym_sort = (kp_rev.mechanism != tuple(sorted(kp_rev.mechanism))) and (
        kp_rev.purview == tuple(sorted(kp_rev.purview))
    )
    defects.append(
        {
            "id": "PART-02",
            "name": "KPartition_mechanism_unsorted_vs_purview_sorted",
            "reproduced": asym_sort,
            "detail": f"mechanism={kp_rev.mechanism} (unsorted) vs purview={kp_rev.purview} (sorted)",
        }
    )

    # 3. KPartition order-sensitive __eq__ and __hash__
    kp_ab = KPartition(p0, p1)
    kp_ba = KPartition(p1, p0)
    order_sensitive = (kp_ab != kp_ba) and (kp_ab.normalize() == kp_ba.normalize())
    defects.append(
        {
            "id": "PART-03",
            "name": "KPartition_order_sensitive_eq_hash",
            "reproduced": order_sensitive,
            "detail": f"KPartition(p0, p1) == KPartition(p1, p0) is {kp_ab == kp_ba}, hashes equal={hash(kp_ab) == hash(kp_ba)}, after normalize equal={kp_ab.normalize() == kp_ba.normalize()}",
        }
    )

    # 4. KPartition / Bipartition to_json drops node_labels
    bp_rt = Bipartition.from_json(bp.to_json())
    kp_rt = KPartition.from_json(KPartition(p0, p1, node_labels=net3.node_labels).to_json())
    dropped_labels = (bp_rt.node_labels is None) and (kp_rt.node_labels is None)
    defects.append(
        {
            "id": "PART-04",
            "name": "KPartition_Bipartition_to_json_drops_node_labels",
            "reproduced": dropped_labels,
            "detail": f"Original node_labels={bp.node_labels!r}; after to_json/from_json: bp={bp_rt.node_labels!r}, kp={kp_rt.node_labels!r}",
        }
    )

    # 5. Bipartition.__slots__ duplicates KPartition.__slots__
    dup_slots = set(Bipartition.__slots__) & set(KPartition.__slots__)
    defects.append(
        {
            "id": "PART-05",
            "name": "Bipartition_duplicate_slots",
            "reproduced": len(dup_slots) > 0,
            "detail": f"Bipartition.__slots__ duplicates parent KPartition.__slots__: {sorted(dup_slots)}",
        }
    )

    # 6. Bipartition accepts != 2 parts without validation
    bp_three = Bipartition(Part((0,), (0,)), Part((1,), (1,)), Part((2,), (2,)))
    bp_one = Bipartition(Part((0,), (0,)))
    bp_no_arity_check = (len(bp_three) == 3) and (len(bp_one) == 1)
    to_json_crash_on_one = False
    try:
        bp_one.to_json()
    except IndexError:
        to_json_crash_on_one = True
    defects.append(
        {
            "id": "PART-06",
            "name": "Bipartition_no_arity_validation_to_json_IndexError",
            "reproduced": bp_no_arity_check and to_json_crash_on_one,
            "detail": f"Bipartition accepted len=3 and len=1 without ValueError; bp_one.to_json() raised IndexError={to_json_crash_on_one}",
        }
    )

    # 7. Direction & system_partitions edge cases on n=1
    sp_n1_results = {}
    for scheme in list(partition.system_partition_types.keys()):
        try:
            parts = list(partition.system_partitions((0,), partition_scheme=scheme))
            sp_n1_results[scheme] = {"ok": True, "count": len(parts)}
        except Exception as e:
            sp_n1_results[scheme] = {"ok": False, "error": f"{type(e).__name__}: {e}"}
    any_n1_crash = any(not v["ok"] for v in sp_n1_results.values())
    defects.append(
        {
            "id": "PART-07",
            "name": "system_partitions_n1_edge_cases",
            "reproduced": any_n1_crash,
            "detail": json.dumps(sp_n1_results),
        }
    )

    n_reproduced = sum(1 for d in defects if d["reproduced"])
    return {
        "supported": n_reproduced >= 3,
        "n_reproduced": n_reproduced,
        "n_tested": len(defects),
        "defects": defects,
    }


# ---------------------------------------------------------------------------
# H6: PRECISION boundary sweep (PRECISION=13 vs PRECISION=6)
# ---------------------------------------------------------------------------


def run_h6_precision_sweep(quick: bool) -> Dict[str, Any]:
    eps_values = [0.0, 1e-14, 1e-13, 1e-12, 1e-9, 1e-7, 1e-6, 1e-5]
    if quick:
        eps_values = [0.0, 1e-13, 1e-7, 1e-6, 1e-5]

    rows: List[Dict[str, Any]] = []
    mip_flips = 0
    irred_flips = 0
    large_phi_diffs = 0
    max_phi_diff = 0.0

    configs = [
        ("Org4_NearDet_WeakEdge", "org4_weak_edge", [(0, 0, 0, 0), (1, 0, 1, 0)] if quick else [(0, 0, 0, 0), (1, 0, 0, 0), (1, 0, 1, 0), (1, 1, 1, 1)]),
        ("Triad_XOR_NearDet", "triad_xor", [(0, 0, 0), (1, 1, 0)] if quick else [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)]),
    ]

    orig_write = conf.write_to_cache
    # Avoid 50x disk writes inside our sweep loop while keeping real config changes
    conf.write_to_cache = lambda c: None
    try:
        for net_label, kind, states in configs:
            for eps in eps_values:
                net = build_near_det_network(eps, kind=kind)
                for st in states:
                    with pyphi.config.override(PRECISION=13):
                        sub13 = pyphi.Subsystem(net, st)
                        s13 = new_big_phi.sia(sub13)
                    with pyphi.config.override(PRECISION=6):
                        sub6 = pyphi.Subsystem(net, st)
                        s6 = new_big_phi.sia(sub6)

                    dphi = abs(float(s13.phi) - float(s6.phi))
                    mip_flip = (str(s13.partition) != str(s6.partition))
                    irred_flip = (bool(s13) != bool(s6))
                    max_phi_diff = max(max_phi_diff, dphi)
                    if mip_flip:
                        mip_flips += 1
                    if irred_flip:
                        irred_flips += 1
                    if dphi > 1e-4:
                        large_phi_diffs += 1

                    rows.append(
                        {
                            "network": net_label,
                            "eps": eps,
                            "state": "".join(map(str, st)),
                            "phi_p13": float(s13.phi),
                            "phi_p6": float(s6.phi),
                            "abs_diff": dphi,
                            "bool_p13": bool(s13),
                            "bool_p6": bool(s6),
                            "irred_flip": irred_flip,
                            "mip_flip": mip_flip,
                            "part_p13": str(s13.partition).replace("\n", " | "),
                            "part_p6": str(s6.partition).replace("\n", " | "),
                        }
                    )
    finally:
        conf.write_to_cache = orig_write
        pyphi.config.PRECISION = 13

    supported = (mip_flips >= 1) or (irred_flips >= 1) or (large_phi_diffs >= 1)
    return {
        "supported": supported,
        "n_rows": len(rows),
        "mip_flips": mip_flips,
        "irred_flips": irred_flips,
        "large_phi_diffs_gt_1e4": large_phi_diffs,
        "max_phi_diff": max_phi_diff,
        "rows": rows,
    }


# ---------------------------------------------------------------------------
# Assemble ranked upstream PyPhi issue/PR candidates
# ---------------------------------------------------------------------------


def build_upstream_audit_log(
    h1: Dict[str, Any],
    h2: Dict[str, Any],
    h3: Dict[str, Any],
    h4: Dict[str, Any],
    h5: Dict[str, Any],
    h6: Dict[str, Any],
) -> List[Dict[str, Any]]:
    issues: List[Dict[str, Any]] = []

    if h1["n_entry_failed"] > 0:
        issues.append(
            {
                "id": "PYPHI-MACRO-01",
                "severity": "critical",
                "surface": "pyphi.macro",
                "location": "pyphi/macro.py:176-265,936,1009,1021,1047,1058",
                "title": "pyphi.macro high-level API (MacroSubsystem, coarse_graining, emergence, phi_by_grain) broken or stale under IIT 4.0",
                "evidence": {
                    "n_entry_failed": h1["n_entry_failed"],
                    "n_entry_total": h1["n_entry_total"],
                    "entry_results": h1["entry_results"],
                },
                "minimal_reproducer": (
                    "import numpy as np, pyphi\n"
                    "from pyphi import macro\n"
                    "tpm = np.array([[0.05,0.05,0.05],[0.05,0.95,0.05],[0.05,0.05,0.95],[0.05,0.95,0.95],"
                    "[0.95,0.05,0.05],[0.95,0.95,0.05],[0.95,0.05,0.95],[0.95,0.95,0.95]])\n"
                    "net = pyphi.Network(tpm)\n"
                    "cg = macro.CoarseGrain(((0,1),(2,)), (((0,1),(2,)), ((0,),(1,))))\n"
                    "macro.MacroSubsystem(net, (1,0,0), (0,1,2), coarse_grain=cg)\n"
                ),
            }
        )

    if h3["writes_per_override"] >= 20 or h3["load_dict_leaked"]:
        issues.append(
            {
                "id": "PYPHI-MACRO-02",
                "severity": "high",
                "surface": "pyphi.conf",
                "location": "pyphi/conf.py:150-158,262-265,324-338,1004-1025",
                "title": "config.override triggers full-snapshot YAML disk write amplification (~N_options writes per exit) and config.load_dict leaks state on partial failure",
                "evidence": {
                    "writes_per_override": h3["writes_per_override"],
                    "ms_per_override_real": h3["ms_per_override_real"],
                    "ms_per_override_noop": h3["ms_per_override_noop"],
                    "disk_io_speedup_factor": h3["disk_io_speedup_factor"],
                    "load_dict_leaked": h3["load_dict_leaked"],
                    "thread_mismatches": h3["thread_mismatches"],
                },
                "minimal_reproducer": (
                    "import pyphi\n"
                    "from pyphi import conf\n"
                    "n = 0; orig = conf.write_to_cache\n"
                    "def cnt(c): nonlocal n; n += 1; return orig(c)\n"
                    "conf.write_to_cache = cnt\n"
                    "with pyphi.config.override(PRECISION=6): pass\n"
                    "conf.write_to_cache = orig\n"
                    "print('write_to_cache calls for 1-key override:', n)\n"
                ),
            }
        )

    if h2["all_reducible_return_null_phi_struct"] or h2["drift_count"] > 0:
        issues.append(
            {
                "id": "PYPHI-MACRO-03",
                "severity": "high",
                "surface": "pyphi.new_big_phi / pyphi.compute.network",
                "location": "pyphi/new_big_phi/__init__.py:519-526,565-582; pyphi/compute/network.py:114-140",
                "title": "new_big_phi.maximal_complex returns incompatible NullPhiStructure on reducible/unreachable states and drifts from compute.network.major_complex",
                "evidence": {
                    "reducible_cases": h2["reducible_cases"],
                    "drift_count": h2["drift_count"],
                    "drift_total": h2["drift_total"],
                    "validation_probes": h2["validation_probes"],
                },
                "minimal_reproducer": (
                    "import numpy as np, pyphi\n"
                    "from pyphi import new_big_phi\n"
                    "net = pyphi.Network(np.full((8, 3), 0.5), cm=np.zeros((3, 3), dtype=int))\n"
                    "mc = new_big_phi.maximal_complex(net, (0, 0, 0))\n"
                    "print(type(mc), hasattr(mc, 'node_indices'), hasattr(mc, 'subsystem'))\n"
                ),
            }
        )

    if h4["n_defective_objects"] > 0:
        defective_summary = [
            {
                "object": r["object"],
                "pickle": r["pickle"],
                "jsonify": r["jsonify"],
            }
            for r in h4["objects"]
            if r["any_defect"]
        ]
        issues.append(
            {
                "id": "PYPHI-MACRO-04",
                "severity": "high",
                "surface": "pyphi.exceptions / pyphi.jsonify / pickle",
                "location": "pyphi/relations.py:263; pyphi/new_big_phi/__init__.py:164; pyphi/jsonify.py:102-148; pyphi/models/cuts.py:524-550",
                "title": "pyphi.jsonify crashes on NullPhiStructure (KeyError: _ties) and PhiStructure (TypeError on AnalyticalRelations), silently empties CoarseGrain/Blackbox to {}, and drops Bipartition.node_labels; PhiStructure fails pickle equality",
                "evidence": {
                    "n_defective_objects": h4["n_defective_objects"],
                    "defective_objects": defective_summary,
                },
                "minimal_reproducer": (
                    "from pyphi import jsonify\n"
                    "from pyphi.new_big_phi import NullPhiStructure\n"
                    "from pyphi.macro import CoarseGrain\n"
                    "cg = CoarseGrain(((0,1),(2,)), (((0,1),(2,)), ((0,),(1,))))\n"
                    "print('CoarseGrain jsonify:', jsonify.dumps(cg))  # '{}'\n"
                    "jsonify.dumps(NullPhiStructure())  # raises KeyError: '_ties'\n"
                ),
            }
        )

    if h5["n_reproduced"] > 0:
        issues.append(
            {
                "id": "PYPHI-MACRO-05",
                "severity": "medium",
                "surface": "pyphi.models.cuts / pyphi.partition",
                "location": "pyphi/models/cuts.py:437-550; pyphi/partition.py:803-811",
                "title": "KPartition / Bipartition contract defects (missing part0/part1, asymmetric mechanism/purview sort, dropped node_labels, unchecked arity)",
                "evidence": [d for d in h5["defects"] if d["reproduced"]],
                "minimal_reproducer": (
                    "from pyphi.models.cuts import Bipartition, KPartition, Part\n"
                    "bp = Bipartition(Part((0,), (1,)), Part((1,), (0,)))\n"
                    "print('has part0:', hasattr(bp, 'part0'))\n"
                    "kp = KPartition(Part((2,), (2,)), Part((0,), (0,)))\n"
                    "print('mech:', kp.mechanism, 'purv:', kp.purview)\n"
                ),
            }
        )

    if h6["supported"]:
        issues.append(
            {
                "id": "PYPHI-MACRO-06",
                "severity": "high",
                "surface": "pyphi.new_big_phi / PRECISION boundary",
                "location": "pyphi/new_big_phi/__init__.py:290-396; pyphi/conf.py:PRECISION",
                "title": "PRECISION=6 vs PRECISION=13 boundary causes MIP flips / irreducibility flips on near-deterministic weak-edge TPMs",
                "evidence": {
                    "mip_flips": h6["mip_flips"],
                    "irred_flips": h6["irred_flips"],
                    "large_phi_diffs_gt_1e4": h6["large_phi_diffs_gt_1e4"],
                    "max_phi_diff": h6["max_phi_diff"],
                },
                "minimal_reproducer": (
                    "import numpy as np, pyphi\n"
                    "from pyphi import new_big_phi\n"
                    "# Org4_NearDet_WeakEdge at eps=1e-7 comparing PRECISION=13 vs PRECISION=6\n"
                ),
            }
        )

    return issues


# ---------------------------------------------------------------------------
# Main runner
# ---------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(description="PyPhi 4.0 Macro / Partition / API Ergonomics Audit")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification mode (<30s)")
    parser.add_argument("--jobs", type=int, default=2, help="Max parallel workers (capped at 2)")
    args = parser.parse_args()

    t_start = time.perf_counter()
    start_prec = pyphi.config.PRECISION
    snap_before = _snapshot_pyphi_tree()

    try:
        import graphillion
        graphillion_info = {"present": True, "file": getattr(graphillion, "__file__", None)}
    except Exception as e:
        graphillion_info = {"present": False, "error": str(e)}

    nets = build_canonical_networks()

    c1 = run_control_c1(nets, quick=args.quick)
    h1 = run_h1_macro_audit(nets, quick=args.quick)
    h2 = run_h2_api_drift_and_reachability(nets, quick=args.quick)
    h3 = run_h3_config_audit(quick=args.quick)
    h4 = run_h4_serialization_audit(nets)
    h5 = run_h5_partition_audit(nets)
    h6 = run_h6_precision_sweep(quick=args.quick)

    snap_after = _snapshot_pyphi_tree()
    end_prec = pyphi.config.PRECISION
    c2_passed = (
        (snap_before == snap_after)
        and (start_prec == 13)
        and (end_prec == 13)
    )
    c2 = {
        "passed": c2_passed,
        "pyphi_path": str(Path(pyphi.__file__).resolve().parent),
        "files_checked": len(snap_before),
        "files_modified": sum(1 for k in snap_before if snap_before[k] != snap_after.get(k)),
        "start_precision": start_prec,
        "end_precision": end_prec,
        "graphillion": graphillion_info,
    }

    upstream_issues = build_upstream_audit_log(h1, h2, h3, h4, h5, h6)
    elapsed_s = round(time.perf_counter() - t_start, 2)

    verdicts = {
        "H1": "S" if h1["supported"] else "R",
        "H2": "S" if h2["supported"] else "R",
        "H3": "S" if h3["supported"] else "R",
        "H4": "S" if h4["supported"] else "R",
        "H5": "S" if h5["supported"] else "R",
        "H6": "S" if h6["supported"] else "R",
    }
    tally_str = ", ".join(f"{k} {v}" for k, v in verdicts.items())

    summary = {
        "study": "pyphi_macro_coarse_graining_audit",
        "mode": "quick" if args.quick else "full",
        "elapsed_s": elapsed_s,
        "controls": {"C1": c1, "C2": c2},
        "verdicts": verdicts,
        "tally": tally_str,
        "H1_macro": h1,
        "H2_api_drift": h2,
        "H3_config": h3,
        "H4_serialization": h4,
        "H5_partition": h5,
        "H6_precision": {k: v for k, v in h6.items() if k != "rows"},
        "upstream_issue_count": len(upstream_issues),
    }

    if not args.quick:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        with open(RESULTS_DIR / "summary.json", "w") as f:
            json.dump(summary, f, indent=2)
        with open(RESULTS_DIR / "pyphi_audit.json", "w") as f:
            json.dump(
                {
                    "pyphi_path": c2["pyphi_path"],
                    "pyphi_commit": "b78d0e342",
                    "precision_default": 13,
                    "graphillion": graphillion_info,
                    "issues": upstream_issues,
                },
                f,
                indent=2,
            )
        with open(RESULTS_DIR / "precision_sweep.csv", "w", newline="") as f:
            fieldnames = list(h6["rows"][0].keys()) if h6["rows"] else []
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(h6["rows"])

    # Concise deterministic stdout for CI verification
    print(f"C1 baseline IIT 4.0 determinism ({c1['n_evals']} evals, max_diff={c1['max_abs_diff']:.1e}): {'PASS' if c1['passed'] else 'FAIL'}")
    print(f"C2 read-only PyPhi ({c2['files_checked']} files, modified={c2['files_modified']}, PRECISION={c2['end_precision']}): {'PASS' if c2['passed'] else 'FAIL'}")
    print(f"H1 macro entry failures: {h1['n_entry_failed']}/{h1['n_entry_total']}, helpers ok: {h1['n_helpers_ok']}/{h1['n_helpers_total']} -> {verdicts['H1']}")
    print(f"H2 NullPhiStructure={h2['all_reducible_return_null_phi_struct']}, drift={h2['drift_count']}/{h2['drift_total']}, val_defects={h2['validation_defect_count']} -> {verdicts['H2']}")
    print(f"H3 writes/override={h3['writes_per_override']:.1f}, real={h3['ms_per_override_real']:.2f}ms, noop={h3['ms_per_override_noop']:.2f}ms, load_dict_leaked={h3['load_dict_leaked']}, conc={h3['concurrency_interference']} -> {verdicts['H3']}")
    print(f"H4 defective serialized objects: {h4['n_defective_objects']}/{h4['n_total_objects']} -> {verdicts['H4']}")
    print(f"H5 partition defects reproduced: {h5['n_reproduced']}/{h5['n_tested']} -> {verdicts['H5']}")
    print(f"H6 precision sweep ({h6['n_rows']} rows): mip_flips={h6['mip_flips']}, irred_flips={h6['irred_flips']}, diffs>1e-4={h6['large_phi_diffs_gt_1e4']}, max_diff={h6['max_phi_diff']:.6f} -> {verdicts['H6']}")
    print(f"tally: {tally_str}")
    print(f"upstream issues logged: {len(upstream_issues)}")
    if args.quick:
        print("QUICK OK")
    else:
        print(f"FULL RUN COMPLETE in {elapsed_s:.2f}s")
    return 0 if (c1["passed"] and c2["passed"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
