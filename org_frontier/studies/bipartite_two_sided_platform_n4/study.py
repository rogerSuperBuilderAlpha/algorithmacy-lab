#!/usr/bin/env python3
"""Two-Sided Bipartite Platform Matching vs. Direct Disintermediation (n = 4).

Exact IIT 4.0 PyPhi study of a four-party two-sided platform:
  B (0): Buyer
  S (1): Seller
  M (2): Algorithmic Matcher
  P (3): Market Price

Sweep: off-platform disintermediation d (direct B <-> S replacing M-mediation)
and algorithmic price-feedback weight p (P <-> M loop strength).

Usage:
  python -m org_frontier.studies.bipartite_two_sided_platform_n4.study --jobs 2
  python -m org_frontier.studies.bipartite_two_sided_platform_n4.study --quick --jobs 2
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import os
import pathlib
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import exceptions, network as pyphi_network, new_big_phi, partition, subsystem as pyphi_subsystem
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODES = ("B", "S", "M", "P")
N = 4
ALL_STATES = tuple(
    tuple((idx >> i) & 1 for i in range(N)) for idx in range(1 << N)
)  # little-endian (PyPhi state-by-node order)
MULTI_SUBSETS = tuple(
    comb for r in range(2, N + 1) for comb in itertools.combinations(range(N), r)
)
MAIN_D = (0.0, 0.25, 0.50, 0.75, 1.0)
MAIN_P = (0.0, 0.50, 1.0)
RULES = ("AND", "XOR", "MAJ")
NOISE_EPS = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
CORNERS = ((0.0, 0.0), (0.0, 1.0), (1.0, 0.0), (1.0, 1.0))  # (d, p)
TIE_TOL = 1e-9
ZERO_TOL = 1e-9


def pyphi_tree_sha256() -> tuple[int, str]:
    """Combined SHA-256 across all site-packages/pyphi/**/*.py files."""
    p = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(p.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        rel = f.relative_to(p).as_posix()
        h.update(rel.encode())
        h.update(b"\0")
        h.update(f.read_bytes())
        h.update(b"\0")
    return len(files), h.hexdigest()


def g2(rule: str, x: int, y: int) -> int:
    if rule == "AND":
        return x & y
    if rule == "XOR":
        return x ^ y
    if rule == "MAJ":
        return x | y
    raise ValueError(f"Unknown rule: {rule}")


def g3(rule: str, x: int, y: int, z: int) -> int:
    if rule == "AND":
        return x & y & z
    if rule == "XOR":
        return x ^ y ^ z
    if rule == "MAJ":
        return 1 if (x + y + z) >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(d: float, p: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build 16x4 state-by-node TPM (little-endian) and exact 4x4 connectivity matrix.

    d: off-platform disintermediation (direct B <-> S replacing M-mediation).
    p: algorithmic price-feedback weight (P <-> M loop strength).
    """
    tpm = np.zeros((1 << N, N), dtype=float)
    for idx, (b, s_, m, pr) in enumerate(ALL_STATES):
        q_b = (1.0 - d) * g2(rule, m, pr) + d * g2(rule, s_, pr)
        q_s = (1.0 - d) * g2(rule, m, pr) + d * g2(rule, b, pr)
        q_m = (1.0 - p) * g2(rule, b, s_) + p * g3(rule, b, s_, pr)
        q_p = (1.0 - p) * g2(rule, b, s_) + p * g3(rule, b, s_, m)
        for j, q in enumerate((q_b, q_s, q_m, q_p)):
            tpm[idx, j] = (1.0 - 2.0 * eps) * q + eps

    cm = np.zeros((N, N), dtype=int)
    # B (col 0): M if d < 1, S if d > 0, P always
    if d < 1.0:
        cm[2, 0] = 1
    if d > 0.0:
        cm[1, 0] = 1
    cm[3, 0] = 1
    # S (col 1): M if d < 1, B if d > 0, P always
    if d < 1.0:
        cm[2, 1] = 1
    if d > 0.0:
        cm[0, 1] = 1
    cm[3, 1] = 1
    # M (col 2): B, S always; P if p > 0
    cm[0, 2] = 1
    cm[1, 2] = 1
    if p > 0.0:
        cm[3, 2] = 1
    # P (col 3): B, S always; M if p > 0
    cm[0, 3] = 1
    cm[1, 3] = 1
    if p > 0.0:
        cm[2, 3] = 1
    return tpm, cm


