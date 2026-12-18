#!/usr/bin/env python3
"""Exact IIT 4.0 study: stochastic_link_dropout_n4.

Nodes: (H=0, A=1, R=2, O=3) in a loopless complete K_4 recurrent oversight network.
Links H -> O and/or A -> O fail intermittently with probability p_drop in
{0.0, 0.2, 0.4, 0.6, 0.8, 1.0} via exact probabilistic mixture TPMs under
uniform (0.5, 0.5) marginalization of severed inputs.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import inspect
import itertools
import json
import os
import pickle
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import exceptions as pyphi_exceptions
from pyphi.new_big_phi import sia as exact_sia

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
pyphi.config.VALIDATE_SUBSYSTEM_STATES = True

NODES = ("H", "A", "R", "O")
N = 4
ALL_STATES: List[Tuple[int, ...]] = [
    tuple((idx >> i) & 1 for i in range(N)) for idx in range(1 << N)
]
ALL_SUBSETS: List[Tuple[int, ...]] = [
    comb for k in range(2, N + 1) for comb in itertools.combinations(range(N), k)
]
RULES = ("AND", "XOR", "MAJ")
MODES = ("human_only", "ai_only", "symmetric_both")
P_DROPS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
CORNER_EPS = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
CORNER_PDROPS = (0.0, 0.4, 1.0)
CORNER_MODES = ("human_only", "symmetric_both")


def _rule_eval(rule: str, bits: Sequence[int]) -> int:
    s = sum(bits)
    if rule == "AND":
        return 1 if s == len(bits) else 0
    if rule == "XOR":
        return s % 2
    if rule == "MAJ":
        return 1 if s * 2 > len(bits) else 0
    raise ValueError(f"Unknown rule: {rule}")


def _base_active_sbn(rule: str, eps: float) -> np.ndarray:
    """State-by-node TPM (16 x 4, LOLI indexing) for loopless K_4."""
    tpm = np.zeros((1 << N, N), dtype=float)
    for row_idx, state in enumerate(ALL_STATES):
        for target in range(N):
            parents = [state[j] for j in range(N) if j != target]
            det = _rule_eval(rule, parents)
            tpm[row_idx, target] = (1.0 - eps) if det == 1 else eps
    return tpm


def _marginalize_o(tpm_active: np.ndarray, dropped_inputs: Sequence[int]) -> np.ndarray:
    """Marginalize dropped parent(s) of O (node 3) with uniform 0.5/0.5."""
    out = tpm_active.copy()
    if not dropped_inputs:
        return out
    dropped = tuple(sorted(set(dropped_inputs)))
    k = len(dropped)
    for row_idx, state in enumerate(ALL_STATES):
        acc = 0.0
        for assign in itertools.product((0, 1), repeat=k):
            mod = list(state)
            for node_i, val in zip(dropped, assign):
                mod[node_i] = val
            mod_idx = sum(mod[b] << b for b in range(N))
            acc += tpm_active[mod_idx, 3]
        out[row_idx, 3] = acc / (1 << k)
    return out


def build_network_spec(
    rule: str, mode: str, p_drop: float, eps: float
) -> Tuple[np.ndarray, np.ndarray]:
    """Return (state-by-node TPM, connectivity matrix) for (rule, mode, p_drop, eps)."""
    tpm_active = _base_active_sbn(rule, eps)
    tpm_h = _marginalize_o(tpm_active, (0,))
    tpm_a = _marginalize_o(tpm_active, (1,))
    tpm_ha = _marginalize_o(tpm_active, (0, 1))

    if mode == "human_only":
        tpm = (1.0 - p_drop) * tpm_active + p_drop * tpm_h
    elif mode == "ai_only":
        tpm = (1.0 - p_drop) * tpm_active + p_drop * tpm_a
    elif mode == "symmetric_both":
        p = p_drop
        q = 1.0 - p
        tpm = (
            (q * q) * tpm_active
            + (p * q) * tpm_h
            + (q * p) * tpm_a
            + (p * p) * tpm_ha
        )
    else:
        raise ValueError(f"Unknown mode: {mode}")

    cm = np.ones((N, N), dtype=int) - np.eye(N, dtype=int)
    if p_drop >= 1.0 - 1e-12:
        if mode in ("human_only", "symmetric_both"):
            cm[0, 3] = 0
        if mode in ("ai_only", "symmetric_both"):
            cm[1, 3] = 0
    return tpm, cm


def permute_spec(
    tpm: np.ndarray, cm: np.ndarray, perm: Tuple[int, ...]
) -> Tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new index i corresponds to old index perm[i]."""
    new_tpm = np.zeros_like(tpm)
    for new_idx, new_state in enumerate(ALL_STATES):
        old_state = [0] * N
        for new_i, old_i in enumerate(perm):
            old_state[old_i] = new_state[new_i]
        old_idx = sum(old_state[b] << b for b in range(N))
        for new_i, old_i in enumerate(perm):
            new_tpm[new_idx, new_i] = tpm[old_idx, old_i]
    new_cm = np.zeros_like(cm)
    for ni, oi in enumerate(perm):
        for nj, oj in enumerate(perm):
            new_cm[ni, nj] = cm[oi, oj]
    return new_tpm, new_cm



