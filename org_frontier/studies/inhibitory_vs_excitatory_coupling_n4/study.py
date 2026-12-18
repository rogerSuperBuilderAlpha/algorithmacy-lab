"""Excitatory Consensus vs. Inhibitory Devil's-Advocate Dissent in Signed Directed Triads (n = 4).

Exact IIT 4.0 pyphi.new_big_phi.sia() study on a fixed strongly connected 4-node
directed graph (4-cycle H1 -> H2 -> A -> O -> H1 plus cross-links H1 <-> A and
H2 <-> O) whose cycle edges carry explicit signs (+1 excitatory, -1 inhibitory /
NOT-inverted input before gate evaluation). Sweeps the number of inhibitory cycle
edges k in {0..4}, inhibition strength inh in {0.0, 0.50, 1.0}, and gate rule in
{AND, XOR, MAJ}.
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

# Silence progress bars and inner parallelism before importing pyphi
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
RULES = ("AND", "XOR", "MAJ")
K_GRID = (0, 1, 2, 3, 4)
INH_GRID = (0.0, 0.50, 1.0)
MAIN_EPS = 0.05
NOISE_EPS = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_CORNERS = (
    (0, 1.0),   # all-excitatory consensus
    (1, 1.0),   # single devil's-advocate edge (frustrated)
    (2, 1.0),   # balanced double inhibition
    (1, 0.5),   # partial inhibition, single edge functionally cut
)
C2_CORNERS = ((0, 1.0), (1, 1.0), (2, 1.0))
EXPECTED_PYPHI_SHA256 = "54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471"

# Cycle edges in fixed order e1..e4: H1->H2, H2->A, A->O, O->H1 (as (src, dst))
CYCLE_EDGES = ((0, 1), (1, 2), (2, 3), (3, 0))
# Cross-links (always excitatory): H1->A, A->H1, H2->O, O->H2
CROSS_EDGES = ((0, 2), (2, 0), (1, 3), (3, 1))
# For each target: (cycle source, cross source)
INPUTS = {
    0: (3, 2),  # H1 <- O (cycle e4), A (cross)
    1: (0, 3),  # H2 <- H1 (cycle e1), O (cross)
    2: (1, 0),  # A  <- H2 (cycle e2), H1 (cross)
    3: (2, 1),  # O  <- A (cycle e3), H2 (cross)
}
CYCLE_EDGE_OF_TARGET = {1: 0, 2: 1, 3: 2, 0: 3}

SUBSETS: tuple[tuple[int, ...], ...] = tuple(
    s
    for k in (2, 3, 4)
    for s in itertools.combinations(range(N_NODES), k)
)
SUBSET_NAMES = {s: "".join(NODE_LABELS[i] for i in s) for s in SUBSETS}
STATES: tuple[tuple[int, ...], ...] = tuple(
    tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(1 << N_NODES)
)
TOL = 1e-9


def compute_pyphi_disk_sha256() -> tuple[int, str]:
    pyphi_dir = pathlib.Path(pyphi.__file__).resolve().parent
    py_files = sorted(pyphi_dir.rglob("*.py"))
    lines = []
    for p in py_files:
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        lines.append(f"{h}  {p}\n")
    combined = hashlib.sha256("".join(lines).encode("utf-8")).hexdigest()
    return len(py_files), combined


def edge_signs(k: int) -> tuple[int, ...]:
    """Sign (-1 inhibitory) of cycle edges e1..e4: the first k are inhibitory."""
    return tuple(-1 if i < k else 1 for i in range(4))


def effective_input(x: int, sign: int, inh: float) -> float:
    if sign > 0:
        return float(x)
    return (1.0 - inh) * float(x) + inh * (1.0 - float(x))


def gate(rule: str, u: float, v: float) -> float:
    if rule == "AND":
        return u * v
    if rule == "XOR":
        return u + v - 2.0 * u * v
    if rule == "MAJ":
        return 0.5 * (u + v)
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    k: int, inh: float, rule: str, eps: float
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact state-by-node TPM (16 x 4, LOLI order) and analytical CM (4 x 4)."""
    signs = edge_signs(k)
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    for idx, state in enumerate(STATES):
        for dst in range(N_NODES):
            cyc_src, cross_src = INPUTS[dst]
            u = effective_input(state[cyc_src], signs[CYCLE_EDGE_OF_TARGET[dst]], inh)
            v = float(state[cross_src])
            p_det = gate(rule, u, v)
            tpm[idx, dst] = (1.0 - 2.0 * eps) * p_det + eps

    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    for i, (src, dst) in enumerate(CYCLE_EDGES):
        cut = signs[i] < 0 and abs(inh - 0.5) < 1e-12
        if not cut:
            cm[src, dst] = 1
    for src, dst in CROSS_EDGES:
        cm[src, dst] = 1
    # Analytical CM = functional dependence of the noise-free TPM. A structurally present
    # edge can be functionally absent, e.g. under XOR a constant-0.5 cycle input makes
    # XOR(0.5, v) = 0.5, silencing the cross input as well.
    tpm_clean, _ = (tpm, None) if eps < 0.5 else (None, None)
    if eps >= 0.5:
        tpm_clean = np.zeros_like(tpm)
        for idx, state in enumerate(STATES):
            for dst in range(N_NODES):
                cyc_src, cross_src = INPUTS[dst]
                u = effective_input(state[cyc_src], signs[CYCLE_EDGE_OF_TARGET[dst]], inh)
                tpm_clean[idx, dst] = gate(rule, u, float(state[cross_src]))
    dep_cm = np.zeros_like(cm)
    for src in range(N_NODES):
        for dst in range(N_NODES):
            if cm[src, dst] and any(
                abs(tpm_clean[idx, dst] - tpm_clean[idx ^ (1 << src), dst]) > 1e-12 for idx in range(16)
            ):
                dep_cm[src, dst] = 1
    return tpm, dep_cm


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


