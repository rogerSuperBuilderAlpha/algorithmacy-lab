#!/usr/bin/env python3
"""Formalizing Hirschman's Exit, Voice, and Loyalty (1970) in a 4-node triadic platform (IIT 4.0)."""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import os
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import new_big_phi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("W", "C", "P", "V")
ALL_STATES = tuple(pyphi.convert.le_index2state(i, 4) for i in range(16))
SUBSETS_GE2: tuple[tuple[int, ...], ...] = tuple(
    comb for r in (2, 3, 4) for comb in itertools.combinations(range(4), r)
)
SUBSET_NAMES: dict[tuple[int, ...], str] = {
    sub: "".join(NODE_LABELS[i] for i in sub) for sub in SUBSETS_GE2
}
TIE_TOL = 1e-9
POS_TOL = 1e-12


def build_tpm(
    e_w: float,
    e_c: float,
    v: float,
    l: float,
    mode: str = "outside",
) -> np.ndarray:
    """Build 16x4 state-by-node TPM in PyPhi little-endian (LOLI) order.

    State tuple is (W, C, P, V) with row index W + 2*C + 4*P + 8*V.
    mode='outside': exiting party transitions to off-platform state 0.
    mode='bypass': exiting party routes directly to partner (W->C, C->W).
    """
    tpm = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        w, c, p, voice = ALL_STATES[idx]
        if mode == "outside":
            pw = l * w + (1.0 - l) * (1.0 - e_w) * p
            pc = l * c + (1.0 - l) * (1.0 - e_c) * p
        elif mode == "bypass":
            pw = l * w + (1.0 - l) * ((1.0 - e_w) * p + e_w * c)
            pc = l * c + (1.0 - l) * ((1.0 - e_c) * p + e_c * w)
        else:
            raise ValueError(f"Unknown mode: {mode}")

        p_eff = p ^ voice
        maj = 1.0 if (w + c + p_eff) >= 2 else 0.0
        pp = (1.0 - v) * p + v * maj
        pv = 0.0 if (w == c == p) else 1.0
        tpm[idx] = (pw, pc, pp, pv)
    return tpm


def state_by_state_matrix(tpm: np.ndarray) -> np.ndarray:
    """Convert 16x4 conditionally independent state-by-node TPM to 16x16 state-by-state matrix."""
    T = np.ones((16, 16), dtype=float)
    for i in range(16):
        probs = tpm[i]
        for j in range(16):
            st = ALL_STATES[j]
            p = 1.0
            for k in range(4):
                p *= probs[k] if st[k] == 1 else (1.0 - probs[k])
            T[i, j] = p
    return T


def stationary_distribution(T: np.ndarray, steps: int = 2000) -> np.ndarray:
    """Compute Cesaro-averaged long-run distribution from uniform initial distribution."""
    pi = np.full(16, 1.0 / 16.0, dtype=float)
    acc = np.zeros(16, dtype=float)
    for t in range(steps):
        pi = pi @ T
        if t >= 500:
            acc += pi
    acc /= max(1, steps - 500)
    return acc / acc.sum()


def swap_wc_tpm(tpm: np.ndarray) -> np.ndarray:
    """Relabel nodes 0 <-> 1 (W <-> C) in a 16x4 LOLI TPM."""
    out = np.zeros_like(tpm)
    for idx in range(16):
        w, c, p, voice = ALL_STATES[idx]
        swapped_idx = c + 2 * w + 4 * p + 8 * voice
        row = tpm[idx]
        out[swapped_idx] = (row[1], row[0], row[2], row[3])
    return out


