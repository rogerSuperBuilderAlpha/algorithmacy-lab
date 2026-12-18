#!/usr/bin/env python3
"""Regulatory Capture & Compliance Theater (n = 4) — Exact IIT 4.0 Study.

Nodes (ordered 0..3):
  0 = R (Regulator / Supervisory Authority)
  1 = P (Algorithmic Platform / Intermediary)
  2 = W (Worker / Service Provider)
  3 = C (Customer / End User)

Four regulatory architectures across enforcement weight r in [0, 1] and
capture/lobbying weight k in [0, 1]:
  1. ExPost_Transparency      (P -> R reporting only; no binding R -> P sanction)
  2. Bilateral_Rulemaking     (R <-> P binding enforcement; no direct W, C -> R)
  3. Whistleblower_Oversight  (R <-> P binding enforcement + direct W, C -> R)
  4. Revolving_Door_Capture   (R <-> P where P captures R's decision rule with weight k)

Usage:
  python org_frontier/studies/regulatory_sandbox_compliance_trap_n4/run.py --quick
  python org_frontier/studies/regulatory_sandbox_compliance_trap_n4/run.py --jobs 2
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import new_big_phi as nbp
from pyphi.convert import le_index2state
from pyphi.exceptions import StateUnreachableError
from pyphi.tpm import ExplicitTPM

NODE_LABELS = ("R", "P", "W", "C")
ALL_STATES = [tuple(int(b) for b in le_index2state(i, 4)) for i in range(16)]
SUBSETS = [
    sub
    for k in (2, 3, 4)
    for sub in itertools.combinations(range(4), k)
]
SUBSET_NAMES = {sub: "".join(NODE_LABELS[i] for i in sub) for sub in SUBSETS}

ARCHS_MAIN = (
    "ExPost_Transparency",
    "Bilateral_Rulemaking",
    "Whistleblower_Oversight",
)
ALL_ARCHS = ARCHS_MAIN + ("Revolving_Door_Capture",)
RULES = ("AND", "MAJ", "XOR")

R_GRID_MAIN = (0.0, 0.125, 0.25, 0.375, 0.50, 0.625, 0.75, 0.875, 1.0)
R_GRID_CAPTURE = (0.0, 0.25, 0.50, 0.75, 1.0)
K_GRID_CAPTURE = (0.0, 0.25, 0.50, 0.75, 1.0)
EPS_GRID = (0.02, 0.05, 0.10, 0.20, 0.35)
BASELINE_EPS = 0.05
PHI_TOL = 1e-9
NEG_TOL = -1e-12


def g_rule(rule: str, vals: tuple[int, ...]) -> float:
    s = sum(vals)
    m = len(vals)
    if rule == "AND":
        return 1.0 if s == m else 0.0
    if rule == "XOR":
        return float(s % 2)
    if rule == "MAJ":
        if 2 * s > m:
            return 1.0
        if 2 * s < m:
            return 0.0
        return 0.5
    raise ValueError(f"Unknown rule: {rule}")


def eta_eps(p: float, eps: float) -> float:
    return (1.0 - eps) * p + eps * (1.0 - p)


def build_tpm_and_cm(
    arch: str, rule: str, r: float, k: float = 0.0, eps: float = BASELINE_EPS
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 16x4 SBN TPM (PyPhi LOLI order) and exact structural 4x4 CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (R, P, W, C) in enumerate(ALL_STATES):
        g_wc = g_rule(rule, (W, C))
        g_pc = g_rule(rule, (P, C))
        g_pw = g_rule(rule, (P, W))
        g_rp = g_rule(rule, (R, P))
        g_pwc = g_rule(rule, (P, W, C))

        if arch == "ExPost_Transparency":
            p_R = eta_eps((1.0 - r) * R + r * P, eps)
            p_P = eta_eps(g_wc, eps)
        elif arch == "Bilateral_Rulemaking":
            p_R = eta_eps(g_rp, eps)
            p_P = eta_eps((1.0 - r) * g_wc + r * R, eps)
        elif arch == "Whistleblower_Oversight":
            p_R = eta_eps(g_pwc, eps)
            p_P = eta_eps((1.0 - r) * g_wc + r * R, eps)
        elif arch == "Revolving_Door_Capture":
            p_R = eta_eps((1.0 - k) * g_pwc + k * P, eps)
            p_P = eta_eps((1.0 - r) * g_wc + r * R, eps)
        else:
            raise ValueError(f"Unknown arch: {arch}")

        p_W = eta_eps(g_pc, eps)
        p_C = eta_eps(g_pw, eps)
        tpm[idx] = (p_R, p_P, p_W, p_C)

    # Exact structural CM via analytical dependence check (atol=1e-12)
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


def eval_network(task: tuple[str, str, float, float, float]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 subsets for one (arch, rule, r, k, eps) network."""
    arch, rule, r, k, eps = task
    pyphi.config.PARALLEL = False
    pyphi.config.SHORTCIRCUIT_SIA = True
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PROGRESS_BARS = False

    tpm, cm = build_tpm_and_cm(arch, rule, r, k, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    # Audit infer_cm() spurious edges
    inferred_cm = ExplicitTPM(tpm).infer_cm()
    spurious_edges = int(np.sum((inferred_cm == 1) & (cm == 0)))
    missed_edges = int(np.sum((inferred_cm == 0) & (cm == 1)))

    subset_phis = {name: [] for name in SUBSET_NAMES.values()}
    raw_subset_phis = {name: [] for name in SUBSET_NAMES.values()}
    max_phi_per_state = []
    win_shares = {name: 0.0 for name in SUBSET_NAMES.values()}
    unique_wins = {name: 0 for name in SUBSET_NAMES.values()}
    r_incl_sum = 0.0
    wc_joint_incl_sum = 0.0
    n_pos_states = 0
    n_tied_max_states = 0

    # PyPhi audit counters
    n_sia_calls = 0
    n_unreachable = 0
    n_neg_phi = 0
    min_neg_phi = 0.0
    worst_neg_case = None
    n_ss_ties = 0
    ss_tie_examples = []

    # Per-state raw whole/subset phis for W <-> C symmetry check
    state_subset_phi: dict[tuple[int, ...], dict[str, float]] = {}

    for state in ALL_STATES:
        s_phis: dict[str, float] = {}
        for sub in SUBSETS:
            name = SUBSET_NAMES[sub]
            n_sia_calls += 1
            try:
                subsystem = pyphi.Subsystem(net, state, sub)
                res = nbp.sia(subsystem)
                phi_val = float(res.phi)
                # Check system_state ties
                ss = res.system_state
                if ss is not None:
                    c_ties = getattr(ss.cause, "ties", None)
                    e_ties = getattr(ss.effect, "ties", None)
                    n_c = len(c_ties) if c_ties else 1
                    n_e = len(e_ties) if e_ties else 1
                    if n_c * n_e > 1:
                        n_ss_ties += 1
                        if len(ss_tie_examples) < 3:
                            ss_tie_examples.append({
                                "state": list(state),
                                "subset": name,
                                "n_cause_ties": n_c,
                                "n_effect_ties": n_e,
                                "phi": phi_val,
                            })
            except StateUnreachableError:
                n_unreachable += 1
                phi_val = 0.0

            raw_subset_phis[name].append(phi_val)
            subset_phis[name].append(max(0.0, phi_val))
            s_phis[name] = phi_val

            if phi_val < NEG_TOL:
                n_neg_phi += 1
                if phi_val < min_neg_phi:
                    min_neg_phi = phi_val
                    worst_neg_case = {
                        "arch": arch,
                        "rule": rule,
                        "r": r,
                        "k": k,
                        "eps": eps,
                        "state": list(state),
                        "subset": name,
                        "phi": phi_val,
                    }

        state_subset_phi[state] = s_phis
        best_phi = max(s_phis.values())
        max_phi_per_state.append(max(0.0, best_phi))

        if best_phi > PHI_TOL:
            n_pos_states += 1
            winners = [nm for nm, v in s_phis.items() if abs(v - best_phi) <= PHI_TOL]
            if len(winners) > 1:
                n_tied_max_states += 1
            else:
                unique_wins[winners[0]] += 1
            share = 1.0 / len(winners)
            for w in winners:
                win_shares[w] += share
                if "R" in w:
                    r_incl_sum += share
                if "W" in w and "C" in w:
                    wc_joint_incl_sum += share

    # Exact W <-> C permutation symmetry check across all 16 states and all 11 subsets
    def swap_wc_state(st: tuple[int, ...]) -> tuple[int, ...]:
        return (st[0], st[1], st[3], st[2])

    def swap_wc_name(nm: str) -> str:
        mapped = sorted(
            ("C" if ch == "W" else ("W" if ch == "C" else ch) for ch in nm),
            key=lambda ch: NODE_LABELS.index(ch),
        )
        return "".join(mapped)

    sym_breaks_pos = 0
    sym_breaks_nonpos = 0
    max_sym_diff_pos = 0.0
    max_sym_diff_nonpos = 0.0
    worst_sym_pos_case = None
    worst_sym_nonpos_case = None

    for st in ALL_STATES:
        st_p = swap_wc_state(st)
        for name in SUBSET_NAMES.values():
            name_p = swap_wc_name(name)
            v1 = state_subset_phi[st][name]
            v2 = state_subset_phi[st_p][name_p]
            diff = abs(v1 - v2)
            if v1 > PHI_TOL or v2 > PHI_TOL:
                if diff > PHI_TOL:
                    sym_breaks_pos += 1
                    if diff > max_sym_diff_pos:
                        max_sym_diff_pos = diff
                        worst_sym_pos_case = {
                            "arch": arch, "rule": rule, "r": r, "k": k, "eps": eps,
                            "state": list(st), "subset": name, "phi": v1,
                            "perm_state": list(st_p), "perm_subset": name_p, "perm_phi": v2,
                            "diff": diff,
                        }
            else:
                if diff > PHI_TOL:
                    sym_breaks_nonpos += 1
                    if diff > max_sym_diff_nonpos:
                        max_sym_diff_nonpos = diff
                        worst_sym_nonpos_case = {
                            "arch": arch, "rule": rule, "r": r, "k": k, "eps": eps,
                            "state": list(st), "subset": name, "phi": v1,
                            "perm_state": list(st_p), "perm_subset": name_p, "perm_phi": v2,
                            "diff": diff,
                        }

    denom = float(n_pos_states) if n_pos_states > 0 else 1.0
    return {
        "arch": arch,
        "rule": rule,
        "r": r,
        "k": k,
        "eps": eps,
        "n_pos_states": n_pos_states,
        "n_tied_max_states": n_tied_max_states,
        "mean_max_phi": float(np.mean(max_phi_per_state)),
        "mean_max_phi_pos": float(np.mean([v for v in max_phi_per_state if v > PHI_TOL])) if n_pos_states > 0 else 0.0,
        "mean_whole_phi": float(np.mean(subset_phis["RPWC"])),
        "max_whole_phi": float(np.max(subset_phis["RPWC"])),
        "mean_rp_phi": float(np.mean(subset_phis["RP"])),
        "mean_pwc_phi": float(np.mean(subset_phis["PWC"])),
        "r_incl_rate": r_incl_sum / denom if n_pos_states > 0 else 0.0,
        "wc_joint_incl_rate": wc_joint_incl_sum / denom if n_pos_states > 0 else 0.0,
        "win_RPWC": win_shares["RPWC"] / denom if n_pos_states > 0 else 0.0,
        "win_RP": win_shares["RP"] / denom if n_pos_states > 0 else 0.0,
        "win_PWC": win_shares["PWC"] / denom if n_pos_states > 0 else 0.0,
        "win_RPW_RPC": (win_shares["RPW"] + win_shares["RPC"]) / denom if n_pos_states > 0 else 0.0,
        "win_market_dyads": (win_shares["PW"] + win_shares["PC"] + win_shares["WC"]) / denom if n_pos_states > 0 else 0.0,
        "win_other": (win_shares["RW"] + win_shares["RC"] + win_shares["RWC"]) / denom if n_pos_states > 0 else 0.0,
        "win_shares_raw": {nm: win_shares[nm] / denom if n_pos_states > 0 else 0.0 for nm in SUBSET_NAMES.values()},
        "unique_wins": unique_wins,
        "audit": {
            "n_sia_calls": n_sia_calls,
            "n_unreachable": n_unreachable,
            "n_neg_phi": n_neg_phi,
            "min_neg_phi": min_neg_phi,
            "worst_neg_case": worst_neg_case,
            "n_ss_ties": n_ss_ties,
            "ss_tie_examples": ss_tie_examples,
            "spurious_infer_cm_edges": spurious_edges,
            "missed_infer_cm_edges": missed_edges,
            "sym_breaks_pos": sym_breaks_pos,
            "sym_breaks_nonpos": sym_breaks_nonpos,
            "max_sym_diff_pos": max_sym_diff_pos,
            "max_sym_diff_nonpos": max_sym_diff_nonpos,
            "worst_sym_pos_case": worst_sym_pos_case,
            "worst_sym_nonpos_case": worst_sym_nonpos_case,
        },
    }


def run_targeted_pyphi_audits() -> dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream audits:
    1. cm=None slowdown on ExPost_Transparency.
    2. maximal_complex() silent tie drops & W <-> C relabeling flips.
    3. system_state tie spread across tied (cause, effect) pairs.
    """
    pyphi.config.PARALLEL = False
    pyphi.config.SHORTCIRCUIT_SIA = True

    # 1. cm=None slowdown on ExPost_Transparency (R is a pure sink)
    cm_bench = []
    for rule in RULES:
        tpm, cm = build_tpm_and_cm("ExPost_Transparency", rule, r=0.50, k=0.0, eps=BASELINE_EPS)
        net_explicit = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
        test_states = ALL_STATES[:4]

        t0 = time.perf_counter()
        for st in test_states:
            for sub in SUBSETS:
                nbp.sia(pyphi.Subsystem(net_explicit, st, sub))
        t_explicit = time.perf_counter() - t0

        t0 = time.perf_counter()
        for st in test_states:
            for sub in SUBSETS:
                nbp.sia(pyphi.Subsystem(net_none, st, sub))
        t_none = time.perf_counter() - t0

        cm_bench.append({
            "rule": rule,
            "r": 0.50,
            "n_states": len(test_states),
            "explicit_cm_s": round(t_explicit, 4),
            "cm_none_s": round(t_none, 4),
            "slowdown_x": round(t_none / max(t_explicit, 1e-9), 2),
        })

    # 2. maximal_complex() silent tie drops & W <-> C relabeling flips
    # Test on Whistleblower_Oversight and Bilateral_Rulemaking at r=0.50 across rules
    mc_tie_states = 0
    mc_silent_drops = 0
    mc_relabel_flips = 0
    mc_examples = []
    for arch in ("Bilateral_Rulemaking", "Whistleblower_Oversight"):
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(arch, rule, r=0.50, k=0.0, eps=BASELINE_EPS)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            # Permuted network with W <-> C swapped (node order R, P, C, W)
            perm = [0, 1, 3, 2]
            tpm_p = np.zeros_like(tpm)
            for idx, st in enumerate(ALL_STATES):
                st_orig = (st[0], st[1], st[3], st[2])
                orig_idx = sum(b << i for i, b in enumerate(st_orig))
                tpm_p[idx] = tpm[orig_idx, perm]
            cm_p = cm[np.ix_(perm, perm)]
            net_p = pyphi.Network(tpm_p, cm=cm_p, node_labels=("R", "P", "C", "W"))

            for st in ALL_STATES:
                s_phis = {}
                for sub in SUBSETS:
                    s_phis[sub] = float(nbp.sia(pyphi.Subsystem(net, st, sub)).phi)
                best = max(s_phis.values())
                if best <= PHI_TOL:
                    continue
                winners = [sub for sub, v in s_phis.items() if abs(v - best) <= PHI_TOL]
                if len(winners) > 1:
                    mc_tie_states += 1
                    mc = nbp.maximal_complex(net, st)
                    mc_nodes = tuple(mc.node_indices)
                    # maximal_complex returns a single Complex, silently dropping len(winners)-1 ties
                    mc_silent_drops += 1
                    st_p = (st[0], st[1], st[3], st[2])
                    mc_p = nbp.maximal_complex(net_p, st_p)
                    # Map mc_p indices back to original labels
                    orig_labels_mc = tuple(sorted(NODE_LABELS[i] for i in mc_nodes))
                    orig_labels_mc_p = tuple(sorted(("R", "P", "C", "W")[i] for i in mc_p.node_indices))
                    flipped = orig_labels_mc != orig_labels_mc_p
                    if flipped:
                        mc_relabel_flips += 1
                    if len(mc_examples) < 5:
                        mc_examples.append({
                            "arch": arch, "rule": rule, "r": 0.50, "state": list(st),
                            "tied_winners": [SUBSET_NAMES[w] for w in winners],
                            "tied_phi": round(best, 6),
                            "mc_returned": "".join(orig_labels_mc),
                            "mc_after_WC_relabel": "".join(orig_labels_mc_p),
                            "flipped_winner": flipped,
                        })

    # 3. system_state tie spread across tied (cause, effect) pairs
    ss_checked = 0
    ss_divergent = 0
    ss_binary_flips = 0
    max_ss_spread = 0.0
    ss_divergent_examples = []
    for arch in ("Bilateral_Rulemaking", "Whistleblower_Oversight", "Revolving_Door_Capture"):
        for rule in RULES:
            k_val = 0.50 if arch == "Revolving_Door_Capture" else 0.0
            tpm, cm = build_tpm_and_cm(arch, rule, r=0.50, k=k_val, eps=BASELINE_EPS)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for st in ALL_STATES:
                for sub in ((0, 1, 2, 3), (1, 2, 3), (0, 1)):
                    subsys = pyphi.Subsystem(net, st, sub)
                    ss = nbp.system_intrinsic_information(subsys)
                    c_ties = list(getattr(ss.cause, "ties", None) or [ss.cause])
                    e_ties = list(getattr(ss.effect, "ties", None) or [ss.effect])
                    if len(c_ties) * len(e_ties) <= 1:
                        continue
                    ss_checked += 1
                    phis = []
                    for ct in c_ties:
                        for et in e_ties:
                            spec = nbp.SystemStateSpecification(cause=ct, effect=et)
                            phis.append(float(nbp.sia(subsys, system_state=spec).phi))
                    spread = max(phis) - min(phis)
                    if spread > PHI_TOL:
                        ss_divergent += 1
                        flipped = (max(phis) > PHI_TOL) and (min(phis) <= PHI_TOL)
                        if flipped:
                            ss_binary_flips += 1
                        if spread > max_ss_spread:
                            max_ss_spread = spread
                        if len(ss_divergent_examples) < 5:
                            ss_divergent_examples.append({
                                "arch": arch, "rule": rule, "r": 0.50, "k": k_val,
                                "state": list(st), "subset": SUBSET_NAMES[sub],
                                "n_pairs": len(phis),
                                "min_phi": round(min(phis), 6),
                                "max_phi": round(max(phis), 6),
                                "spread": round(spread, 6),
                                "flips_irreducibility": flipped,
                            })

    return {
        "cm_none_slowdown": cm_bench,
        "maximal_complex_ties": {
            "tie_states_checked": mc_tie_states,
            "silent_tie_drops": mc_silent_drops,
            "relabel_flips": mc_relabel_flips,
            "examples": mc_examples,
        },
        "system_state_tie_spread": {
            "tied_subsystems_checked": ss_checked,
            "divergent_subsystems": ss_divergent,
            "binary_irreducibility_flips": ss_binary_flips,
            "max_spread": round(max_ss_spread, 6),
            "examples": ss_divergent_examples,
        },
    }


def write_csv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for row in rows:
            w.writerow({k: row[k] for k in fieldnames})


def run_quick() -> None:
    """Fast deterministic CI verification (~20-40s)."""
    t0 = time.perf_counter()
    tasks = [
        ("ExPost_Transparency", "XOR", 0.50, 0.0, BASELINE_EPS),
        ("Bilateral_Rulemaking", "XOR", 0.75, 0.0, BASELINE_EPS),
        ("Bilateral_Rulemaking", "MAJ", 0.75, 0.0, BASELINE_EPS),
        ("Whistleblower_Oversight", "XOR", 0.75, 0.0, BASELINE_EPS),
        ("Whistleblower_Oversight", "MAJ", 0.75, 0.0, BASELINE_EPS),
        ("Revolving_Door_Capture", "XOR", 0.75, 0.0, BASELINE_EPS),
        ("Revolving_Door_Capture", "XOR", 0.75, 0.50, BASELINE_EPS),
        ("Revolving_Door_Capture", "XOR", 0.75, 1.0, BASELINE_EPS),
        ("Whistleblower_Oversight", "XOR", 0.50, 0.0, 0.50),
    ]
    results = [eval_network(t) for t in tasks]
    by_key = {(x["arch"], x["rule"], x["r"], x["k"], x["eps"]): x for x in results}

    for t in tasks:
        x = by_key[t]
        print(
            f"{x['arch']} {x['rule']} r={x['r']:.2f} k={x['k']:.2f} eps={x['eps']:.2f} | "
            f"max_phi={x['mean_max_phi']:.6f} whole={x['mean_whole_phi']:.6f} "
            f"R_incl={x['r_incl_rate']:.4f} WC_incl={x['wc_joint_incl_rate']:.4f} "
            f"win_RPWC={x['win_RPWC']:.4f} win_RP={x['win_RP']:.4f} win_PWC={x['win_PWC']:.4f}"
        )

    # Quick boundary check C3: Revolving_Door_Capture(r=0.75, k=0) == Whistleblower_Oversight(r=0.75)
    w_xor = by_key[("Whistleblower_Oversight", "XOR", 0.75, 0.0, BASELINE_EPS)]
    c_xor0 = by_key[("Revolving_Door_Capture", "XOR", 0.75, 0.0, BASELINE_EPS)]
    c3_diff = abs(w_xor["mean_whole_phi"] - c_xor0["mean_whole_phi"])
    null_c4 = by_key[("Whistleblower_Oversight", "XOR", 0.50, 0.0, 0.50)]["mean_max_phi"]
    print(f"QUICK_CHECKS C1_expost_R_incl={by_key[('ExPost_Transparency', 'XOR', 0.50, 0.0, BASELINE_EPS)]['r_incl_rate']:.4f} C3_diff={c3_diff:.2e} C4_null={null_c4:.6f} elapsed={time.perf_counter()-t0:.1f}s")


def run_full(jobs: int) -> None:
    t0 = time.perf_counter()
    jobs = max(1, min(2, jobs))
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Deduplicated task list across all 3 grids + C4 null boundary
    task_set: list[tuple[str, str, float, float, float]] = []
    seen = set()

    def add_task(arch: str, rule: str, r: float, k: float, eps: float) -> None:
        key = (arch, rule, float(r), float(k), float(eps))
        if key not in seen:
            seen.add(key)
            task_set.append(key)

    # 1. Main enforcement sweep
    for arch in ARCHS_MAIN:
        for rule in RULES:
            for r in R_GRID_MAIN:
                add_task(arch, rule, r, 0.0, BASELINE_EPS)

    # 2. Capture x Enforcement grid
    for rule in RULES:
        for r in R_GRID_CAPTURE:
            for k in K_GRID_CAPTURE:
                add_task("Revolving_Door_Capture", rule, r, k, BASELINE_EPS)

    # 3. Noise sensitivity sweep (r=0.50, k=0.50 for Revolving_Door_Capture)
    for arch in ALL_ARCHS:
        k_val = 0.50 if arch == "Revolving_Door_Capture" else 0.0
        for rule in RULES:
            for eps in EPS_GRID:
                add_task(arch, rule, 0.50, k_val, eps)

    # 4. C4 null boundary (eps=0.50)
    for arch in ALL_ARCHS:
        k_val = 0.50 if arch == "Revolving_Door_Capture" else 0.0
        add_task(arch, "XOR", 0.50, k_val, 0.50)

    print(f"Evaluating {len(task_set)} unique n=4 networks with jobs={jobs}...", flush=True)
    if jobs == 1:
        results = [eval_network(t) for t in task_set]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(eval_network, task_set))

    by_key = {(x["arch"], x["rule"], x["r"], x["k"], x["eps"]): x for x in results}
    elapsed_grid = time.perf_counter() - t0
    print(f"Grid finished in {elapsed_grid:.1f}s. Running targeted PyPhi audits...", flush=True)

    targeted_audit = run_targeted_pyphi_audits()

    # Write CSVs
    csv_fields = [
        "arch", "rule", "r", "k", "eps", "n_pos_states", "n_tied_max_states",
        "mean_max_phi", "mean_max_phi_pos", "mean_whole_phi", "max_whole_phi",
        "mean_rp_phi", "mean_pwc_phi", "r_incl_rate", "wc_joint_incl_rate",
        "win_RPWC", "win_RP", "win_PWC", "win_RPW_RPC", "win_market_dyads", "win_other",
    ]
    main_rows = [
        by_key[(arch, rule, float(r), 0.0, BASELINE_EPS)]
        for arch in ARCHS_MAIN for rule in RULES for r in R_GRID_MAIN
    ]
    capture_rows = [
        by_key[("Revolving_Door_Capture", rule, float(r), float(k), BASELINE_EPS)]
        for rule in RULES for r in R_GRID_CAPTURE for k in K_GRID_CAPTURE
    ]
    noise_rows = [
        by_key[(arch, rule, 0.50, 0.50 if arch == "Revolving_Door_Capture" else 0.0, float(eps))]
        for arch in ALL_ARCHS for rule in RULES for eps in EPS_GRID
    ]
    write_csv(out_dir / "main_enforcement_sweep.csv", main_rows, csv_fields)
    write_csv(out_dir / "capture_grid.csv", capture_rows, csv_fields)
    write_csv(out_dir / "noise_sweep.csv", noise_rows, csv_fields)

    # ---------------- Controls C1-C4 ----------------
    # C1: Zero-sanction sink exclusion (r=0 in Bilateral/Whistleblower/Capture + all r in ExPost)
    c1_cells = [
        x for x in results
        if x["eps"] == BASELINE_EPS and (x["arch"] == "ExPost_Transparency" or x["r"] == 0.0)
    ]
    c1_max_r_incl = max(x["r_incl_rate"] for x in c1_cells)
    c1_pass = c1_max_r_incl <= 1e-12

    # C2: Exact W <-> C permutation symmetry on Phi > 0
    total_sym_breaks_pos = sum(x["audit"]["sym_breaks_pos"] for x in results)
    total_sym_breaks_nonpos = sum(x["audit"]["sym_breaks_nonpos"] for x in results)
    max_sym_diff_pos = max(x["audit"]["max_sym_diff_pos"] for x in results)
    max_sym_diff_nonpos = max(x["audit"]["max_sym_diff_nonpos"] for x in results)
    c2_pass = total_sym_breaks_pos == 0

    # C3: Revolving_Door_Capture(r, k=0) == Whistleblower_Oversight(r)
    c3_max_tpm_diff = 0.0
    c3_max_phi_diff = 0.0
    for rule in RULES:
        for r in R_GRID_CAPTURE:
            tpm1, _ = build_tpm_and_cm("Whistleblower_Oversight", rule, r, 0.0, BASELINE_EPS)
            tpm2, _ = build_tpm_and_cm("Revolving_Door_Capture", rule, r, 0.0, BASELINE_EPS)
            c3_max_tpm_diff = max(c3_max_tpm_diff, float(np.max(np.abs(tpm1 - tpm2))))
            x1 = by_key[("Whistleblower_Oversight", rule, float(r), 0.0, BASELINE_EPS)]
            x2 = by_key[("Revolving_Door_Capture", rule, float(r), 0.0, BASELINE_EPS)]
            c3_max_phi_diff = max(
                c3_max_phi_diff,
                abs(x1["mean_max_phi"] - x2["mean_max_phi"]),
                abs(x1["mean_whole_phi"] - x2["mean_whole_phi"]),
            )
    c3_pass = (c3_max_tpm_diff == 0.0) and (c3_max_phi_diff <= 1e-12)

    # C4: eps = 0.50 null boundary
    c4_cells = [x for x in results if x["eps"] == 0.50]
    c4_max_phi = max(x["mean_max_phi"] for x in c4_cells)
    c4_pass = c4_max_phi <= 1e-12

    # ---------------- Hypotheses H1-H6 ----------------
    # H1: ExPost_Transparency R_incl == 0.0% and mean_max_phi invariant to r
    expost_rows = [x for x in main_rows if x["arch"] == "ExPost_Transparency"]
    h1_max_r_incl = max(x["r_incl_rate"] for x in expost_rows)
    h1_max_r_dev = 0.0
    for rule in RULES:
        vals = [x["mean_max_phi"] for x in expost_rows if x["rule"] == rule]
        h1_max_r_dev = max(h1_max_r_dev, max(vals) - min(vals))
    h1_supported = (h1_max_r_incl == 0.0) and (h1_max_r_dev <= 1e-9)

    # H2: Bilateral_Rulemaking at r >= 0.75 (pooled across rules, eps=0.05):
    #     win_RP >= 0.50 and wc_joint_incl_rate < 0.50
    bilat_hi = [
        x for x in main_rows
        if x["arch"] == "Bilateral_Rulemaking" and x["r"] >= 0.75
    ]
    h2_win_rp = float(np.mean([x["win_RP"] for x in bilat_hi]))
    h2_wc_incl = float(np.mean([x["wc_joint_incl_rate"] for x in bilat_hi]))
    h2_supported = (h2_win_rp >= 0.50) and (h2_wc_incl < 0.50)

    # H3: Whistleblower_Oversight vs Bilateral_Rulemaking:
    #     at r in {0.50, 0.75}, win_RPWC lift >= +0.20;
    #     mean_whole_phi strictly higher on >= 75% of matched (rule, r > 0) cells.
    wb_mid = [x for x in main_rows if x["arch"] == "Whistleblower_Oversight" and x["r"] in (0.50, 0.75)]
    bi_mid = [x for x in main_rows if x["arch"] == "Bilateral_Rulemaking" and x["r"] in (0.50, 0.75)]
    h3_wb_win_rpwc = float(np.mean([x["win_RPWC"] for x in wb_mid]))
    h3_bi_win_rpwc = float(np.mean([x["win_RPWC"] for x in bi_mid]))
    h3_lift = h3_wb_win_rpwc - h3_bi_win_rpwc
    matched_r_pos = 0
    wb_beats_bi_whole = 0
    for rule in RULES:
        for r in R_GRID_MAIN:
            if r <= 0.0:
                continue
            matched_r_pos += 1
            xw = by_key[("Whistleblower_Oversight", rule, float(r), 0.0, BASELINE_EPS)]
            xb = by_key[("Bilateral_Rulemaking", rule, float(r), 0.0, BASELINE_EPS)]
            if xw["mean_whole_phi"] > xb["mean_whole_phi"] + PHI_TOL:
                wb_beats_bi_whole += 1
    h3_whole_win_frac = wb_beats_bi_whole / matched_r_pos
    h3_supported = (h3_lift >= 0.20) and (h3_whole_win_frac >= 0.75)

    # H4: Revolving_Door_Capture at r=0.75 (pooled across rules):
    #     win_RPWC monotonically non-increasing in k, and win_RP > win_RPWC at or before k* <= 0.50
    h4_curve = []
    for k in K_GRID_CAPTURE:
        ks = [by_key[("Revolving_Door_Capture", rule, 0.75, float(k), BASELINE_EPS)] for rule in RULES]
        h4_curve.append({
            "k": k,
            "win_RPWC": float(np.mean([x["win_RPWC"] for x in ks])),
            "win_RP": float(np.mean([x["win_RP"] for x in ks])),
            "r_incl": float(np.mean([x["r_incl_rate"] for x in ks])),
            "wc_incl": float(np.mean([x["wc_joint_incl_rate"] for x in ks])),
            "mean_whole_phi": float(np.mean([x["mean_whole_phi"] for x in ks])),
        })
    rpwc_seq = [pt["win_RPWC"] for pt in h4_curve]
    h4_monotonic = all(rpwc_seq[i] >= rpwc_seq[i + 1] - 1e-12 for i in range(len(rpwc_seq) - 1))
    k_star = None
    for pt in h4_curve:
        if pt["win_RP"] > pt["win_RPWC"] + 1e-12:
            k_star = pt["k"]
            break
    h4_supported = h4_monotonic and (k_star is not None) and (k_star <= 0.50)

    # H5: Whistleblower_Oversight (r in (0, 1), eps=0.05):
    #     XOR mean_whole_phi beats both AND and MAJ by >= +0.10 bits
    wb_interior = {
        rule: float(np.mean([
            by_key[("Whistleblower_Oversight", rule, float(r), 0.0, BASELINE_EPS)]["mean_whole_phi"]
            for r in R_GRID_MAIN if 0.0 < r < 1.0
        ]))
        for rule in RULES
    }
    h5_margin_and = wb_interior["XOR"] - wb_interior["AND"]
    h5_margin_maj = wb_interior["XOR"] - wb_interior["MAJ"]
    h5_supported = (h5_margin_and >= 0.10) and (h5_margin_maj >= 0.10)

    # H6: Noise attenuation (eps 0.02 -> 0.35 at r=0.50, k=0.50):
    #     monotonic in >= 10/12 series and >= 75% drop in every series
    mono_count = 0
    min_drop_pct = 100.0
    noise_series_summary = []
    for arch in ALL_ARCHS:
        k_val = 0.50 if arch == "Revolving_Door_Capture" else 0.0
        for rule in RULES:
            vals = [by_key[(arch, rule, 0.50, k_val, float(e))]["mean_max_phi"] for e in EPS_GRID]
            is_mono = all(vals[i] >= vals[i + 1] - 1e-12 for i in range(len(vals) - 1))
            if is_mono:
                mono_count += 1
            drop_pct = 100.0 * (vals[0] - vals[-1]) / vals[0] if vals[0] > 0 else 0.0
            min_drop_pct = min(min_drop_pct, drop_pct)
            noise_series_summary.append({
                "arch": arch, "rule": rule,
                "phi_0.02": round(vals[0], 6), "phi_0.35": round(vals[-1], 6),
                "drop_pct": round(drop_pct, 2), "monotonic": is_mono,
            })
    h6_supported = (mono_count >= 10) and (min_drop_pct >= 75.0)

    # ---------------- Aggregate PyPhi Audit ----------------
    total_sia_calls = sum(x["audit"]["n_sia_calls"] for x in results)
    total_unreachable = sum(x["audit"]["n_unreachable"] for x in results)
    total_neg_phi = sum(x["audit"]["n_neg_phi"] for x in results)
    total_ss_ties = sum(x["audit"]["n_ss_ties"] for x in results)
    total_spurious_cm = sum(x["audit"]["spurious_infer_cm_edges"] for x in results)
    cells_with_spurious_cm = sum(1 for x in results if x["audit"]["spurious_infer_cm_edges"] > 0)
    total_missed_cm = sum(x["audit"]["missed_infer_cm_edges"] for x in results)

    worst_neg = min(
        (x["audit"]["worst_neg_case"] for x in results if x["audit"]["worst_neg_case"] is not None),
        key=lambda c: c["phi"],
        default=None,
    )
    worst_sym_pos = max(
        (x["audit"]["worst_sym_pos_case"] for x in results if x["audit"]["worst_sym_pos_case"] is not None),
        key=lambda c: c["diff"],
        default=None,
    )
    worst_sym_nonpos = max(
        (x["audit"]["worst_sym_nonpos_case"] for x in results if x["audit"]["worst_sym_nonpos_case"] is not None),
        key=lambda c: c["diff"],
        default=None,
    )

    pyphi_audit = {
        "pyphi_version": "1.2.1.dev1470+gb78d0e342",
        "graphillion_stub": True,
        "total_networks": len(results),
        "total_sia_calls": total_sia_calls,
        "total_unreachable": total_unreachable,
        "issues": [
            {
                "id": "PYPHI-RC-01",
                "severity": "medium",
                "title": "Negative sia.phi values returned by SHORTCIRCUIT_SIA early exit",
                "location": "pyphi/new_big_phi/__init__.py:297-413",
                "count": total_neg_phi,
                "rate_pct": round(100.0 * total_neg_phi / max(total_sia_calls, 1), 2),
                "worst_value": round(worst_neg["phi"], 6) if worst_neg else 0.0,
                "reproducer": worst_neg,
            },
            {
                "id": "PYPHI-RC-02",
                "severity": "critical" if total_sym_breaks_pos > 0 else "medium",
                "title": "Exact W <-> C permutation symmetry breaks in sia.phi",
                "location": "pyphi/new_big_phi/__init__.py:369-405",
                "breaks_on_positive_phi": total_sym_breaks_pos,
                "max_diff_positive_phi": round(max_sym_diff_pos, 6),
                "reproducer_positive_phi": worst_sym_pos,
                "breaks_on_nonpositive_phi": total_sym_breaks_nonpos,
                "max_diff_nonpositive_phi": round(max_sym_diff_nonpos, 6),
                "reproducer_nonpositive_phi": worst_sym_nonpos,
            },
            {
                "id": "PYPHI-RC-03",
                "severity": "high" if targeted_audit["system_state_tie_spread"]["binary_irreducibility_flips"] > 0 else "medium",
                "title": "system_state ties and sia.phi divergence across tied (cause, effect) pairs",
                "location": "pyphi/new_big_phi/__init__.py:369-370",
                "total_tied_calls": total_ss_ties,
                "tied_rate_pct": round(100.0 * total_ss_ties / max(total_sia_calls, 1), 2),
                "targeted_spread_audit": targeted_audit["system_state_tie_spread"],
            },
            {
                "id": "PYPHI-RC-04",
                "severity": "medium",
                "title": "maximal_complex() silently drops exact ties and flips winner under W <-> C relabeling",
                "location": "pyphi/new_big_phi/__init__.py:578-582",
                "targeted_audit": targeted_audit["maximal_complex_ties"],
            },
            {
                "id": "PYPHI-RC-05",
                "severity": "medium",
                "title": "cm=None default all-ones CM causes severe wall-time slowdown on ExPost_Transparency sink graphs",
                "location": "pyphi/network.py:58-75",
                "benchmark": targeted_audit["cm_none_slowdown"],
            },
            {
                "id": "PYPHI-RC-06",
                "severity": "medium",
                "title": "ExplicitTPM.infer_cm() produces spurious edges on floating-point TPMs (zero tolerance)",
                "location": "pyphi/tpm.py:478-488",
                "total_spurious_edges": total_spurious_cm,
                "networks_with_spurious_edges": cells_with_spurious_cm,
                "total_networks": len(results),
                "total_missed_edges": total_missed_cm,
            },
        ],
    }

    summary = {
        "study": "regulatory_sandbox_compliance_trap_n4",
        "date": "2026-12-18",
        "pyphi_version": "1.2.1.dev1470+gb78d0e342",
        "graphillion_stub": True,
        "elapsed_total_s": round(time.perf_counter() - t0, 2),
        "n_unique_networks": len(results),
        "total_sia_calls": total_sia_calls,
        "controls": {
            "C1_zero_sanction_sink_exclusion": {"pass": c1_pass, "n_cells": len(c1_cells), "max_r_incl": c1_max_r_incl},
            "C2_WC_permutation_symmetry_pos": {
                "pass": c2_pass,
                "breaks_pos": total_sym_breaks_pos,
                "max_diff_pos": round(max_sym_diff_pos, 6),
                "breaks_nonpos": total_sym_breaks_nonpos,
                "max_diff_nonpos": round(max_sym_diff_nonpos, 6),
            },
            "C3_capture_k0_matches_whistleblower": {
                "pass": c3_pass,
                "max_tpm_diff": c3_max_tpm_diff,
                "max_phi_diff": c3_max_phi_diff,
            },
            "C4_eps_050_null_boundary": {"pass": c4_pass, "n_cells": len(c4_cells), "max_phi": c4_max_phi},
        },
        "hypotheses": {
            "H1_expost_transparency_exclusion": {
                "verdict": "SUPPORTED" if h1_supported else "REFUTED",
                "max_r_incl": h1_max_r_incl,
                "max_phi_deviation_across_r": h1_max_r_dev,
            },
            "H2_bilateral_rulemaking_capture_dyad": {
                "verdict": "SUPPORTED" if h2_supported else "REFUTED",
                "pooled_win_RP_r_ge_075": round(h2_win_rp, 4),
                "pooled_wc_joint_incl_r_ge_075": round(h2_wc_incl, 4),
            },
            "H3_whistleblower_restores_4node": {
                "verdict": "SUPPORTED" if h3_supported else "REFUTED",
                "wb_win_RPWC_mid": round(h3_wb_win_rpwc, 4),
                "bi_win_RPWC_mid": round(h3_bi_win_rpwc, 4),
                "win_RPWC_lift": round(h3_lift, 4),
                "wb_beats_bi_whole_cells": f"{wb_beats_bi_whole}/{matched_r_pos}",
                "wb_beats_bi_whole_frac": round(h3_whole_win_frac, 4),
            },
            "H4_revolving_door_capture_threshold": {
                "verdict": "SUPPORTED" if h4_supported else "REFUTED",
                "monotonic_rpwc_decay": h4_monotonic,
                "k_star_RP_gt_RPWC": k_star,
                "curve_r075": h4_curve,
            },
            "H5_rule_asymmetry_xor_vs_monotone": {
                "verdict": "SUPPORTED" if h5_supported else "REFUTED",
                "mean_whole_phi_interior": {k: round(v, 6) for k, v in wb_interior.items()},
                "margin_xor_vs_and": round(h5_margin_and, 6),
                "margin_xor_vs_maj": round(h5_margin_maj, 6),
            },
            "H6_noise_attenuation": {
                "verdict": "SUPPORTED" if h6_supported else "REFUTED",
                "monotonic_series": f"{mono_count}/12",
                "min_drop_pct": round(min_drop_pct, 2),
                "series": noise_series_summary,
            },
        },
    }

    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(pyphi_audit, indent=2) + "\n")

    print("\n=== CONTROLS ===")
    print(json.dumps(summary["controls"], indent=2))
    print("\n=== HYPOTHESES ===")
    print(json.dumps(summary["hypotheses"], indent=2))
    print("\n=== PYPHI AUDIT SUMMARY ===")
    for iss in pyphi_audit["issues"]:
        print(f"  {iss['id']} [{iss['severity']}]: {iss['title']}")
    print(f"\nDone in {summary['elapsed_total_s']}s. Wrote results to {out_dir}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="Run fast deterministic CI check (<60s)")
    ap.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    args = ap.parse_args()
    if args.quick:
        run_quick()
    else:
        run_full(args.jobs)


if __name__ == "__main__":
    main()
