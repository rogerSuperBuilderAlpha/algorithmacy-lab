#!/usr/bin/env python3
"""Heterogeneous Channel Noise: Human Fatigue vs. Algorithmic Determinism (n = 4).

Exact IIT 4.0 PyPhi study of a fixed strongly connected four-node feedback graph:
  H1 (0): Human 1  -- q = rule(H2, A, O), channel noise eps_H
  H2 (1): Human 2  -- q = rule(H1, A, O), channel noise eps_H
  A  (2): Algorithm -- q = rule(H1, H2, O), channel noise eps_A
  O  (3): Outcome   -- q = rule(H1, H2, A), channel noise 0.05

Usage:
  python -m org_frontier.studies.asymmetric_noise_channel_triad_n4.study --jobs 2
  python -m org_frontier.studies.asymmetric_noise_channel_triad_n4.study --quick --jobs 2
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

NODES = ("H1", "H2", "A", "O")
N = 4
ALL_STATES = tuple(
    tuple((idx >> i) & 1 for i in range(N)) for idx in range(1 << N)
)  # little-endian (PyPhi state-by-node order)
MULTI_SUBSETS = tuple(
    comb for r in range(2, N + 1) for comb in itertools.combinations(range(N), r)
)
EPS_LEVELS = (0.01, 0.05, 0.15, 0.30, 0.50)
RULES = ("AND", "XOR", "MAJ")
EPS_O = 0.05
CORNER_A_AT_H0 = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
CORNER_H_AT_A0 = (0.01, 0.05, 0.15, 0.30, 0.50)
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


def g3(rule: str, x: int, y: int, z: int) -> int:
    if rule == "AND":
        return x & y & z
    if rule == "XOR":
        return x ^ y ^ z
    if rule == "MAJ":
        return 1 if (x + y + z) >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(eps_h: float, eps_a: float, rule: str) -> tuple[np.ndarray, np.ndarray]:
    """Build 16x4 state-by-node TPM (little-endian) and fixed 4x4 connectivity matrix."""
    tpm = np.zeros((1 << N, N), dtype=float)
    noises = (eps_h, eps_h, eps_a, EPS_O)
    for idx, (h1, h2, a, o) in enumerate(ALL_STATES):
        q = (
            float(g3(rule, h2, a, o)),
            float(g3(rule, h1, a, o)),
            float(g3(rule, h1, h2, o)),
            float(g3(rule, h1, h2, a)),
        )
        for j in range(N):
            tpm[idx, j] = (1.0 - 2.0 * noises[j]) * q[j] + noises[j]
    cm = np.ones((N, N), dtype=int) - np.eye(N, dtype=int)
    return tpm, cm


def check_c1_cell(tpm: np.ndarray, cm: np.ndarray, eps_h: float, eps_a: float) -> dict[str, Any]:
    """Verify TPM bounds, (0.5, 0.5) human/algorithm coin columns, and cm[i,j]==0 zero-dependence."""
    in_bounds = bool(np.all((tpm >= -1e-15) & (tpm <= 1.0 + 1e-15)))
    null_cols_ok = True
    if abs(eps_h - 0.5) < 1e-12 and abs(eps_a - 0.5) < 1e-12:
        null_cols_ok = bool(np.allclose(tpm[:, :3], 0.5, atol=1e-12))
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
        "null_cols_ok": null_cols_ok,
        "max_zero_dep": max_zero_dep,
        "passed": in_bounds and null_cols_ok and (max_zero_dep == 0.0),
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


def eval_network_cell(args: tuple[float, float, str]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 multi-node subsets for one (eps_H, eps_A, rule) cell."""
    eps_h, eps_a, rule = args
    tpm, cm = build_tpm_and_cm(eps_h, eps_a, rule)
    c1 = check_c1_cell(tpm, cm, eps_h, eps_a)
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
    unique_ao_all = 0
    unique_hho_all = 0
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
                unique_ao_all += 1
            if len(winners) == 1 and winners[0] == (0, 1, 3):
                unique_hho_all += 1

    party_rates = {
        name: (party_inc[name] / pos_states if pos_states > 0 else 0.0) for name in NODES
    }
    return {
        "eps_h": eps_h,
        "eps_a": eps_a,
        "rule": rule,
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
        "unique_ao_count": unique_ao_all,
        "unique_ao_rate_pos": (unique_ao_all / pos_states if pos_states > 0 else 0.0),
        "unique_hho_count": unique_hho_all,
        "unique_hho_rate_pos": (unique_hho_all / pos_states if pos_states > 0 else 0.0),
        "party_inclusion": party_rates,
        "winner_counts": dict(sorted(winner_counts.items(), key=lambda kv: (-kv[1], kv[0]))),
        "per_state_raw": per_state_raw,
    }


