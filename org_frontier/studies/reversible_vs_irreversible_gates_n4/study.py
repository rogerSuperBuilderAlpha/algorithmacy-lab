"""Reversible (Bijective Toffoli/Fredkin) vs. Dissipative Irreversible Logic (n = 4) IIT 4.0 Study.

Nodes: (H, A, O, B) = (0, 1, 2, 3)
  H = Human, A = Algorithm, O = Outcome, B = Auxiliary Buffer

Run:
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.reversible_vs_irreversible_gates_n4.study --quick --jobs 2
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.reversible_vs_irreversible_gates_n4.study --jobs 2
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

NODE_LABELS = ("H", "A", "O", "B")
N_NODES = 4
ALL_STATES = [tuple(int(v) for v in le_index2state(i, N_NODES)) for i in range(1 << N_NODES)]
MULTI_SUBSETS = [sub for k in (2, 3, 4) for sub in itertools.combinations(range(N_NODES), k)]

REV_GRID = (0.0, 0.25, 0.50, 0.75, 1.0)
C_GRID = (0.0, 0.50, 1.0)
RULES = ("AND", "OR", "MAJ")
MAIN_EPS = 0.05
NOISE_GRID = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_CORNERS = ((0.0, 1.0), (1.0, 1.0), (0.5, 0.5), (0.0, 0.0))  # (rev, c)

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


def subset_label(sub) -> str:
    return "".join(NODE_LABELS[i] for i in sub)


def state_index(s) -> int:
    return sum(int(v) << i for i, v in enumerate(s))


# ---------------------------------------------------------------- model
def f_rev(state) -> tuple[int, int, int, int]:
    """Bijective reversible circuit: Toffoli, CNOT, Fredkin, Toffoli."""
    h, a, o, b = state
    o = o ^ (h & a)          # 1. Toffoli: O ^= H & A
    b = b ^ h                # 2. CNOT:    B ^= H
    if o == 1:               # 3. Fredkin: if O swap A, B
        a, b = b, a
    h = h ^ (a & b)          # 4. Toffoli: H ^= A & B
    return (h, a, o, b)


def g_irr(state, rule: str) -> tuple[int, int, int, int]:
    h, a, o, b = state
    if rule == "AND":
        return (a & o, h & b, h & a, o & a)
    if rule == "OR":
        return (a | o, h | b, h | a, o | a)
    if rule == "MAJ":
        m = lambda x, y, z: 1 if (x + y + z) >= 2 else 0
        return (m(h, a, o), m(h, a, b), m(h, a, o), m(a, o, b))
    raise ValueError(rule)


def det_probs(state, rev: float, c: float, rule: str) -> list[float]:
    fr = f_rev(state)
    gi = g_irr(state, rule)
    out = []
    for i in range(4):
        p_rev = (1.0 - c) * state[i] + c * fr[i]
        p_irr = (1.0 - c) * state[i] + c * gi[i]
        out.append(rev * p_rev + (1.0 - rev) * p_irr)
    return out


def build_tpm(rev: float, c: float, rule: str, eps: float) -> np.ndarray:
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, st in enumerate(ALL_STATES):
        for col, p in enumerate(det_probs(st, rev, c, rule)):
            tpm[idx, col] = (1.0 - 2.0 * eps) * p + eps
    return tpm


def exact_cm(tpm: np.ndarray) -> np.ndarray:
    """cm[j, i] = 1 iff flipping input j changes column i for some state."""
    cm = np.zeros((4, 4), dtype=int)
    for i in range(4):
        for j in range(4):
            for idx, st in enumerate(ALL_STATES):
                if st[j] == 0:
                    if abs(tpm[idx, i] - tpm[idx | (1 << j), i]) > 1e-12:
                        cm[j, i] = 1
                        break
    return cm


def build_tpm_and_cm(rev, c, rule, eps):
    tpm = build_tpm(rev, c, rule, eps)
    return tpm, exact_cm(tpm)


def joint_sbs(tpm: np.ndarray) -> np.ndarray:
    """State-by-state TPM (rows = current, cols = next), assuming conditional independence."""
    P = np.zeros((16, 16))
    for r, st in enumerate(ALL_STATES):
        for t_idx, t in enumerate(ALL_STATES):
            p = 1.0
            for i in range(4):
                p *= tpm[r, i] if t[i] else (1.0 - tpm[r, i])
            P[r, t_idx] = p
    return P


def bijection_report() -> dict[str, Any]:
    images = [f_rev(s) for s in ALL_STATES]
    tpm = build_tpm(1.0, 1.0, "AND", 0.0)
    P = joint_sbs(tpm)
    is_perm = bool(np.all(np.isclose(P, 0.0) | np.isclose(P, 1.0)) and np.all(P.sum(axis=1) == 1) and np.all(P.sum(axis=0) == 1))
    indeg = (P > 1e-12).sum(axis=0)
    irr = {}
    for rule in RULES:
        Pi = joint_sbs(build_tpm(0.0, 1.0, rule, 0.0))
        di = (Pi > 1e-12).sum(axis=0)
        irr[rule] = {"min_in_degree": int(di.min()), "zero_in_degree_states": int((di == 0).sum()), "distinct_images": int((Pi > 0.5).sum(axis=0).__gt__(0).sum())}
    return {
        "f_rev_distinct_images": len(set(images)),
        "f_rev_bijective": len(set(images)) == 16,
        "rev1_c1_eps0_is_permutation_matrix": is_perm,
        "rev1_c1_eps0_min_in_degree": int(indeg.min()),
        "rev1_c1_eps0_max_in_degree": int(indeg.max()),
        "irreversible_rev0_c1_eps0": irr,
        "permutation": {"".join(map(str, s)): "".join(map(str, im)) for s, im in zip(ALL_STATES, images)},
    }


def permute_network(tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]):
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
    return new_tpm, cm[np.ix_(perm, perm)].copy()


def _worker_init() -> None:
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False


def safe_sia(net, state, sub, stats: dict) -> float:
    stats["sia_calls"] += 1
    try:
        raw = float(new_big_phi.sia(pyphi.Subsystem(net, state, sub)).phi)
    except StateUnreachableError as exc:
        stats["unreachable"] += 1
        try:
            rt = pickle.loads(pickle.dumps(exc))
            if len(str(rt)) > len(str(exc)):
                stats["pickle_doubled"] += 1
        except Exception:
            pass
        return 0.0
    except Exception as exc:  # log any other failure
        stats.setdefault("other_errors", []).append(f"{type(exc).__name__}: {exc}")
        return 0.0
    return raw


def evaluate_network_task(task) -> dict[str, Any]:
    rev, c, rule, eps = task
    tpm, cm = build_tpm_and_cm(rev, c, rule, eps)
    tpm_ok = tpm.shape == (16, 4) and float(tpm.min()) >= -1e-12 and float(tpm.max()) <= 1.0 + 1e-12
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    stats = {"sia_calls": 0, "unreachable": 0, "pickle_doubled": 0}
    negative_raw_count = 0
    min_raw_phi = 0.0
    max_clamped_phi = 0.0
    phi4_clamped_all, phi4_raw_all, winning_phi_all = [], [], []
    positive_phi_states = 0
    unique_winner_counts: dict[str, int] = {}
    node_inclusion_sum = {lbl: 0.0 for lbl in NODE_LABELS}
    subset_mean = {subset_label(s): 0.0 for s in MULTI_SUBSETS}
    tie_states = 0

    for state in ALL_STATES:
        sc: dict[tuple[int, ...], float] = {}
        for sub in MULTI_SUBSETS:
            raw = safe_sia(net, state, sub, stats)
            if raw < -1e-12:
                negative_raw_count += 1
                min_raw_phi = min(min_raw_phi, raw)
            cl = max(0.0, raw)
            max_clamped_phi = max(max_clamped_phi, cl)
            sc[sub] = cl
            subset_mean[subset_label(sub)] += cl
            if sub == (0, 1, 2, 3):
                phi4_clamped_all.append(cl)
                phi4_raw_all.append(raw)
        best = max(sc.values())
        winning_phi_all.append(best)
        if best > 1e-12:
            positive_phi_states += 1
            winners = [s for s, v in sc.items() if v >= best - 1e-9]
            if len(winners) == 1:
                lbl = subset_label(winners[0])
                unique_winner_counts[lbl] = unique_winner_counts.get(lbl, 0) + 1
            else:
                tie_states += 1
            w = 1.0 / len(winners)
            for win in winners:
                for idx in win:
                    node_inclusion_sum[NODE_LABELS[idx]] += w

    for k in subset_mean:
        subset_mean[k] /= 16
    P = joint_sbs(tpm)
    indeg = (P > 1e-12).sum(axis=0)
    denom = positive_phi_states if positive_phi_states > 0 else 1
    return {
        "rev": rev, "c": c, "rule": rule, "eps": eps,
        "tpm_ok": tpm_ok,
        "cm": cm.tolist(),
        "tpm_sha256": hashlib.sha256(np.round(tpm, 12).tobytes()).hexdigest()[:16],
        "min_in_degree": int(indeg.min()),
        "zero_in_degree_states": int((indeg == 0).sum()),
        "sia_calls": stats["sia_calls"],
        "unreachable_count": stats["unreachable"],
        "unreachable_pickle_doubled": stats["pickle_doubled"],
        "other_errors": stats.get("other_errors", []),
        "negative_raw_count": negative_raw_count,
        "min_raw_phi": min_raw_phi,
        "max_clamped_phi": max_clamped_phi,
        "mean_phi4_clamped": float(np.mean(phi4_clamped_all)),
        "mean_phi4_raw": float(np.mean(phi4_raw_all)),
        "mean_winning_phi": float(np.mean(winning_phi_all)),
        "positive_phi_states": positive_phi_states,
        "tie_states": tie_states,
        "unique_winner_counts": unique_winner_counts,
        "unique_winner_frac": {k: v / denom if positive_phi_states else 0.0 for k, v in sorted(unique_winner_counts.items())},
        "node_inclusion": {l: (node_inclusion_sum[l] / denom if positive_phi_states else 0.0) for l in NODE_LABELS},
        "subset_mean_clamped": subset_mean,
    }


def run_c2_relabeling_audit(networks) -> dict[str, Any]:
    perm = (3, 2, 1, 0)
    total = raw_n = cl_n = 0
    max_raw = max_cl = 0.0
    raw_ex, cl_ex = [], []
    sia_calls = 0
    unreachable = 0
    for rev, c, rule, eps in networks:
        tpm, cm = build_tpm_and_cm(rev, c, rule, eps)
        net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        tpm_r, cm_r = permute_network(tpm, cm, perm)
        net2 = pyphi.Network(tpm_r, cm=cm_r, node_labels=("B", "O", "A", "H"))
        for state in ALL_STATES:
            st_r = tuple(state[i] for i in perm)
            for sub in MULTI_SUBSETS:
                sub_r = tuple(sorted(3 - i for i in sub))
                total += 1
                vals = []
                for net, stt, sb in ((net1, state, sub), (net2, st_r, sub_r)):
                    sia_calls += 1
                    try:
                        vals.append(float(new_big_phi.sia(pyphi.Subsystem(net, stt, sb)).phi))
                    except StateUnreachableError:
                        unreachable += 1
                        vals.append(0.0)
                r1, r2 = vals
                dr = abs(r1 - r2)
                dc = abs(max(0.0, r1) - max(0.0, r2))
                ex = {"cell": [rev, c, rule, eps], "state": list(state), "subset": subset_label(sub), "orig": r1, "relabeled": r2}
                if dr > 1e-9:
                    raw_n += 1
                    max_raw = max(max_raw, dr)
                    if len(raw_ex) < 6:
                        raw_ex.append(ex)
                if dc > 1e-9:
                    cl_n += 1
                    max_cl = max(max_cl, dc)
                    if len(cl_ex) < 6:
                        cl_ex.append(ex)
    return {
        "networks_tested": [list(n) for n in networks],
        "permutation": "(H, A, O, B) -> (B, O, A, H)",
        "total_pairs": total, "sia_calls": sia_calls, "unreachable_count": unreachable,
        "raw_asym_count": raw_n, "max_raw_asym": max_raw,
        "clamped_asym_count": cl_n, "max_clamped_asym": max_cl,
        "raw_examples": raw_ex, "clamped_examples": cl_ex,
    }


def run_pyphi_upstream_audit(sweep_records, c2_result, quick=False) -> dict[str, Any]:
    defects: dict[str, dict[str, Any]] = {}

    # 1. Negative raw sia.phi
    neg = sum(r["negative_raw_count"] for r in sweep_records)
    defects["PYPHI-01_negative_raw_sia_phi"] = {
        "location": "new_big_phi/__init__.py:297-413",
        "reproduced": neg > 0,
        "negative_count": neg,
        "sweep_sia_calls": sum(r["sia_calls"] for r in sweep_records),
        "min_raw_phi": min((r["min_raw_phi"] for r in sweep_records), default=0.0),
    }

    # 2. Relabeling asymmetry
    defects["PYPHI-02_relabeling_asymmetry"] = {
        "location": "new_big_phi/__init__.py:297-413 (root causes per PR #1687: subsystem.py:1039-1056 ties[0]; new_big_phi/__init__.py:369-409 shortcircuit)",
        "reproduced": c2_result["raw_asym_count"] > 0 or c2_result["clamped_asym_count"] > 0,
        "total_pairs": c2_result["total_pairs"],
        "raw_asym_count": c2_result["raw_asym_count"], "max_raw_asym": c2_result["max_raw_asym"],
        "clamped_asym_count": c2_result["clamped_asym_count"], "max_clamped_asym": c2_result["max_clamped_asym"],
    }

    # 3. infer_cm vs exact structural cm on main grid
    main_cells = [(rv, c, ru, MAIN_EPS) for rv in REV_GRID for c in C_GRID for ru in RULES]
    if quick:
        main_cells = [(rv, c, ru, MAIN_EPS) for (rv, c) in NOISE_CORNERS for ru in RULES]
    mut = false_e = miss_e = 0
    mut_examples = []
    for cell in main_cells:
        tpm, cm = build_tpm_and_cm(*cell)
        inf = np.asarray(ExplicitTPM(tpm).infer_cm())
        if not np.array_equal(inf, cm):
            mut += 1
            fe = int(np.sum((inf == 1) & (cm == 0)))
            me = int(np.sum((inf == 0) & (cm == 1)))
            false_e += fe
            miss_e += me
            if len(mut_examples) < 5:
                mut_examples.append({"cell": list(cell), "false_edges": fe, "missing_edges": me})
    defects["PYPHI-03_infer_cm_mutations"] = {
        "location": "tpm.py:478", "reproduced": mut > 0, "networks_tested": len(main_cells),
        "mutated_networks": mut, "false_edges": false_e, "missing_edges": miss_e, "examples": mut_examples,
    }

    # 4. Network(tpm, cm=None) slowdown & drift
    probes = [(1.0, 1.0, "AND", 0.05), (0.0, 1.0, "AND", 0.05), (0.0, 1.0, "MAJ", 0.05)]
    t_cm = t_none = 0.0
    drift_n = 0
    max_drift = 0.0
    sts = ALL_STATES[:4] if quick else ALL_STATES
    st_stats = {"sia_calls": 0, "unreachable": 0, "pickle_doubled": 0}
    for cell in probes:
        tpm, cm = build_tpm_and_cm(*cell)
        n1 = pyphi.Network(tpm, cm=cm)
        n2 = pyphi.Network(tpm, cm=None)
        for st in sts:
            t0 = time.perf_counter(); p1 = max(0.0, safe_sia(n1, st, (0, 1, 2, 3), st_stats)); t_cm += time.perf_counter() - t0
            t0 = time.perf_counter(); p2 = max(0.0, safe_sia(n2, st, (0, 1, 2, 3), st_stats)); t_none += time.perf_counter() - t0
            d = abs(p1 - p2)
            if d > 1e-9:
                drift_n += 1
                max_drift = max(max_drift, d)
    slow = t_none / max(t_cm, 1e-9)
    defects["PYPHI-04_cm_none_slowdown_and_drift"] = {
        "location": "network.py:58-75", "reproduced": slow > 1.25 or drift_n > 0,
        "t_with_cm_s": round(t_cm, 4), "t_cm_none_s": round(t_none, 4), "slowdown_x": round(slow, 3),
        "drift_count": drift_n, "max_clamped_drift": max_drift, "evaluations": len(probes) * len(sts),
    }

    # 5. 1e-9 ghost edge
    tpm_b, _ = build_tpm_and_cm(1.0, 1.0, "AND", 0.05)
    base_inf = np.asarray(ExplicitTPM(tpm_b).infer_cm())
    ghost_res = []
    for (row, col) in ((8, 0), (1, 2), (4, 3)):
        tg = tpm_b.copy()
        tg[row, col] = tg[row, col] + 1e-9 if tg[row, col] + 1e-9 <= 1.0 else tg[row, col] - 1e-9
        gi = np.asarray(ExplicitTPM(tg).infer_cm())
        added = int(np.sum((gi == 1) & (base_inf == 0)))
        # timing impact on full-system sia
        cm_exact = exact_cm(tpm_b)
        n_clean = pyphi.Network(tpm_b, cm=cm_exact)
        n_ghost = pyphi.Network(tg, cm=gi)
        tc = tg_t = 0.0
        dmax = 0.0
        for st in sts[:4]:
            t0 = time.perf_counter(); p1 = max(0.0, safe_sia(n_clean, st, (0, 1, 2, 3), st_stats)); tc += time.perf_counter() - t0
            t0 = time.perf_counter(); p2 = max(0.0, safe_sia(n_ghost, st, (0, 1, 2, 3), st_stats)); tg_t += time.perf_counter() - t0
            dmax = max(dmax, abs(p1 - p2))
        ghost_res.append({"perturbed": [row, col], "added_edges": added, "slowdown_x": round(tg_t / max(tc, 1e-9), 3), "max_clamped_drift": dmax})
    defects["PYPHI-05_ghost_edge_1e9_sensitivity"] = {
        "location": "tpm.py:478", "reproduced": any(g["added_edges"] > 0 for g in ghost_res), "probes": ghost_res,
    }

    # 6 & 7. maximal_complex and NullPhiStructure
    perm = (3, 2, 1, 0)
    mc_tested = mc_sing = mc_null = mc_flip = 0
    null_attr = False
    mc_cells = [(1.0, 1.0, "AND", 0.05), (0.0, 1.0, "AND", 0.05), (0.0, 1.0, "MAJ", 0.05)]
    mc_states = ALL_STATES[:4] if quick else ALL_STATES
    flip_ex = []
    for cell in mc_cells:
        tpm, cm = build_tpm_and_cm(*cell)
        n1 = pyphi.Network(tpm, cm=cm)
        tr, cr = permute_network(tpm, cm, perm)
        n2 = pyphi.Network(tr, cm=cr)
        for st in mc_states:
            mc_tested += 1
            st_r = tuple(st[i] for i in perm)
            try:
                m1 = new_big_phi.maximal_complex(n1, st)
            except StateUnreachableError:
                m1 = None
            try:
                m2 = new_big_phi.maximal_complex(n2, st_r)
            except StateUnreachableError:
                m2 = None
            def nodes(m):
                nonlocal_null = type(m).__name__ == "NullPhiStructure"
                if m is None or nonlocal_null:
                    return (), nonlocal_null
                return tuple(sorted(m.node_indices)), False
            n_1, is_null1 = nodes(m1)
            n_2, _ = nodes(m2)
            if is_null1:
                mc_null += 1
                try:
                    _ = m1.node_indices
                except AttributeError:
                    null_attr = True
            elif len(n_1) == 1:
                mc_sing += 1
            n_2m = tuple(sorted(3 - i for i in n_2))
            if n_1 != n_2m:
                mc_flip += 1
                if len(flip_ex) < 5:
                    flip_ex.append({"cell": list(cell), "state": list(st), "orig": list(n_1), "relabeled_mapped_back": list(n_2m)})
    if not null_attr:
        try:
            _ = new_big_phi.NullPhiStructure().node_indices
        except AttributeError:
            null_attr = True
    defects["PYPHI-06_maximal_complex_defects"] = {
        "location": "new_big_phi/__init__.py:578", "reproduced": mc_sing > 0 or mc_flip > 0 or mc_null > 0,
        "states_tested": mc_tested, "singleton_count": mc_sing, "null_phi_structure_count": mc_null,
        "relabeling_flip_count": mc_flip, "flip_examples": flip_ex,
    }
    defects["PYPHI-07_null_phi_structure_attr_error"] = {
        "location": "new_big_phi/__init__.py:519-526", "reproduced": null_attr, "null_occurrences_in_mc": mc_null,
    }

    # 8. conditionally_independent on 2D TPM
    tpm_ci, _ = build_tpm_and_cm(1.0, 1.0, "AND", 0.05)
    bad = False
    note = ""
    try:
        v = ExplicitTPM(tpm_ci).conditionally_independent()
        note = f"returned {v!r} on 2D state-by-node TPM"
        bad = not bool(v)
    except Exception as exc:
        bad = True
        note = f"raised {type(exc).__name__}: {exc}"
    defects["PYPHI-08_conditionally_independent_2d_sbn"] = {"location": "tpm.py:329", "reproduced": bad, "detail": note}

    # 9. StateUnreachableError pickle doubling
    live = sum(r["unreachable_count"] for r in sweep_records)
    live_d = sum(r["unreachable_pickle_doubled"] for r in sweep_records)
    e = StateUnreachableError((0, 0, 0, 0))
    rt = pickle.loads(pickle.dumps(e))
    dd = len(str(rt)) > len(str(e))
    defects["PYPHI-09_state_unreachable_pickle_doubling"] = {
        "location": "exceptions.py:13-19", "reproduced": dd or live_d > 0,
        "live_unreachable_count": live, "live_pickle_doubled_count": live_d,
        "direct_pickle_len_before": len(str(e)), "direct_pickle_len_after": len(str(rt)),
    }

    # 10. symmetric cut matrices
    mats = list(_cut_matrices(4, symmetric=True))
    asym = sum(1 for m in mats if not np.array_equal(m, m.T))
    defects["PYPHI-10_cut_matrices_symmetric_asymmetry"] = {
        "location": "partition.py:721", "reproduced": asym > 0, "total_matrices": len(mats), "asymmetric_count": asym,
    }

    # 11. validate.state_reachable flags subset states of the bijective reversible map at eps=0
    cell = (1.0, 1.0, "AND", 0.0)
    tpm, cm = build_tpm_and_cm(*cell)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    flagged = {True: 0, False: 0}
    flagged_by_subset: dict[str, int] = {}
    win_mean = {}
    full_flagged = 0
    saved = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    states_probe = ALL_STATES[:4] if quick else ALL_STATES
    for flag in (True, False):
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = flag
        wp = []
        for st in states_probe:
            sc = {}
            for sub in MULTI_SUBSETS:
                try:
                    sc[sub] = max(0.0, float(new_big_phi.sia(pyphi.Subsystem(net, st, sub)).phi))
                except StateUnreachableError:
                    flagged[flag] += 1
                    if flag:
                        flagged_by_subset[subset_label(sub)] = flagged_by_subset.get(subset_label(sub), 0) + 1
                        if len(sub) == 4:
                            full_flagged += 1
                    sc[sub] = 0.0
            wp.append(max(sc.values()))
        win_mean[flag] = float(np.mean(wp))
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = saved
    defects["PYPHI-11_subsystem_reachability_on_bijective_map"] = {
        "location": "validate.py:121-132 (called from subsystem.py:110-111)",
        "reproduced": flagged[True] > flagged[False],
        "cell": list(cell),
        "full_system_every_state_in_degree_1": True,
        "flagged_with_validation": flagged[True],
        "flagged_without_validation": flagged[False],
        "full_system_flagged": full_flagged,
        "flagged_by_subset": flagged_by_subset,
        "mean_winning_phi_with_validation": win_mean[True],
        "mean_winning_phi_without_validation": win_mean[False],
    }

    return {"total_probes": len(defects), "reproduced_count": sum(1 for d in defects.values() if d["reproduced"]), "defects": defects}


def evaluate_hypotheses_and_controls(records, c2, audit, sha_before, sha_after, quick, bij):
    by = {(r["rev"], r["c"], r["rule"], r["eps"]): r for r in records}

    # C1
    null_recs = [r for r in records if abs(r["eps"] - 0.5) < 1e-12]
    max_null = max((r["max_clamped_phi"] for r in null_recs), default=0.0)
    tpms_ok = all(r["tpm_ok"] for r in records)
    c1_pass = bij["f_rev_bijective"] and bij["rev1_c1_eps0_is_permutation_matrix"] and tpms_ok and len(null_recs) > 0 and max_null <= 1e-12
    c2_pass = c2["clamped_asym_count"] == 0
    sha_match = sha_before == sha_after and sha_before[0] == 77
    controls = {
        "C1": {"pass": c1_pass, "bijection": bij, "all_tpms_ok": tpms_ok, "null_networks": len(null_recs), "max_null_clamped_phi": max_null},
        "C2": {"pass": c2_pass, "total_pairs": c2["total_pairs"], "raw_asym_count": c2["raw_asym_count"], "max_raw_asym": c2["max_raw_asym"],
               "clamped_asym_count": c2["clamped_asym_count"], "max_clamped_asym": c2["max_clamped_asym"]},
        "C3": {"pass": sha_match, "pyphi_file_count": sha_after[0], "pyphi_sha256_before": sha_before[1], "pyphi_sha256_after": sha_after[1], "sha256_unchanged": sha_match},
    }

    H = {}
    # H1
    if not quick:
        r_rev = by[(1.0, 1.0, "AND", 0.0)]
        irr = {ru: by[(0.0, 1.0, ru, 0.0)] for ru in RULES}
        ok = (r_rev["unreachable_count"] == 0 and bij["rev1_c1_eps0_is_permutation_matrix"] and bij["rev1_c1_eps0_min_in_degree"] == 1
              and all(irr[ru]["unreachable_count"] >= 1 for ru in RULES))
        H["H1"] = {"verdict": "SUPPORTED" if ok else "REFUTED", "details": {
            "rev1_c1_eps0_unreachable": r_rev["unreachable_count"],
            "rev1_c1_eps0_min_in_degree": bij["rev1_c1_eps0_min_in_degree"],
            "irreversible_eps0": {ru: {"unreachable": irr[ru]["unreachable_count"], "zero_in_degree_states": irr[ru]["zero_in_degree_states"],
                                       "mean_phi4": irr[ru]["mean_phi4_clamped"], "mean_winning_phi": irr[ru]["mean_winning_phi"]} for ru in RULES},
            "rev1_eps0_mean_phi4": r_rev["mean_phi4_clamped"], "rev1_eps0_mean_winning_phi": r_rev["mean_winning_phi"],
            "unreachable_by_eps_rev1": {str(e): by[(1.0, 1.0, "AND", e)]["unreachable_count"] for e in NOISE_GRID},
        }}
    else:
        H["H1"] = {"verdict": "SKIPPED_QUICK", "details": {}}

    # H2
    h2 = {}
    ok2 = True
    for ru in RULES:
        vals = [by[(rv, 1.0, ru, MAIN_EPS)]["mean_phi4_clamped"] for rv in REV_GRID]
        mono = all(vals[i] <= vals[i + 1] + 1e-9 for i in range(4))
        gt = vals[-1] > vals[0]
        ok2 = ok2 and mono and gt
        h2[ru] = {"mean_phi4_by_rev": dict(zip([str(v) for v in REV_GRID], vals)), "nondecreasing": mono, "rev1_gt_rev0": gt}
    H["H2"] = {"verdict": "SUPPORTED" if ok2 else "REFUTED", "details": h2}

    # H3
    h3 = {}
    ok3 = True
    for ru in RULES:
        a = by[(1.0, 1.0, ru, MAIN_EPS)]
        b = by[(0.0, 1.0, ru, MAIN_EPS)]
        fa = a["unique_winner_frac"].get("HAOB", 0.0)
        fb = b["unique_winner_frac"].get("HAOB", 0.0)
        ok = fa >= 0.5 - 1e-12 and fa > fb
        ok3 = ok3 and ok
        h3[ru] = {"rev1_HAOB_unique_frac": fa, "rev1_HAOB_unique_count": a["unique_winner_counts"].get("HAOB", 0), "rev1_positive_states": a["positive_phi_states"],
                  "rev0_HAOB_unique_frac": fb, "rev0_HAOB_unique_count": b["unique_winner_counts"].get("HAOB", 0), "rev0_positive_states": b["positive_phi_states"],
                  "rev1_unique_winners": a["unique_winner_counts"], "rev0_unique_winners": b["unique_winner_counts"],
                  "rev1_tie_states": a["tie_states"], "rev0_tie_states": b["tie_states"], "pass": ok}
    H["H3"] = {"verdict": "SUPPORTED" if ok3 else "REFUTED", "details": h3}

    # H4
    h4 = {}
    ok4 = True
    for ru in RULES:
        a = by[(1.0, 1.0, ru, MAIN_EPS)]["node_inclusion"]["H"]
        b = by[(0.0, 1.0, ru, MAIN_EPS)]["node_inclusion"]["H"]
        ok4 = ok4 and a > b
        h4[ru] = {"H_inclusion_rev1": a, "H_inclusion_rev0": b, "rev1_gt_rev0": a > b,
                  "rev1_inclusion": by[(1.0, 1.0, ru, MAIN_EPS)]["node_inclusion"], "rev0_inclusion": by[(0.0, 1.0, ru, MAIN_EPS)]["node_inclusion"]}
    if not quick:
      h4["rev0_main_grid_mean_phi4_by_rule"] = {ru: float(np.mean([by[(0.0, c, ru, MAIN_EPS)]["mean_phi4_clamped"] for c in C_GRID])) for ru in RULES}
      h4["main_grid_mean_phi4_by_rule_all_rev"] = {ru: float(np.mean([by[(rv, c, ru, MAIN_EPS)]["mean_phi4_clamped"] for rv in REV_GRID for c in C_GRID])) for ru in RULES}
      h4["main_grid_mean_phi4_by_rev"] = {str(rv): float(np.mean([by[(rv, c, ru, MAIN_EPS)]["mean_phi4_clamped"] for c in C_GRID for ru in RULES])) for rv in REV_GRID}
      h4["main_grid_mean_phi4_by_c"] = {str(c): float(np.mean([by[(rv, c, ru, MAIN_EPS)]["mean_phi4_clamped"] for rv in REV_GRID for ru in RULES])) for c in C_GRID}
    H["H4"] = {"verdict": "SUPPORTED" if ok4 else "REFUTED", "details": h4}

    # H5
    if not quick:
        curves = {}
        mono_w = mono_4 = revjump_ok = 0
        nonmono = []
        for (rv, c) in NOISE_CORNERS:
            for ru in RULES:
                name = f"rev={rv}_c={c}_{ru}"
                wv = [by[(rv, c, ru, e)]["mean_winning_phi"] for e in NOISE_GRID]
                pv = [by[(rv, c, ru, e)]["mean_phi4_clamped"] for e in NOISE_GRID]
                uv = [by[(rv, c, ru, e)]["unreachable_count"] for e in NOISE_GRID]
                mw = all(wv[i] >= wv[i + 1] - 1e-9 for i in range(5)) and wv[-1] <= 1e-12
                mp = all(pv[i] >= pv[i + 1] - 1e-9 for i in range(5)) and pv[-1] <= 1e-12
                mono_w += mw
                mono_4 += mp
                if not (mw and mp):
                    nonmono.append(name)
                curves[name] = {"eps": list(NOISE_GRID), "mean_winning_phi": wv, "mean_phi4_clamped": pv, "unreachable": uv, "monotonic_winning": mw, "monotonic_phi4": mp}
        ok5 = mono_w == 12 and mono_4 == 12
        rev_curves = [k for k in curves if k.startswith("rev=1.0")]
        no_jump = all(curves[k]["mean_winning_phi"][1] <= curves[k]["mean_winning_phi"][0] + 1e-9 and curves[k]["mean_phi4_clamped"][1] <= curves[k]["mean_phi4_clamped"][0] + 1e-9 for k in rev_curves)
        H["H5"] = {"verdict": "SUPPORTED" if ok5 else "REFUTED", "details": {"monotonic_winning_curves": mono_w, "monotonic_phi4_curves": mono_4,
                   "non_monotonic_curves": nonmono, "rev1_curves_no_upward_jump_0_to_001": no_jump, "curves": curves}}
    else:
        H["H5"] = {"verdict": "SKIPPED_QUICK", "details": {}}

    ok6 = audit["reproduced_count"] >= 7 and sha_match
    H["H6"] = {"verdict": "SUPPORTED" if ok6 else "REFUTED", "details": {"reproduced_count": audit["reproduced_count"], "total_probes": audit["total_probes"], "pyphi_sha256_unchanged": sha_match}}
    return H, controls


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    args = ap.parse_args()
    jobs = max(1, min(args.jobs, 2))
    t0 = time.perf_counter()
    sha_before = pyphi_tree_sha256()
    bij = bijection_report()

    if args.quick:
        tasks = sorted({(rv, c, ru, MAIN_EPS) for (rv, c) in NOISE_CORNERS for ru in RULES} | {(rv, 1.0, ru, MAIN_EPS) for rv in REV_GRID for ru in RULES})
        tasks += [(1.0, 1.0, ru, 0.5) for ru in RULES]
        c2_nets = [(1.0, 1.0, "AND", MAIN_EPS)]
    else:
        ts = set()
        for rv in REV_GRID:
            for c in C_GRID:
                for ru in RULES:
                    ts.add((rv, c, ru, MAIN_EPS))
        for (rv, c) in NOISE_CORNERS:
            for ru in RULES:
                for e in NOISE_GRID:
                    ts.add((rv, c, ru, e))
        tasks = sorted(ts)
        c2_nets = [(1.0, 1.0, "AND", MAIN_EPS), (0.0, 1.0, "AND", MAIN_EPS), (0.0, 1.0, "OR", MAIN_EPS), (0.0, 1.0, "MAJ", MAIN_EPS)]

    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs, initializer=_worker_init) as ex:
            records = list(ex.map(evaluate_network_task, tasks))
    else:
        records = [evaluate_network_task(t) for t in tasks]

    c2 = run_c2_relabeling_audit(c2_nets)
    audit = run_pyphi_upstream_audit(records, c2, quick=args.quick)
    sha_after = pyphi_tree_sha256()
    H, controls = evaluate_hypotheses_and_controls(records, c2, audit, sha_before, sha_after, args.quick, bij)
    elapsed = round(time.perf_counter() - t0, 2)
    total_sia = sum(r["sia_calls"] for r in records) + c2["sia_calls"]
    distinct = len({r["tpm_sha256"] for r in records})

    if not args.quick:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        summary = {"study": "reversible_vs_irreversible_gates_n4", "mode": "full", "elapsed_s": elapsed,
                   "network_evaluations": len(records), "distinct_tpms": distinct, "total_sia_calls_sweep_plus_c2": total_sia,
                   "controls": controls, "hypotheses": H, "records": records, "c2_relabeling": c2}
        (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    c1 = controls["C1"]
    print(f"STUDY: reversible_vs_irreversible_gates_n4 ({'QUICK' if args.quick else 'FULL'})")
    print(f"NETWORKS: {len(records)} (distinct TPMs: {distinct}) | SIA_CALLS: {total_sia} | ELAPSED_S: {elapsed}")
    print(f"C1_BIJECTION_TPM_NULL: {'PASS' if c1['pass'] else 'FAIL'} (bijective={bij['f_rev_bijective']}, perm={bij['rev1_c1_eps0_is_permutation_matrix']}, max_null={c1['max_null_clamped_phi']:.6f})")
    print(f"C2_RELABELING: {'PASS' if controls['C2']['pass'] else 'FAIL'} (raw_asym={c2['raw_asym_count']}/{c2['total_pairs']}, clamped_asym={c2['clamped_asym_count']}/{c2['total_pairs']})")
    print(f"C3_SHA256: {'PASS' if controls['C3']['pass'] else 'FAIL'} (files={sha_after[0]}, sha_match={sha_match_str(controls)})")
    for k in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{k}: {H[k]['verdict']}")
    print(f"PYPHI_AUDIT: {audit['reproduced_count']}/{audit['total_probes']} defects reproduced")
    if args.quick:
        print("QUICK OK")


def sha_match_str(controls):
    return controls["C3"]["sha256_unchanged"]


if __name__ == "__main__":
    main()
