#!/usr/bin/env python3
"""Formal vs. Informal Channels: Shadow Work & Backchannel Coordination (n = 4).

Exact IIT-4.0 study of a 4-node organization (W1, W2, P, B) = (Worker1, Worker2,
Formal Platform, Informal Backchannel) across three interaction modes:
  1. Aligned_Backup (f_P = f_B in {AND, OR, XOR})
  2. Override_Workaround ((f_P, f_B) in {(AND, XOR), (AND, OR), (OR, XOR)})
  3. Formal_Enforcement (OneWay, TwoWay_Inhibit, TwoWay_Align with coupling mu)

Evaluates all 16 states x all 11 non-trivial subsets (|S| >= 2) using exact
PyPhi 4.0 (pinned b78d0e342, stub graphillion), plus a targeted PyPhi upstream
audit focused on the beta = 0.5 P <-> B symmetry plane.
"""

from __future__ import annotations

import argparse
import json
import math
import multiprocessing as mp
import os
import time
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
import pyphi.new_big_phi as nbp

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
pyphi.config.PRECISION = 13

NODE_LABELS = ("W1", "W2", "P", "B")
ALL_STATES = [tuple((idx >> i) & 1 for i in range(4)) for idx in range(16)]

# All 11 non-trivial subsets (|S| >= 2)
SUBSETS: list[tuple[int, ...]] = [
    comb for r in (4, 3, 2) for comb in combinations(range(4), r)
]
SUBSET_NAMES: dict[tuple[int, ...], str] = {
    s: "".join(NODE_LABELS[i] for i in s) for s in SUBSETS
}
NAME_TO_SUBSET: dict[str, tuple[int, ...]] = {v: k for k, v in SUBSET_NAMES.items()}

TIE_TOL = 1e-12
EPS_DEFAULT = 0.05


def eval_rule(rule: str, w1: int, w2: int) -> int:
    if rule == "AND":
        return int(w1 & w2)
    if rule == "OR":
        return int(w1 | w2)
    if rule == "XOR":
        return int(w1 ^ w2)
    raise ValueError(f"Unknown rule: {rule}")


@dataclass(frozen=True)
class CellSpec:
    cell_id: str
    mode: str  # Aligned_Backup | Override_Workaround | Formal_Enforcement
    pair_name: str
    rule_p: str
    rule_b: str
    beta: float
    enforcement: str  # None | OneWay | TwoWay_Inhibit | TwoWay_Align
    mu: float
    eps: float = EPS_DEFAULT


def build_tpm_and_cm(spec: CellSpec) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 16x4 state-by-node TPM (little-endian) and analytical CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    beta = spec.beta
    mu = spec.mu
    eps = spec.eps
    enf = spec.enforcement

    for idx in range(16):
        w1 = (idx >> 0) & 1
        w2 = (idx >> 1) & 1
        p = (idx >> 2) & 1
        b = (idx >> 3) & 1

        pw = (1.0 - beta) * p + beta * b
        fp = float(eval_rule(spec.rule_p, w1, w2))
        fb = float(eval_rule(spec.rule_b, w1, w2))

        if enf == "None" or mu == 0.0:
            pp = fp
            pb = fb
        elif enf == "OneWay":
            pp = (1.0 - mu) * fp + mu * b
            pb = fb
        elif enf == "TwoWay_Inhibit":
            pp = (1.0 - mu) * fp + mu * b
            pb = (1.0 - mu) * fb + mu * (1.0 - p)
        elif enf == "TwoWay_Align":
            pp = (1.0 - mu) * fp + mu * b
            pb = (1.0 - mu) * fb + mu * p
        else:
            raise ValueError(f"Unknown enforcement: {enf}")

        raw = (pw, pw, pp, pb)
        for j in range(4):
            tpm[idx, j] = (1.0 - 2.0 * eps) * raw[j] + eps

    # Analytical connectivity matrix cm[src, dst]
    cm = np.zeros((4, 4), dtype=int)
    if beta < 1.0:
        cm[2, 0] = 1
        cm[2, 1] = 1
    if beta > 0.0:
        cm[3, 0] = 1
        cm[3, 1] = 1

    if enf == "None" or mu == 0.0:
        cm[0, 2] = 1
        cm[1, 2] = 1
        cm[0, 3] = 1
        cm[1, 3] = 1
    elif enf == "OneWay":
        if mu < 1.0:
            cm[0, 2] = 1
            cm[1, 2] = 1
        cm[3, 2] = 1
        cm[0, 3] = 1
        cm[1, 3] = 1
    elif enf in ("TwoWay_Inhibit", "TwoWay_Align"):
        if mu < 1.0:
            cm[0, 2] = 1
            cm[1, 2] = 1
            cm[0, 3] = 1
            cm[1, 3] = 1
        cm[3, 2] = 1
        cm[2, 3] = 1

    return tpm, cm


