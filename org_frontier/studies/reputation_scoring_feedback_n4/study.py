"""Exact IIT 4.0 study of Algorithmic Reputation & Rating-System Lock-In (n = 4).

Nodes: x = (W, C, P, R) in {0, 1}^4
  0: W (Worker)
  1: C (Customer)
  2: P (Platform Matcher)
  3: R (Reputation Score)

Run full study + PyPhi audit:
    PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.reputation_scoring_feedback_n4.study --jobs 2

Run fast deterministic CI verification:
    PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.reputation_scoring_feedback_n4.study --quick
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import os
import pickle
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import config as pyphi_config
from pyphi import convert
from pyphi.exceptions import StateUnreachableError
from pyphi.new_big_phi import maximal_complex, sia

pyphi_config.WELCOME_OFF = True
pyphi_config.PROGRESS_BARS = False
pyphi_config.PARALLEL = False

NODE_LABELS = ("W", "C", "P", "R")
N_NODES = 4
ALL_STATES = [tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(1 << N_NODES)]
SUBSETS: list[tuple[int, ...]] = [
    sub
    for k in (2, 3, 4)
    for sub in itertools.combinations(range(N_NODES), k)
]
SUBSET_NAMES = {sub: "".join(NODE_LABELS[i] for i in sub) for sub in SUBSETS}

ARCHITECTURES = ("one_sided", "mutual", "platform_curated")
MAIN_LAMBDAS = (0.0, 0.25, 0.50, 0.75, 0.90, 0.99, 0.999, 0.9999)
MAIN_WRS = (0.0, 0.25, 0.50, 0.75, 1.0)
BASE_EPS = 0.05
TIE_TOL = 1e-9

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def _noisy(bit: int | float, eps: float) -> float:
    return (1.0 - eps) * float(bit) + eps * (1.0 - float(bit))


def build_tpm(
    arch: str,
    lam: float,
    w_r: float,
    eps: float = BASE_EPS,
    decoupled_r: bool = False,
) -> np.ndarray:
    """Construct the (16, 4) state-by-node TPM in PyPhi LOLI order."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    for idx in range(1 << N_NODES):
        w, c, p, r = convert.le_index2state(idx, N_NODES)
        wc = w & c
        pr = p & r
        pw = p & w

        p_w = w_r * _noisy(pr, eps) + (1.0 - w_r) * _noisy(p, eps)
        if arch == "mutual":
            p_c = w_r * _noisy(pr, eps) + (1.0 - w_r) * _noisy(p, eps)
        elif arch in ("one_sided", "platform_curated"):
            p_c = _noisy(p, eps)
        else:
            raise ValueError(f"Unknown architecture: {arch}")

        p_p = w_r * _noisy(r, eps) + (1.0 - w_r) * _noisy(wc, eps)

        if decoupled_r:
            f_r = 0.5
        elif arch in ("one_sided", "mutual"):
            f_r = float(wc)
        elif arch == "platform_curated":
            f_r = 0.5 * float(wc) + 0.5 * float(pw)
        else:
            raise ValueError(f"Unknown architecture: {arch}")

        p_r = lam * float(r) + (1.0 - lam) * f_r

        tpm[idx, 0] = p_w
        tpm[idx, 1] = p_c
        tpm[idx, 2] = p_p
        tpm[idx, 3] = p_r
    return tpm


def _eval_subset_sia(net: pyphi.Network, state: tuple[int, ...], sub: tuple[int, ...]) -> dict[str, Any]:
    try:
        subsys = pyphi.Subsystem(net, state, sub)
    except StateUnreachableError as exc:
        return {"reachable": False, "phi": None, "error": str(exc)}

    res = sia(subsys)
    phi_val = float(res.phi)
    cause_ties = 0
    effect_ties = 0
    ss = getattr(res, "system_state", None)
    if ss is not None:
        cause_spec = getattr(ss, "cause", None)
        effect_spec = getattr(ss, "effect", None)
        if cause_spec is not None and hasattr(cause_spec, "ties"):
            cause_ties = len(cause_spec.ties)
        if effect_spec is not None and hasattr(effect_spec, "ties"):
            effect_ties = len(effect_spec.ties)
    return {
        "reachable": True,
        "phi": phi_val,
        "cause_ties": cause_ties,
        "effect_ties": effect_ties,
    }


