#!/usr/bin/env python3
"""Exact IIT-4.0 study: Algorithmic University Admissions & Holistic Review Triad (n = 4).

Nodes (binary {0, 1}):
  0: S - Applicant (portfolio / holistic context signal)
  1: O - Admissions Officer (first-reader evaluation)
  2: A - Automated Application Scorer (ML rubric / GPA-test predictor)
  3: F - Faculty Committee (holistic pull-up & rubric calibration)

Sweeps:
  - Main grid (75 cells): a in {0, 0.25, 0.5, 0.75, 1} x h in {0, 0.25, 0.5, 0.75, 1}
    x rule in {AND, XOR, MAJ} at eps = 0.05.
  - Noise sweep (36 additional cells; 45 total with eps=0.05): 3 anchors
    (1, 0), (0, 1), (1, 1) x 3 rules x eps in {0.01, 0.05, 0.15, 0.30, 0.50}.
  - Deterministic corners (12 cells): 4 corners (0,0), (1,0), (0,1), (1,1)
    x 3 rules at eps = 0.0.
  - Controls C1 (decoupled null), C2 (node-relabeling invariance), C3 (eps=0.50 collapse).
  - Standing PyPhi 4.0 upstream audit (9 probes with exact file:line & minimal reproducers).
"""

from __future__ import annotations

import argparse
import hashlib
import inspect
import itertools
import json
import os
import pickle
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import pyphi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
pyphi.config.WELCOME_OFF = True