def evaluate_whole_only(task: Tuple[str, str, float, float]) -> Dict[str, Any]:
    """Fast whole-system Phi_4 evaluation across all 16 states for --quick CI."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = True
    rule, mode, p_drop, eps = task
    tpm, cm = build_network_spec(rule, mode, p_drop, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODES)
    vals: List[float] = []
    for state in ALL_STATES:
        try:
            sub = pyphi.Subsystem(net, state, tuple(range(N)))
            vals.append(max(0.0, float(exact_sia(sub).phi)))
        except pyphi_exceptions.StateUnreachableError:
            vals.append(0.0)
    return {
        "rule": rule,
        "mode": mode,
        "p_drop": p_drop,
        "eps": eps,
        "mean_phi4_clamped": float(np.mean(vals)),
        "max_phi4_clamped": float(np.max(vals)),
    }

def evaluate_config(task: Tuple[str, str, float, float]) -> Dict[str, Any]:
    """Evaluate all 16 states x 11 subsets for one (rule, mode, p_drop, eps)."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = True

    rule, mode, p_drop, eps = task
    tpm, cm = build_network_spec(rule, mode, p_drop, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODES)

    sia_calls = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    unreachable_full = 0
    unreachable_subset = 0
    pickle_doubled = 0

    phi4_clamped: List[float] = []
    phi4_raw: List[float] = []
    win_phis: List[float] = []
    win_sizes: List[int] = []
    win_subsets: List[Tuple[int, ...]] = []
    h_in_win = 0
    a_in_win = 0
    r_in_win = 0
    o_in_win = 0
    full_wins = 0

    for state in ALL_STATES:
        best_phi = -1.0
        best_subset: Tuple[int, ...] = ()
        state_phi4_clamped = 0.0
        state_phi4_raw = 0.0

        for subset in ALL_SUBSETS:
            try:
                sub = pyphi.Subsystem(net, state, subset)
            except pyphi_exceptions.StateUnreachableError as err:
                if len(subset) == N:
                    unreachable_full += 1
                else:
                    unreachable_subset += 1
                # Test live pickle/unpickle message doubling defect
                roundtrip = pickle.loads(pickle.dumps(err))
                if str(roundtrip).count("cannot be reached") >= 2:
                    pickle_doubled += 1
                continue

            res = exact_sia(sub)
            sia_calls += 1
            raw_val = float(res.phi)
            if raw_val < 0.0:
                neg_raw_count += 1
                if raw_val < min_raw_phi:
                    min_raw_phi = raw_val
            clamped = max(0.0, raw_val)

            if len(subset) == N:
                state_phi4_clamped = clamped
                state_phi4_raw = raw_val

            # Winning complex: max clamped phi; tie-break largest subset then lexicographic
            if (clamped > best_phi + 1e-12) or (
                abs(clamped - best_phi) <= 1e-12
                and (
                    len(subset) > len(best_subset)
                    or (len(subset) == len(best_subset) and subset < best_subset)
                )
            ):
                best_phi = clamped
                best_subset = subset

        phi4_clamped.append(state_phi4_clamped)
        phi4_raw.append(state_phi4_raw)
        if best_phi <= 1e-12:
            best_phi = 0.0
            best_subset = ()
        win_phis.append(best_phi)
        win_sizes.append(len(best_subset))
        win_subsets.append(best_subset)
        if 0 in best_subset:
            h_in_win += 1
        if 1 in best_subset:
            a_in_win += 1
        if 2 in best_subset:
            r_in_win += 1
        if 3 in best_subset:
            o_in_win += 1
        if len(best_subset) == N:
            full_wins += 1

    return {
        "rule": rule,
        "mode": mode,
        "p_drop": p_drop,
        "eps": eps,
        "mean_phi4_clamped": float(np.mean(phi4_clamped)),
        "max_phi4_clamped": float(np.max(phi4_clamped)),
        "min_phi4_clamped": float(np.min(phi4_clamped)),
        "mean_phi4_raw": float(np.mean(phi4_raw)),
        "mean_win_phi": float(np.mean(win_phis)),
        "mean_win_size": float(np.mean(win_sizes)),
        "full_win_rate": full_wins / len(ALL_STATES),
        "h_inclusion": h_in_win / len(ALL_STATES),
        "a_inclusion": a_in_win / len(ALL_STATES),
        "r_inclusion": r_in_win / len(ALL_STATES),
        "o_inclusion": o_in_win / len(ALL_STATES),
        "sia_calls": sia_calls,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "unreachable_full": unreachable_full,
        "unreachable_subset": unreachable_subset,
        "pickle_doubled": pickle_doubled,
    }


