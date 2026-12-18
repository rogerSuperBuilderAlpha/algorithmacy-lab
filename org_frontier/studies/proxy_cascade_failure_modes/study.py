"""O06 — Proxy & Cascade Failure Modes and Cut-Aware Structural Rescue.

Characterizes exact FP/FN failure modes of Probe-131 cheap features and the
B=10% margin cascade across unconstrained n=4 (N=1000) and n=5 (N=500) panels
plus three fresh held-out / out-of-family exact IIT-4.0 panels (700 new forms),
and tests 8 zero-PyPhi directional-cut structural features.

Hypotheses H1–H6 pre-committed in hypotheses.md before running.

Run:
    python org_frontier/studies/proxy_cascade_failure_modes/study.py
    python org_frontier/studies/proxy_cascade_failure_modes/study.py --rebuild --jobs 2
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
from scipy.stats import fisher_exact
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import cross_val_predict

from foundations.proxy_audit.exact_phi import reachable_states
from org_frontier.cascade import margin_cascade
from org_frontier.classifier.classifier import classify_rules, cm_from_rules, tpm_from_rules
from org_frontier.multiparty.run import _fn, _rand_table
from org_frontier.studies.holistic_residual_n4.analyze_residual_n4 import (
    FEATURES as BASE_FEATURES,
    _dynamics,
    _strongly_connected,
    node_synergy,
)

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

PANEL_SPECS = {
    "P1_n4_bench": {"n_nodes": 4, "n_sample": 1000, "seed": 40, "ks": (2,), "source": P1_BENCH_CSV},
    "P2_n5_bench": {"n_nodes": 5, "n_sample": 500, "seed": 50, "ks": (2,), "source": P2_BENCH_CSV},
    "P3_n4_k2_holdout": {"n_nodes": 4, "n_sample": 300, "seed": 401, "ks": (2,), "source": None},
    "P4_n4_k123_oof": {"n_nodes": 4, "n_sample": 250, "seed": 402, "ks": (1, 2, 3), "source": None},
    "P5_n5_k2_holdout": {"n_nodes": 5, "n_sample": 150, "seed": 501, "ks": (2,), "source": None},
}


# ---------------------------------------------------------------------------
# Form sampling (matches holistic_residual_n4/n5_unconstrained for ks=(2,))
# ---------------------------------------------------------------------------

def sample_form(rng: np.random.Generator, n_nodes: int, ks: tuple[int, ...]):
    """Sample a random Boolean coordination form."""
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
# Zero-PyPhi Cut-Aware Structural Features
# ---------------------------------------------------------------------------

def _entropy_from_counts(counts: np.ndarray) -> float:
    total = counts.sum()
    if total <= 0:
        return 0.0
    p = counts[counts > 0] / float(total)
    return float(-np.sum(p * np.log2(p)))


def _subset_mi(states_in: np.ndarray, states_out: np.ndarray, mask: int, n_nodes: int) -> float:
    """Exact I(U_t; U_{t+1}) under uniform S_t for node subset bitmask."""
    bits = [i for i in range(n_nodes) if (mask >> i) & 1]
    k = len(bits)
    # Extract compact integer index in [0, 2^k)
    u_in = np.zeros(len(states_in), dtype=np.int32)
    u_out = np.zeros(len(states_out), dtype=np.int32)
    for pos, b in enumerate(bits):
        u_in |= ((states_in >> b) & 1) << pos
        u_out |= ((states_out >> b) & 1) << pos
    size = 1 << k
    h_out = _entropy_from_counts(np.bincount(u_out, minlength=size))
    # H(U_{t+1} | U_t)
    joint = u_in * size + u_out
    joint_counts = np.bincount(joint, minlength=size * size).reshape(size, size)
    in_counts = joint_counts.sum(axis=1)
    total = float(len(states_in))
    h_cond = 0.0
    for r in range(size):
        if in_counts[r] > 0:
            h_cond += (in_counts[r] / total) * _entropy_from_counts(joint_counts[r])
    return h_out - h_cond


def compute_cut_features(tpm: np.ndarray, cm: np.ndarray, n_nodes: int) -> dict[str, float]:
    """Compute the 8 zero-PyPhi directional-cut structural features."""
    n_states = 1 << n_nodes
    tpm_int = (tpm >= 0.5).astype(np.int32)
    reach = reachable_states(tpm, n_nodes)
    reach_arr = np.array(reach, dtype=np.int32) if reach else np.array([], dtype=np.int32)

    # 1 & 2: directed min-cut and count of min-cuts across unordered bipartitions
    min_cut = n_nodes * n_nodes + 1
    cut_vals = []
    full_mask = (1 << n_nodes) - 1
    for mask_a in range(1, 1 << (n_nodes - 1)):
        # Node n_nodes-1 is always in B so each unordered bipartition is visited once
        a_idx = [i for i in range(n_nodes) if (mask_a >> i) & 1]
        b_idx = [i for i in range(n_nodes) if not ((mask_a >> i) & 1)]
        e_ab = int(cm[np.ix_(a_idx, b_idx)].sum())
        e_ba = int(cm[np.ix_(b_idx, a_idx)].sum())
        c = min(e_ab, e_ba)
        cut_vals.append(c)
        if c < min_cut:
            min_cut = c
    n_min_cuts = sum(1 for c in cut_vals if c == min_cut)

    # 3, 4, 5: reachable-state active nodes, effective connectivity, local Jacobian SC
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

    # 6 & 7: directional cut TV distance across all 2^n - 2 ordered cuts A -/-> B
    if len(reach_arr) == 0:
        min_dircut_tv_mean = 0.0
        max_state_min_dircut_tv = 0.0
    else:
        all_states = np.arange(n_states, dtype=np.int32)
        tv_matrix = np.zeros((n_states - 2, len(reach_arr)), dtype=np.float64)
        row_idx = 0
        for mask_a in range(1, full_mask):
            mask_b = full_mask ^ mask_a
            b_idx = [j for j in range(n_nodes) if (mask_b >> j) & 1]
            # Group states by their B-bits: s_b = s & mask_b
            # For each s in reach_arr, average tpm[u, j] over all u with (u & mask_b) == (s & mask_b)
            # Precompute mean tpm per distinct s_b value
            b_keys_all = all_states & mask_b
            b_keys_reach = reach_arr & mask_b
            # Compute p_cut(S' = s' | s) = prod_{j in B} P_cut(X'_j = s'_j | s_B)
            p_match = np.ones(len(reach_arr), dtype=np.float64)
            # Unique b keys present in reach
            uniq_b = np.unique(b_keys_reach)
            # Map each uniq_b to its mean over A
            b_to_mean = {}
            for bk in uniq_b:
                sel = (b_keys_all == bk)
                b_to_mean[int(bk)] = tpm[sel][:, b_idx].mean(axis=0)
            for idx_r, s in enumerate(reach_arr):
                p_on = b_to_mean[int(b_keys_reach[idx_r])]
                target = tpm_int[s, b_idx]
                p_j = np.where(target == 1, p_on, 1.0 - p_on)
                p_match[idx_r] = float(np.prod(p_j))
            tv_matrix[row_idx, :] = 1.0 - p_match
            row_idx += 1
        min_dircut_tv_mean = float(tv_matrix.mean(axis=1).min())
        max_state_min_dircut_tv = float(tv_matrix.min(axis=0).max())

    # 8: exact deterministic TPM min-bipartition whole-minus-sum MI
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
# Worker for parallel exact IIT-4.0 panel building
# ---------------------------------------------------------------------------

def _eval_one_form(args):
    idx, n_nodes, tables, inputs = args
    labels = tuple("ABCDE"[:n_nodes])
    rules = [_fn(tables[j][0], inputs[j]) for j in range(n_nodes)]
    feats = extract_base_and_cut(rules, tables, n_nodes)
    t0 = time.perf_counter()
    warn_msgs = []
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        v = classify_rules(rules, labels=labels)
        for wi in w:
            warn_msgs.append(f"{wi.category.__name__}: {wi.message}")
    dt = time.perf_counter() - t0
    row = {"idx": idx}
    row.update(feats)
    row["triadic"] = int(v.structure == "triadic")
    row["max_phi"] = f"{v.max_phi:.6f}"
    row["n_states_eval"] = int(v.n_states_evaluated)
    row["n_states_irred"] = int(v.n_states_irreducible)
    row["pyphi_sec"] = f"{dt:.4f}"
    return row, warn_msgs


def panel_csv_path(name: str) -> str:
    return os.path.join(RESULTS, f"{name}.csv")


def build_benchmark_enriched(name: str, spec: dict):
    """Reconstruct benchmark panel deterministically, verify 100% against source CSV, add CUT_FEATURES."""
    with open(spec["source"]) as fh:
        src_rows = list(csv.DictReader(fh))
    assert len(src_rows) == spec["n_sample"], f"{name}: len mismatch"
    rng = np.random.default_rng(spec["seed"])
    out_rows = []
    for k in range(spec["n_sample"]):
        rules, tables, _ = sample_form(rng, spec["n_nodes"], spec["ks"])
        feats = extract_base_and_cut(rules, tables, spec["n_nodes"])
        sr = src_rows[k]
        for f in BASE_FEATURES:
            got = float(feats[f])
            exp = float(sr[f])
            if abs(got - exp) > 1e-6:
                raise RuntimeError(f"{name} idx={k} feature {f} mismatch: got {got}, exp {exp}")
        row = {"idx": k}
        row.update(feats)
        row["triadic"] = int(sr["triadic"])
        row["max_phi"] = sr["max_phi"]
        out_rows.append(row)
    os.makedirs(RESULTS, exist_ok=True)
    out_path = panel_csv_path(name)
    with open(out_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)
    return out_rows


def build_fresh_panel(name: str, spec: dict, jobs: int = 2):
    """Sample fresh forms and compute exact IIT-4.0 Φ with PyPhi."""
    os.makedirs(RESULTS, exist_ok=True)
    rng = np.random.default_rng(spec["seed"])
    tasks = []
    for k in range(spec["n_sample"]):
        _, tables, inputs = sample_form(rng, spec["n_nodes"], spec["ks"])
        tasks.append((k, spec["n_nodes"], tables, inputs))
    t0 = time.time()
    print(f"BUILD FRESH PANEL {name}: n={spec['n_nodes']} ks={spec['ks']} N={spec['n_sample']} seed={spec['seed']} jobs={jobs}", flush=True)
    rows = []
    all_warnings = []
    if jobs <= 1:
        for task in tasks:
            r, wm = _eval_one_form(task)
            rows.append(r)
            all_warnings.extend(wm)
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            for i, (r, wm) in enumerate(ex.map(_eval_one_form, tasks), 1):
                rows.append(r)
                all_warnings.extend(wm)
                if i % 50 == 0 or i == len(tasks):
                    tri_so_far = sum(x["triadic"] for x in rows)
                    print(f"  {name}: {i}/{len(tasks)} ({time.time() - t0:.1f}s) tri={tri_so_far} ({100*tri_so_far/i:.1f}%)", flush=True)
    rows.sort(key=lambda r: int(r["idx"]))
    out_path = panel_csv_path(name)
    with open(out_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"  wrote {out_path} ({time.time() - t0:.1f}s, warnings={len(all_warnings)})", flush=True)
    return rows, all_warnings


def load_panel(name: str) -> list[dict]:
    with open(panel_csv_path(name)) as fh:
        return list(csv.DictReader(fh))


# ---------------------------------------------------------------------------
# Instrument control
# ---------------------------------------------------------------------------

def instrument_control(panels: dict[str, list[dict]]):
    print("INSTRUMENT CONTROL")
    print("-" * 72)
    conj = [lambda x: x[1], lambda x: x[0] & x[2], lambda x: x[1]]
    v3 = classify_rules(conj, labels=("W", "S", "C"))
    ok3 = v3.structure == "triadic" and abs(v3.max_phi - 2.0) < 1e-6
    print(f"  C1 n=3 conjunctive triad: {v3.structure} phi={v3.max_phi:.6f} {'PASS' if ok3 else 'FAIL'}")

    # Spot-check first form of P3 and P4 live with PyPhi against saved CSV
    spot_ok = True
    for pname in ("P3_n4_k2_holdout", "P4_n4_k123_oof"):
        spec = PANEL_SPECS[pname]
        rng = np.random.default_rng(spec["seed"])
        rules, tables, _ = sample_form(rng, spec["n_nodes"], spec["ks"])
        v = classify_rules(rules, labels=tuple("ABCDE"[:spec["n_nodes"]]))
        saved = panels[pname][0]
        ok = (int(v.structure == "triadic") == int(saved["triadic"])) and abs(v.max_phi - float(saved["max_phi"])) < 1e-5
        spot_ok = spot_ok and ok
        print(f"  C2 live spot-check {pname}[0]: {v.structure} phi={v.max_phi:.6f} vs saved={saved['max_phi']} {'PASS' if ok else 'FAIL'}")

    if not (ok3 and spot_ok):
        raise SystemExit("ABORT: instrument control failed")
    print("  instrument control: PASS")
    print()


# ---------------------------------------------------------------------------
# Evaluation helpers
# ---------------------------------------------------------------------------

def xy_from_rows(rows: list[dict], features: tuple[str, ...]):
    X = np.array([[float(r[f]) for f in features] for r in rows], dtype=np.float64)
    y = np.array([int(r["triadic"]) for r in rows], dtype=int)
    return X, y


def eval_oof(rows: list[dict], features: tuple[str, ...], B: float = 0.10):
    X, y = xy_from_rows(rows, features)
    clf = RandomForestClassifier(n_estimators=400, random_state=0, n_jobs=1)
    proba = cross_val_predict(clf, X, y, cv=5, method="predict_proba")[:, 1]
    pred = (proba >= 0.5).astype(int)
    n = len(y)
    n_tri = int(y.sum())
    n_dya = n - n_tri
    fp = int(((pred == 1) & (y == 0)).sum())
    fn = int(((pred == 0) & (y == 1)).sum())
    miss = fp + fn
    auc = float(roc_auc_score(y, proba))

    casc = margin_cascade(X, y, B=B, proba=proba)
    c_pred = casc.pred
    c_fp = int(((c_pred == 1) & (y == 0)).sum())
    c_fn = int(((c_pred == 0) & (y == 1)).sum())
    c_miss = c_fp + c_fn
    return {
        "n": n, "n_tri": n_tri, "n_dya": n_dya,
        "miss": miss, "miss_rate": miss / n,
        "fp": fp, "fp_rate": fp / n_dya if n_dya else 0.0,
        "fn": fn, "fn_rate": fn / n_tri if n_tri else 0.0,
        "auc": auc,
        "casc_exact": int(casc.call_mask.sum()),
        "casc_miss": c_miss, "casc_miss_rate": c_miss / n,
        "casc_fp": c_fp, "casc_fp_rate": c_fp / n_dya if n_dya else 0.0,
        "casc_fn": c_fn, "casc_fn_rate": c_fn / n_tri if n_tri else 0.0,
        "proba": proba, "pred": pred, "casc_pred": c_pred, "call_mask": casc.call_mask,
    }


def eval_transfer(train_rows: list[dict], test_rows: list[dict], features: tuple[str, ...], B: float = 0.10):
    X_tr, y_tr = xy_from_rows(train_rows, features)
    X_te, y_te = xy_from_rows(test_rows, features)
    clf = RandomForestClassifier(n_estimators=400, random_state=0, n_jobs=1)
    clf.fit(X_tr, y_tr)
    proba = clf.predict_proba(X_te)[:, 1]
    pred = (proba >= 0.5).astype(int)
    n = len(y_te)
    n_tri = int(y_te.sum())
    n_dya = n - n_tri
    fp = int(((pred == 1) & (y_te == 0)).sum())
    fn = int(((pred == 0) & (y_te == 1)).sum())
    miss = fp + fn
    auc = float(roc_auc_score(y_te, proba))

    casc = margin_cascade(X_te, y_te, B=B, proba=proba)
    c_pred = casc.pred
    c_fp = int(((c_pred == 1) & (y_te == 0)).sum())
    c_fn = int(((c_pred == 0) & (y_te == 1)).sum())
    c_miss = c_fp + c_fn
    return {
        "n": n, "n_tri": n_tri, "n_dya": n_dya,
        "miss": miss, "miss_rate": miss / n,
        "fp": fp, "fp_rate": fp / n_dya if n_dya else 0.0,
        "fn": fn, "fn_rate": fn / n_tri if n_tri else 0.0,
        "auc": auc,
        "casc_exact": int(casc.call_mask.sum()),
        "casc_miss": c_miss, "casc_miss_rate": c_miss / n,
        "casc_fp": c_fp, "casc_fp_rate": c_fp / n_dya if n_dya else 0.0,
        "casc_fn": c_fn, "casc_fn_rate": c_fn / n_tri if n_tri else 0.0,
        "proba": proba, "pred": pred, "casc_pred": c_pred,
    }


def anatomy_block(rows: list[dict], res: dict, label: str):
    y = np.array([int(r["triadic"]) for r in rows])
    pred = res["pred"]
    c_pred = res["casc_pred"]
    dmc = np.array([int(r["dir_min_cut"]) for r in rows])
    eff_sc = np.array([int(r["eff_sc_reach"]) for r in rows])
    sc = np.array([int(r["strongly_connected"]) for r in rows])
    act = np.array([int(r["n_active_reach"]) for r in rows])
    tv_max = np.array([float(r["max_state_min_dircut_tv"]) for r in rows])
    n_nodes = max(act.max(), 4)

    fp_mask = (pred == 1) & (y == 0)
    tp_mask = (pred == 1) & (y == 1)
    fn_mask = (pred == 0) & (y == 1)
    tn_mask = (pred == 0) & (y == 0)

    c_fp_mask = (c_pred == 1) & (y == 0)
    c_fn_mask = (c_pred == 0) & (y == 1)

    bottleneck_or_disc = (dmc == 1) | (eff_sc == 0)
    fp_hit = int(bottleneck_or_disc[fp_mask].sum())
    fp_n = int(fp_mask.sum())
    tp_hit = int(bottleneck_or_disc[tp_mask].sum())
    tp_n = int(tp_mask.sum())
    _, pval = fisher_exact([[fp_hit, fp_n - fp_hit], [tp_hit, tp_n - tp_hit]], alternative="greater")

    print(f"FAILURE-MODE ANATOMY — {label}")
    print("-" * 72)
    print(f"  Pre-cascade FP={fp_n}, TP={tp_n}, FN={int(fn_mask.sum())}, TN={int(tn_mask.sum())}")
    print(f"  FP (dir_min_cut==1 or eff_sc_reach==0): {fp_hit}/{fp_n} = {100*fp_hit/max(fp_n,1):.1f}% vs TP {tp_hit}/{tp_n} = {100*tp_hit/max(tp_n,1):.1f}% (Fisher p={pval:.3e})")
    for name, m in [("FP_pre", fp_mask), ("TP_pre", tp_mask), ("FN_pre", fn_mask), ("FP_casc10", c_fp_mask), ("FN_casc10", c_fn_mask)]:
        cnt = int(m.sum())
        if cnt == 0:
            print(f"    {name:10s} n=0")
            continue
        print(
            f"    {name:10s} n={cnt:3d}  sc=1:{int(sc[m].sum()):3d}  "
            f"dmc=1:{int((dmc[m]==1).sum()):3d}  eff_sc=0:{int((eff_sc[m]==0).sum()):3d}  "
            f"frozen:{int((act[m]<n_nodes).sum()):3d}  tv_max_mean={tv_max[m].mean():.3f}"
        )
    print()
    return {
        "fp_hit": fp_hit, "fp_n": fp_n, "fp_rate": fp_hit / max(fp_n, 1),
        "tp_hit": tp_hit, "tp_n": tp_n, "tp_rate": tp_hit / max(tp_n, 1),
        "fisher_p": float(pval),
        "fp_eff_sc0": int((eff_sc[fp_mask] == 0).sum()),
        "fp_dmc1": int((dmc[fp_mask] == 1).sum()),
        "fn_n": int(fn_mask.sum()),
        "fn_dmc1": int((dmc[fn_mask] == 1).sum()),
        "fn_eff_sc0": int((eff_sc[fn_mask] == 0).sum()),
        "casc_fp_n": int(c_fp_mask.sum()),
        "casc_fn_n": int(c_fn_mask.sum()),
    }


def run_analysis(panels: dict[str, list[dict]]):
    summary = {}

    # 1. In-panel 5-fold CV for all 5 panels (BASE vs BASE+CUT)
    print("IN-PANEL 5-FOLD CV & B=10% MARGIN CASCADE (BASE vs BASE+CUT)")
    print("-" * 72)
    inpanel = {}
    for pname in PANEL_SPECS:
        rows = panels[pname]
        r_base = eval_oof(rows, tuple(BASE_FEATURES))
        r_cut = eval_oof(rows, ALL_FEATURES)
        inpanel[pname] = {"base": r_base, "cut": r_cut}
        print(
            f"  {pname:18s} N={r_base['n']:4d} tri={r_base['n_tri']:3d} ({100*r_base['n_tri']/r_base['n']:4.1f}%) | "
            f"BASE miss={100*r_base['miss_rate']:4.1f}% FN|tri={100*r_base['fn_rate']:4.1f}% AUC={r_base['auc']:.4f} casc10={100*r_base['casc_miss_rate']:4.1f}% (FN={100*r_base['casc_fn_rate']:4.1f}%) | "
            f"CUT  miss={100*r_cut['miss_rate']:4.1f}% FN|tri={100*r_cut['fn_rate']:4.1f}% AUC={r_cut['auc']:.4f} casc10={100*r_cut['casc_miss_rate']:4.1f}% (FN={100*r_cut['casc_fn_rate']:4.1f}%)"
        )
    print()

    # 2. Failure-mode anatomy on P1 and P2 (BASE)
    anat_p1 = anatomy_block(panels["P1_n4_bench"], inpanel["P1_n4_bench"]["base"], "P1_n4_bench (BASE)")
    anat_p2 = anatomy_block(panels["P2_n5_bench"], inpanel["P2_n5_bench"]["base"], "P2_n5_bench (BASE)")
    anatomy_block(panels["P1_n4_bench"], inpanel["P1_n4_bench"]["cut"], "P1_n4_bench (BASE+CUT)")

    # 3. Single zero-PyPhi cut proxies vs combined RF on P1 and P2
    print("SINGLE ZERO-PYPHI PROXIES vs COMBINED RF (DETECTION AUC)")
    print("-" * 72)
    single_aucs = {}
    for pname in ("P1_n4_bench", "P2_n5_bench", "P4_n4_k123_oof"):
        rows = panels[pname]
        y = np.array([int(r["triadic"]) for r in rows])
        single_aucs[pname] = {}
        parts = []
        for feat in ("strongly_connected", "dir_min_cut", "eff_sc_reach", "min_dircut_tv_mean", "max_state_min_dircut_tv", "min_bipart_ei"):
            vals = np.array([float(r[feat]) for r in rows])
            auc = float(roc_auc_score(y, vals))
            single_aucs[pname][feat] = auc
            parts.append(f"{feat}={auc:.4f}")
        print(f"  {pname:16s}: " + "  ".join(parts))
    print()

    # 4. Transfer from P1 (n=4 k=2) to P3 (held-out n=4 k=2), P4 (oof n=4 k=1,2,3), P5 (cross-size n=5 k=2)
    print("OUT-OF-SAMPLE, OUT-OF-FAMILY & CROSS-SIZE TRANSFER (TRAIN ON P1)")
    print("-" * 72)
    transfer = {}
    for target in ("P3_n4_k2_holdout", "P4_n4_k123_oof", "P5_n5_k2_holdout"):
        t_base = eval_transfer(panels["P1_n4_bench"], panels[target], tuple(BASE_FEATURES))
        t_cut = eval_transfer(panels["P1_n4_bench"], panels[target], ALL_FEATURES)
        transfer[target] = {"base": t_base, "cut": t_cut}
        print(
            f"  P1 -> {target:18s} | "
            f"BASE miss={100*t_base['miss_rate']:4.1f}% FN|tri={100*t_base['fn_rate']:4.1f}% AUC={t_base['auc']:.4f} casc10={100*t_base['casc_miss_rate']:4.1f}% | "
            f"CUT  miss={100*t_cut['miss_rate']:4.1f}% FN|tri={100*t_cut['fn_rate']:4.1f}% AUC={t_cut['auc']:.4f} casc10={100*t_cut['casc_miss_rate']:4.1f}%"
        )
    print()

    # 5. Pre-committed hypothesis verdicts (H1-H6)
    p1_b, p1_c = inpanel["P1_n4_bench"]["base"], inpanel["P1_n4_bench"]["cut"]
    p2_b, p2_c = inpanel["P2_n5_bench"]["base"], inpanel["P2_n5_bench"]["cut"]
    p3_b, p3_c = transfer["P3_n4_k2_holdout"]["base"], transfer["P3_n4_k2_holdout"]["cut"]
    p4_b, p4_c = transfer["P4_n4_k123_oof"]["base"], transfer["P4_n4_k123_oof"]["cut"]
    p5_b, p5_c = transfer["P5_n5_k2_holdout"]["base"], transfer["P5_n5_k2_holdout"]["cut"]

    h1 = (anat_p1["fp_rate"] >= 0.70) and (anat_p1["fisher_p"] < 0.01)
    h2 = (p1_c["miss_rate"] <= 0.055) and (p1_c["fn_rate"] <= 0.076)
    h3 = (p2_c["miss_rate"] <= 0.070) and (p2_c["fn_rate"] <= 0.197)
    h4 = (p1_c["casc_miss_rate"] <= 0.020) and (p2_c["casc_fn_rate"] <= 0.075)
    tv_auc = single_aucs["P1_n4_bench"]["max_state_min_dircut_tv"]
    h5 = (tv_auc >= 0.85) and ((p1_c["auc"] - tv_auc) >= 0.03)
    h6a = (p3_b["miss_rate"] - p3_c["miss_rate"]) >= 0.015
    h6b = ((p4_b["miss_rate"] - p4_c["miss_rate"]) >= 0.020) and (p4_c["casc_miss_rate"] <= 0.040)
    h6c = ((p5_c["auc"] - p5_b["auc"]) >= 0.030) and (p5_c["casc_miss_rate"] <= 0.060)
    h6 = h6a and h6b and h6c

    verdicts = {
        "H1": h1, "H2": h2, "H3": h3, "H4": h4, "H5": h5,
        "H6": h6, "H6a": h6a, "H6b": h6b, "H6c": h6c,
    }
    print("HYPOTHESIS VERDICTS")
    print("-" * 72)
    print(f"  H1 (FP bottleneck/eff_sc=0 >=70% & p<0.01): {'SUPPORTED' if h1 else 'REFUTED'}  (rate={100*anat_p1['fp_rate']:.1f}%, p={anat_p1['fisher_p']:.3e})")
    print(f"  H2 (P1 BASE+CUT miss<=5.5% & FN|tri<=7.6%): {'SUPPORTED' if h2 else 'REFUTED'}  (miss={100*p1_c['miss_rate']:.1f}%, FN|tri={100*p1_c['fn_rate']:.1f}%)")
    print(f"  H3 (P2 BASE+CUT miss<=7.0% & FN|tri<=19.7%): {'SUPPORTED' if h3 else 'REFUTED'}  (miss={100*p2_c['miss_rate']:.1f}%, FN|tri={100*p2_c['fn_rate']:.1f}%)")
    print(f"  H4 (casc10 P1 miss<=2.0% & P2 FN|tri<=7.5%): {'SUPPORTED' if h4 else 'REFUTED'}  (P1={100*p1_c['casc_miss_rate']:.1f}%, P2_FN={100*p2_c['casc_fn_rate']:.1f}%)")
    print(f"  H5 (single TV AUC>=0.85 & RF gap>=0.03): {'SUPPORTED' if h5 else 'REFUTED'}  (TV={tv_auc:.4f}, RF={p1_c['auc']:.4f}, gap={p1_c['auc']-tv_auc:+.4f})")
    print(f"  H6a (P1->P3 miss drop>=1.5pp): {'SUPPORTED' if h6a else 'REFUTED'}  (drop={100*(p3_b['miss_rate']-p3_c['miss_rate']):+.2f}pp)")
    print(f"  H6b (P1->P4 miss drop>=2.0pp & casc10<=4.0%): {'SUPPORTED' if h6b else 'REFUTED'}  (drop={100*(p4_b['miss_rate']-p4_c['miss_rate']):+.2f}pp, casc10={100*p4_c['casc_miss_rate']:.1f}%)")
    print(f"  H6c (P1->P5 AUC lift>=0.03 & casc10<=6.0%): {'SUPPORTED' if h6c else 'REFUTED'}  (lift={p5_c['auc']-p5_b['auc']:+.4f}, casc10={100*p5_c['casc_miss_rate']:.1f}%)")
    print(f"  H6 (all of H6a, H6b, H6c): {'SUPPORTED' if h6 else 'REFUTED'}")
    tally = " ".join(f"{k}:{'S' if verdicts[k] else 'R'}" for k in ("H1", "H2", "H3", "H4", "H5", "H6"))
    print(f"  TALLY: {tally}")

    # Strip numpy arrays before JSON dump
    def clean(d):
        return {k: v for k, v in d.items() if not isinstance(v, np.ndarray)}

    summary = {
        "inpanel": {p: {"base": clean(v["base"]), "cut": clean(v["cut"])} for p, v in inpanel.items()},
        "transfer": {p: {"base": clean(v["base"]), "cut": clean(v["cut"])} for p, v in transfer.items()},
        "anatomy": {"P1_n4_bench": anat_p1, "P2_n5_bench": anat_p2},
        "single_aucs": single_aucs,
        "verdicts": verdicts,
        "tally": tally,
    }
    return summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rebuild", action="store_true", help="Rebuild all enriched benchmark and fresh exact-Φ panels")
    ap.add_argument("--jobs", type=int, default=2, help="Parallel workers for fresh PyPhi panels (max 2)")
    args = ap.parse_args()
    jobs = max(1, min(2, args.jobs))

    panels = {}
    pyphi_warnings = {}
    if args.rebuild or not all(os.path.exists(panel_csv_path(p)) for p in PANEL_SPECS):
        for pname, spec in PANEL_SPECS.items():
            if spec["source"] is not None:
                panels[pname] = build_benchmark_enriched(pname, spec)
            else:
                rows, wm = build_fresh_panel(pname, spec, jobs=jobs)
                panels[pname] = rows
                pyphi_warnings[pname] = wm
    else:
        for pname in PANEL_SPECS:
            panels[pname] = load_panel(pname)

    instrument_control(panels)
    summary = run_analysis(panels)
    if pyphi_warnings:
        summary["pyphi_warnings"] = {k: len(v) for k, v in pyphi_warnings.items()}

    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, "results.json"), "w") as fh:
        json.dump(summary, fh, indent=2)


if __name__ == "__main__":
    main()
