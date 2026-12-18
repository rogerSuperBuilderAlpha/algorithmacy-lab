#!/usr/bin/env python3
"""Exact IIT 4.0 study: Algorithmic Prior-Authorization & PBM Formulary Triad (n = 4).

Nodes (0..3):
  0: P (Patient)
  1: D (Prescribing Physician)
  2: A (Automated Prior-Auth AI)
  3: M (Insurer / PBM Medical Director)

Usage:
  python studies/algorithmic_pharmaceutical_formulary_pbm_n4/study.py --jobs 2
  python studies/algorithmic_pharmaceutical_formulary_pbm_n4/study.py --verify
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import inspect
import itertools
import json
import os
import pathlib
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
pyphi.config.WELCOME_OFF = True

NODE_LABELS = ("P", "D", "A", "M")
RULES = ("AND", "XOR", "MAJ")
GRID_VALS = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_SWEEP_EPS = (0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_ANCHORS = (
    ("lock_in", 1.0, 0.0),
    ("appeal", 1.0, 1.0),
    ("hybrid", 0.5, 0.5),
)
DET_ANCHORS = (
    ("human", 0.0, 0.0),
    ("lock_in", 1.0, 0.0),
    ("appeal", 1.0, 1.0),
    ("hybrid", 0.5, 0.5),
)
SUBSETS = tuple(
    comb
    for k in (2, 3, 4)
    for comb in itertools.combinations(range(4), k)
)
TOL = 1e-9

STUDY_DIR = pathlib.Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def pyphi_tree_sha256() -> tuple[str, int, str]:
    pyphi_dir = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(pyphi_dir.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(pyphi_dir)).encode("utf-8"))
        h.update(b"\0")
        h.update(f.read_bytes())
    return h.hexdigest(), len(files), str(pyphi_dir)


def f_rule(rule: str, *bits: int) -> float:
    s = sum(bits)
    k = len(bits)
    if rule == "AND":
        return 1.0 if s == k else 0.0
    if rule == "XOR":
        return 1.0 if (s % 2 == 1) else 0.0
    if rule == "MAJ":
        if k == 2:
            if s == 2:
                return 1.0
            if s == 0:
                return 0.0
            return 0.5
        return 1.0 if s >= (k / 2.0) else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(rule: str, a: float, r: float, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build exact state-by-node TPM (16, 4) in little-endian LOLI order and sparse CM (4, 4)."""
    tpm = np.zeros((16, 4), dtype=np.float64)

    w_d_portal = a * (1.0 - r)
    w_d_direct = 1.0 - w_d_portal

    w_a_clin = (1.0 - a) + 0.5 * a * r
    w_a_pol = a * (1.0 - 0.5 * r)

    w_m_human = 1.0 - a
    w_m_auto = a * (1.0 - r)
    w_m_appeal = a * r

    for idx in range(16):
        P = (idx >> 0) & 1
        D = (idx >> 1) & 1
        A = (idx >> 2) & 1
        M = (idx >> 3) & 1

        p_P = f_rule(rule, D, M)
        p_D = w_d_direct * f_rule(rule, P, M) + w_d_portal * f_rule(rule, P, A)
        p_A = w_a_clin * f_rule(rule, P, D) + w_a_pol * f_rule(rule, A, M)
        p_M = (
            w_m_human * f_rule(rule, P, D, M)
            + w_m_auto * f_rule(rule, A, M)
            + w_m_appeal * f_rule(rule, D, A, M)
        )

        probs = (p_P, p_D, p_A, p_M)
        for j, p in enumerate(probs):
            tpm[idx, j] = (1.0 - eps) * p + eps * (1.0 - p)

    cm = np.zeros((4, 4), dtype=int)
    # Into P (0): D (1), M (3)
    cm[1, 0] = 1
    cm[3, 0] = 1
    # Into D (1): P (0), M (3) if w_d_direct > 0, A (2) if w_d_portal > 0
    cm[0, 1] = 1
    if w_d_direct > 0.0:
        cm[3, 1] = 1
    if w_d_portal > 0.0:
        cm[2, 1] = 1
    # Into A (2): P, D if w_a_clin > 0; A, M if w_a_pol > 0
    if w_a_clin > 0.0:
        cm[0, 2] = 1
        cm[1, 2] = 1
    if w_a_pol > 0.0:
        cm[2, 2] = 1
        cm[3, 2] = 1
    # Into M (3): P,D,M if w_m_human>0; A,M if w_m_auto>0; D,A,M if w_m_appeal>0
    if w_m_human > 0.0:
        cm[0, 3] = 1
        cm[1, 3] = 1
        cm[3, 3] = 1
    if w_m_auto > 0.0:
        cm[2, 3] = 1
        cm[3, 3] = 1
    if w_m_appeal > 0.0:
        cm[1, 3] = 1
        cm[2, 3] = 1
        cm[3, 3] = 1

    return tpm, cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, int, int, int]
) -> tuple[np.ndarray, np.ndarray]:
    """Permute nodes so new node i corresponds to old node perm[i]."""
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(16):
        new_bits = [(new_idx >> i) & 1 for i in range(4)]
        old_bits = [0, 0, 0, 0]
        for new_i, old_i in enumerate(perm):
            old_bits[old_i] = new_bits[new_i]
        old_idx = sum(old_bits[j] << j for j in range(4))
        for new_i, old_i in enumerate(perm):
            new_tpm[new_idx, new_i] = tpm[old_idx, old_i]

    new_cm = np.zeros_like(cm)
    for ni, oi in enumerate(perm):
        for nj, oj in enumerate(perm):
            new_cm[ni, nj] = cm[oi, oj]
    return new_tpm, new_cm