def check_c1_cell(tpm: np.ndarray, cm: np.ndarray, eps: float) -> dict[str, Any]:
    """Verify TPM bounds, eps=0.5 uniformity, and exact cm[i,j]==0 zero-dependence."""
    in_bounds = bool(np.all((tpm >= -1e-15) & (tpm <= 1.0 + 1e-15)))
    eps50_ok = True
    if abs(eps - 0.5) < 1e-12:
        eps50_ok = bool(np.allclose(tpm, 0.5, atol=1e-12))
    max_zero_dep = 0.0
    for i in range(N):
        bit = 1 << i
        for j in range(N):
            if cm[i, j] == 0:
                for idx in range(1 << N):
                    if (idx & bit) == 0:
                        diff = abs(tpm[idx | bit, j] - tpm[idx, j])
                        if diff > max_zero_dep:
                            max_zero_dep = diff
    return {
        "in_bounds": in_bounds,
        "eps50_ok": eps50_ok,
        "max_zero_dep": max_zero_dep,
        "passed": in_bounds and eps50_ok and (max_zero_dep == 0.0),
    }


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new node i corresponds to old node perm[i]."""
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << N):
        new_state = tuple((new_idx >> i) & 1 for i in range(N))
        old_state = [0] * N
        for new_i, old_i in enumerate(perm):
            old_state[old_i] = new_state[new_i]
        old_idx = sum(old_state[i] << i for i in range(N))
        for new_j, old_j in enumerate(perm):
            new_tpm[new_idx, new_j] = tpm[old_idx, old_j]
    new_cm = np.zeros_like(cm)
    for new_i, old_i in enumerate(perm):
        for new_j, old_j in enumerate(perm):
            new_cm[new_i, new_j] = cm[old_i, old_j]
    return new_tpm, new_cm


def subset_label(sub: tuple[int, ...], labels: tuple[str, ...] = NODES) -> str:
    return "".join(labels[i] for i in sub)


def eval_network_cell(args: tuple[float, float, str, float]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 multi-node subsets for one (d, p, rule, eps) cell."""
    d, p, rule, eps = args
    tpm, cm = build_tpm_and_cm(d, p, rule, eps)
    c1 = check_c1_cell(tpm, cm, eps)
    net = pyphi_network.Network(tpm, cm=cm, node_labels=NODES)

    sia_calls = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    unreachable_states = 0
    unreachable_errors = 0

    phi_4_list: list[float] = []
    phi_max_list: list[float] = []
    pos_states = 0
    unique_4node_pos = 0
    unique_mp_pos = 0
    unique_bs_pos = 0
    bs_winner_pos = 0
    mp_winner_pos = 0
    party_inc = {name: 0.0 for name in NODES}
    winner_counts: dict[str, float] = {}
    per_state_raw: dict[str, dict[str, float]] = {}

    for state in ALL_STATES:
        state_key = "".join(str(b) for b in state)
        state_phis: dict[tuple[int, ...], float] = {}
        state_raws: dict[str, float] = {}
        state_unreachable = False
        for sub in MULTI_SUBSETS:
            try:
                subsys = pyphi_subsystem.Subsystem(net, state, nodes=sub)
            except exceptions.StateUnreachableError:
                state_unreachable = True
                unreachable_errors += 1
                break
            res = new_big_phi.sia(subsys)
            sia_calls += 1
            raw = float(res.phi)
            if raw < 0.0:
                neg_raw_count += 1
                if raw < min_raw_phi:
                    min_raw_phi = raw
            clamped = max(0.0, raw)
            state_phis[sub] = clamped
            state_raws[subset_label(sub)] = raw

        if state_unreachable:
            unreachable_states += 1
            phi_4_list.append(0.0)
            phi_max_list.append(0.0)
            continue

        per_state_raw[state_key] = state_raws
        phi4 = state_phis[(0, 1, 2, 3)]
        max_phi = max(state_phis.values())
        phi_4_list.append(phi4)
        phi_max_list.append(max_phi)

        if max_phi > ZERO_TOL:
            pos_states += 1
            winners = [sub for sub, val in state_phis.items() if max_phi - val <= TIE_TOL]
            w_frac = 1.0 / len(winners)
            for w in winners:
                lbl = subset_label(w)
                winner_counts[lbl] = winner_counts.get(lbl, 0.0) + w_frac
                for idx_n in w:
                    party_inc[NODES[idx_n]] += w_frac
            if len(winners) == 1 and winners[0] == (0, 1, 2, 3):
                unique_4node_pos += 1
            if len(winners) == 1 and winners[0] == (2, 3):
                unique_mp_pos += 1
            if len(winners) == 1 and winners[0] == (0, 1):
                unique_bs_pos += 1
            if (2, 3) in winners:
                mp_winner_pos += 1
            if (0, 1) in winners:
                bs_winner_pos += 1

    party_rates = {
        name: (party_inc[name] / pos_states if pos_states > 0 else 0.0) for name in NODES
    }
    return {
        "d": d,
        "p": p,
        "rule": rule,
        "eps": eps,
        "c1": c1,
        "sia_calls": sia_calls,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "unreachable_states": unreachable_states,
        "unreachable_errors": unreachable_errors,
        "pos_states": pos_states,
        "reachable_states": 16 - unreachable_states,
        "mean_phi_4": float(np.mean(phi_4_list)),
        "mean_phi_max": float(np.mean(phi_max_list)),
        "unique_4node_pos": unique_4node_pos,
        "unique_4node_rate_pos": (unique_4node_pos / pos_states if pos_states > 0 else 0.0),
        "unique_mp_pos": unique_mp_pos,
        "unique_mp_rate_pos": (unique_mp_pos / pos_states if pos_states > 0 else 0.0),
        "unique_bs_pos": unique_bs_pos,
        "unique_bs_rate_pos": (unique_bs_pos / pos_states if pos_states > 0 else 0.0),
        "mp_winner_rate_pos": (mp_winner_pos / pos_states if pos_states > 0 else 0.0),
        "bs_winner_rate_pos": (bs_winner_pos / pos_states if pos_states > 0 else 0.0),
        "party_inclusion": party_rates,
        "winner_counts": dict(sorted(winner_counts.items(), key=lambda kv: (-kv[1], kv[0]))),
        "per_state_raw": per_state_raw,
    }


