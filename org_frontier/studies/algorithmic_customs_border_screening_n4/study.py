#!/usr/bin/env python3
"""Exact IIT 4.0 study of the Automated Customs & Trade-Compliance Risk-Scoring Triad (n = 4).

Nodes:
    0: X (Importer / Customs Broker)
    1: O (Human Customs Officer)
    2: R (Automated Risk-Scoring Engine)
    3: A (Post-Clearance Audit Authority)

Usage:
    python -m org_frontier.studies.algorithmic_customs_border_screening_n4.study --jobs 2
    python -m org_frontier.studies.algorithmic_customs_border_screening_n4.study --quick --jobs 2
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import os
import pathlib
import pickle
import time
from concurrent.futures import ProcessPoolExecutor
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import convert, new_big_phi
from pyphi.models import cuts
from pyphi.tpm import ExplicitTPM

pyphi.config.WELCOME_OFF = True
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("X", "O", "R", "A")
RULES = ("AND", "XOR", "MAJ")
GRID_VALS = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_VALS = (0.01, 0.05, 0.15, 0.30, 0.50)
MAIN_EPS = 0.05
SUBSETS = tuple(
    s
    for k in range(2, 5)
    for s in itertools.combinations(range(4), k)
)
TIE_TOL = 1e-9
POS_TOL = 1e-12


def _subset_name(subset: tuple[int, ...]) -> str:
    return "{" + ",".join(NODE_LABELS[idx] for idx in subset) + "}"


def f_rule(rule: str, inputs: tuple[int, ...]) -> float:
    k = len(inputs)
    s = sum(inputs)
    if rule == "AND":
        return 1.0 if s == k else 0.0
    if rule == "XOR":
        return float(s % 2)
    if rule == "MAJ":
        if s * 2 > k:
            return 1.0
        if s * 2 < k:
            return 0.0
        return 0.5
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    d: float,
    i: float,
    rule: str,
    eps: float,
    decouple_x: bool = False,
) -> tuple[np.ndarray, np.ndarray]:
    """Build 16x4 little-endian SBN TPM and exact analytical binary CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx in range(16):
        x = (idx >> 0) & 1
        o = (idx >> 1) & 1
        r = (idx >> 2) & 1
        a = (idx >> 3) & 1

        if decouple_x:
            px_raw = 0.5
            po_raw = (1.0 - d) * float(a) + d * float(r)
            pr_raw = (1.0 - i) * float(a) + i * f_rule(rule, (o, a))
            pa_raw = (1.0 - i) * float(r) + i * f_rule(rule, (o, r))
        else:
            px_raw = (1.0 - d) * f_rule(rule, (o, a)) + d * f_rule(rule, (r, a))
            po_raw = (1.0 - d) * f_rule(rule, (x, a)) + d * (
                (1.0 - i) * float(r) + i * f_rule(rule, (x, r))
            )
            pr_raw = (1.0 - i) * f_rule(rule, (x, a)) + i * f_rule(rule, (o, x, a))
            pa_raw = (1.0 - i) * f_rule(rule, (x, r)) + i * f_rule(rule, (o, r))

        raw = (px_raw, po_raw, pr_raw, pa_raw)
        for col, p_raw in enumerate(raw):
            tpm[idx, col] = (1.0 - 2.0 * eps) * p_raw + eps

    cm = np.zeros((4, 4), dtype=int)
    for src in range(4):
        bit = 1 << src
        for dst in range(4):
            dep = False
            for idx in range(16):
                if (idx & bit) == 0:
                    if abs(tpm[idx, dst] - tpm[idx | bit, dst]) > 1e-12:
                        dep = True
                        break
            cm[src, dst] = 1 if dep else 0
    return tpm, cm