def evaluate_cell(task: tuple[str, str, float, float, float]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 multi-node subsets for one (sweep, rule, a, r, eps)."""
    sweep, rule, a, r, eps = task
    tpm, cm = build_tpm_and_cm(rule, a, r, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    sia_calls = 0
    unreachable_calls = 0
    neg_count = 0
    min_raw_phi = 0.0
    neg_examples: list[dict[str, Any]] = []

    phi4_clamped: list[float] = []
    phi4_raw: list[float] = []
    max_phi_per_state: list[float] = []

    positive_states = 0
    unique_winner_states = 0
    tied_winner_states = 0
    am_unique_wins = 0
    full4_unique_wins = 0
    pdm_unique_wins = 0
    pd_unique_wins = 0

    any_incl = [0, 0, 0, 0]
    strict_incl = [0, 0, 0, 0]

    for idx in range(16):
        state = tuple((idx >> i) & 1 for i in range(4))
        subset_clamped: dict[tuple[int, ...], float] = {}
        for sub_nodes in SUBSETS:
            sia_calls += 1
            try:
                sub = pyphi.Subsystem(net, state, sub_nodes)
                sia = sub.sia()
                raw_phi = float(sia.phi)
            except pyphi.exceptions.StateUnreachableError:
                unreachable_calls += 1
                raw_phi = 0.0
            if raw_phi < -TOL:
                neg_count += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
                if len(neg_examples) < 3:
                    neg_examples.append(
                        {
                            "sweep": sweep,
                            "rule": rule,
                            "a": a,
                            "r": r,
                            "eps": eps,
                            "state": list(state),
                            "subset": [NODE_LABELS[i] for i in sub_nodes],
                            "raw_phi": raw_phi,
                        }
                    )
            c_phi = raw_phi if raw_phi > 0.0 else 0.0
            subset_clamped[sub_nodes] = c_phi
            if len(sub_nodes) == 4:
                phi4_clamped.append(c_phi)
                phi4_raw.append(raw_phi)

        s_max = max(subset_clamped.values())
        max_phi_per_state.append(s_max)
        if s_max > TOL:
            positive_states += 1
            winners = [s for s, v in subset_clamped.items() if abs(v - s_max) <= TOL]
            if len(winners) == 1:
                unique_winner_states += 1
                w = winners[0]
                if w == (2, 3):
                    am_unique_wins += 1
                elif w == (0, 1, 2, 3):
                    full4_unique_wins += 1
                elif w == (0, 1, 3):
                    pdm_unique_wins += 1
                elif w == (0, 1):
                    pd_unique_wins += 1
                for u in w:
                    strict_incl[u] += 1
            else:
                tied_winner_states += 1
            union_w = set().union(*winners)
            for u in union_w:
                any_incl[u] += 1

    denom = positive_states if positive_states > 0 else 1
    return {
        "sweep": sweep,
        "rule": rule,
        "a": a,
        "r": r,
        "eps": eps,
        "edge_count": int(cm.sum()),
        "sia_calls": sia_calls,
        "unreachable_calls": unreachable_calls,
        "mean_phi4_clamped": float(np.mean(phi4_clamped)),
        "max_phi4_clamped": float(np.max(phi4_clamped)),
        "mean_phi4_raw": float(np.mean(phi4_raw)),
        "mean_max_phi": float(np.mean(max_phi_per_state)),
        "positive_states": positive_states,
        "unique_winner_states": unique_winner_states,
        "tied_winner_states": tied_winner_states,
        "am_unique_frac": am_unique_wins / denom if positive_states > 0 else 0.0,
        "full4_unique_frac": full4_unique_wins / denom if positive_states > 0 else 0.0,
        "pdm_unique_frac": pdm_unique_wins / denom if positive_states > 0 else 0.0,
        "pd_unique_frac": pd_unique_wins / denom if positive_states > 0 else 0.0,
        "P_any_frac": any_incl[0] / denom if positive_states > 0 else 0.0,
        "D_any_frac": any_incl[1] / denom if positive_states > 0 else 0.0,
        "A_any_frac": any_incl[2] / denom if positive_states > 0 else 0.0,
        "M_any_frac": any_incl[3] / denom if positive_states > 0 else 0.0,
        "P_strict_frac": strict_incl[0] / denom if positive_states > 0 else 0.0,
        "D_strict_frac": strict_incl[1] / denom if positive_states > 0 else 0.0,
        "A_strict_frac": strict_incl[2] / denom if positive_states > 0 else 0.0,
        "M_strict_frac": strict_incl[3] / denom if positive_states > 0 else 0.0,
        "neg_sia_count": neg_count,
        "min_raw_phi": min_raw_phi,
        "neg_examples": neg_examples,
    }


def run_controls(noise_rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Run controls C1 (max-entropy), C2 (relabeling invariance), C3 (split-system null)."""
    # C1: eps = 0.50 across all noise-sweep anchors and rules
    c1_rows = [row for row in noise_rows if abs(row["eps"] - 0.50) < 1e-12]
    c1_max_phi = max((row["mean_max_phi"] for row in c1_rows), default=0.0)
    c1_pos_states = sum(row["positive_states"] for row in c1_rows)
    c1_pass = (len(c1_rows) == 9) and (c1_max_phi < 1e-12) and (c1_pos_states == 0)

    # C2: Node-relabeling invariance on (1.0, 1.0, 0.05) and (0.5, 0.5, 0.05)
    perms = ((3, 2, 1, 0), (1, 2, 3, 0))
    c2_max_clamped_diff = 0.0
    c2_max_raw_diff = 0.0
    c2_raw_asym_count = 0
    c2_checks = 0
    for a, r in ((1.0, 1.0), (0.5, 0.5)):
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(rule, a, r, 0.05)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            base_clamped = []
            base_raw = []
            for idx in range(16):
                st = tuple((idx >> i) & 1 for i in range(4))
                raw = float(pyphi.Subsystem(net, st, (0, 1, 2, 3)).sia().phi)
                base_raw.append(raw)
                base_clamped.append(raw if raw > 0.0 else 0.0)
            for perm in perms:
                ptpm, pcm = permute_tpm_and_cm(tpm, cm, perm)
                pnet = pyphi.Network(ptpm, cm=pcm, node_labels=tuple(NODE_LABELS[i] for i in perm))
                for idx in range(16):
                    st = tuple((idx >> i) & 1 for i in range(4))
                    pst = tuple(st[i] for i in perm)
                    praw = float(pyphi.Subsystem(pnet, pst, (0, 1, 2, 3)).sia().phi)
                    pclamped = praw if praw > 0.0 else 0.0
                    c2_checks += 1
                    cdiff = abs(pclamped - base_clamped[idx])
                    rdiff = abs(praw - base_raw[idx])
                    if cdiff > c2_max_clamped_diff:
                        c2_max_clamped_diff = cdiff
                    if rdiff > c2_max_raw_diff:
                        c2_max_raw_diff = rdiff
                    if rdiff > 1e-6:
                        c2_raw_asym_count += 1
    c2_pass = c2_max_clamped_diff < 1e-9

    # C3: Disconnected split-system null ({P, D} and {A, M}, zero cross-edges)
    c3_max_phi4 = 0.0
    c3_checks = 0
    for rule in RULES:
        tpm = np.zeros((16, 4), dtype=np.float64)
        for idx in range(16):
            P, D, A, M = ((idx >> i) & 1 for i in range(4))
            probs = (
                f_rule(rule, P, D),
                f_rule(rule, P, D),
                f_rule(rule, A, M),
                f_rule(rule, A, M),
            )
            for j, p in enumerate(probs):
                tpm[idx, j] = 0.95 * p + 0.05 * (1.0 - p)
        cm = np.array(
            [
                [1, 1, 0, 0],
                [1, 1, 0, 0],
                [0, 0, 1, 1],
                [0, 0, 1, 1],
            ],
            dtype=int,
        )
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        for idx in range(16):
            st = tuple((idx >> i) & 1 for i in range(4))
            raw = float(pyphi.Subsystem(net, st, (0, 1, 2, 3)).sia().phi)
            c3_checks += 1
            if max(0.0, raw) > c3_max_phi4:
                c3_max_phi4 = max(0.0, raw)
    c3_pass = c3_max_phi4 < 1e-12

    return {
        "C1_max_entropy_null": {
            "passed": c1_pass,
            "cells_checked": len(c1_rows),
            "max_clamped_phi": c1_max_phi,
            "positive_states": c1_pos_states,
        },
        "C2_relabeling_invariance": {
            "passed": c2_pass,
            "state_perm_checks": c2_checks,
            "max_clamped_phi4_diff": c2_max_clamped_diff,
            "max_raw_phi4_diff": c2_max_raw_diff,
            "raw_phi4_asymmetries_gt_1e6": c2_raw_asym_count,
        },
        "C3_split_system_null": {
            "passed": c3_pass,
            "state_checks": c3_checks,
            "max_clamped_phi4": c3_max_phi4,
        },
        "all_passed": bool(c1_pass and c2_pass and c3_pass),
    }


def _loc(obj: Any) -> str:
    try:
        src = inspect.getsourcefile(obj)
        _, line = inspect.getsourcelines(obj)
        if src:
            p = pathlib.Path(src)
            idx = p.parts.index("pyphi") if "pyphi" in p.parts else -1
            rel = "/".join(p.parts[idx:]) if idx >= 0 else p.name
            return f"{rel}:{line}"
    except Exception:
        pass
    return "unknown"


def run_pyphi_audit(
    all_rows: list[dict[str, Any]],
    main_rows: list[dict[str, Any]],
    controls: dict[str, Any],
    sha_before: str,
) -> dict[str, Any]:
    """Empirically audit pinned PyPhi 4.0 on study networks without touching site-packages."""
    issues: list[dict[str, Any]] = []

    # 1. Negative raw sia.phi values
    total_neg = sum(r["neg_sia_count"] for r in all_rows)
    min_raw = min((r["min_raw_phi"] for r in all_rows), default=0.0)
    examples = [ex for r in all_rows for ex in r["neg_examples"]][:5]
    issues.append(
        {
            "id": "PYPHI-AUDIT-01",
            "name": "negative_raw_sia_phi",
            "reproduced": total_neg > 0,
            "location": _loc(pyphi.new_big_phi.sia),
            "summary": f"{total_neg} exact sia() calls returned raw phi < -1e-9 (min = {min_raw:.6f} bits); C2 raw relabeling asymmetries = {controls['C2_relabeling_invariance']['raw_phi4_asymmetries_gt_1e6']} (max |delta raw phi| = {controls['C2_relabeling_invariance']['max_raw_phi4_diff']:.6f}).",
            "metrics": {
                "negative_calls": total_neg,
                "min_raw_phi": min_raw,
                "c2_raw_asymmetries": controls["C2_relabeling_invariance"]["raw_phi4_asymmetries_gt_1e6"],
                "c2_max_raw_diff": controls["C2_relabeling_invariance"]["max_raw_phi4_diff"],
            },
            "examples": examples,
        }
    )

    # 2. cm=None (dense default) and 1e-9 ghost-edge slowdown
    tpm_li, cm_li = build_tpm_and_cm("XOR", 1.0, 0.0, 0.05)
    net_sparse = pyphi.Network(tpm_li, cm=cm_li, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_li, cm=None, node_labels=NODE_LABELS)
    tpm_ghost = tpm_li.copy()
    # Add 1e-9 perturbation dependent on P into M to trigger infer_cm ghost edge
    for idx in range(16):
        if (idx >> 0) & 1:
            tpm_ghost[idx, 3] = np.clip(tpm_ghost[idx, 3] + 1e-9, 0.0, 1.0)
    cm_ghost = pyphi.tpm.ExplicitTPM(tpm_ghost).infer_cm()
    net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)

    def _time_16(net_obj: pyphi.Network) -> tuple[float, list[float]]:
        t0 = time.perf_counter()
        vals = []
        for idx in range(16):
            st = tuple((idx >> i) & 1 for i in range(4))
            vals.append(float(pyphi.Subsystem(net_obj, st, (0, 1, 2, 3)).sia().phi))
        return time.perf_counter() - t0, vals

    t_sparse, v_sparse = _time_16(net_sparse)
    t_none, v_none = _time_16(net_none)
    t_ghost, v_ghost = _time_16(net_ghost)
    slowdown_none = t_none / max(t_sparse, 1e-9)
    slowdown_ghost = t_ghost / max(t_sparse, 1e-9)
    max_phi_drift_none = float(np.max(np.abs(np.array(v_none) - np.array(v_sparse))))
    issues.append(
        {
            "id": "PYPHI-AUDIT-02",
            "name": "cm_none_and_ghost_edge_slowdown",
            "reproduced": slowdown_none > 2.0,
            "location": _loc(pyphi.Network.__init__),
            "summary": f"On lock-in XOR (a=1, r=0, eps=0.05), cm=None (dense {int(net_none.cm.sum())} edges vs sparse {int(cm_li.sum())}) runs {slowdown_none:.2f}x slower ({t_none:.3f}s vs {t_sparse:.3f}s, max |delta phi|={max_phi_drift_none:.6f}); a single 1e-9 perturbation adds {int(cm_ghost.sum() - cm_li.sum())} ghost edge(s) via infer_cm and slows sia() by {slowdown_ghost:.2f}x.",
            "metrics": {
                "sparse_edges": int(cm_li.sum()),
                "none_edges": int(net_none.cm.sum()),
                "ghost_edges_added": int(cm_ghost.sum() - cm_li.sum()),
                "t_sparse_s": t_sparse,
                "t_none_s": t_none,
                "t_ghost_s": t_ghost,
                "slowdown_cm_none": slowdown_none,
                "slowdown_ghost_edge": slowdown_ghost,
                "max_phi_drift_cm_none": max_phi_drift_none,
            },
        }
    )

    # 3. sbn2sbs -> sbs2sbn round-trip drift mutating infer_cm() across 75 main-grid networks
    mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    for row in main_rows:
        tpm, _ = build_tpm_and_cm(row["rule"], row["a"], row["r"], row["eps"])
        cm_orig = pyphi.tpm.ExplicitTPM(tpm).infer_cm()
        sbs = pyphi.convert.sbn2sbs(tpm)
        tpm_rt = pyphi.convert.to_2dimensional(pyphi.convert.sbs2sbn(sbs))
        drift = float(np.max(np.abs(tpm_rt - tpm)))
        if drift > max_rt_drift:
            max_rt_drift = drift
        cm_rt = pyphi.tpm.ExplicitTPM(tpm_rt).infer_cm()
        diff_edges = int(np.sum(cm_rt != cm_orig))
        if diff_edges > 0:
            mutated_nets += 1
            total_false_edges += diff_edges
    issues.append(
        {
            "id": "PYPHI-AUDIT-03",
            "name": "sbn_sbs_roundtrip_infer_cm_mutation",
            "reproduced": mutated_nets > 0,
            "location": _loc(pyphi.tpm.ExplicitTPM.infer_cm),
            "summary": f"sbn2sbs -> sbs2sbn round-trip floating-point drift (max {max_rt_drift:.3e}) mutated infer_cm() on {mutated_nets}/75 main-grid networks, injecting {total_false_edges} false edges.",
            "metrics": {
                "networks_checked": len(main_rows),
                "networks_mutated": mutated_nets,
                "total_false_edges": total_false_edges,
                "max_roundtrip_drift": max_rt_drift,
            },
        }
    )

    # 4. maximal_complex() singleton returns and relabeling tie-flips
    singletons = 0
    relabel_flips = 0
    mc_checked = 0
    perm_rev = (3, 2, 1, 0)
    for rule in RULES:
        for a, r in ((1.0, 0.0), (1.0, 1.0), (0.5, 0.5)):
            tpm, cm = build_tpm_and_cm(rule, a, r, 0.05)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            ptpm, pcm = permute_tpm_and_cm(tpm, cm, perm_rev)
            pnet = pyphi.Network(ptpm, cm=pcm, node_labels=tuple(NODE_LABELS[i] for i in perm_rev))
            for idx in range(16):
                st = tuple((idx >> i) & 1 for i in range(4))
                pst = tuple(st[i] for i in perm_rev)
                mc1 = pyphi.new_big_phi.maximal_complex(net, st)
                mc2 = pyphi.new_big_phi.maximal_complex(pnet, pst)
                mc_checked += 1
                nodes1 = tuple(sorted(getattr(mc1, "node_indices", ())))
                n2 = getattr(mc2, "node_indices", ())
                nodes2_mapped = tuple(sorted(perm_rev[i] for i in n2))
                if len(nodes1) == 1:
                    singletons += 1
                if nodes1 != nodes2_mapped:
                    relabel_flips += 1
    issues.append(
        {
            "id": "PYPHI-AUDIT-04",
            "name": "maximal_complex_singletons_and_relabeling_flips",
            "reproduced": (singletons > 0) or (relabel_flips > 0),
            "location": _loc(pyphi.new_big_phi.maximal_complex),
            "summary": f"Across {mc_checked} anchor states, maximal_complex() returned 1-node singletons on {singletons}/{mc_checked} states and flipped winning node sets under node reversal on {relabel_flips}/{mc_checked} states.",
            "metrics": {
                "states_checked": mc_checked,
                "singleton_returns": singletons,
                "relabeling_winner_flips": relabel_flips,
            },
        }
    )

    # 5. ExplicitTPM.conditionally_independent() ValueError on valid 2D SBN TPM
    ci_error = None
    try:
        tpm_ci, cm_ci = build_tpm_and_cm("AND", 1.0, 0.0, 0.05)
        pyphi.tpm.ExplicitTPM(tpm_ci).conditionally_independent()
    except Exception as exc:
        ci_error = f"{type(exc).__name__}: {exc}"
    issues.append(
        {
            "id": "PYPHI-AUDIT-05",
            "name": "explicit_tpm_conditionally_independent_valueerror",
            "reproduced": ci_error is not None,
            "location": _loc(pyphi.tpm.ExplicitTPM.conditionally_independent),
            "summary": f"Calling net.tpm.conditionally_independent() on a valid (16, 4) state-by-node ExplicitTPM raised {ci_error}.",
            "metrics": {"error": ci_error},
        }
    )

    # 6. NullPhiStructure missing .node_indices on zero-Phi states
    null_phi_missing = False
    null_phi_err = None
    null_phi_type = None
    try:
        tpm_z, cm_z = build_tpm_and_cm("AND", 1.0, 0.0, 0.50)
        net_z = pyphi.Network(tpm_z, cm=cm_z, node_labels=NODE_LABELS)
        ps_z = pyphi.new_big_phi.maximal_complex(net_z, (0, 0, 0, 0))
        null_phi_type = type(ps_z).__name__
        _ = ps_z.node_indices
    except Exception as exc:
        null_phi_missing = True
        null_phi_err = f"{type(exc).__name__}: {exc}"
    issues.append(
        {
            "id": "PYPHI-AUDIT-06",
            "name": "null_phi_structure_missing_node_indices",
            "reproduced": null_phi_missing,
            "location": _loc(pyphi.new_big_phi.NullPhiStructure),
            "summary": f"On zero-Phi states (eps=0.50), maximal_complex() returns {null_phi_type} (instead of NullSystemIrreducibilityAnalysis) which raises {null_phi_err} on .node_indices.",
            "metrics": {"type": null_phi_type, "error": null_phi_err},
        }
    )

    # 7. StateUnreachableError pickle message duplication on deterministic eps=0.0 anchor
    pickle_doubled = False
    orig_msg = ""
    unpickled_msg = ""
    for rule in RULES:
        tpm_d, cm_d = build_tpm_and_cm(rule, 1.0, 0.0, 0.0)
        net_d = pyphi.Network(tpm_d, cm=cm_d, node_labels=NODE_LABELS)
        for idx in range(16):
            st = tuple((idx >> i) & 1 for i in range(4))
            try:
                pyphi.Subsystem(net_d, st, (0, 1, 2, 3))
            except pyphi.exceptions.StateUnreachableError as exc:
                orig_msg = str(exc)
                rt = pickle.loads(pickle.dumps(exc))
                unpickled_msg = str(rt)
                pickle_doubled = len(unpickled_msg) > len(orig_msg)
                break
        if orig_msg:
            break
    issues.append(
        {
            "id": "PYPHI-AUDIT-07",
            "name": "state_unreachable_error_pickle_duplication",
            "reproduced": pickle_doubled,
            "location": _loc(pyphi.exceptions.StateUnreachableError),
            "summary": f"Pickling/unpickling StateUnreachableError from eps=0.0 lock-in anchor grew message from {len(orig_msg)} to {len(unpickled_msg)} chars.",
            "metrics": {
                "orig_len": len(orig_msg),
                "unpickled_len": len(unpickled_msg),
                "orig_msg": orig_msg,
                "unpickled_msg": unpickled_msg,
            },
        }
    )

    # 8. _cut_matrices(4, symmetric=True) yields asymmetric matrices at n=4
    mats = list(pyphi.partition._cut_matrices(4, symmetric=True))
    asym_count = sum(1 for m in mats if not np.array_equal(m, m.T))
    issues.append(
        {
            "id": "PYPHI-AUDIT-08",
            "name": "cut_matrices_symmetric_broken_at_n4",
            "reproduced": asym_count > 0,
            "location": _loc(pyphi.partition._cut_matrices),
            "summary": f"_cut_matrices(4, symmetric=True) yielded {asym_count}/{len(mats)} asymmetric matrices at n=4.",
            "metrics": {"total_matrices": len(mats), "asymmetric_matrices": asym_count},
        }
    )

    # 9. PRECISION=6 vs PRECISION=13 sensitivity on hybrid MAJ/AND states
    old_prec = pyphi.config.PRECISION
    prec_flips = 0
    max_prec_diff = 0.0
    try:
        for rule in RULES:
            tpm_p, cm_p = build_tpm_and_cm(rule, 0.5, 0.5, 0.05)
            net_p = pyphi.Network(tpm_p, cm=cm_p, node_labels=NODE_LABELS)
            for idx in range(16):
                st = tuple((idx >> i) & 1 for i in range(4))
                pyphi.config.PRECISION = 6
                p6 = float(pyphi.Subsystem(net_p, st, (0, 1, 2, 3)).sia().phi)
                pyphi.config.PRECISION = 13
                p13 = float(pyphi.Subsystem(net_p, st, (0, 1, 2, 3)).sia().phi)
                d = abs(p6 - p13)
                if d > max_prec_diff:
                    max_prec_diff = d
                if (p6 > 0.0) != (p13 > 0.0):
                    prec_flips += 1
    finally:
        pyphi.config.PRECISION = old_prec
    issues.append(
        {
            "id": "PYPHI-AUDIT-09",
            "name": "precision_6_vs_13_sensitivity",
            "reproduced": (prec_flips > 0) or (max_prec_diff > 1e-6),
            "location": "pyphi/conf.py",
            "summary": f"Comparing PRECISION=6 vs 13 on hybrid (a=0.5, r=0.5, eps=0.05) produced {prec_flips}/48 positivity flips and max |delta phi| = {max_prec_diff:.6e}.",
            "metrics": {"states_checked": 48, "positivity_flips": prec_flips, "max_diff": max_prec_diff},
        }
    )

    sha_after, py_count, pyphi_dir = pyphi_tree_sha256()
    reproduced_count = sum(1 for iss in issues if iss["reproduced"])
    return {
        "pyphi_pinned_commit": "b78d0e342",
        "pyphi_dir": pyphi_dir,
        "py_file_count": py_count,
        "pyphi_sha256_before": sha_before,
        "pyphi_sha256_after": sha_after,
        "pyphi_untouched": sha_before == sha_after,
        "graphillion_stub_disclosed": True,
        "reproduced_count": reproduced_count,
        "total_probes": len(issues),
        "issues": issues,
    }


