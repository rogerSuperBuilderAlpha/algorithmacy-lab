#!/usr/bin/env python3
"""Asymmetric Veto & Executive Bypass Escalation Chain (n = 4).

Exact IIT 4.0 study using pyphi.new_big_phi.sia() over all 11 multi-node subsets
and all 16 states per 4-node network, plus Controls C1-C3 and a PyPhi 4.0
upstream software-engineering defect audit.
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

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")

import numpy as np
import pyphi
from pyphi import exceptions, new_big_phi, partition
from pyphi.network import Network
from pyphi.subsystem import Subsystem
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False

NODES = ("P", "M", "A", "E")
N = 4
RULES = ("AND", "XOR", "MAJ")
G_GRID = (0.0, 0.25, 0.50, 0.75, 1.0)
B_GRID = (0.0, 0.50, 1.0)
CORNERS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
EPS_SWEEP = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
MULTI_SUBSETS = tuple(
    sub
    for k in range(2, N + 1)
    for sub in itertools.combinations(range(N), k)
)
ALL_STATES = tuple(
    tuple((idx >> i) & 1 for i in range(N))
    for idx in range(1 << N)
)
TOL = 1e-9
REL_TOL = 1e-6


def pyphi_source_fingerprint() -> dict:
    p = pathlib.Path(pyphi.__file__).parent
    files = sorted(p.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(p)).encode())
        h.update(f.read_bytes())
    return {
        "pyphi_dir": str(p),
        "py_file_count": len(files),
        "sha256": h.hexdigest(),
    }


def rule2(rule: str, x: int, y: int) -> float:
    if rule == "AND":
        return float(x & y)
    if rule == "XOR":
        return float(x ^ y)
    if rule == "MAJ":
        s = x + y
        return 1.0 if s == 2 else (0.5 if s == 1 else 0.0)
    raise ValueError(f"Unknown rule: {rule}")


def rule3(rule: str, x: int, y: int, z: int) -> float:
    if rule == "AND":
        return float(x & y & z)
    if rule == "XOR":
        return float(x ^ y ^ z)
    if rule == "MAJ":
        return 1.0 if (x + y + z) >= 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(g: float, b: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 2D state-by-node TPM (16 x 4, little-endian) and analytical CM."""
    tpm = np.zeros((1 << N, N), dtype=float)
    for idx, (P, M, A, E) in enumerate(ALL_STATES):
        q_P = (1.0 - g) * rule2(rule, M, E) + g * rule3(rule, M, A, E)
        q_M = (1.0 - b) * rule2(rule, P, E) + b * float(M)
        q_A = g * rule2(rule, P, M) + (1.0 - g) * 0.5
        q_E = (1.0 - g) * ((1.0 - b) * float(M) + b * float(P)) + g * (
            (1.0 - b) * rule2(rule, M, A) + b * rule2(rule, P, A)
        )
        qs = (q_P, q_M, q_A, q_E)
        for i, q in enumerate(qs):
            tpm[idx, i] = (1.0 - eps) * q + eps * (1.0 - q)

    cm = np.zeros((N, N), dtype=int)
    for j in range(N):
        bit = 1 << j
        for i in range(N):
            for idx in range(1 << N):
                if abs(tpm[idx, i] - tpm[idx ^ bit, i]) > 1e-12:
                    cm[j, i] = 1
                    break
    return tpm, cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new_node k corresponds to old_node perm[k]."""
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << N):
        new_state = tuple((new_idx >> k) & 1 for k in range(N))
        old_state = [0] * N
        for k, old_i in enumerate(perm):
            old_state[old_i] = new_state[k]
        old_idx = sum(old_state[i] << i for i in range(N))
        for k, old_i in enumerate(perm):
            new_tpm[new_idx, k] = tpm[old_idx, old_i]

    new_cm = np.zeros_like(cm)
    for k1, old_1 in enumerate(perm):
        for k2, old_2 in enumerate(perm):
            new_cm[k1, k2] = cm[old_1, old_2]
    return new_tpm, new_cm


def subset_name(sub: tuple[int, ...]) -> str:
    return "".join(NODES[i] for i in sub)


def evaluate_network_worker(task: tuple) -> dict:
    """Evaluate all 11 multi-node subsets x 16 states for one (g, b, rule, eps) network."""
    g, b, rule, eps = task
    tpm, cm = build_tpm_and_cm(g, b, rule, eps)
    net = Network(tpm, cm=cm, node_labels=NODES)

    total_sia_calls = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    unreachable_count = 0
    unreachable_pickle_doubled = 0

    phi4_clamped_vals = []
    win_phi_vals = []
    pos_win_states = 0
    unique_winner_counts: dict[str, int] = {}
    node_inclusions = {lbl: 0 for lbl in NODES}
    tie_states = 0
    max_clamped_phi = 0.0

    for s_idx, state in enumerate(ALL_STATES):
        state_best = 0.0
        state_winners: list[tuple[int, ...]] = []
        state_reachable = True
        state_phi4 = None

        for sub in MULTI_SUBSETS:
            try:
                subsys = Subsystem(net, state, sub)
                res = new_big_phi.sia(subsys)
                total_sia_calls += 1
                raw = float(res.phi)
            except exceptions.StateUnreachableError as err:
                unreachable_count += 1
                # Check pickle doubling live on first occurrence in worker
                if unreachable_pickle_doubled == 0:
                    rt = pickle.loads(pickle.dumps(err))
                    if len(str(rt)) > len(str(err)) or (
                        isinstance(rt.args, tuple)
                        and len(rt.args) >= 1
                        and str(rt.args[0]) != str(err.args[0])
                    ):
                        unreachable_pickle_doubled += 1
                state_reachable = False
                break

            if raw < -TOL:
                neg_raw_count += 1
            if raw < min_raw_phi:
                min_raw_phi = raw

            clamped = max(0.0, raw)
            if clamped > max_clamped_phi:
                max_clamped_phi = clamped
            if len(sub) == N:
                state_phi4 = clamped

            if clamped > state_best + TOL:
                state_best = clamped
                state_winners = [sub]
            elif clamped > TOL and abs(clamped - state_best) <= TOL:
                state_winners.append(sub)

        if not state_reachable:
            continue

        phi4_clamped_vals.append(state_phi4 if state_phi4 is not None else 0.0)
        win_phi_vals.append(state_best)

        if state_best > TOL:
            pos_win_states += 1
            if len(state_winners) == 1:
                wname = subset_name(state_winners[0])
                unique_winner_counts[wname] = unique_winner_counts.get(wname, 0) + 1
            else:
                tie_states += 1
                wname = "|".join(sorted(subset_name(w) for w in state_winners))
                unique_winner_counts[wname] = unique_winner_counts.get(wname, 0) + 1

            # Node inclusion: fraction of positive-Phi states where node is in at least one winning complex
            included_nodes = set().union(*state_winners)
            for idx_n in included_nodes:
                node_inclusions[NODES[idx_n]] += 1

    n_reach = len(win_phi_vals)
    node_inc_pct = {
        lbl: (100.0 * node_inclusions[lbl] / pos_win_states if pos_win_states > 0 else 0.0)
        for lbl in NODES
    }
    unique_4node = unique_winner_counts.get("PMAE", 0)
    unique_4node_pct = (100.0 * unique_4node / pos_win_states) if pos_win_states > 0 else 0.0

    return {
        "g": g,
        "b": b,
        "rule": rule,
        "eps": eps,
        "cm_edges": int(cm.sum()),
        "reachable_states": n_reach,
        "unreachable_exceptions": unreachable_count,
        "unreachable_pickle_doubled": unreachable_pickle_doubled,
        "sia_calls": total_sia_calls,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "max_clamped_phi": max_clamped_phi,
        "mean_phi4": float(np.mean(phi4_clamped_vals)) if phi4_clamped_vals else 0.0,
        "mean_win_phi": float(np.mean(win_phi_vals)) if win_phi_vals else 0.0,
        "pos_win_states": pos_win_states,
        "tie_states": tie_states,
        "unique_4node_states": unique_4node,
        "unique_4node_pct": unique_4node_pct,
        "winner_counts": unique_winner_counts,
        "node_inclusion_pct": node_inc_pct,
    }


def run_control_c1() -> dict:
    """C1: Decoupled null (CM = I_4, self-loops with eps = 0.05)."""
    eps = 0.05
    tpm = np.zeros((1 << N, N), dtype=float)
    for idx, state in enumerate(ALL_STATES):
        for i in range(N):
            q = float(state[i])
            tpm[idx, i] = (1.0 - eps) * q + eps * (1.0 - q)
    cm = np.eye(N, dtype=int)
    net = Network(tpm, cm=cm, node_labels=NODES)
    max_clamped = 0.0
    neg_raw = 0
    min_raw = 0.0
    calls = 0
    for state in ALL_STATES:
        for sub in MULTI_SUBSETS:
            res = new_big_phi.sia(Subsystem(net, state, sub))
            calls += 1
            raw = float(res.phi)
            if raw < -TOL:
                neg_raw += 1
            if raw < min_raw:
                min_raw = raw
            max_clamped = max(max_clamped, max(0.0, raw))
    return {
        "pass": max_clamped <= TOL,
        "max_clamped_phi": max_clamped,
        "sia_calls": calls,
        "neg_raw_count": neg_raw,
        "min_raw_phi": min_raw,
    }


def run_control_c2_worker(task: tuple) -> dict:
    """C2: Node-relabeling invariance under reversal (3, 2, 1, 0) for one corner."""
    g, b, rule, eps, quick = task
    perm = (3, 2, 1, 0)
    inv_perm = {old_i: new_k for new_k, old_i in enumerate(perm)}

    tpm, cm = build_tpm_and_cm(g, b, rule, eps)
    tpm_p, cm_p = permute_tpm_and_cm(tpm, cm, perm)
    net = Network(tpm, cm=cm, node_labels=NODES)
    net_p = Network(tpm_p, cm=cm_p, node_labels=tuple(NODES[i] for i in perm))

    raw_asym = 0
    clamped_asym = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    worst_clamped_example = None
    calls = 0
    neg_raw = 0
    min_raw = 0.0

    # Also test maximal_complex() singletons & relabeling flips + NullPhiStructure
    mc_singletons = 0
    mc_flips = 0
    mc_null_phi_attr_err = 0

    for state in ALL_STATES:
        state_p = tuple(state[old_i] for old_i in perm)
        for sub in MULTI_SUBSETS:
            sub_p = tuple(sorted(inv_perm[i] for i in sub))
            r1 = float(new_big_phi.sia(Subsystem(net, state, sub)).phi)
            r2 = float(new_big_phi.sia(Subsystem(net_p, state_p, sub_p)).phi)
            calls += 2
            for rv in (r1, r2):
                if rv < -TOL:
                    neg_raw += 1
                if rv < min_raw:
                    min_raw = rv
            c1, c2 = max(0.0, r1), max(0.0, r2)
            rd = abs(r1 - r2)
            cd = abs(c1 - c2)
            if rd > REL_TOL:
                raw_asym += 1
                if rd > max_raw_diff:
                    max_raw_diff = rd
            if cd > REL_TOL:
                clamped_asym += 1
                if cd > max_clamped_diff:
                    max_clamped_diff = cd
                    worst_clamped_example = {
                        "g": g, "b": b, "rule": rule,
                        "state": list(state),
                        "subset": subset_name(sub),
                        "orig_clamped": c1, "perm_clamped": c2,
                        "orig_raw": r1, "perm_raw": r2,
                    }

        # maximal_complex() probe on state and permuted state
        if quick and state not in ((0, 0, 0, 0), (1, 0, 1, 0), (0, 1, 0, 1), (1, 1, 1, 1)):
            continue
        mc1 = new_big_phi.maximal_complex(net, state)
        mc2 = new_big_phi.maximal_complex(net_p, state_p)
        if isinstance(mc1, new_big_phi.NullPhiStructure):
            try:
                _ = mc1.node_indices
            except AttributeError:
                mc_null_phi_attr_err += 1
            s1 = ()
        else:
            s1 = tuple(sorted(mc1.node_indices))
            if len(s1) == 1:
                mc_singletons += 1

        if isinstance(mc2, new_big_phi.NullPhiStructure):
            s2 = ()
        else:
            s2 = tuple(sorted(perm[k] for k in mc2.node_indices))

        if s1 != s2:
            mc_flips += 1

    return {
        "g": g, "b": b, "rule": rule, "eps": eps,
        "pairs_checked": len(ALL_STATES) * len(MULTI_SUBSETS),
        "sia_calls": calls,
        "neg_raw_count": neg_raw,
        "min_raw_phi": min_raw,
        "raw_asym": raw_asym,
        "clamped_asym": clamped_asym,
        "max_raw_diff": max_raw_diff,
        "max_clamped_diff": max_clamped_diff,
        "worst_clamped_example": worst_clamped_example,
        "mc_states": 4 if quick else len(ALL_STATES),
        "mc_singletons": mc_singletons,
        "mc_flips": mc_flips,
        "mc_null_phi_attr_err": mc_null_phi_attr_err,
    }


def run_pyphi_standalone_probes(main_tasks: list[tuple], quick: bool = False) -> dict:
    """Run targeted PyPhi 4.0 upstream software-engineering probes."""
    # 1. infer_cm() round-trip drift across all main_tasks
    infer_mutated = 0
    infer_false_edges = 0
    infer_missed_edges = 0
    for g, b, rule, eps in main_tasks:
        tpm, cm = build_tpm_and_cm(g, b, rule, eps)
        inferred = ExplicitTPM(tpm).infer_cm()
        if not np.array_equal(inferred, cm):
            infer_mutated += 1
            infer_false_edges += int(np.sum((inferred == 1) & (cm == 0)))
            infer_missed_edges += int(np.sum((inferred == 0) & (cm == 1)))

    # 2. Network(tpm, cm=None) slowdown & drift on (1.0, 0.0, XOR, 0.05)
    tpm_x, cm_x = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    net_explicit = Network(tpm_x, cm=cm_x, node_labels=NODES)
    net_none = Network(tpm_x, cm=None, node_labels=NODES)
    t0 = time.perf_counter()
    probe_states = ((0, 0, 0, 0), (1, 0, 1, 0)) if quick else ALL_STATES
    phis_exp = [float(new_big_phi.sia(Subsystem(net_explicit, st, (0, 1, 2, 3))).phi) for st in probe_states]
    dt_exp = time.perf_counter() - t0
    t1 = time.perf_counter()
    phis_none = [float(new_big_phi.sia(Subsystem(net_none, st, (0, 1, 2, 3))).phi) for st in probe_states]
    dt_none = time.perf_counter() - t1
    cm_none_slowdown = dt_none / max(dt_exp, 1e-9)
    cm_none_max_drift = max(abs(a - b) for a, b in zip(phis_exp, phis_none))

    # 3. conditionally_independent() probe on state-by-node TPM
    ci_exc = None
    ci_result = None
    try:
        ci_result = bool(ExplicitTPM(tpm_x).conditionally_independent())
    except Exception as exc:
        ci_exc = f"{type(exc).__name__}: {exc}"

    # 4. StateUnreachableError pickle doubling probe (direct unit test)
    orig_err = exceptions.StateUnreachableError((0, 0, 0, 0))
    rt_err = pickle.loads(pickle.dumps(orig_err))
    pickle_doubled = (str(rt_err) != str(orig_err)) or (len(str(rt_err)) > len(str(orig_err)))

    # 5. _cut_matrices(4, symmetric=True) asymmetry probe
    mats = list(partition._cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))

    # 6. NullPhiStructure attribute probe
    nps = new_big_phi.NullPhiStructure()
    nps_attr_errors = []
    for attr in ("node_indices", "subsystem", "distinctions"):
        try:
            getattr(nps, attr)
        except AttributeError:
            nps_attr_errors.append(attr)

    return {
        "infer_cm": {
            "source": "pyphi/tpm.py:478-488",
            "networks_tested": len(main_tasks),
            "mutated_count": infer_mutated,
            "false_edges_added": infer_false_edges,
            "missed_edges": infer_missed_edges,
            "reproduced": infer_mutated > 0,
        },
        "cm_none": {
            "source": "pyphi/network.py:58-75, 94-106",
            "explicit_cm_edges": int(cm_x.sum()),
            "none_cm_edges": int(net_none.cm.sum()),
            "explicit_s": round(dt_exp, 4),
            "none_s": round(dt_none, 4),
            "slowdown_x": round(cm_none_slowdown, 3),
            "max_phi_drift": round(cm_none_max_drift, 6),
            "reproduced": (cm_none_slowdown > 1.2) or (cm_none_max_drift > 1e-6) or (int(net_none.cm.sum()) > int(cm_x.sum())),
        },
        "conditionally_independent": {
            "source": "pyphi/tpm.py:329-347",
            "result": ci_result,
            "exception": ci_exc,
            "reproduced": (ci_exc is not None) or (ci_result is False),
        },
        "state_unreachable_pickle": {
            "source": "pyphi/exceptions.py:13-19",
            "orig_str": str(orig_err),
            "unpickled_str": str(rt_err),
            "doubled": pickle_doubled,
            "reproduced": pickle_doubled,
        },
        "cut_matrices_symmetric": {
            "source": "pyphi/partition.py:721-745",
            "total_matrices": len(mats),
            "asymmetric_count": asym_mats,
            "reproduced": asym_mats > 0,
        },
        "null_phi_structure": {
            "source": "pyphi/new_big_phi/__init__.py:519-526",
            "missing_attrs": nps_attr_errors,
            "reproduced": len(nps_attr_errors) > 0,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Asymmetric Veto & Executive Bypass Escalation Chain (n=4)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification mode (< 25 s)")
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))

    t_start = time.perf_counter()
    fp_before = pyphi_source_fingerprint()

    if args.quick:
        # Fast CI subset: 4 corners x 3 rules at eps=0.05 (12 nets), C1 (1 net), C3 at eps=0.50 (4 corners x XOR), C2 (2 corners), standalone probes
        sweep_tasks = [(g, b, rule, 0.05) for g, b in CORNERS for rule in RULES]
        c3_tasks = [(1.0, 0.0, "XOR", 0.50)]
        all_tasks = sweep_tasks + c3_tasks
        c2_tasks = [(1.0, 0.0, "MAJ", 0.05, True)]
    else:
        main_tasks = [(g, b, rule, 0.05) for g in G_GRID for b in B_GRID for rule in RULES]
        noise_extra = [
            (g, b, rule, eps)
            for g, b in CORNERS
            for rule in RULES
            for eps in EPS_SWEEP
            if eps != 0.05
        ]
        all_tasks = main_tasks + noise_extra
        c2_tasks = [(g, b, rule, 0.05, False) for g, b in CORNERS for rule in RULES]

    with ProcessPoolExecutor(max_workers=jobs) as ex:
        sweep_results = list(ex.map(evaluate_network_worker, all_tasks))
        c2_results = list(ex.map(run_control_c2_worker, c2_tasks))

    c1_res = run_control_c1()
    probes = run_pyphi_standalone_probes(
        [(g, b, rule, 0.05) for g, b in CORNERS for rule in RULES]
        if args.quick
        else [(g, b, rule, 0.05) for g in G_GRID for b in B_GRID for rule in RULES],
        quick=args.quick,
    )

    fp_after = pyphi_source_fingerprint()
    pyphi_unmodified = fp_before["sha256"] == fp_after["sha256"]

    by_key = {(r["g"], r["b"], r["rule"], r["eps"]): r for r in sweep_results}

    # Aggregate C2 and C3
    c2_pairs = sum(r["pairs_checked"] for r in c2_results)
    c2_raw_asym = sum(r["raw_asym"] for r in c2_results)
    c2_clamped_asym = sum(r["clamped_asym"] for r in c2_results)
    c2_max_raw_diff = max(r["max_raw_diff"] for r in c2_results)
    c2_max_clamped_diff = max(r["max_clamped_diff"] for r in c2_results)
    c2_mc_states = sum(r["mc_states"] for r in c2_results)
    c2_mc_singletons = sum(r["mc_singletons"] for r in c2_results)
    c2_mc_flips = sum(r["mc_flips"] for r in c2_results)
    c2_mc_null_err = sum(r["mc_null_phi_attr_err"] for r in c2_results)

    c3_rows = [r for r in sweep_results if r["eps"] == 0.50]
    c3_max_phi = max(r["max_clamped_phi"] for r in c3_rows)
    c3_pass = c3_max_phi <= TOL

    # Aggregate negative raw sia.phi and total sia calls
    total_sia_calls = (
        sum(r["sia_calls"] for r in sweep_results)
        + c1_res["sia_calls"]
        + sum(r["sia_calls"] for r in c2_results)
    )
    total_neg_raw = (
        sum(r["neg_raw_count"] for r in sweep_results)
        + c1_res["neg_raw_count"]
        + sum(r["neg_raw_count"] for r in c2_results)
    )
    global_min_raw = min(
        [r["min_raw_phi"] for r in sweep_results]
        + [c1_res["min_raw_phi"]]
        + [r["min_raw_phi"] for r in c2_results]
    )
    live_unreachable = sum(r["unreachable_exceptions"] for r in sweep_results)
    live_pickle_doubled = sum(r["unreachable_pickle_doubled"] for r in sweep_results)

    # Evaluate H1, H2, H6 in both modes; H3, H4, H5 in full mode
    # H1: Executive bypass expels M at (0,1) and (1,1) eps=0.05
    h1_m_zero = all(
        by_key[(g, 1.0, rule, 0.05)]["node_inclusion_pct"]["M"] == 0.0
        for g in (0.0, 1.0)
        for rule in RULES
    )
    h1_pe_01 = all(
        by_key[(0.0, 1.0, rule, 0.05)]["pos_win_states"] > 0
        and by_key[(0.0, 1.0, rule, 0.05)]["winner_counts"].get("PE", 0)
        == by_key[(0.0, 1.0, rule, 0.05)]["pos_win_states"]
        for rule in RULES
    )
    r_11_xor = by_key[(1.0, 1.0, "XOR", 0.05)]
    h1_pae_11_xor = (
        r_11_xor["pos_win_states"] > 0
        and r_11_xor["winner_counts"].get("PAE", 0) == r_11_xor["pos_win_states"]
    )
    h1_supported = h1_m_zero and h1_pe_01 and h1_pae_11_xor

    # H2: Gate activates 4-node gated hierarchy at (1.0, 0.0) vs (0.0, 0.0)
    h2_a_zero_00 = all(
        by_key[(0.0, 0.0, rule, 0.05)]["node_inclusion_pct"]["A"] == 0.0
        for rule in RULES
    )
    h2_a_high_10 = all(
        by_key[(1.0, 0.0, rule, 0.05)]["node_inclusion_pct"]["A"] >= 80.0
        for rule in RULES
    )
    r_10_xor = by_key[(1.0, 0.0, "XOR", 0.05)]
    r_10_and = by_key[(1.0, 0.0, "AND", 0.05)]
    r_10_maj = by_key[(1.0, 0.0, "MAJ", 0.05)]
    h2_xor_4node = (
        r_10_xor["unique_4node_pct"] >= 80.0
        and r_10_xor["mean_phi4"] > r_10_and["mean_phi4"]
        and r_10_xor["mean_phi4"] > r_10_maj["mean_phi4"]
    )
    h2_supported = h2_a_zero_00 and h2_a_high_10 and h2_xor_4node

    # H6: 9 PyPhi 4.0 defects (>= 7 reproduced)
    defects = {
        "D1_negative_raw_sia_phi": {
            "source": "pyphi/new_big_phi/__init__.py:297-413",
            "reproduced": total_neg_raw > 0,
            "count": total_neg_raw,
            "total_calls": total_sia_calls,
            "min_raw_phi": round(global_min_raw, 6),
        },
        "D2_relabeling_asymmetry": {
            "source": "pyphi/new_big_phi/__init__.py:297-413",
            "reproduced": (c2_raw_asym > 0) or (c2_clamped_asym > 0),
            "pairs_checked": c2_pairs,
            "raw_asym": c2_raw_asym,
            "clamped_asym": c2_clamped_asym,
            "max_raw_diff": round(c2_max_raw_diff, 6),
            "max_clamped_diff": round(c2_max_clamped_diff, 6),
        },
        "D3_infer_cm_mutation": probes["infer_cm"],
        "D4_cm_none_slowdown_drift": probes["cm_none"],
        "D5_null_phi_structure_friction": {
            **probes["null_phi_structure"],
            "live_mc_attr_errors": c2_mc_null_err,
        },
        "D6_conditionally_independent": probes["conditionally_independent"],
        "D7_state_unreachable_pickle_doubling": {
            **probes["state_unreachable_pickle"],
            "live_unreachable_exceptions": live_unreachable,
            "live_worker_pickle_doubled": live_pickle_doubled,
        },
        "D8_cut_matrices_symmetric_asymmetry": probes["cut_matrices_symmetric"],
        "D9_maximal_complex_singletons_flips": {
            "source": "pyphi/new_big_phi/__init__.py:578-582",
            "states_checked": c2_mc_states,
            "singletons": c2_mc_singletons,
            "relabeling_flips": c2_mc_flips,
            "reproduced": (c2_mc_singletons > 0) or (c2_mc_flips > 0),
        },
    }
    defects_reproduced = sum(1 for d in defects.values() if d["reproduced"])
    h6_supported = defects_reproduced >= 7

    elapsed = time.perf_counter() - t_start

    if args.quick:
        print(f"PYPHI_SHA256_UNCHANGED: {pyphi_unmodified} ({fp_before['py_file_count']} files)")
        print(f"C1 decoupled null (max_phi={c1_res['max_clamped_phi']:.6f}): {'PASS' if c1_res['pass'] else 'FAIL'}")
        print(f"C2 relabeling ({c2_pairs} pairs): raw_asym={c2_raw_asym}, clamped_asym={c2_clamped_asym}, max_clamped_diff={c2_max_clamped_diff:.6f}")
        print(f"C3 eps=0.50 collapse (max_phi={c3_max_phi:.6f}): {'PASS' if c3_pass else 'FAIL'}")
        print(f"H1 executive bypass expels M: {'SUPPORTED' if h1_supported else 'REFUTED'} (M_inc_11_XOR={r_11_xor['node_inclusion_pct']['M']:.2f}%, PAE_11_XOR={r_11_xor['winner_counts'].get('PAE', 0)}/{r_11_xor['pos_win_states']})")
        print(f"H2 gate activates 4-node hierarchy: {'SUPPORTED' if h2_supported else 'REFUTED'} (XOR_4node={r_10_xor['unique_4node_pct']:.2f}%, mean_phi4_XOR={r_10_xor['mean_phi4']:.6f}, AND={r_10_and['mean_phi4']:.6f}, MAJ={r_10_maj['mean_phi4']:.6f})")
        print(f"H6 PyPhi 4.0 audit: {'SUPPORTED' if h6_supported else 'REFUTED'} ({defects_reproduced}/9 defects reproduced, neg_raw={total_neg_raw}/{total_sia_calls})")
        print(f"QUICK RUN COMPLETE in {elapsed:.2f}s")
        return

    # Full-mode H3, H4, H5
    main_by_rule = {
        rule: [by_key[(g, b, rule, 0.05)]["mean_phi4"] for g in G_GRID for b in B_GRID]
        for rule in RULES
    }
    main_mean_phi4 = {rule: float(np.mean(vals)) for rule, vals in main_by_rule.items()}
    h3_supported = (
        main_mean_phi4["XOR"] > main_mean_phi4["AND"] > main_mean_phi4["MAJ"]
    )

    # H4: partial bypass b=0.50 at g=1.0
    r_1_half_xor = by_key[(1.0, 0.50, "XOR", 0.05)]
    h4_m_pos_xor = r_1_half_xor["node_inclusion_pct"]["M"] > 0.0
    h4_lower_all = all(
        by_key[(1.0, 0.50, rule, 0.05)]["mean_phi4"]
        < by_key[(1.0, 0.0, rule, 0.05)]["mean_phi4"]
        for rule in RULES
    )
    h4_supported = h4_m_pos_xor and h4_lower_all

    # H5: Monotonic noise decay across all 12 corner curves
    noise_curves = []
    monotonic_count = 0
    for g, b in CORNERS:
        for rule in RULES:
            vals = [by_key[(g, b, rule, eps)]["mean_win_phi"] for eps in EPS_SWEEP]
            is_mono = all(vals[i + 1] <= vals[i] + TOL for i in range(len(vals) - 1)) and vals[-1] <= TOL
            if is_mono:
                monotonic_count += 1
            noise_curves.append({
                "g": g, "b": b, "rule": rule,
                "eps": list(EPS_SWEEP),
                "mean_win_phi": [round(v, 6) for v in vals],
                "monotonic": is_mono,
            })
    h5_supported = monotonic_count == 12

    summary = {
        "study": "asymmetric_veto_escalation_triad_n4",
        "elapsed_s": round(elapsed, 2),
        "unique_sweep_networks": len(all_tasks),
        "total_sia_calls": total_sia_calls,
        "pyphi_fingerprint_before": fp_before,
        "pyphi_fingerprint_after": fp_after,
        "pyphi_unmodified": pyphi_unmodified,
        "controls": {
            "C1_decoupled_null": c1_res,
            "C2_relabeling": {
                "pairs_checked": c2_pairs,
                "raw_asym": c2_raw_asym,
                "clamped_asym": c2_clamped_asym,
                "max_raw_diff": round(c2_max_raw_diff, 6),
                "max_clamped_diff": round(c2_max_clamped_diff, 6),
                "by_corner": c2_results,
            },
            "C3_max_noise_collapse": {
                "pass": c3_pass,
                "networks_checked": len(c3_rows),
                "max_clamped_phi": round(c3_max_phi, 6),
            },
        },
        "hypotheses": {
            "H1": {
                "supported": h1_supported,
                "m_zero_at_bypass": h1_m_zero,
                "pe_wins_01_all_rules": h1_pe_01,
                "pae_wins_11_xor": h1_pae_11_xor,
            },
            "H2": {
                "supported": h2_supported,
                "a_zero_00": h2_a_zero_00,
                "a_ge_80_10": h2_a_high_10,
                "xor_4node_ge_80_and_highest": h2_xor_4node,
                "corner_10": {
                    rule: {
                        "A_inc_pct": round(by_key[(1.0, 0.0, rule, 0.05)]["node_inclusion_pct"]["A"], 2),
                        "unique_4node_pct": round(by_key[(1.0, 0.0, rule, 0.05)]["unique_4node_pct"], 2),
                        "mean_phi4": round(by_key[(1.0, 0.0, rule, 0.05)]["mean_phi4"], 6),
                    }
                    for rule in RULES
                },
            },
            "H3": {
                "supported": h3_supported,
                "main_grid_mean_phi4": {r: round(v, 6) for r, v in main_mean_phi4.items()},
            },
            "H4": {
                "supported": h4_supported,
                "m_inc_1_half_xor": round(r_1_half_xor["node_inclusion_pct"]["M"], 2),
                "phi4_comparison": {
                    rule: {
                        "b0": round(by_key[(1.0, 0.0, rule, 0.05)]["mean_phi4"], 6),
                        "b05": round(by_key[(1.0, 0.50, rule, 0.05)]["mean_phi4"], 6),
                    }
                    for rule in RULES
                },
            },
            "H5": {
                "supported": h5_supported,
                "monotonic_curves": monotonic_count,
                "total_curves": 12,
                "noise_curves": noise_curves,
            },
            "H6": {
                "supported": h6_supported,
                "defects_reproduced": defects_reproduced,
                "total_defects": 9,
            },
        },
        "sweep_results": sweep_results,
    }

    out_dir = pathlib.Path(__file__).parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps({
        "pyphi_fingerprint_before": fp_before,
        "pyphi_fingerprint_after": fp_after,
        "pyphi_unmodified": pyphi_unmodified,
        "defects_reproduced": defects_reproduced,
        "total_defects": 9,
        "defects": defects,
    }, indent=2) + "\n")

    print(f"FULL RUN COMPLETE in {elapsed:.2f}s | {len(all_tasks)} unique networks | {total_sia_calls} sia() calls")
    print(f"PyPhi unmodified: {pyphi_unmodified} ({fp_before['py_file_count']} files, sha256={fp_before['sha256'][:16]}...)")
    print(f"Controls: C1={'PASS' if c1_res['pass'] else 'FAIL'}, C2_raw_asym={c2_raw_asym}/{c2_pairs} C2_clamped_asym={c2_clamped_asym}/{c2_pairs}, C3={'PASS' if c3_pass else 'FAIL'}")
    print(f"Verdicts: H1={h1_supported}, H2={h2_supported}, H3={h3_supported}, H4={h4_supported}, H5={h5_supported} ({monotonic_count}/12), H6={h6_supported} ({defects_reproduced}/9)")
    print("Main-grid mean_phi4:", {r: round(v, 6) for r, v in main_mean_phi4.items()})


if __name__ == "__main__":
    main()
