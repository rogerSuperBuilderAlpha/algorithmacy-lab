#!/usr/bin/env python3
"""Exact IIT-4.0 study: Free-Riding, Sabotage, and Defection in Mediated Collectives (n = 4).

Models a 4-node mediated collective (P, A, B, C) under three collective rules
(Quorum-2of3, Unanimous-AND, Division-of-Labor-XOR), sweeping Peer C's alignment
s in [-1, +1], constant free-riders (const0, const1), 2-of-3 defectors,
platform input quarantine, and controls (C1-C3), plus a structured PyPhi
upstream issue audit.

Usage:
  python -m org_frontier.studies.coalition_sabotage_free_riding_n4.study --jobs 2
  python -m org_frontier.studies.coalition_sabotage_free_riding_n4.study --quick --jobs 2
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import os
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import convert, exceptions, new_big_phi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"

NODE_NAMES = ("P", "A", "B", "C")
SUBSETS_GE2: List[Tuple[int, ...]] = [
    s for k in (2, 3, 4) for s in itertools.combinations(range(4), k)
]
SUBSET_LABELS: Dict[Tuple[int, ...], str] = {
    s: "".join(NODE_NAMES[i] for i in s) for s in SUBSETS_GE2
}
RULES = ("Quorum-2of3", "Unanimous-AND", "Division-of-Labor-XOR")
QUARANTINE_RULES = ("AND_AB", "OR_AB", "XOR_AB")


@dataclass(frozen=True)
class CellSpec:
    cell_id: str
    block: str
    rule: str
    s_a: float
    s_b: float
    s_c: float
    eps: float
    const_c: Optional[str] = None  # None, "const0", "const1"
    quarantine_rule: Optional[str] = None  # None, "AND_AB", "OR_AB", "XOR_AB"
    reverse_order: bool = False  # C1 node-reversal permutation (3, 2, 1, 0)


def build_tpm(spec: CellSpec) -> np.ndarray:
    """Build exact 16x4 state-by-node TPM in PyPhi LOLI order."""
    tpm = np.zeros((16, 4), dtype=float)
    eps = spec.eps
    s_peers = (spec.s_a, spec.s_b, spec.s_c)

    for idx in range(16):
        P, A, B, C = convert.le_index2state(idx, 4)
        if spec.quarantine_rule is None:
            if spec.rule == "Quorum-2of3":
                f_p = 1.0 if (A + B + C >= 2) else 0.0
            elif spec.rule == "Unanimous-AND":
                f_p = 1.0 if (A == 1 and B == 1 and C == 1) else 0.0
            elif spec.rule == "Division-of-Labor-XOR":
                f_p = float(A ^ B ^ C)
            else:
                raise ValueError(f"Unknown rule: {spec.rule}")
        else:
            if spec.quarantine_rule == "AND_AB":
                f_p = 1.0 if (A == 1 and B == 1) else 0.0
            elif spec.quarantine_rule == "OR_AB":
                f_p = 1.0 if (A == 1 or B == 1) else 0.0
            elif spec.quarantine_rule == "XOR_AB":
                f_p = float(A ^ B)
            else:
                raise ValueError(f"Unknown quarantine_rule: {spec.quarantine_rule}")

        p_p = (1.0 - eps) * f_p + eps * (1.0 - f_p)
        tpm[idx, 0] = p_p

        for k in range(3):
            if k == 2 and spec.const_c == "const0":
                p_k = eps
            elif k == 2 and spec.const_c == "const1":
                p_k = 1.0 - eps
            else:
                p_k = 0.5 + 0.5 * (1.0 - 2.0 * eps) * s_peers[k] * (2.0 * P - 1.0)
            tpm[idx, k + 1] = p_k

    if spec.reverse_order:
        # Permute node indices (P,A,B,C) -> (C,B,A,P), i.e., new_idx i corresponds to old_idx 3-i
        rev = np.zeros_like(tpm)
        for new_idx in range(16):
            new_st = convert.le_index2state(new_idx, 4)
            old_st = new_st[::-1]
            old_idx = convert.state2le_index(old_st)
            rev[new_idx, :] = tpm[old_idx, ::-1]
        return rev

    return tpm


def _canonical_subset_label(subset: Tuple[int, ...], reverse_order: bool) -> str:
    if not reverse_order:
        return SUBSET_LABELS[subset]
    orig = tuple(sorted(3 - i for i in subset))
    return SUBSET_LABELS[orig]


def _canonical_state_str(state: Tuple[int, ...], reverse_order: bool) -> str:
    st = state[::-1] if reverse_order else state
    return "".join(str(b) for b in st)


def evaluate_cell(spec: CellSpec, check_mc: bool = True) -> Dict[str, Any]:
    """Evaluate exact IIT-4.0 Phi on all 16 states and all 11 subsets (|S| >= 2)."""
    t0 = time.perf_counter()
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    tpm = build_tpm(spec)
    labels = ("C", "B", "A", "P") if spec.reverse_order else NODE_NAMES
    net = pyphi.Network(tpm, node_labels=labels)

    sub_raw_phis: Dict[str, List[Optional[float]]] = {lbl: [] for lbl in SUBSET_LABELS.values()}
    sub_pos_phis: Dict[str, List[float]] = {lbl: [] for lbl in SUBSET_LABELS.values()}
    sub_neg_counts: Dict[str, int] = {lbl: 0 for lbl in SUBSET_LABELS.values()}
    sub_pos_counts: Dict[str, int] = {lbl: 0 for lbl in SUBSET_LABELS.values()}
    sub_unreach_counts: Dict[str, int] = {lbl: 0 for lbl in SUBSET_LABELS.values()}

    state_records: Dict[str, Dict[str, Any]] = {}
    top_ties_counts: Dict[str, int] = {lbl: 0 for lbl in SUBSET_LABELS.values()}
    c_in_top_ties_states = 0
    pabc_in_top_ties_states = 0
    pab_in_top_ties_states = 0
    tied_top_states = 0
    reachable_whole_states = 0

    # PyPhi audit counters
    total_neg_events = 0
    min_raw_phi_overall = 0.0
    min_raw_phi_info: Optional[Dict[str, Any]] = None
    total_unreach_events = 0
    whole_cause_tie_states = 0
    whole_effect_tie_states = 0
    max_cause_ties = 0
    max_effect_ties = 0
    mc_silent_tie_drops = 0
    mc_attr_errors = 0
    mc_null_on_unreach = 0

    for idx in range(16):
        st = convert.le_index2state(idx, 4)
        st_canon = _canonical_state_str(st, spec.reverse_order)

        st_pos: Dict[str, float] = {}
        st_raw: Dict[str, Optional[float]] = {}
        whole_n_cause_ties = 0
        whole_n_effect_ties = 0
        whole_reachable = True

        for subset in SUBSETS_GE2:
            lbl = _canonical_subset_label(subset, spec.reverse_order)
            try:
                sub = pyphi.Subsystem(net, st, subset)
                sia = new_big_phi.sia(sub)
                raw_val = float(sia.phi)
                pos_val = max(0.0, raw_val)
                st_raw[lbl] = raw_val
                st_pos[lbl] = pos_val
                sub_raw_phis[lbl].append(raw_val)
                sub_pos_phis[lbl].append(pos_val)

                if raw_val < -1e-12:
                    sub_neg_counts[lbl] += 1
                    total_neg_events += 1
                    if raw_val < min_raw_phi_overall:
                        min_raw_phi_overall = raw_val
                        min_raw_phi_info = {
                            "state": st_canon,
                            "subset": lbl,
                            "phi": raw_val,
                        }
                elif raw_val > 1e-12:
                    sub_pos_counts[lbl] += 1

                if lbl == "PABC":
                    reachable_whole_states += 1
                    ss = getattr(sia, "system_state", None)
                    if ss is not None:
                        c_ties = len(getattr(ss.cause, "ties", ()))
                        e_ties = len(getattr(ss.effect, "ties", ()))
                        whole_n_cause_ties = c_ties
                        whole_n_effect_ties = e_ties
                        if c_ties > 1:
                            whole_cause_tie_states += 1
                        if e_ties > 1:
                            whole_effect_tie_states += 1
                        max_cause_ties = max(max_cause_ties, c_ties)
                        max_effect_ties = max(max_effect_ties, e_ties)

            except exceptions.StateUnreachableError:
                sub_unreach_counts[lbl] += 1
                total_unreach_events += 1
                st_raw[lbl] = None
                st_pos[lbl] = 0.0
                sub_raw_phis[lbl].append(None)
                sub_pos_phis[lbl].append(0.0)
                if lbl == "PABC":
                    whole_reachable = False

        top_phi = max(st_pos.values()) if st_pos else 0.0
        if top_phi > 1e-12:
            top_ties = sorted(
                lbl for lbl, v in st_pos.items() if abs(v - top_phi) <= 1e-9
            )
        else:
            top_ties = []

        for lbl in top_ties:
            top_ties_counts[lbl] += 1
        if any("C" in lbl for lbl in top_ties):
            c_in_top_ties_states += 1
        if "PABC" in top_ties:
            pabc_in_top_ties_states += 1
        if "PAB" in top_ties:
            pab_in_top_ties_states += 1
        if len(top_ties) > 1:
            tied_top_states += 1

        # Audit maximal_complex() on tied states and unreachable states
        if check_mc and (len(top_ties) > 1 or not whole_reachable):
            try:
                mc = new_big_phi.maximal_complex(net, st)
                if not whole_reachable:
                    if type(mc).__name__ == "NullPhiStructure" or getattr(mc, "phi", 0.0) == 0.0:
                        mc_null_on_unreach += 1
                elif len(top_ties) > 1:
                    # maximal_complex returns a single complex, silently dropping ties
                    mc_silent_tie_drops += 1
            except AttributeError:
                mc_attr_errors += 1
            except exceptions.StateUnreachableError:
                pass

        state_records[st_canon] = {
            "top_phi": round(top_phi, 12),
            "top_ties": top_ties,
            "whole_raw_phi": None if st_raw["PABC"] is None else round(st_raw["PABC"], 12),
            "whole_pos_phi": round(st_pos["PABC"], 12),
            "pab_pos_phi": round(st_pos["PAB"], 12),
            "pab_raw_phi": None if st_raw["PAB"] is None else round(st_raw["PAB"], 12),
            "pa_pos_phi": round(st_pos["PA"], 12),
            "pb_pos_phi": round(st_pos["PB"], 12),
            "pc_pos_phi": round(st_pos["PC"], 12),
            "pac_pos_phi": round(st_pos["PAC"], 12),
            "pbc_pos_phi": round(st_pos["PBC"], 12),
            "whole_n_cause_ties": whole_n_cause_ties,
            "whole_n_effect_ties": whole_n_effect_ties,
        }

    subset_summary = {}
    for lbl in SUBSET_LABELS.values():
        raw_vals = [v for v in sub_raw_phis[lbl] if v is not None]
        pos_vals = sub_pos_phis[lbl]
        subset_summary[lbl] = {
            "max_phi": round(max(pos_vals), 12),
            "mean_pos_phi": round(float(np.mean(pos_vals)), 12),
            "min_raw_phi": round(min(raw_vals), 12) if raw_vals else None,
            "pos_states": sub_pos_counts[lbl],
            "neg_states": sub_neg_counts[lbl],
            "unreach_states": sub_unreach_counts[lbl],
        }

    # Check internal A <-> B symmetry when s_a == s_b
    ab_pos_max_diff = 0.0
    ab_raw_max_diff = 0.0
    if abs(spec.s_a - spec.s_b) < 1e-12:
        for st_canon, rec in state_records.items():
            # Swap A and B bits in state string (P, A, B, C) -> (P, B, A, C)
            sw_st = st_canon[0] + st_canon[2] + st_canon[1] + st_canon[3]
            sw_rec = state_records[sw_st]
            ab_pos_max_diff = max(
                ab_pos_max_diff,
                abs(rec["pa_pos_phi"] - sw_rec["pb_pos_phi"]),
                abs(rec["pac_pos_phi"] - sw_rec["pbc_pos_phi"]),
            )
            if rec["whole_raw_phi"] is not None and sw_rec["whole_raw_phi"] is not None:
                ab_raw_max_diff = max(
                    ab_raw_max_diff,
                    abs(rec["whole_raw_phi"] - sw_rec["whole_raw_phi"]),
                )

    elapsed = time.perf_counter() - t0
    return {
        "cell_id": spec.cell_id,
        "block": spec.block,
        "rule": spec.rule,
        "s_a": spec.s_a,
        "s_b": spec.s_b,
        "s_c": spec.s_c,
        "eps": spec.eps,
        "const_c": spec.const_c,
        "quarantine_rule": spec.quarantine_rule,
        "reverse_order": spec.reverse_order,
        "elapsed_s": round(elapsed, 3),
        "whole_max_phi": subset_summary["PABC"]["max_phi"],
        "whole_mean_pos_phi": subset_summary["PABC"]["mean_pos_phi"],
        "pab_max_phi": subset_summary["PAB"]["max_phi"],
        "pab_mean_pos_phi": subset_summary["PAB"]["mean_pos_phi"],
        "reachable_whole_states": reachable_whole_states,
        "c_in_top_ties_states": c_in_top_ties_states,
        "pabc_in_top_ties_states": pabc_in_top_ties_states,
        "pab_in_top_ties_states": pab_in_top_ties_states,
        "tied_top_states": tied_top_states,
        "top_ties_counts": {k: v for k, v in top_ties_counts.items() if v > 0},
        "subset_summary": subset_summary,
        "ab_pos_max_diff": round(ab_pos_max_diff, 12),
        "ab_raw_max_diff": round(ab_raw_max_diff, 12),
        "audit": {
            "total_neg_events": total_neg_events,
            "min_raw_phi_overall": round(min_raw_phi_overall, 12),
            "min_raw_phi_info": min_raw_phi_info,
            "total_unreach_events": total_unreach_events,
            "whole_cause_tie_states": whole_cause_tie_states,
            "whole_effect_tie_states": whole_effect_tie_states,
            "max_cause_ties": max_cause_ties,
            "max_effect_ties": max_effect_ties,
            "mc_silent_tie_drops": mc_silent_tie_drops,
            "mc_attr_errors": mc_attr_errors,
            "mc_null_on_unreach": mc_null_on_unreach,
        },
        "states": state_records,
    }


def build_grid(quick: bool = False) -> List[CellSpec]:
    cells: List[CellSpec] = []
    if quick:
        # Fast deterministic subset covering cardinal s in {-1, 0, +1}, const0/const1, quarantine, and C2 null
        for rule in RULES:
            for s_c in (-1.0, 0.0, 1.0):
                cells.append(CellSpec(f"B1_{rule}_s{s_c:+.2f}_e0.01", "B1_sweep", rule, 1.0, 1.0, s_c, 0.01))
            for cm in ("const0", "const1"):
                cells.append(CellSpec(f"B2_{rule}_{cm}_e0.01", "B2_const", rule, 1.0, 1.0, 0.0, 0.01, const_c=cm))
            cells.append(CellSpec(f"C2_{rule}_null_e0.01", "C2_null", rule, 0.0, 0.0, 0.0, 0.01))
        for qrule in QUARANTINE_RULES:
            cells.append(CellSpec(f"B4_{qrule}_s-1.00_e0.01", "B4_quarantine", qrule, 1.0, 1.0, -1.0, 0.01, quarantine_rule=qrule))
        return cells

    # Block 1: Single-peer s-sweep (27 cells at eps=0.01 + 9 deterministic cells at eps=0.0)
    s_grid = (-1.0, -0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75, 1.0)
    for rule in RULES:
        for s_c in s_grid:
            cells.append(CellSpec(f"B1_{rule}_s{s_c:+.2f}_e0.01", "B1_sweep", rule, 1.0, 1.0, s_c, 0.01))
        for s_c in (-1.0, 0.0, 1.0):
            cells.append(CellSpec(f"B1D_{rule}_s{s_c:+.2f}_e0.00", "B1_det", rule, 1.0, 1.0, s_c, 0.0))

    # Block 2: Constant free-rider modes (6 cells)
    for rule in RULES:
        for cm in ("const0", "const1"):
            cells.append(CellSpec(f"B2_{rule}_{cm}_e0.01", "B2_const", rule, 1.0, 1.0, 0.0, 0.01, const_c=cm))

    # Block 3: Two-of-three defectors (15 cells)
    two_profiles = [
        ("ff", 0.0, 0.0),
        ("ss", -1.0, -1.0),
        ("sf", -1.0, 0.0),
        ("s05_s05", -0.5, -0.5),
        ("c05_s05", 0.5, -0.5),
    ]
    for rule in RULES:
        for tag, sb, sc in two_profiles:
            cells.append(CellSpec(f"B3_{rule}_{tag}_e0.01", "B3_two_defectors", rule, 1.0, sb, sc, 0.01))

    # Block 4: Platform input quarantine (6 cells)
    for qrule in QUARANTINE_RULES:
        for s_c in (-1.0, 0.0):
            cells.append(
                CellSpec(
                    f"B4_{qrule}_s{s_c:+.2f}_e0.01",
                    "B4_quarantine",
                    qrule,
                    1.0,
                    1.0,
                    s_c,
                    0.01,
                    quarantine_rule=qrule,
                )
            )

    # Block 5: Controls
    # C1: Node-reversal permutation symmetry (6 cells)
    for rule in RULES:
        for s_c in (-1.0, 0.0):
            cells.append(
                CellSpec(
                    f"C1_{rule}_s{s_c:+.2f}_rev_e0.01",
                    "C1_perm_rev",
                    rule,
                    1.0,
                    1.0,
                    s_c,
                    0.01,
                    reverse_order=True,
                )
            )
    # C2: All-free-rider null (3 cells)
    for rule in RULES:
        cells.append(CellSpec(f"C2_{rule}_null_e0.01", "C2_null", rule, 0.0, 0.0, 0.0, 0.01))
    # C3: Higher noise eps=0.10 (9 cells)
    for rule in RULES:
        for s_c in (-1.0, 0.0, 1.0):
            cells.append(CellSpec(f"C3_{rule}_s{s_c:+.2f}_e0.10", "C3_noise010", rule, 1.0, 1.0, s_c, 0.10))

    return cells


def run_pyphi_direct_probes(results_by_id: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    """Run targeted minimal reproducers for PyPhi upstream issues discovered on these TPMs."""
    pyphi_root = str(Path(pyphi.__file__).resolve().parent)

    # Probe 1: StateUnreachableError pickle double-wrapping
    err = exceptions.StateUnreachableError((0, 0, 1, 0))
    orig_msg = str(err)
    unpickled_msg = str(pickle.loads(pickle.dumps(err)))
    pickle_doubled = unpickled_msg != orig_msg

    # Probe 2: VALIDATE_SUBSYSTEM_STATES = False bypassed on deterministic Unanimous-AND s=-1
    spec_det = CellSpec("probe_det", "B1_det", "Unanimous-AND", 1.0, 1.0, -1.0, 0.0)
    net_det = pyphi.Network(build_tpm(spec_det), node_labels=NODE_NAMES)
    prev_val = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    bypass_raised = False
    bypass_state = None
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        for idx in range(16):
            st = convert.le_index2state(idx, 4)
            try:
                pyphi.Subsystem(net_det, st, (0, 1, 2, 3))
            except exceptions.StateUnreachableError:
                bypass_raised = True
                bypass_state = st
                break
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = prev_val

    # Probe 3: Node-reversal permutation symmetry break on negative-Phi states
    perm_breaks = []
    for rule in RULES:
        for s_c in (-1.0, 0.0):
            base_id = f"B1_{rule}_s{s_c:+.2f}_e0.01"
            rev_id = f"C1_{rule}_s{s_c:+.2f}_rev_e0.01"
            if base_id in results_by_id and rev_id in results_by_id:
                b = results_by_id[base_id]
                r = results_by_id[rev_id]
                pos_diffs = []
                raw_diffs = []
                for st_str in b["states"]:
                    bw = b["states"][st_str]["whole_raw_phi"]
                    rw = r["states"][st_str]["whole_raw_phi"]
                    bp = b["states"][st_str]["whole_pos_phi"]
                    rp = r["states"][st_str]["whole_pos_phi"]
                    if abs(bp - rp) > 1e-9:
                        pos_diffs.append({"state": st_str, "base": bp, "rev": rp, "diff": abs(bp - rp)})
                    if bw is not None and rw is not None and abs(bw - rw) > 1e-9:
                        raw_diffs.append({"state": st_str, "base": bw, "rev": rw, "diff": abs(bw - rw)})
                if raw_diffs or pos_diffs:
                    perm_breaks.append({
                        "rule": rule,
                        "s_c": s_c,
                        "n_pos_breaks": len(pos_diffs),
                        "n_raw_breaks": len(raw_diffs),
                        "max_raw_diff": max((d["diff"] for d in raw_diffs), default=0.0),
                        "example_raw_break": raw_diffs[0] if raw_diffs else None,
                    })

    # Probe 4: XOR s=+1 vs s=-1 raw negative-Phi symmetry break
    xor_parity_raw_breaks = []
    b_plus = results_by_id.get("B1_Division-of-Labor-XOR_s+1.00_e0.01")
    b_minus = results_by_id.get("B1_Division-of-Labor-XOR_s-1.00_e0.01")
    if b_plus and b_minus:
        # Mapping (P, A, B, C) at s=+1 to (P, A, B, 1-C) at s=-1:
        # Notice P_next(A,B,1-C) = 1 - (A^B^C), so flipping both P and C? Let's check exact mapping:
        # If we flip C -> 1-C, then P_next = A^B^(1-C) = 1 - (A^B^C), while A,B follow P and C follows 1-P.
        # Under relabeling C -> 1-C only: P_next flips, so it's not identical unless we check sorted multisets of raw_phi!
        plus_raws = sorted(rec["whole_raw_phi"] for rec in b_plus["states"].values() if rec["whole_raw_phi"] is not None)
        minus_raws = sorted(rec["whole_raw_phi"] for rec in b_minus["states"].values() if rec["whole_raw_phi"] is not None)
        for p_v, m_v in zip(plus_raws, minus_raws):
            if abs(p_v - m_v) > 1e-9:
                xor_parity_raw_breaks.append({"s_plus": p_v, "s_minus": m_v, "diff": abs(p_v - m_v)})

    # Aggregate audit statistics across all cells
    total_neg_events = sum(r["audit"]["total_neg_events"] for r in results_by_id.values())
    cells_with_neg = sum(1 for r in results_by_id.values() if r["audit"]["total_neg_events"] > 0)
    total_unreach = sum(r["audit"]["total_unreach_events"] for r in results_by_id.values())
    total_mc_tie_drops = sum(r["audit"]["mc_silent_tie_drops"] for r in results_by_id.values())
    total_mc_attr_err = sum(r["audit"]["mc_attr_errors"] for r in results_by_id.values())
    total_mc_null_unreach = sum(r["audit"]["mc_null_on_unreach"] for r in results_by_id.values())
    total_cause_tie_states = sum(r["audit"]["whole_cause_tie_states"] for r in results_by_id.values())
    total_effect_tie_states = sum(r["audit"]["whole_effect_tie_states"] for r in results_by_id.values())

    # Compare negative-Phi rate in cooperative (s > 0) vs sabotage (s < 0) vs free-riding (s == 0) in B1
    b1_neg_by_regime = {"sabotage_s<0": 0, "freerider_s=0": 0, "coop_s>0": 0}
    for r in results_by_id.values():
        if r["block"] == "B1_sweep":
            if r["s_c"] < 0:
                b1_neg_by_regime["sabotage_s<0"] += r["audit"]["total_neg_events"]
            elif r["s_c"] == 0:
                b1_neg_by_regime["freerider_s=0"] += r["audit"]["total_neg_events"]
            else:
                b1_neg_by_regime["coop_s>0"] += r["audit"]["total_neg_events"]

    min_phi_cell = min(
        results_by_id.values(),
        key=lambda r: r["audit"]["min_raw_phi_overall"],
    )

    return {
        "pyphi_path": pyphi_root,
        "pyphi_commit": "b78d0e342",
        "stub_graphillion": True,
        "summary_counts": {
            "cells_evaluated": len(results_by_id),
            "cells_with_negative_phi": cells_with_neg,
            "total_negative_phi_events": total_neg_events,
            "b1_negative_phi_by_regime": b1_neg_by_regime,
            "min_raw_phi_overall": min_phi_cell["audit"]["min_raw_phi_overall"],
            "min_raw_phi_cell": min_phi_cell["cell_id"],
            "min_raw_phi_detail": min_phi_cell["audit"]["min_raw_phi_info"],
            "total_unreachable_state_events": total_unreach,
            "whole_cause_tie_states": total_cause_tie_states,
            "whole_effect_tie_states": total_effect_tie_states,
            "mc_silent_tie_drops": total_mc_tie_drops,
            "mc_attr_errors": total_mc_attr_err,
            "mc_null_on_unreach": total_mc_null_unreach,
        },
        "issues": [
            {
                "id": "PYPHI-NEG-SYM-01",
                "severity": "high",
                "location": "pyphi/new_big_phi/__init__.py:345-395",
                "title": "Negative sia.phi short-circuiting breaks node-relabeling permutation symmetry on stochastic cooperative & sabotage TPMs",
                "reproduced": len(perm_breaks) > 0,
                "details": perm_breaks,
            },
            {
                "id": "PYPHI-MC-TIES-02",
                "severity": "medium",
                "location": "pyphi/new_big_phi/__init__.py:maximal_complex",
                "title": "maximal_complex() silently drops tied maximal complexes and returns NullPhiStructure on unreachable states",
                "reproduced": total_mc_tie_drops > 0 or total_mc_null_unreach > 0,
                "mc_silent_tie_drops": total_mc_tie_drops,
                "mc_attr_errors": total_mc_attr_err,
                "mc_null_on_unreach": total_mc_null_unreach,
            },
            {
                "id": "PYPHI-UNREACH-PICKLE-03",
                "severity": "low",
                "location": "pyphi/exceptions.py:13-19",
                "title": "StateUnreachableError lacks __reduce__, double-wrapping message when pickled across worker processes",
                "reproduced": pickle_doubled,
                "orig_msg": orig_msg,
                "unpickled_msg": unpickled_msg,
            },
            {
                "id": "PYPHI-VAL-BYPASS-04",
                "severity": "medium",
                "location": "pyphi/subsystem.py:111-113 and pyphi/tpm.py:697-699",
                "title": "config.VALIDATE_SUBSYSTEM_STATES = False is silently bypassed because _backward_tpm unconditionally raises StateUnreachableError",
                "reproduced": bypass_raised,
                "example_state": list(bypass_state) if bypass_state else None,
            },
            {
                "id": "PYPHI-PARITY-RAW-05",
                "severity": "info",
                "location": "pyphi/new_big_phi/__init__.py:345-395",
                "title": "Division-of-Labor-XOR s=+1 vs s=-1 raw negative-Phi multiset check",
                "n_raw_mismatches": len(xor_parity_raw_breaks),
                "examples": xor_parity_raw_breaks[:3],
            },
        ],
    }


def score_hypotheses(results_by_id: Dict[str, Dict[str, Any]], quick: bool = False) -> Dict[str, Any]:
    verdicts: Dict[str, Dict[str, Any]] = {}

    # H1: Free-rider expulsion and rule-dependent triad survival
    h1_whole_zero = all(
        results_by_id[f"B1_{r}_s+0.00_e0.01"]["whole_max_phi"] <= 1e-12 for r in RULES
    )
    h1_c_expelled = all(
        results_by_id[f"B1_{r}_s+0.00_e0.01"]["c_in_top_ties_states"] == 0 for r in RULES
    )
    pab_q = results_by_id["B1_Quorum-2of3_s+0.00_e0.01"]["pab_max_phi"]
    pab_a = results_by_id["B1_Unanimous-AND_s+0.00_e0.01"]["pab_max_phi"]
    pab_x = results_by_id["B1_Division-of-Labor-XOR_s+0.00_e0.01"]["pab_max_phi"]
    h1_triad_split = (pab_q > 0.10) and (pab_a > 0.10) and (pab_x <= 1e-12)
    verdicts["H1"] = {
        "supported": bool(h1_whole_zero and h1_c_expelled and h1_triad_split),
        "whole_zero_3of3": h1_whole_zero,
        "c_expelled_3of3": h1_c_expelled,
        "pab_quorum": pab_q,
        "pab_and": pab_a,
        "pab_xor": pab_x,
    }

    # H2: Adversarial integration at s = -1.0
    sab_whole = {r: results_by_id[f"B1_{r}_s-1.00_e0.01"]["whole_max_phi"] for r in RULES}
    sab_top = {r: results_by_id[f"B1_{r}_s-1.00_e0.01"]["pabc_in_top_ties_states"] for r in RULES}
    h2_all_pos = all(v > 0.10 for v in sab_whole.values())
    h2_top_ge2 = sum(1 for v in sab_top.values() if v >= 1) >= 2
    verdicts["H2"] = {
        "supported": bool(h2_all_pos and h2_top_ge2),
        "whole_max_phi_s_minus1": sab_whole,
        "pabc_in_top_ties_states": sab_top,
    }

    # H3: Parity symmetry vs monotone asymmetry (s = +1 vs s = -1)
    xp = results_by_id["B1_Division-of-Labor-XOR_s+1.00_e0.01"]
    xm = results_by_id["B1_Division-of-Labor-XOR_s-1.00_e0.01"]
    xor_max_diff = abs(xp["whole_max_phi"] - xm["whole_max_phi"])
    xor_mean_diff = abs(xp["whole_mean_pos_phi"] - xm["whole_mean_pos_phi"])
    xor_sym = (xor_max_diff <= 1e-9) and (xor_mean_diff <= 1e-9)

    mono_shifts = {}
    for r in ("Quorum-2of3", "Unanimous-AND"):
        vp = results_by_id[f"B1_{r}_s+1.00_e0.01"]["whole_max_phi"]
        vm = results_by_id[f"B1_{r}_s-1.00_e0.01"]["whole_max_phi"]
        rel = round(abs(vm - vp) / vp, 6) if vp > 1e-12 else None
        mono_shifts[r] = {"s_plus1": vp, "s_minus1": vm, "rel_shift": rel}
    mono_ge10 = any(d["rel_shift"] is not None and d["rel_shift"] >= 0.10 for d in mono_shifts.values())
    verdicts["H3"] = {
        "supported": bool(xor_sym and mono_ge10),
        "xor_max_diff": xor_max_diff,
        "xor_mean_diff": xor_mean_diff,
        "monotone_shifts": mono_shifts,
    }

    # H5: Constant free-rider split (runs in both quick and full)
    const_whole_zero = all(
        results_by_id[f"B2_{r}_{cm}_e0.01"]["whole_max_phi"] <= 1e-12
        for r in RULES
        for cm in ("const0", "const1")
    )
    and_c0 = results_by_id["B2_Unanimous-AND_const0_e0.01"]["pab_max_phi"]
    and_c1 = results_by_id["B2_Unanimous-AND_const1_e0.01"]["pab_max_phi"]
    xor_c0 = results_by_id["B2_Division-of-Labor-XOR_const0_e0.01"]["pab_max_phi"]
    xor_c1 = results_by_id["B2_Division-of-Labor-XOR_const1_e0.01"]["pab_max_phi"]
    q_c0 = results_by_id["B2_Quorum-2of3_const0_e0.01"]["pab_max_phi"]
    q_c1 = results_by_id["B2_Quorum-2of3_const1_e0.01"]["pab_max_phi"]
    h5_ok = const_whole_zero and (and_c0 < 0.01) and (and_c1 > 0.50) and (xor_c0 > 0.50) and (xor_c1 > 0.50)
    verdicts["H5"] = {
        "supported": bool(h5_ok),
        "const_whole_zero_6of6": const_whole_zero,
        "pab_and_const0": and_c0,
        "pab_and_const1": and_c1,
        "pab_xor_const0": xor_c0,
        "pab_xor_const1": xor_c1,
        "pab_quorum_const0": q_c0,
        "pab_quorum_const1": q_c1,
    }

    # C2: All-free-rider null (runs in both quick and full)
    c2_pass = all(
        max(s["max_phi"] for s in results_by_id[f"C2_{r}_null_e0.01"]["subset_summary"].values()) <= 1e-12
        for r in RULES
    )
    verdicts["C2"] = {"pass": bool(c2_pass)}

    # Quarantine part of H6 (runs in both quick and full)
    q_whole_zero = all(
        results_by_id[f"B4_{qr}_s-1.00_e0.01"]["whole_max_phi"] <= 1e-12 for qr in QUARANTINE_RULES
    )
    q_c_expelled = all(
        results_by_id[f"B4_{qr}_s-1.00_e0.01"]["c_in_top_ties_states"] == 0 for qr in QUARANTINE_RULES
    )
    q_pab = {qr: results_by_id[f"B4_{qr}_s-1.00_e0.01"]["pab_max_phi"] for qr in QUARANTINE_RULES}
    h6b_ok = q_whole_zero and q_c_expelled and all(v > 0.50 for v in q_pab.values())

    if quick:
        verdicts["H6b_quarantine"] = {
            "supported": bool(h6b_ok),
            "q_whole_zero_3of3": q_whole_zero,
            "q_c_expelled_3of3": q_c_expelled,
            "q_pab_max_phi": q_pab,
        }
        return verdicts

    # H4: V-shaped coupling profile across 9-point s-sweep
    s_pos = (0.0, 0.25, 0.5, 0.75, 1.0)
    s_neg = (0.0, -0.25, -0.5, -0.75, -1.0)
    h4_details = {}
    strict_min_all = True
    mono_rules = 0
    for r in RULES:
        vals_pos = [results_by_id[f"B1_{r}_s{s:+.2f}_e0.01"]["whole_max_phi"] for s in s_pos]
        vals_neg = [results_by_id[f"B1_{r}_s{s:+.2f}_e0.01"]["whole_max_phi"] for s in s_neg]
        smin = (vals_pos[0] <= 1e-12) and all(v > 1e-12 for v in vals_pos[1:] + vals_neg[1:])
        if not smin:
            strict_min_all = False
        m_pos = all(vals_pos[i + 1] >= vals_pos[i] - 1e-9 for i in range(len(vals_pos) - 1))
        m_neg = all(vals_neg[i + 1] >= vals_neg[i] - 1e-9 for i in range(len(vals_neg) - 1))
        if m_pos and m_neg:
            mono_rules += 1
        h4_details[r] = {
            "strict_min_at_0": smin,
            "mono_pos": m_pos,
            "mono_neg": m_neg,
            "vals_pos": vals_pos,
            "vals_neg": vals_neg,
        }
    verdicts["H4"] = {
        "supported": bool(strict_min_all and mono_rules >= 2),
        "strict_min_all": strict_min_all,
        "mono_rules_count": mono_rules,
        "details": h4_details,
    }

    # H6 full: Two-of-three defection + quarantine
    ss_whole = {r: results_by_id[f"B3_{r}_ss_e0.01"]["whole_max_phi"] for r in RULES}
    ff_whole = {r: results_by_id[f"B3_{r}_ff_e0.01"]["whole_max_phi"] for r in RULES}
    h6a_ok = (sum(1 for v in ss_whole.values() if v > 0.10) >= 2) and all(v <= 1e-12 for v in ff_whole.values())
    verdicts["H6"] = {
        "supported": bool(h6a_ok and h6b_ok),
        "h6a_two_defectors_ok": h6a_ok,
        "h6b_quarantine_ok": h6b_ok,
        "two_saboteurs_whole_max_phi": ss_whole,
        "two_freeriders_whole_max_phi": ff_whole,
        "quarantine_pab_max_phi": q_pab,
    }

    # C1: Peer permutation symmetry (positive Phi match on node reversal + internal A<->B check)
    c1_pos_max_diff = 0.0
    c1_raw_max_diff = 0.0
    for r in RULES:
        for s_c in (-1.0, 0.0):
            b = results_by_id[f"B1_{r}_s{s_c:+.2f}_e0.01"]
            rv = results_by_id[f"C1_{r}_s{s_c:+.2f}_rev_e0.01"]
            c1_pos_max_diff = max(c1_pos_max_diff, b["ab_pos_max_diff"])
            for st_str in b["states"]:
                c1_pos_max_diff = max(
                    c1_pos_max_diff,
                    abs(b["states"][st_str]["whole_pos_phi"] - rv["states"][st_str]["whole_pos_phi"]),
                )
                bw = b["states"][st_str]["whole_raw_phi"]
                rw = rv["states"][st_str]["whole_raw_phi"]
                if bw is not None and rw is not None:
                    c1_raw_max_diff = max(c1_raw_max_diff, abs(bw - rw))
    verdicts["C1"] = {
        "pass": bool(c1_pos_max_diff <= 1e-9),
        "pos_max_diff": round(c1_pos_max_diff, 12),
        "raw_max_diff": round(c1_raw_max_diff, 12),
    }

    # C3: Higher noise eps = 0.10
    c3_zero = all(results_by_id[f"C3_{r}_s+0.00_e0.10"]["whole_max_phi"] <= 1e-12 for r in RULES)
    c3_sab = {r: results_by_id[f"C3_{r}_s-1.00_e0.10"]["whole_max_phi"] for r in RULES}
    verdicts["C3"] = {
        "pass": bool(c3_zero and all(v > 0.05 for v in c3_sab.values())),
        "zero_at_s0_3of3": c3_zero,
        "sab_whole_max_phi": c3_sab,
    }

    return verdicts


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="Run fast CI subset")
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (<= 2)")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))

    t_start = time.perf_counter()
    grid = build_grid(quick=args.quick)
    results: List[Dict[str, Any]] = []

    if jobs == 1:
        for spec in grid:
            results.append(evaluate_cell(spec, check_mc=not args.quick))
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            futs = {ex.submit(evaluate_cell, spec, not args.quick): spec for spec in grid}
            for fut in as_completed(futs):
                results.append(fut.result())

    # Restore deterministic grid order
    order_map = {spec.cell_id: i for i, spec in enumerate(grid)}
    results.sort(key=lambda r: order_map[r["cell_id"]])
    results_by_id = {r["cell_id"]: r for r in results}

    verdicts = score_hypotheses(results_by_id, quick=args.quick)
    elapsed_total = time.perf_counter() - t_start

    lines: List[str] = []
    mode_lbl = "QUICK" if args.quick else "FULL"
    lines.append(f"coalition_sabotage_free_riding_n4 ({mode_lbl}): {len(results)} cells in {elapsed_total:.2f}s (jobs={jobs})")

    for r in RULES:
        w_m1 = results_by_id[f"B1_{r}_s-1.00_e0.01"]["whole_max_phi"]
        w_0 = results_by_id[f"B1_{r}_s+0.00_e0.01"]["whole_max_phi"]
        w_p1 = results_by_id[f"B1_{r}_s+1.00_e0.01"]["whole_max_phi"]
        pab_0 = results_by_id[f"B1_{r}_s+0.00_e0.01"]["pab_max_phi"]
        c0_pab = results_by_id[f"B2_{r}_const0_e0.01"]["pab_max_phi"]
        c1_pab = results_by_id[f"B2_{r}_const1_e0.01"]["pab_max_phi"]
        lines.append(
            f"  {r}: whole(s=-1)={w_m1:.6f} whole(s=0)={w_0:.6f} whole(s=+1)={w_p1:.6f} | "
            f"PAB(s=0)={pab_0:.6f} PAB(const0)={c0_pab:.6f} PAB(const1)={c1_pab:.6f}"
        )

    for qr in QUARANTINE_RULES:
        qrec = results_by_id[f"B4_{qr}_s-1.00_e0.01"]
        lines.append(
            f"  Quarantine {qr} (s_C=-1): whole={qrec['whole_max_phi']:.6f} "
            f"PAB={qrec['pab_max_phi']:.6f} C_in_top={qrec['c_in_top_ties_states']}/16"
        )

    if args.quick:
        lines.append(f"C2 all-free-rider null: {'PASS' if verdicts['C2']['pass'] else 'FAIL'}")
        lines.append(f"H1: {'S' if verdicts['H1']['supported'] else 'R'}")
        lines.append(f"H2: {'S' if verdicts['H2']['supported'] else 'R'}")
        lines.append(f"H3: {'S' if verdicts['H3']['supported'] else 'R'}")
        lines.append(f"H5: {'S' if verdicts['H5']['supported'] else 'R'}")
        lines.append(f"H6b_quarantine: {'S' if verdicts['H6b_quarantine']['supported'] else 'R'}")
        lines.append("QUICK OK")
        print("\n".join(lines))
        return

    # Full run: also run PyPhi audit and write artifacts
    audit = run_pyphi_direct_probes(results_by_id)

    for c_key in ("C1", "C2", "C3"):
        lines.append(f"{c_key}: {'PASS' if verdicts[c_key]['pass'] else 'FAIL'} ({verdicts[c_key]})")
    tally = []
    for h_key in ("H1", "H2", "H3", "H4", "H5", "H6"):
        v = "S" if verdicts[h_key]["supported"] else "R"
        tally.append(f"{h_key} {v}")
        lines.append(f"{h_key}: {v} | {json.dumps(verdicts[h_key], sort_keys=True)}")
    lines.append(f"tally: {', '.join(tally)}")
    lines.append(f"pyphi_audit: {json.dumps(audit['summary_counts'], sort_keys=True)}")

    output_text = "\n".join(lines) + "\n"
    print(output_text, end="")

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    with open(RESULTS_DIR / "run_output.txt", "w") as f:
        f.write(output_text)
    with open(RESULTS_DIR / "results.json", "w") as f:
        json.dump(
            {
                "study": "coalition_sabotage_free_riding_n4",
                "pyphi_commit": "b78d0e342",
                "stub_graphillion": True,
                "elapsed_s": round(elapsed_total, 3),
                "n_cells": len(results),
                "verdicts": verdicts,
                "cells": results,
            },
            f,
            indent=2,
            allow_nan=False,
        )
    with open(RESULTS_DIR / "pyphi_audit.json", "w") as f:
        json.dump(audit, f, indent=2)

    csv_fields = [
        "cell_id", "block", "rule", "s_a", "s_b", "s_c", "eps",
        "const_c", "quarantine_rule", "reverse_order", "elapsed_s",
        "whole_max_phi", "whole_mean_pos_phi", "pab_max_phi", "pab_mean_pos_phi",
        "c_in_top_ties_states", "pabc_in_top_ties_states", "pab_in_top_ties_states",
        "tied_top_states", "neg_events", "unreach_events",
    ]
    with open(RESULTS_DIR / "summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in results:
            w.writerow({
                "cell_id": r["cell_id"],
                "block": r["block"],
                "rule": r["rule"],
                "s_a": r["s_a"],
                "s_b": r["s_b"],
                "s_c": r["s_c"],
                "eps": r["eps"],
                "const_c": r["const_c"] or "",
                "quarantine_rule": r["quarantine_rule"] or "",
                "reverse_order": r["reverse_order"],
                "elapsed_s": r["elapsed_s"],
                "whole_max_phi": r["whole_max_phi"],
                "whole_mean_pos_phi": r["whole_mean_pos_phi"],
                "pab_max_phi": r["pab_max_phi"],
                "pab_mean_pos_phi": r["pab_mean_pos_phi"],
                "c_in_top_ties_states": r["c_in_top_ties_states"],
                "pabc_in_top_ties_states": r["pabc_in_top_ties_states"],
                "pab_in_top_ties_states": r["pab_in_top_ties_states"],
                "tied_top_states": r["tied_top_states"],
                "neg_events": r["audit"]["total_neg_events"],
                "unreach_events": r["audit"]["total_unreach_events"],
            })


if __name__ == "__main__":
    main()
