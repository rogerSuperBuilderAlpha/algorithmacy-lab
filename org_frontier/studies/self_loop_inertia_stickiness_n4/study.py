"""Node Self-Loop Memory & Institutional Inertia in Human-Algorithm Governance (n = 4) IIT 4.0 Study.

Nodes: (H, A, O, R) = (0, 1, 2, 3)
  H = Human Decision-Maker
  A = Algorithm
  O = Outcome
  R = Regulator

Run:
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.self_loop_inertia_stickiness_n4.study --quick --jobs 2
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.self_loop_inertia_stickiness_n4.study --jobs 2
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

NODE_LABELS = ("H", "A", "O", "R")
N_NODES = 4
ALL_STATES = [le_index2state(i, N_NODES) for i in range(1 << N_NODES)]
MULTI_SUBSETS = [
    sub
    for k in (2, 3, 4)
    for sub in itertools.combinations(range(N_NODES), k)
]  # 6 pairs + 4 triads + 1 full = 11 subsets

SH_GRID = (0.0, 0.25, 0.50, 0.75, 1.0)
SA_GRID = (0.0, 0.50, 1.0)
RULES = ("AND", "XOR", "MAJ")
MAIN_EPS = 0.05
NOISE_GRID = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_CORNERS = (
    (0.0, 0.0),
    (1.0, 0.0),
    (0.5, 0.5),
    (1.0, 1.0),
)

STUDY_DIR = pathlib.Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def pyphi_tree_sha256() -> tuple[int, str]:
    pyphi_dir = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(pyphi_dir.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        rel = f.relative_to(pyphi_dir).as_posix()
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        h.update(f.read_bytes())
        h.update(b"\0")
    return len(files), h.hexdigest()


def subset_label(sub: tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in sub)


def maj3(x: int, y: int, z: int) -> float:
    return 1.0 if (x + y + z) >= 2 else 0.0


def build_tpm_and_cm(sh: float, sa: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build exact (16, 4) LOLI state-by-node TPM and minimal structural CM.

    Cycle+feedback: H<-{R,A}, A<-{H,O}, O<-{A,R}, R<-{O,H} (+ two-step node under MAJ).
    Self-loop stickiness s_H on (H, R) and s_A on (A, O).
    """
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (h, a, o, r) in enumerate(ALL_STATES):
        if rule == "AND":
            g = (float(r & a), float(h & o), float(a & r), float(o & h))
        elif rule == "XOR":
            g = (float(r ^ a), float(h ^ o), float(a ^ r), float(o ^ h))
        elif rule == "MAJ":
            g = (maj3(r, a, o), maj3(h, o, r), maj3(a, r, h), maj3(o, h, a))
        else:
            raise ValueError(f"Unknown rule: {rule}")
        dets = (
            (1.0 - sh) * g[0] + sh * h,
            (1.0 - sa) * g[1] + sa * a,
            (1.0 - sa) * g[2] + sa * o,
            (1.0 - sh) * g[3] + sh * r,
        )
        for col, p_det in enumerate(dets):
            tpm[idx, col] = (1.0 - 2.0 * eps) * p_det + eps

    cm = np.zeros((4, 4), dtype=int)
    # External inputs (source -> target), excluding self
    ext = {0: [3, 1], 1: [0, 2], 2: [1, 3], 3: [2, 0]}
    if rule == "MAJ":
        ext[0].append(2)
        ext[1].append(3)
        ext[2].append(0)
        ext[3].append(1)
    stick = {0: sh, 1: sa, 2: sa, 3: sh}
    for tgt in range(4):
        if stick[tgt] < 1.0:
            for src in ext[tgt]:
                cm[src, tgt] = 1
        if stick[tgt] > 0.0:
            cm[tgt, tgt] = 1
    return tpm, cm


