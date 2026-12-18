#!/usr/bin/env python3
"""Automated Cyber SOC & Autonomous Containment Triad (n = 4).

Exact IIT 4.0 study of a 4-node cyber incident-response coordination system:
  O (0): Endpoint / Service Owner
  H (1): Tier-2 Security Analyst
  A (2): Autonomous SOAR / EDR Engine
  C (3): CISO / Incident Commander

Parameters:
  a in {0.0, 0.25, 0.50, 0.75, 1.0}: automated containment delegation
  v in {0.0, 0.25, 0.50, 0.75, 1.0}: human-in-the-loop veto
  rule in {AND, XOR, MAJ}: aggregation rule
  eps: symmetric bit-flip noise (main grid eps = 0.05; noise sweep {0.01, 0.05, 0.15, 0.30, 0.50};
       deterministic anchors eps = 0.0)

Usage:
  python -m org_frontier.studies.algorithmic_cyber_soc_incident_response_n4.study --jobs 2
  python -m org_frontier.studies.algorithmic_cyber_soc_incident_response_n4.study --quick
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
import time
from concurrent.futures import ProcessPoolExecutor
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import convert, exceptions, new_big_phi, tpm as pyphi_tpm, utils

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("O", "H", "A", "C")
RULES = ("AND", "XOR", "MAJ")
GRID_VALS = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_SWEEP_EPS = (0.01, 0.05, 0.15, 0.30, 0.50)
ANCHORS = (
    ("human_soc", 0.0, 0.0),
    ("auto_no_veto", 1.0, 0.0),
    ("hybrid_mid", 0.50, 0.50),
    ("auto_full_veto", 1.0, 1.0),
)
MULTI_NODE_SUBSYSTEMS = tuple(
    sub
    for r in (2, 3, 4)
    for sub in itertools.combinations(range(4), r)
)
ALL_STATES = tuple(
    ((s >> 0) & 1, (s >> 1) & 1, (s >> 2) & 1, (s >> 3) & 1)
    for s in range(16)
)
TIE_TOL = 1e-6


def pyphi_tree_sha256() -> tuple[str, int]:
    root = pathlib.Path(pyphi.__file__).parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(root)).encode())
        h.update(f.read_bytes())
    return h.hexdigest(), len(files)


def combine2(rule: str, x: int, y: int, self_bit: int) -> float:
    if rule == "AND":
        return float(x & y)
    if rule == "XOR":
        return float(x ^ y)
    if rule == "MAJ":
        return float((x + y + self_bit) >= 2)
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(rule: str, a: float, v: float, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 16x4 state-by-node TPM (little-endian) and exact analytical 4x4 CM."""
    mat = np.zeros((16, 4), dtype=np.float64)
    for idx, (o, h, eng, c) in enumerate(ALL_STATES):
        p_o = (1.0 - a) * combine2(rule, h, c, o) + a * combine2(rule, eng, c, o)
        p_h = (1.0 - a) * combine2(rule, o, c, h) + a * combine2(rule, o, eng, h)
        p_a = (1.0 - v) * float(c) + v * combine2(rule, c, h, eng)
        p_c = (1.0 - a) * combine2(rule, o, h, c) + a * (
            (1.0 - v) * float(eng) + v * combine2(rule, eng, h, c)
        )
        p_det = np.array([p_o, p_h, p_a, p_c], dtype=np.float64)
        mat[idx] = (1.0 - eps) * p_det + eps * (1.0 - p_det)

    # Exact support CM from exact single-bit sensitivity of the constructed TPM
    cm = np.zeros((4, 4), dtype=int)
    for src in range(4):
        bit = 1 << src
        for s in range(16):
            if s & bit:
                continue
            diff = np.abs(mat[s | bit] - mat[s])
            for dst in range(4):
                if diff[dst] > 1e-12:
                    cm[src, dst] = 1
    return mat, cm


def subsystem_label(nodes: tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in nodes)


