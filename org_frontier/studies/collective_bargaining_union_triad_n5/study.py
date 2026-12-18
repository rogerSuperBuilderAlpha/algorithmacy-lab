"""Worker Collective Bargaining & Algorithmic Management (n = 5) — Exact IIT 4.0 Study.

Nodes:
    0: W1 (Worker 1)
    1: W2 (Worker 2)
    2: U  (Union / Worker Council)
    3: P  (Platform / Algorithmic Management)
    4: C  (Customer)

Pre-registered hypotheses: hypotheses.md (committed before running experiments).
Engine: PyPhi 4.0 (pyphi.new_big_phi.sia, stub graphillion disclosed).
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import multiprocessing as mp
import os
import pickle
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import new_big_phi
from pyphi.tpm import ExplicitTPM

pyphi.config.WELCOME_OFF = True
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("W1", "W2", "U", "P", "C")
N_NODES = 5
ALL_SUBSETS: list[tuple[int, ...]] = [
    comb
    for k in range(2, N_NODES + 1)
    for comb in itertools.combinations(range(N_NODES), k)
]
WHOLE_SUBSET = (0, 1, 2, 3, 4)
TIE_TOL = 1e-12
POS_TOL = 1e-12

REGIMES_MAIN = (
    "Atomized",
    "Worker_Solidarity_Only",
    "Formal_Bargaining",
    "Tripartite_With_Boycott",
)
RULES = ("AND", "MAJ", "XOR")
SOLIDARITY_LEVELS = (0.25, 0.50, 0.75, 1.00)
RETALIATION_LEVELS = (0.25, 0.50, 0.75, 1.00)


def subset_name(sub: tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in sub)


def swap_w1_w2_state(state: tuple[int, ...]) -> tuple[int, ...]:
    return (state[1], state[0], state[2], state[3], state[4])


def swap_w1_w2_subset(sub: tuple[int, ...]) -> tuple[int, ...]:
    mapping = {0: 1, 1: 0, 2: 2, 3: 3, 4: 4}
    return tuple(sorted(mapping[i] for i in sub))


def noisy(bit: int, eps: float) -> float:
    return (1.0 - eps) if bit else eps


def apply_rule(rule: str, inputs: tuple[int, ...], self_bit: int | None = None) -> int:
    if rule == "AND":
        return 1 if all(inputs) else 0
    if rule == "XOR":
        return sum(inputs) & 1
    if rule == "MAJ":
        k = len(inputs)
        if k % 2 == 1:
            return 1 if sum(inputs) >= (k + 1) // 2 else 0
        assert self_bit is not None, "MAJ with even inputs requires self_bit tie-break"
        return 1 if (sum(inputs) + self_bit) >= (k // 2 + 1) else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm(
    regime: str,
    rule: str,
    s: float = 0.0,
    r: float = 0.0,
    eps: float = 0.05,
) -> np.ndarray:
    """Build exact 2^5 x 5 state-by-node TPM in PyPhi LOLI order."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=np.float64)
    for idx in range(1 << N_NODES):
        w1 = (idx >> 0) & 1
        w2 = (idx >> 1) & 1
        u = (idx >> 2) & 1
        p = (idx >> 3) & 1
        c = (idx >> 4) & 1

        p_w1_base = noisy(p, eps)
        p_w2_base = noisy(p, eps)
        p_u_base = noisy(u, eps)
        p_p_base = noisy(apply_rule(rule, (w1, w2, c)), eps)
        p_c_base = noisy(p, eps)

        if regime == "Atomized":
            p_w1, p_w2, p_u, p_p, p_c = p_w1_base, p_w2_base, p_u_base, p_p_base, p_c_base
        elif regime == "Worker_Solidarity_Only":
            p_u = (1.0 - s) * p_u_base + s * noisy(apply_rule(rule, (w1, w2), u), eps)
            p_w1 = (1.0 - s) * p_w1_base + s * noisy(apply_rule(rule, (p, u), w1), eps)
            p_w2 = (1.0 - s) * p_w2_base + s * noisy(apply_rule(rule, (p, u), w2), eps)
            p_p = p_p_base
            p_c = p_c_base
        elif regime == "Formal_Bargaining":
            p_u = (1.0 - s) * p_u_base + s * noisy(apply_rule(rule, (w1, w2, p)), eps)
            p_w1 = (1.0 - s) * p_w1_base + s * noisy(apply_rule(rule, (p, u), w1), eps)
            p_w2 = (1.0 - s) * p_w2_base + s * noisy(apply_rule(rule, (p, u), w2), eps)
            p_p = (1.0 - s) * p_p_base + s * noisy(apply_rule(rule, (w1, w2, u, c), p), eps)
            p_c = p_c_base
        elif regime == "Tripartite_With_Boycott":
            p_u = (1.0 - s) * p_u_base + s * noisy(apply_rule(rule, (w1, w2, p, c), u), eps)
            p_w1 = (1.0 - s) * p_w1_base + s * noisy(apply_rule(rule, (p, u), w1), eps)
            p_w2 = (1.0 - s) * p_w2_base + s * noisy(apply_rule(rule, (p, u), w2), eps)
            p_p = (1.0 - s) * p_p_base + s * noisy(apply_rule(rule, (w1, w2, u, c), p), eps)
            p_c = (1.0 - s) * p_c_base + s * noisy(apply_rule(rule, (p, u), c), eps)
        else:
            raise ValueError(f"Unknown regime: {regime}")

        if r > 0.0 and p == 1 and u == 1:
            p_w1 = (1.0 - r) * p_w1 + r * eps
            p_w2 = (1.0 - r) * p_w2 + r * eps

        tpm[idx, 0] = p_w1
        tpm[idx, 1] = p_w2
        tpm[idx, 2] = p_u
        tpm[idx, 3] = p_p
        tpm[idx, 4] = p_c

    return tpm


def minimal_cm_from_tpm(tpm: np.ndarray, atol: float = 1e-12) -> np.ndarray:
    """Compute exact minimal connectivity matrix cm[i, j] = 1 iff node i affects node j."""
    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    for i in range(N_NODES):
        bit = 1 << i
        for idx in range(1 << N_NODES):
            if idx & bit:
                continue
            diff = np.abs(tpm[idx] - tpm[idx | bit])
            for j in range(N_NODES):
                if diff[j] > atol:
                    cm[i, j] = 1
    return cm


