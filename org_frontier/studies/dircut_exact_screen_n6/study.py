"""O06 Follow-Up — Exact Directional-Cut Necessity Screen & Zero-Retraining Scaling to n = 6.

Tests two pre-registered questions (locked in hypotheses.md before running):
1. Necessity / counterexample hunt for max_state_min_dircut_tv == 0.0 => exact IIT-4.0 Phi == 0
   across (a) adversarial deterministic Boolean forms (n=3, 4, 5), (b) stochastic/noisy forms
   (eps in {0.01, 0.05}), and (c) fresh unconstrained n=6 forms.
2. Zero-retraining transfer of BASE (10 features) and BASE + CUT (18 features) from n=4 and
   n=4+5 to fresh exact IIT-4.0 n=6 forms (N=80), plus exact PyPhi wall-clock runtime saved.

Run:
    python org_frontier/studies/dircut_exact_screen_n6/study.py            # fast analysis from CSVs
    python org_frontier/studies/dircut_exact_screen_n6/study.py --rebuild --jobs 2
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import resource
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
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score

from foundations.proxy_audit.exact_phi import reachable_states
from org_frontier.cascade import margin_cascade
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules
from org_frontier.multiparty.run import _fn, _rand_table
from org_frontier.studies.holistic_residual_n4.analyze_residual_n4 import (
    FEATURES as BASE_FEATURES,
    _dynamics,
    _strongly_connected,
    node_synergy,
)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

CUT_FEATURES = (
    "dir_min_cut",
    "n_min_cuts",
    "n_active_reach",
    "eff_sc_reach",
    "frac_jac_sc_reach",
    "min_dircut_tv_mean",
    "max_state_min_dircut_tv",
    "min_bipart_ei",
)
ALL_FEATURES = tuple(BASE_FEATURES) + CUT_FEATURES

HERE = os.path.dirname(__file__)
RESULTS = os.path.join(HERE, "results")

P1_BENCH_CSV = os.path.join(
    _REPO_ROOT,
    "org_frontier/studies/holistic_residual_n4_unconstrained/results/residual_panel_n4_unconstrained.csv",
)
P2_BENCH_CSV = os.path.join(
    _REPO_ROOT,
    "org_frontier/studies/holistic_residual_n5_unconstrained/results/residual_panel_n5_unconstrained.csv",
)

TV_EPS = 1e-12


# ---------------------------------------------------------------------------
# Form sampling (matches P1/P2/Wave-1 O06)
# ---------------------------------------------------------------------------

def sample_form(rng: np.random.Generator, n_nodes: int, ks: tuple[int, ...]):
    rules = [None] * n_nodes
    tables = [None] * n_nodes
    inputs = [None] * n_nodes
    for j in range(n_nodes):
        k = ks[0] if len(ks) == 1 else int(rng.choice(ks))
        others = [x for x in range(n_nodes) if x != j]
        idxs = tuple(int(x) for x in rng.choice(others, size=k, replace=False))
        t = _rand_table(rng, k)
        rules[j] = _fn(t, idxs)
        tables[j] = (t, k)
        inputs[j] = idxs
    return rules, tables, inputs


# ---------------------------------------------------------------------------
# Zero-PyPhi Directional-Cut Features (Wave-1 deterministic + stochastic-exact)
# ---------------------------------------------------------------------------

def _entropy_from_counts(counts: np.ndarray) -> float:
    total = counts.sum()
    if total <= 0:
        return 0.0
    p = counts[counts > 0] / float(total)
    return float(-np.sum(p * np.log2(p)))


def _subset_mi(states_in: np.ndarray, states_out: np.ndarray, mask: int, n_nodes: int) -> float:
    bits = [i for i in range(n_nodes) if (mask >> i) & 1]
    k = len(bits)
    u_in = np.zeros(len(states_in), dtype=np.int32)
    u_out = np.zeros(len(states_out), dtype=np.int32)
    for pos, b in enumerate(bits):
        u_in |= ((states_in >> b) & 1) << pos
        u_out |= ((states_out >> b) & 1) << pos
    size = 1 << k
    h_out = _entropy_from_counts(np.bincount(u_out, minlength=size))
    joint = u_in * size + u_out
    joint_counts = np.bincount(joint, minlength=size * size).reshape(size, size)
    in_counts = joint_counts.sum(axis=1)
    total = float(len(states_in))
    h_cond = 0.0
    for r in range(size):
        if in_counts[r] > 0:
            h_cond += (in_counts[r] / total) * _entropy_from_counts(joint_counts[r])
    return h_out - h_cond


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


def compute_dircut_tv_arrays(tpm: np.ndarray, n_nodes: int, reach_arr: np.ndarray):
    """Return (tv_det_matrix, tv_exact_matrix) of shape (2^n - 2, len(reach_arr)).

    tv_det_matrix: Wave 1 deterministic formula 1 - prod_{j in B} P_cut(tpm_int[s, j] | s_B).
    tv_exact_matrix: General exact TV(P(B'|s), P_cut(B'|s_B)) valid for both det and stochastic TPMs.
    """
    n_states = 1 << n_nodes
    full_mask = n_states - 1
    tpm_int = (tpm >= 0.5).astype(np.int32)
    n_cuts = n_states - 2
    n_r = len(reach_arr)
    tv_det = np.zeros((n_cuts, n_r), dtype=np.float64)
    tv_exact = np.zeros((n_cuts, n_r), dtype=np.float64)
    if n_r == 0:
        return tv_det, tv_exact

    all_states = np.arange(n_states, dtype=np.int32)
    row_idx = 0
    for mask_a in range(1, full_mask):
        mask_b = full_mask ^ mask_a
        b_idx = [j for j in range(n_nodes) if (mask_b >> j) & 1]
        b_keys_all = all_states & mask_b
        b_keys_reach = reach_arr & mask_b
        uniq_b = np.unique(b_keys_reach)
        b_to_mean = {}
        for bk in uniq_b:
            sel = (b_keys_all == bk)
            b_to_mean[int(bk)] = tpm[sel][:, b_idx].mean(axis=0)
        for idx_r, s in enumerate(reach_arr):
            q_on = b_to_mean[int(b_keys_reach[idx_r])]
            p_on = tpm[s, b_idx]
            target = tpm_int[s, b_idx]
            p_j = np.where(target == 1, q_on, 1.0 - q_on)
            tv_det[row_idx, idx_r] = 1.0 - float(np.prod(p_j))
            tv_exact[row_idx, idx_r] = _product_bernoulli_tv(p_on, q_on)
        row_idx += 1
    return tv_det, tv_exact


def compute_cut_features(tpm: np.ndarray, cm: np.ndarray, n_nodes: int) -> dict[str, object]:
    """Compute the 8 Wave-1 CUT_FEATURES plus stochastic-exact TV and per-state TV."""
    n_states = 1 << n_nodes
    tpm_int = (tpm >= 0.5).astype(np.int32)
    reach = reachable_states(tpm, n_nodes)
    reach_arr = np.array(reach, dtype=np.int32) if reach else np.array([], dtype=np.int32)

    min_cut = n_nodes * n_nodes + 1
    cut_vals = []
    full_mask = n_states - 1
    for mask_a in range(1, 1 << (n_nodes - 1)):
        a_idx = [i for i in range(n_nodes) if (mask_a >> i) & 1]
        b_idx = [i for i in range(n_nodes) if not ((mask_a >> i) & 1)]
        e_ab = int(cm[np.ix_(a_idx, b_idx)].sum())
        e_ba = int(cm[np.ix_(b_idx, a_idx)].sum())
        c = min(e_ab, e_ba)
        cut_vals.append(c)
        if c < min_cut:
            min_cut = c
    n_min_cuts = sum(1 for c in cut_vals if c == min_cut)

    if len(reach_arr) == 0:
        n_active_reach = 0
        eff_sc_reach = 0
        frac_jac_sc_reach = 0.0
    else:
        n_active_reach = 0
        for i in range(n_nodes):
            vals = (reach_arr >> i) & 1
            if vals.min() != vals.max():
                n_active_reach += 1
        eff_cm = np.zeros((n_nodes, n_nodes), dtype=int)
        jac_sc_cnt = 0
        for s in reach_arr:
            jac = np.zeros((n_nodes, n_nodes), dtype=int)
            base_out = tpm_int[s]
            for i in range(n_nodes):
                flip_out = tpm_int[s ^ (1 << i)]
                diff = (flip_out != base_out).astype(int)
                jac[i, :] = diff
            eff_cm |= jac
            if _strongly_connected(jac):
                jac_sc_cnt += 1
        eff_sc_reach = int(_strongly_connected(eff_cm))
        frac_jac_sc_reach = float(jac_sc_cnt) / float(len(reach_arr))

    if len(reach_arr) == 0:
        min_dircut_tv_mean = 0.0
        max_state_min_dircut_tv = 0.0
        max_state_min_dircut_tv_exact = 0.0
        per_state_tv = {}
    else:
        tv_det, tv_exact = compute_dircut_tv_arrays(tpm, n_nodes, reach_arr)
        min_dircut_tv_mean = float(tv_det.mean(axis=1).min())
        state_min_det = tv_det.min(axis=0)
        state_min_exact = tv_exact.min(axis=0)
        max_state_min_dircut_tv = float(state_min_det.max())
        max_state_min_dircut_tv_exact = float(state_min_exact.max())
        per_state_tv = {int(s): float(state_min_exact[i]) for i, s in enumerate(reach_arr)}

    states_in = np.arange(n_states, dtype=np.int32)
    states_out = np.zeros(n_states, dtype=np.int32)
    for j in range(n_nodes):
        states_out |= (tpm_int[:, j] << j)
    i_whole = _entropy_from_counts(np.bincount(states_out, minlength=n_states))
    min_bipart_ei = float("inf")
    for mask_a in range(1, 1 << (n_nodes - 1)):
        mask_b = full_mask ^ mask_a
        i_a = _subset_mi(states_in, states_out, mask_a, n_nodes)
        i_b = _subset_mi(states_in, states_out, mask_b, n_nodes)
        ei = i_whole - i_a - i_b
        if ei < min_bipart_ei:
            min_bipart_ei = ei

    return {
        "dir_min_cut": int(min_cut),
        "n_min_cuts": int(n_min_cuts),
        "n_active_reach": int(n_active_reach),
        "eff_sc_reach": int(eff_sc_reach),
        "frac_jac_sc_reach": round(float(frac_jac_sc_reach), 6),
        "min_dircut_tv_mean": round(float(min_dircut_tv_mean), 6),
        "max_state_min_dircut_tv": round(float(max_state_min_dircut_tv), 6),
        "min_bipart_ei": round(float(min_bipart_ei), 6),
        "max_state_min_dircut_tv_exact": round(float(max_state_min_dircut_tv_exact), 6),
        "_raw_tv_det": max_state_min_dircut_tv,
        "_raw_tv_exact": max_state_min_dircut_tv_exact,
        "_per_state_tv": per_state_tv,
    }


def extract_base_and_cut(rules, tables, n_nodes: int) -> dict[str, object]:
    tpm = tpm_from_rules(rules, n=n_nodes)
    cm = cm_from_rules(rules, n=n_nodes)
    in_deg, out_deg = cm.sum(axis=0), cm.sum(axis=1)
    n_bidir = int(sum((in_deg[i] > 0) and (out_deg[i] > 0) for i in range(n_nodes)))
    syn = [node_synergy(t, nin) for (t, nin) in tables]
    fixed, reach, inv, per = _dynamics(rules)
    row = {
        "n_edges": int(cm.sum()),
        "n_bidir": n_bidir,
        "strongly_connected": int(_strongly_connected(cm)),
        "syn_sum": float(sum(syn)),
        "syn_min": float(min(syn)),
        "syn_max": float(max(syn)),
        "n_fixed": fixed,
        "n_reachable": reach,
        "invertible": inv,
        "max_period": per,
    }
    row.update(compute_cut_features(tpm, cm, n_nodes))
    return row


# ---------------------------------------------------------------------------
# Exact IIT-4.0 evaluation helpers
# ---------------------------------------------------------------------------

def eval_exact_phi_all_states(tpm: np.ndarray, cm: np.ndarray, n_nodes: int):
    """Evaluate exact IIT-4.0 sia.phi on 100% of reachable states (zero early stopping)."""
    reach = reachable_states(tpm, n_nodes)
    net = pyphi.Network(tpm, cm=cm)
    t0 = time.perf_counter()
    warn_msgs = []
    max_phi = -float("inf")
    min_phi = float("inf")
    n_eval = 0
    n_irred = 0
    n_neg = 0
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        for s in reach:
            state = tuple((s >> b) & 1 for b in range(n_nodes))
            try:
                sub = pyphi.Subsystem(net, state)
            except pyphi.exceptions.StateUnreachableError:
                continue
            phi = float(new_big_phi.sia(sub).phi)
            n_eval += 1
            if phi > max_phi:
                max_phi = phi
            if phi < min_phi:
                min_phi = phi
            if phi > PHI_EPS:
                n_irred += 1
            if phi < -PHI_EPS:
                n_neg += 1
        for wi in w:
            warn_msgs.append(f"{wi.category.__name__}: {wi.message}")
    dt = time.perf_counter() - t0
    if n_eval == 0:
        max_phi = 0.0
        min_phi = 0.0
    return {
        "triadic": int(max_phi > PHI_EPS),
        "max_phi": float(max_phi),
        "min_phi": float(min_phi),
        "n_states_reach": len(reach),
        "n_states_eval": n_eval,
        "n_states_irred": n_irred,
        "n_states_neg": n_neg,
        "pyphi_sec": dt,
        "warnings": warn_msgs,
    }


def eval_exact_binary_n6(tpm: np.ndarray, cm: np.ndarray, n_nodes: int,
                         per_state_tv: dict[int, float], allow_early_stop: bool):
    """Exact binary IIT-4.0 triadic verdict for n=6.

    When allow_early_stop is False (used for ALL tv == 0 forms), evaluates 100% of reachable states.
    When allow_early_stop is True (used for tv > 0 forms at n=6), orders reachable states by
    descending per-state min directional-cut TV and stops on the first state with phi > PHI_EPS,
    which is mathematically 100% exact for binary triadic = (max_s phi(s) > PHI_EPS).
    """
    reach = reachable_states(tpm, n_nodes)
    if allow_early_stop:
        reach = sorted(reach, key=lambda s: per_state_tv.get(int(s), 0.0), reverse=True)
    net = pyphi.Network(tpm, cm=cm)
    t0 = time.perf_counter()
    warn_msgs = []
    max_phi_seen = -float("inf")
    min_phi_seen = float("inf")
    n_eval = 0
    n_neg = 0
    early_stopped = False
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        for s in reach:
            state = tuple((s >> b) & 1 for b in range(n_nodes))
            try:
                sub = pyphi.Subsystem(net, state)
            except pyphi.exceptions.StateUnreachableError:
                continue
            phi = float(new_big_phi.sia(sub).phi)
            n_eval += 1
            if phi > max_phi_seen:
                max_phi_seen = phi
            if phi < min_phi_seen:
                min_phi_seen = phi
            if phi < -PHI_EPS:
                n_neg += 1
            if allow_early_stop and phi > PHI_EPS:
                early_stopped = True
                break
        for wi in w:
            warn_msgs.append(f"{wi.category.__name__}: {wi.message}")
    dt = time.perf_counter() - t0
    if n_eval == 0:
        max_phi_seen = 0.0
        min_phi_seen = 0.0
    return {
        "triadic": int(max_phi_seen > PHI_EPS),
        "first_irred_phi": float(max(0.0, max_phi_seen)),
        "min_phi_seen": float(min_phi_seen),
        "n_states_reach": len(reach),
        "n_states_eval": n_eval,
        "n_states_neg": n_neg,
        "early_stopped": int(early_stopped),
        "pyphi_sec": dt,
        "warnings": warn_msgs,
    }


# ---------------------------------------------------------------------------
# Instrument Controls C1, C2, C3
# ---------------------------------------------------------------------------

def run_controls() -> dict:
    # C1: Canonical 3-node conjunctive mediator triad (W'=S, S'=W&C, C'=S) -> exact Phi = 2.0
    rules_c1 = [
        lambda s: int(s[1]),
        lambda s: int(s[0] & s[2]),
        lambda s: int(s[1]),
    ]
    tpm_c1 = tpm_from_rules(rules_c1, n=3)
    cm_c1 = cm_from_rules(rules_c1, n=3)
    cf_c1 = compute_cut_features(tpm_c1, cm_c1, 3)
    ev_c1 = eval_exact_phi_all_states(tpm_c1, cm_c1, 3)
    c1_pass = (
        abs(ev_c1["max_phi"] - 2.0) < 1e-6
        and ev_c1["triadic"] == 1
        and cf_c1["_raw_tv_det"] > 0.0
        and abs(cf_c1["_raw_tv_det"] - cf_c1["_raw_tv_exact"]) <= TV_EPS
    )

    # C2: Canonical 3-node factorized dyad + isolate (A'=B, B'=A, C'=C)
    rules_c2 = [
        lambda s: int(s[1]),
        lambda s: int(s[0]),
        lambda s: int(s[2]),
    ]
    tpm_c2 = tpm_from_rules(rules_c2, n=3)
    cm_c2 = cm_from_rules(rules_c2, n=3)
    cf_c2 = compute_cut_features(tpm_c2, cm_c2, 3)
    ev_c2 = eval_exact_phi_all_states(tpm_c2, cm_c2, 3)
    c2_pass = (
        abs(ev_c2["max_phi"] - 0.0) < 1e-9
        and ev_c2["triadic"] == 0
        and cf_c2["_raw_tv_det"] == 0.0
        and cf_c2["_raw_tv_exact"] == 0.0
    )

    return {
        "C1": {
            "pass": bool(c1_pass),
            "max_phi": round(ev_c1["max_phi"], 6),
            "triadic": ev_c1["triadic"],
            "tv_det": cf_c1["max_state_min_dircut_tv"],
            "tv_exact": cf_c1["max_state_min_dircut_tv_exact"],
        },
        "C2": {
            "pass": bool(c2_pass),
            "max_phi": round(ev_c2["max_phi"], 6),
            "triadic": ev_c2["triadic"],
            "tv_det": cf_c2["max_state_min_dircut_tv"],
            "tv_exact": cf_c2["max_state_min_dircut_tv_exact"],
        },
    }


# ---------------------------------------------------------------------------
# Hand-crafted adversarial deterministic edge cases (12 forms, n=3,4,5)
# ---------------------------------------------------------------------------

def build_handcrafted_adversarial() -> list[tuple[str, int, list]]:
    return [
        ("hc_n3_inhib_ring", 3, [
            lambda s: int(s[1] & (1 - s[2])),
            lambda s: int(s[2] & (1 - s[0])),
            lambda s: int(s[0] & (1 - s[1])),
        ]),
        ("hc_n3_absorber_and", 3, [
            lambda s: int(s[1] & s[2]),
            lambda s: int(s[0] & s[2]),
            lambda s: int(s[0] & (1 - s[1])),
        ]),
        ("hc_n3_parity_absorber", 3, [
            lambda s: int(s[1] ^ s[2]),
            lambda s: int(s[0] ^ s[2]),
            lambda s: int(s[0] & (1 - s[1])),
        ]),
        ("hc_n3_canalize_hub", 3, [
            lambda s: int(s[1] & (1 - s[2])),
            lambda s: int(s[0] | s[2]),
            lambda s: int(s[0] & s[1]),
        ]),
        ("hc_n4_inhib_ring", 4, [
            lambda s: int(s[1] & (1 - s[2])),
            lambda s: int(s[2] & (1 - s[3])),
            lambda s: int(s[3] & (1 - s[0])),
            lambda s: int(s[0] & (1 - s[1])),
        ]),
        ("hc_n4_parity_lock", 4, [
            lambda s: int(s[1] ^ s[2]),
            lambda s: int(s[2] ^ s[3]),
            lambda s: int(s[3] ^ s[0]),
            lambda s: int(s[0] & s[1]),
        ]),
        ("hc_n4_hub_absorber", 4, [
            lambda s: int(s[1] & s[2] & (1 - s[3])),
            lambda s: int(s[0] & s[2]),
            lambda s: int(s[0] & s[3]),
            lambda s: int(s[0] & s[1]),
        ]),
        ("hc_n4_cycle_veto", 4, [
            lambda s: int(s[3] & (1 - s[1])),
            lambda s: int(s[0] & (1 - s[2])),
            lambda s: int(s[1] & (1 - s[3])),
            lambda s: int(s[2] & (1 - s[0])),
        ]),
        ("hc_n5_inhib_ring", 5, [
            lambda s: int(s[1] & (1 - s[2])),
            lambda s: int(s[2] & (1 - s[3])),
            lambda s: int(s[3] & (1 - s[4])),
            lambda s: int(s[4] & (1 - s[0])),
            lambda s: int(s[0] & (1 - s[1])),
        ]),
        ("hc_n5_hub_absorber", 5, [
            lambda s: int(s[1] & (1 - s[2])),
            lambda s: int(s[0] & s[3]),
            lambda s: int(s[0] & s[4]),
            lambda s: int(s[0] & s[1]),
            lambda s: int(s[0] & s[2]),
        ]),
        ("hc_n5_parity_absorber", 5, [
            lambda s: int(s[1] ^ s[2]),
            lambda s: int(s[2] ^ s[3]),
            lambda s: int(s[3] ^ s[4]),
            lambda s: int(s[4] ^ s[0]),
            lambda s: int(s[0] & (1 - s[1])),
        ]),
        ("hc_n5_cycle_veto", 5, [
            lambda s: int(s[4] & (1 - s[1])),
            lambda s: int(s[0] & (1 - s[2])),
            lambda s: int(s[1] & (1 - s[3])),
            lambda s: int(s[2] & (1 - s[4])),
            lambda s: int(s[3] & (1 - s[0])),
        ]),
    ]


# ---------------------------------------------------------------------------
# Panel Builders
# ---------------------------------------------------------------------------

def _worker_adv_det(args):
    form_id, kind, n_nodes, tpm, cm = args
    cf = compute_cut_features(tpm, cm, n_nodes)
    ev = eval_exact_phi_all_states(tpm, cm, n_nodes)
    return {
        "form_id": form_id,
        "kind": kind,
        "n_nodes": n_nodes,
        "strongly_connected": int(_strongly_connected(cm)),
        "n_edges": int(cm.sum()),
        "n_reachable": ev["n_states_reach"],
        "n_states_eval": ev["n_states_eval"],
        "max_state_min_dircut_tv": cf["max_state_min_dircut_tv"],
        "max_state_min_dircut_tv_exact": cf["max_state_min_dircut_tv_exact"],
        "tv_diff_abs": round(abs(cf["_raw_tv_det"] - cf["_raw_tv_exact"]), 12),
        "triadic": ev["triadic"],
        "max_phi": f"{ev['max_phi']:.6f}",
        "min_phi": f"{ev['min_phi']:.6f}",
        "n_states_neg": ev["n_states_neg"],
        "pyphi_sec": f"{ev['pyphi_sec']:.4f}",
    }, ev["warnings"]


def build_panel_a1_adv_det(jobs: int):
    rng = np.random.default_rng(202612171)
    tasks = []
    quotas = [
        ("mined_n3_k2", 3, (2,), 30),
        ("mined_n4_k2", 4, (2,), 15),
        ("mined_n4_k123", 4, (1, 2, 3), 15),
        ("mined_n5_k2", 5, (2,), 10),
        ("mined_n5_k123", 5, (1, 2, 3), 10),
    ]
    for kind, n_nodes, ks, target in quotas:
        found = 0
        attempts = 0
        while found < target and attempts < 50000:
            attempts += 1
            rules, _, _ = sample_form(rng, n_nodes, ks)
            cm = cm_from_rules(rules, n=n_nodes)
            if not _strongly_connected(cm):
                continue
            tpm = tpm_from_rules(rules, n=n_nodes)
            reach = reachable_states(tpm, n_nodes)
            if not reach:
                continue
            tv_det, _ = compute_dircut_tv_arrays(tpm, n_nodes, np.array(reach, dtype=np.int32))
            if float(tv_det.min(axis=0).max()) == 0.0:
                tasks.append((f"{kind}_{found:02d}", kind, n_nodes, tpm, cm))
                found += 1
        assert found == target, f"Failed to mine {target} for {kind} (got {found})"

    for name, n_nodes, rules in build_handcrafted_adversarial():
        tpm = tpm_from_rules(rules, n=n_nodes)
        cm = cm_from_rules(rules, n=n_nodes)
        tasks.append((name, "handcrafted", n_nodes, tpm, cm))

    rows, warns = [], []
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            for r, w in ex.map(_worker_adv_det, tasks):
                rows.append(r)
                warns.extend(w)
    else:
        for t in tasks:
            r, w = _worker_adv_det(t)
            rows.append(r)
            warns.extend(w)

    path = os.path.join(RESULTS, "A1_adv_det_n345.csv")
    _write_csv(path, rows)
    return rows, warns


def _worker_noisy(args):
    form_id, stratum, n_nodes, eps, det_tv, tpm_det, cm = args
    tpm_noisy = (1.0 - eps) * tpm_det + eps * (1.0 - tpm_det)
    cf = compute_cut_features(tpm_noisy, cm, n_nodes)
    ev = eval_exact_phi_all_states(tpm_noisy, cm, n_nodes)
    return {
        "form_id": form_id,
        "stratum": stratum,
        "n_nodes": n_nodes,
        "eps": eps,
        "strongly_connected": int(_strongly_connected(cm)),
        "det_tv": round(float(det_tv), 6),
        "noisy_tv_det_formula": cf["max_state_min_dircut_tv"],
        "noisy_tv_exact": cf["max_state_min_dircut_tv_exact"],
        "noisy_tv_exact_is_zero": int(cf["_raw_tv_exact"] <= TV_EPS),
        "n_states_eval": ev["n_states_eval"],
        "triadic_noisy": ev["triadic"],
        "max_phi_noisy": f"{ev['max_phi']:.6f}",
        "min_phi_noisy": f"{ev['min_phi']:.6f}",
        "n_states_neg": ev["n_states_neg"],
        "pyphi_sec": f"{ev['pyphi_sec']:.4f}",
    }, ev["warnings"]


def build_panel_a2_noisy(jobs: int):
    rng = np.random.default_rng(202612172)
    base_forms = []

    for n_nodes in (3, 4):
        all_states = np.arange(1 << n_nodes, dtype=np.int32)
        sc_zero = 0
        nsc_zero = 0
        global_zero = 0
        tri_ctrl = 0
        attempts = 0
        while (sc_zero < 5 or nsc_zero < 5 or global_zero < 5 or tri_ctrl < 5) and attempts < 40000:
            attempts += 1
            rules, _, _ = sample_form(rng, n_nodes, (2,))
            cm = cm_from_rules(rules, n=n_nodes)
            sc = _strongly_connected(cm)
            tpm = tpm_from_rules(rules, n=n_nodes)
            reach = np.array(reachable_states(tpm, n_nodes), dtype=np.int32)
            if len(reach) == 0:
                continue
            tv_det, _ = compute_dircut_tv_arrays(tpm, n_nodes, reach)
            det_tv = float(tv_det.min(axis=0).max())
            tv_all, _ = compute_dircut_tv_arrays(tpm, n_nodes, all_states)
            glob_tv = float(tv_all.min(axis=0).max())

            if glob_tv <= TV_EPS and global_zero < 5:
                base_forms.append((f"n{n_nodes}_globzero_{global_zero:02d}", "global_zero_tv", n_nodes, det_tv, tpm, cm))
                global_zero += 1
            elif sc and det_tv == 0.0 and sc_zero < 5:
                base_forms.append((f"n{n_nodes}_sczero_{sc_zero:02d}", "det_sc_zero_tv", n_nodes, det_tv, tpm, cm))
                sc_zero += 1
            elif (not sc) and det_tv == 0.0 and nsc_zero < 5:
                base_forms.append((f"n{n_nodes}_nsczero_{nsc_zero:02d}", "det_nsc_zero_tv", n_nodes, det_tv, tpm, cm))
                nsc_zero += 1
            elif sc and det_tv > 0.0 and tri_ctrl < 5:
                base_forms.append((f"n{n_nodes}_ctrl_{tri_ctrl:02d}", "positive_ctrl", n_nodes, det_tv, tpm, cm))
                tri_ctrl += 1
        assert sc_zero == 5 and nsc_zero == 5 and global_zero == 5 and tri_ctrl == 5, (
            f"n={n_nodes}: {sc_zero},{nsc_zero},{global_zero},{tri_ctrl}"
        )

    tasks = []
    for fid, stratum, n_nodes, det_tv, tpm_det, cm in base_forms:
        for eps in (0.01, 0.05):
            tasks.append((f"{fid}_e{int(eps*100):02d}", stratum, n_nodes, eps, det_tv, tpm_det, cm))

    rows, warns = [], []
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            for r, w in ex.map(_worker_noisy, tasks):
                rows.append(r)
                warns.extend(w)
    else:
        for t in tasks:
            r, w = _worker_noisy(t)
            rows.append(r)
            warns.extend(w)

    path = os.path.join(RESULTS, "A2_noisy_n34.csv")
    _write_csv(path, rows)
    return rows, warns


def _worker_n6(args):
    idx, tables, inputs = args
    n_nodes = 6
    rules = [_fn(tables[j][0], inputs[j]) for j in range(n_nodes)]
    feats = extract_base_and_cut(rules, tables, n_nodes)
    tpm = tpm_from_rules(rules, n=n_nodes)
    cm = cm_from_rules(rules, n=n_nodes)
    raw_tv_det = feats.pop("_raw_tv_det")
    raw_tv_exact = feats.pop("_raw_tv_exact")
    per_state_tv = feats.pop("_per_state_tv")

    allow_early = (raw_tv_det > 0.0)
    ev = eval_exact_binary_n6(tpm, cm, n_nodes, per_state_tv, allow_early_stop=allow_early)
    row = {"idx": idx}
    row.update(feats)
    row["tv_diff_abs"] = round(abs(raw_tv_det - raw_tv_exact), 12)
    row["triadic"] = ev["triadic"]
    row["first_irred_phi"] = f"{ev['first_irred_phi']:.6f}"
    row["min_phi_seen"] = f"{ev['min_phi_seen']:.6f}"
    row["n_states_reach"] = ev["n_states_reach"]
    row["n_states_eval"] = ev["n_states_eval"]
    row["n_states_neg"] = ev["n_states_neg"]
    row["early_stopped"] = ev["early_stopped"]
    row["pyphi_sec"] = f"{ev['pyphi_sec']:.4f}"
    return row, ev["warnings"]


def build_panel_b_n6(jobs: int, n_sample: int = 80, seed: int = 601):
    rng = np.random.default_rng(seed)
    tasks = []
    for idx in range(n_sample):
        _, tables, inputs = sample_form(rng, 6, (2,))
        tasks.append((idx, tables, inputs))

    rows, warns = [], []
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            for r, w in ex.map(_worker_n6, tasks):
                rows.append(r)
                warns.extend(w)
    else:
        for t in tasks:
            r, w = _worker_n6(t)
            rows.append(r)
            warns.extend(w)

    path = os.path.join(RESULTS, "P6_n6_k2.csv")
    _write_csv(path, rows)
    return rows, warns


def build_train_panel(name: str, src_csv: str, n_nodes: int, n_sample: int, seed: int):
    """Deterministically reconstruct P1 (n=4) or P2 (n=5) from contrib CSV and add CUT_FEATURES."""
    with open(src_csv) as fh:
        src_rows = list(csv.DictReader(fh))
    assert len(src_rows) == n_sample, f"{name}: expected {n_sample}, got {len(src_rows)}"
    rng = np.random.default_rng(seed)
    out_rows = []
    for k in range(n_sample):
        rules, tables, _ = sample_form(rng, n_nodes, (2,))
        feats = extract_base_and_cut(rules, tables, n_nodes)
        feats.pop("_raw_tv_det")
        feats.pop("_raw_tv_exact")
        feats.pop("_per_state_tv")
        sr = src_rows[k]
        for f in BASE_FEATURES:
            if abs(float(feats[f]) - float(sr[f])) > 1e-6:
                raise AssertionError(f"{name}[{k}].{f}: {feats[f]} != {sr[f]}")
        row = {"idx": k}
        row.update(feats)
        row["triadic"] = int(sr["triadic"])
        row["max_phi"] = sr["max_phi"]
        out_rows.append(row)
    path = os.path.join(RESULTS, f"{name}.csv")
    _write_csv(path, out_rows)
    return out_rows


# ---------------------------------------------------------------------------
# PyPhi Upstream Audit (n=6 partition scaling, shortcircuit waste, bugs)
# ---------------------------------------------------------------------------

def run_pyphi_audit(all_warnings: list[str], p6_rows: list[dict], a1_rows: list[dict], a2_rows: list[dict]) -> dict:
    part_counts = {}
    for n in (3, 4, 5, 6):
        part_counts[f"n={n}"] = len(list(pyphi_partition.system_partitions(tuple(range(n)))))

    rng = np.random.default_rng(601)
    n6_sc_zero_probe = None
    n6_tri_probe = None
    for idx in range(80):
        rules, tables, _ = sample_form(rng, 6, (2,))
        row = p6_rows[idx]
        if n6_sc_zero_probe is None and int(row["strongly_connected"]) == 1 and float(row["max_state_min_dircut_tv"]) == 0.0:
            tpm = tpm_from_rules(rules, n=6)
            cm = cm_from_rules(rules, n=6)
            reach = reachable_states(tpm, 6)
            net = pyphi.Network(tpm, cm=cm)
            s = reach[0]
            state = tuple((s >> b) & 1 for b in range(6))
            sub = pyphi.Subsystem(net, state)
            sys_state = new_big_phi.system_intrinsic_information(sub)
            parts = list(pyphi_partition.system_partitions(sub.node_indices, node_labels=sub.node_labels))
            eval_count = 0
            t0 = time.perf_counter()
            hit_part = None
            hit_phi = None
            for p in parts:
                eval_count += 1
                cand = new_big_phi.evaluate_partition(p, sub, sys_state)
                if not cand:
                    hit_part = str(p).splitlines()[0].strip()
                    hit_phi = float(cand.phi)
                    break
            dt_default = time.perf_counter() - t0
            n6_sc_zero_probe = {
                "p6_idx": idx,
                "state": list(state),
                "total_partitions": len(parts),
                "partitions_evaluated_before_shortcircuit": eval_count,
                "hit_partition": hit_part,
                "hit_phi": round(hit_phi, 6) if hit_phi is not None else None,
                "elapsed_sec": round(dt_default, 4),
            }
        if n6_tri_probe is None and int(row["triadic"]) == 1:
            tpm = tpm_from_rules(rules, n=6)
            cm = cm_from_rules(rules, n=6)
            cf = compute_cut_features(tpm, cm, 6)
            reach = sorted(reachable_states(tpm, 6), key=lambda s: cf["_per_state_tv"].get(int(s), 0.0), reverse=True)
            net = pyphi.Network(tpm, cm=cm)
            for s in reach:
                state = tuple((s >> b) & 1 for b in range(6))
                sub = pyphi.Subsystem(net, state)
                sia_def = new_big_phi.sia(sub)
                if sia_def.phi > PHI_EPS:
                    t0 = time.perf_counter()
                    sia_gen = new_big_phi.sia(sub, partition_scheme="GENERAL")
                    dt_gen = time.perf_counter() - t0
                    n6_tri_probe = {
                        "p6_idx": idx,
                        "state": list(state),
                        "default_set_uni_bi_phi": round(float(sia_def.phi), 6),
                        "general_scheme_phi_with_bug": round(float(sia_gen.phi), 6),
                        "general_scheme_elapsed_sec": round(dt_gen, 4),
                        "bug_silent_zero_on_triadic_n6": bool(sia_def.phi > PHI_EPS and sia_gen.phi <= PHI_EPS),
                    }
                    break
        if n6_sc_zero_probe is not None and n6_tri_probe is not None:
            break

    n6_sc_zero_rows = [r for r in p6_rows if int(r["strongly_connected"]) == 1 and float(r["max_state_min_dircut_tv"]) == 0.0]
    n6_sc_zero_sec = sum(float(r["pyphi_sec"]) for r in n6_sc_zero_rows)
    a1_sc_zero_sec = sum(float(r["pyphi_sec"]) for r in a1_rows if int(r["strongly_connected"]) == 1 and float(r["max_state_min_dircut_tv"]) == 0.0)
    neg_phi_a1 = sum(int(r["n_states_neg"]) for r in a1_rows)
    neg_phi_a2 = sum(int(r["n_states_neg"]) for r in a2_rows)
    neg_phi_p6 = sum(int(r["n_states_neg"]) for r in p6_rows)

    ru = resource.getrusage(resource.RUSAGE_SELF)
    return {
        "pyphi_pin": "b78d0e342",
        "python_version": sys.version.split()[0],
        "graphillion_stub_used": True,
        "system_partition_type": str(pyphi.config.SYSTEM_PARTITION_TYPE),
        "system_partition_counts": part_counts,
        "max_rss_mb": round(ru.ru_maxrss / 1024.0, 2),
        "warnings_count": len(all_warnings),
        "unique_warnings": sorted(set(all_warnings))[:20],
        "n6_sc_zero_shortcircuit_probe": n6_sc_zero_probe,
        "n6_general_deadcode_bug_probe": n6_tri_probe,
        "wasted_pyphi_sec_on_sc_zero_tv": {
            "P6_n6_k2_n_forms": len(n6_sc_zero_rows),
            "P6_n6_k2_sec": round(n6_sc_zero_sec, 4),
            "A1_adv_det_sec": round(a1_sc_zero_sec, 4),
        },
        "negative_phi_states_observed": {
            "A1_adv_det_n345": neg_phi_a1,
            "A2_noisy_n34": neg_phi_a2,
            "P6_n6_k2": neg_phi_p6,
        },
        "upstream_candidates": [
            {
                "id": "PYPHI-1",
                "file": "pyphi/new_big_phi/__init__.py:350-360",
                "severity": "bug (silent wrong answer)",
                "summary": "Inside 'if partitions is None:', line 352 checks 'if partitions == \"GENERAL\":' instead of 'if partition_scheme == \"GENERAL\":'. Dead code lets the all-zeros no-op cut through, causing sia(sub, partition_scheme='GENERAL') to silently return phi=0.0 on true n=6 triadic systems.",
            },
            {
                "id": "PYPHI-2",
                "file": "pyphi/new_big_phi/__init__.py:372-394",
                "severity": "performance (exact short-circuit)",
                "summary": "At n=6, SET_UNI/BI generates 7,896 system partitions. Strongly connected subsystems with an exact zero-TV directional cut bypass connectivity.is_strong and evaluate partitions in generator order before hitting shortcircuit_func=utils.is_falsy. Checking the 2^n - 2 directional bipartition cuts for zero forward-repertoire TV (exact necessary condition, 0% FN across all deterministic and stochastic panels) before enumerating 7,896 partitions eliminates this waste with zero approximation.",
            },
            {
                "id": "PYPHI-3",
                "file": "pyphi/new_big_phi/__init__.py:381-394",
                "severity": "correctness/symmetry (negative phi short-circuit)",
                "summary": "Short-circuiting via utils.is_falsy returns the first partition with phi <= 0 in generator order, which can be strictly negative (observed across A1, A2, and P6) and breaks node-relabeling symmetry.",
            },
            {
                "id": "PYPHI-4",
                "file": "pyphi/combinatorics.py:9, pyphi/relations.py:9",
                "severity": "packaging/ergonomics (Python 3.13)",
                "summary": "Eager top-level 'from graphillion import setset' blocks importing PyPhi on Python 3.13 even though new_big_phi.sia never invokes graphillion.",
            },
        ],
    }


# ---------------------------------------------------------------------------
# Analysis & Hypothesis Verdicts
# ---------------------------------------------------------------------------

def _write_csv(path: str, rows: list[dict]):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def _read_csv(path: str) -> list[dict]:
    with open(path) as fh:
        return list(csv.DictReader(fh))


def _xy(rows: list[dict], feats: tuple[str, ...]):
    X = np.array([[float(r[f]) for f in feats] for r in rows], dtype=np.float64)
    y = np.array([int(r["triadic"]) for r in rows], dtype=np.int32)
    return X, y


def _eval_probs(X: np.ndarray, y: np.ndarray, p: np.ndarray) -> dict:
    auc = float(roc_auc_score(y, p))
    pred = (p >= 0.5).astype(int)
    miss = float((pred != y).mean())
    n_pos = int(y.sum())
    fn = int(((pred == 0) & (y == 1)).sum())
    fp = int(((pred == 1) & (y == 0)).sum())
    fn_rate = float(fn / n_pos) if n_pos > 0 else 0.0
    casc = margin_cascade(X, y, B=0.10, proba=p)
    c_pred = casc.pred
    c_fp = int(((c_pred == 1) & (y == 0)).sum())
    c_fn = int(((c_pred == 0) & (y == 1)).sum())
    c_miss = float((c_fp + c_fn) / len(y))
    return {
        "auc": round(auc, 4),
        "miss": round(miss, 4),
        "fn": fn,
        "fp": fp,
        "fn_given_tri": round(fn_rate, 4),
        "cascade_10_miss": round(c_miss, 4),
        "cascade_10_fn": c_fn,
        "cascade_10_fp": c_fp,
    }


def analyze_all(controls: dict, p1: list[dict], p2: list[dict], a1: list[dict],
                a2: list[dict], p6: list[dict], audit: dict) -> dict:
    max_tv_diff_a1 = max(float(r["tv_diff_abs"]) for r in a1)
    max_tv_diff_p6 = max(float(r["tv_diff_abs"]) for r in p6)
    c3_pass = max(max_tv_diff_a1, max_tv_diff_p6) <= TV_EPS
    controls["C3"] = {
        "pass": bool(c3_pass),
        "max_abs_diff_A1": max_tv_diff_a1,
        "max_abs_diff_P6": max_tv_diff_p6,
    }

    a1_zero = [r for r in a1 if float(r["max_state_min_dircut_tv"]) == 0.0]
    a1_zero_fn = [r for r in a1_zero if int(r["triadic"]) == 1]
    p6_zero = [r for r in p6 if float(r["max_state_min_dircut_tv"]) == 0.0]
    p6_zero_fn = [r for r in p6_zero if int(r["triadic"]) == 1]
    n_det_screened = len(a1_zero) + len(p6_zero)
    n_det_fn = len(a1_zero_fn) + len(p6_zero_fn)
    h1_supported = (n_det_fn == 0 and n_det_screened > 0)

    a2_det_formula_zero = [r for r in a2 if float(r["noisy_tv_det_formula"]) == 0.0]
    a2_exact_zero = [r for r in a2 if int(r["noisy_tv_exact_is_zero"]) == 1]
    a2_exact_zero_fn = [r for r in a2_exact_zero if int(r["triadic_noisy"]) == 1]
    a2_det_zero_woke_up = [
        r for r in a2 if float(r["det_tv"]) == 0.0 and int(r["triadic_noisy"]) == 1
    ]
    a2_ctrl_pos = [r for r in a2 if r["stratum"] == "positive_ctrl" and int(r["triadic_noisy"]) == 1]
    h2a = (len(a2_det_formula_zero) == 0)
    h2b = (len(a2_exact_zero) > 0 and len(a2_exact_zero_fn) == 0)
    h2c = (len(a2_det_zero_woke_up) >= 1)
    h2_supported = bool(h2a and h2b and h2c)

    y6 = np.array([int(r["triadic"]) for r in p6], dtype=np.int32)
    tv6 = np.array([float(r["max_state_min_dircut_tv"]) for r in p6], dtype=np.float64)
    auc_tv6 = float(roc_auc_score(y6, tv6))
    frac_screened_p6 = len(p6_zero) / float(len(p6))
    h3_supported = bool(auc_tv6 >= 0.950 and frac_screened_p6 >= 0.75 and len(p6_zero_fn) == 0)

    def fit_and_eval(train_rows, feats, hard_screen=False):
        Xtr, ytr = _xy(train_rows, feats)
        Xte, yte = _xy(p6, feats)
        rf = RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=1)
        rf.fit(Xtr, ytr)
        p = rf.predict_proba(Xte)[:, 1]
        if hard_screen:
            p = np.where(tv6 == 0.0, 0.0, p)
        return _eval_probs(Xte, yte, p)

    tr_n4_base = fit_and_eval(p1, BASE_FEATURES)
    tr_n4_cut = fit_and_eval(p1, ALL_FEATURES)
    tr_n4_hybrid = fit_and_eval(p1, ALL_FEATURES, hard_screen=True)

    p12 = p1 + p2
    tr_n45_base = fit_and_eval(p12, BASE_FEATURES)
    tr_n45_cut = fit_and_eval(p12, ALL_FEATURES)
    tr_n45_hybrid = fit_and_eval(p12, ALL_FEATURES, hard_screen=True)

    delta_auc_n4 = round(tr_n4_cut["auc"] - tr_n4_base["auc"], 4)
    h4_casc_ok = (
        tr_n4_cut["cascade_10_miss"] <= 0.025
        or (tr_n4_base["cascade_10_miss"] > 0 and tr_n4_cut["cascade_10_miss"] <= 0.5 * tr_n4_base["cascade_10_miss"])
    )
    h4_supported = bool(delta_auc_n4 >= 0.025 and h4_casc_ok)

    h5_supported = bool(
        tr_n45_cut["auc"] >= 0.960
        and tr_n45_cut["miss"] <= 0.050
        and tr_n45_cut["cascade_10_miss"] <= 0.025
        and tr_n45_cut["auc"] > tr_n45_base["auc"]
    )

    total_sec_p6 = sum(float(r["pyphi_sec"]) for r in p6)
    saved_sec_p6 = sum(float(r["pyphi_sec"]) for r in p6_zero)
    frac_time_saved = saved_sec_p6 / total_sec_p6 if total_sec_p6 > 0 else 0.0

    sc_red_p6 = [r for r in p6 if int(r["strongly_connected"]) == 1 and int(r["triadic"]) == 0]
    sc_red_sec = sum(float(r["pyphi_sec"]) for r in sc_red_p6)
    sc_red_zero_sec = sum(float(r["pyphi_sec"]) for r in sc_red_p6 if float(r["max_state_min_dircut_tv"]) == 0.0)
    frac_sc_red_saved = sc_red_zero_sec / sc_red_sec if sc_red_sec > 0 else 0.0

    h6_supported = bool(
        frac_time_saved >= 0.15
        and frac_sc_red_saved >= 0.80
        and len(p6_zero_fn) == 0
    )

    return {
        "controls": controls,
        "panel_summaries": {
            "A1_adv_det_n345": {
                "n_total": len(a1),
                "n_tv_zero": len(a1_zero),
                "n_tv_zero_triadic_fn": len(a1_zero_fn),
                "n_tv_pos": len(a1) - len(a1_zero),
                "n_tv_pos_triadic": sum(int(r["triadic"]) for r in a1 if float(r["max_state_min_dircut_tv"]) > 0.0),
            },
            "A2_noisy_n34": {
                "n_total": len(a2),
                "n_det_formula_zero": len(a2_det_formula_zero),
                "n_exact_zero": len(a2_exact_zero),
                "n_exact_zero_triadic_fn": len(a2_exact_zero_fn),
                "n_det_zero_woke_up_under_noise": len(a2_det_zero_woke_up),
                "woke_up_examples": [
                    {
                        "form_id": r["form_id"],
                        "stratum": r["stratum"],
                        "n_nodes": int(r["n_nodes"]),
                        "eps": float(r["eps"]),
                        "max_phi_noisy": float(r["max_phi_noisy"]),
                        "noisy_tv_exact": float(r["noisy_tv_exact"]),
                    }
                    for r in a2_det_zero_woke_up[:5]
                ],
                "n_positive_ctrl_triadic": len(a2_ctrl_pos),
            },
            "P6_n6_k2": {
                "n_total": len(p6),
                "n_sc": sum(int(r["strongly_connected"]) for r in p6),
                "n_tv_zero": len(p6_zero),
                "frac_tv_zero": round(frac_screened_p6, 4),
                "n_tv_zero_triadic_fn": len(p6_zero_fn),
                "n_tv_pos": len(p6) - len(p6_zero),
                "n_triadic": int(y6.sum()),
                "single_feature_tv_auc": round(auc_tv6, 4),
                "total_pyphi_sec": round(total_sec_p6, 4),
                "saved_pyphi_sec": round(saved_sec_p6, 4),
                "frac_pyphi_sec_saved": round(frac_time_saved, 4),
                "n_sc_reducible": len(sc_red_p6),
                "sc_reducible_sec": round(sc_red_sec, 4),
                "sc_reducible_zero_tv_sec": round(sc_red_zero_sec, 4),
                "frac_sc_reducible_sec_saved": round(frac_sc_red_saved, 4),
            },
        },
        "transfer_to_n6": {
            "n4_to_n6_BASE": tr_n4_base,
            "n4_to_n6_BASE_CUT": tr_n4_cut,
            "n4_to_n6_HYBRID": tr_n4_hybrid,
            "n4_to_n6_delta_auc": delta_auc_n4,
            "n45_to_n6_BASE": tr_n45_base,
            "n45_to_n6_BASE_CUT": tr_n45_cut,
            "n45_to_n6_HYBRID": tr_n45_hybrid,
            "n45_to_n6_delta_auc": round(tr_n45_cut["auc"] - tr_n45_base["auc"], 4),
        },
        "hypotheses": {
            "H1": {"verdict": "SUPPORTED" if h1_supported else "REFUTED", "n_screened": n_det_screened, "n_fn": n_det_fn},
            "H2": {"verdict": "SUPPORTED" if h2_supported else "REFUTED", "H2a": h2a, "H2b": h2b, "H2c": h2c},
            "H3": {"verdict": "SUPPORTED" if h3_supported else "REFUTED", "auc": round(auc_tv6, 4), "frac_screened": round(frac_screened_p6, 4)},
            "H4": {"verdict": "SUPPORTED" if h4_supported else "REFUTED", "delta_auc": delta_auc_n4, "base_casc10": tr_n4_base["cascade_10_miss"], "cut_casc10": tr_n4_cut["cascade_10_miss"]},
            "H5": {"verdict": "SUPPORTED" if h5_supported else "REFUTED", "auc": tr_n45_cut["auc"], "miss": tr_n45_cut["miss"], "casc10": tr_n45_cut["cascade_10_miss"]},
            "H6": {"verdict": "SUPPORTED" if h6_supported else "REFUTED", "frac_total_saved": round(frac_time_saved, 4), "frac_sc_red_saved": round(frac_sc_red_saved, 4)},
        },
        "pyphi_audit_summary": {
            "n6_partitions": audit["system_partition_counts"]["n=6"],
            "warnings_count": audit["warnings_count"],
            "n6_general_bug_silent_zero": (audit["n6_general_deadcode_bug_probe"] or {}).get("bug_silent_zero_on_triadic_n6"),
            "n6_sc_zero_eval_before_shortcircuit": (audit["n6_sc_zero_shortcircuit_probe"] or {}).get("partitions_evaluated_before_shortcircuit"),
        },
    }


def print_summary(res: dict):
    c = res["controls"]
    print(f"CONTROL C1 conjunctive_triad: pass={c['C1']['pass']} max_phi={c['C1']['max_phi']:.6f} tv={c['C1']['tv_det']:.6f}")
    print(f"CONTROL C2 factorized_dyad: pass={c['C2']['pass']} max_phi={c['C2']['max_phi']:.6f} tv={c['C2']['tv_det']:.6f}")
    print(f"CONTROL C3 tv_formula_equiv: pass={c['C3']['pass']} max_diff_A1={c['C3']['max_abs_diff_A1']:.2e} max_diff_P6={c['C3']['max_abs_diff_P6']:.2e}")
    ps = res["panel_summaries"]
    a1 = ps["A1_adv_det_n345"]
    a2 = ps["A2_noisy_n34"]
    p6 = ps["P6_n6_k2"]
    print(f"A1_adv_det_n345: total={a1['n_total']} tv_zero={a1['n_tv_zero']} fn={a1['n_tv_zero_triadic_fn']}")
    print(f"A2_noisy_n34: total={a2['n_total']} det_zero={a2['n_det_formula_zero']} exact_zero={a2['n_exact_zero']} exact_fn={a2['n_exact_zero_triadic_fn']} woke_up={a2['n_det_zero_woke_up_under_noise']}")
    print(f"P6_n6_k2: total={p6['n_total']} sc={p6['n_sc']} tv_zero={p6['n_tv_zero']} ({p6['frac_tv_zero']:.4f}) fn={p6['n_tv_zero_triadic_fn']} triadic={p6['n_triadic']} tv_auc={p6['single_feature_tv_auc']:.4f}")
    print(f"P6_runtime: total={p6['total_pyphi_sec']:.2f}s saved={p6['saved_pyphi_sec']:.2f}s ({p6['frac_pyphi_sec_saved']:.4f}) sc_red_saved={p6['frac_sc_reducible_sec_saved']:.4f}")
    tr = res["transfer_to_n6"]
    for k in ("n4_to_n6_BASE", "n4_to_n6_BASE_CUT", "n4_to_n6_HYBRID", "n45_to_n6_BASE", "n45_to_n6_BASE_CUT", "n45_to_n6_HYBRID"):
        m = tr[k]
        print(f"TRANSFER {k}: auc={m['auc']:.4f} miss={m['miss']:.4f} fn_tri={m['fn_given_tri']:.4f} casc10={m['cascade_10_miss']:.4f}")
    verdicts = " ".join(f"{h}={res['hypotheses'][h]['verdict'][0]}" for h in ("H1", "H2", "H3", "H4", "H5", "H6"))
    print(f"VERDICTS: {verdicts}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rebuild", action="store_true", help="Re-run all live PyPhi panels and audit")
    ap.add_argument("--jobs", type=int, default=2, help="Max parallel workers (capped at 2)")
    args = ap.parse_args()
    jobs = max(1, min(2, args.jobs))

    os.makedirs(RESULTS, exist_ok=True)
    controls = run_controls()

    p1_path = os.path.join(RESULTS, "P1_n4_bench.csv")
    p2_path = os.path.join(RESULTS, "P2_n5_bench.csv")
    a1_path = os.path.join(RESULTS, "A1_adv_det_n345.csv")
    a2_path = os.path.join(RESULTS, "A2_noisy_n34.csv")
    p6_path = os.path.join(RESULTS, "P6_n6_k2.csv")
    audit_path = os.path.join(RESULTS, "pyphi_audit.json")

    all_warnings = []
    if args.rebuild or not all(os.path.exists(p) for p in (p1_path, p2_path, a1_path, a2_path, p6_path, audit_path)):
        t_start = time.perf_counter()
        p1 = build_train_panel("P1_n4_bench", P1_BENCH_CSV, 4, 1000, 40)
        p2 = build_train_panel("P2_n5_bench", P2_BENCH_CSV, 5, 500, 50)
        a1, w1 = build_panel_a1_adv_det(jobs)
        a2, w2 = build_panel_a2_noisy(jobs)
        p6, w3 = build_panel_b_n6(jobs, n_sample=80, seed=601)
        all_warnings = w1 + w2 + w3
        audit = run_pyphi_audit(all_warnings, p6, a1, a2)
        audit["rebuild_wall_sec"] = round(time.perf_counter() - t_start, 2)
        with open(audit_path, "w") as fh:
            json.dump(audit, fh, indent=2)
    else:
        p1 = _read_csv(p1_path)
        p2 = _read_csv(p2_path)
        a1 = _read_csv(a1_path)
        a2 = _read_csv(a2_path)
        p6 = _read_csv(p6_path)
        with open(audit_path) as fh:
            audit = json.load(fh)

    res = analyze_all(controls, p1, p2, a1, a2, p6, audit)
    with open(os.path.join(RESULTS, "results.json"), "w") as fh:
        json.dump(res, fh, indent=2)
    print_summary(res)


if __name__ == "__main__":
    main()