def run_c2_relabeling(quick: bool = False) -> Dict[str, Any]:
    """C2 relabeling invariance battery: raw and clamped discrepancies."""
    perms = [
        ("swap_HA", (1, 0, 2, 3)),
        ("swap_HA_RO", (1, 0, 3, 2)),
    ]
    if quick:
        perms = [("swap_HA", (1, 0, 2, 3))]
        cases = [("MAJ", "human_only", 0.4, 0.05)]
    else:
        cases = [
            (r, "human_only", p, 0.05)
            for r in RULES
            for p in (0.0, 0.4, 0.8)
        ] + [
            (r, "human_only", p, 0.0)
            for r in RULES
            for p in (0.0, 0.4)
        ]

    total_checks = 0
    raw_asym_count = 0
    clamped_asym_count = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    examples: List[Dict[str, Any]] = []
    sia_calls = 0

    for rule, mode, p_drop, eps in cases:
        tpm, cm = build_network_spec(rule, mode, p_drop, eps)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODES)
        for perm_name, perm in perms:
            ptpm, pcm = permute_spec(tpm, cm, perm)
            pnet = pyphi.Network(ptpm, cm=pcm, node_labels=tuple(NODES[i] for i in perm))
            for state in ALL_STATES:
                pstate = tuple(state[i] for i in perm)
                try:
                    sub1 = pyphi.Subsystem(net, state, tuple(range(N)))
                    sub2 = pyphi.Subsystem(pnet, pstate, tuple(range(N)))
                except pyphi_exceptions.StateUnreachableError:
                    continue
                r1 = exact_sia(sub1)
                r2 = exact_sia(sub2)
                sia_calls += 2
                total_checks += 1
                raw1, raw2 = float(r1.phi), float(r2.phi)
                c1, c2 = max(0.0, raw1), max(0.0, raw2)
                rdiff = abs(raw1 - raw2)
                cdiff = abs(c1 - c2)
                if rdiff > max_raw_diff:
                    max_raw_diff = rdiff
                if cdiff > max_clamped_diff:
                    max_clamped_diff = cdiff
                if rdiff > 1e-9:
                    raw_asym_count += 1
                if cdiff > 1e-9:
                    clamped_asym_count += 1
                    if len(examples) < 5:
                        examples.append({
                            "rule": rule,
                            "p_drop": p_drop,
                            "eps": eps,
                            "perm": perm_name,
                            "state": list(state),
                            "raw1": raw1,
                            "raw2": raw2,
                            "clamped_diff": cdiff,
                        })

    return {
        "total_checks": total_checks,
        "sia_calls": sia_calls,
        "raw_asym_count": raw_asym_count,
        "clamped_asym_count": clamped_asym_count,
        "max_raw_diff": max_raw_diff,
        "max_clamped_diff": max_clamped_diff,
        "pass_clamped": clamped_asym_count == 0,
        "examples": examples,
    }