def _raise_unreachable_worker(args: tuple[float, float, str]) -> str:
    """Worker intentionally letting StateUnreachableError cross ProcessPoolExecutor."""
    d, p, rule = args
    tpm, cm = build_tpm_and_cm(d, p, rule, 0.0)
    net = pyphi_network.Network(tpm, cm=cm, node_labels=NODES)
    for state in ALL_STATES:
        pyphi_subsystem.Subsystem(net, state, nodes=(0, 1, 2, 3))
    return "all_reachable"


def _c2_one_perm(
    cells_by_key: dict[tuple, dict[str, Any]], perm: tuple[int, ...], name: str
) -> dict[str, Any]:
    """Compare original vs relabeled sia() over 4 corners x 3 rules x 16 states x 11 subsets."""
    new_labels = tuple(NODES[i] for i in perm)
    paired_calls = 0
    skipped_unreachable = 0
    raw_asym_count = 0
    clamped_asym_count = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    examples: list[dict[str, Any]] = []

    for d, p in CORNERS:
        for rule in RULES:
            orig_cell = cells_by_key[(d, p, rule, 0.05)]
            tpm, cm = build_tpm_and_cm(d, p, rule, 0.05)
            rtpm, rcm = permute_tpm_and_cm(tpm, cm, perm)
            rnet = pyphi_network.Network(rtpm, cm=rcm, node_labels=new_labels)
            for state in ALL_STATES:
                rstate = tuple(state[i] for i in perm)
                orig_state_key = "".join(str(b) for b in state)
                if orig_state_key not in orig_cell["per_state_raw"]:
                    skipped_unreachable += len(MULTI_SUBSETS)
                    continue
                for sub in MULTI_SUBSETS:
                    # Map original subset into relabeled indices
                    rsub = tuple(sorted(perm.index(i) for i in sub))
                    try:
                        rsubsys = pyphi_subsystem.Subsystem(rnet, rstate, nodes=rsub)
                    except exceptions.StateUnreachableError:
                        skipped_unreachable += 1
                        continue
                    rres = new_big_phi.sia(rsubsys)
                    paired_calls += 1
                    r_raw = float(rres.phi)
                    o_raw = orig_cell["per_state_raw"][orig_state_key][subset_label(sub)]
                    raw_diff = abs(r_raw - o_raw)
                    clamped_diff = abs(max(0.0, r_raw) - max(0.0, o_raw))
                    if raw_diff > 1e-9:
                        raw_asym_count += 1
                        if raw_diff > max_raw_diff:
                            max_raw_diff = raw_diff
                        if len(examples) < 8:
                            examples.append(
                                {
                                    "perm": name,
                                    "d": d,
                                    "p": p,
                                    "rule": rule,
                                    "state": orig_state_key,
                                    "subset": subset_label(sub),
                                    "orig_raw": o_raw,
                                    "relabeled_raw": r_raw,
                                    "raw_diff": raw_diff,
                                    "clamped_diff": clamped_diff,
                                }
                            )
                    if clamped_diff > 1e-9:
                        clamped_asym_count += 1
                        if clamped_diff > max_clamped_diff:
                            max_clamped_diff = clamped_diff
    return {
        "perm": name,
        "perm_indices": list(perm),
        "new_order": list(new_labels),
        "paired_calls": paired_calls,
        "skipped_unreachable": skipped_unreachable,
        "raw_asym_count": raw_asym_count,
        "max_raw_diff": max_raw_diff,
        "clamped_asym_count": clamped_asym_count,
        "max_clamped_diff": max_clamped_diff,
        "clamped_passed": clamped_asym_count == 0,
        "examples": examples,
    }


