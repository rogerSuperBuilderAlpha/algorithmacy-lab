"""Pure Feedforward Pipeline vs. Closed Global & Local Recurrent Loops (n = 4) IIT 4.0 Study.

Nodes: (I, A, H, O) = (0, 1, 2, 3)
  I = Input Sensor
  A = Algorithm
  H = Human Reviewer
  O = Outcome

Run:
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.feedforward_vs_recurrent_loop_n4.study --quick --jobs 2
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.feedforward_vs_recurrent_loop_n4.study --jobs 2
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import os
import pathlib
import pickle
import time
from concurrent.futures import ProcessPoolExecutor
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import new_big_phi
from pyphi.convert import le_index2state
from pyphi.exceptions import StateUnreachableError
from pyphi.partition import _cut_matrices
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("I", "A", "H", "O")
N_NODES = 4
ALL_STATES = [le_index2state(i, N_NODES) for i in range(1 << N_NODES)]
MULTI_SUBSETS = [
    sub
    for k in (2, 3, 4)
    for sub in itertools.combinations(range(N_NODES), k)
]  # 6 pairs + 4 triads + 1 full = 11 subsets

FB_GRID = (0.0, 0.25, 0.50, 0.75, 1.0)
SC_GRID = (0.0, 0.50, 1.0)
RULES = ("AND", "XOR", "MAJ")
MAIN_EPS = 0.05
NOISE_GRID = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_CORNERS = (
    (0.0, 0.0),
    (0.0, 1.0),
    (1.0, 0.0),
    (1.0, 1.0),
)

STUDY_DIR = pathlib.Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def pyphi_tree_sha256() -> tuple[int, str]:
    pyphi_dir = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(pyphi_dir.rglob("*.py"))
    h = hashlib.sha256()
    for fb in files:
        rel = fb.relative_to(pyphi_dir).as_posix()
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        h.update(fb.read_bytes())
        h.update(b"\0")
    return len(files), h.hexdigest()


def subset_label(sub: tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in sub)


def gate(rule: str, x: int, y: int) -> float:
    if rule == "AND":
        return float(x & y)
    if rule == "XOR":
        return float(x ^ y)
    if rule == "MAJ":
        # 2-input majority with ties broken toward 1 (inclusive OR)
        return float(x | y)
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(fb: float, sc: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build exact (16, 4) LOLI state-by-node TPM and minimal structural CM.

    Pipeline I -> A -> H -> O with skip-forward links I -> H and A -> O;
    global closing feedback O -> I (weight fb); local feedback H -> A (weight sc).
    """
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (i_, a, h, o) in enumerate(ALL_STATES):
        p_i_det = (1.0 - fb) * 0.5 + fb * o
        p_a_det = (1.0 - sc) * i_ + sc * gate(rule, i_, h)
        p_h_det = gate(rule, a, i_)
        p_o_det = gate(rule, h, a)
        for col, p_det in enumerate((p_i_det, p_a_det, p_h_det, p_o_det)):
            tpm[idx, col] = (1.0 - 2.0 * eps) * p_det + eps

    cm = np.zeros((4, 4), dtype=int)
    # Column 0 (I): from O iff fb > 0
    if fb > 0.0:
        cm[3, 0] = 1
    # Column 1 (A): from I always; from H iff sc > 0
    cm[0, 1] = 1
    if sc > 0.0:
        cm[2, 1] = 1
    # Column 2 (H): from A, I
    cm[1, 2] = 1
    cm[0, 2] = 1
    # Column 3 (O): from H, A
    cm[2, 3] = 1
    cm[1, 3] = 1
    return tpm, cm