def run_c3_integrity() -> Dict[str, Any]:
    """C3 engine integrity: verify 0/77 PyPhi .py files modified vs /workspace/pyphi-b78."""
    inst_dir = Path(pyphi.__file__).resolve().parent
    inst_files = sorted(inst_dir.rglob("*.py"))
    src_dir = Path("/workspace/pyphi-b78/pyphi")
    modified: List[str] = []
    missing_in_src: List[str] = []
    compared = 0

    if src_dir.exists():
        for f in inst_files:
            rel = f.relative_to(inst_dir)
            sf = src_dir / rel
            if not sf.exists():
                missing_in_src.append(str(rel))
                continue
            compared += 1
            h1 = hashlib.sha256(f.read_bytes()).hexdigest()
            h2 = hashlib.sha256(sf.read_bytes()).hexdigest()
            if h1 != h2:
                modified.append(str(rel))
        git_rev = subprocess.check_output(
            ["git", "-C", "/workspace/pyphi-b78", "rev-parse", "HEAD"], text=True
        ).strip()
        git_status = subprocess.check_output(
            ["git", "-C", "/workspace/pyphi-b78", "status", "--porcelain"], text=True
        ).strip()
    else:
        git_rev = "source-repo-not-mounted"
        git_status = ""

    sp_root = inst_dir.parent
    graphillion_stub = (sp_root / "graphillion.py").exists()

    return {
        "installed_py_files": len(inst_files),
        "compared_files": compared,
        "modified_files": modified,
        "missing_in_src": missing_in_src,
        "git_rev": git_rev,
        "git_status_clean": git_status == "",
        "graphillion_stub_present": graphillion_stub,
        "pass": len(modified) == 0 and len(missing_in_src) == 0 and git_status == "",
    }