def run_c2_relabeling(cells_by_key: dict[tuple, dict[str, Any]], jobs: int) -> dict[str, Any]:
    """C2: twin swap B <-> S and full reversal (B,S,M,P) -> (P,M,S,B), 4 corners x 3 rules, eps=0.05."""
    twin = _c2_one_perm(cells_by_key, (1, 0, 2, 3), "twin_swap_B_S")
    rev = _c2_one_perm(cells_by_key, (3, 2, 1, 0), "reversal")
    return {
        "paired_calls": twin["paired_calls"] + rev["paired_calls"],
        "raw_asym_count": twin["raw_asym_count"] + rev["raw_asym_count"],
        "max_raw_diff": max(twin["max_raw_diff"], rev["max_raw_diff"]),
        "clamped_asym_count": twin["clamped_asym_count"] + rev["clamped_asym_count"],
        "max_clamped_diff": max(twin["max_clamped_diff"], rev["max_clamped_diff"]),
        "clamped_passed": twin["clamped_passed"] and rev["clamped_passed"],
        "twin_swap_B_S": {k: v for k, v in twin.items() if k != "examples"},
        "reversal": {k: v for k, v in rev.items() if k != "examples"},
        "examples": twin["examples"] + rev["examples"],
    }


def run_pyphi_audit(
    cells_by_key: dict[tuple, dict[str, Any]], c2: dict[str, Any]
) -> dict[str, Any]:
    """Systematic PyPhi 4.0 upstream software-engineering audit on this study's networks."""
    defects: dict[str, dict[str, Any]] = {}

    # 1. Negative raw sia.phi
    total_sia = sum(c["sia_calls"] for c in cells_by_key.values())
    total_neg = sum(c["neg_raw_count"] for c in cells_by_key.values())
    min_raw = min(c["min_raw_phi"] for c in cells_by_key.values())
    defects["negative_raw_sia_phi"] = {
        "reproduced": total_neg > 0,
        "location": "pyphi/new_big_phi/__init__.py:297-413",
        "total_sia_calls": total_sia,
        "negative_count": total_neg,
        "min_raw_phi": min_raw,
    }

    # 2. C2 node-relabeling sia.phi asymmetry
    defects["relabeling_sia_asymmetry"] = {
        "reproduced": c2["raw_asym_count"] > 0 or c2["clamped_asym_count"] > 0,
        "location": "pyphi/new_big_phi/__init__.py:297-413",
        "twin_swap_B_S": c2["twin_swap_B_S"],
        "reversal": c2["reversal"],
        "paired_calls": c2["paired_calls"],
        "raw_asym_count": c2["raw_asym_count"],
        "max_raw_diff": c2["max_raw_diff"],
        "clamped_asym_count": c2["clamped_asym_count"],
        "max_clamped_diff": c2["max_clamped_diff"],
    }

    # 3. ExplicitTPM.infer_cm() round-trip false edges across all 45 main-grid networks
    mutated_nets = 0
    false_edges_total = 0
    missing_edges_total = 0
    for d in MAIN_D:
        for p in MAIN_P:
            for rule in RULES:
                tpm, cm = build_tpm_and_cm(d, p, rule, 0.05)
                inferred = ExplicitTPM(tpm).infer_cm()
                diff = inferred - cm
                fe = int(np.sum(diff > 0))
                me = int(np.sum(diff < 0))
                if fe > 0 or me > 0:
                    mutated_nets += 1
                    false_edges_total += fe
                    missing_edges_total += me
    defects["infer_cm_false_edges"] = {
        "reproduced": mutated_nets > 0,
        "location": "pyphi/tpm.py:478-488",
        "networks_tested": 45,
        "mutated_networks": mutated_nets,
        "false_edges_total": false_edges_total,
        "missing_edges_total": missing_edges_total,
    }

    # 4. Network(tpm, cm=None) slowdown & drift vs explicit cm on (0.0, 0.0, XOR, 0.05)
    tpm0, cm0 = build_tpm_and_cm(0.0, 0.0, "XOR", 0.05)
    net_explicit = pyphi_network.Network(tpm0, cm=cm0, node_labels=NODES)
    net_none = pyphi_network.Network(tpm0, cm=None, node_labels=NODES)
    t0 = time.perf_counter()
    phis_exp = [
        float(new_big_phi.sia(pyphi_subsystem.Subsystem(net_explicit, st, nodes=(0, 1, 2, 3))).phi)
        for st in ALL_STATES
    ]
    dt_exp = time.perf_counter() - t0
    t1 = time.perf_counter()
    phis_none = [
        float(new_big_phi.sia(pyphi_subsystem.Subsystem(net_none, st, nodes=(0, 1, 2, 3))).phi)
        for st in ALL_STATES
    ]
    dt_none = time.perf_counter() - t1
    max_cm_none_drift = max(abs(a - b) for a, b in zip(phis_exp, phis_none))
    slowdown = dt_none / dt_exp if dt_exp > 0 else 0.0
    defects["cm_none_slowdown_and_drift"] = {
        "reproduced": slowdown > 2.0 or max_cm_none_drift > 1e-9,
        "location": "pyphi/network.py:58-75",
        "explicit_cm_edges": int(cm0.sum()),
        "cm_none_edges": int(net_none.cm.sum()),
        "explicit_sec": dt_exp,
        "cm_none_sec": dt_none,
        "slowdown_x": slowdown,
        "max_raw_phi_drift": max_cm_none_drift,
    }

    # 5. 1e-9 ghost-edge sensitivity in ExplicitTPM.infer_cm()
    tpm_ghost = tpm0.copy()
    tpm_ghost[0, 0] += 1e-9
    cm_clean_inf = ExplicitTPM(tpm0).infer_cm()
    cm_ghost_inf = ExplicitTPM(tpm_ghost).infer_cm()
    ghost_added_edges = int(np.sum((cm_ghost_inf - cm_clean_inf) > 0))
    net_ghost = pyphi_network.Network(tpm_ghost, cm=cm_ghost_inf, node_labels=NODES)
    t2 = time.perf_counter()
    for st in ALL_STATES[:4]:
        new_big_phi.sia(pyphi_subsystem.Subsystem(net_explicit, st, nodes=(0, 1, 2, 3)))
    dt_clean4 = time.perf_counter() - t2
    t3 = time.perf_counter()
    for st in ALL_STATES[:4]:
        new_big_phi.sia(pyphi_subsystem.Subsystem(net_ghost, st, nodes=(0, 1, 2, 3)))
    dt_ghost4 = time.perf_counter() - t3
    defects["ghost_edge_1e9_sensitivity"] = {
        "reproduced": ghost_added_edges > 0,
        "location": "pyphi/tpm.py:478-488",
        "clean_inferred_edges": int(cm_clean_inf.sum()),
        "ghost_inferred_edges": int(cm_ghost_inf.sum()),
        "added_edges": ghost_added_edges,
        "slowdown_x_4states": (dt_ghost4 / dt_clean4 if dt_clean4 > 0 else 0.0),
    }

    # 6. maximal_complex() singleton / relabeling / NullPhiStructure on (1.0, 1.0, rule, 0.05)
    perm = (3, 2, 1, 0)
    rev_labels = tuple(NODES[i] for i in perm)
    mc_singletons = 0
    mc_null_structs = 0
    mc_relabel_flips = 0
    mc_attr_errors = 0
    mc_tested = 0
    for rule in RULES:
        tpm_c, cm_c = build_tpm_and_cm(1.0, 1.0, rule, 0.05)
        rtpm_c, rcm_c = permute_tpm_and_cm(tpm_c, cm_c, perm)
        net_c = pyphi_network.Network(tpm_c, cm=cm_c, node_labels=NODES)
        rnet_c = pyphi_network.Network(rtpm_c, cm=rcm_c, node_labels=rev_labels)
        for st in ALL_STATES:
            mc_tested += 1
            rst = tuple(st[i] for i in perm)
            mc = new_big_phi.maximal_complex(net_c, st)
            rmc = new_big_phi.maximal_complex(rnet_c, rst)
            if isinstance(mc, new_big_phi.NullPhiStructure):
                mc_null_structs += 1
                try:
                    _ = mc.node_indices
                except AttributeError:
                    mc_attr_errors += 1
            else:
                orig_nodes = frozenset(NODES[i] for i in mc.node_indices)
                if len(orig_nodes) == 1:
                    mc_singletons += 1
                if not isinstance(rmc, new_big_phi.NullPhiStructure):
                    rev_nodes = frozenset(rev_labels[i] for i in rmc.node_indices)
                    if orig_nodes != rev_nodes:
                        mc_relabel_flips += 1
                else:
                    mc_relabel_flips += 1
    defects["maximal_complex_and_null_phi_structure"] = {
        "reproduced": (mc_singletons > 0 or mc_null_structs > 0 or mc_relabel_flips > 0),
        "location": "pyphi/new_big_phi/__init__.py:519-526,578-582",
        "states_tested": mc_tested,
        "singleton_count": mc_singletons,
        "null_phi_structure_count": mc_null_structs,
        "null_node_indices_attr_errors": mc_attr_errors,
        "relabel_flips": mc_relabel_flips,
    }

    # 7. ExplicitTPM.conditionally_independent() & NullPhiStructure standalone
    sbn_ok = True
    sbn_err = None
    ci_result = None
    try:
        ci_result = bool(ExplicitTPM(tpm0).conditionally_independent())
    except Exception as e:
        sbn_ok = False
        sbn_err = repr(e)
    sbs_ok = True
    sbs_err = None
    ci_sbs = None
    try:
        from pyphi.convert import sbn2sbs
        sbs = sbn2sbs(tpm0)
        ci_sbs = bool(ExplicitTPM(sbs).conditionally_independent())
    except Exception as e:
        sbs_ok = False
        sbs_err = repr(e)
    null_obj = new_big_phi.NullPhiStructure()
    null_attr_err = False
    try:
        _ = null_obj.node_indices
    except AttributeError:
        null_attr_err = True
    defects["conditionally_independent_and_null_structure"] = {
        "reproduced": (not sbn_ok) or (not sbs_ok) or null_attr_err,
        "location": "pyphi/tpm.py:341,pyphi/new_big_phi/__init__.py:519-526",
        "sbn_ok": sbn_ok,
        "sbn_error": sbn_err,
        "sbn_conditionally_independent": ci_result,
        "sbs_ok": sbs_ok,
        "sbs_conditionally_independent": ci_sbs,
        "sbs_error": sbs_err,
        "null_phi_structure_node_indices_attr_error": null_attr_err,
    }

    # 8. StateUnreachableError pickle-doubling across ProcessPoolExecutor on eps=0.0
    pickle_doubled = False
    direct_msg = ""
    worker_msg = ""
    live_unreachable_total = sum(c["unreachable_states"] for c in cells_by_key.values())
    try:
        _raise_unreachable_worker((0.0, 0.0, "AND"))
    except exceptions.StateUnreachableError as e:
        direct_msg = str(e)
        roundtrip = pickle.loads(pickle.dumps(e))
        if str(roundtrip) != direct_msg and direct_msg in str(roundtrip):
            pickle_doubled = True
    with ProcessPoolExecutor(max_workers=1) as ex:
        fut = ex.submit(_raise_unreachable_worker, (0.0, 0.0, "AND"))
        try:
            fut.result()
        except exceptions.StateUnreachableError as e:
            worker_msg = str(e)
            if len(worker_msg) > len(direct_msg):
                pickle_doubled = True
    defects["state_unreachable_pickle_doubling"] = {
        "reproduced": pickle_doubled,
        "location": "pyphi/exceptions.py:13-19",
        "live_unreachable_states_in_sweep": live_unreachable_total,
        "direct_msg_len": len(direct_msg),
        "worker_msg_len": len(worker_msg),
        "direct_msg_sample": direct_msg[:120],
        "worker_msg_sample": worker_msg[:160],
    }

    # 9. _cut_matrices(4, symmetric=True) asymmetry
    cuts = list(partition._cut_matrices(4, symmetric=True))
    asym_cuts = sum(1 for m in cuts if not np.array_equal(m, m.T))
    defects["cut_matrices_symmetric_asymmetry"] = {
        "reproduced": asym_cuts > 0,
        "location": "pyphi/partition.py:721-745",
        "total_cuts": len(cuts),
        "asymmetric_cuts": asym_cuts,
    }

    reproduced_count = sum(1 for d in defects.values() if d["reproduced"])
    return {
        "reproduced_count": reproduced_count,
        "total_probes": len(defects),
        "defects": defects,
    }