def expected_cm(sh: float, sa: float, rule: str) -> np.ndarray:
    """Pre-registered structural CM (hypotheses.md section 2)."""
    cm = np.zeros((4, 4), dtype=int)
    spec = {0: ([3, 1], 2, sh), 1: ([0, 2], 3, sa), 2: ([1, 3], 0, sa), 3: ([2, 0], 1, sh)}
    for tgt, (srcs, cross, st) in spec.items():
        if st < 1.0:
            for src in srcs + ([cross] if rule == "MAJ" else []):
                cm[src, tgt] = 1
        if st > 0.0:
            cm[tgt, tgt] = 1
    return cm


def analytical_tpm(sh: float, sa: float, rule: str, eps: float) -> np.ndarray:
    """Independent re-derivation of the TPM via boolean arrays (C1 check)."""
    out = np.zeros((16, 4))
    for idx in range(16):
        st = [(idx >> k) & 1 for k in range(4)]
        h, a, o, r = st
        ins = [(r, a, o), (h, o, r), (a, r, h), (o, h, a)]
        prev = [h, a, o, r]
        for i in range(4):
            x, y, z = ins[i]
            if rule == "AND":
                g = float(x & y)
            elif rule == "XOR":
                g = float(x ^ y)
            else:
                g = float((x + y + z) >= 2)
            s = sh if i in (0, 3) else sa
            out[idx, i] = (1 - 2 * eps) * ((1 - s) * g + s * prev[i]) + eps
    return out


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
    """Evaluate all 11 multi-node subsets x 16 states for a single (s_H, s_A, rule, eps) cell."""
    sh, sa, rule, eps = task
    tpm, cm = build_tpm_and_cm(sh, sa, rule, eps)

    # C3 TPM sanity checks
    tpm_ok = (
        tpm.shape == (16, 4)
        and float(tpm.min()) >= -1e-12
        and float(tpm.max()) <= 1.0 + 1e-12
        and bool(np.max(np.abs(tpm - analytical_tpm(sh, sa, rule, eps))) <= 1e-12)
    )
    cm_ok = bool(np.array_equal(cm, expected_cm(sh, sa, rule)))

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
        "s_H": sh,
        "s_A": sa,
        "rule": rule,
        "eps": eps,
        "tpm_ok": tpm_ok,
        "cm_ok": cm_ok,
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
    """Reverse node order (H, A, O, R) -> (R, O, A, H) and compare all 11 subsets x 16 states."""
    perm = (3, 2, 1, 0)
    total_pairs = 0
    raw_asym_count = 0
    max_raw_asym = 0.0
    clamped_asym_count = 0
    max_clamped_asym = 0.0
    clamped_examples: list[dict[str, Any]] = []
    raw_examples: list[dict[str, Any]] = []
    sia_calls = 0

    for sh, sa, rule, eps in networks:
        tpm, cm = build_tpm_and_cm(sh, sa, rule, eps)
        net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        tpm_r, cm_r = permute_network(tpm, cm, perm)
        net2 = pyphi.Network(tpm_r, cm=cm_r, node_labels=("R", "O", "A", "H"))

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
                            "cell": [sh, sa, rule, eps],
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
                            "cell": [sh, sa, rule, eps],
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
        [(sh, sa, rule, MAIN_EPS) for sh in SH_GRID for sa in SA_GRID for rule in RULES]
        if not quick
        else [(sh, sa, rule, MAIN_EPS) for (sh, sa) in NOISE_CORNERS for rule in RULES]
    )
    mutated_nets = 0
    total_false_edges = 0
    total_missing_edges = 0
    for sh, sa, rule, eps in main_cells:
        tpm, cm = build_tpm_and_cm(sh, sa, rule, eps)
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
    for sh, sa, rule, eps in probe_cells:
        tpm, cm = build_tpm_and_cm(sh, sa, rule, eps)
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
    # Perturb only state (0, 0, 0, 1) vs (0, 0, 0, 0) in column 0 by 1e-9 to create ghost R->H edge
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
    for sh, sa, rule, eps in mc_probe_cells:
        tpm, cm = build_tpm_and_cm(sh, sa, rule, eps)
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
    by_key = {(r["s_H"], r["s_A"], r["rule"], r["eps"]): r for r in records}

    # Controls
    # C1: TPM/CM integrity & eps=0.50 null bound
    null_records = [r for r in records if abs(r["eps"] - 0.50) < 1e-12]
    max_null_phi = max((r["max_clamped_phi"] for r in null_records), default=0.0)
    all_tpms_ok = all(r["tpm_ok"] for r in records)
    all_cms_ok = all(r["cm_ok"] for r in records)
    c1_pass = (len(null_records) > 0) and (max_null_phi <= 1e-12) and all_tpms_ok and all_cms_ok

    # C2: relabeling invariance (PASS if clamped_asym == 0)
    c2_pass = c2_result["clamped_asym_count"] == 0

    # C3: PyPhi SHA-256 immutability
    sha_match = (sha_before == sha_after) and (sha_before[0] == 77)
    c3_pass = sha_match

    controls = {
        "C1": {
            "pass": c1_pass,
            "all_tpms_match_analytical": all_tpms_ok,
            "all_cms_match_spec": all_cms_ok,
            "null_networks": len(null_records),
            "max_null_clamped_phi": max_null_phi,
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
            "pyphi_file_count": sha_after[0],
            "pyphi_sha256_before": sha_before[1],
            "pyphi_sha256_after": sha_after[1],
            "sha256_unchanged": sha_match,
        },
    }

    def cell(sh: float, sa: float, rule: str, eps: float = MAIN_EPS) -> dict[str, Any]:
        return by_key[(sh, sa, rule, eps)]

    def brief(r: dict[str, Any]) -> dict[str, Any]:
        return {
            "mean_phi4_clamped": r["mean_phi4_clamped"],
            "mean_winning_phi": r["mean_winning_phi"],
            "positive_phi_states": r["positive_phi_states"],
            "node_inclusion": r["node_inclusion"],
            "unique_winner_counts": r["unique_winner_counts"],
            "unique_winner_frac": r["unique_winner_frac"],
        }

    # H1: (s_H=1.0, s_A=0.0) -> phi4=0, H=R=0%, AO unique 100% of positive-Phi states
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        r = cell(1.0, 0.0, rule)
        ao = r["unique_winner_frac"].get("AO", 0.0)
        ok = (
            r["mean_phi4_clamped"] <= 1e-12
            and r["node_inclusion"]["H"] <= 1e-12
            and r["node_inclusion"]["R"] <= 1e-12
            and abs(ao - 1.0) <= 1e-9
            and r["positive_phi_states"] > 0
        )
        h1_ok = h1_ok and ok
        h1_details[rule] = brief(r)

    # H2: at s_A=0, mean over s_H in {0.25, 0.50} of phi4 >= phi4 at s_H=0, for every rule
    h2_details = {}
    h2_ok = True
    for rule in RULES:
        base = cell(0.0, 0.0, rule)["mean_phi4_clamped"]
        mod = float(np.mean([cell(x, 0.0, rule)["mean_phi4_clamped"] for x in (0.25, 0.50)]))
        ok = mod >= base - 1e-12
        h2_ok = h2_ok and ok
        h2_details[rule] = {
            "phi4_by_sH_at_sA0": {str(x): cell(x, 0.0, rule)["mean_phi4_clamped"] for x in SH_GRID},
            "phi4_sH0": base,
            "phi4_moderate_mean": mod,
            "pass": ok,
        }

    # H3: (s_H in {0.50, 0.75}, s_A=0.0) -> unique HAOR win frac < 50% for all rules
    h3_details = {}
    h3_ok = True
    for x in (0.50, 0.75):
        for rule in RULES:
            r = cell(x, 0.0, rule)
            fr = r["unique_winner_frac"].get("HAOR", 0.0)
            ok = fr < 0.50
            h3_ok = h3_ok and ok
            h3_details[f"sH={x:.2f}_{rule}"] = dict(brief(r), HAOR_unique_frac=fr, passes=ok)

    # H4: grid rule ordering XOR > AND > MAJ; {A,O} inclusion s_A=0 > s_A=1 for every rule
    if not quick:
        mean_phi4_by_rule = {
            rule: float(np.mean([cell(sh, sa, rule)["mean_phi4_clamped"] for sh in SH_GRID for sa in SA_GRID]))
            for rule in RULES
        }
        ao_s0 = {
            rule: float(np.mean([(cell(sh, 0.0, rule)["node_inclusion"]["A"] + cell(sh, 0.0, rule)["node_inclusion"]["O"]) / 2 for sh in SH_GRID]))
            for rule in RULES
        }
        ao_s1 = {
            rule: float(np.mean([(cell(sh, 1.0, rule)["node_inclusion"]["A"] + cell(sh, 1.0, rule)["node_inclusion"]["O"]) / 2 for sh in SH_GRID]))
            for rule in RULES
        }
        hr_by_sh = {
            rule: {str(sh): float(np.mean([(cell(sh, sa, rule)["node_inclusion"]["H"] + cell(sh, sa, rule)["node_inclusion"]["R"]) / 2 for sa in SA_GRID])) for sh in SH_GRID}
            for rule in RULES
        }
        h4_ok = (
            mean_phi4_by_rule["XOR"] > mean_phi4_by_rule["AND"] > mean_phi4_by_rule["MAJ"]
            and all(ao_s0[rule] > ao_s1[rule] for rule in RULES)
        )
        h4_details = {
            "mean_phi4_by_rule": mean_phi4_by_rule,
            "mean_AO_inclusion_sA0": ao_s0,
            "mean_AO_inclusion_sA1": ao_s1,
            "mean_HR_inclusion_by_sH": hr_by_sh,
            "grid_phi4": {
                rule: {f"sH={sh:.2f},sA={sa:.2f}": cell(sh, sa, rule)["mean_phi4_clamped"] for sh in SH_GRID for sa in SA_GRID}
                for rule in RULES
            },
            "grid_unique_winners": {
                rule: {f"sH={sh:.2f},sA={sa:.2f}": cell(sh, sa, rule)["unique_winner_counts"] for sh in SH_GRID for sa in SA_GRID}
                for rule in RULES
            },
        }
    else:
        h4_ok = None
        h4_details = {"note": "skipped in --quick mode"}

    # H5: Monotonic noise decay across all 12 (corner, rule) curves
    if not quick:
        curves = {}
        mono_win_count = 0
        mono_phi4_count = 0
        non_mono_curves = []
        for sh, sa in NOISE_CORNERS:
            for rule in RULES:
                key_name = f"sH={sh:.2f}_sA={sa:.2f}_{rule}"
                win_vals = [cell(sh, sa, rule, e)["mean_winning_phi"] for e in NOISE_GRID]
                phi4_vals = [cell(sh, sa, rule, e)["mean_phi4_clamped"] for e in NOISE_GRID]
                mono_win = all(win_vals[i] >= win_vals[i + 1] - 1e-9 for i in range(len(win_vals) - 1)) and (win_vals[-1] <= 1e-12)
                mono_phi4 = all(phi4_vals[i] >= phi4_vals[i + 1] - 1e-9 for i in range(len(phi4_vals) - 1)) and (phi4_vals[-1] <= 1e-12)
                mono_win_count += int(mono_win)
                mono_phi4_count += int(mono_phi4)
                if not (mono_win and mono_phi4):
                    non_mono_curves.append(key_name)
                curves[key_name] = {
                    "eps": list(NOISE_GRID),
                    "mean_winning_phi": win_vals,
                    "mean_phi4_clamped": phi4_vals,
                    "unreachable_counts": [cell(sh, sa, rule, e)["unreachable_count"] for e in NOISE_GRID],
                    "monotonic_winning": mono_win,
                    "monotonic_phi4": mono_phi4,
                }
        h5_ok = (mono_win_count == 12) and (mono_phi4_count == 12)
        h5_details = {
            "monotonic_winning_curves": mono_win_count,
            "monotonic_phi4_curves": mono_phi4_count,
            "total_curves": 12,
            "non_monotonic_curves": non_mono_curves,
            "curves": curves,
        }
    else:
        h5_ok = None
        h5_details = {"note": "skipped in --quick mode"}

    # H6: >= 7 PyPhi 4.0 upstream defects reproduced + 0 site-packages files modified
    h6_ok = (audit["reproduced_count"] >= 7) and sha_match
    h6_details = {
        "reproduced_count": audit["reproduced_count"],
        "total_probes": audit["total_probes"],
        "pyphi_sha256_unchanged": sha_match,
    }

    hypotheses = {
        "H1": {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "details": h1_details},
        "H2": {"verdict": "SUPPORTED" if h2_ok else "REFUTED", "details": h2_details},
        "H3": {"verdict": "SUPPORTED" if h3_ok else "REFUTED", "details": h3_details},
        "H4": {"verdict": ("SKIPPED_QUICK" if h4_ok is None else ("SUPPORTED" if h4_ok else "REFUTED")), "details": h4_details},
        "H5": {"verdict": ("SKIPPED_QUICK" if h5_ok is None else ("SUPPORTED" if h5_ok else "REFUTED")), "details": h5_details},
        "H6": {"verdict": "SUPPORTED" if h6_ok else "REFUTED", "details": h6_details},
    }
    return hypotheses, controls