def _raise_unreachable_worker(args: tuple[str]) -> str:
    """Worker intentionally letting StateUnreachableError cross ProcessPoolExecutor."""
    (rule,) = args
    tpm, cm = build_tpm_and_cm(0.0, 0.0, rule)
    net = pyphi_network.Network(tpm, cm=cm, node_labels=NODES)
    for state in ALL_STATES:
        pyphi_subsystem.Subsystem(net, state, nodes=(0, 1, 2, 3))
    return "all_reachable"


def _c2_one(cells_by_key: dict[tuple, dict[str, Any]], perm: tuple[int, ...], name: str) -> dict[str, Any]:
    rev_labels = tuple(NODES[i] for i in perm)
    paired_calls = 0
    raw_asym_count = 0
    clamped_asym_count = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    unreachable_pairs = 0
    examples: list[dict[str, Any]] = []
    for rule in RULES:
        for eh in EPS_LEVELS:
            for ea in EPS_LEVELS:
                orig_cell = cells_by_key[(eh, ea, rule)]
                tpm, cm = build_tpm_and_cm(eh, ea, rule)
                rtpm, rcm = permute_tpm_and_cm(tpm, cm, perm)
                rnet = pyphi_network.Network(rtpm, cm=rcm, node_labels=rev_labels)
                for state in ALL_STATES:
                    orig_state_key = "".join(str(b) for b in state)
                    if orig_state_key not in orig_cell["per_state_raw"]:
                        unreachable_pairs += 1
                        continue
                    rstate = tuple(state[i] for i in perm)
                    for sub in MULTI_SUBSETS:
                        rsub = tuple(sorted(perm.index(i) for i in sub))
                        try:
                            rsubsys = pyphi_subsystem.Subsystem(rnet, rstate, nodes=rsub)
                        except exceptions.StateUnreachableError:
                            unreachable_pairs += 1
                            continue
                        rres = new_big_phi.sia(rsubsys)
                        paired_calls += 1
                        r_raw = float(rres.phi)
                        o_raw = orig_cell["per_state_raw"][orig_state_key][subset_label(sub)]
                        raw_diff = abs(r_raw - o_raw)
                        clamped_diff = abs(max(0.0, r_raw) - max(0.0, o_raw))
                        if raw_diff > 1e-9:
                            raw_asym_count += 1
                            max_raw_diff = max(max_raw_diff, raw_diff)
                            if len(examples) < 6:
                                examples.append({
                                    "relabeling": name,
                                    "eps_h": eh,
                                    "eps_a": ea,
                                    "rule": rule,
                                    "state": orig_state_key,
                                    "subset": subset_label(sub),
                                    "orig_raw": o_raw,
                                    "relabeled_raw": r_raw,
                                    "raw_diff": raw_diff,
                                    "clamped_diff": clamped_diff,
                                })
                        if clamped_diff > 1e-9:
                            clamped_asym_count += 1
                            max_clamped_diff = max(max_clamped_diff, clamped_diff)
    return {
        "relabeling": name,
        "perm": list(perm),
        "paired_calls": paired_calls,
        "skipped_unreachable": unreachable_pairs,
        "raw_asym_count": raw_asym_count,
        "max_raw_diff": max_raw_diff,
        "clamped_asym_count": clamped_asym_count,
        "max_clamped_diff": max_clamped_diff,
        "clamped_passed": clamped_asym_count == 0,
        "examples": examples,
    }


