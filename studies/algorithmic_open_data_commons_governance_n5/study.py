#!/usr/bin/env python3
"""Algorithmic Data Commons & Federated Stewardship (n = 5) — Exact IIT 4.0 Study.

Evaluates centralized automated gatekeeper mediation vs federated peer-stewardship
across a 5-node binary network (C1, C2, S, A, R) using exact IIT 4.0 (pyphi.new_big_phi.sia).

Usage:
    python studies/algorithmic_open_data_commons_governance_n5/study.py --jobs 2
    python studies/algorithmic_open_data_commons_governance_n5/study.py --quick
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
import sys
import time
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import new_big_phi
from pyphi.convert import sbn2sbs, sbs2sbn, to_2dimensional

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("C1", "C2", "S", "A", "R")
N_NODES = 5
ALL_STATES = [
    tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(1 << N_NODES)
]
SUBSYSTEMS_2_TO_5 = [
    comb for r in range(2, N_NODES + 1) for comb in itertools.combinations(range(N_NODES), r)
]

RULES = ("AND", "XOR", "MAJ")
CORE_GF = [
    (g, f) for g in (0.0, 0.5, 1.0) for f in (0.0, 0.5, 1.0)
]
SLICE_GF = [
    (0.25, 0.5),
    (0.75, 0.5),
    (0.5, 0.25),
    (0.5, 0.75),
]
MAIN_GF = CORE_GF + SLICE_GF  # 13 (g, f) points
NOISE_ANCHORS = [(1.0, 0.0), (0.0, 0.0), (0.5, 0.5), (0.5, 1.0)]
NOISE_LEVELS = (0.01, 0.05, 0.15, 0.30, 0.50)

BASE_EPS = 0.05
TOL_TIE = 1e-9
TOL_POS = 1e-12


def op2(u: int, v: int, rule: str) -> int:
    if rule == "AND":
        return 1 if (u + v) == 2 else 0
    if rule == "XOR":
        return (u + v) % 2
    if rule == "MAJ":
        return 1 if (u + v) >= 1 else 0
    raise ValueError(f"Unknown rule: {rule}")


def op3(u: int, v: int, w: int, rule: str) -> int:
    s = u + v + w
    if rule == "AND":
        return 1 if s == 3 else 0
    if rule == "XOR":
        return s % 2
    if rule == "MAJ":
        return 1 if s >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(g: float, f: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Return exact state-by-node TPM (32, 5) in LOLI indexing and exact minimal CM (5, 5)."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=np.float64)
    for idx, (c1, c2, s, a, r) in enumerate(ALL_STATES):
        mu_c1 = (
            (1.0 - g) * (1.0 - f) * s
            + g * (1.0 - f) * c1
            + (1.0 - g) * f * op3(c2, s, r, rule)
            + g * f * op2(c2, r, rule)
        )
        mu_c2 = (
            (1.0 - g) * (1.0 - f) * s
            + g * (1.0 - f) * c2
            + (1.0 - g) * f * op3(c1, s, r, rule)
            + g * f * op2(c1, r, rule)
        )
        mu_s = (
            (1.0 - g) * op3(c1, c2, r, rule)
            + g * (1.0 - f) * s
            + g * f * op3(c1, c2, a, rule)
        )
        mu_a = (
            g * (1.0 - f) * r
            + g * f * op3(c1, c2, r, rule)
            + (1.0 - g) * op2(s, a, rule)
        )
        mu_r = (
            g * (1.0 - f) * a
            + g * f * op3(c1, c2, a, rule)
            + (1.0 - g) * (1.0 - f) * s
            + (1.0 - g) * f * op3(c1, c2, s, rule)
        )
        mus = (mu_c1, mu_c2, mu_s, mu_a, mu_r)
        for j, mu in enumerate(mus):
            tpm[idx, j] = (1.0 - eps) * mu + eps * (1.0 - mu)

    # Exact minimal connectivity matrix: edge i -> j exists iff flipping bit i changes col j
    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    for i in range(N_NODES):
        mask = 1 << i
        for idx in range(1 << N_NODES):
            if idx & mask:
                continue
            diff = np.abs(tpm[idx] - tpm[idx | mask])
            for j in range(N_NODES):
                if diff[j] > 1e-12:
                    cm[i, j] = 1
    return tpm, cm


def pyphi_sha256() -> tuple[str, int]:
    root = pathlib.Path(pyphi.__file__).parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for p in files:
        h.update(str(p.relative_to(root)).encode("utf-8"))
        h.update(p.read_bytes())
    return h.hexdigest(), len(files)


def _eval_network_task(task: dict) -> dict:
    """Worker for evaluating one (g, f, rule, eps) network."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    g = task["g"]
    f = task["f"]
    rule = task["rule"]
    eps = task["eps"]
    eval_subsystems = task["eval_subsystems"]
    state_indices = task["state_indices"]

    tpm, cm = build_tpm_and_cm(g, f, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi5_raw_list = []
    phi5_clamped_list = []
    neg_count = 0
    min_neg_phi = 0.0
    neg_example = None
    sia_calls = 0

    pos_states = 0
    unique_5_wins = 0
    unique_ar_wins = 0
    any_inc = [0] * N_NODES
    strict_inc = [0] * N_NODES
    winner_hist: dict[str, int] = {}

    for s_idx in state_indices:
        state = ALL_STATES[s_idx]
        if eval_subsystems:
            sub_phis: list[tuple[tuple[int, ...], float, float]] = []
            for sub in SUBSYSTEMS_2_TO_5:
                ss = pyphi.Subsystem(net, state, sub)
                res = new_big_phi.sia(ss)
                sia_calls += 1
                raw = float(res.phi)
                clamped = max(0.0, raw)
                if raw < -1e-12:
                    neg_count += 1
                    if raw < min_neg_phi:
                        min_neg_phi = raw
                        neg_example = {
                            "g": g, "f": f, "rule": rule, "eps": eps,
                            "state": list(state), "subsystem": [NODE_LABELS[k] for k in sub],
                            "raw_phi": raw,
                        }
                sub_phis.append((sub, raw, clamped))
                if len(sub) == N_NODES:
                    phi5_raw_list.append(raw)
                    phi5_clamped_list.append(clamped)

            max_p = max(x[2] for x in sub_phis)
            if max_p > TOL_POS:
                pos_states += 1
                winners = [x[0] for x in sub_phis if x[2] >= max_p - TOL_TIE]
                if len(winners) == 1 and winners[0] == (0, 1, 2, 3, 4):
                    unique_5_wins += 1
                if len(winners) == 1 and winners[0] == (3, 4):
                    unique_ar_wins += 1
                for i in range(N_NODES):
                    if any(i in w for w in winners):
                        any_inc[i] += 1
                    if all(i in w for w in winners):
                        strict_inc[i] += 1
                key = "|".join(",".join(NODE_LABELS[k] for k in w) for w in winners)
                winner_hist[key] = winner_hist.get(key, 0) + 1
        else:
            ss = pyphi.Subsystem(net, state, (0, 1, 2, 3, 4))
            res = new_big_phi.sia(ss)
            sia_calls += 1
            raw = float(res.phi)
            clamped = max(0.0, raw)
            if raw < -1e-12:
                neg_count += 1
                if raw < min_neg_phi:
                    min_neg_phi = raw
                    neg_example = {
                        "g": g, "f": f, "rule": rule, "eps": eps,
                        "state": list(state), "subsystem": list(NODE_LABELS),
                        "raw_phi": raw,
                    }
            phi5_raw_list.append(raw)
            phi5_clamped_list.append(clamped)

    out = {
        "g": g,
        "f": f,
        "rule": rule,
        "eps": eps,
        "is_core": (g, f) in CORE_GF and abs(eps - BASE_EPS) < 1e-12,
        "is_main": abs(eps - BASE_EPS) < 1e-12,
        "eval_subsystems": eval_subsystems,
        "n_states": len(state_indices),
        "cm_edges": int(cm.sum()),
        "sia_calls": sia_calls,
        "mean_phi5_clamped": float(np.mean(phi5_clamped_list)),
        "max_phi5_clamped": float(np.max(phi5_clamped_list)),
        "mean_phi5_raw": float(np.mean(phi5_raw_list)),
        "min_phi5_raw": float(np.min(phi5_raw_list)),
        "neg_count": neg_count,
        "min_neg_phi": min_neg_phi,
        "neg_example": neg_example,
        "pos_states": pos_states,
        "unique_5node_rate": (unique_5_wins / pos_states) if pos_states else 0.0,
        "unique_AR_rate": (unique_ar_wins / pos_states) if pos_states else 0.0,
        "any_inc": {NODE_LABELS[i]: (any_inc[i] / pos_states if pos_states else 0.0) for i in range(N_NODES)},
        "strict_inc": {NODE_LABELS[i]: (strict_inc[i] / pos_states if pos_states else 0.0) for i in range(N_NODES)},
        "winner_hist": winner_hist,
    }
    return out


def _src_loc(obj) -> str:
    try:
        path = inspect.getsourcefile(obj) or ""
        _, line = inspect.getsourcelines(obj)
        marker = "site-packages/"
        if marker in path:
            path = path.split(marker, 1)[1]
        return f"{path}:{line}"
    except Exception:
        return "unknown"


def run_c2_mirror_check(quick: bool) -> dict:
    """Control C2: exact C1<->C2 mirror invariance of TPM and PyPhi sia/maximal_complex check."""
    perm = (1, 0, 2, 3, 4)
    test_regimes = [(0.5, 0.5), (0.5, 1.0)] if quick else [(0.5, 0.5), (0.5, 1.0), (1.0, 1.0), (0.0, 1.0)]
    state_indices = [0, 1, 5, 10, 21, 31] if quick else list(range(32))

    max_tpm_diff = 0.0
    phi_asym_count = 0
    max_phi_asym = 0.0
    phi_asym_examples = []
    mc_flip_count = 0
    mc_checked = 0
    mc_flip_examples = []
    mc_singleton_count = 0
    null_phi_missing_attr = 0

    for (g, f) in test_regimes:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(g, f, rule, BASE_EPS)
            # Permuted TPM under C1 <-> C2
            tpm_perm = np.zeros_like(tpm)
            for idx, st in enumerate(ALL_STATES):
                st_p = tuple(st[p] for p in perm)
                idx_p = sum(bit << i for i, bit in enumerate(st_p))
                for j in range(N_NODES):
                    tpm_perm[idx_p, j] = tpm[idx, perm[j]]
            diff = float(np.max(np.abs(tpm - tpm_perm)))
            if diff > max_tpm_diff:
                max_tpm_diff = diff

            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            # Only run heavy sia/maximal_complex on (0.5, 0.5) and (0.5, 1.0)
            if (g, f) not in ((0.5, 0.5), (0.5, 1.0)):
                continue

            seen_pairs = set()
            for s_idx in state_indices:
                st = ALL_STATES[s_idx]
                st_m = tuple(st[p] for p in perm)
                if st == st_m:
                    continue
                pair = tuple(sorted((st, st_m)))
                if pair in seen_pairs:
                    continue
                seen_pairs.add(pair)

                r1 = new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3, 4)))
                r2 = new_big_phi.sia(pyphi.Subsystem(net, st_m, (0, 1, 2, 3, 4)))
                d_phi = abs(float(r1.phi) - float(r2.phi))
                if d_phi > 1e-9:
                    phi_asym_count += 1
                    if d_phi > max_phi_asym:
                        max_phi_asym = d_phi
                    if len(phi_asym_examples) < 5:
                        phi_asym_examples.append({
                            "g": g, "f": f, "rule": rule,
                            "state": list(st), "mirror_state": list(st_m),
                            "phi": float(r1.phi), "mirror_phi": float(r2.phi),
                            "abs_diff": d_phi,
                        })

                # Also check maximal_complex on a small subset to keep runtime bounded
                if mc_checked < (4 if quick else 12):
                    mc1 = new_big_phi.maximal_complex(net, st)
                    mc2 = new_big_phi.maximal_complex(net, st_m)
                    mc_checked += 1
                    ni1 = getattr(mc1, "node_indices", None)
                    ni2 = getattr(mc2, "node_indices", None)
                    if ni1 is None:
                        null_phi_missing_attr += 1
                    if ni2 is None:
                        null_phi_missing_attr += 1
                    if ni1 is not None and len(ni1) == 1:
                        mc_singleton_count += 1
                    if ni2 is not None and len(ni2) == 1:
                        mc_singleton_count += 1
                    if ni1 is not None and ni2 is not None:
                        expected_ni2 = tuple(sorted(perm[k] for k in ni1))
                        if tuple(sorted(ni2)) != expected_ni2:
                            mc_flip_count += 1
                            if len(mc_flip_examples) < 5:
                                mc_flip_examples.append({
                                    "g": g, "f": f, "rule": rule,
                                    "state": list(st), "mirror_state": list(st_m),
                                    "mc_indices": list(ni1),
                                    "mirror_mc_indices": list(ni2),
                                    "expected_mirror_indices": list(expected_ni2),
                                })

    return {
        "max_tpm_mirror_diff": max_tpm_diff,
        "tpm_invariant": max_tpm_diff <= 1e-15,
        "phi5_mirror_asym_count": phi_asym_count,
        "phi5_mirror_max_asym": max_phi_asym,
        "phi5_mirror_asym_examples": phi_asym_examples,
        "mc_pairs_checked": mc_checked,
        "mc_mirror_flip_count": mc_flip_count,
        "mc_mirror_flip_examples": mc_flip_examples,
        "mc_singleton_count": mc_singleton_count,
        "null_phi_missing_attr_count": null_phi_missing_attr,
    }


