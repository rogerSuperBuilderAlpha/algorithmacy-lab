#!/usr/bin/env python3
"""Exact IIT 4.0 study: Serial Veto Gate Cascade vs Parallel Approval vs Override Escalation (n=4).

Nodes: 0=H1 (upstream human), 1=A (AI veto gate), 2=H2 (downstream human), 3=O (outcome).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import copy
import csv
import hashlib
import importlib.metadata
import os
import itertools
import json
import pathlib
import pickle
import time
import warnings
from typing import Any

import numpy as np
os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")
import pyphi
from pyphi import new_big_phi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_NAMES = ("H1", "A", "H2", "O")
N_NODES = 4
ALL_STATES = [tuple((k >> i) & 1 for i in range(N_NODES)) for k in range(1 << N_NODES)]
CANDIDATE_SUBSETS = [
    subset
    for r in range(2, N_NODES + 1)
    for subset in itertools.combinations(range(N_NODES), r)
]

MAIN_ARCHS: list[tuple[str, float | None]] = [
    ("serial_up", None),
    ("serial_mid", None),
    ("serial_down", None),
    ("parallel", None),
    ("override_mid", 0.0),
    ("override_mid", 0.25),
    ("override_mid", 0.5),
    ("override_mid", 0.75),
    ("override_mid", 1.0),
]
RULES = ("AND", "XOR", "MIXED")
NOISES = (0.02, 0.05, 0.15)


def gate_val(rule: str, bits: tuple[int, ...]) -> int:
    if rule == "AND":
        return 1 if all(b == 1 for b in bits) else 0
    if rule == "XOR":
        return sum(bits) & 1
    if rule == "COPY":
        assert len(bits) == 1
        return bits[0]
    raise ValueError(f"Unknown rule: {rule}")


def stage_rule(rule_family: str, node_idx: int) -> str:
    if rule_family == "AND":
        return "AND"
    if rule_family == "XOR":
        return "XOR"
    if rule_family == "MIXED":
        # H1 (0) and H2 (2) are responsive XOR; A (1) is strict AND-veto.
        return "AND" if node_idx == 1 else "XOR"
    raise ValueError(f"Unknown rule_family: {rule_family}")


def f_noisy(g: int, eps: float) -> float:
    return (1.0 - eps) if g == 1 else eps


def build_tpm_and_cm(
    arch: str,
    rule_family: str,
    eps: float,
    alpha: float | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Return exact (16, 4) state-by-node TPM (LOLI order) and (4, 4) CM."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    cm = np.zeros((N_NODES, N_NODES), dtype=int)

    if arch == "serial_mid":
        edges = [(3, 0), (0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (2, 3)]
    elif arch == "serial_up":
        edges = [(3, 1), (1, 1), (1, 0), (0, 0), (0, 2), (2, 2), (2, 3)]
    elif arch == "serial_down":
        edges = [(3, 0), (0, 0), (0, 2), (2, 2), (2, 1), (1, 1), (1, 3)]
    elif arch == "parallel":
        edges = [(3, 0), (0, 0), (3, 1), (1, 1), (3, 2), (2, 2), (0, 3), (1, 3), (2, 3)]
    elif arch == "override_mid":
        assert alpha is not None
        edges = [(3, 0), (0, 0), (0, 1), (1, 1), (0, 2), (2, 2), (2, 3)]
        if alpha < 1.0:
            edges.append((1, 2))
    elif arch == "serial_ff":
        edges = [(0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (2, 3)]
    else:
        raise ValueError(f"Unknown arch: {arch}")

    for src, dst in edges:
        cm[src, dst] = 1

    r_H1 = stage_rule(rule_family, 0)
    r_A = stage_rule(rule_family, 1)
    r_H2 = stage_rule(rule_family, 2)
    r_O_par = "XOR" if rule_family == "XOR" else "AND"

    for k, s in enumerate(ALL_STATES):
        h1, a, h2, o = s
        if arch == "serial_mid":
            p0 = f_noisy(gate_val(r_H1, (o, h1)), eps)
            p1 = f_noisy(gate_val(r_A, (h1, a)), eps)
            p2 = f_noisy(gate_val(r_H2, (a, h2)), eps)
            p3 = f_noisy(gate_val("COPY", (h2,)), eps)
        elif arch == "serial_up":
            p1 = f_noisy(gate_val(r_A, (o, a)), eps)
            p0 = f_noisy(gate_val(r_H1, (a, h1)), eps)
            p2 = f_noisy(gate_val(r_H2, (h1, h2)), eps)
            p3 = f_noisy(gate_val("COPY", (h2,)), eps)
        elif arch == "serial_down":
            p0 = f_noisy(gate_val(r_H1, (o, h1)), eps)
            p2 = f_noisy(gate_val(r_H2, (h1, h2)), eps)
            p1 = f_noisy(gate_val(r_A, (h2, a)), eps)
            p3 = f_noisy(gate_val("COPY", (a,)), eps)
        elif arch == "parallel":
            p0 = f_noisy(gate_val(r_H1, (o, h1)), eps)
            p1 = f_noisy(gate_val(r_A, (o, a)), eps)
            p2 = f_noisy(gate_val(r_H2, (o, h2)), eps)
            p3 = f_noisy(gate_val(r_O_par, (h1, a, h2)), eps)
        elif arch == "override_mid":
            assert alpha is not None
            p0 = f_noisy(gate_val(r_H1, (o, h1)), eps)
            p1 = f_noisy(gate_val(r_A, (h1, a)), eps)
            if h1 == 1 and a == 1:
                pu = 1.0
            elif h1 == 1 and a == 0:
                pu = float(alpha)
            else:
                pu = 0.0
            p2 = pu * f_noisy(gate_val(r_H2, (1, h2)), eps) + (1.0 - pu) * f_noisy(
                gate_val(r_H2, (0, h2)), eps
            )
            p3 = f_noisy(gate_val("COPY", (h2,)), eps)
        elif arch == "serial_ff":
            p0 = f_noisy(gate_val("COPY", (h1,)), eps)
            p1 = f_noisy(gate_val(r_A, (h1, a)), eps)
            p2 = f_noisy(gate_val(r_H2, (a, h2)), eps)
            p3 = f_noisy(gate_val("COPY", (h2,)), eps)
        else:
            raise ValueError(f"Unknown arch: {arch}")

        tpm[k, 0] = p0
        tpm[k, 1] = p1
        tpm[k, 2] = p2
        tpm[k, 3] = p3

    return tpm, cm


def verify_tpm_c3(tpm: np.ndarray) -> dict[str, Any]:
    """Control C3: verify [0, 1] bounds, LOLI state ordering, and 16x16 row stochasticity."""
    assert tpm.shape == (16, 4)
    in_bounds = bool(np.all((tpm >= 0.0) & (tpm <= 1.0)))
    loli_ok = all(
        tuple(pyphi.convert.le_index2state(k, 4)) == ALL_STATES[k] for k in range(16)
    )
    sbs = np.ones((16, 16), dtype=float)
    for k in range(16):
        for j, s_next in enumerate(ALL_STATES):
            prob = 1.0
            for i in range(4):
                prob *= tpm[k, i] if s_next[i] == 1 else (1.0 - tpm[k, i])
            sbs[k, j] = prob
    max_row_err = float(np.max(np.abs(sbs.sum(axis=1) - 1.0)))
    sbn_roundtrip = np.zeros((16, 4), dtype=float)
    for j, s_next in enumerate(ALL_STATES):
        for i in range(4):
            if s_next[i] == 1:
                sbn_roundtrip[:, i] += sbs[:, j]
    max_ci_residual = float(np.max(np.abs(sbn_roundtrip - tpm)))
    return {
        "in_bounds": in_bounds,
        "loli_ok": loli_ok,
        "max_row_err": max_row_err,
        "max_ci_residual": max_ci_residual,
        "passed": in_bounds and loli_ok and max_row_err < 1e-12 and max_ci_residual < 1e-12,
    }


def eval_single_network(task: tuple[str, float | None, str, float]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 subsets for one network."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    arch, alpha, rule_family, eps = task
    tpm, cm = build_tpm_and_cm(arch, rule_family, eps, alpha)
    c3 = verify_tpm_c3(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_NAMES)

    full_phi_list: list[float] = []
    full_raw_list: list[float] = []
    win_phi_list: list[float] = []
    win_size_list: list[int] = []
    win_subsets: list[tuple[int, ...]] = []
    mip_cuts_full: dict[str, int] = {}

    n_sia_calls = 0
    n_neg_raw = 0
    min_raw_phi = float("inf")
    n_unreachable = 0

    for s in ALL_STATES:
        best_phi = -1.0
        best_sub: tuple[int, ...] = ()
        for sub in CANDIDATE_SUBSETS:
            n_sia_calls += 1
            try:
                ss = pyphi.Subsystem(net, s, sub)
                res = new_big_phi.sia(ss)
                raw_phi = float(res.phi)
            except pyphi.exceptions.StateUnreachableError:
                n_unreachable += 1
                raw_phi = 0.0
                res = None

            if raw_phi < 0.0:
                n_neg_raw += 1
            if raw_phi < min_raw_phi:
                min_raw_phi = raw_phi

            clamped = max(0.0, raw_phi)
            if sub == (0, 1, 2, 3):
                full_phi_list.append(clamped)
                full_raw_list.append(raw_phi)
                if res is not None and clamped > 1e-12:
                    cut_str = str(res.partition)
                    mip_cuts_full[cut_str] = mip_cuts_full.get(cut_str, 0) + 1

            if clamped > best_phi + 1e-12 or (
                abs(clamped - best_phi) <= 1e-12 and len(sub) > len(best_sub)
            ):
                best_phi = clamped
                best_sub = sub

        if best_phi <= 1e-12:
            win_phi_list.append(0.0)
            win_size_list.append(0)
            win_subsets.append(())
        else:
            win_phi_list.append(best_phi)
            win_size_list.append(len(best_sub))
            win_subsets.append(best_sub)

    pos_wins = [sub for sub in win_subsets if len(sub) > 0]
    n_pos_wins = len(pos_wins)
    inc = {}
    for i, name in enumerate(NODE_NAMES):
        inc[name] = (
            sum(1 for sub in pos_wins if i in sub) / n_pos_wins if n_pos_wins > 0 else 0.0
        )

    subset_hist: dict[str, int] = {}
    for sub in win_subsets:
        key = "NONE" if not sub else ",".join(NODE_NAMES[i] for i in sub)
        subset_hist[key] = subset_hist.get(key, 0) + 1

    label = f"{arch}" if alpha is None else f"{arch}_a{alpha:.2f}"
    return {
        "label": label,
        "arch": arch,
        "alpha": alpha,
        "rule": rule_family,
        "eps": eps,
        "c3_passed": c3["passed"],
        "c3_max_row_err": c3["max_row_err"],
        "c3_max_ci_residual": c3["max_ci_residual"],
        "mean_phi4": float(np.mean(full_phi_list)),
        "max_phi4": float(np.max(full_phi_list)),
        "mean_raw_phi4": float(np.mean(full_raw_list)),
        "mean_win_phi": float(np.mean(win_phi_list)),
        "max_win_phi": float(np.max(win_phi_list)),
        "mean_win_size": float(np.mean(win_size_list)),
        "full_win_rate": sum(1 for sub in win_subsets if len(sub) == 4) / 16.0,
        "n_pos_wins": n_pos_wins,
        "inc_H1": inc["H1"],
        "inc_A": inc["A"],
        "inc_H2": inc["H2"],
        "inc_O": inc["O"],
        "win_subset_hist": subset_hist,
        "mip_cuts_full": mip_cuts_full,
        "n_sia_calls": n_sia_calls,
        "n_neg_raw": n_neg_raw,
        "min_raw_phi": min_raw_phi if min_raw_phi != float("inf") else 0.0,
        "n_unreachable": n_unreachable,
    }


def permute_tpm_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes: new node j corresponds to old node perm[j]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    new_cm = np.zeros_like(cm)
    for j_src in range(n):
        for j_dst in range(n):
            new_cm[j_src, j_dst] = cm[perm[j_src], perm[j_dst]]
    for k_new, s_new in enumerate(ALL_STATES):
        s_old = [0] * n
        for j in range(n):
            s_old[perm[j]] = s_new[j]
        k_old = sum((s_old[i] << i) for i in range(n))
        for j in range(n):
            new_tpm[k_new, j] = tpm[k_old, perm[j]]
    return new_tpm, new_cm


def run_control_c2() -> dict[str, Any]:
    """Control C2: Node-relabeling invariance under pi=(2,0,3,1) on 9 networks x 16 states x 11 subsets."""
    perm = (2, 0, 3, 1)
    inv_perm = [0] * 4
    for j, old_i in enumerate(perm):
        inv_perm[old_i] = j

    configs = (
        [("serial_mid", None, r, 0.05) for r in RULES]
        + [("parallel", None, r, 0.05) for r in RULES]
        + [("override_mid", 0.5, r, 0.05) for r in RULES]
    )

    total_pairs = 0
    clamped_asym = 0
    max_clamped_diff = 0.0
    raw_asym = 0
    max_raw_diff = 0.0
    worst_raw_example: dict[str, Any] | None = None

    for arch, alpha, rule, eps in configs:
        tpm, cm = build_tpm_and_cm(arch, rule, eps, alpha)
        ptpm, pcm = permute_tpm_cm(tpm, cm, perm)
        net = pyphi.Network(tpm, cm=cm)
        pnet = pyphi.Network(ptpm, cm=pcm)

        for s in ALL_STATES:
            ps = tuple(s[perm[j]] for j in range(4))
            for sub in CANDIDATE_SUBSETS:
                psub = tuple(sorted(inv_perm[i] for i in sub))
                r1 = float(new_big_phi.sia(pyphi.Subsystem(net, s, sub)).phi)
                r2 = float(new_big_phi.sia(pyphi.Subsystem(pnet, ps, psub)).phi)
                c1, c2 = max(0.0, r1), max(0.0, r2)
                cdiff = abs(c1 - c2)
                rdiff = abs(r1 - r2)
                total_pairs += 1
                if cdiff > 1e-6:
                    clamped_asym += 1
                if cdiff > max_clamped_diff:
                    max_clamped_diff = cdiff
                if rdiff > 1e-6:
                    raw_asym += 1
                if rdiff > max_raw_diff:
                    max_raw_diff = rdiff
                    worst_raw_example = {
                        "arch": arch,
                        "alpha": alpha,
                        "rule": rule,
                        "eps": eps,
                        "state": list(s),
                        "subset": list(sub),
                        "raw_orig": r1,
                        "raw_perm": r2,
                        "diff": rdiff,
                    }

    return {
        "perm": list(perm),
        "total_pairs": total_pairs,
        "clamped_asym_count": clamped_asym,
        "max_clamped_diff": max_clamped_diff,
        "raw_asym_count": raw_asym,
        "max_raw_diff": max_raw_diff,
        "worst_raw_example": worst_raw_example,
        "passed": clamped_asym == 0,
    }


def hash_pyphi_tree(pyphi_root: pathlib.Path) -> dict[str, str]:
    hashes = {}
    for p in sorted(pyphi_root.rglob("*.py")):
        rel = str(p.relative_to(pyphi_root))
        hashes[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return hashes


def find_line(path: pathlib.Path, needle: str) -> int:
    for idx, line in enumerate(path.read_text().splitlines(), start=1):
        if needle in line:
            return idx
    return -1


def run_pyphi_audit(
    results: list[dict[str, Any]],
    c2_report: dict[str, Any],
    hashes_before: dict[str, str],
) -> dict[str, Any]:
    """Read-only upstream PyPhi 4.0 defect audit with exact file:line references."""
    pyphi_root = pathlib.Path(pyphi.__file__).resolve().parent
    audit: dict[str, Any] = {
        "pyphi_version": getattr(pyphi, "__version__", importlib.metadata.version("pyphi")),
        "pyphi_root": str(pyphi_root),
        "graphillion_stub_exists": (pyphi_root.parent / "graphillion.py").exists(),
        "defects": {},
    }

    # D1: Negative raw sia.phi values observed in study sweep
    tot_neg = sum(r["n_neg_raw"] for r in results)
    min_raw = min(r["min_raw_phi"] for r in results)
    nbp_init = pyphi_root / "new_big_phi" / "__init__.py"
    audit["defects"]["D1_negative_raw_sia_phi"] = {
        "reproduced": tot_neg > 0,
        "count_in_sweep": tot_neg,
        "min_raw_phi": min_raw,
        "source": f"pyphi/new_big_phi/__init__.py:{find_line(nbp_init, 'def sia(')}",
    }

    # D2: Raw sia.phi relabeling asymmetry (from C2)
    audit["defects"]["D2_raw_relabeling_asymmetry"] = {
        "reproduced": c2_report["raw_asym_count"] > 0,
        "raw_asym_count": c2_report["raw_asym_count"],
        "total_pairs": c2_report["total_pairs"],
        "max_raw_diff": c2_report["max_raw_diff"],
        "clamped_asym_count": c2_report["clamped_asym_count"],
        "worst_example": c2_report["worst_raw_example"],
        "source": f"pyphi/new_big_phi/__init__.py:{find_line(nbp_init, 'def sia(')}",
    }

    # D3: _cut_matrices(4, symmetric=True) returning asymmetric matrices
    part_py = pyphi_root / "partition.py"
    cm_line = find_line(part_py, "def _cut_matrices(")
    mats = list(pyphi.partition._cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    audit["defects"]["D3_cut_matrices_symmetric_flag_broken"] = {
        "reproduced": asym_mats > 0,
        "asymmetric_count": asym_mats,
        "total_matrices": len(mats),
        "source": f"pyphi/partition.py:{cm_line}",
    }

    # D4: StateUnreachableError at eps=0.0 + pickle message doubling
    val_py = pyphi_root / "validate.py"
    exc_py = pyphi_root / "exceptions.py"
    tpm0, cm0 = build_tpm_and_cm("serial_mid", "AND", 0.0)
    net0 = pyphi.Network(tpm0, cm=cm0)
    unreach_count = 0
    pickle_doubled = False
    pickle_msg_before = ""
    pickle_msg_after = ""
    for s in ALL_STATES:
        for sub in CANDIDATE_SUBSETS:
            try:
                pyphi.Subsystem(net0, s, sub)
            except pyphi.exceptions.StateUnreachableError as e:
                unreach_count += 1
                if not pickle_doubled:
                    pickle_msg_before = str(e)
                    e2 = pickle.loads(pickle.dumps(e))
                    pickle_msg_after = str(e2)
                    pickle_doubled = len(pickle_msg_after) > len(pickle_msg_before)
    audit["defects"]["D4_state_unreachable_and_pickle_doubling"] = {
        "reproduced": unreach_count > 0 and pickle_doubled,
        "eps0_unreachable_count": unreach_count,
        "pickle_doubled": pickle_doubled,
        "msg_len_before": len(pickle_msg_before),
        "msg_len_after": len(pickle_msg_after),
        "source_validate": f"pyphi/validate.py:{find_line(val_py, 'def state_reachable(')}",
        "source_exceptions": f"pyphi/exceptions.py:{find_line(exc_py, 'class StateUnreachableError')}",
    }

    # D5: VALIDATE_SUBSYSTEM_STATES = False bypassed by _backward_tpm
    sub_py = pyphi_root / "subsystem.py"
    tpm_py = pyphi_root / "tpm.py"
    old_flag = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    bypass_count = 0
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        for s in ALL_STATES:
            try:
                pyphi.Subsystem(net0, s, (0, 1, 2, 3))
            except pyphi.exceptions.StateUnreachableError:
                bypass_count += 1
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = old_flag
    audit["defects"]["D5_validate_flag_bypassed_by_backward_tpm"] = {
        "reproduced": bypass_count > 0,
        "still_raised_count": bypass_count,
        "source_subsystem": f"pyphi/subsystem.py:{find_line(sub_py, 'VALIDATE_SUBSYSTEM_STATES')}",
        "source_tpm": f"pyphi/tpm.py:{find_line(tpm_py, 'raise exceptions.StateUnreachableError')}",
    }

    # D6: NullSystemIrreducibilityAnalysis.to_json() KeyError '_ties' + jsonify tie warning
    warn_py = pyphi_root / "warnings.py"
    null_sia = new_big_phi.NullSystemIrreducibilityAnalysis()
    null_json_err = ""
    try:
        null_sia.to_json()
    except Exception as e:
        null_json_err = f"{type(e).__name__}: {e}"
    tpm_p, cm_p = build_tpm_and_cm("parallel", "AND", 0.05)
    net_p = pyphi.Network(tpm_p, cm=cm_p)
    tie_warnings = 0
    for s in ALL_STATES:
        res_p = new_big_phi.sia(pyphi.Subsystem(net_p, s, (0, 1, 2, 3)))
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            try:
                pyphi.jsonify.dumps(res_p)
            except Exception:
                pass
            if any("ties" in str(wi.message).lower() for wi in w):
                tie_warnings += 1
    audit["defects"]["D6_null_sia_to_json_and_jsonify_ties"] = {
        "reproduced": bool(null_json_err) or tie_warnings > 0,
        "null_sia_to_json_error": null_json_err,
        "jsonify_tie_warnings_on_parallel_AND": tie_warnings,
        "source_null_sia": f"pyphi/new_big_phi/__init__.py:{find_line(nbp_init, 'class NullSystemIrreducibilityAnalysis')}",
        "source_warnings": f"pyphi/warnings.py:{find_line(warn_py, 'Serializing ties')}",
    }

    # D7: Dead-code GENERAL partition branch in new_big_phi/__init__.py
    gen_line = find_line(nbp_init, '== "GENERAL"')
    audit["defects"]["D7_dead_code_general_partition_branch"] = {
        "reproduced": gen_line > 0,
        "source": f"pyphi/new_big_phi/__init__.py:{gen_line}",
    }

    # D8: copy.deepcopy(Subsystem) strips ExplicitTPM subclassing
    ss_orig = pyphi.Subsystem(net_p, (1, 1, 1, 1), (0, 1, 2, 3))
    ss_copy = copy.deepcopy(ss_orig)
    deepcopy_err = ""
    try:
        new_big_phi.sia(ss_copy)
    except Exception as e:
        deepcopy_err = f"{type(e).__name__}: {e}"
    audit["defects"]["D8_deepcopy_subsystem_strips_ExplicitTPM"] = {
        "reproduced": bool(deepcopy_err),
        "orig_tpm_type": type(ss_orig.effect_tpm).__name__,
        "copy_tpm_type": type(ss_copy.effect_tpm).__name__,
        "error": deepcopy_err,
        "source": f"pyphi/tpm.py:{find_line(tpm_py, 'class ExplicitTPM')}",
    }

    # D9: conf.py import-time CWD side effect creating __pyphi_cache__/config
    conf_py = pyphi_root / "conf.py"
    mkdir_line = find_line(conf_py, "PYPHI_MANAGED_CONFIG_PATH.parent.mkdir")
    audit["defects"]["D9_conf_import_time_cwd_mkdir"] = {
        "reproduced": mkdir_line > 0,
        "source": f"pyphi/conf.py:{mkdir_line}",
    }

    hashes_after = hash_pyphi_tree(pyphi_root)
    modified_files = [
        k for k in set(hashes_before) | set(hashes_after)
        if hashes_before.get(k) != hashes_after.get(k)
    ]
    audit["integrity"] = {
        "total_pyphi_files": len(hashes_before),
        "modified_files_count": len(modified_files),
        "modified_files": modified_files,
        "clean": len(modified_files) == 0,
    }
    audit["reproduced_count"] = sum(
        1 for d in audit["defects"].values() if d.get("reproduced")
    )
    audit["total_checked"] = len(audit["defects"])
    return audit


def evaluate_hypotheses(results: list[dict[str, Any]]) -> dict[str, Any]:
    """Score H1-H6 strictly against pre-registered criteria."""
    by_key = {(r["arch"], r["alpha"], r["rule"], r["eps"]): r for r in results}

    def mean_metric(arch: str, alpha: float | None, rule: str, field: str) -> float:
        vals = [by_key[(arch, alpha, rule, e)][field] for e in NOISES]
        return float(np.mean(vals))

    # H1: parallel > serial_mid mean_phi4 under AND and MIXED
    h1_and_par = mean_metric("parallel", None, "AND", "mean_phi4")
    h1_and_ser = mean_metric("serial_mid", None, "AND", "mean_phi4")
    h1_mix_par = mean_metric("parallel", None, "MIXED", "mean_phi4")
    h1_mix_ser = mean_metric("serial_mid", None, "MIXED", "mean_phi4")
    h1_ok = (h1_and_par > h1_and_ser) and (h1_mix_par > h1_mix_ser)

    # H2: In serial_mid, inc_H1 < inc_H2 and inc_H1 < inc_A under both AND and MIXED
    h2_detail = {}
    h2_ok = True
    for r in ("AND", "MIXED"):
        i_h1 = mean_metric("serial_mid", None, r, "inc_H1")
        i_a = mean_metric("serial_mid", None, r, "inc_A")
        i_h2 = mean_metric("serial_mid", None, r, "inc_H2")
        ok = (i_h1 < i_h2) and (i_h1 < i_a)
        h2_detail[r] = {"inc_H1": i_h1, "inc_A": i_a, "inc_H2": i_h2, "ok": ok}
        h2_ok = h2_ok and ok

    # H3: Under MIXED, serial_{up,mid,down} spread > 0.15 and serial_mid lowest
    h3_up = mean_metric("serial_up", None, "MIXED", "mean_phi4")
    h3_mid = mean_metric("serial_mid", None, "MIXED", "mean_phi4")
    h3_down = mean_metric("serial_down", None, "MIXED", "mean_phi4")
    h3_vals = [h3_up, h3_mid, h3_down]
    h3_spread = (max(h3_vals) - min(h3_vals)) / max(h3_vals) if max(h3_vals) > 0 else 0.0
    h3_ok = (h3_spread > 0.15) and (h3_mid < h3_up) and (h3_mid < h3_down)

    # H4: override_mid alpha=0.0 -> 0.5 increases both mean_phi4 and inc_H1 under AND and MIXED
    h4_detail = {}
    h4_ok = True
    for r in ("AND", "MIXED"):
        p0 = mean_metric("override_mid", 0.0, r, "mean_phi4")
        p5 = mean_metric("override_mid", 0.5, r, "mean_phi4")
        i0 = mean_metric("override_mid", 0.0, r, "inc_H1")
        i5 = mean_metric("override_mid", 0.5, r, "inc_H1")
        ok = (p5 > p0) and (i5 > i0)
        h4_detail[r] = {"phi4_a0": p0, "phi4_a05": p5, "incH1_a0": i0, "incH1_a05": i5, "ok": ok}
        h4_ok = h4_ok and ok

    # H5: override_mid alpha=1.0 -> max_phi4 < 1e-12 and inc_A == 0.0 across all rules & noises
    a1_rows = [by_key[("override_mid", 1.0, r, e)] for r in RULES for e in NOISES]
    h5_max_phi4 = max(row["max_phi4"] for row in a1_rows)
    h5_max_inc_a = max(row["inc_A"] for row in a1_rows)
    h5_ok = (h5_max_phi4 < 1e-12) and (h5_max_inc_a == 0.0)

    # H6: Pooled over connected main archs (alpha != 1.0): XOR > MIXED > AND and eps 0.02 > 0.05 > 0.15
    conn_archs = [(a, al) for a, al in MAIN_ARCHS if al != 1.0]
    h6_rule_means = {}
    h6_noise_mono = {}
    for r in RULES:
        h6_rule_means[r] = float(
            np.mean([by_key[(a, al, r, e)]["mean_phi4"] for a, al in conn_archs for e in NOISES])
        )
        e_means = [
            float(np.mean([by_key[(a, al, r, e)]["mean_phi4"] for a, al in conn_archs]))
            for e in NOISES
        ]
        h6_noise_mono[r] = {
            "eps_0.02": e_means[0],
            "eps_0.05": e_means[1],
            "eps_0.15": e_means[2],
            "strict_mono": e_means[0] > e_means[1] > e_means[2],
        }
    h6_order_ok = h6_rule_means["XOR"] > h6_rule_means["MIXED"] > h6_rule_means["AND"]
    h6_ok = h6_order_ok and all(v["strict_mono"] for v in h6_noise_mono.values())

    return {
        "H1": {
            "supported": h1_ok,
            "AND_parallel": h1_and_par,
            "AND_serial_mid": h1_and_ser,
            "MIXED_parallel": h1_mix_par,
            "MIXED_serial_mid": h1_mix_ser,
        },
        "H2": {"supported": h2_ok, "detail": h2_detail},
        "H3": {
            "supported": h3_ok,
            "MIXED_serial_up": h3_up,
            "MIXED_serial_mid": h3_mid,
            "MIXED_serial_down": h3_down,
            "relative_spread": h3_spread,
        },
        "H4": {"supported": h4_ok, "detail": h4_detail},
        "H5": {
            "supported": h5_ok,
            "max_phi4_at_alpha1": h5_max_phi4,
            "max_inc_A_at_alpha1": h5_max_inc_a,
        },
        "H6": {
            "supported": h6_ok,
            "order_ok": h6_order_ok,
            "rule_means": h6_rule_means,
            "noise_mono": h6_noise_mono,
        },
    }


def run_quick() -> None:
    t0 = time.perf_counter()
    quick_tasks = [
        ("serial_ff", None, "AND", 0.05),
        ("serial_mid", None, "AND", 0.05),
        ("parallel", None, "AND", 0.05),
        ("override_mid", 0.5, "AND", 0.05),
        ("override_mid", 1.0, "AND", 0.05),
        ("serial_up", None, "MIXED", 0.05),
        ("serial_mid", None, "MIXED", 0.05),
        ("serial_down", None, "MIXED", 0.05),
        ("parallel", None, "MIXED", 0.05),
        ("override_mid", 0.5, "MIXED", 0.05),
        ("override_mid", 1.0, "MIXED", 0.05),
    ]
    for task in quick_tasks:
        r = eval_single_network(task)
        print(
            f"{r['label']} rule={r['rule']} eps={r['eps']:.2f}: "
            f"phi4={r['mean_phi4']:.6f} win_phi={r['mean_win_phi']:.6f} "
            f"inc=(H1:{r['inc_H1']:.4f},A:{r['inc_A']:.4f},H2:{r['inc_H2']:.4f},O:{r['inc_O']:.4f}) "
            f"c3={r['c3_passed']}"
        )
    print(f"QUICK OK ({time.perf_counter() - t0:.2f}s)")


def run_full(jobs: int) -> None:
    t0 = time.perf_counter()
    pyphi_root = pathlib.Path(pyphi.__file__).resolve().parent
    hashes_before = hash_pyphi_tree(pyphi_root)

    tasks: list[tuple[str, float | None, str, float]] = []
    for arch, alpha in MAIN_ARCHS:
        for rule in RULES:
            for eps in NOISES:
                tasks.append((arch, alpha, rule, eps))
    for rule in RULES:
        tasks.append(("serial_ff", None, rule, 0.05))

    jobs = max(1, min(2, jobs))
    if jobs == 1:
        results = [eval_single_network(t) for t in tasks]
    else:
        with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(eval_single_network, tasks))

    c1_rows = [r for r in results if r["arch"] == "serial_ff"]
    c1_max_phi4 = max(r["max_phi4"] for r in c1_rows)
    c1_report = {"passed": c1_max_phi4 < 1e-12, "max_phi4": c1_max_phi4, "n_networks": len(c1_rows)}
    c3_report = {
        "passed": all(r["c3_passed"] for r in results),
        "max_row_err": max(r["c3_max_row_err"] for r in results),
        "max_ci_residual": max(r["c3_max_ci_residual"] for r in results),
    }

    c2_report = run_control_c2()
    hypotheses = evaluate_hypotheses(results)
    audit = run_pyphi_audit(results, c2_report, hashes_before)

    elapsed = time.perf_counter() - t0
    out_dir = pathlib.Path(__file__).resolve().parent
    summary = {
        "study": "veto_cascade_chain_n4",
        "elapsed_s": elapsed,
        "n_networks": len(results),
        "total_sia_calls_sweep": sum(r["n_sia_calls"] for r in results),
        "total_sia_calls_c2": c2_report["total_pairs"] * 2,
        "controls": {"C1": c1_report, "C2": c2_report, "C3": c3_report},
        "hypotheses": hypotheses,
        "pyphi_audit": audit,
        "results": results,
    }
    (out_dir / "results.json").write_text(json.dumps(summary, indent=2) + "\n")

    csv_fields = [
        "label", "arch", "alpha", "rule", "eps",
        "mean_phi4", "max_phi4", "mean_raw_phi4",
        "mean_win_phi", "max_win_phi", "mean_win_size", "full_win_rate",
        "inc_H1", "inc_A", "inc_H2", "inc_O",
        "n_sia_calls", "n_neg_raw", "min_raw_phi", "c3_passed",
    ]
    with (out_dir / "results.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in results:
            w.writerow({k: r[k] for k in csv_fields})

    print(f"FULL RUN COMPLETE in {elapsed:.2f}s ({len(results)} networks, {summary['total_sia_calls_sweep']} sweep sia calls)")
    print(f"Controls: C1={c1_report['passed']} C2={c2_report['passed']} C3={c3_report['passed']}")
    for hk, hv in hypotheses.items():
        print(f"  {hk}: {'SUPPORTED' if hv['supported'] else 'REFUTED'}")
    print(
        f"PyPhi audit: {audit['reproduced_count']}/{audit['total_checked']} defects reproduced; "
        f"integrity clean={audit['integrity']['clean']} ({audit['integrity']['modified_files_count']}/{audit['integrity']['total_pyphi_files']} modified)"
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="Fast CI reproduction check (<45s)")
    ap.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = ap.parse_args()
    if args.quick:
        run_quick()
    else:
        run_full(args.jobs)


if __name__ == "__main__":
    main()
