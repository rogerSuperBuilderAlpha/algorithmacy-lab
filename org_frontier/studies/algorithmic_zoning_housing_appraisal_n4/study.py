#!/usr/bin/env python3
"""Exact IIT-4.0 study of an Automated Valuation Model (AVM) & Mortgage Underwriting Triad (n = 4).

Nodes:
  0: B (Buyer / Homeowner)
  1: L (Local Human Appraiser)
  2: A (AVM / Automated Pricing Algorithm)
  3: M (Mortgage Lender / Underwriter)

Run full study:
  PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python -m \
    org_frontier.studies.algorithmic_zoning_housing_appraisal_n4.study --jobs 2

Run quick CI verification (<40s):
  PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python -m \
    org_frontier.studies.algorithmic_zoning_housing_appraisal_n4.study --quick
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import pathlib
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations

import numpy as np

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
import pyphi
from pyphi import convert, new_big_phi
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
pyphi.config.WELCOME_OFF = True

NODE_LABELS = ("B", "L", "A", "M")
RULES = ("AND", "XOR", "MAJ")
A_VALS = (0.0, 0.25, 0.50, 0.75, 1.0)
R_VALS = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_EPS_VALS = (0.01, 0.05, 0.15, 0.30, 0.50)
NON_SINGLETON_SUBSETS = tuple(
    sub for k in (2, 3, 4) for sub in combinations(range(4), k)
)
TIE_TOL = 1e-9

STUDY_DIR = pathlib.Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def pyphi_source_sha256() -> tuple[int, str]:
    pyphi_dir = pathlib.Path(pyphi.__file__).resolve().parent
    py_files = sorted(pyphi_dir.rglob("*.py"))
    h = hashlib.sha256()
    for p in py_files:
        rel = str(p.relative_to(pyphi_dir))
        h.update(rel.encode("utf-8") + b"\0" + p.read_bytes() + b"\0")
    return len(py_files), h.hexdigest()


def g2(rule: str, x: int, y: int, self_bit: int) -> int:
    if rule == "AND":
        return x & y
    if rule == "XOR":
        return x ^ y
    if rule == "MAJ":
        return 1 if (x + y + self_bit) >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def g3(rule: str, x: int, y: int, z: int) -> int:
    if rule == "AND":
        return x & y & z
    if rule == "XOR":
        return x ^ y ^ z
    if rule == "MAJ":
        return 1 if (x + y + z) >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    rule: str,
    a: float,
    r: float,
    eps: float = 0.05,
    decoupled: bool = False,
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 2D state-by-node (16, 4) TPM (little-endian state indexing) and exact CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx in range(16):
        B = idx & 1
        L = (idx >> 1) & 1
        A = (idx >> 2) & 1
        M = (idx >> 3) & 1
        if decoupled:
            # Control C1: {B, L} completely decoupled from {A, M}
            qB = float(L)
            qL = float(B)
            qA = float(M)
            qM = float(A)
        else:
            qB = (1.0 - a * (1.0 - r)) * g2(rule, L, M, B) + (a * (1.0 - r)) * M
            qL = (1.0 - a) * g2(rule, B, M, L) + (a * (1.0 - r)) * L + (a * r) * g2(rule, B, A, L)
            qA = (1.0 - a) * g2(rule, L, M, A) + (a * (1.0 - r)) * M + (a * r) * g2(rule, L, M, A)
            qM = (1.0 - a) * g2(rule, B, L, M) + (a * (1.0 - r)) * A + (a * r) * g3(rule, B, L, A)
        for i, q in enumerate((qB, qL, qA, qM)):
            tpm[idx, i] = (1.0 - 2.0 * eps) * q + eps

    cm = np.zeros((4, 4), dtype=int)
    for j in range(4):
        bit = 1 << j
        for i in range(4):
            max_diff = 0.0
            for idx in range(16):
                if (idx & bit) == 0:
                    diff = abs(tpm[idx | bit, i] - tpm[idx, i])
                    if diff > max_diff:
                        max_diff = diff
            if max_diff > 1e-12:
                cm[j, i] = 1
    return tpm, cm


def permute_tpm_and_cm(
    tpm: np.ndarray,
    cm: np.ndarray,
    perm: tuple[int, int, int, int],
) -> tuple[np.ndarray, np.ndarray]:
    """Permute node indices: new node k corresponds to old node perm[k]."""
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(16):
        old_idx = 0
        for new_k, old_j in enumerate(perm):
            if (new_idx >> new_k) & 1:
                old_idx |= 1 << old_j
        for new_i, old_i in enumerate(perm):
            new_tpm[new_idx, new_i] = tpm[old_idx, old_i]
    new_cm = np.zeros_like(cm)
    for new_j, old_j in enumerate(perm):
        for new_i, old_i in enumerate(perm):
            new_cm[new_j, new_i] = cm[old_j, old_i]
    return new_tpm, new_cm


def subset_label(sub: tuple[int, ...], labels: tuple[str, ...] = NODE_LABELS) -> str:
    return "{" + ",".join(labels[i] for i in sub) + "}"


def eval_system(task: dict) -> dict:
    """Evaluate all 16 states × 11 non-singleton subsets for one system."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.WELCOME_OFF = True

    section = task["section"]
    rule = task["rule"]
    a = float(task["a"])
    r = float(task["r"])
    eps = float(task["eps"])
    decoupled = bool(task.get("decoupled", False))
    perm = task.get("perm")

    tpm, cm = build_tpm_and_cm(rule, a, r, eps=eps, decoupled=decoupled)
    labels = NODE_LABELS
    if perm is not None:
        perm = tuple(perm)
        tpm, cm = permute_tpm_and_cm(tpm, cm, perm)
        labels = tuple(NODE_LABELS[i] for i in perm)

    net = pyphi.Network(tpm, cm=cm, node_labels=labels)

    phi4_raw_list: list[float] = []
    phi4_clamped_list: list[float] = []
    win_phi_list: list[float] = []
    n_neg_sia = 0
    min_sia_raw = 0.0
    neg_examples: list[dict] = []
    n_pos_states = 0
    n_ties = 0
    win_AM_unique = 0
    win_BLAM_unique = 0
    win_BLM_unique = 0
    win_BL_unique = 0
    inc_counts = {lbl: 0 for lbl in NODE_LABELS}
    winner_hist: dict[str, int] = {}
    state_records: list[dict] = []

    for idx in range(16):
        state = tuple((idx >> i) & 1 for i in range(4))
        sub_phis: dict[tuple[int, ...], float] = {}
        sub_raws: dict[tuple[int, ...], float] = {}
        for sub in NON_SINGLETON_SUBSETS:
            try:
                subsys = pyphi.Subsystem(net, state, nodes=sub)
                s = new_big_phi.sia(subsys)
                raw = float(s.phi)
            except pyphi.exceptions.StateUnreachableError:
                raw = 0.0
            if raw < 0.0:
                n_neg_sia += 1
                if raw < min_sia_raw:
                    min_sia_raw = raw
                if len(neg_examples) < 3:
                    neg_examples.append({
                        "section": section,
                        "rule": rule,
                        "a": a,
                        "r": r,
                        "eps": eps,
                        "state": list(state),
                        "subset": [labels[i] for i in sub],
                        "raw_phi": raw,
                    })
            sub_raws[sub] = raw
            sub_phis[sub] = max(0.0, raw)

        phi4_raw = sub_raws[(0, 1, 2, 3)]
        phi4_clamped = sub_phis[(0, 1, 2, 3)]
        phi4_raw_list.append(phi4_raw)
        phi4_clamped_list.append(phi4_clamped)

        best_phi = max(sub_phis.values())
        win_phi_list.append(best_phi)

        if best_phi > TIE_TOL:
            n_pos_states += 1
            winners = [sub for sub, val in sub_phis.items() if best_phi - val <= TIE_TOL]
            if len(winners) > 1:
                n_ties += 1
            # Map back to canonical node names (B, L, A, M)
            winner_sets = [frozenset(labels[i] for i in sub) for sub in winners]
            union_nodes = set().union(*winner_sets)
            for lbl in union_nodes:
                inc_counts[lbl] += 1
            if len(winners) == 1:
                ws = winner_sets[0]
                if ws == frozenset({"A", "M"}):
                    win_AM_unique += 1
                elif ws == frozenset({"B", "L", "A", "M"}):
                    win_BLAM_unique += 1
                elif ws == frozenset({"B", "L", "M"}):
                    win_BLM_unique += 1
                elif ws == frozenset({"B", "L"}):
                    win_BL_unique += 1
                lbl_str = "{" + ",".join(sorted(ws, key=NODE_LABELS.index)) + "}"
            else:
                lbl_str = "TIE:" + "|".join(
                    sorted("{" + ",".join(sorted(ws, key=NODE_LABELS.index)) + "}" for ws in winner_sets)
                )
            winner_hist[lbl_str] = winner_hist.get(lbl_str, 0) + 1
            state_records.append({
                "state": list(state),
                "phi4": phi4_clamped,
                "best_phi": best_phi,
                "winners": [sorted(ws, key=NODE_LABELS.index) for ws in winner_sets],
            })
        else:
            state_records.append({
                "state": list(state),
                "phi4": phi4_clamped,
                "best_phi": 0.0,
                "winners": [],
            })

    denom = n_pos_states if n_pos_states > 0 else 1
    top_winner = max(winner_hist.items(), key=lambda kv: kv[1])[0] if winner_hist else "NONE"

    return {
        "section": section,
        "rule": rule,
        "a": a,
        "r": r,
        "eps": eps,
        "n_states": 16,
        "n_pos_states": n_pos_states,
        "mean_phi4_clamped": float(np.mean(phi4_clamped_list)),
        "mean_phi4_raw": float(np.mean(phi4_raw_list)),
        "max_phi4_clamped": float(np.max(phi4_clamped_list)),
        "min_phi4_raw": float(np.min(phi4_raw_list)),
        "n_neg_sia": n_neg_sia,
        "min_sia_raw": min_sia_raw,
        "neg_examples": neg_examples,
        "n_ties": n_ties,
        "win_AM_unique_frac": win_AM_unique / denom if n_pos_states > 0 else 0.0,
        "win_BLAM_unique_frac": win_BLAM_unique / denom if n_pos_states > 0 else 0.0,
        "win_BLM_unique_frac": win_BLM_unique / denom if n_pos_states > 0 else 0.0,
        "win_BL_unique_frac": win_BL_unique / denom if n_pos_states > 0 else 0.0,
        "inc_B_frac": inc_counts["B"] / denom if n_pos_states > 0 else 0.0,
        "inc_L_frac": inc_counts["L"] / denom if n_pos_states > 0 else 0.0,
        "inc_A_frac": inc_counts["A"] / denom if n_pos_states > 0 else 0.0,
        "inc_M_frac": inc_counts["M"] / denom if n_pos_states > 0 else 0.0,
        "top_winner_label": top_winner,
        "mean_win_phi": float(np.mean(win_phi_list)),
        "winner_hist": winner_hist,
        "state_records": state_records,
        "sia_calls": 16 * len(NON_SINGLETON_SUBSETS),
    }