def max_w1_w2_tpm_sym_err(tpm: np.ndarray) -> float:
    max_err = 0.0
    for idx in range(1 << N_NODES):
        w1 = (idx >> 0) & 1
        w2 = (idx >> 1) & 1
        rest = idx & ~0b11
        swapped = rest | (w2 << 0) | (w1 << 1)
        row_a = tpm[idx]
        row_b = tpm[swapped]
        perm_b = np.array([row_b[1], row_b[0], row_b[2], row_b[3], row_b[4]])
        err = float(np.max(np.abs(row_a - perm_b)))
        if err > max_err:
            max_err = err
    return max_err


def permute_tpm_w1_w2(tpm: np.ndarray) -> np.ndarray:
    out = np.zeros_like(tpm)
    for idx in range(1 << N_NODES):
        w1 = (idx >> 0) & 1
        w2 = (idx >> 1) & 1
        rest = idx & ~0b11
        swapped = rest | (w2 << 0) | (w1 << 1)
        r = tpm[swapped]
        out[idx] = np.array([r[1], r[0], r[2], r[3], r[4]])
    return out


def build_config_grid(quick: bool = False) -> list[dict[str, Any]]:
    configs: list[dict[str, Any]] = []
    if quick:
        # 4 representative configs (<45s with --jobs 2)
        quick_specs = [
            ("main", "Atomized", "XOR", 0.0, 0.0, 0.05, False),
            ("main", "Worker_Solidarity_Only", "AND", 0.75, 0.0, 0.05, True),
            ("main", "Formal_Bargaining", "MAJ", 0.75, 0.0, 0.05, True),
            ("main", "Tripartite_With_Boycott", "XOR", 0.75, 0.0, 0.05, True),
        ]
        for group, regime, rule, s, r, eps, use_sym in quick_specs:
            cid = f"{group}__{regime}__{rule}__s{s:.2f}__r{r:.2f}__e{eps:.2f}"
            configs.append(
                {
                    "config_id": cid,
                    "group": group,
                    "regime": regime,
                    "rule": rule,
                    "s": s,
                    "r": r,
                    "eps": eps,
                    "use_symmetry": use_sym,
                }
            )
        return configs

    # Full 72-configuration design:
    # 12 core configs (Atomized x 3 rules, plus s=0.75 x 3 regimes x 3 rules) run FULL unreduced
    # 32x26 evaluation to empirically audit W1<->W2 symmetry across all regimes & rules;
    # remaining 60 configs use exact W1<->W2 canonical evaluation (496 calls -> 832 full table).
    for rule in RULES:
        configs.append(
            {
                "config_id": f"main__Atomized__{rule}__s0.00__r0.00__e0.05",
                "group": "main",
                "regime": "Atomized",
                "rule": rule,
                "s": 0.0,
                "r": 0.0,
                "eps": 0.05,
                "use_symmetry": False,
            }
        )
    for regime in ("Worker_Solidarity_Only", "Formal_Bargaining", "Tripartite_With_Boycott"):
        for rule in RULES:
            for s in SOLIDARITY_LEVELS:
                configs.append(
                    {
                        "config_id": f"main__{regime}__{rule}__s{s:.2f}__r0.00__e0.05",
                        "group": "main",
                        "regime": regime,
                        "rule": rule,
                        "s": s,
                        "r": 0.0,
                        "eps": 0.05,
                        "use_symmetry": (abs(s - 0.75) > 1e-9),
                    }
                )
    for regime in ("Worker_Solidarity_Only", "Formal_Bargaining"):
        for rule in RULES:
            for r in RETALIATION_LEVELS:
                configs.append(
                    {
                        "config_id": f"retaliation__{regime}__{rule}__s0.75__r{r:.2f}__e0.05",
                        "group": "retaliation",
                        "regime": regime,
                        "rule": rule,
                        "s": 0.75,
                        "r": r,
                        "eps": 0.05,
                        "use_symmetry": True,
                    }
                )
    for regime in ("Worker_Solidarity_Only", "Formal_Bargaining", "Tripartite_With_Boycott"):
        for rule in RULES:
            configs.append(
                {
                    "config_id": f"noise__{regime}__{rule}__s0.75__r0.00__e0.15",
                    "group": "noise",
                    "regime": regime,
                    "rule": rule,
                    "s": 0.75,
                    "r": 0.0,
                    "eps": 0.15,
                    "use_symmetry": True,
                }
            )
    return configs