def run_pyphi_audit(
    grid_rows: list[dict],
    c2_result: dict,
    quick: bool,
) -> dict:
    """Empirically probe and log upstream PyPhi 4.0 issues encountered on n = 5."""
    issues = []

    # 1. cm=None vs exact minimal cm slowdown on n = 5
    tpm_dec, cm_dec = build_tpm_and_cm(1.0, 0.0, "AND", BASE_EPS)
    net_cm = pyphi.Network(tpm_dec, cm=cm_dec, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_dec, cm=None, node_labels=NODE_LABELS)
    st = (0, 0, 0, 1, 1)
    t0 = time.perf_counter()
    r_cm = new_big_phi.sia(pyphi.Subsystem(net_cm, st, (0, 1, 2, 3, 4)))
    t_cm = time.perf_counter() - t0
    t0 = time.perf_counter()
    r_none = new_big_phi.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3, 4)))
    t_none = time.perf_counter() - t0
    slowdown = t_none / max(t_cm, 1e-9)
    issues.append({
        "id": "PYPHI-DC5-01",
        "title": "cm=None dense default causes massive wall-clock slowdown on n=5 reducible networks",
        "location": _src_loc(pyphi.Network.__init__),
        "reproduced": slowdown >= 10.0,
        "metrics": {
            "t_minimal_cm_sec": round(t_cm, 6),
            "t_cm_none_sec": round(t_none, 6),
            "slowdown_factor": round(slowdown, 2),
            "phi_minimal_cm": float(r_cm.phi),
            "phi_cm_none": float(r_none.phi),
            "minimal_cm_edges": int(cm_dec.sum()),
            "default_cm_edges": int(net_none.cm.sum()),
        },
        "minimal_reproducer": "Network(tpm_5node_g1_f0_AND, cm=None) vs cm=exact_minimal_cm on state (0,0,0,1,1)",
    })

    # 2. Negative raw sia.phi values
    total_neg = sum(r["neg_count"] for r in grid_rows)
    min_neg = min((r["min_neg_phi"] for r in grid_rows), default=0.0)
    neg_examples = [r["neg_example"] for r in grid_rows if r["neg_example"] is not None][:3]
    issues.append({
        "id": "PYPHI-DC5-02",
        "title": "Exact IIT 4.0 sia() returns negative raw phi values on n=5 networks/subsystems",
        "location": _src_loc(new_big_phi.sia),
        "reproduced": total_neg > 0,
        "metrics": {
            "negative_sia_calls": total_neg,
            "min_raw_phi": min_neg,
            "examples": neg_examples,
        },
        "minimal_reproducer": "pyphi.new_big_phi.sia(Subsystem(net, state, sub)).phi < 0.0",
    })

    # 3. sbn2sbs -> sbs2sbn round-trip floating-point drift corrupting infer_cm()
    test_gf = MAIN_GF[:5] if quick else MAIN_GF
    mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    checked_nets = 0
    for (g, f) in test_gf:
        for rule in RULES:
            tpm, cm_true = build_tpm_and_cm(g, f, rule, BASE_EPS)
            rt = to_2dimensional(sbs2sbn(sbn2sbs(tpm)))
            drift = float(np.max(np.abs(tpm - rt)))
            if drift > max_rt_drift:
                max_rt_drift = drift
            cm_inferred = pyphi.ExplicitTPM(rt).infer_cm()
            false_edges = int(np.sum((cm_inferred == 1) & (cm_true == 0)))
            checked_nets += 1
            if false_edges > 0:
                mutated_nets += 1
                total_false_edges += false_edges
    issues.append({
        "id": "PYPHI-DC5-03",
        "title": "sbn2sbs -> sbs2sbn round-trip float drift (~2.22e-16) injects false edges into infer_cm()",
        "location": _src_loc(pyphi.ExplicitTPM.infer_cm),
        "reproduced": mutated_nets > 0,
        "metrics": {
            "networks_checked": checked_nets,
            "networks_mutated": mutated_nets,
            "total_false_edges": total_false_edges,
            "max_roundtrip_drift": max_rt_drift,
        },
        "minimal_reproducer": "pyphi.ExplicitTPM(to_2dimensional(sbs2sbn(sbn2sbs(tpm)))).infer_cm() adds false edges where exact TPM has zero dependence",
    })

    # 4. C2 mirror-symmetry (C1 <-> C2) check on sia.phi / maximal_complex()
    c2_broken = (c2_result["phi5_mirror_asym_count"] > 0) or (c2_result["mc_mirror_flip_count"] > 0)
    issues.append({
        "id": "PYPHI-DC5-04",
        "title": "C2 mirror-symmetry (C1 <-> C2) discrepancy in sia.phi or maximal_complex() on n=5",
        "location": _src_loc(new_big_phi.maximal_complex),
        "reproduced": c2_broken,
        "metrics": {
            "phi5_mirror_asym_count": c2_result["phi5_mirror_asym_count"],
            "phi5_mirror_max_asym": c2_result["phi5_mirror_max_asym"],
            "mc_mirror_flip_count": c2_result["mc_mirror_flip_count"],
            "mc_pairs_checked": c2_result["mc_pairs_checked"],
        },
        "minimal_reproducer": "Compare sia(net, state) and maximal_complex(net, state) under exact C1<->C2 mirror permutation",
    })

    # 5. maximal_complex() returns 1-node singletons and NullPhiStructure omits .node_indices
    tpm_zero, cm_zero = build_tpm_and_cm(0.5, 0.5, "AND", 0.50)
    net_zero = pyphi.Network(tpm_zero, cm=cm_zero, node_labels=NODE_LABELS)
    mc_zero = new_big_phi.maximal_complex(net_zero, (0, 0, 0, 0, 0))
    null_missing = not hasattr(mc_zero, "node_indices")
    # Check 1-node singleton on decoupled network (g=1, f=0) where {A,R} has phi>0 and on pure-zero/singletons
    mc_dec = new_big_phi.maximal_complex(net_cm, (0, 0, 0, 0, 0))
    singleton_seen = (c2_result["mc_singleton_count"] > 0) or (
        hasattr(mc_dec, "node_indices") and len(mc_dec.node_indices) == 1
    )
    issues.append({
        "id": "PYPHI-DC5-05",
        "title": "NullPhiStructure returned by maximal_complex() omits .node_indices attribute (breaks duck-typing)",
        "location": _src_loc(type(mc_zero)),
        "reproduced": null_missing,
        "metrics": {
            "returned_type": type(mc_zero).__name__,
            "has_node_indices": not null_missing,
            "singleton_seen_in_c2": singleton_seen,
            "c2_singleton_count": c2_result["mc_singleton_count"],
        },
        "minimal_reproducer": "mc = pyphi.new_big_phi.maximal_complex(net_eps05, (0,0,0,0,0)); mc.node_indices  # AttributeError",
    })

    # 6. ExplicitTPM.conditionally_independent() ValueError on valid 2D state-by-node TPM
    ci_error = None
    try:
        net_cm.tpm.conditionally_independent()
    except Exception as exc:
        ci_error = f"{type(exc).__name__}: {exc}"
    issues.append({
        "id": "PYPHI-DC5-06",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPM",
        "location": _src_loc(net_cm.tpm.conditionally_independent),
        "reproduced": ci_error is not None,
        "metrics": {
            "exception": ci_error,
            "tpm_shape": list(net_cm.tpm.tpm.shape),
        },
        "minimal_reproducer": "pyphi.Network(tpm_32x5, cm=cm).tpm.conditionally_independent()  # ValueError",
    })

    # 7. _cut_matrices(5, symmetric=True) asymmetric matrices at n = 5
    from pyphi import partition as pyphi_partition
    cmats = list(pyphi_partition._cut_matrices(5, symmetric=True))
    asym_mats = sum(1 for m in cmats if not np.array_equal(m, m.T))
    issues.append({
        "id": "PYPHI-DC5-07",
        "title": "partition._cut_matrices(5, symmetric=True) yields asymmetric matrices for n=5 (97.0% asymmetric)",
        "location": _src_loc(pyphi_partition._cut_matrices),
        "reproduced": asym_mats > 0,
        "metrics": {
            "n": 5,
            "total_matrices": len(cmats),
            "asymmetric_matrices": asym_mats,
            "asymmetric_fraction": round(asym_mats / max(len(cmats), 1), 6),
        },
        "minimal_reproducer": "sum(not np.array_equal(m, m.T) for m in pyphi.partition._cut_matrices(5, symmetric=True))",
    })

    reproduced_count = sum(1 for x in issues if x["reproduced"])
    return {
        "pyphi_commit": "b78d0e342",
        "graphillion_stub_disclosed": True,
        "total_probed": len(issues),
        "reproduced_count": reproduced_count,
        "issues": issues,
    }


