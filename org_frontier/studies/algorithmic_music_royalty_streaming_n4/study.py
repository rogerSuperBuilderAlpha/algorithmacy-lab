#!/usr/bin/env python3
"""Streaming Music Algorithmic Playlist & Royalty Pool Triad (n = 4).

Exact IIT 4.0 study using pinned PyPhi (1.2.1.dev1470+gb78d0e342).
Nodes: 0=R (Recording Artist), 1=L (Listener), 2=P (Playlist Algorithm), 3=G (Royalty Pool Clearinghouse).
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import inspect
import itertools
import json
import os
import pathlib
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor

os.environ["PYPHI_WELCOME_OFF"] = "true"

import numpy as np
import pyphi
from pyphi import Subsystem, config, convert
from pyphi.exceptions import StateUnreachableError
from pyphi.new_big_phi import maximal_complex, sia
from pyphi.tpm import ExplicitTPM

NODE_LABELS = ("R", "L", "P", "G")
RULES = ("AND", "XOR", "MAJ")
P_GRID = (0.0, 0.25, 0.50, 0.75, 1.0)
U_GRID = (0.0, 0.25, 0.50, 0.75, 1.0)
EPS_MAIN = 0.05
EPS_SWEEP = (0.01, 0.05, 0.15, 0.30, 0.50)
ANCHORS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0), (0.50, 0.50))
CORNERS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
TIE_TOL = 1e-9

NON_SINGLETON_SUBSETS = tuple(
    sub
    for k in (2, 3, 4)
    for sub in itertools.combinations(range(4), k)
)


def configure_pyphi(precision: int = 13) -> None:
    config.PARALLEL = False
    config.PROGRESS_BARS = False
    config.PRECISION = precision


def f_rule(rule: str, a: int, b: int) -> float:
    if rule == "AND":
        return 1.0 if (a == 1 and b == 1) else 0.0
    if rule == "XOR":
        return 1.0 if (a ^ b) == 1 else 0.0
    if rule == "MAJ":
        return 0.5 * (a + b)
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    p: float,
    u: float,
    rule: str,
    eps: float,
    decouple_r: bool = False,
) -> tuple[np.ndarray, np.ndarray]:
    """Build 2D state-by-node TPM (16, 4) in PyPhi little-endian (LOLI) order and exact CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx in range(16):
        r = (idx >> 0) & 1
        l = (idx >> 1) & 1
        pl = (idx >> 2) & 1
        g = (idx >> 3) & 1

        if decouple_r:
            m_r = 0.5
        else:
            m_r = (1.0 - u) * g + u * l
        m_l = (1.0 - p) * r + p * pl
        m_p = (1.0 - p) * f_rule(rule, r, l) + p * f_rule(rule, l, g)
        m_g = (1.0 - u) * f_rule(rule, l, pl) + u * f_rule(rule, r, l)

        tpm[idx, 0] = eps + (1.0 - 2.0 * eps) * m_r
        tpm[idx, 1] = eps + (1.0 - 2.0 * eps) * m_l
        tpm[idx, 2] = eps + (1.0 - 2.0 * eps) * m_p
        tpm[idx, 3] = eps + (1.0 - 2.0 * eps) * m_g

    # Exact causal connectivity matrix inferred from analytical TPM dependence
    cm = np.zeros((4, 4), dtype=int)
    if abs(1.0 - 2.0 * eps) > 0.0:
        for j in range(4):
            for i in range(4):
                # Check if flipping bit i changes column j for any state
                bit = 1 << i
                changed = False
                for idx in range(16):
                    if (idx & bit) == 0:
                        if abs(tpm[idx, j] - tpm[idx | bit, j]) > 1e-15:
                            changed = True
                            break
                if changed:
                    cm[i, j] = 1
    return tpm, cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Permute node indices: new node k corresponds to old node perm[k]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        old_bits = [0] * n
        for k in range(n):
            old_bits[perm[k]] = (new_idx >> k) & 1
        old_idx = sum(old_bits[j] << j for j in range(n))
        for k in range(n):
            new_tpm[new_idx, k] = tpm[old_idx, perm[k]]
    new_cm = np.zeros_like(cm)
    for a in range(n):
        for b in range(n):
            new_cm[a, b] = cm[perm[a], perm[b]]
    return new_tpm, new_cm


def subset_name(sub: tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in sub)


