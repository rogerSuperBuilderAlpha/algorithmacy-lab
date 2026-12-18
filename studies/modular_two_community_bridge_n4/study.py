#!/usr/bin/env python3
"""Exact IIT 4.0 study: Two-Community Modular Bridge / Weak-Tie Brokerage (n = 4).

Models two tightly coupled intra-community dyads {H1, O1} and {H2/A, O2} connected by
a tunable cross-community bridge strength b in [0, 1] across three regimes
(sym_human_bridge, asym_broker_hub, asym_broker_oneway), four logic rules
(MAJ, OR, AND, XOR), and three channel noise levels (0.0, 0.05, 0.15).
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import os
import pickle
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")

import numpy as np
import pyphi
import pyphi.compute
import pyphi.exceptions
import pyphi.jsonify
import pyphi.new_big_phi
import pyphi.partition
import pyphi.relations

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H1", "O1", "H2", "O2")
ALL_STATES = [tuple((idx >> i) & 1 for i in range(4)) for idx in range(16)]
ALL_SUBSETS = [
    comb
    for k in (2, 3, 4)
    for comb in itertools.combinations(range(4), k)
]

REGIMES = ("sym_human_bridge", "asym_broker_hub", "asym_broker_oneway")
RULES = ("MAJ", "OR", "AND", "XOR")
PRIMARY_B_VALUES = (0.0, 0.1, 0.25, 0.4, 0.5, 0.6, 0.75, 0.9, 1.0)
NOISE_B_VALUES = (0.0, 0.25, 0.5, 0.75, 1.0)
REP_STATES = ((0, 0, 0, 0), (1, 0, 1, 0), (1, 1, 0, 0), (1, 1, 1, 1))


def p_local(rule: str, u: int, v: int) -> float:
    if rule == "AND":
        return float(u & v)
    if rule == "OR":
        return float(u | v)
    if rule == "XOR":
        return float(u ^ v)
    if rule == "MAJ":
        return 0.5 * (u + v)
    raise ValueError(f"Unknown rule: {rule}")


def p_bridged(rule: str, u: int, v: int, w: int) -> float:
    if rule == "AND":
        return float(u & v & w)
    if rule == "OR":
        return float(u | v | w)
    if rule == "XOR":
        return float(u ^ v ^ w)
    if rule == "MAJ":
        return 1.0 if (u + v + w >= 2) else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm(regime: str, rule: str, b: float, eps: float) -> np.ndarray:
    """Build exact 16x4 state-by-node TPM in PyPhi LOLI order."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (h1, o1, h2, o2) in enumerate(ALL_STATES):
        loc1 = p_local(rule, h1, o1)
        loc2 = p_local(rule, h2, o2)
        br1 = p_bridged(rule, h1, o1, h2)
        br2 = p_bridged(rule, h2, o2, h1)

        if regime == "sym_human_bridge":
            p0 = (1.0 - b) * loc1 + b * br1
            p1 = float(h1)
            p2 = (1.0 - b) * loc2 + b * br2
            p3 = float(h2)
        elif regime == "asym_broker_hub":
            half_b = 0.5 * b
            p0 = (1.0 - half_b) * loc1 + half_b * br1
            p1 = (1.0 - half_b) * float(h1) + half_b * br1
            p2 = (1.0 - b) * loc2 + b * br2
            p3 = float(h2)
        elif regime == "asym_broker_oneway":
            p0 = loc1
            p1 = float(h1)
            p2 = (1.0 - b) * loc2 + b * br2
            p3 = float(h2)
        else:
            raise ValueError(f"Unknown regime: {regime}")

        raw = (p0, p1, p2, p3)
        tpm[idx] = [(1.0 - eps) * p + eps * (1.0 - p) for p in raw]
    return tpm


def permute_tpm_swap_communities(tpm: np.ndarray) -> np.ndarray:
    """Apply exact community-swap permutation (0,1,2,3) -> (2,3,0,1)."""
    out = np.zeros_like(tpm)
    for idx, (h1, o1, h2, o2) in enumerate(ALL_STATES):
        # New state has (h2, o2, h1, o1)
        new_idx = h2 + 2 * o2 + 4 * h1 + 8 * o1
        out[new_idx] = [tpm[idx, 2], tpm[idx, 3], tpm[idx, 0], tpm[idx, 1]]
    return out


