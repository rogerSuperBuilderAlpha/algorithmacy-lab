#!/usr/bin/env python3
"""Byzantine Fault Tolerance & Adversarial Node Injection in Triadic Governance (n = 4).

Exact IIT 4.0 (PyPhi 4.0) study of a 4-validator governance network:
  0: V1 (honest), 1: V2 (honest), 2: V3 (honest), 3: B (fault-prone / Byzantine)
across 4 consensus rules, 4 fault modes, fault severity q in [0, 1], and noise eps.

Usage:
  python -m org_frontier.studies.consensus_voting_quorum_adversarial_byzantine_n4.study --jobs 2
  python -m org_frontier.studies.consensus_voting_quorum_adversarial_byzantine_n4.study --quick --jobs 2
"""

from __future__ import annotations

import argparse
import csv
import inspect
import itertools
import json
import os
import pickle
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
pyphi.config.PROGRESS_BARS = False
import pyphi.exceptions as pyphi_exc
import pyphi.new_big_phi as nbp
import pyphi.tpm as pyphi_tpm

NODE_LABELS = ("V1", "V2", "V3", "B")
RULES = ("Majority_2of3", "Supermajority_3of4", "Unanimous_AND", "Parity_XOR")
MODES = ("Crash_Zero", "Random_Noise", "Contrarian_Flip", "Equivocating_Split")
SUBSETS = tuple(
    comb
    for k in (2, 3, 4)
    for comb in itertools.combinations(range(4), k)
)
WHOLE_SUBSET = (0, 1, 2, 3)
HONEST_TRIAD = (0, 1, 2)
ALL_STATES = tuple(
    ((idx >> 0) & 1, (idx >> 1) & 1, (idx >> 2) & 1, (idx >> 3) & 1)
    for idx in range(16)
)

POS_TOL = 1e-9
TIE_TOL = 1e-12


def subset_label(nodes: tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in nodes)


def state_index(state: tuple[int, ...]) -> int:
    return state[0] + 2 * state[1] + 4 * state[2] + 8 * state[3]


def honest_rule_bit(rule: str, x: tuple[int, int, int, int], node: int) -> int:
    if rule == "Majority_2of3":
        peer_sum = sum(x[j] for j in range(4) if j != node)
        return 1 if peer_sum >= 2 else 0
    if rule == "Supermajority_3of4":
        return 1 if sum(x) >= 3 else 0
    if rule == "Unanimous_AND":
        return 1 if sum(x) == 4 else 0
    if rule == "Parity_XOR":
        return sum(x) % 2
    raise ValueError(f"Unknown rule: {rule}")


def honest_prob(rule: str, x: tuple[int, int, int, int], node: int, eps: float) -> float:
    bit = honest_rule_bit(rule, x, node)
    return (1.0 - eps) if bit == 1 else eps