def evaluate_system(task: dict) -> dict:
    """Evaluate all 16 states and all 11 non-singleton subsets for one (p, u, rule, eps) system."""
    configure_pyphi(precision=13)
    p = task["p"]
    u = task["u"]
    rule = task["rule"]
    eps = task["eps"]
    decouple_r = task.get("decouple_r", False)
    section = task["section"]

    tpm, cm = build_tpm_and_cm(p, u, rule, eps, decouple_r=decouple_r)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    sia_calls = 0
    reachable_states = 0
    unreachable_states = 0
    positive_states = 0
    tied_states = 0
    unique_4node_wins = 0
    any_4node_wins = 0
    negative_raw_phi_count = 0
    min_raw_phi = 0.0

    phi4_clamped_list = []
    phi4_raw_list = []
    max_phi_list = []
    inclusion_sum = {lbl: 0.0 for lbl in NODE_LABELS}
    winner_counts: dict[str, int] = {}
    unique_winner_counts: dict[str, int] = {}
    state_records = []

    for idx in range(16):
        state = tuple((idx >> k) & 1 for k in range(4))
        sub_phis: dict[tuple[int, ...], float] = {}
        sub_raw: dict[tuple[int, ...], float] = {}
        reachable = True
        for sub in NON_SINGLETON_SUBSETS:
            try:
                ss = Subsystem(net, state, sub)
                res = sia(ss)
                sia_calls += 1
                raw = float(res.phi)
                if raw < -1e-12:
                    negative_raw_phi_count += 1
                    if raw < min_raw_phi:
                        min_raw_phi = raw
                sub_raw[sub] = raw
                sub_phis[sub] = max(0.0, raw)
            except StateUnreachableError:
                reachable = False
                break

        if not reachable:
            unreachable_states += 1
            continue

        reachable_states += 1
        phi4_raw = sub_raw[(0, 1, 2, 3)]
        phi4_clamped = sub_phis[(0, 1, 2, 3)]
        max_phi = max(sub_phis.values())
        phi4_raw_list.append(phi4_raw)
        phi4_clamped_list.append(phi4_clamped)
        max_phi_list.append(max_phi)

        if max_phi > TIE_TOL:
            positive_states += 1
            winners = [sub for sub, val in sub_phis.items() if val >= max_phi - TIE_TOL]
            if len(winners) > 1:
                tied_states += 1
            if winners == [(0, 1, 2, 3)]:
                unique_4node_wins += 1
            if (0, 1, 2, 3) in winners:
                any_4node_wins += 1
            w_key = "|".join(subset_name(w) for w in winners)
            winner_counts[w_key] = winner_counts.get(w_key, 0) + 1
            if len(winners) == 1:
                u_key = subset_name(winners[0])
                unique_winner_counts[u_key] = unique_winner_counts.get(u_key, 0) + 1
            for w in winners:
                for node in w:
                    inclusion_sum[NODE_LABELS[node]] += 1.0 / len(winners)
            state_records.append(
                {
                    "state": state,
                    "phi4_raw": phi4_raw,
                    "phi4_clamped": phi4_clamped,
                    "max_phi": max_phi,
                    "winners": [subset_name(w) for w in winners],
                }
            )
        else:
            state_records.append(
                {
                    "state": state,
                    "phi4_raw": phi4_raw,
                    "phi4_clamped": phi4_clamped,
                    "max_phi": max_phi,
                    "winners": [],
                }
            )

    denom = positive_states if positive_states > 0 else 1
    inc_pct = {
        lbl: (100.0 * inclusion_sum[lbl] / denom if positive_states > 0 else 0.0)
        for lbl in NODE_LABELS
    }
    mean_phi4 = float(np.mean(phi4_clamped_list)) if phi4_clamped_list else 0.0
    max_phi4 = float(np.max(phi4_clamped_list)) if phi4_clamped_list else 0.0
    mean_max_phi = float(np.mean(max_phi_list)) if max_phi_list else 0.0
    top_winner = (
        max(winner_counts.items(), key=lambda kv: (kv[1], kv[0]))[0]
        if winner_counts
        else "NONE"
    )

    return {
        "section": section,
        "p": p,
        "u": u,
        "rule": rule,
        "eps": eps,
        "decouple_r": decouple_r,
        "cm_edges": int(cm.sum()),
        "sia_calls": sia_calls,
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "positive_states": positive_states,
        "tied_states": tied_states,
        "unique_4node_wins": unique_4node_wins,
        "any_4node_wins": any_4node_wins,
        "mean_phi4_clamped": mean_phi4,
        "max_phi4_clamped": max_phi4,
        "mean_max_phi": mean_max_phi,
        "inc_R_pct": inc_pct["R"],
        "inc_L_pct": inc_pct["L"],
        "inc_P_pct": inc_pct["P"],
        "inc_G_pct": inc_pct["G"],
        "top_winner": top_winner,
        "winner_counts": winner_counts,
        "unique_winner_counts": unique_winner_counts,
        "negative_raw_phi_count": negative_raw_phi_count,
        "min_raw_phi": min_raw_phi,
        "state_records": state_records,
    }


def run_c2_relabeling(points: list[tuple[float, float]]) -> dict:
    """C2: Verify exact sia invariance under reverse node permutation pi = (3, 2, 1, 0)."""
    configure_pyphi(precision=13)
    perm = (3, 2, 1, 0)
    max_dphi4 = 0.0
    max_dmax = 0.0
    checked_positive = 0
    sia_calls = 0
    mc_flips = 0
    mc_checked = 0

    for p, u in points:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(p, u, rule, EPS_MAIN)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            ptpm, pcm = permute_tpm_and_cm(tpm, cm, perm)
            pnet = pyphi.Network(ptpm, cm=pcm, node_labels=tuple(NODE_LABELS[i] for i in perm))

            for idx in range(16):
                s = tuple((idx >> k) & 1 for k in range(4))
                ps = tuple(s[perm[k]] for k in range(4))

                sub_orig = {}
                for sub in NON_SINGLETON_SUBSETS:
                    sub_orig[sub] = max(0.0, float(sia(Subsystem(net, s, sub)).phi))
                    sia_calls += 1
                max_orig = max(sub_orig.values())
                if max_orig <= TIE_TOL:
                    continue

                sub_perm = {}
                for sub in NON_SINGLETON_SUBSETS:
                    sub_perm[sub] = max(0.0, float(sia(Subsystem(pnet, ps, sub)).phi))
                    sia_calls += 1
                max_perm = max(sub_perm.values())

                dphi4 = abs(sub_orig[(0, 1, 2, 3)] - sub_perm[(0, 1, 2, 3)])
                dmax = abs(max_orig - max_perm)
                max_dphi4 = max(max_dphi4, dphi4)
                max_dmax = max(max_dmax, dmax)
                checked_positive += 1

                # Also audit maximal_complex() relabeling consistency
                mc1 = maximal_complex(net, s)
                mc2 = maximal_complex(pnet, ps)
                set1 = frozenset(NODE_LABELS[i] for i in getattr(mc1, 'node_indices', ()))
                set2 = frozenset(NODE_LABELS[perm[i]] for i in getattr(mc2, 'node_indices', ()))
                mc_checked += 1
                if set1 != set2:
                    mc_flips += 1

    return {
        "pass": (max_dphi4 < 1e-9 and max_dmax < 1e-9 and checked_positive > 0),
        "checked_positive_states": checked_positive,
        "max_dphi4": max_dphi4,
        "max_dmax_phi": max_dmax,
        "sia_calls": sia_calls,
        "maximal_complex_checked": mc_checked,
        "maximal_complex_relabel_flips": mc_flips,
    }