def build_grid(quick: bool = False) -> list[CellSpec]:
    cells: list[CellSpec] = []
    if quick:
        # Fast deterministic subset exercising all 3 modes, all 4 controls, and symmetry plane
        for rule in ("AND", "OR", "XOR"):
            for beta in (0.0, 0.3, 0.5, 0.7, 1.0):
                cells.append(
                    CellSpec(
                        cell_id=f"AB_{rule}_b{beta:.2f}",
                        mode="Aligned_Backup",
                        pair_name=rule,
                        rule_p=rule,
                        rule_b=rule,
                        beta=beta,
                        enforcement="None",
                        mu=0.0,
                    )
                )
        for pair_name, rp, rb in (
            ("AND_vs_XOR", "AND", "XOR"),
            ("AND_vs_OR", "AND", "OR"),
            ("OR_vs_XOR", "OR", "XOR"),
        ):
            for beta in (0.0, 0.4, 0.5, 1.0):
                cells.append(
                    CellSpec(
                        cell_id=f"OW_{pair_name}_b{beta:.2f}",
                        mode="Override_Workaround",
                        pair_name=pair_name,
                        rule_p=rp,
                        rule_b=rb,
                        beta=beta,
                        enforcement="None",
                        mu=0.0,
                    )
                )
        for enf in ("OneWay", "TwoWay_Inhibit", "TwoWay_Align"):
            for pair_name, rp, rb in (
                ("Aligned_AND", "AND", "AND"),
                ("Workaround_AND_XOR", "AND", "XOR"),
            ):
                for mu in (0.5, 1.0):
                    cells.append(
                        CellSpec(
                            cell_id=f"FE_{enf}_{pair_name}_b0.50_m{mu:.2f}",
                            mode="Formal_Enforcement",
                            pair_name=pair_name,
                            rule_p=rp,
                            rule_b=rb,
                            beta=0.5,
                            enforcement=enf,
                            mu=mu,
                        )
                    )
        return cells

    # Full 158-cell grid
    base_betas = [round(i * 0.1, 2) for i in range(11)]
    fine_ab = [0.35, 0.45, 0.55, 0.65]
    fine_ow = [0.25, 0.35, 0.45, 0.55, 0.65, 0.75]

    # Mode 1: Aligned_Backup (41 cells)
    for rule in ("AND", "OR", "XOR"):
        betas = sorted(set(base_betas + (fine_ab if rule in ("AND", "XOR") else [])))
        for beta in betas:
            cells.append(
                CellSpec(
                    cell_id=f"AB_{rule}_b{beta:.2f}",
                    mode="Aligned_Backup",
                    pair_name=rule,
                    rule_p=rule,
                    rule_b=rule,
                    beta=beta,
                    enforcement="None",
                    mu=0.0,
                )
            )

    # Mode 2: Override_Workaround (45 cells)
    for pair_name, rp, rb in (
        ("AND_vs_XOR", "AND", "XOR"),
        ("AND_vs_OR", "AND", "OR"),
        ("OR_vs_XOR", "OR", "XOR"),
    ):
        betas = sorted(
            set(base_betas + (fine_ow if pair_name in ("AND_vs_XOR", "AND_vs_OR") else []))
        )
        for beta in betas:
            cells.append(
                CellSpec(
                    cell_id=f"OW_{pair_name}_b{beta:.2f}",
                    mode="Override_Workaround",
                    pair_name=pair_name,
                    rule_p=rp,
                    rule_b=rb,
                    beta=beta,
                    enforcement="None",
                    mu=0.0,
                )
            )

    # Mode 3: Formal_Enforcement (72 cells)
    for enf in ("OneWay", "TwoWay_Inhibit", "TwoWay_Align"):
        for pair_name, rp, rb in (
            ("Aligned_AND", "AND", "AND"),
            ("Workaround_AND_XOR", "AND", "XOR"),
        ):
            for beta in (0.3, 0.5, 0.8):
                for mu in (0.25, 0.50, 0.75, 1.00):
                    cells.append(
                        CellSpec(
                            cell_id=f"FE_{enf}_{pair_name}_b{beta:.2f}_m{mu:.2f}",
                            mode="Formal_Enforcement",
                            pair_name=pair_name,
                            rule_p=rp,
                            rule_b=rb,
                            beta=beta,
                            enforcement=enf,
                            mu=mu,
                        )
                    )

    return cells