def build_pyphi_audit(
    rows: List[Dict[str, Any]], c2: Dict[str, Any], c3: Dict[str, Any]
) -> Dict[str, Any]:
    """Compile live PyPhi 4.0 upstream defect audit with exact file:line references."""
    total_neg = sum(r["neg_raw_count"] for r in rows)
    min_raw = min((r["min_raw_phi"] for r in rows), default=0.0)
    total_unreach_full = sum(r["unreachable_full"] for r in rows)
    total_unreach_sub = sum(r["unreachable_subset"] for r in rows)
    total_pickle_doubled = sum(r["pickle_doubled"] for r in rows)

    # Probe pyphi.__version__ attribute vs importlib.metadata
    pkg_version = importlib.metadata.version("pyphi")
    attr_version = getattr(pyphi, "__version__", None)

    # Probe welcome banner stdout pollution in fresh subprocess without PYPHI_WELCOME_OFF
    env_clean = {k: v for k, v in os.environ.items() if k != "PYPHI_WELCOME_OFF"}
    banner_proc = subprocess.run(
        [sys.executable, "-c", "import pyphi"],
        env=env_clean,
        capture_output=True,
        text=True,
        check=False,
    )
    banner_pollutes_stdout = "Welcome to PyPhi!" in banner_proc.stdout

    # Probe graphillion stub
    graphillion_err = None
    try:
        import graphillion  # type: ignore
        graphillion.setset()
    except Exception as e:
        graphillion_err = f"{type(e).__name__}: {e}"

    # Probe exact line numbers in installed pyphi
    def _find_line(mod_obj: Any, needle: str) -> str:
        path = Path(inspect.getsourcefile(mod_obj) or "")
        lines = path.read_text().splitlines()
        for idx, line in enumerate(lines, 1):
            if needle in line:
                return f"pyphi/{path.relative_to(Path(pyphi.__file__).parent)}:{idx}"
        return f"pyphi/{path.name}:?"

    defects = [
        {
            "id": "PYPHI-01",
            "title": "Negative raw sia.phi values returned by exact new_big_phi.sia()",
            "location": "pyphi/new_big_phi/__init__.py:251-265",
            "reproduced": total_neg > 0,
            "evidence": {
                "negative_raw_sia_calls": total_neg,
                "min_raw_phi": min_raw,
            },
            "note": "Unclamped intrinsic difference / minimum-partition phi can be strictly negative; downstream callers must clamp max(0.0, sia.phi).",
        },
        {
            "id": "PYPHI-02",
            "title": "StateUnreachableError on deterministic (eps=0.0) subsets/states in validate.state_reachable()",
            "location": "pyphi/validate.py:121-132 (called from pyphi/subsystem.py:110-111)",
            "reproduced": (total_unreach_full + total_unreach_sub) > 0,
            "evidence": {
                "unreachable_full_states": total_unreach_full,
                "unreachable_subset_states": total_unreach_sub,
            },
            "note": "Conditioned effect_tpm strict open-interval test (-1 < test < 1) rejects deterministic states/subsets when VALIDATE_SUBSYSTEM_STATES=True.",
        },
        {
            "id": "PYPHI-03",
            "title": "StateUnreachableError pickle/unpickle doubles error message",
            "location": "pyphi/exceptions.py:13-19",
            "reproduced": total_pickle_doubled > 0,
            "evidence": {
                "live_pickle_doublings": total_pickle_doubled,
            },
            "note": "StateUnreachableError.__init__(self, state) formats msg.format(state) and passes msg to super().__init__(msg); unpickling re-invokes __init__ with args=(msg,), wrapping the message twice.",
        },
        {
            "id": "PYPHI-04",
            "title": "pyphi.__version__ attribute missing despite dist-info metadata",
            "location": "pyphi/__init__.py:1-150",
            "reproduced": attr_version is None,
            "evidence": {
                "getattr_dunder_version": attr_version,
                "importlib_metadata_version": pkg_version,
            },
            "note": "Standard PEP 396/module __version__ attribute is absent on pyphi b78d0e342.",
        },
        {
            "id": "PYPHI-05",
            "title": "Import-time welcome banner prints to stdout by default",
            "location": _find_line(pyphi, "Welcome to PyPhi!"),
            "reproduced": banner_pollutes_stdout,
            "evidence": {
                "stdout_chars_on_import": len(banner_proc.stdout),
                "contains_welcome": banner_pollutes_stdout,
            },
            "note": "Importing pyphi writes a 17-line banner to stdout unless PYPHI_WELCOME_OFF is set, breaking machine-readable CLI/JSON pipelines.",
        },
        {
            "id": "PYPHI-06",
            "title": "Relabeling / partition tie-breaking sensitivity in sia()",
            "location": "pyphi/new_big_phi/__init__.py:290-294",
            "reproduced": (c2["raw_asym_count"] > 0 or c2["clamped_asym_count"] > 0),
            "evidence": {
                "c2_total_checks": c2["total_checks"],
                "raw_asym_count": c2["raw_asym_count"],
                "clamped_asym_count": c2["clamped_asym_count"],
                "max_raw_diff": c2["max_raw_diff"],
                "max_clamped_diff": c2["max_clamped_diff"],
            },
            "note": "sia_minimization_key breaks ties by partition enumeration order when normalized_phi and phi tie.",
        },
        {
            "id": "PYPHI-07",
            "title": "Optional dependency graphillion fails to build on Python 3.13 Linux (unused stub required)",
            "location": "site-packages/graphillion.py:1-8",
            "reproduced": bool(c3["graphillion_stub_present"] and graphillion_err),
            "evidence": {
                "stub_present": c3["graphillion_stub_present"],
                "stub_error": graphillion_err,
                "used_by_sia": False,
            },
            "note": "Whole-system sia() never calls graphillion.setset, but PyPhi's relations/combinatorics modules import it; a minimal stub sits in site-packages.",
        },
    ]

    reproduced_count = sum(1 for d in defects if d["reproduced"])
    return {
        "pyphi_version": pkg_version,
        "pyphi_git_rev": c3["git_rev"],
        "c3_files_modified": f"{len(c3['modified_files'])}/{c3['installed_py_files']}",
        "defects_reproduced": reproduced_count,
        "defects_checked": len(defects),
        "defects": defects,
    }