def run_c2_relabeling(cells_by_key: dict[tuple, dict[str, Any]], jobs: int) -> dict[str, Any]:
    """C2: twin swap H1<->H2 and full reversal across the 25 main-grid cells x 3 rules."""
    twin = _c2_one(cells_by_key, (1, 0, 2, 3), "twin_swap_H1_H2")
    rev = _c2_one(cells_by_key, (3, 2, 1, 0), "full_reversal")
    return {
        "paired_calls": twin["paired_calls"] + rev["paired_calls"],
        "raw_asym_count": twin["raw_asym_count"] + rev["raw_asym_count"],
        "max_raw_diff": max(twin["max_raw_diff"], rev["max_raw_diff"]),
        "clamped_asym_count": twin["clamped_asym_count"] + rev["clamped_asym_count"],
        "max_clamped_diff": max(twin["max_clamped_diff"], rev["max_clamped_diff"]),
        "clamped_passed": twin["clamped_passed"] and rev["clamped_passed"],
        "twin_swap_H1_H2": {k: v for k, v in twin.items() if k != "examples"},
        "full_reversal": {k: v for k, v in rev.items() if k != "examples"},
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
        "paired_calls": c2["paired_calls"],
        "raw_asym_count": c2["raw_asym_count"],
        "max_raw_diff": c2["max_raw_diff"],
        "clamped_asym_count": c2["clamped_asym_count"],
        "max_clamped_diff": c2["max_clamped_diff"],
    }

    # 3. ExplicitTPM.infer_cm() round-trip edge errors across all 75 main-grid networks
    mutated_nets = 0
    false_edges_total = 0
    missing_edges_total = 0
    for eh in EPS_LEVELS:
        for ea in EPS_LEVELS:
            for rule in RULES:
                tpm, cm = build_tpm_and_cm(eh, ea, rule)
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
        "networks_tested": 75,
        "mutated_networks": mutated_nets,
        "false_edges_total": false_edges_total,
        "missing_edges_total": missing_edges_total,
    }

    # 4. Network(tpm, cm=None) slowdown & drift vs explicit cm on (0.01, 0.01, XOR)
    tpm0, cm0 = build_tpm_and_cm(0.01, 0.01, "XOR")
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

    # 6. maximal_complex() singleton / relabeling / NullPhiStructure on (0.30, 0.01, rule)
    perm = (3, 2, 1, 0)
    rev_labels = tuple(NODES[i] for i in perm)
    mc_singletons = 0
    mc_null_structs = 0
    mc_relabel_flips = 0
    mc_attr_errors = 0
    mc_tested = 0
    for rule in RULES:
        tpm_c, cm_c = build_tpm_and_cm(0.30, 0.01, rule)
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
        _raise_unreachable_worker(("AND",))
    except exceptions.StateUnreachableError as e:
        direct_msg = str(e)
        roundtrip = pickle.loads(pickle.dumps(e))
        if str(roundtrip) != direct_msg and direct_msg in str(roundtrip):
            pickle_doubled = True
    with ProcessPoolExecutor(max_workers=1) as ex:
        fut = ex.submit(_raise_unreachable_worker, ("AND",))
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


def all_tasks() -> list[tuple[float, float, str]]:
    tasks: list[tuple[float, float, str]] = []
    for rule in RULES:
        for eh in EPS_LEVELS:
            for ea in EPS_LEVELS:
                tasks.append((eh, ea, rule))
    for rule in RULES:
        for ea in CORNER_A_AT_H0:
            tasks.append((0.0, ea, rule))
        for eh in CORNER_H_AT_A0:
            tasks.append((eh, 0.0, rule))
    return tasks


