#!/usr/bin/env python3
"""Exact IIT 4.0 study: Algorithmic Precision Agriculture & Autonomous Irrigation Triad (n = 4).

Nodes: F (Farmer, 0), G (Agronomist, 1), A (Autonomous Sensor/Irrigation AI, 2), W (Water Cooperative, 3).
Sweeps:
  - Main grid: a in {0.0, 0.25, 0.50, 0.75, 1.0} x o in {0.0, 0.25, 0.50, 0.75, 1.0} x {AND, XOR, MAJ} at eps=0.05 (75 cells)
  - Noise sweeps: eps in {0.01, 0.05, 0.15, 0.30, 0.50} on anchors (0.0,0.0), (1.0,0.0), (1.0,1.0) x {AND, XOR, MAJ}
  - Deterministic corners: eps=0.0 on anchors (0.0,0.0), (1.0,0.0), (1.0,1.0) x {AND, XOR, MAJ}
  - Controls C1 (decoupled null), C2 (node-relabeling invariance), C3 (eps=0.50 collapse)
  - Targeted PyPhi 4.0 upstream defect audit (results/pyphi_audit.json)
"""

from __future__ import annotations

import argparse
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
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
import pyphi.convert as pconv
import pyphi.exceptions as pexc
import pyphi.network as pnet
import pyphi.new_big_phi as nbp
import pyphi.partition as ppart
import pyphi.tpm as ptpm

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("F", "G", "A", "W")
A_LEVELS = (0.0, 0.25, 0.50, 0.75, 1.0)
O_LEVELS = (0.0, 0.25, 0.50, 0.75, 1.0)
RULES = ("AND", "XOR", "MAJ")
NOISE_LEVELS = (0.01, 0.05, 0.15, 0.30, 0.50)
ANCHORS = ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0))

MULTI_SUBSYSTEMS: tuple[tuple[int, ...], ...] = tuple(
    comb for r in (2, 3, 4) for comb in itertools.combinations(range(4), r)
)
ALL_STATES: tuple[tuple[int, int, int, int], ...] = tuple(
    tuple(int(b) for b in pconv.le_index2state(i, 4)) for i in range(16)
)
TOL = 1e-12


def compute_pyphi_sha256() -> dict[str, Any]:
    root = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for p in files:
        rel = p.relative_to(root).as_posix()
        h.update(rel.encode("utf-8") + b"\0" + p.read_bytes() + b"\0")
    return {"pyphi_dir": str(root), "file_count": len(files), "sha256": h.hexdigest()}


def source_loc(obj: Any) -> str:
    root = os.path.dirname(os.path.dirname(pyphi.__file__))
    f = os.path.relpath(inspect.getsourcefile(obj), root)
    lines, start = inspect.getsourcelines(obj)
    return f"{f}:{start}-{start + len(lines) - 1}"