def hash_pyphi_tree() -> dict:
    root = pathlib.Path(pyphi.__file__).parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(root)).encode())
        h.update(f.read_bytes())
    return {
        "pyphi_root": str(root),
        "py_file_count": len(files),
        "tree_sha256": h.hexdigest(),
    }


def run_pyphi_audit(main_results: list[dict], det_results: list[dict], c2_res: dict, quick: bool = False) -> dict:
    """Empirically audit PyPhi 4.0 (b78d0e342) on this study's networks."""
    configure_pyphi(precision=13)
    issues = []

    # Helper to locate file:line
    def loc(obj) -> str:
        try:
            src_file = inspect.getsourcefile(obj)
            _, line = inspect.getsourcelines(obj)
            rel = src_file.split("site-packages/")[-1] if src_file else "unknown"
            return f"{rel}:{line}"
        except Exception:
            return "unknown"

    # 1. Negative raw sia.phi values
    neg_count = sum(r["negative_raw_phi_count"] for r in main_results)
    min_raw = min((r["min_raw_phi"] for r in main_results), default=0.0)
    if neg_count > 0:
        issues.append(
            {
                "id": "PYPHI-STR-01",
                "title": "pyphi.new_big_phi.sia() returns negative raw phi values",
                "severity": "medium",
                "location": loc(sia),
                "reproduced": True,
                "measured_impact": {
                    "negative_sia_calls_main_grid": neg_count,
                    "min_raw_phi": min_raw,
                },
                "minimal_reproducer": (
                    "import pyphi; from pyphi import Subsystem; from pyphi.new_big_phi import sia; "
                    "from org_frontier.studies.algorithmic_music_royalty_streaming_n4.study import build_tpm_and_cm; "
                    "tpm, cm = build_tpm_and_cm(0.5, 0.5, 'AND', 0.05); "
                    "net = pyphi.Network(tpm, cm=cm); "
                    "print(min(float(sia(Subsystem(net, tuple((i>>k)&1 for k in range(4)), (0,1,2,3))).phi) for i in range(16)))"
                ),
            }
        )

    # 2. cm=None vs explicit cm slowdown and phi drift
    cm_none_max_ratio = 0.0
    cm_none_max_drift = 0.0
    cm_none_cases = []
    probe_pts = [(1.0, 0.0, "XOR")] if quick else [
        (1.0, 0.0, "XOR"), (1.0, 0.0, "AND"), (0.0, 1.0, "XOR"), (1.0, 1.0, "AND")
    ]
    for p, u, rule in probe_pts:
        tpm, cm = build_tpm_and_cm(p, u, rule, EPS_MAIN)
        net_exp = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
        states_to_check = [(0, 0, 0, 0), (1, 0, 1, 0), (1, 1, 1, 1)]
        t0 = time.perf_counter()
        vals_exp = [float(sia(Subsystem(net_exp, s, (0, 1, 2, 3))).phi) for s in states_to_check]
        t_exp = time.perf_counter() - t0
        t0 = time.perf_counter()
        vals_none = [float(sia(Subsystem(net_none, s, (0, 1, 2, 3))).phi) for s in states_to_check]
        t_none = time.perf_counter() - t0
        ratio = t_none / max(t_exp, 1e-9)
        drift = max(abs(a - b) for a, b in zip(vals_exp, vals_none))
        cm_none_max_ratio = max(cm_none_max_ratio, ratio)
        cm_none_max_drift = max(cm_none_max_drift, drift)
        cm_none_cases.append({"p": p, "u": u, "rule": rule, "ratio": round(ratio, 2), "max_drift": drift})
    if cm_none_max_ratio > 2.0 or cm_none_max_drift > 1e-9:
        issues.append(
            {
                "id": "PYPHI-STR-02",
                "title": "Network(tpm, cm=None) defaults to all-ones CM, causing large slowdowns and phi drift",
                "severity": "high",
                "location": loc(pyphi.Network.__init__),
                "reproduced": True,
                "measured_impact": {
                    "max_slowdown_ratio": round(cm_none_max_ratio, 2),
                    "max_phi_drift": cm_none_max_drift,
                    "cases": cm_none_cases,
                },
                "minimal_reproducer": (
                    "import pyphi; from pyphi import Subsystem; from pyphi.new_big_phi import sia; "
                    "from org_frontier.studies.algorithmic_music_royalty_streaming_n4.study import build_tpm_and_cm; "
                    "tpm, cm = build_tpm_and_cm(1.0, 0.0, 'XOR', 0.05); "
                    "print(sia(Subsystem(pyphi.Network(tpm, cm=cm), (1,0,1,0), (0,1,2,3))).phi, "
                    "sia(Subsystem(pyphi.Network(tpm, cm=None), (1,0,1,0), (0,1,2,3))).phi)"
                ),
            }
        )

    # 3. Ghost-edge slowdown (p = 1.0 - 1e-12)
    ghost_cases = []
    max_ghost_ratio = 0.0
    for rule in (("XOR",) if quick else ("XOR", "AND")):
        tpm_clean, cm_clean = build_tpm_and_cm(1.0, 0.0, rule, EPS_MAIN)
        tpm_ghost, cm_ghost = build_tpm_and_cm(1.0 - 1e-12, 0.0, rule, EPS_MAIN)
        net_c = pyphi.Network(tpm_clean, cm=cm_clean, node_labels=NODE_LABELS)
        net_g = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
        s = (1, 0, 1, 0)
        t0 = time.perf_counter()
        phi_c = float(sia(Subsystem(net_c, s, (0, 1, 2, 3))).phi)
        t_c = time.perf_counter() - t0
        t0 = time.perf_counter()
        phi_g = float(sia(Subsystem(net_g, s, (0, 1, 2, 3))).phi)
        t_g = time.perf_counter() - t0
        ratio = t_g / max(t_c, 1e-9)
        max_ghost_ratio = max(max_ghost_ratio, ratio)
        ghost_cases.append(
            {
                "rule": rule,
                "cm_edges_clean": int(cm_clean.sum()),
                "cm_edges_ghost": int(cm_ghost.sum()),
                "slowdown_ratio": round(ratio, 2),
                "phi_clean": phi_c,
                "phi_ghost": phi_g,
            }
        )
    if max_ghost_ratio > 2.0:
        issues.append(
            {
                "id": "PYPHI-STR-03",
                "title": "Near-zero 1e-12 ghost edges inflate CM and cause severe sia() slowdown",
                "severity": "medium",
                "location": loc(sia),
                "reproduced": True,
                "measured_impact": {
                    "max_slowdown_ratio": round(max_ghost_ratio, 2),
                    "cases": ghost_cases,
                },
                "minimal_reproducer": (
                    "import time, pyphi; from pyphi import Subsystem; from pyphi.new_big_phi import sia; "
                    "from org_frontier.studies.algorithmic_music_royalty_streaming_n4.study import build_tpm_and_cm; "
                    "t0, c0 = build_tpm_and_cm(1.0, 0.0, 'XOR', 0.05); tg, cg = build_tpm_and_cm(1.0-1e-12, 0.0, 'XOR', 0.05); "
                    "print(c0.sum(), cg.sum())"
                ),
            }
        )

    # 4. PRECISION = 6 vs PRECISION = 13 drift / sign flips
    prec_max_drift = 0.0
    prec_sign_flips = 0
    prec_checked = 0
    prec_pts = [(1.0 - 1e-7, 0.0, "XOR")] if quick else [(1.0 - 1e-7, 0.0, "XOR"), (0.5, 0.5, "AND"), (1.0, 1.0, "XOR")]
    for p, u, rule in prec_pts:
        tpm, cm = build_tpm_and_cm(p, u, rule, EPS_MAIN)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        for s in [(0, 0, 0, 0), (1, 0, 1, 0), (0, 1, 1, 0), (1, 1, 1, 1)]:
            config.PRECISION = 13
            v13 = float(sia(Subsystem(net, s, (0, 1, 2, 3))).phi)
            config.PRECISION = 6
            v6 = float(sia(Subsystem(net, s, (0, 1, 2, 3))).phi)
            config.PRECISION = 13
            d = abs(v13 - v6)
            prec_max_drift = max(prec_max_drift, d)
            if (v13 > 1e-9) != (v6 > 1e-9):
                prec_sign_flips += 1
            prec_checked += 1
    if prec_max_drift > 1e-5 or prec_sign_flips > 0:
        issues.append(
            {
                "id": "PYPHI-STR-04",
                "title": "Default config.PRECISION=6 causes phi drift / sign flips vs PRECISION=13",
                "severity": "high",
                "location": loc(pyphi.utils.eq),
                "reproduced": True,
                "measured_impact": {
                    "checked_states": prec_checked,
                    "max_abs_drift": prec_max_drift,
                    "sign_flips": prec_sign_flips,
                },
                "minimal_reproducer": (
                    "import pyphi; from pyphi import config, Subsystem; from pyphi.new_big_phi import sia; "
                    "from org_frontier.studies.algorithmic_music_royalty_streaming_n4.study import build_tpm_and_cm; "
                    "tpm, cm = build_tpm_and_cm(1.0-1e-7, 0.0, 'XOR', 0.05); net = pyphi.Network(tpm, cm=cm); "
                    "config.PRECISION = 13; v13 = float(sia(Subsystem(net, (1,0,1,0), (0,1,2,3))).phi); "
                    "config.PRECISION = 6; v6 = float(sia(Subsystem(net, (1,0,1,0), (0,1,2,3))).phi); "
                    "print(v13, v6, abs(v13-v6))"
                ),
            }
        )

    # 5. sbn2sbs -> sbs2sbn round-trip drift causing infer_cm() false edges
    rt_altered_nets = 0
    rt_false_edges = 0
    rt_max_drift = 0.0
    rt_total_nets = 0
    for p in (P_GRID if not quick else (0.0, 0.5, 1.0)):
        for u in (U_GRID if not quick else (0.0, 0.5, 1.0)):
            for rule in RULES:
                rt_total_nets += 1
                tpm, cm_true = build_tpm_and_cm(p, u, rule, EPS_MAIN)
                sbs = convert.state_by_node2state_by_state(tpm)
                tpm_rt = convert.state_by_state2state_by_node(sbs)
                tpm_rt_2d = convert.to_2dimensional(tpm_rt)
                drift = float(np.max(np.abs(tpm - tpm_rt_2d)))
                rt_max_drift = max(rt_max_drift, drift)
                cm_rt = ExplicitTPM(tpm_rt).infer_cm()
                diff = int(np.sum((cm_rt == 1) & (cm_true == 0)))
                if diff > 0:
                    rt_altered_nets += 1
                    rt_false_edges += diff
    if rt_false_edges > 0:
        issues.append(
            {
                "id": "PYPHI-STR-05",
                "title": "sbn2sbs -> sbs2sbn round-trip float drift causes infer_cm() to inject false edges",
                "severity": "high",
                "location": loc(ExplicitTPM.infer_cm),
                "reproduced": True,
                "measured_impact": {
                    "networks_tested": rt_total_nets,
                    "networks_altered": rt_altered_nets,
                    "false_edges_injected": rt_false_edges,
                    "max_tpm_roundtrip_drift": rt_max_drift,
                },
                "minimal_reproducer": (
                    "from pyphi import convert; "
                    "from org_frontier.studies.algorithmic_music_royalty_streaming_n4.study import build_tpm_and_cm; "
                    "tpm, cm = build_tpm_and_cm(1.0, 0.0, 'XOR', 0.05); "
                    "rt = convert.state_by_state2state_by_node(convert.state_by_node2state_by_state(tpm)); "
                    "print(int(cm.sum()), int(ExplicitTPM(rt).infer_cm().sum()))"
                ),
            }
        )

    # 6. ExplicitTPM.conditionally_independent() ValueError on 2D SBN TPMs
    ci_error_msg = None
    try:
        tpm0, _ = build_tpm_and_cm(0.5, 0.5, "XOR", EPS_MAIN)
        ExplicitTPM(tpm0).conditionally_independent()
    except Exception as exc:
        ci_error_msg = f"{type(exc).__name__}: {exc}"
    if ci_error_msg is not None:
        issues.append(
            {
                "id": "PYPHI-STR-06",
                "title": "ExplicitTPM.conditionally_independent() raises ValueError on 2D state-by-node TPMs",
                "severity": "medium",
                "location": loc(ExplicitTPM.conditionally_independent),
                "reproduced": True,
                "measured_impact": {"error": ci_error_msg},
                "minimal_reproducer": (
                    "from pyphi.tpm import ExplicitTPM; "
                    "from org_frontier.studies.algorithmic_music_royalty_streaming_n4.study import build_tpm_and_cm; "
                    "tpm, _ = build_tpm_and_cm(0.5, 0.5, 'XOR', 0.05); "
                    "ExplicitTPM(tpm).conditionally_independent()"
                ),
            }
        )

    # 7. maximal_complex() singleton wins, relabeling flips, & NullPhiStructure API mismatch
    singleton_wins = 0
    null_phi_attr_errors = 0
    mc_total = 0
    mc_pts = [((0.0, 0.0), "AND")] if quick else [(pt, r) for pt in ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0), (0.5, 0.5)) for r in RULES]
    for (p, u), rule in mc_pts:
        if True:
            tpm, cm = build_tpm_and_cm(p, u, rule, EPS_MAIN)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for idx in range(16):
                s = tuple((idx >> k) & 1 for k in range(4))
                mc = maximal_complex(net, s)
                mc_total += 1
                try:
                    ni = mc.node_indices
                except AttributeError:
                    null_phi_attr_errors += 1
                    ni = ()
                if len(ni) == 1 and float(mc.phi) > 1e-9:
                    singleton_wins += 1
    if null_phi_attr_errors > 0:
        issues.append(
            {
                "id": "PYPHI-STR-09",
                "title": "maximal_complex() returns NullPhiStructure lacking .node_indices attribute (breaks polymorphism with SystemIrreducibilityAnalysis)",
                "severity": "medium",
                "location": "pyphi/new_big_phi/__init__.py:459",
                "reproduced": True,
                "measured_impact": {
                    "states_checked": mc_total,
                    "null_phi_structure_attribute_errors": null_phi_attr_errors,
                },
                "minimal_reproducer": (
                    "import pyphi; from pyphi.new_big_phi import maximal_complex; "
                    "from org_frontier.studies.algorithmic_music_royalty_streaming_n4.study import build_tpm_and_cm; "
                    "tpm, cm = build_tpm_and_cm(0.0, 0.0, 'AND', 0.05); "
                    "mc = maximal_complex(pyphi.Network(tpm, cm=cm), (0,0,0,0)); print(type(mc), hasattr(mc, 'node_indices'))"
                ),
            }
        )
    if singleton_wins > 0 or c2_res["maximal_complex_relabel_flips"] > 0:
        issues.append(
            {
                "id": "PYPHI-STR-07",
                "title": "maximal_complex() returns singletons or flips tied winners under node relabeling",
                "severity": "medium",
                "location": loc(maximal_complex),
                "reproduced": True,
                "measured_impact": {
                    "states_checked_for_singletons": mc_total,
                    "singleton_wins": singleton_wins,
                    "relabel_checked_positive_states": c2_res["maximal_complex_checked"],
                    "relabel_winner_flips": c2_res["maximal_complex_relabel_flips"],
                },
                "minimal_reproducer": (
                    "import pyphi; from pyphi.new_big_phi import maximal_complex; "
                    "from org_frontier.studies.algorithmic_music_royalty_streaming_n4.study import build_tpm_and_cm; "
                    "tpm, cm = build_tpm_and_cm(0.5, 0.5, 'MAJ', 0.05); "
                    "net = pyphi.Network(tpm, cm=cm); "
                    "print([(i, maximal_complex(net, tuple((i>>k)&1 for k in range(4))).node_indices) for i in range(16)])"
                ),
            }
        )

    # 8. StateUnreachableError message doubling after pickle round-trip (on deterministic eps=0 anchor)
    pickle_doubled = False
    orig_msg = ""
    rt_msg = ""
    tpm_det, cm_det = build_tpm_and_cm(1.0, 0.0, "AND", 0.0)
    net_det = pyphi.Network(tpm_det, cm=cm_det, node_labels=NODE_LABELS)
    for idx in range(16):
        s = tuple((idx >> k) & 1 for k in range(4))
        try:
            Subsystem(net_det, s, (0, 1, 2, 3))
        except StateUnreachableError as exc:
            orig_msg = str(exc)
            exc_rt = pickle.loads(pickle.dumps(exc))
            rt_msg = str(exc_rt)
            if len(rt_msg) > len(orig_msg):
                pickle_doubled = True
            break
    if pickle_doubled:
        issues.append(
            {
                "id": "PYPHI-STR-08",
                "title": "StateUnreachableError doubles its error message after pickle round-trip",
                "severity": "low",
                "location": loc(StateUnreachableError),
                "reproduced": True,
                "measured_impact": {
                    "original_msg_len": len(orig_msg),
                    "unpickled_msg_len": len(rt_msg),
                    "original_msg": orig_msg,
                    "unpickled_msg": rt_msg,
                },
                "minimal_reproducer": (
                    "import pickle; from pyphi.exceptions import StateUnreachableError; "
                    "e = StateUnreachableError((1, 0, 1, 0)); "
                    "print(repr(str(e)), repr(str(pickle.loads(pickle.dumps(e)))))"
                ),
            }
        )

    return {
        "pyphi_version": getattr(pyphi, "__version__", "1.2.1.dev1470+gb78d0e342"),
        "issues_reproduced_count": len(issues),
        "issues": issues,
    }