def build_tpm(rule: str, mode: str, q: float, eps: float) -> np.ndarray:
    """Build exact 16x4 state-by-node TPM in PyPhi LOLI state order."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, x in enumerate(ALL_STATES):
        p_h = [honest_prob(rule, x, i, eps) for i in range(4)]
        if mode == "Crash_Zero":
            tpm[idx, 0] = p_h[0]
            tpm[idx, 1] = p_h[1]
            tpm[idx, 2] = p_h[2]
            tpm[idx, 3] = (1.0 - q) * p_h[3]
        elif mode == "Random_Noise":
            tpm[idx, 0] = p_h[0]
            tpm[idx, 1] = p_h[1]
            tpm[idx, 2] = p_h[2]
            tpm[idx, 3] = (1.0 - q) * p_h[3] + 0.5 * q
        elif mode == "Contrarian_Flip":
            tpm[idx, 0] = p_h[0]
            tpm[idx, 1] = p_h[1]
            tpm[idx, 2] = p_h[2]
            tpm[idx, 3] = (1.0 - q) * p_h[3] + q * (1.0 - p_h[3])
        elif mode == "Equivocating_Split":
            x_flip_b = (x[0], x[1], x[2], 1 - x[3])
            tpm[idx, 0] = p_h[0]
            tpm[idx, 1] = (1.0 - q) * p_h[1] + q * honest_prob(rule, x_flip_b, 1, eps)
            tpm[idx, 2] = (1.0 - q) * p_h[2] + q * honest_prob(rule, x_flip_b, 2, eps)
            tpm[idx, 3] = p_h[3]
        else:
            raise ValueError(f"Unknown mode: {mode}")
    return tpm


def infer_cm_atol(tpm: np.ndarray, atol: float = 1e-12) -> np.ndarray:
    """Exact connectivity matrix with floating-point tolerance atol."""
    cm = np.zeros((4, 4), dtype=int)
    for src in range(4):
        bit = 1 << src
        for dst in range(4):
            max_diff = 0.0
            for idx in range(16):
                if (idx & bit) == 0:
                    d = abs(float(tpm[idx, dst]) - float(tpm[idx | bit, dst]))
                    if d > max_diff:
                        max_diff = d
            if max_diff > atol:
                cm[src, dst] = 1
    return cm


def permute_tpm(tpm: np.ndarray, perm: tuple[int, int, int, int]) -> np.ndarray:
    """Permute node indices: new node i corresponds to old node perm[i]."""
    out = np.zeros_like(tpm)
    for new_idx, new_s in enumerate(ALL_STATES):
        old_s = [0, 0, 0, 0]
        for new_i, old_i in enumerate(perm):
            old_s[old_i] = new_s[new_i]
        old_idx = state_index(tuple(old_s))
        for new_i, old_i in enumerate(perm):
            out[new_idx, new_i] = tpm[old_idx, old_i]
    return out


def permute_state(state: tuple[int, ...], perm: tuple[int, int, int, int]) -> tuple[int, ...]:
    """New state corresponding to old state under new_i <- old perm[new_i]."""
    return tuple(state[perm[new_i]] for new_i in range(4))


def is_state_reachable(tpm: np.ndarray, state: tuple[int, int, int, int]) -> bool:
    s = np.array(state, dtype=np.float64)
    probs = np.where(s == 1.0, tpm, 1.0 - tpm)
    return bool(np.any(np.prod(probs, axis=1) > 0.0))


def _count_system_state_ties(sia_obj: Any) -> tuple[int, int]:
    """Return (cause_ties, effect_ties) count beyond 1."""
    c_ties = 0
    e_ties = 0
    ss = getattr(sia_obj, "system_state", None)
    if ss is not None:
        c = getattr(ss, "cause", None)
        e = getattr(ss, "effect", None)
        if c is not None and hasattr(c, "ties"):
            c_ties = len(c.ties)
        if e is not None and hasattr(e, "ties"):
            e_ties = len(e.ties)
    return c_ties, e_ties


def evaluate_network_task(args: tuple[str, str, float, float]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 subsets for one (rule, mode, q, eps) network."""
    rule, mode, q, eps = args
    tpm = build_tpm(rule, mode, q, eps)
    cm = infer_cm_atol(tpm, atol=1e-12)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    state_rows: list[dict[str, Any]] = []
    n_sia_calls = 0
    n_negative_phi = 0
    worst_negative_phi = 0.0
    n_unreachable_errors = 0
    n_sys_state_tied_calls = 0

    for state in ALL_STATES:
        net_reachable = is_state_reachable(tpm, state)
        subset_raw_phi: dict[str, float] = {}
        subset_pos_phi: dict[str, float] = {}
        any_reachable_subset = False

        for sub_nodes in SUBSETS:
            lbl = subset_label(sub_nodes)
            try:
                sub = pyphi.Subsystem(net, state, sub_nodes)
            except pyphi_exc.StateUnreachableError:
                n_unreachable_errors += 1
                subset_raw_phi[lbl] = float("nan")
                subset_pos_phi[lbl] = 0.0
                continue
            any_reachable_subset = True
            res = nbp.sia(sub)
            n_sia_calls += 1
            raw_val = float(res.phi)
            if raw_val < -1e-12:
                n_negative_phi += 1
                if raw_val < worst_negative_phi:
                    worst_negative_phi = raw_val
            ct, et = _count_system_state_ties(res)
            if ct > 0 or et > 0:
                n_sys_state_tied_calls += 1
            subset_raw_phi[lbl] = raw_val
            subset_pos_phi[lbl] = max(0.0, raw_val)

        whole_lbl = subset_label(WHOLE_SUBSET)
        honest_lbl = subset_label(HONEST_TRIAD)
        whole_phi = subset_pos_phi[whole_lbl]
        honest_phi = subset_pos_phi[honest_lbl]
        max_phi = max(subset_pos_phi.values()) if any_reachable_subset else 0.0

        if max_phi > POS_TOL:
            winners = [
                subset_label(s)
                for s in SUBSETS
                if abs(subset_pos_phi[subset_label(s)] - max_phi) <= TIE_TOL
            ]
            unique_winner = winners[0] if len(winners) == 1 else "TIE:" + "+".join(winners)
        else:
            winners = []
            unique_winner = "NONE"

        state_rows.append(
            {
                "rule": rule,
                "mode": mode,
                "q": q,
                "eps": eps,
                "state": "".join(str(b) for b in state),
                "net_reachable": net_reachable,
                "any_reachable_subset": any_reachable_subset,
                "whole_phi": whole_phi,
                "whole_raw_phi": subset_raw_phi[whole_lbl],
                "honest_triad_phi": honest_phi,
                "honest_triad_raw_phi": subset_raw_phi[honest_lbl],
                "max_subset_phi": max_phi,
                "is_positive": max_phi > POS_TOL,
                "winners": "|".join(winners),
                "n_winners": len(winners),
                "unique_winner": unique_winner,
                "subset_pos_phi": subset_pos_phi,
                "subset_raw_phi": subset_raw_phi,
            }
        )

    reach_rows = [r for r in state_rows if r["net_reachable"]]
    pos_rows = [r for r in reach_rows if r["is_positive"]]
    n_reach = len(reach_rows)
    n_pos = len(pos_rows)

    def _mean(vals: list[float]) -> float:
        return float(np.mean(vals)) if vals else 0.0

    whole_lbl = subset_label(WHOLE_SUBSET)
    honest_lbl = subset_label(HONEST_TRIAD)

    whole_unique_wins = sum(1 for r in pos_rows if r["unique_winner"] == whole_lbl)
    honest_unique_wins = sum(1 for r in pos_rows if r["unique_winner"] == honest_lbl)
    whole_any_wins = sum(1 for r in pos_rows if whole_lbl in r["winners"].split("|"))
    honest_any_wins = sum(1 for r in pos_rows if honest_lbl in r["winners"].split("|"))
    tied_pos_states = sum(1 for r in pos_rows if r["n_winners"] > 1)

    net_summary = {
        "rule": rule,
        "mode": mode,
        "q": q,
        "eps": eps,
        "n_reachable_states": n_reach,
        "n_positive_states": n_pos,
        "mean_whole_phi_reach": _mean([r["whole_phi"] for r in reach_rows]),
        "mean_whole_phi_all16": _mean([r["whole_phi"] for r in state_rows]),
        "max_whole_phi": max((r["whole_phi"] for r in reach_rows), default=0.0),
        "mean_honest_triad_phi_reach": _mean([r["honest_triad_phi"] for r in reach_rows]),
        "mean_max_subset_phi_reach": _mean([r["max_subset_phi"] for r in reach_rows]),
        "whole_unique_wins": whole_unique_wins,
        "whole_unique_win_rate": (whole_unique_wins / n_pos) if n_pos > 0 else 0.0,
        "honest_unique_wins": honest_unique_wins,
        "honest_unique_win_rate": (honest_unique_wins / n_pos) if n_pos > 0 else 0.0,
        "whole_any_win_rate": (whole_any_wins / n_pos) if n_pos > 0 else 0.0,
        "honest_any_win_rate": (honest_any_wins / n_pos) if n_pos > 0 else 0.0,
        "tied_pos_states": tied_pos_states,
        "cm_edges": int(cm.sum()),
        "n_sia_calls": n_sia_calls,
        "n_negative_phi": n_negative_phi,
        "worst_negative_phi": worst_negative_phi,
        "n_unreachable_errors": n_unreachable_errors,
        "n_sys_state_tied_calls": n_sys_state_tied_calls,
    }
    return {"summary": net_summary, "states": state_rows}