def evaluate_cell(spec: dict[str, Any]) -> dict[str, Any]:
    """Run exact IIT-4.0 PyPhi across all 16 states and all 11 subsets (>=2 nodes) for one cell."""
    t0 = time.perf_counter()
    e_w = float(spec["e_w"])
    e_c = float(spec["e_c"])
    v = float(spec["v"])
    l = float(spec["l"])
    mode = str(spec["mode"])
    arm = str(spec["arm"])
    check_tie_spread = bool(spec.get("check_tie_spread", False))

    tpm = build_tpm(e_w, e_c, v, l, mode=mode)
    T = state_by_state_matrix(tpm)
    pi = stationary_distribution(T)

    in_unit = bool(np.all((tpm >= -1e-15) & (tpm <= 1.0 + 1e-15)))
    is_corner = all(x in (0.0, 1.0) for x in (e_w, e_c, v, l))
    corner_det = bool(np.all((tpm == 0.0) | (tpm == 1.0))) if is_corner else True
    wc_sym = bool(np.allclose(tpm, swap_wc_tpm(tpm), atol=1e-12)) if abs(e_w - e_c) < 1e-12 else True

    caught_warnings: list[str] = []
    with warnings.catch_warnings(record=True) as wlog:
        warnings.simplefilter("always")
        net = pyphi.Network(tpm, node_labels=NODE_LABELS)

        state_records: list[dict[str, Any]] = []
        neg_phi_events: list[dict[str, Any]] = []
        mc_tie_drops: int = 0
        mc_pos_states: int = 0
        tied_sys_state_count: int = 0
        max_sys_state_ties: int = 1
        tie_spread_events: list[dict[str, Any]] = []

        for idx, state in enumerate(ALL_STATES):
            subset_phis: dict[str, float] = {}
            whole_cut = ""
            whole_norm_phi = 0.0
            whole_sia_ties = 0

            state_reachable = True
            for sub in SUBSETS_GE2:
                sname = SUBSET_NAMES[sub]
                try:
                    subsys = pyphi.Subsystem(net, state, sub)
                except pyphi.exceptions.StateUnreachableError:
                    state_reachable = False
                    subset_phis[sname] = 0.0
                    continue
                sia = new_big_phi.sia(subsys)
                phi_val = float(sia.phi)
                subset_phis[sname] = phi_val

                if phi_val < -POS_TOL:
                    neg_phi_events.append(
                        {
                            "state": list(state),
                            "subset": sname,
                            "phi": phi_val,
                        }
                    )

                if sname == "WCPV":
                    whole_cut = str(getattr(sia, "cut", ""))
                    whole_norm_phi = float(getattr(sia, "normalized_phi", 0.0) or 0.0)
                    whole_sia_ties = len(getattr(sia, "ties", ()) or ())
                    if phi_val > POS_TOL or check_tie_spread:
                        try:
                            sii = new_big_phi.system_intrinsic_information(subsys)
                            c_ties = len(getattr(sii.cause, "ties", ()) or ()) + 1
                            e_ties = len(getattr(sii.effect, "ties", ()) or ()) + 1
                            n_pairs = c_ties * e_ties
                            if n_pairs > 1:
                                tied_sys_state_count += 1
                                if n_pairs > max_sys_state_ties:
                                    max_sys_state_ties = n_pairs
                                if check_tie_spread and n_pairs <= 12:
                                    c_list = [sii.cause] + list(getattr(sii.cause, "ties", ()) or ())
                                    e_list = [sii.effect] + list(getattr(sii.effect, "ties", ()) or ())
                                    phis_tied = []
                                    for cs in c_list:
                                        for es in e_list:
                                            ss = new_big_phi.SystemStateSpecification(cause=cs, effect=es)
                                            phis_tied.append(float(new_big_phi.sia(subsys, system_state=ss).phi))
                                    spread = max(phis_tied) - min(phis_tied)
                                    if spread > 1e-9:
                                        tie_spread_events.append(
                                            {
                                                "state": list(state),
                                                "n_pairs": n_pairs,
                                                "min_phi": min(phis_tied),
                                                "max_phi": max(phis_tied),
                                                "spread": spread,
                                            }
                                        )
                        except Exception:
                            pass

            max_phi = max(subset_phis.values())
            if max_phi > POS_TOL:
                top_ties = sorted(
                    [k for k, val in subset_phis.items() if abs(val - max_phi) <= TIE_TOL]
                )
                mc_pos_states += 1
                if len(top_ties) > 1:
                    mc_tie_drops += 1
            else:
                top_ties = []

            w, c, p, voice = state
            is_unanimous = (w == c == p)
            state_records.append(
                {
                    "state": "".join(str(b) for b in state),
                    "reachable": state_reachable,
                    "pi": float(pi[idx]),
                    "unanimous": is_unanimous,
                    "whole_phi": subset_phis["WCPV"],
                    "max_phi": float(max_phi),
                    "top_ties": top_ties,
                    "subset_phis": subset_phis,
                    "whole_cut": whole_cut,
                    "whole_norm_phi": whole_norm_phi,
                    "whole_sia_ties": whole_sia_ties,
                }
            )

        for wmsg in wlog:
            caught_warnings.append(f"{wmsg.category.__name__}: {wmsg.message}")

    whole_phis = [r["whole_phi"] for r in state_records]
    reachable_records = [r for r in state_records if r["reachable"]]
    reachable_states = len(reachable_records)
    whole_phi_mean = float(np.mean(whole_phis))
    whole_phi_mean_reachable = float(np.mean([r["whole_phi"] for r in reachable_records])) if reachable_records else 0.0
    whole_phi_max = float(np.max(whole_phis))
    whole_phi_min = float(np.min(whole_phis))
    whole_phi_stat = float(sum(r["pi"] * r["whole_phi"] for r in state_records))
    pos_states = sum(1 for x in whole_phis if x > POS_TOL)
    neg_states = sum(1 for x in whole_phis if x < -POS_TOL)

    unanimous_mean = float(np.mean([r["whole_phi"] for r in state_records if r["unanimous"]]))
    mismatch_mean = float(np.mean([r["whole_phi"] for r in state_records if not r["unanimous"]]))

    wcpv_top_count = sum(1 for r in state_records if "WCPV" in r["top_ties"])
    wcpv_unique_top_count = sum(1 for r in state_records if r["top_ties"] == ["WCPV"])
    wc_unique_top_count = sum(1 for r in state_records if r["top_ties"] == ["WC"])
    any_p_pos_states = sum(
        1
        for r in state_records
        if any(val > POS_TOL for k, val in r["subset_phis"].items() if "P" in k)
    )
    c_absent_top_count = sum(
        1
        for r in state_records
        if r["top_ties"] and all("C" not in k for k in r["top_ties"])
    )

    tie_counts: dict[str, int] = {}
    for r in state_records:
        if r["top_ties"]:
            key = "|".join(r["top_ties"])
            tie_counts[key] = tie_counts.get(key, 0) + 1
    dominant_top = max(tie_counts.items(), key=lambda kv: kv[1])[0] if tie_counts else "NONE"

    subset_means = {
        sname: float(np.mean([r["subset_phis"][sname] for r in state_records]))
        for sname in SUBSET_NAMES.values()
    }

    elapsed = time.perf_counter() - t0
    return {
        "arm": arm,
        "mode": mode,
        "e_w": e_w,
        "e_c": e_c,
        "v": v,
        "l": l,
        "elapsed_s": round(elapsed, 3),
        "c1_in_unit": in_unit,
        "c1_corner_det": corner_det,
        "c1_wc_sym": wc_sym,
        "reachable_states": reachable_states,
        "whole_phi_mean": whole_phi_mean,
        "whole_phi_mean_reachable": whole_phi_mean_reachable,
        "whole_phi_max": whole_phi_max,
        "whole_phi_min": whole_phi_min,
        "whole_phi_stationary": whole_phi_stat,
        "unanimous_whole_phi_mean": unanimous_mean,
        "mismatch_whole_phi_mean": mismatch_mean,
        "pos_states": pos_states,
        "neg_states": neg_states,
        "mc_pos_states": mc_pos_states,
        "mc_tie_drops": mc_tie_drops,
        "wcpv_top_count": wcpv_top_count,
        "wcpv_unique_top_count": wcpv_unique_top_count,
        "wc_unique_top_count": wc_unique_top_count,
        "any_p_pos_states": any_p_pos_states,
        "c_absent_top_count": c_absent_top_count,
        "dominant_top": dominant_top,
        "tie_counts": tie_counts,
        "subset_means": subset_means,
        "tied_sys_state_count": tied_sys_state_count,
        "max_sys_state_ties": max_sys_state_ties,
        "tie_spread_events": tie_spread_events,
        "neg_phi_events": neg_phi_events,
        "warnings": sorted(set(caught_warnings)),
        "states": state_records,
    }


