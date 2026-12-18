"""Exact IIT-4.0 Disintermediation Bypass Threshold study (n = 3 and n = 4).

Starts from irreducibly integrated platform-mediated arrangements at n = 3 ({W, S, C})
and n = 4 ({P1, P2, P3, S}) and continuously dials up a direct peer-to-peer bypass
channel with weight gamma in {0.0, 0.1, ..., 1.0} across symmetric (AND, OR),
asymmetric (ASYM), and parity (XOR, XNOR) platform gates at epsilon = 0.01 and
deterministic endpoints (epsilon = 0.0, gamma in {0.0, 1.0}).

Run full study:
    PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python \
        org_frontier/studies/disintermediation_bypass_threshold/study.py --jobs 2

Run quick CI check:
    PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python \
        org_frontier/studies/disintermediation_bypass_threshold/study.py --quick --jobs 2
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import os
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import new_big_phi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"

GATES = ("AND", "OR", "ASYM", "XOR", "XNOR")
GAMMAS = tuple(round(0.1 * k, 1) for k in range(11))
EPS_STOCH = 0.01
TIE_TOL = 1e-9


def platform_gate(gate: str, peers: tuple[int, ...]) -> int:
    if gate == "AND":
        return int(all(peers))
    if gate == "OR":
        return int(any(peers))
    if gate == "ASYM":
        # n=3: W & ~C; n=4: P1 & P2 & ~P3
        return int(all(peers[:-1]) and (1 - peers[-1]))
    if gate == "XOR":
        val = 0
        for p in peers:
            val ^= p
        return val
    if gate == "XNOR":
        val = 0
        for p in peers:
            val ^= p
        return 1 - val
    raise ValueError(f"Unknown gate: {gate}")


def build_tpm(n: int, gate: str, gamma: float, eps: float, mode: str = "two_way") -> tuple[np.ndarray, tuple[str, ...], int]:
    """Build state-by-node TPM in PyPhi little-endian (LOLI) state order.

    n=3: labels ('W', 'S', 'C'), platform index S=1, peers=(0, 2)
    n=4: labels ('P1', 'P2', 'P3', 'S'), platform index S=3, peers=(0, 1, 2)
    mode: 'two_way' (symmetric peer bypass) or 'one_way' (n=3 only: only C bypasses to read W).
    """
    if n == 3:
        labels = ("W", "S", "C")
        s_idx = 1
        peer_idxs = (0, 2)
    elif n == 4:
        labels = ("P1", "P2", "P3", "S")
        s_idx = 3
        peer_idxs = (0, 1, 2)
    else:
        raise ValueError(f"Unsupported n={n}")

    tpm = np.zeros((1 << n, n), dtype=np.float64)
    for row in range(1 << n):
        state = pyphi.convert.le_index2state(row, n)
        s_val = state[s_idx]
        peers = tuple(state[i] for i in peer_idxs)

        # Platform update
        g_val = float(platform_gate(gate, peers))
        tpm[row, s_idx] = (1.0 - 2.0 * eps) * g_val + eps

        # Mediated party targets m_i(S)
        med = []
        for pos in range(len(peer_idxs)):
            if gate == "ASYM" and pos == len(peer_idxs) - 1:
                med.append(float(1 - s_val))
            else:
                med.append(float(s_val))

        # Direct peer bypass targets b_i(P_{-i})
        for pos, node_i in enumerate(peer_idxs):
            others = [peers[j] for j in range(len(peer_idxs)) if j != pos]
            b_val = sum(others) / len(others)
            if mode == "one_way":
                # Only the last peer (C at n=3) bypasses to read W; W stays purely mediated
                eff_gamma = gamma if pos == len(peer_idxs) - 1 else 0.0
            else:
                eff_gamma = gamma
            p_clean = (1.0 - eff_gamma) * med[pos] + eff_gamma * b_val
            tpm[row, node_i] = (1.0 - 2.0 * eps) * p_clean + eps

    return tpm, labels, s_idx


def subset_label(subset: tuple[int, ...], labels: tuple[str, ...]) -> str:
    return "+".join(labels[i] for i in subset)


def evaluate_network_task(task: tuple[int, str, float, float, str]) -> dict:
    """Evaluate all subsets (|K| >= 2) across all 2^n states for one network."""
    n, gate, gamma, eps, mode = task
    t0 = time.perf_counter()
    tpm, labels, s_idx = build_tpm(n, gate, gamma, eps, mode=mode)
    net = pyphi.Network(tpm, node_labels=labels)
    peer_idxs = tuple(i for i in range(n) if i != s_idx)

    subsets = []
    for r in range(2, n + 1):
        subsets.extend(itertools.combinations(range(n), r))

    subset_max_phi: dict[tuple[int, ...], float] = {k: 0.0 for k in subsets}
    subset_max_raw_phi: dict[tuple[int, ...], float] = {k: -1e9 for k in subsets}
    subset_sum_phi: dict[tuple[int, ...], float] = {k: 0.0 for k in subsets}
    subset_best_state: dict[tuple[int, ...], tuple[int, ...]] = {}

    neg_phi_events = []
    unreachable_events = 0
    per_state_ties = 0
    warnings_caught = []

    with warnings.catch_warnings(record=True) as wlist:
        warnings.simplefilter("always")
        for row in range(1 << n):
            state = pyphi.convert.le_index2state(row, n)
            state_phis = {}
            for k in subsets:
                try:
                    sub = pyphi.Subsystem(net, state, k)
                    sia = new_big_phi.sia(sub)
                    raw_phi = float(sia.phi)
                except pyphi.exceptions.StateUnreachableError:
                    unreachable_events += 1
                    raw_phi = 0.0
                if raw_phi < -1e-12:
                    neg_phi_events.append({
                        "state": list(state),
                        "subset": subset_label(k, labels),
                        "raw_phi": raw_phi,
                    })
                phi_pos = max(0.0, raw_phi)
                state_phis[k] = phi_pos
                subset_sum_phi[k] += phi_pos
                if raw_phi > subset_max_raw_phi[k]:
                    subset_max_raw_phi[k] = raw_phi
                if phi_pos > subset_max_phi[k] + 1e-15 or k not in subset_best_state:
                    if phi_pos >= subset_max_phi[k]:
                        subset_max_phi[k] = phi_pos
                        subset_best_state[k] = state

            s_max = max(state_phis.values())
            if s_max > TIE_TOL:
                tied = [k for k, v in state_phis.items() if abs(v - s_max) <= TIE_TOL]
                if len(tied) > 1:
                    per_state_ties += 1
        for w in wlist:
            warnings_caught.append(f"{w.category.__name__}: {w.message}")

    full_k = tuple(range(n))
    whole_phi = subset_max_phi[full_k]
    mean_whole_phi = subset_sum_phi[full_k] / (1 << n)
    peer_phi = subset_max_phi[peer_idxs]

    global_max = max(subset_max_phi.values())
    if global_max > TIE_TOL:
        top_subsets = [k for k, v in subset_max_phi.items() if abs(v - global_max) <= TIE_TOL]
    else:
        top_subsets = []

    s_in_any_top = any(s_idx in k for k in top_subsets)
    s_expelled = (len(top_subsets) > 0) and (not s_in_any_top)

    best_s_phi = max(v for k, v in subset_max_phi.items() if s_idx in k)
    best_peer_sub_phi = max(v for k, v in subset_max_phi.items() if s_idx not in k)
    best_2peer_phi = max(
        (v for k, v in subset_max_phi.items() if s_idx not in k and len(k) == 2),
        default=0.0,
    )

    elapsed = time.perf_counter() - t0
    return {
        "n": n,
        "gate": gate,
        "gamma": gamma,
        "eps": eps,
        "mode": mode,
        "whole_phi": whole_phi,
        "mean_whole_phi": mean_whole_phi,
        "peer_phi": peer_phi,
        "best_s_phi": best_s_phi,
        "best_peer_sub_phi": best_peer_sub_phi,
        "best_2peer_phi": best_2peer_phi,
        "global_max_phi": global_max,
        "top_complexes": [subset_label(k, labels) for k in top_subsets],
        "s_expelled": s_expelled,
        "subset_max_phi": {subset_label(k, labels): v for k, v in subset_max_phi.items()},
        "whole_best_state": "".join(str(b) for b in subset_best_state[full_k]),
        "peer_best_state": "".join(str(b) for b in subset_best_state[peer_idxs]),
        "neg_phi_count": len(neg_phi_events),
        "neg_phi_min": min((e["raw_phi"] for e in neg_phi_events), default=0.0),
        "neg_phi_sample": neg_phi_events[:3],
        "unreachable_events": unreachable_events,
        "per_state_ties": per_state_ties,
        "warnings": sorted(set(warnings_caught)),
        "elapsed_s": elapsed,
    }


def run_pyphi_upstream_audit(rows: list[dict]) -> dict:
    """Active inspection of PyPhi bugs, edge cases, tie-breaking, and precision quirks."""
    audit: dict = {
        "pyphi_file": pyphi.__file__,
        "pyphi_precision": int(pyphi.config.PRECISION),
        "graphillion_stub": True,
        "findings": [],
    }

    # 1. Negative sia.phi & W <-> C node-relabeling symmetry breaking on continuous gamma
    neg_rows = [r for r in rows if r["neg_phi_count"] > 0]
    relabel_breaks = []
    for gate in ("AND", "XOR"):
        for gamma in (0.1, 0.3, 0.5, 0.7, 0.9):
            tpm, labels, _ = build_tpm(3, gate, gamma, EPS_STOCH, "two_way")
            net = pyphi.Network(tpm, node_labels=labels)
            # Mirror states (1, s, 0) vs (0, s, 1) under W <-> C symmetry
            for s_bit in (0, 1):
                st_a = (1, s_bit, 0)
                st_b = (0, s_bit, 1)
                phi_a = float(new_big_phi.sia(pyphi.Subsystem(net, st_a, (0, 1, 2))).phi)
                phi_b = float(new_big_phi.sia(pyphi.Subsystem(net, st_b, (0, 1, 2))).phi)
                if abs(phi_a - phi_b) > 1e-9:
                    relabel_breaks.append({
                        "gate": gate,
                        "gamma": gamma,
                        "state_a": list(st_a),
                        "phi_a": phi_a,
                        "state_b": list(st_b),
                        "phi_b": phi_b,
                        "abs_diff": abs(phi_a - phi_b),
                    })
    audit["negative_phi_summary"] = {
        "networks_with_neg_phi": len(neg_rows),
        "total_neg_phi_events": sum(r["neg_phi_count"] for r in neg_rows),
        "min_raw_phi": min((r["neg_phi_min"] for r in neg_rows), default=0.0),
        "wc_mirror_symmetry_breaks": len(relabel_breaks),
        "max_mirror_diff": max((b["abs_diff"] for b in relabel_breaks), default=0.0),
        "examples": relabel_breaks[:5],
    }

    # 2. partition_scheme="GENERAL" dead-code bug on mediated baseline (n=3 AND, gamma=0, eps=0)
    tpm3, labels3, _ = build_tpm(3, "AND", 0.0, 0.0, "two_way")
    net3 = pyphi.Network(tpm3, node_labels=labels3)
    sub3 = pyphi.Subsystem(net3, (1, 1, 1), (0, 1, 2))
    phi_default = float(new_big_phi.sia(sub3).phi)
    phi_general = float(new_big_phi.sia(sub3, partition_scheme="GENERAL").phi)
    audit["general_partition_scheme_bug"] = {
        "file_line": "pyphi/new_big_phi/__init__.py:352",
        "system": "n=3 AND gamma=0.0 eps=0.0 state=(1,1,1)",
        "phi_default": phi_default,
        "phi_general": phi_general,
        "silent_zero_confirmed": (phi_default > 1.0 and phi_general == 0.0),
    }

    # 3. maximal_complex() NullPhiStructure return-type bug + silent tie-breaking
    tpm3_end, _, _ = build_tpm(3, "AND", 1.0, 0.0, "two_way")
    net3_end = pyphi.Network(tpm3_end, node_labels=labels3)
    # State (0,0,0) at gamma=0, eps=0 for AND is reducible (all subsets phi=0)
    mc_reducible = new_big_phi.maximal_complex(net3, (0, 0, 0))
    has_node_indices = hasattr(mc_reducible, "node_indices")
    # Silent tie-breaking at gamma=0, eps=0 state=(1,1,1) where W+S+C, W+S, S+C all tie at 2.0
    mc_tied_1 = new_big_phi.maximal_complex(net3, (1, 1, 1))
    # Permute nodes (0,1,2) -> (2,1,0) (W <-> C)
    perm_idx = [pyphi.convert.state2le_index((s[2], s[1], s[0])) for s in
                (pyphi.convert.le_index2state(i, 3) for i in range(8))]
    tpm3_perm = tpm3[perm_idx][:, [2, 1, 0]]
    net3_perm = pyphi.Network(tpm3_perm, node_labels=("C", "S", "W"))
    mc_tied_2 = new_big_phi.maximal_complex(net3_perm, (1, 1, 1))
    # Also check state (1,1,0) on AND gamma=0.5 eps=0.01 where W+S and S+C might tie, or AND gamma=0 eps=0.01
    audit["maximal_complex_bugs"] = {
        "file_line": "pyphi/new_big_phi/__init__.py:578-582",
        "reducible_return_type": type(mc_reducible).__name__,
        "reducible_has_node_indices": has_node_indices,
        "tied_state_default_pick": tuple(mc_tied_1.node_labels.indices2labels(mc_tied_1.node_indices)) if hasattr(mc_tied_1, "node_indices") else None,
        "tied_state_permuted_pick": tuple(mc_tied_2.node_labels.indices2labels(mc_tied_2.node_indices)) if hasattr(mc_tied_2, "node_indices") else None,
        "tied_phi": float(mc_tied_1.phi),
    }

    # 4. NEW CHECK: PyPhiFloat / config.PRECISION=6 rounding artifacts on continuous gamma!
    # Check whether two distinct nearby gamma values or a boundary gamma get quantized / tied
    # by config.PRECISION=6 in system_intrinsic_information or sia_minimization_key.
    tpm_a, _, _ = build_tpm(3, "AND", 0.5, EPS_STOCH, "two_way")
    tpm_b, _, _ = build_tpm(3, "AND", 0.5 + 1e-7, EPS_STOCH, "two_way")
    sub_a = pyphi.Subsystem(pyphi.Network(tpm_a, node_labels=labels3), (1, 1, 1), (0, 1, 2))
    sub_b = pyphi.Subsystem(pyphi.Network(tpm_b, node_labels=labels3), (1, 1, 1), (0, 1, 2))
    sia_a = new_big_phi.sia(sub_a)
    sia_b = new_big_phi.sia(sub_b)
    # Check PyPhiFloat equality vs float equality
    pyphi_eq = (sia_a.phi == sia_b.phi)
    raw_float_diff = abs(float(sia_a.phi) - float(sia_b.phi))
    # Also check NullSystemIrreducibilityAnalysis repr crash
    null_repr_err = None
    try:
        repr(mc_reducible)
    except Exception as exc:
        null_repr_err = f"{type(exc).__name__}: {exc}"
    audit["precision_and_repr_checks"] = {
        "delta_gamma": 1e-7,
        "raw_float_diff": raw_float_diff,
        "pyphi_float_equal_at_1e7_step": bool(pyphi_eq),
        "null_phi_structure_repr_error": null_repr_err,
        "total_per_state_ties_in_sweep": sum(r["per_state_ties"] for r in rows),
        "total_unreachable_events": sum(r["unreachable_events"] for r in rows),
    }

    return audit


def find_threshold(gate_rows: list[dict]) -> dict:
    ordered = sorted(gate_rows, key=lambda r: r["gamma"])
    expelled_gammas = [r["gamma"] for r in ordered if r["s_expelled"]]
    if not expelled_gammas:
        return {
            "gamma_star": None,
            "single_crossing": False,
            "whole_phi_at_star": None,
            "peer_phi_at_star": None,
            "gamma_interp": None,
            "monotone_nondec_whole": all(
                ordered[i + 1]["whole_phi"] >= ordered[i]["whole_phi"] - 1e-9
                for i in range(len(ordered) - 1)
            ),
            "peak_whole_gamma": max(ordered, key=lambda r: r["whole_phi"])["gamma"],
            "peak_whole_phi": max(r["whole_phi"] for r in ordered),
        }
    g_star = expelled_gammas[0]
    star_row = next(r for r in ordered if r["gamma"] == g_star)
    single_crossing = all(r["s_expelled"] for r in ordered if r["gamma"] >= g_star)

    # Linear interpolation of peer_sub_phi - best_s_phi crossing 0
    g_interp = None
    for i in range(len(ordered) - 1):
        d0 = ordered[i]["best_peer_sub_phi"] - ordered[i]["best_s_phi"]
        d1 = ordered[i + 1]["best_peer_sub_phi"] - ordered[i + 1]["best_s_phi"]
        if d0 <= 0.0 and d1 > 0.0:
            frac = -d0 / (d1 - d0)
            g_interp = ordered[i]["gamma"] + frac * (ordered[i + 1]["gamma"] - ordered[i]["gamma"])
            break

    monotone_nondec = all(
        ordered[i + 1]["whole_phi"] >= ordered[i]["whole_phi"] - 1e-9
        for i in range(len(ordered) - 1)
    )
    peak_row = max(ordered, key=lambda r: r["whole_phi"])
    return {
        "gamma_star": g_star,
        "single_crossing": single_crossing,
        "whole_phi_at_star": star_row["whole_phi"],
        "peer_phi_at_star": star_row["peer_phi"],
        "top_at_star": star_row["top_complexes"],
        "gamma_interp": g_interp,
        "monotone_nondec_whole": monotone_nondec,
        "peak_whole_gamma": peak_row["gamma"],
        "peak_whole_phi": peak_row["whole_phi"],
    }


def evaluate_hypotheses(rows: list[dict], quick: bool) -> dict:
    # Partition rows
    det_0 = [r for r in rows if r["eps"] == 0.0 and r["gamma"] == 0.0 and r["mode"] == "two_way"]
    det_1 = [r for r in rows if r["eps"] == 0.0 and r["gamma"] == 1.0 and r["mode"] == "two_way"]
    tw = [r for r in rows if r["eps"] == EPS_STOCH and r["mode"] == "two_way"]
    ow = [r for r in rows if r["eps"] == EPS_STOCH and r["mode"] == "one_way"]

    # C1: Deterministic endpoints & exact bit-flip duality
    c1_base_ok = all(r["whole_phi"] > 1e-6 and not r["s_expelled"] for r in det_0) and len(det_0) == 10
    c1_end_ok = all(r["whole_phi"] <= 1e-9 and r["s_expelled"] and r["peer_phi"] > 1e-6 for r in det_1) and len(det_1) == 10
    max_dual_diff = 0.0
    by_key = {(r["n"], r["gate"], r["gamma"]): r for r in tw}
    for n in (3, 4):
        for g in sorted({r["gamma"] for r in tw if r["n"] == n}):
            for g1, g2 in (("AND", "OR"), ("XOR", "XNOR")):
                d = abs(by_key[(n, g1, g)]["whole_phi"] - by_key[(n, g2, g)]["whole_phi"])
                max_dual_diff = max(max_dual_diff, d)
    c1_dual_ok = max_dual_diff < 1e-9
    c1_pass = c1_base_ok and c1_end_ok and c1_dual_ok

    # C2: One-way bypass entrenchment control (n=3, eps=0.01)
    ow_expelled_gates = sum(
        1 for gate in GATES
        if any(r["s_expelled"] for r in ow if r["gate"] == gate)
    )
    ow_max_peer_phi = max((r["peer_phi"] for r in ow), default=0.0)
    c2_pass = (ow_expelled_gates == 0) and (ow_max_peer_phi <= 1e-9)

    # Thresholds per (n, gate)
    thresholds = {}
    for n in (3, 4):
        for gate in GATES:
            g_rows = [r for r in tw if r["n"] == n and r["gate"] == gate]
            thresholds[f"n{n}_{gate}"] = find_threshold(g_rows)

    # H1: Universal single-crossing disintermediation threshold (10/10)
    h1_count = sum(
        1 for t in thresholds.values()
        if t["gamma_star"] is not None and t["gamma_star"] >= 0.1 and t["single_crossing"]
    )
    h1_pass = (h1_count == 10)

    # H2: Parity gates bifurcate earliest at both n=3 and n=4
    h2_n3 = (
        thresholds["n3_XOR"]["gamma_star"] == thresholds["n3_XNOR"]["gamma_star"]
        and thresholds["n3_AND"]["gamma_star"] == thresholds["n3_OR"]["gamma_star"]
        and thresholds["n3_XOR"]["gamma_star"] is not None
        and thresholds["n3_AND"]["gamma_star"] is not None
        and thresholds["n3_XOR"]["gamma_star"] < thresholds["n3_AND"]["gamma_star"]
    )
    h2_n4 = (
        thresholds["n4_XOR"]["gamma_star"] == thresholds["n4_XNOR"]["gamma_star"]
        and thresholds["n4_AND"]["gamma_star"] == thresholds["n4_OR"]["gamma_star"]
        and thresholds["n4_XOR"]["gamma_star"] is not None
        and thresholds["n4_AND"]["gamma_star"] is not None
        and thresholds["n4_XOR"]["gamma_star"] < thresholds["n4_AND"]["gamma_star"]
    )
    h2_pass = h2_n3 and h2_n4

    # H3: ASYM < AND at both n=3 and n=4
    h3_n3 = (
        thresholds["n3_ASYM"]["gamma_star"] is not None
        and thresholds["n3_AND"]["gamma_star"] is not None
        and thresholds["n3_ASYM"]["gamma_star"] < thresholds["n3_AND"]["gamma_star"]
    )
    h3_n4 = (
        thresholds["n4_ASYM"]["gamma_star"] is not None
        and thresholds["n4_AND"]["gamma_star"] is not None
        and thresholds["n4_ASYM"]["gamma_star"] < thresholds["n4_AND"]["gamma_star"]
    )
    h3_pass = h3_n3 and h3_n4

    # H4: whole_phi non-monotonic (0/10 monotone non-dec) & expulsion precedes collapse (>=8/10)
    h4_monotone_count = sum(1 for t in thresholds.values() if t["monotone_nondec_whole"])
    h4_precedes_count = sum(
        1 for t in thresholds.values()
        if t["whole_phi_at_star"] is not None and t["whole_phi_at_star"] > 1e-6
    )
    h4_pass = (h4_monotone_count == 0) and (h4_precedes_count >= 8)

    # H5: gamma*(n=4) >= gamma*(n=3) for all 5 gates and > for at least 3/5
    h5_ge = sum(
        1 for gate in GATES
        if thresholds[f"n4_{gate}"]["gamma_star"] is not None
        and thresholds[f"n3_{gate}"]["gamma_star"] is not None
        and thresholds[f"n4_{gate}"]["gamma_star"] >= thresholds[f"n3_{gate}"]["gamma_star"]
    )
    h5_gt = sum(
        1 for gate in GATES
        if thresholds[f"n4_{gate}"]["gamma_star"] is not None
        and thresholds[f"n3_{gate}"]["gamma_star"] is not None
        and thresholds[f"n4_{gate}"]["gamma_star"] > thresholds[f"n3_{gate}"]["gamma_star"]
    )
    h5_pass = (h5_ge == 5) and (h5_gt >= 3)

    # H6: At n=4, gamma=1.0, eps=0.01, unique maximal complex is P1+P2+P3 for 5/5 gates
    n4_end = [r for r in tw if r["n"] == 4 and r["gamma"] == 1.0]
    h6_count = sum(1 for r in n4_end if r["top_complexes"] == ["P1+P2+P3"])
    h6_pass = (h6_count == 5)

    return {
        "quick_mode": quick,
        "C1": {
            "pass": c1_pass,
            "base_ok": c1_base_ok,
            "end_ok": c1_end_ok,
            "max_dual_diff": max_dual_diff,
        },
        "C2": {
            "pass": c2_pass,
            "one_way_expelled_gates": ow_expelled_gates,
            "one_way_max_peer_phi": ow_max_peer_phi,
        },
        "H1": {"verdict": "S" if h1_pass else "R", "count": h1_count, "total": 10},
        "H2": {"verdict": "S" if h2_pass else "R", "n3": h2_n3, "n4": h2_n4},
        "H3": {"verdict": "S" if h3_pass else "R", "n3": h3_n3, "n4": h3_n4},
        "H4": {
            "verdict": "S" if h4_pass else "R",
            "monotone_count": h4_monotone_count,
            "expulsion_precedes_collapse_count": h4_precedes_count,
        },
        "H5": {"verdict": "S" if h5_pass else "R", "ge_count": h5_ge, "gt_count": h5_gt},
        "H6": {"verdict": "S" if h6_pass else "R", "full_peer_coalition_count": h6_count, "total": 5},
        "thresholds": thresholds,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Disintermediation bypass threshold exact IIT-4.0 study")
    parser.add_argument("--jobs", type=int, default=2, help="Max parallel workers (cap at 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification subset")
    parser.add_argument("--no-write", action="store_true", help="Do not overwrite results files")
    args = parser.parse_args()

    jobs = max(1, min(2, args.jobs))
    t_start = time.perf_counter()

    tasks: list[tuple[int, str, float, float, str]] = []
    # Deterministic endpoints (n=3, n=4)
    for n in (3, 4):
        for gate in GATES:
            for g in (0.0, 1.0):
                tasks.append((n, gate, g, 0.0, "two_way"))

    # n=3 full 11-point two-way sweep + C2 one-way control (fast: ~2-3s total)
    for gate in GATES:
        for g in GAMMAS:
            tasks.append((3, gate, g, EPS_STOCH, "two_way"))
            tasks.append((3, gate, g, EPS_STOCH, "one_way"))

    # n=4 two-way sweep
    n4_gammas = (0.0, 0.2, 0.6, 0.7, 0.8, 1.0) if args.quick else GAMMAS
    for gate in GATES:
        for g in n4_gammas:
            tasks.append((4, gate, g, EPS_STOCH, "two_way"))

    if jobs == 1:
        rows = [evaluate_network_task(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(evaluate_network_task, tasks))

    verdicts = evaluate_hypotheses(rows, quick=args.quick)

    # Fine-grid refinement (step 0.02) at n=3 around each gate's crossing (full run only)
    fine_rows = []
    if not args.quick:
        fine_tasks = []
        for gate in GATES:
            g_star = verdicts["thresholds"][f"n3_{gate}"]["gamma_star"]
            if g_star is not None and g_star >= 0.1:
                lo = round(g_star - 0.1, 2)
                for k in range(1, 5):
                    fine_tasks.append((3, gate, round(lo + 0.02 * k, 2), EPS_STOCH, "two_way"))
        if fine_tasks:
            with ProcessPoolExecutor(max_workers=jobs) as ex:
                fine_rows = list(ex.map(evaluate_network_task, fine_tasks))

    audit = run_pyphi_upstream_audit(rows)
    total_s = time.perf_counter() - t_start

    # Print deterministic summary lines (used by ci/reproduce.json)
    print(f"C1 deterministic endpoints & duality: {'PASS' if verdicts['C1']['pass'] else 'FAIL'} "
          f"(base={verdicts['C1']['base_ok']}, end={verdicts['C1']['end_ok']}, max_dual_diff={verdicts['C1']['max_dual_diff']:.2e})")
    print(f"C2 one-way bypass entrenchment (n=3): {'PASS' if verdicts['C2']['pass'] else 'FAIL'} "
          f"(expelled={verdicts['C2']['one_way_expelled_gates']}/5, max_peer_phi={verdicts['C2']['one_way_max_peer_phi']:.6f})")
    for n in (3, 4):
        for gate in GATES:
            t = verdicts["thresholds"][f"n{n}_{gate}"]
            g_int = f"{t['gamma_interp']:.4f}" if t["gamma_interp"] is not None else "None"
            w_star = f"{t['whole_phi_at_star']:.6f}" if t["whole_phi_at_star"] is not None else "None"
            p_star = f"{t['peer_phi_at_star']:.6f}" if t["peer_phi_at_star"] is not None else "None"
            print(f"n={n} gate={gate:<4} gamma*={t['gamma_star']} interp={g_int} "
                  f"whole_phi@star={w_star} peer_phi@star={p_star} "
                  f"peak_whole={t['peak_whole_phi']:.6f}@g={t['peak_whole_gamma']} "
                  f"single={t['single_crossing']}")
    tally = ", ".join(f"{h} {verdicts[h]['verdict']}" for h in ("H1", "H2", "H3", "H4", "H5", "H6"))
    print(f"tally: {tally}")
    print(f"pyphi_audit: neg_events={audit['negative_phi_summary']['total_neg_phi_events']} "
          f"wc_mirror_breaks={audit['negative_phi_summary']['wc_mirror_symmetry_breaks']} "
          f"general_silent_zero={audit['general_partition_scheme_bug']['silent_zero_confirmed']} "
          f"mc_reducible_type={audit['maximal_complex_bugs']['reducible_return_type']}")
    print(f"elapsed_s: {total_s:.2f} (networks={len(rows) + len(fine_rows)}, jobs={jobs}, quick={args.quick})")

    if not args.no_write and not args.quick:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        # Write main sweep CSV
        csv_path = RESULTS_DIR / "sweep_results.csv"
        fieldnames = [
            "n", "gate", "gamma", "eps", "mode",
            "whole_phi", "mean_whole_phi", "peer_phi",
            "best_s_phi", "best_peer_sub_phi", "best_2peer_phi",
            "global_max_phi", "top_complexes", "s_expelled",
            "whole_best_state", "peer_best_state",
            "neg_phi_count", "neg_phi_min", "per_state_ties", "elapsed_s",
        ]
        with csv_path.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            for r in rows + fine_rows:
                row_out = {k: r[k] for k in fieldnames}
                row_out["top_complexes"] = ";".join(r["top_complexes"])
                w.writerow(row_out)

        # Write summary JSON
        summary_path = RESULTS_DIR / "summary.json"
        summary_obj = {
            "total_elapsed_s": total_s,
            "networks_evaluated": len(rows) + len(fine_rows),
            "verdicts": verdicts,
            "fine_n3_rows": fine_rows,
            "deterministic_endpoints": [r for r in rows if r["eps"] == 0.0],
        }
        summary_path.write_text(json.dumps(summary_obj, indent=2))

        # Write PyPhi audit JSON
        audit_path = RESULTS_DIR / "pyphi_audit.json"
        audit_path.write_text(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