def run_pyphi_audit(main_rows: list[dict]) -> dict:
    """Actively reproduce upstream PyPhi 4.0 issues directly on housing-appraisal networks."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.WELCOME_OFF = True

    issues: list[dict] = []

    # 1. Negative sia.phi values across main grid
    total_neg = sum(row["n_neg_sia"] for row in main_rows)
    min_neg = min((row["min_sia_raw"] for row in main_rows), default=0.0)
    neg_cells = sum(1 for row in main_rows if row["n_neg_sia"] > 0)
    sample_neg = next((ex for row in main_rows for ex in row["neg_examples"]), None)
    issues.append({
        "id": "PYPHI-HA-01",
        "title": "new_big_phi.sia() returns negative phi values on valid non-singleton subsystems",
        "severity": "medium",
        "reproduced": total_neg > 0,
        "location": "pyphi/new_big_phi/__init__.py:297-413",
        "evidence": {
            "total_negative_sia_calls_main_grid": total_neg,
            "main_grid_cells_affected": neg_cells,
            "min_raw_phi": min_neg,
            "sample": sample_neg,
        },
        "reproducer": (
            "Compute new_big_phi.sia() across the 75-cell main grid at eps=0.05; "
            "s.phi < 0 occurs when partitioned phi_s exceeds unpartitioned phi_s."
        ),
    })

    # 2. sbn2sbs -> sbs2sbn round-trip floating-point drift causes infer_cm() false edges
    mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    sample_rt = None
    for rule in RULES:
        for a in A_VALS:
            for r in R_VALS:
                tpm, cm_true = build_tpm_and_cm(rule, a, r, eps=0.05)
                sbs = convert.sbn2sbs(tpm)
                tpm_rt = convert.to_2dimensional(convert.sbs2sbn(sbs))
                drift = float(np.max(np.abs(tpm_rt - tpm)))
                if drift > max_rt_drift:
                    max_rt_drift = drift
                cm_rt = ExplicitTPM(tpm_rt).infer_cm()
                false_edges = int(np.sum((cm_rt == 1) & (cm_true == 0)))
                if false_edges > 0:
                    mutated_nets += 1
                    total_false_edges += false_edges
                    if sample_rt is None:
                        sample_rt = {
                            "rule": rule,
                            "a": a,
                            "r": r,
                            "max_drift": drift,
                            "true_edges": int(cm_true.sum()),
                            "inferred_rt_edges": int(cm_rt.sum()),
                            "false_edges": false_edges,
                        }
    issues.append({
        "id": "PYPHI-HA-02",
        "title": "sbn2sbs -> sbs2sbn round-trip floating-point drift injects false edges in ExplicitTPM.infer_cm()",
        "severity": "high",
        "reproduced": total_false_edges > 0,
        "location": "pyphi/convert.py:218-391; pyphi/tpm.py:478-488",
        "evidence": {
            "networks_tested": 75,
            "networks_mutated": mutated_nets,
            "total_false_edges_injected": total_false_edges,
            "max_roundtrip_abs_drift": max_rt_drift,
            "sample": sample_rt,
        },
        "reproducer": (
            "tpm_rt = pyphi.convert.sbs2sbn(pyphi.convert.sbn2sbs(tpm)); "
            "ExplicitTPM(tpm_rt).infer_cm() returns extra 1s where exact cm has 0s."
        ),
    })

    # 3. ExplicitTPM.conditionally_independent() raises ValueError on valid 2D SBN (16, 4) TPM
    ci_error = None
    tpm_sample, _ = build_tpm_and_cm("XOR", 1.0, 1.0, eps=0.05)
    try:
        ExplicitTPM(tpm_sample).conditionally_independent()
    except Exception as exc:
        ci_error = f"{type(exc).__name__}: {exc}"
    issues.append({
        "id": "PYPHI-HA-03",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPMs",
        "severity": "medium",
        "reproduced": ci_error is not None,
        "location": "pyphi/tpm.py:329-347",
        "evidence": {
            "tpm_shape": list(tpm_sample.shape),
            "exception": ci_error,
        },
        "reproducer": (
            "ExplicitTPM(tpm_2d_16x4).conditionally_independent() raises ValueError "
            "instead of returning True or handling 2D state-by-node form."
        ),
    })

    # 4. cm=None slowdown and phi drift on sparse (a=1, r=0) and (a=0, r=0) networks
    cm_none_checks = []
    for rule, a, r in [("XOR", 1.0, 0.0), ("AND", 1.0, 0.0), ("MAJ", 0.0, 0.0)]:
        tpm, cm = build_tpm_and_cm(rule, a, r, eps=0.05)
        net_cm = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
        states_test = [(0, 0, 0, 0), (1, 0, 1, 0), (1, 1, 1, 1), (0, 1, 0, 1)]

        t0 = time.perf_counter()
        phis_cm = [float(new_big_phi.sia(pyphi.Subsystem(net_cm, st)).phi) for st in states_test]
        dt_cm = time.perf_counter() - t0

        t0 = time.perf_counter()
        phis_none = [float(new_big_phi.sia(pyphi.Subsystem(net_none, st)).phi) for st in states_test]
        dt_none = time.perf_counter() - t0

        max_diff = max(abs(x - y) for x, y in zip(phis_cm, phis_none))
        cm_none_checks.append({
            "rule": rule,
            "a": a,
            "r": r,
            "time_explicit_cm_s": round(dt_cm, 5),
            "time_cm_none_s": round(dt_none, 5),
            "slowdown_factor": round(dt_none / max(dt_cm, 1e-9), 2),
            "max_abs_phi_diff": max_diff,
        })
    max_cm_none_slowdown = max(c["slowdown_factor"] for c in cm_none_checks)
    max_cm_none_diff = max(c["max_abs_phi_diff"] for c in cm_none_checks)
    issues.append({
        "id": "PYPHI-HA-04",
        "title": "Network(tpm, cm=None) assumes all-to-all connectivity, causing large slowdowns on sparse networks",
        "severity": "high",
        "reproduced": max_cm_none_slowdown > 2.0 or max_cm_none_diff > 1e-6,
        "location": "pyphi/network.py:58-75",
        "evidence": {
            "max_slowdown_factor": max_cm_none_slowdown,
            "max_abs_phi_diff": max_cm_none_diff,
            "checks": cm_none_checks,
        },
        "reproducer": (
            "Compare pyphi.Network(tpm, cm=exact_cm) vs pyphi.Network(tpm, cm=None) on "
            "sparse (a=1.0, r=0.0) housing-appraisal TPMs."
        ),
    })

    # 5. Near-zero ghost-edge (1e-9) slowdown on sparse (a=1, r=0) XOR network
    tpm_sparse, cm_sparse = build_tpm_and_cm("XOR", 1.0, 0.0, eps=0.05)
    tpm_ghost = tpm_sparse.copy()
    # Add 1e-9 perturbation from every node to every node so infer_cm() sees a dense 4x4 CM
    for idx in range(16):
        parity = bin(idx).count("1") % 2
        tpm_ghost[idx, :] = np.clip(tpm_ghost[idx, :] + (1e-9 if parity else -1e-9), 0.0, 1.0)
    cm_ghost = ExplicitTPM(tpm_ghost).infer_cm()
    net_clean = pyphi.Network(tpm_sparse, cm=cm_sparse, node_labels=NODE_LABELS)
    net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
    test_st = (1, 0, 1, 0)
    t0 = time.perf_counter()
    phi_clean = float(new_big_phi.sia(pyphi.Subsystem(net_clean, test_st)).phi)
    dt_clean = time.perf_counter() - t0
    t0 = time.perf_counter()
    phi_ghost = float(new_big_phi.sia(pyphi.Subsystem(net_ghost, test_st)).phi)
    dt_ghost = time.perf_counter() - t0
    ghost_slowdown = round(dt_ghost / max(dt_clean, 1e-9), 2)
    issues.append({
        "id": "PYPHI-HA-05",
        "title": "Near-zero 1e-9 ghost edges defeat sparse CM pruning and cause severe sia() slowdown",
        "severity": "high",
        "reproduced": ghost_slowdown > 5.0,
        "location": "pyphi/tpm.py:478-488; pyphi/new_big_phi/__init__.py:297-413",
        "evidence": {
            "clean_edges": int(cm_sparse.sum()),
            "ghost_edges": int(cm_ghost.sum()),
            "clean_time_s": round(dt_clean, 5),
            "ghost_time_s": round(dt_ghost, 5),
            "slowdown_factor": ghost_slowdown,
            "phi_clean": phi_clean,
            "phi_ghost": phi_ghost,
        },
        "reproducer": (
            "Perturb sparse (a=1, r=0, XOR) TPM by +/-1e-9; infer_cm() promotes all 16 edges "
            "to 1 and slows sia() dramatically with negligible physical change."
        ),
    })

    # 6. PRECISION=6 vs PRECISION=13 numerical drift / sign flips on asymmetric near-zero edge network
    # Test on (a=0.75, r=0.25) and ghost-edge networks
    prec_diffs = []
    orig_prec = pyphi.config.PRECISION
    try:
        for label, tpm_p, cm_p in [
            ("ghost_a1_r0_XOR", tpm_ghost, cm_ghost),
            ("asym_a075_r025_AND", *build_tpm_and_cm("AND", 0.75, 0.25, eps=0.05)),
            ("asym_a025_r075_MAJ", *build_tpm_and_cm("MAJ", 0.25, 0.75, eps=0.05)),
        ]:
            net_p = pyphi.Network(tpm_p, cm=cm_p, node_labels=NODE_LABELS)
            for st in [(0, 0, 0, 0), (1, 0, 1, 0), (1, 1, 0, 1), (1, 1, 1, 1)]:
                pyphi.config.PRECISION = 6
                p6 = float(new_big_phi.sia(pyphi.Subsystem(net_p, st)).phi)
                pyphi.config.PRECISION = 13
                p13 = float(new_big_phi.sia(pyphi.Subsystem(net_p, st)).phi)
                diff = abs(p6 - p13)
                sign_flip = (p6 > 0) != (p13 > 0)
                if diff > 1e-6 or sign_flip:
                    prec_diffs.append({
                        "case": label,
                        "state": list(st),
                        "phi_prec6": p6,
                        "phi_prec13": p13,
                        "abs_diff": diff,
                        "sign_flip": sign_flip,
                    })
    finally:
        pyphi.config.PRECISION = orig_prec
    max_prec_diff = max((d["abs_diff"] for d in prec_diffs), default=0.0)
    n_sign_flips = sum(1 for d in prec_diffs if d["sign_flip"])
    issues.append({
        "id": "PYPHI-HA-06",
        "title": "Default PRECISION=6 diverges from PRECISION=13 on asymmetric/ghost-edge networks",
        "severity": "high" if max_prec_diff > 1e-3 or n_sign_flips > 0 else "low",
        "reproduced": len(prec_diffs) > 0,
        "location": "pyphi/conf.py; pyphi/new_big_phi/__init__.py:297-413",
        "evidence": {
            "divergent_cases": len(prec_diffs),
            "sign_flips": n_sign_flips,
            "max_abs_diff": max_prec_diff,
            "samples": prec_diffs[:4],
        },
        "reproducer": (
            "Toggle pyphi.config.PRECISION between 6 and 13 on ghost-edge and asymmetric "
            "housing-appraisal networks and compare sia().phi."
        ),
    })

    # 7. maximal_complex() singleton selection & relabeling tie-break bias
    singleton_wins = []
    relabel_flips = []
    null_struct_hits = []
    perm_rev = (3, 2, 1, 0)
    for rule in RULES:
        tpm_mc, cm_mc = build_tpm_and_cm(rule, 1.0, 1.0, eps=0.05)
        net_mc = pyphi.Network(tpm_mc, cm=cm_mc, node_labels=NODE_LABELS)
        tpm_rev, cm_rev = permute_tpm_and_cm(tpm_mc, cm_mc, perm_rev)
        labels_rev = tuple(NODE_LABELS[i] for i in perm_rev)
        net_rev = pyphi.Network(tpm_rev, cm=cm_rev, node_labels=labels_rev)
        for idx in range(16):
            st = tuple((idx >> i) & 1 for i in range(4))
            st_rev = tuple(st[i] for i in perm_rev)
            mc = new_big_phi.maximal_complex(net_mc, st)
            mc_rev = new_big_phi.maximal_complex(net_rev, st_rev)
            nodes_orig = getattr(mc, "node_indices", None)
            nodes_rev = getattr(mc_rev, "node_indices", None)
            if nodes_orig is None or nodes_rev is None:
                null_struct_hits.append({
                    "rule": rule,
                    "state": list(st),
                    "orig_type": type(mc).__name__,
                    "rev_type": type(mc_rev).__name__,
                })
                continue
            win_orig = frozenset(NODE_LABELS[i] for i in nodes_orig)
            win_rev = frozenset(labels_rev[i] for i in nodes_rev)
            if len(win_orig) == 1 and float(mc.phi) > 0:
                singleton_wins.append({
                    "rule": rule,
                    "state": list(st),
                    "node": sorted(win_orig),
                    "phi": float(mc.phi),
                })
            if float(mc.phi) > 1e-9 and win_orig != win_rev:
                relabel_flips.append({
                    "rule": rule,
                    "state": list(st),
                    "orig_winner": sorted(win_orig, key=NODE_LABELS.index),
                    "rev_winner": sorted(win_rev, key=NODE_LABELS.index),
                    "phi_orig": float(mc.phi),
                    "phi_rev": float(mc_rev.phi),
                })
    issues.append({
        "id": "PYPHI-HA-07",
        "title": "maximal_complex() selects single-node complexes and/or flips tied winners under node relabeling",
        "severity": "medium",
        "reproduced": len(singleton_wins) > 0 or len(relabel_flips) > 0,
        "location": "pyphi/new_big_phi/__init__.py:578-582",
        "evidence": {
            "singleton_wins_count": len(singleton_wins),
            "relabel_flips_count": len(relabel_flips),
            "singleton_samples": singleton_wins[:3],
            "relabel_flip_samples": relabel_flips[:3],
        },
        "reproducer": (
            "Run pyphi.new_big_phi.maximal_complex() on (a=1.0, r=1.0) across AND/XOR/MAJ "
            "and compare against node-reversed network (M, A, L, B)."
        ),
    })

    # 8. maximal_complex() returns NullPhiStructure lacking .subsystem on zero-phi states
    issues.append({
        "id": "PYPHI-HA-08",
        "title": "maximal_complex() returns NullPhiStructure (incompatible type lacking .node_indices) instead of SystemIrreducibilityAnalysis on zero-phi states",
        "severity": "medium",
        "reproduced": len(null_struct_hits) > 0,
        "location": "pyphi/new_big_phi/__init__.py:459,578-582",
        "evidence": {
            "null_structure_count": len(null_struct_hits),
            "samples": null_struct_hits[:3],
        },
        "reproducer": (
            "Call pyphi.new_big_phi.maximal_complex(net, state) on a zero-phi state of (a=1.0, r=1.0); "
            "accessing .node_indices raises AttributeError on NullPhiStructure (whereas positive states return SystemIrreducibilityAnalysis with .node_indices)."
        ),
    })

    reproduced_count = sum(1 for item in issues if item["reproduced"])
    return {
        "pyphi_pinned_commit": "b78d0e342",
        "total_checks": len(issues),
        "reproduced_count": reproduced_count,
        "issues": issues,
    }


def evaluate_hypotheses(
    main_rows: list[dict],
    noise_rows: list[dict],
    audit: dict,
) -> dict:
    by_key = {(r["rule"], r["a"], r["r"]): r for r in main_rows}

    # H1: At (a=1.0, r=0.0), {A,M} unique winner on 100% of positive states across all 3 rules,
    # and inc_L == 0.0 and inc_B == 0.0
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        row = by_key[(rule, 1.0, 0.0)]
        ok = (
            row["n_pos_states"] > 0
            and abs(row["win_AM_unique_frac"] - 1.0) < 1e-12
            and row["inc_L_frac"] == 0.0
            and row["inc_B_frac"] == 0.0
        )
        h1_ok = h1_ok and ok
        h1_details[rule] = {
            "n_pos_states": row["n_pos_states"],
            "win_AM_unique_frac": row["win_AM_unique_frac"],
            "inc_B_frac": row["inc_B_frac"],
            "inc_L_frac": row["inc_L_frac"],
            "passed": ok,
        }

    # H2: At (a=1.0, r=1.0), B and L inclusion > 0.50 in every rule,
    # XOR unique 4-node wins > 0.25, MAJ unique 4-node wins < 0.25
    h2_details = {}
    h2_bl_ok = True
    for rule in RULES:
        row = by_key[(rule, 1.0, 1.0)]
        bl_ok = row["inc_B_frac"] > 0.50 and row["inc_L_frac"] > 0.50
        h2_bl_ok = h2_bl_ok and bl_ok
        h2_details[rule] = {
            "n_pos_states": row["n_pos_states"],
            "inc_B_frac": row["inc_B_frac"],
            "inc_L_frac": row["inc_L_frac"],
            "win_BLAM_unique_frac": row["win_BLAM_unique_frac"],
            "top_winner": row["top_winner_label"],
        }
    xor_4 = by_key[("XOR", 1.0, 1.0)]["win_BLAM_unique_frac"]
    maj_4 = by_key[("MAJ", 1.0, 1.0)]["win_BLAM_unique_frac"]
    h2_ok = h2_bl_ok and (xor_4 > 0.25) and (maj_4 < 0.25)

    # H3: Mean clamped Phi_4 across 75-cell main grid: XOR > AND > MAJ
    rule_means = {
        rule: float(np.mean([r["mean_phi4_clamped"] for r in main_rows if r["rule"] == rule]))
        for rule in RULES
    }
    h3_ok = rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"]

    # H4: Along r=0.0, L inclusion is monotonically non-increasing in a across all 3 rules
    h4_details = {}
    h4_ok = True
    for rule in RULES:
        seq = [by_key[(rule, a, 0.0)]["inc_L_frac"] for a in A_VALS]
        mono = all(seq[i] >= seq[i + 1] - 1e-12 for i in range(len(seq) - 1))
        h4_ok = h4_ok and mono
        h4_details[rule] = {"inc_L_by_a": dict(zip([str(a) for a in A_VALS], seq)), "monotonic": mono}

    # H5: Noise sweep eps in {0.01, 0.05, 0.15, 0.30, 0.50} at (1.0, 1.0) and (0.50, 0.50)
    noise_by_key = {(r["rule"], r["a"], r["r"], r["eps"]): r for r in noise_rows}
    h5_details = {}
    h5_ok = True
    for a, r in [(1.0, 1.0), (0.50, 0.50)]:
        for rule in RULES:
            seq = [noise_by_key[(rule, a, r, e)]["mean_phi4_clamped"] for e in NOISE_EPS_VALS]
            mono = all(seq[i] >= seq[i + 1] - 1e-12 for i in range(len(seq) - 1))
            zero_at_half = seq[-1] == 0.0
            strict_drop = (seq[0] == 0.0) or all(seq[k] < seq[0] for k in (2, 3, 4))
            ok = mono and zero_at_half and strict_drop
            h5_ok = h5_ok and ok
            h5_details[f"{rule}_a{a}_r{r}"] = {
                "mean_phi4_by_eps": dict(zip([str(e) for e in NOISE_EPS_VALS], seq)),
                "monotonic": mono,
                "zero_at_0.50": zero_at_half,
                "strict_drop_ge_0.15": strict_drop,
                "passed": ok,
            }

    # H6: >= 5 distinct upstream PyPhi 4.0 issues reproduced
    h6_ok = audit["reproduced_count"] >= 5

    return {
        "H1": {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "details": h1_details},
        "H2": {
            "verdict": "SUPPORTED" if h2_ok else "REFUTED",
            "details": {
                "by_rule": h2_details,
                "xor_unique_4node": xor_4,
                "maj_unique_4node": maj_4,
                "bl_gt_50pct_all_rules": h2_bl_ok,
            },
        },
        "H3": {"verdict": "SUPPORTED" if h3_ok else "REFUTED", "details": {"mean_phi4_clamped": rule_means}},
        "H4": {"verdict": "SUPPORTED" if h4_ok else "REFUTED", "details": h4_details},
        "H5": {"verdict": "SUPPORTED" if h5_ok else "REFUTED", "details": h5_details},
        "H6": {
            "verdict": "SUPPORTED" if h6_ok else "REFUTED",
            "details": {
                "reproduced_count": audit["reproduced_count"],
                "total_checks": audit["total_checks"],
            },
        },
    }


def run_quick() -> None:
    t0 = time.perf_counter()
    tasks = []
    for rule in RULES:
        for a, r in [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0)]:
            tasks.append({"section": "quick_corner", "rule": rule, "a": a, "r": r, "eps": 0.05})
    tasks.append({"section": "C1", "rule": "AND", "a": 0.0, "r": 0.0, "eps": 0.05, "decoupled": True})
    tasks.append({"section": "C3", "rule": "AND", "a": 1.0, "r": 1.0, "eps": 0.50})

    with ProcessPoolExecutor(max_workers=2) as ex:
        rows = list(ex.map(eval_system, tasks))

    for row in rows:
        print(
            f"{row['section']} rule={row['rule']} a={row['a']:.2f} r={row['r']:.2f} eps={row['eps']:.2f} "
            f"phi4={row['mean_phi4_clamped']:.6f} AM={row['win_AM_unique_frac']:.4f} "
            f"BLAM={row['win_BLAM_unique_frac']:.4f} incB={row['inc_B_frac']:.4f} incL={row['inc_L_frac']:.4f}"
        )
    dt = time.perf_counter() - t0
    print(f"QUICK_OK systems={len(rows)} elapsed_s={dt:.2f}")


def run_full(jobs: int) -> None:
    t0 = time.perf_counter()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    n_py_before, sha_before = pyphi_source_sha256()

    tasks: list[dict] = []
    # 75 main-grid cells
    for rule in RULES:
        for a in A_VALS:
            for r in R_VALS:
                tasks.append({"section": "main", "rule": rule, "a": a, "r": r, "eps": 0.05})

    # Noise sweep (24 non-0.05 cells; eps=0.05 reused from main)
    for a, r in [(1.0, 1.0), (0.50, 0.50)]:
        for rule in RULES:
            for eps in NOISE_EPS_VALS:
                if eps == 0.05:
                    continue
                tasks.append({"section": "noise_sweep", "rule": rule, "a": a, "r": r, "eps": eps})

    # Deterministic anchors (eps=0.0 at 3 corners × 3 rules = 9)
    for rule in RULES:
        for a, r in [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0)]:
            tasks.append({"section": "deterministic_anchor", "rule": rule, "a": a, "r": r, "eps": 0.0})

    # Control C1: decoupled {B,L} | {A,M} across 3 rules
    for rule in RULES:
        tasks.append({"section": "C1_decoupled", "rule": rule, "a": 0.0, "r": 0.0, "eps": 0.05, "decoupled": True})

    # Control C2: node relabeling (3, 2, 1, 0) on (0.50, 0.50) and (1.0, 1.0) across 3 rules (6 systems)
    perm_rev = (3, 2, 1, 0)
    for a, r in [(0.50, 0.50), (1.0, 1.0)]:
        for rule in RULES:
            tasks.append({"section": "C2_relabel", "rule": rule, "a": a, "r": r, "eps": 0.05, "perm": perm_rev})

    # Control C3: eps=0.50 collapse across 3 rules (reuse from noise_sweep at (1.0,1.0) or explicit)
    for rule in RULES:
        tasks.append({"section": "C3_eps050", "rule": rule, "a": 0.0, "r": 0.0, "eps": 0.50})

    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            all_rows = list(ex.map(eval_system, tasks))
    else:
        all_rows = [eval_system(t) for t in tasks]

    main_rows = [row for row in all_rows if row["section"] == "main"]
    noise_extra = [row for row in all_rows if row["section"] == "noise_sweep"]
    # Assemble full 30-cell noise sweep including eps=0.05 from main
    noise_rows = list(noise_extra)
    for row in main_rows:
        if (row["a"], row["r"]) in ((1.0, 1.0), (0.50, 0.50)):
            noise_rows.append(row)

    det_rows = [row for row in all_rows if row["section"] == "deterministic_anchor"]
    c1_rows = [row for row in all_rows if row["section"] == "C1_decoupled"]
    c2_rows = [row for row in all_rows if row["section"] == "C2_relabel"]
    c3_rows = [row for row in all_rows if row["section"] == "C3_eps050"]

    # Evaluate controls
    c1_max_phi4 = max(row["max_phi4_clamped"] for row in c1_rows)
    c1_pass = c1_max_phi4 == 0.0

    main_by_key = {(r["rule"], r["a"], r["r"]): r for r in main_rows}
    c2_max_phi4_diff = 0.0
    c2_max_win_diff = 0.0
    c2_pos_states_checked = 0
    for row_rev in c2_rows:
        orig = main_by_key[(row_rev["rule"], row_rev["a"], row_rev["r"])]
        orig_by_st = {tuple(rec["state"]): rec for rec in orig["state_records"]}
        for rec_rev in row_rev["state_records"]:
            st_rev = tuple(rec_rev["state"])
            st_orig = tuple(st_rev[i] for i in perm_rev)  # self-inverse permutation
            rec_orig = orig_by_st[st_orig]
            if rec_orig["best_phi"] > TIE_TOL or rec_rev["best_phi"] > TIE_TOL:
                c2_pos_states_checked += 1
                c2_max_phi4_diff = max(c2_max_phi4_diff, abs(rec_orig["phi4"] - rec_rev["phi4"]))
                c2_max_win_diff = max(c2_max_win_diff, abs(rec_orig["best_phi"] - rec_rev["best_phi"]))
    c2_pass = c2_max_phi4_diff < 1e-6 and c2_max_win_diff < 1e-6

    c3_max_phi4 = max(row["max_phi4_clamped"] for row in c3_rows)
    c3_pass = c3_max_phi4 == 0.0

    controls = {
        "C1_decoupled_BL": {"passed": c1_pass, "max_phi4": c1_max_phi4, "n_systems": len(c1_rows)},
        "C2_relabeling_invariance": {
            "passed": c2_pass,
            "pos_states_checked": c2_pos_states_checked,
            "max_abs_phi4_diff": c2_max_phi4_diff,
            "max_abs_win_phi_diff": c2_max_win_diff,
            "n_systems": len(c2_rows),
        },
        "C3_eps050_collapse": {"passed": c3_pass, "max_phi4": c3_max_phi4, "n_systems": len(c3_rows)},
    }

    # Run PyPhi 4.0 upstream issue audit
    audit = run_pyphi_audit(main_rows)
    hypotheses = evaluate_hypotheses(main_rows, noise_rows, audit)

    n_py_after, sha_after = pyphi_source_sha256()
    elapsed_s = time.perf_counter() - t0
    total_sia_calls = sum(row["sia_calls"] for row in all_rows)

    # Write results/grid_results.csv
    csv_fields = [
        "section", "rule", "a", "r", "eps", "n_states", "n_pos_states",
        "mean_phi4_clamped", "mean_phi4_raw", "max_phi4_clamped", "min_phi4_raw",
        "n_neg_sia", "n_ties",
        "win_AM_unique_frac", "win_BLAM_unique_frac", "win_BLM_unique_frac", "win_BL_unique_frac",
        "inc_B_frac", "inc_L_frac", "inc_A_frac", "inc_M_frac",
        "top_winner_label", "mean_win_phi",
    ]
    with open(RESULTS_DIR / "grid_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields)
        writer.writeheader()
        for row in all_rows:
            writer.writerow({k: row[k] for k in csv_fields})

    # Write results/pyphi_audit.json
    with open(RESULTS_DIR / "pyphi_audit.json", "w", encoding="utf-8") as f:
        json.dump(audit, f, indent=2)

    # Write results/summary.json
    rule_summary = {}
    for rule in RULES:
        rs = [row for row in main_rows if row["rule"] == rule]
        rule_summary[rule] = {
            "mean_phi4_clamped": float(np.mean([x["mean_phi4_clamped"] for x in rs])),
            "mean_phi4_raw": float(np.mean([x["mean_phi4_raw"] for x in rs])),
            "max_phi4_clamped": float(np.max([x["max_phi4_clamped"] for x in rs])),
            "mean_inc_B": float(np.mean([x["inc_B_frac"] for x in rs])),
            "mean_inc_L": float(np.mean([x["inc_L_frac"] for x in rs])),
            "mean_inc_A": float(np.mean([x["inc_A_frac"] for x in rs])),
            "mean_inc_M": float(np.mean([x["inc_M_frac"] for x in rs])),
            "mean_win_AM_unique": float(np.mean([x["win_AM_unique_frac"] for x in rs])),
            "mean_win_BLAM_unique": float(np.mean([x["win_BLAM_unique_frac"] for x in rs])),
            "total_neg_sia": int(sum(x["n_neg_sia"] for x in rs)),
            "total_ties": int(sum(x["n_ties"] for x in rs)),
        }

    corner_summary = {}
    for rule in RULES:
        for a, r in [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0)]:
            row = main_by_key[(rule, a, r)]
            corner_summary[f"{rule}_a{a}_r{r}"] = {
                "n_pos_states": row["n_pos_states"],
                "mean_phi4_clamped": row["mean_phi4_clamped"],
                "win_AM_unique_frac": row["win_AM_unique_frac"],
                "win_BLAM_unique_frac": row["win_BLAM_unique_frac"],
                "win_BLM_unique_frac": row["win_BLM_unique_frac"],
                "win_BL_unique_frac": row["win_BL_unique_frac"],
                "inc_B_frac": row["inc_B_frac"],
                "inc_L_frac": row["inc_L_frac"],
                "inc_A_frac": row["inc_A_frac"],
                "inc_M_frac": row["inc_M_frac"],
                "top_winner_label": row["top_winner_label"],
                "winner_hist": row["winner_hist"],
            }

    det_summary = {
        f"{row['rule']}_a{row['a']}_r{row['r']}": {
            "n_pos_states": row["n_pos_states"],
            "mean_phi4_clamped": row["mean_phi4_clamped"],
            "win_AM_unique_frac": row["win_AM_unique_frac"],
            "win_BLAM_unique_frac": row["win_BLAM_unique_frac"],
            "inc_B_frac": row["inc_B_frac"],
            "inc_L_frac": row["inc_L_frac"],
            "top_winner_label": row["top_winner_label"],
        }
        for row in det_rows
    }

    summary = {
        "metadata": {
            "study_slug": "algorithmic_zoning_housing_appraisal_n4",
            "date": "2026-12-18",
            "python_version": sys.version.split()[0],
            "pyphi_pinned_commit": "b78d0e342",
            "pyphi_file": str(pathlib.Path(pyphi.__file__).resolve()),
            "pyphi_py_count_before": n_py_before,
            "pyphi_sha256_before": sha_before,
            "pyphi_py_count_after": n_py_after,
            "pyphi_sha256_after": sha_after,
            "pyphi_integrity_verified": (n_py_before == n_py_after == 77 and sha_before == sha_after),
            "graphillion_stub_disclosed": "Unused graphillion.py stub present in /workspace/obgs-venv site-packages; not invoked by this study.",
            "total_systems": len(all_rows),
            "main_grid_cells": len(main_rows),
            "total_exact_sia_calls": total_sia_calls,
            "elapsed_s": round(elapsed_s, 2),
            "jobs": jobs,
        },
        "controls": controls,
        "hypotheses": hypotheses,
        "rule_summary": rule_summary,
        "corner_summary": corner_summary,
        "deterministic_anchors": det_summary,
    }
    with open(RESULTS_DIR / "summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print(
        f"FULL_OK systems={len(all_rows)} sia_calls={total_sia_calls} "
        f"elapsed_s={elapsed_s:.2f} sha_ok={summary['metadata']['pyphi_integrity_verified']} "
        f"controls=C1:{c1_pass},C2:{c2_pass},C3:{c3_pass} "
        f"audit_reproduced={audit['reproduced_count']}/{audit['total_checks']}"
    )
    for hk, hv in hypotheses.items():
        print(f"  {hk}: {hv['verdict']}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="Run fast CI verification subset (<40s)")
    ap.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = ap.parse_args()
    jobs = max(1, min(2, args.jobs))
    if args.quick:
        run_quick()
    else:
        run_full(jobs=jobs)


if __name__ == "__main__":
    main()