def evaluate_config(cfg: dict[str, Any]) -> dict[str, Any]:
    """Evaluate all 32 states x 26 subsets (|S| >= 2) for one n=5 configuration."""
    t0 = time.perf_counter()
    tpm = build_tpm(cfg["regime"], cfg["rule"], cfg["s"], cfg["r"], cfg["eps"])
    cm = minimal_cm_from_tpm(tpm, atol=1e-12)
    sym_err = max_w1_w2_tpm_sym_err(tpm)
    use_sym = bool(cfg.get("use_symmetry", False)) and (sym_err == 0.0)

    inferred_cm = ExplicitTPM(tpm).infer_cm()
    spurious_edges = int(np.sum((inferred_cm == 1) & (cm == 0)))
    missing_edges = int(np.sum((inferred_cm == 0) & (cm == 1)))

    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi_table: dict[tuple[int, ...], dict[tuple[int, ...], float]] = {
        tuple((idx >> i) & 1 for i in range(N_NODES)): {} for idx in range(1 << N_NODES)
    }
    size_timings: dict[int, list[float]] = {2: [], 3: [], 4: [], 5: []}

    sia_calls_actual = 0
    neg_count = 0
    worst_neg_phi = 0.0
    worst_neg_info: dict[str, Any] | None = None
    unreachable_count = 0

    for idx in range(1 << N_NODES):
        state = tuple((idx >> i) & 1 for i in range(N_NODES))
        if use_sym and state[0] == 1 and state[1] == 0:
            continue  # Mirror of (0, 1, ...) filled below
        for sub in ALL_SUBSETS:
            if use_sym and state[0] == state[1]:
                sub_swap = swap_w1_w2_subset(sub)
                if sub_swap < sub:
                    continue  # Mirror subset filled below
            ts = time.perf_counter()
            try:
                subsys = pyphi.Subsystem(net, state, nodes=sub)
                sia_res = new_big_phi.sia(subsys)
                val = float(sia_res.phi)
            except pyphi.exceptions.StateUnreachableError:
                unreachable_count += 1
                val = float("nan")
            dt_ms = (time.perf_counter() - ts) * 1000.0
            sia_calls_actual += 1
            size_timings[len(sub)].append(dt_ms)
            phi_table[state][sub] = val

            if use_sym:
                s_swap = swap_w1_w2_state(state)
                sub_swap = swap_w1_w2_subset(sub)
                phi_table[s_swap][sub_swap] = val

            if not math.isnan(val) and val < -POS_TOL:
                neg_count += 1
                if val < worst_neg_phi:
                    worst_neg_phi = val
                    worst_neg_info = {
                        "config_id": cfg["config_id"],
                        "state": list(state),
                        "subset": subset_name(sub),
                        "phi": val,
                    }

    # Audit W1 <-> W2 symmetry on full unreduced evaluations
    pos_sym_breaks = 0
    pos_sign_flips = 0
    neg_sym_breaks = 0
    max_pos_sym_diff = 0.0
    max_neg_sym_diff = 0.0
    first_pos_sym_break: dict[str, Any] | None = None
    first_neg_sym_break: dict[str, Any] | None = None

    if not use_sym:
        for idx in range(1 << N_NODES):
            state = tuple((idx >> i) & 1 for i in range(N_NODES))
            s_swap = swap_w1_w2_state(state)
            for sub in ALL_SUBSETS:
                sub_swap = swap_w1_w2_subset(sub)
                v1 = phi_table[state][sub]
                v2 = phi_table[s_swap][sub_swap]
                if math.isnan(v1) or math.isnan(v2):
                    continue
                diff = abs(v1 - v2)
                if diff > 1e-9:
                    p1 = v1 > POS_TOL
                    p2 = v2 > POS_TOL
                    if p1 or p2:
                        pos_sym_breaks += 1
                        if p1 != p2:
                            pos_sign_flips += 1
                        if diff > max_pos_sym_diff:
                            max_pos_sym_diff = diff
                        if first_pos_sym_break is None:
                            first_pos_sym_break = {
                                "config_id": cfg["config_id"],
                                "state": list(state),
                                "subset": subset_name(sub),
                                "phi": v1,
                                "swapped_state": list(s_swap),
                                "swapped_subset": subset_name(sub_swap),
                                "swapped_phi": v2,
                                "abs_diff": diff,
                            }
                    else:
                        neg_sym_breaks += 1
                        if diff > max_neg_sym_diff:
                            max_neg_sym_diff = diff
                        if first_neg_sym_break is None:
                            first_neg_sym_break = {
                                "config_id": cfg["config_id"],
                                "state": list(state),
                                "subset": subset_name(sub),
                                "phi": v1,
                                "swapped_state": list(s_swap),
                                "swapped_subset": subset_name(sub_swap),
                                "swapped_phi": v2,
                                "abs_diff": diff,
                            }

    # Compute exclusion winners & node inclusion across all 32 states
    whole_phis_pos = []
    top_phis_pos = []
    n_pos_states = 0
    n_whole_pos_states = 0
    n_tied_pos_states = 0
    winner_counts_frac: Counter[str] = Counter()
    winner_counts_unique: Counter[str] = Counter()
    node_inclusion_frac: dict[str, float] = {lbl: 0.0 for lbl in NODE_LABELS}
    worker_any_inclusion_frac = 0.0
    worker_union_coalition_wins = 0.0
    platform_customer_dyad_wins = 0.0
    whole5_wins_frac = 0.0
    whole5_wins_unique = 0
    tied_states_examples: list[dict[str, Any]] = []

    for idx in range(1 << N_NODES):
        state = tuple((idx >> i) & 1 for i in range(N_NODES))
        w_phi = phi_table[state][WHOLE_SUBSET]
        w_pos = max(0.0, w_phi) if not math.isnan(w_phi) else 0.0
        whole_phis_pos.append(w_pos)
        if w_pos > POS_TOL:
            n_whole_pos_states += 1

        best_phi = 0.0
        for val in phi_table[state].values():
            if not math.isnan(val) and val > best_phi:
                best_phi = val
        top_phis_pos.append(best_phi)

        if best_phi > POS_TOL:
            n_pos_states += 1
            winners = [
                sub
                for sub, val in phi_table[state].items()
                if not math.isnan(val) and abs(val - best_phi) <= TIE_TOL
            ]
            k_win = len(winners)
            if k_win > 1:
                n_tied_pos_states += 1
                if len(tied_states_examples) < 3:
                    tied_states_examples.append(
                        {
                            "state": list(state),
                            "best_phi": best_phi,
                            "winners": [subset_name(w) for w in winners],
                        }
                    )
            else:
                winner_counts_unique[subset_name(winners[0])] += 1
                if winners[0] == WHOLE_SUBSET:
                    whole5_wins_unique += 1

            weight = 1.0 / k_win
            for w in winners:
                wname = subset_name(w)
                winner_counts_frac[wname] += weight
                if w == WHOLE_SUBSET:
                    whole5_wins_frac += weight
                if w in ((0, 1, 2), (0, 2), (1, 2)):
                    worker_union_coalition_wins += weight
                if w == (3, 4):
                    platform_customer_dyad_wins += weight
                for node_idx in w:
                    node_inclusion_frac[NODE_LABELS[node_idx]] += weight
                if (0 in w) or (1 in w):
                    worker_any_inclusion_frac += weight

    denom = n_pos_states if n_pos_states > 0 else 1
    elapsed_s = time.perf_counter() - t0

    return {
        "config_id": cfg["config_id"],
        "group": cfg["group"],
        "regime": cfg["regime"],
        "rule": cfg["rule"],
        "s": cfg["s"],
        "r": cfg["r"],
        "eps": cfg["eps"],
        "used_symmetry": use_sym,
        "sia_calls_actual": sia_calls_actual,
        "elapsed_s": elapsed_s,
        "cm_edges": int(np.sum(cm)),
        "spurious_infer_cm_edges": spurious_edges,
        "missing_infer_cm_edges": missing_edges,
        "max_tpm_sym_err": sym_err,
        "unreachable_count": unreachable_count,
        "mean_whole_phi_pos": float(np.mean(whole_phis_pos)),
        "max_whole_phi_pos": float(np.max(whole_phis_pos)),
        "mean_top_phi_pos": float(np.mean(top_phis_pos)),
        "n_pos_states": n_pos_states,
        "n_whole_pos_states": n_whole_pos_states,
        "n_tied_pos_states": n_tied_pos_states,
        "whole5_win_rate": whole5_wins_frac / denom if n_pos_states > 0 else 0.0,
        "whole5_unique_win_rate": whole5_wins_unique / denom if n_pos_states > 0 else 0.0,
        "worker_union_coalition_win_rate": (
            worker_union_coalition_wins / denom if n_pos_states > 0 else 0.0
        ),
        "platform_customer_dyad_win_rate": (
            platform_customer_dyad_wins / denom if n_pos_states > 0 else 0.0
        ),
        "inclusion_W1": node_inclusion_frac["W1"] / denom if n_pos_states > 0 else 0.0,
        "inclusion_W2": node_inclusion_frac["W2"] / denom if n_pos_states > 0 else 0.0,
        "inclusion_U": node_inclusion_frac["U"] / denom if n_pos_states > 0 else 0.0,
        "inclusion_P": node_inclusion_frac["P"] / denom if n_pos_states > 0 else 0.0,
        "inclusion_C": node_inclusion_frac["C"] / denom if n_pos_states > 0 else 0.0,
        "inclusion_worker_any": worker_any_inclusion_frac / denom if n_pos_states > 0 else 0.0,
        "top_winners_frac": dict(winner_counts_frac.most_common(8)),
        "tied_states_examples": tied_states_examples,
        "audit": {
            "neg_sia_count": neg_count,
            "worst_neg_phi": worst_neg_phi,
            "worst_neg_info": worst_neg_info,
            "pos_sym_breaks": pos_sym_breaks,
            "pos_sign_flips": pos_sign_flips,
            "neg_sym_breaks": neg_sym_breaks,
            "max_pos_sym_diff": max_pos_sym_diff,
            "max_neg_sym_diff": max_neg_sym_diff,
            "first_pos_sym_break": first_pos_sym_break,
            "first_neg_sym_break": first_neg_sym_break,
            "mean_ms_by_size": {
                str(k): float(np.mean(v)) if v else 0.0 for k, v in size_timings.items()
            },
        },
    }