def run_c3_symmetry_audit(specs: list[dict[str, Any]]) -> dict[str, Any]:
    """C3: Check W <-> C relabeling invariance on representative symmetric cells."""
    checked = 0
    violations: list[dict[str, Any]] = []
    for sp in specs:
        e_w, e_c, v, l, mode = sp["e_w"], sp["e_c"], sp["v"], sp["l"], sp["mode"]
        if abs(e_w - e_c) > 1e-12:
            continue
        checked += 1
        tpm = build_tpm(e_w, e_c, v, l, mode=mode)
        tpm_sw = swap_wc_tpm(tpm)
        net1 = pyphi.Network(tpm, node_labels=NODE_LABELS)
        net2 = pyphi.Network(tpm_sw, node_labels=NODE_LABELS)
        for state in ALL_STATES:
            sw_state = (state[1], state[0], state[2], state[3])
            for sub in ((0, 1, 2, 3), (0, 2), (0, 2, 3)):
                sw_sub = tuple(sorted(1 if x == 0 else (0 if x == 1 else x) for x in sub))
                try:
                    s1 = pyphi.Subsystem(net1, state, sub)
                    s2 = pyphi.Subsystem(net2, sw_state, sw_sub)
                except pyphi.exceptions.StateUnreachableError:
                    continue
                p1 = float(new_big_phi.sia(s1).phi)
                p2 = float(new_big_phi.sia(s2).phi)
                if abs(p1 - p2) > 1e-9:
                    violations.append(
                        {
                            "e": e_w,
                            "v": v,
                            "l": l,
                            "mode": mode,
                            "state": list(state),
                            "subset": SUBSET_NAMES[sub],
                            "phi_orig": p1,
                            "phi_swapped": p2,
                            "diff": abs(p1 - p2),
                        }
                    )
    return {"cells_checked": checked, "violations_count": len(violations), "violations": violations[:25]}