def classify_mip(partition: Any) -> str:
    if partition is None or getattr(partition, "is_null", False):
        return "null"
    parts = getattr(partition, "parts", None)
    if parts is None:
        return "other"
    norm = sorted(tuple(sorted(int(x) for x in p)) for p in parts)
    if norm == [(0, 1), (2, 3)]:
        return "inter_community"
    if len(norm) == 2 and min(len(p) for p in norm) == 1:
        return "single_node"
    if norm in ([(0, 2), (1, 3)], [(0, 3), (1, 2)]):
        return "cross_paired"
    if len(norm) >= 3:
        return "multi_part"
    return "other"


def evaluate_network(task: tuple[str, str, float, float]) -> dict[str, Any]:
    regime, rule, b, eps = task
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    tpm = build_tpm(regime, rule, b, eps)
    labels = ("H1", "O1", "H2", "O2") if regime == "sym_human_bridge" else ("H1", "O1", "A", "O2")
    net = pyphi.Network(tpm, node_labels=labels)

    sia_calls = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    unreachable_count = 0
    pickle_doubled_count = 0

    phi4_vals: list[float] = []
    win_phi_vals: list[float] = []
    unique_n4_wins = 0
    tied_n4_wins = 0
    n2_silo_wins = 0
    n3_wins = 0
    zero_complex_states = 0

    node_incl_pos = np.zeros(4, dtype=np.float64)
    node_incl_all = np.zeros(4, dtype=np.float64)
    pos_states = 0

    mip_counts = {
        "inter_community": 0,
        "single_node": 0,
        "cross_paired": 0,
        "multi_part": 0,
        "null": 0,
        "other": 0,
    }
    pos_phi4_states = 0
    silo_c1_phi_vals: list[float] = []
    silo_c2_phi_vals: list[float] = []

    for state in ALL_STATES:
        subset_phis: dict[tuple[int, ...], float] = {}
        full_partition = None
        for subset in ALL_SUBSETS:
            try:
                sub = pyphi.Subsystem(net, state, subset)
                s = pyphi.new_big_phi.sia(sub)
                sia_calls += 1
                raw = float(s.phi)
                if raw < -1e-12:
                    neg_raw_count += 1
                    if raw < min_raw_phi:
                        min_raw_phi = raw
                clamped = max(0.0, raw)
                subset_phis[subset] = clamped
                if subset == (0, 1, 2, 3):
                    full_partition = s.partition
            except pyphi.exceptions.StateUnreachableError as exc:
                unreachable_count += 1
                if pickle_doubled_count < 1:
                    rt = pickle.loads(pickle.dumps(exc))
                    if str(rt) != str(exc) and str(exc) in str(rt):
                        pickle_doubled_count += 1
                subset_phis[subset] = 0.0

        phi4 = subset_phis[(0, 1, 2, 3)]
        phi4_vals.append(phi4)
        silo_c1_phi_vals.append(subset_phis[(0, 1)])
        silo_c2_phi_vals.append(subset_phis[(2, 3)])

        if phi4 > 1e-12:
            pos_phi4_states += 1
            mip_counts[classify_mip(full_partition)] += 1

        max_phi = max(subset_phis.values())
        win_phi_vals.append(max_phi)

        if max_phi <= 1e-12:
            zero_complex_states += 1
            continue

        pos_states += 1
        winners = [sub for sub, val in subset_phis.items() if abs(val - max_phi) <= 1e-9]
        for w in winners:
            weight = 1.0 / len(winners)
            for node in w:
                node_incl_pos[node] += weight
                node_incl_all[node] += weight

        if winners == [(0, 1, 2, 3)]:
            unique_n4_wins += 1
        if (0, 1, 2, 3) in winners:
            tied_n4_wins += 1
        if all(w in ((0, 1), (2, 3)) for w in winners):
            n2_silo_wins += 1
        if any(len(w) == 3 for w in winners) and (0, 1, 2, 3) not in winners:
            n3_wins += 1

    incl_pos = (node_incl_pos / pos_states).tolist() if pos_states > 0 else [0.0, 0.0, 0.0, 0.0]
    incl_all = (node_incl_all / 16.0).tolist()

    return {
        "regime": regime,
        "rule": rule,
        "b": b,
        "eps": eps,
        "sia_calls": sia_calls,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "unreachable_count": unreachable_count,
        "pickle_doubled_verified": pickle_doubled_count > 0,
        "mean_phi4": float(np.mean(phi4_vals)),
        "max_phi4": float(np.max(phi4_vals)),
        "pos_phi4_frac": pos_phi4_states / 16.0,
        "mean_win_phi": float(np.mean(win_phi_vals)),
        "mean_silo_c1_phi": float(np.mean(silo_c1_phi_vals)),
        "mean_silo_c2_phi": float(np.mean(silo_c2_phi_vals)),
        "unique_n4_win_frac": unique_n4_wins / 16.0,
        "tied_n4_win_frac": tied_n4_wins / 16.0,
        "n2_silo_win_frac": n2_silo_wins / 16.0,
        "n3_win_frac": n3_wins / 16.0,
        "zero_complex_frac": zero_complex_states / 16.0,
        "pos_states": pos_states,
        "node_incl_pos": incl_pos,
        "node_incl_all": incl_all,
        "mip_counts": mip_counts,
        "inter_mip_frac": (mip_counts["inter_community"] / pos_phi4_states) if pos_phi4_states > 0 else 0.0,
    }