def run_controls(lookup: dict[tuple[str, str, float, float], dict[str, Any]]) -> dict[str, Any]:
    """Run C1-C4 controls."""
    # C1: q = 0 exact S_4 TPM symmetry
    c1_max_tpm_err = 0.0
    s4_perms = list(itertools.permutations(range(4)))
    for rule in RULES:
        for eps in (0.05, 0.15):
            tpm0 = build_tpm(rule, "Crash_Zero", 0.0, eps)
            for perm in s4_perms:
                err = float(np.max(np.abs(permute_tpm(tpm0, perm) - tpm0)))
                if err > c1_max_tpm_err:
                    c1_max_tpm_err = err
    c1_pass = c1_max_tpm_err == 0.0

    # C2: S_3 symmetry for non-equivocating modes & V2<->V3 symmetry for Equivocating_Split
    c2_s3_err = 0.0
    c2_eq_err = 0.0
    s3_perms = [p + (3,) for p in itertools.permutations((0, 1, 2))]
    v2v3_perm = (0, 2, 1, 3)
    for rule in RULES:
        for q in (0.25, 0.50, 0.75, 1.0):
            for mode in ("Crash_Zero", "Random_Noise", "Contrarian_Flip"):
                tpm = build_tpm(rule, mode, q, 0.05)
                for perm in s3_perms:
                    err = float(np.max(np.abs(permute_tpm(tpm, perm) - tpm)))
                    if err > c2_s3_err:
                        c2_s3_err = err
            tpm_eq = build_tpm(rule, "Equivocating_Split", q, 0.05)
            err = float(np.max(np.abs(permute_tpm(tpm_eq, v2v3_perm) - tpm_eq)))
            if err > c2_eq_err:
                c2_eq_err = err
    c2_pass = (c2_s3_err == 0.0) and (c2_eq_err == 0.0)

    # C3: Contrarian_Flip(q=0.5) == Random_Noise(q=1.0)
    c3_max_tpm_err = 0.0
    c3_max_phi_err = 0.0
    for rule in RULES:
        for eps in (0.05, 0.15):
            t_cf = build_tpm(rule, "Contrarian_Flip", 0.50, eps)
            t_rn = build_tpm(rule, "Random_Noise", 1.0, eps)
            c3_max_tpm_err = max(c3_max_tpm_err, float(np.max(np.abs(t_cf - t_rn))))
            if (rule, "Contrarian_Flip", 0.50, eps) in lookup and (rule, "Random_Noise", 1.0, eps) in lookup:
                s_cf = lookup[(rule, "Contrarian_Flip", 0.50, eps)]["states"]
                s_rn = lookup[(rule, "Random_Noise", 1.0, eps)]["states"]
                for r1, r2 in zip(s_cf, s_rn):
                    for lbl in r1["subset_pos_phi"]:
                        d = abs(r1["subset_pos_phi"][lbl] - r2["subset_pos_phi"][lbl])
                        if d > c3_max_phi_err:
                            c3_max_phi_err = d
    c3_pass = (c3_max_tpm_err < 1e-15) and (c3_max_phi_err < 1e-12)

    # C4: eps = 0.50 pure-noise zero-integration floor
    c4_max_phi = 0.0
    for rule in RULES:
        for mode in MODES:
            res = evaluate_network_task((rule, mode, 0.75, 0.50))
            for st in res["states"]:
                if st["max_subset_phi"] > c4_max_phi:
                    c4_max_phi = st["max_subset_phi"]
    c4_pass = c4_max_phi == 0.0

    return {
        "C1_S4_q0_symmetry": {"pass": c1_pass, "max_tpm_err": c1_max_tpm_err},
        "C2_S3_and_V2V3_symmetry": {
            "pass": c2_pass,
            "max_s3_tpm_err": c2_s3_err,
            "max_v2v3_tpm_err": c2_eq_err,
        },
        "C3_CF_q05_equals_RN_q10": {
            "pass": c3_pass,
            "max_tpm_err": c3_max_tpm_err,
            "max_phi_err": c3_max_phi_err,
        },
        "C4_pure_noise_floor": {"pass": c4_pass, "max_phi": c4_max_phi},
    }