def evaluate_cell(task: tuple[str, str, float, float, float]) -> dict[str, Any]:
    """Run exact IIT 4.0 sia() across all 16 states x 11 multi-node subsystems for one cell."""
    sweep_tag, rule, a, v, eps = task
    mat, cm = build_tpm_and_cm(rule, a, v, eps)
    net = pyphi.Network(mat, cm=cm, node_labels=NODE_LABELS)

    phi4_raw: list[float] = []
    phi4_clamped: list[float] = []
    max_phi_clamped: list[float] = []
    neg_count = 0
    neg_min = 0.0
    neg_example: dict[str, Any] | None = None
    pos_states = 0
    unique_4_wins = 0
    unique_ac_wins = 0
    unique_ohc_wins = 0
    unique_hac_wins = 0
    tie_states = 0
    any_inc = {lbl: 0 for lbl in NODE_LABELS}
    strict_inc = {lbl: 0 for lbl in NODE_LABELS}
    winner_hist: dict[str, int] = {}

    for state in ALL_STATES:
        state_phis: dict[tuple[int, ...], float] = {}
        for sub_nodes in MULTI_NODE_SUBSYSTEMS:
            try:
                sub = pyphi.Subsystem(net, state, sub_nodes)
                s = new_big_phi.sia(sub)
                raw = float(s.phi)
            except exceptions.StateUnreachableError:
                raw = 0.0
            if raw < -1e-12:
                neg_count += 1
                if raw < neg_min:
                    neg_min = raw
                    neg_example = {
                        "sweep": sweep_tag,
                        "rule": rule,
                        "a": a,
                        "v": v,
                        "eps": eps,
                        "state": list(state),
                        "subsystem": subsystem_label(sub_nodes),
                        "raw_phi": raw,
                    }
            state_phis[sub_nodes] = raw

        raw4 = state_phis[(0, 1, 2, 3)]
        c4 = max(0.0, raw4)
        phi4_raw.append(raw4)
        phi4_clamped.append(c4)

        best_val = max(max(0.0, val) for val in state_phis.values())
        max_phi_clamped.append(best_val)
        if best_val > TIE_TOL:
            pos_states += 1
            winners = [
                sub_nodes
                for sub_nodes, val in state_phis.items()
                if max(0.0, val) >= best_val - TIE_TOL
            ]
            w_key = "|".join(sorted(subsystem_label(w) for w in winners))
            winner_hist[w_key] = winner_hist.get(w_key, 0) + 1
            if len(winners) > 1:
                tie_states += 1
            else:
                w0 = winners[0]
                if w0 == (0, 1, 2, 3):
                    unique_4_wins += 1
                elif w0 == (2, 3):
                    unique_ac_wins += 1
                elif w0 == (0, 1, 3):
                    unique_ohc_wins += 1
                elif w0 == (1, 2, 3):
                    unique_hac_wins += 1

            for i, lbl in enumerate(NODE_LABELS):
                if any(i in w for w in winners):
                    any_inc[lbl] += 1
                if all(i in w for w in winners):
                    strict_inc[lbl] += 1

    denom = pos_states if pos_states > 0 else 1
    row = {
        "sweep": sweep_tag,
        "rule": rule,
        "a": a,
        "v": v,
        "eps": eps,
        "cm_edges": int(cm.sum()),
        "sia_calls": 16 * len(MULTI_NODE_SUBSYSTEMS),
        "pos_states": pos_states,
        "tie_states": tie_states,
        "mean_phi4_clamped": float(np.mean(phi4_clamped)),
        "max_phi4_clamped": float(np.max(phi4_clamped)),
        "mean_phi4_raw": float(np.mean(phi4_raw)),
        "mean_max_phi": float(np.mean(max_phi_clamped)),
        "unique_4_rate": (unique_4_wins / denom) if pos_states > 0 else 0.0,
        "unique_ac_rate": (unique_ac_wins / denom) if pos_states > 0 else 0.0,
        "unique_ohc_rate": (unique_ohc_wins / denom) if pos_states > 0 else 0.0,
        "unique_hac_rate": (unique_hac_wins / denom) if pos_states > 0 else 0.0,
        "inc_O_any": (any_inc["O"] / denom) if pos_states > 0 else 0.0,
        "inc_H_any": (any_inc["H"] / denom) if pos_states > 0 else 0.0,
        "inc_A_any": (any_inc["A"] / denom) if pos_states > 0 else 0.0,
        "inc_C_any": (any_inc["C"] / denom) if pos_states > 0 else 0.0,
        "inc_O_strict": (strict_inc["O"] / denom) if pos_states > 0 else 0.0,
        "inc_H_strict": (strict_inc["H"] / denom) if pos_states > 0 else 0.0,
        "inc_A_strict": (strict_inc["A"] / denom) if pos_states > 0 else 0.0,
        "inc_C_strict": (strict_inc["C"] / denom) if pos_states > 0 else 0.0,
        "neg_sia_count": neg_count,
        "neg_sia_min": neg_min,
        "neg_example": neg_example,
        "winner_hist": winner_hist,
    }
    return row


