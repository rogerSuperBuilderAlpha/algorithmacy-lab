"""Threshold / Quorum Spectrum of Human vs Algorithmic Nodes (n = 4).

Exact IIT 4.0 pyphi.new_big_phi.sia() study sweeping the human firing threshold
k_H in {1 (OR), 2 (MAJ), 3 (AND)} against the algorithmic/outcome threshold
k_A in {1, 2, 3} on the loopless clique K_4 and the self-looped clique K_4+,
at coupling c in {0.5, 1.0}, plus corner noise sweeps.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import importlib.metadata
import itertools
import json
import os
import pathlib
import pickle
import time
import warnings
from typing import Any

import numpy as np

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import pyphi
from pyphi import jsonify, new_big_phi
from pyphi.exceptions import StateUnreachableError
from pyphi.partition import _cut_matrices
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
pyphi.config.VALIDATE_SUBSYSTEM_STATES = True

NODE_LABELS = ("H1", "H2", "A", "O")
N_NODES = 4
HUMAN = (0, 1)
TOPOS = ("K4", "K4P")
KS = (1, 2, 3)
PAIRS = tuple((kh, ka) for kh in KS for ka in KS)
COUPLINGS = (0.5, 1.0)
MAIN_EPS = 0.05
NOISE_EPS = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
CORNERS = ((1, 1), (1, 3), (3, 1), (3, 3))
DIAGONAL = ((1, 1), (2, 2), (3, 3))
EXPECTED_PYPHI_SHA256 = "54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471"

C2_PERMS: dict[str, tuple[int, ...]] = {
    "swap_humans": (1, 0, 2, 3),
    "swap_AO": (0, 1, 3, 2),
    "reversal": (3, 2, 1, 0),
}

SUBSETS: tuple[tuple[int, ...], ...] = tuple(
    s for k in (2, 3, 4) for s in itertools.combinations(range(N_NODES), k)
)
SUBSET_NAMES = {s: "".join(NODE_LABELS[i] for i in s) for s in SUBSETS}
STATES: tuple[tuple[int, ...], ...] = tuple(
    tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(1 << N_NODES)
)
TOL = 1e-9

Cell = tuple[str, int, int, float, float]  # topo, kH, kA, c, eps


def compute_pyphi_disk_sha256() -> tuple[int, str]:
    pyphi_dir = pathlib.Path(pyphi.__file__).resolve().parent
    py_files = sorted(pyphi_dir.rglob("*.py"))
    lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p}\n" for p in py_files]
    return len(py_files), hashlib.sha256("".join(lines).encode("utf-8")).hexdigest()


def topology_cm(topo: str) -> np.ndarray:
    cm = np.ones((N_NODES, N_NODES), dtype=int)
    if topo == "K4":
        np.fill_diagonal(cm, 0)
    elif topo != "K4P":
        raise ValueError(f"Unknown topology: {topo}")
    return cm


def build_tpm_and_cm(topo: str, kh: int, ka: int, c: float, eps: float) -> tuple[np.ndarray, np.ndarray]:
    cm = topology_cm(topo)
    thr = [kh if j in HUMAN else ka for j in range(N_NODES)]
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    for idx, state in enumerate(STATES):
        for j in range(N_NODES):
            sigma = sum(state[i] for i in range(N_NODES) if cm[i, j] == 1)
            f = 1.0 if sigma >= thr[j] else 0.0
            q = 0.5 + c * (f - 0.5)
            tpm[idx, j] = (1.0 - 2.0 * eps) * q + eps
    return tpm, cm


def permute_tpm_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new index k corresponds to old index perm[k]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = tuple((new_idx >> k) & 1 for k in range(n))
        old_state = [0] * n
        for new_k, old_k in enumerate(perm):
            old_state[old_k] = new_state[new_k]
        old_idx = sum((old_state[i] << i) for i in range(n))
        for new_k, old_k in enumerate(perm):
            new_tpm[new_idx, new_k] = tpm[old_idx, old_k]
    new_cm = cm[np.ix_(perm, perm)].copy()
    return new_tpm, new_cm


def sia_phi(net: Any, state: tuple[int, ...], s: tuple[int, ...]) -> float | None:
    try:
        return float(new_big_phi.sia(pyphi.Subsystem(net, state, s)).phi)
    except StateUnreachableError:
        return None


def evaluate_cell(params: Cell) -> dict[str, Any]:
    """Evaluate all 11 multi-node subsets x 16 states for one cell."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    topo, kh, ka, c, eps = params
    tpm, cm = build_tpm_and_cm(topo, kh, ka, c, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    raw_tab: dict[str, list[float | None]] = {SUBSET_NAMES[s]: [] for s in SUBSETS}
    cl_tab: dict[str, list[float]] = {SUBSET_NAMES[s]: [] for s in SUBSETS}
    neg_count = 0
    min_raw = 0.0
    min_raw_example: dict[str, Any] | None = None
    unreachable_count = 0
    sia_calls = 0

    for state in STATES:
        for s in SUBSETS:
            sia_calls += 1
            raw = sia_phi(net, state, s)
            name = SUBSET_NAMES[s]
            raw_tab[name].append(raw)
            if raw is None:
                unreachable_count += 1
                cl_tab[name].append(0.0)
                continue
            cl_tab[name].append(max(0.0, raw))
            if raw < -TOL:
                neg_count += 1
                if raw < min_raw:
                    min_raw = raw
                    min_raw_example = {
                        "topo": topo, "kH": kh, "kA": ka, "c": c, "eps": eps,
                        "subset": name, "state": list(state), "raw_phi": raw,
                    }

    pos_states = 0
    unique_4_wins = 0
    tie_states = 0
    winner_phis: list[float] = []
    pair_inc = 0
    any_human_inc = 0
    node_inc = [0, 0, 0, 0]
    unique_wins_by_subset: dict[str, int] = {}

    for si in range(len(STATES)):
        vals = {s: cl_tab[SUBSET_NAMES[s]][si] for s in SUBSETS}
        best = max(vals.values())
        winner_phis.append(best)
        if best <= TOL:
            continue
        pos_states += 1
        winners = [s for s, v in vals.items() if abs(v - best) <= TOL]
        if all(all(h in w for h in HUMAN) for w in winners):
            pair_inc += 1
        if any(any(h in w for h in HUMAN) for w in winners):
            any_human_inc += 1
        for k in range(N_NODES):
            if any(k in w for w in winners):
                node_inc[k] += 1
        if len(winners) == 1:
            nm = SUBSET_NAMES[winners[0]]
            unique_wins_by_subset[nm] = unique_wins_by_subset.get(nm, 0) + 1
            if winners[0] == (0, 1, 2, 3):
                unique_4_wins += 1
        else:
            tie_states += 1

    subset_means = {n: float(np.mean(v)) for n, v in cl_tab.items()}
    ps = float(pos_states) if pos_states else 1.0
    return {
        "topo": topo, "kH": kh, "kA": ka, "c": c, "eps": eps,
        "sia_calls": sia_calls,
        "unreachable_count": unreachable_count,
        "neg_raw_count": neg_count,
        "min_raw_phi": min_raw,
        "min_raw_example": min_raw_example,
        "mean_phi_4": subset_means["H1H2AO"],
        "mean_winner_phi": float(np.mean(winner_phis)),
        "max_subset_phi": float(max(max(v) for v in cl_tab.values())),
        "pos_states": pos_states,
        "tie_states": tie_states,
        "unique_4_wins": unique_4_wins,
        "human_pair_inclusion": pair_inc / ps if pos_states else 0.0,
        "any_human_inclusion": any_human_inc / ps if pos_states else 0.0,
        "node_inclusion_pos": {
            NODE_LABELS[k]: (node_inc[k] / ps if pos_states else 0.0) for k in range(N_NODES)
        },
        "unique_wins_by_subset": unique_wins_by_subset,
        "subset_means": subset_means,
        "clamped_table": cl_tab,
        "raw_table": raw_tab,
    }


def _worker_raise_unreachable(state: tuple[int, ...]) -> None:
    raise StateUnreachableError(state)


def run_cells(params: list[Cell], jobs: int) -> list[dict[str, Any]]:
    if jobs <= 1:
        return [evaluate_cell(p) for p in params]
    with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
        return list(ex.map(evaluate_cell, params))


def key_of(c: dict[str, Any]) -> Cell:
    return (c["topo"], c["kH"], c["kA"], c["c"], c["eps"])


def run_c1_control(cells: dict[Cell, dict[str, Any]]) -> dict[str, Any]:
    max_analytic_err = 0.0
    shape_ok = bounds_ok = cm_ok = True
    inert_edges = 0
    for (topo, kh, ka, c, eps) in cells:
        tpm, cm = build_tpm_and_cm(topo, kh, ka, c, eps)
        if tpm.shape != (16, 4) or cm.shape != (4, 4):
            shape_ok = False
        if float(tpm.min()) < 0.0 or float(tpm.max()) > 1.0:
            bounds_ok = False
        if eps < 0.50:
            for src in range(N_NODES):
                for dst in range(N_NODES):
                    depends = any(
                        abs(tpm[idx, dst] - tpm[idx ^ (1 << src), dst]) > 1e-12 for idx in range(16)
                    )
                    if depends and cm[src, dst] == 0:
                        cm_ok = False
                    elif (not depends) and cm[src, dst] == 1:
                        inert_edges += 1
        thr = [kh if j in HUMAN else ka for j in range(N_NODES)]
        for idx, state in enumerate(STATES):
            for j in range(N_NODES):
                sigma = sum(state[i] for i in range(N_NODES) if cm[i, j] == 1)
                f = 1.0 if sigma >= thr[j] else 0.0
                p = (1.0 - 2.0 * eps) * (0.5 + c * (f - 0.5)) + eps
                max_analytic_err = max(max_analytic_err, abs(tpm[idx, j] - p))
    null_cells = [v for k, v in cells.items() if abs(k[4] - 0.50) < 1e-12]
    max_win = max((v["mean_winner_phi"] for v in null_cells), default=0.0)
    max_sub = max((v["max_subset_phi"] for v in null_cells), default=0.0)
    passed = (
        shape_ok and bounds_ok and cm_ok and max_analytic_err < 1e-12
        and len(null_cells) > 0 and max_win <= TOL and max_sub <= TOL
    )
    return {
        "passed": passed, "shape_ok": shape_ok, "bounds_ok": bounds_ok, "cm_ok": cm_ok,
        "structural_edges_functionally_inert": inert_edges,
        "max_analytic_err": max_analytic_err,
        "eps05_cells_checked": len(null_cells),
        "max_winner_phi_at_eps05": max_win,
        "max_subset_phi_at_eps05": max_sub,
    }


def run_c2_control() -> dict[str, Any]:
    """Relabeling invariance (raw + clamped) under human swap, A/O swap, reversal."""
    checks: list[tuple[str, int, int]] = []
    for topo in TOPOS:
        for k in KS:
            checks.append((topo, k, k))
        checks.append((topo, 1, 3))
        checks.append((topo, 3, 1))
    checks.append(("K4P", 4, 4))

    total = raw_asym = clamped_asym = sia_calls = 0
    max_raw = max_cl = 0.0
    worst_raw = worst_cl = None
    per_check: dict[str, dict[str, int]] = {}
    auto_ok: dict[str, bool] = {}

    for topo, kh, ka in checks:
        tpm, cm = build_tpm_and_cm(topo, kh, ka, 1.0, MAIN_EPS)
        net0 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        orig: dict[tuple[tuple[int, ...], tuple[int, ...]], float] = {}
        for st in STATES:
            for s in SUBSETS:
                v = sia_phi(net0, st, s)
                sia_calls += 1
                orig[(st, s)] = 0.0 if v is None else v
        for pname, perm in C2_PERMS.items():
            if kh != ka and pname == "reversal":
                continue  # reversal swaps the human and algorithmic groups; not a symmetry when kH != kA
            label = f"{topo}:({kh},{ka}):{pname}"
            auto_ok[label] = bool(np.array_equal(cm[np.ix_(perm, perm)], cm))
            inv = [0] * N_NODES
            for nk, ok in enumerate(perm):
                inv[ok] = nk
            p_tpm, p_cm = permute_tpm_cm(tpm, cm, perm)
            # Heterogeneous thresholds are invariant only if humans map to humans.
            thr_old = [kh if j in HUMAN else ka for j in range(N_NODES)]
            thr_new = [thr_old[perm[nk]] for nk in range(N_NODES)]
            thr_expect = [kh if nk in HUMAN else ka for nk in range(N_NODES)]
            auto_ok[label] = auto_ok[label] and thr_new == thr_expect
            net1 = pyphi.Network(p_tpm, cm=p_cm, node_labels=tuple(NODE_LABELS[k] for k in perm))
            per_check[label] = {"checks": 0, "raw_asym": 0, "clamped_asym": 0}
            for st in STATES:
                p_st = tuple(st[ok] for ok in perm)
                for s in SUBSETS:
                    p_s = tuple(sorted(inv[ok] for ok in s))
                    v1 = sia_phi(net1, p_st, p_s)
                    sia_calls += 1
                    v1 = 0.0 if v1 is None else v1
                    v0 = orig[(st, s)]
                    total += 1
                    per_check[label]["checks"] += 1
                    rd = abs(v0 - v1)
                    cd = abs(max(0.0, v0) - max(0.0, v1))
                    ex = {"check": label, "subset": SUBSET_NAMES[s], "state": list(st),
                          "orig": v0, "perm": v1}
                    if rd > TOL:
                        raw_asym += 1
                        per_check[label]["raw_asym"] += 1
                        if rd > max_raw:
                            max_raw, worst_raw = rd, dict(ex, diff=rd)
                    if cd > TOL:
                        clamped_asym += 1
                        per_check[label]["clamped_asym"] += 1
                        if cd > max_cl:
                            max_cl, worst_cl = cd, dict(ex, diff=cd)
    return {
        "total_checks": total,
        "sia_calls": sia_calls,
        "automorphism_verified": auto_ok,
        "all_automorphisms_verified": all(auto_ok.values()),
        "per_check": per_check,
        "raw_asym_count": raw_asym,
        "max_raw_diff": max_raw,
        "worst_raw_example": worst_raw,
        "clamped_asym_count": clamped_asym,
        "max_clamped_diff": max_cl,
        "worst_clamped_example": worst_cl,
        "clamped_invariant": clamped_asym == 0,
    }


def duality_compare(a: dict[str, Any], b: dict[str, Any]) -> dict[str, Any]:
    """Compare cell a at state s with cell b at complement state (De Morgan dual)."""
    comp = [si ^ 15 for si in range(16)]
    max_cl = max_raw = 0.0
    cl_mis = raw_mis = n = 0
    for name in a["clamped_table"]:
        for si in range(16):
            n += 1
            ca, cb = a["clamped_table"][name][si], b["clamped_table"][name][comp[si]]
            ra, rb = a["raw_table"][name][si], b["raw_table"][name][comp[si]]
            d = abs(ca - cb)
            max_cl = max(max_cl, d)
            if d > TOL:
                cl_mis += 1
            if ra is None or rb is None:
                dr = 0.0 if ra is rb else float("inf")
            else:
                dr = abs(ra - rb)
            max_raw = max(max_raw, dr)
            if dr > TOL:
                raw_mis += 1
    return {
        "comparisons": n,
        "mean_phi_4_a": a["mean_phi_4"], "mean_phi_4_b": b["mean_phi_4"],
        "mean_phi_4_abs_diff": abs(a["mean_phi_4"] - b["mean_phi_4"]),
        "clamped_mismatches": cl_mis, "max_clamped_diff": max_cl,
        "raw_mismatches": raw_mis, "max_raw_diff": max_raw,
        "dual_equal_clamped": cl_mis == 0,
    }


def run_pyphi_audit(
    all_cells: list[dict[str, Any]],
    c2_res: dict[str, Any],
    dual: dict[str, Any],
    sha_before: tuple[int, str],
    sha_after: tuple[int, str],
) -> dict[str, Any]:
    """Run the 10-item PyPhi 4.0 upstream software-engineering audit."""
    defects: dict[str, dict[str, Any]] = {}
    total_sia = sum(c["sia_calls"] for c in all_cells)
    total_neg = sum(c["neg_raw_count"] for c in all_cells)
    min_raw = min((c["min_raw_phi"] for c in all_cells), default=0.0)
    min_ex = min(
        (c["min_raw_example"] for c in all_cells if c["min_raw_example"] is not None),
        key=lambda x: x["raw_phi"], default=None,
    )
    defects["1_negative_raw_sia_phi"] = {
        "reproduced": total_neg > 0,
        "source_ref": "pyphi/new_big_phi/__init__.py:297 (sia)",
        "neg_count": total_neg, "total_sia_calls": total_sia,
        "min_raw_phi": min_raw, "example": min_ex,
    }
    defects["2_relabeling_asymmetry"] = {
        "reproduced": (c2_res["raw_asym_count"] > 0) or (c2_res["clamped_asym_count"] > 0),
        "source_ref": "pyphi/new_big_phi/__init__.py:290-330 (sia_minimization_key / sia)",
        "total_checks": c2_res["total_checks"],
        "raw_asym_count": c2_res["raw_asym_count"], "max_raw_diff": c2_res["max_raw_diff"],
        "clamped_asym_count": c2_res["clamped_asym_count"], "max_clamped_diff": c2_res["max_clamped_diff"],
        "worst_raw_example": c2_res["worst_raw_example"],
        "worst_clamped_example": c2_res["worst_clamped_example"],
    }
    dual_raw_mis = sum(v["raw_mismatches"] for v in dual.values())
    defects["2b_bitflip_duality_asymmetry"] = {
        "reproduced": dual_raw_mis > 0,
        "source_ref": "pyphi/new_big_phi/__init__.py:297 (sia); De Morgan dual networks",
        "raw_mismatches": dual_raw_mis,
        "clamped_mismatches": sum(v["clamped_mismatches"] for v in dual.values()),
        "pairs": {k: {"raw_mismatches": v["raw_mismatches"], "clamped_mismatches": v["clamped_mismatches"],
                      "max_raw_diff": v["max_raw_diff"], "max_clamped_diff": v["max_clamped_diff"]}
                  for k, v in dual.items()},
        "counted_in_total": False,
    }

    mutated = []
    tested = 0
    for topo in TOPOS:
        for kh, ka in PAIRS + (((4, 4),) if topo == "K4P" else ()):
            for c in COUPLINGS:
                tested += 1
                tpm, cm = build_tpm_and_cm(topo, kh, ka, c, MAIN_EPS)
                inferred = ExplicitTPM(tpm).infer_cm().astype(int)
                if not np.array_equal(inferred, cm):
                    mutated.append({
                        "topo": topo, "kH": kh, "kA": ka, "c": c,
                        "false_edges": int(np.sum((inferred == 1) & (cm == 0))),
                        "missing_edges": int(np.sum((inferred == 0) & (cm == 1))),
                    })
    defects["3_infer_cm_false_edges"] = {
        "reproduced": len(mutated) > 0,
        "source_ref": "pyphi/tpm.py:478 (ExplicitTPM.infer_cm)",
        "mutated_networks": len(mutated), "total_networks_tested": tested,
        "total_false_edges": sum(m["false_edges"] for m in mutated),
        "total_missing_edges": sum(m["missing_edges"] for m in mutated),
        "mutated": mutated,
    }

    tpm_k, cm_k = build_tpm_and_cm("K4", 2, 2, 1.0, MAIN_EPS)
    net_cm = pyphi.Network(tpm_k, cm=cm_k, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_k, cm=None, node_labels=NODE_LABELS)
    full = (0, 1, 2, 3)
    t0 = time.perf_counter()
    vals_cm = [sia_phi(net_cm, st, full) for st in STATES]
    dt_cm = time.perf_counter() - t0
    t0 = time.perf_counter()
    vals_none = [sia_phi(net_none, st, full) for st in STATES]
    dt_none = time.perf_counter() - t0
    slow = dt_none / max(dt_cm, 1e-9)
    drift = max(abs((a or 0.0) - (b or 0.0)) for a, b in zip(vals_cm, vals_none))
    defects["4_cm_none_slowdown_and_drift"] = {
        "reproduced": (slow > 1.5) or (drift > TOL),
        "source_ref": "pyphi/network.py:98 (Network.__init__ cm is None)",
        "probe": "K4 (2,2) c=1.0 eps=0.05, full system, 16 states",
        "dt_explicit_cm_s": round(dt_cm, 6), "dt_cm_none_s": round(dt_none, 6),
        "slowdown_factor": round(slow, 3), "max_raw_phi_drift": drift,
        "cm_none_equals_inferred": bool(np.array_equal(np.asarray(net_none.cm).astype(int), cm_k)),
    }

    # 5. 1e-9 ghost self-loop on K4 (2,2): absent H1 -> H1
    tpm_b, cm_b = build_tpm_and_cm("K4", 2, 2, 1.0, MAIN_EPS)
    tpm_ghost = tpm_b.copy()
    for idx, st in enumerate(STATES):
        if st[0] == 1:
            tpm_ghost[idx, 0] = min(1.0, tpm_ghost[idx, 0] + 1e-9)
    inferred_ghost = ExplicitTPM(tpm_ghost).infer_cm().astype(int)
    ghost_extra = int(np.sum((inferred_ghost == 1) & (cm_b == 0)))
    net_clean = pyphi.Network(tpm_b, cm=cm_b, node_labels=NODE_LABELS)
    net_ghost = pyphi.Network(tpm_ghost, cm=inferred_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    clean_vals = [sia_phi(net_clean, st, full) for st in STATES]
    dt_clean = time.perf_counter() - t0
    t0 = time.perf_counter()
    ghost_vals = [sia_phi(net_ghost, st, full) for st in STATES]
    dt_ghost = time.perf_counter() - t0
    defects["5_ghost_edge_1e9"] = {
        "reproduced": ghost_extra > 0,
        "source_ref": "pyphi/tpm.py:478 (ExplicitTPM.infer_cm zero-tolerance equality)",
        "probe": "K4 (2,2) c=1.0 eps=0.05 + 1e-9 on absent self-loop H1->H1",
        "ghost_false_edges_vs_cm": ghost_extra,
        "dt_explicit_cm_s": round(dt_clean, 6), "dt_ghost_s": round(dt_ghost, 6),
        "slowdown_factor": round(dt_ghost / max(dt_clean, 1e-9), 3),
        "max_raw_phi_drift": max(abs((a or 0.0) - (b or 0.0)) for a, b in zip(clean_vals, ghost_vals)),
    }

    mc_tested = mc_singletons = mc_null = mc_flips = 0
    perm_rev = (3, 2, 1, 0)
    for topo in TOPOS:
        for kh, ka in PAIRS:
            tpm, cm = build_tpm_and_cm(topo, kh, ka, 1.0, MAIN_EPS)
            net0 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            p_tpm, p_cm = permute_tpm_cm(tpm, cm, perm_rev)
            net1 = pyphi.Network(p_tpm, cm=p_cm, node_labels=tuple(NODE_LABELS[k] for k in perm_rev))
            for st in STATES:
                mc_tested += 1
                mc0 = new_big_phi.maximal_complex(net0, st)
                mc1 = new_big_phi.maximal_complex(net1, tuple(st[k] for k in perm_rev))
                if type(mc0).__name__ == "NullPhiStructure":
                    try:
                        _ = mc0.node_indices
                    except AttributeError:
                        mc_null += 1
                elif len(mc0.node_indices) == 1:
                    mc_singletons += 1
                n0 = type(mc0).__name__ == "NullPhiStructure"
                n1 = type(mc1).__name__ == "NullPhiStructure"
                if n0 != n1:
                    mc_flips += 1
                elif not n0:
                    s0 = {NODE_LABELS[i] for i in mc0.node_indices}
                    s1 = {NODE_LABELS[perm_rev[i]] for i in mc1.node_indices}
                    if s0 != s1:
                        mc_flips += 1
    defects["6_maximal_complex_and_null_phi_structure"] = {
        "reproduced": (mc_singletons > 0) or (mc_null > 0) or (mc_flips > 0),
        "source_ref": "pyphi/new_big_phi/__init__.py:519 (NullPhiStructure) & :578 (maximal_complex)",
        "states_tested": mc_tested, "singleton_winners": mc_singletons,
        "null_phi_structure_attr_errors": mc_null, "relabeling_flips": mc_flips,
    }

    live_unreachable = sum(c["unreachable_count"] for c in all_cells)
    err_orig = StateUnreachableError((1, 0, 1, 0))
    err_unp = pickle.loads(pickle.dumps(err_orig))
    pickle_doubled = len(str(err_unp)) > len(str(err_orig)) and "state" in str(err_unp).lower()
    pool_doubled = False
    pool_msg = ""
    with concurrent.futures.ProcessPoolExecutor(max_workers=1) as ex:
        try:
            ex.submit(_worker_raise_unreachable, (1, 0, 1, 0)).result()
        except StateUnreachableError as e:
            pool_msg = str(e)
            pool_doubled = len(pool_msg) > len(str(err_orig))
    defects["7_state_unreachable_pickle_doubling"] = {
        "reproduced": (live_unreachable > 0) and (pickle_doubled or pool_doubled),
        "source_ref": "pyphi/exceptions.py:13-16 (StateUnreachableError.__init__)",
        "live_unreachable_count": live_unreachable,
        "orig_msg": str(err_orig), "unpickled_msg": str(err_unp), "pool_msg": pool_msg,
        "pickle_doubled": pickle_doubled, "pool_doubled": pool_doubled,
        "latent_defect_present": pickle_doubled or pool_doubled,
    }

    try:
        res_ci = ExplicitTPM(tpm_k).conditionally_independent()
        ci_rep = not bool(res_ci)
        ci_detail = f"returned {res_ci!r} on 2D state-by-node TPM"
    except Exception as exc:  # noqa: BLE001
        ci_rep = True
        ci_detail = f"raised {type(exc).__name__}: {exc}"
    defects["8_conditionally_independent_2d_tpm"] = {
        "reproduced": ci_rep,
        "source_ref": "pyphi/tpm.py:329 (ExplicitTPM.conditionally_independent)",
        "detail": ci_detail,
    }

    mats = list(_cut_matrices(4, symmetric=True))
    asym = sum(1 for m in mats if not np.array_equal(m, m.T))
    defects["9_cut_matrices_symmetric_asymmetry"] = {
        "reproduced": asym > 0,
        "source_ref": "pyphi/partition.py:721 (_cut_matrices)",
        "total_matrices": len(mats), "asymmetric_matrices": asym,
    }

    sia_sample = new_big_phi.sia(pyphi.Subsystem(net_cm, (0, 0, 0, 0), full))
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        jtxt = jsonify.dumps(sia_sample)
    warn_msgs = [f"{w.category.__name__}: {w.message}" for w in caught]
    has_ties = hasattr(sia_sample, "ties")
    ties_json = '"ties"' in jtxt
    defects["10_jsonify_dumps_sia_warnings_or_ties"] = {
        "reproduced": (len(warn_msgs) > 0) or (has_ties and not ties_json),
        "source_ref": "pyphi/jsonify.py:186 (dumps)",
        "warning_count": len(warn_msgs), "sample_warnings": warn_msgs[:5],
        "has_ties_attr": has_ties, "ties_serialized": ties_json,
    }

    main = [k for k in defects if k[0].isdigit() and not k.startswith("2b")]
    return {
        "pyphi_version": importlib.metadata.version("pyphi"),
        "pyphi_files_count_before": sha_before[0], "pyphi_sha256_before": sha_before[1],
        "pyphi_files_count_after": sha_after[0], "pyphi_sha256_after": sha_after[1],
        "disk_unchanged": (sha_before == sha_after) and (sha_before[1] == EXPECTED_PYPHI_SHA256),
        "reproduced_count": sum(1 for k in main if defects[k]["reproduced"]),
        "total_probes": len(main),
        "defects": defects,
    }


def score_hypotheses(cells: dict[Cell, dict[str, Any]], c2: dict[str, Any],
                     audit: dict[str, Any], dual: dict[str, Any]) -> dict[str, Any]:
    def p4(t: str, kh: int, ka: int, c: float, e: float = MAIN_EPS) -> float:
        return cells[(t, kh, ka, c, e)]["mean_phi_4"]

    # H1
    h1 = {}
    h1_ok = True
    for c in COUPLINGS:
        v = {f"({a},{b})": p4("K4", a, b, c) for a, b in DIAGONAL}
        ok = v["(2,2)"] > v["(1,1)"] + TOL and v["(2,2)"] > v["(3,3)"] + TOL
        h1_ok &= ok
        h1[f"c={c}"] = {"mean_phi_4": {k: round(x, 6) for k, x in v.items()}, "ok": ok}

    # H2
    h2_ok = all(dual[k]["dual_equal_clamped"] for k in dual if k.startswith("predicted"))
    h2 = {k: {kk: vv for kk, vv in v.items()} for k, v in dual.items()}

    # H3
    h3 = {}
    h3_ok = True
    for t in TOPOS:
        for c in COUPLINGS:
            dmean = float(np.mean([p4(t, a, b, c) for a, b in DIAGONAL]))
            m13, m31 = p4(t, 1, 3, c), p4(t, 3, 1, c)
            ok = m13 < dmean - TOL and m31 < dmean - TOL
            key = f"{t},c={c}"
            h3[key] = {"diagonal_mean_phi_4": round(dmean, 6), "(1,3)": round(m13, 6),
                       "(3,1)": round(m31, 6), "ok": ok,
                       "primary": (t == "K4" and c == 1.0)}
            if t == "K4" and c == 1.0:
                h3_ok = ok

    # H4
    h4 = {}
    h4_ok = True
    for c in COUPLINGS:
        rows = {}
        n_ok = 0
        for kh, ka in PAIRS:
            a, b = p4("K4", kh, ka, c), p4("K4P", kh, ka, c)
            ok = b < a - TOL
            n_ok += ok
            rows[f"({kh},{ka})"] = {"K4": round(a, 6), "K4P": round(b, 6),
                                    "ratio_K4P_over_K4": (round(b / a, 4) if a > TOL else None), "ok": ok}
        h4[f"c={c}"] = {"pairs_lower_on_K4P": n_ok, "of": len(PAIRS), "rows": rows}
        if c == 1.0:
            h4_ok = n_ok == len(PAIRS)
    h4["K4P_extension_(4,4)"] = {f"c={c}": round(p4("K4P", 4, 4, c), 6) for c in COUPLINGS}

    # H5
    h5 = {}
    h5_ok = True
    for t in TOPOS:
        for c in COUPLINGS:
            def avg(kh: int, field: str) -> float:
                return float(np.mean([cells[(t, kh, ka, c, MAIN_EPS)][field] for ka in KS]))
            perm_pair, strict_pair = avg(1, "human_pair_inclusion"), avg(3, "human_pair_inclusion")
            perm_any, strict_any = avg(1, "any_human_inclusion"), avg(3, "any_human_inclusion")
            ok = perm_pair > strict_pair + TOL
            h5[f"{t},c={c}"] = {
                "pair_inclusion_by_kH": {str(kh): round(avg(kh, "human_pair_inclusion"), 6) for kh in KS},
                "any_human_inclusion_by_kH": {str(kh): round(avg(kh, "any_human_inclusion"), 6) for kh in KS},
                "pair_inclusion_grid": {f"({kh},{ka})": round(cells[(t, kh, ka, c, MAIN_EPS)]["human_pair_inclusion"], 4)
                                        for kh, ka in PAIRS},
                "permissive_gt_strict_pair": ok,
                "permissive_gt_strict_any": perm_any > strict_any + TOL,
                "primary": (t == "K4" and c == 1.0),
            }
            if t == "K4" and c == 1.0:
                h5_ok = ok

    # noise curves (descriptive)
    curves = {}
    for t in TOPOS:
        for kh, ka in CORNERS:
            vals = [cells[(t, kh, ka, 1.0, e)]["mean_winner_phi"] for e in NOISE_EPS]
            curves[f"{t},({kh},{ka})"] = {
                "mean_winner_phi": [round(v, 6) for v in vals],
                "mean_phi_4": [round(cells[(t, kh, ka, 1.0, e)]["mean_phi_4"], 6) for e in NOISE_EPS],
                "monotonic": all(vals[i] >= vals[i + 1] - TOL for i in range(len(vals) - 1)),
            }
    h5["corner_noise_curves_c=1.0"] = curves

    h6_ok = audit["reproduced_count"] >= 7 and audit["disk_unchanged"]
    h6 = {"reproduced_count": audit["reproduced_count"], "total_probes": audit["total_probes"],
          "disk_unchanged": audit["disk_unchanged"], "c2_clamped_invariant": c2["clamped_invariant"]}

    return {k: {"verdict": "SUPPORTED" if ok else "REFUTED", "detail": d}
            for k, ok, d in (("H1", h1_ok, h1), ("H2", h2_ok, h2), ("H3", h3_ok, h3),
                             ("H4", h4_ok, h4), ("H5", h5_ok, h5), ("H6", h6_ok, h6))}


def _cell_line(c: dict[str, Any]) -> str:
    return (f"CELL topo={c['topo']} kH={c['kH']} kA={c['kA']} c={c['c']:.1f} eps={c['eps']:.2f} "
            f"phi4={c['mean_phi_4']:.6f} winner={c['mean_winner_phi']:.6f} "
            f"hpair={c['human_pair_inclusion']:.4f} pos={c['pos_states']}")


QUICK_PARAMS: list[Cell] = [
    ("K4", 1, 1, 1.0, MAIN_EPS),
    ("K4", 2, 2, 1.0, MAIN_EPS),
    ("K4", 3, 3, 1.0, MAIN_EPS),
    ("K4", 1, 3, 1.0, MAIN_EPS),
    ("K4", 3, 1, 1.0, MAIN_EPS),
    ("K4P", 2, 2, 1.0, MAIN_EPS),
    ("K4P", 4, 4, 1.0, MAIN_EPS),
    ("K4", 2, 2, 0.5, MAIN_EPS),
    ("K4", 2, 2, 1.0, 0.50),
]


def run_quick(jobs: int) -> None:
    t0 = time.perf_counter()
    sha_before = compute_pyphi_disk_sha256()
    results = run_cells(QUICK_PARAMS, jobs)
    by_key = {key_of(c): c for c in results}
    c1 = run_c1_control(by_key)
    sha_after = compute_pyphi_disk_sha256()
    c3_ok = (sha_before == sha_after) and sha_before[1] == EXPECTED_PYPHI_SHA256
    print(f"C1 analytical TPM/CM and eps=0.50 null control: {'PASS' if c1['passed'] else 'FAIL'}")
    print(f"C3 PyPhi disk SHA-256 unchanged ({sha_after[0]} files): {'PASS' if c3_ok else 'FAIL'}")
    for k in QUICK_PARAMS:
        print(_cell_line(by_key[k]))
    print(f"QUICK RUN COMPLETE ({len(QUICK_PARAMS)} cells in {time.perf_counter() - t0:.2f}s)")


def all_params() -> list[Cell]:
    params: list[Cell] = []
    for t in TOPOS:
        for kh, ka in PAIRS:
            for c in COUPLINGS:
                params.append((t, kh, ka, c, MAIN_EPS))
    for c in COUPLINGS:
        params.append(("K4P", 4, 4, c, MAIN_EPS))
    seen = set(params)
    for t in TOPOS:
        for kh, ka in CORNERS:
            for e in NOISE_EPS:
                p = (t, kh, ka, 1.0, e)
                if p not in seen:
                    seen.add(p)
                    params.append(p)
    return params


def run_full(jobs: int) -> None:
    t0 = time.perf_counter()
    sha_before = compute_pyphi_disk_sha256()
    params = all_params()
    results = run_cells(params, jobs)
    cells = {key_of(c): c for c in results}
    c1 = run_c1_control(cells)
    c2 = run_c2_control()

    dual: dict[str, Any] = {}
    for c in COUPLINGS:
        dual[f"predicted K4 (1,1) vs (3,3) c={c}"] = duality_compare(
            cells[("K4", 1, 1, c, MAIN_EPS)], cells[("K4", 3, 3, c, MAIN_EPS)])
        dual[f"predicted K4P (1,1) vs (4,4) c={c}"] = duality_compare(
            cells[("K4P", 1, 1, c, MAIN_EPS)], cells[("K4P", 4, 4, c, MAIN_EPS)])
        dual[f"predicted K4P (2,2) vs (3,3) c={c}"] = duality_compare(
            cells[("K4P", 2, 2, c, MAIN_EPS)], cells[("K4P", 3, 3, c, MAIN_EPS)])
        dual[f"non-dual K4P (1,1) vs (3,3) c={c}"] = duality_compare(
            cells[("K4P", 1, 1, c, MAIN_EPS)], cells[("K4P", 3, 3, c, MAIN_EPS)])
        dual[f"predicted K4 (1,3) vs (3,1) [bit-flip maps (1,3) to (3,1)] c={c}"] = duality_compare(
            cells[("K4", 1, 3, c, MAIN_EPS)], cells[("K4", 3, 1, c, MAIN_EPS)])

    sha_after = compute_pyphi_disk_sha256()
    audit = run_pyphi_audit(results, c2, dual, sha_before, sha_after)
    hyp = score_hypotheses(cells, c2, audit, dual)
    elapsed = time.perf_counter() - t0

    out = pathlib.Path(__file__).resolve().parent / "results"
    out.mkdir(parents=True, exist_ok=True)
    summary = {
        "study": "threshold_quorum_spectrum_n4",
        "pyphi_version": importlib.metadata.version("pyphi"),
        "runtime_s": round(elapsed, 2),
        "unique_networks": len(results),
        "total_sia_calls": sum(c["sia_calls"] for c in results),
        "c2_sia_calls": c2["sia_calls"],
        "controls": {"C1": c1, "C2": c2,
                     "C3": {"passed": audit["disk_unchanged"], "pyphi_files": sha_after[0], "sha256": sha_after[1]}},
        "hypotheses": hyp,
        "cells": results,
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"DONE: {len(results)} unique networks, {summary['total_sia_calls']} sia() calls (+{c2['sia_calls']} C2) in {elapsed:.2f}s")
    print(f"C1={c1['passed']} C2_clamped_invariant={c2['clamped_invariant']} (raw_asym={c2['raw_asym_count']}, clamped_asym={c2['clamped_asym_count']}) C3={audit['disk_unchanged']}")
    for t in TOPOS:
        for c in COUPLINGS:
            for kh in KS:
                print(f"GRID {t} c={c} kH={kh} " + " ".join(
                    f"kA={ka}:phi4={cells[(t, kh, ka, c, MAIN_EPS)]['mean_phi_4']:.6f}/hp={cells[(t, kh, ka, c, MAIN_EPS)]['human_pair_inclusion']:.3f}" for ka in KS))
    for c in COUPLINGS:
        print(f"GRID K4P (4,4) c={c} phi4={cells[('K4P', 4, 4, c, MAIN_EPS)]['mean_phi_4']:.6f}")
    for k, v in hyp.items():
        print(f"  {k}: {v['verdict']}")
    print(f"PyPhi audit: {audit['reproduced_count']}/{audit['total_probes']} reproduced")


def main() -> None:
    p = argparse.ArgumentParser(description="Threshold / quorum spectrum (n=4)")
    p.add_argument("--quick", action="store_true")
    p.add_argument("--jobs", type=int, default=2)
    a = p.parse_args()
    jobs = max(1, min(2, a.jobs))
    run_quick(jobs) if a.quick else run_full(jobs)


if __name__ == "__main__":
    main()