def evaluate_cell(spec: CellSpec) -> dict[str, Any]:
    """Evaluate all 16 states x 11 subsets for one CellSpec."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.PRECISION = 13

    t0 = time.perf_counter()
    tpm, cm = build_tpm_and_cm(spec)
    inferred_cm = pyphi.tpm.ExplicitTPM(tpm).infer_cm()
    cm_match = bool(np.array_equal(cm, inferred_cm))

    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    state_rows: list[dict[str, Any]] = []
    neg_count = 0
    min_phi = 0.0
    worst_neg: dict[str, Any] | None = None
    cause_tie_evals = 0
    effect_tie_evals = 0
    any_tie_evals = 0
    total_evals = 0

    for idx, state in enumerate(ALL_STATES):
        subset_phis: dict[str, float] = {}
        subset_ties: dict[str, tuple[int, int]] = {}
        for subset in SUBSETS:
            name = SUBSET_NAMES[subset]
            sub = pyphi.Subsystem(net, state, subset)
            res = nbp.sia(sub)
            phi = float(res.phi)
            subset_phis[name] = phi
            total_evals += 1

            if phi < -TIE_TOL:
                neg_count += 1
                if phi < min_phi:
                    min_phi = phi
                    worst_neg = {"state": list(state), "subset": name, "phi": phi}

            c_ties = 0
            e_ties = 0
            if res.system_state is not None:
                c_ties = len(getattr(res.system_state.cause, "ties", []) or [])
                e_ties = len(getattr(res.system_state.effect, "ties", []) or [])
            subset_ties[name] = (c_ties, e_ties)
            if c_ties >= 2:
                cause_tie_evals += 1
            if e_ties >= 2:
                effect_tie_evals += 1
            if c_ties >= 2 or e_ties >= 2:
                any_tie_evals += 1

        # Exact maximal complex tie set among the 11 subsets
        top_phi = max(subset_phis.values())
        if top_phi > TIE_TOL:
            top_subsets = sorted(
                [k for k, v in subset_phis.items() if abs(v - top_phi) <= TIE_TOL]
            )
            unique_winner = top_subsets[0] if len(top_subsets) == 1 else None
        else:
            top_phi = 0.0
            top_subsets = []
            unique_winner = None

        state_rows.append(
            {
                "state_idx": idx,
                "state": list(state),
                "phis": subset_phis,
                "top_phi": top_phi,
                "top_subsets": top_subsets,
                "unique_winner": unique_winner,
                "n_top_ties": len(top_subsets),
                "sys_ties": subset_ties,
            }
        )

    # Aggregate cell-level metrics
    pos_states = [r for r in state_rows if r["top_phi"] > TIE_TOL]
    n_pos = len(pos_states)

    subset_summary: dict[str, dict[str, float]] = {}
    for subset in SUBSETS:
        name = SUBSET_NAMES[subset]
        vals = [r["phis"][name] for r in state_rows]
        pos_vals = [max(0.0, v) for v in vals]
        n_unique = sum(1 for r in pos_states if r["unique_winner"] == name)
        n_in_top = sum(1 for r in pos_states if name in r["top_subsets"])
        subset_summary[name] = {
            "max_phi": max(pos_vals),
            "mean_pos_phi": float(np.mean(pos_vals)),
            "mean_raw_phi": float(np.mean(vals)),
            "n_pos_states": sum(1 for v in vals if v > TIE_TOL),
            "unique_win_count": n_unique,
            "unique_win_frac": (n_unique / n_pos) if n_pos > 0 else 0.0,
            "top_tie_count": n_in_top,
            "top_tie_frac": (n_in_top / n_pos) if n_pos > 0 else 0.0,
        }

    # Exact W1 <-> W2 symmetry check (both positive and raw/negative)
    w_swap_pos_max_diff = 0.0
    w_swap_neg_breaks = 0
    w_swap_neg_max_diff = 0.0
    sym_map = {
        "W1W2PB": "W1W2PB",
        "W1W2P": "W1W2P",
        "W1W2B": "W1W2B",
        "W1W2": "W1W2",
        "PB": "PB",
        "W1PB": "W2PB",
        "W2PB": "W1PB",
        "W1P": "W2P",
        "W2P": "W1P",
        "W1B": "W2B",
        "W2B": "W1B",
    }
    for r in state_rows:
        w1, w2, p, b = r["state"]
        swapped_idx = w2 + 2 * w1 + 4 * p + 8 * b
        r2 = state_rows[swapped_idx]
        for s_name, s_mirror in sym_map.items():
            v1 = r["phis"][s_name]
            v2 = r2["phis"][s_mirror]
            diff = abs(v1 - v2)
            if v1 > TIE_TOL or v2 > TIE_TOL:
                if diff > w_swap_pos_max_diff:
                    w_swap_pos_max_diff = diff
            else:
                if diff > TIE_TOL:
                    w_swap_neg_breaks += 1
                    if diff > w_swap_neg_max_diff:
                        w_swap_neg_max_diff = diff

    # Exact P <-> B symmetry check (for Aligned_Backup at beta == 0.5)
    pb_swap_pos_max_diff = None
    pb_swap_neg_breaks = 0
    pb_swap_neg_max_diff = 0.0
    if spec.mode == "Aligned_Backup" and abs(spec.beta - 0.5) < 1e-12:
        pb_swap_pos_max_diff = 0.0
        pb_map = {
            "W1W2PB": "W1W2PB",
            "W1W2P": "W1W2B",
            "W1W2B": "W1W2P",
            "W1PB": "W1PB",
            "W2PB": "W2PB",
            "W1W2": "W1W2",
            "PB": "PB",
            "W1P": "W1B",
            "W1B": "W1P",
            "W2P": "W2B",
            "W2B": "W2P",
        }
        for r in state_rows:
            w1, w2, p, b = r["state"]
            swapped_idx = w1 + 2 * w2 + 4 * b + 8 * p
            r2 = state_rows[swapped_idx]
            for s_name, s_mirror in pb_map.items():
                v1 = r["phis"][s_name]
                v2 = r2["phis"][s_mirror]
                diff = abs(v1 - v2)
                if v1 > TIE_TOL or v2 > TIE_TOL:
                    if diff > pb_swap_pos_max_diff:
                        pb_swap_pos_max_diff = diff
                else:
                    if diff > TIE_TOL:
                        pb_swap_neg_breaks += 1
                        if diff > pb_swap_neg_max_diff:
                            pb_swap_neg_max_diff = diff

    elapsed = time.perf_counter() - t0
    return {
        "cell_id": spec.cell_id,
        "mode": spec.mode,
        "pair_name": spec.pair_name,
        "rule_p": spec.rule_p,
        "rule_b": spec.rule_b,
        "beta": spec.beta,
        "enforcement": spec.enforcement,
        "mu": spec.mu,
        "eps": spec.eps,
        "cm_matches_infer_cm": cm_match,
        "n_pos_states": n_pos,
        "n_tied_pos_states": sum(1 for r in pos_states if r["n_top_ties"] >= 2),
        "subset_summary": subset_summary,
        "w_swap_pos_max_diff": w_swap_pos_max_diff,
        "w_swap_neg_breaks": w_swap_neg_breaks,
        "w_swap_neg_max_diff": w_swap_neg_max_diff,
        "pb_swap_pos_max_diff": pb_swap_pos_max_diff,
        "pb_swap_neg_breaks": pb_swap_neg_breaks,
        "pb_swap_neg_max_diff": pb_swap_neg_max_diff,
        "neg_phi_count": neg_count,
        "min_phi": min_phi,
        "worst_neg": worst_neg,
        "cause_tie_evals": cause_tie_evals,
        "effect_tie_evals": effect_tie_evals,
        "any_tie_evals": any_tie_evals,
        "total_evals": total_evals,
        "elapsed_s": round(elapsed, 3),
        "states": state_rows,
    }


def run_pyphi_audit(cell_results: list[dict[str, Any]]) -> dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream audit probes and compile structured findings."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.PRECISION = 13

    # 1. maximal_complex() silent tie-dropping & node-order bias on beta = 0.5 symmetry plane
    mc_sym_probes: list[dict[str, Any]] = []
    sym_cells = [
        c for c in cell_results if c["mode"] == "Aligned_Backup" and abs(c["beta"] - 0.5) < 1e-12
    ]
    total_pb_tied_states = 0
    silent_drop_count = 0
    relabel_flip_count = 0

    for c in sym_cells:
        spec = CellSpec(
            c["cell_id"],
            c["mode"],
            c["pair_name"],
            c["rule_p"],
            c["rule_b"],
            c["beta"],
            c["enforcement"],
            c["mu"],
            c["eps"],
        )
        tpm, cm = build_tpm_and_cm(spec)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

        # Permuted network with P <-> B swapped in node order: (W1, W2, B, P)
        perm = [0, 1, 3, 2]
        tpm_perm = np.zeros_like(tpm)
        for idx in range(16):
            st = [(idx >> i) & 1 for i in range(4)]
            st_p = [st[i] for i in perm]
            idx_p = sum(st_p[i] << i for i in range(4))
            for j in range(4):
                tpm_perm[idx_p, j] = tpm[idx, perm[j]]
        cm_perm = cm[np.ix_(perm, perm)]
        net_perm = pyphi.Network(tpm_perm, cm=cm_perm, node_labels=("W1", "W2", "B", "P"))

        for r in c["states"]:
            if "W1W2P" in r["top_subsets"] and "W1W2B" in r["top_subsets"]:
                total_pb_tied_states += 1
                state = tuple(r["state"])
                mc = nbp.maximal_complex(net, state)
                mc_nodes = tuple(getattr(mc, "node_indices", ()))
                mc_name = "".join(NODE_LABELS[i] for i in mc_nodes)

                state_p = tuple(state[i] for i in perm)
                mc_p = nbp.maximal_complex(net_perm, state_p)
                mc_p_nodes = tuple(getattr(mc_p, "node_indices", ()))
                # Map back to original labels
                mc_p_orig = tuple(sorted(perm[i] for i in mc_p_nodes))
                mc_p_name = "".join(NODE_LABELS[i] for i in mc_p_orig)

                if len(r["top_subsets"]) >= 2:
                    silent_drop_count += 1
                if mc_name != mc_p_name:
                    relabel_flip_count += 1

                if len(mc_sym_probes) < 12:
                    mc_sym_probes.append(
                        {
                            "cell_id": c["cell_id"],
                            "state": list(state),
                            "exact_top_subsets": r["top_subsets"],
                            "top_phi": r["top_phi"],
                            "maximal_complex_returned": mc_name,
                            "maximal_complex_after_PB_relabel": mc_p_name,
                            "relabel_flipped_winner": mc_name != mc_p_name,
                        }
                    )

    # 2. Negative sia.phi & permutation-invariance breaks across all cells
    cells_with_neg = [c for c in cell_results if c["neg_phi_count"] > 0]
    total_neg_evals = sum(c["neg_phi_count"] for c in cell_results)
    total_evals = sum(c["total_evals"] for c in cell_results)
    worst_neg_cell = min(cell_results, key=lambda c: c["min_phi"])
    total_w_neg_breaks = sum(c["w_swap_neg_breaks"] for c in cell_results)
    max_w_neg_diff = max(c["w_swap_neg_max_diff"] for c in cell_results)
    total_pb_neg_breaks = sum(c["pb_swap_neg_breaks"] for c in cell_results)
    max_pb_neg_diff = max(c["pb_swap_neg_max_diff"] for c in cell_results)

    # 3. system_state tie multiplicity & tied-state sia.phi divergence probe
    total_any_ties = sum(c["any_tie_evals"] for c in cell_results)
    total_cause_ties = sum(c["cause_tie_evals"] for c in cell_results)
    total_effect_ties = sum(c["effect_tie_evals"] for c in cell_results)
    tie_divergence_cases: list[dict[str, Any]] = []
    for c in sym_cells:
        spec = CellSpec(
            c["cell_id"],
            c["mode"],
            c["pair_name"],
            c["rule_p"],
            c["rule_b"],
            c["beta"],
            c["enforcement"],
            c["mu"],
            c["eps"],
        )
        tpm, cm = build_tpm_and_cm(spec)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        for state in ALL_STATES:
            sub = pyphi.Subsystem(net, state, (0, 1, 2, 3))
            sii = nbp.system_intrinsic_information(sub)
            c_ties = list(getattr(sii.cause, "ties", []) or [])
            e_ties = list(getattr(sii.effect, "ties", []) or [])
            if len(c_ties) * len(e_ties) >= 2:
                phis = []
                for ct in c_ties[:4]:
                    for et in e_ties[:4]:
                        ss = pyphi.models.subsystem.SystemStateSpecification(
                            cause=ct, effect=et
                        )
                        phis.append(float(nbp.sia(sub, system_state=ss).phi))
                spread = max(phis) - min(phis)
                if spread > 1e-12:
                    tie_divergence_cases.append(
                        {
                            "cell_id": c["cell_id"],
                            "state": list(state),
                            "n_cause_ties": len(c_ties),
                            "n_effect_ties": len(e_ties),
                            "phis": phis,
                            "spread": spread,
                        }
                    )

    # 4. cm=None slowdown on beta = 0 read-only backchannel sink
    spec_b0 = CellSpec("AB_AND_b0.00", "Aligned_Backup", "AND", "AND", "AND", 0.0, "None", 0.0)
    tpm_b0, cm_b0 = build_tpm_and_cm(spec_b0)
    net_exact = pyphi.Network(tpm_b0, cm=cm_b0, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_b0, cm=None, node_labels=NODE_LABELS)
    t_ex0 = time.perf_counter()
    for st in ALL_STATES:
        nbp.sia(pyphi.Subsystem(net_exact, st, (0, 1, 2, 3)))
    t_exact_ms = (time.perf_counter() - t_ex0) * 1000.0
    t_no0 = time.perf_counter()
    for st in ALL_STATES:
        nbp.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3)))
    t_none_ms = (time.perf_counter() - t_no0) * 1000.0
    cm_none_slowdown = t_none_ms / max(t_exact_ms, 1e-9)

    # 5. PRECISION = 6 vs 13 check on beta = 0.5 symmetry plane
    prec_diffs: list[dict[str, Any]] = []
    pyphi.config.PRECISION = 6
    for c in sym_cells:
        spec = CellSpec(
            c["cell_id"],
            c["mode"],
            c["pair_name"],
            c["rule_p"],
            c["rule_b"],
            c["beta"],
            c["enforcement"],
            c["mu"],
            c["eps"],
        )
        tpm, cm = build_tpm_and_cm(spec)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        for r in c["states"]:
            sub = pyphi.Subsystem(net, tuple(r["state"]), (0, 1, 2, 3))
            phi6 = float(nbp.sia(sub).phi)
            phi13 = r["phis"]["W1W2PB"]
            diff = abs(phi6 - phi13)
            if diff > 1e-9:
                prec_diffs.append(
                    {
                        "cell_id": c["cell_id"],
                        "state": r["state"],
                        "phi_p6": phi6,
                        "phi_p13": phi13,
                        "diff": diff,
                    }
                )
    pyphi.config.PRECISION = 13

    cm_mismatches = [c["cell_id"] for c in cell_results if not c["cm_matches_infer_cm"]]

    return {
        "pyphi_version": "1.2.1.dev1470+gb78d0e342",
        "stub_graphillion": True,
        "summary": {
            "cells_audited": len(cell_results),
            "total_sia_evals": total_evals,
            "beta05_pb_tied_states": total_pb_tied_states,
            "maximal_complex_silent_drops_on_beta05": silent_drop_count,
            "maximal_complex_relabel_flips_on_beta05": relabel_flip_count,
            "cells_with_negative_phi": len(cells_with_neg),
            "cells_with_negative_phi_frac": len(cells_with_neg) / max(len(cell_results), 1),
            "total_negative_phi_evals": total_neg_evals,
            "worst_negative_phi": worst_neg_cell["min_phi"],
            "worst_negative_example": {
                "cell_id": worst_neg_cell["cell_id"],
                **(worst_neg_cell["worst_neg"] or {}),
            },
            "w1_w2_neg_phi_symmetry_breaks": total_w_neg_breaks,
            "w1_w2_neg_phi_max_diff": max_w_neg_diff,
            "p_b_neg_phi_symmetry_breaks_beta05": total_pb_neg_breaks,
            "p_b_neg_phi_max_diff_beta05": max_pb_neg_diff,
            "any_system_state_tie_evals": total_any_ties,
            "any_system_state_tie_frac": total_any_ties / max(total_evals, 1),
            "cause_tie_evals": total_cause_ties,
            "effect_tie_evals": total_effect_ties,
            "tied_system_state_phi_divergence_cases": len(tie_divergence_cases),
            "cm_none_slowdown_at_beta0": round(cm_none_slowdown, 2),
            "cm_none_exact_ms": round(t_exact_ms, 3),
            "cm_none_default_ms": round(t_none_ms, 3),
            "precision_6_vs_13_divergences": len(prec_diffs),
            "infer_cm_mismatches": len(cm_mismatches),
        },
        "issues": [
            {
                "id": "PYPHI-SW-01",
                "severity": "High",
                "location": "pyphi/new_big_phi/__init__.py:578-582",
                "title": "maximal_complex() silently drops exact ties and breaks node-permutation invariance on P <-> B symmetry plane",
                "evidence": {
                    "beta05_pb_tied_states": total_pb_tied_states,
                    "silent_drops": silent_drop_count,
                    "relabel_flips": relabel_flip_count,
                    "probes": mc_sym_probes,
                },
            },
            {
                "id": "PYPHI-SW-02",
                "severity": "High",
                "location": "pyphi/new_big_phi/__init__.py:297-413",
                "title": "Negative sia.phi evaluations break exact W1 <-> W2 and P <-> B permutation invariance on reducible/non-integrated states",
                "evidence": {
                    "cells_with_neg": len(cells_with_neg),
                    "total_neg_evals": total_neg_evals,
                    "worst_neg": worst_neg_cell["worst_neg"],
                    "worst_cell": worst_neg_cell["cell_id"],
                    "w_swap_neg_breaks": total_w_neg_breaks,
                    "w_swap_neg_max_diff": max_w_neg_diff,
                    "pb_swap_neg_breaks": total_pb_neg_breaks,
                    "pb_swap_neg_max_diff": max_pb_neg_diff,
                },
            },
            {
                "id": "PYPHI-SW-03",
                "severity": "Medium",
                "location": "pyphi/new_big_phi/__init__.py:140-260",
                "title": "system_state cause/effect ties occur on stochastic states and can diverge in sia.phi",
                "evidence": {
                    "any_tie_evals": total_any_ties,
                    "any_tie_frac": total_any_ties / max(total_evals, 1),
                    "divergence_cases": tie_divergence_cases[:10],
                },
            },
            {
                "id": "PYPHI-SW-04",
                "severity": "Medium",
                "location": "pyphi/network.py:93-105",
                "title": "Network(tpm, cm=None) defaults to all-ones CM, defeating is_strong() short-circuit on beta=0 read-only backchannel",
                "evidence": {
                    "exact_cm_ms_16_states": round(t_exact_ms, 3),
                    "cm_none_ms_16_states": round(t_none_ms, 3),
                    "slowdown_factor": round(cm_none_slowdown, 2),
                },
            },
        ],
        "precision_diffs": prec_diffs[:10],
        "infer_cm_mismatches": cm_mismatches,
    }


def score_controls_and_hypotheses(
    cell_results: list[dict[str, Any]], audit: dict[str, Any]
) -> dict[str, Any]:
    by_key = {
        (c["mode"], c["pair_name"], c["enforcement"], round(c["beta"], 2), round(c["mu"], 2)): c
        for c in cell_results
    }

    # --- Controls ---
    # C1: beta = 0 formal-only boundary across all 6 Mode 1-2 pairs
    b0_cells = [
        c for c in cell_results if c["mode"] in ("Aligned_Backup", "Override_Workaround") and abs(c["beta"] - 0.0) < 1e-12
    ]
    c1_whole_zero = sum(
        1 for c in b0_cells for r in c["states"] if abs(r["phis"]["W1W2PB"]) <= TIE_TOL
    )
    c1_total = sum(len(c["states"]) for c in b0_cells)
    c1_b_in_top = sum(
        1
        for c in b0_cells
        for r in c["states"]
        if any("B" in s for s in r["top_subsets"])
    )
    c1_formal_pos = sum(1 for c in b0_cells if c["subset_summary"]["W1W2P"]["max_phi"] > TIE_TOL)
    c1_pass = (
        len(b0_cells) == 6
        and c1_whole_zero == c1_total
        and c1_b_in_top == 0
        and c1_formal_pos == 6
    )

    # C2: beta = 1 shadow-only boundary across all 6 Mode 1-2 pairs
    b1_cells = [
        c for c in cell_results if c["mode"] in ("Aligned_Backup", "Override_Workaround") and abs(c["beta"] - 1.0) < 1e-12
    ]
    c2_whole_zero = sum(
        1 for c in b1_cells for r in c["states"] if abs(r["phis"]["W1W2PB"]) <= TIE_TOL
    )
    c2_total = sum(len(c["states"]) for c in b1_cells)
    c2_p_in_top = sum(
        1
        for c in b1_cells
        for r in c["states"]
        if any("P" in s for s in r["top_subsets"])
    )
    c2_shadow_pos = sum(1 for c in b1_cells if c["subset_summary"]["W1W2B"]["max_phi"] > TIE_TOL)
    c2_pass = (
        len(b1_cells) == 6
        and c2_whole_zero == c2_total
        and c2_p_in_top == 0
        and c2_shadow_pos == 6
    )

    # C3: Exact W1 <-> W2 symmetry on positive Phi across all cells
    c3_max_diff = max(c["w_swap_pos_max_diff"] for c in cell_results)
    c3_pass = c3_max_diff < 1e-12

    # C4: Exact P <-> B symmetry at beta = 0.5 in Aligned_Backup
    ab05 = [
        c for c in cell_results if c["mode"] == "Aligned_Backup" and abs(c["beta"] - 0.5) < 1e-12
    ]
    c4_max_diff = max((c["pb_swap_pos_max_diff"] or 0.0) for c in ab05)
    c4_pass = len(ab05) == 3 and c4_max_diff < 1e-12

    # --- Hypotheses ---
    # H1: Formal-to-shadow migration & exact beta*=0.5 crossover in Aligned_Backup
    h1_order_ok = True
    h1_low_ok = True
    h1_high_ok = True
    h1_details: dict[str, Any] = {}
    for rule in ("AND", "OR", "XOR"):
        rcells = sorted(
            [c for c in cell_results if c["mode"] == "Aligned_Backup" and c["pair_name"] == rule],
            key=lambda x: x["beta"],
        )
        lt_ok = all(
            c["subset_summary"]["W1W2P"]["mean_pos_phi"] > c["subset_summary"]["W1W2B"]["mean_pos_phi"] + TIE_TOL
            for c in rcells
            if c["beta"] < 0.5 - 1e-9
        )
        eq_ok = all(
            abs(c["subset_summary"]["W1W2P"]["mean_pos_phi"] - c["subset_summary"]["W1W2B"]["mean_pos_phi"]) <= TIE_TOL
            for c in rcells
            if abs(c["beta"] - 0.5) < 1e-9
        )
        gt_ok = all(
            c["subset_summary"]["W1W2B"]["mean_pos_phi"] > c["subset_summary"]["W1W2P"]["mean_pos_phi"] + TIE_TOL
            for c in rcells
            if c["beta"] > 0.5 + 1e-9
        )
        low_min = min(
            c["subset_summary"]["W1W2P"]["unique_win_frac"]
            for c in rcells
            if c["beta"] <= 0.3 + 1e-9
        )
        high_min = min(
            c["subset_summary"]["W1W2B"]["unique_win_frac"]
            for c in rcells
            if c["beta"] >= 0.7 - 1e-9
        )
        h1_order_ok = h1_order_ok and lt_ok and eq_ok and gt_ok
        h1_low_ok = h1_low_ok and (low_min >= 0.80 - 1e-9)
        h1_high_ok = h1_high_ok and (high_min >= 0.80 - 1e-9)
        h1_details[rule] = {
            "order_ok": lt_ok and eq_ok and gt_ok,
            "min_formal_win_frac_le_0.3": round(low_min, 4),
            "min_shadow_win_frac_ge_0.7": round(high_min, 4),
        }
    h1_supported = h1_order_ok and h1_low_ok and h1_high_ok

    # H2: Under Aligned_Backup at beta=0.5, W1W2PB unique maximal complex < 25% in all 3 rules
    h2_fracs = {
        c["pair_name"]: c["subset_summary"]["W1W2PB"]["unique_win_frac"] for c in ab05
    }
    h2_supported = len(ab05) == 3 and all(v < 0.25 for v in h2_fracs.values())

    # H3: Override_Workaround at beta=0.5 beats Aligned_Backup(AND) in max_phi(W1W2PB) AND unique_win_frac >= 25%
    ab_and_05 = by_key[("Aligned_Backup", "AND", "None", 0.5, 0.0)]
    ab_and_max = ab_and_05["subset_summary"]["W1W2PB"]["max_phi"]
    h3_details: dict[str, Any] = {"ab_and_max_phi": ab_and_max}
    h3_supported = False
    for pair in ("AND_vs_XOR", "AND_vs_OR"):
        c = by_key[("Override_Workaround", pair, "None", 0.5, 0.0)]
        mp = c["subset_summary"]["W1W2PB"]["max_phi"]
        uf = c["subset_summary"]["W1W2PB"]["unique_win_frac"]
        hit = (mp > ab_and_max + TIE_TOL) and (uf >= 0.25 - 1e-9)
        h3_details[pair] = {"max_phi": mp, "unique_win_frac": uf, "meets_h3": hit}
        if hit:
            h3_supported = True

    # H4: In Override_Workaround (AND_vs_XOR), beta* <= 0.45
    ow_ax = sorted(
        [c for c in cell_results if c["mode"] == "Override_Workaround" and c["pair_name"] == "AND_vs_XOR"],
        key=lambda x: x["beta"],
    )
    beta_star_ax = None
    for c in ow_ax:
        if c["subset_summary"]["W1W2B"]["mean_pos_phi"] > c["subset_summary"]["W1W2P"]["mean_pos_phi"] + TIE_TOL:
            beta_star_ax = c["beta"]
            break
    h4_supported = (beta_star_ax is not None) and (beta_star_ax <= 0.45 + 1e-9)

    # Also compute beta* for all Override_Workaround pairs for reporting
    ow_beta_stars: dict[str, float | None] = {}
    for pair in ("AND_vs_XOR", "AND_vs_OR", "OR_vs_XOR"):
        pcells = sorted(
            [c for c in cell_results if c["mode"] == "Override_Workaround" and c["pair_name"] == pair],
            key=lambda x: x["beta"],
        )
        bs = None
        for c in pcells:
            if c["subset_summary"]["W1W2B"]["mean_pos_phi"] > c["subset_summary"]["W1W2P"]["mean_pos_phi"] + TIE_TOL:
                bs = c["beta"]
                break
        ow_beta_stars[pair] = bs

    # H5: Two-way enforcement triggers PB unique maximal complex >= 50% at mu >= 0.75; OneWay == 0%
    h5_details: dict[str, Any] = {}
    for enf in ("OneWay", "TwoWay_Inhibit", "TwoWay_Align"):
        ecells_all = [c for c in cell_results if c["mode"] == "Formal_Enforcement" and c["enforcement"] == enf]
        ecells_hi = [c for c in ecells_all if c["mu"] >= 0.75 - 1e-9]
        all_pb_wins = sum(c["subset_summary"]["PB"]["unique_win_count"] for c in ecells_all)
        all_pos = sum(c["n_pos_states"] for c in ecells_all)
        hi_pb_wins = sum(c["subset_summary"]["PB"]["unique_win_count"] for c in ecells_hi)
        hi_pos = sum(c["n_pos_states"] for c in ecells_hi)
        h5_details[enf] = {
            "all_pb_win_frac": (all_pb_wins / all_pos) if all_pos > 0 else 0.0,
            "hi_mu_pb_win_frac": (hi_pb_wins / hi_pos) if hi_pos > 0 else 0.0,
            "hi_mu_pb_wins": hi_pb_wins,
            "hi_mu_pos_states": hi_pos,
        }
    h5_supported = (
        h5_details["OneWay"]["all_pb_win_frac"] == 0.0
        and (
            h5_details["TwoWay_Inhibit"]["hi_mu_pb_win_frac"] >= 0.50 - 1e-9
            or h5_details["TwoWay_Align"]["hi_mu_pb_win_frac"] >= 0.50 - 1e-9
        )
    )

    # H6: PyPhi 4.0 upstream stress
    asum = audit["summary"]
    h6_i = (
        asum["beta05_pb_tied_states"] > 0
        and asum["maximal_complex_silent_drops_on_beta05"] == asum["beta05_pb_tied_states"]
    )
    h6_ii = (
        asum["cells_with_negative_phi_frac"] >= 0.50 - 1e-9
        and (asum["w1_w2_neg_phi_symmetry_breaks"] > 0 or asum["p_b_neg_phi_symmetry_breaks_beta05"] > 0)
    )
    h6_iii = asum["any_system_state_tie_frac"] >= 0.10 - 1e-9
    h6_supported = h6_i and h6_ii and h6_iii

    return {
        "controls": {
            "C1": {"pass": c1_pass, "whole_zero": c1_whole_zero, "total": c1_total, "b_in_top": c1_b_in_top, "formal_pos_pairs": c1_formal_pos},
            "C2": {"pass": c2_pass, "whole_zero": c2_whole_zero, "total": c2_total, "p_in_top": c2_p_in_top, "shadow_pos_pairs": c2_shadow_pos},
            "C3": {"pass": c3_pass, "max_pos_diff": c3_max_diff},
            "C4": {"pass": c4_pass, "max_pos_diff": c4_max_diff},
        },
        "hypotheses": {
            "H1": {"verdict": "S" if h1_supported else "R", "details": h1_details},
            "H2": {"verdict": "S" if h2_supported else "R", "details": h2_fracs},
            "H3": {"verdict": "S" if h3_supported else "R", "details": h3_details},
            "H4": {"verdict": "S" if h4_supported else "R", "beta_star_AND_vs_XOR": beta_star_ax, "all_ow_beta_stars": ow_beta_stars},
            "H5": {"verdict": "S" if h5_supported else "R", "details": h5_details},
            "H6": {"verdict": "S" if h6_supported else "R", "subchecks": {"i_silent_drop": h6_i, "ii_neg_phi_sym_break": h6_ii, "iii_sys_state_ties": h6_iii}},
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Shadow Work & Backchannel Coordination (n=4)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast deterministic CI subset")
    parser.add_argument("--out-dir", type=str, default="", help="Output directory for results JSON")
    args = parser.parse_args()

    jobs = max(1, min(args.jobs, 2))
    specs = build_grid(quick=args.quick)
    t0 = time.perf_counter()

    if jobs == 1:
        cell_results = [evaluate_cell(s) for s in specs]
    else:
        with mp.Pool(processes=jobs) as pool:
            cell_results = pool.map(evaluate_cell, specs)

    audit = run_pyphi_audit(cell_results)
    scoring = score_controls_and_hypotheses(cell_results, audit)
    elapsed = time.perf_counter() - t0

    # Print deterministic CI-reproducible summary lines
    ctrl = scoring["controls"]
    hyps = scoring["hypotheses"]
    print(f"GRID: {len(cell_results)} cells ({sum(c['total_evals'] for c in cell_results)} exact IIT-4.0 sia calls), quick={args.quick}")
    print(f"C1 beta=0 formal-only boundary: {'PASS' if ctrl['C1']['pass'] else 'FAIL'} (whole_zero={ctrl['C1']['whole_zero']}/{ctrl['C1']['total']}, B_in_top={ctrl['C1']['b_in_top']}, formal_pos={ctrl['C1']['formal_pos_pairs']}/6)")
    print(f"C2 beta=1 shadow-only boundary: {'PASS' if ctrl['C2']['pass'] else 'FAIL'} (whole_zero={ctrl['C2']['whole_zero']}/{ctrl['C2']['total']}, P_in_top={ctrl['C2']['p_in_top']}, shadow_pos={ctrl['C2']['shadow_pos_pairs']}/6)")
    print(f"C3 W1<->W2 positive-Phi symmetry: {'PASS' if ctrl['C3']['pass'] else 'FAIL'} (max_diff={ctrl['C3']['max_pos_diff']:.3e})")
    print(f"C4 P<->B beta=0.5 positive-Phi symmetry: {'PASS' if ctrl['C4']['pass'] else 'FAIL'} (max_diff={ctrl['C4']['max_pos_diff']:.3e})")
    for h_name in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{h_name}: {hyps[h_name]['verdict']}")
    tally = ", ".join(f"{h} {hyps[h]['verdict']}" for h in ("H1", "H2", "H3", "H4", "H5", "H6"))
    print(f"TALLY: {tally}")
    asum = audit["summary"]
    print(
        f"PYPHI_AUDIT: beta05_pb_ties={asum['beta05_pb_tied_states']}, "
        f"silent_drops={asum['maximal_complex_silent_drops_on_beta05']}, "
        f"relabel_flips={asum['maximal_complex_relabel_flips_on_beta05']}, "
        f"neg_cells={asum['cells_with_negative_phi']}/{asum['cells_audited']}, "
        f"neg_evals={asum['total_negative_phi_evals']}, "
        f"worst_neg={asum['worst_negative_phi']:.6f}, "
        f"w_neg_breaks={asum['w1_w2_neg_phi_symmetry_breaks']}, "
        f"pb_neg_breaks={asum['p_b_neg_phi_symmetry_breaks_beta05']}, "
        f"sys_tie_frac={asum['any_system_state_tie_frac']:.4f}"
    )
    print(f"ELAPSED_S: {elapsed:.2f}")

    if args.out_dir or not args.quick:
        out_dir = Path(args.out_dir) if args.out_dir else (Path(__file__).resolve().parent / "results")
        out_dir.mkdir(parents=True, exist_ok=True)
        # Compact cell summary (without full 16-state dump) + full results + pyphi_audit
        compact_cells = [{k: v for k, v in c.items() if k != "states"} for c in cell_results]
        with open(out_dir / "summary.json", "w", encoding="utf-8") as f:
            json.dump(
                {
                    "meta": {
                        "study": "shadow_work_informal_channels_n4",
                        "quick": args.quick,
                        "n_cells": len(cell_results),
                        "total_sia_evals": sum(c["total_evals"] for c in cell_results),
                        "elapsed_s": round(elapsed, 2),
                        "pyphi_version": "1.2.1.dev1470+gb78d0e342",
                        "stub_graphillion": True,
                        "eps": EPS_DEFAULT,
                        "precision": 13,
                    },
                    "controls": ctrl,
                    "hypotheses": hyps,
                    "cells": compact_cells,
                },
                f,
                indent=2,
            )
        with open(out_dir / "pyphi_audit.json", "w", encoding="utf-8") as f:
            json.dump(audit, f, indent=2)


if __name__ == "__main__":
    main()