def permute_tpm_and_cm(
    mat: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new node j corresponds to old node perm[j]."""
    new_mat = np.zeros_like(mat)
    for new_idx in range(16):
        new_bits = [(new_idx >> j) & 1 for j in range(4)]
        old_bits = [0] * 4
        for j, old_i in enumerate(perm):
            old_bits[old_i] = new_bits[j]
        old_idx = sum(old_bits[i] << i for i in range(4))
        for j, old_i in enumerate(perm):
            new_mat[new_idx, j] = mat[old_idx, old_i]
    new_cm = cm[np.ix_(perm, perm)]
    return new_mat, new_cm


def run_controls(rows_by_key: dict[tuple[str, float, float, float], dict[str, Any]]) -> dict[str, Any]:
    # C1: TPM & analytical CM validity + eps=0.50 null
    c1_tpm_ok = True
    c1_cm_ok = True
    c1_null_max_phi = 0.0
    for rule in RULES:
        for _, a, v in ANCHORS:
            mat, cm = build_tpm_and_cm(rule, a, v, 0.50)
            if mat.shape != (16, 4) or not np.all(np.isfinite(mat)) or np.min(mat) < 0.0 or np.max(mat) > 1.0:
                c1_tpm_ok = False
            if int(cm.sum()) != 0:
                c1_cm_ok = False
            key = (rule, a, v, 0.50)
            if key in rows_by_key:
                c1_null_max_phi = max(c1_null_max_phi, rows_by_key[key]["mean_max_phi"])
    c1_pass = bool(c1_tpm_ok and c1_cm_ok and c1_null_max_phi == 0.0)

    # C2: Node-permutation invariance on (a=1, v=1) and (a=0.5, v=0.5) at eps=0.05
    perm = (3, 2, 1, 0)
    c2_max_clamped_diff = 0.0
    c2_raw_neg_asymmetries = 0
    c2_max_raw_diff = 0.0
    for rule in RULES:
        for a, v in ((0.50, 0.50), (1.0, 1.0)):
            mat, cm = build_tpm_and_cm(rule, a, v, 0.05)
            p_mat, p_cm = permute_tpm_and_cm(mat, cm, perm)
            net1 = pyphi.Network(mat, cm=cm, node_labels=NODE_LABELS)
            net2 = pyphi.Network(p_mat, cm=p_cm, node_labels=tuple(NODE_LABELS[i] for i in perm))
            for st in ALL_STATES:
                p_st = tuple(st[i] for i in perm)
                phi1 = float(new_big_phi.sia(pyphi.Subsystem(net1, st, (0, 1, 2, 3))).phi)
                phi2 = float(new_big_phi.sia(pyphi.Subsystem(net2, p_st, (0, 1, 2, 3))).phi)
                cdiff = abs(max(0.0, phi1) - max(0.0, phi2))
                rdiff = abs(phi1 - phi2)
                c2_max_clamped_diff = max(c2_max_clamped_diff, cdiff)
                c2_max_raw_diff = max(c2_max_raw_diff, rdiff)
                if rdiff > 1e-6 and (phi1 < 0 or phi2 < 0):
                    c2_raw_neg_asymmetries += 1
    c2_pass = bool(c2_max_clamped_diff < 1e-6)

    # C3: Boundary structural checks at eps=0.0
    c3_auto_cm_ok = True
    c3_auto_phi4_zero = True
    c3_auto_ac_pos = True
    c3_human_cm_ok = True
    c3_human_phi4_zero = True
    for rule in RULES:
        mat_a, cm_a = build_tpm_and_cm(rule, 1.0, 0.0, 0.0)
        if cm_a[0, 2] != 0 or cm_a[0, 3] != 0 or cm_a[1, 2] != 0 or cm_a[1, 3] != 0:
            c3_auto_cm_ok = False
        r_a = rows_by_key.get((rule, 1.0, 0.0, 0.0)) or evaluate_cell(("c3", rule, 1.0, 0.0, 0.0))
        if r_a["max_phi4_clamped"] > 1e-12:
            c3_auto_phi4_zero = False
        reachable = len({tuple(int(round(x)) for x in row) for row in mat_a})
        if r_a["pos_states"] != reachable or r_a["unique_ac_rate"] < 1.0 - 1e-12:
            c3_auto_ac_pos = False

        mat_h, cm_h = build_tpm_and_cm(rule, 0.0, 0.0, 0.0)
        if int(cm_h[2, :].sum()) != 0:
            c3_human_cm_ok = False
        r_h = rows_by_key.get((rule, 0.0, 0.0, 0.0)) or evaluate_cell(("c3", rule, 0.0, 0.0, 0.0))
        if r_h["max_phi4_clamped"] > 1e-12:
            c3_human_phi4_zero = False

    c3_pass = bool(
        c3_auto_cm_ok and c3_auto_phi4_zero and c3_auto_ac_pos and c3_human_cm_ok and c3_human_phi4_zero
    )
    return {
        "C1": {
            "pass": c1_pass,
            "tpm_valid": c1_tpm_ok,
            "cm_null_edges_zero": c1_cm_ok,
            "eps_050_max_phi": c1_null_max_phi,
        },
        "C2": {
            "pass": c2_pass,
            "max_clamped_phi4_diff": c2_max_clamped_diff,
            "max_raw_phi4_diff": c2_max_raw_diff,
            "raw_negative_relabel_asymmetries": c2_raw_neg_asymmetries,
        },
        "C3": {
            "pass": c3_pass,
            "auto_no_veto_cm_decoupled": c3_auto_cm_ok,
            "auto_no_veto_phi4_zero": c3_auto_phi4_zero,
            "auto_no_veto_ac_wins_all_reachable": c3_auto_ac_pos,
            "human_soc_A_sink_cm": c3_human_cm_ok,
            "human_soc_phi4_zero": c3_human_phi4_zero,
        },
    }


def src_loc(obj: Any) -> str:
    f = inspect.getsourcefile(obj)
    lines, start = inspect.getsourcelines(obj)
    rel = f.split("site-packages/")[-1] if f else "unknown"
    return f"{rel}:{start}-{start + len(lines) - 1}"


def run_pyphi_audit(
    all_rows: list[dict[str, Any]], quick: bool = False
) -> dict[str, Any]:
    """Run empirically grounded PyPhi 4.0 (b78d0e342) upstream audit on Cyber SOC networks."""
    issues: list[dict[str, Any]] = []

    # 1. Negative raw sia.phi values across study runs
    total_neg = sum(r["neg_sia_count"] for r in all_rows)
    min_row = min(all_rows, key=lambda r: r["neg_sia_min"])
    issues.append({
        "id": "PYPHI-SOC-01",
        "title": "Exact IIT 4.0 sia() returns negative raw phi values",
        "location": src_loc(new_big_phi.sia),
        "reproduced": bool(total_neg > 0),
        "metrics": {
            "negative_sia_calls": int(total_neg),
            "min_raw_phi": float(min_row["neg_sia_min"]),
            "worst_example": min_row["neg_example"],
        },
        "minimal_reproducer": (
            "net = pyphi.Network(tpm, cm=cm); "
            "pyphi.new_big_phi.sia(pyphi.Subsystem(net, state, nodes)).phi < 0"
        ),
    })

    # 2. cm=None dense-CM slowdown (and phi drift) on auto_no_veto (1.0, 0.0, 0.05) AND
    mat_sp, cm_sp = build_tpm_and_cm("AND", 1.0, 0.0, 0.05)
    net_sp = pyphi.Network(mat_sp, cm=cm_sp, node_labels=NODE_LABELS)
    net_none = pyphi.Network(mat_sp, cm=None, node_labels=NODE_LABELS)
    states_bench = ALL_STATES[:8] if quick else ALL_STATES
    t0 = time.perf_counter()
    phis_sp = [float(new_big_phi.sia(pyphi.Subsystem(net_sp, st, (0, 1, 2, 3))).phi) for st in states_bench]
    dt_sp = time.perf_counter() - t0
    t0 = time.perf_counter()
    phis_none = [float(new_big_phi.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi) for st in states_bench]
    dt_none = time.perf_counter() - t0
    slowdown_none = dt_none / max(dt_sp, 1e-9)
    max_drift_none = float(max(abs(a - b) for a, b in zip(phis_sp, phis_none)))
    issues.append({
        "id": "PYPHI-SOC-02",
        "title": "Network(tpm, cm=None) defaults to dense all-ones CM causing major slowdown",
        "location": src_loc(pyphi.Network.__init__),
        "reproduced": bool(slowdown_none >= 5.0),
        "metrics": {
            "states_tested": len(states_bench),
            "sparse_cm_edges": int(cm_sp.sum()),
            "sparse_cm_sec": round(dt_sp, 4),
            "cm_none_sec": round(dt_none, 4),
            "slowdown_factor": round(slowdown_none, 2),
            "max_raw_phi_diff": max_drift_none,
        },
        "minimal_reproducer": "pyphi.Network(tpm, cm=None) vs pyphi.Network(tpm, cm=exact_cm) on (AND, a=1.0, v=0.0, eps=0.05)",
    })

    # 3. Single 1e-9 ghost edge in TPM -> infer_cm() slowdown
    mat_ghost = mat_sp.copy()
    mat_ghost[1, 3] = min(1.0, mat_ghost[1, 3] + 1e-9)  # tiny perturbation O -> C
    cm_ghost = pyphi_tpm.ExplicitTPM(mat_ghost).infer_cm()
    net_ghost = pyphi.Network(mat_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    _ = [float(new_big_phi.sia(pyphi.Subsystem(net_ghost, st, (0, 1, 2, 3))).phi) for st in states_bench]
    dt_ghost = time.perf_counter() - t0
    ghost_slowdown = dt_ghost / max(dt_sp, 1e-9)
    issues.append({
        "id": "PYPHI-SOC-03",
        "title": "Single 1e-9 floating-point perturbation injects ghost edge in infer_cm() and slows sia()",
        "location": src_loc(pyphi_tpm.ExplicitTPM.infer_cm),
        "reproduced": bool(int(cm_ghost.sum()) > int(cm_sp.sum()) and ghost_slowdown > 1.2),
        "metrics": {
            "base_cm_edges": int(cm_sp.sum()),
            "ghost_cm_edges": int(cm_ghost.sum()),
            "base_sec": round(dt_sp, 4),
            "ghost_sec": round(dt_ghost, 4),
            "slowdown_factor": round(ghost_slowdown, 2),
        },
        "minimal_reproducer": "tpm[1, 3] += 1e-9; ExplicitTPM(tpm).infer_cm()",
    })

    # 4. sbn2sbs -> sbs2sbn float round-trip drift mutating infer_cm() across main-grid networks
    mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    tested_nets = 0
    grid_a = (0.0, 0.50, 1.0) if quick else GRID_VALS
    grid_v = (0.0, 0.50, 1.0) if quick else GRID_VALS
    for rule in RULES:
        for a in grid_a:
            for v in grid_v:
                tested_nets += 1
                m, cm0 = build_tpm_and_cm(rule, a, v, 0.05)
                rt = convert.sbs2sbn(convert.sbn2sbs(m))
                rt_2d = convert.to_2dimensional(rt)
                drift = float(np.max(np.abs(rt_2d - m)))
                max_rt_drift = max(max_rt_drift, drift)
                cm_rt = pyphi_tpm.ExplicitTPM(rt).infer_cm()
                extra = int(np.sum((cm_rt == 1) & (cm0 == 0)))
                if extra > 0:
                    mutated_nets += 1
                    total_false_edges += extra
    issues.append({
        "id": "PYPHI-SOC-04",
        "title": "sbn2sbs -> sbs2sbn float round-trip drift injects false edges into ExplicitTPM.infer_cm()",
        "location": f"{src_loc(convert.sbn2sbs)} & {src_loc(convert.sbs2sbn)} -> {src_loc(pyphi_tpm.ExplicitTPM.infer_cm)}",
        "reproduced": bool(mutated_nets > 0),
        "metrics": {
            "networks_tested": tested_nets,
            "mutated_networks": mutated_nets,
            "false_edges_injected": total_false_edges,
            "max_roundtrip_abs_diff": max_rt_drift,
        },
        "minimal_reproducer": "rt = pyphi.convert.sbs2sbn(pyphi.convert.sbn2sbs(tpm)); ExplicitTPM(rt).infer_cm() != exact_cm",
    })

    # 5. maximal_complex() singleton returns and relabeling tie flips
    singleton_returns = 0
    relabel_flips = 0
    mc_states_checked = 0
    perm = (3, 2, 1, 0)
    for rule in RULES:
        for a, v in ((0.0, 0.0), (1.0, 1.0)):
            m, cm0 = build_tpm_and_cm(rule, a, v, 0.05)
            pm, pcm = permute_tpm_and_cm(m, cm0, perm)
            n1 = pyphi.Network(m, cm=cm0, node_labels=NODE_LABELS)
            n2 = pyphi.Network(pm, cm=pcm, node_labels=tuple(NODE_LABELS[i] for i in perm))
            sts = ALL_STATES[:8] if quick else ALL_STATES
            for st in sts:
                mc_states_checked += 1
                mc1 = new_big_phi.maximal_complex(n1, st)
                ni1 = getattr(mc1, "node_indices", ())
                if len(ni1) == 1:
                    singleton_returns += 1
                p_st = tuple(st[i] for i in perm)
                mc2 = new_big_phi.maximal_complex(n2, p_st)
                ni2 = getattr(mc2, "node_indices", ())
                lbls1 = frozenset(NODE_LABELS[i] for i in ni1)
                lbls2 = frozenset(NODE_LABELS[perm[i]] for i in ni2)
                if lbls1 != lbls2:
                    relabel_flips += 1
    issues.append({
        "id": "PYPHI-SOC-05",
        "title": "maximal_complex() returns 1-node singletons and flips tied winners under node relabeling",
        "location": src_loc(new_big_phi.maximal_complex),
        "reproduced": bool(singleton_returns > 0 or relabel_flips > 0),
        "metrics": {
            "states_checked": mc_states_checked,
            "singleton_returns": singleton_returns,
            "relabel_winner_flips": relabel_flips,
        },
        "minimal_reproducer": "pyphi.new_big_phi.maximal_complex(net, state) vs permuted node ordering",
    })

    # 6. ExplicitTPM.conditionally_independent() ValueError on 2D state-by-node TPM
    ci_error = None
    try:
        pyphi_tpm.ExplicitTPM(mat_sp).conditionally_independent()
    except Exception as exc:
        ci_error = f"{type(exc).__name__}: {exc}"
    issues.append({
        "id": "PYPHI-SOC-06",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPM",
        "location": src_loc(pyphi_tpm.ExplicitTPM.conditionally_independent),
        "reproduced": bool(ci_error is not None and ci_error.startswith("ValueError")),
        "metrics": {"exception": ci_error},
        "minimal_reproducer": "pyphi.tpm.ExplicitTPM(tpm_16x4).conditionally_independent()",
    })

    # 7. NullPhiStructure missing .node_indices on zero-Phi states returned by maximal_complex()
    mat_null, cm_null = build_tpm_and_cm("AND", 1.0, 0.0, 0.50)
    net_null = pyphi.Network(mat_null, cm=cm_null, node_labels=NODE_LABELS)
    ps_null = new_big_phi.maximal_complex(net_null, (0, 0, 0, 0))
    null_missing_attr = (type(ps_null).__name__ == "NullPhiStructure") and (not hasattr(ps_null, "node_indices"))
    issues.append({
        "id": "PYPHI-SOC-07",
        "title": "NullPhiStructure returned by maximal_complex() on zero-Phi states lacks .node_indices attribute",
        "location": src_loc(new_big_phi.NullPhiStructure),
        "reproduced": bool(null_missing_attr),
        "metrics": {
            "returned_type": type(ps_null).__name__,
            "has_node_indices": hasattr(ps_null, "node_indices"),
        },
        "minimal_reproducer": "mc = pyphi.new_big_phi.maximal_complex(zero_phi_net, (0,0,0,0)); mc.node_indices",
    })

    # 8. StateUnreachableError pickle message doubling
    err = exceptions.StateUnreachableError((0, 0, 0, 0))
    orig_msg = str(err)
    rt_msg = str(pickle.loads(pickle.dumps(err)))
    issues.append({
        "id": "PYPHI-SOC-08",
        "title": "StateUnreachableError doubles its error message when round-tripped through pickle",
        "location": src_loc(exceptions.StateUnreachableError),
        "reproduced": bool(len(rt_msg) > len(orig_msg)),
        "metrics": {
            "original_message": orig_msg,
            "unpickled_message": rt_msg,
        },
        "minimal_reproducer": "str(pickle.loads(pickle.dumps(pyphi.exceptions.StateUnreachableError((0,0,0,0)))))",
    })

    reproduced_count = sum(1 for it in issues if it["reproduced"])
    return {
        "pyphi_pin": "b78d0e342",
        "graphillion_stub_disclosed": True,
        "issues_tested": len(issues),
        "issues_reproduced": reproduced_count,
        "issues": issues,
    }


def evaluate_hypotheses(
    rows_by_key: dict[tuple[str, float, float, float], dict[str, Any]],
    main_rows: list[dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    # H1: At (a=1.0, v=0.0, eps=0.05), {A, C} unique winner on 100% positive states across all 3 rules, O=0%, H=0%
    h1_detail = {}
    h1_ok = True
    for rule in RULES:
        r = rows_by_key[(rule, 1.0, 0.0, 0.05)]
        h1_detail[rule] = {
            "pos_states": r["pos_states"],
            "unique_ac_rate": r["unique_ac_rate"],
            "inc_O_any": r["inc_O_any"],
            "inc_H_any": r["inc_H_any"],
        }
        if not (r["pos_states"] > 0 and r["unique_ac_rate"] >= 1.0 - 1e-12 and r["inc_O_any"] == 0.0 and r["inc_H_any"] == 0.0):
            h1_ok = False

    # H2: At (a=1.0, v=1.0, eps=0.05), H any-winner inclusion > 50% across all 3 rules
    h2_detail = {}
    h2_ok = True
    for rule in RULES:
        r = rows_by_key[(rule, 1.0, 1.0, 0.05)]
        h2_detail[rule] = {
            "pos_states": r["pos_states"],
            "inc_H_any": r["inc_H_any"],
            "inc_H_strict": r["inc_H_strict"],
            "inc_O_any": r["inc_O_any"],
        }
        if not (r["inc_H_any"] > 0.50):
            h2_ok = False

    # H3: At (a=1.0, v=1.0, eps=0.05), XOR unique 4-node >= 50% AND MAJ unique 4-node < 50%
    r_xor = rows_by_key[("XOR", 1.0, 1.0, 0.05)]
    r_and = rows_by_key[("AND", 1.0, 1.0, 0.05)]
    r_maj = rows_by_key[("MAJ", 1.0, 1.0, 0.05)]
    h3_ok = bool(r_xor["unique_4_rate"] >= 0.50 and r_maj["unique_4_rate"] < 0.50)
    h3_detail = {
        "XOR_unique_4_rate": r_xor["unique_4_rate"],
        "AND_unique_4_rate": r_and["unique_4_rate"],
        "MAJ_unique_4_rate": r_maj["unique_4_rate"],
        "XOR_mean_phi4_clamped": r_xor["mean_phi4_clamped"],
        "AND_mean_phi4_clamped": r_and["mean_phi4_clamped"],
        "MAJ_mean_phi4_clamped": r_maj["mean_phi4_clamped"],
    }

    # H4: Across 75-cell main grid, mean clamped Phi_4 strictly orders XOR > AND > MAJ
    rule_means = {
        rule: float(np.mean([r["mean_phi4_clamped"] for r in main_rows if r["rule"] == rule]))
        for rule in RULES
    }
    h4_ok = bool(rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"])

    # H5: Monotonic non-increasing mean clamped Phi_4 across NOISE_SWEEP_EPS at (0.5, 0.5) and (1.0, 1.0), hitting 0 at eps=0.50
    h5_curves = {}
    h5_ok = True
    for anchor_name, a, v in (("hybrid_mid", 0.50, 0.50), ("auto_full_veto", 1.0, 1.0)):
        for rule in RULES:
            key_name = f"{anchor_name}_{rule}"
            vals = [rows_by_key[(rule, a, v, eps)]["mean_phi4_clamped"] for eps in NOISE_SWEEP_EPS]
            mono = all(vals[i] >= vals[i + 1] - 1e-12 for i in range(len(vals) - 1)) and (vals[-1] == 0.0)
            h5_curves[key_name] = {"eps_values": list(NOISE_SWEEP_EPS), "mean_phi4_clamped": vals, "monotonic_to_zero": mono}
            if not mono:
                h5_ok = False

    # H6: >= 6 reproduced upstream PyPhi 4.0 issues
    h6_ok = bool(audit["issues_reproduced"] >= 6)

    return {
        "H1": {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "detail": h1_detail},
        "H2": {"verdict": "SUPPORTED" if h2_ok else "REFUTED", "detail": h2_detail},
        "H3": {"verdict": "SUPPORTED" if h3_ok else "REFUTED", "detail": h3_detail},
        "H4": {"verdict": "SUPPORTED" if h4_ok else "REFUTED", "detail": rule_means},
        "H5": {"verdict": "SUPPORTED" if h5_ok else "REFUTED", "detail": h5_curves},
        "H6": {
            "verdict": "SUPPORTED" if h6_ok else "REFUTED",
            "detail": {
                "issues_tested": audit["issues_tested"],
                "issues_reproduced": audit["issues_reproduced"],
            },
        },
    }


def build_tasks(quick: bool) -> list[tuple[str, str, float, float, float]]:
    tasks: list[tuple[str, str, float, float, float]] = []
    seen: set[tuple[str, float, float, float]] = set()

    def add(tag: str, rule: str, a: float, v: float, eps: float) -> None:
        k = (rule, a, v, eps)
        if k not in seen:
            seen.add(k)
            tasks.append((tag, rule, a, v, eps))

    if quick:
        for rule in RULES:
            for name, a, v in ANCHORS:
                add("main_anchor", rule, a, v, 0.05)
            add("det_anchor", rule, 0.0, 0.0, 0.0)
            add("det_anchor", rule, 1.0, 0.0, 0.0)
            add("null_anchor", rule, 1.0, 0.0, 0.50)
        return tasks

    # 1. Main 5x5x3 grid at eps = 0.05 (75 cells)
    for rule in RULES:
        for a in GRID_VALS:
            for v in GRID_VALS:
                add("main_grid", rule, a, v, 0.05)

    # 2. Noise sweep across 4 anchors x 5 eps x 3 rules (48 new cells)
    for rule in RULES:
        for _, a, v in ANCHORS:
            for eps in NOISE_SWEEP_EPS:
                add("noise_sweep", rule, a, v, eps)

    # 3. Deterministic anchors at eps = 0.0 (12 cells)
    for rule in RULES:
        for _, a, v in ANCHORS:
            add("det_anchor", rule, a, v, 0.0)

    return tasks


def main() -> int:
    ap = argparse.ArgumentParser(description="Automated Cyber SOC & Autonomous Containment Triad (n=4)")
    ap.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    ap.add_argument("--quick", action="store_true", help="Fast anchor + controls + audit verification for CI")
    args = ap.parse_args()
    jobs = max(1, min(2, args.jobs))

    t_start = time.perf_counter()
    sha_before, pyphi_files = pyphi_tree_sha256()

    tasks = build_tasks(args.quick)
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            all_rows = list(ex.map(evaluate_cell, tasks))
    else:
        all_rows = [evaluate_cell(t) for t in tasks]

    rows_by_key = {(r["rule"], r["a"], r["v"], r["eps"]): r for r in all_rows}
    controls = run_controls(rows_by_key)
    audit = run_pyphi_audit(all_rows, quick=args.quick)

    sha_after, _ = pyphi_tree_sha256()
    assert sha_before == sha_after, f"site-packages/pyphi SHA-256 changed! {sha_before} != {sha_after}"
    elapsed = time.perf_counter() - t_start

    total_sia_calls = sum(r["sia_calls"] for r in all_rows)
    if args.quick:
        r_ac_and = rows_by_key[("AND", 1.0, 0.0, 0.05)]
        r_ac_xor = rows_by_key[("XOR", 1.0, 0.0, 0.05)]
        r_ac_maj = rows_by_key[("MAJ", 1.0, 0.0, 0.05)]
        r_fv_xor = rows_by_key[("XOR", 1.0, 1.0, 0.05)]
        r_fv_and = rows_by_key[("AND", 1.0, 1.0, 0.05)]
        r_fv_maj = rows_by_key[("MAJ", 1.0, 1.0, 0.05)]
        print(f"CYBER_SOC_N4 QUICK: cells={len(all_rows)} sia_calls={total_sia_calls} elapsed={elapsed:.2f}s")
        print(f"CONTROLS: C1={controls['C1']['pass']} C2={controls['C2']['pass']} C3={controls['C3']['pass']}")
        print(
            f"ANCHOR_AUTO_NO_VETO: AND_ac={r_ac_and['unique_ac_rate']:.4f} "
            f"XOR_ac={r_ac_xor['unique_ac_rate']:.4f} MAJ_ac={r_ac_maj['unique_ac_rate']:.4f}"
        )
        print(
            f"ANCHOR_FULL_VETO: XOR_4n={r_fv_xor['unique_4_rate']:.4f} XOR_phi4={r_fv_xor['mean_phi4_clamped']:.6f} "
            f"AND_4n={r_fv_and['unique_4_rate']:.4f} AND_phi4={r_fv_and['mean_phi4_clamped']:.6f} "
            f"MAJ_4n={r_fv_maj['unique_4_rate']:.4f} MAJ_phi4={r_fv_maj['mean_phi4_clamped']:.6f}"
        )
        print(
            f"PYPHI_AUDIT: reproduced={audit['issues_reproduced']}/{audit['issues_tested']} "
            f"sha256_unchanged={sha_before == sha_after}"
        )
        print("QUICK OK")
        return 0

    main_rows = [r for r in all_rows if r["eps"] == 0.05]
    hyps = evaluate_hypotheses(rows_by_key, main_rows, audit)

    out_dir = pathlib.Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    csv_fields = [
        "sweep", "rule", "a", "v", "eps", "cm_edges", "sia_calls", "pos_states", "tie_states",
        "mean_phi4_clamped", "max_phi4_clamped", "mean_phi4_raw", "mean_max_phi",
        "unique_4_rate", "unique_ac_rate", "unique_ohc_rate", "unique_hac_rate",
        "inc_O_any", "inc_H_any", "inc_A_any", "inc_C_any",
        "inc_O_strict", "inc_H_strict", "inc_A_strict", "inc_C_strict",
        "neg_sia_count", "neg_sia_min",
    ]
    with (out_dir / "grid_results.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in all_rows:
            w.writerow({k: r[k] for k in csv_fields})

    summary = {
        "study": "algorithmic_cyber_soc_incident_response_n4",
        "nodes": list(NODE_LABELS),
        "pyphi_pin": "b78d0e342",
        "pyphi_files_count": pyphi_files,
        "pyphi_sha256_before": sha_before,
        "pyphi_sha256_after": sha_after,
        "graphillion_stub_disclosed": True,
        "unique_cells": len(all_rows),
        "main_grid_cells": len(main_rows),
        "total_sia_calls": total_sia_calls,
        "elapsed_sec": round(elapsed, 2),
        "controls": controls,
        "hypotheses": hyps,
        "anchors": {
            f"{name}_{rule}": {
                "a": a,
                "v": v,
                "eps": 0.05,
                "mean_phi4_clamped": rows_by_key[(rule, a, v, 0.05)]["mean_phi4_clamped"],
                "unique_4_rate": rows_by_key[(rule, a, v, 0.05)]["unique_4_rate"],
                "unique_ac_rate": rows_by_key[(rule, a, v, 0.05)]["unique_ac_rate"],
                "unique_ohc_rate": rows_by_key[(rule, a, v, 0.05)]["unique_ohc_rate"],
                "unique_hac_rate": rows_by_key[(rule, a, v, 0.05)]["unique_hac_rate"],
                "inc_O_any": rows_by_key[(rule, a, v, 0.05)]["inc_O_any"],
                "inc_H_any": rows_by_key[(rule, a, v, 0.05)]["inc_H_any"],
                "inc_A_any": rows_by_key[(rule, a, v, 0.05)]["inc_A_any"],
                "inc_C_any": rows_by_key[(rule, a, v, 0.05)]["inc_C_any"],
                "winner_hist": rows_by_key[(rule, a, v, 0.05)]["winner_hist"],
            }
            for name, a, v in ANCHORS
            for rule in RULES
        },
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"DONE: cells={len(all_rows)} sia_calls={total_sia_calls} elapsed={elapsed:.2f}s")
    print(f"PYPHI_SHA256: before={sha_before} after={sha_after} match={sha_before == sha_after}")
    print(f"CONTROLS: C1={controls['C1']['pass']} C2={controls['C2']['pass']} C3={controls['C3']['pass']}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {hk}: {hyps[hk]['verdict']}")
    print(f"AUDIT: {audit['issues_reproduced']}/{audit['issues_tested']} reproduced")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