def evaluate_hypotheses(
    main_results: list[dict],
    noise_results: list[dict],
    audit: dict,
) -> dict:
    by_key = {(r["p"], r["u"], r["rule"]): r for r in main_results}

    # H1: At (p=1.0, u=0.0), R inclusion == 0.0% across all 3 rules, and a subset of {L,P,G} captures 100% of positive states
    h1_rows = [by_key[(1.0, 0.0, rule)] for rule in RULES]
    h1_r_zero = all(r["inc_R_pct"] == 0.0 for r in h1_rows)
    h1_any_pos = any(r["positive_states"] > 0 for r in h1_rows)
    h1_platform_100 = all(
        all("R" not in w for w in r["winner_counts"].keys())
        for r in h1_rows
        if r["positive_states"] > 0
    )
    h1_supported = h1_r_zero and h1_any_pos and h1_platform_100

    # H2: Moving (1.0, 0.0) -> (1.0, 1.0) raises R inclusion > 50% in >= 2 rules, yet unique 4-node wins < 50% in every rule
    h2_rows = [by_key[(1.0, 1.0, rule)] for rule in RULES]
    h2_r_gt50_rules = sum(1 for r in h2_rows if r["positive_states"] > 0 and r["inc_R_pct"] > 50.0)
    h2_4node_lt50_all = all(
        (r["unique_4node_wins"] / r["positive_states"] < 0.50) if r["positive_states"] > 0 else True
        for r in h2_rows
    )
    h2_supported = (h2_r_gt50_rules >= 2) and h2_4node_lt50_all

    # H3: At (p=0.0, u=1.0), P and G inclusion == 0.0% across all 3 rules, and {R,L} is unique winner on 100% of positive states in all 3 rules
    h3_rows = [by_key[(0.0, 1.0, rule)] for rule in RULES]
    h3_supported = all(
        r["positive_states"] > 0
        and r["inc_P_pct"] == 0.0
        and r["inc_G_pct"] == 0.0
        and r["unique_winner_counts"].get("RL", 0) == r["positive_states"]
        for r in h3_rows
    )

    # H4: Across main grid, mean clamped Phi_4 strictly obeys XOR > AND > MAJ
    rule_means = {
        rule: float(np.mean([r["mean_phi4_clamped"] for r in main_results if r["rule"] == rule]))
        for rule in RULES
    }
    h4_supported = rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"]

    # H5: Monotonic noise decay across EPS_SWEEP over the 5 anchors
    noise_by_rule_eps: dict[str, dict[float, float]] = {}
    for rule in RULES:
        noise_by_rule_eps[rule] = {}
        for eps in EPS_SWEEP:
            vals = [r["mean_phi4_clamped"] for r in noise_results if r["rule"] == rule and abs(r["eps"] - eps) < 1e-12]
            noise_by_rule_eps[rule][eps] = float(np.mean(vals)) if vals else 0.0

    h5_monotone = all(
        all(
            noise_by_rule_eps[rule][EPS_SWEEP[i + 1]] <= noise_by_rule_eps[rule][EPS_SWEEP[i]] + 1e-9
            for i in range(len(EPS_SWEEP) - 1)
        )
        for rule in RULES
    )
    h5_pos_at_001 = sum(1 for rule in RULES if noise_by_rule_eps[rule][0.01] > 1e-9)
    h5_zero_at_050 = all(noise_by_rule_eps[rule][0.50] == 0.0 for rule in RULES)
    h5_supported = h5_monotone and (h5_pos_at_001 >= 2) and h5_zero_at_050

    # H6: >= 5 distinct upstream PyPhi 4.0 issues reproduced
    h6_supported = audit["issues_reproduced_count"] >= 5

    return {
        "H1": {
            "verdict": "SUPPORTED" if h1_supported else "REFUTED",
            "details": {
                rule: {
                    "inc_R_pct": by_key[(1.0, 0.0, rule)]["inc_R_pct"],
                    "positive_states": by_key[(1.0, 0.0, rule)]["positive_states"],
                    "top_winner": by_key[(1.0, 0.0, rule)]["top_winner"],
                    "winner_counts": by_key[(1.0, 0.0, rule)]["winner_counts"],
                }
                for rule in RULES
            },
        },
        "H2": {
            "verdict": "SUPPORTED" if h2_supported else "REFUTED",
            "r_gt50_rules": h2_r_gt50_rules,
            "all_4node_lt50": h2_4node_lt50_all,
            "details": {
                rule: {
                    "inc_R_pct": by_key[(1.0, 1.0, rule)]["inc_R_pct"],
                    "positive_states": by_key[(1.0, 1.0, rule)]["positive_states"],
                    "unique_4node_wins": by_key[(1.0, 1.0, rule)]["unique_4node_wins"],
                    "any_4node_wins": by_key[(1.0, 1.0, rule)]["any_4node_wins"],
                    "top_winner": by_key[(1.0, 1.0, rule)]["top_winner"],
                    "winner_counts": by_key[(1.0, 1.0, rule)]["winner_counts"],
                }
                for rule in RULES
            },
        },
        "H3": {
            "verdict": "SUPPORTED" if h3_supported else "REFUTED",
            "details": {
                rule: {
                    "inc_R_pct": by_key[(0.0, 1.0, rule)]["inc_R_pct"],
                    "inc_L_pct": by_key[(0.0, 1.0, rule)]["inc_L_pct"],
                    "inc_P_pct": by_key[(0.0, 1.0, rule)]["inc_P_pct"],
                    "inc_G_pct": by_key[(0.0, 1.0, rule)]["inc_G_pct"],
                    "positive_states": by_key[(0.0, 1.0, rule)]["positive_states"],
                    "unique_RL_wins": by_key[(0.0, 1.0, rule)]["unique_winner_counts"].get("RL", 0),
                }
                for rule in RULES
            },
        },
        "H4": {
            "verdict": "SUPPORTED" if h4_supported else "REFUTED",
            "rule_mean_phi4_clamped": rule_means,
        },
        "H5": {
            "verdict": "SUPPORTED" if h5_supported else "REFUTED",
            "monotone": h5_monotone,
            "pos_at_001_rules": h5_pos_at_001,
            "zero_at_050_all": h5_zero_at_050,
            "noise_by_rule_eps": noise_by_rule_eps,
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_supported else "REFUTED",
            "issues_reproduced_count": audit["issues_reproduced_count"],
        },
    }