def build_grid(quick: bool = False) -> list[dict[str, Any]]:
    """Build full 164-cell grid or fast quick-reproduce subset."""
    if quick:
        return [
            {"arm": "sym", "mode": "outside", "e_w": 0.0, "e_c": 0.0, "v": 0.0, "l": 0.0, "check_tie_spread": True},
            {"arm": "sym", "mode": "outside", "e_w": 0.0, "e_c": 0.0, "v": 1.0, "l": 0.0, "check_tie_spread": True},
            {"arm": "sym", "mode": "outside", "e_w": 0.0, "e_c": 0.0, "v": 0.5, "l": 0.0, "check_tie_spread": True},
            {"arm": "sym", "mode": "outside", "e_w": 0.5, "e_c": 0.5, "v": 1.0, "l": 0.0, "check_tie_spread": True},
            {"arm": "sym", "mode": "outside", "e_w": 1.0, "e_c": 1.0, "v": 1.0, "l": 0.0, "check_tie_spread": False},
            {"arm": "sym", "mode": "outside", "e_w": 0.0, "e_c": 0.0, "v": 1.0, "l": 1.0, "check_tie_spread": False},
            {"arm": "sym", "mode": "outside", "e_w": 0.5, "e_c": 0.5, "v": 1.0, "l": 0.25, "check_tie_spread": False},
            {"arm": "sym", "mode": "outside", "e_w": 0.5, "e_c": 0.5, "v": 1.0, "l": 0.5, "check_tie_spread": False},
            {"arm": "asym", "mode": "outside", "e_w": 0.0, "e_c": 1.0, "v": 1.0, "l": 0.0, "check_tie_spread": False},
            {"arm": "asym", "mode": "outside", "e_w": 0.0, "e_c": 1.0, "v": 0.5, "l": 0.0, "check_tie_spread": False},
            {"arm": "bypass", "mode": "bypass", "e_w": 1.0, "e_c": 1.0, "v": 1.0, "l": 0.0, "check_tie_spread": False},
            {"arm": "bypass", "mode": "bypass", "e_w": 0.5, "e_c": 0.5, "v": 1.0, "l": 0.0, "check_tie_spread": False},
        ]

    grid_vals = (0.0, 0.25, 0.50, 0.75, 1.0)
    specs: list[dict[str, Any]] = []
    for e in grid_vals:
        for v in grid_vals:
            for l in grid_vals:
                check_ts = (l in (0.0, 0.50)) and (v in (0.50, 1.0)) and (e in (0.0, 0.50))
                specs.append(
                    {
                        "arm": "sym",
                        "mode": "outside",
                        "e_w": e,
                        "e_c": e,
                        "v": v,
                        "l": l,
                        "check_tie_spread": check_ts,
                    }
                )
    for e_c in (0.25, 0.50, 0.75, 1.0):
        for v in (0.0, 0.50, 1.0):
            for l in (0.0, 0.50):
                specs.append(
                    {
                        "arm": "asym",
                        "mode": "outside",
                        "e_w": 0.0,
                        "e_c": e_c,
                        "v": v,
                        "l": l,
                        "check_tie_spread": (e_c == 1.0 and v == 1.0 and l == 0.0),
                    }
                )
    for e in grid_vals:
        for v in (0.0, 0.50, 1.0):
            specs.append(
                {
                    "arm": "bypass",
                    "mode": "bypass",
                    "e_w": e,
                    "e_c": e,
                    "v": v,
                    "l": 0.0,
                    "check_tie_spread": (e in (0.50, 1.0) and v == 1.0),
                }
            )
    return specs


