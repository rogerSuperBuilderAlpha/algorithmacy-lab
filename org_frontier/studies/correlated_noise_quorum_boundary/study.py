"""Exact (eta, rho) phase boundary for full-group maximal complexes in interior weighted-quorum classes.

Follow-up to PR #1577 (org_frontier/studies/weighted_quorum_correlated_noise).
Pre-registered hypotheses are in hypotheses.md (Commit 1: 6cd65348).

Run from the repo root:
    python -m org_frontier.studies.correlated_noise_quorum_boundary.study --quick
    python -m org_frontier.studies.correlated_noise_quorum_boundary.study --write --jobs 2
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
import warnings
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import Direction, new_big_phi  # noqa: E402
from pyphi.models.subsystem import SystemStateSpecification  # noqa: E402
from pyphi.new_big_phi import system_intrinsic_information  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    cm_numeric,
    gate_c1,
    labels_for,
    table_of,
)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

# All 10 interior monotone weighted-quorum classes for n in {3, 4}
INTERIOR_CLASSES = [
    # (id, weights, q, kind, self_dual, unique_leader)
    ("111q2", (1, 1, 1), 2, "counting_interior", True, False),
    ("211q2", (2, 1, 1), 2, "asymmetric", False, True),
    ("1111q2", (1, 1, 1, 1), 2, "counting_interior", False, False),
    ("2111q2", (2, 1, 1, 1), 2, "asymmetric", False, True),
    ("2111q3", (2, 1, 1, 1), 3, "asymmetric", True, True),
    ("2211q2", (2, 2, 1, 1), 2, "asymmetric", False, False),
    ("2211q3", (2, 2, 1, 1), 3, "asymmetric", False, False),
    ("3111q3", (3, 1, 1, 1), 3, "asymmetric", False, True),
    ("3211q3", (3, 2, 1, 1), 3, "asymmetric", False, True),
    ("3221q4", (3, 2, 2, 1), 4, "asymmetric", False, True),
]

CLASS_BY_ID = {c[0]: c for c in INTERIOR_CLASSES}
SELF_DUAL_IDS = [c[0] for c in INTERIOR_CLASSES if c[4]]
UNIQUE_LEADER_IDS = [c[0] for c in INTERIOR_CLASSES if c[5]]
N3_IDS = [c[0] for c in INTERIOR_CLASSES if len(c[1]) == 3]
N4_IDS = [c[0] for c in INTERIOR_CLASSES if len(c[1]) == 4]

# Tier 1: 10-class census (10 x 4 x 3 = 120 cells)
TIER1_ETAS = (0.20, 0.35, 0.40, 0.45)
TIER1_RHOS = (0.50, 0.75, 0.90)

# Tier 2: 6 x 8 = 48-point fine boundary grid
FINE_ETAS = (0.20, 0.25, 0.30, 0.35, 0.40, 0.45)
FINE_RHOS = (0.50, 0.60, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95)
TIER2_BASE_CLASSES = ("1111q2", "2211q3", "111q2", "211q2")

# Fast deterministic CI subset (< 20 s)
QUICK_CASES = [
    ("111q2", 0.20, 0.50),
    ("211q2", 0.40, 0.75),
    ("1111q2", 0.40, 0.50),
    ("1111q2", 0.40, 0.75),
    ("2211q3", 0.40, 0.75),
    ("3221q4", 0.40, 0.50),
]


def correlated_tpm(table: tuple[int, ...], n: int, eta: float, rho: float) -> np.ndarray:
    """Mixture: with prob rho one shared flip of all observed bits, else independent flips."""
    tpm = np.zeros((2 ** (n + 1), n + 1))
    full = (1 << n) - 1
    for state in range(len(tpm)):
        actual = state >> 1
        p = 0.0
        for observed, output in enumerate(table):
            d = (actual ^ observed).bit_count()
            indep = (eta ** d) * ((1.0 - eta) ** (n - d))
            shared = (eta if observed == (actual ^ full) else 0.0) + (
                (1.0 - eta) if observed == actual else 0.0
            )
            p += output * (rho * shared + (1.0 - rho) * indep)
        tpm[state, 0] = p
        tpm[state, 1:] = state & 1
    return tpm


def tie_robustness_for_full(
    net: pyphi.Network,
    state: tuple[int, ...],
    second_best_sub_phi: float,
    st_top: float,
) -> dict:
    """Enumerate all tied maximal intrinsic-information (cause, effect) states on the full subsystem."""
    sub = pyphi.Subsystem(net, state, net.node_indices)
    sys_state = system_intrinsic_information(sub)
    cause_ties = list(sys_state[Direction.CAUSE].ties)
    effect_ties = list(sys_state[Direction.EFFECT].ties)
    phis: list[float] = []
    pair_details = []
    for c_tie in cause_ties:
        for e_tie in effect_ties:
            spec = SystemStateSpecification(cause=c_tie, effect=e_tie)
            sia_val = new_big_phi.sia(sub, system_state=spec)
            phi_f = float(sia_val.phi)
            phis.append(phi_f)
            pair_details.append(
                {
                    "cause_state": "".join(str(b) for b in c_tie.state),
                    "effect_state": "".join(str(b) for b in e_tie.state),
                    "phi": phi_f,
                    "partition": str(sia_val.partition) if sia_val.partition is not None else "None",
                }
            )
    phi_min = min(phis)
    phi_max = max(phis)
    phi_spread = phi_max - phi_min
    return {
        "state": "".join(str(b) for b in state),
        "n_cause_ties": len(cause_ties),
        "n_effect_ties": len(effect_ties),
        "n_state_pairs": len(phis),
        "phi_min": phi_min,
        "phi_max": phi_max,
        "phi_spread": phi_spread,
        "all_still_full_in_top": bool(phi_min >= st_top - PHI_EPS),
        "all_still_unique": bool(phi_min > second_best_sub_phi + PHI_EPS),
        "second_best_sub_phi": second_best_sub_phi,
        "pairs": pair_details,
    }


def eval_case(args: tuple[str, float, float]) -> dict:
    cid, eta, rho = args
    _, weights, q, kind, self_dual, unique_leader = CLASS_BY_ID[cid]
    n = len(weights)
    t0 = time.time()
    labels = labels_for(n)
    table = table_of(weights, q)
    tpm = correlated_tpm(table, n, eta, rho)
    cm = cm_numeric(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    full = tuple(range(n + 1))
    full_label = "".join(labels)

    whole_max = 0.0
    whole_min = 0.0
    top_phi = 0.0
    per_state = []
    warn_msgs: list[str] = []
    state_phis_map: dict[tuple[int, ...], tuple[dict[tuple[int, ...], float], float]] = {}

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        for index in reachable_states(tpm, n + 1):
            state = tuple((index >> i) & 1 for i in range(n + 1))
            subs = list(new_big_phi.reachable_subsystems(net, net.node_indices, state))
            phis: dict[tuple[int, ...], float] = {}
            whole_cut = None
            for s in subs:
                sia_val = new_big_phi.sia(s)
                key = tuple(s.node_indices)
                val = float(sia_val.phi)
                phis[key] = val
                if key == full:
                    whole_cut = str(sia_val.partition) if sia_val.partition is not None else "None"
            w_val = phis.get(full, 0.0)
            whole_max = max(whole_max, w_val)
            whole_min = min(whole_min, w_val)
            st_top = max(phis.values()) if phis else 0.0
            if st_top > PHI_EPS:
                st_ties = sorted(
                    (k for k, v in phis.items() if st_top - v <= PHI_EPS),
                    key=lambda k: (len(k), k),
                )
            else:
                st_ties = []
            top_phi = max(top_phi, st_top)
            state_phis_map[state] = (phis, st_top)
            per_state.append(
                {
                    "state": "".join(str(b) for b in state),
                    "whole_phi": w_val,
                    "whole_cut": whole_cut,
                    "top_phi": st_top,
                    "ties": ["".join(labels[i] for i in k) for k in st_ties],
                    "n_subsystems": len(subs),
                }
            )
        for w in caught:
            warn_msgs.append(f"{w.category.__name__}: {w.message}")

    top_ties_set: set[str] = set()
    top_states: list[str] = []
    breaking_states: list[str] = []
    if top_phi > PHI_EPS:
        for st in per_state:
            if top_phi - st["top_phi"] <= PHI_EPS:
                top_states.append(st["state"])
                top_ties_set.update(st["ties"])
                if full_label in st["ties"]:
                    breaking_states.append(st["state"])

    top_ties = sorted(top_ties_set, key=lambda s: (len(s), s))
    full_in_top = full_label in top_ties_set
    full_is_unique = full_in_top and (top_ties == [full_label])
    ratio = (top_phi / whole_max) if whole_max > PHI_EPS else None
    neg_states = [st["state"] for st in per_state if st["whole_phi"] < -PHI_EPS]

    # Run full tie-robustness audit on every breaking state when full_in_top is True
    tie_audits = []
    if full_in_top:
        for st_str in breaking_states:
            state_tuple = tuple(int(c) for c in st_str)
            phis, st_top = state_phis_map[state_tuple]
            other_vals = [v for k, v in phis.items() if k != full]
            second_best = max(other_vals) if other_vals else 0.0
            tie_audits.append(tie_robustness_for_full(net, state_tuple, second_best, st_top))

    return {
        "id": cid,
        "n": n,
        "weights": list(weights),
        "q": q,
        "kind": kind,
        "self_dual": self_dual,
        "unique_leader": unique_leader,
        "eta": eta,
        "rho": rho,
        "whole_phi": whole_max,
        "min_whole_phi": whole_min,
        "has_neg_whole_phi": len(neg_states) > 0,
        "neg_whole_states": neg_states,
        "top_phi": top_phi,
        "ratio": ratio,
        "top_ties": top_ties,
        "top_states": top_states,
        "breaking_states": breaking_states,
        "full_in_top": full_in_top,
        "full_is_unique": full_is_unique,
        "tie_audits": tie_audits,
        "per_state": per_state,
        "warnings": sorted(set(warn_msgs)),
        "seconds": round(time.time() - t0, 2),
    }


def format_row(r: dict) -> str:
    ratio_s = f"{r['ratio']:8.4f}" if r["ratio"] is not None else "       -"
    ties_s = ",".join(r["top_ties"]) if r["top_ties"] else "-"
    brk_s = f" brk={','.join(r['breaking_states'])}" if r["breaking_states"] else ""
    neg_s = (
        f" neg={r['min_whole_phi']:.6f}({','.join(r['neg_whole_states'])})"
        if r["neg_whole_states"]
        else ""
    )
    flag = "UNIQ" if r["full_is_unique"] else ("TIE " if r["full_in_top"] else "NO  ")
    return (
        f"{r['id']:<7} eta={r['eta']:<4.2f} rho={r['rho']:<4.2f} "
        f"whole={r['whole_phi']:.6f} top={r['top_phi']:.6f} "
        f"ratio={ratio_s} full={flag} ties=[{ties_s}]{brk_s}{neg_s}"
    )


def check_c2_anchors(by_key: dict[tuple[str, float, float], dict]) -> tuple[bool, dict]:
    checks = {}
    a1 = by_key[("1111q2", 0.40, 0.75)]
    checks["1111q2_0.40_0.75"] = (
        abs(a1["whole_phi"] - 0.035693) <= 1e-5
        and abs(a1["top_phi"] - 0.035693) <= 1e-5
        and abs(a1["min_whole_phi"] - (-0.045487)) <= 1e-5
        and a1["top_ties"] == ["SP1P2P3P4"]
        and a1["full_in_top"]
    )
    a2 = by_key[("2211q3", 0.40, 0.75)]
    checks["2211q3_0.40_0.75"] = (
        abs(a2["whole_phi"] - 0.019262) <= 1e-5
        and abs(a2["top_phi"] - 0.019262) <= 1e-5
        and abs(a2["min_whole_phi"] - (-0.048069)) <= 1e-5
        and a2["top_ties"] == ["SP1", "SP2", "SP1P2", "SP3P4", "SP1P3P4", "SP2P3P4", "SP1P2P3P4"]
        and a2["full_in_top"]
    )
    a3 = by_key[("111q2", 0.20, 0.50)]
    checks["111q2_0.20_0.50"] = (
        abs(a3["whole_phi"] - 0.017822) <= 1e-5
        and abs(a3["top_phi"] - 0.071286) <= 1e-5
        and not a3["full_in_top"]
    )
    a4 = by_key[("3221q4", 0.40, 0.50)]
    checks["3221q4_0.40_0.50"] = (
        abs(a4["whole_phi"] - 0.029431) <= 1e-5
        and abs(a4["top_phi"] - 0.046235) <= 1e-5
        and a4["top_ties"] == ["SP1"]
        and not a4["full_in_top"]
    )
    return all(checks.values()), checks


def score_full(rows: list[dict], extra_tier2_classes: list[str]) -> dict:
    by_key = {(r["id"], r["eta"], r["rho"]): r for r in rows}
    c2_ok, c2_details = check_c2_anchors(by_key)

    tier1_rows = [
        by_key[(c[0], e, r)]
        for c in INTERIOR_CLASSES
        for e in TIER1_ETAS
        for r in TIER1_RHOS
    ]
    n3_tier2_rows = [
        by_key[(cid, e, r)]
        for cid in N3_IDS
        for e in FINE_ETAS
        for r in FINE_RHOS
    ]
    h1_scope = list({(r["id"], r["eta"], r["rho"]): r for r in (tier1_rows + n3_tier2_rows)}.values())

    # H1: class restriction & self-dual immunity
    h1_self_dual_viol = [
        (r["id"], r["eta"], r["rho"]) for r in rows if r["self_dual"] and r["full_in_top"]
    ]
    h1_unique_leader_viol = [
        (r["id"], r["eta"], r["rho"], r["top_ties"])
        for r in rows
        if r["unique_leader"] and (r["full_in_top"] or r["top_ties"] != ["SP1"])
    ]
    h1_other_breakers = [
        (r["id"], r["eta"], r["rho"], r["top_ties"])
        for r in rows
        if r["full_in_top"] and r["id"] not in ("1111q2", "2211q3")
    ]
    h1_ok = (
        len(h1_self_dual_viol) == 0
        and len(h1_unique_leader_viol) == 0
        and len(h1_other_breakers) == 0
    )

    # H2: extended high-(eta, rho) phase island on 1111q2 and 2211q3 with persistence to rho=0.95 at eta=0.40
    h2_summary = {}
    h2_ok = True
    for cid in ("1111q2", "2211q3"):
        fine_rows = [by_key[(cid, e, r)] for e in FINE_ETAS for r in FINE_RHOS]
        brk = [r for r in fine_rows if r["full_in_top"]]
        uniq = [r for r in fine_rows if r["full_is_unique"]]
        min_eta = min((r["eta"] for r in brk), default=None)
        min_rho = min((r["rho"] for r in brk), default=None)
        max_rho = max((r["rho"] for r in brk), default=None)
        persists_095_at_040 = by_key[(cid, 0.40, 0.95)]["full_in_top"]
        # Per-eta rho intervals
        intervals = {}
        for e in FINE_ETAS:
            rhos_brk = [r for r in FINE_RHOS if by_key[(cid, e, r)]["full_in_top"]]
            rhos_uniq = [r for r in FINE_RHOS if by_key[(cid, e, r)]["full_is_unique"]]
            intervals[f"{e:.2f}"] = {"full_in_top": rhos_brk, "unique": rhos_uniq}
        h2_summary[cid] = {
            "n_breaking": len(brk),
            "n_unique": len(uniq),
            "min_eta": min_eta,
            "min_rho": min_rho,
            "max_rho": max_rho,
            "persists_095_at_040": persists_095_at_040,
            "intervals_by_eta": intervals,
        }
        cond = (
            len(brk) > 1
            and min_rho is not None
            and min_rho > 0.50
            and min_eta is not None
            and min_eta >= 0.30
            and persists_095_at_040
        )
        h2_ok = h2_ok and cond

    # H3: uniqueness asymmetry (1111q2 >= 50% unique; 2211q3 == 0% unique)
    s1111 = h2_summary["1111q2"]
    s2211 = h2_summary["2211q3"]
    frac_1111 = (s1111["n_unique"] / s1111["n_breaking"]) if s1111["n_breaking"] > 0 else 0.0
    h3_ok = (frac_1111 >= 0.50) and (s2211["n_unique"] == 0)

    # H4: single-state disagreement driver (10000 for n=4, 1000 for n=3)
    all_breaking = [r for r in rows if r["full_in_top"]]
    h4_viol = []
    for r in all_breaking:
        expected_st = "1" + "0" * r["n"]
        if r["breaking_states"] != [expected_st]:
            h4_viol.append((r["id"], r["eta"], r["rho"], r["breaking_states"], expected_st))
    h4_ok = (len(all_breaking) > 0) and (len(h4_viol) == 0)

    # H5: tie-robustness across all tied (cause, effect) states on breaking cells
    h5_viol = []
    max_tie_spread = 0.0
    total_tie_audits = 0
    max_cause_ties = 0
    max_effect_ties = 0
    for r in all_breaking:
        for ta in r["tie_audits"]:
            total_tie_audits += 1
            max_tie_spread = max(max_tie_spread, ta["phi_spread"])
            max_cause_ties = max(max_cause_ties, ta["n_cause_ties"])
            max_effect_ties = max(max_effect_ties, ta["n_effect_ties"])
            if (
                ta["phi_spread"] > PHI_EPS
                or not ta["all_still_full_in_top"]
                or (r["full_is_unique"] and not ta["all_still_unique"])
            ):
                h5_viol.append((r["id"], r["eta"], r["rho"], ta["state"], ta["phi_spread"], ta["all_still_full_in_top"], ta["all_still_unique"]))
    h5_ok = (total_tie_audits > 0) and (len(h5_viol) == 0)

    # H6: negative whole_phi co-occurrence vs state-level disjointness
    brk_with_neg = sum(1 for r in all_breaking if r["has_neg_whole_phi"])
    state_overlaps = [
        (r["id"], r["eta"], r["rho"], sorted(set(r["breaking_states"]) & set(r["neg_whole_states"])))
        for r in all_breaking
        if set(r["breaking_states"]) & set(r["neg_whole_states"])
    ]
    non_brk_nsd = [r for r in rows if (not r["full_in_top"]) and (not r["self_dual"])]
    non_brk_nsd_neg = sum(1 for r in non_brk_nsd if r["has_neg_whole_phi"])
    non_brk_nsd_neg_frac = (non_brk_nsd_neg / len(non_brk_nsd)) if non_brk_nsd else 0.0
    h6_ok = (
        len(all_breaking) > 0
        and brk_with_neg == len(all_breaking)
        and len(state_overlaps) == 0
        and non_brk_nsd_neg_frac > 0.50
    )

    return {
        "n_total_cells": len(rows),
        "n_tier1_cells": len(tier1_rows),
        "n_h1_scope_cells": len(h1_scope),
        "extra_tier2_classes": extra_tier2_classes,
        "controls": {"C2_anchors_pass": c2_ok, "C2_details": c2_details},
        "verdicts": {
            "H1": "SUPPORTED" if h1_ok else "REFUTED",
            "H2": "SUPPORTED" if h2_ok else "REFUTED",
            "H3": "SUPPORTED" if h3_ok else "REFUTED",
            "H4": "SUPPORTED" if h4_ok else "REFUTED",
            "H5": "SUPPORTED" if h5_ok else "REFUTED",
            "H6": "SUPPORTED" if h6_ok else "REFUTED",
        },
        "details": {
            "H1": {
                "self_dual_violations": h1_self_dual_viol,
                "unique_leader_violations": h1_unique_leader_viol,
                "other_breaking_classes": h1_other_breakers,
            },
            "H2": h2_summary,
            "H3": {
                "1111q2_unique_frac": frac_1111,
                "1111q2_unique_count": s1111["n_unique"],
                "1111q2_breaking_count": s1111["n_breaking"],
                "2211q3_unique_count": s2211["n_unique"],
                "2211q3_breaking_count": s2211["n_breaking"],
            },
            "H4": {
                "n_breaking_cells": len(all_breaking),
                "violations": h4_viol,
            },
            "H5": {
                "total_tie_audits": total_tie_audits,
                "max_tie_spread": max_tie_spread,
                "max_cause_ties": max_cause_ties,
                "max_effect_ties": max_effect_ties,
                "violations": h5_viol,
            },
            "H6": {
                "breaking_cells_total": len(all_breaking),
                "breaking_cells_with_neg": brk_with_neg,
                "state_overlaps": state_overlaps,
                "non_breaking_nsd_total": len(non_brk_nsd),
                "non_breaking_nsd_with_neg": non_brk_nsd_neg,
                "non_breaking_nsd_neg_frac": non_brk_nsd_neg_frac,
                "self_dual_cells_with_neg": sum(1 for r in rows if r["self_dual"] and r["has_neg_whole_phi"]),
            },
        },
    }


def run_pyphi_audit(rows: list[dict], elapsed_s: float) -> dict:
    """Standing PyPhi upstream audit: collect run telemetry + targeted reproducers."""
    total_warnings = sum(len(r["warnings"]) for r in rows)
    cells_neg = sum(1 for r in rows if r["has_neg_whole_phi"])
    states_neg = sum(len(r["neg_whole_states"]) for r in rows)
    min_phi_row = min(rows, key=lambda r: r["min_whole_phi"])
    cells_multi_tie = sum(1 for r in rows if len(r["top_ties"]) >= 2)
    pos_states = sum(1 for r in rows for st in r["per_state"] if st["top_phi"] > PHI_EPS)
    multi_tie_states = sum(1 for r in rows for st in r["per_state"] if len(st["ties"]) >= 2)

    # Probe 1: maximal_complex() silent tie-dropping on 2211q3 (0.40, 0.75) state 10000 (7-way tie incl. full group)
    t2211 = table_of((2, 2, 1, 1), 3)
    tpm2211 = correlated_tpm(t2211, 4, 0.40, 0.75)
    net2211 = pyphi.Network(tpm2211, cm=cm_numeric(tpm2211), node_labels=labels_for(4))
    mc_2211 = new_big_phi.maximal_complex(net2211, (1, 0, 0, 0, 0))
    mc_2211_nodes = "".join(labels_for(4)[i] for i in mc_2211.node_indices)

    # Probe 2: PRECISION sensitivity check on 1111q2 boundary cells (PRECISION=6 vs default 12)
    t1111 = table_of((1, 1, 1, 1), 2)
    precision_checks = []
    orig_prec = pyphi.config.PRECISION
    for eta_p, rho_p in [(0.40, 0.70), (0.40, 0.75), (0.40, 0.80), (0.45, 0.75)]:
        tpm_p = correlated_tpm(t1111, 4, eta_p, rho_p)
        net_p = pyphi.Network(tpm_p, cm=cm_numeric(tpm_p), node_labels=labels_for(4))
        sub_p = pyphi.Subsystem(net_p, (1, 0, 0, 0, 0), net_p.node_indices)
        pyphi.config.PRECISION = 12
        sia_12 = new_big_phi.sia(sub_p)
        pyphi.config.PRECISION = 6
        sia_6 = new_big_phi.sia(sub_p)
        precision_checks.append(
            {
                "cell": f"1111q2 eta={eta_p:.2f} rho={rho_p:.2f}",
                "phi_prec12": float(sia_12.phi),
                "phi_prec6": float(sia_6.phi),
                "diff": abs(float(sia_12.phi) - float(sia_6.phi)),
                "part_same": str(sia_12.partition) == str(sia_6.partition),
            }
        )
    pyphi.config.PRECISION = orig_prec

    # Probe 3: CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA cache-thrashing benchmark on 1111q2 (0.40, 0.75) 5 tied cause states
    tpm1111 = correlated_tpm(t1111, 4, 0.40, 0.75)
    net1111 = pyphi.Network(tpm1111, cm=cm_numeric(tpm1111), node_labels=labels_for(4))
    sub1111 = pyphi.Subsystem(net1111, (1, 0, 0, 0, 0), net1111.node_indices)
    sys_st = system_intrinsic_information(sub1111)
    c_ties = list(sys_st[Direction.CAUSE].ties)
    e_ties = list(sys_st[Direction.EFFECT].ties)
    orig_clear = pyphi.config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA

    pyphi.config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA = True
    t_start = time.perf_counter()
    for ct in c_ties:
        for et in e_ties:
            new_big_phi.sia(sub1111, system_state=SystemStateSpecification(cause=ct, effect=et))
    dt_clear_true = time.perf_counter() - t_start

    pyphi.config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA = False
    sub1111.clear_caches()
    t_start = time.perf_counter()
    for ct in c_ties:
        for et in e_ties:
            new_big_phi.sia(sub1111, system_state=SystemStateSpecification(cause=ct, effect=et))
    dt_clear_false = time.perf_counter() - t_start
    pyphi.config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA = orig_clear

    # Probe 4: Negative-Phi permutation symmetry breaking on interior boundary class 2211q3 vs 1122q3 at (0.40, 0.75) state 01111
    t1122 = table_of((1, 1, 2, 2), 3)
    tpm1122 = correlated_tpm(t1122, 4, 0.40, 0.75)
    net1122 = pyphi.Network(tpm1122, cm=cm_numeric(tpm1122), node_labels=labels_for(4))
    sia_2211_01111 = new_big_phi.sia(pyphi.Subsystem(net2211, (0, 1, 1, 1, 1), net2211.node_indices))
    sia_1122_01111 = new_big_phi.sia(pyphi.Subsystem(net1122, (0, 1, 1, 1, 1), net1122.node_indices))

    return {
        "study": "correlated_noise_quorum_boundary",
        "pyphi_pin": "b78d0e342",
        "python_version": sys.version.split()[0],
        "graphillion_stub": True,
        "run_stats": {
            "n_cells": len(rows),
            "elapsed_seconds": round(elapsed_s, 2),
            "warnings_count": total_warnings,
            "cells_with_negative_whole_phi": cells_neg,
            "states_with_negative_whole_phi": states_neg,
            "min_whole_phi_observed": min_phi_row["min_whole_phi"],
            "min_whole_phi_cell": f"{min_phi_row['id']} eta={min_phi_row['eta']:.2f} rho={min_phi_row['rho']:.2f}",
            "cells_with_multiple_tied_max_complexes": cells_multi_tie,
            "states_with_multiple_tied_max_complexes": multi_tie_states,
            "positive_states_total": pos_states,
        },
        "findings": [
            {
                "id": "PYPHI-1",
                "severity": "ergonomics/correctness",
                "title": "maximal_complex() silently masks a 7-way boundary tie on 2211q3 as a single full-group complex SP1P2P3P4, dropping 6 smaller tied subsets",
                "location": "pyphi/new_big_phi/__init__.py:578-582",
                "empirical_scope": f"{multi_tie_states}/{pos_states} positive states across {cells_multi_tie}/{len(rows)} cells had >=2 tied maximal complexes",
                "reproducer": {
                    "system": "2211q3 at eta=0.40, rho=0.75, state=(1,0,0,0,0)",
                    "true_ties": ["SP1", "SP2", "SP1P2", "SP3P4", "SP1P3P4", "SP2P3P4", "SP1P2P3P4"],
                    "maximal_complex_returned_nodes": mc_2211_nodes,
                    "maximal_complex_returned_phi": float(mc_2211.phi),
                    "drops_full_group": mc_2211_nodes != "SP1P2P3P4",
                },
                "suggested_fix": "Expose maximal_complexes() returning all tied maximal complexes (or attach .ties) rather than returning only the first maximizer in generator order.",
            },
            {
                "id": "PYPHI-2",
                "severity": "bug",
                "title": "Negative sia.phi breaks node-permutation invariance on breaking-class interior boundary cells",
                "location": "pyphi/new_big_phi/__init__.py:381-394",
                "empirical_scope": f"{cells_neg}/{len(rows)} cells ({states_neg} reachable states, min {min_phi_row['min_whole_phi']:.6f}) returned negative sia.phi",
                "reproducer": {
                    "system": "2211q3 vs relabeled 1122q3 at eta=0.40, rho=0.75, state=(0,1,1,1,1)",
                    "phi_2211q3": float(sia_2211_01111.phi),
                    "cut_2211q3": str(sia_2211_01111.partition),
                    "phi_1122q3": float(sia_1122_01111.phi),
                    "cut_1122q3": str(sia_1122_01111.partition),
                    "asymmetry": abs(float(sia_2211_01111.phi) - float(sia_1122_01111.phi)),
                },
                "suggested_fix": "Clamp phi at 0 on short-circuit or evaluate all partitions before returning a negative phi, so partition enumeration order cannot break node-relabeling symmetry.",
            },
            {
                "id": "PYPHI-3",
                "severity": "performance",
                "title": "CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA clears subsystem caches between tied (cause, effect) system-state audits",
                "location": "pyphi/new_big_phi/__init__.py:410-411",
                "reproducer": {
                    "system": "1111q2 at eta=0.40, rho=0.75, state=(1,0,0,0,0) (5 tied cause states x 1 effect state)",
                    "n_pairs": len(c_ties) * len(e_ties),
                    "seconds_clear_true": round(dt_clear_true, 4),
                    "seconds_clear_false": round(dt_clear_false, 4),
                    "speedup_ratio": round(dt_clear_true / max(dt_clear_false, 1e-9), 3),
                },
                "suggested_fix": "Provide a batch sia_over_ties() or context flag so evaluating tied SystemStateSpecifications on the same Subsystem reuses TPM/repertoire caches.",
            },
            {
                "id": "PYPHI-4",
                "severity": "stability_check",
                "title": "PRECISION sensitivity check (PRECISION=6 vs 12) on 1111q2 boundary cells",
                "location": "pyphi/new_big_phi/__init__.py:291-295",
                "reproducer": precision_checks,
                "note": "Verifies whether sia_minimization_key rounding causes any jump discontinuity on the correlated-noise quorum boundary.",
            },
            {
                "id": "PYPHI-5",
                "severity": "packaging",
                "title": "Eager 'from graphillion import setset' blocks Python 3.13 import though new_big_phi.sia never calls graphillion",
                "location": "pyphi/combinatorics.py:9 and pyphi/relations.py:9",
                "empirical_scope": f"{len(rows)}/{len(rows)} cells ran exact new_big_phi.sia under Python {sys.version.split()[0]} with a one-file stub graphillion.py without ever invoking setset",
                "suggested_fix": "Make graphillion import lazy/optional inside functions that actually use setset.",
            },
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="Fast deterministic CI subset (< 20 s)")
    parser.add_argument("--write", action="store_true", help="Write results/ artifacts")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker count (max 2)")
    args = parser.parse_args()

    t_all = time.time()
    gate_c1()
    print("C1_GATE=PASS")

    jobs = max(1, min(args.jobs, 2))

    if args.quick:
        with Pool(processes=jobs) as pool:
            rows = list(pool.map(eval_case, QUICK_CASES))
        by_key = {(r["id"], r["eta"], r["rho"]): r for r in rows}
        c2_ok, c2_details = check_c2_anchors(by_key)
        for r in rows:
            print(format_row(r))
        print(f"C2_ANCHORS={'PASS' if c2_ok else 'FAIL'} details={c2_details}")
        print(f"QUICK_SECONDS={time.time() - t_all:.2f}")
        if not c2_ok:
            sys.exit(1)
        return

    # Build Tier 1 + Tier 2 base task set (deduplicated)
    tier1_tasks = [
        (c[0], e, r)
        for c in INTERIOR_CLASSES
        for e in TIER1_ETAS
        for r in TIER1_RHOS
    ]
    tier2_base_tasks = [
        (cid, e, r)
        for cid in TIER2_BASE_CLASSES
        for e in FINE_ETAS
        for r in FINE_RHOS
    ]
    initial_tasks = list(dict.fromkeys(tier1_tasks + tier2_base_tasks))
    print(f"Running {len(initial_tasks)} initial cells (Tier 1 + Tier 2 base) with jobs={jobs}...", flush=True)

    with Pool(processes=jobs) as pool:
        rows = list(pool.map(eval_case, initial_tasks))

    # Adaptive Tier 2b: if any other n=4 class broke in Tier 1, expand it to the full 48-point fine grid
    done_keys = {(r["id"], r["eta"], r["rho"]) for r in rows}
    extra_classes = sorted(
        {
            r["id"]
            for r in rows
            if r["full_in_top"] and r["id"] not in TIER2_BASE_CLASSES
        }
    )
    if extra_classes:
        extra_tasks = [
            (cid, e, r)
            for cid in extra_classes
            for e in FINE_ETAS
            for r in FINE_RHOS
            if (cid, e, r) not in done_keys
        ]
        print(f"Adaptive Tier 2b triggered for {extra_classes}: running {len(extra_tasks)} extra cells...", flush=True)
        with Pool(processes=jobs) as pool:
            rows.extend(pool.map(eval_case, extra_tasks))

    # Sort deterministically
    class_order = {c[0]: i for i, c in enumerate(INTERIOR_CLASSES)}
    rows.sort(key=lambda r: (class_order[r["id"]], r["eta"], r["rho"]))
    elapsed = time.time() - t_all

    summary = score_full(rows, extra_classes)
    audit = run_pyphi_audit(rows, elapsed)

    for r in rows:
        print(format_row(r))
    print("\n=== SUMMARY ===")
    print(json.dumps(summary, indent=2))
    print(f"\nTOTAL_SECONDS={elapsed:.2f}")

    if args.write:
        res_dir = Path(__file__).resolve().parent / "results"
        res_dir.mkdir(parents=True, exist_ok=True)
        with open(res_dir / "results.json", "w") as f:
            json.dump({"summary": summary, "rows": rows}, f, indent=2)
        with open(res_dir / "pyphi_audit.json", "w") as f:
            json.dump(audit, f, indent=2)
        with open(res_dir / "summary.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(
                [
                    "id",
                    "n",
                    "q",
                    "kind",
                    "self_dual",
                    "unique_leader",
                    "eta",
                    "rho",
                    "whole_phi",
                    "min_whole_phi",
                    "has_neg_whole_phi",
                    "top_phi",
                    "ratio",
                    "full_in_top",
                    "full_is_unique",
                    "top_ties",
                    "breaking_states",
                    "neg_whole_states",
                    "tie_audit_pairs",
                    "tie_audit_max_spread",
                    "seconds",
                ]
            )
            for r in rows:
                ta_pairs = sum(ta["n_state_pairs"] for ta in r["tie_audits"])
                ta_spread = max((ta["phi_spread"] for ta in r["tie_audits"]), default=0.0)
                writer.writerow(
                    [
                        r["id"],
                        r["n"],
                        r["q"],
                        r["kind"],
                        r["self_dual"],
                        r["unique_leader"],
                        r["eta"],
                        r["rho"],
                        f"{r['whole_phi']:.12f}",
                        f"{r['min_whole_phi']:.12f}",
                        r["has_neg_whole_phi"],
                        f"{r['top_phi']:.12f}",
                        f"{r['ratio']:.12f}" if r["ratio"] is not None else "",
                        r["full_in_top"],
                        r["full_is_unique"],
                        ";".join(r["top_ties"]),
                        ";".join(r["breaking_states"]),
                        ";".join(r["neg_whole_states"]),
                        ta_pairs,
                        f"{ta_spread:.12e}",
                        r["seconds"],
                    ]
                )


if __name__ == "__main__":
    main()