def _face_congruent(p1: tuple[int, ...], s1: tuple[int, ...], p2: tuple[int, ...], s2: tuple[int, ...]) -> tuple[bool, set[int]]:
    idx1 = {node: bit for node, bit in zip(p1, s1)}
    idx2 = {node: bit for node, bit in zip(p2, s2)}
    overlap = set(idx1.keys()) & set(idx2.keys())
    if not overlap:
        return False, set()
    for node in overlap:
        if idx1[node] != idx2[node]:
            return False, set()
    return True, overlap


def evaluate_distinctions(task: tuple[str, str, float, float]) -> dict[str, Any]:
    regime, rule, b, eps = task
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    tpm = build_tpm(regime, rule, b, eps)
    net = pyphi.Network(tpm, node_labels=NODE_LABELS)

    d_counts = []
    d_phi_sums = []
    cross_d_counts = []
    r2_counts = []
    cross_r2_counts = []

    for state in REP_STATES:
        sub = pyphi.Subsystem(net, state)
        s = pyphi.new_big_phi.sia(sub)
        ces = pyphi.compute.ces(sub)
        if s.system_state is not None:
            ces = ces.resolve_congruence(s.system_state)
        dists = list(ces)
        d_counts.append(len(dists))
        d_phi_sums.append(sum(float(d.phi) for d in dists))

        faces = []
        cross_d = 0
        for d in dists:
            mech = set(d.mechanism)
            cp = tuple(d.cause.purview)
            ep = tuple(d.effect.purview)
            cs = tuple(int(x) for x in d.cause.specified_state.state)
            es = tuple(int(x) for x in d.effect.specified_state.state)
            all_nodes = mech | set(cp) | set(ep)
            if (all_nodes & {0, 1}) and (all_nodes & {2, 3}):
                cross_d += 1
            faces.append((cp, cs))
            faces.append((ep, es))
        cross_d_counts.append(cross_d)

        r2 = 0
        cross_r2 = 0
        for i in range(len(faces)):
            p1, s1 = faces[i]
            for j in range(i + 1, len(faces)):
                p2, s2 = faces[j]
                ok, ov = _face_congruent(p1, s1, p2, s2)
                if ok:
                    r2 += 1
                    union_nodes = set(p1) | set(p2)
                    if (union_nodes & {0, 1}) and (union_nodes & {2, 3}):
                        cross_r2 += 1
        r2_counts.append(r2)
        cross_r2_counts.append(cross_r2)

    return {
        "regime": regime,
        "rule": rule,
        "b": b,
        "eps": eps,
        "mean_distinctions": float(np.mean(d_counts)),
        "mean_distinction_phi_sum": float(np.mean(d_phi_sums)),
        "mean_cross_comm_distinctions": float(np.mean(cross_d_counts)),
        "mean_r2_relations": float(np.mean(r2_counts)),
        "mean_cross_comm_r2_relations": float(np.mean(cross_r2_counts)),
    }


