#!/usr/bin/env python3
"""Exact IIT 4.0 study of member turnover and institutional memory in a 4-node triad.

Nodes: S (Senior, 0), J (Junior, 1), P (Platform, 2), M (Memory/Playbook, 3).
Baseline execution noise: eps = 0.05.
Turnover rates: p_turn in {0.0, 0.05, 0.10, 0.20, 0.35, 0.50, 0.70, 0.85, 1.0}.
Panels: J_only (J resets to Bern(0.5) with prob p_turn) and SJ_sym (both S and J).
Rules: AND (conjunctive) and XOR (parity).
Architectures: A1 (exogenous M), A2 (shared playbook), A3 (platform-proprietary M),
               A4 (mutual apprenticeship).

Uses PyPhi pinned b78d0e342 (with one-file graphillion stub; whole-system sia does not
call graphillion).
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
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import Network, Subsystem
from pyphi.new_big_phi import maximal_complex, sia, system_intrinsic_information

pyphi.config.PARALLEL = False
pyphi.config.PROGRESS_BARS = False

NODES = ("S", "J", "P", "M")
EPS = 0.05
ARCHS = ("A1", "A2", "A3", "A4")
RULES = ("AND", "XOR")
PANELS = ("J_only", "SJ_sym")
P_TURNS = (0.0, 0.05, 0.10, 0.20, 0.35, 0.50, 0.70, 0.85, 1.0)
TIE_TOL = 1e-9
ZERO_TOL = 1e-12

SUBSETS: tuple[tuple[int, ...], ...] = tuple(
    sub
    for r in (2, 3, 4)
    for sub in itertools.combinations(range(4), r)
)
SUBSET_NAMES: dict[tuple[int, ...], str] = {
    sub: "".join(NODES[i] for i in sub) for sub in SUBSETS
}
ALL_STATES: tuple[tuple[int, int, int, int], ...] = tuple(
    itertools.product((0, 1), repeat=4)
)


def state_str(s: tuple[int, ...]) -> str:
    return "".join(str(b) for b in s)


def _gate2(rule: str, a: int, b: int) -> int:
    if rule == "AND":
        return a & b
    if rule == "XOR":
        return a ^ b
    raise ValueError(f"Unknown rule: {rule}")


def _gate3(rule: str, a: int, b: int, c: int) -> int:
    if rule == "AND":
        return a & b & c
    if rule == "XOR":
        return a ^ b ^ c
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm(arch: str, rule: str, panel: str, p_turn: float, eps: float = EPS) -> np.ndarray:
    """Return (2, 2, 2, 2, 4) state-by-node TPM indexed by (s, j, p, m, node)."""
    tpm = np.zeros((2, 2, 2, 2, 4), dtype=np.float64)
    for s, j, p, m in ALL_STATES:
        if arch == "A1":
            f_s = p
            f_j = p
            f_p = _gate2(rule, s, j)
            q_s = eps + (1.0 - 2.0 * eps) * f_s
            q_j = eps + (1.0 - 2.0 * eps) * f_j
            q_p = eps + (1.0 - 2.0 * eps) * f_p
            q_m = 0.5  # exogenous M
        elif arch == "A2":
            f_s = _gate2(rule, p, m)
            f_j = _gate2(rule, p, m)
            f_p = _gate2(rule, s, j)
            f_m = _gate3(rule, s, j, p)
            q_s = eps + (1.0 - 2.0 * eps) * f_s
            q_j = eps + (1.0 - 2.0 * eps) * f_j
            q_p = eps + (1.0 - 2.0 * eps) * f_p
            q_m = eps + (1.0 - 2.0 * eps) * f_m
        elif arch == "A3":
            f_s = p
            f_j = p
            f_p = _gate3(rule, s, j, m)
            f_m = p
            q_s = eps + (1.0 - 2.0 * eps) * f_s
            q_j = eps + (1.0 - 2.0 * eps) * f_j
            q_p = eps + (1.0 - 2.0 * eps) * f_p
            q_m = eps + (1.0 - 2.0 * eps) * f_m
        elif arch == "A4":
            f_s = _gate3(rule, p, j, m)
            f_j = _gate2(rule, p, s)
            f_p = _gate2(rule, s, j)
            f_m = _gate2(rule, s, p)
            q_s = eps + (1.0 - 2.0 * eps) * f_s
            q_j = eps + (1.0 - 2.0 * eps) * f_j
            q_p = eps + (1.0 - 2.0 * eps) * f_p
            q_m = eps + (1.0 - 2.0 * eps) * f_m
        else:
            raise ValueError(f"Unknown arch: {arch}")

        if panel == "J_only":
            p_s = q_s
            p_j = (1.0 - p_turn) * q_j + p_turn * 0.5
        elif panel == "SJ_sym":
            p_s = (1.0 - p_turn) * q_s + p_turn * 0.5
            p_j = (1.0 - p_turn) * q_j + p_turn * 0.5
        else:
            raise ValueError(f"Unknown panel: {panel}")

        tpm[s, j, p, m, 0] = p_s
        tpm[s, j, p, m, 1] = p_j
        tpm[s, j, p, m, 2] = q_p
        tpm[s, j, p, m, 3] = q_m
    return tpm


def evaluate_cell(task: tuple[str, str, str, float]) -> dict[str, Any]:
    """Compute exact IIT 4.0 SIA across all 16 states and 11 multi-node subsets."""
    arch, rule, panel, p_turn = task
    pyphi.config.PARALLEL = False
    pyphi.config.PROGRESS_BARS = False

    t0 = time.perf_counter()
    tpm = build_tpm(arch, rule, panel, p_turn, EPS)
    net = Network(tpm, node_labels=NODES)

    subset_state_phi: dict[str, dict[str, float]] = {SUBSET_NAMES[sub]: {} for sub in SUBSETS}
    subset_state_mip: dict[str, dict[str, str]] = {SUBSET_NAMES[sub]: {} for sub in SUBSETS}
    warnings_seen: list[str] = []
    neg_phi_events: list[dict[str, Any]] = []
    sia_tie_events = 0
    sys_state_cause_ties = 0
    sys_state_effect_ties = 0

    with warnings.catch_warnings(record=True) as wrec:
        warnings.simplefilter("always")
        for s in ALL_STATES:
            s_key = state_str(s)
            for sub in SUBSETS:
                sub_name = SUBSET_NAMES[sub]
                subsys = Subsystem(net, s, sub)
                res = sia(subsys)
                phi = float(res.phi)
                subset_state_phi[sub_name][s_key] = phi
                subset_state_mip[sub_name][s_key] = str(res.partition)

                if getattr(res, "ties", None):
                    if len(res.ties) > 1:
                        sia_tie_events += 1
                if phi < -ZERO_TOL:
                    neg_phi_events.append(
                        {
                            "arch": arch,
                            "rule": rule,
                            "panel": panel,
                            "p_turn": p_turn,
                            "state": s_key,
                            "subset": sub_name,
                            "phi": phi,
                            "mip": str(res.partition),
                        }
                    )
                if sub_name == "SJPM":
                    try:
                        sii = system_intrinsic_information(subsys)
                        c_ties = len(getattr(sii.cause, "ties", ()) or ())
                        e_ties = len(getattr(sii.effect, "ties", ()) or ())
                        if c_ties > 1:
                            sys_state_cause_ties += 1
                        if e_ties > 1:
                            sys_state_effect_ties += 1
                    except Exception:
                        pass
        for w in wrec:
            warnings_seen.append(f"{w.category.__name__}: {w.message}")

    subset_summary: dict[str, dict[str, Any]] = {}
    for sub in SUBSETS:
        sub_name = SUBSET_NAMES[sub]
        vals = subset_state_phi[sub_name]
        phi_max = max(vals.values())
        phi_min = min(vals.values())
        phi_mean = float(sum(vals.values()) / len(vals))
        peak_states = sorted([k for k, v in vals.items() if v >= phi_max - TIE_TOL])
        peak_mip = subset_state_mip[sub_name][peak_states[0]]
        subset_summary[sub_name] = {
            "phi_max": round(phi_max, 9),
            "phi_mean": round(phi_mean, 9),
            "phi_min": round(phi_min, 9),
            "peak_states": peak_states,
            "peak_mip": peak_mip,
            "n_neg_states": sum(1 for v in vals.values() if v < -ZERO_TOL),
        }

    top_phi = max(v["phi_max"] for v in subset_summary.values())
    if top_phi <= ZERO_TOL:
        top_ties: list[str] = []
    else:
        top_ties = [
            SUBSET_NAMES[sub]
            for sub in SUBSETS
            if subset_summary[SUBSET_NAMES[sub]]["phi_max"] >= top_phi - TIE_TOL
        ]

    # Per-state maximal complex tie statistics
    per_state_multi_ties: list[dict[str, Any]] = []
    n_pos_states = 0
    for s in ALL_STATES:
        s_key = state_str(s)
        s_max = max(subset_state_phi[SUBSET_NAMES[sub]][s_key] for sub in SUBSETS)
        if s_max > ZERO_TOL:
            n_pos_states += 1
            s_ties = [
                SUBSET_NAMES[sub]
                for sub in SUBSETS
                if subset_state_phi[SUBSET_NAMES[sub]][s_key] >= s_max - TIE_TOL
            ]
            if len(s_ties) > 1:
                per_state_multi_ties.append(
                    {"state": s_key, "top_phi": round(s_max, 9), "ties": s_ties}
                )

    elapsed = time.perf_counter() - t0
    return {
        "arch": arch,
        "rule": rule,
        "panel": panel,
        "p_turn": p_turn,
        "eps": EPS,
        "elapsed_s": round(elapsed, 3),
        "whole_phi": subset_summary["SJPM"]["phi_max"],
        "whole_phi_mean": subset_summary["SJPM"]["phi_mean"],
        "whole_peak_states": subset_summary["SJPM"]["peak_states"],
        "whole_peak_mip": subset_summary["SJPM"]["peak_mip"],
        "top_phi": round(top_phi, 9),
        "top_ties": top_ties,
        "human_inclusive_top": bool(top_ties) and all(("S" in t or "J" in t) for t in top_ties),
        "subsets": subset_summary,
        "audit": {
            "n_pos_states": n_pos_states,
            "n_multi_tie_states": len(per_state_multi_ties),
            "sample_multi_tie_states": per_state_multi_ties[:3],
            "sia_tie_events": sia_tie_events,
            "sys_state_cause_ties": sys_state_cause_ties,
            "sys_state_effect_ties": sys_state_effect_ties,
            "neg_phi_events": neg_phi_events,
            "warnings": sorted(set(warnings_seen)),
        },
    }


def run_pyphi_audit(cells: list[dict[str, Any]]) -> dict[str, Any]:
    """Run targeted PyPhi upstream diagnostics on findings from the grid."""
    all_neg = [e for c in cells for e in c["audit"]["neg_phi_events"]]
    all_warnings = sorted({w for c in cells for w in c["audit"]["warnings"]})
    total_pos_states = sum(c["audit"]["n_pos_states"] for c in cells)
    total_multi_tie_states = sum(c["audit"]["n_multi_tie_states"] for c in cells)
    total_sia_ties = sum(c["audit"]["sia_tie_events"] for c in cells)
    total_cause_ties = sum(c["audit"]["sys_state_cause_ties"] for c in cells)
    total_effect_ties = sum(c["audit"]["sys_state_effect_ties"] for c in cells)

    # 1. Test maximal_complex() silent tie-dropping on up to 8 multi-tie states
    mc_tie_checks: list[dict[str, Any]] = []
    for c in cells:
        if not c["audit"]["sample_multi_tie_states"]:
            continue
        if len(mc_tie_checks) >= 8:
            break
        sample = c["audit"]["sample_multi_tie_states"][0]
        s = tuple(int(ch) for ch in sample["state"])
        tpm = build_tpm(c["arch"], c["rule"], c["panel"], c["p_turn"], EPS)
        net = Network(tpm, node_labels=NODES)
        mc = maximal_complex(net, s)
        mc_nodes = "".join(NODES[i] for i in mc.node_indices)
        mc_ties = len(getattr(mc, "ties", ()) or ())
        mc_tie_checks.append(
            {
                "arch": c["arch"],
                "rule": c["rule"],
                "panel": c["panel"],
                "p_turn": c["p_turn"],
                "state": sample["state"],
                "true_top_ties": sample["ties"],
                "true_top_phi": sample["top_phi"],
                "maximal_complex_returned": mc_nodes,
                "maximal_complex_phi": round(float(mc.phi), 9),
                "maximal_complex_ties_attr_len": mc_ties,
                "silently_dropped_tied_subsets": len(sample["ties"]) > 1 and mc_ties <= 1,
            }
        )

    # 2. Test permutation-symmetry breaking on up to 5 negative-phi events
    neg_perm_checks: list[dict[str, Any]] = []
    seen_neg_keys: set[tuple[Any, ...]] = set()
    for ev in all_neg:
        key = (ev["arch"], ev["rule"], ev["panel"], ev["p_turn"], ev["state"], ev["subset"])
        if key in seen_neg_keys:
            continue
        seen_neg_keys.add(key)
        if len(neg_perm_checks) >= 5:
            break
        tpm = build_tpm(ev["arch"], ev["rule"], ev["panel"], ev["p_turn"], EPS)
        s = tuple(int(ch) for ch in ev["state"])
        sub = tuple(NODES.index(ch) for ch in ev["subset"])
        # Reverse node ordering permutation (3, 2, 1, 0)
        perm = (3, 2, 1, 0)
        tpm_p = np.transpose(tpm, perm + (4,))[..., list(perm)]
        s_p = tuple(s[i] for i in perm)
        inv_perm = {old: new for new, old in enumerate(perm)}
        sub_p = tuple(sorted(inv_perm[i] for i in sub))
        net_p = Network(tpm_p, node_labels=tuple(NODES[i] for i in perm))
        phi_p = float(sia(Subsystem(net_p, s_p, sub_p)).phi)
        neg_perm_checks.append(
            {
                **ev,
                "reversed_order_phi": round(phi_p, 9),
                "abs_diff": round(abs(ev["phi"] - phi_p), 9),
                "symmetry_broken": abs(ev["phi"] - phi_p) > 1e-9,
            }
        )

    # 3. Test PRECISION sensitivity (6 vs 13) on boundary cells (A3 p_turn=0.05, 0.10, 0.20)
    prec_checks: list[dict[str, Any]] = []
    orig_prec = pyphi.config.PRECISION
    try:
        for arch, rule, p_turn in [("A3", "AND", 0.05), ("A3", "XOR", 0.05), ("A2", "AND", 0.10), ("A4", "XOR", 0.10)]:
            tpm = build_tpm(arch, rule, "J_only", p_turn, EPS)
            net = Network(tpm, node_labels=NODES)
            diffs = []
            for s in ((1, 1, 1, 1), (0, 0, 0, 0), (1, 0, 1, 1)):
                pyphi.config.PRECISION = 13
                p13 = float(sia(Subsystem(net, s, (0, 1, 2, 3))).phi)
                pyphi.config.PRECISION = 6
                p6 = float(sia(Subsystem(net, s, (0, 1, 2, 3))).phi)
                if abs(p13 - p6) > 1e-5:
                    diffs.append({"state": state_str(s), "phi_p13": p13, "phi_p6": p6, "diff": abs(p13 - p6)})
            prec_checks.append({"arch": arch, "rule": rule, "p_turn": p_turn, "diffs_gt_1e5": diffs})
    finally:
        pyphi.config.PRECISION = orig_prec

    return {
        "pyphi_version": getattr(pyphi, "__version__", "1.2.1.dev1470+gb78d0e342"),
        "pyphi_file": pyphi.__file__,
        "default_precision": orig_prec,
        "graphillion_stub": True,
        "total_cells": len(cells),
        "total_positive_states": total_pos_states,
        "total_multi_tie_states": total_multi_tie_states,
        "total_sia_partition_tie_events": total_sia_ties,
        "total_sjpm_cause_state_ties": total_cause_ties,
        "total_sjpm_effect_state_ties": total_effect_ties,
        "neg_phi_event_count": len(all_neg),
        "neg_phi_cells": len({(e["arch"], e["rule"], e["panel"], e["p_turn"]) for e in all_neg}),
        "min_neg_phi": min((e["phi"] for e in all_neg), default=0.0),
        "warnings": all_warnings,
        "maximal_complex_tie_checks": mc_tie_checks,
        "neg_phi_permutation_checks": neg_perm_checks,
        "precision_checks": prec_checks,
    }


def evaluate_hypotheses(cells: list[dict[str, Any]]) -> dict[str, Any]:
    """Score H1-H6 and Controls C1-C3 strictly against hypotheses.md."""
    by_key = {(c["arch"], c["rule"], c["panel"], c["p_turn"]): c for c in cells}

    # C1: Exogenous M in A1
    c1_a1_cells = [c for c in cells if c["arch"] == "A1"]
    c1_m_zero = all(
        c["subsets"][sub]["phi_max"] <= ZERO_TOL
        for c in c1_a1_cells
        for sub in c["subsets"]
        if "M" in sub
    )
    c1_sjp_pos = all(
        by_key[("A1", r, p, 0.0)]["subsets"]["SJP"]["phi_max"] > ZERO_TOL
        for r in RULES
        for p in PANELS
    )
    c1_pass = c1_m_zero and c1_sjp_pos

    # C2: Panel identity at p_turn = 0.0
    c2_max_tpm_diff = 0.0
    c2_max_phi_diff = 0.0
    for a in ARCHS:
        for r in RULES:
            t1 = build_tpm(a, r, "J_only", 0.0, EPS)
            t2 = build_tpm(a, r, "SJ_sym", 0.0, EPS)
            c2_max_tpm_diff = max(c2_max_tpm_diff, float(np.max(np.abs(t1 - t2))))
            c_j = by_key[(a, r, "J_only", 0.0)]
            c_sj = by_key[(a, r, "SJ_sym", 0.0)]
            for sub in c_j["subsets"]:
                c2_max_phi_diff = max(
                    c2_max_phi_diff,
                    abs(c_j["subsets"][sub]["phi_max"] - c_sj["subsets"][sub]["phi_max"]),
                )
    c2_pass = c2_max_tpm_diff == 0.0 and c2_max_phi_diff <= ZERO_TOL

    # C3: {P, M} turnover invariance in A3
    c3_spreads: dict[str, float] = {}
    for r in RULES:
        for p in PANELS:
            vals = [by_key[("A3", r, p, pt)]["subsets"]["PM"]["phi_max"] for pt in P_TURNS]
            c3_spreads[f"{r}_{p}"] = round(max(vals) - min(vals), 12)
    c3_pass = all(sp < 1e-12 for sp in c3_spreads.values())

    # H1: A3 platform-memory takeover at 0 < p_turn* <= 0.50 in all 4 (panel, rule)
    h1_details: dict[str, Any] = {}
    h1_all = True
    for r in RULES:
        for p in PANELS:
            pm_at_0 = "PM" in by_key[("A3", r, p, 0.0)]["top_ties"]
            first_pm = next(
                (pt for pt in P_TURNS if "PM" in by_key[("A3", r, p, pt)]["top_ties"]),
                None,
            )
            ok = (not pm_at_0) and (first_pm is not None) and (0.0 < first_pm <= 0.50)
            h1_details[f"{r}_{p}"] = {
                "pm_in_top_at_0": pm_at_0,
                "first_pm_p_turn": first_pm,
                "top_ties_at_0": by_key[("A3", r, p, 0.0)]["top_ties"],
                "pass": ok,
            }
            if not ok:
                h1_all = False

    # H2: A2 and A4 human-inclusive for all p_turn < 1.0 (64/64) AND at least one preserves SJPM to strictly higher p_turn than A3
    h2_cells = [
        by_key[(a, r, p, pt)]
        for a in ("A2", "A4")
        for r in RULES
        for p in PANELS
        for pt in P_TURNS
        if pt < 1.0
    ]
    h2_human_count = sum(1 for c in h2_cells if c["human_inclusive_top"])
    max_sjpm_pt: dict[str, dict[str, float | None]] = {}
    h2_beats_a3 = False
    for r in RULES:
        for p in PANELS:
            key = f"{r}_{p}"
            max_sjpm_pt[key] = {}
            for a in ("A2", "A3", "A4"):
                pts = [pt for pt in P_TURNS if "SJPM" in by_key[(a, r, p, pt)]["top_ties"]]
                max_sjpm_pt[key][a] = max(pts) if pts else None
            a3_v = max_sjpm_pt[key]["A3"]
            for a in ("A2", "A4"):
                av = max_sjpm_pt[key][a]
                if av is not None and (a3_v is None or av > a3_v):
                    h2_beats_a3 = True
    h2_pass = (h2_human_count == len(h2_cells)) and h2_beats_a3

    # H3: Under J_only, A4 whole_phi > A2 whole_phi at p_turn in {0.10, 0.20, 0.35, 0.50} for both AND and XOR (8/8)
    h3_checks = []
    for r in RULES:
        for pt in (0.10, 0.20, 0.35, 0.50):
            a4_v = by_key[("A4", r, "J_only", pt)]["whole_phi"]
            a2_v = by_key[("A2", r, "J_only", pt)]["whole_phi"]
            h3_checks.append(
                {"rule": r, "p_turn": pt, "A4": a4_v, "A2": a2_v, "A4_gt_A2": a4_v > a2_v + TIE_TOL}
            )
    h3_pass = all(x["A4_gt_A2"] for x in h3_checks)

    # H4: Monotonic whole_phi decay for A2, A3, A4 + SJ_sym < J_only on interior p_turn
    h4_mono_violations = []
    for a in ("A2", "A3", "A4"):
        for r in RULES:
            for p in PANELS:
                vals = [by_key[(a, r, p, pt)]["whole_phi"] for pt in P_TURNS]
                for i in range(len(vals) - 1):
                    if vals[i + 1] > vals[i] + TIE_TOL:
                        h4_mono_violations.append(
                            {
                                "arch": a,
                                "rule": r,
                                "panel": p,
                                "p_from": P_TURNS[i],
                                "p_to": P_TURNS[i + 1],
                                "v_from": vals[i],
                                "v_to": vals[i + 1],
                            }
                        )
    h4_sym_violations = []
    for a in ("A2", "A3", "A4"):
        for r in RULES:
            for pt in (0.05, 0.10, 0.20, 0.35, 0.50, 0.70, 0.85):
                vj = by_key[(a, r, "J_only", pt)]["whole_phi"]
                vsj = by_key[(a, r, "SJ_sym", pt)]["whole_phi"]
                if vj > ZERO_TOL and not (vsj < vj - TIE_TOL):
                    h4_sym_violations.append(
                        {"arch": a, "rule": r, "p_turn": pt, "J_only": vj, "SJ_sym": vsj}
                    )
    h4_pass = (len(h4_mono_violations) == 0) and (len(h4_sym_violations) == 0)

    # H5: XOR > AND whole_phi at p_turn = 0 in A2, A3, A4 AND XOR retains SJPM in top_ties to >= AND
    h5_zero_checks = []
    for a in ("A2", "A3", "A4"):
        vx = by_key[(a, "XOR", "J_only", 0.0)]["whole_phi"]
        va = by_key[(a, "AND", "J_only", 0.0)]["whole_phi"]
        h5_zero_checks.append({"arch": a, "XOR": vx, "AND": va, "XOR_gt_AND": vx > va + TIE_TOL})
    h5_ret_checks = []
    for a in ("A2", "A3", "A4"):
        for p in PANELS:
            x_pts = [pt for pt in P_TURNS if "SJPM" in by_key[(a, "XOR", p, pt)]["top_ties"]]
            a_pts = [pt for pt in P_TURNS if "SJPM" in by_key[(a, "AND", p, pt)]["top_ties"]]
            x_max = max(x_pts) if x_pts else -1.0
            a_max = max(a_pts) if a_pts else -1.0
            h5_ret_checks.append(
                {"arch": a, "panel": p, "XOR_max_pt": x_max, "AND_max_pt": a_max, "XOR_ge_AND": x_max >= a_max}
            )
    h5_pass = all(x["XOR_gt_AND"] for x in h5_zero_checks) and all(x["XOR_ge_AND"] for x in h5_ret_checks)

    # H6: Complete turnover boundary at p_turn = 1.0
    h6_j_whole_zero = all(
        by_key[(a, r, "J_only", 1.0)]["whole_phi"] <= ZERO_TOL for a in ARCHS for r in RULES
    )
    h6_j_spm_mem = all(
        by_key[(a, r, "J_only", 1.0)]["subsets"]["SPM"]["phi_max"] > ZERO_TOL
        for a in ("A2", "A3", "A4")
        for r in RULES
    )
    h6_j_a1 = all(
        by_key[("A1", r, "J_only", 1.0)]["subsets"]["SPM"]["phi_max"] <= ZERO_TOL
        and by_key[("A1", r, "J_only", 1.0)]["subsets"]["SP"]["phi_max"] > ZERO_TOL
        for r in RULES
    )
    h6_sj_a3 = all(
        by_key[("A3", r, "SJ_sym", 1.0)]["subsets"]["PM"]["phi_max"] > ZERO_TOL for r in RULES
    )
    h6_sj_others_zero = all(
        by_key[(a, r, "SJ_sym", 1.0)]["top_phi"] <= ZERO_TOL
        for a in ("A1", "A2", "A4")
        for r in RULES
    )
    h6_pass = h6_j_whole_zero and h6_j_spm_mem and h6_j_a1 and h6_sj_a3 and h6_sj_others_zero

    return {
        "controls": {
            "C1": {"pass": c1_pass, "m_zero_all_36": c1_m_zero, "sjp_pos_at_0": c1_sjp_pos},
            "C2": {"pass": c2_pass, "max_tpm_diff": c2_max_tpm_diff, "max_phi_diff": c2_max_phi_diff},
            "C3": {"pass": c3_pass, "pm_spreads": c3_spreads},
        },
        "hypotheses": {
            "H1": {"verdict": "SUPPORTED" if h1_all else "REFUTED", "details": h1_details},
            "H2": {
                "verdict": "SUPPORTED" if h2_pass else "REFUTED",
                "human_inclusive_count": f"{h2_human_count}/{len(h2_cells)}",
                "max_sjpm_p_turn": max_sjpm_pt,
                "beats_a3": h2_beats_a3,
            },
            "H3": {"verdict": "SUPPORTED" if h3_pass else "REFUTED", "checks": h3_checks},
            "H4": {
                "verdict": "SUPPORTED" if h4_pass else "REFUTED",
                "mono_violations": h4_mono_violations,
                "sym_violations": h4_sym_violations,
            },
            "H5": {
                "verdict": "SUPPORTED" if h5_pass else "REFUTED",
                "zero_checks": h5_zero_checks,
                "retention_checks": h5_ret_checks,
            },
            "H6": {
                "verdict": "SUPPORTED" if h6_pass else "REFUTED",
                "j_whole_zero": h6_j_whole_zero,
                "j_spm_mem_pos": h6_j_spm_mem,
                "j_a1_sp_pos": h6_j_a1,
                "sj_a3_pm_pos": h6_sj_a3,
                "sj_others_zero": h6_sj_others_zero,
            },
        },
    }


def run_quick(jobs: int) -> None:
    """Fast (< 30s) reproduction check on key boundary and interior cells."""
    t0 = time.perf_counter()
    quick_tasks = [
        ("A1", "AND", "J_only", 0.0),
        ("A2", "AND", "J_only", 0.0),
        ("A2", "XOR", "J_only", 0.0),
        ("A3", "AND", "J_only", 0.0),
        ("A3", "AND", "J_only", 0.35),
        ("A3", "AND", "SJ_sym", 1.0),
        ("A4", "AND", "J_only", 0.0),
        ("A4", "AND", "J_only", 1.0),
        ("A4", "XOR", "J_only", 0.0),
    ]
    results = []
    with ProcessPoolExecutor(max_workers=min(jobs, 2)) as ex:
        futs = [ex.submit(evaluate_cell, t) for t in quick_tasks]
        for fut in as_completed(futs):
            results.append(fut.result())
    results.sort(key=lambda c: (c["arch"], c["rule"], c["panel"], c["p_turn"]))
    elapsed = time.perf_counter() - t0
    for c in results:
        print(
            f"{c['arch']} {c['rule']} {c['panel']} p={c['p_turn']:.2f}: "
            f"whole={c['whole_phi']:.6f} top={c['top_phi']:.6f} "
            f"ties={','.join(c['top_ties']) or 'NONE'} "
            f"SPM={c['subsets']['SPM']['phi_max']:.6f} PM={c['subsets']['PM']['phi_max']:.6f}"
        )
    print(f"QUICK RUN COMPLETE in {elapsed:.2f}s ({len(results)} cells)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Institutional memory & turnover n=4 exact IIT 4.0 study")
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    parser.add_argument("--write", action="store_true", help="Write results/ artifacts")
    parser.add_argument("--quick", action="store_true", help="Run fast CI reproduction slice (<30s)")
    args = parser.parse_args()

    jobs = max(1, min(args.jobs, 2))
    if args.quick:
        run_quick(jobs)
        return

    t0 = time.perf_counter()
    # Deduplicate p_turn = 0.0 across panels (compute once, verify TPM identity in C2)
    unique_tasks: list[tuple[str, str, str, float]] = []
    for a in ARCHS:
        for r in RULES:
            unique_tasks.append((a, r, "J_only", 0.0))
            for p in PANELS:
                for pt in P_TURNS:
                    if pt > 0.0:
                        unique_tasks.append((a, r, p, pt))

    computed: list[dict[str, Any]] = []
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        futs = {ex.submit(evaluate_cell, t): t for t in unique_tasks}
        for i, fut in enumerate(as_completed(futs), 1):
            res = fut.result()
            computed.append(res)
            if i % 20 == 0 or i == len(unique_tasks):
                print(f"[{i}/{len(unique_tasks)}] elapsed={time.perf_counter() - t0:.1f}s", flush=True)

    # Duplicate p_turn = 0.0 into SJ_sym after verifying bit-identical TPMs
    cells = list(computed)
    for c in computed:
        if c["panel"] == "J_only" and c["p_turn"] == 0.0:
            c_copy = json.loads(json.dumps(c))
            c_copy["panel"] = "SJ_sym"
            for ev in c_copy["audit"]["neg_phi_events"]:
                ev["panel"] = "SJ_sym"
            cells.append(c_copy)

    cells.sort(key=lambda c: (ARCHS.index(c["arch"]), RULES.index(c["rule"]), PANELS.index(c["panel"]), c["p_turn"]))
    verdicts = evaluate_hypotheses(cells)
    audit = run_pyphi_audit(cells)
    total_elapsed = round(time.perf_counter() - t0, 2)

    print(f"\n=== FULL RUN COMPLETE: {len(cells)} cells ({len(unique_tasks)} unique) in {total_elapsed}s ===")
    for k, v in verdicts["controls"].items():
        print(f"Control {k}: {'PASS' if v['pass'] else 'FAIL'} | {v}")
    for k, v in verdicts["hypotheses"].items():
        print(f"{k}: {v['verdict']}")
    print(
        f"Audit: neg_phi={audit['neg_phi_event_count']} ({audit['neg_phi_cells']} cells), "
        f"multi_tie_states={audit['total_multi_tie_states']}/{audit['total_positive_states']}, "
        f"sia_ties={audit['total_sia_partition_tie_events']}, "
        f"sys_state_ties=(C:{audit['total_sjpm_cause_state_ties']}, E:{audit['total_sjpm_effect_state_ties']})"
    )

    if args.write:
        res_dir = Path(__file__).resolve().parent / "results"
        res_dir.mkdir(parents=True, exist_ok=True)

        payload = {
            "study": "institutional_memory_turnover_n4",
            "eps": EPS,
            "pyphi_version": audit["pyphi_version"],
            "total_elapsed_s": total_elapsed,
            "unique_networks": len(unique_tasks),
            "total_cells": len(cells),
            "verdicts": verdicts,
            "cells": cells,
        }
        (res_dir / "results.json").write_text(json.dumps(payload, indent=2) + "\n")
        (res_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

        with (res_dir / "summary.csv").open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(
                [
                    "arch", "rule", "panel", "p_turn", "whole_phi", "whole_phi_mean",
                    "top_phi", "top_ties", "human_inclusive_top",
                    "phi_SJP", "phi_SPM", "phi_SJM", "phi_JPM",
                    "phi_SJ", "phi_SP", "phi_SM", "phi_JP", "phi_JM", "phi_PM",
                    "whole_peak_mip",
                ]
            )
            for c in cells:
                s = c["subsets"]
                writer.writerow(
                    [
                        c["arch"], c["rule"], c["panel"], f"{c['p_turn']:.2f}",
                        f"{c['whole_phi']:.9f}", f"{c['whole_phi_mean']:.9f}",
                        f"{c['top_phi']:.9f}", "|".join(c["top_ties"]), int(c["human_inclusive_top"]),
                        f"{s['SJP']['phi_max']:.9f}", f"{s['SPM']['phi_max']:.9f}",
                        f"{s['SJM']['phi_max']:.9f}", f"{s['JPM']['phi_max']:.9f}",
                        f"{s['SJ']['phi_max']:.9f}", f"{s['SP']['phi_max']:.9f}",
                        f"{s['SM']['phi_max']:.9f}", f"{s['JP']['phi_max']:.9f}",
                        f"{s['JM']['phi_max']:.9f}", f"{s['PM']['phi_max']:.9f}",
                        c["whole_peak_mip"],
                    ]
                )
        print(f"Wrote results to {res_dir}")


if __name__ == "__main__":
    main()