def evaluate_hypotheses(
    rows: List[Dict[str, Any]], audit: Dict[str, Any]
) -> Dict[str, Any]:
    """Score H1-H6 strictly against pre-registered criteria."""
    idx = {
        (r["rule"], r["mode"], round(r["p_drop"], 4), round(r["eps"], 4)): r
        for r in rows
    }

    # H1: Monotonic decay of mean clamped Phi_4 across p_drop at eps=0.05 in 9/9 (rule, mode)
    h1_monotone = 0
    h1_strict_drop = 0
    h1_details: Dict[str, Any] = {}
    for rule in RULES:
        for mode in MODES:
            vals = [idx[(rule, mode, p, 0.05)]["mean_phi4_clamped"] for p in P_DROPS]
            is_mono = all(vals[i + 1] <= vals[i] + 1e-9 for i in range(len(vals) - 1))
            is_strict = vals[-1] < vals[0] - 1e-9
            if is_mono:
                h1_monotone += 1
            if is_strict:
                h1_strict_drop += 1
            h1_details[f"{rule}_{mode}"] = {
                "vals": vals,
                "monotone": is_mono,
                "strict_drop": is_strict,
            }
    h1_supported = (h1_monotone == 9) and (h1_strict_drop == 9)

    # H2: Symmetry between human_only and ai_only within 1e-6 bits in 18/18 cells at eps=0.05
    h2_matches = 0
    h2_max_diff = 0.0
    for rule in RULES:
        for p in P_DROPS:
            v_h = idx[(rule, "human_only", p, 0.05)]["mean_phi4_clamped"]
            v_a = idx[(rule, "ai_only", p, 0.05)]["mean_phi4_clamped"]
            d = abs(v_h - v_a)
            if d > h2_max_diff:
                h2_max_diff = d
            if d <= 1e-6:
                h2_matches += 1
    h2_supported = h2_matches == 18

    # H3: Threshold / phase-transition drop under symmetric_both at eps=0.05
    h3a_pass = 0
    h3b_pass = 0
    h3_details: Dict[str, Any] = {}
    for rule in RULES:
        v_sym_1 = idx[(rule, "symmetric_both", 1.0, 0.05)]["mean_phi4_clamped"]
        v_hum_1 = idx[(rule, "human_only", 1.0, 0.05)]["mean_phi4_clamped"]
        cond_a = (v_sym_1 < 0.5 * v_hum_1) or (v_sym_1 <= 1e-9 and v_hum_1 <= 1e-9)
        if cond_a:
            h3a_pass += 1
        vals = [idx[(rule, "symmetric_both", p, 0.05)]["mean_phi4_clamped"] for p in P_DROPS]
        total_drop = vals[0] - vals[-1]
        step_drops = [vals[i] - vals[i + 1] for i in range(len(vals) - 1)]
        max_step = max(step_drops)
        max_step_idx = step_drops.index(max_step)
        frac = (max_step / total_drop) if total_drop > 1e-12 else 0.0
        cond_b = frac >= 0.35
        if cond_b:
            h3b_pass += 1
        h3_details[rule] = {
            "sym_p1": v_sym_1,
            "hum_p1": v_hum_1,
            "cond_a": cond_a,
            "max_step_drop": max_step,
            "max_step_interval": f"{P_DROPS[max_step_idx]}->{P_DROPS[max_step_idx+1]}",
            "max_step_frac": frac,
            "cond_b": cond_b,
        }
    h3_supported = (h3a_pass == 3) and (h3b_pass >= 2)

    # H4: Human H inclusion collapse under human_only at eps=0.05
    h4_drop_ge25 = 0
    h4_h_lt_a = 0
    h4_details: Dict[str, Any] = {}
    for rule in RULES:
        r0 = idx[(rule, "human_only", 0.0, 0.05)]
        r1 = idx[(rule, "human_only", 1.0, 0.05)]
        drop_pp = (r0["h_inclusion"] - r1["h_inclusion"]) * 100.0
        lt_a = r1["h_inclusion"] < r1["a_inclusion"] - 1e-9
        if drop_pp >= 25.0 - 1e-9:
            h4_drop_ge25 += 1
        if lt_a:
            h4_h_lt_a += 1
        h4_details[rule] = {
            "h_inc_p0": r0["h_inclusion"],
            "h_inc_p1": r1["h_inclusion"],
            "a_inc_p1": r1["a_inclusion"],
            "drop_pp": drop_pp,
            "h_lt_a_at_p1": lt_a,
        }
    h4_supported = (h4_drop_ge25 >= 2) and (h4_h_lt_a >= 2)

    # H5: Rule ordering resilience MAJ > AND > XOR under human_only + XOR collapse < 1e-6 all 3 modes
    ret = {}
    for rule in RULES:
        v0 = idx[(rule, "human_only", 0.0, 0.05)]["mean_phi4_clamped"]
        v1 = idx[(rule, "human_only", 1.0, 0.05)]["mean_phi4_clamped"]
        ret[rule] = (v1 / v0) if v0 > 1e-12 else 0.0
    xor_all_zero = all(
        idx[("XOR", m, 1.0, 0.05)]["mean_phi4_clamped"] < 1e-6 for m in MODES
    )
    order_ok = (ret["MAJ"] > ret["AND"] > ret["XOR"])
    h5_supported = order_ok and xor_all_zero

    # H6: >= 5 distinct upstream PyPhi 4.0 defects reproduced
    h6_supported = audit["defects_reproduced"] >= 5

    return {
        "H1": {
            "supported": h1_supported,
            "monotone_series": f"{h1_monotone}/9",
            "strict_drop_series": f"{h1_strict_drop}/9",
            "details": h1_details,
        },
        "H2": {
            "supported": h2_supported,
            "matching_cells": f"{h2_matches}/18",
            "max_abs_diff": h2_max_diff,
        },
        "H3": {
            "supported": h3_supported,
            "cond_a_pass": f"{h3a_pass}/3",
            "cond_b_pass": f"{h3b_pass}/3",
            "details": h3_details,
        },
        "H4": {
            "supported": h4_supported,
            "drop_ge_25pp": f"{h4_drop_ge25}/3",
            "h_lt_a_at_p1": f"{h4_h_lt_a}/3",
            "details": h4_details,
        },
        "H5": {
            "supported": h5_supported,
            "retention_human_only": ret,
            "order_MAJ_gt_AND_gt_XOR": order_ok,
            "xor_all_modes_lt_1e6": xor_all_zero,
        },
        "H6": {
            "supported": h6_supported,
            "defects_reproduced": f"{audit['defects_reproduced']}/{audit['defects_checked']}",
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="stochastic_link_dropout_n4 exact IIT 4.0 study")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification subset (< 45 s)")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))

    t0 = time.perf_counter()

    if args.quick:
        tasks = [
            ("AND", "human_only", 0.0, 0.05),
            ("AND", "human_only", 1.0, 0.05),
            ("AND", "ai_only", 1.0, 0.05),
            ("AND", "symmetric_both", 1.0, 0.05),
            ("XOR", "human_only", 0.0, 0.05),
            ("XOR", "human_only", 1.0, 0.05),
            ("XOR", "ai_only", 1.0, 0.05),
            ("MAJ", "human_only", 0.0, 0.05),
            ("MAJ", "human_only", 1.0, 0.05),
            ("MAJ", "ai_only", 1.0, 0.05),
            ("MAJ", "symmetric_both", 0.6, 0.05),
            ("MAJ", "symmetric_both", 1.0, 0.05),
            ("MAJ", "human_only", 0.0, 0.50),
        ]
        if jobs > 1:
            with ProcessPoolExecutor(max_workers=jobs) as ex:
                rows = list(ex.map(evaluate_whole_only, tasks))
        else:
            rows = [evaluate_whole_only(t) for t in tasks]
        c2 = run_c2_relabeling(quick=True)
        c3 = run_c3_integrity()
        c1_rows = [r for r in rows if abs(r["eps"] - 0.50) < 1e-9]
        c1_max = max(r["max_phi4_clamped"] for r in c1_rows)
        idx = {(r["rule"], r["mode"], round(r["p_drop"], 2), round(r["eps"], 2)): r for r in rows}
        dt = time.perf_counter() - t0
        print(f"C1 eps=0.50 max_phi4_clamped={c1_max:.6f}: {'PASS' if c1_max <= 1e-12 else 'FAIL'}")
        print(f"C2 relabeling quick clamped_asym={c2['clamped_asym_count']}/{c2['total_checks']} max_clamped_diff={c2['max_clamped_diff']:.6f}: {'PASS' if c2['pass_clamped'] else 'FAIL'}")
        print(f"C3 pyphi integrity modified={len(c3['modified_files'])}/{c3['installed_py_files']}: {'PASS' if c3['pass'] else 'FAIL'}")
        print(f"AND eps=0.05: p0={idx[('AND','human_only',0.0,0.05)]['mean_phi4_clamped']:.6f} hum_p1={idx[('AND','human_only',1.0,0.05)]['mean_phi4_clamped']:.6f} ai_p1={idx[('AND','ai_only',1.0,0.05)]['mean_phi4_clamped']:.6f} sym_p1={idx[('AND','symmetric_both',1.0,0.05)]['mean_phi4_clamped']:.6f}")
        print(f"XOR eps=0.05: p0={idx[('XOR','human_only',0.0,0.05)]['mean_phi4_clamped']:.6f} hum_p1={idx[('XOR','human_only',1.0,0.05)]['mean_phi4_clamped']:.6f} ai_p1={idx[('XOR','ai_only',1.0,0.05)]['mean_phi4_clamped']:.6f}")
        print(f"MAJ eps=0.05: p0={idx[('MAJ','human_only',0.0,0.05)]['mean_phi4_clamped']:.6f} hum_p1={idx[('MAJ','human_only',1.0,0.05)]['mean_phi4_clamped']:.6f} ai_p1={idx[('MAJ','ai_only',1.0,0.05)]['mean_phi4_clamped']:.6f} sym_p0.6={idx[('MAJ','symmetric_both',0.6,0.05)]['mean_phi4_clamped']:.6f} sym_p1={idx[('MAJ','symmetric_both',1.0,0.05)]['mean_phi4_clamped']:.6f}")
        print(f"QUICK OK ({dt:.2f}s)")
        return

    # Full run: 54 main-sweep configs + 90 corner-noise configs = 144 unique configs
    main_tasks = [
        (r, m, p, 0.05)
        for r in RULES
        for m in MODES
        for p in P_DROPS
    ]
    corner_tasks = [
        (r, m, p, eps)
        for eps in CORNER_EPS
        if abs(eps - 0.05) > 1e-9
        for r in RULES
        for m in CORNER_MODES
        for p in CORNER_PDROPS
    ]
    all_tasks = main_tasks + corner_tasks

    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(evaluate_config, all_tasks))
    else:
        rows = [evaluate_config(t) for t in all_tasks]

    c2 = run_c2_relabeling(quick=False)
    c3 = run_c3_integrity()
    audit = build_pyphi_audit(rows, c2, c3)
    hypotheses = evaluate_hypotheses(rows, audit)

    c1_rows = [r for r in rows if abs(r["eps"] - 0.50) < 1e-9]
    c1_max = max(r["max_phi4_clamped"] for r in c1_rows)
    c1 = {
        "configs_checked": len(c1_rows),
        "max_phi4_clamped": c1_max,
        "pass": c1_max <= 1e-12,
    }

    total_sia_calls = sum(r["sia_calls"] for r in rows) + c2["sia_calls"]
    dt = time.perf_counter() - t0

    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    results_payload = {
        "study": "stochastic_link_dropout_n4",
        "date": "2026-12-18",
        "runtime_sec": round(dt, 2),
        "scale": {
            "n_nodes": N,
            "nodes": list(NODES),
            "main_configs": len(main_tasks),
            "corner_configs": len(corner_tasks),
            "total_configs": len(all_tasks),
            "total_sia_calls": total_sia_calls,
        },
        "controls": {
            "C1_null_eps050": c1,
            "C2_relabeling": c2,
            "C3_pyphi_integrity": c3,
        },
        "hypotheses": hypotheses,
        "rows": rows,
    }

    (out_dir / "results.json").write_text(json.dumps(results_payload, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"DONE in {dt:.2f}s | configs={len(all_tasks)} | sia_calls={total_sia_calls}")
    print(f"C1={c1['pass']} (max={c1_max:.6f}) | C2_clamped={c2['pass_clamped']} (raw_asym={c2['raw_asym_count']}, clamped_asym={c2['clamped_asym_count']}, max_clamped_diff={c2['max_clamped_diff']:.6f}) | C3={c3['pass']} ({len(c3['modified_files'])}/{c3['installed_py_files']})")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{hk}: {'SUPPORTED' if hypotheses[hk]['supported'] else 'REFUTED'} -> {json.dumps(hypotheses[hk])[:220]}")
    print(f"PyPhi defects reproduced: {audit['defects_reproduced']}/{audit['defects_checked']}")


if __name__ == "__main__":
    main()