def hash_pyphi_tree() -> dict[str, str]:
    pyphi_dir = Path(pyphi.__file__).resolve().parent
    hashes: dict[str, str] = {}
    for p in sorted(pyphi_dir.rglob("*.py")):
        rel = str(p.relative_to(pyphi_dir))
        hashes[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return hashes


def run_c2_relabeling(quick: bool = False) -> dict[str, Any]:
    b_list = (0.0, 0.5, 1.0) if quick else NOISE_B_VALUES
    eps_list = (0.05,) if quick else (0.0, 0.05, 0.15)
    total_pairs = 0
    clamped_asym = 0
    max_clamped_diff = 0.0
    raw_asym = 0
    max_raw_diff = 0.0

    for rule in RULES:
        for b in b_list:
            for eps in eps_list:
                tpm = build_tpm("sym_human_bridge", rule, b, eps)
                tpm_perm = permute_tpm_swap_communities(tpm)
                net1 = pyphi.Network(tpm, node_labels=NODE_LABELS)
                net2 = pyphi.Network(tpm_perm, node_labels=NODE_LABELS)
                for state in ALL_STATES:
                    pstate = (state[2], state[3], state[0], state[1])
                    try:
                        s1 = pyphi.new_big_phi.sia(pyphi.Subsystem(net1, state))
                        s2 = pyphi.new_big_phi.sia(pyphi.Subsystem(net2, pstate))
                    except pyphi.exceptions.StateUnreachableError:
                        continue
                    total_pairs += 1
                    r1, r2 = float(s1.phi), float(s2.phi)
                    c1, c2 = max(0.0, r1), max(0.0, r2)
                    rdiff = abs(r1 - r2)
                    cdiff = abs(c1 - c2)
                    if rdiff > 1e-9:
                        raw_asym += 1
                        if rdiff > max_raw_diff:
                            max_raw_diff = rdiff
                    if cdiff > 1e-9:
                        clamped_asym += 1
                        if cdiff > max_clamped_diff:
                            max_clamped_diff = cdiff

    return {
        "total_pairs": total_pairs,
        "clamped_asym": clamped_asym,
        "max_clamped_diff": max_clamped_diff,
        "raw_asym": raw_asym,
        "max_raw_diff": max_raw_diff,
        "pass": clamped_asym == 0,
    }


def run_pyphi_audit(rows: list[dict[str, Any]], c2: dict[str, Any]) -> dict[str, Any]:
    """Run read-only PyPhi 4.0 upstream defect audit (D1-D8)."""
    audit: dict[str, Any] = {}

    # D1: Negative raw sia.phi
    total_neg = sum(r["neg_raw_count"] for r in rows)
    min_raw = min((r["min_raw_phi"] for r in rows), default=0.0)
    audit["D1_negative_raw_phi"] = {
        "reproduced": total_neg > 0,
        "count": total_neg,
        "min_raw_phi": min_raw,
        "location": "pyphi/new_big_phi/__init__.py (sia)",
    }

    # D2: Raw relabeling asymmetry
    audit["D2_raw_relabeling_asymmetry"] = {
        "reproduced": c2["raw_asym"] > 0,
        "count": c2["raw_asym"],
        "total_pairs": c2["total_pairs"],
        "max_raw_diff": c2["max_raw_diff"],
        "clamped_asym": c2["clamped_asym"],
        "location": "pyphi/new_big_phi/__init__.py (short-circuit partition scan order)",
    }

    # D3: StateUnreachableError + pickle doubling
    total_unreach = sum(r["unreachable_count"] for r in rows)
    exc = pyphi.exceptions.StateUnreachableError((1, 0, 0, 0))
    rt = pickle.loads(pickle.dumps(exc))
    audit["D3_state_unreachable_pickle_doubling"] = {
        "reproduced": (str(rt) != str(exc) and str(exc) in str(rt)),
        "live_unreachable_count": total_unreach,
        "orig_str": str(exc),
        "unpickled_str": str(rt),
        "location": "pyphi/exceptions.py:13-19",
    }

    # D4: _cut_matrices(4, symmetric=True)
    mats = list(pyphi.partition._cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    audit["D4_symmetric_cut_matrices_asymmetric"] = {
        "reproduced": asym_mats > 0,
        "asymmetric_count": asym_mats,
        "total_count": len(mats),
        "location": "pyphi/partition.py:721-745",
    }

    # D5: VALIDATE_SUBSYSTEM_STATES=False bypassed by _backward_tpm
    tpm0 = build_tpm("sym_human_bridge", "AND", 0.0, 0.0)
    net0 = pyphi.Network(tpm0, node_labels=NODE_LABELS)
    d5_raised = False
    d5_err = ""
    orig_val = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        sub0 = pyphi.Subsystem(net0, (1, 0, 0, 0), (0, 1))
        _ = sub0.tpm  # trigger backward tpm if needed
        _ = pyphi.new_big_phi.sia(sub0)
    except pyphi.exceptions.StateUnreachableError as e:
        d5_raised = True
        d5_err = str(e)
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = orig_val
    audit["D5_validate_subsystem_states_bypass"] = {
        "reproduced": d5_raised,
        "error": d5_err,
        "location": "pyphi/subsystem.py:110-113 & pyphi/tpm.py (backward_tpm)",
    }

    # D6: NullSystemIrreducibilityAnalysis.to_json() & jsonify tie-dropping warning
    null_sia = pyphi.new_big_phi.NullSystemIrreducibilityAnalysis()
    d6_null_keyerror = False
    try:
        null_sia.to_json()
    except KeyError as e:
        d6_null_keyerror = (str(e) == "'_ties'")
    tpm_sym = build_tpm("sym_human_bridge", "XOR", 1.0, 0.05)
    net_sym = pyphi.Network(tpm_sym, node_labels=NODE_LABELS)
    sia_sym = pyphi.new_big_phi.sia(pyphi.Subsystem(net_sym, (0, 0, 0, 0)))
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        _ = pyphi.jsonify.dumps(sia_sym)
    tie_warnings = sum(1 for w in caught if "tie" in str(w.message).lower())
    audit["D6_null_sia_to_json_and_jsonify_ties"] = {
        "reproduced": d6_null_keyerror or tie_warnings > 0,
        "null_sia_keyerror_ties": d6_null_keyerror,
        "jsonify_tie_warnings": tie_warnings,
        "location": "pyphi/new_big_phi/__init__.py:159-168 & pyphi/jsonify.py",
    }

    # D7: Dead-code GENERAL partition check
    nbp_path = Path(pyphi.new_big_phi.__file__)
    nbp_lines = nbp_path.read_text().splitlines()
    d7_hits = [i + 1 for i, ln in enumerate(nbp_lines) if 'partitions == "GENERAL"' in ln or "partitions == 'GENERAL'" in ln]
    audit["D7_dead_code_general_partitions"] = {
        "reproduced": len(d7_hits) > 0,
        "lines": d7_hits,
        "location": "pyphi/new_big_phi/__init__.py:352",
    }

    # D8: pyphi.relations hard dependency on graphillion (unused stub disclosed)
    d8_err = ""
    d8_hit = False
    try:
        ces = pyphi.compute.ces(pyphi.Subsystem(net_sym, (1, 0, 1, 0)))
        pyphi.relations.relations(ces)
    except RuntimeError as e:
        d8_hit = "graphillion" in str(e).lower()
        d8_err = str(e)
    audit["D8_relations_graphillion_stub"] = {
        "reproduced": d8_hit,
        "error": d8_err,
        "stub_path": "/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py",
        "location": "pyphi/relations.py",
    }

    return audit


def evaluate_hypotheses(rows: list[dict[str, Any]]) -> dict[str, Any]:
    by_key = {(r["regime"], r["rule"], r["b"], r["eps"]): r for r in rows}

    # H1
    b0_rows = [r for r in rows if r["b"] == 0.0]
    h1_b0_zero = all(r["max_phi4"] < 1e-12 for r in b0_rows)
    h1_b0_silos = all(r["n2_silo_win_frac"] == 1.0 or (r["n2_silo_win_frac"] + r["zero_complex_frac"] == 1.0) for r in b0_rows)
    # Check strictly n2 silo wins at b=0 for eps=0.05
    h1_b0_silos_05 = all(by_key[("sym_human_bridge", rl, 0.0, 0.05)]["n2_silo_win_frac"] == 1.0 for rl in RULES)
    h1_b1_pos = all(by_key[("sym_human_bridge", rl, 1.0, 0.05)]["mean_phi4"] > 1e-12 for rl in RULES)
    h1_mono_rules = sum(
        1 for rl in RULES
        if by_key[("sym_human_bridge", rl, 1.0, 0.05)]["mean_phi4"] > by_key[("sym_human_bridge", rl, 0.25, 0.05)]["mean_phi4"]
    )
    h1_supported = h1_b0_zero and h1_b0_silos_05 and h1_b1_pos and (h1_mono_rules >= 3)

    # H2
    n4_b1_ge50 = sum(
        1 for rl in RULES
        if by_key[("sym_human_bridge", rl, 1.0, 0.05)]["unique_n4_win_frac"] >= 0.5
    )
    xor_b_star = None
    for b in PRIMARY_B_VALUES:
        if by_key[("sym_human_bridge", "XOR", b, 0.05)]["unique_n4_win_frac"] >= 0.5:
            xor_b_star = b
            break
    h2_supported = (n4_b1_ge50 >= 2) and (xor_b_star is not None and xor_b_star <= 0.6)

    # H3
    sym_pos_b = [b for b in PRIMARY_B_VALUES if b > 0.0]
    rule_means = {
        rl: float(np.mean([by_key[("sym_human_bridge", rl, b, 0.05)]["mean_phi4"] for b in sym_pos_b]))
        for rl in RULES
    }
    h3_order = rule_means["XOR"] > rule_means["MAJ"] > max(rule_means["AND"], rule_means["OR"])
    h3_ratio_and = rule_means["XOR"] / rule_means["AND"] if rule_means["AND"] > 0 else float("inf")
    h3_ratio_or = rule_means["XOR"] / rule_means["OR"] if rule_means["OR"] > 0 else float("inf")
    h3_supported = h3_order and (h3_ratio_and >= 2.0) and (h3_ratio_or >= 2.0)

    # H4
    oneway_rows = [r for r in rows if r["regime"] == "asym_broker_oneway"]
    h4_max_phi4 = max((r["max_phi4"] for r in oneway_rows), default=0.0)
    h4_max_n4_win = max((r["tied_n4_win_frac"] for r in oneway_rows), default=0.0)
    h4_supported = (h4_max_phi4 < 1e-12) and (h4_max_n4_win == 0.0)

    # H5
    hub_pos = [by_key[("asym_broker_hub", rl, b, 0.05)] for rl in RULES for b in sym_pos_b]
    p_h1_hub = float(np.mean([r["node_incl_pos"][0] for r in hub_pos]))
    p_a_hub = float(np.mean([r["node_incl_pos"][2] for r in hub_pos]))
    hub_skew_pp = (p_a_hub - p_h1_hub) * 100.0
    hub_lower_rules = sum(
        1 for rl in RULES
        if float(np.mean([by_key[("asym_broker_hub", rl, b, 0.05)]["mean_phi4"] for b in sym_pos_b]))
        < rule_means[rl]
    )
    h5_supported = (hub_skew_pp >= 10.0) and (hub_lower_rules >= 3)

    # H6
    weak_b = [b for b in PRIMARY_B_VALUES if 0.0 < b <= 0.4]
    weak_inter_num = sum(by_key[("sym_human_bridge", rl, b, 0.05)]["mip_counts"]["inter_community"] for rl in RULES for b in weak_b)
    weak_pos_den = sum(int(round(by_key[("sym_human_bridge", rl, b, 0.05)]["pos_phi4_frac"] * 16)) for rl in RULES for b in weak_b)
    weak_inter_frac = (weak_inter_num / weak_pos_den) if weak_pos_den > 0 else 0.0
    b1_shift_rules = sum(
        1 for rl in RULES
        if by_key[("sym_human_bridge", rl, 1.0, 0.05)]["pos_phi4_frac"] > 0
        and by_key[("sym_human_bridge", rl, 1.0, 0.05)]["inter_mip_frac"] < 1.0
    )
    noise_pos_b = [b for b in NOISE_B_VALUES if b > 0.0]
    mean_05 = float(np.mean([by_key[("sym_human_bridge", rl, b, 0.05)]["mean_phi4"] for rl in RULES for b in noise_pos_b]))
    mean_15 = float(np.mean([by_key[("sym_human_bridge", rl, b, 0.15)]["mean_phi4"] for rl in RULES for b in noise_pos_b]))
    noise_drop_pct = ((mean_05 - mean_15) / mean_05 * 100.0) if mean_05 > 0 else 0.0
    h6_supported = (weak_inter_frac > 0.5) and (b1_shift_rules >= 1) and (noise_drop_pct >= 30.0)

    return {
        "H1": {
            "supported": h1_supported,
            "b0_all_zero": h1_b0_zero,
            "b0_all_n2_silos_eps05": h1_b0_silos_05,
            "b1_all_pos": h1_b1_pos,
            "rules_b1_gt_b025": h1_mono_rules,
        },
        "H2": {
            "supported": h2_supported,
            "rules_n4_win_ge50_at_b1": n4_b1_ge50,
            "xor_b_star": xor_b_star,
        },
        "H3": {
            "supported": h3_supported,
            "rule_means_sym_eps05": rule_means,
            "xor_over_and": h3_ratio_and,
            "xor_over_or": h3_ratio_or,
        },
        "H4": {
            "supported": h4_supported,
            "oneway_max_phi4": h4_max_phi4,
            "oneway_max_n4_win": h4_max_n4_win,
        },
        "H5": {
            "supported": h5_supported,
            "hub_p_h1": p_h1_hub,
            "hub_p_a": p_a_hub,
            "hub_skew_pp": hub_skew_pp,
            "hub_lower_phi4_rules": hub_lower_rules,
        },
        "H6": {
            "supported": h6_supported,
            "weak_bridge_inter_mip_frac": weak_inter_frac,
            "b1_shift_rules": b1_shift_rules,
            "mean_phi4_eps05": mean_05,
            "mean_phi4_eps15": mean_15,
            "noise_drop_pct": noise_drop_pct,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Two-Community Modular Bridge IIT-4.0 Study (n=4)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel workers (max 2)")
    parser.add_argument("--quick", action="store_true", help="Fast deterministic CI reproduction check (<45s)")
    parser.add_argument("--output-dir", type=str, default=str(Path(__file__).resolve().parent))
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))
    t0 = time.time()

    hashes_before = hash_pyphi_tree()

    if args.quick:
        quick_tasks = [
            ("sym_human_bridge", "XOR", 0.0, 0.05),
            ("sym_human_bridge", "XOR", 0.5, 0.05),
            ("sym_human_bridge", "XOR", 1.0, 0.05),
            ("sym_human_bridge", "MAJ", 1.0, 0.05),
            ("sym_human_bridge", "AND", 1.0, 0.05),
            ("sym_human_bridge", "OR", 1.0, 0.05),
            ("asym_broker_hub", "XOR", 1.0, 0.05),
            ("asym_broker_oneway", "XOR", 1.0, 0.05),
        ]
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            qrows = list(ex.map(evaluate_network, quick_tasks))
        c2 = run_c2_relabeling(quick=True)
        hashes_after = hash_pyphi_tree()
        c3_modified = sum(1 for k, v in hashes_before.items() if hashes_after.get(k) != v)
        for r in qrows:
            print(
                f"QUICK {r['regime']} {r['rule']} b={r['b']:.2f} eps={r['eps']:.2f} "
                f"phi4={r['mean_phi4']:.6f} win_phi={r['mean_win_phi']:.6f} "
                f"n4_win={r['unique_n4_win_frac']:.4f} inter_mip={r['inter_mip_frac']:.4f} "
                f"pH1={r['node_incl_pos'][0]:.4f} pA={r['node_incl_pos'][2]:.4f}"
            )
        print(
            f"C2_QUICK pairs={c2['total_pairs']} clamped_asym={c2['clamped_asym']} "
            f"raw_asym={c2['raw_asym']} max_raw_diff={c2['max_raw_diff']:.6f} PASS={c2['pass']}"
        )
        print(f"C3_QUICK pyphi_files={len(hashes_before)} modified={c3_modified} PASS={c3_modified == 0}")
        print(f"QUICK_ELAPSED={time.time() - t0:.2f}s")
        return

    # Full study grid
    tasks_set: list[tuple[str, str, float, float]] = []
    seen = set()
    # Primary sweep (eps=0.05)
    for regime in REGIMES:
        for rule in RULES:
            for b in PRIMARY_B_VALUES:
                key = (regime, rule, b, 0.05)
                if key not in seen:
                    seen.add(key)
                    tasks_set.append(key)
    # Noise sweep (eps=0.0, 0.15)
    for eps in (0.0, 0.15):
        for regime in REGIMES:
            for rule in RULES:
                for b in NOISE_B_VALUES:
                    key = (regime, rule, b, eps)
                    if key not in seen:
                        seen.add(key)
                        tasks_set.append(key)

    # Deduplicate identical b=0.0 TPMs across regimes to save compute cleanly
    unique_tasks = []
    dup_map: dict[tuple[str, str, float, float], tuple[str, str, float, float]] = {}
    for regime, rule, b, eps in tasks_set:
        if b == 0.0 and regime != "sym_human_bridge":
            dup_map[(regime, rule, b, eps)] = ("sym_human_bridge", rule, 0.0, eps)
        else:
            unique_tasks.append((regime, rule, b, eps))

    with ProcessPoolExecutor(max_workers=jobs) as ex:
        unique_results = list(ex.map(evaluate_network, unique_tasks))

    res_by_key = {(r["regime"], r["rule"], r["b"], r["eps"]): r for r in unique_results}
    all_rows: list[dict[str, Any]] = []
    for key in tasks_set:
        if key in res_by_key:
            all_rows.append(res_by_key[key])
        else:
            src = dict(res_by_key[dup_map[key]])
            src["regime"] = key[0]
            all_rows.append(src)

    # Distinctions & pairwise congruent relations
    dist_tasks = [
        (regime, rule, b, 0.05)
        for regime in ("sym_human_bridge", "asym_broker_hub")
        for rule in RULES
        for b in NOISE_B_VALUES
    ]
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        dist_rows = list(ex.map(evaluate_distinctions, dist_tasks))

    # Controls
    b0_max = max(r["max_phi4"] for r in all_rows if r["b"] == 0.0)
    c1 = {"max_b0_phi4": b0_max, "pass": b0_max < 1e-12}
    c2 = run_c2_relabeling(quick=False)
    hashes_after = hash_pyphi_tree()
    c3_modified = sum(1 for k, v in hashes_before.items() if hashes_after.get(k) != v)
    c3 = {"pyphi_files": len(hashes_before), "modified": c3_modified, "pass": c3_modified == 0}

    # Audit & Hypotheses
    audit = run_pyphi_audit(unique_results, c2)
    hypotheses = evaluate_hypotheses(all_rows)

    elapsed = time.time() - t0
    total_sia_calls = sum(r["sia_calls"] for r in unique_results) + 2 * c2["total_pairs"]

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    summary_payload = {
        "study": "modular_two_community_bridge_n4",
        "elapsed_sec": elapsed,
        "unique_networks": len(unique_results),
        "total_configs": len(all_rows),
        "total_sia_calls": total_sia_calls,
        "controls": {"C1": c1, "C2": c2, "C3": c3},
        "hypotheses": hypotheses,
        "pyphi_audit": audit,
        "rows": all_rows,
        "distinctions": dist_rows,
    }
    (out_dir / "results.json").write_text(json.dumps(summary_payload, indent=2))
    (out_dir / "audit_report.json").write_text(json.dumps(audit, indent=2))

    csv_fields = [
        "regime", "rule", "b", "eps", "mean_phi4", "max_phi4", "pos_phi4_frac",
        "mean_win_phi", "mean_silo_c1_phi", "mean_silo_c2_phi",
        "unique_n4_win_frac", "tied_n4_win_frac", "n2_silo_win_frac", "n3_win_frac",
        "inter_mip_frac", "p_H1", "p_O1", "p_H2_or_A", "p_O2",
        "neg_raw_count", "min_raw_phi", "unreachable_count",
    ]
    with (out_dir / "summary.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in all_rows:
            w.writerow({
                "regime": r["regime"],
                "rule": r["rule"],
                "b": r["b"],
                "eps": r["eps"],
                "mean_phi4": f"{r['mean_phi4']:.6f}",
                "max_phi4": f"{r['max_phi4']:.6f}",
                "pos_phi4_frac": f"{r['pos_phi4_frac']:.4f}",
                "mean_win_phi": f"{r['mean_win_phi']:.6f}",
                "mean_silo_c1_phi": f"{r['mean_silo_c1_phi']:.6f}",
                "mean_silo_c2_phi": f"{r['mean_silo_c2_phi']:.6f}",
                "unique_n4_win_frac": f"{r['unique_n4_win_frac']:.4f}",
                "tied_n4_win_frac": f"{r['tied_n4_win_frac']:.4f}",
                "n2_silo_win_frac": f"{r['n2_silo_win_frac']:.4f}",
                "n3_win_frac": f"{r['n3_win_frac']:.4f}",
                "inter_mip_frac": f"{r['inter_mip_frac']:.4f}",
                "p_H1": f"{r['node_incl_pos'][0]:.4f}",
                "p_O1": f"{r['node_incl_pos'][1]:.4f}",
                "p_H2_or_A": f"{r['node_incl_pos'][2]:.4f}",
                "p_O2": f"{r['node_incl_pos'][3]:.4f}",
                "neg_raw_count": r["neg_raw_count"],
                "min_raw_phi": f"{r['min_raw_phi']:.6f}",
                "unreachable_count": r["unreachable_count"],
            })

    print(f"STUDY COMPLETE in {elapsed:.2f}s | unique_networks={len(unique_results)} | total_configs={len(all_rows)} | sia_calls={total_sia_calls}")
    print("CONTROLS:", json.dumps({"C1": c1, "C2": c2, "C3": c3}))
    print("HYPOTHESES:", json.dumps(hypotheses, indent=2))
    print("PYPHI_AUDIT:", json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()

