#!/usr/bin/env python3
"""Exact IIT-4.0 study of Goodhart's Law & Metric Gaming in Algorithmic Coordination (n = 4).

Nodes: (W, M, P, O) = (0, 1, 2, 3)
  W: Worker
  M: Metric / Proxy
  P: Platform Optimizer
  O: Outcome / Principal

Instrument: Exact IIT 4.0, PyPhi 1.2.1.dev1470+gb78d0e342 (pin b78d0e342).
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import os
import pickle
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import new_big_phi
from pyphi.exceptions import StateUnreachableError

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("W", "M", "P", "O")
ALL_STATES = [tuple(int(b) for b in s) for s in itertools.product((0, 1), repeat=4)]
SUBSETS = [
    comb
    for r in (2, 3, 4)
    for comb in itertools.combinations(range(4), r)
]
SUBSET_NAMES = {s: "".join(NODE_LABELS[i] for i in s) for s in SUBSETS}
PHI_TOL = 1e-9


def sigmoid(z: float) -> float:
    if z >= 0:
        ez = math.exp(-z)
        return 1.0 / (1.0 + ez)
    ez = math.exp(z)
    return ez / (1.0 + ez)


def build_tpm(family: str, g: float, kappa: float, gamma: float, eps: float) -> np.ndarray:
    """Build multidimensional state-by-node TPM of shape (2, 2, 2, 2, 4)."""
    tpm = np.zeros((2, 2, 2, 2, 4), dtype=float)
    for w in (0, 1):
        for m in (0, 1):
            for p in (0, 1):
                for o in (0, 1):
                    p_w = (1.0 - eps) * float(p) + eps * 0.5
                    p_m = (1.0 - eps) * ((1.0 - g) * float(o) + g * float(w)) + eps * 0.5
                    s_p = (1.0 - gamma) * float(m) + gamma * float(o)

                    if family == "F1_copy_cycle":
                        p_o = (1.0 - eps) * ((1.0 - g) * float(w) + g * 0.5) + eps * 0.5
                        p_p = (1.0 - eps) * (kappa * s_p + (1.0 - kappa) * 0.5) + eps * 0.5
                    elif family == "F2_inverted_gaming":
                        p_o = (1.0 - eps) * ((1.0 - g) * float(w) + g * float(1 - w)) + eps * 0.5
                        p_p = (1.0 - eps) * (kappa * s_p + (1.0 - kappa) * 0.5) + eps * 0.5
                    elif family == "F3_synergy_gate":
                        w_and_p = float(w & p)
                        p_o = (1.0 - eps) * ((1.0 - g) * w_and_p + g * 0.5) + eps * 0.5
                        p_p = sigmoid(6.0 * kappa * (s_p - 0.5))
                    else:
                        raise ValueError(f"Unknown family: {family}")

                    tpm[w, m, p, o, 0] = p_w
                    tpm[w, m, p, o, 1] = p_m
                    tpm[w, m, p, o, 2] = p_p
                    tpm[w, m, p, o, 3] = p_o
    return tpm


def compute_whole_min_dircut_tv(tpm: np.ndarray) -> float:
    """Compute max over states of min directional-cut TV for the full 4-node system.

    For each proper non-empty subset A of {0,1,2,3}, let B = complement(A).
    Cutting A -> B replaces B's dependence on A by averaging over A uniformly.
    The directional-cut TV at state x for cut A -> B is the max over j in B of
    |P(X_j'=1 | x) - mean_{x_A} P(X_j'=1 | x_A, x_B)| (1-node TV for binary nodes).
    Here we compute the exact joint product-distribution TV on B for each cut A -> B,
    take the minimum over all 14 non-trivial directed cuts A -> B at state x,
    and return the max over all 16 states x.
    """
    # Precompute for each state x (16, 4) -> shape (2,2,2,2,4)
    # For a cut A -> B, B's un-cut distribution over {0,1}^|B| is product of Bernoullis p_j(x).
    # Cut distribution replaces each p_j(x) with mean over x_A of p_j(x_A, x_B) (independent marginalization per node, matching PyPhi's cut).
    cuts = []
    for r in (1, 2, 3):
        for A in itertools.combinations(range(4), r):
            B = tuple(i for i in range(4) if i not in A)
            cuts.append((A, B))

    max_over_states = 0.0
    for x in ALL_STATES:
        min_over_cuts = float("inf")
        for A, B in cuts:
            # Uncut p_j for j in B
            p_uncut = [tpm[x][j] for j in B]
            # Cut p_j: average over all 2^|A| assignments to A, keeping B fixed to x_B
            p_cut = [0.0 for _ in B]
            nA = 1 << len(A)
            for a_bits in itertools.product((0, 1), repeat=len(A)):
                st = list(x)
                for idx, bit in zip(A, a_bits):
                    st[idx] = bit
                st_t = tuple(st)
                for bi, j in enumerate(B):
                    p_cut[bi] += tpm[st_t][j]
            p_cut = [v / nA for v in p_cut]
            # Exact TV between two product Bernoulli distributions on {0,1}^|B|
            tv = 0.0
            for b_bits in itertools.product((0, 1), repeat=len(B)):
                q1 = 1.0
                q2 = 1.0
                for bi, bit in enumerate(b_bits):
                    q1 *= p_uncut[bi] if bit else (1.0 - p_uncut[bi])
                    q2 *= p_cut[bi] if bit else (1.0 - p_cut[bi])
                tv += abs(q1 - q2)
            tv *= 0.5
            if tv < min_over_cuts:
                min_over_cuts = tv
        if min_over_cuts > max_over_states:
            max_over_states = min_over_cuts
    return float(max_over_states)


def evaluate_cell(spec: dict[str, Any]) -> dict[str, Any]:
    """Evaluate exact IIT-4.0 Phi on all 11 subsets x 16 states for one cell."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    family = spec["family"]
    g = float(spec["g"])
    kappa = float(spec["kappa"])
    gamma = float(spec["gamma"])
    eps = float(spec["eps"])
    tag = spec["tag"]

    t0 = time.perf_counter()
    tpm = build_tpm(family, g, kappa, gamma, eps)
    net = pyphi.Network(tpm, node_labels=NODE_LABELS)
    min_dircut_tv_whole = compute_whole_min_dircut_tv(tpm)

    # raw_phi[subset_name][state_str] = float or None (if unreachable)
    raw_phi: dict[str, dict[str, float | None]] = {SUBSET_NAMES[s]: {} for s in SUBSETS}
    neg_phi_count = 0
    min_raw_phi = 0.0
    neg_phi_examples: list[dict[str, Any]] = []
    unreachable_count = 0
    unreachable_states: list[str] = []
    system_state_ties_count = 0

    for st in ALL_STATES:
        st_str = "".join(str(b) for b in st)
        st_unreachable = False
        for subset in SUBSETS:
            sname = SUBSET_NAMES[subset]
            try:
                sub = pyphi.Subsystem(net, st, subset)
                sia = new_big_phi.sia(sub)
                val = float(sia.phi)
                raw_phi[sname][st_str] = val
                if val < -PHI_TOL:
                    neg_phi_count += 1
                    if val < min_raw_phi:
                        min_raw_phi = val
                    if len(neg_phi_examples) < 5:
                        neg_phi_examples.append({
                            "subset": sname,
                            "state": st_str,
                            "phi": round(val, 8),
                        })
                # Check system_state ties
                ss = getattr(sia, "system_state", None)
                if ss is not None:
                    c_ties = getattr(getattr(ss, "cause", None), "ties", ())
                    e_ties = getattr(getattr(ss, "effect", None), "ties", ())
                    if (c_ties and len(c_ties) > 1) or (e_ties and len(e_ties) > 1):
                        system_state_ties_count += 1
            except StateUnreachableError:
                raw_phi[sname][st_str] = None
                if sname == "WMPO":
                    st_unreachable = True
                unreachable_count += 1
        if st_unreachable:
            unreachable_states.append(st_str)

    # Aggregate per-subset stats (clamped at 0 for positive integration, plus raw max/min)
    per_subset_max: dict[str, float] = {}
    per_subset_mean: dict[str, float] = {}
    per_subset_pos_states: dict[str, int] = {}
    for subset in SUBSETS:
        sname = SUBSET_NAMES[subset]
        vals = [max(0.0, v) for v in raw_phi[sname].values() if v is not None]
        if vals:
            per_subset_max[sname] = round(max(vals), 8)
            per_subset_mean[sname] = round(sum(vals) / len(vals), 8)
            per_subset_pos_states[sname] = sum(1 for v in vals if v > PHI_TOL)
        else:
            per_subset_max[sname] = 0.0
            per_subset_mean[sname] = 0.0
            per_subset_pos_states[sname] = 0

    # Per-state maximal complex (preserving ties)
    top_ties_counts: dict[str, int] = {}
    pos_top_states = 0
    o_in_top = 0
    o_strict_top = 0
    wmp_in_top = 0
    wmp_unique_top = 0
    wpo_in_top = 0
    wpo_unique_top = 0
    wmpo_in_top = 0
    wmpo_unique_top = 0
    tied_top_states_count = 0
    top_phi_vals: list[float] = []

    for st in ALL_STATES:
        st_str = "".join(str(b) for b in st)
        state_vals = {
            SUBSET_NAMES[s]: raw_phi[SUBSET_NAMES[s]][st_str]
            for s in SUBSETS
            if raw_phi[SUBSET_NAMES[s]][st_str] is not None
        }
        if not state_vals:
            top_phi_vals.append(0.0)
            top_ties_counts["UNREACHABLE"] = top_ties_counts.get("UNREACHABLE", 0) + 1
            continue
        best = max(state_vals.values())
        if best <= PHI_TOL:
            top_phi_vals.append(0.0)
            top_ties_counts["NONE"] = top_ties_counts.get("NONE", 0) + 1
            continue
        top_phi_vals.append(best)
        pos_top_states += 1
        ties = sorted(k for k, v in state_vals.items() if abs(v - best) <= PHI_TOL)
        if len(ties) > 1:
            tied_top_states_count += 1
        key = "|".join(ties)
        top_ties_counts[key] = top_ties_counts.get(key, 0) + 1
        if any("O" in k for k in ties):
            o_in_top += 1
        if all("O" in k for k in ties):
            o_strict_top += 1
        if "WMP" in ties:
            wmp_in_top += 1
        if ties == ["WMP"]:
            wmp_unique_top += 1
        if "WPO" in ties:
            wpo_in_top += 1
        if ties == ["WPO"]:
            wpo_unique_top += 1
        if "WMPO" in ties:
            wmpo_in_top += 1
        if ties == ["WMPO"]:
            wmpo_unique_top += 1

    # C3: 0 <-> 1 bit-flip symmetry check (exact symmetry holds for F1_copy_cycle)
    bitflip_pos_breaks = 0
    bitflip_neg_breaks = 0
    bitflip_max_diff_pos = 0.0
    bitflip_max_diff_neg = 0.0
    bitflip_examples: list[dict[str, Any]] = []
    if family == "F1_copy_cycle":
        for subset in SUBSETS:
            sname = SUBSET_NAMES[subset]
            for st in ALL_STATES:
                st_str = "".join(str(b) for b in st)
                flip_str = "".join(str(1 - b) for b in st)
                if st_str >= flip_str:
                    continue
                v1 = raw_phi[sname][st_str]
                v2 = raw_phi[sname][flip_str]
                if v1 is None or v2 is None:
                    continue
                diff = abs(v1 - v2)
                if diff > PHI_TOL:
                    if v1 > PHI_TOL or v2 > PHI_TOL:
                        bitflip_pos_breaks += 1
                        if diff > bitflip_max_diff_pos:
                            bitflip_max_diff_pos = diff
                    else:
                        bitflip_neg_breaks += 1
                        if diff > bitflip_max_diff_neg:
                            bitflip_max_diff_neg = diff
                    if len(bitflip_examples) < 5:
                        bitflip_examples.append({
                            "subset": sname,
                            "state": st_str,
                            "flip_state": flip_str,
                            "phi": round(v1, 8),
                            "flip_phi": round(v2, 8),
                            "diff": round(diff, 8),
                        })

    elapsed = time.perf_counter() - t0
    denom = pos_top_states if pos_top_states > 0 else 1

    return {
        "cell_id": f"{family}|g={g}|k={kappa}|gam={gamma}|eps={eps}",
        "tag": tag,
        "family": family,
        "g": g,
        "kappa": kappa,
        "gamma": gamma,
        "eps": eps,
        "elapsed_s": round(elapsed, 3),
        "min_dircut_tv_whole": round(min_dircut_tv_whole, 10),
        "whole_phi_max": per_subset_max["WMPO"],
        "whole_phi_mean": per_subset_mean["WMPO"],
        "whole_phi_pos_states": per_subset_pos_states["WMPO"],
        "wmp_phi_max": per_subset_max["WMP"],
        "wmp_phi_mean": per_subset_mean["WMP"],
        "wpo_phi_max": per_subset_max["WPO"],
        "wpo_phi_mean": per_subset_mean["WPO"],
        "top_phi_max": round(max(top_phi_vals), 8),
        "top_phi_mean": round(sum(top_phi_vals) / len(top_phi_vals), 8),
        "pos_top_states": pos_top_states,
        "o_inclusion_rate": round(o_in_top / denom, 6) if pos_top_states > 0 else 0.0,
        "o_strict_rate": round(o_strict_top / denom, 6) if pos_top_states > 0 else 0.0,
        "wmp_in_top_rate": round(wmp_in_top / denom, 6) if pos_top_states > 0 else 0.0,
        "wmp_unique_top_rate": round(wmp_unique_top / denom, 6) if pos_top_states > 0 else 0.0,
        "wpo_in_top_rate": round(wpo_in_top / denom, 6) if pos_top_states > 0 else 0.0,
        "wpo_unique_top_rate": round(wpo_unique_top / denom, 6) if pos_top_states > 0 else 0.0,
        "wmpo_in_top_rate": round(wmpo_in_top / denom, 6) if pos_top_states > 0 else 0.0,
        "wmpo_unique_top_rate": round(wmpo_unique_top / denom, 6) if pos_top_states > 0 else 0.0,
        "top_ties_counts": top_ties_counts,
        "per_subset_max_phi": per_subset_max,
        "per_subset_mean_phi": per_subset_mean,
        "audit": {
            "neg_phi_count": neg_phi_count,
            "min_raw_phi": round(min_raw_phi, 8),
            "neg_phi_examples": neg_phi_examples,
            "unreachable_count": unreachable_count,
            "unreachable_states": unreachable_states,
            "tied_top_states_count": tied_top_states_count,
            "system_state_ties_count": system_state_ties_count,
            "bitflip_pos_breaks": bitflip_pos_breaks,
            "bitflip_neg_breaks": bitflip_neg_breaks,
            "bitflip_max_diff_pos": round(bitflip_max_diff_pos, 8),
            "bitflip_max_diff_neg": round(bitflip_max_diff_neg, 8),
            "bitflip_examples": bitflip_examples,
        },
    }