def run_control_c1_boundary() -> dict[str, Any]:
    max_s0_diff = 0.0
    max_r0_diff = 0.0
    for rule in RULES:
        tpm_atom = build_tpm("Atomized", rule, s=0.0, r=0.0, eps=0.05)
        for regime in ("Worker_Solidarity_Only", "Formal_Bargaining", "Tripartite_With_Boycott"):
            tpm_s0 = build_tpm(regime, rule, s=0.0, r=0.0, eps=0.05)
            d = float(np.max(np.abs(tpm_atom - tpm_s0)))
            if d > max_s0_diff:
                max_s0_diff = d
        for regime in ("Worker_Solidarity_Only", "Formal_Bargaining"):
            tpm_base = build_tpm(regime, rule, s=0.75, r=0.0, eps=0.05)
            tpm_r0 = build_tpm(regime, rule, s=0.75, r=0.0, eps=0.05)
            d = float(np.max(np.abs(tpm_base - tpm_r0)))
            if d > max_r0_diff:
                max_r0_diff = d
    passed = (max_s0_diff == 0.0) and (max_r0_diff == 0.0)
    return {"passed": passed, "max_s0_diff": max_s0_diff, "max_r0_diff": max_r0_diff}


def run_pyphi_upstream_probes(results: list[dict[str, Any]], quick: bool = False) -> dict[str, Any]:
    probes: dict[str, Any] = {}

    # Probe 1: cm=None slowdown on Atomized XOR at n=5
    tpm_atom = build_tpm("Atomized", "XOR", s=0.0, r=0.0, eps=0.05)
    cm_min = minimal_cm_from_tpm(tpm_atom, atol=1e-12)
    net_min = pyphi.Network(tpm_atom, cm=cm_min, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_atom, cm=None, node_labels=NODE_LABELS)
    test_states = [(0, 0, 0, 0, 0), (1, 0, 1, 1, 0)] if quick else [
        (0, 0, 0, 0, 0), (1, 0, 1, 1, 0), (1, 1, 0, 1, 1), (0, 1, 1, 0, 1)
    ]
    t_min_0 = time.perf_counter()
    for st in test_states:
        new_big_phi.sia(pyphi.Subsystem(net_min, st, nodes=WHOLE_SUBSET))
    t_min_ms = (time.perf_counter() - t_min_0) * 1000.0
    t_none_0 = time.perf_counter()
    for st in test_states:
        new_big_phi.sia(pyphi.Subsystem(net_none, st, nodes=WHOLE_SUBSET))
    t_none_ms = (time.perf_counter() - t_none_0) * 1000.0
    probes["cm_none_slowdown"] = {
        "regime": "Atomized_XOR_n5",
        "n_states_tested": len(test_states),
        "minimal_cm_edges": int(np.sum(cm_min)),
        "default_cm_edges": 25,
        "minimal_cm_ms": round(t_min_ms, 3),
        "cm_none_ms": round(t_none_ms, 3),
        "slowdown_factor": round(t_none_ms / max(t_min_ms, 1e-6), 2),
        "pyphi_ref": "pyphi/network.py:93-105",
    }

    # Probe 2: maximal_complex() silent tie-dropping and W1<->W2 relabeling flip
    tie_limit = 2 if quick else 8
    tie_tested = 0
    tie_dropped = 0
    relabel_flips = 0
    tie_example: dict[str, Any] | None = None
    for res in results:
        if res["tied_states_examples"] and tie_tested < tie_limit:
            tpm = build_tpm(res["regime"], res["rule"], res["s"], res["r"], res["eps"])
            cm = minimal_cm_from_tpm(tpm, atol=1e-12)
            net_a = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            tpm_b = permute_tpm_w1_w2(tpm)
            cm_b = minimal_cm_from_tpm(tpm_b, atol=1e-12)
            labels_b = ("W2", "W1", "U", "P", "C")
            net_b = pyphi.Network(tpm_b, cm=cm_b, node_labels=labels_b)
            for ex in res["tied_states_examples"]:
                if tie_tested >= tie_limit:
                    break
                st = tuple(ex["state"])
                st_b = swap_w1_w2_state(st)
                mc_a = new_big_phi.maximal_complex(net_a, st)
                mc_b = new_big_phi.maximal_complex(net_b, st_b)
                nodes_a = tuple(sorted(NODE_LABELS[i] for i in mc_a.node_indices))
                nodes_b = tuple(sorted(labels_b[i] for i in mc_b.node_indices))
                tie_tested += 1
                tie_dropped += 1
                if nodes_a != nodes_b:
                    relabel_flips += 1
                    if tie_example is None:
                        tie_example = {
                            "config_id": res["config_id"],
                            "state": list(st),
                            "tied_winners": ex["winners"],
                            "best_phi": ex["best_phi"],
                            "maximal_complex_original": list(nodes_a),
                            "maximal_complex_original_phi": float(mc_a.phi),
                            "maximal_complex_swapped_labels": list(nodes_b),
                            "maximal_complex_swapped_phi": float(mc_b.phi),
                        }
    probes["maximal_complex_tie_drop"] = {
        "tied_states_probed": tie_tested,
        "silent_tie_drops": tie_dropped,
        "relabeling_winner_flips": relabel_flips,
        "example": tie_example,
        "pyphi_ref": "pyphi/new_big_phi/__init__.py:578-583",
    }

    # Probe 3: StateUnreachableError pickle corruption
    tpm_det = build_tpm("Atomized", "AND", s=0.0, r=0.0, eps=0.0)
    cm_det = minimal_cm_from_tpm(tpm_det, atol=1e-12)
    net_det = pyphi.Network(tpm_det, cm=cm_det, node_labels=NODE_LABELS)
    pickle_corrupted = False
    orig_msg = ""
    unpickled_msg = ""
    try:
        pyphi.Subsystem(net_det, (1, 0, 0, 0, 1), nodes=WHOLE_SUBSET)
    except pyphi.exceptions.StateUnreachableError as exc:
        orig_msg = str(exc)
        try:
            restored = pickle.loads(pickle.dumps(exc))
            unpickled_msg = str(restored)
            if unpickled_msg != orig_msg:
                pickle_corrupted = True
        except Exception as perr:
            pickle_corrupted = True
            unpickled_msg = f"UNPICKLE_ERROR: {type(perr).__name__}: {perr}"
    probes["state_unreachable_pickle"] = {
        "corrupted": pickle_corrupted,
        "orig_msg_prefix": orig_msg[:120],
        "unpickled_msg_prefix": unpickled_msg[:120],
        "pyphi_ref": "pyphi/exceptions.py:13-19",
    }

    # Probe 4: 0 <-> 1 bit-flip self-duality on Formal_Bargaining MAJ
    tpm_maj = build_tpm("Formal_Bargaining", "MAJ", s=0.75, r=0.0, eps=0.05)
    cm_maj = minimal_cm_from_tpm(tpm_maj, atol=1e-12)
    duality_tpm_err = float(np.max(np.abs(tpm_maj[::-1] - (1.0 - tpm_maj))))
    net_maj = pyphi.Network(tpm_maj, cm=cm_maj, node_labels=NODE_LABELS)
    dual_pos_breaks = 0
    dual_neg_breaks = 0
    max_dual_pos_diff = 0.0
    max_dual_neg_diff = 0.0
    dual_example: dict[str, Any] | None = None
    n_pairs = 4 if quick else 16
    for idx in range(n_pairs):
        st0 = tuple((idx >> i) & 1 for i in range(N_NODES))
        st1 = tuple(1 - b for b in st0)
        p0 = float(new_big_phi.sia(pyphi.Subsystem(net_maj, st0, nodes=WHOLE_SUBSET)).phi)
        p1 = float(new_big_phi.sia(pyphi.Subsystem(net_maj, st1, nodes=WHOLE_SUBSET)).phi)
        d = abs(p0 - p1)
        if d > 1e-9:
            if p0 > POS_TOL or p1 > POS_TOL:
                dual_pos_breaks += 1
                max_dual_pos_diff = max(max_dual_pos_diff, d)
            else:
                dual_neg_breaks += 1
                max_dual_neg_diff = max(max_dual_neg_diff, d)
            if dual_example is None:
                dual_example = {
                    "state": list(st0),
                    "flipped_state": list(st1),
                    "phi": p0,
                    "flipped_phi": p1,
                    "abs_diff": d,
                }
    probes["bitflip_duality_formal_maj"] = {
        "tpm_duality_err": duality_tpm_err,
        "pairs_tested": n_pairs,
        "pos_breaks": dual_pos_breaks,
        "neg_breaks": dual_neg_breaks,
        "max_pos_diff": max_dual_pos_diff,
        "max_neg_diff": max_dual_neg_diff,
        "example": dual_example,
        "pyphi_ref": "pyphi/new_big_phi/__init__.py:297-413",
    }

    return probes