def gate2(rule: str, x: int, y: int, self_bit: int) -> int:
    if rule == "AND":
        return 1 if (x & y) else 0
    if rule == "XOR":
        return (x ^ y) & 1
    if rule == "MAJ":
        return 1 if (x + y + self_bit) >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def gate3(rule: str, x: int, y: int, z: int) -> int:
    if rule == "AND":
        return 1 if (x & y & z) else 0
    if rule == "XOR":
        return (x ^ y ^ z) & 1
    if rule == "MAJ":
        return 1 if (x + y + z) >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(a: float, o: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (sF, sG, sA, sW) in enumerate(ALL_STATES):
        fF = (1.0 - a) * gate2(rule, sG, sW, sF) + a * (1.0 - o) * sA + a * o * gate3(rule, sG, sA, sW)
        fG = (1.0 - a) * gate2(rule, sF, sW, sG) + a * (1.0 - o) * sA + a * o * gate3(rule, sF, sA, sW)
        fA = (1.0 - a) * 0.5 + a * (1.0 - o) * sW + a * o * gate3(rule, sF, sG, sW)
        fW = (1.0 - a) * gate2(rule, sF, sG, sW) + a * (1.0 - o) * sA + a * o * gate3(rule, sF, sG, sA)
        probs = (fF, fG, fA, fW)
        for j, fj in enumerate(probs):
            tpm[idx, j] = (1.0 - 2.0 * eps) * fj + eps

    cm = np.zeros((4, 4), dtype=np.int64)
    for src in range(4):
        bit = 1 << src
        for dst in range(4):
            for idx in range(16):
                if (idx & bit) == 0:
                    if abs(tpm[idx, dst] - tpm[idx | bit, dst]) > TOL:
                        cm[src, dst] = 1
                        break
    return tpm, cm


def permute_tpm_cm(tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new node k is old node perm[k]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = pconv.le_index2state(new_idx, n)
        old_state = [0] * n
        for new_k, old_k in enumerate(perm):
            old_state[old_k] = int(new_state[new_k])
        old_idx = pconv.state2le_index(tuple(old_state))
        for new_k, old_k in enumerate(perm):
            new_tpm[new_idx, new_k] = tpm[old_idx, old_k]
    new_cm = np.zeros_like(cm)
    for i_new, i_old in enumerate(perm):
        for j_new, j_old in enumerate(perm):
            new_cm[i_new, j_new] = cm[i_old, j_old]
    return new_tpm, new_cm


def subset_label(nodes: tuple[int, ...], labels: tuple[str, ...] = NODE_LABELS) -> str:
    return "".join(labels[i] for i in nodes)


def evaluate_network_worker(payload: dict[str, Any]) -> dict[str, Any]:
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    tpm = np.array(payload["tpm"], dtype=np.float64)
    cm = np.array(payload["cm"], dtype=np.int64)
    labels = tuple(payload.get("labels", NODE_LABELS))
    store_raw_table = bool(payload.get("store_raw_table", False))

    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    reachable_states = 0
    unreachable_states = 0
    positive_phi_states = 0
    sia_calls = 0
    neg_raw_calls = 0
    min_raw_phi = 0.0
    max_phi_sum = 0.0
    phi4_clamped_sum = 0.0
    phi4_raw_sum = 0.0

    node_inclusion_pos = [0, 0, 0, 0]
    node_inclusion_all = [0, 0, 0, 0]
    unique_wins: dict[str, int] = {}
    tie_states = 0
    raw_table: dict[str, dict[str, float]] = {}
    unreachable_exc_samples: list[dict[str, Any]] = []

    for state in ALL_STATES:
        state_key = "".join(str(b) for b in state)
        try:
            full_sub = pyphi.Subsystem(net, state, (0, 1, 2, 3))
        except pexc.StateUnreachableError as exc:
            unreachable_states += 1
            if len(unreachable_exc_samples) < 2:
                msg_before = str(exc)
                exc_rt = pickle.loads(pickle.dumps(exc))
                msg_after = str(exc_rt)
                unreachable_exc_samples.append({
                    "state": state_key,
                    "len_before": len(msg_before),
                    "len_after": len(msg_after),
                    "doubled": len(msg_after) > len(msg_before),
                    "msg_before": msg_before,
                    "msg_after": msg_after,
                })
            continue

        reachable_states += 1
        sub_raw: dict[tuple[int, ...], float] = {}
        sub_clamped: dict[tuple[int, ...], float] = {}
        for nodes in MULTI_SUBSYSTEMS:
            try:
                sub = full_sub if len(nodes) == 4 else pyphi.Subsystem(net, state, nodes)
            except pexc.StateUnreachableError:
                sub_raw[nodes] = 0.0
                sub_clamped[nodes] = 0.0
                continue
            res = nbp.sia(sub)
            raw_val = float(res.phi)
            sia_calls += 1
            if raw_val < -TOL:
                neg_raw_calls += 1
            if raw_val < min_raw_phi:
                min_raw_phi = raw_val
            clamped = raw_val if raw_val > TOL else 0.0
            sub_raw[nodes] = raw_val
            sub_clamped[nodes] = clamped

        if store_raw_table:
            raw_table[state_key] = {subset_label(k, labels): v for k, v in sub_raw.items()}

        phi4_clamped_sum += sub_clamped[(0, 1, 2, 3)]
        phi4_raw_sum += sub_raw[(0, 1, 2, 3)]
        best = max(sub_clamped.values())
        max_phi_sum += best

        if best > TOL:
            positive_phi_states += 1
            winners = [k for k, v in sub_clamped.items() if abs(v - best) <= TOL]
            if len(winners) == 1:
                w = winners[0]
                lbl = subset_label(w, labels)
                unique_wins[lbl] = unique_wins.get(lbl, 0) + 1
                for i in w:
                    node_inclusion_pos[i] += 1
                    node_inclusion_all[i] += 1
            else:
                tie_states += 1
                # Count fractional / any-winner inclusion across tied winners?
                # Standard: node is included in winning complex if present in union or average;
                # let's record exact average across tied winners for clean probability.
                for i in range(4):
                    frac = sum(1 for w in winners if i in w) / len(winners)
                    node_inclusion_pos[i] += frac
                    node_inclusion_all[i] += frac

    denom_all = max(reachable_states, 1)
    denom_pos = max(positive_phi_states, 1)
    out: dict[str, Any] = {
        "key": payload["key"],
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "positive_phi_states": positive_phi_states,
        "sia_calls": sia_calls,
        "neg_raw_calls": neg_raw_calls,
        "min_raw_phi": min_raw_phi,
        "mean_phi4_clamped": phi4_clamped_sum / denom_all,
        "mean_phi4_raw": phi4_raw_sum / denom_all,
        "mean_max_phi": max_phi_sum / denom_all,
        "tie_states": tie_states,
        "unique_wins": unique_wins,
        "node_inclusion_pos": {
            labels[i]: (node_inclusion_pos[i] / denom_pos if positive_phi_states > 0 else 0.0)
            for i in range(4)
        },
        "node_inclusion_all": {
            labels[i]: node_inclusion_all[i] / denom_all for i in range(4)
        },
        "unreachable_exc_samples": unreachable_exc_samples,
    }
    if store_raw_table:
        out["raw_table"] = raw_table
    return out


def run_worker_raise_unreachable(tpm_list: list[list[float]], cm_list: list[list[int]]) -> None:
    """Deliberately raise StateUnreachableError inside a ProcessPoolExecutor worker to test live pickle doubling."""
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    net = pyphi.Network(np.array(tpm_list, dtype=np.float64), cm=np.array(cm_list, dtype=np.int64))
    for st in ALL_STATES:
        pyphi.Subsystem(net, st, (0, 1, 2, 3))


def run_pyphi_audit(
    unique_results: dict[str, dict[str, Any]],
    main_grid_tpms: list[tuple[str, np.ndarray, np.ndarray]],
    c2_report: dict[str, Any],
    quick: bool = False,
) -> dict[str, Any]:
    audit: dict[str, Any] = {
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "pyphi_sha256_check": compute_pyphi_sha256(),
        "defects": [],
    }

    # PYPHI-AG-01: Negative raw sia.phi
    total_calls = sum(r["sia_calls"] for r in unique_results.values())
    total_neg = sum(r["neg_raw_calls"] for r in unique_results.values())
    min_raw = min((r["min_raw_phi"] for r in unique_results.values()), default=0.0)
    audit["defects"].append({
        "id": "PYPHI-AG-01",
        "title": "Negative raw sia.phi values returned by exact IIT 4.0 sia()",
        "location": source_loc(nbp.sia),
        "reproduced": total_neg > 0,
        "metrics": {
            "total_sia_calls": total_calls,
            "negative_raw_calls": total_neg,
            "min_raw_phi": min_raw,
        },
    })

    # PYPHI-AG-02: Node-relabeling invariance breaks (C2)
    audit["defects"].append({
        "id": "PYPHI-AG-02",
        "title": "Node-relabeling asymmetry in sia.phi under exact TPM isomorphism (C2)",
        "location": source_loc(nbp.sia),
        "reproduced": c2_report.get("raw_asymmetries", 0) > 0 or c2_report.get("clamped_asymmetries", 0) > 0,
        "metrics": c2_report,
    })

    # PYPHI-AG-03: sbn2sbs -> sbs2sbn float drift mutating ExplicitTPM.infer_cm()
    mutated_nets = 0
    total_false_edges = 0
    max_drift = 0.0
    sample_mutated = None
    for tag, tpm, cm in main_grid_tpms:
        sbs = pconv.sbn2sbs(tpm)
        rt = pconv.to_2dimensional(pconv.sbs2sbn(sbs))
        drift = float(np.max(np.abs(rt - tpm)))
        if drift > max_drift:
            max_drift = drift
        cm_orig = ptpm.ExplicitTPM(tpm).infer_cm()
        cm_rt = ptpm.ExplicitTPM(rt).infer_cm()
        false_edges = int(np.sum((cm_rt == 1) & (cm_orig == 0)))
        if false_edges > 0:
            mutated_nets += 1
            total_false_edges += false_edges
            if sample_mutated is None:
                sample_mutated = {"cell": tag, "drift": drift, "false_edges": false_edges}
    audit["defects"].append({
        "id": "PYPHI-AG-03",
        "title": "sbn2sbs -> sbs2sbn float64 round-trip drift (~2.22e-16) mutates ExplicitTPM.infer_cm()",
        "location": f"{source_loc(pconv.sbs2sbn)}; {source_loc(ptpm.ExplicitTPM.infer_cm)}",
        "reproduced": mutated_nets > 0,
        "metrics": {
            "networks_tested": len(main_grid_tpms),
            "mutated_networks": mutated_nets,
            "total_false_edges": total_false_edges,
            "max_roundtrip_drift": max_drift,
            "sample": sample_mutated,
        },
    })

    # PYPHI-AG-04 & PYPHI-AG-05: cm=None slowdown/drift & 1e-9 ghost edge slowdown on sparse (1.0, 0.0, XOR)
    tpm_sp, cm_sp = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    t0 = time.perf_counter()
    net_exp = pyphi.Network(tpm_sp, cm=cm_sp, node_labels=NODE_LABELS)
    raw_exp = [float(nbp.sia(pyphi.Subsystem(net_exp, st, (0, 1, 2, 3))).phi) for st in ALL_STATES]
    t_exp = time.perf_counter() - t0

    t0 = time.perf_counter()
    net_none = pyphi.Network(tpm_sp, cm=None, node_labels=NODE_LABELS)
    raw_none = [float(nbp.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi) for st in ALL_STATES]
    t_none = time.perf_counter() - t0

    max_cm_none_raw_diff = float(np.max(np.abs(np.array(raw_exp) - np.array(raw_none))))
    audit["defects"].append({
        "id": "PYPHI-AG-04",
        "title": "Network(tpm, cm=None) defaults to dense all-ones CM, causing severe slowdown and raw sia.phi drift",
        "location": source_loc(pnet.Network.__init__),
        "reproduced": (t_none / max(t_exp, 1e-9)) > 2.0 or max_cm_none_raw_diff > TOL,
        "metrics": {
            "explicit_cm_sec": round(t_exp, 4),
            "cm_none_sec": round(t_none, 4),
            "slowdown_factor": round(t_none / max(t_exp, 1e-9), 2),
            "max_raw_phi_diff": max_cm_none_raw_diff,
        },
    })

    if not quick:
        tpm_ghost = tpm_sp.copy()
        # Add 1e-9 perturbation depending on F (bit 0) into W (col 3)
        for idx in range(16):
            if idx & 1:
                tpm_ghost[idx, 3] = min(1.0, tpm_ghost[idx, 3] + 1e-9)
        cm_ghost = ptpm.ExplicitTPM(tpm_ghost).infer_cm()
        t0 = time.perf_counter()
        net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
        _ = [float(nbp.sia(pyphi.Subsystem(net_ghost, st, (0, 1, 2, 3))).phi) for st in ALL_STATES]
        t_ghost = time.perf_counter() - t0
        audit["defects"].append({
            "id": "PYPHI-AG-05",
            "title": "1e-9 ghost-edge perturbation triggers infer_cm() false edge and severe sia() slowdown",
            "location": source_loc(ptpm.ExplicitTPM.infer_cm),
            "reproduced": int(np.sum(cm_ghost)) > int(np.sum(cm_sp)) and (t_ghost / max(t_exp, 1e-9)) > 1.5,
            "metrics": {
                "orig_edges": int(np.sum(cm_sp)),
                "ghost_edges": int(np.sum(cm_ghost)),
                "explicit_cm_sec": round(t_exp, 4),
                "ghost_cm_sec": round(t_ghost, 4),
                "slowdown_factor": round(t_ghost / max(t_exp, 1e-9), 2),
            },
        })

    # PYPHI-AG-06: NullPhiStructure missing .node_indices
    null_ps = nbp.NullPhiStructure()
    has_node_indices = hasattr(null_ps, "node_indices")
    audit["defects"].append({
        "id": "PYPHI-AG-06",
        "title": "NullPhiStructure lacks .node_indices attribute expected on PhiStructure",
        "location": source_loc(nbp.NullPhiStructure),
        "reproduced": not has_node_indices,
        "metrics": {"has_node_indices": has_node_indices},
    })

    # PYPHI-AG-07: ExplicitTPM.conditionally_independent() ValueError on valid 2D SBN TPM
    ci_err = None
    try:
        _ = ptpm.ExplicitTPM(tpm_sp).conditionally_independent()
    except Exception as exc:
        ci_err = f"{type(exc).__name__}: {exc}"
    audit["defects"].append({
        "id": "PYPHI-AG-07",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPM",
        "location": source_loc(ptpm.ExplicitTPM.conditionally_independent),
        "reproduced": ci_err is not None and ci_err.startswith("ValueError"),
        "metrics": {"error": ci_err},
    })

    # PYPHI-AG-08: StateUnreachableError pickle message doubling (direct + live ProcessPoolExecutor)
    exc0 = pexc.StateUnreachableError((0, 0, 0, 1))
    msg0 = str(exc0)
    exc1 = pickle.loads(pickle.dumps(exc0))
    msg1 = str(exc1)
    live_pool_doubled = False
    live_pool_len = None
    if not quick:
        tpm_det, cm_det = build_tpm_and_cm(1.0, 0.0, "AND", 0.0)
        with ProcessPoolExecutor(max_workers=1) as ex:
            fut = ex.submit(run_worker_raise_unreachable, tpm_det.tolist(), cm_det.tolist())
            try:
                fut.result()
            except pexc.StateUnreachableError as pool_exc:
                live_pool_len = len(str(pool_exc))
                live_pool_doubled = live_pool_len > len(msg0)
    audit["defects"].append({
        "id": "PYPHI-AG-08",
        "title": "StateUnreachableError duplicates its message on pickle/unpickle (and across ProcessPoolExecutor)",
        "location": source_loc(pexc.StateUnreachableError),
        "reproduced": len(msg1) > len(msg0),
        "metrics": {
            "direct_len_before": len(msg0),
            "direct_len_after": len(msg1),
            "live_pool_doubled": live_pool_doubled,
            "live_pool_len": live_pool_len,
        },
    })

    # PYPHI-AG-09: _cut_matrices(4, symmetric=True) asymmetry
    mats = list(ppart._cut_matrices(4, symmetric=True))
    asym_count = sum(1 for m in mats if not np.array_equal(m, m.T))
    audit["defects"].append({
        "id": "PYPHI-AG-09",
        "title": "_cut_matrices(4, symmetric=True) returns asymmetric cut matrices",
        "location": source_loc(ppart._cut_matrices),
        "reproduced": asym_count > 0,
        "metrics": {"total_matrices": len(mats), "asymmetric_matrices": asym_count},
    })

    # PYPHI-AG-10: maximal_complex() singleton / tie-flip under node relabeling
    if not quick:
        tpm_and, cm_and = build_tpm_and_cm(1.0, 1.0, "AND", 0.05)
        net_f = pyphi.Network(tpm_and, cm=cm_and, node_labels=NODE_LABELS)
        perm = (3, 2, 1, 0)
        tpm_r, cm_r = permute_tpm_cm(tpm_and, cm_and, perm)
        net_r = pyphi.Network(tpm_r, cm=cm_r, node_labels=tuple(NODE_LABELS[i] for i in perm))
        singletons = 0
        relab_flips = 0
        null_returns = 0
        for st in ALL_STATES:
            mc_f = nbp.maximal_complex(net_f, st)
            if isinstance(mc_f, nbp.NullPhiStructure) or not hasattr(mc_f, "node_indices"):
                null_returns += 1
                nodes_f = ()
            else:
                nodes_f = tuple(sorted(mc_f.node_indices))
                if len(nodes_f) == 1:
                    singletons += 1
            st_r = tuple(st[i] for i in perm)
            mc_r = nbp.maximal_complex(net_r, st_r)
            if isinstance(mc_r, nbp.NullPhiStructure) or not hasattr(mc_r, "node_indices"):
                mapped_r = ()
            else:
                mapped_r = tuple(sorted(perm[i] for i in mc_r.node_indices))
            if nodes_f != mapped_r:
                relab_flips += 1
        audit["defects"].append({
            "id": "PYPHI-AG-10",
            "title": "maximal_complex() returns NullPhiStructure/1-node singletons and flips winners under node relabeling",
            "location": source_loc(nbp.maximal_complex),
            "reproduced": singletons > 0 or relab_flips > 0 or null_returns > 0,
            "metrics": {
                "states_tested": 16,
                "null_phi_structures": null_returns,
                "singleton_winners": singletons,
                "relabeling_flips": relab_flips,
            },
        })

    audit["reproduced_count"] = sum(1 for d in audit["defects"] if d["reproduced"])
    audit["total_probes"] = len(audit["defects"])
    return audit


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI reproduction mode (< 45 s)")
    args = parser.parse_args()
    jobs = max(1, min(args.jobs, 2))

    t_start = time.perf_counter()
    sha_before = compute_pyphi_sha256()

    if args.quick:
        # Fast deterministic CI check: 9 anchor cells at eps=0.05 + C1 + C3(1.0,1.0,XOR) + fast audit
        tasks = []
        main_tpms = []
        for a, o in ANCHORS:
            for rule in RULES:
                tpm, cm = build_tpm_and_cm(a, o, rule, 0.05)
                key = f"a={a:.2f}_o={o:.2f}_R={rule}_eps=0.05"
                tasks.append({"key": key, "tpm": tpm.tolist(), "cm": cm.tolist(), "labels": NODE_LABELS})
                main_tpms.append((key, tpm, cm))
        # C1 decoupled null
        tpm_null = np.full((16, 4), 0.5, dtype=np.float64)
        cm_null = np.zeros((4, 4), dtype=np.int64)
        tasks.append({"key": "C1_null", "tpm": tpm_null.tolist(), "cm": cm_null.tolist(), "labels": NODE_LABELS})
        # C3 eps=0.50 sample
        tpm_c3, cm_c3 = build_tpm_and_cm(1.0, 1.0, "XOR", 0.50)
        tasks.append({"key": "C3_eps050", "tpm": tpm_c3.tolist(), "cm": cm_c3.tolist(), "labels": NODE_LABELS})

        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results = {r["key"]: r for r in ex.map(evaluate_network_worker, tasks)}

        audit = run_pyphi_audit(results, main_tpms, {"skipped_in_quick": True}, quick=True)
        sha_after = compute_pyphi_sha256()
        assert sha_before["sha256"] == sha_after["sha256"], "PyPhi site-packages modified!"

        for a, o in ANCHORS:
            for rule in RULES:
                k = f"a={a:.2f}_o={o:.2f}_R={rule}_eps=0.05"
                r = results[k]
                print(
                    f"anchor ({a:.2f},{o:.2f}) {rule:3s} eps=0.05: "
                    f"phi4={r['mean_phi4_clamped']:.6f} max_phi={r['mean_max_phi']:.6f} "
                    f"pos={r['positive_phi_states']}/16 "
                    f"F={r['node_inclusion_pos']['F']:.4f} G={r['node_inclusion_pos']['G']:.4f} "
                    f"A={r['node_inclusion_pos']['A']:.4f} W={r['node_inclusion_pos']['W']:.4f} "
                    f"wins={dict(sorted(r['unique_wins'].items()))}"
                )
        print(f"C1_null max_phi={results['C1_null']['mean_max_phi']:.6f} sia_calls={results['C1_null']['sia_calls']}")
        print(f"C3_eps050 max_phi={results['C3_eps050']['mean_max_phi']:.6f}")
        print(f"pyphi_audit quick reproduced={audit['reproduced_count']}/{audit['total_probes']} sha_ok={sha_before['sha256']==sha_after['sha256']}")
        print(f"quick_elapsed_sec={time.perf_counter() - t_start:.2f}")
        return

    # Full run: deduplicate identical (tpm, cm) networks across main grid + noise sweeps + eps=0.0 corners
    cell_specs: list[dict[str, Any]] = []
    # 1. Main grid (75 cells)
    for a in A_LEVELS:
        for o in O_LEVELS:
            for rule in RULES:
                cell_specs.append({"section": "main", "a": a, "o": o, "rule": rule, "eps": 0.05})
    # 2. Noise sweeps (9 x 5 = 45 cells)
    for a, o in ANCHORS:
        for rule in RULES:
            for eps in NOISE_LEVELS:
                cell_specs.append({"section": "noise", "a": a, "o": o, "rule": rule, "eps": eps})
    # 3. Deterministic corners (9 cells)
    for a, o in ANCHORS:
        for rule in RULES:
            cell_specs.append({"section": "det", "a": a, "o": o, "rule": rule, "eps": 0.0})

    unique_payloads: dict[str, dict[str, Any]] = {}
    spec_to_hash: list[tuple[dict[str, Any], str]] = []
    main_grid_tpms: list[tuple[str, np.ndarray, np.ndarray]] = []
    anchor_hashes: dict[tuple[float, float, str], str] = {}

    for spec in cell_specs:
        tpm, cm = build_tpm_and_cm(spec["a"], spec["o"], spec["rule"], spec["eps"])
        sig = hashlib.sha256(tpm.tobytes() + cm.tobytes()).hexdigest()[:16]
        spec_to_hash.append((spec, sig))
        is_anchor_05 = (spec["eps"] == 0.05 and (spec["a"], spec["o"]) in ANCHORS)
        if spec["section"] == "main":
            tag = f"a={spec['a']:.2f}_o={spec['o']:.2f}_R={spec['rule']}"
            main_grid_tpms.append((tag, tpm, cm))
        if is_anchor_05:
            anchor_hashes[(spec["a"], spec["o"], spec["rule"])] = sig
        if sig not in unique_payloads:
            unique_payloads[sig] = {
                "key": sig,
                "tpm": tpm.tolist(),
                "cm": cm.tolist(),
                "labels": NODE_LABELS,
                "store_raw_table": is_anchor_05,
            }
        elif is_anchor_05:
            unique_payloads[sig]["store_raw_table"] = True

    # Add C1 decoupled null
    tpm_null = np.full((16, 4), 0.5, dtype=np.float64)
    cm_null = np.zeros((4, 4), dtype=np.int64)
    unique_payloads["C1_null"] = {
        "key": "C1_null",
        "tpm": tpm_null.tolist(),
        "cm": cm_null.tolist(),
        "labels": NODE_LABELS,
        "store_raw_table": False,
    }

    # Add C2 reversed-label anchor networks (9 cells)
    perm_rev = (3, 2, 1, 0)
    rev_labels = tuple(NODE_LABELS[i] for i in perm_rev)
    c2_tpm_diffs: list[float] = []
    for a, o in ANCHORS:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(a, o, rule, 0.05)
            tpm_r, cm_r = permute_tpm_cm(tpm, cm, perm_rev)
            # Verify exact round-trip isomorphism
            tpm_rt, _ = permute_tpm_cm(tpm_r, cm_r, perm_rev)
            c2_tpm_diffs.append(float(np.max(np.abs(tpm - tpm_rt))))
            k_rev = f"C2_rev_{a:.2f}_{o:.2f}_{rule}"
            unique_payloads[k_rev] = {
                "key": k_rev,
                "tpm": tpm_r.tolist(),
                "cm": cm_r.tolist(),
                "labels": rev_labels,
                "store_raw_table": True,
            }

    payload_list = list(unique_payloads.values())
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        res_list = list(ex.map(evaluate_network_worker, payload_list))
    unique_results = {r["key"]: r for r in res_list}

    # Analyze C2 node-relabeling invariance across 9 anchors x 16 states x 11 subsystems = 1,584 pairs
    c2_pairs = 0
    c2_raw_asym = 0
    c2_clamped_asym = 0
    c2_max_raw_diff = 0.0
    c2_max_clamped_diff = 0.0
    c2_worst_raw: dict[str, Any] | None = None
    c2_worst_clamped: dict[str, Any] | None = None

    for a, o in ANCHORS:
        for rule in RULES:
            orig_res = unique_results[anchor_hashes[(a, o, rule)]]
            rev_res = unique_results[f"C2_rev_{a:.2f}_{o:.2f}_{rule}"]
            orig_tbl = orig_res["raw_table"]
            rev_tbl = rev_res["raw_table"]
            for st in ALL_STATES:
                st_orig_key = "".join(str(b) for b in st)
                st_rev_key = "".join(str(st[i]) for i in perm_rev)
                for nodes in MULTI_SUBSYSTEMS:
                    c2_pairs += 1
                    lbl_orig = subset_label(nodes, NODE_LABELS)
                    # Same physical nodes in reversed indexing
                    rev_nodes = tuple(sorted(3 - i for i in nodes))
                    lbl_rev = subset_label(rev_nodes, rev_labels)
                    v_orig = orig_tbl[st_orig_key][lbl_orig]
                    v_rev = rev_tbl[st_rev_key][lbl_rev]
                    raw_diff = abs(v_orig - v_rev)
                    cl_orig = v_orig if v_orig > TOL else 0.0
                    cl_rev = v_rev if v_rev > TOL else 0.0
                    cl_diff = abs(cl_orig - cl_rev)
                    if raw_diff > 1e-9:
                        c2_raw_asym += 1
                        if raw_diff > c2_max_raw_diff:
                            c2_max_raw_diff = raw_diff
                            c2_worst_raw = {
                                "anchor": [a, o],
                                "rule": rule,
                                "state": st_orig_key,
                                "subsystem": lbl_orig,
                                "orig_raw": v_orig,
                                "rev_raw": v_rev,
                                "diff": raw_diff,
                            }
                    if cl_diff > 1e-9:
                        c2_clamped_asym += 1
                        if cl_diff > c2_max_clamped_diff:
                            c2_max_clamped_diff = cl_diff
                            c2_worst_clamped = {
                                "anchor": [a, o],
                                "rule": rule,
                                "state": st_orig_key,
                                "subsystem": lbl_orig,
                                "orig_clamped": cl_orig,
                                "rev_clamped": cl_rev,
                                "diff": cl_diff,
                            }

    c2_report = {
        "pairs_tested": c2_pairs,
        "max_tpm_isomorphism_err": max(c2_tpm_diffs),
        "raw_asymmetries": c2_raw_asym,
        "max_raw_diff": c2_max_raw_diff,
        "worst_raw": c2_worst_raw,
        "clamped_asymmetries": c2_clamped_asym,
        "max_clamped_diff": c2_max_clamped_diff,
        "worst_clamped": c2_worst_clamped,
    }

    # Assemble structured outputs
    main_grid = []
    noise_sweeps: dict[str, list[dict[str, Any]]] = {}
    det_corners = []

    def strip_raw(r: dict[str, Any]) -> dict[str, Any]:
        return {k: v for k, v in r.items() if k != "raw_table"}

    for spec, sig in spec_to_hash:
        row = {**spec, **strip_raw(unique_results[sig])}
        if spec["section"] == "main":
            main_grid.append(row)
        elif spec["section"] == "noise":
            ck = f"({spec['a']:.2f},{spec['o']:.2f})_{spec['rule']}"
            noise_sweeps.setdefault(ck, []).append(row)
        elif spec["section"] == "det":
            det_corners.append(row)

    # C1 & C3 summaries
    c1_res = strip_raw(unique_results["C1_null"])
    c3_rows = [row for rows in noise_sweeps.values() for row in rows if row["eps"] == 0.50]
    c3_max_phi = max(r["mean_max_phi"] for r in c3_rows)
    c3_calls = sum(r["sia_calls"] for r in c3_rows)

    # Evaluate H1-H6 verdicts
    def get_main(a: float, o: float, rule: str) -> dict[str, Any]:
        for r in main_grid:
            if r["a"] == a and r["o"] == o and r["rule"] == rule:
                return r
        raise KeyError((a, o, rule))

    # H1: at (1.0, 0.0, 0.05), {AW} uniquely wins 16/16 across all 3 rules, F=G=0%, mean_phi4=0
    h1_pass = all(
        get_main(1.0, 0.0, rule)["unique_wins"].get("AW", 0) == 16
        and get_main(1.0, 0.0, rule)["node_inclusion_pos"]["F"] == 0.0
        and get_main(1.0, 0.0, rule)["node_inclusion_pos"]["G"] == 0.0
        and get_main(1.0, 0.0, rule)["mean_phi4_clamped"] <= TOL
        for rule in RULES
    )

    # H2: at (1.0, 1.0, 0.05), F >= 0.5 and G >= 0.5 across all 3 rules
    h2_pass = all(
        get_main(1.0, 1.0, rule)["node_inclusion_pos"]["F"] >= 0.5 - TOL
        and get_main(1.0, 1.0, rule)["node_inclusion_pos"]["G"] >= 0.5 - TOL
        for rule in RULES
    )

    # H3: at (1.0, 1.0, 0.05), XOR >= 80% unique FGAW among pos states & higher mean_phi4 than AND/MAJ; AND and MAJ < 50%
    xor_11 = get_main(1.0, 1.0, "XOR")
    and_11 = get_main(1.0, 1.0, "AND")
    maj_11 = get_main(1.0, 1.0, "MAJ")
    xor_4rate = xor_11["unique_wins"].get("FGAW", 0) / max(xor_11["positive_phi_states"], 1)
    and_4rate = and_11["unique_wins"].get("FGAW", 0) / max(and_11["positive_phi_states"], 1)
    maj_4rate = maj_11["unique_wins"].get("FGAW", 0) / max(maj_11["positive_phi_states"], 1)
    h3_pass = (
        xor_4rate >= 0.80 - TOL
        and xor_11["mean_phi4_clamped"] > and_11["mean_phi4_clamped"]
        and xor_11["mean_phi4_clamped"] > maj_11["mean_phi4_clamped"]
        and and_4rate < 0.50
        and maj_4rate < 0.50
    )

    # H4: main-grid mean clamped phi4 orders XOR > AND > MAJ, and at a=0.0 A has 0.0% inclusion
    rule_mean_phi4 = {
        rule: float(np.mean([r["mean_phi4_clamped"] for r in main_grid if r["rule"] == rule]))
        for rule in RULES
    }
    a0_max_A = max(r["node_inclusion_pos"]["A"] for r in main_grid if r["a"] == 0.0)
    h4_pass = (
        rule_mean_phi4["XOR"] > rule_mean_phi4["AND"] > rule_mean_phi4["MAJ"]
        and a0_max_A <= TOL
    )

    # H5: monotonic non-increasing noise decay across all 9 anchor curves to 0.0 at eps=0.50
    noise_mono = {}
    for ck, rows in noise_sweeps.items():
        rows_sorted = sorted(rows, key=lambda x: x["eps"])
        vals = [x["mean_max_phi"] for x in rows_sorted]
        is_mono = all(vals[i] >= vals[i + 1] - 1e-12 for i in range(len(vals) - 1)) and vals[-1] <= TOL
        noise_mono[ck] = {"eps": [x["eps"] for x in rows_sorted], "mean_max_phi": vals, "monotonic": is_mono}
    h5_pass = all(v["monotonic"] for v in noise_mono.values())

    # Run PyPhi 4.0 upstream audit
    sweep_unique = {k: v for k, v in unique_results.items() if not k.startswith("C1_") and not k.startswith("C2_")}
    audit = run_pyphi_audit(sweep_unique, main_grid_tpms, c2_report, quick=False)
    h6_pass = audit["reproduced_count"] >= 6

    sha_after = compute_pyphi_sha256()
    assert sha_before["sha256"] == sha_after["sha256"], "site-packages/pyphi was modified on disk!"

    summary = {
        "study": "algorithmic_precision_agriculture_irrigation_n4",
        "elapsed_sec": round(time.perf_counter() - t_start, 2),
        "pyphi_sha256_before": sha_before,
        "pyphi_sha256_after": sha_after,
        "pyphi_disk_unmodified": sha_before["sha256"] == sha_after["sha256"],
        "scale": {
            "main_grid_cells": len(main_grid),
            "noise_sweep_cells": sum(len(v) for v in noise_sweeps.values()),
            "det_corner_cells": len(det_corners),
            "unique_sweep_networks": len(sweep_unique),
            "total_unique_networks_incl_controls": len(unique_results),
            "sweep_sia_calls": sum(r["sia_calls"] for r in sweep_unique.values()),
            "total_sia_calls_incl_controls": sum(r["sia_calls"] for r in unique_results.values()),
        },
        "controls": {
            "C1_decoupled_null": {
                "passed": c1_res["mean_max_phi"] <= TOL and c1_res["sia_calls"] == 176,
                "mean_max_phi": c1_res["mean_max_phi"],
                "sia_calls": c1_res["sia_calls"],
            },
            "C2_node_relabeling": {
                "tpm_isomorphism_passed": c2_report["max_tpm_isomorphism_err"] <= TOL,
                "clamped_invariance_passed": c2_report["clamped_asymmetries"] == 0,
                **c2_report,
            },
            "C3_eps050_collapse": {
                "passed": c3_max_phi <= TOL,
                "max_mean_phi": c3_max_phi,
                "sia_calls": c3_calls,
            },
        },
        "hypotheses": {
            "H1": {"supported": h1_pass},
            "H2": {"supported": h2_pass},
            "H3": {
                "supported": h3_pass,
                "xor_4rate": xor_4rate,
                "and_4rate": and_4rate,
                "maj_4rate": maj_4rate,
            },
            "H4": {
                "supported": h4_pass,
                "rule_mean_phi4": rule_mean_phi4,
                "a0_max_A_inclusion": a0_max_A,
            },
            "H5": {"supported": h5_pass, "curves": noise_mono},
            "H6": {
                "supported": h6_pass,
                "reproduced_count": audit["reproduced_count"],
                "total_probes": audit["total_probes"],
            },
        },
        "main_grid": main_grid,
        "noise_sweeps": noise_sweeps,
        "det_corners": det_corners,
    }

    res_dir = pathlib.Path(__file__).resolve().parent / "results"
    res_dir.mkdir(parents=True, exist_ok=True)
    (res_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (res_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"DONE in {summary['elapsed_sec']}s")
    print("SCALE:", json.dumps(summary["scale"]))
    print("CONTROLS:", json.dumps({
        "C1": summary["controls"]["C1_decoupled_null"]["passed"],
        "C2_iso": summary["controls"]["C2_node_relabeling"]["tpm_isomorphism_passed"],
        "C2_clamped": summary["controls"]["C2_node_relabeling"]["clamped_invariance_passed"],
        "C2_raw_asym": summary["controls"]["C2_node_relabeling"]["raw_asymmetries"],
        "C2_clamped_asym": summary["controls"]["C2_node_relabeling"]["clamped_asymmetries"],
        "C3": summary["controls"]["C3_eps050_collapse"]["passed"],
    }))
    print("HYPOTHESES:", json.dumps({k: v["supported"] for k, v in summary["hypotheses"].items()}))
    print("RULE_MEAN_PHI4:", json.dumps(rule_mean_phi4))
    print("H3_RATES:", json.dumps({"XOR": xor_4rate, "AND": and_4rate, "MAJ": maj_4rate}))
    print("AUDIT:", audit["reproduced_count"], "/", audit["total_probes"])


if __name__ == "__main__":
    main()