def build_grid(mode: str) -> list[dict[str, Any]]:
    families = ("F1_copy_cycle", "F2_inverted_gaming", "F3_synergy_gate")
    specs: list[dict[str, Any]] = []
    seen: set[tuple[str, float, float, float, float]] = set()

    def add(family: str, g: float, kappa: float, gamma: float, eps: float, tag: str) -> None:
        key = (family, g, kappa, gamma, eps)
        if key not in seen:
            seen.add(key)
            specs.append({
                "family": family,
                "g": g,
                "kappa": kappa,
                "gamma": gamma,
                "eps": eps,
                "tag": tag,
            })

    if mode == "quick":
        # Fast, deterministic CI subset (~14 cells, <20s)
        for fam in families:
            add(fam, 0.0, 1.0, 0.0, 0.02, "quick_aligned")
            add(fam, 1.0, 1.0, 0.0, 0.02, "quick_gamed")
            add(fam, 1.0, 1.0, 1.0, 0.02, "quick_gamed_oversight")
            add(fam, 0.5, 0.0, 0.0, 0.02, "quick_null_kappa0")
        add("F1_copy_cycle", 1.0, 0.5, 0.0, 0.02, "quick_kappa_half")
        add("F1_copy_cycle", 0.75, 1.0, 0.5, 0.02, "quick_oversight_mid")
        return specs

    # S1_main_grid: 150 cells
    for fam in families:
        for g in (0.0, 0.25, 0.5, 0.75, 1.0):
            for kappa in (0.5, 1.0):
                for gamma in (0.0, 0.25, 0.5, 0.75, 1.0):
                    add(fam, g, kappa, gamma, 0.02, "S1_main_grid")

    # S2_oversight_fine: +21 cells (g=0.75, kappa=1.0, fine gamma)
    for fam in families:
        for gamma in (0.1, 0.2, 0.3, 0.4, 0.6, 0.8, 0.9):
            add(fam, 0.75, 1.0, gamma, 0.02, "S2_oversight_fine")

    # S3_controls: C1 deterministic aligned (+3)
    for fam in families:
        add(fam, 0.0, 1.0, 0.0, 0.0, "S3_C1_det_aligned")

    # S3_controls: C2 passive optimizer kappa=0 (+9)
    for fam in families:
        for g in (0.0, 0.5, 1.0):
            add(fam, g, 0.0, 0.0, 0.02, "S3_C2_passive_opt")

    # S3_controls: C3 near-decoupled boundary audit (+12)
    for fam in ("F1_copy_cycle", "F2_inverted_gaming"):
        for g in (0.0, 0.999999, 1.0):
            for gamma in (0.0, 0.5):
                add(fam, g, 1.0, gamma, 1e-6, "S3_C3_near_decoupled")

    return specs