def score_hypotheses(
    cells_by_key: dict[tuple, dict[str, Any]],
    audit: dict[str, Any],
    sha_before: str,
    sha_after: str,
) -> dict[str, Any]:
    """Score H1-H6 strictly against pre-registered hypotheses.md criteria."""
    # H1: (d=0, p=1) platform dyad {M,P} unique winner on >50% of positive states;
    #     B inclusion <= 25% and S inclusion <= 25%, all three rules.
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        c = cells_by_key[(0.0, 1.0, rule, 0.05)]
        ok = (
            c["pos_states"] > 0
            and c["unique_mp_rate_pos"] > 0.50
            and c["party_inclusion"]["B"] <= 0.25
            and c["party_inclusion"]["S"] <= 0.25
        )
        h1_ok = h1_ok and ok
        h1_details[rule] = {
            "pos_states": c["pos_states"],
            "unique_mp_pos": c["unique_mp_pos"],
            "unique_mp_rate_pos": c["unique_mp_rate_pos"],
            "B_inc": c["party_inclusion"]["B"],
            "S_inc": c["party_inclusion"]["S"],
            "M_inc": c["party_inclusion"]["M"],
            "P_inc": c["party_inclusion"]["P"],
            "mean_phi_4": c["mean_phi_4"],
            "mean_phi_max": c["mean_phi_max"],
            "winner_counts": c["winner_counts"],
            "ok": ok,
        }

    # H2: d=1, every p and rule: B inc >= 50%, S inc >= 50%, {B,S} winning on >= 50%.
    h2_details = {}
    h2_ok = True
    for p in MAIN_P:
        for rule in RULES:
            c = cells_by_key[(1.0, p, rule, 0.05)]
            ok = (
                c["pos_states"] > 0
                and c["party_inclusion"]["B"] >= 0.50
                and c["party_inclusion"]["S"] >= 0.50
                and c["bs_winner_rate_pos"] >= 0.50
            )
            h2_ok = h2_ok and ok
            h2_details[f"p={p},{rule}"] = {
                "pos_states": c["pos_states"],
                "B_inc": c["party_inclusion"]["B"],
                "S_inc": c["party_inclusion"]["S"],
                "M_inc": c["party_inclusion"]["M"],
                "P_inc": c["party_inclusion"]["P"],
                "bs_winner_rate_pos": c["bs_winner_rate_pos"],
                "unique_bs_rate_pos": c["unique_bs_rate_pos"],
                "mean_phi_4": c["mean_phi_4"],
                "winner_counts": c["winner_counts"],
                "ok": ok,
            }

    # H3: for every p and rule, Phi_4(d=0.50) > Phi_4(d=0) and > Phi_4(d=1).
    h3_details = {}
    h3_pass_slices = 0
    for p in MAIN_P:
        for rule in RULES:
            curve = {str(d): cells_by_key[(d, p, rule, 0.05)]["mean_phi_4"] for d in MAIN_D}
            mid = curve["0.5"]
            ok = mid > curve["0.0"] and mid > curve["1.0"]
            peak_d = max(MAIN_D, key=lambda d: curve[str(d)])
            h3_pass_slices += int(ok)
            h3_details[f"p={p},{rule}"] = {"phi4_by_d": curve, "peak_d": peak_d, "ok": ok}
    h3_ok = h3_pass_slices == 9

    # H4: grid grand means XOR > AND > MAJ; at (0,1) XOR Phi_4 > AND and > MAJ.
    grid_phi4 = {
        r: float(
            np.mean([cells_by_key[(d, p, r, 0.05)]["mean_phi_4"] for d in MAIN_D for p in MAIN_P])
        )
        for r in RULES
    }
    grid_phimax = {
        r: float(
            np.mean([cells_by_key[(d, p, r, 0.05)]["mean_phi_max"] for d in MAIN_D for p in MAIN_P])
        )
        for r in RULES
    }
    c01 = {r: cells_by_key[(0.0, 1.0, r, 0.05)] for r in RULES}
    h4_ok = (
        grid_phi4["XOR"] > grid_phi4["AND"] > grid_phi4["MAJ"]
        and c01["XOR"]["mean_phi_4"] > c01["AND"]["mean_phi_4"]
        and c01["XOR"]["mean_phi_4"] > c01["MAJ"]["mean_phi_4"]
    )
    h4_details = {
        "main_grid_mean_phi_4": grid_phi4,
        "main_grid_mean_phi_max": grid_phimax,
        "corner_d0_p1_mean_phi_4": {r: c01[r]["mean_phi_4"] for r in RULES},
    }

    # H5: 12 corner noise curves monotone non-increasing and zero at eps=0.5.
    h5_curves = {}
    mono_count = 0
    for d, p in CORNERS:
        for rule in RULES:
            vals = [cells_by_key[(d, p, rule, eps)]["mean_phi_max"] for eps in NOISE_EPS]
            mono = all(vals[i + 1] <= vals[i] + 1e-9 for i in range(len(vals) - 1))
            zero_end = abs(vals[-1]) <= 1e-12
            ok = mono and zero_end
            mono_count += int(ok)
            h5_curves[f"d={d},p={p},{rule}"] = {
                "values": vals,
                "monotonic": mono,
                "zero_at_0.5": zero_end,
                "unreachable_states_by_eps": [
                    cells_by_key[(d, p, rule, eps)]["unreachable_states"] for eps in NOISE_EPS
                ],
            }
    h5_ok = mono_count == 12

    h6_ok = (audit["reproduced_count"] >= 6) and (sha_before == sha_after)

    return {
        "H1": {"supported": h1_ok, "details": h1_details},
        "H2": {"supported": h2_ok, "details": h2_details},
        "H3": {"supported": h3_ok, "passing_slices": h3_pass_slices, "total_slices": 9, "details": h3_details},
        "H4": {"supported": h4_ok, "details": h4_details},
        "H5": {"supported": h5_ok, "monotonic_curves": mono_count, "total_curves": 12, "curves": h5_curves},
        "H6": {
            "supported": h6_ok,
            "reproduced_count": audit["reproduced_count"],
            "total_probes": audit["total_probes"],
            "sha_unchanged": sha_before == sha_after,
        },
    }