def score_hypotheses(lookup: dict[tuple[str, str, float, float], dict[str, Any]]) -> dict[str, Any]:
    """Score pre-registered hypotheses H1-H6 strictly per hypotheses.md."""
    # H1: Passive fault quarantine at q=1.0, eps=0.05
    h1_whole_max = 0.0
    for rule in RULES:
        for mode in ("Crash_Zero", "Random_Noise"):
            h1_whole_max = max(h1_whole_max, lookup[(rule, mode, 1.0, 0.05)]["summary"]["max_whole_phi"])
    ft_rules = ("Majority_2of3", "Supermajority_3of4", "Parity_XOR")
    h1_rates = {}
    for mode in ("Crash_Zero", "Random_Noise"):
        wins = sum(lookup[(r, mode, 1.0, 0.05)]["summary"]["honest_unique_wins"] for r in ft_rules)
        pos = sum(lookup[(r, mode, 1.0, 0.05)]["summary"]["n_positive_states"] for r in ft_rules)
        h1_rates[mode] = {"honest_unique_wins": wins, "n_pos": pos, "rate": wins / pos if pos else 0.0}
    h1_supported = (
        h1_whole_max == 0.0
        and h1_rates["Crash_Zero"]["rate"] >= 0.75
        and h1_rates["Random_Noise"]["rate"] >= 0.75
    )

    # H2: Unanimous_AND at q=1.0, eps=0.05: Crash_Zero < 0.01 vs Random_Noise > 0.05
    h2_cz = lookup[("Unanimous_AND", "Crash_Zero", 1.0, 0.05)]["summary"]["mean_max_subset_phi_reach"]
    h2_rn = lookup[("Unanimous_AND", "Random_Noise", 1.0, 0.05)]["summary"]["mean_max_subset_phi_reach"]
    h2_supported = (h2_cz < 0.01) and (h2_rn > 0.05)

    # H3: Contrarian_Flip at q=1.0, eps=0.05
    h3_per_rule = {
        r: lookup[(r, "Contrarian_Flip", 1.0, 0.05)]["summary"]["mean_whole_phi_reach"]
        for r in RULES
    }
    h3_wins = sum(lookup[(r, "Contrarian_Flip", 1.0, 0.05)]["summary"]["whole_unique_wins"] for r in RULES)
    h3_pos = sum(lookup[(r, "Contrarian_Flip", 1.0, 0.05)]["summary"]["n_positive_states"] for r in RULES)
    h3_rate = h3_wins / h3_pos if h3_pos else 0.0
    h3_supported = all(v > 0.10 for v in h3_per_rule.values()) and (h3_rate >= 0.50)

    # H4: Non-monotonic V-shape for Contrarian_Flip (eps=0.05)
    h4_q05_max = max(
        lookup[(r, "Contrarian_Flip", 0.50, 0.05)]["summary"]["max_whole_phi"] for r in RULES
    )
    h4_rebound = {}
    for r in RULES:
        v0 = lookup[(r, "Contrarian_Flip", 0.0, 0.05)]["summary"]["mean_whole_phi_reach"]
        v1 = lookup[(r, "Contrarian_Flip", 1.0, 0.05)]["summary"]["mean_whole_phi_reach"]
        ratio = (v1 / v0) if v0 > 0 else 0.0
        h4_rebound[r] = {"q0": v0, "q1": v1, "ratio": ratio}
    h4_ge80_count = sum(1 for r in RULES if h4_rebound[r]["ratio"] >= 0.80)
    h4_supported = (h4_q05_max == 0.0) and (h4_ge80_count >= 3)

    # H5: Equivocating_Split at q=1.0, eps=0.05
    h5_wins = sum(lookup[(r, "Equivocating_Split", 1.0, 0.05)]["summary"]["whole_unique_wins"] for r in RULES)
    h5_pos = sum(lookup[(r, "Equivocating_Split", 1.0, 0.05)]["summary"]["n_positive_states"] for r in RULES)
    h5_rate = h5_wins / h5_pos if h5_pos else 0.0
    h5_mean_eq = float(
        np.mean([lookup[(r, "Equivocating_Split", 1.0, 0.05)]["summary"]["mean_whole_phi_reach"] for r in RULES])
    )
    h5_mean_rn = float(
        np.mean([lookup[(r, "Random_Noise", 1.0, 0.05)]["summary"]["mean_whole_phi_reach"] for r in RULES])
    )
    h5_rel_changes = {}
    for r in ("Majority_2of3", "Supermajority_3of4"):
        v0 = lookup[(r, "Equivocating_Split", 0.0, 0.05)]["summary"]["mean_whole_phi_reach"]
        v1 = lookup[(r, "Equivocating_Split", 1.0, 0.05)]["summary"]["mean_whole_phi_reach"]
        h5_rel_changes[r] = {"q0": v0, "q1": v1, "rel_change": abs(v1 - v0) / v0 if v0 > 0 else 0.0}
    h5_supported = (
        h5_rate >= 0.50
        and (h5_mean_eq - h5_mean_rn) >= 0.10
        and all(h5_rel_changes[r]["rel_change"] >= 0.10 for r in ("Majority_2of3", "Supermajority_3of4"))
    )

    # H6: Rule hierarchy & noise attenuation (pooled over q in {0, 0.25, 0.5, 0.75, 1.0})
    q5 = (0.0, 0.25, 0.50, 0.75, 1.0)
    h6_has_q5 = all((r, m, q, 0.05) in lookup for r in RULES for m in MODES for q in q5)
    h6_rule_means = {}
    if h6_has_q5:
        for r in RULES:
            vals = [lookup[(r, m, q, 0.05)]["summary"]["mean_whole_phi_reach"] for m in MODES for q in q5]
            h6_rule_means[r] = float(np.mean(vals))
    else:
        for r in RULES:
            h6_rule_means[r] = 0.0
    xor_vs_and = (
        h6_rule_means["Parity_XOR"] / h6_rule_means["Unanimous_AND"]
        if h6_rule_means["Unanimous_AND"] > 0
        else float("inf")
    )
    xor_is_top = h6_has_q5 and (h6_rule_means["Parity_XOR"] == max(h6_rule_means.values()))

    h6_noise_drops = 0
    h6_noise_pairs = {}
    if all((r, m, q, 0.15) in lookup for r in RULES for m in MODES for q in q5):
        for r in RULES:
            for m in MODES:
                v05 = float(np.mean([lookup[(r, m, q, 0.05)]["summary"]["mean_whole_phi_reach"] for q in q5]))
                v15 = float(np.mean([lookup[(r, m, q, 0.15)]["summary"]["mean_whole_phi_reach"] for q in q5]))
                dropped = v15 < v05
                if dropped:
                    h6_noise_drops += 1
                h6_noise_pairs[f"{r}:{m}"] = {"eps05": v05, "eps15": v15, "dropped": dropped}
        h6_supported = xor_is_top and (xor_vs_and >= 2.0) and (h6_noise_drops >= 12)
    else:
        h6_supported = False

    return {
        "H1_passive_quarantine": {
            "supported": h1_supported,
            "max_whole_phi_passive_q1": h1_whole_max,
            "honest_triad_unique_win_rates": h1_rates,
        },
        "H2_unanimity_crash_vs_babble": {
            "supported": h2_supported,
            "crash_zero_mean_max_phi": h2_cz,
            "random_noise_mean_max_phi": h2_rn,
        },
        "H3_contrarian_hijacking": {
            "supported": h3_supported,
            "per_rule_mean_whole_phi": h3_per_rule,
            "whole_unique_wins": h3_wins,
            "n_pos": h3_pos,
            "whole_unique_win_rate": h3_rate,
        },
        "H4_contrarian_v_shape": {
            "supported": h4_supported,
            "max_whole_phi_at_q05": h4_q05_max,
            "rebound": h4_rebound,
            "rules_ge_80pct": h4_ge80_count,
        },
        "H5_equivocation_split_binding": {
            "supported": h5_supported,
            "whole_unique_wins": h5_wins,
            "n_pos": h5_pos,
            "whole_unique_win_rate": h5_rate,
            "mean_whole_phi_equivocating": h5_mean_eq,
            "mean_whole_phi_random_noise": h5_mean_rn,
            "delta_vs_rn": h5_mean_eq - h5_mean_rn,
            "threshold_rel_changes": h5_rel_changes,
        },
        "H6_rule_hierarchy_and_noise": {
            "supported": h6_supported,
            "rule_means_eps05": h6_rule_means,
            "xor_is_top": xor_is_top,
            "xor_over_and_ratio": xor_vs_and,
            "noise_drop_pairs": h6_noise_drops,
            "noise_pair_details": h6_noise_pairs,
        },
    }