def eval_cell(spec: dict[str, Any]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 subsets for one cell."""
    pyphi_config.WELCOME_OFF = True
    pyphi_config.PROGRESS_BARS = False
    pyphi_config.PARALLEL = False

    arch = spec["arch"]
    lam = float(spec["lam"])
    w_r = float(spec["w_r"])
    eps = float(spec["eps"])
    decoupled_r = bool(spec.get("decoupled_r", False))
    group = spec["group"]

    tpm = build_tpm(arch=arch, lam=lam, w_r=w_r, eps=eps, decoupled_r=decoupled_r)
    net = pyphi.Network(tpm, node_labels=NODE_LABELS)

    subset_phis: dict[str, list[float]] = {SUBSET_NAMES[s]: [] for s in SUBSETS}
    subset_pos_phis: dict[str, list[float]] = {SUBSET_NAMES[s]: [] for s in SUBSETS}
    per_state: list[dict[str, Any]] = []

    n_unreachable = 0
    n_neg_phi = 0
    min_neg_phi = 0.0
    n_cause_ties = 0
    n_effect_ties = 0
    n_mc_silent_ties = 0
    n_mc_errors = 0
    n_mc_null_on_unreachable = 0

    for state in ALL_STATES:
        state_str = "".join(str(b) for b in state)
        s_phis: dict[str, float | None] = {}
        state_reachable_any = False
        whole_reachable = True

        for sub in SUBSETS:
            sname = SUBSET_NAMES[sub]
            out = _eval_subset_sia(net, state, sub)
            if not out["reachable"]:
                n_unreachable += 1
                s_phis[sname] = None
                if sname == "WCPR":
                    whole_reachable = False
                continue
            state_reachable_any = True
            val = float(out["phi"])
            s_phis[sname] = val
            subset_phis[sname].append(val)
            subset_pos_phis[sname].append(max(0.0, val))
            if val < -1e-12:
                n_neg_phi += 1
                if val < min_neg_phi:
                    min_neg_phi = val
            if out["cause_ties"] > 1:
                n_cause_ties += 1
            if out["effect_ties"] > 1:
                n_effect_ties += 1

        # Determine tie-aware top_phi and top_ties across all reachable subsets
        valid_items = [(k, v) for k, v in s_phis.items() if v is not None]
        if valid_items:
            best_raw = max(v for _, v in valid_items)
            if best_raw > TIE_TOL:
                top_phi = best_raw
                top_ties = sorted(k for k, v in valid_items if abs(v - best_raw) <= TIE_TOL)
            else:
                top_phi = 0.0
                top_ties = []
        else:
            top_phi = 0.0
            top_ties = []

        # Audit maximal_complex() on this state
        mc_name: str | None = None
        mc_phi: float | None = None
        if not whole_reachable:
            try:
                mc = maximal_complex(net, state)
                mc_phi = float(mc.phi)
                if mc_phi == 0.0:
                    n_mc_null_on_unreachable += 1
            except Exception:
                n_mc_errors += 1
        elif len(top_ties) > 1:
            try:
                mc = maximal_complex(net, state)
                mc_phi = float(mc.phi)
                if hasattr(mc, "subsystem") and mc.subsystem is not None:
                    mc_name = "".join(NODE_LABELS[i] for i in mc.subsystem.node_indices)
                n_mc_silent_ties += 1
            except Exception:
                n_mc_errors += 1

        per_state.append(
            {
                "state": state_str,
                "whole_phi": s_phis["WCPR"],
                "top_phi": top_phi,
                "top_ties": top_ties,
                "WPR": s_phis["WPR"],
                "CPR": s_phis["CPR"],
                "WCP": s_phis["WCP"],
                "PR": s_phis["PR"],
                "mc_picked": mc_name,
            }
        )

    # Symmetry check on mutual
    sym_pos_breaks = 0
    sym_neg_breaks = 0
    max_sym_pos_diff = 0.0
    max_sym_neg_diff = 0.0
    if arch == "mutual":
        by_state = {row["state"]: row for row in per_state}
        for state in ALL_STATES:
            w, c, p, r = state
            if w >= c:
                continue
            s1 = f"{w}{c}{p}{r}"
            s2 = f"{c}{w}{p}{r}"
            r1, r2 = by_state[s1], by_state[s2]
            # Compare WCPR
            v1, v2 = r1["whole_phi"], r2["whole_phi"]
            if v1 is not None and v2 is not None:
                diff = abs(v1 - v2)
                if max(v1, v2) > TIE_TOL:
                    if diff > TIE_TOL:
                        sym_pos_breaks += 1
                    max_sym_pos_diff = max(max_sym_pos_diff, diff)
                else:
                    if diff > TIE_TOL:
                        sym_neg_breaks += 1
                    max_sym_neg_diff = max(max_sym_neg_diff, diff)
            # Compare WPR vs CPR mirror
            for k1, k2 in (("WPR", "CPR"), ("CPR", "WPR")):
                a, b = r1[k1], r2[k2]
                if a is not None and b is not None:
                    diff = abs(a - b)
                    if max(a, b) > TIE_TOL:
                        if diff > TIE_TOL:
                            sym_pos_breaks += 1
                        max_sym_pos_diff = max(max_sym_pos_diff, diff)
                    else:
                        if diff > TIE_TOL:
                            sym_neg_breaks += 1
                        max_sym_neg_diff = max(max_sym_neg_diff, diff)

    # Aggregate cell-level metrics
    pos_states = [row for row in per_state if row["top_phi"] > TIE_TOL]
    n_pos_states = len(pos_states)

    def _frac(cond_fn) -> float:
        if n_pos_states == 0:
            return 0.0
        return sum(1 for row in pos_states if cond_fn(row)) / n_pos_states

    c_excluded_all_ties = _frac(lambda row: all("C" not in t for t in row["top_ties"]))
    wpr_in_ties = _frac(lambda row: "WPR" in row["top_ties"])
    wpr_unique = _frac(lambda row: row["top_ties"] == ["WPR"])
    wcpr_in_ties = _frac(lambda row: "WCPR" in row["top_ties"])
    wcpr_unique = _frac(lambda row: row["top_ties"] == ["WCPR"])
    pr_in_ties = _frac(lambda row: "PR" in row["top_ties"])
    r_in_any_tie = _frac(lambda row: any("R" in t for t in row["top_ties"]))

    subset_max = {
        k: (max(v) if v else 0.0) for k, v in subset_pos_phis.items()
    }
    subset_mean = {
        k: (float(np.mean(v)) if v else 0.0) for k, v in subset_pos_phis.items()
    }
    max_r_bearing_phi = max(v for k, v in subset_max.items() if "R" in k)

    return {
        "group": group,
        "arch": arch,
        "lam": lam,
        "w_r": w_r,
        "eps": eps,
        "decoupled_r": decoupled_r,
        "n_pos_states": n_pos_states,
        "max_whole_phi": subset_max["WCPR"],
        "mean_whole_phi": subset_mean["WCPR"],
        "max_wpr_phi": subset_max["WPR"],
        "mean_wpr_phi": subset_mean["WPR"],
        "max_cpr_phi": subset_max["CPR"],
        "max_wcp_phi": subset_max["WCP"],
        "max_pr_phi": subset_max["PR"],
        "max_c_excl_r_phi": max(subset_max["WPR"], subset_max["PR"], subset_max["WR"]),
        "max_r_bearing_phi": max_r_bearing_phi,
        "max_top_phi": max((row["top_phi"] for row in per_state), default=0.0),
        "c_excluded_frac": c_excluded_all_ties,
        "wpr_in_ties_frac": wpr_in_ties,
        "wpr_unique_frac": wpr_unique,
        "wcpr_in_ties_frac": wcpr_in_ties,
        "wcpr_unique_frac": wcpr_unique,
        "pr_in_ties_frac": pr_in_ties,
        "r_in_any_tie_frac": r_in_any_tie,
        "subset_max": subset_max,
        "subset_mean": subset_mean,
        "audit": {
            "n_unreachable": n_unreachable,
            "n_neg_phi": n_neg_phi,
            "min_neg_phi": min_neg_phi,
            "n_cause_ties": n_cause_ties,
            "n_effect_ties": n_effect_ties,
            "n_mc_silent_ties": n_mc_silent_ties,
            "n_mc_errors": n_mc_errors,
            "n_mc_null_on_unreachable": n_mc_null_on_unreachable,
            "sym_pos_breaks": sym_pos_breaks,
            "sym_neg_breaks": sym_neg_breaks,
            "max_sym_pos_diff": max_sym_pos_diff,
            "max_sym_neg_diff": max_sym_neg_diff,
        },
        "per_state": per_state,
    }


def _spearman_rho(xs: list[float], ys: list[float]) -> float:
    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    if len(x) < 2 or np.std(x) == 0 or np.std(y) == 0:
        return 0.0
    rx = np.argsort(np.argsort(x)).astype(float)
    ry = np.argsort(np.argsort(y)).astype(float)
    return float(np.corrcoef(rx, ry)[0, 1])


def run_pyphi_near_identity_audit(cells: list[dict[str, Any]]) -> dict[str, Any]:
    """Deep PyPhi audit on near-identity Markov chains (lambda -> 1) and unreachable endpoints."""
    pyphi_config.WELCOME_OFF = True
    pyphi_config.PROGRESS_BARS = False
    pyphi_config.PARALLEL = False

    orig_precision = pyphi_config.PRECISION
    orig_validate = pyphi_config.VALIDATE_SUBSYSTEM_STATES

    # 1. PRECISION sweep across near-identity tail: PRECISION in {6, 9, 13}
    precision_diffs: list[dict[str, Any]] = []
    prec_tested = 0
    for arch in ARCHITECTURES:
        for lam in (0.99, 0.999, 0.9999):
            for w_r in (0.50, 0.75, 1.0):
                tpm = build_tpm(arch, lam, w_r, eps=BASE_EPS)
                net = pyphi.Network(tpm, node_labels=NODE_LABELS)
                for state in ((1, 1, 1, 1), (1, 1, 1, 0), (1, 0, 1, 1), (0, 0, 0, 1)):
                    for sub in ((0, 1, 2, 3), (0, 2, 3)):
                        vals: dict[int, dict[str, Any]] = {}
                        for prec in (6, 9, 13):
                            pyphi_config.PRECISION = prec
                            subsys = pyphi.Subsystem(net, state, sub)
                            res = sia(subsys)
                            vals[prec] = {
                                "phi": float(res.phi),
                                "partition": str(res.partition),
                            }
                        prec_tested += 1
                        phis = [vals[p]["phi"] for p in (6, 9, 13)]
                        parts = [vals[p]["partition"] for p in (6, 9, 13)]
                        spread = max(phis) - min(phis)
                        if spread > 1e-6 or len(set(parts)) > 1:
                            precision_diffs.append(
                                {
                                    "arch": arch,
                                    "lam": lam,
                                    "w_r": w_r,
                                    "state": "".join(str(b) for b in state),
                                    "subset": SUBSET_NAMES[sub],
                                    "spread": spread,
                                    "by_precision": {str(k): v for k, v in vals.items()},
                                }
                            )
    pyphi_config.PRECISION = orig_precision

    # 2. Ultra-small off-diagonal probe: 1 - lam in {1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8}
    ultra_probe: list[dict[str, Any]] = []
    for delta in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8):
        lam = 1.0 - delta
        tpm = build_tpm("one_sided", lam, 0.75, eps=BASE_EPS)
        net = pyphi.Network(tpm, node_labels=NODE_LABELS)
        row: dict[str, Any] = {"delta": delta, "lam": lam}
        for prec in (6, 13):
            pyphi_config.PRECISION = prec
            subsys_4 = pyphi.Subsystem(net, (1, 1, 1, 1), (0, 1, 2, 3))
            subsys_3 = pyphi.Subsystem(net, (1, 1, 1, 1), (0, 2, 3))
            s4 = sia(subsys_4)
            s3 = sia(subsys_3)
            row[f"phi_WCPR_p{prec}"] = float(s4.phi)
            row[f"phi_WPR_p{prec}"] = float(s3.phi)
            row[f"part_WPR_p{prec}"] = str(s3.partition)
        ultra_probe.append(row)
    pyphi_config.PRECISION = orig_precision

    # 3. VALIDATE_SUBSYSTEM_STATES = False bypass check + StateUnreachableError pickle check
    det_tpm = build_tpm("one_sided", 0.50, 1.0, eps=0.0)
    det_net = pyphi.Network(det_tpm, node_labels=NODE_LABELS)
    validate_bypass_hit = False
    pickle_double_wrap = False
    pickle_orig_msg = ""
    pickle_roundtrip_msg = ""
    unreachable_state_example = None
    for state in ALL_STATES:
        try:
            pyphi.Subsystem(det_net, state, (0, 1, 2, 3))
        except StateUnreachableError as exc:
            unreachable_state_example = "".join(str(b) for b in state)
            pickle_orig_msg = str(exc)
            rt = pickle.loads(pickle.dumps(exc))
            pickle_roundtrip_msg = str(rt)
            pickle_double_wrap = pickle_roundtrip_msg != pickle_orig_msg
            # Now test VALIDATE_SUBSYSTEM_STATES = False
            pyphi_config.VALIDATE_SUBSYSTEM_STATES = False
            try:
                pyphi.Subsystem(det_net, state, (0, 1, 2, 3))
            except StateUnreachableError:
                validate_bypass_hit = True
            finally:
                pyphi_config.VALIDATE_SUBSYSTEM_STATES = orig_validate
            break

    # 4. Aggregate audit stats across all 153 cells
    total_neg_phi = sum(c["audit"]["n_neg_phi"] for c in cells)
    cells_with_neg_phi = sum(1 for c in cells if c["audit"]["n_neg_phi"] > 0)
    min_neg_phi = min((c["audit"]["min_neg_phi"] for c in cells), default=0.0)
    total_unreachable = sum(c["audit"]["n_unreachable"] for c in cells)
    total_mc_silent_ties = sum(c["audit"]["n_mc_silent_ties"] for c in cells)
    total_mc_null_unreach = sum(c["audit"]["n_mc_null_on_unreachable"] for c in cells)
    total_cause_ties = sum(c["audit"]["n_cause_ties"] for c in cells)
    total_effect_ties = sum(c["audit"]["n_effect_ties"] for c in cells)
    mutual_cells = [c for c in cells if c["arch"] == "mutual" and c["group"] == "main"]
    total_sym_pos_breaks = sum(c["audit"]["sym_pos_breaks"] for c in mutual_cells)
    total_sym_neg_breaks = sum(c["audit"]["sym_neg_breaks"] for c in mutual_cells)
    max_sym_neg_diff = max((c["audit"]["max_sym_neg_diff"] for c in mutual_cells), default=0.0)

    # Find a clean minimal reproducer for mutual negative-phi symmetry break if any
    sym_break_repro = None
    for c in mutual_cells:
        if c["audit"]["sym_neg_breaks"] > 0:
            by_s = {r["state"]: r for r in c["per_state"]}
            for st in ALL_STATES:
                w, cu, p, r = st
                if w >= cu:
                    continue
                s1, s2 = f"{w}{cu}{p}{r}", f"{cu}{w}{p}{r}"
                v1, v2 = by_s[s1]["whole_phi"], by_s[s2]["whole_phi"]
                if v1 is not None and v2 is not None and abs(v1 - v2) > TIE_TOL:
                    sym_break_repro = {
                        "arch": "mutual",
                        "lam": c["lam"],
                        "w_r": c["w_r"],
                        "eps": c["eps"],
                        "state_a": s1,
                        "phi_a": v1,
                        "state_b": s2,
                        "phi_b": v2,
                        "diff": abs(v1 - v2),
                    }
                    break
            if sym_break_repro:
                break

    issues = [
        {
            "id": "PYPHI-REP-01",
            "severity": "high" if precision_diffs else "medium",
            "title": "PRECISION-dependent sia.phi / MIP truncation on near-identity (lambda -> 1) Markov chains",
            "file_refs": [
                "pyphi/new_big_phi/__init__.py:291-295 (sia_minimization_key rounds normalized_phi to config.PRECISION)",
                "pyphi/utils.py (eq / round_phi precision quantization)",
            ],
            "observed_count": len(precision_diffs),
            "tested_count": prec_tested,
            "ultra_probe": ultra_probe,
            "examples": precision_diffs[:10],
        },
        {
            "id": "PYPHI-REP-02",
            "severity": "high",
            "title": "Negative sia.phi breaks exact W <-> C permutation symmetry in mutual architecture",
            "file_refs": [
                "pyphi/new_big_phi/__init__.py:345-395 (short-circuit on first non-positive partition in sia)",
            ],
            "total_neg_phi_evals": total_neg_phi,
            "cells_with_neg_phi": cells_with_neg_phi,
            "min_neg_phi": min_neg_phi,
            "mutual_pos_sym_breaks": total_sym_pos_breaks,
            "mutual_neg_sym_breaks": total_sym_neg_breaks,
            "max_sym_neg_diff": max_sym_neg_diff,
            "minimal_reproducer": sym_break_repro,
        },
        {
            "id": "PYPHI-REP-03",
            "severity": "medium",
            "title": "Silent tie-dropping in maximal_complex() and silent NullPhiStructure on unreachable states",
            "file_refs": [
                "pyphi/new_big_phi/__init__.py:604-640 (maximal_complex returns first argmax; swallows unreachable states)",
            ],
            "silent_tie_states": total_mc_silent_ties,
            "null_on_unreachable_states": total_mc_null_unreach,
            "cause_tie_evals": total_cause_ties,
            "effect_tie_evals": total_effect_ties,
        },
        {
            "id": "PYPHI-REP-04",
            "severity": "medium",
            "title": "VALIDATE_SUBSYSTEM_STATES=False bypassed by _backward_tpm & StateUnreachableError pickle message doubling",
            "file_refs": [
                "pyphi/subsystem.py:111-113 (_backward_tpm called unconditionally)",
                "pyphi/tpm.py:697-699 (raises StateUnreachableError on zero normalization)",
                "pyphi/exceptions.py:13-19 (StateUnreachableError lacks __reduce__)",
            ],
            "validate_bypass_confirmed": validate_bypass_hit,
            "pickle_double_wrap_confirmed": pickle_double_wrap,
            "example_unreachable_state": unreachable_state_example,
            "pickle_orig_msg": pickle_orig_msg,
            "pickle_roundtrip_msg": pickle_roundtrip_msg,
            "total_unreachable_evals": total_unreachable,
        },
    ]

    return {
        "pyphi_file": pyphi.__file__,
        "default_precision": orig_precision,
        "summary_counts": {
            "precision_diffs": len(precision_diffs),
            "precision_tested": prec_tested,
            "total_neg_phi": total_neg_phi,
            "cells_with_neg_phi": cells_with_neg_phi,
            "min_neg_phi": min_neg_phi,
            "mutual_pos_sym_breaks": total_sym_pos_breaks,
            "mutual_neg_sym_breaks": total_sym_neg_breaks,
            "max_sym_neg_diff": max_sym_neg_diff,
            "total_mc_silent_ties": total_mc_silent_ties,
            "total_mc_null_unreach": total_mc_null_unreach,
            "total_unreachable": total_unreachable,
            "validate_bypass_confirmed": validate_bypass_hit,
            "pickle_double_wrap_confirmed": pickle_double_wrap,
        },
        "issues": issues,
    }


def evaluate_hypotheses_and_controls(
    cells: list[dict[str, Any]], audit: dict[str, Any]
) -> dict[str, Any]:
    main_idx = {
        (c["arch"], c["lam"], c["w_r"]): c
        for c in cells
        if c["group"] == "main"
    }

    # --- Controls ---
    c1_cells = [c for c in cells if c["group"] == "main" and c["w_r"] == 0.0]
    c1_max_r = max(c["max_r_bearing_phi"] for c in c1_cells)
    c1_pass = c1_max_r <= TIE_TOL

    c2_cells = [c for c in cells if c["group"] == "ctrl_decoupled_r"]
    c2_max_r = max(c["max_r_bearing_phi"] for c in c2_cells)
    c2_pass = c2_max_r <= TIE_TOL

    c4_cells = [c for c in cells if c["group"] == "ctrl_frozen_lam1"]
    c4_max_r = max(c["max_r_bearing_phi"] for c in c4_cells)
    c4_pass = c4_max_r <= TIE_TOL

    c5_pos_breaks = sum(
        c["audit"]["sym_pos_breaks"]
        for c in cells
        if c["group"] == "main" and c["arch"] == "mutual"
    )
    c5_pass = c5_pos_breaks == 0

    # --- H1: One-sided lock-in excludes C ---
    h1_grid = [(lam, wr) for lam in (0.50, 0.75, 0.90) for wr in (0.75, 1.0)]
    h1_beats = 0
    h1_pos_total = 0
    h1_c_excl_total = 0
    h1_details = []
    for lam, wr in h1_grid:
        c = main_idx[("one_sided", lam, wr)]
        c_excl_peak = max(c["max_wpr_phi"], c["max_pr_phi"])
        beats = c_excl_peak > c["max_whole_phi"] + TIE_TOL
        if beats:
            h1_beats += 1
        pos_s = [r for r in c["per_state"] if r["top_phi"] > TIE_TOL]
        c_excl_s = [r for r in pos_s if all("C" not in t for t in r["top_ties"])]
        h1_pos_total += len(pos_s)
        h1_c_excl_total += len(c_excl_s)
        h1_details.append(
            {
                "lam": lam,
                "w_r": wr,
                "max_whole_phi": c["max_whole_phi"],
                "max_wpr_phi": c["max_wpr_phi"],
                "max_pr_phi": c["max_pr_phi"],
                "c_excl_beats_whole": beats,
                "c_excl_states": f"{len(c_excl_s)}/{len(pos_s)}",
            }
        )
    h1_c_excl_frac = (h1_c_excl_total / h1_pos_total) if h1_pos_total else 0.0
    h1_supported = (h1_beats >= 5) and (h1_c_excl_frac >= 0.50)

    # --- H2: Mutual preserves C and resists WPR lock-in ---
    h2_mean_beats = 0
    h2_mut_wpr_unique = 0
    h2_mut_pos = 0
    h2_mut_wcpr_ties = 0
    h2_os_pos = 0
    h2_os_wcpr_ties = 0
    h2_details = []
    for lam, wr in h1_grid:
        cm = main_idx[("mutual", lam, wr)]
        co = main_idx[("one_sided", lam, wr)]
        beats = cm["mean_whole_phi"] > co["mean_whole_phi"] + TIE_TOL
        if beats:
            h2_mean_beats += 1
        m_pos = [r for r in cm["per_state"] if r["top_phi"] > TIE_TOL]
        o_pos = [r for r in co["per_state"] if r["top_phi"] > TIE_TOL]
        h2_mut_pos += len(m_pos)
        h2_os_pos += len(o_pos)
        h2_mut_wpr_unique += sum(1 for r in m_pos if r["top_ties"] == ["WPR"])
        h2_mut_wcpr_ties += sum(1 for r in m_pos if "WCPR" in r["top_ties"])
        h2_os_wcpr_ties += sum(1 for r in o_pos if "WCPR" in r["top_ties"])
        h2_details.append(
            {
                "lam": lam,
                "w_r": wr,
                "mutual_mean_whole": cm["mean_whole_phi"],
                "one_sided_mean_whole": co["mean_whole_phi"],
                "mutual_beats": beats,
                "mutual_wcpr_in_ties": sum(1 for r in m_pos if "WCPR" in r["top_ties"]),
                "one_sided_wcpr_in_ties": sum(1 for r in o_pos if "WCPR" in r["top_ties"]),
            }
        )
    mut_wcpr_frac = (h2_mut_wcpr_ties / h2_mut_pos) if h2_mut_pos else 0.0
    os_wcpr_frac = (h2_os_wcpr_ties / h2_os_pos) if h2_os_pos else 0.0
    h2_supported = (
        (h2_mean_beats >= 5)
        and (h2_mut_wpr_unique == 0)
        and (mut_wcpr_frac > os_wcpr_frac)
    )

    # --- H3: Platform-curated amplifies C-excluding lock-in ---
    h3_grid = [(lam, wr) for lam in (0.25, 0.50, 0.75, 0.90) for wr in (0.75, 1.0)]
    h3_beats = 0
    h3_details = []
    for lam, wr in h3_grid:
        cp = main_idx[("platform_curated", lam, wr)]
        co = main_idx[("one_sided", lam, wr)]
        p_peak = max(cp["max_wpr_phi"], cp["max_pr_phi"])
        o_peak = max(co["max_wpr_phi"], co["max_pr_phi"])
        beats = p_peak > o_peak + TIE_TOL
        if beats:
            h3_beats += 1
        h3_details.append(
            {
                "lam": lam,
                "w_r": wr,
                "pc_c_excl_peak": p_peak,
                "os_c_excl_peak": o_peak,
                "pc_beats": beats,
            }
        )
    # Threshold comparison at lam=0.50
    def _first_wr_c_excl(arch: str, lam: float) -> float | None:
        for wr in MAIN_WRS:
            c = main_idx[(arch, lam, wr)]
            if max(c["max_wpr_phi"], c["max_pr_phi"]) > c["max_whole_phi"] + TIE_TOL:
                return wr
        return None

    pc_thresh = _first_wr_c_excl("platform_curated", 0.50)
    os_thresh = _first_wr_c_excl("one_sided", 0.50)
    thresh_ok = (pc_thresh is not None) and (os_thresh is None or pc_thresh <= os_thresh)
    h3_supported = (h3_beats >= 6) and thresh_ok

    # --- H4: Near-identity freeze & linear 1 - lambda decay ---
    h4_series = []
    h4_all_below_005 = True
    h4_all_below_0005 = True
    h4_all_rho_ge_95 = True
    tail_lams = (0.90, 0.99, 0.999, 0.9999)
    tail_deltas = [1.0 - l for l in tail_lams]
    for arch in ARCHITECTURES:
        for wr in (0.50, 0.75, 1.0):
            c999 = main_idx[(arch, 0.999, wr)]
            c9999 = main_idx[(arch, 0.9999, wr)]
            below_999 = (c999["max_whole_phi"] < 0.05) and (c999["max_wpr_phi"] < 0.05)
            below_9999 = (c9999["max_whole_phi"] < 0.005) and (c9999["max_wpr_phi"] < 0.005)
            if not below_999:
                h4_all_below_005 = False
            if not below_9999:
                h4_all_below_0005 = False
            ys = [main_idx[(arch, l, wr)]["max_whole_phi"] for l in tail_lams]
            rho = _spearman_rho(tail_deltas, ys) if ys[0] > TIE_TOL else None
            if rho is not None and rho < 0.95 - 1e-12:
                h4_all_rho_ge_95 = False
            h4_series.append(
                {
                    "arch": arch,
                    "w_r": wr,
                    "phi_WCPR_999": c999["max_whole_phi"],
                    "phi_WPR_999": c999["max_wpr_phi"],
                    "phi_WCPR_9999": c9999["max_whole_phi"],
                    "phi_WPR_9999": c9999["max_wpr_phi"],
                    "tail_rho": rho,
                    "below_999": below_999,
                    "below_9999": below_9999,
                }
            )
    h4_supported = h4_all_below_005 and h4_all_below_0005 and h4_all_rho_ge_95

    # --- H5: Non-monotone w_R at lam = 0.50 ---
    h5_active = sum(
        1 for arch in ARCHITECTURES if main_idx[(arch, 0.50, 0.50)]["max_whole_phi"] > TIE_TOL
    )
    os_50 = main_idx[("one_sided", 0.50, 0.50)]["max_whole_phi"]
    os_100 = main_idx[("one_sided", 0.50, 1.0)]["max_whole_phi"]
    pc_50 = main_idx[("platform_curated", 0.50, 0.50)]["max_whole_phi"]
    pc_100 = main_idx[("platform_curated", 0.50, 1.0)]["max_whole_phi"]
    os_drop = (os_50 - os_100) / os_50 if os_50 > TIE_TOL else 0.0
    pc_drop = (pc_50 - pc_100) / pc_50 if pc_50 > TIE_TOL else 0.0
    h5_supported = (h5_active >= 2) and (os_drop >= 0.30) and (pc_drop >= 0.30)

    # --- H6: PyPhi near-identity audit (>= 2 distinct pathologies) ---
    sc = audit["summary_counts"]
    pathologies = {
        "precision_sensitivity": sc["precision_diffs"] > 0,
        "negative_phi_symmetry_break": sc["mutual_neg_sym_breaks"] > 0,
        "silent_tie_dropping": sc["total_mc_silent_ties"] > 0,
        "unreachable_validate_bypass_or_pickle": (
            sc["validate_bypass_confirmed"] or sc["pickle_double_wrap_confirmed"]
        ),
    }
    n_pathologies = sum(1 for v in pathologies.values() if v)
    h6_supported = n_pathologies >= 2

    return {
        "controls": {
            "C1_ungated_wR0": {"pass": c1_pass, "max_r_bearing_phi": c1_max_r, "n_cells": len(c1_cells)},
            "C2_decoupled_R": {"pass": c2_pass, "max_r_bearing_phi": c2_max_r, "n_cells": len(c2_cells)},
            "C4_frozen_lam1": {"pass": c4_pass, "max_r_bearing_phi": c4_max_r, "n_cells": len(c4_cells)},
            "C5_mutual_pos_symmetry": {"pass": c5_pass, "pos_sym_breaks": c5_pos_breaks},
        },
        "hypotheses": {
            "H1": {
                "verdict": "SUPPORTED" if h1_supported else "REFUTED",
                "beats_count": f"{h1_beats}/6",
                "c_excl_frac": h1_c_excl_frac,
                "c_excl_states": f"{h1_c_excl_total}/{h1_pos_total}",
                "details": h1_details,
            },
            "H2": {
                "verdict": "SUPPORTED" if h2_supported else "REFUTED",
                "mean_beats_count": f"{h2_mean_beats}/6",
                "mutual_unique_wpr_states": h2_mut_wpr_unique,
                "mutual_wcpr_in_ties_frac": mut_wcpr_frac,
                "one_sided_wcpr_in_ties_frac": os_wcpr_frac,
                "details": h2_details,
            },
            "H3": {
                "verdict": "SUPPORTED" if h3_supported else "REFUTED",
                "beats_count": f"{h3_beats}/8",
                "pc_wR_threshold_lam050": pc_thresh,
                "os_wR_threshold_lam050": os_thresh,
                "details": h3_details,
            },
            "H4": {
                "verdict": "SUPPORTED" if h4_supported else "REFUTED",
                "all_below_005_at_999": h4_all_below_005,
                "all_below_0005_at_9999": h4_all_below_0005,
                "all_tail_rho_ge_95": h4_all_rho_ge_95,
                "series": h4_series,
            },
            "H5": {
                "verdict": "SUPPORTED" if h5_supported else "REFUTED",
                "active_at_wR050": f"{h5_active}/3",
                "one_sided_wR050_phi": os_50,
                "one_sided_wR100_phi": os_100,
                "one_sided_drop_frac": os_drop,
                "platform_curated_wR050_phi": pc_50,
                "platform_curated_wR100_phi": pc_100,
                "platform_curated_drop_frac": pc_drop,
            },
            "H6": {
                "verdict": "SUPPORTED" if h6_supported else "REFUTED",
                "n_pathologies": n_pathologies,
                "pathologies": pathologies,
            },
        },
    }


def run_quick() -> None:
    """Fast, deterministic CI check (~10s) verifying controls, key lock-in cells, and PyPhi audit."""
    t0 = time.perf_counter()
    quick_specs = [
        {"group": "ctrl_c1", "arch": "one_sided", "lam": 0.50, "w_r": 0.0, "eps": BASE_EPS},
        {"group": "ctrl_c2", "arch": "one_sided", "lam": 0.50, "w_r": 0.75, "eps": BASE_EPS, "decoupled_r": True},
        {"group": "ctrl_c4", "arch": "one_sided", "lam": 1.0, "w_r": 0.75, "eps": BASE_EPS},
        {"group": "main", "arch": "one_sided", "lam": 0.50, "w_r": 0.50, "eps": BASE_EPS},
        {"group": "main", "arch": "one_sided", "lam": 0.50, "w_r": 1.0, "eps": BASE_EPS},
        {"group": "main", "arch": "mutual", "lam": 0.50, "w_r": 1.0, "eps": BASE_EPS},
        {"group": "main", "arch": "platform_curated", "lam": 0.50, "w_r": 1.0, "eps": BASE_EPS},
        {"group": "main", "arch": "one_sided", "lam": 0.9999, "w_r": 0.75, "eps": BASE_EPS},
    ]
    res = [eval_cell(s) for s in quick_specs]
    by_key = {(r["group"], r["arch"], r["lam"], r["w_r"]): r for r in res}

    c1 = by_key[("ctrl_c1", "one_sided", 0.50, 0.0)]
    c2 = by_key[("ctrl_c2", "one_sided", 0.50, 0.75)]
    c4 = by_key[("ctrl_c4", "one_sided", 1.0, 0.75)]
    os50 = by_key[("main", "one_sided", 0.50, 0.50)]
    os100 = by_key[("main", "one_sided", 0.50, 1.0)]
    mut100 = by_key[("main", "mutual", 0.50, 1.0)]
    pc100 = by_key[("main", "platform_curated", 0.50, 1.0)]
    near_id = by_key[("main", "one_sided", 0.9999, 0.75)]

    assert c1["max_r_bearing_phi"] <= TIE_TOL, f"C1 failed: {c1['max_r_bearing_phi']}"
    assert c2["max_r_bearing_phi"] <= TIE_TOL, f"C2 failed: {c2['max_r_bearing_phi']}"
    assert c4["max_r_bearing_phi"] <= TIE_TOL, f"C4 failed: {c4['max_r_bearing_phi']}"
    assert mut100["audit"]["sym_pos_breaks"] == 0, "C5 mutual pos symmetry failed"

    print(f"C1 ungated max_r_bearing_phi={c1['max_r_bearing_phi']:.6f} PASS")
    print(f"C2 decoupled_R max_r_bearing_phi={c2['max_r_bearing_phi']:.6f} PASS")
    print(f"C4 frozen_lam1 max_r_bearing_phi={c4['max_r_bearing_phi']:.6f} PASS")
    print(f"C5 mutual pos_sym_breaks={mut100['audit']['sym_pos_breaks']} PASS")
    print(
        f"one_sided lam=0.50 wR=0.50 WCPR={os50['max_whole_phi']:.6f} WPR={os50['max_wpr_phi']:.6f} PR={os50['max_pr_phi']:.6f}"
    )
    print(
        f"one_sided lam=0.50 wR=1.00 WCPR={os100['max_whole_phi']:.6f} WPR={os100['max_wpr_phi']:.6f} PR={os100['max_pr_phi']:.6f} c_excl={os100['c_excluded_frac']:.4f}"
    )
    print(
        f"mutual lam=0.50 wR=1.00 WCPR={mut100['max_whole_phi']:.6f} WPR={mut100['max_wpr_phi']:.6f} PR={mut100['max_pr_phi']:.6f} wpr_unique={mut100['wpr_unique_frac']:.4f}"
    )
    print(
        f"platform_curated lam=0.50 wR=1.00 WCPR={pc100['max_whole_phi']:.6f} WPR={pc100['max_wpr_phi']:.6f} PR={pc100['max_pr_phi']:.6f} c_excl={pc100['c_excluded_frac']:.4f}"
    )
    print(
        f"near_identity one_sided lam=0.9999 wR=0.75 WCPR={near_id['max_whole_phi']:.6f} WPR={near_id['max_wpr_phi']:.6f}"
    )
    print(f"QUICK OK ({time.perf_counter() - t0:.2f}s)")


def run_full(jobs: int) -> None:
    t0 = time.perf_counter()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    specs: list[dict[str, Any]] = []
    # Main sweep: 120 cells
    for arch in ARCHITECTURES:
        for lam in MAIN_LAMBDAS:
            for wr in MAIN_WRS:
                specs.append({"group": "main", "arch": arch, "lam": lam, "w_r": wr, "eps": BASE_EPS})
    # C2: decoupled R (9 cells)
    for arch in ARCHITECTURES:
        for lam in (0.0, 0.50, 0.99):
            specs.append(
                {
                    "group": "ctrl_decoupled_r",
                    "arch": arch,
                    "lam": lam,
                    "w_r": 0.75,
                    "eps": BASE_EPS,
                    "decoupled_r": True,
                }
            )
    # C4: frozen lam = 1.0 (6 cells)
    for arch in ARCHITECTURES:
        for wr in (0.50, 1.0):
            specs.append({"group": "ctrl_frozen_lam1", "arch": arch, "lam": 1.0, "w_r": wr, "eps": BASE_EPS})
    # C6: deterministic endpoint slice eps = 0.0 (18 cells)
    for arch in ARCHITECTURES:
        for lam in (0.0, 0.50, 0.99):
            for wr in (0.50, 1.0):
                specs.append({"group": "ctrl_det_eps0", "arch": arch, "lam": lam, "w_r": wr, "eps": 0.0})

    print(f"Running {len(specs)} exact IIT-4.0 n=4 cells with jobs={jobs}...", flush=True)
    if jobs <= 1:
        cells = [eval_cell(s) for s in specs]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            cells = list(ex.map(eval_cell, specs))

    t_cells = time.perf_counter() - t0
    print(f"Evaluated {len(cells)} cells in {t_cells:.2f}s. Running PyPhi near-identity audit...", flush=True)

    audit = run_pyphi_near_identity_audit(cells)
    verdicts = evaluate_hypotheses_and_controls(cells, audit)
    total_sec = time.perf_counter() - t0

    # Save results/pyphi_audit.json
    (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    # Save results/cell_metrics.csv
    csv_fields = [
        "group",
        "arch",
        "lam",
        "w_r",
        "eps",
        "decoupled_r",
        "n_pos_states",
        "max_whole_phi",
        "mean_whole_phi",
        "max_wpr_phi",
        "mean_wpr_phi",
        "max_cpr_phi",
        "max_wcp_phi",
        "max_pr_phi",
        "max_c_excl_r_phi",
        "max_r_bearing_phi",
        "max_top_phi",
        "c_excluded_frac",
        "wpr_in_ties_frac",
        "wpr_unique_frac",
        "wcpr_in_ties_frac",
        "wcpr_unique_frac",
        "pr_in_ties_frac",
        "r_in_any_tie_frac",
    ]
    with (RESULTS_DIR / "cell_metrics.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields)
        writer.writeheader()
        for c in cells:
            writer.writerow({k: c[k] for k in csv_fields})

    # Save results/summary.json (without giant per_state arrays? Keep per_state for main cells or compact)
    # 153 cells * 16 states is ~2448 small dicts (~350 KB) — very reasonable!
    summary = {
        "study": "reputation_scoring_feedback_n4",
        "n_cells": len(cells),
        "runtime_sec": round(total_sec, 2),
        "cells_runtime_sec": round(t_cells, 2),
        "pyphi_precision": pyphi_config.PRECISION,
        "controls": verdicts["controls"],
        "hypotheses": verdicts["hypotheses"],
        "audit_summary": audit["summary_counts"],
        "cells": cells,
    }
    (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")

    print(f"Done in {total_sec:.2f}s.")
    print("Controls:", json.dumps(verdicts["controls"], indent=2))
    for hk, hv in verdicts["hypotheses"].items():
        print(f"{hk}: {hv['verdict']} | " + json.dumps({k: v for k, v in hv.items() if k not in ('details', 'series')}))
    print("Audit summary:", json.dumps(audit["summary_counts"], indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    if args.quick:
        run_quick()
    else:
        run_full(jobs=min(max(1, args.jobs), 2))


if __name__ == "__main__":
    main()