def run_study(quick: bool = False, jobs: int = 2) -> None:
    t_start = time.perf_counter()
    jobs = max(1, min(jobs, 2))
    pyphi_hash_before = hash_pyphi_tree()

    if quick:
        main_tasks = [
            {"section": "main_quick", "p": p, "u": u, "rule": rule, "eps": EPS_MAIN}
            for p, u in ((1.0, 0.0), (1.0, 1.0), (0.0, 1.0))
            for rule in RULES
        ]
        c1_tasks = [
            {"section": "C1_decoupled_R", "p": 1.0, "u": 0.0, "rule": rule, "eps": EPS_MAIN, "decouple_r": True}
            for rule in RULES
        ]
        c3_tasks = [
            {"section": "C3_eps050", "p": 0.50, "u": 0.50, "rule": rule, "eps": 0.50}
            for rule in RULES
        ]
        all_tasks = main_tasks + c1_tasks + c3_tasks
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(evaluate_system, all_tasks))
        main_res = [r for r in results if r["section"] == "main_quick"]
        c1_res = [r for r in results if r["section"] == "C1_decoupled_R"]
        c3_res = [r for r in results if r["section"] == "C3_eps050"]
        c2_res = run_c2_relabeling([(1.0, 0.0)])
        audit = run_pyphi_audit(main_res, [], c2_res, quick=True)

        c1_pass = all(r["inc_R_pct"] == 0.0 and r["max_phi4_clamped"] == 0.0 for r in c1_res)
        c3_pass = all(r["max_phi4_clamped"] == 0.0 and r["mean_max_phi"] == 0.0 for r in c3_res)
        by_key = {(r["p"], r["u"], r["rule"]): r for r in main_res}
        pyphi_hash_after = hash_pyphi_tree()
        hash_ok = pyphi_hash_before["tree_sha256"] == pyphi_hash_after["tree_sha256"]
        elapsed = time.perf_counter() - t_start

        print(f"PYPHI_INTEGRITY: {'PASS' if hash_ok else 'FAIL'} ({pyphi_hash_after['py_file_count']} files)")
        print(f"C1_R_DECOUPLED: {'PASS' if c1_pass else 'FAIL'}")
        print(
            f"C2_RELABEL_INVARIANCE: {'PASS' if c2_res['pass'] else 'FAIL'} "
            f"(checked={c2_res['checked_positive_states']} max_dphi4={c2_res['max_dphi4']:.2e})"
        )
        print(f"C3_EPS050_COLLAPSE: {'PASS' if c3_pass else 'FAIL'}")
        for rule in RULES:
            r10 = by_key[(1.0, 0.0, rule)]
            r11 = by_key[(1.0, 1.0, rule)]
            r01 = by_key[(0.0, 1.0, rule)]
            print(
                f"ANCHOR {rule}: (1,0) inc_R={r10['inc_R_pct']:.1f}% top={r10['top_winner']} | "
                f"(1,1) inc_R={r11['inc_R_pct']:.1f}% u4={r11['unique_4node_wins']}/{r11['positive_states']} top={r11['top_winner']} | "
                f"(0,1) inc_P={r01['inc_P_pct']:.1f}% inc_G={r01['inc_G_pct']:.1f}% top={r01['top_winner']}"
            )
        print(f"PYPHI_AUDIT_ISSUES: {audit['issues_reproduced_count']}")
        print(f"QUICK OK ({elapsed:.2f}s)")
        return

    # Full run
    main_tasks = [
        {"section": "main_grid", "p": p, "u": u, "rule": rule, "eps": EPS_MAIN}
        for p in P_GRID
        for u in U_GRID
        for rule in RULES
    ]
    noise_tasks = [
        {"section": "noise_sweep", "p": p, "u": u, "rule": rule, "eps": eps}
        for p, u in ANCHORS
        for eps in EPS_SWEEP
        if abs(eps - EPS_MAIN) > 1e-12
        for rule in RULES
    ]
    det_tasks = [
        {"section": "deterministic_anchor", "p": p, "u": u, "rule": rule, "eps": 0.0}
        for p, u in CORNERS
        for rule in RULES
    ]
    c1_tasks = [
        {"section": "C1_decoupled_R", "p": 1.0, "u": 0.0, "rule": rule, "eps": EPS_MAIN, "decouple_r": True}
        for rule in RULES
    ]

    all_tasks = main_tasks + noise_tasks + det_tasks + c1_tasks
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        results = list(ex.map(evaluate_system, all_tasks))

    main_res = [r for r in results if r["section"] == "main_grid"]
    noise_extra = [r for r in results if r["section"] == "noise_sweep"]
    # Combine eps=0.05 anchor rows from main_res with noise_extra for full 75-cell noise sweep
    anchor_set = set(ANCHORS)
    noise_all = [r for r in main_res if (r["p"], r["u"]) in anchor_set] + noise_extra
    det_res = [r for r in results if r["section"] == "deterministic_anchor"]
    c1_res = [r for r in results if r["section"] == "C1_decoupled_R"]
    c3_res = [r for r in noise_extra if abs(r["eps"] - 0.50) < 1e-12]

    c2_res = run_c2_relabeling([(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.50, 0.50)])
    audit = run_pyphi_audit(main_res, det_res, c2_res, quick=False)
    hypotheses = evaluate_hypotheses(main_res, noise_all, audit)

    c1_pass = all(r["inc_R_pct"] == 0.0 and r["max_phi4_clamped"] == 0.0 for r in c1_res)
    c3_pass = all(r["max_phi4_clamped"] == 0.0 and r["mean_max_phi"] == 0.0 for r in c3_res)
    pyphi_hash_after = hash_pyphi_tree()
    hash_ok = pyphi_hash_before["tree_sha256"] == pyphi_hash_after["tree_sha256"]

    total_systems = len(all_tasks)
    total_sia_calls = sum(r["sia_calls"] for r in results) + c2_res["sia_calls"]
    elapsed = time.perf_counter() - t_start

    out_dir = pathlib.Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Save CSV
    csv_fields = [
        "section", "p", "u", "rule", "eps", "decouple_r", "cm_edges", "sia_calls",
        "reachable_states", "unreachable_states", "positive_states", "tied_states",
        "unique_4node_wins", "any_4node_wins", "mean_phi4_clamped", "max_phi4_clamped",
        "mean_max_phi", "inc_R_pct", "inc_L_pct", "inc_P_pct", "inc_G_pct",
        "top_winner", "negative_raw_phi_count", "min_raw_phi",
    ]
    with (out_dir / "grid_results.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields)
        writer.writeheader()
        for r in results:
            writer.writerow({k: r[k] for k in csv_fields})

    summary = {
        "study": "algorithmic_music_royalty_streaming_n4",
        "pyphi_version": "1.2.1.dev1470+gb78d0e342",
        "graphillion_stub_disclosed": True,
        "pyphi_integrity": {
            "pass": hash_ok,
            "before": pyphi_hash_before,
            "after": pyphi_hash_after,
        },
        "scale": {
            "total_systems": total_systems,
            "main_grid_systems": len(main_res),
            "noise_sweep_extra_systems": len(noise_extra),
            "deterministic_anchor_systems": len(det_res),
            "c1_systems": len(c1_res),
            "total_exact_sia_calls": total_sia_calls,
            "runtime_seconds": round(elapsed, 2),
        },
        "controls": {
            "C1_R_decoupled": {
                "pass": c1_pass,
                "max_inc_R_pct": max(r["inc_R_pct"] for r in c1_res),
                "max_phi4_clamped": max(r["max_phi4_clamped"] for r in c1_res),
            },
            "C2_relabel_invariance": c2_res,
            "C3_eps050_collapse": {
                "pass": c3_pass,
                "systems_checked": len(c3_res),
                "max_phi4_clamped": max(r["max_phi4_clamped"] for r in c3_res),
                "max_mean_max_phi": max(r["mean_max_phi"] for r in c3_res),
            },
        },
        "hypotheses": hypotheses,
        "deterministic_anchors": [
            {
                "p": r["p"],
                "u": r["u"],
                "rule": r["rule"],
                "reachable_states": r["reachable_states"],
                "unreachable_states": r["unreachable_states"],
                "positive_states": r["positive_states"],
                "unique_4node_wins": r["unique_4node_wins"],
                "mean_phi4_clamped": r["mean_phi4_clamped"],
                "inc_R_pct": r["inc_R_pct"],
                "top_winner": r["top_winner"],
            }
            for r in det_res
        ],
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"FULL RUN COMPLETE in {elapsed:.2f}s | systems={total_systems} | sia_calls={total_sia_calls}")
    print(f"PYPHI_INTEGRITY: {'PASS' if hash_ok else 'FAIL'} ({pyphi_hash_after['tree_sha256'][:16]}...)")
    print(f"CONTROLS: C1={'PASS' if c1_pass else 'FAIL'} C2={'PASS' if c2_res['pass'] else 'FAIL'} C3={'PASS' if c3_pass else 'FAIL'}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {hk}: {hypotheses[hk]['verdict']}")
    print(f"PYPHI_AUDIT: {audit['issues_reproduced_count']} issues reproduced")


def main() -> None:
    ap = argparse.ArgumentParser(description="Streaming Music Algorithmic Playlist & Royalty Pool Triad (n=4)")
    ap.add_argument("--quick", action="store_true", help="Run fast CI verification subset (<40s)")
    ap.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = ap.parse_args()
    run_study(quick=args.quick, jobs=args.jobs)


if __name__ == "__main__":
    main()