NODE_LABELS = ("S", "O", "A", "F")
RULES = ("AND", "XOR", "MAJ")
GRID_VALS = (0.0, 0.25, 0.5, 0.75, 1.0)
NOISE_EPS = (0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_ANCHORS = ((1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
DET_CORNERS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
TIE_TOL = 1e-9

# All 11 multi-node subsystems of n=4
MULTI_SUBSYSTEMS = tuple(
    comb
    for k in (2, 3, 4)
    for comb in itertools.combinations(range(4), k)
)

# All 16 states in PyPhi little-endian order (bit i = node i)
ALL_STATES = tuple(
    tuple((idx >> i) & 1 for i in range(4))
    for idx in range(16)
)


def pyphi_files_sha256() -> tuple[int, str]:
    pyphi_dir = Path(pyphi.__file__).resolve().parent
    files = sorted(pyphi_dir.rglob("*.py"))
    outer = hashlib.sha256()
    for f in files:
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        outer.update(f"{h}  {f}\n".encode("utf-8"))
    return len(files), outer.hexdigest()


def rule2(x: int, y: int, self_state: int, rule: str) -> float:
    if rule == "AND":
        return 1.0 if (x == 1 and y == 1) else 0.0
    if rule == "XOR":
        return 1.0 if (x != y) else 0.0
    if rule == "MAJ":
        return 1.0 if (x + y + self_state) >= 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(a: float, h: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 16x4 state-by-node TPM (little-endian state index) and exact minimal 4x4 CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (s, o, au, f) in enumerate(ALL_STATES):
        p_s = (
            (1.0 - a) * (1.0 - h) * o
            + a * (1.0 - h) * s
            + (1.0 - a) * h * rule2(o, f, s, rule)
            + a * h * f
        )
        p_o = (
            (1.0 - a) * (1.0 - h) * s
            + a * (1.0 - h) * au
            + (1.0 - a) * h * rule2(s, f, o, rule)
            + a * h * rule2(au, f, o, rule)
        )
        p_a = (
            (1.0 - a) * au
            + a * (1.0 - h) * o
            + a * h * rule2(o, s, au, rule)
        )
        p_f = (
            (1.0 - h) * f
            + h * rule2(s, o, f, rule)
        )
        for i, p in enumerate((p_s, p_o, p_a, p_f)):
            tpm[idx, i] = (1.0 - eps) * p + eps * (1.0 - p)

    # Exact minimal connectivity matrix from bit-flip dependence
    cm = np.zeros((4, 4), dtype=np.int8)
    for j in range(4):
        bit = 1 << j
        for i in range(4):
            for idx in range(16):
                if (idx & bit) == 0:
                    if abs(tpm[idx, i] - tpm[idx | bit, i]) > 1e-12:
                        cm[j, i] = 1
                        break
    return tpm, cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Permute node labels so new node k corresponds to old node perm[k]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = tuple((new_idx >> k) & 1 for k in range(n))
        old_state = [0] * n
        for k, old_node in enumerate(perm):
            old_state[old_node] = new_state[k]
        old_idx = sum(old_state[i] << i for i in range(n))
        for k, old_node in enumerate(perm):
            new_tpm[new_idx, k] = tpm[old_idx, old_node]
    new_cm = np.zeros_like(cm)
    for r, old_r in enumerate(perm):
        for c, old_c in enumerate(perm):
            new_cm[r, c] = cm[old_r, old_c]
    return new_tpm, new_cm


def evaluate_network(
    tpm: np.ndarray, cm: np.ndarray, meta: dict[str, Any]
) -> dict[str, Any]:
    """Evaluate exact pyphi.new_big_phi.sia() across all 11 multi-node subsystems x 16 states."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    sia_calls = 0
    neg_count = 0
    min_raw_phi = 0.0
    min_raw_example: dict[str, Any] | None = None

    phi4_clamped_list: list[float] = []
    max_phi_clamped_list: list[float] = []
    pos_states = 0
    reachable_states = 0
    unreachable_states = 0
    node_inc = np.zeros(4, dtype=np.float64)
    unique_wins: dict[str, int] = {}
    tied_states = 0
    state_details: list[dict[str, Any]] = []

    for s_idx, state in enumerate(ALL_STATES):
        try:
            _test_sub = pyphi.Subsystem(net, state, nodes=(0, 1, 2, 3))
        except pyphi.exceptions.StateUnreachableError:
            unreachable_states += 1
            continue
        reachable_states += 1
        best_phi = 0.0
        sub_phis: dict[tuple[int, ...], float] = {}
        sub_raw_phis: dict[tuple[int, ...], float] = {}
        for sub in MULTI_SUBSYSTEMS:
            try:
                subsystem = _test_sub if sub == (0, 1, 2, 3) else pyphi.Subsystem(net, state, nodes=sub)
            except pyphi.exceptions.StateUnreachableError:
                sub_raw_phis[sub] = 0.0
                sub_phis[sub] = 0.0
                continue
            sia = pyphi.new_big_phi.sia(subsystem)
            sia_calls += 1
            raw = float(sia.phi)
            sub_raw_phis[sub] = raw
            if raw < 0.0:
                neg_count += 1
                if raw < min_raw_phi:
                    min_raw_phi = raw
                    min_raw_example = {
                        "state": list(state),
                        "subsystem": "".join(NODE_LABELS[i] for i in sub),
                        "raw_phi": raw,
                    }
            clamped = max(0.0, raw)
            sub_phis[sub] = clamped
            if clamped > best_phi:
                best_phi = clamped

        phi4_clamped_list.append(sub_phis[(0, 1, 2, 3)])
        max_phi_clamped_list.append(best_phi)

        if best_phi > TIE_TOL:
            pos_states += 1
            winners = [
                sub for sub, val in sub_phis.items() if abs(val - best_phi) <= TIE_TOL
            ]
            w_names = ["".join(NODE_LABELS[i] for i in w) for w in winners]
            if len(winners) == 1:
                unique_wins[w_names[0]] = unique_wins.get(w_names[0], 0) + 1
            else:
                tied_states += 1
            weight = 1.0 / len(winners)
            for w in winners:
                for node in w:
                    node_inc[node] += weight
        else:
            w_names = []

        state_details.append(
            {
                "state": "".join(str(b) for b in state),
                "max_phi": best_phi,
                "phi4": sub_phis[(0, 1, 2, 3)],
                "winners": w_names,
            }
        )

    inc_pct = {
        NODE_LABELS[i]: (100.0 * float(node_inc[i]) / pos_states if pos_states > 0 else 0.0)
        for i in range(4)
    }
    unique_pct = {
        k: (100.0 * v / pos_states if pos_states > 0 else 0.0)
        for k, v in sorted(unique_wins.items())
    }

    return {
        **meta,
        "cm_edges": int(cm.sum()),
        "sia_calls": sia_calls,
        "neg_sia_count": neg_count,
        "min_raw_phi": min_raw_phi,
        "min_raw_example": min_raw_example,
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "pos_states": pos_states,
        "tied_states": tied_states,
        "mean_phi4": float(np.mean(phi4_clamped_list)) if phi4_clamped_list else 0.0,
        "mean_max_phi": float(np.mean(max_phi_clamped_list)) if max_phi_clamped_list else 0.0,
        "node_inclusion_pct": inc_pct,
        "unique_wins_count": unique_wins,
        "unique_wins_pct": unique_pct,
        "state_details": state_details,
    }


def _worker(task: tuple[float, float, str, float, str]) -> dict[str, Any]:
    a, h, rule, eps, tag = task
    tpm, cm = build_tpm_and_cm(a, h, rule, eps)
    return evaluate_network(
        tpm,
        cm,
        {"a": a, "h": h, "rule": rule, "eps": eps, "tag": tag},
    )


def run_controls() -> dict[str, Any]:
    # C1: Decoupled null control (4 independent noisy self-loops, eps=0.05)
    eps = 0.05
    tpm_c1 = np.zeros((16, 4), dtype=np.float64)
    for idx, state in enumerate(ALL_STATES):
        for i in range(4):
            p = float(state[i])
            tpm_c1[idx, i] = (1.0 - eps) * p + eps * (1.0 - p)
    cm_c1 = np.eye(4, dtype=np.int8)
    res_c1 = evaluate_network(tpm_c1, cm_c1, {"control": "C1_decoupled_null", "eps": eps})
    c1_pass = (res_c1["mean_max_phi"] == 0.0) and (res_c1["pos_states"] == 0)

    # C2: Node-relabeling invariance via reversal (3, 2, 1, 0) on (1.0, 1.0, eps=0.05)
    perm = (3, 2, 1, 0)
    c2_total_states = 0
    c2_clamped_matches = 0
    c2_winner_matches = 0
    c2_max_clamped_diff = 0.0
    c2_raw_asym_count = 0
    c2_max_raw_asym = 0.0
    c2_raw_asym_example: dict[str, Any] | None = None
    c2_sia_calls = 0

    for rule in RULES:
        tpm, cm = build_tpm_and_cm(1.0, 1.0, rule, 0.05)
        tpm_p, cm_p = permute_tpm_and_cm(tpm, cm, perm)
        net_orig = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_perm = pyphi.Network(tpm_p, cm=cm_p, node_labels=NODE_LABELS)

        for state in ALL_STATES:
            c2_total_states += 1
            perm_state = tuple(state[perm[k]] for k in range(4))

            orig_best = 0.0
            perm_best = 0.0
            orig_clamped: dict[tuple[int, ...], float] = {}
            perm_clamped: dict[tuple[int, ...], float] = {}

            for sub in MULTI_SUBSYSTEMS:
                # Corresponding subsystem in permuted network
                # old node u sits at new index perm.index(u)
                mapped_sub = tuple(sorted(perm.index(u) for u in sub))
                raw_o = float(pyphi.new_big_phi.sia(pyphi.Subsystem(net_orig, state, nodes=sub)).phi)
                raw_p = float(pyphi.new_big_phi.sia(pyphi.Subsystem(net_perm, perm_state, nodes=mapped_sub)).phi)
                c2_sia_calls += 2

                raw_diff = abs(raw_o - raw_p)
                if raw_diff > 1e-9:
                    c2_raw_asym_count += 1
                    if raw_diff > c2_max_raw_asym:
                        c2_max_raw_asym = raw_diff
                        c2_raw_asym_example = {
                            "rule": rule,
                            "state": list(state),
                            "subsystem": "".join(NODE_LABELS[u] for u in sub),
                            "raw_orig": raw_o,
                            "raw_perm": raw_p,
                            "abs_diff": raw_diff,
                        }

                co = max(0.0, raw_o)
                cp = max(0.0, raw_p)
                orig_clamped[sub] = co
                perm_clamped[sub] = cp
                if co > orig_best:
                    orig_best = co
                if cp > perm_best:
                    perm_best = cp

            diff_best = abs(orig_best - perm_best)
            if diff_best > c2_max_clamped_diff:
                c2_max_clamped_diff = diff_best
            if diff_best <= TIE_TOL:
                c2_clamped_matches += 1

            orig_w = {sub for sub, v in orig_clamped.items() if orig_best > TIE_TOL and abs(v - orig_best) <= TIE_TOL}
            perm_w = {sub for sub, v in perm_clamped.items() if perm_best > TIE_TOL and abs(v - perm_best) <= TIE_TOL}
            if orig_w == perm_w:
                c2_winner_matches += 1

    c2_pass = (c2_clamped_matches == c2_total_states) and (c2_winner_matches == c2_total_states)

    return {
        "C1": {
            "pass": c1_pass,
            "mean_max_phi": res_c1["mean_max_phi"],
            "pos_states": res_c1["pos_states"],
            "sia_calls": res_c1["sia_calls"],
        },
        "C2": {
            "pass": c2_pass,
            "perm": list(perm),
            "total_states": c2_total_states,
            "clamped_matches": c2_clamped_matches,
            "winner_matches": c2_winner_matches,
            "max_clamped_diff": c2_max_clamped_diff,
            "raw_asym_count": c2_raw_asym_count,
            "max_raw_asym": c2_max_raw_asym,
            "raw_asym_example": c2_raw_asym_example,
            "sia_calls": c2_sia_calls,
        },
    }


def _loc(obj: Any) -> str:
    try:
        src = inspect.getsourcefile(obj)
        lines, start = inspect.getsourcelines(obj)
        rel = src.split("site-packages/")[-1] if src and "site-packages/" in src else str(src)
        return f"{rel}:{start}-{start + len(lines) - 1}"
    except Exception:
        return "unknown"


def run_pyphi_audit(
    main_cells: list[dict[str, Any]],
    c2_res: dict[str, Any],
    quick: bool = False,
) -> dict[str, Any]:
    """Run empirically grounded PyPhi 4.0 upstream audit probes."""
    probes: list[dict[str, Any]] = []

    # Probe 1: Negative sia.phi values & raw relabeling asymmetries
    total_neg = sum(c["neg_sia_count"] for c in main_cells)
    min_phi = 0.0
    min_cell_info = None
    for c in main_cells:
        if c["min_raw_phi"] < min_phi:
            min_phi = c["min_raw_phi"]
            min_cell_info = {
                "a": c["a"],
                "h": c["h"],
                "rule": c["rule"],
                "eps": c["eps"],
                "example": c["min_raw_example"],
            }
    probes.append(
        {
            "id": "PYPHI-ADM-01",
            "title": "Negative sia.phi returned by pyphi.new_big_phi.sia() and raw relabeling asymmetry",
            "location": _loc(pyphi.new_big_phi.sia),
            "reproduced": (total_neg > 0),
            "metrics": {
                "neg_sia_calls_in_main_grid": total_neg,
                "min_raw_phi": min_phi,
                "min_example": min_cell_info,
                "c2_raw_asym_count": c2_res["raw_asym_count"],
                "c2_max_raw_asym": c2_res["max_raw_asym"],
                "c2_raw_asym_example": c2_res["raw_asym_example"],
            },
            "minimal_reproducer": "pyphi.new_big_phi.sia(pyphi.Subsystem(net, state, nodes=sub)).phi < 0",
        }
    )

    # Probe 2: sbn2sbs -> sbs2sbn round-trip drift mutating infer_cm()
    check_list = (
        [(1.0, 0.0, "XOR"), (0.0, 1.0, "XOR"), (1.0, 1.0, "XOR"), (0.5, 0.5, "AND"), (0.5, 0.5, "MAJ")]
        if quick
        else [(a, h, r) for a in GRID_VALS for h in GRID_VALS for r in RULES]
    )
    mutated_nets = 0
    false_edges_total = 0
    max_drift = 0.0
    for a, h, rule in check_list:
        tpm, cm = build_tpm_and_cm(a, h, rule, 0.05)
        sbs = pyphi.convert.sbn2sbs(tpm)
        rt = pyphi.convert.sbs2sbn(sbs)
        rt_2d = pyphi.convert.to_2dimensional(rt)
        drift = float(np.max(np.abs(rt_2d - tpm)))
        if drift > max_drift:
            max_drift = drift
        cm_rt = pyphi.tpm.ExplicitTPM(rt).infer_cm()
        extra = int(np.sum((cm_rt == 1) & (cm == 0)))
        if extra > 0:
            mutated_nets += 1
            false_edges_total += extra
    probes.append(
        {
            "id": "PYPHI-ADM-02",
            "title": "sbn2sbs -> sbs2sbn round-trip float drift mutates pyphi.tpm.ExplicitTPM.infer_cm() with false edges",
            "location": f"{_loc(pyphi.convert.sbs2sbn)} ; {_loc(pyphi.tpm.ExplicitTPM.infer_cm)}",
            "reproduced": (mutated_nets > 0),
            "metrics": {
                "networks_checked": len(check_list),
                "networks_mutated": mutated_nets,
                "false_edges_total": false_edges_total,
                "max_roundtrip_drift": max_drift,
            },
            "minimal_reproducer": "rt = pyphi.convert.sbs2sbn(pyphi.convert.sbn2sbs(tpm)); pyphi.tpm.ExplicitTPM(rt).infer_cm() != cm",
        }
    )

    # Probe 3: cm=None slowdown & raw drift vs explicit exact cm
    tpm_sp, cm_sp = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    net_cm = pyphi.Network(tpm_sp, cm=cm_sp, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_sp, cm=None, node_labels=NODE_LABELS)
    state0 = (0, 0, 0, 0)
    t0 = time.perf_counter()
    for st in ALL_STATES[:4]:
        sia_cm = pyphi.new_big_phi.sia(pyphi.Subsystem(net_cm, st, nodes=(0, 1, 2, 3)))
    t_cm = (time.perf_counter() - t0) / 4.0
    t0 = time.perf_counter()
    max_raw_drift_cm = 0.0
    for st in ALL_STATES[:4]:
        v_cm = float(pyphi.new_big_phi.sia(pyphi.Subsystem(net_cm, st, nodes=(0, 1, 2, 3))).phi)
        t1 = time.perf_counter()
        v_none = float(pyphi.new_big_phi.sia(pyphi.Subsystem(net_none, st, nodes=(0, 1, 2, 3))).phi)
        max_raw_drift_cm = max(max_raw_drift_cm, abs(v_cm - v_none))
    # Clean separate timing for cm=None
    t0 = time.perf_counter()
    for st in ALL_STATES[:4]:
        pyphi.new_big_phi.sia(pyphi.Subsystem(net_none, st, nodes=(0, 1, 2, 3)))
    t_none = (time.perf_counter() - t0) / 4.0
    slowdown_cm_none = t_none / t_cm if t_cm > 0 else 0.0
    probes.append(
        {
            "id": "PYPHI-ADM-03",
            "title": "Network(tpm, cm=None) defaults to fully-connected CM, causing severe slowdown and raw sia.phi drift",
            "location": _loc(pyphi.Network.__init__),
            "reproduced": (slowdown_cm_none > 2.0 or max_raw_drift_cm > 1e-9),
            "metrics": {
                "mean_sec_explicit_cm": t_cm,
                "mean_sec_cm_none": t_none,
                "slowdown_factor": slowdown_cm_none,
                "max_raw_phi_drift": max_raw_drift_cm,
            },
            "minimal_reproducer": "pyphi.Network(tpm, cm=None) vs pyphi.Network(tpm, cm=exact_cm) on sparse (a=1,h=0)",
        }
    )

    # Probe 4: 1e-9 ghost edge in TPM causing slowdown via infer_cm()
    tpm_ghost = tpm_sp.copy()
    tpm_ghost[1, 1] = min(1.0, tpm_ghost[1, 1] + 1e-9)  # tiny S -> O perturbation
    cm_ghost = pyphi.tpm.ExplicitTPM(tpm_ghost).infer_cm()
    net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    for st in ALL_STATES[:4]:
        pyphi.new_big_phi.sia(pyphi.Subsystem(net_ghost, st, nodes=(0, 1, 2, 3)))
    t_ghost = (time.perf_counter() - t0) / 4.0
    slowdown_ghost = t_ghost / t_cm if t_cm > 0 else 0.0
    probes.append(
        {
            "id": "PYPHI-ADM-04",
            "title": "1e-9 ghost edge perturbation flips infer_cm() and inflates sia() runtime",
            "location": _loc(pyphi.tpm.ExplicitTPM.infer_cm),
            "reproduced": (int(cm_ghost.sum()) > int(cm_sp.sum())),
            "metrics": {
                "exact_cm_edges": int(cm_sp.sum()),
                "ghost_cm_edges": int(cm_ghost.sum()),
                "mean_sec_exact": t_cm,
                "mean_sec_ghost": t_ghost,
                "slowdown_factor": slowdown_ghost,
            },
            "minimal_reproducer": "tpm_ghost[1, 1] += 1e-9; pyphi.tpm.ExplicitTPM(tpm_ghost).infer_cm()",
        }
    )

    # Probe 5: maximal_complex() returning 1-node singletons & flipping under relabeling
    singleton_count = 0
    relabel_flips = 0
    tested_mc_states = 0
    perm = (3, 2, 1, 0)
    mc_rules = ("AND", "MAJ") if quick else RULES
    mc_states = ALL_STATES[:8] if quick else ALL_STATES
    for rule in mc_rules:
        tpm_m, cm_m = build_tpm_and_cm(1.0, 1.0, rule, 0.05)
        tpm_mp, cm_mp = permute_tpm_and_cm(tpm_m, cm_m, perm)
        net_m = pyphi.Network(tpm_m, cm=cm_m, node_labels=NODE_LABELS)
        net_mp = pyphi.Network(tpm_mp, cm=cm_mp, node_labels=NODE_LABELS)
        for st in mc_states:
            tested_mc_states += 1
            mc_o = pyphi.new_big_phi.maximal_complex(net_m, st)
            st_p = tuple(st[perm[k]] for k in range(4))
            mc_p = pyphi.new_big_phi.maximal_complex(net_mp, st_p)
            idx_o = tuple(sorted(mc_o.node_indices)) if hasattr(mc_o, "node_indices") else ()
            idx_p_raw = tuple(sorted(mc_p.node_indices)) if hasattr(mc_p, "node_indices") else ()
            idx_p_mapped = tuple(sorted(perm[k] for k in idx_p_raw))
            if len(idx_o) == 1:
                singleton_count += 1
            if idx_o != idx_p_mapped:
                relabel_flips += 1
    probes.append(
        {
            "id": "PYPHI-ADM-05",
            "title": "maximal_complex() returns 1-node singletons and flips tied winners under node reversal",
            "location": _loc(pyphi.new_big_phi.maximal_complex),
            "reproduced": (singleton_count > 0 or relabel_flips > 0),
            "metrics": {
                "states_tested": tested_mc_states,
                "singleton_count": singleton_count,
                "relabel_flips": relabel_flips,
            },
            "minimal_reproducer": "pyphi.new_big_phi.maximal_complex(net, state) on (a=1,h=1) vs reversed net",
        }
    )

    # Probe 6: NullPhiStructure missing .node_indices on zero-Phi states
    tpm_zero, cm_zero = build_tpm_and_cm(1.0, 0.0, "XOR", 0.50)
    net_zero = pyphi.Network(tpm_zero, cm=cm_zero, node_labels=NODE_LABELS)
    missing_ni = 0
    for st in ALL_STATES[:8]:
        mc_z = pyphi.new_big_phi.maximal_complex(net_zero, st)
        if not hasattr(mc_z, "node_indices"):
            missing_ni += 1
    probes.append(
        {
            "id": "PYPHI-ADM-06",
            "title": "NullPhiStructure returned by maximal_complex() lacks .node_indices attribute",
            "location": _loc(pyphi.new_big_phi.NullPhiStructure),
            "reproduced": (missing_ni > 0),
            "metrics": {
                "zero_phi_states_tested": 8,
                "missing_node_indices_count": missing_ni,
                "returned_type": type(mc_z).__name__,
            },
            "minimal_reproducer": "hasattr(pyphi.new_big_phi.maximal_complex(net_eps05, (0,0,0,0)), 'node_indices') == False",
        }
    )

    # Probe 7: pyphi.tpm.ExplicitTPM.conditionally_independent() ValueError on 2D state-by-node TPM
    ci_err = None
    try:
        pyphi.tpm.ExplicitTPM(tpm_sp).conditionally_independent()
    except Exception as exc:
        ci_err = f"{type(exc).__name__}: {exc}"
    probes.append(
        {
            "id": "PYPHI-ADM-07",
            "title": "pyphi.tpm.ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPM",
            "location": _loc(pyphi.tpm.ExplicitTPM.conditionally_independent),
            "reproduced": (ci_err is not None),
            "metrics": {"error": ci_err},
            "minimal_reproducer": "pyphi.tpm.ExplicitTPM(tpm_16x4).conditionally_independent()",
        }
    )

    # Probe 8: StateUnreachableError pickle round-trip message doubling
    err_orig = pyphi.exceptions.StateUnreachableError((0, 0, 0, 0))
    err_rt = pickle.loads(pickle.dumps(err_orig))
    doubled = str(err_rt) != str(err_orig) and (len(str(err_rt)) > len(str(err_orig)))
    probes.append(
        {
            "id": "PYPHI-ADM-08",
            "title": "StateUnreachableError doubles its message string after pickle round-trip",
            "location": _loc(pyphi.exceptions.StateUnreachableError),
            "reproduced": doubled,
            "metrics": {
                "orig_msg": str(err_orig),
                "unpickled_msg": str(err_rt),
            },
            "minimal_reproducer": "str(pickle.loads(pickle.dumps(pyphi.exceptions.StateUnreachableError((0,0,0,0)))))",
        }
    )

    # Probe 9: _cut_matrices(4, symmetric=True) yielding asymmetric matrices
    cmats = list(pyphi.partition._cut_matrices(4, symmetric=True))
    asym_count = sum(1 for m in cmats if not np.array_equal(m, m.T))
    probes.append(
        {
            "id": "PYPHI-ADM-09",
            "title": "pyphi.partition._cut_matrices(4, symmetric=True) yields asymmetric cut matrices",
            "location": _loc(pyphi.partition._cut_matrices),
            "reproduced": (asym_count > 0),
            "metrics": {
                "total_matrices": len(cmats),
                "asymmetric_count": asym_count,
            },
            "minimal_reproducer": "sum(not np.array_equal(m, m.T) for m in pyphi.partition._cut_matrices(4, symmetric=True))",
        }
    )

    reproduced_count = sum(1 for p in probes if p["reproduced"])
    return {
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "probes_total": len(probes),
        "probes_reproduced": reproduced_count,
        "probes": probes,
    }


def evaluate_hypotheses(
    main_cells: list[dict[str, Any]],
    noise_cells: list[dict[str, Any]],
    audit: dict[str, Any],
    sha_before: str,
    sha_after: str,
) -> dict[str, Any]:
    by_main = {(c["a"], c["h"], c["rule"]): c for c in main_cells}

    # H1: (a=1, h=0, eps=0.05) -> {O,A} uniquely wins 100%, S=0%, F=0%, Phi4=0 across all 3 rules
    h1_rows = {}
    h1_ok = True
    for r in RULES:
        c = by_main[(1.0, 0.0, r)]
        oa_u = c["unique_wins_pct"].get("OA", 0.0)
        s_inc = c["node_inclusion_pct"]["S"]
        f_inc = c["node_inclusion_pct"]["F"]
        p4 = c["mean_phi4"]
        ok = (abs(oa_u - 100.0) <= 1e-6) and (s_inc == 0.0) and (f_inc == 0.0) and (p4 == 0.0)
        h1_ok = h1_ok and ok
        h1_rows[r] = {"OA_unique_pct": oa_u, "S_inc_pct": s_inc, "F_inc_pct": f_inc, "mean_phi4": p4}

    # H2: (a=1, h=1, eps=0.05) -> S >= 50% and F >= 50% across all 3 rules
    h2_rows = {}
    h2_ok = True
    for r in RULES:
        c = by_main[(1.0, 1.0, r)]
        s_inc = c["node_inclusion_pct"]["S"]
        f_inc = c["node_inclusion_pct"]["F"]
        ok = (s_inc >= 50.0 - 1e-9) and (f_inc >= 50.0 - 1e-9)
        h2_ok = h2_ok and ok
        h2_rows[r] = {
            "S_inc_pct": s_inc,
            "F_inc_pct": f_inc,
            "SOAF_unique_pct": c["unique_wins_pct"].get("SOAF", 0.0),
            "mean_phi4": c["mean_phi4"],
        }

    # H3: (a) at (0,1): A=0% all 3 rules and XOR {S,O,F} >= 80%; (b) at (1,1): XOR SOAF >= 50% and > AND, MAJ
    h3a_rows = {}
    h3a_ok = True
    for r in RULES:
        c = by_main[(0.0, 1.0, r)]
        a_inc = c["node_inclusion_pct"]["A"]
        sof_u = c["unique_wins_pct"].get("SOF", 0.0)
        h3a_rows[r] = {"A_inc_pct": a_inc, "SOF_unique_pct": sof_u}
        if a_inc != 0.0:
            h3a_ok = False
    if h3a_rows["XOR"]["SOF_unique_pct"] < 80.0 - 1e-9:
        h3a_ok = False

    xor_u4 = by_main[(1.0, 1.0, "XOR")]["unique_wins_pct"].get("SOAF", 0.0)
    and_u4 = by_main[(1.0, 1.0, "AND")]["unique_wins_pct"].get("SOAF", 0.0)
    maj_u4 = by_main[(1.0, 1.0, "MAJ")]["unique_wins_pct"].get("SOAF", 0.0)
    h3b_ok = (xor_u4 >= 50.0 - 1e-9) and (xor_u4 > and_u4) and (xor_u4 > maj_u4)
    h3_ok = h3a_ok and h3b_ok

    # H4: Main-grid mean Phi_4 strictly orders XOR > AND > MAJ and XOR/MAJ >= 3
    rule_means = {
        r: float(np.mean([c["mean_phi4"] for c in main_cells if c["rule"] == r]))
        for r in RULES
    }
    ratio_xm = (
        rule_means["XOR"] / rule_means["MAJ"]
        if rule_means["MAJ"] > 0.0
        else (float("inf") if rule_means["XOR"] > 0.0 else 0.0)
    )
    h4_ok = (rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"]) and (ratio_xm >= 3.0)

    # H5: All 9 noise curves decay monotonically to 0.0 at eps=0.50
    by_noise = {(c["a"], c["h"], c["rule"], c["eps"]): c for c in noise_cells}
    # Fill eps=0.05 from main_cells
    for a, h in NOISE_ANCHORS:
        for r in RULES:
            by_noise[(a, h, r, 0.05)] = by_main[(a, h, r)]
    monotonic_curves = 0
    zero_at_050 = 0
    curve_summaries = {}
    for a, h in NOISE_ANCHORS:
        for r in RULES:
            vals = [by_noise[(a, h, r, e)]["mean_max_phi"] for e in NOISE_EPS]
            mono = all(vals[i] >= vals[i + 1] - TIE_TOL for i in range(len(vals) - 1))
            z50 = abs(vals[-1]) <= TIE_TOL
            if mono:
                monotonic_curves += 1
            if z50:
                zero_at_050 += 1
            curve_summaries[f"({a},{h},{r})"] = {
                "values": vals,
                "monotonic": mono,
                "zero_at_050": z50,
            }
    h5_ok = (monotonic_curves == 9) and (zero_at_050 == 9)

    # H6: >= 6 reproduced PyPhi audit probes & PyPhi untouched on disk
    h6_ok = (audit["probes_reproduced"] >= 6) and (sha_before == sha_after)

    return {
        "H1": {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "details": h1_rows},
        "H2": {"verdict": "SUPPORTED" if h2_ok else "REFUTED", "details": h2_rows},
        "H3": {
            "verdict": "SUPPORTED" if h3_ok else "REFUTED",
            "details": {
                "a0_h1": h3a_rows,
                "a1_h1_SOAF_unique_pct": {"XOR": xor_u4, "AND": and_u4, "MAJ": maj_u4},
                "part_a": h3a_ok,
                "part_b": h3b_ok,
            },
        },
        "H4": {
            "verdict": "SUPPORTED" if h4_ok else "REFUTED",
            "details": {
                "main_grid_mean_phi4": rule_means,
                "xor_to_maj_ratio": None if np.isinf(ratio_xm) else ratio_xm,
            },
        },
        "H5": {
            "verdict": "SUPPORTED" if h5_ok else "REFUTED",
            "details": {
                "monotonic_curves": monotonic_curves,
                "zero_at_050": zero_at_050,
                "total_curves": 9,
                "curves": curve_summaries,
            },
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_ok else "REFUTED",
            "details": {
                "probes_reproduced": audit["probes_reproduced"],
                "probes_total": audit["probes_total"],
                "pyphi_sha256_unchanged": sha_before == sha_after,
            },
        },
    }


def run_quick(jobs: int) -> None:
    """Fast deterministic CI reproduction (< 45 s) verifying corners, controls, and PyPhi audit."""
    t0 = time.perf_counter()
    n_files_before, sha_before = pyphi_files_sha256()

    tasks = []
    for a, h in ((1.0, 0.0), (0.0, 1.0), (1.0, 1.0)):
        for r in RULES:
            tasks.append((a, h, r, 0.05, "quick_anchor"))
    for r in RULES:
        tasks.append((1.0, 1.0, r, 0.50, "quick_c3"))

    with ProcessPoolExecutor(max_workers=min(jobs, 2)) as ex:
        results = list(ex.map(_worker, tasks))

    by_key = {(c["a"], c["h"], c["rule"], c["eps"]): c for c in results}
    controls = run_controls()
    c3_pass = all(by_key[(1.0, 1.0, r, 0.50)]["mean_max_phi"] == 0.0 for r in RULES)
    audit = run_pyphi_audit(
        [c for c in results if c["eps"] == 0.05],
        controls["C2"],
        quick=True,
    )
    n_files_after, sha_after = pyphi_files_sha256()
    elapsed = time.perf_counter() - t0

    print(f"PYPHI_INTEGRITY files={n_files_after} unchanged={sha_before == sha_after}")
    print(f"C1_PASS={controls['C1']['pass']} C2_PASS={controls['C2']['pass']} C3_PASS={c3_pass}")
    for r in RULES:
        c10 = by_key[(1.0, 0.0, r, 0.05)]
        c01 = by_key[(0.0, 1.0, r, 0.05)]
        c11 = by_key[(1.0, 1.0, r, 0.05)]
        print(
            f"ANCHOR rule={r} "
            f"(1,0):OA={c10['unique_wins_pct'].get('OA', 0.0):.2f}% "
            f"(0,1):A={c01['node_inclusion_pct']['A']:.2f}% SOF={c01['unique_wins_pct'].get('SOF', 0.0):.2f}% "
            f"(1,1):S={c11['node_inclusion_pct']['S']:.2f}% F={c11['node_inclusion_pct']['F']:.2f}% "
            f"SOAF={c11['unique_wins_pct'].get('SOAF', 0.0):.2f}% phi4={c11['mean_phi4']:.6f}"
        )
    print(f"PYPHI_AUDIT reproduced={audit['probes_reproduced']}/{audit['probes_total']}")
    print(f"QUICK_OK elapsed={elapsed:.2f}s")


def run_full(jobs: int) -> None:
    t0 = time.perf_counter()
    n_files_before, sha_before = pyphi_files_sha256()

    tasks: list[tuple[float, float, str, float, str]] = []
    # Main grid: 75 cells
    for a in GRID_VALS:
        for h in GRID_VALS:
            for r in RULES:
                tasks.append((a, h, r, 0.05, "main"))
    # Noise sweep: 36 additional cells (eps != 0.05)
    for a, h in NOISE_ANCHORS:
        for r in RULES:
            for e in NOISE_EPS:
                if abs(e - 0.05) > 1e-12:
                    tasks.append((a, h, r, e, "noise"))
    # Deterministic corners: 12 cells
    for a, h in DET_CORNERS:
        for r in RULES:
            tasks.append((a, h, r, 0.0, "det"))

    with ProcessPoolExecutor(max_workers=min(jobs, 2)) as ex:
        all_results = list(ex.map(_worker, tasks))

    main_cells = [c for c in all_results if c["tag"] == "main"]
    noise_cells = [c for c in all_results if c["tag"] == "noise"]
    det_cells = [c for c in all_results if c["tag"] == "det"]

    controls = run_controls()
    c3_cells = [c for c in noise_cells if abs(c["eps"] - 0.50) < 1e-12]
    c3_pass = all(c["mean_max_phi"] == 0.0 and c["pos_states"] == 0 for c in c3_cells)
    controls["C3"] = {
        "pass": c3_pass,
        "cells_checked": len(c3_cells),
        "max_phi_across_c3": max(c["mean_max_phi"] for c in c3_cells),
    }

    audit = run_pyphi_audit(main_cells, controls["C2"], quick=False)
    n_files_after, sha_after = pyphi_files_sha256()

    hypotheses = evaluate_hypotheses(main_cells, noise_cells, audit, sha_before, sha_after)
    elapsed = time.perf_counter() - t0

    sweep_sia_calls = sum(c["sia_calls"] for c in all_results)
    total_neg_all = sum(c["neg_sia_count"] for c in all_results)
    min_raw_all = min(c["min_raw_phi"] for c in all_results)

    # Strip state_details from summary.json to keep it clean and compact
    def slim(c: dict[str, Any]) -> dict[str, Any]:
        return {k: v for k, v in c.items() if k != "state_details"}

    summary = {
        "study": "algorithmic_university_admissions_holistic_n4",
        "date": "2026-12-18",
        "elapsed_sec": elapsed,
        "environment": {
            "python": os.sys.executable,
            "pyphi_files": n_files_after,
            "pyphi_sha256_before": sha_before,
            "pyphi_sha256_after": sha_after,
            "pyphi_unchanged": sha_before == sha_after,
            "graphillion_stub_disclosed": True,
        },
        "scale": {
            "unique_sweep_cells": len(all_results),
            "main_grid_cells": len(main_cells),
            "noise_extra_cells": len(noise_cells),
            "det_corner_cells": len(det_cells),
            "sweep_sia_calls": sweep_sia_calls,
            "control_sia_calls": controls["C1"]["sia_calls"] + controls["C2"]["sia_calls"],
            "total_neg_sia_calls": total_neg_all,
            "min_raw_phi_all_sweeps": min_raw_all,
        },
        "controls": controls,
        "hypotheses": hypotheses,
        "main_grid": [slim(c) for c in main_cells],
        "noise_sweep_extra": [slim(c) for c in noise_cells],
        "det_corners": [slim(c) for c in det_cells],
    }

    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")

    print(f"FULL_DONE elapsed={elapsed:.2f}s cells={len(all_results)} sweep_sia={sweep_sia_calls}")
    print(f"CONTROLS C1={controls['C1']['pass']} C2={controls['C2']['pass']} C3={controls['C3']['pass']}")
    for hk, hv in hypotheses.items():
        print(f"{hk}: {hv['verdict']}")
    print(f"AUDIT: {audit['probes_reproduced']}/{audit['probes_total']} reproduced")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="Run fast CI subset (<45s)")
    ap.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    args = ap.parse_args()
    jobs = max(1, min(args.jobs, 2))
    if args.quick:
        run_quick(jobs)
    else:
        run_full(jobs)


if __name__ == "__main__":
    main()
