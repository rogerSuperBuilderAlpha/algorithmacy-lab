"""Exact IIT-4.0 study of 5-node hierarchical / federated two-tier platforms.

Run:
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.hierarchical_federation_n5.study --jobs 2
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.hierarchical_federation_n5.study --quick --jobs 2
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import pickle
import time
import warnings
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np

from .model import (
    ALL_STATES,
    ALL_SUBSETS,
    ARCHITECTURES,
    NODE_LABELS,
    RULES,
    build_tpm,
    check_mirror_invariance,
    effective_cm_from_tpm,
    mirror_state,
    mirror_subset,
    subset_family,
    subset_name,
)

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"
TIE_TOL = 1e-9


@dataclass(frozen=True)
class ConfigSpec:
    config_id: str
    block: str
    arch: str
    rule: str
    regime: str
    alpha_up: float
    alpha_down: float
    beta: float
    eps: float
    eval_mode: str = "mirror_orbits"  # "full32" | "mirror_orbits" | "mirror_bitflip_orbits" | "dual_from_and"
    dual_source_id: Optional[str] = None


def _mirror_idx(s_idx: int) -> int:
    st = ALL_STATES[s_idx]
    mst = mirror_state(st)
    return sum(mst[i] << i for i in range(5))


def _orbit_reps(mode: str) -> Tuple[List[int], Dict[int, Tuple[int, bool, bool]]]:
    """Return (rep_state_indices, map[s_idx -> (rep_idx, use_mirror, use_bitflip)])."""
    if mode == "full32":
        return list(range(32)), {s: (s, False, False) for s in range(32)}
    reps: List[int] = []
    mapping: Dict[int, Tuple[int, bool, bool]] = {}
    for s in range(32):
        if s in mapping:
            continue
        reps.append(s)
        mapping[s] = (s, False, False)
        ms = _mirror_idx(s)
        if ms not in mapping:
            mapping[ms] = (s, True, False)
        if mode == "mirror_bitflip_orbits":
            fs = 31 - s
            if fs not in mapping:
                mapping[fs] = (s, False, True)
            mfs = _mirror_idx(fs)
            if mfs not in mapping:
                mapping[mfs] = (s, True, True)
    return reps, mapping


def build_config_grid(quick: bool = False) -> List[ConfigSpec]:
    specs: List[ConfigSpec] = []

    if quick:
        for arch in ARCHITECTURES:
            beta = 0.0 if arch == "Tree" else 0.8
            for rule in ("COPY_MAJ", "XOR"):
                specs.append(
                    ConfigSpec(
                        config_id=f"main_{arch}_{rule}_Balanced_b{beta:.1f}",
                        block="main_factorial",
                        arch=arch,
                        rule=rule,
                        regime="Balanced",
                        alpha_up=0.9,
                        alpha_down=0.9,
                        beta=beta,
                        eps=0.05,
                        eval_mode="full32",
                    )
                )
        specs.append(
            ConfigSpec("ctrl_C1_Tree", "control_C1", "Tree", "COPY_MAJ", "C1_up0", 0.0, 0.9, 0.0, 0.05, "full32")
        )
        specs.append(
            ConfigSpec("ctrl_C1_Bridged-Managers", "control_C1", "Bridged-Managers", "COPY_MAJ", "C1_up0", 0.0, 0.9, 0.8, 0.05, "full32")
        )
        specs.append(
            ConfigSpec("ctrl_C2_Tree", "control_C2", "Tree", "COPY_MAJ", "C2_down0", 0.9, 0.0, 0.0, 0.05, "full32")
        )
        specs.append(
            ConfigSpec("ctrl_C3_ProductNoise", "control_C3", "Tree", "COPY_MAJ", "C3_noise", 0.0, 0.0, 0.0, 0.05, "full32")
        )
        return specs

    # 1. Main Factorial (60 configs, eps = 0.05)
    regimes = [
        ("Balanced", 0.9, 0.9),
        ("Top-Down", 0.4, 0.9),
        ("Bottom-Up", 0.9, 0.4),
    ]
    for arch in ARCHITECTURES:
        beta = 0.0 if arch == "Tree" else 0.8
        for rule in RULES:
            for reg_name, a_up, a_dn in regimes:
                cid = f"main_{arch}_{rule}_{reg_name}_b{beta:.1f}"
                if rule == "XOR" and reg_name == "Balanced":
                    # Live 32-state mirror-symmetry audit on all 4 architectures
                    mode, dual_src = "full32", None
                elif rule == "AND" and arch == "Bridged-Managers" and reg_name == "Balanced":
                    mode, dual_src = "full32", None
                elif rule == "NOISY_OR" and arch == "Bridged-Managers" and reg_name == "Balanced":
                    # Live 32-state bit-flip duality verification against Bridged-Managers AND
                    mode, dual_src = "full32", None
                elif rule == "COPY_MAJ":
                    mode, dual_src = "mirror_bitflip_orbits", None
                elif rule == "NOISY_OR":
                    mode = "dual_from_and"
                    dual_src = f"main_{arch}_AND_{reg_name}_b{beta:.1f}"
                else:
                    mode, dual_src = "mirror_orbits", None
                specs.append(
                    ConfigSpec(
                        config_id=cid,
                        block="main_factorial",
                        arch=arch,
                        rule=rule,
                        regime=reg_name,
                        alpha_up=a_up,
                        alpha_down=a_dn,
                        beta=beta,
                        eps=0.05,
                        eval_mode=mode,
                        dual_source_id=dual_src,
                    )
                )

    # Moderate-lateral slice (12 configs)
    for arch in ("Bridged-Managers", "Bridged-Workers", "Ring-with-Hub"):
        for rule in RULES:
            cid = f"main_{arch}_{rule}_Balanced_b0.4"
            if rule == "COPY_MAJ":
                mode, dual_src = "mirror_bitflip_orbits", None
            elif rule == "NOISY_OR":
                mode = "dual_from_and"
                dual_src = f"main_{arch}_AND_Balanced_b0.4"
            else:
                mode, dual_src = "mirror_orbits", None
            specs.append(
                ConfigSpec(
                    config_id=cid,
                    block="main_moderate_beta",
                    arch=arch,
                    rule=rule,
                    regime="Balanced",
                    alpha_up=0.9,
                    alpha_down=0.9,
                    beta=0.4,
                    eps=0.05,
                    eval_mode=mode,
                    dual_source_id=dual_src,
                )
            )

    # 2. Symmetric Cross-Tier Coupling Ramp (24 configs, eps = 0.05)
    for arch in ARCHITECTURES:
        beta = 0.0 if arch == "Tree" else 0.8
        for rule in ("COPY_MAJ", "XOR"):
            mode = "mirror_bitflip_orbits" if rule == "COPY_MAJ" else "mirror_orbits"
            for alpha in (0.3, 0.6, 1.0):
                specs.append(
                    ConfigSpec(
                        config_id=f"ramp_{arch}_{rule}_a{alpha:.1f}",
                        block="coupling_ramp",
                        arch=arch,
                        rule=rule,
                        regime=f"Sym_{alpha:.1f}",
                        alpha_up=alpha,
                        alpha_down=alpha,
                        beta=beta,
                        eps=0.05,
                        eval_mode=mode,
                    )
                )

    # 3. Noise Sweep (24 configs, Balanced 0.9/0.9, beta = 0.8)
    for arch in ARCHITECTURES:
        beta = 0.0 if arch == "Tree" else 0.8
        for rule in ("COPY_MAJ", "XOR"):
            mode = "mirror_bitflip_orbits" if rule == "COPY_MAJ" else "mirror_orbits"
            for eps in (0.01, 0.15, 0.30):
                specs.append(
                    ConfigSpec(
                        config_id=f"noise_{arch}_{rule}_e{eps:.2f}",
                        block="noise_sweep",
                        arch=arch,
                        rule=rule,
                        regime="Balanced",
                        alpha_up=0.9,
                        alpha_down=0.9,
                        beta=beta,
                        eps=eps,
                        eval_mode=mode,
                    )
                )

    # 4. Deterministic Limit Audit (8 configs, eps = 0.0)
    for arch in ARCHITECTURES:
        beta = 0.0 if arch == "Tree" else 1.0
        for rule in ("COPY_MAJ", "XOR"):
            specs.append(
                ConfigSpec(
                    config_id=f"det_{arch}_{rule}_e0.00",
                    block="deterministic_limit",
                    arch=arch,
                    rule=rule,
                    regime="Det_1.0",
                    alpha_up=1.0,
                    alpha_down=1.0,
                    beta=beta,
                    eps=0.0,
                    eval_mode="full32",
                )
            )

    # 5. Controls C1, C2, C3 (9 configs)
    for arch in ARCHITECTURES:
        beta = 0.0 if arch == "Tree" else 0.8
        specs.append(
            ConfigSpec(
                config_id=f"ctrl_C1_{arch}",
                block="control_C1",
                arch=arch,
                rule="COPY_MAJ",
                regime="C1_up0",
                alpha_up=0.0,
                alpha_down=0.9,
                beta=beta,
                eps=0.05,
                eval_mode="full32",
            )
        )
    for arch in ARCHITECTURES:
        beta = 0.0 if arch == "Tree" else 0.8
        specs.append(
            ConfigSpec(
                config_id=f"ctrl_C2_{arch}",
                block="control_C2",
                arch=arch,
                rule="COPY_MAJ",
                regime="C2_down0",
                alpha_up=0.9,
                alpha_down=0.0,
                beta=beta,
                eps=0.05,
                eval_mode="full32",
            )
        )
    specs.append(
        ConfigSpec(
            config_id="ctrl_C3_ProductNoise",
            block="control_C3",
            arch="Tree",
            rule="COPY_MAJ",
            regime="C3_noise",
            alpha_up=0.0,
            alpha_down=0.0,
            beta=0.0,
            eps=0.05,
            eval_mode="full32",
        )
    )
    return specs


def _init_worker() -> None:
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    import pyphi

    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.SHORTCIRCUIT_SIA = True
    warnings.filterwarnings("ignore", category=UserWarning)


def _summarize_from_phi_grid(
    spec: ConfigSpec,
    state_indices: List[int],
    phi_grid: Dict[Tuple[int, Tuple[int, ...]], Optional[float]],
    mirror_tpm_err: float,
    tie_stats: Dict[str, int],
    size_timings: Dict[int, float],
    size_counts: Dict[int, int],
    elapsed: float,
    audit_mirror: bool,
) -> Dict[str, Any]:
    state_rows: List[Dict[str, Any]] = []
    neg_events = 0
    min_neg_phi = 0.0
    min_neg_example: Optional[Dict[str, Any]] = None
    unreachable_events = 0
    nonzero_p_subsets = 0
    nonzero_subsets_set: set[Tuple[int, ...]] = set()

    for s_idx in state_indices:
        state = ALL_STATES[s_idx]
        sub_phis: Dict[Tuple[int, ...], float] = {}
        n_neg_s = 0
        n_unreach_s = 0

        for sub in ALL_SUBSETS:
            val = phi_grid.get((s_idx, sub))
            if val is None:
                unreachable_events += 1
                n_unreach_s += 1
                continue
            sub_phis[sub] = val
            if val < -TIE_TOL:
                neg_events += 1
                n_neg_s += 1
                if val < min_neg_phi:
                    min_neg_phi = val
                    min_neg_example = {
                        "config_id": spec.config_id,
                        "state": list(state),
                        "subset": list(sub),
                        "subset_name": subset_name(sub),
                        "phi": val,
                    }
            if val > TIE_TOL:
                nonzero_subsets_set.add(sub)
                if 2 in sub:
                    nonzero_p_subsets += 1

        whole_raw = sub_phis.get((0, 1, 2, 3, 4), 0.0)
        whole_pos = max(0.0, whole_raw)
        pos_items = [(sub, v) for sub, v in sub_phis.items() if v > TIE_TOL]
        if pos_items:
            top_phi = max(v for _, v in pos_items)
            top_ties = sorted([sub for sub, v in pos_items if abs(v - top_phi) <= TIE_TOL])
            top_families = sorted(set(subset_family(sub) for sub in top_ties))
        else:
            top_phi = 0.0
            top_ties = []
            top_families = ["NONE"]

        state_rows.append(
            {
                "config_id": spec.config_id,
                "state_idx": s_idx,
                "state_str": "".join(str(b) for b in state),
                "whole_phi_raw": round(whole_raw, 8),
                "whole_phi_pos": round(whole_pos, 8),
                "top_phi": round(top_phi, 8),
                "n_top_ties": len(top_ties),
                "top_ties": "|".join(subset_name(s) for s in top_ties) if top_ties else "NONE",
                "top_families": "|".join(top_families),
                "whole_in_top": int((0, 1, 2, 3, 4) in top_ties),
                "mgmt_in_top": int((1, 2, 3) in top_ties),
                "local_in_top": int(any(s in ((0, 1), (3, 4)) for s in top_ties)),
                "branch_in_top": int(any(s in ((0, 1, 2), (2, 3, 4)) for s in top_ties)),
                "ring4_in_top": int((0, 1, 3, 4) in top_ties),
                "lateral_in_top": int(any(s in ((1, 3), (0, 4)) for s in top_ties)),
                "n_neg_subsets": n_neg_s,
                "n_unreachable": n_unreach_s,
            }
        )

    mirror_pos_breaks = 0
    mirror_neg_breaks = 0
    max_mirror_pos_diff = 0.0
    max_mirror_neg_diff = 0.0
    mirror_break_example: Optional[Dict[str, Any]] = None

    if audit_mirror and len(state_indices) == 32:
        for s_idx in range(32):
            st = ALL_STATES[s_idx]
            mst = mirror_state(st)
            ms_idx = sum(mst[i] << i for i in range(5))
            if ms_idx < s_idx:
                continue
            for sub in ALL_SUBSETS:
                msub = mirror_subset(sub)
                v1 = phi_grid.get((s_idx, sub))
                v2 = phi_grid.get((ms_idx, msub))
                if v1 is None or v2 is None:
                    continue
                diff = abs(v1 - v2)
                if diff > 1e-6:
                    if v1 > TIE_TOL or v2 > TIE_TOL:
                        mirror_pos_breaks += 1
                        if diff > max_mirror_pos_diff:
                            max_mirror_pos_diff = diff
                    else:
                        mirror_neg_breaks += 1
                        if diff > max_mirror_neg_diff:
                            max_mirror_neg_diff = diff
                            mirror_break_example = {
                                "config_id": spec.config_id,
                                "state": list(st),
                                "mirror_state": list(mst),
                                "subset": list(sub),
                                "mirror_subset": list(msub),
                                "phi": v1,
                                "mirror_phi": v2,
                                "diff": diff,
                            }

    n_st = len(state_rows)
    pos_rows = [r for r in state_rows if r["top_phi"] > TIE_TOL]
    n_pos = len(pos_rows)
    whole_pos_vals = [r["whole_phi_pos"] for r in state_rows]
    whole_raw_vals = [r["whole_phi_raw"] for r in state_rows]
    top_phi_vals = [r["top_phi"] for r in state_rows]
    ratios = [r["whole_phi_pos"] / r["top_phi"] for r in pos_rows] if pos_rows else []

    summary = {
        **asdict(spec),
        "n_states": n_st,
        "n_pos_states": n_pos,
        "n_whole_pos_states": sum(1 for r in state_rows if r["whole_phi_raw"] > TIE_TOL),
        "mean_whole_phi_pos": float(np.mean(whole_pos_vals)),
        "mean_whole_phi_raw": float(np.mean(whole_raw_vals)),
        "max_whole_phi_pos": float(np.max(whole_pos_vals)),
        "mean_top_phi": float(np.mean(top_phi_vals)),
        "max_top_phi": float(np.max(top_phi_vals)),
        "mean_whole_to_top_ratio": float(np.mean(ratios)) if ratios else 0.0,
        "frac_whole_in_top_pos": (sum(r["whole_in_top"] for r in pos_rows) / n_pos) if n_pos else 0.0,
        "frac_mgmt_in_top_pos": (sum(r["mgmt_in_top"] for r in pos_rows) / n_pos) if n_pos else 0.0,
        "frac_local_in_top_pos": (sum(r["local_in_top"] for r in pos_rows) / n_pos) if n_pos else 0.0,
        "frac_branch_in_top_pos": (sum(r["branch_in_top"] for r in pos_rows) / n_pos) if n_pos else 0.0,
        "frac_ring4_in_top_pos": (sum(r["ring4_in_top"] for r in pos_rows) / n_pos) if n_pos else 0.0,
        "frac_lateral_in_top_pos": (sum(r["lateral_in_top"] for r in pos_rows) / n_pos) if n_pos else 0.0,
        "n_states_with_ties": sum(1 for r in pos_rows if r["n_top_ties"] > 1),
        "nonzero_p_subsets": nonzero_p_subsets,
        "nonzero_subsets": sorted(subset_name(s) for s in nonzero_subsets_set),
        "mirror_tpm_err": mirror_tpm_err,
        "neg_events": neg_events,
        "min_neg_phi": min_neg_phi,
        "min_neg_example": min_neg_example,
        "unreachable_events": unreachable_events,
        "tie_cause_events": tie_stats["tie_cause_events"],
        "tie_effect_events": tie_stats["tie_effect_events"],
        "max_cause_ties": tie_stats["max_cause_ties"],
        "max_effect_ties": tie_stats["max_effect_ties"],
        "mirror_pos_breaks": mirror_pos_breaks,
        "mirror_neg_breaks": mirror_neg_breaks,
        "max_mirror_pos_diff": max_mirror_pos_diff,
        "max_mirror_neg_diff": max_mirror_neg_diff,
        "mirror_break_example": mirror_break_example,
        "size_timings": size_timings,
        "size_counts": size_counts,
        "elapsed_sec": elapsed,
    }
    return {"summary": summary, "states": state_rows, "phi_grid": phi_grid}


def evaluate_config(spec: ConfigSpec, states_subset: Optional[List[int]] = None) -> Dict[str, Any]:
    import pyphi
    from pyphi.exceptions import StateUnreachableError
    from pyphi.new_big_phi import sia

    t0 = time.perf_counter()
    tpm = build_tpm(spec.arch, spec.rule, spec.alpha_up, spec.alpha_down, spec.beta, spec.eps)
    cm = effective_cm_from_tpm(tpm)
    mirror_tpm_err = check_mirror_invariance(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    if states_subset is not None:
        rep_indices = list(states_subset)
        orbit_map = {s: (s, False, False) for s in states_subset}
        target_states = list(states_subset)
    else:
        rep_indices, orbit_map = _orbit_reps(spec.eval_mode)
        target_states = list(range(32))

    raw_rep_grid: Dict[Tuple[int, Tuple[int, ...]], Optional[float]] = {}
    size_timings: Dict[int, float] = {2: 0.0, 3: 0.0, 4: 0.0, 5: 0.0}
    size_counts: Dict[int, int] = {2: 0, 3: 0, 4: 0, 5: 0}
    tie_stats = {"tie_cause_events": 0, "tie_effect_events": 0, "max_cause_ties": 0, "max_effect_ties": 0}

    for s_idx in rep_indices:
        state = ALL_STATES[s_idx]
        for sub in ALL_SUBSETS:
            k = len(sub)
            ts = time.perf_counter()
            try:
                subsystem = pyphi.Subsystem(net, state, sub)
                res = sia(subsystem)
                raw_rep_grid[(s_idx, sub)] = float(res.phi)

                ss = getattr(res, "system_state", None)
                if ss is not None:
                    c_obj = getattr(ss, "cause", None)
                    e_obj = getattr(ss, "effect", None)
                    c_ties = getattr(c_obj, "ties", None) if c_obj is not None else None
                    e_ties = getattr(e_obj, "ties", None) if e_obj is not None else None
                    if c_ties is not None and len(c_ties) > 1:
                        tie_stats["tie_cause_events"] += 1
                        if len(c_ties) > tie_stats["max_cause_ties"]:
                            tie_stats["max_cause_ties"] = len(c_ties)
                    if e_ties is not None and len(e_ties) > 1:
                        tie_stats["tie_effect_events"] += 1
                        if len(e_ties) > tie_stats["max_effect_ties"]:
                            tie_stats["max_effect_ties"] = len(e_ties)
            except StateUnreachableError:
                raw_rep_grid[(s_idx, sub)] = None
            finally:
                size_timings[k] += time.perf_counter() - ts
                size_counts[k] += 1

    # Expand exact orbits to all target states
    phi_grid: Dict[Tuple[int, Tuple[int, ...]], Optional[float]] = {}
    for s_idx in target_states:
        rep_idx, use_mirror, _use_flip = orbit_map[s_idx]
        for sub in ALL_SUBSETS:
            src_sub = mirror_subset(sub) if use_mirror else sub
            phi_grid[(s_idx, sub)] = raw_rep_grid[(rep_idx, src_sub)]

    elapsed = time.perf_counter() - t0
    return _summarize_from_phi_grid(
        spec=spec,
        state_indices=target_states,
        phi_grid=phi_grid,
        mirror_tpm_err=mirror_tpm_err,
        tie_stats=tie_stats,
        size_timings=size_timings,
        size_counts=size_counts,
        elapsed=elapsed,
        audit_mirror=(spec.eval_mode == "full32" and states_subset is None),
    )


def reconstruct_dual_noisy_or(spec: ConfigSpec, and_phi_grid: Dict[Tuple[int, Tuple[int, ...]], Optional[float]]) -> Dict[str, Any]:
    tpm = build_tpm(spec.arch, spec.rule, spec.alpha_up, spec.alpha_down, spec.beta, spec.eps)
    mirror_tpm_err = check_mirror_invariance(tpm)
    phi_grid: Dict[Tuple[int, Tuple[int, ...]], Optional[float]] = {}
    for s_idx in range(32):
        for sub in ALL_SUBSETS:
            phi_grid[(s_idx, sub)] = and_phi_grid[(31 - s_idx, sub)]
    return _summarize_from_phi_grid(
        spec=spec,
        state_indices=list(range(32)),
        phi_grid=phi_grid,
        mirror_tpm_err=mirror_tpm_err,
        tie_stats={"tie_cause_events": 0, "tie_effect_events": 0, "max_cause_ties": 0, "max_effect_ties": 0},
        size_timings={2: 0.0, 3: 0.0, 4: 0.0, 5: 0.0},
        size_counts={2: 0, 3: 0, 4: 0, 5: 0},
        elapsed=0.0,
        audit_mirror=False,
    )


def run_pyphi_probe_audit() -> Dict[str, Any]:
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    import pyphi
    from pyphi.exceptions import StateUnreachableError
    from pyphi.new_big_phi import maximal_complex, sia

    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    audit: Dict[str, Any] = {
        "pyphi_file": pyphi.__file__,
        "has_dunder_version": hasattr(pyphi, "__version__"),
        "precision": pyphi.config.PRECISION,
        "shortcircuit_sia": pyphi.config.SHORTCIRCUIT_SIA,
    }

    # Probe 1: cm=None vs effective_cm_from_tpm on decoupled C1 Tree
    tpm_c1 = build_tpm("Tree", "COPY_MAJ", 0.0, 0.9, 0.0, 0.05)
    cm_eff = effective_cm_from_tpm(tpm_c1)
    net_eff = pyphi.Network(tpm_c1, cm=cm_eff, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_c1, node_labels=NODE_LABELS)
    st = (0, 0, 0, 0, 0)

    t0 = time.perf_counter()
    phi_eff = float(sia(pyphi.Subsystem(net_eff, st, (0, 1, 2, 3, 4))).phi)
    dt_eff = time.perf_counter() - t0

    t0 = time.perf_counter()
    phi_none = float(sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3, 4))).phi)
    dt_none = time.perf_counter() - t0

    audit["probe_cm_none_vs_effective_c1_tree"] = {
        "phi_effective_cm": phi_eff,
        "phi_default_cm_none": phi_none,
        "diff": abs(phi_eff - phi_none),
        "time_effective_cm_sec": round(dt_eff, 6),
        "time_default_cm_none_sec": round(dt_none, 6),
        "speedup_ratio": round(dt_none / max(dt_eff, 1e-9), 2),
    }

    # Probe 2: maximal_complex() vs exact 26-subset enumeration on Tree COPY_MAJ
    tpm_bal = build_tpm("Tree", "COPY_MAJ", 0.9, 0.9, 0.0, 0.05)
    cm_bal = effective_cm_from_tpm(tpm_bal)
    net_bal = pyphi.Network(tpm_bal, cm=cm_bal, node_labels=NODE_LABELS)
    mc_probe_results = []
    for st_test in ((0, 0, 0, 0, 0), (1, 1, 0, 0, 0)):
        exact_phis = {sub: float(sia(pyphi.Subsystem(net_bal, st_test, sub)).phi) for sub in ALL_SUBSETS}
        top_v = max(exact_phis.values())
        exact_ties = [subset_name(s) for s, v in exact_phis.items() if abs(v - top_v) <= TIE_TOL and v > TIE_TOL]
        try:
            mc = maximal_complex(net_bal, st_test)
            mc_nodes = tuple(mc.subsystem.node_indices) if hasattr(mc, "subsystem") else None
            mc_phi = float(mc.phi)
            mc_err = None
        except Exception as exc:
            mc_nodes = None
            mc_phi = None
            mc_err = f"{type(exc).__name__}: {exc}"
        mc_probe_results.append(
            {
                "state": list(st_test),
                "exact_top_phi": round(top_v, 8),
                "exact_ties": exact_ties,
                "maximal_complex_nodes": subset_name(mc_nodes) if mc_nodes else None,
                "maximal_complex_phi": round(mc_phi, 8) if mc_phi is not None else None,
                "maximal_complex_error": mc_err,
            }
        )
    audit["probe_maximal_complex_vs_exact"] = mc_probe_results

    # Probe 3: StateUnreachableError pickle message doubling
    err = StateUnreachableError((0, 1, 0, 1, 0))
    err_rt = pickle.loads(pickle.dumps(err))
    audit["probe_state_unreachable_pickle"] = {
        "original_str": str(err),
        "unpickled_str": str(err_rt),
        "message_doubled": str(err) != str(err_rt),
    }

    return audit


def check_c4_beta_zero() -> Dict[str, Any]:
    max_err = 0.0
    for rule in RULES:
        tpm_tree = build_tpm("Tree", rule, 0.9, 0.9, 0.0, 0.05)
        for arch in ("Bridged-Managers", "Bridged-Workers", "Ring-with-Hub"):
            tpm_other = build_tpm(arch, rule, 0.9, 0.9, 0.0, 0.05)
            err = float(np.max(np.abs(tpm_tree - tpm_other)))
            if err > max_err:
                max_err = err
    return {"max_abs_diff": max_err, "pass": max_err == 0.0}


def score_hypotheses_and_controls(
    summaries: List[Dict[str, Any]], state_rows: List[Dict[str, Any]], c4_res: Dict[str, Any], quick: bool
) -> Dict[str, Any]:
    by_id = {s["config_id"]: s for s in summaries}
    states_by_cfg: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for r in state_rows:
        states_by_cfg[r["config_id"]].append(r)

    c1_cfgs = [s for s in summaries if s["block"] == "control_C1"]
    c1_tree_ok = all(s["max_top_phi"] <= TIE_TOL for s in c1_cfgs if s["arch"] == "Tree")
    c1_no_p = all(s["nonzero_p_subsets"] == 0 for s in c1_cfgs)
    c1_bm_ok = all(
        set(s["nonzero_subsets"]).issubset({"L1+L2"}) for s in c1_cfgs if s["arch"] == "Bridged-Managers"
    )
    c1_bw_ok = all(
        set(s["nonzero_subsets"]).issubset({"A1+A2"}) for s in c1_cfgs if s["arch"] == "Bridged-Workers"
    )
    c1_pass = bool(c1_cfgs) and c1_tree_ok and c1_no_p and c1_bm_ok and c1_bw_ok

    c2_cfgs = [s for s in summaries if s["block"] == "control_C2"]
    c2_tree_ok = all(s["max_top_phi"] <= TIE_TOL for s in c2_cfgs if s["arch"] == "Tree")
    c2_no_p = all(s["nonzero_p_subsets"] == 0 for s in c2_cfgs)
    c2_pass = bool(c2_cfgs) and c2_tree_ok and c2_no_p

    c3_cfgs = [s for s in summaries if s["block"] == "control_C3"]
    c3_pass = bool(c3_cfgs) and all(
        s["max_top_phi"] <= 1e-12 and abs(s["min_neg_phi"]) <= 1e-12 for s in c3_cfgs
    )

    c5_max_tpm_err = max(s["mirror_tpm_err"] for s in summaries)
    c5_tpm_pass = c5_max_tpm_err < 1e-15

    controls = {
        "C1_decoupled_upward": {
            "pass": c1_pass,
            "tree_zero": c1_tree_ok,
            "p_never_positive": c1_no_p,
            "bm_only_L1L2": c1_bm_ok,
            "bw_only_A1A2": c1_bw_ok,
        },
        "C2_decoupled_downward": {
            "pass": c2_pass,
            "tree_zero": c2_tree_ok,
            "p_never_positive": c2_no_p,
        },
        "C3_pure_product_noise": {
            "pass": c3_pass,
            "max_top_phi": max((s["max_top_phi"] for s in c3_cfgs), default=0.0),
        },
        "C4_beta_zero_reduction": c4_res,
        "C5_mirror_tpm_invariance": {
            "pass": c5_tpm_pass,
            "max_tpm_diff": c5_max_tpm_err,
            "total_pyphi_pos_mirror_breaks": sum(s["mirror_pos_breaks"] for s in summaries),
            "total_pyphi_neg_mirror_breaks": sum(s["mirror_neg_breaks"] for s in summaries),
        },
    }

    if quick:
        return {"controls": controls, "hypotheses": {"note": "Quick mode; full H1-H6 scored on full run."}}

    main_cfgs = [s for s in summaries if s["block"] == "main_factorial"]

    def pool_states(cfgs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        out: List[Dict[str, Any]] = []
        for c in cfgs:
            out.extend(states_by_cfg[c["config_id"]])
        return out

    # H1
    tree_main = [s for s in main_cfgs if s["arch"] == "Tree"]
    tree_st = pool_states(tree_main)
    tree_pos = [r for r in tree_st if r["top_phi"] > TIE_TOL]
    h1_frac_whole = sum(r["whole_in_top"] for r in tree_pos) / len(tree_pos)
    h1_mean_ratio = float(np.mean([r["whole_phi_pos"] / r["top_phi"] for r in tree_pos]))
    h1_verdict = "S" if (h1_frac_whole < 0.25 and h1_mean_ratio < 0.50) else "R"

    # H2
    def mgmt_occ(arch: str) -> float:
        cfgs = [s for s in main_cfgs if s["arch"] == arch and s["regime"] == "Balanced"]
        pos = [r for r in pool_states(cfgs) if r["top_phi"] > TIE_TOL]
        return sum(r["mgmt_in_top"] for r in pos) / len(pos)

    h2_bm = mgmt_occ("Bridged-Managers")
    h2_tree = mgmt_occ("Tree")
    h2_bw = mgmt_occ("Bridged-Workers")
    h2_verdict = "S" if ((h2_bm - h2_tree) >= 0.15 and h2_bm > h2_bw) else "R"

    # H3 & H4
    def arch_stats(arch: str) -> Dict[str, float]:
        cfgs = [s for s in main_cfgs if s["arch"] == arch]
        st = pool_states(cfgs)
        pos = [r for r in st if r["top_phi"] > TIE_TOL]
        return {
            "mean_whole_phi_pos": float(np.mean([r["whole_phi_pos"] for r in st])),
            "frac_whole_pos": sum(1 for r in st if r["whole_phi_raw"] > TIE_TOL) / len(st),
            "frac_whole_in_top_pos": sum(r["whole_in_top"] for r in pos) / len(pos),
            "frac_mgmt_in_top_pos": sum(r["mgmt_in_top"] for r in pos) / len(pos),
            "frac_local_in_top_pos": sum(r["local_in_top"] for r in pos) / len(pos),
            "frac_branch_in_top_pos": sum(r["branch_in_top"] for r in pos) / len(pos),
            "frac_ring4_in_top_pos": sum(r["ring4_in_top"] for r in pos) / len(pos),
            "frac_lateral_in_top_pos": sum(r["lateral_in_top"] for r in pos) / len(pos),
            "n_pos_states": len(pos),
        }

    astats = {a: arch_stats(a) for a in ARCHITECTURES}
    h3_verdict = (
        "S"
        if (
            astats["Bridged-Workers"]["mean_whole_phi_pos"] > astats["Tree"]["mean_whole_phi_pos"]
            and astats["Bridged-Workers"]["mean_whole_phi_pos"]
            > astats["Bridged-Managers"]["mean_whole_phi_pos"]
            and astats["Bridged-Workers"]["frac_whole_in_top_pos"]
            > astats["Tree"]["frac_whole_in_top_pos"]
            and astats["Bridged-Workers"]["frac_whole_in_top_pos"]
            > astats["Bridged-Managers"]["frac_whole_in_top_pos"]
        )
        else "R"
    )

    h4_verdict = (
        "S"
        if (
            astats["Ring-with-Hub"]["mean_whole_phi_pos"] > astats["Tree"]["mean_whole_phi_pos"]
            and astats["Ring-with-Hub"]["frac_whole_in_top_pos"] < 0.50
        )
        else "R"
    )

    # H5
    rstats = {}
    for rule in RULES:
        cfgs = [s for s in main_cfgs if s["rule"] == rule]
        st = pool_states(cfgs)
        pos = [r for r in st if r["top_phi"] > TIE_TOL]
        rstats[rule] = {
            "mean_whole_phi_pos": float(np.mean([r["whole_phi_pos"] for r in st])),
            "frac_whole_pos": sum(1 for r in st if r["whole_phi_raw"] > TIE_TOL) / len(st),
            "frac_whole_in_top_pos": sum(r["whole_in_top"] for r in pos) / max(1, len(pos)),
        }
    h5_verdict = (
        "S"
        if (
            rstats["XOR"]["mean_whole_phi_pos"] - rstats["AND"]["mean_whole_phi_pos"] >= 0.05
            and rstats["XOR"]["mean_whole_phi_pos"] - rstats["NOISY_OR"]["mean_whole_phi_pos"] >= 0.05
            and rstats["XOR"]["frac_whole_pos"] > rstats["AND"]["frac_whole_pos"]
            and rstats["XOR"]["frac_whole_pos"] > rstats["NOISY_OR"]["frac_whole_pos"]
        )
        else "R"
    )

    # H6a
    reg_stats = {}
    for reg in ("Balanced", "Top-Down", "Bottom-Up"):
        cfgs = [s for s in main_cfgs if s["regime"] == reg]
        st = pool_states(cfgs)
        reg_stats[reg] = {
            "mean_whole_phi_pos": float(np.mean([r["whole_phi_pos"] for r in st])),
            "frac_whole_pos": sum(1 for r in st if r["whole_phi_raw"] > TIE_TOL) / len(st),
        }
    h6a_pass = (
        reg_stats["Balanced"]["mean_whole_phi_pos"] > reg_stats["Top-Down"]["mean_whole_phi_pos"]
        and reg_stats["Balanced"]["mean_whole_phi_pos"] > reg_stats["Bottom-Up"]["mean_whole_phi_pos"]
    )

    # H6b
    noise_series = {}
    mono_count = 0
    drop50_count = 0
    for arch in ARCHITECTURES:
        beta = 0.0 if arch == "Tree" else 0.8
        for rule in ("COPY_MAJ", "XOR"):
            vals = {}
            for eps in (0.01, 0.05, 0.15, 0.30):
                cid = f"main_{arch}_{rule}_Balanced_b{beta:.1f}" if eps == 0.05 else f"noise_{arch}_{rule}_e{eps:.2f}"
                vals[str(eps)] = by_id[cid]["mean_whole_phi_pos"]
            seq = [vals["0.01"], vals["0.05"], vals["0.15"], vals["0.3"]]
            is_mono = all(seq[i + 1] <= seq[i] + 1e-6 for i in range(3))
            drop_frac = (seq[0] - seq[3]) / seq[0] if seq[0] > 1e-12 else 0.0
            is_drop50 = seq[0] > 1e-12 and drop_frac >= 0.50
            if is_mono:
                mono_count += 1
            if is_drop50:
                drop50_count += 1
            noise_series[f"{arch}_{rule}"] = {
                "vals": vals,
                "monotone": is_mono,
                "drop_frac_0.01_to_0.30": drop_frac,
                "drop50": is_drop50,
            }
    h6b_pass = mono_count >= 6 and drop50_count == 8
    h6_verdict = "S" if (h6a_pass and h6b_pass) else "R"

    hypotheses = {
        "H1": {
            "verdict": h1_verdict,
            "tree_frac_whole_in_top_pos": h1_frac_whole,
            "tree_mean_whole_to_top_ratio": h1_mean_ratio,
            "n_tree_pos_states": len(tree_pos),
        },
        "H2": {
            "verdict": h2_verdict,
            "bm_mgmt_occ": h2_bm,
            "tree_mgmt_occ": h2_tree,
            "bw_mgmt_occ": h2_bw,
            "bm_minus_tree": h2_bm - h2_tree,
        },
        "H3": {"verdict": h3_verdict, "arch_stats": astats},
        "H4": {
            "verdict": h4_verdict,
            "ring_mean_whole_phi_pos": astats["Ring-with-Hub"]["mean_whole_phi_pos"],
            "tree_mean_whole_phi_pos": astats["Tree"]["mean_whole_phi_pos"],
            "ring_frac_whole_in_top_pos": astats["Ring-with-Hub"]["frac_whole_in_top_pos"],
        },
        "H5": {"verdict": h5_verdict, "rule_stats": rstats},
        "H6": {
            "verdict": h6_verdict,
            "h6a_pass": h6a_pass,
            "h6b_pass": h6b_pass,
            "regime_stats": reg_stats,
            "mono_count": mono_count,
            "drop50_count": drop50_count,
            "noise_series": noise_series,
        },
    }
    return {"controls": controls, "hypotheses": hypotheses}


def main() -> None:
    parser = argparse.ArgumentParser(description="Hierarchical Federation n=5 exact IIT-4.0 study")
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (default: 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast deterministic CI verification subset")
    parser.add_argument("--no-write", action="store_true", help="Do not overwrite results/ files")
    args = parser.parse_args()

    t_start = time.perf_counter()
    specs = build_config_grid(quick=args.quick)
    states_subset = [0, 3, 14, 31] if args.quick else None

    c4_res = check_c4_beta_zero()
    probe_audit = run_pyphi_probe_audit()

    live_specs = [s for s in specs if s.eval_mode != "dual_from_and"]
    dual_specs = [s for s in specs if s.eval_mode == "dual_from_and"]

    results_by_id: Dict[str, Dict[str, Any]] = {}

    if args.jobs <= 1:
        _init_worker()
        for spec in live_specs:
            results_by_id[spec.config_id] = evaluate_config(spec, states_subset=states_subset)
    else:
        with ProcessPoolExecutor(max_workers=args.jobs, initializer=_init_worker) as pool:
            futs = {pool.submit(evaluate_config, spec, states_subset): spec for spec in live_specs}
            for fut in as_completed(futs):
                spec = futs[fut]
                results_by_id[spec.config_id] = fut.result()

    # Live duality audit: compare Bridged-Managers AND vs Bridged-Managers NOISY_OR (both evaluated live on 32 states)
    duality_max_diff = None
    if not args.quick:
        g_and = results_by_id["main_Bridged-Managers_AND_Balanced_b0.8"]["phi_grid"]
        g_or = results_by_id["main_Bridged-Managers_NOISY_OR_Balanced_b0.8"]["phi_grid"]
        diffs = [
            abs(g_and[(s, sub)] - g_or[(31 - s, sub)])
            for s in range(32)
            for sub in ALL_SUBSETS
            if g_and[(s, sub)] is not None and g_or[(31 - s, sub)] is not None
        ]
        duality_max_diff = float(max(diffs)) if diffs else 0.0

    # Exact bit-flip dual reconstruction for remaining NOISY_OR configs
    for spec in dual_specs:
        assert spec.dual_source_id is not None
        and_grid = results_by_id[spec.dual_source_id]["phi_grid"]
        results_by_id[spec.config_id] = reconstruct_dual_noisy_or(spec, and_grid)

    summaries = [results_by_id[s.config_id]["summary"] for s in specs]
    all_state_rows: List[Dict[str, Any]] = []
    for s in specs:
        all_state_rows.extend(results_by_id[s.config_id]["states"])

    scored = score_hypotheses_and_controls(summaries, all_state_rows, c4_res, quick=args.quick)
    total_sec = time.perf_counter() - t_start

    total_size_timings = {k: sum(s["size_timings"][k] for s in summaries) for k in (2, 3, 4, 5)}
    total_size_counts = {k: sum(s["size_counts"][k] for s in summaries) for k in (2, 3, 4, 5)}
    worst_neg = min(summaries, key=lambda s: s["min_neg_phi"])
    mirror_ex = next((s["mirror_break_example"] for s in summaries if s["mirror_break_example"]), None)

    pyphi_audit = {
        "probes": probe_audit,
        "live_and_noisy_or_duality_max_diff": duality_max_diff,
        "run_totals": {
            "total_configs": len(summaries),
            "live_configs": len(live_specs),
            "dual_reconstructed_configs": len(dual_specs),
            "total_state_rows": len(all_state_rows),
            "live_subset_sia_calls": sum(total_size_counts.values()),
            "total_neg_phi_events_expanded": sum(s["neg_events"] for s in summaries),
            "configs_with_neg_phi": sum(1 for s in summaries if s["neg_events"] > 0),
            "worst_neg_phi": worst_neg["min_neg_phi"],
            "worst_neg_example": worst_neg["min_neg_example"],
            "total_unreachable_events": sum(s["unreachable_events"] for s in summaries),
            "total_cause_tie_events_live": sum(s["tie_cause_events"] for s in summaries),
            "total_effect_tie_events_live": sum(s["tie_effect_events"] for s in summaries),
            "max_cause_ties": max(s["max_cause_ties"] for s in summaries),
            "max_effect_ties": max(s["max_effect_ties"] for s in summaries),
            "total_mirror_pos_breaks_full32": sum(s["mirror_pos_breaks"] for s in summaries),
            "total_mirror_neg_breaks_full32": sum(s["mirror_neg_breaks"] for s in summaries),
            "max_mirror_pos_diff_full32": max(s["max_mirror_pos_diff"] for s in summaries),
            "max_mirror_neg_diff_full32": max(s["max_mirror_neg_diff"] for s in summaries),
            "mirror_neg_break_example": mirror_ex,
            "mean_ms_per_live_sia_by_subset_size": {
                str(k): round(1000.0 * total_size_timings[k] / max(1, total_size_counts[k]), 3)
                for k in (2, 3, 4, 5)
            },
            "total_sec_by_subset_size": {str(k): round(total_size_timings[k], 3) for k in (2, 3, 4, 5)},
        },
    }

    if not args.no_write and not args.quick:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        with open(RESULTS_DIR / "summary.json", "w") as f:
            json.dump(
                {
                    "meta": {
                        "total_configs": len(summaries),
                        "live_configs": len(live_specs),
                        "total_states": len(all_state_rows),
                        "live_sia_calls": sum(total_size_counts.values()),
                        "elapsed_sec": round(total_sec, 2),
                        "jobs": args.jobs,
                    },
                    "controls": scored["controls"],
                    "hypotheses": scored["hypotheses"],
                    "configs": summaries,
                },
                f,
                indent=2,
            )

        with open(RESULTS_DIR / "pyphi_audit.json", "w") as f:
            json.dump(pyphi_audit, f, indent=2)

        cfg_fields = [
            "config_id",
            "block",
            "arch",
            "rule",
            "regime",
            "alpha_up",
            "alpha_down",
            "beta",
            "eps",
            "eval_mode",
            "n_states",
            "n_pos_states",
            "n_whole_pos_states",
            "mean_whole_phi_pos",
            "mean_whole_phi_raw",
            "max_whole_phi_pos",
            "mean_top_phi",
            "max_top_phi",
            "mean_whole_to_top_ratio",
            "frac_whole_in_top_pos",
            "frac_mgmt_in_top_pos",
            "frac_local_in_top_pos",
            "frac_branch_in_top_pos",
            "frac_ring4_in_top_pos",
            "frac_lateral_in_top_pos",
            "n_states_with_ties",
            "neg_events",
            "min_neg_phi",
            "unreachable_events",
            "mirror_pos_breaks",
            "mirror_neg_breaks",
            "elapsed_sec",
        ]
        with open(RESULTS_DIR / "configs.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cfg_fields)
            w.writeheader()
            for s in summaries:
                w.writerow({k: s[k] for k in cfg_fields})

        st_fields = list(all_state_rows[0].keys())
        with open(RESULTS_DIR / "states.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=st_fields)
            w.writeheader()
            w.writerows(all_state_rows)

    ctrl = scored["controls"]
    print(
        f"MODE: {'QUICK' if args.quick else 'FULL'} | configs={len(summaries)} | "
        f"states={len(all_state_rows)} | live_sia_calls={sum(total_size_counts.values())} | "
        f"elapsed={total_sec:.2f}s"
    )
    print(f"C1 decoupled_upward: {'PASS' if ctrl['C1_decoupled_upward']['pass'] else 'FAIL'}")
    print(f"C2 decoupled_downward: {'PASS' if ctrl['C2_decoupled_downward']['pass'] else 'FAIL'}")
    print(f"C3 pure_product_noise: {'PASS' if ctrl['C3_pure_product_noise']['pass'] else 'FAIL'}")
    print(f"C4 beta_zero_reduction: {'PASS' if ctrl['C4_beta_zero_reduction']['pass'] else 'FAIL'}")
    print(f"C5 mirror_tpm_invariance: {'PASS' if ctrl['C5_mirror_tpm_invariance']['pass'] else 'FAIL'}")

    if args.quick:
        for s in summaries:
            if s["block"] == "main_factorial":
                print(
                    f"  {s['config_id']}: mean_whole={s['mean_whole_phi_pos']:.6f}, "
                    f"mean_top={s['mean_top_phi']:.6f}, whole_top={s['frac_whole_in_top_pos']:.3f}, "
                    f"mgmt_top={s['frac_mgmt_in_top_pos']:.3f}"
                )
        print("QUICK OK")
    else:
        hyps = scored["hypotheses"]
        tally = ", ".join(f"{k} {hyps[k]['verdict']}" for k in ("H1", "H2", "H3", "H4", "H5", "H6"))
        print(f"TALLY: {tally}")
        print(
            f"PYPHI AUDIT: neg_events={pyphi_audit['run_totals']['total_neg_phi_events_expanded']}, "
            f"mirror_pos_breaks={pyphi_audit['run_totals']['total_mirror_pos_breaks_full32']}, "
            f"mirror_neg_breaks={pyphi_audit['run_totals']['total_mirror_neg_breaks_full32']}, "
            f"unreachable={pyphi_audit['run_totals']['total_unreachable_events']}, "
            f"duality_max_diff={duality_max_diff}"
        )
        print("FULL OK")


if __name__ == "__main__":
    main()