def permute_tpm_and_cm(
    tpm: np.ndarray,
    cm: np.ndarray,
    perm: tuple[int, int, int, int],
) -> tuple[np.ndarray, np.ndarray]:
    """Permute node indices: new node k corresponds to old node perm[k]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        old_idx = 0
        for new_k, old_k in enumerate(perm):
            if (new_idx >> new_k) & 1:
                old_idx |= 1 << old_k
        for new_k, old_k in enumerate(perm):
            new_tpm[new_idx, new_k] = tpm[old_idx, old_k]
    new_cm = cm[np.ix_(perm, perm)].copy()
    return new_tpm, new_cm


def evaluate_cell(task: dict[str, Any]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 non-singleton subsets for one network cell."""
    pyphi.config.WELCOME_OFF = True
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    d = float(task["d"])
    i = float(task["i"])
    rule = str(task["rule"])
    eps = float(task["eps"])
    tag = str(task["tag"])
    decouple_x = bool(task.get("decouple_x", False))

    tpm, cm = build_tpm_and_cm(d, i, rule, eps, decouple_x=decouple_x)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi4_clamped_list: list[float] = []
    phi4_raw_list: list[float] = []
    phi_max_list: list[float] = []
    neg_sia_count = 0
    min_raw_phi = 0.0
    min_raw_example: dict[str, Any] | None = None
    sia_calls = 0

    reachable_states = 0
    unreachable_states = 0
    pos_states = 0
    unique_wins: dict[str, int] = {}
    tie_states = 0
    node_incl_counts = [0, 0, 0, 0]
    whole_unique_wins = 0
    triad_xra_unique_wins = 0
    max_abs_phi = 0.0

    for idx in range(16):
        state = tuple((idx >> k) & 1 for k in range(4))
        try:
            pyphi.Subsystem(net, state, (0, 1, 2, 3))
        except pyphi.exceptions.StateUnreachableError:
            unreachable_states += 1
            continue
        reachable_states += 1
        sub_phis: dict[tuple[int, ...], float] = {}
        for subset in SUBSETS:
            try:
                subsys = pyphi.Subsystem(net, state, subset)
            except pyphi.exceptions.StateUnreachableError:
                sub_phis[subset] = 0.0
                if len(subset) == 4:
                    phi4_raw_list.append(0.0)
                    phi4_clamped_list.append(0.0)
                continue
            res = new_big_phi.sia(subsys)
            sia_calls += 1
            raw_phi = float(res.phi)
            if abs(raw_phi) > max_abs_phi:
                max_abs_phi = abs(raw_phi)
            if raw_phi < -1e-12:
                neg_sia_count += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
                    min_raw_example = {
                        "tag": tag,
                        "rule": rule,
                        "d": d,
                        "i": i,
                        "eps": eps,
                        "state": list(state),
                        "subset": _subset_name(subset),
                        "raw_phi": raw_phi,
                    }
            clamped = max(0.0, raw_phi)
            sub_phis[subset] = clamped
            if len(subset) == 4:
                phi4_raw_list.append(raw_phi)
                phi4_clamped_list.append(clamped)

        best_phi = max(sub_phis.values())
        phi_max_list.append(best_phi)
        if best_phi > POS_TOL:
            pos_states += 1
            winners = [s for s, v in sub_phis.items() if best_phi - v <= TIE_TOL]
            included = set()
            for w in winners:
                included.update(w)
            for node_idx in included:
                node_incl_counts[node_idx] += 1
            if len(winners) == 1:
                w0 = winners[0]
                wname = _subset_name(w0)
                unique_wins[wname] = unique_wins.get(wname, 0) + 1
                if w0 == (0, 1, 2, 3):
                    whole_unique_wins += 1
                if w0 == (0, 2, 3):
                    triad_xra_unique_wins += 1
            else:
                tie_states += 1

    denom = pos_states if pos_states > 0 else 1
    incl_rates = [c / denom if pos_states > 0 else 0.0 for c in node_incl_counts]

    top_winner = "NONE"
    if unique_wins:
        top_winner = max(unique_wins.items(), key=lambda kv: (kv[1], kv[0]))[0]
    elif tie_states > 0:
        top_winner = "TIE"

    return {
        "tag": tag,
        "rule": rule,
        "d": d,
        "i": i,
        "eps": eps,
        "cm_edges": int(cm.sum()),
        "sia_calls": sia_calls,
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "pos_states": pos_states,
        "mean_phi4_clamped": float(np.mean(phi4_clamped_list)) if phi4_clamped_list else 0.0,
        "max_phi4_clamped": float(np.max(phi4_clamped_list)) if phi4_clamped_list else 0.0,
        "phi4_pos_states": int(sum(1 for v in phi4_clamped_list if v > POS_TOL)),
        "mean_phi_max": float(np.mean(phi_max_list)) if phi_max_list else 0.0,
        "max_abs_phi": float(max_abs_phi),
        "whole_unique_wins": whole_unique_wins,
        "triad_xra_unique_wins": triad_xra_unique_wins,
        "tie_states": tie_states,
        "incl_X": incl_rates[0],
        "incl_O": incl_rates[1],
        "incl_R": incl_rates[2],
        "incl_A": incl_rates[3],
        "top_unique_winner": top_winner,
        "unique_wins": unique_wins,
        "neg_sia_count": neg_sia_count,
        "min_raw_phi": min_raw_phi,
        "min_raw_example": min_raw_example,
    }