def permute_network(tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]) -> tuple[np.ndarray, np.ndarray]:
    """Permute node indices so new node k is old node perm[k]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = le_index2state(new_idx, n)
        old_state = [0] * n
        for new_k, old_k in enumerate(perm):
            old_state[old_k] = new_state[new_k]
        old_idx = sum(old_state[i] << i for i in range(n))
        for new_k, old_k in enumerate(perm):
            new_tpm[new_idx, new_k] = tpm[old_idx, old_k]
    new_cm = cm[np.ix_(perm, perm)].copy()
    return new_tpm, new_cm


def _worker_init() -> None:
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False


def evaluate_network_task(task: tuple[float, float, str, float]) -> dict[str, Any]:
    """Evaluate all 11 multi-node subsets x 16 states for a single (fb, sc, rule, eps) cell."""
    fb, sc, rule, eps = task
    tpm, cm = build_tpm_and_cm(fb, sc, rule, eps)

    # C3 TPM sanity checks
    tpm_ok = (
        tpm.shape == (16, 4)
        and float(tpm.min()) >= -1e-12
        and float(tpm.max()) <= 1.0 + 1e-12
    )

    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    sia_calls = 0
    unreachable_count = 0
    unreachable_pickle_doubled = 0
    negative_raw_count = 0
    min_raw_phi = 0.0
    max_clamped_phi = 0.0

    phi4_clamped_all: list[float] = []
    phi4_raw_all: list[float] = []
    winning_phi_all: list[float] = []

    positive_phi_states = 0
    unique_winner_counts: dict[str, int] = {}
    any_winner_counts: dict[str, float] = {}
    node_inclusion_sum = {lbl: 0.0 for lbl in NODE_LABELS}
    subset_mean_clamped = {subset_label(sub): 0.0 for sub in MULTI_SUBSETS}

    for state in ALL_STATES:
        state_clamped: dict[tuple[int, ...], float] = {}
        for sub in MULTI_SUBSETS:
            sia_calls += 1
            try:
                subsys = pyphi.Subsystem(net, state, sub)
                res = new_big_phi.sia(subsys)
                raw = float(res.phi)
            except StateUnreachableError as exc:
                unreachable_count += 1
                # Test pickle round-trip doubling bug on StateUnreachableError
                try:
                    rt = pickle.loads(pickle.dumps(exc))
                    if len(str(rt)) > len(str(exc)):
                        unreachable_pickle_doubled += 1
                except Exception:
                    pass
                raw = 0.0

            if raw < -1e-12:
                negative_raw_count += 1
                if raw < min_raw_phi:
                    min_raw_phi = raw
            clamped = max(0.0, raw)
            if clamped > max_clamped_phi:
                max_clamped_phi = clamped
            state_clamped[sub] = clamped
            subset_mean_clamped[subset_label(sub)] += clamped
            if sub == (0, 1, 2, 3):
                phi4_clamped_all.append(clamped)
                phi4_raw_all.append(raw)

        best_val = max(state_clamped.values())
        winning_phi_all.append(best_val)
        if best_val > 1e-12:
            positive_phi_states += 1
            winners = [sub for sub, val in state_clamped.items() if val >= best_val - 1e-9]
            if len(winners) == 1:
                lbl = subset_label(winners[0])
                unique_winner_counts[lbl] = unique_winner_counts.get(lbl, 0) + 1
            w_weight = 1.0 / len(winners)
            for w in winners:
                lbl = subset_label(w)
                any_winner_counts[lbl] = any_winner_counts.get(lbl, 0.0) + w_weight
                for idx in w:
                    node_inclusion_sum[NODE_LABELS[idx]] += w_weight

    for k in subset_mean_clamped:
        subset_mean_clamped[k] /= len(ALL_STATES)

    denom = positive_phi_states if positive_phi_states > 0 else 1
    node_inclusion = {
        lbl: (node_inclusion_sum[lbl] / denom if positive_phi_states > 0 else 0.0)
        for lbl in NODE_LABELS
    }
    unique_winner_frac = {
        lbl: (cnt / positive_phi_states if positive_phi_states > 0 else 0.0)
        for lbl, cnt in sorted(unique_winner_counts.items())
    }

    return {
        "fb": fb,
        "sc": sc,
        "rule": rule,
        "eps": eps,
        "tpm_ok": tpm_ok,
        "sia_calls": sia_calls,
        "unreachable_count": unreachable_count,
        "unreachable_pickle_doubled": unreachable_pickle_doubled,
        "negative_raw_count": negative_raw_count,
        "min_raw_phi": min_raw_phi,
        "max_clamped_phi": max_clamped_phi,
        "mean_phi4_clamped": float(np.mean(phi4_clamped_all)),
        "mean_phi4_raw": float(np.mean(phi4_raw_all)),
        "mean_winning_phi": float(np.mean(winning_phi_all)),
        "positive_phi_states": positive_phi_states,
        "unique_winner_counts": unique_winner_counts,
        "unique_winner_frac": unique_winner_frac,
        "any_winner_counts": any_winner_counts,
        "node_inclusion": node_inclusion,
        "subset_mean_clamped": subset_mean_clamped,
    }


def run_c2_relabeling_audit(networks: list[tuple[float, float, str, float]]) -> dict[str, Any]:
    """Reverse node order (I, A, H, O) -> (O, H, A, I) and compare all 11 subsets x 16 states."""
    perm = (3, 2, 1, 0)
    total_pairs = 0
    raw_asym_count = 0
    max_raw_asym = 0.0
    clamped_asym_count = 0
    max_clamped_asym = 0.0
    clamped_examples: list[dict[str, Any]] = []
    raw_examples: list[dict[str, Any]] = []
    sia_calls = 0

    for fb, sc, rule, eps in networks:
        tpm, cm = build_tpm_and_cm(fb, sc, rule, eps)
        net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        tpm_r, cm_r = permute_network(tpm, cm, perm)
        net2 = pyphi.Network(tpm_r, cm=cm_r, node_labels=("O", "H", "A", "I"))

        for state in ALL_STATES:
            state_r = tuple(state[i] for i in perm)
            for sub in MULTI_SUBSETS:
                sub_r = tuple(sorted(3 - i for i in sub))
                total_pairs += 1
                sia_calls += 2
                r1 = float(new_big_phi.sia(pyphi.Subsystem(net1, state, sub)).phi)
                r2 = float(new_big_phi.sia(pyphi.Subsystem(net2, state_r, sub_r)).phi)
                c1, c2 = max(0.0, r1), max(0.0, r2)
                dr = abs(r1 - r2)
                dc = abs(c1 - c2)
                if dr > 1e-9:
                    raw_asym_count += 1
                    if dr > max_raw_asym:
                        max_raw_asym = dr
                    if len(raw_examples) < 5:
                        raw_examples.append({
                            "cell": [fb, sc, rule, eps],
                            "state": list(state),
                            "subset": subset_label(sub),
                            "raw_orig": r1,
                            "raw_rev": r2,
                            "diff": dr,
                        })
                if dc > 1e-9:
                    clamped_asym_count += 1
                    if dc > max_clamped_asym:
                        max_clamped_asym = dc
                    if len(clamped_examples) < 5:
                        clamped_examples.append({
                            "cell": [fb, sc, rule, eps],
                            "state": list(state),
                            "subset": subset_label(sub),
                            "clamped_orig": c1,
                            "clamped_rev": c2,
                            "diff": dc,
                        })

    return {
        "networks_tested": [list(n) for n in networks],
        "total_pairs": total_pairs,
        "sia_calls": sia_calls,
        "raw_asym_count": raw_asym_count,
        "max_raw_asym": max_raw_asym,
        "clamped_asym_count": clamped_asym_count,
        "max_clamped_asym": max_clamped_asym,
        "raw_examples": raw_examples,
        "clamped_examples": clamped_examples,
    }


def run_pyphi_upstream_audit(
    sweep_records: list[dict[str, Any]],
    c2_result: dict[str, Any],
    quick: bool = False,
) -> dict[str, Any]:
    """Run empirical PyPhi 4.0 upstream software-engineering audit (10 probes)."""
    defects: dict[str, dict[str, Any]] = {}

    # 1. Negative raw sia.phi
    total_sia = sum(r["sia_calls"] for r in sweep_records) + c2_result["sia_calls"]
    neg_count = sum(r["negative_raw_count"] for r in sweep_records)
    min_raw = min((r["min_raw_phi"] for r in sweep_records), default=0.0)
    defects["PYPHI-01_negative_raw_sia_phi"] = {
        "location": "new_big_phi/__init__.py:297-413",
        "reproduced": neg_count > 0,
        "negative_count": neg_count,
        "sweep_sia_calls": sum(r["sia_calls"] for r in sweep_records),
        "total_sia_calls_incl_c2": total_sia,
        "min_raw_phi": min_raw,
    }

    # 2. C2 node-relabeling asymmetry
    defects["PYPHI-02_relabeling_asymmetry"] = {
        "location": "new_big_phi/__init__.py:297-413",
        "reproduced": (c2_result["raw_asym_count"] > 0) or (c2_result["clamped_asym_count"] > 0),
        "total_pairs": c2_result["total_pairs"],
        "raw_asym_count": c2_result["raw_asym_count"],
        "max_raw_asym": c2_result["max_raw_asym"],
        "clamped_asym_count": c2_result["clamped_asym_count"],
        "max_clamped_asym": c2_result["max_clamped_asym"],
    }

    # 3. ExplicitTPM() round-trip edge mutations on main-grid networks
    main_cells = (
        [(fb, sc, rule, MAIN_EPS) for fb in FB_GRID for sc in SC_GRID for rule in RULES]
        if not quick
        else [(fb, sc, rule, MAIN_EPS) for (fb, sc) in NOISE_CORNERS for rule in RULES]
    )
    mutated_nets = 0
    total_false_edges = 0
    total_missing_edges = 0
    for fb, sc, rule, eps in main_cells:
        tpm, cm = build_tpm_and_cm(fb, sc, rule, eps)
        inferred = ExplicitTPM(tpm).infer_cm()
        if not np.array_equal(inferred, cm):
            mutated_nets += 1
            total_false_edges += int(np.sum((inferred == 1) & (cm == 0)))
            total_missing_edges += int(np.sum((inferred == 0) & (cm == 1)))
    defects["PYPHI-03_infer_cm_mutations"] = {
        "location": "tpm.py:478",
        "reproduced": mutated_nets > 0,
        "networks_tested": len(main_cells),
        "mutated_networks": mutated_nets,
        "false_edges": total_false_edges,
        "missing_edges": total_missing_edges,
    }

    # 4. Network(tpm, cm=None) slowdown & phi drift
    probe_cells = [(1.0, 0.0, "AND", 0.05), (1.0, 0.0, "XOR", 0.05), (1.0, 0.0, "MAJ", 0.05)]
    t_with_cm = 0.0
    t_no_cm = 0.0
    max_drift = 0.0
    drift_count = 0
    states_sample = ALL_STATES[:4] if quick else ALL_STATES
    for fb, sc, rule, eps in probe_cells:
        tpm, cm = build_tpm_and_cm(fb, sc, rule, eps)
        net_cm = pyphi.Network(tpm, cm=cm)
        net_none = pyphi.Network(tpm, cm=None)
        for st in states_sample:
            t0 = time.perf_counter()
            p1 = max(0.0, float(new_big_phi.sia(pyphi.Subsystem(net_cm, st, (0, 1, 2, 3))).phi))
            t_with_cm += time.perf_counter() - t0
            t0 = time.perf_counter()
            p2 = max(0.0, float(new_big_phi.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi))
            t_no_cm += time.perf_counter() - t0
            d = abs(p1 - p2)
            if d > 1e-9:
                drift_count += 1
                if d > max_drift:
                    max_drift = d
    slowdown = t_no_cm / max(t_with_cm, 1e-9)
    defects["PYPHI-04_cm_none_slowdown_and_drift"] = {
        "location": "network.py:58-75",
        "reproduced": (slowdown > 1.25) or (drift_count > 0),
        "t_with_cm_s": round(t_with_cm, 4),
        "t_cm_none_s": round(t_no_cm, 4),
        "slowdown_x": round(slowdown, 3),
        "drift_count": drift_count,
        "max_clamped_drift": max_drift,
    }

    # 5. 1e-9 ghost-edge sensitivity in ExplicitTPM()
    tpm_base, cm_base = build_tpm_and_cm(0.0, 0.0, "XOR", 0.05)
    tpm_ghost = tpm_base.copy()
    # Perturb only state (0, 0, 0, 1) vs (0, 0, 0, 0) in column 0 by 1e-9 to create ghost L->H edge
    tpm_ghost[8, 0] = min(1.0, tpm_ghost[8, 0] + 1e-9)
    cm_base_inf = ExplicitTPM(tpm_base).infer_cm()
    cm_ghost_inf = ExplicitTPM(tpm_ghost).infer_cm()
    ghost_added_edges = int(np.sum((cm_ghost_inf == 1) & (cm_base_inf == 0)))
    defects["PYPHI-05_ghost_edge_1e9_sensitivity"] = {
        "location": "tpm.py:478",
        "reproduced": ghost_added_edges > 0,
        "added_edges": ghost_added_edges,
    }

    # 6 & 7. maximal_complex() singletons, relabeling flips, and NullPhiStructure AttributeError
    perm = (3, 2, 1, 0)
    mc_tested = 0
    mc_singletons = 0
    mc_null_phi_struct = 0
    mc_relabel_flips = 0
    null_attr_error = False
    mc_probe_cells = [(1.0, 0.0, "AND", 0.05), (1.0, 0.0, "MAJ", 0.05), (1.0, 1.0, "MAJ", 0.05)]
    mc_states = ALL_STATES[:4] if quick else ALL_STATES
    for fb, sc, rule, eps in mc_probe_cells:
        tpm, cm = build_tpm_and_cm(fb, sc, rule, eps)
        net1 = pyphi.Network(tpm, cm=cm)
        tpm_r, cm_r = permute_network(tpm, cm, perm)
        net2 = pyphi.Network(tpm_r, cm=cm_r)
        for st in mc_states:
            mc_tested += 1
            st_r = tuple(st[i] for i in perm)
            m1 = new_big_phi.maximal_complex(net1, st)
            m2 = new_big_phi.maximal_complex(net2, st_r)
            if type(m1).__name__ == "NullPhiStructure":
                mc_null_phi_struct += 1
                try:
                    _ = m1.node_indices
                except AttributeError:
                    null_attr_error = True
                n1 = ()
            else:
                n1 = tuple(sorted(m1.node_indices))
                if len(n1) == 1:
                    mc_singletons += 1
            if type(m2).__name__ == "NullPhiStructure":
                n2_mapped = ()
            else:
                n2_mapped = tuple(sorted(3 - i for i in m2.node_indices))
            if n1 != n2_mapped:
                mc_relabel_flips += 1

    # Also directly instantiate NullPhiStructure to verify AttributeError on .node_indices
    if not null_attr_error:
        try:
            _ = new_big_phi.NullPhiStructure().node_indices
        except AttributeError:
            null_attr_error = True

    defects["PYPHI-06_maximal_complex_defects"] = {
        "location": "new_big_phi/__init__.py:578",
        "reproduced": (mc_singletons > 0) or (mc_relabel_flips > 0) or (mc_null_phi_struct > 0),
        "states_tested": mc_tested,
        "singleton_count": mc_singletons,
        "null_phi_structure_count": mc_null_phi_struct,
        "relabeling_flip_count": mc_relabel_flips,
    }
    defects["PYPHI-07_null_phi_structure_attr_error"] = {
        "location": "new_big_phi/__init__.py:519",
        "reproduced": null_attr_error,
        "null_occurrences_in_mc": mc_null_phi_struct,
    }

    # 8. conditionally_independent() on state-by-node TPM
    tpm_ci, _ = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    ci_error_or_false = False
    ci_note = ""
    try:
        ci_val = ExplicitTPM(tpm_ci).conditionally_independent()
        ci_note = f"returned {ci_val!r} on 2D state-by-node TPM"
        ci_error_or_false = not bool(ci_val)
    except Exception as exc:
        ci_error_or_false = True
        ci_note = f"raised {type(exc).__name__}: {exc}"
    defects["PYPHI-08_conditionally_independent_2d_sbn"] = {
        "location": "tpm.py:329",
        "reproduced": ci_error_or_false,
        "detail": ci_note,
    }

    # 9. StateUnreachableError live count + pickle doubling
    live_unreachable = sum(r["unreachable_count"] for r in sweep_records)
    live_pickle_doubled = sum(r["unreachable_pickle_doubled"] for r in sweep_records)
    # Direct probe as well
    direct_exc = StateUnreachableError((0, 0, 0, 0))
    rt_exc = pickle.loads(pickle.dumps(direct_exc))
    direct_doubled = len(str(rt_exc)) > len(str(direct_exc))
    defects["PYPHI-09_state_unreachable_pickle_doubling"] = {
        "location": "exceptions.py:13",
        "reproduced": direct_doubled or (live_pickle_doubled > 0),
        "live_unreachable_count": live_unreachable,
        "live_pickle_doubled_count": live_pickle_doubled,
        "direct_pickle_len_before": len(str(direct_exc)),
        "direct_pickle_len_after": len(str(rt_exc)),
    }

    # 10. _cut_matrices(4, symmetric=True) asymmetry
    mats = list(_cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    defects["PYPHI-10_cut_matrices_symmetric_asymmetry"] = {
        "location": "partition.py:721",
        "reproduced": asym_mats > 0,
        "total_matrices": len(mats),
        "asymmetric_count": asym_mats,
    }

    reproduced_count = sum(1 for d in defects.values() if d["reproduced"])
    return {
        "total_probes": len(defects),
        "reproduced_count": reproduced_count,
        "defects": defects,
    }


def evaluate_hypotheses_and_controls(
    records: list[dict[str, Any]],
    c2_result: dict[str, Any],
    audit: dict[str, Any],
    sha_before: tuple[int, str],
    sha_after: tuple[int, str],
    quick: bool,
) -> tuple[dict[str, Any], dict[str, Any]]:
    by_key = {(r["fb"], r["sc"], r["rule"], r["eps"]): r for r in records}

    # Controls
    # C1: pure feedforward (fb=0, sc=0, eps=0.05) exact zero-Phi & eps=0.50 null bound
    null_records = [r for r in records if abs(r["eps"] - 0.50) < 1e-12]
    max_null_phi = max((r["max_clamped_phi"] for r in null_records), default=0.0)
    ff_records = [r for r in records if abs(r["fb"]) < 1e-12 and abs(r["sc"]) < 1e-12 and abs(r["eps"] - MAIN_EPS) < 1e-12]
    max_ff_phi = max((r["max_clamped_phi"] for r in ff_records), default=0.0)
    c1_pass = (len(null_records) > 0) and (len(ff_records) == 3) and (max_null_phi <= 1e-12) and (max_ff_phi <= 1e-12)

    # C2: relabeling invariance (PASS if clamped_asym == 0)
    c2_pass = c2_result["clamped_asym_count"] == 0

    # C3: TPM integrity + PyPhi SHA-256 immutability
    all_tpms_ok = all(r["tpm_ok"] for r in records)
    sha_match = (sha_before == sha_after) and (sha_before[0] == 77)
    c3_pass = all_tpms_ok and sha_match

    controls = {
        "C1": {
            "pass": c1_pass,
            "null_networks": len(null_records),
            "max_null_clamped_phi": max_null_phi,
            "feedforward_networks": len(ff_records),
            "max_feedforward_clamped_phi": max_ff_phi,
        },
        "C2": {
            "pass": c2_pass,
            "total_pairs": c2_result["total_pairs"],
            "raw_asym_count": c2_result["raw_asym_count"],
            "max_raw_asym": c2_result["max_raw_asym"],
            "clamped_asym_count": c2_result["clamped_asym_count"],
            "max_clamped_asym": c2_result["max_clamped_asym"],
        },
        "C3": {
            "pass": c3_pass,
            "all_tpms_ok": all_tpms_ok,
            "pyphi_file_count": sha_after[0],
            "pyphi_sha256_before": sha_before[1],
            "pyphi_sha256_after": sha_after[1],
            "sha256_unchanged": sha_match,
        },
    }

    def brief(r: dict[str, Any]) -> dict[str, Any]:
        return {
            "mean_phi4_clamped": r["mean_phi4_clamped"],
            "mean_winning_phi": r["mean_winning_phi"],
            "max_clamped_phi": r["max_clamped_phi"],
            "positive_phi_states": r["positive_phi_states"],
            "unique_winner_counts": r["unique_winner_counts"],
            "unique_winner_frac": r["unique_winner_frac"],
            "node_inclusion": r["node_inclusion"],
        }

    # H1: pure feedforward (fb=0, sc=0, eps=0.05): clamped Phi == 0 for every subset & state, all rules
    h1_details = {rule: brief(by_key[(0.0, 0.0, rule, MAIN_EPS)]) for rule in RULES}
    h1_ok = all(by_key[(0.0, 0.0, rule, MAIN_EPS)]["max_clamped_phi"] <= 1e-12 for rule in RULES)

    # H2: local recurrence (fb=0, sc=1): {A, H} unique winner on 100% of positive states, I=O=0%, Phi_4=0
    h2_details = {}
    h2_ok = True
    for rule in RULES:
        r = by_key[(0.0, 1.0, rule, MAIN_EPS)]
        ah = r["unique_winner_frac"].get("AH", 0.0)
        ok = (
            r["positive_phi_states"] > 0
            and abs(ah - 1.0) <= 1e-9
            and r["node_inclusion"]["I"] <= 1e-12
            and r["node_inclusion"]["O"] <= 1e-12
            and r["mean_phi4_clamped"] <= 1e-12
        )
        h2_ok = h2_ok and ok
        d = brief(r)
        d["AH_unique_frac"] = ah
        h2_details[rule] = d

    # H3: global phase transition at sc=0
    h3_details = {}
    if not quick:
        h3_ok = True
        for rule in RULES:
            vals = [by_key[(fb, 0.0, rule, MAIN_EPS)]["mean_phi4_clamped"] for fb in FB_GRID]
            zero_at_0 = vals[0] <= 1e-12
            mono = all(vals[i + 1] >= vals[i] - 1e-9 for i in range(len(vals) - 1))
            h3_details[rule] = {
                "fb_grid": list(FB_GRID),
                "mean_phi4_sc0": vals,
                "zero_at_fb0": zero_at_0,
                "monotonic_nondecreasing": mono,
                "full_closure": brief(by_key[(1.0, 0.0, rule, MAIN_EPS)]),
            }
            h3_ok = h3_ok and zero_at_0 and mono
        rx = by_key[(1.0, 0.0, "XOR", MAIN_EPS)]
        xor_full = rx["unique_winner_frac"].get("IAHO", 0.0)
        h3_details["XOR_IAHO_unique_frac_fb1_sc0"] = xor_full
        h3_ok = h3_ok and xor_full >= 0.50 - 1e-9 and rx["mean_phi4_clamped"] > 1e-12
    else:
        h3_ok = None
        h3_details = {rule: brief(by_key[(1.0, 0.0, rule, MAIN_EPS)]) for rule in RULES}
        h3_details["note"] = "monotonicity over fb skipped in --quick mode"

    # H4: global-only vs global+local; rule ordering
    x_go = by_key[(1.0, 0.0, "XOR", MAIN_EPS)]["mean_phi4_clamped"]
    x_gl = by_key[(1.0, 1.0, "XOR", MAIN_EPS)]["mean_phi4_clamped"]
    h4_details = {
        "XOR_phi4_fb1_sc0_global_only": x_go,
        "XOR_phi4_fb1_sc1_global_plus_local": x_gl,
        "global_only": {rule: brief(by_key[(1.0, 0.0, rule, MAIN_EPS)]) for rule in RULES},
        "global_plus_local": {rule: brief(by_key[(1.0, 1.0, rule, MAIN_EPS)]) for rule in RULES},
    }
    if not quick:
        mean_phi4_by_rule = {
            rule: float(np.mean([by_key[(fb, sc, rule, MAIN_EPS)]["mean_phi4_clamped"] for fb in FB_GRID for sc in SC_GRID]))
            for rule in RULES
        }
        h4_details["grand_mean_phi4_by_rule"] = mean_phi4_by_rule
        h4_ok = (x_gl < x_go - 1e-12) and (mean_phi4_by_rule["XOR"] > mean_phi4_by_rule["AND"] + 1e-12 and mean_phi4_by_rule["AND"] > mean_phi4_by_rule["MAJ"] + 1e-12)
    else:
        h4_ok = x_gl < x_go - 1e-12
        h4_details["note"] = "grand-mean rule ordering skipped in --quick mode"

    # H5: monotonic noise decay
    if not quick:
        curves = {}
        mono_win_count = 0
        mono_phi4_count = 0
        non_mono = []
        for fb, sc in NOISE_CORNERS:
            for rule in RULES:
                key_name = f"fb={fb:.1f}_sc={sc:.1f}_{rule}"
                win_vals = [by_key[(fb, sc, rule, e)]["mean_winning_phi"] for e in NOISE_GRID]
                phi4_vals = [by_key[(fb, sc, rule, e)]["mean_phi4_clamped"] for e in NOISE_GRID]
                mono_win = all(win_vals[i] >= win_vals[i + 1] - 1e-9 for i in range(len(win_vals) - 1)) and win_vals[-1] <= 1e-12
                mono_phi4 = all(phi4_vals[i] >= phi4_vals[i + 1] - 1e-9 for i in range(len(phi4_vals) - 1)) and phi4_vals[-1] <= 1e-12
                mono_win_count += int(mono_win)
                mono_phi4_count += int(mono_phi4)
                if not (mono_win and mono_phi4):
                    non_mono.append(key_name)
                curves[key_name] = {
                    "eps": list(NOISE_GRID),
                    "mean_winning_phi": win_vals,
                    "mean_phi4_clamped": phi4_vals,
                    "monotonic_winning": mono_win,
                    "monotonic_phi4": mono_phi4,
                }
        h5_ok = mono_win_count == 12 and mono_phi4_count == 12
        h5_details = {
            "monotonic_winning_curves": mono_win_count,
            "monotonic_phi4_curves": mono_phi4_count,
            "total_curves": 12,
            "non_monotonic_curves": non_mono,
            "curves": curves,
        }
    else:
        h5_ok = None
        h5_details = {"note": "skipped in --quick mode"}

    # H6
    h6_ok = (audit["reproduced_count"] >= 7) and sha_match
    h6_details = {
        "reproduced_count": audit["reproduced_count"],
        "total_probes": audit["total_probes"],
        "pyphi_sha256_unchanged": sha_match,
    }

    def verdict(ok):
        return "SKIPPED_QUICK" if ok is None else ("SUPPORTED" if ok else "REFUTED")

    hypotheses = {
        "H1": {"verdict": verdict(h1_ok), "details": h1_details},
        "H2": {"verdict": verdict(h2_ok), "details": h2_details},
        "H3": {"verdict": verdict(h3_ok), "details": h3_details},
        "H4": {"verdict": verdict(h4_ok), "details": h4_details},
        "H5": {"verdict": verdict(h5_ok), "details": h5_details},
        "H6": {"verdict": verdict(h6_ok), "details": h6_details},
    }
    return hypotheses, controls


def main() -> None:
    parser = argparse.ArgumentParser(description="Pure Feedforward Pipeline vs. Closed Global & Local Recurrent Loops (n=4) IIT 4.0 Study")
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification subset (< 25 sc)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = parser.parse_args()
    jobs = max(1, min(args.jobs, 2))

    t_start = time.perf_counter()
    sha_before = pyphi_tree_sha256()

    if args.quick:
        tasks = []
        for fb, sc in NOISE_CORNERS:
            for rule in RULES:
                tasks.append((fb, sc, rule, MAIN_EPS))
        # Add 3 null networks at eps=0.50 for C1
        for rule in RULES:
            tasks.append((1.0, 0.0, rule, 0.50))
        c2_networks = [(1.0, 0.0, "XOR", MAIN_EPS)]
    else:
        task_set: set[tuple[float, float, str, float]] = set()
        for fb in FB_GRID:
            for sc in SC_GRID:
                for rule in RULES:
                    task_set.add((fb, sc, rule, MAIN_EPS))
        for fb, sc in NOISE_CORNERS:
            for rule in RULES:
                for eps in NOISE_GRID:
                    task_set.add((fb, sc, rule, eps))
        tasks = sorted(task_set)
        c2_networks = [
            (1.0, 0.0, "AND", MAIN_EPS),
            (1.0, 0.0, "XOR", MAIN_EPS),
            (1.0, 0.0, "MAJ", MAIN_EPS),
            (0.5, 0.5, "XOR", MAIN_EPS),
        ]

    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs, initializer=_worker_init) as ex:
            records = list(ex.map(evaluate_network_task, tasks))
    else:
        records = [evaluate_network_task(t) for t in tasks]

    c2_result = run_c2_relabeling_audit(c2_networks)
    audit = run_pyphi_upstream_audit(records, c2_result, quick=args.quick)
    sha_after = pyphi_tree_sha256()

    hypotheses, controls = evaluate_hypotheses_and_controls(
        records, c2_result, audit, sha_before, sha_after, quick=args.quick
    )
    elapsed_s = round(time.perf_counter() - t_start, 2)
    total_sia_calls = sum(r["sia_calls"] for r in records) + c2_result["sia_calls"]

    if not args.quick:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        summary = {
            "study": "feedforward_vs_recurrent_loop_n4",
            "mode": "full",
            "elapsed_s": elapsed_s,
            "unique_networks": len(records),
            "total_sia_calls": total_sia_calls,
            "controls": controls,
            "hypotheses": hypotheses,
            "records": records,
            "c2_relabeling": c2_result,
        }
        (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"STUDY: feedforward_vs_recurrent_loop_n4 ({'QUICK' if args.quick else 'FULL'})")
    print(f"NETWORKS: {len(records)} | SIA_CALLS: {total_sia_calls} | ELAPSED_S: {elapsed_s}")
    print(f"C1_FEEDFORWARD_AND_NULL: {'PASS' if controls['C1']['pass'] else 'FAIL'} (max_null={controls['C1']['max_null_clamped_phi']:.6f}, max_ff_phi={controls['C1']['max_feedforward_clamped_phi']:.6f})")
    print(f"C2_RELABELING: {'PASS' if controls['C2']['pass'] else 'FAIL'} (raw_asym={controls['C2']['raw_asym_count']}/{controls['C2']['total_pairs']}, clamped_asym={controls['C2']['clamped_asym_count']}/{controls['C2']['total_pairs']})")
    print(f"C3_TPM_AND_SHA256: {'PASS' if controls['C3']['pass'] else 'FAIL'} (files={controls['C3']['pyphi_file_count']}, sha_match={controls['C3']['sha256_unchanged']})")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{hk}: {hypotheses[hk]['verdict']}")
    print(f"PYPHI_AUDIT: {audit['reproduced_count']}/{audit['total_probes']} defects reproduced")
    if args.quick:
        print("QUICK OK")


if __name__ == "__main__":
    main()