def score_hypotheses(
    cells_by_key: dict[tuple, dict[str, Any]],
    audit: dict[str, Any],
    sha_before: str,
    sha_after: str,
) -> dict[str, Any]:
    """Score H1-H6 strictly against pre-registered hypotheses.md criteria."""
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        c = cells_by_key[(0.30, 0.01, rule)]
        ok = (
            c["unique_ao_rate_pos"] >= 0.50
            and c["party_inclusion"]["H1"] < 0.50
            and c["party_inclusion"]["H2"] < 0.50
        )
        h1_ok = h1_ok and ok
        h1_details[rule] = {
            "unique_ao_count": c["unique_ao_count"],
            "unique_ao_rate_pos": c["unique_ao_rate_pos"],
            "pos_states": c["pos_states"],
            "H1_inc": c["party_inclusion"]["H1"],
            "H2_inc": c["party_inclusion"]["H2"],
            "A_inc": c["party_inclusion"]["A"],
            "O_inc": c["party_inclusion"]["O"],
            "mean_phi_4": c["mean_phi_4"],
            "mean_phi_max": c["mean_phi_max"],
            "winner_counts": c["winner_counts"],
            "ok": ok,
        }

    h2_details = {}
    h3_details = {}
    h2_ok = True
    h3_ok = True
    grid_phi4 = {}
    for rule in RULES:
        grid = {(eh, ea): cells_by_key[(eh, ea, rule)]["mean_phi_4"] for eh in EPS_LEVELS for ea in EPS_LEVELS}
        best = max(grid.values())
        argmax = [k for k, v in grid.items() if abs(v - best) <= 1e-9]
        ok2 = any(abs(eh - ea) < 1e-12 for eh, ea in argmax)
        ok3 = any(eh == 0.01 and ea == 0.01 for eh, ea in argmax)
        h2_ok = h2_ok and ok2
        h3_ok = h3_ok and ok3
        grid_phi4[rule] = {f"{eh}|{ea}": v for (eh, ea), v in grid.items()}
        diag = {str(e): grid[(e, e)] for e in EPS_LEVELS}
        h2_details[rule] = {"argmax": [list(k) for k in argmax], "max_mean_phi_4": best, "diagonal": diag, "ok": ok2}
        h3_details[rule] = {"argmax": [list(k) for k in argmax], "max_mean_phi_4": best, "at_0.01_0.01": grid[(0.01, 0.01)], "ok": ok3}

    h4_details = {}
    h4_ok = True
    for rule in RULES:
        c = cells_by_key[(0.01, 0.50, rule)]
        ok = c["unique_hho_rate_pos"] >= 0.50 and c["party_inclusion"]["A"] < 0.50
        h4_ok = h4_ok and ok
        h4_details[rule] = {
            "unique_hho_count": c["unique_hho_count"],
            "unique_hho_rate_pos": c["unique_hho_rate_pos"],
            "pos_states": c["pos_states"],
            "A_inc": c["party_inclusion"]["A"],
            "H1_inc": c["party_inclusion"]["H1"],
            "H2_inc": c["party_inclusion"]["H2"],
            "O_inc": c["party_inclusion"]["O"],
            "mean_phi_4": c["mean_phi_4"],
            "mean_phi_max": c["mean_phi_max"],
            "winner_counts": c["winner_counts"],
            "ok": ok,
        }

    grand = {
        r: float(np.mean([cells_by_key[(eh, ea, r)]["mean_phi_4"] for eh in EPS_LEVELS for ea in EPS_LEVELS]))
        for r in RULES
    }
    grand_max = {
        r: float(np.mean([cells_by_key[(eh, ea, r)]["mean_phi_max"] for eh in EPS_LEVELS for ea in EPS_LEVELS]))
        for r in RULES
    }
    h5_ok = grand["XOR"] > grand["AND"] > grand["MAJ"]

    h6_ok = (audit["reproduced_count"] >= 6) and (sha_before == sha_after)

    return {
        "H1": {"supported": h1_ok, "details": h1_details},
        "H2": {"supported": h2_ok, "details": h2_details},
        "H3": {"supported": h3_ok, "details": h3_details},
        "H4": {"supported": h4_ok, "details": h4_details},
        "H5": {"supported": h5_ok, "grand_mean_phi_4": grand, "grand_mean_phi_max": grand_max, "grid_mean_phi_4": grid_phi4},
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
    quick_cells = ((0.01, 0.01), (0.30, 0.01), (0.01, 0.50), (0.50, 0.50))
    quick_tasks = [(eh, ea, rule) for eh, ea in quick_cells for rule in RULES]
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        results = list(ex.map(eval_network_cell, quick_tasks))
    by_key = {(r["eps_h"], r["eps_a"], r["rule"]): r for r in results}
    c1_pass = all(r["c1"]["passed"] for r in results)
    _, sha_after = pyphi_tree_sha256()
    c3_pass = sha_before == sha_after
    dt = time.perf_counter() - t0

    print(f"QUICK asymmetric_noise_channel_triad_n4 ({len(results)} cells, {sum(r['sia_calls'] for r in results)} sia calls, {dt:.2f}s)")
    print(f"C1_QUICK: {'PASS' if c1_pass else 'FAIL'} | C3_PYPHI_SHA256 ({n_files} files): {'PASS' if c3_pass else 'FAIL'}")
    for rule in RULES:
        c = [by_key[(eh, ea, rule)] for eh, ea in quick_cells]
        print(
            f"RULE {rule}: "
            f"(0.01,0.01) Phi4={c[0]['mean_phi_4']:.6f} uniq4={c[0]['unique_4node_rate_pos']:.4f} | "
            f"(0.30,0.01) AO={c[1]['unique_ao_rate_pos']:.4f} H1={c[1]['party_inclusion']['H1']:.4f} | "
            f"(0.01,0.50) HHO={c[2]['unique_hho_rate_pos']:.4f} A={c[2]['party_inclusion']['A']:.4f} | "
            f"(0.50,0.50) Phimax={c[3]['mean_phi_max']:.6f}"
        )
    if not (c1_pass and c3_pass):
        sys.exit(1)
    print("QUICK OK")


def run_full(jobs: int) -> None:
    t0 = time.perf_counter()
    n_files, sha_before = pyphi_tree_sha256()
    task_set = all_tasks()
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        results = list(ex.map(eval_network_cell, task_set))
    cells_by_key = {(r["eps_h"], r["eps_a"], r["rule"]): r for r in results}

    c1_struct = all(r["c1"]["passed"] for r in results)
    null_cells = {
        rule: {
            "mean_phi_max": cells_by_key[(0.50, 0.50, rule)]["mean_phi_max"],
            "mean_phi_4": cells_by_key[(0.50, 0.50, rule)]["mean_phi_4"],
            "pos_states": cells_by_key[(0.50, 0.50, rule)]["pos_states"],
            "winner_counts": cells_by_key[(0.50, 0.50, rule)]["winner_counts"],
        }
        for rule in RULES
    }
    null_zero = all(v["mean_phi_max"] == 0.0 for v in null_cells.values())

    c2 = run_c2_relabeling(cells_by_key, jobs)

    det_rerun = eval_network_cell((0.30, 0.01, "XOR"))
    orig_det = cells_by_key[(0.30, 0.01, "XOR")]
    det_diff = abs(det_rerun["mean_phi_4"] - orig_det["mean_phi_4"]) + abs(
        det_rerun["mean_phi_max"] - orig_det["mean_phi_max"]
    )

    audit = run_pyphi_audit(cells_by_key, c2)

    _, sha_after = pyphi_tree_sha256()
    c3_passed = (sha_before == sha_after) and (det_diff == 0.0)

    verdicts = score_hypotheses(cells_by_key, audit, sha_before, sha_after)
    elapsed = time.perf_counter() - t0

    compact_cells = [{k_: v_ for k_, v_ in r.items() if k_ != "per_state_raw"} for r in results]
    total_sweep_sia = sum(r["sia_calls"] for r in results)
    total_all_sia = total_sweep_sia + c2["paired_calls"] + det_rerun["sia_calls"]

    summary = {
        "study": "asymmetric_noise_channel_triad_n4",
        "elapsed_sec": elapsed,
        "unique_networks": len(results),
        "sweep_sia_calls": total_sweep_sia,
        "c2_paired_sia_calls": c2["paired_calls"],
        "determinism_rerun_sia_calls": det_rerun["sia_calls"],
        "total_exact_sia_calls": total_all_sia,
        "controls": {
            "C1": {
                "passed": c1_struct,
                "tpm_cm_structural_passed": c1_struct,
                "null_0.50_0.50_all_phi_zero": null_zero,
                "null_0.50_0.50": null_cells,
            },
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
    print(f"FULL RUN COMPLETE in {elapsed:.2f}s | networks={len(results)} | sweep_sia={total_sweep_sia} | c2_sia={c2['paired_calls']} | total_sia={total_all_sia}")
    print(f"CONTROLS: C1={'PASS' if c1_struct else 'FAIL'} (null_0.50_0.50_all_zero={null_zero}) C2_clamped={'PASS' if c2['clamped_passed'] else 'FAIL'} (raw_asym={c2['raw_asym_count']}/{c2['paired_calls']}, clamped_asym={c2['clamped_asym_count']}) C3={'PASS' if c3_passed else 'FAIL'}")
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