def run_quick(jobs: int) -> None:
    t0 = time.perf_counter()
    n_files, sha_before = pyphi_tree_sha256()
    quick_tasks = [(d, p, rule, 0.05) for d, p in CORNERS for rule in RULES]
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        results = list(ex.map(eval_network_cell, quick_tasks))
    by_key = {(r["d"], r["p"], r["rule"], r["eps"]): r for r in results}
    c1_pass = all(r["c1"]["passed"] for r in results)
    _, sha_after = pyphi_tree_sha256()
    c3_pass = sha_before == sha_after
    dt = time.perf_counter() - t0

    print(f"QUICK bipartite_two_sided_platform_n4 ({len(results)} corner cells, {sum(r['sia_calls'] for r in results)} sia calls, {dt:.2f}s)")
    print(f"C1_QUICK: {'PASS' if c1_pass else 'FAIL'} | C3_PYPHI_SHA256 ({n_files} files): {'PASS' if c3_pass else 'FAIL'}")
    for rule in RULES:
        c00 = by_key[(0.0, 0.0, rule, 0.05)]
        c01 = by_key[(0.0, 1.0, rule, 0.05)]
        c10 = by_key[(1.0, 0.0, rule, 0.05)]
        c11 = by_key[(1.0, 1.0, rule, 0.05)]
        print(
            f"RULE {rule}: "
            f"(d0,p0) Phi4={c00['mean_phi_4']:.6f} | "
            f"(d0,p1) MP_uniq={c01['unique_mp_rate_pos']:.4f} B={c01['party_inclusion']['B']:.4f} S={c01['party_inclusion']['S']:.4f} | "
            f"(d1,p0) BS_win={c10['bs_winner_rate_pos']:.4f} B={c10['party_inclusion']['B']:.4f} | "
            f"(d1,p1) Phi4={c11['mean_phi_4']:.6f} BS_win={c11['bs_winner_rate_pos']:.4f}"
        )
    if not (c1_pass and c3_pass):
        sys.exit(1)
    print("QUICK OK")