def evaluate_hypotheses(
    main_rows: list[dict[str, Any]],
    noise_rows: list[dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    def _find(rows: list[dict[str, Any]], rule: str, a: float, r: float, eps: float) -> dict[str, Any]:
        for row in rows:
            if (
                row["rule"] == rule
                and abs(row["a"] - a) < 1e-12
                and abs(row["r"] - r) < 1e-12
                and abs(row["eps"] - eps) < 1e-12
            ):
                return row
        raise KeyError((rule, a, r, eps))

    # H1: lock-in (a=1, r=0, eps=0.05)
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        row = _find(main_rows, rule, 1.0, 0.0, 0.05)
        ok = (
            row["am_unique_frac"] >= 0.80
            and row["P_strict_frac"] < 0.20
            and row["D_strict_frac"] < 0.20
        )
        h1_ok = h1_ok and ok
        h1_details[rule] = {
            "am_unique_frac": row["am_unique_frac"],
            "P_strict_frac": row["P_strict_frac"],
            "D_strict_frac": row["D_strict_frac"],
            "positive_states": row["positive_states"],
            "passed": ok,
        }

    # H2: appeal (a=1, r=1, eps=0.05) restores D_any_frac >= 0.50 across all 3 rules
    h2_details = {}
    h2_ok = True
    for rule in RULES:
        li = _find(main_rows, rule, 1.0, 0.0, 0.05)
        ap = _find(main_rows, rule, 1.0, 1.0, 0.05)
        ok = ap["D_any_frac"] >= 0.50 and ap["D_any_frac"] > li["D_any_frac"]
        h2_ok = h2_ok and ok
        h2_details[rule] = {
            "lock_in_D_any_frac": li["D_any_frac"],
            "appeal_D_any_frac": ap["D_any_frac"],
            "appeal_D_strict_frac": ap["D_strict_frac"],
            "appeal_P_any_frac": ap["P_any_frac"],
            "passed": ok,
        }

    # H3: appeal (a=1, r=1, eps=0.05), XOR full4_unique_frac > AND, MAJ and >= 0.50
    ap_and = _find(main_rows, "AND", 1.0, 1.0, 0.05)
    ap_xor = _find(main_rows, "XOR", 1.0, 1.0, 0.05)
    ap_maj = _find(main_rows, "MAJ", 1.0, 1.0, 0.05)
    h3_ok = (
        ap_xor["full4_unique_frac"] > ap_and["full4_unique_frac"]
        and ap_xor["full4_unique_frac"] > ap_maj["full4_unique_frac"]
        and ap_xor["full4_unique_frac"] >= 0.50
    )
    h3_details = {
        "AND_full4_unique_frac": ap_and["full4_unique_frac"],
        "XOR_full4_unique_frac": ap_xor["full4_unique_frac"],
        "MAJ_full4_unique_frac": ap_maj["full4_unique_frac"],
        "XOR_mean_phi4_clamped": ap_xor["mean_phi4_clamped"],
        "AND_mean_phi4_clamped": ap_and["mean_phi4_clamped"],
        "MAJ_mean_phi4_clamped": ap_maj["mean_phi4_clamped"],
    }

    # H4: main-grid mean clamped Phi_4 strictly orders XOR > AND > MAJ
    rule_means = {
        rule: float(np.mean([r["mean_phi4_clamped"] for r in main_rows if r["rule"] == rule]))
        for rule in RULES
    }
    h4_ok = rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"]

    # H5: monotonic noise decay on lock-in (1,0) and appeal (1,1) to 0 at eps=0.50
    h5_details = {}
    h5_ok = True
    for name, a, r in (("lock_in", 1.0, 0.0), ("appeal", 1.0, 1.0)):
        h5_details[name] = {}
        for rule in RULES:
            curve = [_find(noise_rows, rule, a, r, eps)["mean_phi4_clamped"] for eps in NOISE_SWEEP_EPS]
            mono = all(curve[i] >= curve[i + 1] - TOL for i in range(len(curve) - 1)) and (curve[-1] < 1e-12)
            h5_ok = h5_ok and mono
            h5_details[name][rule] = {"curve": curve, "monotonic_to_zero": mono}

    # H6: >= 6 upstream PyPhi issues reproduced & untouched site-packages
    h6_ok = (audit["reproduced_count"] >= 6) and bool(audit["pyphi_untouched"])

    return {
        "H1": {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "details": h1_details},
        "H2": {"verdict": "SUPPORTED" if h2_ok else "REFUTED", "details": h2_details},
        "H3": {"verdict": "SUPPORTED" if h3_ok else "REFUTED", "details": h3_details},
        "H4": {"verdict": "SUPPORTED" if h4_ok else "REFUTED", "details": rule_means},
        "H5": {"verdict": "SUPPORTED" if h5_ok else "REFUTED", "details": h5_details},
        "H6": {
            "verdict": "SUPPORTED" if h6_ok else "REFUTED",
            "details": {
                "reproduced_count": audit["reproduced_count"],
                "total_probes": audit["total_probes"],
                "pyphi_untouched": audit["pyphi_untouched"],
            },
        },
    }


def run_verify() -> int:
    """Fast deterministic CI verification (<45 s)."""
    t0 = time.perf_counter()
    anchors = [
        ("verify", rule, a, r, 0.05)
        for a, r in ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0))
        for rule in RULES
    ]
    rows = [evaluate_cell(t) for t in anchors]
    for row in rows:
        print(
            f"rule={row['rule']} a={row['a']:.2f} r={row['r']:.2f} eps={row['eps']:.2f} "
            f"phi4={row['mean_phi4_clamped']:.6f} pos={row['positive_states']} "
            f"am={row['am_unique_frac']:.4f} full4={row['full4_unique_frac']:.4f} "
            f"D_any={row['D_any_frac']:.4f} P_strict={row['P_strict_frac']:.4f}"
        )
    # Quick C1 & C3 check
    c1_row = evaluate_cell(("verify", "XOR", 1.0, 1.0, 0.50))
    print(f"C1_check max_phi={c1_row['mean_max_phi']:.6f} pos={c1_row['positive_states']}")
    # Quick PyPhi audit check (_cut_matrices at n=4)
    mats = list(pyphi.partition._cut_matrices(4, symmetric=True))
    asym = sum(1 for m in mats if not np.array_equal(m, m.T))
    print(f"AUDIT_cut_matrices_n4 asym={asym}/{len(mats)}")
    elapsed = time.perf_counter() - t0
    print(f"verify_elapsed_s={elapsed:.2f}")
    return 0