def run_c2_relabeling(eps: float = MAIN_EPS, quick: bool = False) -> dict[str, Any]:
    """C2: Cyclic node relabeling invariance (X,O,R,A) -> (O,R,A,X) at (d=0.50, i=0.50)."""
    perm = (1, 2, 3, 0)
    max_phi_max_diff = 0.0
    max_phi4_diff = 0.0
    pos_checked = 0
    mc_label_flips = 0
    mc_flip_examples: list[dict[str, Any]] = []
    sia_calls = 0

    for rule in RULES:
        tpm, cm = build_tpm_and_cm(0.50, 0.50, rule, eps)
        ptpm, pcm = permute_tpm_and_cm(tpm, cm, perm)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        pnet = pyphi.Network(
            ptpm, cm=pcm, node_labels=tuple(NODE_LABELS[k] for k in perm)
        )

        state_indices = (0, 5, 6, 15) if quick else tuple(range(16))
        for idx in state_indices:
            state = tuple((idx >> k) & 1 for k in range(4))
            pstate = tuple(state[k] for k in perm)

            orig_best = 0.0
            perm_best = 0.0
            orig_phi4 = 0.0
            perm_phi4 = 0.0

            for subset in SUBSETS:
                s1 = new_big_phi.sia(pyphi.Subsystem(net, state, subset))
                p_sub = tuple(sorted(perm.index(u) for u in subset))
                s2 = new_big_phi.sia(pyphi.Subsystem(pnet, pstate, p_sub))
                sia_calls += 2
                v1 = max(0.0, float(s1.phi))
                v2 = max(0.0, float(s2.phi))
                if v1 > orig_best:
                    orig_best = v1
                if v2 > perm_best:
                    perm_best = v2
                if len(subset) == 4:
                    orig_phi4 = v1
                    perm_phi4 = v2

            if orig_best > POS_TOL or perm_best > POS_TOL:
                pos_checked += 1
                max_phi_max_diff = max(max_phi_max_diff, abs(orig_best - perm_best))
                max_phi4_diff = max(max_phi4_diff, abs(orig_phi4 - perm_phi4))

                # Also audit pyphi.new_big_phi.maximal_complex() under relabeling
                mc1 = new_big_phi.maximal_complex(net, state)
                mc2 = new_big_phi.maximal_complex(pnet, pstate)
                nodes1 = tuple(sorted(NODE_LABELS[u] for u in mc1.node_indices))
                nodes2 = tuple(sorted(NODE_LABELS[perm[u]] for u in mc2.node_indices))
                if nodes1 != nodes2:
                    mc_label_flips += 1
                    if len(mc_flip_examples) < 5:
                        mc_flip_examples.append(
                            {
                                "rule": rule,
                                "state": list(state),
                                "orig_mc": list(nodes1),
                                "orig_phi": float(mc1.phi),
                                "perm_mc": list(nodes2),
                                "perm_phi": float(mc2.phi),
                            }
                        )

    passed = max_phi_max_diff < 1e-6 and max_phi4_diff < 1e-6 and pos_checked > 0
    return {
        "passed": passed,
        "pos_states_checked": pos_checked,
        "max_phi_max_diff": max_phi_max_diff,
        "max_phi4_diff": max_phi4_diff,
        "mc_label_flips": mc_label_flips,
        "mc_flip_examples": mc_flip_examples,
        "sia_calls": sia_calls,
    }