def run_pyphi_audit(
    lookup: dict[tuple[str, str, float, float], dict[str, Any]], quick: bool = False
) -> dict[str, Any]:
    """Mandatory PyPhi 4.0 upstream audit with exact file/line references and reproducers."""
    audit: dict[str, Any] = {
        "pyphi_file": pyphi.__file__,
        "default_config": {
            "PRECISION": pyphi.config.PRECISION,
            "SHORTCIRCUIT_SIA": pyphi.config.SHORTCIRCUIT_SIA,
            "VALIDATE_SUBSYSTEM_STATES": pyphi.config.VALIDATE_SUBSYSTEM_STATES,
        },
        "graphillion_disclosure": "Local stub graphillion.py exposing setset; not invoked by n=4 exact sia().",
    }

    # 1. Aggregate stats from main sweep
    total_sia_calls = sum(v["summary"]["n_sia_calls"] for v in lookup.values())
    total_neg_phi = sum(v["summary"]["n_negative_phi"] for v in lookup.values())
    worst_neg_phi = min((v["summary"]["worst_negative_phi"] for v in lookup.values()), default=0.0)
    total_unreach = sum(v["summary"]["n_unreachable_errors"] for v in lookup.values())
    total_ss_ties = sum(v["summary"]["n_sys_state_tied_calls"] for v in lookup.values())

    audit["main_sweep_aggregates"] = {
        "total_unique_networks": len(lookup),
        "total_sia_calls": total_sia_calls,
        "total_negative_phi_calls": total_neg_phi,
        "negative_phi_rate": total_neg_phi / total_sia_calls if total_sia_calls else 0.0,
        "worst_negative_phi": worst_neg_phi,
        "total_unreachable_errors": total_unreach,
        "total_system_state_tied_calls": total_ss_ties,
    }

    # 2. S_4 (q=0) and S_3 (V1, V2, V3) permutation invariance on BOTH Phi > 0 and Phi <= 0
    # Test representative permutations across all 4 rules (whole system + subsets)
    s4_test_perms = [(1, 0, 2, 3)] if quick else [(1, 0, 2, 3), (3, 2, 1, 0), (1, 2, 3, 0), (2, 0, 3, 1)]
    s3_test_perms = [(1, 0, 2, 3)] if quick else [(1, 0, 2, 3), (2, 1, 0, 3), (1, 2, 0, 3)]

    s4_pos_breaks = 0
    s4_neg_breaks = 0
    s4_pos_max_diff = 0.0
    s4_neg_max_diff = 0.0
    s4_pos_examples = []
    s4_neg_examples = []
    s4_checked_pos = 0
    s4_checked_neg = 0

    for rule in RULES:
        tpm0 = build_tpm(rule, "Crash_Zero", 0.0, 0.05)
        cm0 = infer_cm_atol(tpm0)
        net0 = pyphi.Network(tpm0, cm=cm0, node_labels=NODE_LABELS)
        base_vals = {}
        for st in ALL_STATES:
            sub = pyphi.Subsystem(net0, st, WHOLE_SUBSET)
            base_vals[st] = float(nbp.sia(sub).phi)
        for perm in s4_test_perms:
            ptpm = permute_tpm(tpm0, perm)
            pnet = pyphi.Network(ptpm, cm=infer_cm_atol(ptpm), node_labels=NODE_LABELS)
            for st in ALL_STATES:
                pst = permute_state(st, perm)
                v0 = base_vals[st]
                vp = float(nbp.sia(pyphi.Subsystem(pnet, pst, WHOLE_SUBSET)).phi)
                diff = abs(v0 - vp)
                is_pos_either = (v0 > POS_TOL) or (vp > POS_TOL)
                if is_pos_either:
                    s4_checked_pos += 1
                    if diff > 1e-12:
                        s4_pos_breaks += 1
                        s4_pos_max_diff = max(s4_pos_max_diff, diff)
                        if len(s4_pos_examples) < 5:
                            s4_pos_examples.append(
                                {"rule": rule, "perm": perm, "state": st, "phi_orig": v0, "phi_perm": vp, "diff": diff}
                            )
                else:
                    s4_checked_neg += 1
                    if diff > 1e-12:
                        s4_neg_breaks += 1
                        s4_neg_max_diff = max(s4_neg_max_diff, diff)
                        if len(s4_neg_examples) < 5:
                            s4_neg_examples.append(
                                {"rule": rule, "perm": perm, "state": st, "phi_orig": v0, "phi_perm": vp, "diff": diff}
                            )

    s3_pos_breaks = 0
    s3_neg_breaks = 0
    s3_pos_max_diff = 0.0
    s3_neg_max_diff = 0.0
    s3_pos_examples = []
    s3_neg_examples = []
    s3_checked_pos = 0
    s3_checked_neg = 0

    s3_q_list = (0.50, 1.0) if quick else (0.25, 0.50, 0.75, 1.0)
    for rule in RULES:
        for mode in ("Crash_Zero", "Random_Noise", "Contrarian_Flip"):
            for q in s3_q_list:
                tpm = build_tpm(rule, mode, q, 0.05)
                net = pyphi.Network(tpm, cm=infer_cm_atol(tpm), node_labels=NODE_LABELS)
                base_vals = {}
                for st in ALL_STATES:
                    if not is_state_reachable(tpm, st):
                        continue
                    base_vals[st] = float(nbp.sia(pyphi.Subsystem(net, st, WHOLE_SUBSET)).phi)
                for perm in s3_test_perms:
                    ptpm = permute_tpm(tpm, perm)
                    pnet = pyphi.Network(ptpm, cm=infer_cm_atol(ptpm), node_labels=NODE_LABELS)
                    for st, v0 in base_vals.items():
                        pst = permute_state(st, perm)
                        vp = float(nbp.sia(pyphi.Subsystem(pnet, pst, WHOLE_SUBSET)).phi)
                        diff = abs(v0 - vp)
                        if (v0 > POS_TOL) or (vp > POS_TOL):
                            s3_checked_pos += 1
                            if diff > 1e-12:
                                s3_pos_breaks += 1
                                s3_pos_max_diff = max(s3_pos_max_diff, diff)
                                if len(s3_pos_examples) < 5:
                                    s3_pos_examples.append(
                                        {"rule": rule, "mode": mode, "q": q, "perm": perm, "state": st, "phi_orig": v0, "phi_perm": vp, "diff": diff}
                                    )
                        else:
                            s3_checked_neg += 1
                            if diff > 1e-12:
                                s3_neg_breaks += 1
                                s3_neg_max_diff = max(s3_neg_max_diff, diff)
                                if len(s3_neg_examples) < 5:
                                    s3_neg_examples.append(
                                        {"rule": rule, "mode": mode, "q": q, "perm": perm, "state": st, "phi_orig": v0, "phi_perm": vp, "diff": diff}
                                    )

    audit["PYPHI_BYZ_01_permutation_invariance"] = {
        "source": "pyphi/new_big_phi/__init__.py:297-413 (sia) & 32-62 (system_intrinsic_information)",
        "s4_q0": {
            "checked_pos": s4_checked_pos,
            "pos_breaks": s4_pos_breaks,
            "pos_max_diff": s4_pos_max_diff,
            "pos_examples": s4_pos_examples,
            "checked_neg": s4_checked_neg,
            "neg_breaks": s4_neg_breaks,
            "neg_max_diff": s4_neg_max_diff,
            "neg_examples": s4_neg_examples,
        },
        "s3_honest_nodes": {
            "checked_pos": s3_checked_pos,
            "pos_breaks": s3_pos_breaks,
            "pos_max_diff": s3_pos_max_diff,
            "pos_examples": s3_pos_examples,
            "checked_neg": s3_checked_neg,
            "neg_breaks": s3_neg_breaks,
            "neg_max_diff": s3_neg_max_diff,
            "neg_examples": s3_neg_examples,
        },
    }

    # 3. system_state ties divergence test (evaluating all tied (cause, effect) pairs)
    ss_tie_states_checked = 0
    ss_tie_states_with_ties = 0
    ss_tie_divergent_states = 0
    ss_tie_max_spread = 0.0
    ss_tie_examples = []
    test_cases_ss = (
        [("Majority_2of3", "Crash_Zero", 0.0), ("Parity_XOR", "Contrarian_Flip", 1.0)]
        if quick
        else [
            (r, m, q)
            for r in RULES
            for m, q in (("Crash_Zero", 0.0), ("Contrarian_Flip", 1.0), ("Equivocating_Split", 1.0))
        ]
    )
    for rule, mode, q in test_cases_ss:
        tpm = build_tpm(rule, mode, q, 0.05)
        net = pyphi.Network(tpm, cm=infer_cm_atol(tpm), node_labels=NODE_LABELS)
        for st in ALL_STATES:
            if not is_state_reachable(tpm, st):
                continue
            sub = pyphi.Subsystem(net, st, WHOLE_SUBSET)
            ss_tie_states_checked += 1
            spec = nbp.system_intrinsic_information(sub)
            c_list = [spec.cause] + list(getattr(spec.cause, "ties", ()))
            e_list = [spec.effect] + list(getattr(spec.effect, "ties", ()))
            if len(c_list) > 1 or len(e_list) > 1:
                ss_tie_states_with_ties += 1
                # Cap Cartesian pairs at 16 for runtime sanity
                phis = []
                for c_item, e_item in itertools.islice(itertools.product(c_list, e_list), 16):
                    alt_spec = nbp.SystemStateSpecification(cause=c_item, effect=e_item)
                    phis.append(float(nbp.sia(sub, system_state=alt_spec).phi))
                spread = max(phis) - min(phis)
                if spread > 1e-12:
                    ss_tie_divergent_states += 1
                    ss_tie_max_spread = max(ss_tie_max_spread, spread)
                    if len(ss_tie_examples) < 5:
                        ss_tie_examples.append(
                            {
                                "rule": rule,
                                "mode": mode,
                                "q": q,
                                "state": st,
                                "n_cause_ties": len(c_list),
                                "n_effect_ties": len(e_list),
                                "min_phi": min(phis),
                                "max_phi": max(phis),
                                "spread": spread,
                            }
                        )

    audit["PYPHI_BYZ_02_system_state_ties"] = {
        "source": "pyphi/new_big_phi/__init__.py:32-62 (system_intrinsic_information)",
        "states_checked": ss_tie_states_checked,
        "states_with_ties": ss_tie_states_with_ties,
        "divergent_phi_states": ss_tie_divergent_states,
        "max_phi_spread": ss_tie_max_spread,
        "examples": ss_tie_examples,
    }

    # 4. maximal_complex() silent tie drops & relabeling flips
    mc_tied_states = 0
    mc_relabel_flips = 0
    mc_examples = []
    for (rule, mode, q, eps), data in lookup.items():
        if eps != 0.05 or q not in (0.0, 0.50, 1.0):
            continue
        for r in data["states"]:
            if r["n_winners"] > 1:
                mc_tied_states += 1
                mc_cap = 4 if quick else 32
                if len(mc_examples) < mc_cap:
                    tpm = build_tpm(rule, mode, q, eps)
                    st = tuple(int(c) for c in r["state"])
                    net1 = pyphi.Network(tpm, cm=infer_cm_atol(tpm), node_labels=NODE_LABELS)
                    mc1 = nbp.maximal_complex(net1, st)
                    w1 = tuple(mc1.node_indices) if hasattr(mc1, "node_indices") else ()
                    # Test V1 <-> V2 relabeling (or V2 <-> V3 for Equivocating_Split)
                    perm = (0, 2, 1, 3) if mode == "Equivocating_Split" else (1, 0, 2, 3)
                    ptpm = permute_tpm(tpm, perm)
                    pst = permute_state(st, perm)
                    net2 = pyphi.Network(ptpm, cm=infer_cm_atol(ptpm), node_labels=NODE_LABELS)
                    mc2 = nbp.maximal_complex(net2, pst)
                    w2_perm = tuple(mc2.node_indices) if hasattr(mc2, "node_indices") else ()
                    w2_mapped_back = tuple(sorted(perm[i] for i in w2_perm))
                    flipped = w1 != w2_mapped_back
                    if flipped:
                        mc_relabel_flips += 1
                    mc_examples.append(
                        {
                            "rule": rule,
                            "mode": mode,
                            "q": q,
                            "state": r["state"],
                            "tied_winners": r["winners"],
                            "mc_orig": subset_label(w1) if w1 else "NULL",
                            "mc_permuted_mapped_back": subset_label(w2_mapped_back) if w2_mapped_back else "NULL",
                            "flipped_by_relabeling": flipped,
                        }
                    )

    audit["PYPHI_BYZ_03_maximal_complex_ties"] = {
        "source": "pyphi/new_big_phi/__init__.py:578-582 (maximal_complex)",
        "tied_positive_states_at_q_0_05_1": mc_tied_states,
        "tested_examples": len(mc_examples),
        "relabel_flips_in_tested": mc_relabel_flips,
        "examples": mc_examples,
    }

    # 5. PRECISION sensitivity near q = 0.9999 vs q = 1.0 (PRECISION in {6, 9, 13})
    orig_prec = pyphi.config.PRECISION
    prec_results = []
    prec_false_positives_p6 = 0
    prec_mip_flips_p6 = 0
    prec_max_slowdown = 0.0
    test_states_prec = [(1, 1, 1, 0)] if quick else [(0, 0, 0, 0), (1, 1, 1, 0), (1, 0, 1, 0)]
    prec_rules = ("Majority_2of3",) if quick else ("Majority_2of3", "Supermajority_3of4", "Parity_XOR")
    try:
        for rule in prec_rules:
            for mode in ("Crash_Zero", "Random_Noise"):
                tpm_9999 = build_tpm(rule, mode, 0.9999, 0.05)
                tpm_1000 = build_tpm(rule, mode, 1.0, 0.05)
                net_9999 = pyphi.Network(tpm_9999, cm=infer_cm_atol(tpm_9999), node_labels=NODE_LABELS)
                net_1000 = pyphi.Network(tpm_1000, cm=infer_cm_atol(tpm_1000), node_labels=NODE_LABELS)
                for st in test_states_prec:
                    row = {"rule": rule, "mode": mode, "state": "".join(str(b) for b in st), "by_precision": {}}
                    t0 = time.perf_counter()
                    pyphi.config.PRECISION = orig_prec
                    s10 = nbp.sia(pyphi.Subsystem(net_1000, st, WHOLE_SUBSET))
                    t_1000 = time.perf_counter() - t0
                    row["q1_phi"] = float(s10.phi)
                    row["q1_ms"] = t_1000 * 1000.0
                    for p in (6, 9, 13):
                        pyphi.config.PRECISION = p
                        t1 = time.perf_counter()
                        s99 = nbp.sia(pyphi.Subsystem(net_9999, st, WHOLE_SUBSET))
                        dt = time.perf_counter() - t1
                        row["by_precision"][str(p)] = {
                            "phi": float(s99.phi),
                            "ms": dt * 1000.0,
                            "slowdown_vs_q1": dt / max(t_1000, 1e-9),
                            "partition": str(s99.partition),
                        }
                        if p == 13:
                            prec_max_slowdown = max(prec_max_slowdown, dt / max(t_1000, 1e-9))
                    p6 = row["by_precision"]["6"]
                    p13 = row["by_precision"]["13"]
                    if p6["phi"] > 0.0 and p13["phi"] <= 0.0:
                        prec_false_positives_p6 += 1
                    if p6["partition"] != p13["partition"]:
                        prec_mip_flips_p6 += 1
                    prec_results.append(row)
    finally:
        pyphi.config.PRECISION = orig_prec

    audit["PYPHI_BYZ_04_precision_near_q1"] = {
        "source": "pyphi/new_big_phi/__init__.py:297-413 & pyphi/conf.py (PRECISION)",
        "states_tested": len(prec_results),
        "p6_false_positive_phi_gt_0": prec_false_positives_p6,
        "p6_mip_flips_vs_p13": prec_mip_flips_p6,
        "max_slowdown_q09999_vs_q1": prec_max_slowdown,
        "results": prec_results[:6],
    }

    # 6. cm=None slowdown & infer_cm() floating-point spurious edges
    cm_benchmarks = []
    infer_cm_spurious_total = 0
    for rule in RULES:
        for mode, q in (("Crash_Zero", 1.0), ("Random_Noise", 1.0), ("Contrarian_Flip", 0.50), ("Equivocating_Split", 0.50)):
            tpm = build_tpm(rule, mode, q, 0.05)
            cm_exact = infer_cm_atol(tpm, atol=1e-12)
            cm_pyphi = pyphi_tpm.ExplicitTPM(tpm).infer_cm()
            spurious = int(np.sum((cm_pyphi == 1) & (cm_exact == 0)))
            infer_cm_spurious_total += spurious
            if rule in ("Majority_2of3", "Parity_XOR") and mode in ("Crash_Zero", "Random_Noise"):
                net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
                net_exact = pyphi.Network(tpm, cm=cm_exact, node_labels=NODE_LABELS)
                st = (1, 1, 1, 0)
                t0 = time.perf_counter()
                v_none = float(nbp.sia(pyphi.Subsystem(net_none, st, WHOLE_SUBSET)).phi)
                t_none = time.perf_counter() - t0
                t1 = time.perf_counter()
                v_exact = float(nbp.sia(pyphi.Subsystem(net_exact, st, WHOLE_SUBSET)).phi)
                t_exact = time.perf_counter() - t1
                cm_benchmarks.append(
                    {
                        "rule": rule,
                        "mode": mode,
                        "q": q,
                        "cm_none_ms": t_none * 1000.0,
                        "cm_exact_ms": t_exact * 1000.0,
                        "slowdown_x": t_none / max(t_exact, 1e-9),
                        "phi_none": v_none,
                        "phi_exact": v_exact,
                        "spurious_infer_cm_edges": spurious,
                    }
                )

    audit["PYPHI_BYZ_05_cm_none_and_infer_cm"] = {
        "source": "pyphi/network.py:58-75 (Network.__init__) & pyphi/tpm.py:478-488 (ExplicitTPM.infer_cm)",
        "total_spurious_infer_cm_edges": infer_cm_spurious_total,
        "benchmarks": cm_benchmarks,
        "max_cm_none_slowdown_x": max((b["slowdown_x"] for b in cm_benchmarks), default=1.0),
    }

    # 7. StateUnreachableError pickling & VALIDATE_SUBSYSTEM_STATES=False on Crash_Zero(q=1.0)
    tpm_cz = build_tpm("Majority_2of3", "Crash_Zero", 1.0, 0.05)
    net_cz = pyphi.Network(tpm_cz, cm=infer_cm_atol(tpm_cz), node_labels=NODE_LABELS)
    unreach_state = (0, 0, 0, 1)
    pickle_corrupted = False
    pickle_orig_msg = ""
    pickle_roundtrip_msg = ""
    try:
        pyphi.Subsystem(net_cz, unreach_state, WHOLE_SUBSET)
    except pyphi_exc.StateUnreachableError as e:
        pickle_orig_msg = str(e)
        try:
            e2 = pickle.loads(pickle.dumps(e))
            pickle_roundtrip_msg = str(e2)
            pickle_corrupted = (pickle_orig_msg != pickle_roundtrip_msg) or (getattr(e2, "state", None) != unreach_state)
        except Exception as pe:
            pickle_corrupted = True
            pickle_roundtrip_msg = f"UNPICKLE_ERROR: {type(pe).__name__}: {pe}"

    orig_val = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    val_false_crash = ""
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        sub_bad = pyphi.Subsystem(net_cz, unreach_state, WHOLE_SUBSET)
        nbp.sia(sub_bad)
        val_false_crash = "NO_ERROR"
    except Exception as e:
        val_false_crash = f"{type(e).__name__}: {e}"
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = orig_val

    audit["PYPHI_BYZ_06_state_unreachable_error"] = {
        "source": "pyphi/exceptions.py:13-19 (StateUnreachableError) & pyphi/subsystem.py (VALIDATE_SUBSYSTEM_STATES)",
        "pickle_corrupted": pickle_corrupted,
        "orig_msg": pickle_orig_msg,
        "roundtrip_msg": pickle_roundtrip_msg,
        "validate_false_outcome": val_false_crash,
    }

    return audit