def evaluate_hypotheses(
    results: list[dict[str, Any]], c3_audit: dict[str, Any], quick: bool
) -> dict[str, Any]:
    """Score Controls C1-C3 and preregistered Hypotheses H1-H6."""
    by_key = {
        (r["arm"], r["mode"], r["e_w"], r["e_c"], r["v"], r["l"]): r for r in results
    }

    c1_pass = all(r["c1_in_unit"] and r["c1_corner_det"] and r["c1_wc_sym"] for r in results)
    v0_sym = [r for r in results if r["arm"] == "sym" and r["v"] == 0.0]
    l1_sym = [r for r in results if r["arm"] == "sym" and r["l"] == 1.0]
    c2_v0_pos = sum(r["pos_states"] for r in v0_sym)
    c2_l1_pos = sum(r["pos_states"] for r in l1_sym)
    c2_pass = (c2_v0_pos == 0) and (c2_l1_pos == 0)
    c3_pass = c3_audit["violations_count"] == 0

    if quick:
        return {
            "controls": {
                "C1_pass": c1_pass,
                "C2_pass": c2_pass,
                "C2_v0_pos": c2_v0_pos,
                "C2_l1_pos": c2_l1_pos,
                "C3_pass": c3_pass,
                "C3_violations": c3_audit["violations_count"],
            }
        }

    h1_rows = [by_key[("sym", "outside", 0.0, 0.0, v, 0.0)] for v in (0.25, 0.50, 0.75, 1.0)]
    h1_pos_ok = all(r["pos_states"] >= 8 for r in h1_rows)
    r_voice = by_key[("sym", "outside", 0.0, 0.0, 1.0, 0.0)]
    h1_wcpv_frac = (
        r_voice["wcpv_top_count"] / r_voice["mc_pos_states"]
        if r_voice["mc_pos_states"] > 0
        else 0.0
    )
    h1_supported = h1_pos_ok and (h1_wcpv_frac >= 0.50)

    e_vals = (0.0, 0.25, 0.50, 0.75, 1.0)
    h2_out_rows = [by_key[("sym", "outside", e, e, 1.0, 0.0)] for e in e_vals]
    h2_out_means = [r["whole_phi_mean"] for r in h2_out_rows]
    h2_monotone = all(h2_out_means[i] >= h2_out_means[i + 1] - 1e-12 for i in range(4))
    h2_zero_at_1 = h2_out_rows[-1]["pos_states"] == 0 and abs(h2_out_rows[-1]["whole_phi_mean"]) <= POS_TOL
    h2_no_unique_wcpv_ge05 = all(
        r["wcpv_unique_top_count"] < r["mc_pos_states"] if r["mc_pos_states"] > 0 else True
        for r in h2_out_rows[2:]
    )
    r_byp1 = by_key[("bypass", "bypass", 1.0, 1.0, 1.0, 0.0)]
    h2_byp_zero = r_byp1["pos_states"] == 0
    h2_byp_wc_100 = (
        r_byp1["mc_pos_states"] > 0
        and r_byp1["wc_unique_top_count"] == r_byp1["mc_pos_states"]
    )
    h2_supported = h2_monotone and h2_zero_at_1 and h2_no_unique_wcpv_ge05 and h2_byp_zero and h2_byp_wc_100

    h3_rows = [by_key[("asym", "outside", 0.0, 1.0, v, 0.0)] for v in (0.50, 1.0)]
    h3_whole_zero = all(r["pos_states"] == 0 for r in h3_rows)
    h3_c_absent = all(
        r["mc_pos_states"] > 0 and r["c_absent_top_count"] == r["mc_pos_states"]
        for r in h3_rows
    )
    h3_locked_in = all(
        all(
            all(sub in ("WP", "WPV", "WV", "PV") for sub in st["top_ties"])
            for st in r["states"]
            if st["top_ties"]
        )
        and any(
            any(sub in ("WP", "WPV") for sub in st["top_ties"])
            for st in r["states"]
        )
        for r in h3_rows
    )
    h3_supported = h3_whole_zero and h3_c_absent and h3_locked_in

    h4_any_p_pos = sum(r["any_p_pos_states"] for r in v0_sym)
    h4_supported = (c2_v0_pos == 0) and (h4_any_p_pos == 0)

    h5_pairs = []
    h5_boosted = 0
    for e in (0.25, 0.50, 0.75):
        for v in (0.25, 0.50, 0.75, 1.0):
            m0 = by_key[("sym", "outside", e, e, v, 0.0)]["whole_phi_mean"]
            m25 = by_key[("sym", "outside", e, e, v, 0.25)]["whole_phi_mean"]
            m50 = by_key[("sym", "outside", e, e, v, 0.50)]["whole_phi_mean"]
            m100 = by_key[("sym", "outside", e, e, v, 1.0)]["whole_phi_mean"]
            boost = max(m25, m50) > m0 + 1e-12
            if boost:
                h5_boosted += 1
            h5_pairs.append(
                {
                    "e": e,
                    "v": v,
                    "l0": m0,
                    "l25": m25,
                    "l50": m50,
                    "l100": m100,
                    "boosted": boost,
                }
            )
    h5_supported = (h5_boosted >= 6) and (c2_l1_pos == 0)

    h6_supported = r_voice["mismatch_whole_phi_mean"] > r_voice["unanimous_whole_phi_mean"] + 1e-12

    return {
        "controls": {
            "C1_pass": c1_pass,
            "C2_pass": c2_pass,
            "C2_v0_pos": c2_v0_pos,
            "C2_l1_pos": c2_l1_pos,
            "C3_pass": c3_pass,
            "C3_violations": c3_audit["violations_count"],
        },
        "hypotheses": {
            "H1": {
                "verdict": "SUPPORTED" if h1_supported else "REFUTED",
                "pos_states_by_v": {str(r["v"]): r["pos_states"] for r in h1_rows},
                "wcpv_top_frac_at_v1": round(h1_wcpv_frac, 6),
                "wcpv_top_count_at_v1": r_voice["wcpv_top_count"],
                "mc_pos_states_at_v1": r_voice["mc_pos_states"],
            },
            "H2": {
                "verdict": "SUPPORTED" if h2_supported else "REFUTED",
                "outside_means": [round(x, 6) for x in h2_out_means],
                "monotone": h2_monotone,
                "zero_at_e1": h2_zero_at_1,
                "no_unique_wcpv_ge05": h2_no_unique_wcpv_ge05,
                "bypass_e1_whole_zero": h2_byp_zero,
                "bypass_e1_wc_unique_100": h2_byp_wc_100,
                "bypass_e1_wc_count": r_byp1["wc_unique_top_count"],
                "bypass_e1_mc_pos": r_byp1["mc_pos_states"],
            },
            "H3": {
                "verdict": "SUPPORTED" if h3_supported else "REFUTED",
                "whole_zero": h3_whole_zero,
                "c_absent_100": h3_c_absent,
                "locked_in_dominant": {str(r["v"]): r["dominant_top"] for r in h3_rows},
            },
            "H4": {
                "verdict": "SUPPORTED" if h4_supported else "REFUTED",
                "v0_whole_pos_states": c2_v0_pos,
                "v0_any_p_pos_states": h4_any_p_pos,
            },
            "H5": {
                "verdict": "SUPPORTED" if h5_supported else "REFUTED",
                "boosted_pairs": h5_boosted,
                "total_pairs": len(h5_pairs),
                "pairs": h5_pairs,
            },
            "H6": {
                "verdict": "SUPPORTED" if h6_supported else "REFUTED",
                "mismatch_mean": round(r_voice["mismatch_whole_phi_mean"], 6),
                "unanimous_mean": round(r_voice["unanimous_whole_phi_mean"], 6),
            },
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Hirschman Exit, Voice, and Loyalty IIT-4.0 study")
    parser.add_argument("--quick", action="store_true", help="Run fast <20s verification subset")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = parser.parse_args()

    jobs = max(1, min(2, args.jobs))
    t0 = time.perf_counter()
    specs = build_grid(quick=args.quick)

    if jobs == 1:
        results = [evaluate_cell(sp) for sp in specs]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(evaluate_cell, specs))

    c3_sample = [
        sp
        for sp in specs
        if sp["arm"] in ("sym", "bypass")
        and sp["v"] in (0.50, 1.0)
        and sp["l"] in (0.0, 0.50)
        and sp["e_w"] in (0.0, 0.50)
    ][:10]
    c3_audit = run_c3_symmetry_audit(c3_sample)
    verdicts = evaluate_hypotheses(results, c3_audit, quick=args.quick)
    total_s = time.perf_counter() - t0

    total_neg_events = sum(len(r["neg_phi_events"]) for r in results)
    cells_with_neg = sum(1 for r in results if r["neg_phi_events"])
    total_mc_pos = sum(r["mc_pos_states"] for r in results)
    total_mc_tie_drops = sum(r["mc_tie_drops"] for r in results)
    cells_with_mc_tie_drops = sum(1 for r in results if r["mc_tie_drops"] > 0)
    total_tied_sys_states = sum(r["tied_sys_state_count"] for r in results)
    max_sys_ties = max((r["max_sys_state_ties"] for r in results), default=1)
    all_tie_spreads = [
        {"e_w": r["e_w"], "e_c": r["e_c"], "v": r["v"], "l": r["l"], "mode": r["mode"], **ev}
        for r in results
        for ev in r["tie_spread_events"]
    ]
    all_warnings = sorted({w for r in results for w in r["warnings"]})
    min_neg_event = None
    for r in results:
        for ev in r["neg_phi_events"]:
            if min_neg_event is None or ev["phi"] < min_neg_event["phi"]:
                min_neg_event = {
                    "arm": r["arm"],
                    "mode": r["mode"],
                    "e_w": r["e_w"],
                    "e_c": r["e_c"],
                    "v": r["v"],
                    "l": r["l"],
                    **ev,
                }

    pyphi_audit = {
        "pyphi_path": pyphi.__file__,
        "precision": pyphi.config.PRECISION,
        "cells_evaluated": len(results),
        "elapsed_s": round(total_s, 2),
        "state_unreachable_error_pickle_bug": {
            "file": "pyphi/exceptions.py",
            "lines": "13-19",
            "description": "StateUnreachableError.__init__(self, state) formats a message string and passes it to super().__init__ without defining __reduce__. Pickling/unpickling (e.g. across ProcessPoolExecutor) passes the formatted message back as 'state', corrupting err.state and double-wrapping the error message.",
        },
        "dead_code_general_filter_bug": {
            "file": "pyphi/new_big_phi/__init__.py",
            "lines": "349-351",
            "description": "Inside 'if partitions is None:', line 351 checks 'if partitions == \"GENERAL\":' instead of 'if partition_scheme == \"GENERAL\":', making the disconnecting-partition filter dead code whenever partitions is None.",
        },
        "negative_phi": {
            "total_events": total_neg_events,
            "cells_affected": cells_with_neg,
            "worst_event": min_neg_event,
        },
        "maximal_complex_silent_tie_dropping": {
            "positive_states": total_mc_pos,
            "tied_states": total_mc_tie_drops,
            "cells_affected": cells_with_mc_tie_drops,
        },
        "system_state_ties": {
            "tied_wcpv_states": total_tied_sys_states,
            "max_tied_pairs": max_sys_ties,
            "tie_spread_events_count": len(all_tie_spreads),
            "tie_spread_examples": all_tie_spreads[:15],
        },
        "wc_relabeling_symmetry_c3": c3_audit,
        "warnings": all_warnings,
    }

    if args.quick:
        by_key = {(r["arm"], r["mode"], r["e_w"], r["e_c"], r["v"], r["l"]): r for r in results}
        r000 = by_key[("sym", "outside", 0.0, 0.0, 0.0, 0.0)]
        r010 = by_key[("sym", "outside", 0.0, 0.0, 1.0, 0.0)]
        r110 = by_key[("sym", "outside", 1.0, 1.0, 1.0, 0.0)]
        ra10 = by_key[("asym", "outside", 0.0, 1.0, 1.0, 0.0)]
        rb10 = by_key[("bypass", "bypass", 1.0, 1.0, 1.0, 0.0)]
        print(f"cells evaluated: {len(results)} in {total_s:.2f}s")
        print(f"C1 TPM validity & boundary semantics: {'PASS' if verdicts['controls']['C1_pass'] else 'FAIL'}")
        print(f"C2 zero-phi exogenous boundaries (v=0 pos={verdicts['controls']['C2_v0_pos']}, l=1 pos={verdicts['controls']['C2_l1_pos']}): {'PASS' if verdicts['controls']['C2_pass'] else 'FAIL'}")
        print(f"C3 W<->C relabeling symmetry (violations={verdicts['controls']['C3_violations']}): {'PASS' if verdicts['controls']['C3_pass'] else 'FAIL'}")
        print(f"directive (0,0,0): whole_phi_mean={r000['whole_phi_mean']:.6f}, pos={r000['pos_states']}")
        print(f"voice (0,1,0): whole_phi_mean={r010['whole_phi_mean']:.6f}, pos={r010['pos_states']}, wcpv_top={r010['wcpv_top_count']}/{r010['mc_pos_states']}, mismatch={r010['mismatch_whole_phi_mean']:.6f}, unan={r010['unanimous_whole_phi_mean']:.6f}")
        print(f"exit (1,1,0): whole_phi_mean={r110['whole_phi_mean']:.6f}, pos={r110['pos_states']}, dom={r110['dominant_top']}")
        print(f"asym (0,1,1,0): whole_phi_mean={ra10['whole_phi_mean']:.6f}, c_absent={ra10['c_absent_top_count']}/{ra10['mc_pos_states']}, dom={ra10['dominant_top']}")
        print(f"bypass (1,1,0): whole_phi_mean={rb10['whole_phi_mean']:.6f}, wc_unique={rb10['wc_unique_top_count']}/{rb10['mc_pos_states']}, dom={rb10['dominant_top']}")
        print("QUICK OK")
        return

    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    compact_cells = [{k: v for k, v in r.items() if k != "states"} for r in results]
    summary_obj = {
        "study": "coalition_exit_voice_loyalty",
        "elapsed_s": round(total_s, 2),
        "n_cells": len(results),
        "controls": verdicts["controls"],
        "hypotheses": verdicts["hypotheses"],
        "cells": compact_cells,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary_obj, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(pyphi_audit, indent=2) + "\n")

    fieldnames = [
        "arm", "mode", "e_w", "e_c", "v", "l",
        "reachable_states", "whole_phi_mean", "whole_phi_mean_reachable", "whole_phi_max", "whole_phi_min", "whole_phi_stationary",
        "unanimous_whole_phi_mean", "mismatch_whole_phi_mean",
        "pos_states", "neg_states", "mc_pos_states", "mc_tie_drops",
        "wcpv_top_count", "wcpv_unique_top_count", "wc_unique_top_count",
        "any_p_pos_states", "c_absent_top_count", "dominant_top",
        "tied_sys_state_count", "max_sys_state_ties", "elapsed_s",
    ]
    with (out_dir / "cells.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in compact_cells:
            writer.writerow({k: r[k] for k in fieldnames})

    print(f"FULL RUN COMPLETE: {len(results)} cells in {total_s:.2f}s")
    print("Controls:", json.dumps(verdicts["controls"]))
    for hk, hv in verdicts["hypotheses"].items():
        print(f"{hk}: {hv['verdict']} | { {k: val for k, val in hv.items() if k not in ('verdict', 'pairs')} }")
    print("PyPhi audit:", json.dumps({k: v for k, v in pyphi_audit.items() if k != "wc_relabeling_symmetry_c3"}))


if __name__ == "__main__":
    main()