def run_pyphi_audit(
    main_rows: list[dict[str, Any]],
    c2_res: dict[str, Any],
    quick: bool = False,
) -> list[dict[str, Any]]:
    """Empirically probe and log PyPhi 4.0 upstream issues encountered in this study."""
    issues: list[dict[str, Any]] = []

    # 1. PYPHI-CUST-01: Negative sia.phi values returned on main sweep
    total_neg = sum(r["neg_sia_count"] for r in main_rows)
    worst_row = min(main_rows, key=lambda r: r["min_raw_phi"])
    issues.append(
        {
            "id": "PYPHI-CUST-01",
            "title": "new_big_phi.sia() returns negative phi values instead of clamping at 0",
            "severity": "medium",
            "file_line": "pyphi/new_big_phi/__init__.py:297-413",
            "reproduced": total_neg > 0,
            "metrics": {
                "negative_sia_calls_in_main_sweep": total_neg,
                "min_raw_phi": worst_row["min_raw_phi"],
                "example": worst_row["min_raw_example"],
            },
            "minimal_reproducer": (
                "Run pyphi.new_big_phi.sia(Subsystem(net, state, subset)) on the example cell above; "
                "sia.phi is strictly negative."
            ),
        }
    )

    # 2. PYPHI-CUST-02: cm=None (all-ones default) slowdown & Phi drift vs explicit CM
    tpm_sp, cm_sp = build_tpm_and_cm(1.0, 0.0, "XOR", MAIN_EPS)
    net_explicit = pyphi.Network(tpm_sp, cm=cm_sp, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_sp, cm=None, node_labels=NODE_LABELS)
    test_states = [(0, 0, 0, 0), (1, 0, 1, 0), (1, 1, 0, 1), (0, 1, 1, 1)]
    t0 = time.perf_counter()
    phis_exp = [
        float(new_big_phi.sia(pyphi.Subsystem(net_explicit, st, (0, 1, 2, 3))).phi)
        for st in test_states
    ]
    dt_exp = time.perf_counter() - t0
    t0 = time.perf_counter()
    phis_none = [
        float(new_big_phi.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi)
        for st in test_states
    ]
    dt_none = time.perf_counter() - t0
    cm_none_max_diff = max(abs(a - b) for a, b in zip(phis_exp, phis_none))
    cm_none_slowdown = dt_none / max(dt_exp, 1e-9)
    issues.append(
        {
            "id": "PYPHI-CUST-02",
            "title": "Network(tpm, cm=None) defaults to complete CM, causing large slowdown on sparse networks",
            "severity": "medium",
            "file_line": "pyphi/network.py:58-75",
            "reproduced": cm_none_slowdown > 2.0 or cm_none_max_diff > 1e-9,
            "metrics": {
                "explicit_cm_edges": int(cm_sp.sum()),
                "none_cm_edges": int(net_none.cm.sum()),
                "dt_explicit_s": round(dt_exp, 5),
                "dt_cm_none_s": round(dt_none, 5),
                "slowdown_factor": round(cm_none_slowdown, 2),
                "max_abs_phi_diff": cm_none_max_diff,
            },
            "minimal_reproducer": (
                "Compare Network(tpm, cm=explicit_cm) vs Network(tpm, cm=None) on (d=1.0, i=0.0, rule='XOR', eps=0.05) "
                "for whole-system sia() across 4 states."
            ),
        }
    )

    # 3. PYPHI-CUST-03: Ghost-edge slowdown (1e-6 perturbation on decoupled O -> X edge)
    tpm_ghost = tpm_sp.copy()
    for idx in range(16):
        if (idx >> 1) & 1:  # O == 1
            tpm_ghost[idx, 0] = min(1.0, tpm_ghost[idx, 0] + 1e-6)
    cm_ghost = ExplicitTPM(tpm_ghost).infer_cm()
    net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    phis_ghost = [
        float(new_big_phi.sia(pyphi.Subsystem(net_ghost, st, (0, 1, 2, 3))).phi)
        for st in test_states
    ]
    dt_ghost = time.perf_counter() - t0
    ghost_slowdown = dt_ghost / max(dt_exp, 1e-9)
    ghost_max_diff = max(abs(a - b) for a, b in zip(phis_exp, phis_ghost))
    issues.append(
        {
            "id": "PYPHI-CUST-03",
            "title": "1e-6 ghost-edge perturbation triggers infer_cm() edge insertion and severe sia() slowdown",
            "severity": "medium",
            "file_line": "pyphi/tpm.py:478-488",
            "reproduced": ghost_slowdown > 2.0 and int(cm_ghost.sum()) > int(cm_sp.sum()),
            "metrics": {
                "clean_cm_edges": int(cm_sp.sum()),
                "ghost_cm_edges": int(cm_ghost.sum()),
                "dt_clean_s": round(dt_exp, 5),
                "dt_ghost_s": round(dt_ghost, 5),
                "slowdown_factor": round(ghost_slowdown, 2),
                "max_abs_phi_diff": ghost_max_diff,
            },
            "minimal_reproducer": (
                "Add 1e-6 to column 0 when O==1 on (d=1.0, i=0.0, rule='XOR', eps=0.05), "
                "call ExplicitTPM(tpm_ghost).infer_cm(), and time whole-system sia()."
            ),
        }
    )

    # 4. PYPHI-CUST-04: sbn2sbs -> sbs2sbn round-trip drift corrupts infer_cm()
    rt_mutated_nets = 0
    rt_false_edges = 0
    rt_max_drift = 0.0
    check_cells = main_rows[:9] if quick else main_rows
    for r in check_cells:
        tpm_c, cm_c = build_tpm_and_cm(r["d"], r["i"], r["rule"], r["eps"])
        sbs = convert.sbn2sbs(tpm_c)
        sbn_rt = convert.to_2dimensional(convert.sbs2sbn(sbs))
        drift = float(np.max(np.abs(sbn_rt - tpm_c)))
        if drift > rt_max_drift:
            rt_max_drift = drift
        cm_rt = ExplicitTPM(sbn_rt).infer_cm()
        diff_edges = int(np.sum(cm_rt != cm_c))
        if diff_edges > 0:
            rt_mutated_nets += 1
            rt_false_edges += diff_edges
    issues.append(
        {
            "id": "PYPHI-CUST-04",
            "title": "sbn2sbs -> sbs2sbn floating-point round-trip drift causes infer_cm() to inject false edges",
            "severity": "high",
            "file_line": "pyphi/convert.py:218-391",
            "reproduced": rt_mutated_nets > 0,
            "metrics": {
                "networks_checked": len(check_cells),
                "networks_with_altered_cm": rt_mutated_nets,
                "total_false_edges_injected": rt_false_edges,
                "max_roundtrip_abs_drift": rt_max_drift,
            },
            "minimal_reproducer": (
                "sbn_rt = pyphi.convert.sbs2sbn(pyphi.convert.sbn2sbs(tpm)); "
                "ExplicitTPM(sbn_rt).infer_cm() != ExplicitTPM(tpm).infer_cm()."
            ),
        }
    )

    # 5. PYPHI-CUST-05: ExplicitTPM.conditionally_independent() fails on 2D SBN TPMs
    ci_error = None
    try:
        ExplicitTPM(tpm_sp).conditionally_independent()
    except Exception as exc:
        ci_error = f"{type(exc).__name__}: {exc}"
    issues.append(
        {
            "id": "PYPHI-CUST-05",
            "title": "ExplicitTPM.conditionally_independent() raises ValueError on 2D state-by-node TPMs",
            "severity": "medium",
            "file_line": "pyphi/tpm.py:329-347",
            "reproduced": ci_error is not None,
            "metrics": {"exception": ci_error},
            "minimal_reproducer": (
                "ExplicitTPM(tpm_16x4).conditionally_independent() raises ValueError instead of "
                "reshaping to multidimensional SBN or returning True."
            ),
        }
    )

    # 6. PYPHI-CUST-06: PRECISION = 6 (default) vs PRECISION = 13 drift on interior asymmetric cells
    prec_max_diff = 0.0
    prec_sign_flips = 0
    prec_states_tested = 0
    prec_example = None
    probe_specs = [
        (0.25, 0.75, "AND"),
        (0.75, 0.25, "XOR"),
        (0.75, 0.25, "MAJ"),
    ]
    for pd, pi, prule in probe_specs:
        tpm_p, cm_p = build_tpm_and_cm(pd, pi, prule, MAIN_EPS)
        net_p = pyphi.Network(tpm_p, cm=cm_p, node_labels=NODE_LABELS)
        st_list = [(0, 0, 0, 0), (1, 0, 1, 0), (0, 1, 1, 0), (1, 1, 1, 0)]
        for st in st_list:
            prec_states_tested += 1
            pyphi.config.PRECISION = 6
            phi_6 = float(new_big_phi.sia(pyphi.Subsystem(net_p, st, (0, 1, 2, 3))).phi)
            pyphi.config.PRECISION = 13
            phi_13 = float(new_big_phi.sia(pyphi.Subsystem(net_p, st, (0, 1, 2, 3))).phi)
            pyphi.config.PRECISION = 6
            diff = abs(phi_6 - phi_13)
            if diff > prec_max_diff:
                prec_max_diff = diff
                prec_example = {
                    "d": pd,
                    "i": pi,
                    "rule": prule,
                    "state": list(st),
                    "phi_prec6": phi_6,
                    "phi_prec13": phi_13,
                }
            if (phi_6 > 0) != (phi_13 > 0):
                prec_sign_flips += 1
    issues.append(
        {
            "id": "PYPHI-CUST-06",
            "title": "Default PRECISION=6 vs PRECISION=13 sensitivity check on asymmetric customs networks",
            "severity": "medium" if prec_max_diff > 1e-5 else "low",
            "file_line": "pyphi/new_big_phi/__init__.py:297-413",
            "reproduced": prec_max_diff > 1e-6 or prec_sign_flips > 0,
            "metrics": {
                "states_tested": prec_states_tested,
                "max_abs_phi_diff": prec_max_diff,
                "sign_flips": prec_sign_flips,
                "worst_example": prec_example,
            },
            "minimal_reproducer": (
                "Toggle pyphi.config.PRECISION between 6 and 13 on whole-system sia() for "
                "asymmetric (d, i) cells at eps=0.05."
            ),
        }
    )

    # 7. PYPHI-CUST-07: maximal_complex() singleton selection & relabeling tie-breaking bias
    singleton_wins = 0
    singleton_example = None
    tpm_maj, cm_maj = build_tpm_and_cm(0.50, 0.50, "MAJ", MAIN_EPS)
    net_maj = pyphi.Network(tpm_maj, cm=cm_maj, node_labels=NODE_LABELS)
    for idx in range(16):
        st = tuple((idx >> k) & 1 for k in range(4))
        mc = new_big_phi.maximal_complex(net_maj, st)
        if len(mc.node_indices) == 1 and float(mc.phi) > POS_TOL:
            singleton_wins += 1
            if singleton_example is None:
                singleton_example = {
                    "state": list(st),
                    "node": NODE_LABELS[mc.node_indices[0]],
                    "phi": float(mc.phi),
                }
    issues.append(
        {
            "id": "PYPHI-CUST-07",
            "title": "maximal_complex() searches singletons and/or flips winner labels under node relabeling ties",
            "severity": "high",
            "file_line": "pyphi/new_big_phi/__init__.py:578-582",
            "reproduced": singleton_wins > 0 or c2_res["mc_label_flips"] > 0,
            "metrics": {
                "maj_050_050_singleton_wins": singleton_wins,
                "singleton_example": singleton_example,
                "c2_relabeling_mc_label_flips": c2_res["mc_label_flips"],
                "c2_flip_examples": c2_res["mc_flip_examples"][:3],
            },
            "minimal_reproducer": (
                "Call pyphi.new_big_phi.maximal_complex(net, state) on MAJ (d=0.5, i=0.5, eps=0.05) "
                "or compare original vs cyclically permuted network."
            ),
        }
    )

    # 8. PYPHI-CUST-08: SystemPartition ignores direction in __eq__/__hash__ & Cut.from_json list vs tuple
    sp_cause = cuts.SystemPartition(pyphi.Direction.CAUSE, (0, 1), (2, 3))
    sp_effect = cuts.SystemPartition(pyphi.Direction.EFFECT, (0, 1), (2, 3))
    sp_collides = (sp_cause == sp_effect) and (len({sp_cause, sp_effect}) == 1)

    c_orig = cuts.Cut((0, 1), (2, 3))
    c_rt = cuts.Cut.from_json({"from_nodes": [0, 1], "to_nodes": [2, 3]})
    cut_json_broken = (c_orig != c_rt) or (not isinstance(c_rt.from_nodes, tuple))
    issues.append(
        {
            "id": "PYPHI-CUST-08",
            "title": "SystemPartition ignores direction in __eq__/__hash__ and Cut.from_json leaves lists instead of tuples",
            "severity": "high",
            "file_line": "pyphi/models/cuts.py:196-224",
            "reproduced": sp_collides and cut_json_broken,
            "metrics": {
                "system_partition_cause_eq_effect": bool(sp_cause == sp_effect),
                "system_partition_set_len": len({sp_cause, sp_effect}),
                "cut_from_json_eq_orig": bool(c_orig == c_rt),
                "cut_from_json_from_nodes_type": type(c_rt.from_nodes).__name__,
            },
            "minimal_reproducer": (
                "len({SystemPartition(Direction.CAUSE,(0,1),(2,3)), SystemPartition(Direction.EFFECT,(0,1),(2,3))}) == 1; "
                "Cut((0,1),(2,3)) != Cut.from_json({'from_nodes':[0,1],'to_nodes':[2,3]})."
            ),
        }
    )

    # 9. PYPHI-CUST-09: StateUnreachableError doubles its message upon pickling (observed live in ProcessPoolExecutor)
    err = pyphi.exceptions.StateUnreachableError((1, 0, 0, 0))
    orig_msg = str(err)
    rt_err = pickle.loads(pickle.dumps(err))
    rt_msg = str(rt_err)
    issues.append(
        {
            "id": "PYPHI-CUST-09",
            "title": "StateUnreachableError duplicates its message text when pickled/unpickled across multiprocessing workers",
            "severity": "low",
            "file_line": "pyphi/exceptions.py:13-19",
            "reproduced": rt_msg != orig_msg and orig_msg in rt_msg,
            "metrics": {
                "original_message": orig_msg,
                "unpickled_message": rt_msg,
            },
            "minimal_reproducer": (
                "err = pyphi.exceptions.StateUnreachableError((1, 0, 0, 0)); "
                "str(pickle.loads(pickle.dumps(err))) repeats 'The state ... cannot be reached in the given TPM.' twice."
            ),
        }
    )

    return issues