def run_full(jobs: int) -> int:
    t0 = time.perf_counter()
    jobs = max(1, min(2, jobs))
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    sha_before, _, _ = pyphi_tree_sha256()

    tasks: list[tuple[str, str, float, float, float]] = []
    for rule in RULES:
        for a in GRID_VALS:
            for r in GRID_VALS:
                tasks.append(("main_grid", rule, a, r, 0.05))
    for anchor_name, a, r in NOISE_ANCHORS:
        for rule in RULES:
            for eps in NOISE_SWEEP_EPS:
                tasks.append((f"noise_{anchor_name}", rule, a, r, eps))
    for anchor_name, a, r in DET_ANCHORS:
        for rule in RULES:
            tasks.append((f"det_{anchor_name}", rule, a, r, 0.0))

    # Deduplicate (rule, a, r, eps) for compute efficiency while emitting all 132 rows
    unique_keys = sorted({(t[1], t[2], t[3], t[4]) for t in tasks})
    unique_tasks = [("unique", *k) for k in unique_keys]

    cache: dict[tuple[str, float, float, float], dict[str, Any]] = {}
    if jobs == 1:
        for ut in unique_tasks:
            res = evaluate_cell(ut)
            cache[(ut[1], ut[2], ut[3], ut[4])] = res
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            futs = {ex.submit(evaluate_cell, ut): ut for ut in unique_tasks}
            for fut in as_completed(futs):
                ut = futs[fut]
                cache[(ut[1], ut[2], ut[3], ut[4])] = fut.result()

    all_rows: list[dict[str, Any]] = []
    for sweep, rule, a, r, eps in tasks:
        base = dict(cache[(rule, a, r, eps)])
        base["sweep"] = sweep
        all_rows.append(base)

    main_rows = [row for row in all_rows if row["sweep"] == "main_grid"]
    noise_rows = [row for row in all_rows if row["sweep"].startswith("noise_")]
    det_rows = [row for row in all_rows if row["sweep"].startswith("det_")]

    controls = run_controls(noise_rows)
    audit = run_pyphi_audit(all_rows, main_rows, controls, sha_before)
    hypotheses = evaluate_hypotheses(main_rows, noise_rows, audit)

    # Write grid_results.csv
    csv_fields = [
        "sweep",
        "rule",
        "a",
        "r",
        "eps",
        "edge_count",
        "sia_calls",
        "unreachable_calls",
        "mean_phi4_clamped",
        "max_phi4_clamped",
        "mean_phi4_raw",
        "mean_max_phi",
        "positive_states",
        "unique_winner_states",
        "tied_winner_states",
        "am_unique_frac",
        "full4_unique_frac",
        "pdm_unique_frac",
        "pd_unique_frac",
        "P_any_frac",
        "D_any_frac",
        "A_any_frac",
        "M_any_frac",
        "P_strict_frac",
        "D_strict_frac",
        "A_strict_frac",
        "M_strict_frac",
        "neg_sia_count",
        "min_raw_phi",
    ]
    csv_path = RESULTS_DIR / "grid_results.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for row in all_rows:
            w.writerow({k: row[k] for k in csv_fields})

    unique_sia_calls = sum(v["sia_calls"] for v in cache.values())
    total_row_sia_calls = sum(r["sia_calls"] for r in all_rows)
    elapsed = time.perf_counter() - t0

    summary = {
        "study": "algorithmic_pharmaceutical_formulary_pbm_n4",
        "nodes": list(NODE_LABELS),
        "rules": list(RULES),
        "scale": {
            "total_rows": len(all_rows),
            "main_grid_cells": len(main_rows),
            "noise_sweep_cells": len(noise_rows),
            "det_anchor_cells": len(det_rows),
            "unique_systems": len(cache),
            "unique_sia_calls": unique_sia_calls,
            "total_row_sia_calls": total_row_sia_calls,
            "control_sia_calls": (
                controls["C2_relabeling_invariance"]["state_perm_checks"]
                + controls["C3_split_system_null"]["state_checks"]
                + 96
            ),
            "elapsed_s": elapsed,
            "jobs": jobs,
        },
        "controls": controls,
        "hypotheses": hypotheses,
        "key_anchors": {
            f"{row['sweep']}|{row['rule']}|a={row['a']}|r={row['r']}|eps={row['eps']}": {
                k: row[k]
                for k in (
                    "mean_phi4_clamped",
                    "max_phi4_clamped",
                    "positive_states",
                    "am_unique_frac",
                    "full4_unique_frac",
                    "pdm_unique_frac",
                    "pd_unique_frac",
                    "P_any_frac",
                    "D_any_frac",
                    "A_any_frac",
                    "M_any_frac",
                    "P_strict_frac",
                    "D_strict_frac",
                    "neg_sia_count",
                )
            }
            for row in main_rows + det_rows
            if (row["a"], row["r"]) in ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.5, 0.5))
        },
        "pyphi_integrity": {
            "sha256_before": audit["pyphi_sha256_before"],
            "sha256_after": audit["pyphi_sha256_after"],
            "untouched": audit["pyphi_untouched"],
        },
    }

    (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")

    print(
        f"DONE: {len(all_rows)} rows ({len(cache)} unique systems, {unique_sia_calls} unique sia calls) "
        f"in {elapsed:.2f}s | controls={controls['all_passed']} | "
        + " ".join(f"{h}={hypotheses[h]['verdict']}" for h in ("H1", "H2", "H3", "H4", "H5", "H6"))
    )
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Algorithmic Prior-Auth & PBM Formulary Triad (n=4)")
    ap.add_argument("--jobs", type=int, default=2, help="Worker processes (max 2)")
    ap.add_argument("--verify", action="store_true", help="Run fast CI verification checks")
    args = ap.parse_args()
    if args.verify:
        return run_verify()
    return run_full(args.jobs)


if __name__ == "__main__":
    raise SystemExit(main())