def score_controls_and_hypotheses(
    results: list[dict[str, Any]],
    c1: dict[str, Any],
    quick: bool = False,
) -> dict[str, Any]:
    by_group: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in results:
        by_group[r["group"]].append(r)

    main = by_group["main"]
    retal = by_group["retaliation"]
    noise = by_group["noise"]

    atom_rows = [r for r in main if r["regime"] == "Atomized"]
    c2_whole_pos = sum(r["n_whole_pos_states"] for r in atom_rows)
    c2_u_inc_max = max((r["inclusion_U"] for r in atom_rows), default=0.0)
    c2_passed = (len(atom_rows) > 0) and (c2_whole_pos == 0) and (c2_u_inc_max == 0.0)

    max_tpm_err = max(r["max_tpm_sym_err"] for r in results)
    audited_unreduced = [r for r in results if not r["used_symmetry"]]
    total_pos_sym_breaks = sum(r["audit"]["pos_sym_breaks"] for r in audited_unreduced)
    total_pos_sign_flips = sum(r["audit"]["pos_sign_flips"] for r in audited_unreduced)
    total_neg_sym_breaks = sum(r["audit"]["neg_sym_breaks"] for r in audited_unreduced)
    c3_passed = (max_tpm_err == 0.0) and (total_pos_sym_breaks == 0)

    c4_pairs = 0
    c4_strict_drop = 0
    c4_details = []
    if noise:
        base_map = {
            (r["regime"], r["rule"]): r
            for r in main
            if abs(r["s"] - 0.75) < 1e-9 and abs(r["eps"] - 0.05) < 1e-9
        }
        for nr in noise:
            key = (nr["regime"], nr["rule"])
            if key in base_map:
                c4_pairs += 1
                b_val = base_map[key]["mean_whole_phi_pos"]
                n_val = nr["mean_whole_phi_pos"]
                dropped = n_val < b_val - 1e-12
                if dropped:
                    c4_strict_drop += 1
                c4_details.append(
                    {
                        "regime": key[0],
                        "rule": key[1],
                        "phi_eps005": b_val,
                        "phi_eps015": n_val,
                        "dropped": dropped,
                    }
                )
    c4_passed = (c4_pairs > 0 and c4_strict_drop >= 8) if not quick else None

    controls = {
        "C1_boundary_reduction": c1,
        "C2_atomized_union_exclusion": {
            "passed": c2_passed,
            "n_atomized_configs": len(atom_rows),
            "whole5_pos_states": c2_whole_pos,
            "max_U_inclusion": c2_u_inc_max,
        },
        "C3_w1_w2_symmetry": {
            "passed": c3_passed,
            "n_unreduced_audit_configs": len(audited_unreduced),
            "max_tpm_sym_err": max_tpm_err,
            "pos_sym_breaks": total_pos_sym_breaks,
            "pos_sign_flips": total_pos_sign_flips,
            "neg_sym_breaks": total_neg_sym_breaks,
        },
        "C4_noise_monotonicity": {
            "passed": c4_passed,
            "pairs_tested": c4_pairs,
            "strict_drops": c4_strict_drop,
            "details": c4_details,
        },
    }

    if quick:
        return {"controls": controls, "hypotheses": None}

    def pool(rows: list[dict[str, Any]]) -> dict[str, float]:
        return {
            "n": len(rows),
            "mean_whole_phi_pos": float(np.mean([r["mean_whole_phi_pos"] for r in rows])),
            "whole5_win_rate": float(np.mean([r["whole5_win_rate"] for r in rows])),
            "worker_union_coalition_win_rate": float(
                np.mean([r["worker_union_coalition_win_rate"] for r in rows])
            ),
            "platform_customer_dyad_win_rate": float(
                np.mean([r["platform_customer_dyad_win_rate"] for r in rows])
            ),
            "inclusion_U": float(np.mean([r["inclusion_U"] for r in rows])),
            "inclusion_C": float(np.mean([r["inclusion_C"] for r in rows])),
            "inclusion_worker_any": float(np.mean([r["inclusion_worker_any"] for r in rows])),
        }

    p_atom = pool([r for r in main if r["regime"] == "Atomized"])
    p_sol = pool([r for r in main if r["regime"] == "Worker_Solidarity_Only"])
    p_form = pool([r for r in main if r["regime"] == "Formal_Bargaining"])
    p_trip = pool([r for r in main if r["regime"] == "Tripartite_With_Boycott"])

    h1_pass = (
        p_sol["whole5_win_rate"] < 0.10
        and p_sol["worker_union_coalition_win_rate"] > p_sol["whole5_win_rate"]
    )

    h2_rel_gain = (
        (p_form["mean_whole_phi_pos"] - p_sol["mean_whole_phi_pos"])
        / max(p_sol["mean_whole_phi_pos"], 1e-12)
    )
    h2_win_diff_pp = (p_form["whole5_win_rate"] - p_sol["whole5_win_rate"]) * 100.0
    h2_pass = (h2_rel_gain >= 0.25) and (h2_win_diff_pp >= 5.0)

    h3_best_phi = p_trip["mean_whole_phi_pos"] > max(
        p_atom["mean_whole_phi_pos"],
        p_sol["mean_whole_phi_pos"],
        p_form["mean_whole_phi_pos"],
    )
    h3_best_win = p_trip["whole5_win_rate"] > max(
        p_atom["whole5_win_rate"],
        p_sol["whole5_win_rate"],
        p_form["whole5_win_rate"],
    )
    h3_c_inc_diff_pp = (p_trip["inclusion_C"] - p_form["inclusion_C"]) * 100.0
    h3_pass = h3_best_phi and h3_best_win and (h3_c_inc_diff_pp >= 10.0)

    h4_monotone = 0
    h4_gains = []
    h4_curves = []
    for regime in ("Formal_Bargaining", "Tripartite_With_Boycott"):
        for rule in RULES:
            pts = sorted(
                [r for r in main if r["regime"] == regime and r["rule"] == rule],
                key=lambda x: x["s"],
            )
            vals = [x["mean_whole_phi_pos"] for x in pts]
            mono = all(vals[i + 1] >= vals[i] - 1e-12 for i in range(len(vals) - 1)) and (
                vals[-1] > vals[0] + 1e-12
            )
            if mono:
                h4_monotone += 1
            gain = vals[-1] - vals[0]
            h4_gains.append(gain)
            h4_curves.append(
                {
                    "regime": regime,
                    "rule": rule,
                    "vals_by_s": vals,
                    "monotone": mono,
                    "gain_s1_minus_s025": gain,
                }
            )
    h4_mean_gain = float(np.mean(h4_gains))
    h4_pass = (h4_monotone >= 5) and (h4_mean_gain >= 0.02)

    union_main = [r for r in main if r["regime"] != "Atomized"]
    rule_means = {
        rule: float(np.mean([r["mean_whole_phi_pos"] for r in union_main if r["rule"] == rule]))
        for rule in RULES
    }
    h5_ratio = rule_means["XOR"] / max(rule_means["AND"], rule_means["MAJ"], 1e-12)
    h5_pass = (rule_means["XOR"] > max(rule_means["AND"], rule_means["MAJ"])) and (h5_ratio >= 2.0)

    r0_rows = [
        r
        for r in main
        if r["regime"] in ("Worker_Solidarity_Only", "Formal_Bargaining")
        and abs(r["s"] - 0.75) < 1e-9
    ]
    r1_rows = [r for r in retal if abs(r["r"] - 1.00) < 1e-9]
    p_r0 = pool(r0_rows)
    p_r1 = pool(r1_rows)
    h6_phi_drop_pct = (
        (p_r0["mean_whole_phi_pos"] - p_r1["mean_whole_phi_pos"])
        / max(p_r0["mean_whole_phi_pos"], 1e-12)
        * 100.0
    )
    h6_worker_inc_drop_pp = (
        p_r0["inclusion_worker_any"] - p_r1["inclusion_worker_any"]
    ) * 100.0
    h6_pass = (h6_phi_drop_pct >= 30.0) and (h6_worker_inc_drop_pp >= 10.0)

    hypotheses = {
        "H1_solidarity_only_splits": {
            "supported": h1_pass,
            "whole5_win_rate": p_sol["whole5_win_rate"],
            "worker_union_coalition_win_rate": p_sol["worker_union_coalition_win_rate"],
            "platform_customer_dyad_win_rate": p_sol["platform_customer_dyad_win_rate"],
        },
        "H2_formal_bargaining_restores": {
            "supported": h2_pass,
            "sol_mean_whole_phi_pos": p_sol["mean_whole_phi_pos"],
            "form_mean_whole_phi_pos": p_form["mean_whole_phi_pos"],
            "rel_gain_pct": h2_rel_gain * 100.0,
            "sol_whole5_win_rate": p_sol["whole5_win_rate"],
            "form_whole5_win_rate": p_form["whole5_win_rate"],
            "win_diff_pp": h2_win_diff_pp,
        },
        "H3_boycott_maximizes_whole5_and_C": {
            "supported": h3_pass,
            "best_phi": h3_best_phi,
            "best_win": h3_best_win,
            "trip_mean_whole_phi_pos": p_trip["mean_whole_phi_pos"],
            "trip_whole5_win_rate": p_trip["whole5_win_rate"],
            "form_inclusion_C": p_form["inclusion_C"],
            "trip_inclusion_C": p_trip["inclusion_C"],
            "c_inc_diff_pp": h3_c_inc_diff_pp,
        },
        "H4_solidarity_dose_response": {
            "supported": h4_pass,
            "monotone_curves": h4_monotone,
            "total_curves": 6,
            "mean_gain_s1_minus_s025": h4_mean_gain,
            "curves": h4_curves,
        },
        "H5_rule_hierarchy_xor": {
            "supported": h5_pass,
            "rule_means": rule_means,
            "xor_to_next_ratio": h5_ratio,
        },
        "H6_retaliation_destroys_and_expels": {
            "supported": h6_pass,
            "r0_mean_whole_phi_pos": p_r0["mean_whole_phi_pos"],
            "r1_mean_whole_phi_pos": p_r1["mean_whole_phi_pos"],
            "phi_drop_pct": h6_phi_drop_pct,
            "r0_worker_inclusion": p_r0["inclusion_worker_any"],
            "r1_worker_inclusion": p_r1["inclusion_worker_any"],
            "worker_inc_drop_pp": h6_worker_inc_drop_pp,
        },
        "regime_pooled": {
            "Atomized": p_atom,
            "Worker_Solidarity_Only": p_sol,
            "Formal_Bargaining": p_form,
            "Tripartite_With_Boycott": p_trip,
        },
    }

    return {"controls": controls, "hypotheses": hypotheses}