def pyphi_tree_sha256() -> tuple[int, str]:
    root = pathlib.Path(pyphi.__file__).parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(root)).encode())
        h.update(f.read_bytes())
    return len(files), h.hexdigest()


def evaluate_hypotheses(
    main_rows: list[dict[str, Any]],
    noise_rows: list[dict[str, Any]],
    audit_issues: list[dict[str, Any]],
) -> dict[str, Any]:
    by_main = {(r["rule"], r["d"], r["i"]): r for r in main_rows}

    # H1: At (d=1.0, i=0.0, eps=0.05), O inclusion == 0.0% in all 3 rules AND {X,R,A} unique win >= 50% of pos states in every rule
    h1_o_zero = True
    h1_xra_ge50 = True
    h1_details = {}
    for rule in RULES:
        r = by_main[(rule, 1.0, 0.0)]
        xra_rate = r["triad_xra_unique_wins"] / r["pos_states"] if r["pos_states"] > 0 else 0.0
        h1_details[rule] = {
            "incl_O": r["incl_O"],
            "pos_states": r["pos_states"],
            "triad_xra_unique_wins": r["triad_xra_unique_wins"],
            "triad_xra_rate": xra_rate,
        }
        if r["incl_O"] > 0.0:
            h1_o_zero = False
        if xra_rate < 0.50:
            h1_xra_ge50 = False
    h1_supported = h1_o_zero and h1_xra_ge50

    # H2: At (d=1.0, i=1.0, eps=0.05), O inclusion >= 50% in every rule AND pooled unique 4-node wins < 50% of pooled pos states
    h2_o_ge50 = True
    pooled_pos = 0
    pooled_whole = 0
    h2_details = {}
    for rule in RULES:
        r = by_main[(rule, 1.0, 1.0)]
        w_rate = r["whole_unique_wins"] / r["pos_states"] if r["pos_states"] > 0 else 0.0
        pooled_pos += r["pos_states"]
        pooled_whole += r["whole_unique_wins"]
        h2_details[rule] = {
            "incl_O": r["incl_O"],
            "pos_states": r["pos_states"],
            "whole_unique_wins": r["whole_unique_wins"],
            "whole_rate": w_rate,
        }
        if r["incl_O"] < 0.50:
            h2_o_ge50 = False
    pooled_whole_rate = pooled_whole / pooled_pos if pooled_pos > 0 else 0.0
    h2_supported = h2_o_ge50 and (pooled_whole_rate < 0.50)

    # H3: Across main sweep, mean clamped Phi_4 strictly orders XOR > AND > MAJ
    rule_mean_phi4 = {
        rule: float(np.mean([r["mean_phi4_clamped"] for r in main_rows if r["rule"] == rule]))
        for rule in RULES
    }
    h3_supported = rule_mean_phi4["XOR"] > rule_mean_phi4["AND"] > rule_mean_phi4["MAJ"]

    # H4: Monotonic noise decay at (d=0.50, i=0.50) across eps in NOISE_VALS
    noise_map = {(r["rule"], r["eps"]): r["mean_phi4_clamped"] for r in noise_rows}
    for rule in RULES:
        if (rule, MAIN_EPS) not in noise_map and (rule, 0.50, 0.50) in by_main:
            noise_map[(rule, MAIN_EPS)] = by_main[(rule, 0.50, 0.50)]["mean_phi4_clamped"]
    h4_details = {}
    h4_supported = True
    for rule in RULES:
        seq = [noise_map[(rule, e)] for e in NOISE_VALS if (rule, e) in noise_map]
        non_inc = all(seq[k] >= seq[k + 1] - 1e-12 for k in range(len(seq) - 1))
        strict_drop = len(seq) >= 2 and seq[0] > seq[-1] + 1e-12
        zero_end = len(seq) >= 1 and seq[-1] < 1e-12
        h4_details[rule] = {
            "seq": {str(e): noise_map[(rule, e)] for e in NOISE_VALS if (rule, e) in noise_map},
            "non_increasing": non_inc,
            "strict_drop": strict_drop,
            "zero_at_050": zero_end,
        }
        if not (non_inc and strict_drop and zero_end):
            h4_supported = False

    # H5: High delegation (d in {0.75, 1.0}): mean incl_A > mean incl_X in >= 2 of 3 rules
    h5_details = {}
    h5_wins = 0
    for rule in RULES:
        sub = [r for r in main_rows if r["rule"] == rule and r["d"] in (0.75, 1.0)]
        mx = float(np.mean([r["incl_X"] for r in sub]))
        ma = float(np.mean([r["incl_A"] for r in sub]))
        gt = ma > mx
        if gt:
            h5_wins += 1
        h5_details[rule] = {"mean_incl_X": mx, "mean_incl_A": ma, "A_gt_X": gt}
    h5_supported = h5_wins >= 2

    # H6: >= 5 distinct empirically reproduced PyPhi 4.0 upstream issues
    reproduced_ids = [iss["id"] for iss in audit_issues if iss["reproduced"]]
    h6_supported = len(reproduced_ids) >= 5

    return {
        "H1": {
            "verdict": "SUPPORTED" if h1_supported else "REFUTED",
            "o_zero_all_rules": h1_o_zero,
            "xra_ge50_all_rules": h1_xra_ge50,
            "details": h1_details,
        },
        "H2": {
            "verdict": "SUPPORTED" if h2_supported else "REFUTED",
            "o_ge50_all_rules": h2_o_ge50,
            "pooled_whole_wins": pooled_whole,
            "pooled_pos_states": pooled_pos,
            "pooled_whole_rate": pooled_whole_rate,
            "details": h2_details,
        },
        "H3": {
            "verdict": "SUPPORTED" if h3_supported else "REFUTED",
            "rule_mean_phi4_clamped": rule_mean_phi4,
        },
        "H4": {
            "verdict": "SUPPORTED" if h4_supported else "REFUTED",
            "details": h4_details,
        },
        "H5": {
            "verdict": "SUPPORTED" if h5_supported else "REFUTED",
            "rules_with_A_gt_X": h5_wins,
            "details": h5_details,
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_supported else "REFUTED",
            "reproduced_count": len(reproduced_ids),
            "total_checked": len(audit_issues),
            "reproduced_ids": reproduced_ids,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Customs border screening n=4 IIT 4.0 study")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel workers (capped at 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification mode (<40s)")
    parser.add_argument("--no-write", action="store_true", help="Skip writing results/ files")
    args = parser.parse_args()

    workers = max(1, min(args.jobs, 2))
    t_start = time.perf_counter()
    pyphi_count_before, pyphi_sha_before = pyphi_tree_sha256()

    tasks: list[dict[str, Any]] = []
    if args.quick:
        # Representative corners + interior for CI reproduction
        quick_pairs = [(1.0, 0.0), (1.0, 1.0)]
        for rule in RULES:
            for d, i in quick_pairs:
                tasks.append({"tag": "main", "rule": rule, "d": d, "i": i, "eps": MAIN_EPS})
            tasks.append({"tag": "noise", "rule": rule, "d": 0.50, "i": 0.50, "eps": 0.50})
            tasks.append(
                {
                    "tag": "c1_decoupled_x",
                    "rule": rule,
                    "d": 0.50,
                    "i": 0.50,
                    "eps": MAIN_EPS,
                    "decouple_x": True,
                }
            )
    else:
        for rule in RULES:
            for d in GRID_VALS:
                for i in GRID_VALS:
                    tasks.append({"tag": "main", "rule": rule, "d": d, "i": i, "eps": MAIN_EPS})
            for eps in NOISE_VALS:
                if abs(eps - MAIN_EPS) > 1e-12:
                    tasks.append({"tag": "noise", "rule": rule, "d": 0.50, "i": 0.50, "eps": eps})
            for d, i in ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0)):
                tasks.append({"tag": "det_anchor", "rule": rule, "d": d, "i": i, "eps": 0.0})
            tasks.append(
                {
                    "tag": "c1_decoupled_x",
                    "rule": rule,
                    "d": 0.50,
                    "i": 0.50,
                    "eps": MAIN_EPS,
                    "decouple_x": True,
                }
            )

    if workers == 1:
        rows = [evaluate_cell(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=workers) as ex:
            rows = list(ex.map(evaluate_cell, tasks))

    main_rows = [r for r in rows if r["tag"] == "main"]
    noise_rows = [r for r in rows if r["tag"] == "noise"]
    det_rows = [r for r in rows if r["tag"] == "det_anchor"]
    c1_rows = [r for r in rows if r["tag"] == "c1_decoupled_x"]

    # Controls
    c1_passed = all(
        r["incl_X"] == 0.0 and r["max_phi4_clamped"] < 1e-12 for r in c1_rows
    )
    c2_res = run_c2_relabeling(MAIN_EPS, quick=args.quick)
    c3_rows = [r for r in noise_rows if abs(r["eps"] - 0.50) < 1e-12]
    c3_max_abs = max((r["max_abs_phi"] for r in c3_rows), default=1.0)
    c3_passed = len(c3_rows) == 3 and c3_max_abs < 1e-12

    audit_issues = run_pyphi_audit(main_rows, c2_res, quick=args.quick)

    total_sia_calls = sum(r["sia_calls"] for r in rows) + c2_res["sia_calls"]
    pyphi_count_after, pyphi_sha_after = pyphi_tree_sha256()
    pyphi_intact = (pyphi_count_before == pyphi_count_after) and (
        pyphi_sha_before == pyphi_sha_after
    )
    elapsed_s = time.perf_counter() - t_start

    if args.quick:
        by_main = {(r["rule"], r["d"], r["i"]): r for r in main_rows}
        print(f"C1 X-decoupled control: {'PASS' if c1_passed else 'FAIL'}")
        print(
            f"C2 node-relabeling invariance (n={c2_res['pos_states_checked']} pos states): "
            f"{'PASS' if c2_res['passed'] else 'FAIL'} (max_diff={c2_res['max_phi_max_diff']:.2e})"
        )
        print(
            f"C3 eps=0.50 collapse: {'PASS' if c3_passed else 'FAIL'} (max_abs_phi={c3_max_abs:.2e})"
        )
        for rule in RULES:
            r10 = by_main[(rule, 1.0, 0.0)]
            r11 = by_main[(rule, 1.0, 1.0)]
            print(
                f"CORNER {rule} (d=1,i=0): incl_O={r10['incl_O']:.4f} "
                f"xra_unique={r10['triad_xra_unique_wins']}/{r10['pos_states']} "
                f"phi4={r10['mean_phi4_clamped']:.6f}"
            )
            print(
                f"CORNER {rule} (d=1,i=1): incl_O={r11['incl_O']:.4f} "
                f"whole_unique={r11['whole_unique_wins']}/{r11['pos_states']} "
                f"phi4={r11['mean_phi4_clamped']:.6f}"
            )
        repro_count = sum(1 for iss in audit_issues if iss["reproduced"])
        print(f"PYPHI_AUDIT reproduced={repro_count}/{len(audit_issues)}")
        print(f"PYPHI_INTEGRITY intact={pyphi_intact} files={pyphi_count_after}")
        print(f"QUICK_COMPLETE systems={len(rows)} sia_calls={total_sia_calls} elapsed_s={elapsed_s:.2f}")
        return

    verdicts = evaluate_hypotheses(main_rows, noise_rows, audit_issues)

    summary = {
        "study": "algorithmic_customs_border_screening_n4",
        "date": "2026-12-18",
        "pyphi_commit": "b78d0e342",
        "graphillion_stub_disclosed": True,
        "pyphi_integrity": {
            "intact": pyphi_intact,
            "py_file_count": pyphi_count_after,
            "sha256_before": pyphi_sha_before,
            "sha256_after": pyphi_sha_after,
        },
        "scale": {
            "main_cells": len(main_rows),
            "noise_extra_cells": len(noise_rows),
            "det_anchor_cells": len(det_rows),
            "c1_control_cells": len(c1_rows),
            "total_systems": len(rows),
            "total_sia_calls": total_sia_calls,
            "elapsed_s": round(elapsed_s, 2),
        },
        "controls": {
            "C1_x_decoupled": {"passed": c1_passed, "rows": c1_rows},
            "C2_relabeling": c2_res,
            "C3_eps050_collapse": {"passed": c3_passed, "max_abs_phi": c3_max_abs},
        },
        "hypotheses": verdicts,
        "det_anchors": det_rows,
        "noise_sweep": noise_rows,
    }

    if not args.no_write:
        out_dir = pathlib.Path(__file__).resolve().parent / "results"
        out_dir.mkdir(parents=True, exist_ok=True)

        csv_fields = [
            "tag",
            "rule",
            "d",
            "i",
            "eps",
            "cm_edges",
            "sia_calls",
            "reachable_states",
            "unreachable_states",
            "pos_states",
            "mean_phi4_clamped",
            "max_phi4_clamped",
            "phi4_pos_states",
            "mean_phi_max",
            "max_abs_phi",
            "whole_unique_wins",
            "triad_xra_unique_wins",
            "tie_states",
            "incl_X",
            "incl_O",
            "incl_R",
            "incl_A",
            "top_unique_winner",
            "neg_sia_count",
            "min_raw_phi",
        ]
        with open(out_dir / "grid_results.csv", "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=csv_fields)
            writer.writeheader()
            for r in rows:
                writer.writerow({k: r[k] for k in csv_fields})

        with open(out_dir / "summary.json", "w") as f:
            json.dump(summary, f, indent=2)

        with open(out_dir / "pyphi_audit.json", "w") as f:
            json.dump(
                {
                    "study": "algorithmic_customs_border_screening_n4",
                    "pyphi_commit": "b78d0e342",
                    "reproduced_count": sum(1 for iss in audit_issues if iss["reproduced"]),
                    "total_checked": len(audit_issues),
                    "issues": audit_issues,
                },
                f,
                indent=2,
            )

    print(
        f"FULL_COMPLETE systems={len(rows)} sia_calls={total_sia_calls} "
        f"elapsed_s={elapsed_s:.2f} pyphi_intact={pyphi_intact}"
    )
    print(f"CONTROLS C1={c1_passed} C2={c2_res['passed']} C3={c3_passed}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {hk}: {verdicts[hk]['verdict']}")


if __name__ == "__main__":
    main()