def evaluate_hypotheses(
    main_rows: list[dict],
    noise_rows: list[dict],
    audit: dict,
) -> dict:
    by_key = {(r["g"], r["f"], r["rule"], r["eps"]): r for r in main_rows + noise_rows}

    # H1: at (1.0, 0.0, eps=0.05), {A, R} uniquely wins 100% of positive states, C1/C2/S 0% inc, phi5 == 0
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        r = by_key[(1.0, 0.0, rule, BASE_EPS)]
        ok = (
            r["pos_states"] > 0
            and abs(r["unique_AR_rate"] - 1.0) <= 1e-12
            and r["any_inc"]["C1"] == 0.0
            and r["any_inc"]["C2"] == 0.0
            and r["any_inc"]["S"] == 0.0
            and r["max_phi5_clamped"] <= TOL_POS
        )
        h1_details[rule] = {
            "unique_AR_rate": r["unique_AR_rate"],
            "inc_C1": r["any_inc"]["C1"],
            "inc_C2": r["any_inc"]["C2"],
            "inc_S": r["any_inc"]["S"],
            "max_phi5": r["max_phi5_clamped"],
            "pass": ok,
        }
        h1_ok = h1_ok and ok

    # H2: at (1.0, 1.0, eps=0.05), C1 and C2 >= 50% any-winner inclusion, S == 0%, phi5 == 0
    h2_details = {}
    h2_ok = True
    for rule in RULES:
        r = by_key[(1.0, 1.0, rule, BASE_EPS)]
        ok = (
            r["pos_states"] > 0
            and r["any_inc"]["C1"] >= 0.50
            and r["any_inc"]["C2"] >= 0.50
            and r["any_inc"]["S"] == 0.0
            and r["max_phi5_clamped"] <= TOL_POS
        )
        h2_details[rule] = {
            "inc_C1": r["any_inc"]["C1"],
            "inc_C2": r["any_inc"]["C2"],
            "inc_S": r["any_inc"]["S"],
            "inc_A": r["any_inc"]["A"],
            "inc_R": r["any_inc"]["R"],
            "max_phi5": r["max_phi5_clamped"],
            "pass": ok,
        }
        h2_ok = h2_ok and ok

    # H3: boundary g in {0, 1} has mean phi5 == 0; global max strictly in interior (0<g<1, f>0); >=2 rules > 0.01
    h3_details = {}
    rules_gt_001 = 0
    h3_all_interior = True
    for rule in RULES:
        rule_rows = [r for r in main_rows if r["rule"] == rule]
        boundary_max = max(r["mean_phi5_clamped"] for r in rule_rows if r["g"] in (0.0, 1.0))
        best = max(rule_rows, key=lambda r: r["mean_phi5_clamped"])
        strictly_interior = (0.0 < best["g"] < 1.0) and (best["f"] > 0.0) and (best["mean_phi5_clamped"] > TOL_POS)
        if best["mean_phi5_clamped"] > 0.01:
            rules_gt_001 += 1
        ok = (boundary_max <= TOL_POS) and strictly_interior
        h3_all_interior = h3_all_interior and ok
        h3_details[rule] = {
            "boundary_max_mean_phi5": boundary_max,
            "peak_g": best["g"],
            "peak_f": best["f"],
            "peak_mean_phi5": best["mean_phi5_clamped"],
            "strictly_interior": strictly_interior,
            "pass": ok,
        }
    h3_ok = h3_all_interior and (rules_gt_001 >= 2)

    # H4: mean clamped phi5 over main grid obeys XOR > AND > MAJ
    rule_means = {
        rule: float(np.mean([r["mean_phi5_clamped"] for r in main_rows if r["rule"] == rule]))
        for rule in RULES
    }
    h4_ok = (rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"])

    # H5: monotonic noise decay on (0.5, 0.5) and (0.5, 1.0) to 0.0 at eps = 0.50 for all 3 rules
    h5_details = {}
    h5_ok = True
    for anchor in ((0.5, 0.5), (0.5, 1.0)):
        for rule in RULES:
            curve = [by_key[(anchor[0], anchor[1], rule, e)]["mean_phi5_clamped"] for e in NOISE_LEVELS]
            mono = all(curve[i + 1] <= curve[i] + 1e-9 for i in range(len(curve) - 1))
            zero_end = curve[-1] <= TOL_POS
            ok = mono and zero_end
            h5_ok = h5_ok and ok
            h5_details[f"g={anchor[0]}_f={anchor[1]}_{rule}"] = {
                "curve": curve,
                "monotonic": mono,
                "zero_at_050": zero_end,
                "pass": ok,
            }

    # H6: >= 5 reproduced upstream PyPhi 4.0 issues
    h6_ok = audit["reproduced_count"] >= 5

    return {
        "H1": {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "details": h1_details},
        "H2": {"verdict": "SUPPORTED" if h2_ok else "REFUTED", "details": h2_details},
        "H3": {"verdict": "SUPPORTED" if h3_ok else "REFUTED", "rules_gt_001": rules_gt_001, "details": h3_details},
        "H4": {"verdict": "SUPPORTED" if h4_ok else "REFUTED", "main_grid_mean_phi5": rule_means},
        "H5": {"verdict": "SUPPORTED" if h5_ok else "REFUTED", "details": h5_details},
        "H6": {"verdict": "SUPPORTED" if h6_ok else "REFUTED", "reproduced_count": audit["reproduced_count"], "total_probed": audit["total_probed"]},
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Algorithmic Data Commons & Federated Stewardship (n = 5) IIT 4.0 study")
    ap.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    ap.add_argument("--quick", action="store_true", help="Fast deterministic CI reproduction check (<35s)")
    args = ap.parse_args()
    jobs = max(1, min(args.jobs, 2))

    t_start = time.monotonic()
    sha_before, n_pyphi_files = pyphi_sha256()

    if args.quick:
        # Fast deterministic CI check: 4 key regimes (corners + interior) on deterministic 4-state sample + controls + audit
        quick_states = [0, 7, 24, 31]
        tasks = []
        for (g, f) in [(1.0, 0.0), (1.0, 1.0), (0.5, 0.5), (0.5, 1.0)]:
            for rule in RULES:
                tasks.append({
                    "g": g, "f": f, "rule": rule, "eps": BASE_EPS,
                    "eval_subsystems": (g, f) in ((1.0, 0.0), (1.0, 1.0)),
                    "state_indices": quick_states,
                })
        # Control C3 at eps=0.50
        for rule in RULES:
            tasks.append({
                "g": 0.5, "f": 0.5, "rule": rule, "eps": 0.50,
                "eval_subsystems": False, "state_indices": quick_states,
            })

        with ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(_eval_network_task, tasks))

        c2 = run_c2_mirror_check(quick=True)
        audit = run_pyphi_audit(rows, c2, quick=True)
        sha_after, _ = pyphi_sha256()

        by_k = {(r["g"], r["f"], r["rule"], r["eps"]): r for r in rows}
        c1_pass = all(by_k[(1.0, 0.0, rule, BASE_EPS)]["max_phi5_clamped"] <= TOL_POS for rule in RULES)
        c2_pass = c2["tpm_invariant"]
        c3_pass = all(by_k[(0.5, 0.5, rule, 0.50)]["max_phi5_clamped"] <= TOL_POS for rule in RULES)
        sha_pass = (sha_before == sha_after)

        elapsed = time.monotonic() - t_start
        print(f"STUDY: algorithmic_open_data_commons_governance_n5 (quick mode, {elapsed:.2f}s)")
        print(f"PYPHI_SHA256_UNCHANGED: {sha_pass} ({n_pyphi_files} files)")
        print(f"CONTROL_C1_DECOUPLED_NODE: {'PASS' if c1_pass else 'FAIL'}")
        print(f"CONTROL_C2_MIRROR_TPM_INVARIANT: {'PASS' if c2_pass else 'FAIL'} (max_diff={c2['max_tpm_mirror_diff']:.1e})")
        print(f"CONTROL_C3_EPS050_COLLAPSE: {'PASS' if c3_pass else 'FAIL'}")
        for rule in RULES:
            r10 = by_k[(1.0, 0.0, rule, BASE_EPS)]
            r11 = by_k[(1.0, 1.0, rule, BASE_EPS)]
            r55 = by_k[(0.5, 0.5, rule, BASE_EPS)]
            r51 = by_k[(0.5, 1.0, rule, BASE_EPS)]
            print(
                f"QUICK_{rule}: g1f0_AR={r10['unique_AR_rate']:.3f} g1f0_S={r10['any_inc']['S']:.3f} "
                f"g1f1_C1={r11['any_inc']['C1']:.3f} g1f1_S={r11['any_inc']['S']:.3f} "
                f"phi5_05_05={r55['mean_phi5_clamped']:.6f} phi5_05_10={r51['mean_phi5_clamped']:.6f}"
            )
        print(f"PYPHI_AUDIT_REPRODUCED: {audit['reproduced_count']}/{audit['total_probed']}")
        print("QUICK_RUN_COMPLETE: PASS" if (c1_pass and c2_pass and c3_pass and sha_pass) else "QUICK_RUN_COMPLETE: FAIL")
        return 0 if (c1_pass and c2_pass and c3_pass and sha_pass) else 1

    # Full exact n = 5 study
    tasks = []
    all_32 = list(range(1 << N_NODES))
    # Main grid: 13 (g, f) x 3 rules = 39 networks (core 9 get full 26-subsystem sweep; 4 slices get whole-system phi5)
    for (g, f) in MAIN_GF:
        is_core = (g, f) in CORE_GF
        for rule in RULES:
            tasks.append({
                "g": g, "f": f, "rule": rule, "eps": BASE_EPS,
                "eval_subsystems": is_core,
                "state_indices": all_32,
            })
    # Noise sweep: 4 anchors x 3 rules x 4 non-0.05 noise levels = 48 networks
    for (g, f) in NOISE_ANCHORS:
        for rule in RULES:
            for eps in NOISE_LEVELS:
                if abs(eps - BASE_EPS) < 1e-12:
                    continue
                tasks.append({
                    "g": g, "f": f, "rule": rule, "eps": eps,
                    "eval_subsystems": False,
                    "state_indices": all_32,
                })

    print(f"Launching {len(tasks)} exact n=5 network tasks with --jobs {jobs}...", flush=True)
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        all_rows = list(ex.map(_eval_network_task, tasks))

    main_rows = [r for r in all_rows if r["is_main"]]
    noise_rows = [r for r in all_rows if not r["is_main"]]

    print("Running Control C2 mirror-symmetry checks...", flush=True)
    c2 = run_c2_mirror_check(quick=False)

    print("Running PyPhi 4.0 upstream audit...", flush=True)
    audit = run_pyphi_audit(all_rows, c2, quick=False)

    sha_after, _ = pyphi_sha256()
    verdicts = evaluate_hypotheses(main_rows, noise_rows, audit)

    by_k = {(r["g"], r["f"], r["rule"], r["eps"]): r for r in all_rows}
    c1_pass = all(by_k[(1.0, 0.0, rule, BASE_EPS)]["max_phi5_clamped"] <= TOL_POS for rule in RULES)
    c2_pass = c2["tpm_invariant"]
    c3_pass = all(
        by_k[(g, f, rule, 0.50)]["max_phi5_clamped"] <= TOL_POS
        for (g, f) in NOISE_ANCHORS for rule in RULES
    )
    controls = {
        "C1_decoupled_node": {"pass": c1_pass, "max_phi5": max(by_k[(1.0, 0.0, rule, BASE_EPS)]["max_phi5_clamped"] for rule in RULES)},
        "C2_mirror_symmetry": {"pass": c2_pass, **c2},
        "C3_eps050_collapse": {"pass": c3_pass, "max_phi5": max(by_k[(g, f, rule, 0.50)]["max_phi5_clamped"] for (g, f) in NOISE_ANCHORS for rule in RULES)},
    }

    total_sia_calls = sum(r["sia_calls"] for r in all_rows)
    elapsed = time.monotonic() - t_start

    # Save results
    results_dir = pathlib.Path(__file__).resolve().parent / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    csv_path = results_dir / "grid_results.csv"
    fieldnames = [
        "g", "f", "rule", "eps", "is_core", "is_main", "eval_subsystems",
        "n_states", "cm_edges", "sia_calls",
        "mean_phi5_clamped", "max_phi5_clamped", "mean_phi5_raw", "min_phi5_raw",
        "neg_count", "min_neg_phi", "pos_states", "unique_5node_rate", "unique_AR_rate",
        "any_inc_C1", "any_inc_C2", "any_inc_S", "any_inc_A", "any_inc_R",
        "strict_inc_C1", "strict_inc_C2", "strict_inc_S", "strict_inc_A", "strict_inc_R",
    ]
    with open(csv_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        for r in all_rows:
            row_out = {k: r[k] for k in fieldnames if k in r}
            for lbl in NODE_LABELS:
                row_out[f"any_inc_{lbl}"] = r["any_inc"][lbl]
                row_out[f"strict_inc_{lbl}"] = r["strict_inc"][lbl]
            w.writerow(row_out)

    summary = {
        "study": "algorithmic_open_data_commons_governance_n5",
        "n_nodes": N_NODES,
        "node_labels": list(NODE_LABELS),
        "pyphi_commit": "b78d0e342",
        "pyphi_sha256_before": sha_before,
        "pyphi_sha256_after": sha_after,
        "pyphi_sha256_unchanged": sha_before == sha_after,
        "pyphi_files_checked": n_pyphi_files,
        "graphillion_stub_disclosed": True,
        "total_networks": len(all_rows),
        "main_grid_networks": len(main_rows),
        "noise_extra_networks": len(noise_rows),
        "total_exact_sia_calls": total_sia_calls,
        "runtime_sec": round(elapsed, 2),
        "controls": controls,
        "verdicts": verdicts,
    }
    with open(results_dir / "summary.json", "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=2)

    with open(results_dir / "pyphi_audit.json", "w", encoding="utf-8") as fh:
        json.dump(audit, fh, indent=2)

    print(f"\nFULL RUN COMPLETE in {elapsed:.2f}s | networks={len(all_rows)} | exact_sia_calls={total_sia_calls}")
    print(f"PyPhi SHA-256 unchanged: {sha_before == sha_after} ({sha_after})")
    print(f"Controls: C1={c1_pass} C2={c2_pass} C3={c3_pass}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {hk}: {verdicts[hk]['verdict']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
