"""Stochastic Directional-Cut Screen & Partition Pre-Ordering (n = 4, 5, 6).

Follow-up to PR #1575 (dircut_exact_screen_n6). Extends exact directional-cut
total variation (min_dircut_tv) analysis and ascending-TV partition pre-ordering
to continuous/stochastic n = 4, 5, 6 TPMs across three families:
  1. noisy_bool:    unconstrained k=2 Boolean forms + uniform bit-flip noise eps
  2. logistic:      continuous-weight soft-threshold coordination forms
  3. weak_coupling: reducible two-module base TPMs + cross-module coupling eps

Noise / coupling grid: eps in {1e-3, 1e-2, 0.05, 0.10, 0.20}.

Run:
    python org_frontier/studies/dircut_screen_stochastic_n5_n6/study.py               # fast analysis from CSVs
    python org_frontier/studies/dircut_screen_stochastic_n5_n6/study.py --quick       # CI quick check (<30s)
    python org_frontier/studies/dircut_screen_stochastic_n5_n6/study.py --rebuild --jobs 2
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import new_big_phi, partition as pyphi_partition
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score

from foundations.proxy_audit.exact_phi import reachable_states
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules
from org_frontier.multiparty.run import _fn, _rand_table
from org_frontier.studies.holistic_residual_n4.analyze_residual_n4 import _strongly_connected

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

HERE = os.path.dirname(__file__)
RESULTS = os.path.join(HERE, "results")

TV_EPS = 1e-12
MEANINGFUL_PHI = 0.05
EPS_LEVELS = (0.001, 0.01, 0.05, 0.10, 0.20)
FAMILIES = ("noisy_bool", "logistic", "weak_coupling")


# ---------------------------------------------------------------------------
# Exact product-Bernoulli directional-cut TV
# ---------------------------------------------------------------------------

def _product_bernoulli_tv(p: np.ndarray, q: np.ndarray) -> float:
    """Exact TV(Prod Bernoulli(p), Prod Bernoulli(q)) = 0.5 * sum |P(b) - Q(b)|."""
    m = len(p)
    dist_p = np.array([1.0], dtype=np.float64)
    dist_q = np.array([1.0], dtype=np.float64)
    for r in range(m):
        pr = float(p[r])
        qr = float(q[r])
        dist_p = np.concatenate([dist_p * (1.0 - pr), dist_p * pr])
        dist_q = np.concatenate([dist_q * (1.0 - qr), dist_q * qr])
    return float(0.5 * np.abs(dist_p - dist_q).sum())


def compute_dircut_tv_matrix(
    tpm: np.ndarray, n_nodes: int, states: np.ndarray | None = None
) -> tuple[np.ndarray, list[int]]:
    """Return (tv_exact_matrix, masks_a) of shape (2^n - 2, len(states)).

    Each row corresponds to unidirectional bipartition A -/-> B (mask_a in 1..2^n-2).
    """
    n_states = 1 << n_nodes
    full_mask = n_states - 1
    if states is None:
        states = np.arange(n_states, dtype=np.int32)
    else:
        states = np.asarray(states, dtype=np.int32)
    n_cuts = n_states - 2
    n_s = len(states)
    tv_exact = np.zeros((n_cuts, n_s), dtype=np.float64)
    masks_a = list(range(1, full_mask))
    if n_s == 0:
        return tv_exact, masks_a

    all_states = np.arange(n_states, dtype=np.int32)
    for row_idx, mask_a in enumerate(masks_a):
        mask_b = full_mask ^ mask_a
        b_idx = [j for j in range(n_nodes) if (mask_b >> j) & 1]
        b_keys_all = all_states & mask_b
        b_keys_sel = states & mask_b
        uniq_b = np.unique(b_keys_sel)
        b_to_mean = {}
        for bk in uniq_b:
            sel = (b_keys_all == bk)
            b_to_mean[int(bk)] = tpm[sel][:, b_idx].mean(axis=0)
        for idx_s, s in enumerate(states):
            q_on = b_to_mean[int(b_keys_sel[idx_s])]
            p_on = tpm[int(s), b_idx]
            tv_exact[row_idx, idx_s] = _product_bernoulli_tv(p_on, q_on)
    return tv_exact, masks_a


def compute_state_min_dircut_tv(tpm: np.ndarray, n_nodes: int) -> tuple[np.ndarray, np.ndarray]:
    """Return (state_min_tv[2^n], tv_matrix[2^n-2, 2^n])."""
    tv_mat, _ = compute_dircut_tv_matrix(tpm, n_nodes)
    return tv_mat.min(axis=0), tv_mat


# ---------------------------------------------------------------------------
# Form generators (3 stochastic families)
# ---------------------------------------------------------------------------

def sample_bool_form(rng: np.random.Generator, n_nodes: int, ks: tuple[int, ...] = (2,)):
    rules = [None] * n_nodes
    tables = {}
    for i in range(n_nodes):
        k = int(rng.choice(ks))
        others = [j for j in range(n_nodes) if j != i]
        parents = tuple(sorted(int(x) for x in rng.choice(others, size=k, replace=False)))
        tbl = _rand_table(rng, k)
        rules[i] = _fn(tbl, parents)
        tables[i] = (parents, tbl)
    return rules, tables


def _make_noisy_bool(
    rng: np.random.Generator, n_nodes: int, eps: float, target_reducible: bool
) -> tuple[np.ndarray, np.ndarray, dict]:
    """Generate a noisy Boolean form (stratified reducible vs positive det base)."""
    chosen_tpm_det = None
    chosen_cm = None
    chosen_tv_det = 0.0
    chosen_sc = 0
    for _ in range(300):
        rules, _ = sample_bool_form(rng, n_nodes, (2,))
        tpm_det = tpm_from_rules(rules, n=n_nodes)
        cm = cm_from_rules(rules, n=n_nodes)
        sc = int(_strongly_connected(cm))
        min_tv_det, _ = compute_state_min_dircut_tv(tpm_det, n_nodes)
        max_tv_det = float(min_tv_det.max())
        if target_reducible:
            if max_tv_det <= TV_EPS:
                chosen_tpm_det, chosen_cm, chosen_tv_det, chosen_sc = tpm_det, cm, max_tv_det, sc
                break
        else:
            if sc == 1 and max_tv_det > 0.05:
                chosen_tpm_det, chosen_cm, chosen_tv_det, chosen_sc = tpm_det, cm, max_tv_det, sc
                break
    if chosen_tpm_det is None:
        # Fallback to last sampled form
        chosen_tpm_det, chosen_cm, chosen_tv_det, chosen_sc = tpm_det, cm, max_tv_det, sc
    tpm = (1.0 - eps) * chosen_tpm_det + eps * (1.0 - chosen_tpm_det)
    meta = {
        "base_subtype": "det_reducible" if target_reducible else "det_positive",
        "base_sc": int(chosen_sc),
        "base_max_tv": round(float(chosen_tv_det), 6),
    }
    return tpm, chosen_cm.astype(int), meta


def _make_logistic(
    rng: np.random.Generator, n_nodes: int, eps: float, target_weak: bool
) -> tuple[np.ndarray, np.ndarray, dict]:
    """Generate a continuous-weight logistic / soft-threshold coordination form."""
    beta = math.log((1.0 - eps) / eps)
    W = np.zeros((n_nodes, n_nodes), dtype=np.float64)
    b = rng.uniform(-0.5, 0.5, size=n_nodes)

    if target_weak:
        # Two strongly connected modules with weak cross-module links
        split = n_nodes // 2
        mod_a = list(range(split))
        mod_b = list(range(split, n_nodes))
        for mod in (mod_a, mod_b):
            m = len(mod)
            for idx_m, j in enumerate(mod):
                src = mod[(idx_m - 1) % m]
                W[src, j] = float(rng.choice([-1.2, -0.8, 0.8, 1.2]))
                if m >= 3:
                    src2 = mod[(idx_m + 1) % m]
                    W[src2, j] = float(rng.choice([-0.8, 0.8]))
        # Weak bidirectional cross-edges (ensures CM is strongly connected)
        w_cross_scale = float(rng.choice([0.08, 0.15, 0.25]))
        a_out = int(rng.choice(mod_a))
        b_in = int(rng.choice(mod_b))
        b_out = int(rng.choice(mod_b))
        a_in = int(rng.choice(mod_a))
        W[a_out, b_in] = float(rng.choice([-1.0, 1.0])) * w_cross_scale
        W[b_out, a_in] = float(rng.choice([-1.0, 1.0])) * w_cross_scale
        subtype = f"weak_cross_{w_cross_scale}"
    else:
        # Strongly connected sparse k=2..3 signed network
        for _ in range(100):
            W.fill(0.0)
            for j in range(n_nodes):
                k = int(rng.choice([2, 3]))
                others = [i for i in range(n_nodes) if i != j]
                parents = rng.choice(others, size=k, replace=False)
                for p in parents:
                    W[int(p), j] = float(rng.choice([-1.5, -1.0, -0.5, 0.5, 1.0, 1.5]))
            if _strongly_connected((np.abs(W) > 0).astype(int)):
                break
        subtype = "sc_sparse"

    cm = (np.abs(W) > 0).astype(int)
    n_states = 1 << n_nodes
    tpm = np.zeros((n_states, n_nodes), dtype=np.float64)
    for s in range(n_states):
        spin = np.array([1.0 if ((s >> i) & 1) else -1.0 for i in range(n_nodes)], dtype=np.float64)
        logits = beta * (spin @ W + b)
        logits = np.clip(logits, -40.0, 40.0)
        tpm[s] = 1.0 / (1.0 + np.exp(-logits))

    meta = {
        "base_subtype": subtype,
        "base_sc": int(_strongly_connected(cm)),
        "base_max_tv": round(float(beta), 4),
    }
    return tpm, cm, meta


def _make_weak_coupling(
    rng: np.random.Generator, n_nodes: int, eps: float
) -> tuple[np.ndarray, np.ndarray, dict]:
    """Perturb a strictly factorized 2-module reducible TPM with cross-coupling eps."""
    split = n_nodes // 2
    mod_a = list(range(split))
    mod_b = list(range(split, n_nodes))

    # Build factorized reducible base TPM_red
    rules_red = [None] * n_nodes
    for mod in (mod_a, mod_b):
        m = len(mod)
        for j in mod:
            others = [i for i in mod if i != j]
            k = min(2, len(others))
            parents = tuple(sorted(int(x) for x in rng.choice(others, size=k, replace=False)))
            tbl = _rand_table(rng, k)
            rules_red[j] = _fn(tbl, parents)
    tpm_red = tpm_from_rules(rules_red, n=n_nodes)
    cm_red = cm_from_rules(rules_red, n=n_nodes)

    # Build strongly connected coupled Boolean TPM_coupled
    for _ in range(200):
        rules_c, _ = sample_bool_form(rng, n_nodes, (2,))
        tpm_c = tpm_from_rules(rules_c, n=n_nodes)
        cm_c = cm_from_rules(rules_c, n=n_nodes)
        if _strongly_connected(cm_c):
            tv_c, _ = compute_state_min_dircut_tv(tpm_c, n_nodes)
            if float(tv_c.max()) > 0.1:
                break

    tpm = (1.0 - eps) * tpm_red + eps * tpm_c
    cm = np.clip(cm_red + cm_c, 0, 1).astype(int)
    meta = {
        "base_subtype": f"factorized_{len(mod_a)}+{len(mod_b)}",
        "base_sc": int(_strongly_connected(cm)),
        "base_max_tv": 0.0,
    }
    return tpm, cm, meta


def generate_panel_specs(n_nodes: int, forms_per_cell: int, seed: int) -> list[dict]:
    """Deterministically generate (3 families x 5 eps x forms_per_cell) TPM specs."""
    rng = np.random.default_rng(seed)
    specs = []
    form_id = 0
    for family in FAMILIES:
        for eps in EPS_LEVELS:
            for rep in range(forms_per_cell):
                if family == "noisy_bool":
                    tpm, cm, meta = _make_noisy_bool(rng, n_nodes, eps, target_reducible=(rep % 2 == 0))
                elif family == "logistic":
                    tpm, cm, meta = _make_logistic(rng, n_nodes, eps, target_weak=(rep % 2 == 0))
                elif family == "weak_coupling":
                    tpm, cm, meta = _make_weak_coupling(rng, n_nodes, eps)
                else:
                    raise ValueError(family)
                specs.append({
                    "form_id": form_id,
                    "n_nodes": n_nodes,
                    "family": family,
                    "eps": float(eps),
                    "rep": rep,
                    "tpm": tpm,
                    "cm": cm,
                    "meta": meta,
                })
                form_id += 1
    return specs


# ---------------------------------------------------------------------------
# Partition pre-ordering helper (cached per n_nodes)
# ---------------------------------------------------------------------------

_PART_CACHE: dict[int, tuple[list, list[tuple[int, int]]]] = {}


def _get_partition_metadata(n_nodes: int):
    """Cache SET_UNI/BI partitions and their constituent unidirectional cut masks.

    Returns (parts, part_uni_masks) where for each partition p:
      - If p is a unidirectional bipartition A -/-> B, its entry is (0, mask_a)
        so it is scored directly by tv_exact[mask_a - 1, s] and placed in tier 0.
      - Otherwise (bidirectional bipartition or k>=3 partition), its entry is
        (1, best_mask_a) where best_mask_a is a constituent block cut mask, placed
        in tier 1 sorted by ascending TV of that block cut.
    """
    if n_nodes in _PART_CACHE:
        return _PART_CACHE[n_nodes]
    nodes = tuple(range(n_nodes))
    parts = list(pyphi_partition.system_partitions(nodes))
    full_mask = (1 << n_nodes) - 1
    meta_list = []
    for p in parts:
        cm_cut = p.cut_matrix(n_nodes)
        # Check if exact unidirectional bipartition: all nonzero entries have row in A, col in B
        rows, cols = np.nonzero(cm_cut)
        if len(rows) == 0:
            meta_list.append((1, 1))
            continue
        row_mask = 0
        for r in rows:
            row_mask |= (1 << int(r))
        col_mask = 0
        for c in cols:
            col_mask |= (1 << int(c))
        if (row_mask & col_mask) == 0 and (row_mask | col_mask) == full_mask:
            # Verify it cuts ALL edges from row_mask to col_mask
            n_a = bin(row_mask).count("1")
            n_b = n_nodes - n_a
            if len(rows) == n_a * n_b:
                meta_list.append((0, row_mask))
                continue
        # Non-unidirectional-bipartition: map to first block's mask for tier-1 tiebreak
        first_block = p.parts[0]
        bm = 0
        for idx in first_block:
            bm |= (1 << int(idx))
        if bm == 0 or bm == full_mask:
            bm = 1
        meta_list.append((1, bm))
    _PART_CACHE[n_nodes] = (parts, meta_list)
    return parts, meta_list


def order_partitions_by_tv(n_nodes: int, tv_col: np.ndarray) -> list:
    """Return SET_UNI/BI partitions ordered by ascending directional-cut TV for one state."""
    parts, meta_list = _get_partition_metadata(n_nodes)
    # Sort indices: tier 0 (unidirectional bipartitions) by ascending tv_col[mask-1],
    # then tier 1 by ascending tv_col[bm-1]
    order = sorted(
        range(len(parts)),
        key=lambda k: (meta_list[k][0], float(tv_col[meta_list[k][1] - 1])),
    )
    return [parts[k] for k in order]


def _compute_single_state_tv_col(tpm: np.ndarray, n_nodes: int, state_int: int) -> np.ndarray:
    """Fast single-state directional-cut TV vector of length 2^n - 2."""
    tv_mat, _ = compute_dircut_tv_matrix(tpm, n_nodes, np.array([state_int], dtype=np.int32))
    return tv_mat[:, 0]


# ---------------------------------------------------------------------------
# Workers for Panels S4, S5, S6 and Benchmark B45
# ---------------------------------------------------------------------------

def _select_stratified_states_n6(state_min_tv: np.ndarray) -> list[int]:
    """Select 16 stratified states for n=6: top-8, middle-4, bottom-4 by state_min_tv."""
    order = np.argsort(state_min_tv, kind="mergesort")  # ascending
    bottom4 = [int(x) for x in order[:4]]
    top8 = [int(x) for x in order[-8:][::-1]]
    mid_start = len(order) // 2 - 2
    mid4 = [int(x) for x in order[mid_start : mid_start + 4]]
    # Ensure 16 unique states preserving deterministic order
    seen = set()
    out = []
    for s in top8 + mid4 + bottom4:
        if s not in seen:
            seen.add(s)
            out.append(s)
    return out


def _eval_form_worker(spec: dict) -> tuple[dict, list[dict], list[str]]:
    """Evaluate one stochastic form across all 2^n states (n=4,5) or 16 stratified states (n=6)."""
    n_nodes = spec["n_nodes"]
    tpm = spec["tpm"]
    cm = spec["cm"]
    t0 = time.perf_counter()
    state_min_tv, _ = compute_state_min_dircut_tv(tpm, n_nodes)
    dt_tv = time.perf_counter() - t0

    if n_nodes == 6:
        eval_states = _select_stratified_states_n6(state_min_tv)
    else:
        eval_states = list(range(1 << n_nodes))

    net = pyphi.Network(tpm, cm=cm)
    state_rows = []
    warn_msgs = []
    t_phi_start = time.perf_counter()
    n_neg = 0
    n_pos = 0
    n_tied_sys = 0

    for s in eval_states:
        state_tup = tuple((s >> b) & 1 for b in range(n_nodes))
        try:
            sub = pyphi.Subsystem(net, state_tup)
        except pyphi.exceptions.StateUnreachableError:
            continue
        with warnings.catch_warnings(record=True) as wrec:
            warnings.simplefilter("always")
            sys_state = new_big_phi.system_intrinsic_information(sub)
            # Check for cause/effect ties
            c_ties = len(getattr(sys_state.cause, "ties", ())) if sys_state.cause is not None else 0
            e_ties = len(getattr(sys_state.effect, "ties", ())) if sys_state.effect is not None else 0
            if c_ties > 1 or e_ties > 1:
                n_tied_sys += 1
            sia = new_big_phi.sia(sub)
        for wm in wrec:
            warn_msgs.append(f"n={n_nodes} f={spec['form_id']} s={s}: {wm.category.__name__}: {wm.message}")

        phi = float(sia.phi)
        tv = float(state_min_tv[s])
        if phi > PHI_EPS:
            n_pos += 1
        elif phi < -PHI_EPS:
            n_neg += 1
        state_rows.append({
            "form_id": spec["form_id"],
            "n_nodes": n_nodes,
            "family": spec["family"],
            "eps": spec["eps"],
            "base_subtype": spec["meta"]["base_subtype"],
            "strongly_connected": spec["meta"]["base_sc"],
            "state_int": s,
            "state_min_dircut_tv": round(tv, 8),
            "state_phi": round(phi, 8),
            "phi_pos": int(phi > PHI_EPS),
            "phi_meaningful": int(phi > MEANINGFUL_PHI),
            "phi_neg": int(phi < -PHI_EPS),
            "sys_state_tied": int(c_ties > 1 or e_ties > 1),
        })

    dt_phi = time.perf_counter() - t_phi_start
    phis = [r["state_phi"] for r in state_rows]
    tvs = [r["state_min_dircut_tv"] for r in state_rows]
    form_row = {
        "form_id": spec["form_id"],
        "n_nodes": n_nodes,
        "family": spec["family"],
        "eps": spec["eps"],
        "rep": spec["rep"],
        "base_subtype": spec["meta"]["base_subtype"],
        "strongly_connected": spec["meta"]["base_sc"],
        "n_states_eval": len(eval_states),
        "max_state_min_dircut_tv_all": round(float(state_min_tv.max()), 8),
        "max_state_min_dircut_tv_eval": round(float(max(tvs)), 8),
        "min_state_min_dircut_tv_eval": round(float(min(tvs)), 8),
        "max_phi": round(float(max(phis)), 8),
        "min_phi": round(float(min(phis)), 8),
        "n_pos_states": n_pos,
        "n_neg_states": n_neg,
        "n_tied_sys_states": n_tied_sys,
        "tv_sec": round(dt_tv, 5),
        "phi_sec": round(dt_phi, 4),
    }
    return form_row, state_rows, warn_msgs


def _bench_form_worker(spec: dict) -> tuple[list[dict], list[dict]]:
    """Paired default-order vs ascending-TV-order sia benchmark on all 2^n states."""
    n_nodes = spec["n_nodes"]
    tpm = spec["tpm"]
    cm = spec["cm"]
    # Warm partition cache before timing
    _get_partition_metadata(n_nodes)
    net = pyphi.Network(tpm, cm=cm)
    rows = []
    neg_diffs = []

    for s in range(1 << n_nodes):
        state_tup = tuple((s >> b) & 1 for b in range(n_nodes))
        try:
            sub_def = pyphi.Subsystem(net, state_tup)
        except pyphi.exceptions.StateUnreachableError:
            continue
        t0 = time.perf_counter()
        sia_def = new_big_phi.sia(sub_def)
        dt_def = time.perf_counter() - t0
        phi_def = float(sia_def.phi)

        sub_ord = pyphi.Subsystem(net, state_tup)
        t1 = time.perf_counter()
        tv_col = _compute_single_state_tv_col(tpm, n_nodes, s)
        ordered_parts = order_partitions_by_tv(n_nodes, tv_col)
        t_prep = time.perf_counter() - t1
        sia_ord = new_big_phi.sia(sub_ord, partitions=ordered_parts)
        dt_ord_total = time.perf_counter() - t1
        phi_ord = float(sia_ord.phi)

        diff = abs(phi_ord - phi_def)
        min_tv = float(tv_col.min())
        speedup = dt_def / dt_ord_total if dt_ord_total > 0 else 1.0

        row = {
            "form_id": spec["form_id"],
            "n_nodes": n_nodes,
            "family": spec["family"],
            "eps": spec["eps"],
            "state_int": s,
            "state_min_dircut_tv": round(min_tv, 8),
            "phi_default": round(phi_def, 8),
            "phi_ordered": round(phi_ord, 8),
            "abs_phi_diff": round(diff, 10),
            "dt_default_ms": round(dt_def * 1000.0, 4),
            "dt_prep_ms": round(t_prep * 1000.0, 4),
            "dt_ordered_total_ms": round(dt_ord_total * 1000.0, 4),
            "speedup": round(speedup, 4),
            "is_pos_default": int(phi_def > PHI_EPS),
            "is_neg_either": int(phi_def < -PHI_EPS or phi_ord < -PHI_EPS),
            "neg_mismatch": int((phi_def < -PHI_EPS or phi_ord < -PHI_EPS) and diff > PHI_EPS),
        }
        rows.append(row)

        if (phi_def < -PHI_EPS or phi_ord < -PHI_EPS) and diff > 1e-4 and len(neg_diffs) < 2:
            neg_diffs.append({
                "form_id": spec["form_id"],
                "n_nodes": n_nodes,
                "family": spec["family"],
                "eps": spec["eps"],
                "state": list(state_tup),
                "state_min_dircut_tv": round(min_tv, 8),
                "phi_default": round(phi_def, 8),
                "phi_ordered": round(phi_ord, 8),
                "abs_phi_diff": round(diff, 8),
                "part_default": str(sia_def.partition).splitlines()[0].strip() if sia_def.partition is not None else None,
                "part_ordered": str(sia_ord.partition).splitlines()[0].strip() if sia_ord.partition is not None else None,
                "tpm_first8": np.round(tpm[:8], 6).tolist(),
                "cm": cm.tolist(),
            })
    return rows, neg_diffs


# ---------------------------------------------------------------------------
# Controls C1, C2
# ---------------------------------------------------------------------------

def run_controls_c1_c2() -> dict:
    # C1: Canonical 3-node conjunctive triad at eps=0 and eps=0.05
    n3 = 3
    tpm_c1_det = np.zeros((8, 3), dtype=np.float64)
    for s in range(8):
        a, b, c = (s >> 0) & 1, (s >> 1) & 1, (s >> 2) & 1
        tpm_c1_det[s] = [float(b & c), float(a & c), float(a & b)]
    cm_c1 = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], dtype=int)
    tv_c1_det, _ = compute_state_min_dircut_tv(tpm_c1_det, 3)
    net_c1_det = pyphi.Network(tpm_c1_det, cm=cm_c1)
    reach_c1 = reachable_states(tpm_c1_det, 3)
    max_phi_c1_det = max(
        float(new_big_phi.sia(pyphi.Subsystem(net_c1_det, tuple((s >> b) & 1 for b in range(3)))).phi)
        for s in reach_c1
    )

    tpm_c1_noisy = 0.95 * tpm_c1_det + 0.05 * (1.0 - tpm_c1_det)
    tv_c1_noisy, _ = compute_state_min_dircut_tv(tpm_c1_noisy, 3)
    net_c1_noisy = pyphi.Network(tpm_c1_noisy, cm=cm_c1)
    max_phi_c1_noisy = max(
        float(new_big_phi.sia(pyphi.Subsystem(net_c1_noisy, tuple((s >> b) & 1 for b in range(3)))).phi)
        for s in range(8)
    )
    det_max_tv_reach = float(max(tv_c1_det[s] for s in reach_c1))
    c1_pass = (
        max_phi_c1_det >= 2.0 - 1e-6
        and det_max_tv_reach >= 0.5 - 1e-6
        and max_phi_c1_noisy > 1.0
        and float(tv_c1_noisy.max()) > 0.4
    )

    # C2: Strictly factorized 4-node dyad-pair at eps=0.10
    tpm_c2_det = np.zeros((16, 4), dtype=np.float64)
    for s in range(16):
        b0, b1, b2, b3 = (s >> 0) & 1, (s >> 1) & 1, (s >> 2) & 1, (s >> 3) & 1
        tpm_c2_det[s] = [float(b1), float(b0), float(b3), float(b2)]
    tpm_c2 = 0.90 * tpm_c2_det + 0.10 * (1.0 - tpm_c2_det)
    cm_c2 = np.array(
        [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], dtype=int
    )
    tv_c2, _ = compute_state_min_dircut_tv(tpm_c2, 4)
    net_c2 = pyphi.Network(tpm_c2, cm=cm_c2)
    max_phi_c2 = max(
        float(new_big_phi.sia(pyphi.Subsystem(net_c2, tuple((s >> b) & 1 for b in range(4)))).phi)
        for s in range(16)
    )
    c2_pass = float(tv_c2.max()) <= TV_EPS and max_phi_c2 <= PHI_EPS

    return {
        "C1_positive_triad": {
            "det_max_phi": round(max_phi_c1_det, 6),
            "det_max_tv": round(float(tv_c1_det.max()), 6),
            "noisy_eps005_max_phi": round(max_phi_c1_noisy, 6),
            "noisy_eps005_max_tv": round(float(tv_c1_noisy.max()), 6),
            "pass": bool(c1_pass),
        },
        "C2_negative_factorized_noisy": {
            "eps": 0.10,
            "max_tv": round(float(tv_c2.max()), 12),
            "max_phi": round(max_phi_c2, 8),
            "pass": bool(c2_pass),
        },
    }


# ---------------------------------------------------------------------------
# Partition-count audit probe (exact evaluations before short-circuit)
# ---------------------------------------------------------------------------

def run_partition_count_probe(b4_specs: list[dict], b5_specs: list[dict]) -> dict:
    """Measure exact partition evaluation counts before short-circuit on 20 n=4 and 20 n=5 states."""
    probe_results = {}
    for label, specs in (("n4", b4_specs[:5]), ("n5", b5_specs[:5])):
        n_nodes = specs[0]["n_nodes"]
        parts_def, _ = _get_partition_metadata(n_nodes)
        def_counts_zero = []
        ord_counts_zero = []
        def_counts_pos = []
        ord_counts_pos = []
        for sp in specs:
            net = pyphi.Network(sp["tpm"], cm=sp["cm"])
            # Evaluate 4 states per form (0, 5, 10, 15)
            for s in (0, 5, 10, 15):
                state_tup = tuple((s >> b) & 1 for b in range(n_nodes))
                try:
                    sub = pyphi.Subsystem(net, state_tup)
                except pyphi.exceptions.StateUnreachableError:
                    continue
                sys_state = new_big_phi.system_intrinsic_information(sub)
                if not pyphi.connectivity.is_strong(sub.cm, sub.node_indices):
                    continue
                # Default order count
                c_def = 0
                phi_def = float("inf")
                for p in parts_def:
                    c_def += 1
                    cand = new_big_phi.evaluate_partition(p, sub, sys_state)
                    if not cand:
                        phi_def = float(cand.phi)
                        break
                    if float(cand.phi) < phi_def:
                        phi_def = float(cand.phi)
                # Ordered count
                tv_col = _compute_single_state_tv_col(sp["tpm"], n_nodes, s)
                parts_ord = order_partitions_by_tv(n_nodes, tv_col)
                c_ord = 0
                for p in parts_ord:
                    c_ord += 1
                    cand = new_big_phi.evaluate_partition(p, sub, sys_state)
                    if not cand:
                        break
                if phi_def <= PHI_EPS:
                    def_counts_zero.append(c_def)
                    ord_counts_zero.append(c_ord)
                else:
                    def_counts_pos.append(c_def)
                    ord_counts_pos.append(c_ord)
        probe_results[label] = {
            "total_partitions": len(parts_def),
            "n_zero_states_probed": len(def_counts_zero),
            "n_pos_states_probed": len(def_counts_pos),
            "zero_states_median_evals_default": float(np.median(def_counts_zero)) if def_counts_zero else None,
            "zero_states_median_evals_ordered": float(np.median(ord_counts_zero)) if ord_counts_zero else None,
            "zero_states_mean_evals_default": round(float(np.mean(def_counts_zero)), 2) if def_counts_zero else None,
            "zero_states_mean_evals_ordered": round(float(np.mean(ord_counts_zero)), 2) if ord_counts_zero else None,
            "pos_states_evals_default": def_counts_pos[0] if def_counts_pos else None,
            "pos_states_evals_ordered": ord_counts_pos[0] if ord_counts_pos else None,
        }
    return probe_results


# ---------------------------------------------------------------------------
# CSV I/O
# ---------------------------------------------------------------------------

def _write_csv(path: str, rows: list[dict]):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not rows:
        return
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def _read_csv(path: str) -> list[dict]:
    with open(path) as fh:
        return list(csv.DictReader(fh))


# ---------------------------------------------------------------------------
# Statistical Analysis & Pre-Registered Hypothesis Evaluation
# ---------------------------------------------------------------------------

def analyze_results(
    s4_states: list[dict],
    s5_states: list[dict],
    s6_states: list[dict],
    s4_forms: list[dict],
    s5_forms: list[dict],
    s6_forms: list[dict],
    b45_rows: list[dict],
    controls_c12: dict,
) -> dict:
    all_states = s4_states + s5_states + s6_states
    all_forms = s4_forms + s5_forms + s6_forms

    # --- Control C3 ---
    pos_bench = [r for r in b45_rows if int(r["is_pos_default"]) == 1]
    pos_mismatches = [r for r in pos_bench if float(r["abs_phi_diff"]) > PHI_EPS]
    max_pos_diff = max((float(r["abs_phi_diff"]) for r in pos_bench), default=0.0)
    controls = dict(controls_c12)
    controls["C3_positive_order_invariance"] = {
        "n_pos_bench_states": len(pos_bench),
        "n_mismatches": len(pos_mismatches),
        "max_abs_diff": round(max_pos_diff, 12),
        "pass": len(pos_mismatches) == 0,
    }

    # --- H1: Zero-TV exact necessity ---
    zero_tv = [r for r in all_states if float(r["state_min_dircut_tv"]) <= TV_EPS]
    zero_tv_fn = [r for r in zero_tv if float(r["state_phi"]) > PHI_EPS]
    h1_by_n = {}
    for n, rows in ((4, s4_states), (5, s5_states), (6, s6_states)):
        zt = [r for r in rows if float(r["state_min_dircut_tv"]) <= TV_EPS]
        fn = [r for r in zt if float(r["state_phi"]) > PHI_EPS]
        h1_by_n[f"n={n}"] = {"n_zero_tv": len(zt), "n_fn": len(fn)}
    h1 = {
        "total_states": len(all_states),
        "n_zero_tv": len(zero_tv),
        "n_fn": len(zero_tv_fn),
        "fn_rate": round(len(zero_tv_fn) / max(1, len(zero_tv)), 6),
        "by_n": h1_by_n,
        "verdict": "SUPPORTED" if len(zero_tv_fn) == 0 else "REFUTED",
    }

    # --- H2: Linear-in-n upper bound & Spearman correlation ---
    ratios_all = []
    ratios_by_n = {}
    ratios_by_fam = {}
    spearman_by_n = {}
    max_ratio_row = None
    for n, rows in ((4, s4_states), (5, s5_states), (6, s6_states)):
        tvs = np.array([float(r["state_min_dircut_tv"]) for r in rows])
        phis = np.array([float(r["state_phi"]) for r in rows])
        rho, pval = spearmanr(tvs, phis)
        spearman_by_n[f"n={n}"] = {"rho": round(float(rho), 6), "p": float(pval)}
        r_n = []
        for r in rows:
            tv = float(r["state_min_dircut_tv"])
            phi = float(r["state_phi"])
            if phi > PHI_EPS and tv > TV_EPS:
                c_val = phi / (n * tv)
                r_n.append(c_val)
                ratios_all.append(c_val)
                if max_ratio_row is None or c_val > max_ratio_row["C"]:
                    max_ratio_row = {
                        "C": round(c_val, 6),
                        "phi_over_tv": round(phi / tv, 6),
                        "n_nodes": n,
                        "family": r["family"],
                        "eps": float(r["eps"]),
                        "form_id": int(r["form_id"]),
                        "state_int": int(r["state_int"]),
                        "tv": round(tv, 8),
                        "phi": round(phi, 8),
                    }
        ratios_by_n[f"n={n}"] = {
            "n_pos_states": len(r_n),
            "max_C": round(float(max(r_n)), 6) if r_n else 0.0,
            "p99_C": round(float(np.percentile(r_n, 99)), 6) if r_n else 0.0,
            "p95_C": round(float(np.percentile(r_n, 95)), 6) if r_n else 0.0,
            "median_C": round(float(np.median(r_n)), 6) if r_n else 0.0,
        }
    for fam in FAMILIES:
        rf = [
            float(r["state_phi"]) / (int(r["n_nodes"]) * float(r["state_min_dircut_tv"]))
            for r in all_states
            if r["family"] == fam and float(r["state_phi"]) > PHI_EPS and float(r["state_min_dircut_tv"]) > TV_EPS
        ]
        ratios_by_fam[fam] = {
            "n_pos_states": len(rf),
            "max_C": round(float(max(rf)), 6) if rf else 0.0,
            "p99_C": round(float(np.percentile(rf, 99)), 6) if rf else 0.0,
            "median_C": round(float(np.median(rf)), 6) if rf else 0.0,
        }

    c_emp_max = float(max(ratios_all)) if ratios_all else 0.0
    all_rho_pass = all(v["rho"] >= 0.70 for v in spearman_by_n.values())
    h2 = {
        "C_emp_max": round(c_emp_max, 6),
        "C_emp_p99": round(float(np.percentile(ratios_all, 99)), 6) if ratios_all else 0.0,
        "max_ratio_example": max_ratio_row,
        "by_n": ratios_by_n,
        "by_family": ratios_by_fam,
        "spearman_by_n": spearman_by_n,
        "verdict": "SUPPORTED" if (c_emp_max <= 1.5 and all_rho_pass) else "REFUTED",
    }

    # --- H3: ROC-AUC & leave-one-family-out calibrated safe threshold tau_safe ---
    auc_by_n = {}
    for n, rows in ((4, s4_states), (5, s5_states), (6, s6_states)):
        nz = [r for r in rows if float(r["state_min_dircut_tv"]) > TV_EPS]
        tvs = [float(r["state_min_dircut_tv"]) for r in nz]
        y_m = [int(float(r["state_phi"]) > MEANINGFUL_PHI) for r in nz]
        y_p = [int(float(r["state_phi"]) > PHI_EPS) for r in nz]
        auc_m = float(roc_auc_score(y_m, tvs)) if len(set(y_m)) == 2 else None
        auc_p = float(roc_auc_score(y_p, tvs)) if len(set(y_p)) == 2 else None
        auc_by_n[f"n={n}"] = {
            "n_nz_states": len(nz),
            "n_meaningful": sum(y_m),
            "n_pos": sum(y_p),
            "auc_meaningful_005": round(auc_m, 6) if auc_m is not None else None,
            "auc_pos_1e9": round(auc_p, 6) if auc_p is not None else None,
        }

    # Leave-one-family-out calibration of tau_safe on nz states
    nz_all = [r for r in all_states if float(r["state_min_dircut_tv"]) > TV_EPS]
    lofo = {}
    lofo_fn_rates = []
    lofo_screen_rates = []
    for hold_fam in FAMILIES:
        train = [r for r in nz_all if r["family"] != hold_fam]
        test = [r for r in nz_all if r["family"] == hold_fam]
        train_pos_tvs = [float(r["state_min_dircut_tv"]) for r in train if float(r["state_phi"]) > MEANINGFUL_PHI]
        tau_safe = min(train_pos_tvs) if train_pos_tvs else 0.0
        test_pos = [r for r in test if float(r["state_phi"]) > MEANINGFUL_PHI]
        test_neg = [r for r in test if float(r["state_phi"]) <= MEANINGFUL_PHI]
        fn = sum(1 for r in test_pos if float(r["state_min_dircut_tv"]) < tau_safe)
        screened_neg = sum(1 for r in test_neg if float(r["state_min_dircut_tv"]) < tau_safe)
        fn_rate = fn / max(1, len(test_pos))
        screen_rate = screened_neg / max(1, len(test_neg))
        lofo_fn_rates.append(fn_rate)
        lofo_screen_rates.append(screen_rate)
        lofo[hold_fam] = {
            "tau_safe": round(tau_safe, 8),
            "test_n_pos": len(test_pos),
            "test_n_neg": len(test_neg),
            "test_fn": fn,
            "test_fn_rate": round(fn_rate, 6),
            "test_neg_screened": screened_neg,
            "test_neg_screen_rate": round(screen_rate, 6),
        }

    # Per-eps calibrated tau(eps) across all nz states
    tau_by_eps = {}
    for eps in EPS_LEVELS:
        sub_e = [r for r in nz_all if abs(float(r["eps"]) - eps) < 1e-9]
        pos_e = [r for r in sub_e if float(r["state_phi"]) > MEANINGFUL_PHI]
        neg_e = [r for r in sub_e if float(r["state_phi"]) <= MEANINGFUL_PHI]
        tau_e = min((float(r["state_min_dircut_tv"]) for r in pos_e), default=0.0)
        scr_e = sum(1 for r in neg_e if float(r["state_min_dircut_tv"]) < tau_e)
        y_e = [int(float(r["state_phi"]) > MEANINGFUL_PHI) for r in sub_e]
        auc_e = float(roc_auc_score(y_e, [float(r["state_min_dircut_tv"]) for r in sub_e])) if len(set(y_e)) == 2 else None
        tau_by_eps[str(eps)] = {
            "n_nz_states": len(sub_e),
            "n_meaningful": len(pos_e),
            "tau_0fn": round(tau_e, 8),
            "neg_screen_rate": round(scr_e / max(1, len(neg_e)), 6),
            "auc_meaningful_005": round(auc_e, 6) if auc_e is not None else None,
        }

    aucs_pass = all(
        (v["auc_meaningful_005"] is not None and v["auc_meaningful_005"] >= 0.85)
        for v in auc_by_n.values()
    )
    mean_lofo_screen = float(np.mean(lofo_screen_rates))
    max_lofo_fn = float(max(lofo_fn_rates))
    h3 = {
        "auc_by_n": auc_by_n,
        "lofo_calibration": lofo,
        "lofo_mean_neg_screen_rate": round(mean_lofo_screen, 6),
        "lofo_max_fn_rate": round(max_lofo_fn, 6),
        "tau_by_eps": tau_by_eps,
        "verdict": "SUPPORTED" if (aucs_pass and mean_lofo_screen >= 0.30 and max_lofo_fn <= 0.01) else "REFUTED",
    }

    # --- H4: Weak-coupling O(eps) scaling ---
    wc_forms = [f for f in all_forms if f["family"] == "weak_coupling"]
    wc_eps = np.array([float(f["eps"]) for f in wc_forms])
    wc_tv = np.array([float(f["max_state_min_dircut_tv_all"]) for f in wc_forms])
    wc_rho, wc_p = spearmanr(wc_eps, wc_tv)
    wc_small = [f for f in wc_forms if float(f["eps"]) <= 0.01 + 1e-12]
    wc_small_low_phi = [f for f in wc_small if float(f["max_phi"]) < MEANINGFUL_PHI]
    wc_by_eps = {}
    for eps in EPS_LEVELS:
        sub_f = [f for f in wc_forms if abs(float(f["eps"]) - eps) < 1e-9]
        wc_by_eps[str(eps)] = {
            "n_forms": len(sub_f),
            "median_max_tv": round(float(np.median([float(f["max_state_min_dircut_tv_all"]) for f in sub_f])), 6),
            "median_max_phi": round(float(np.median([float(f["max_phi"]) for f in sub_f])), 6),
            "max_max_phi": round(float(max(float(f["max_phi"]) for f in sub_f)), 6),
            "frac_phi_lt_005": round(sum(1 for f in sub_f if float(f["max_phi"]) < MEANINGFUL_PHI) / max(1, len(sub_f)), 4),
        }
    frac_small_low = len(wc_small_low_phi) / max(1, len(wc_small))
    h4 = {
        "n_wc_forms": len(wc_forms),
        "spearman_eps_vs_max_tv": round(float(wc_rho), 6),
        "spearman_p": float(wc_p),
        "n_small_eps_forms": len(wc_small),
        "n_small_eps_phi_lt_005": len(wc_small_low_phi),
        "frac_small_eps_phi_lt_005": round(frac_small_low, 6),
        "by_eps": wc_by_eps,
        "verdict": "SUPPORTED" if (float(wc_rho) >= 0.90 and frac_small_low >= 0.90) else "REFUTED",
    }

    # --- H5: Partition pre-ordering speedup on stochastic n=4, 5 ---
    b_summary = {}
    for n in (4, 5):
        sub_b = [r for r in b45_rows if int(r["n_nodes"]) == n]
        zero_b = [r for r in sub_b if float(r["phi_default"]) <= PHI_EPS]
        pos_b = [r for r in sub_b if float(r["phi_default"]) > PHI_EPS]
        b_summary[f"n={n}"] = {
            "n_total": len(sub_b),
            "n_zero_or_neg": len(zero_b),
            "n_pos": len(pos_b),
            "zero_median_speedup": round(float(np.median([float(r["speedup"]) for r in zero_b])), 4) if zero_b else None,
            "zero_mean_speedup": round(float(np.mean([float(r["speedup"]) for r in zero_b])), 4) if zero_b else None,
            "zero_total_dt_default_s": round(sum(float(r["dt_default_ms"]) for r in zero_b) / 1000.0, 4),
            "zero_total_dt_ordered_s": round(sum(float(r["dt_ordered_total_ms"]) for r in zero_b) / 1000.0, 4),
            "pos_median_speedup": round(float(np.median([float(r["speedup"]) for r in pos_b])), 4) if pos_b else None,
            "pos_mean_speedup": round(float(np.mean([float(r["speedup"]) for r in pos_b])), 4) if pos_b else None,
            "pos_total_dt_default_s": round(sum(float(r["dt_default_ms"]) for r in pos_b) / 1000.0, 4),
            "pos_total_dt_ordered_s": round(sum(float(r["dt_ordered_total_ms"]) for r in pos_b) / 1000.0, 4),
            "median_prep_ms": round(float(np.median([float(r["dt_prep_ms"]) for r in sub_b])), 4),
        }
    # Per-family breakdown on zero/neg states at n=5
    n5_zero_by_fam = {}
    for fam in FAMILIES:
        zf = [r for r in b45_rows if int(r["n_nodes"]) == 5 and r["family"] == fam and float(r["phi_default"]) <= PHI_EPS]
        n5_zero_by_fam[fam] = {
            "n_states": len(zf),
            "median_speedup": round(float(np.median([float(r["speedup"]) for r in zf])), 4) if zf else None,
            "wall_clock_speedup": round(
                sum(float(r["dt_default_ms"]) for r in zf) / max(1e-9, sum(float(r["dt_ordered_total_ms"]) for r in zf)),
                4,
            ) if zf else None,
        }
    n5_zero_med = b_summary["n=5"]["zero_median_speedup"] or 0.0
    n5_pos_med = b_summary["n=5"]["pos_median_speedup"] or 0.0
    n4_pos_med = b_summary["n=4"]["pos_median_speedup"] or 0.0
    h5 = {
        "by_n": b_summary,
        "n5_zero_by_family": n5_zero_by_fam,
        "verdict": "SUPPORTED" if (n5_zero_med >= 2.0 and n5_pos_med < 1.1 and n4_pos_med < 1.1 and len(pos_mismatches) == 0) else "REFUTED",
    }

    # --- H6: Negative-Phi short-circuiting order dependence ---
    neg_b = [r for r in b45_rows if int(r["is_neg_either"]) == 1]
    neg_mis = [r for r in neg_b if int(r["neg_mismatch"]) == 1]
    neg_mis_rate = len(neg_mis) / max(1, len(neg_b))
    neg_by_n = {}
    for n in (4, 5):
        nb = [r for r in neg_b if int(r["n_nodes"]) == n]
        nm = [r for r in nb if int(r["neg_mismatch"]) == 1]
        neg_by_n[f"n={n}"] = {
            "n_neg_states": len(nb),
            "n_mismatches": len(nm),
            "mismatch_rate": round(len(nm) / max(1, len(nb)), 6),
            "max_abs_diff": round(max((float(r["abs_phi_diff"]) for r in nm), default=0.0), 8),
        }
    # Also count total negative-Phi states across Panels S4, S5, S6
    neg_s456 = {
        f"n={n}": {
            "n_states": len(rows),
            "n_neg_states": sum(int(r["phi_neg"]) for r in rows),
            "min_phi": round(min(float(r["state_phi"]) for r in rows), 8),
        }
        for n, rows in ((4, s4_states), (5, s5_states), (6, s6_states))
    }
    h6 = {
        "bench_n_neg_states": len(neg_b),
        "bench_n_mismatches": len(neg_mis),
        "bench_mismatch_rate": round(neg_mis_rate, 6),
        "bench_max_abs_diff": round(max((float(r["abs_phi_diff"]) for r in neg_mis), default=0.0), 8),
        "bench_by_n": neg_by_n,
        "panels_neg_summary": neg_s456,
        "verdict": "SUPPORTED" if (len(neg_b) > 0 and neg_mis_rate >= 0.20) else "REFUTED",
    }

    return {
        "controls": controls,
        "hypotheses": {
            "H1_zero_tv_necessity": h1,
            "H2_linear_n_upper_bound": h2,
            "H3_auc_and_safe_threshold": h3,
            "H4_weak_coupling_scaling": h4,
            "H5_partition_preordering_speedup": h5,
            "H6_negative_phi_order_dependence": h6,
        },
    }


# ---------------------------------------------------------------------------
# Main runners
# ---------------------------------------------------------------------------

def run_panel(name: str, specs: list[dict], jobs: int) -> tuple[list[dict], list[dict], list[str]]:
    t0 = time.perf_counter()
    form_rows = []
    state_rows = []
    warns = []
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            for f_row, s_rows, w in ex.map(_eval_form_worker, specs):
                form_rows.append(f_row)
                state_rows.extend(s_rows)
                warns.extend(w)
    else:
        for sp in specs:
            f_row, s_rows, w = _eval_form_worker(sp)
            form_rows.append(f_row)
            state_rows.extend(s_rows)
            warns.extend(w)
    dt = time.perf_counter() - t0
    print(f"[{name}] {len(form_rows)} forms, {len(state_rows)} states in {dt:.2f}s (warnings={len(warns)})", flush=True)
    _write_csv(os.path.join(RESULTS, f"{name}_forms.csv"), form_rows)
    _write_csv(os.path.join(RESULTS, f"{name}_states.csv"), state_rows)
    return form_rows, state_rows, warns


def run_benchmark_b45(s4_specs: list[dict], s5_specs: list[dict], jobs: int) -> tuple[list[dict], list[dict]]:
    # Select 20 stratified n=4 forms (across 3 families & 5 eps) and 10 stratified n=5 forms
    # S4 has 120 forms: 8 per (family, eps). Pick rep=0 from first 15 cells + rep=1 from 5 cells -> 20 forms = 320 states
    b4_specs = [sp for sp in s4_specs if sp["rep"] == 0] + [sp for sp in s4_specs if sp["rep"] == 1 and sp["family"] == "noisy_bool"]
    b4_specs = b4_specs[:20]
    # S5 has 60 forms: 4 per (family, eps). Pick 10 forms spanning all 3 families & eps levels -> 320 states
    b5_specs = [
        sp for sp in s5_specs
        if sp["rep"] == 0 and (
            (sp["family"] == "noisy_bool" and sp["eps"] in (0.001, 0.01, 0.05, 0.20))
            or (sp["family"] == "logistic" and sp["eps"] in (0.01, 0.05, 0.20))
            or (sp["family"] == "weak_coupling" and sp["eps"] in (0.001, 0.05, 0.20))
        )
    ][:10]

    t0 = time.perf_counter()
    b_rows = []
    neg_examples = []
    all_b_specs = b4_specs + b5_specs
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            for rows, negs in ex.map(_bench_form_worker, all_b_specs):
                b_rows.extend(rows)
                neg_examples.extend(negs)
    else:
        for sp in all_b_specs:
            rows, negs = _bench_form_worker(sp)
            b_rows.extend(rows)
            neg_examples.extend(negs)
    dt = time.perf_counter() - t0
    print(f"[B45] {len(b_rows)} paired states ({len(b4_specs)} n=4 + {len(b5_specs)} n=5 forms) in {dt:.2f}s", flush=True)
    _write_csv(os.path.join(RESULTS, "B45_bench.csv"), b_rows)
    return b_rows, neg_examples, b4_specs, b5_specs


def run_quick() -> int:
    """Fast (<30s) CI reproduction: live controls C1/C2, live spot-check, and CSV verification."""
    t0 = time.perf_counter()
    c12 = run_controls_c1_c2()
    assert c12["C1_positive_triad"]["pass"], f"C1 failed: {c12['C1_positive_triad']}"
    assert c12["C2_negative_factorized_noisy"]["pass"], f"C2 failed: {c12['C2_negative_factorized_noisy']}"

    # Live spot-check on 3 n=4 stochastic forms (1 per family) verifying C3
    s4_specs = generate_panel_specs(4, forms_per_cell=1, seed=202612174)
    spot_specs = [s4_specs[0], s4_specs[5], s4_specs[10]]
    spot_rows = []
    for sp in spot_specs:
        rows, _ = _bench_form_worker(sp)
        spot_rows.extend(rows)
    spot_pos_mis = [r for r in spot_rows if r["is_pos_default"] == 1 and r["abs_phi_diff"] > PHI_EPS]
    assert len(spot_pos_mis) == 0, f"Live C3 spot-check mismatch: {spot_pos_mis[:2]}"

    # Verify saved CSVs and re-run full statistical analysis
    s4_s = _read_csv(os.path.join(RESULTS, "S4_states.csv"))
    s5_s = _read_csv(os.path.join(RESULTS, "S5_states.csv"))
    s6_s = _read_csv(os.path.join(RESULTS, "S6_states.csv"))
    s4_f = _read_csv(os.path.join(RESULTS, "S4_forms.csv"))
    s5_f = _read_csv(os.path.join(RESULTS, "S5_forms.csv"))
    s6_f = _read_csv(os.path.join(RESULTS, "S6_forms.csv"))
    b45 = _read_csv(os.path.join(RESULTS, "B45_bench.csv"))
    summary = analyze_results(s4_s, s5_s, s6_s, s4_f, s5_f, s6_f, b45, c12)
    assert summary["controls"]["C3_positive_order_invariance"]["pass"], "C3 failed on saved B45"
    dt = time.perf_counter() - t0
    print(f"Quick reproduction PASS in {dt:.2f}s (live C1/C2 + 48 live n=4 paired states + 4,320 saved states).")
    for k, v in summary["hypotheses"].items():
        print(f"  {k}: {v['verdict']}")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rebuild", action="store_true", help="Re-run all exact PyPhi panels and benchmarks")
    ap.add_argument("--quick", action="store_true", help="Fast (<30s) CI reproduction check")
    ap.add_argument("--jobs", type=int, default=2, help="Parallel worker count (max 2)")
    args = ap.parse_args()

    os.makedirs(RESULTS, exist_ok=True)
    if args.quick:
        sys.exit(run_quick())

    if args.rebuild:
        t_all = time.perf_counter()
        jobs = max(1, min(args.jobs, 2))
        print(f"=== Rebuilding dircut_screen_stochastic_n5_n6 (jobs={jobs}) ===", flush=True)
        controls_c12 = run_controls_c1_c2()
        print("Controls C1/C2:", json.dumps(controls_c12), flush=True)

        s4_specs = generate_panel_specs(4, forms_per_cell=8, seed=202612174)  # 120 forms x 16 = 1,920 states
        s5_specs = generate_panel_specs(5, forms_per_cell=4, seed=202612175)  # 60 forms x 32 = 1,920 states
        s6_specs = generate_panel_specs(6, forms_per_cell=2, seed=202612176)  # 30 forms x 16 = 480 states

        s4_forms, s4_states, w4 = run_panel("S4", s4_specs, jobs)
        s5_forms, s5_states, w5 = run_panel("S5", s5_specs, jobs)
        s6_forms, s6_states, w6 = run_panel("S6", s6_specs, jobs)

        b45_rows, neg_examples, b4_specs, b5_specs = run_benchmark_b45(s4_specs, s5_specs, jobs)
        part_probe = run_partition_count_probe(b4_specs, b5_specs)

        summary = analyze_results(
            s4_states, s5_states, s6_states, s4_forms, s5_forms, s6_forms, b45_rows, controls_c12
        )
        summary["total_wall_sec"] = round(time.perf_counter() - t_all, 2)
        summary["jobs"] = jobs
        summary["partition_count_probe"] = part_probe

        with open(os.path.join(RESULTS, "results.json"), "w") as fh:
            json.dump(summary, fh, indent=2)

        # Build PyPhi upstream audit JSON
        all_states = s4_states + s5_states + s6_states
        tied_counts = {
            f"n={n}": sum(int(r["sys_state_tied"]) for r in rows)
            for n, rows in ((4, s4_states), (5, s5_states), (6, s6_states))
        }
        pyphi_audit = {
            "pyphi_commit": "b78d0e342",
            "python_version": sys.version.split()[0],
            "graphillion_stub": True,
            "total_exact_sia_calls": len(all_states) + 2 * len(b45_rows),
            "warnings_count": len(w4) + len(w5) + len(w6),
            "warnings_sample": (w4 + w5 + w6)[:10],
            "system_state_ties_on_stochastic_tpms": tied_counts,
            "partition_count_probe": part_probe,
            "issues": [
                {
                    "id": "PYPHI-AUDIT-01",
                    "severity": "high",
                    "title": "Negative-Phi short-circuiting makes new_big_phi.sia() partition-order dependent",
                    "location": "pyphi/new_big_phi/__init__.py:385-395 (MapReduce(..., shortcircuit_func=utils.is_falsy))",
                    "empirical_rate": summary["hypotheses"]["H6_negative_phi_order_dependence"]["bench_mismatch_rate"],
                    "mismatches_over_neg_states": (
                        f"{summary['hypotheses']['H6_negative_phi_order_dependence']['bench_n_mismatches']}"
                        f"/{summary['hypotheses']['H6_negative_phi_order_dependence']['bench_n_neg_states']}"
                    ),
                    "max_abs_diff": summary["hypotheses"]["H6_negative_phi_order_dependence"]["bench_max_abs_diff"],
                    "minimal_reproducers": neg_examples[:3],
                },
                {
                    "id": "PYPHI-AUDIT-02",
                    "severity": "medium",
                    "title": "PYPHI-PR-07 ascending-TV partition pre-ordering on stochastic TPMs: speeds up Phi<=0 states only",
                    "location": "pyphi/new_big_phi/__init__.py:345-395 & pyphi/partition.py",
                    "n4_zero_median_speedup": summary["hypotheses"]["H5_partition_preordering_speedup"]["by_n"]["n=4"]["zero_median_speedup"],
                    "n5_zero_median_speedup": summary["hypotheses"]["H5_partition_preordering_speedup"]["by_n"]["n=5"]["zero_median_speedup"],
                    "n4_pos_median_speedup": summary["hypotheses"]["H5_partition_preordering_speedup"]["by_n"]["n=4"]["pos_median_speedup"],
                    "n5_pos_median_speedup": summary["hypotheses"]["H5_partition_preordering_speedup"]["by_n"]["n=5"]["pos_median_speedup"],
                    "positive_state_mismatches": summary["controls"]["C3_positive_order_invariance"]["n_mismatches"],
                },
                {
                    "id": "PYPHI-AUDIT-03",
                    "severity": "low",
                    "title": "System intrinsic-information state ties persist even on continuous stochastic TPMs",
                    "location": "pyphi/new_big_phi/__init__.py:52-63 (system_intrinsic_information)",
                    "tied_states_by_n": tied_counts,
                },
            ],
        }
        with open(os.path.join(RESULTS, "pyphi_audit.json"), "w") as fh:
            json.dump(pyphi_audit, fh, indent=2)

        print("\n=== SUMMARY ===", flush=True)
        print(json.dumps(summary, indent=2), flush=True)
    else:
        with open(os.path.join(RESULTS, "results.json")) as fh:
            summary = json.load(fh)
        print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