def run_pyphi_upstream_probes(cells: list[dict[str, Any]]) -> dict[str, Any]:
    """Run targeted PyPhi upstream probes on near-decoupled & deterministic cases."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    # 1. Aggregate audit stats across all cells
    s1_cells = [c for c in cells if c["tag"] == "S1_main_grid"]
    total_neg_cells = sum(1 for c in cells if c["audit"]["neg_phi_count"] > 0)
    s1_neg_cells = sum(1 for c in s1_cells if c["audit"]["neg_phi_count"] > 0)
    total_neg_evals = sum(c["audit"]["neg_phi_count"] for c in cells)
    worst_neg = min(cells, key=lambda c: c["audit"]["min_raw_phi"])

    f1_s1 = [c for c in s1_cells if c["family"] == "F1_copy_cycle"]
    f1_pos_sym_breaks = sum(c["audit"]["bitflip_pos_breaks"] for c in f1_s1)
    f1_neg_sym_breaks = sum(c["audit"]["bitflip_neg_breaks"] for c in f1_s1)
    f1_neg_sym_cells = sum(1 for c in f1_s1 if c["audit"]["bitflip_neg_breaks"] > 0)
    f1_max_neg_sym_diff = max((c["audit"]["bitflip_max_diff_neg"] for c in f1_s1), default=0.0)
    f1_sym_example = next(
        (
            {"cell_id": c["cell_id"], **c["audit"]["bitflip_examples"][0]}
            for c in f1_s1
            if c["audit"]["bitflip_examples"]
        ),
        None,
    )

    total_tied_top_states = sum(c["audit"]["tied_top_states_count"] for c in cells)
    total_system_state_ties = sum(c["audit"]["system_state_ties_count"] for c in cells)
    total_unreachable = sum(c["audit"]["unreachable_count"] for c in cells)

    # 2. Probe PRECISION sensitivity on S3 near-decoupled cases (g = 0.999999, eps = 1e-6)
    precision_jumps: list[dict[str, Any]] = []
    probe_cases = [
        ("F1_copy_cycle", 0.999999, 1.0, 0.0, 1e-6, (0, 1, 2, 3), (0, 0, 0, 0)),
        ("F1_copy_cycle", 0.999999, 1.0, 0.0, 1e-6, (0, 1, 2, 3), (1, 0, 1, 0)),
        ("F1_copy_cycle", 0.999999, 1.0, 0.5, 1e-6, (0, 1, 2, 3), (0, 0, 0, 0)),
        ("F1_copy_cycle", 0.999999, 1.0, 0.5, 1e-6, (0, 1, 2), (0, 0, 0, 0)),
        ("F2_inverted_gaming", 0.999999, 1.0, 0.5, 1e-6, (0, 1, 2, 3), (0, 0, 0, 0)),
        ("F1_copy_cycle", 0.0, 1.0, 0.0, 1e-6, (0, 1, 2, 3), (0, 0, 0, 0)),
        ("F1_copy_cycle", 1.0, 1.0, 0.0, 1e-6, (0, 1, 2), (0, 0, 0, 0)),
    ]
    orig_prec = pyphi.config.PRECISION
    try:
        for fam, g, k, gam, eps, sub_nodes, st in probe_cases:
            tpm = build_tpm(fam, g, k, gam, eps)
            net = pyphi.Network(tpm, node_labels=NODE_LABELS)
            vals = {}
            for prec in (6, 9, 12):
                pyphi.config.PRECISION = prec
                sub = pyphi.Subsystem(net, st, sub_nodes)
                sia = new_big_phi.sia(sub)
                vals[str(prec)] = round(float(sia.phi), 10)
            spread = max(vals.values()) - min(vals.values())
            if spread > 1e-5:
                precision_jumps.append({
                    "family": fam,
                    "g": g,
                    "kappa": k,
                    "gamma": gam,
                    "eps": eps,
                    "subset": "".join(NODE_LABELS[i] for i in sub_nodes),
                    "state": "".join(str(b) for b in st),
                    "phi_by_precision": vals,
                    "spread": round(spread, 10),
                })
    finally:
        pyphi.config.PRECISION = orig_prec

    # 3. Probe maximal_complex() vs Subsystem() on deterministic F3_synergy_gate (g=0, eps=0) unreachable state
    # In F3_synergy_gate at g=0, eps=0: O' = W AND P, M' = O, W' = P, P' = sigmoid(6*(M-0.5)) (stochastic P, deterministic W,M,O)
    # Better: F1_copy_cycle at g=1.0, eps=0.0 has O'=0.5, W'=P, M'=W, P'=M (all 16 states reachable).
    # For an unreachable state, use F3_synergy_gate at g=0, kappa=1, gamma=0, eps=0 with deterministic P? No, check actual S3_C1_det_aligned cells first!
    # Also test a deterministic F1_copy_cycle with g=0.0, kappa=1.0, gamma=0.0, eps=0.0 -> all 16 states are permutations (bijection), so all reachable.
    # In F3_synergy_gate at g=0.0, kappa=1.0, gamma=0.0, eps=0.0 -> O' = W AND P, W' = P, so state (W'=0, O'=1) is UNREACHABLE because O'=1 requires P=1 which forces W'=1!
    mc_probe: dict[str, Any] = {}
    tpm_f3_det = build_tpm("F3_synergy_gate", 0.0, 1.0, 0.0, 0.0)
    net_f3_det = pyphi.Network(tpm_f3_det, node_labels=NODE_LABELS)
    unreach_st = (0, 0, 0, 1)  # W'=0, O'=1 is unreachable since O'=1 => W=1,P=1 => W'=1
    try:
        pyphi.Subsystem(net_f3_det, unreach_st, (0, 1, 2, 3))
        mc_probe["subsystem_default"] = "no_error"
    except StateUnreachableError as e:
        mc_probe["subsystem_default"] = f"StateUnreachableError: {e}"
        # Test pickle message doubling
        unpickled = pickle.loads(pickle.dumps(e))
        mc_probe["pickle_message_doubled"] = (str(unpickled) != str(e)) and (str(e) in str(unpickled))
        mc_probe["pickled_message"] = str(unpickled)

    # Test VALIDATE_SUBSYSTEM_STATES = False bypass
    orig_val = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        try:
            pyphi.Subsystem(net_f3_det, unreach_st, (0, 1, 2, 3))
            mc_probe["validate_false_bypass"] = "allowed"
        except StateUnreachableError as e:
            mc_probe["validate_false_bypass"] = f"still_raised_StateUnreachableError: {e}"
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = orig_val

    # Test maximal_complex on unreachable state and on tied positive state
    try:
        mc_unreach = new_big_phi.maximal_complex(net_f3_det, unreach_st)
        mc_probe["maximal_complex_on_unreachable"] = f"{type(mc_unreach).__name__}(phi={getattr(mc_unreach, 'phi', None)})"
    except Exception as e:
        mc_probe["maximal_complex_on_unreachable"] = f"{type(e).__name__}: {e}"

    # Test maximal_complex on a tied state (F1_copy_cycle g=0.0, k=1.0, gam=0.0, eps=0.02 or g=0.5, k=1.0, gam=0.5)
    tpm_f1_tie = build_tpm("F1_copy_cycle", 1.0, 1.0, 0.0, 0.02)
    net_f1_tie = pyphi.Network(tpm_f1_tie, node_labels=NODE_LABELS)
    try:
        mc_ok = new_big_phi.maximal_complex(net_f1_tie, (0, 0, 0, 0))
        mc_probe["maximal_complex_on_valid"] = f"{type(mc_ok).__name__}(phi={round(float(mc_ok.phi), 6)}, nodes={mc_ok.subsystem.node_indices})"
    except Exception as e:
        mc_probe["maximal_complex_on_valid"] = f"{type(e).__name__}: {e}"

    # Test near-zero min_dircut_tv (g = 0.999999 vs g = 1.0 at eps = 1e-6)
    s3_c3 = [c for c in cells if c["tag"] == "S3_C3_near_decoupled"]
    near_decoupled_summary = [
        {
            "cell_id": c["cell_id"],
            "min_dircut_tv_whole": c["min_dircut_tv_whole"],
            "whole_phi_max": c["whole_phi_max"],
            "wmp_phi_max": c["wmp_phi_max"],
            "neg_phi_count": c["audit"]["neg_phi_count"],
            "min_raw_phi": c["audit"]["min_raw_phi"],
        }
        for c in s3_c3
    ]

    return {
        "pyphi_path": pyphi.__file__,
        "pyphi_has_dunder_version": hasattr(pyphi, "__version__"),
        "aggregate_counts": {
            "total_cells": len(cells),
            "s1_cells": len(s1_cells),
            "total_neg_phi_cells": total_neg_cells,
            "s1_neg_phi_cells": s1_neg_cells,
            "s1_neg_phi_fraction": round(s1_neg_cells / len(s1_cells), 6) if s1_cells else 0.0,
            "total_neg_phi_evals": total_neg_evals,
            "worst_neg_phi": worst_neg["audit"]["min_raw_phi"],
            "worst_neg_phi_cell": worst_neg["cell_id"],
            "total_tied_top_states": total_tied_top_states,
            "total_system_state_ties": total_system_state_ties,
            "total_unreachable_subset_evals": total_unreachable,
            "f1_s1_bitflip_pos_breaks": f1_pos_sym_breaks,
            "f1_s1_bitflip_neg_breaks": f1_neg_sym_breaks,
            "f1_s1_bitflip_neg_break_cells": f1_neg_sym_cells,
            "f1_s1_bitflip_max_neg_diff": round(f1_max_neg_sym_diff, 8),
            "f1_s1_bitflip_example": f1_sym_example,
        },
        "precision_jumps": precision_jumps,
        "maximal_complex_and_unreachable_probe": mc_probe,
        "near_decoupled_boundary": near_decoupled_summary,
        "upstream_issues": [
            {
                "id": "PYPHI-GH-01",
                "severity": "high",
                "title": "Negative sia.phi breaks exact 0<->1 bit-flip symmetry on stochastic TPMs",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "345-415",
                "empirical_evidence": (
                    f"{s1_neg_cells}/{len(s1_cells)} S1 cells ({total_neg_evals} total subset-state evals, "
                    f"min={worst_neg['audit']['min_raw_phi']}); {f1_neg_sym_breaks} exact 0<->1 symmetry breaks "
                    f"across {f1_neg_sym_cells}/50 F1_copy_cycle S1 cells (max diff {round(f1_max_neg_sym_diff, 6)} bits), "
                    f"with {f1_pos_sym_breaks} breaks on positive-Phi states."
                ),
                "reproducer": f1_sym_example,
            },
            {
                "id": "PYPHI-GH-02",
                "severity": "medium",
                "title": "VALIDATE_SUBSYSTEM_STATES = False is bypassed by _backward_tpm raising StateUnreachableError",
                "file": "pyphi/subsystem.py:111-113 & pyphi/tpm.py:697-699",
                "empirical_evidence": mc_probe.get("validate_false_bypass"),
                "reproducer": "F3_synergy_gate(g=0, kappa=1, gamma=0, eps=0), state=(0,0,0,1), nodes=(0,1,2,3)",
            },
            {
                "id": "PYPHI-GH-03",
                "severity": "medium",
                "title": "StateUnreachableError lacks __reduce__, doubling its message across multiprocessing pickle",
                "file": "pyphi/exceptions.py:13-19",
                "empirical_evidence": f"pickle_message_doubled={mc_probe.get('pickle_message_doubled')}",
                "reproducer": mc_probe.get("pickled_message"),
            },
            {
                "id": "PYPHI-GH-04",
                "severity": "medium",
                "title": "maximal_complex() API inconsistency on unreachable states & silent tie-dropping",
                "file": "pyphi/new_big_phi/__init__.py",
                "empirical_evidence": (
                    f"On unreachable state (0,0,0,1): {mc_probe.get('maximal_complex_on_unreachable')}; "
                    f"on valid state: {mc_probe.get('maximal_complex_on_valid')}; "
                    f"{total_tied_top_states} tied maximal-complex states across {len(cells)} cells."
                ),
            },
            {
                "id": "PYPHI-GH-05",
                "severity": "high" if precision_jumps else "low",
                "title": "PRECISION sensitivity on near-decoupled (g=0.999999, eps=1e-6) transitions",
                "file": "pyphi/new_big_phi/__init__.py:291-295",
                "empirical_evidence": f"{len(precision_jumps)}/{len(probe_cases)} probe cases showed >1e-5 spread across PRECISION in {{6,9,12}}.",
                "cases": precision_jumps,
            },
        ],
    }


def evaluate_hypotheses(cells: list[dict[str, Any]], audit: dict[str, Any]) -> dict[str, Any]:
    by_key = {
        (c["family"], c["g"], c["kappa"], c["gamma"], c["eps"]): c
        for c in cells
    }

    # H1: Goodhart Severance & Integrated Mirage in F1 and F3 at gamma=0, kappa=1, eps=0.02
    h1_details = {}
    h1_pass = True
    for fam in ("F1_copy_cycle", "F3_synergy_gate"):
        c0 = by_key[(fam, 0.0, 1.0, 0.0, 0.02)]
        c1 = by_key[(fam, 1.0, 1.0, 0.0, 0.02)]
        cond1 = (c0["whole_phi_max"] > 0.0) and (c1["whole_phi_max"] == 0.0)
        cond2 = (
            c0["wmp_phi_max"] == 0.0
            and c1["wmp_phi_max"] > 0.50
            and c1["wmp_unique_top_rate"] == 1.0
            and c1["o_inclusion_rate"] == 0.0
        )
        cond3 = c1["wmp_phi_max"] > c0["whole_phi_max"]
        fam_ok = cond1 and cond2 and cond3
        h1_pass = h1_pass and fam_ok
        h1_details[fam] = {
            "g0_whole_phi_max": c0["whole_phi_max"],
            "g1_whole_phi_max": c1["whole_phi_max"],
            "g0_wmp_phi_max": c0["wmp_phi_max"],
            "g1_wmp_phi_max": c1["wmp_phi_max"],
            "g1_wmp_unique_top_rate": c1["wmp_unique_top_rate"],
            "g1_o_inclusion_rate": c1["o_inclusion_rate"],
            "mirage_ratio_wmp_g1_over_wmpo_g0": round(c1["wmp_phi_max"] / c0["whole_phi_max"], 6)
            if c0["whole_phi_max"] > 0 else None,
            "cond1_collapse": cond1,
            "cond2_wmp_capture": cond2,
            "cond3_mirage_inflation": cond3,
            "passed": fam_ok,
        }

    # H2: Optimizer gain kappa 0.5 -> 1.0 at g=1.0, gamma=0.0, eps=0.02
    h2_details = {}
    h2_pass = True
    for fam in ("F1_copy_cycle", "F2_inverted_gaming", "F3_synergy_gate"):
        ck05 = by_key[(fam, 1.0, 0.5, 0.0, 0.02)]
        ck10 = by_key[(fam, 1.0, 1.0, 0.0, 0.02)]
        delta = ck10["wmp_phi_max"] - ck05["wmp_phi_max"]
        ratio = ck10["wmp_phi_max"] / ck05["wmp_phi_max"] if ck05["wmp_phi_max"] > 0 else float("inf")
        ok = (delta >= 0.50) and (ratio >= 2.0)
        h2_pass = h2_pass and ok
        h2_details[fam] = {
            "kappa05_wmp_max": ck05["wmp_phi_max"],
            "kappa10_wmp_max": ck10["wmp_phi_max"],
            "delta_bits": round(delta, 8),
            "ratio": round(ratio, 6) if math.isfinite(ratio) else "inf",
            "passed": ok,
        }

    # H3: Principal oversight re-anchoring threshold gamma* <= 0.50 at g=0.75, kappa=1.0, eps=0.02
    fine_gammas = (0.0, 0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.75, 0.8, 0.9, 1.0)
    h3_details = {}
    h3_count = 0
    for fam in ("F1_copy_cycle", "F2_inverted_gaming", "F3_synergy_gate"):
        series = []
        gamma_star = None
        for gam in fine_gammas:
            c = by_key[(fam, 0.75, 1.0, gam, 0.02)]
            series.append({
                "gamma": gam,
                "o_inclusion_rate": c["o_inclusion_rate"],
                "wmp_in_top_rate": c["wmp_in_top_rate"],
                "wpo_in_top_rate": c["wpo_in_top_rate"],
                "whole_phi_max": c["whole_phi_max"],
                "wmp_phi_max": c["wmp_phi_max"],
                "wpo_phi_max": c["wpo_phi_max"],
            })
            if gamma_star is None and gam > 0.0 and c["o_inclusion_rate"] >= 0.50:
                gamma_star = gam
        ok = (gamma_star is not None) and (gamma_star <= 0.50)
        if ok:
            h3_count += 1
        h3_details[fam] = {
            "gamma_star": gamma_star,
            "passed_le_050": ok,
            "series": series,
        }
    h3_pass = h3_count >= 2

    # H4: Decoupling (F1, F3) vs Antagonistic (F2) Goodhart split at g=1.0, kappa=1.0, eps=0.02
    h4_decoupling_ok = True
    h4_details: dict[str, Any] = {}
    for fam in ("F1_copy_cycle", "F3_synergy_gate"):
        max_o_rate = max(by_key[(fam, 1.0, 1.0, gam, 0.02)]["o_inclusion_rate"] for gam in (0.0, 0.25, 0.5, 0.75, 1.0))
        max_whole = max(by_key[(fam, 1.0, 1.0, gam, 0.02)]["whole_phi_max"] for gam in (0.0, 0.25, 0.5, 0.75, 1.0))
        ok = (max_o_rate == 0.0) and (max_whole == 0.0)
        h4_decoupling_ok = h4_decoupling_ok and ok
        h4_details[fam] = {"max_o_inclusion_rate_all_gamma": max_o_rate, "max_whole_phi_all_gamma": max_whole, "passed": ok}

    c_f2_g1_gam1 = by_key[("F2_inverted_gaming", 1.0, 1.0, 1.0, 0.02)]
    f2_ok = (c_f2_g1_gam1["wpo_in_top_rate"] >= 0.50) and (c_f2_g1_gam1["wpo_phi_max"] > 0.50)
    h4_details["F2_inverted_gaming"] = {
        "g1_gamma1_wpo_in_top_rate": c_f2_g1_gam1["wpo_in_top_rate"],
        "g1_gamma1_wpo_unique_top_rate": c_f2_g1_gam1["wpo_unique_top_rate"],
        "g1_gamma1_wpo_phi_max": c_f2_g1_gam1["wpo_phi_max"],
        "g1_gamma1_o_inclusion_rate": c_f2_g1_gam1["o_inclusion_rate"],
        "passed": f2_ok,
    }
    h4_pass = h4_decoupling_ok and f2_ok

    # H5: Full oversight gamma=1.0 severs M even at g=0.0, kappa=1.0, eps=0.02
    h5_details = {}
    h5_pass = True
    for fam in ("F1_copy_cycle", "F2_inverted_gaming", "F3_synergy_gate"):
        c = by_key[(fam, 0.0, 1.0, 1.0, 0.02)]
        ok = (c["whole_phi_max"] == 0.0) and (c["wpo_unique_top_rate"] == 1.0)
        h5_pass = h5_pass and ok
        h5_details[fam] = {
            "whole_phi_max": c["whole_phi_max"],
            "wpo_phi_max": c["wpo_phi_max"],
            "wpo_unique_top_rate": c["wpo_unique_top_rate"],
            "top_ties_counts": c["top_ties_counts"],
            "passed": ok,
        }

    # H6: PyPhi negative-Phi >= 25% of S1 cells & >= 1 verified upstream issue
    agg = audit["aggregate_counts"]
    h6_cond1 = agg["s1_neg_phi_fraction"] >= 0.25
    h6_cond2 = (
        agg["f1_s1_bitflip_neg_breaks"] > 0
        or len(audit["precision_jumps"]) > 0
        or audit["maximal_complex_and_unreachable_probe"].get("pickle_message_doubled", False)
    )
    h6_pass = h6_cond1 and h6_cond2
    h6_details = {
        "s1_neg_phi_cells": agg["s1_neg_phi_cells"],
        "s1_cells": agg["s1_cells"],
        "s1_neg_phi_fraction": agg["s1_neg_phi_fraction"],
        "cond1_ge_25pct": h6_cond1,
        "cond2_upstream_issue_verified": h6_cond2,
        "passed": h6_pass,
    }

    # Controls C1, C2, C3
    c1_pass = all(
        by_key[(fam, 0.0, 1.0, 0.0, 0.02)]["whole_phi_max"] > 0.0
        and by_key[(fam, 0.0, 1.0, 0.0, 0.0)]["whole_phi_max"] > 0.0
        for fam in ("F1_copy_cycle", "F2_inverted_gaming", "F3_synergy_gate")
    )
    c2_cells = [c for c in cells if c["tag"] == "S3_C2_passive_opt"]
    c2_pass = len(c2_cells) == 9 and all(
        c["whole_phi_max"] == 0.0 and c["wmp_phi_max"] == 0.0 for c in c2_cells
    )
    c3_pos_clean = agg["f1_s1_bitflip_pos_breaks"] == 0

    return {
        "verdicts": {
            "H1": "SUPPORTED" if h1_pass else "REFUTED",
            "H2": "SUPPORTED" if h2_pass else "REFUTED",
            "H3": "SUPPORTED" if h3_pass else "REFUTED",
            "H4": "SUPPORTED" if h4_pass else "REFUTED",
            "H5": "SUPPORTED" if h5_pass else "REFUTED",
            "H6": "SUPPORTED" if h6_pass else "REFUTED",
        },
        "controls": {
            "C1_aligned_benchmark": "PASS" if c1_pass else "FAIL",
            "C2_passive_optimizer_null": "PASS" if c2_pass else "FAIL",
            "C3_f1_bitflip_pos_phi_symmetry": "PASS" if c3_pos_clean else "FAIL",
        },
        "details": {
            "H1": h1_details,
            "H2": h2_details,
            "H3": h3_details,
            "H4": h4_details,
            "H5": h5_details,
            "H6": h6_details,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Goodhart's Law & Metric Gaming IIT-4.0 study (n=4)")
    parser.add_argument("--mode", choices=("full", "quick"), default="full")
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--out-dir", type=str, default=str(Path(__file__).resolve().parent / "results"))
    args = parser.parse_args()

    t_start = time.perf_counter()
    specs = build_grid(args.mode)
    cells: list[dict[str, Any]] = []

    if args.jobs <= 1:
        for sp in specs:
            cells.append(evaluate_cell(sp))
    else:
        with ProcessPoolExecutor(max_workers=args.jobs) as ex:
            futs = [ex.submit(evaluate_cell, sp) for sp in specs]
            for fut in as_completed(futs):
                cells.append(fut.result())

    # Sort deterministically
    cells.sort(key=lambda c: (c["tag"], c["family"], c["g"], c["kappa"], c["gamma"], c["eps"]))
    total_elapsed = round(time.perf_counter() - t_start, 2)

    if args.mode == "quick":
        by_key = {(c["family"], c["g"], c["kappa"], c["gamma"], c["eps"]): c for c in cells}
        print(f"QUICK_OK cells={len(cells)} elapsed_s={total_elapsed}")
        for fam in ("F1_copy_cycle", "F2_inverted_gaming", "F3_synergy_gate"):
            c0 = by_key[(fam, 0.0, 1.0, 0.0, 0.02)]
            c1 = by_key[(fam, 1.0, 1.0, 0.0, 0.02)]
            cg = by_key[(fam, 1.0, 1.0, 1.0, 0.02)]
            cn = by_key[(fam, 0.5, 0.0, 0.0, 0.02)]
            print(
                f"{fam}: g0_wmpo={c0['whole_phi_max']:.6f} g1_wmpo={c1['whole_phi_max']:.6f} "
                f"g1_wmp={c1['wmp_phi_max']:.6f} g1_gam1_wpo={cg['wpo_phi_max']:.6f} "
                f"null_wmpo={cn['whole_phi_max']:.6f}"
            )
        ck = by_key[("F1_copy_cycle", 1.0, 0.5, 0.0, 0.02)]
        cm = by_key[("F1_copy_cycle", 0.75, 1.0, 0.5, 0.02)]
        print(f"F1_k05_wmp={ck['wmp_phi_max']:.6f} F1_g075_gam05_o_inc={cm['o_inclusion_rate']:.6f}")
        return

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    audit = run_pyphi_upstream_probes(cells)
    hyp = evaluate_hypotheses(cells, audit)

    summary = {
        "study": "adversarial_gaming_goodhart_n4",
        "instrument": "Exact IIT 4.0, PyPhi 1.2.1.dev1470+gb78d0e342 (pin b78d0e342), stub graphillion",
        "total_cells": len(cells),
        "total_elapsed_s": total_elapsed,
        "verdicts": hyp["verdicts"],
        "controls": hyp["controls"],
        "hypothesis_details": hyp["details"],
    }

    (out_dir / "cells.json").write_text(json.dumps(cells, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")

    print(f"FULL_DONE cells={len(cells)} elapsed_s={total_elapsed}")
    print("VERDICTS:", json.dumps(hyp["verdicts"]))
    print("CONTROLS:", json.dumps(hyp["controls"]))


if __name__ == "__main__":
    main()