def run_full(jobs: int) -> None:
    t0 = time.perf_counter()
    n_files, sha_before = pyphi_tree_sha256()

    task_set: list[tuple[float, float, str, float]] = []
    seen = set()
    for d in MAIN_D:
        for p in MAIN_P:
            for rule in RULES:
                key = (d, p, rule, 0.05)
                if key not in seen:
                    seen.add(key)
                    task_set.append(key)
    for d, p in CORNERS:
        for rule in RULES:
            for eps in NOISE_EPS:
                key = (d, p, rule, eps)
                if key not in seen:
                    seen.add(key)
                    task_set.append(key)

    with ProcessPoolExecutor(max_workers=jobs) as ex:
        results = list(ex.map(eval_network_cell, task_set))

    cells_by_key = {(r["d"], r["p"], r["rule"], r["eps"]): r for r in results}

    c1_passed = all(r["c1"]["passed"] for r in results)
    eps50_zero = all(
        cells_by_key[(d, p, rule, 0.50)]["mean_phi_max"] == 0.0
        for d, p in CORNERS
        for rule in RULES
    )
    c1_passed = c1_passed and eps50_zero

    c2 = run_c2_relabeling(cells_by_key, jobs)

    det_rerun = eval_network_cell((1.0, 1.0, "XOR", 0.05))
    orig_det = cells_by_key[(1.0, 1.0, "XOR", 0.05)]
    det_diff = abs(det_rerun["mean_phi_4"] - orig_det["mean_phi_4"]) + abs(
        det_rerun["mean_phi_max"] - orig_det["mean_phi_max"]
    )

    audit = run_pyphi_audit(cells_by_key, c2)

    _, sha_after = pyphi_tree_sha256()
    c3_passed = (sha_before == sha_after) and (det_diff == 0.0)

    verdicts = score_hypotheses(cells_by_key, audit, sha_before, sha_after)
    elapsed = time.perf_counter() - t0

    compact_cells = []
    for r in results:
        rc = {k_: v_ for k_, v_ in r.items() if k_ != "per_state_raw"}
        compact_cells.append(rc)

    total_sweep_sia = sum(r["sia_calls"] for r in results)
    total_all_sia = total_sweep_sia + c2["paired_calls"] + det_rerun["sia_calls"] + 40

    summary = {
        "study": "bipartite_two_sided_platform_n4",
        "elapsed_sec": elapsed,
        "unique_networks": len(results),
        "sweep_sia_calls": total_sweep_sia,
        "c2_paired_sia_calls": c2["paired_calls"],
        "total_exact_sia_calls": total_all_sia,
        "controls": {
            "C1": {"passed": c1_passed, "eps50_all_zero": eps50_zero},
            "C2": {k_: v_ for k_, v_ in c2.items() if k_ != "examples"},
            "C3": {
                "passed": c3_passed,
                "pyphi_file_count": n_files,
                "sha256_before": sha_before,
                "sha256_after": sha_after,
                "determinism_max_diff": det_diff,
            },
        },
        "verdicts": verdicts,
        "cells": compact_cells,
    }

    out_dir = pathlib.Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    (out_dir / "pyphi_audit.json").write_text(
        json.dumps({"c2_examples": c2["examples"], "audit": audit}, indent=2)
    )

    sup = sum(1 for h in ("H1", "H2", "H3", "H4", "H5", "H6") if verdicts[h]["supported"])
    print(f"FULL RUN COMPLETE in {elapsed:.2f}s | networks={len(results)} | sweep_sia={total_sweep_sia} | total_sia={total_all_sia}")
    print(f"CONTROLS: C1={'PASS' if c1_passed else 'FAIL'} C2_clamped={'PASS' if c2['clamped_passed'] else 'FAIL'} (raw_asym={c2['raw_asym_count']}, clamped_asym={c2['clamped_asym_count']}) C3={'PASS' if c3_passed else 'FAIL'}")
    print(f"VERDICTS ({sup}/6 supported): " + " ".join(f"{h}={'S' if verdicts[h]['supported'] else 'R'}" for h in ("H1", "H2", "H3", "H4", "H5", "H6")))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="Run fast CI subset (<25s)")
    ap.add_argument("--jobs", type=int, default=2, help="Max worker processes (<=2)")
    args = ap.parse_args()
    jobs = max(1, min(args.jobs, 2))
    if args.quick:
        run_quick(jobs)
    else:
        run_full(jobs)


if __name__ == "__main__":
    main()