def main() -> None:
    ap = argparse.ArgumentParser(description="Byzantine adversarial quorum n=4 IIT-4.0 study")
    ap.add_argument("--quick", action="store_true", help="Run fast CI subset (<45s)")
    ap.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = ap.parse_args()
    jobs = max(1, min(args.jobs, 2))

    t_start = time.perf_counter()

    # Build deduplicated task list
    if args.quick:
        q_eps05 = (0.0, 0.50, 1.0)
        q_eps15: tuple[float, ...] = ()
    else:
        q_eps05 = (0.0, 0.125, 0.25, 0.375, 0.50, 0.625, 0.75, 0.875, 1.0)
        q_eps15 = (0.0, 0.25, 0.50, 0.75, 1.0)

    unique_tasks: list[tuple[str, str, float, float]] = []
    for eps, q_grid in ((0.05, q_eps05), (0.15, q_eps15)):
        for rule in RULES:
            for q in q_grid:
                if q == 0.0:
                    unique_tasks.append((rule, "Crash_Zero", 0.0, eps))
                else:
                    for mode in MODES:
                        unique_tasks.append((rule, mode, q, eps))

    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            raw_results = list(ex.map(evaluate_network_task, unique_tasks))
    else:
        raw_results = [evaluate_network_task(t) for t in unique_tasks]

    # Populate lookup (expanding q=0.0 across all 4 modes since TPMs are identical)
    lookup: dict[tuple[str, str, float, float], dict[str, Any]] = {}
    unique_lookup: dict[tuple[str, str, float, float], dict[str, Any]] = {}
    for task, res in zip(unique_tasks, raw_results):
        rule, mode, q, eps = task
        unique_lookup[task] = res
        if q == 0.0:
            for m in MODES:
                lookup[(rule, m, 0.0, eps)] = res
        else:
            lookup[task] = res

    controls = run_controls(lookup)
    hypotheses = score_hypotheses(lookup)
    pyphi_audit = run_pyphi_audit(unique_lookup, quick=args.quick)
    elapsed = time.perf_counter() - t_start

    # Save results only on full run (so --quick doesn't overwrite full artifacts)
    if not args.quick:
        out_dir = Path(__file__).resolve().parent / "results"
        out_dir.mkdir(parents=True, exist_ok=True)

        summary_obj = {
            "study": "consensus_voting_quorum_adversarial_byzantine_n4",
            "date": "2026-12-18",
            "elapsed_sec": elapsed,
            "n_unique_networks": len(unique_tasks),
            "controls": controls,
            "hypotheses": hypotheses,
            "pyphi_audit_summary": pyphi_audit["main_sweep_aggregates"],
        }
        (out_dir / "summary.json").write_text(json.dumps(summary_obj, indent=2) + "\n")
        (out_dir / "pyphi_audit.json").write_text(json.dumps(pyphi_audit, indent=2) + "\n")

        # network_metrics.csv
        net_fields = [
            "rule", "mode", "q", "eps", "n_reachable_states", "n_positive_states",
            "mean_whole_phi_reach", "max_whole_phi", "mean_honest_triad_phi_reach",
            "mean_max_subset_phi_reach", "whole_unique_wins", "whole_unique_win_rate",
            "honest_unique_wins", "honest_unique_win_rate", "tied_pos_states",
            "cm_edges", "n_sia_calls", "n_negative_phi", "worst_negative_phi",
            "n_unreachable_errors",
        ]
        with (out_dir / "network_metrics.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=net_fields)
            w.writeheader()
            for task in unique_tasks:
                row = {k: unique_lookup[task]["summary"][k] for k in net_fields}
                w.writerow(row)

        # state_metrics.csv
        st_fields = [
            "rule", "mode", "q", "eps", "state", "net_reachable", "whole_phi",
            "honest_triad_phi", "max_subset_phi", "is_positive", "n_winners",
            "unique_winner", "winners",
        ]
        with (out_dir / "state_metrics.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=st_fields)
            w.writeheader()
            for task in unique_tasks:
                for st in unique_lookup[task]["states"]:
                    w.writerow({k: st[k] for k in st_fields})

    # Crisp reproducible stdout
    print(f"MODE: {'QUICK' if args.quick else 'FULL'} ({len(unique_tasks)} unique networks, {elapsed:.2f}s)")
    print(f"C1 S4 q=0 symmetry (max_tpm_err={controls['C1_S4_q0_symmetry']['max_tpm_err']:.1e}): {'PASS' if controls['C1_S4_q0_symmetry']['pass'] else 'FAIL'}")
    print(f"C2 S3 & V2<->V3 symmetry (s3={controls['C2_S3_and_V2V3_symmetry']['max_s3_tpm_err']:.1e}, v2v3={controls['C2_S3_and_V2V3_symmetry']['max_v2v3_tpm_err']:.1e}): {'PASS' if controls['C2_S3_and_V2V3_symmetry']['pass'] else 'FAIL'}")
    print(f"C3 CF(q=0.5)==RN(q=1.0) (tpm={controls['C3_CF_q05_equals_RN_q10']['max_tpm_err']:.1e}, phi={controls['C3_CF_q05_equals_RN_q10']['max_phi_err']:.1e}): {'PASS' if controls['C3_CF_q05_equals_RN_q10']['pass'] else 'FAIL'}")
    print(f"C4 pure-noise floor eps=0.50 (max_phi={controls['C4_pure_noise_floor']['max_phi']:.1e}): {'PASS' if controls['C4_pure_noise_floor']['pass'] else 'FAIL'}")

    for hk, hv in hypotheses.items():
        if args.quick and hk == "H6_rule_hierarchy_and_noise":
            print(f"{hk}: SKIPPED_IN_QUICK")
        else:
            print(f"{hk}: {'SUPPORTED' if hv['supported'] else 'REFUTED'}")

    p_inv = pyphi_audit["PYPHI_BYZ_01_permutation_invariance"]
    print(
        f"PYPHI_AUDIT S4_pos_breaks={p_inv['s4_q0']['pos_breaks']}/{p_inv['s4_q0']['checked_pos']} "
        f"S4_neg_breaks={p_inv['s4_q0']['neg_breaks']}/{p_inv['s4_q0']['checked_neg']} "
        f"S3_pos_breaks={p_inv['s3_honest_nodes']['pos_breaks']}/{p_inv['s3_honest_nodes']['checked_pos']} "
        f"S3_neg_breaks={p_inv['s3_honest_nodes']['neg_breaks']}/{p_inv['s3_honest_nodes']['checked_neg']}"
    )
    print(
        f"PYPHI_AUDIT ss_tie_divergent={pyphi_audit['PYPHI_BYZ_02_system_state_ties']['divergent_phi_states']}/{pyphi_audit['PYPHI_BYZ_02_system_state_ties']['states_with_ties']} "
        f"mc_relabel_flips={pyphi_audit['PYPHI_BYZ_03_maximal_complex_ties']['relabel_flips_in_tested']}/{pyphi_audit['PYPHI_BYZ_03_maximal_complex_ties']['tested_examples']} "
        f"p6_fp={pyphi_audit['PYPHI_BYZ_04_precision_near_q1']['p6_false_positive_phi_gt_0']} "
        f"cm_none_max_slowdown={pyphi_audit['PYPHI_BYZ_05_cm_none_and_infer_cm']['max_cm_none_slowdown_x']:.2f}x"
    )
    print("QUICK OK" if args.quick else "FULL OK")


if __name__ == "__main__":
    main()