def evaluate_cell(params: tuple[int, float, str, float]) -> dict[str, Any]:
    """Evaluate all 11 multi-node subsets x 16 states for one (k, inh, rule, eps) cell."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    k, inh, rule, eps = params
    tpm, cm = build_tpm_and_cm(k, inh, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    subset_raw: dict[tuple[int, ...], list[float | None]] = {s: [] for s in SUBSETS}
    subset_clamped: dict[tuple[int, ...], list[float]] = {s: [] for s in SUBSETS}
    neg_count = 0
    min_raw = 0.0
    min_raw_example: dict[str, Any] | None = None
    unreachable_count = 0
    sia_calls = 0

    for state_idx, state in enumerate(STATES):
        for s in SUBSETS:
            sia_calls += 1
            try:
                sub = pyphi.Subsystem(net, state, s)
                res = new_big_phi.sia(sub)
                raw = float(res.phi)
                clamped = max(0.0, raw)
                subset_raw[s].append(raw)
                subset_clamped[s].append(clamped)
                if raw < -TOL:
                    neg_count += 1
                    if raw < min_raw:
                        min_raw = raw
                        min_raw_example = {
                            "k": k,
                            "inh": inh,
                            "rule": rule,
                            "eps": eps,
                            "subset": SUBSET_NAMES[s],
                            "state": list(state),
                            "raw_phi": raw,
                        }
            except StateUnreachableError:
                unreachable_count += 1
                subset_raw[s].append(None)
                subset_clamped[s].append(0.0)

    pos_states = 0
    unique_4_wins = 0
    unique_wins_by_subset: dict[str, int] = {SUBSET_NAMES[s]: 0 for s in SUBSETS}
    tie_states = 0
    winner_phis: list[float] = []
    node_inc_pos = [0, 0, 0, 0]

    for state_idx in range(len(STATES)):
        vals = {s: subset_clamped[s][state_idx] for s in SUBSETS}
        best = max(vals.values())
        winner_phis.append(best)
        if best <= TOL:
            continue
        pos_states += 1
        winners = [s for s, v in vals.items() if abs(v - best) <= TOL]
        for j in range(N_NODES):
            if any(j in s for s in winners):
                node_inc_pos[j] += 1
        if len(winners) == 1:
            win_s = winners[0]
            unique_wins_by_subset[SUBSET_NAMES[win_s]] += 1
            if win_s == (0, 1, 2, 3):
                unique_4_wins += 1
        else:
            tie_states += 1

    subset_means = {SUBSET_NAMES[s]: float(np.mean(subset_clamped[s])) for s in SUBSETS}

    return {
        "k": k,
        "inh": inh,
        "rule": rule,
        "eps": eps,
        "cycle_sign_product": (-1) ** k,
        "balanced": (k % 2 == 0),
        "sia_calls": sia_calls,
        "unreachable_count": unreachable_count,
        "neg_raw_count": neg_count,
        "min_raw_phi": min_raw,
        "min_raw_example": min_raw_example,
        "mean_phi_4": subset_means["H1H2AO"],
        "mean_winner_phi": float(np.mean(winner_phis)),
        "pos_states": pos_states,
        "tie_states": tie_states,
        "unique_4_wins": unique_4_wins,
        "unique_4_rate_pos": (unique_4_wins / pos_states) if pos_states > 0 else 0.0,
        "node_inclusion_pos": {
            NODE_LABELS[j]: (node_inc_pos[j] / pos_states) if pos_states > 0 else 0.0
            for j in range(N_NODES)
        },
        "unique_wins_by_subset": {kk: v for kk, v in unique_wins_by_subset.items() if v > 0},
        "subset_means": subset_means,
        "clamped_table": {SUBSET_NAMES[s]: [round(x, 12) for x in subset_clamped[s]] for s in SUBSETS},
    }


def _worker_raise_unreachable(state: tuple[int, ...]) -> None:
    raise StateUnreachableError(state)


def run_c1_control(cells_by_key: dict[tuple[int, float, str, float], dict[str, Any]]) -> dict[str, Any]:
    max_analytic_err = 0.0
    shape_ok = True
    bounds_ok = True
    cm_ok = True
    cm_checked = 0
    for (k, inh, rule, eps) in cells_by_key:
        tpm, cm = build_tpm_and_cm(k, inh, rule, eps)
        if tpm.shape != (16, 4) or cm.shape != (4, 4):
            shape_ok = False
        if float(tpm.min()) < 0.0 or float(tpm.max()) > 1.0:
            bounds_ok = False
        if eps < 0.50:
            cm_checked += 1
            for src in range(N_NODES):
                for dst in range(N_NODES):
                    depends = False
                    for idx in range(16):
                        flipped = idx ^ (1 << src)
                        if abs(tpm[idx, dst] - tpm[flipped, dst]) > 1e-12:
                            depends = True
                            break
                    if int(depends) != int(cm[src, dst]):
                        cm_ok = False
        signs = edge_signs(k)
        for idx, state in enumerate(STATES):
            for dst in range(N_NODES):
                cyc_src, cross_src = INPUTS[dst]
                u = effective_input(state[cyc_src], signs[CYCLE_EDGE_OF_TARGET[dst]], inh)
                p = (1.0 - 2.0 * eps) * gate(rule, u, float(state[cross_src])) + eps
                max_analytic_err = max(max_analytic_err, abs(tpm[idx, dst] - p))

    inh0_identical = True
    for rule in RULES:
        base, _ = build_tpm_and_cm(0, 0.0, rule, MAIN_EPS)
        for k in K_GRID:
            t, _ = build_tpm_and_cm(k, 0.0, rule, MAIN_EPS)
            if not np.array_equal(base, t):
                inh0_identical = False

    eps05_cells = [v for (k, inh, rule, eps), v in cells_by_key.items() if abs(eps - 0.50) < 1e-12]
    max_phi_at_05 = max((c["mean_winner_phi"] for c in eps05_cells), default=0.0)
    max_subset_at_05 = max((max(c["subset_means"].values()) for c in eps05_cells), default=0.0)
    passed = (
        shape_ok and bounds_ok and cm_ok and inh0_identical
        and max_analytic_err < 1e-12
        and len(eps05_cells) > 0
        and max_phi_at_05 <= TOL
        and max_subset_at_05 <= TOL
    )
    return {
        "passed": passed,
        "shape_ok": shape_ok,
        "bounds_ok": bounds_ok,
        "cm_ok": cm_ok,
        "cm_networks_checked": cm_checked,
        "inh0_all_k_identical_tpm": inh0_identical,
        "max_analytic_err": max_analytic_err,
        "eps05_cells_checked": len(eps05_cells),
        "max_phi_at_eps05": max_phi_at_05,
    }


def _sia_table(net: Any, perm: tuple[int, ...] | None = None) -> dict[tuple[tuple[int, ...], tuple[int, ...]], float]:
    """Raw sia.phi for all states x subsets; if perm given, states/subsets are mapped back to original labels."""
    out: dict[tuple[tuple[int, ...], tuple[int, ...]], float] = {}
    if perm is None:
        for state in STATES:
            for s in SUBSETS:
                try:
                    out[(state, s)] = float(new_big_phi.sia(pyphi.Subsystem(net, state, s)).phi)
                except StateUnreachableError:
                    out[(state, s)] = float("nan")
        return out
    inv_perm = [0] * N_NODES
    for new_k, old_k in enumerate(perm):
        inv_perm[old_k] = new_k
    for state in STATES:
        p_state = tuple(state[old_k] for old_k in perm)
        for s in SUBSETS:
            p_s = tuple(sorted(inv_perm[old_k] for old_k in s))
            try:
                out[(state, s)] = float(new_big_phi.sia(pyphi.Subsystem(net, p_state, p_s)).phi)
            except StateUnreachableError:
                out[(state, s)] = float("nan")
    return out


def run_c2_control() -> dict[str, Any]:
    """(a) Node-relabeling invariance; (b) XOR sign-gauge invariance across k."""
    perms = {
        "reversal": (3, 2, 1, 0),
        "human_swap": (1, 0, 2, 3),
    }
    total_checks = 0
    raw_asym = 0
    clamped_asym = 0
    unreachable_pairs = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    worst_raw_example: dict[str, Any] | None = None
    worst_clamped_example: dict[str, Any] | None = None

    for k, inh in C2_CORNERS:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(k, inh, rule, MAIN_EPS)
            net_orig = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            orig_vals = _sia_table(net_orig)
            for pname, perm in perms.items():
                p_tpm, p_cm = permute_tpm_cm(tpm, cm, perm)
                p_labels = tuple(NODE_LABELS[old_k] for old_k in perm)
                net_p = pyphi.Network(p_tpm, cm=p_cm, node_labels=p_labels)
                perm_vals = _sia_table(net_p, perm)
                for key, v0 in orig_vals.items():
                    v1 = perm_vals[key]
                    total_checks += 1
                    if np.isnan(v0) or np.isnan(v1):
                        unreachable_pairs += 1
                        if np.isnan(v0) != np.isnan(v1):
                            clamped_asym += 1
                        continue
                    c0, c1 = max(0.0, v0), max(0.0, v1)
                    rdiff = abs(v0 - v1)
                    cdiff = abs(c0 - c1)
                    state, s = key
                    if rdiff > TOL:
                        raw_asym += 1
                        if rdiff > max_raw_diff:
                            max_raw_diff = rdiff
                            worst_raw_example = {
                                "perm": pname, "k": k, "inh": inh, "rule": rule,
                                "subset": SUBSET_NAMES[s], "state": list(state),
                                "raw_orig": v0, "raw_perm": v1, "diff": rdiff,
                            }
                    if cdiff > TOL:
                        clamped_asym += 1
                        if cdiff > max_clamped_diff:
                            max_clamped_diff = cdiff
                            worst_clamped_example = {
                                "perm": pname, "k": k, "inh": inh, "rule": rule,
                                "subset": SUBSET_NAMES[s], "state": list(state),
                                "clamped_orig": c0, "clamped_perm": c1, "diff": cdiff,
                            }

    # (b) XOR sign-gauge invariance across k at inh=1.0, eps=0.05
    gauge: dict[str, Any] = {}
    tables: dict[int, dict[Any, float]] = {}
    for k in K_GRID:
        tpm, cm = build_tpm_and_cm(k, 1.0, "XOR", MAIN_EPS)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        tables[k] = _sia_table(net)
    base = tables[0]
    base_sorted = sorted(max(0.0, v) if not np.isnan(v) else 0.0 for v in base.values())
    gauge_ok = True
    for k in K_GRID:
        t = tables[k]
        srt = sorted(max(0.0, v) if not np.isnan(v) else 0.0 for v in t.values())
        multiset_diff = max(abs(a - b) for a, b in zip(base_sorted, srt))
        statewise_diff = max(
            abs((0.0 if np.isnan(base[key]) else max(0.0, base[key])) - (0.0 if np.isnan(t[key]) else max(0.0, t[key])))
            for key in base
        )
        phi4 = float(np.mean([max(0.0, t[(st, (0, 1, 2, 3))]) if not np.isnan(t[(st, (0, 1, 2, 3))]) else 0.0 for st in STATES]))
        ok = multiset_diff <= TOL
        if k != 0 and not ok:
            gauge_ok = False
        gauge[f"k={k}"] = {
            "multiset_max_diff_vs_k0": multiset_diff,
            "statewise_max_diff_vs_k0": statewise_diff,
            "mean_phi_4": phi4,
            "multiset_invariant_vs_k0": ok,
        }

    return {
        "total_checks": total_checks,
        "unreachable_pairs": unreachable_pairs,
        "raw_asym_count": raw_asym,
        "max_raw_diff": max_raw_diff,
        "worst_raw_example": worst_raw_example,
        "clamped_asym_count": clamped_asym,
        "max_clamped_diff": max_clamped_diff,
        "worst_clamped_example": worst_clamped_example,
        "clamped_invariant": clamped_asym == 0,
        "xor_sign_gauge": gauge,
        "xor_sign_gauge_invariant": gauge_ok,
    }


def run_pyphi_audit(
    all_cells: list[dict[str, Any]],
    c2_res: dict[str, Any],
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
        key=lambda x: x["raw_phi"],
        default=None,
    )
    defects["1_negative_raw_sia_phi"] = {
        "reproduced": total_neg > 0,
        "source_ref": "pyphi/new_big_phi/__init__.py:297 (sia)",
        "neg_count": total_neg,
        "total_sia_calls": total_sia,
        "min_raw_phi": min_raw,
        "example": min_ex,
    }

    defects["2_relabeling_asymmetry"] = {
        "reproduced": (c2_res["raw_asym_count"] > 0) or (c2_res["clamped_asym_count"] > 0),
        "source_ref": "pyphi/new_big_phi/__init__.py:290-330 (sia_minimization_key / sia); tie order & shortcircuit at :389",
        "total_checks": c2_res["total_checks"],
        "raw_asym_count": c2_res["raw_asym_count"],
        "max_raw_diff": c2_res["max_raw_diff"],
        "clamped_asym_count": c2_res["clamped_asym_count"],
        "max_clamped_diff": c2_res["max_clamped_diff"],
        "worst_raw_example": c2_res["worst_raw_example"],
        "worst_clamped_example": c2_res["worst_clamped_example"],
    }

    mutated_nets = 0
    total_false_edges = 0
    total_missing_edges = 0
    main_count = 0
    infer_examples = []
    for k in K_GRID:
        for inh in INH_GRID:
            for rule in RULES:
                main_count += 1
                tpm, cm = build_tpm_and_cm(k, inh, rule, MAIN_EPS)
                inferred = ExplicitTPM(tpm).infer_cm().astype(int)
                if not np.array_equal(inferred, cm):
                    mutated_nets += 1
                    fe = int(np.sum((inferred == 1) & (cm == 0)))
                    me = int(np.sum((inferred == 0) & (cm == 1)))
                    total_false_edges += fe
                    total_missing_edges += me
                    if len(infer_examples) < 5:
                        infer_examples.append({"k": k, "inh": inh, "rule": rule, "false_edges": fe, "missing_edges": me})
    defects["3_infer_cm_false_edges"] = {
        "reproduced": mutated_nets > 0,
        "source_ref": "pyphi/tpm.py:478 (ExplicitTPM.infer_cm)",
        "mutated_networks": mutated_nets,
        "total_networks_tested": main_count,
        "total_false_edges": total_false_edges,
        "total_missing_edges": total_missing_edges,
        "examples": infer_examples,
    }

    tpm_star, cm_star = build_tpm_and_cm(1, 1.0, "XOR", MAIN_EPS)
    net_cm = pyphi.Network(tpm_star, cm=cm_star, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_star, cm=None, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    vals_cm = [float(new_big_phi.sia(pyphi.Subsystem(net_cm, st, (0, 1, 2, 3))).phi) for st in STATES]
    dt_cm = time.perf_counter() - t0
    t0 = time.perf_counter()
    vals_none = [float(new_big_phi.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi) for st in STATES]
    dt_none = time.perf_counter() - t0
    slowdown_none = dt_none / max(dt_cm, 1e-9)
    max_drift_none = max(abs(a - b) for a, b in zip(vals_cm, vals_none))
    defects["4_cm_none_slowdown_and_drift"] = {
        "reproduced": (slowdown_none > 1.5) or (max_drift_none > TOL),
        "source_ref": "pyphi/network.py:98 (Network.__init__ cm is None)",
        "probe_network": "(k=1, inh=1.0, XOR, eps=0.05)",
        "dt_explicit_cm_s": round(dt_cm, 6),
        "dt_cm_none_s": round(dt_none, 6),
        "slowdown_factor": round(slowdown_none, 3),
        "max_raw_phi_drift": max_drift_none,
    }

    # Ghost edge on absent H1 -> O (index 0 -> 3)
    tpm_ghost = tpm_star.copy()
    assert cm_star[0, 3] == 0
    for idx, state in enumerate(STATES):
        if state[0] == 1:
            tpm_ghost[idx, 3] = min(1.0, tpm_ghost[idx, 3] + 1e-9)
    inferred_ghost = ExplicitTPM(tpm_ghost).infer_cm().astype(int)
    inferred_clean = ExplicitTPM(tpm_star).infer_cm().astype(int)
    ghost_extra_edges = int(np.sum((inferred_ghost == 1) & (cm_star == 0)))
    net_ghost = pyphi.Network(tpm_ghost, cm=inferred_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    for st in STATES:
        new_big_phi.sia(pyphi.Subsystem(net_ghost, st, (0, 1, 2, 3)))
    dt_ghost = time.perf_counter() - t0
    defects["5_ghost_edge_1e9"] = {
        "reproduced": ghost_extra_edges > 0,
        "source_ref": "pyphi/tpm.py:478 (ExplicitTPM.infer_cm zero-tolerance equality)",
        "ghost_edge": "H1 -> O (+1e-9)",
        "ghost_false_edges_vs_cm": ghost_extra_edges,
        "inferred_clean_edges": int(inferred_clean.sum()),
        "inferred_ghost_edges": int(inferred_ghost.sum()),
        "dt_explicit_cm_s": round(dt_cm, 6),
        "dt_ghost_s": round(dt_ghost, 6),
        "slowdown_factor": round(dt_ghost / max(dt_cm, 1e-9), 3),
    }

    mc_tested = 0
    mc_singletons = 0
    mc_null = 0
    mc_null_attr_err = 0
    mc_relabel_flips = 0
    perm_rev = (3, 2, 1, 0)
    for k, inh in ((0, 1.0), (1, 1.0), (2, 1.0), (1, 0.5)):
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(k, inh, rule, MAIN_EPS)
            net0 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            p_tpm, p_cm = permute_tpm_cm(tpm, cm, perm_rev)
            net1 = pyphi.Network(p_tpm, cm=p_cm, node_labels=tuple(NODE_LABELS[j] for j in perm_rev))
            for st in STATES:
                mc_tested += 1
                mc0 = new_big_phi.maximal_complex(net0, st)
                p_st = tuple(st[j] for j in perm_rev)
                mc1 = new_big_phi.maximal_complex(net1, p_st)
                n0 = type(mc0).__name__ == "NullPhiStructure"
                n1 = type(mc1).__name__ == "NullPhiStructure"
                if n0:
                    mc_null += 1
                    try:
                        _ = mc0.node_indices
                    except AttributeError:
                        mc_null_attr_err += 1
                    if not n1:
                        mc_relabel_flips += 1
                else:
                    if len(mc0.node_indices) == 1:
                        mc_singletons += 1
                    if n1:
                        mc_relabel_flips += 1
                    else:
                        s0 = set(NODE_LABELS[i] for i in mc0.node_indices)
                        s1 = set(NODE_LABELS[perm_rev[i]] for i in mc1.node_indices)
                        if s0 != s1:
                            mc_relabel_flips += 1
    defects["6_maximal_complex_and_null_phi_structure"] = {
        "reproduced": (mc_singletons > 0) or (mc_null_attr_err > 0) or (mc_relabel_flips > 0),
        "source_ref": "pyphi/new_big_phi/__init__.py:519 (NullPhiStructure) & :578 (maximal_complex)",
        "states_tested": mc_tested,
        "singleton_winners": mc_singletons,
        "null_phi_structure_returns": mc_null,
        "null_phi_structure_attr_errors": mc_null_attr_err,
        "relabeling_flips": mc_relabel_flips,
    }

    live_unreachable = sum(c["unreachable_count"] for c in all_cells)
    err_orig = StateUnreachableError((1, 0, 1, 0))
    err_unpickled = pickle.loads(pickle.dumps(err_orig))
    pickle_doubled = len(str(err_unpickled)) > len(str(err_orig)) and "state" in str(err_unpickled).lower()
    pool_doubled = False
    pool_msg = ""
    with concurrent.futures.ProcessPoolExecutor(max_workers=1) as ex:
        fut = ex.submit(_worker_raise_unreachable, (1, 0, 1, 0))
        try:
            fut.result()
        except StateUnreachableError as e:
            pool_msg = str(e)
            pool_doubled = len(pool_msg) > len(str(err_orig))
    defects["7_state_unreachable_pickle_doubling"] = {
        "reproduced": pickle_doubled or pool_doubled,
        "live_unreachable_observed": live_unreachable > 0,
        "source_ref": "pyphi/exceptions.py:13-16 (StateUnreachableError.__init__)",
        "live_unreachable_count": live_unreachable,
        "orig_msg": str(err_orig),
        "unpickled_msg": str(err_unpickled),
        "pool_msg": pool_msg,
        "pickle_doubled": pickle_doubled,
        "pool_doubled": pool_doubled,
    }

    ci_reproduced = False
    ci_detail = ""
    try:
        res_ci = ExplicitTPM(tpm_star).conditionally_independent()
        ci_detail = f"returned {res_ci!r} on 2D state-by-node TPM"
        ci_reproduced = not bool(res_ci)
    except Exception as exc:
        ci_reproduced = True
        ci_detail = f"raised {type(exc).__name__}: {exc}"
    defects["8_conditionally_independent_2d_tpm"] = {
        "reproduced": ci_reproduced,
        "source_ref": "pyphi/tpm.py:329 (ExplicitTPM.conditionally_independent)",
        "detail": ci_detail,
    }

    mats = list(_cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    defects["9_cut_matrices_symmetric_asymmetry"] = {
        "reproduced": asym_mats > 0,
        "source_ref": "pyphi/partition.py:721 (_cut_matrices)",
        "total_matrices": len(mats),
        "asymmetric_matrices": asym_mats,
    }

    sia_sample = new_big_phi.sia(pyphi.Subsystem(net_cm, (0, 0, 0, 0), (0, 1, 2, 3)))
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        jtxt = jsonify.dumps(sia_sample)
    warn_msgs = [f"{w.category.__name__}: {w.message}" for w in caught]
    has_ties_attr = hasattr(sia_sample, "ties")
    ties_in_json = '"ties"' in jtxt
    defects["10_jsonify_dumps_sia_warnings_or_ties"] = {
        "reproduced": (len(warn_msgs) > 0) or (has_ties_attr and not ties_in_json),
        "source_ref": "pyphi/jsonify.py:186 (dumps)",
        "warning_count": len(warn_msgs),
        "sample_warnings": warn_msgs[:5],
        "has_ties_attr": has_ties_attr,
        "ties_serialized": ties_in_json,
    }

    reproduced_count = sum(1 for d in defects.values() if d["reproduced"])
    return {
        "pyphi_version": importlib.metadata.version("pyphi"),
        "pyphi_files_count_before": sha_before[0],
        "pyphi_sha256_before": sha_before[1],
        "pyphi_files_count_after": sha_after[0],
        "pyphi_sha256_after": sha_after[1],
        "disk_unchanged": (sha_before == sha_after) and (sha_before[1] == EXPECTED_PYPHI_SHA256),
        "reproduced_count": reproduced_count,
        "total_probes": len(defects),
        "defects": defects,
        "ergonomics_notes": [
            "pyphi exposes no top-level pyphi.__version__; version must be read via importlib.metadata.version('pyphi').",
            "The run environment ships an unused graphillion.py stub; this study never imports it.",
        ],
    }


def score_hypotheses(
    cells_by_key: dict[tuple[int, float, str, float], dict[str, Any]],
    audit: dict[str, Any],
    c2: dict[str, Any],
) -> dict[str, Any]:
    def c(k: int, inh: float, rule: str, eps: float = MAIN_EPS) -> dict[str, Any]:
        return cells_by_key[(k, inh, rule, eps)]

    # H1: XOR sign-gauge invariance at inh=1.0
    h1_ok = bool(c2["xor_sign_gauge_invariant"])
    h1_detail = c2["xor_sign_gauge"]

    # H2: odd frustration collapses AND and MAJ
    h2_detail: dict[str, Any] = {}
    h2_ok = True
    for rule in ("AND", "MAJ"):
        p0 = c(0, 1.0, rule)["mean_phi_4"]
        p1 = c(1, 1.0, rule)["mean_phi_4"]
        p3 = c(3, 1.0, rule)["mean_phi_4"]
        ok = (p1 < p0 - TOL) and (p3 < p0 - TOL)
        h2_ok = h2_ok and ok
        h2_detail[rule] = {
            "phi4_k0": round(p0, 6), "phi4_k1": round(p1, 6), "phi4_k3": round(p3, 6),
            "phi4_k2": round(c(2, 1.0, rule)["mean_phi_4"], 6),
            "phi4_k4": round(c(4, 1.0, rule)["mean_phi_4"], 6),
            "odd_below_k0": ok,
        }

    # H3: inhibitory dissent rescues MAJ
    maj0 = c(0, 1.0, "MAJ")["mean_phi_4"]
    maj_k = {k: c(k, 1.0, "MAJ")["mean_phi_4"] for k in K_GRID}
    h3_ok = (maj0 <= TOL) and any(maj_k[k] > TOL for k in (1, 2, 3, 4))
    h3_detail = {"maj_phi4_by_k_inh1": {str(k): round(v, 6) for k, v in maj_k.items()}}

    # H4: main-grid ordering and balanced vs frustrated
    main_by_rule = {
        rule: float(np.mean([c(k, inh, rule)["mean_phi_4"] for k in K_GRID for inh in INH_GRID]))
        for rule in RULES
    }
    order_ok = main_by_rule["XOR"] > main_by_rule["AND"] + TOL and main_by_rule["AND"] > main_by_rule["MAJ"] + TOL
    bal_detail: dict[str, Any] = {}
    bal_ok = True
    for rule in ("AND", "MAJ"):
        bal = float(np.mean([c(k, 1.0, rule)["mean_phi_4"] for k in (2, 4)]))
        fru = float(np.mean([c(k, 1.0, rule)["mean_phi_4"] for k in (1, 3)]))
        ok = bal > fru + TOL
        bal_ok = bal_ok and ok
        bal_detail[rule] = {"balanced_k2_k4_mean": round(bal, 6), "frustrated_k1_k3_mean": round(fru, 6), "balanced_gt_frustrated": ok}
    h4_ok = order_ok and bal_ok
    h4_detail = {
        "main_grid_mean_phi_4": {k: round(v, 6) for k, v in main_by_rule.items()},
        "order_XOR_gt_AND_gt_MAJ": order_ok,
        "balance_effect": bal_detail,
        "grid_phi4": {
            rule: {f"inh={inh}": {f"k={k}": round(c(k, inh, rule)["mean_phi_4"], 6) for k in K_GRID} for inh in INH_GRID}
            for rule in RULES
        },
    }

    # H5: monotonic noise decay
    monotonic_curves = 0
    non_monotonic_list = []
    curves_summary = {}
    for k, inh in NOISE_CORNERS:
        for rule in RULES:
            vals = [c(k, inh, rule, e)["mean_winner_phi"] for e in NOISE_EPS]
            is_mono = all(vals[i] >= vals[i + 1] - TOL for i in range(len(vals) - 1)) and abs(vals[-1]) <= TOL
            key = f"k={k},inh={inh},{rule}"
            curves_summary[key] = {"monotonic": is_mono, "values": [round(v, 6) for v in vals],
                                  "unreachable": [c(k, inh, rule, e)["unreachable_count"] for e in NOISE_EPS]}
            if is_mono:
                monotonic_curves += 1
            else:
                non_monotonic_list.append(key)
    h5_ok = monotonic_curves == len(NOISE_CORNERS) * len(RULES)
    h5_detail = {
        "monotonic_curves": monotonic_curves,
        "total_curves": len(NOISE_CORNERS) * len(RULES),
        "non_monotonic": non_monotonic_list,
        "curves": curves_summary,
    }

    h6_ok = (audit["reproduced_count"] >= 7) and audit["disk_unchanged"]
    h6_detail = {
        "reproduced_count": audit["reproduced_count"],
        "total_probes": audit["total_probes"],
        "disk_unchanged": audit["disk_unchanged"],
    }

    return {
        "H1": {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "detail": h1_detail},
        "H2": {"verdict": "SUPPORTED" if h2_ok else "REFUTED", "detail": h2_detail},
        "H3": {"verdict": "SUPPORTED" if h3_ok else "REFUTED", "detail": h3_detail},
        "H4": {"verdict": "SUPPORTED" if h4_ok else "REFUTED", "detail": h4_detail},
        "H5": {"verdict": "SUPPORTED" if h5_ok else "REFUTED", "detail": h5_detail},
        "H6": {"verdict": "SUPPORTED" if h6_ok else "REFUTED", "detail": h6_detail},
    }


def _cell_line(c: dict[str, Any]) -> str:
    return (
        f"CELL k={c['k']} inh={c['inh']:.2f} rule={c['rule']} eps={c['eps']:.2f} "
        f"phi4={c['mean_phi_4']:.6f} winner={c['mean_winner_phi']:.6f} "
        f"u4={c['unique_4_rate_pos']:.4f} A_inc={c['node_inclusion_pos']['A']:.4f}"
    )


QUICK_PARAMS = [
    (0, 1.0, "AND", MAIN_EPS),
    (0, 1.0, "XOR", MAIN_EPS),
    (0, 1.0, "MAJ", MAIN_EPS),
    (1, 1.0, "AND", MAIN_EPS),
    (1, 1.0, "XOR", MAIN_EPS),
    (1, 1.0, "MAJ", MAIN_EPS),
    (2, 1.0, "XOR", MAIN_EPS),
    (1, 0.5, "XOR", MAIN_EPS),
    (4, 1.0, "AND", MAIN_EPS),
    (0, 1.0, "XOR", 0.50),
]


def run_quick(jobs: int) -> None:
    t_start = time.perf_counter()
    sha_before = compute_pyphi_disk_sha256()
    with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
        results = list(ex.map(evaluate_cell, QUICK_PARAMS))
    by_key = {(c["k"], c["inh"], c["rule"], c["eps"]): c for c in results}
    c1 = run_c1_control(by_key)
    sha_after = compute_pyphi_disk_sha256()
    c3_ok = (sha_before == sha_after) and (sha_before[1] == EXPECTED_PYPHI_SHA256)
    elapsed = time.perf_counter() - t_start

    print(f"C1 analytical TPM/CM and eps=0.50 null control: {'PASS' if c1['passed'] else 'FAIL'}")
    print(f"C3 PyPhi disk SHA-256 unchanged ({sha_after[0]} files): {'PASS' if c3_ok else 'FAIL'}")
    for key in QUICK_PARAMS:
        print(_cell_line(by_key[key]))
    print(f"QUICK RUN COMPLETE ({len(QUICK_PARAMS)} cells in {elapsed:.2f}s)")


def run_full(jobs: int) -> None:
    t_start = time.perf_counter()
    sha_before = compute_pyphi_disk_sha256()

    param_set: list[tuple[int, float, str, float]] = []
    seen = set()
    for k in K_GRID:
        for inh in INH_GRID:
            for rule in RULES:
                key = (k, inh, rule, MAIN_EPS)
                if key not in seen:
                    seen.add(key)
                    param_set.append(key)
    for k, inh in NOISE_CORNERS:
        for rule in RULES:
            for eps in NOISE_EPS:
                key = (k, inh, rule, eps)
                if key not in seen:
                    seen.add(key)
                    param_set.append(key)

    print(f"Running {len(param_set)} unique 4-node networks with --jobs {jobs} ...")
    with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
        all_cells = list(ex.map(evaluate_cell, param_set))
    cells_by_key = {(c["k"], c["inh"], c["rule"], c["eps"]): c for c in all_cells}

    c1 = run_c1_control(cells_by_key)
    c2 = run_c2_control()
    sha_after = compute_pyphi_disk_sha256()
    audit = run_pyphi_audit(all_cells, c2, sha_before, sha_after)
    hypotheses = score_hypotheses(cells_by_key, audit, c2)
    elapsed = time.perf_counter() - t_start

    out_dir = pathlib.Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    summary = {
        "study": "inhibitory_vs_excitatory_coupling_n4",
        "pyphi_version": importlib.metadata.version("pyphi"),
        "runtime_s": round(elapsed, 2),
        "unique_networks": len(all_cells),
        "total_sia_calls": sum(c["sia_calls"] for c in all_cells) + c2["total_checks"] + 176 * 2,
        "sweep_sia_calls": sum(c["sia_calls"] for c in all_cells),
        "controls": {
            "C1": c1,
            "C2": c2,
            "C3": {"passed": audit["disk_unchanged"], "pyphi_files": sha_after[0], "sha256": sha_after[1]},
        },
        "hypotheses": hypotheses,
        "cells": all_cells,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"DONE: {len(all_cells)} unique networks, {summary['sweep_sia_calls']} sweep sia() calls in {elapsed:.2f}s")
    print(f"C1={c1['passed']} C2_clamped_invariant={c2['clamped_invariant']} (raw_asym={c2['raw_asym_count']}, clamped_asym={c2['clamped_asym_count']}) C3={audit['disk_unchanged']}")
    for hk, hv in hypotheses.items():
        print(f"  {hk}: {hv['verdict']}")
    print(f"PyPhi audit: {audit['reproduced_count']}/{audit['total_probes']} reproduced")


def main() -> None:
    parser = argparse.ArgumentParser(description="Inhibitory vs. Excitatory Coupling (n=4)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI subset (<30s)")
    parser.add_argument("--jobs", type=int, default=2, help="Worker processes (max 2)")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))
    if args.quick:
        run_quick(jobs)
    else:
        run_full(jobs)


if __name__ == "__main__":
    main()