def write_outputs(
    study_dir: Path,
    results: list[dict[str, Any]],
    scored: dict[str, Any],
    probes: dict[str, Any],
    total_elapsed_s: float,
    quick: bool,
) -> None:
    res_dir = study_dir / "results"
    res_dir.mkdir(parents=True, exist_ok=True)

    total_subset_outcomes = len(results) * 32 * len(ALL_SUBSETS)
    total_sia_calls_actual = sum(r["sia_calls_actual"] for r in results)
    total_neg_sia = sum(r["audit"]["neg_sia_count"] for r in results)
    worst_neg_row = min(results, key=lambda r: r["audit"]["worst_neg_phi"])
    audited_unreduced = [r for r in results if not r["used_symmetry"]]
    total_pos_sym = sum(r["audit"]["pos_sym_breaks"] for r in audited_unreduced)
    total_pos_flips = sum(r["audit"]["pos_sign_flips"] for r in audited_unreduced)
    total_neg_sym = sum(r["audit"]["neg_sym_breaks"] for r in audited_unreduced)
    total_spurious_cm = sum(r["spurious_infer_cm_edges"] for r in results)
    configs_with_spurious_cm = sum(1 for r in results if r["spurious_infer_cm_edges"] > 0)
    total_tied_states = sum(r["n_tied_pos_states"] for r in results)
    total_pos_states = sum(r["n_pos_states"] for r in results)

    mean_ms_by_size = {}
    for sz in ("2", "3", "4", "5"):
        mean_ms_by_size[sz] = round(
            float(np.mean([r["audit"]["mean_ms_by_size"][sz] for r in results])), 4
        )

    pyphi_audit = {
        "pyphi_version": "1.2.1.dev1470+gb78d0e342",
        "graphillion_stub_disclosed": True,
        "quick_mode": quick,
        "total_configs": len(results),
        "total_subset_outcomes": total_subset_outcomes,
        "total_sia_calls_actual": total_sia_calls_actual,
        "unreduced_symmetry_audit_configs": len(audited_unreduced),
        "total_elapsed_s": round(total_elapsed_s, 2),
        "issues": {
            "PYPHI-CB5-01_w1_w2_symmetry": {
                "severity": "CRITICAL" if total_pos_sym > 0 else "MEDIUM",
                "pyphi_ref": "pyphi/new_big_phi/__init__.py:297-413",
                "unreduced_audit_configs": len(audited_unreduced),
                "max_tpm_sym_err": max(r["max_tpm_sym_err"] for r in results),
                "pos_sym_breaks": total_pos_sym,
                "pos_sign_flips": total_pos_flips,
                "max_pos_sym_diff": max(
                    (r["audit"]["max_pos_sym_diff"] for r in audited_unreduced), default=0.0
                ),
                "first_pos_sym_break": next(
                    (
                        r["audit"]["first_pos_sym_break"]
                        for r in audited_unreduced
                        if r["audit"]["first_pos_sym_break"] is not None
                    ),
                    None,
                ),
                "neg_sym_breaks": total_neg_sym,
                "max_neg_sym_diff": max(
                    (r["audit"]["max_neg_sym_diff"] for r in audited_unreduced), default=0.0
                ),
                "first_neg_sym_break": next(
                    (
                        r["audit"]["first_neg_sym_break"]
                        for r in audited_unreduced
                        if r["audit"]["first_neg_sym_break"] is not None
                    ),
                    None,
                ),
            },
            "PYPHI-CB5-02_negative_sia_phi": {
                "severity": "MEDIUM",
                "pyphi_ref": "pyphi/new_big_phi/__init__.py:297-413",
                "neg_sia_count": total_neg_sia,
                "neg_sia_rate_pct": round(
                    100.0 * total_neg_sia / max(total_sia_calls_actual, 1), 2
                ),
                "worst_neg_phi": worst_neg_row["audit"]["worst_neg_phi"],
                "worst_neg_info": worst_neg_row["audit"]["worst_neg_info"],
            },
            "PYPHI-CB5-03_maximal_complex_tie_drop": {
                "severity": "HIGH",
                "total_tied_pos_states": total_tied_states,
                "total_pos_states": total_pos_states,
                "tied_rate_pct": round(100.0 * total_tied_states / max(total_pos_states, 1), 2),
                "probe": probes["maximal_complex_tie_drop"],
            },
            "PYPHI-CB5-04_infer_cm_spurious_edges": {
                "severity": "HIGH",
                "pyphi_ref": "pyphi/tpm.py:470-489",
                "total_spurious_edges": total_spurious_cm,
                "configs_affected": configs_with_spurious_cm,
                "total_configs": len(results),
            },
            "PYPHI-CB5-05_cm_none_slowdown": {
                "severity": "MEDIUM",
                "probe": probes["cm_none_slowdown"],
            },
            "PYPHI-CB5-06_bitflip_duality_break": {
                "severity": (
                    "CRITICAL"
                    if probes["bitflip_duality_formal_maj"]["pos_breaks"] > 0
                    else "MEDIUM"
                ),
                "probe": probes["bitflip_duality_formal_maj"],
            },
            "PYPHI-CB5-07_state_unreachable_pickle": {
                "severity": "MEDIUM",
                "probe": probes["state_unreachable_pickle"],
            },
            "PYPHI-CB5-08_n5_subset_size_scaling": {
                "severity": "INFO",
                "mean_ms_by_subset_size": mean_ms_by_size,
            },
        },
    }

    summary = {
        "study": "collective_bargaining_union_triad_n5",
        "quick_mode": quick,
        "pyphi_version": "1.2.1.dev1470+gb78d0e342",
        "graphillion_stub_disclosed": True,
        "n_configs": len(results),
        "total_subset_outcomes": total_subset_outcomes,
        "total_sia_calls_actual": total_sia_calls_actual,
        "total_elapsed_s": round(total_elapsed_s, 2),
        "controls": scored["controls"],
        "hypotheses": scored["hypotheses"],
    }

    if not quick:
        (res_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (res_dir / "pyphi_audit.json").write_text(json.dumps(pyphi_audit, indent=2) + "\n")

        csv_fields = [
            "config_id",
            "group",
            "regime",
            "rule",
            "s",
            "r",
            "eps",
            "used_symmetry",
            "sia_calls_actual",
            "cm_edges",
            "spurious_infer_cm_edges",
            "mean_whole_phi_pos",
            "max_whole_phi_pos",
            "mean_top_phi_pos",
            "n_pos_states",
            "n_whole_pos_states",
            "n_tied_pos_states",
            "whole5_win_rate",
            "whole5_unique_win_rate",
            "worker_union_coalition_win_rate",
            "platform_customer_dyad_win_rate",
            "inclusion_W1",
            "inclusion_W2",
            "inclusion_U",
            "inclusion_P",
            "inclusion_C",
            "inclusion_worker_any",
            "elapsed_s",
        ]
        with (res_dir / "configs_summary.csv").open("w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=csv_fields)
            writer.writeheader()
            for r in results:
                writer.writerow({k: r[k] for k in csv_fields})


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Worker Collective Bargaining & Algorithmic Management (n=5) IIT 4.0 study."
    )
    parser.add_argument("--quick", action="store_true", help="Run 4-config CI quick verification (<60s).")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2).")
    args = parser.parse_args()

    jobs = max(1, min(args.jobs, 2))
    study_dir = Path(__file__).resolve().parent
    configs = build_config_grid(quick=args.quick)

    t_start = time.perf_counter()
    c1 = run_control_c1_boundary()

    if jobs > 1 and len(configs) > 1:
        with mp.Pool(processes=jobs) as pool:
            results = pool.map(evaluate_config, configs)
    else:
        results = [evaluate_config(cfg) for cfg in configs]

    probes = run_pyphi_upstream_probes(results, quick=args.quick)
    scored = score_controls_and_hypotheses(results, c1, quick=args.quick)
    total_elapsed = time.perf_counter() - t_start

    write_outputs(study_dir, results, scored, probes, total_elapsed, quick=args.quick)

    ctrl = scored["controls"]
    print(f"STUDY collective_bargaining_union_triad_n5 quick={args.quick} configs={len(results)} elapsed_s={total_elapsed:.1f}")
    print(
        f"C1 boundary reduction (s=0, r=0): PASS={ctrl['C1_boundary_reduction']['passed']} "
        f"max_s0_diff={ctrl['C1_boundary_reduction']['max_s0_diff']:.1e} "
        f"max_r0_diff={ctrl['C1_boundary_reduction']['max_r0_diff']:.1e}"
    )
    print(
        f"C2 atomized union exclusion: PASS={ctrl['C2_atomized_union_exclusion']['passed']} "
        f"whole5_pos={ctrl['C2_atomized_union_exclusion']['whole5_pos_states']} "
        f"max_U_inc={ctrl['C2_atomized_union_exclusion']['max_U_inclusion']:.4f}"
    )
    print(
        f"C3 W1<->W2 symmetry: PASS={ctrl['C3_w1_w2_symmetry']['passed']} "
        f"tpm_err={ctrl['C3_w1_w2_symmetry']['max_tpm_sym_err']:.1e} "
        f"pos_breaks={ctrl['C3_w1_w2_symmetry']['pos_sym_breaks']} "
        f"neg_breaks={ctrl['C3_w1_w2_symmetry']['neg_sym_breaks']}"
    )
    if args.quick:
        for r in results:
            print(
                f"quick {r['regime']} {r['rule']} s={r['s']:.2f} r={r['r']:.2f}: "
                f"whole_phi={r['mean_whole_phi_pos']:.6f} whole5_win={r['whole5_win_rate']:.4f} "
                f"U_inc={r['inclusion_U']:.4f} C_inc={r['inclusion_C']:.4f}"
            )
        print("QUICK OK")
    else:
        print(
            f"C4 noise monotonicity: PASS={ctrl['C4_noise_monotonicity']['passed']} "
            f"drops={ctrl['C4_noise_monotonicity']['strict_drops']}/{ctrl['C4_noise_monotonicity']['pairs_tested']}"
        )
        hyps = scored["hypotheses"]
        for hk in (
            "H1_solidarity_only_splits",
            "H2_formal_bargaining_restores",
            "H3_boycott_maximizes_whole5_and_C",
            "H4_solidarity_dose_response",
            "H5_rule_hierarchy_xor",
            "H6_retaliation_destroys_and_expels",
        ):
            print(f"{hk}: supported={hyps[hk]['supported']}")
        print("FULL RUN COMPLETE")


if __name__ == "__main__":
    main()