def main() -> None:
    parser = argparse.ArgumentParser(description="Node Self-Loop Memory & Institutional Inertia (n=4) IIT 4.0 Study")
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification subset (< 25 s)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = parser.parse_args()
    jobs = max(1, min(args.jobs, 2))

    t_start = time.perf_counter()
    sha_before = pyphi_tree_sha256()

    if args.quick:
        tasks = []
        for sh, sa in NOISE_CORNERS:
            for rule in RULES:
                tasks.append((sh, sa, rule, MAIN_EPS))
        # H2/H3 cells at s_A = 0.0
        for sh in (0.25, 0.50, 0.75):
            for rule in RULES:
                tasks.append((sh, 0.0, rule, MAIN_EPS))
        # Add 3 null networks at eps=0.50 for C1
        for rule in RULES:
            tasks.append((1.0, 0.0, rule, 0.50))
        c2_networks = [(1.0, 0.0, "XOR", MAIN_EPS)]
    else:
        task_set: set[tuple[float, float, str, float]] = set()
        for sh in SH_GRID:
            for sa in SA_GRID:
                for rule in RULES:
                    task_set.add((sh, sa, rule, MAIN_EPS))
        for sh, sa in NOISE_CORNERS:
            for rule in RULES:
                for eps in NOISE_GRID:
                    task_set.add((sh, sa, rule, eps))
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
            "study": "self_loop_inertia_stickiness_n4",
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

    print(f"STUDY: self_loop_inertia_stickiness_n4 ({'QUICK' if args.quick else 'FULL'})")
    print(f"NETWORKS: {len(records)} | SIA_CALLS: {total_sia_calls} | ELAPSED_S: {elapsed_s}")
    print(f"C1_TPM_CM_AND_NULL: {'PASS' if controls['C1']['pass'] else 'FAIL'} (max_null={controls['C1']['max_null_clamped_phi']:.6f}, tpm_ok={controls['C1']['all_tpms_match_analytical']}, cm_ok={controls['C1']['all_cms_match_spec']})")
    print(f"C2_RELABELING: {'PASS' if controls['C2']['pass'] else 'FAIL'} (raw_asym={controls['C2']['raw_asym_count']}/{controls['C2']['total_pairs']}, clamped_asym={controls['C2']['clamped_asym_count']}/{controls['C2']['total_pairs']})")
    print(f"C3_SHA256: {'PASS' if controls['C3']['pass'] else 'FAIL'} (files={controls['C3']['pyphi_file_count']}, sha_match={controls['C3']['sha256_unchanged']})")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{hk}: {hypotheses[hk]['verdict']}")
    print(f"PYPHI_AUDIT: {audit['reproduced_count']}/{audit['total_probes']} defects reproduced")
    if args.quick:
        print("QUICK OK")


if __name__ == "__main__":
    main()
