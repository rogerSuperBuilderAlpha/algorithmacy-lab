"""Macro-timescale Phi stability and PyPhi conditional-independence audit.

Evaluates exact IIT 4.0 whole-system Phi and maximal_complex membership across
macro timescales k in {1, 2, 3, 4} (P_k = P_1^k) for deterministic (eps = 0)
and noisy (eps = 0.05) discrete Markov TPMs on n = 3 (100 forms) and n = 4
(32 forms), and audits PyPhi's state-by-state / state-by-node conversion,
conditional-independence validation, and connectivity-matrix inference.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import time
import warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import convert, exceptions, new_big_phi
from pyphi.tpm import ExplicitTPM

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"
SEED = 20261217
PHI_POS_TOL = 1e-12
CM_TOL = 1e-12
TIE_TOL = 1e-9

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
pyphi.config.VALIDATE_SUBSYSTEM_STATES = False


# ---------------------------------------------------------------------------
# Panel construction (100% deterministic, zero-peeking, purely structural)
# ---------------------------------------------------------------------------

def _le_states(n: int) -> List[Tuple[int, ...]]:
    return [tuple((i >> b) & 1 for b in range(n)) for i in range(1 << n)]


def _tpm_from_fn(n: int, fn) -> np.ndarray:
    """Build 2D state-by-node deterministic TPM (2^n, n) in little-endian order."""
    states = _le_states(n)
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx, s in enumerate(states):
        nxt = fn(s)
        for j in range(n):
            tpm[idx, j] = float(nxt[j])
    return tpm


def _two_input_gate(code: int, a: int, b: int) -> int:
    # bit index = a + 2*b
    return (code >> (a + 2 * b)) & 1


GATE16_NAMES = [
    "CONST_0", "AND", "W_AND_NOT_C", "W",
    "NOT_W_AND_C", "C", "XOR", "OR",
    "NOR", "XNOR", "NOT_C", "W_OR_NOT_C",
    "NOT_W", "NOT_W_OR_C", "NAND", "CONST_1",
]


def _is_strongly_connected(cm: np.ndarray) -> bool:
    n = cm.shape[0]
    for src in range(n):
        seen = {src}
        stack = [src]
        while stack:
            u = stack.pop()
            for v in range(n):
                if cm[u, v] and v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) < n:
            return False
    return True


def _infer_cm_with_tol(sbn_md: np.ndarray, tol: float = CM_TOL) -> Tuple[np.ndarray, np.ndarray]:
    """Return (cm_tol, max_diff_matrix) from multidimensional state-by-node TPM."""
    n = sbn_md.shape[-1]
    cm = np.zeros((n, n), dtype=int)
    max_diff = np.zeros((n, n), dtype=float)
    for a in range(n):
        sl0 = [slice(None)] * n
        sl1 = [slice(None)] * n
        sl0[a] = 0
        sl1[a] = 1
        diff = np.abs(sbn_md[tuple(sl0)] - sbn_md[tuple(sl1)])
        md = diff.reshape(-1, n).max(axis=0)
        max_diff[a, :] = md
        cm[a, :] = (md > tol).astype(int)
    return cm, max_diff


@dataclass
class FormSpec:
    form_id: str
    n: int
    family: str
    labels: Tuple[str, ...]
    tpm_det: np.ndarray  # shape (2^n, n)


def build_panel_n3() -> List[FormSpec]:
    forms: List[FormSpec] = []
    labels = ("W", "S", "C")

    # 1. strict_mediation (16 forms): W'=S, C'=S, S'=g(W, C)
    for code, name in enumerate(GATE16_NAMES):
        def make_fn(c):
            return lambda s: (s[1], _two_input_gate(c, s[0], s[2]), s[1])
        forms.append(FormSpec(
            form_id=f"n3_sm_{name}",
            n=3,
            family="strict_mediation",
            labels=labels,
            tpm_det=_tpm_from_fn(3, make_fn(code)),
        ))

    # 2. cycles (12 forms)
    cycle_defs = [
        ("pure_fwd", lambda s: (s[2], s[0], s[1])),
        ("pure_rev", lambda s: (s[1], s[2], s[0])),
        ("inv_one", lambda s: (1 - s[2], s[0], s[1])),
        ("inv_all", lambda s: (1 - s[2], 1 - s[0], 1 - s[1])),
        ("cyc_S_or", lambda s: (s[2], s[0] | s[1], s[1])),
        ("cyc_S_and", lambda s: (s[2], s[0] & s[1], s[1])),
        ("cyc_S_xor", lambda s: (s[2], s[0] ^ s[1], s[1])),
        ("cyc_all_or", lambda s: (s[2] | s[0], s[0] | s[1], s[1] | s[2])),
        ("cyc_all_and", lambda s: (s[2] & s[0], s[0] & s[1], s[1] & s[2])),
        ("cyc_all_xor", lambda s: (s[2] ^ s[0], s[0] ^ s[1], s[1] ^ s[2])),
        ("cyc_joint_and", lambda s: (s[2], s[0] & s[2], s[1])),
        ("cyc_joint_xor", lambda s: (s[2], s[0] ^ s[2], s[1])),
    ]
    for name, fn in cycle_defs:
        forms.append(FormSpec(
            form_id=f"n3_cyc_{name}",
            n=3,
            family="cycles",
            labels=labels,
            tpm_det=_tpm_from_fn(3, fn),
        ))

    # 3. directive_and_peer (16 forms)
    gc_defs = [
        ("C", lambda c, s: c),
        ("C_or_S", lambda c, s: c | s),
        ("C_and_S", lambda c, s: c & s),
        ("C_xor_S", lambda c, s: c ^ s),
    ]
    gs_defs = [
        ("AND", lambda w, c: w & c),
        ("XOR", lambda w, c: w ^ c),
    ]
    for gc_name, gc_fn in gc_defs:
        for gs_name, gs_fn in gs_defs:
            def make_fn(gc, gs):
                return lambda st: (st[1], gs(st[0], st[2]), gc(st[2], st[1]))
            forms.append(FormSpec(
                form_id=f"n3_dir1_{gc_name}_S_{gs_name}",
                n=3,
                family="directive_and_peer",
                labels=labels,
                tpm_det=_tpm_from_fn(3, make_fn(gc_fn, gs_fn)),
            ))

    peer_defs = [
        ("peer_and_or_xor", lambda s: (s[0] & s[2], s[0] ^ s[2], s[0] | s[2])),
        ("peer_maj3_all", lambda s: (int(sum(s) >= 2), int(sum(s) >= 2), int(sum(s) >= 2))),
        ("peer_parity_all", lambda s: (s[0] ^ s[1] ^ s[2], s[0] ^ s[1] ^ s[2], s[0] ^ s[1] ^ s[2])),
        ("peer_and3_all", lambda s: (s[0] & s[1] & s[2], s[0] & s[1] & s[2], s[0] & s[1] & s[2])),
        ("peer_or3_all", lambda s: (s[0] | s[1] | s[2], s[0] | s[1] | s[2], s[0] | s[1] | s[2])),
        ("peer_wc_and_s_maj", lambda s: (s[1] & s[2], int(sum(s) >= 2), s[0] & s[1])),
        ("peer_wc_or_s_xor", lambda s: (s[1] | s[2], s[0] ^ s[2], s[0] | s[1])),
        ("peer_veto_ring", lambda s: (s[1] & (1 - s[2]), s[0] & (1 - s[2]), s[0] | s[1])),
    ]
    for name, fn in peer_defs:
        forms.append(FormSpec(
            form_id=f"n3_peer_{name}",
            n=3,
            family="directive_and_peer",
            labels=labels,
            tpm_det=_tpm_from_fn(3, fn),
        ))

    # 4. sc_canalizing (24 forms)
    sc_defs = [
        ("th2_ring", lambda s: (int(s[0] + s[2] >= 2), int(s[0] + s[1] >= 2), int(s[1] + s[2] >= 2))),
        ("th1_ring_invS", lambda s: (s[1] | s[2], 1 - (s[0] | s[2]), s[0] | s[1])),
        ("can_01", lambda s: (s[1] & s[2], s[0] | s[2], s[0] & s[1])),
        ("can_02", lambda s: (s[1] | s[2], s[0] & s[2], s[0] | s[1])),
        ("can_03", lambda s: (s[1] & (1 - s[2]), s[2] & (1 - s[0]), s[0] & (1 - s[1]))),
        ("can_04", lambda s: (s[1] | (1 - s[2]), s[2] | (1 - s[0]), s[0] | (1 - s[1]))),
        ("can_05", lambda s: (s[1] ^ s[2], s[0] & s[2], s[0] | s[1])),
        ("can_06", lambda s: (s[1] ^ s[2], s[0] | s[2], s[0] & s[1])),
        ("can_07", lambda s: (s[0] & s[1], s[1] & s[2], s[2] | s[0])),
        ("can_08", lambda s: (s[0] | s[1], s[1] | s[2], s[2] & s[0])),
        ("can_09", lambda s: (s[1], s[0] | s[2], s[1] & s[2])),
        ("can_10", lambda s: (s[1], s[0] & s[2], s[1] | s[2])),
        ("can_11", lambda s: (s[1] & s[0], s[0] | s[2], s[1])),
        ("can_12", lambda s: (s[1] | s[0], s[0] & s[2], s[1])),
        ("can_13", lambda s: (1 - (s[1] & s[2]), 1 - (s[0] & s[2]), 1 - (s[0] & s[1]))),
        ("can_14", lambda s: (1 - (s[1] | s[2]), 1 - (s[0] | s[2]), 1 - (s[0] | s[1]))),
        ("can_15", lambda s: (s[1] ^ s[2], s[0] ^ s[2], s[0] ^ s[1])),
        ("can_16", lambda s: (s[0] ^ s[1] ^ s[2], s[0] & s[2], s[1])),
        ("can_17", lambda s: (s[2], s[0] ^ s[1] ^ s[2], s[1])),
        ("can_18", lambda s: (int(s[0] + s[1] + s[2] >= 2), s[0], s[1])),
        ("can_19", lambda s: (int(s[0] + s[1] + s[2] >= 2), s[0] & s[2], s[1] | s[0])),
        ("can_20", lambda s: (s[2] & (s[0] | s[1]), s[0] & (s[1] | s[2]), s[1] & (s[0] | s[2]))),
        ("can_21", lambda s: (s[2] | (s[0] & s[1]), s[0] | (s[1] & s[2]), s[1] | (s[0] & s[2]))),
        ("can_22", lambda s: (s[1] & (1 - s[0]), s[2] & (1 - s[1]), s[0] & (1 - s[2]))),
    ]
    for name, fn in sc_defs:
        forms.append(FormSpec(
            form_id=f"n3_sc_{name}",
            n=3,
            family="sc_canalizing",
            labels=labels,
            tpm_det=_tpm_from_fn(3, fn),
        ))

    # 5. seeded_random_n3 (32 forms)
    rng = np.random.default_rng(SEED)
    for idx in range(32):
        tpm = np.zeros((8, 3), dtype=float)
        for node in range(3):
            col = rng.integers(0, 2, size=8)
            while col.sum() in (0, 8):
                col = rng.integers(0, 2, size=8)
            tpm[:, node] = col.astype(float)
        forms.append(FormSpec(
            form_id=f"n3_rand_{idx:02d}",
            n=3,
            family="seeded_random_n3",
            labels=labels,
            tpm_det=tpm,
        ))

    assert len(forms) == 100, f"Expected 100 n=3 forms, got {len(forms)}"
    return forms


def build_panel_n4() -> List[FormSpec]:
    forms: List[FormSpec] = []
    labels_star = ("P0", "P1", "P2", "S")
    labels_2m = ("W", "S1", "S2", "C")

    # 1. cycles_n4 (8 forms)
    cyc4_defs = [
        ("pure_4cyc", lambda s: (s[3], s[0], s[1], s[2])),
        ("inv_4cyc", lambda s: (1 - s[3], s[0], s[1], s[2])),
        ("4cyc_self_or", lambda s: (s[3] | s[0], s[0] | s[1], s[1] | s[2], s[2] | s[3])),
        ("4cyc_self_and", lambda s: (s[3] & s[0], s[0] & s[1], s[1] & s[2], s[2] & s[3])),
        ("4cyc_self_xor", lambda s: (s[3] ^ s[0], s[0] ^ s[1], s[1] ^ s[2], s[2] ^ s[3])),
        ("bidir_ring_or", lambda s: (s[3] | s[1], s[0] | s[2], s[1] | s[3], s[2] | s[0])),
        ("bidir_ring_and", lambda s: (s[3] & s[1], s[0] & s[2], s[1] & s[3], s[2] & s[0])),
        ("bidir_ring_xor", lambda s: (s[3] ^ s[1], s[0] ^ s[2], s[1] ^ s[3], s[2] ^ s[0])),
    ]
    for name, fn in cyc4_defs:
        forms.append(FormSpec(
            form_id=f"n4_cyc_{name}",
            n=4,
            family="cycles_n4",
            labels=labels_star,
            tpm_det=_tpm_from_fn(4, fn),
        ))

    # 2. star_hubs_n4 (8 forms)
    star_defs = [
        ("AND3", lambda s: (s[3], s[3], s[3], s[0] & s[1] & s[2])),
        ("OR3", lambda s: (s[3], s[3], s[3], s[0] | s[1] | s[2])),
        ("MAJ3", lambda s: (s[3], s[3], s[3], int(s[0] + s[1] + s[2] >= 2))),
        ("XOR3", lambda s: (s[3], s[3], s[3], s[0] ^ s[1] ^ s[2])),
        ("NAND3", lambda s: (s[3], s[3], s[3], 1 - (s[0] & s[1] & s[2]))),
        ("NOR3", lambda s: (s[3], s[3], s[3], 1 - (s[0] | s[1] | s[2]))),
        ("WEIGHTED_211_Q2", lambda s: (s[3], s[3], s[3], int(2 * s[0] + s[1] + s[2] >= 2))),
        ("VETO_01_NOT2", lambda s: (s[3], s[3], s[3], s[0] & s[1] & (1 - s[2]))),
    ]
    for name, fn in star_defs:
        forms.append(FormSpec(
            form_id=f"n4_star_{name}",
            n=4,
            family="star_hubs_n4",
            labels=labels_star,
            tpm_det=_tpm_from_fn(4, fn),
        ))

    # 3. two_mediator_n4 (8 forms)
    tm_defs = [
        ("and_and", lambda s: (s[1], s[0] & s[2], s[1] & s[3], s[2])),
        ("or_or", lambda s: (s[1], s[0] | s[2], s[1] | s[3], s[2])),
        ("xor_xor", lambda s: (s[1], s[0] ^ s[2], s[1] ^ s[3], s[2])),
        ("and_or", lambda s: (s[1], s[0] & s[2], s[1] | s[3], s[2])),
        ("copy_relay", lambda s: (s[1], s[2], s[0], s[2])),
        ("cross_and", lambda s: (s[1], s[0] & s[3], s[0] & s[1], s[2])),
        ("cross_xor", lambda s: (s[1], s[0] ^ s[3], s[1] ^ s[0], s[2])),
        ("maj_pair", lambda s: (s[1], int(s[0] + s[2] + s[3] >= 2), int(s[0] + s[1] + s[3] >= 2), s[2])),
    ]
    for name, fn in tm_defs:
        forms.append(FormSpec(
            form_id=f"n4_2med_{name}",
            n=4,
            family="two_mediator_n4",
            labels=labels_2m,
            tpm_det=_tpm_from_fn(4, fn),
        ))

    # 4. seeded_random_n4 (8 forms)
    rng = np.random.default_rng(SEED + 4)
    idx = 0
    while idx < 8:
        tpm = np.zeros((16, 4), dtype=float)
        for node in range(4):
            k_in = int(rng.integers(2, 4))
            ins = sorted(rng.choice(4, size=k_in, replace=False).tolist())
            tt = rng.integers(0, 2, size=1 << k_in)
            while tt.sum() in (0, 1 << k_in):
                tt = rng.integers(0, 2, size=1 << k_in)
            for s_idx, st in enumerate(_le_states(4)):
                key = sum(st[b] << pos for pos, b in enumerate(ins))
                tpm[s_idx, node] = float(tt[key])
        sbn_md = convert.to_multidimensional(tpm)
        cm, _ = _infer_cm_with_tol(sbn_md)
        if _is_strongly_connected(cm):
            forms.append(FormSpec(
                form_id=f"n4_rand_{idx:02d}",
                n=4,
                family="seeded_random_n4",
                labels=labels_star,
                tpm_det=tpm,
            ))
            idx += 1

    assert len(forms) == 32, f"Expected 32 n=4 forms, got {len(forms)}"
    return forms


# ---------------------------------------------------------------------------
# Core evaluation for one (form, eps, k)
# ---------------------------------------------------------------------------


def _safe_whole_phi(net: pyphi.Network, state: Tuple[int, ...], all_nodes: Tuple[int, ...]) -> float:
    try:
        sub = pyphi.Subsystem(net, state, all_nodes)
        return float(new_big_phi.sia(sub).phi)
    except exceptions.StateUnreachableError:
        return 0.0


def _safe_irreducible_complexes(net: pyphi.Network, state: Tuple[int, ...]):
    try:
        return list(new_big_phi.irreducible_complexes(net, state))
    except exceptions.StateUnreachableError:
        return []


def _apply_noise(tpm_det: np.ndarray, eps: float) -> np.ndarray:
    if eps == 0.0:
        return tpm_det.copy()
    return (1.0 - eps) * tpm_det + eps * (1.0 - tpm_det)


def _compute_pk_and_ci(tpm_1: np.ndarray, k: int) -> Dict:
    """Compute P_1^k, conditional-independence residuals, and PyPhi diagnostics."""
    p1 = convert.state_by_node2state_by_state(tpm_1)
    pk = p1 if k == 1 else np.linalg.matrix_power(p1, k)
    tk_proj_md = convert.state_by_state2state_by_node(pk)
    pk_proj = convert.state_by_node2state_by_state(tk_proj_md)

    diff = np.abs(pk - pk_proj)
    ci_linf = float(diff.max())
    ci_tv_max = float(0.5 * diff.sum(axis=1).max())

    pyphi_sbs_raised = False
    pyphi_sbs_err_type = ""
    old_val = pyphi.config.VALIDATE_CONDITIONAL_INDEPENDENCE
    try:
        pyphi.config.VALIDATE_CONDITIONAL_INDEPENDENCE = True
        _ = pyphi.Network(pk)
    except exceptions.ConditionallyDependentError:
        pyphi_sbs_raised = True
        pyphi_sbs_err_type = "ConditionallyDependentError"
    except Exception as exc:
        pyphi_sbs_raised = True
        pyphi_sbs_err_type = type(exc).__name__
    finally:
        pyphi.config.VALIDATE_CONDITIONAL_INDEPENDENCE = old_val

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        _ = pyphi.Network(tk_proj_md)
    sbn_warning_count = len(caught)

    with warnings.catch_warnings(record=True) as caught_off:
        warnings.simplefilter("always")
        pyphi.config.VALIDATE_CONDITIONAL_INDEPENDENCE = False
        try:
            _ = pyphi.Network(pk)
        finally:
            pyphi.config.VALIDATE_CONDITIONAL_INDEPENDENCE = old_val
    sbs_valoff_warning_count = len(caught_off)

    cm_tol, max_diff_cm = _infer_cm_with_tol(tk_proj_md, tol=CM_TOL)
    cm_pyphi = ExplicitTPM(tk_proj_md).infer_cm()
    spurious_mask = (cm_pyphi == 1) & (cm_tol == 0)
    spurious_edges = int(spurious_mask.sum())
    spurious_max_diff = float(max_diff_cm[spurious_mask].max()) if spurious_edges > 0 else 0.0

    return {
        "pk": pk,
        "tk_proj_md": tk_proj_md,
        "ci_linf": ci_linf,
        "ci_tv_max": ci_tv_max,
        "pyphi_sbs_raised": pyphi_sbs_raised,
        "pyphi_sbs_err_type": pyphi_sbs_err_type,
        "sbn_warning_count": sbn_warning_count,
        "sbs_valoff_warning_count": sbs_valoff_warning_count,
        "cm_tol": cm_tol,
        "spurious_edges": spurious_edges,
        "spurious_max_diff": spurious_max_diff,
        "exact_cm_edges": int(cm_tol.sum()),
        "is_sc": _is_strongly_connected(cm_tol),
    }


def _evaluate_form_task(args: Tuple[FormSpec, float, List[int], bool]) -> List[Dict]:
    """Worker: evaluate one form across k_list for a given eps."""
    form, eps, k_list, compute_phi = args
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = False

    tpm_1 = _apply_noise(form.tpm_det, eps)
    n = form.n
    all_nodes = tuple(range(n))
    states = _le_states(n)
    rows: List[Dict] = []

    for k in k_list:
        t0 = time.perf_counter()
        info = _compute_pk_and_ci(tpm_1, k)
        row = {
            "form_id": form.form_id,
            "n": n,
            "family": form.family,
            "eps": eps,
            "k": k,
            "ci_linf": info["ci_linf"],
            "ci_tv_max": info["ci_tv_max"],
            "pyphi_sbs_raised_ci_err": int(info["pyphi_sbs_raised"]),
            "pyphi_sbs_err_type": info["pyphi_sbs_err_type"],
            "sbn_warning_count": info["sbn_warning_count"],
            "sbs_valoff_warning_count": info["sbs_valoff_warning_count"],
            "infer_cm_spurious_edges": info["spurious_edges"],
            "infer_cm_spurious_max_diff": info["spurious_max_diff"],
            "exact_cm_edges": info["exact_cm_edges"],
            "is_strongly_connected": int(info["is_sc"]),
        }

        if not compute_phi:
            row.update({
                "phi_computed": 0,
                "max_whole_phi": "",
                "mean_whole_phi": "",
                "min_whole_phi": "",
                "n_pos_states": "",
                "is_triadic": "",
                "full_core_any_state": "",
                "full_core_strict_any_state": "",
                "modal_mc_subset": "",
                "mc_tie_states": "",
                "elapsed_s": round(time.perf_counter() - t0, 4),
            })
            rows.append(row)
            continue

        net = pyphi.Network(info["tk_proj_md"], cm=info["cm_tol"], node_labels=form.labels)
        whole_phis: List[float] = []
        full_core_any = False
        full_core_strict_any = False
        mc_tie_states = 0
        mc_subset_counter: Counter = Counter()

        for st in states:
            w_phi = _safe_whole_phi(net, st, all_nodes)
            whole_phis.append(w_phi)

            ics = _safe_irreducible_complexes(net, st)
            pos_ics = [(tuple(c.node_indices), float(c.phi)) for c in ics if float(c.phi) > PHI_POS_TOL]
            if pos_ics:
                max_ic_phi = max(p for _, p in pos_ics)
                tied_top = sorted(
                    [nodes for nodes, p in pos_ics if abs(p - max_ic_phi) <= TIE_TOL],
                    key=lambda x: (len(x), x),
                )
                if len(tied_top) > 1:
                    mc_tie_states += 1
                if all_nodes in tied_top:
                    full_core_any = True
                    if len(tied_top) == 1:
                        full_core_strict_any = True
                if len(tied_top) == 1:
                    lbl = "+".join(form.labels[i] for i in tied_top[0])
                else:
                    lbl = "TIE(" + "|".join("+".join(form.labels[i] for i in nds) for nds in tied_top) + ")"
                mc_subset_counter[lbl] += 1

        max_w = float(max(whole_phis))
        mean_w = float(np.mean(whole_phis))
        min_w = float(min(whole_phis))
        n_pos = int(sum(1 for p in whole_phis if p > PHI_POS_TOL))
        modal_mc = mc_subset_counter.most_common(1)[0][0] if mc_subset_counter else "NONE"

        row.update({
            "phi_computed": 1,
            "max_whole_phi": round(max_w, 8),
            "mean_whole_phi": round(mean_w, 8),
            "min_whole_phi": round(min_w, 8),
            "n_pos_states": n_pos,
            "is_triadic": int(max_w > PHI_POS_TOL),
            "full_core_any_state": int(full_core_any),
            "full_core_strict_any_state": int(full_core_strict_any),
            "modal_mc_subset": modal_mc,
            "mc_tie_states": mc_tie_states,
            "elapsed_s": round(time.perf_counter() - t0, 4),
        })
        rows.append(row)

    return rows


# ---------------------------------------------------------------------------
# Explicit controls C1, C2 and PyPhi upstream audit
# ---------------------------------------------------------------------------

def run_controls(panel_n3: List[FormSpec], panel_n4: List[FormSpec]) -> Dict:
    n3_map = {f.form_id: f for f in panel_n3}
    n4_map = {f.form_id: f for f in panel_n4}

    f_c3 = n3_map["n3_cyc_pure_fwd"]
    f_c4 = n4_map["n4_cyc_pure_4cyc"]

    p1_c3 = convert.state_by_node2state_by_state(f_c3.tpm_det)
    p3_c3 = np.linalg.matrix_power(p1_c3, 3)
    p4_c3 = np.linalg.matrix_power(p1_c3, 4)
    c3_p3_is_id = bool(np.allclose(p3_c3, np.eye(8)))
    c3_p4_is_p1 = bool(np.allclose(p4_c3, p1_c3))

    net_c3_k1 = pyphi.Network(f_c3.tpm_det, node_labels=f_c3.labels)
    net_c3_k1_sbs = pyphi.Network(p1_c3, node_labels=f_c3.labels)
    net_c3_k3 = pyphi.Network(convert.state_by_state2state_by_node(p3_c3), node_labels=f_c3.labels)
    net_c3_k4 = pyphi.Network(convert.state_by_state2state_by_node(p4_c3), node_labels=f_c3.labels)

    phis_k1 = [float(new_big_phi.sia(pyphi.Subsystem(net_c3_k1, s, (0, 1, 2))).phi) for s in _le_states(3)]
    phis_k1_sbs = [float(new_big_phi.sia(pyphi.Subsystem(net_c3_k1_sbs, s, (0, 1, 2))).phi) for s in _le_states(3)]
    phis_k3 = [float(new_big_phi.sia(pyphi.Subsystem(net_c3_k3, s, (0, 1, 2))).phi) for s in _le_states(3)]
    phis_k4 = [float(new_big_phi.sia(pyphi.Subsystem(net_c3_k4, s, (0, 1, 2))).phi) for s in _le_states(3)]

    c3_k1_vs_k4_err = max(abs(a - b) for a, b in zip(phis_k1, phis_k4))
    c3_sbn_vs_sbs_err = max(abs(a - b) for a, b in zip(phis_k1, phis_k1_sbs))

    t1_noisy = _apply_noise(f_c3.tpm_det, 0.05)
    p1_noisy = convert.state_by_node2state_by_state(t1_noisy)
    ci_k1_noisy = float(np.abs(p1_noisy - convert.state_by_node2state_by_state(convert.state_by_state2state_by_node(p1_noisy))).max())
    net_n_sbn = pyphi.Network(t1_noisy, node_labels=f_c3.labels)
    net_n_sbs = pyphi.Network(p1_noisy, node_labels=f_c3.labels)
    noisy_sbn_vs_sbs_err = max(
        abs(
            float(new_big_phi.sia(pyphi.Subsystem(net_n_sbn, s, (0, 1, 2))).phi)
            - float(new_big_phi.sia(pyphi.Subsystem(net_n_sbs, s, (0, 1, 2))).phi)
        )
        for s in _le_states(3)
    )

    p1_c4 = convert.state_by_node2state_by_state(f_c4.tpm_det)
    p4_c4 = np.linalg.matrix_power(p1_c4, 4)
    c4_p4_is_id = bool(np.allclose(p4_c4, np.eye(16)))
    t4_c4 = convert.state_by_state2state_by_node(p4_c4)
    cm4_c4, _ = _infer_cm_with_tol(t4_c4)
    net_c4_k4 = pyphi.Network(t4_c4, cm=cm4_c4, node_labels=f_c4.labels)
    c4_k4_max_phi = max(float(new_big_phi.sia(pyphi.Subsystem(net_c4_k4, s, (0, 1, 2, 3))).phi) for s in _le_states(4))

    c1_pass = (
        c3_p3_is_id
        and c3_p4_is_p1
        and max(phis_k3) == 0.0
        and c3_k1_vs_k4_err < 1e-12
        and c3_sbn_vs_sbs_err < 1e-12
        and ci_k1_noisy < 1e-15
        and noisy_sbn_vs_sbs_err < 1e-12
        and c4_p4_is_id
        and c4_k4_max_phi == 0.0
    )

    f_c0 = n3_map["n3_sm_CONST_0"]
    c0_max_phis = []
    p1_c0 = convert.state_by_node2state_by_state(f_c0.tpm_det)
    for k in (1, 2, 3, 4):
        tk = convert.state_by_state2state_by_node(np.linalg.matrix_power(p1_c0, k))
        cmk, _ = _infer_cm_with_tol(tk)
        netk = pyphi.Network(tk, cm=cmk, node_labels=f_c0.labels)
        c0_max_phis.append(max(_safe_whole_phi(netk, s, (0, 1, 2)) for s in _le_states(3)))

    f_and = n3_map["n3_sm_AND"]
    p2_and = np.linalg.matrix_power(convert.state_by_node2state_by_state(f_and.tpm_det), 2)
    t2_and = convert.state_by_state2state_by_node(p2_and)
    cm2_and, _ = _infer_cm_with_tol(t2_and)
    s_decoupled = bool(cm2_and[0, 1] == 0 and cm2_and[2, 1] == 0 and cm2_and[1, 0] == 0 and cm2_and[1, 2] == 0)
    net2_and = pyphi.Network(t2_and, cm=cm2_and, node_labels=f_and.labels)
    and_k2_max_phi = max(_safe_whole_phi(net2_and, s, (0, 1, 2)) for s in _le_states(3))

    c2_pass = (max(c0_max_phis) == 0.0) and s_decoupled and (and_k2_max_phi == 0.0)

    return {
        "C1": {
            "pass": c1_pass,
            "c3_p3_is_id": c3_p3_is_id,
            "c3_p4_is_p1": c3_p4_is_p1,
            "c3_k3_max_phi": max(phis_k3),
            "c3_k1_vs_k4_err": c3_k1_vs_k4_err,
            "c3_sbn_vs_sbs_err": c3_sbn_vs_sbs_err,
            "ci_k1_noisy": ci_k1_noisy,
            "noisy_sbn_vs_sbs_err": noisy_sbn_vs_sbs_err,
            "c4_p4_is_id": c4_p4_is_id,
            "c4_k4_max_phi": c4_k4_max_phi,
        },
        "C2": {
            "pass": c2_pass,
            "const0_max_phis_k1_4": c0_max_phis,
            "sm_and_k2_s_decoupled": s_decoupled,
            "sm_and_k2_cm": cm2_and.tolist(),
            "sm_and_k2_max_phi": and_k2_max_phi,
        },
    }


def run_pyphi_upstream_audit(panel_n3: List[FormSpec], panel_n4: List[FormSpec], all_rows: List[Dict]) -> Dict:
    """Empirical audit of PyPhi tpm.py / convert.py / network.py on macro-timescale TPMs."""
    n_2d_tested = 0
    n_2d_crashed = 0
    sample_2d_err = ""
    for f in panel_n3[:10] + panel_n4[:4]:
        n_2d_tested += 1
        try:
            ExplicitTPM(f.tpm_det).conditionally_independent()
        except ValueError as e:
            n_2d_crashed += 1
            if not sample_2d_err:
                sample_2d_err = str(e)

    noisy_rows = [r for r in all_rows if r["eps"] == 0.05 and r["k"] >= 2]
    spurious_rows = [r for r in noisy_rows if r["infer_cm_spurious_edges"] > 0]
    total_spurious_edges = sum(r["infer_cm_spurious_edges"] for r in spurious_rows)
    spurious_examples = [
        {
            "form_id": r["form_id"],
            "n": r["n"],
            "k": r["k"],
            "spurious_edges": r["infer_cm_spurious_edges"],
            "max_diff": r["infer_cm_spurious_max_diff"],
        }
        for r in spurious_rows[:10]
    ]

    noisy_k2 = [r for r in all_rows if r["eps"] == 0.05 and r["k"] == 2]
    ci_viol_k2 = [r for r in noisy_k2 if r["pyphi_sbs_raised_ci_err"] == 1]
    sbn_zero_warn = sum(1 for r in ci_viol_k2 if r["sbn_warning_count"] == 0)
    valoff_zero_warn = sum(1 for r in ci_viol_k2 if r["sbs_valoff_warning_count"] == 0)
    median_tv_k2 = float(np.median([r["ci_tv_max"] for r in ci_viol_k2])) if ci_viol_k2 else 0.0
    max_tv_k2 = float(max([r["ci_tv_max"] for r in ci_viol_k2])) if ci_viol_k2 else 0.0

    t_test = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0], [1.0, 1.0]], dtype=float)
    sbs_test = convert.state_by_node2state_by_state(t_test)
    col_for_state_10 = int(np.argmax(sbs_test[1]))
    docstring_endian_mismatch = (col_for_state_10 == 1)

    non_pow2_accepted_shape = False
    try:
        bad_3x3 = np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])
        et = ExplicitTPM(bad_3x3, validate=False)
        et._validate_shape(check_independence=False)
        non_pow2_accepted_shape = True
    except Exception:
        non_pow2_accepted_shape = False

    rtol_leak_accepted = False
    try:
        bad_sum = np.array([[0.500004, 0.500004], [0.5, 0.5]])
        et2 = ExplicitTPM(bad_sum, validate=False)
        et2._validate_probabilities()
        rtol_leak_accepted = True
    except ValueError:
        rtol_leak_accepted = False

    # Issue 7: VALIDATE_SUBSYSTEM_STATES=False still raises StateUnreachableError in backward_tpm (tpm.py:699)
    val_sub_bypass_failed = False
    old_vss = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        net_c0 = pyphi.Network(panel_n3[0].tpm_det, node_labels=panel_n3[0].labels)
        _ = pyphi.Subsystem(net_c0, (1, 0, 0), (0, 1, 2))
    except exceptions.StateUnreachableError:
        val_sub_bypass_failed = True
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = old_vss

    return {
        "pyphi_commit": "b78d0e342",
        "python_env": "/workspace/obgs-venv/bin/python",
        "graphillion_stub_disclosed": True,
        "issues": [
            {
                "id": "PYPHI-MACRO-01",
                "severity": "High",
                "location": "pyphi/tpm.py:329-341",
                "title": "ExplicitTPM.conditionally_independent() crashes with ValueError on 2D state-by-node TPMs",
                "tested": n_2d_tested,
                "triggered": n_2d_crashed,
                "sample_error": sample_2d_err,
                "reproducer": "ExplicitTPM(np.zeros((8, 3))).conditionally_independent()",
                "fix": "Convert tpm to multidimensional via convert.to_multidimensional(tpm) before subtracting there_and_back_again (or return True directly for state-by-node TPMs, which are conditionally independent by definition).",
            },
            {
                "id": "PYPHI-MACRO-02",
                "severity": "High",
                "location": "pyphi/tpm.py:470-476",
                "title": "ExplicitTPM.infer_edge() / infer_cm() uses exact float inequality (!=), inventing spurious edges on matrix-powered TPMs P^k",
                "noisy_k2_4_tested": len(noisy_rows),
                "rows_with_spurious_edges": len(spurious_rows),
                "total_spurious_edges": total_spurious_edges,
                "examples": spurious_examples,
                "fix": "Replace tpm[a_off][b] != tpm[a_on][b] with not np.isclose(tpm[a_off][b], tpm[a_on][b], rtol=0.0, atol=1e-12).",
            },
            {
                "id": "PYPHI-MACRO-03",
                "severity": "Medium",
                "location": "pyphi/tpm.py:329-347 & pyphi/convert.py:218-275",
                "title": "ConditionallyDependentError gives zero diagnostic (no residual/state), while sbs2sbn() and VALIDATE_CONDITIONAL_INDEPENDENCE=False silently drop cross-node correlations with 0 warnings",
                "noisy_k2_total": len(noisy_k2),
                "noisy_k2_ci_violating": len(ci_viol_k2),
                "sbn_silent_zero_warnings": sbn_zero_warn,
                "valoff_silent_zero_warnings": valoff_zero_warn,
                "median_tv_loss_k2": round(median_tv_k2, 6),
                "max_tv_loss_k2": round(max_tv_k2, 6),
                "fix": "Include max |P - P_proj|, max-row TV distance, and worst row index in ConditionallyDependentError; emit a RuntimeWarning when VALIDATE_CONDITIONAL_INDEPENDENCE=False drops non-trivial dependence.",
            },
            {
                "id": "PYPHI-MACRO-04",
                "severity": "Medium",
                "location": "pyphi/convert.py:288-293 vs 374, 388",
                "title": "state_by_node2state_by_state() docstring claims big-endian output while code outputs little-endian",
                "verified_little_endian_col_for_state_10": col_for_state_10,
                "docstring_contradiction_confirmed": docstring_endian_mismatch,
                "reproducer": "convert.state_by_node2state_by_state(np.array([[0,0],[1,0],[0,1],[1,1]], float))[1]  # peaks at col 1 (LE), not col 2 (BE)",
            },
            {
                "id": "PYPHI-MACRO-05",
                "severity": "Low",
                "location": "pyphi/tpm.py:279",
                "title": "ExplicitTPM._validate_shape() accepts non-power-of-2 square matrices (e.g., 3x3) as valid state-by-state TPMs",
                "accepted_3x3_shape": non_pow2_accepted_shape,
                "fix": "Check (tpm.shape[0] & (tpm.shape[0] - 1)) == 0 and tpm.shape[0] >= 2 for state-by-state TPMs.",
            },
            {
                "id": "PYPHI-MACRO-06",
                "severity": "Low",
                "location": "pyphi/tpm.py:254-256",
                "title": "_validate_probabilities() sets atol=1e-15 but leaves default rtol=1e-5, silently accepting rows summing to 1.000008",
                "accepted_row_sum_1_000008": rtol_leak_accepted,
                "fix": "Pass rtol=0.0, atol=1e-12 to np.isclose.",
            },
            {
                "id": "PYPHI-MACRO-07",
                "severity": "Medium",
                "location": "pyphi/tpm.py:699 & pyphi/subsystem.py:113",
                "title": "VALIDATE_SUBSYSTEM_STATES=False does not prevent StateUnreachableError inside backward_tpm()",
                "reproduced_on_const0_state_100": val_sub_bypass_failed,
                "reproducer": "pyphi.config.VALIDATE_SUBSYSTEM_STATES = False; pyphi.Subsystem(Network(np.zeros((8,3))), (1,0,0), (0,1,2))",
                "fix": "Either document that IIT-4.0 backward_tpm unconditionally requires reachable states regardless of VALIDATE_SUBSYSTEM_STATES, or handle unreachable cause_tpm gracefully when VALIDATE_SUBSYSTEM_STATES is False.",
            },
        ],
    }


# ---------------------------------------------------------------------------
# Hypothesis scoring
# ---------------------------------------------------------------------------

def score_hypotheses(all_rows: List[Dict], controls: Dict, audit: Dict) -> Dict:
    by_key = {(r["form_id"], r["eps"], r["k"]): r for r in all_rows}
    det_forms = sorted({r["form_id"] for r in all_rows if r["eps"] == 0.0 and r["phi_computed"] == 1})
    noisy_phi_forms = sorted({r["form_id"] for r in all_rows if r["eps"] == 0.05 and r["phi_computed"] == 1})
    n3_noisy_forms = sorted({r["form_id"] for r in all_rows if r["eps"] == 0.05 and r["n"] == 3 and r["phi_computed"] == 1})

    det_k1_tri = [f for f in det_forms if by_key[(f, 0.0, 1)]["is_triadic"] == 1]
    det_k2_collapse = [f for f in det_k1_tri if by_key[(f, 0.0, 2)]["is_triadic"] == 0]
    det_any_collapse = [
        f for f in det_k1_tri
        if any(by_key[(f, 0.0, k)]["is_triadic"] == 0 for k in (2, 3, 4))
    ]
    h1_k2_rate = len(det_k2_collapse) / len(det_k1_tri) if det_k1_tri else 0.0
    h1_any_rate = len(det_any_collapse) / len(det_k1_tri) if det_k1_tri else 0.0
    h1_supported = (h1_k2_rate >= 0.35) and (h1_any_rate >= 0.50)

    hub_tri_k1 = [
        f for f in det_k1_tri
        if by_key[(f, 0.0, 1)]["family"] in ("strict_mediation", "star_hubs_n4")
    ]
    hub_collapse_k2 = [f for f in hub_tri_k1 if by_key[(f, 0.0, 2)]["max_whole_phi"] == 0.0]
    h2a = (len(hub_tri_k1) > 0) and (len(hub_collapse_k2) == len(hub_tri_k1))

    pure_c3_ok = all(
        (by_key[("n3_cyc_pure_fwd", 0.0, k)]["is_triadic"] == (0 if k % 3 == 0 else 1))
        for k in (1, 2, 3, 4)
    ) if ("n3_cyc_pure_fwd", 0.0, 1) in by_key else False
    pure_c4_ok = all(
        (by_key[("n4_cyc_pure_4cyc", 0.0, k)]["is_triadic"] == (0 if k % 4 == 0 else 1))
        for k in (1, 2, 3, 4)
    ) if ("n4_cyc_pure_4cyc", 0.0, 1) in by_key else False
    h2b = pure_c3_ok and pure_c4_ok
    h2_supported = h2a and h2b

    det_k1_dyad = [f for f in det_forms if by_key[(f, 0.0, 1)]["is_triadic"] == 0]
    det_emergent = []
    for f in det_k1_dyad:
        ek = [k for k in (2, 3, 4) if by_key[(f, 0.0, k)]["is_triadic"] == 1]
        if ek:
            det_emergent.append({
                "form_id": f,
                "n": by_key[(f, 0.0, 1)]["n"],
                "family": by_key[(f, 0.0, 1)]["family"],
                "emergent_ks": ek,
                "phis_k1_4": [by_key[(f, 0.0, k)]["max_whole_phi"] for k in (1, 2, 3, 4)],
            })
    h3_supported = (len(det_emergent) == 0)

    noisy_k1_dyad = [f for f in noisy_phi_forms if by_key[(f, 0.05, 1)]["is_triadic"] == 0]
    noisy_emergent = []
    for f in noisy_k1_dyad:
        ek = [k for k in (2, 3, 4) if by_key[(f, 0.05, k)]["is_triadic"] == 1]
        if ek:
            noisy_emergent.append({
                "form_id": f,
                "n": by_key[(f, 0.05, 1)]["n"],
                "family": by_key[(f, 0.05, 1)]["family"],
                "emergent_ks": ek,
                "phis_k1_4": [by_key[(f, 0.05, k)]["max_whole_phi"] for k in (1, 2, 3, 4)],
            })

    noisy_k1_tri = [f for f in noisy_phi_forms if by_key[(f, 0.05, 1)]["is_triadic"] == 1]
    noisy_k2_collapse = [f for f in noisy_k1_tri if by_key[(f, 0.05, 2)]["is_triadic"] == 0]
    noisy_k2_rate = len(noisy_k2_collapse) / len(noisy_k1_tri) if noisy_k1_tri else 0.0
    matched_det_tri = [f for f in noisy_phi_forms if by_key[(f, 0.0, 1)]["is_triadic"] == 1]
    matched_det_k2_rate = (
        sum(1 for f in matched_det_tri if by_key[(f, 0.0, 2)]["is_triadic"] == 0) / len(matched_det_tri)
        if matched_det_tri else 0.0
    )
    h4a = (h1_k2_rate - noisy_k2_rate) >= 0.15

    n3_medians = [
        float(np.median([by_key[(f, 0.05, k)]["max_whole_phi"] for f in n3_noisy_forms]))
        for k in (1, 2, 3, 4)
    ] if n3_noisy_forms else [0.0, 0.0, 0.0, 0.0]
    h4b = n3_medians[0] > n3_medians[1] > n3_medians[2] > n3_medians[3]
    h4_supported = h4a and h4b

    det_k1_full = [f for f in det_forms if by_key[(f, 0.0, 1)]["full_core_any_state"] == 1]
    det_k2_lost_full = [f for f in det_k1_full if by_key[(f, 0.0, 2)]["full_core_any_state"] == 0]
    h5a_rate = len(det_k2_lost_full) / len(det_k1_full) if det_k1_full else 0.0

    det_surv_k2 = [f for f in det_k1_tri if by_key[(f, 0.0, 2)]["is_triadic"] == 1]
    det_mc_drift = [
        f for f in det_surv_k2
        if by_key[(f, 0.0, 1)]["modal_mc_subset"] != by_key[(f, 0.0, 2)]["modal_mc_subset"]
    ]
    h5b_rate = len(det_mc_drift) / len(det_surv_k2) if det_surv_k2 else 0.0
    h5_supported = (h5a_rate >= 0.40) and (h5b_rate >= 0.20)

    issue3 = audit["issues"][2]
    ci_viol_rate = issue3["noisy_k2_ci_violating"] / issue3["noisy_k2_total"] if issue3["noisy_k2_total"] else 0.0
    h6a = ci_viol_rate >= 0.70
    h6b = (
        issue3["noisy_k2_ci_violating"] > 0
        and issue3["sbn_silent_zero_warnings"] == issue3["noisy_k2_ci_violating"]
        and issue3["valoff_silent_zero_warnings"] == issue3["noisy_k2_ci_violating"]
        and issue3["median_tv_loss_k2"] >= 0.01
    )
    h6_supported = h6a and h6b

    issue1 = audit["issues"][0]
    issue2 = audit["issues"][1]
    h7a = (issue1["tested"] > 0) and (issue1["triggered"] == issue1["tested"])
    h7b = issue2["total_spurious_edges"] >= 1
    h7_supported = h7a and h7b

    verdicts = {
        "H1": {
            "supported": h1_supported,
            "det_k1_tri": len(det_k1_tri),
            "det_k2_collapse": len(det_k2_collapse),
            "det_k2_collapse_rate": round(h1_k2_rate, 4),
            "det_any_k2_4_collapse": len(det_any_collapse),
            "det_any_k2_4_collapse_rate": round(h1_any_rate, 4),
        },
        "H2": {
            "supported": h2_supported,
            "h2a_hub_tri_k1": len(hub_tri_k1),
            "h2a_hub_collapse_k2": len(hub_collapse_k2),
            "h2a_pass": h2a,
            "h2b_pure_c3_ok": pure_c3_ok,
            "h2b_pure_c4_ok": pure_c4_ok,
        },
        "H3": {
            "supported": h3_supported,
            "det_k1_dyad": len(det_k1_dyad),
            "det_emergent_count": len(det_emergent),
            "det_emergent_forms": det_emergent,
            "noisy_k1_dyad": len(noisy_k1_dyad),
            "noisy_emergent_count": len(noisy_emergent),
            "noisy_emergent_forms": noisy_emergent,
        },
        "H4": {
            "supported": h4_supported,
            "h4a_det_k2_rate": round(h1_k2_rate, 4),
            "h4a_matched_det_k2_rate": round(matched_det_k2_rate, 4),
            "h4a_noisy_k2_rate": round(noisy_k2_rate, 4),
            "h4a_diff_pp": round((h1_k2_rate - noisy_k2_rate) * 100.0, 2),
            "h4a_pass": h4a,
            "h4b_n3_noisy_medians_k1_4": [round(x, 6) for x in n3_medians],
            "h4b_pass": h4b,
        },
        "H5": {
            "supported": h5_supported,
            "det_k1_full_core": len(det_k1_full),
            "det_k2_lost_full_core": len(det_k2_lost_full),
            "h5a_lost_full_rate": round(h5a_rate, 4),
            "det_surviving_triads_k2": len(det_surv_k2),
            "det_mc_drift_k2": len(det_mc_drift),
            "h5b_drift_rate": round(h5b_rate, 4),
        },
        "H6": {
            "supported": h6_supported,
            "noisy_k2_total": issue3["noisy_k2_total"],
            "noisy_k2_ci_violating": issue3["noisy_k2_ci_violating"],
            "ci_viol_rate": round(ci_viol_rate, 4),
            "sbn_silent_zero_warnings": issue3["sbn_silent_zero_warnings"],
            "valoff_silent_zero_warnings": issue3["valoff_silent_zero_warnings"],
            "median_tv_loss_k2": issue3["median_tv_loss_k2"],
            "max_tv_loss_k2": issue3["max_tv_loss_k2"],
        },
        "H7": {
            "supported": h7_supported,
            "h7a_2d_ci_tested": issue1["tested"],
            "h7a_2d_ci_crashed": issue1["triggered"],
            "h7b_spurious_rows": issue2["rows_with_spurious_edges"],
            "h7b_total_spurious_edges": issue2["total_spurious_edges"],
        },
    }
    return verdicts


def main() -> None:
    parser = argparse.ArgumentParser(description="Macro-timescale Phi stability study")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    parser.add_argument("--quick", "--ci", dest="quick", action="store_true", help="Fast CI verification subset")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))

    t_start = time.perf_counter()
    panel_n3 = build_panel_n3()
    panel_n4 = build_panel_n4()

    if args.quick:
        quick_n3_ids = [
            "n3_sm_CONST_0", "n3_sm_AND", "n3_sm_XOR", "n3_sm_OR",
            "n3_cyc_pure_fwd", "n3_cyc_cyc_S_and", "n3_cyc_cyc_all_xor",
            "n3_dir1_C_S_AND", "n3_dir1_C_xor_S_S_XOR",
            "n3_peer_peer_and_or_xor", "n3_peer_peer_maj3_all",
            "n3_sc_can_01", "n3_sc_can_05", "n3_sc_can_15",
            "n3_rand_00", "n3_rand_01",
        ]
        quick_n4_ids = [
            "n4_cyc_pure_4cyc", "n4_star_AND3",
        ]
        sub_n3 = [f for f in panel_n3 if f.form_id in set(quick_n3_ids)]
        sub_n4 = [f for f in panel_n4 if f.form_id in set(quick_n4_ids)]
        det_forms = sub_n3 + sub_n4
        noisy_phi_forms = sub_n3 + sub_n4
        noisy_ci_only_forms: List[FormSpec] = []
    else:
        det_forms = panel_n3 + panel_n4
        noisy_n4_phi: List[FormSpec] = []
        noisy_n4_ci_only: List[FormSpec] = []
        fam_counts: Counter = Counter()
        for f in panel_n4:
            if fam_counts[f.family] < 4:
                noisy_n4_phi.append(f)
                fam_counts[f.family] += 1
            else:
                noisy_n4_ci_only.append(f)
        noisy_phi_forms = panel_n3 + noisy_n4_phi
        noisy_ci_only_forms = noisy_n4_ci_only

    k_list = [1, 2, 3, 4]
    controls = run_controls(panel_n3, panel_n4)

    tasks: List[Tuple[FormSpec, float, List[int], bool]] = []
    for f in det_forms:
        tasks.append((f, 0.0, k_list, True))
    for f in noisy_phi_forms:
        tasks.append((f, 0.05, k_list, True))
    for f in noisy_ci_only_forms:
        tasks.append((f, 0.05, k_list, False))

    all_rows: List[Dict] = []
    if jobs == 1:
        for t in tasks:
            all_rows.extend(_evaluate_form_task(t))
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            for chunk in ex.map(_evaluate_form_task, tasks):
                all_rows.extend(chunk)

    audit = run_pyphi_upstream_audit(panel_n3, panel_n4, all_rows)
    verdicts = score_hypotheses(all_rows, controls, audit)
    total_s = round(time.perf_counter() - t_start, 2)

    tally = ", ".join(f"{h} {'S' if verdicts[h]['supported'] else 'R'}" for h in ["H1", "H2", "H3", "H4", "H5", "H6", "H7"])

    print(f"MODE: {'QUICK' if args.quick else 'FULL'} (jobs={jobs}, elapsed={total_s}s)")
    print(f"C1 algebraic & period-invariance + k=1 sbs==sbn: {'PASS' if controls['C1']['pass'] else 'FAIL'}")
    print(f"C2 CONST_0 null & strict_mediation:AND k=2 decoupling: {'PASS' if controls['C2']['pass'] else 'FAIL'}")
    print(
        f"H1 det collapse: k=2 {verdicts['H1']['det_k2_collapse']}/{verdicts['H1']['det_k1_tri']} "
        f"({verdicts['H1']['det_k2_collapse_rate']:.4f}), any k>1 {verdicts['H1']['det_any_k2_4_collapse']}/{verdicts['H1']['det_k1_tri']} "
        f"({verdicts['H1']['det_any_k2_4_collapse_rate']:.4f}) -> {'SUPPORTED' if verdicts['H1']['supported'] else 'REFUTED'}"
    )
    print(
        f"H2 hubs & cycles: hubs k=2 collapse {verdicts['H2']['h2a_hub_collapse_k2']}/{verdicts['H2']['h2a_hub_tri_k1']}, "
        f"pure_c3={verdicts['H2']['h2b_pure_c3_ok']}, pure_c4={verdicts['H2']['h2b_pure_c4_ok']} -> "
        f"{'SUPPORTED' if verdicts['H2']['supported'] else 'REFUTED'}"
    )
    print(
        f"H3 det macro-emergence: {verdicts['H3']['det_emergent_count']}/{verdicts['H3']['det_k1_dyad']} dyads emerged "
        f"(noisy: {verdicts['H3']['noisy_emergent_count']}/{verdicts['H3']['noisy_k1_dyad']}) -> "
        f"{'SUPPORTED' if verdicts['H3']['supported'] else 'REFUTED'}"
    )
    print(
        f"H4 noise dampening & decay: det k=2 {verdicts['H4']['h4a_det_k2_rate']:.4f} vs noisy {verdicts['H4']['h4a_noisy_k2_rate']:.4f} "
        f"(diff {verdicts['H4']['h4a_diff_pp']:+.2f} pp), n=3 medians {verdicts['H4']['h4b_n3_noisy_medians_k1_4']} -> "
        f"{'SUPPORTED' if verdicts['H4']['supported'] else 'REFUTED'}"
    )
    print(
        f"H5 MC shrinkage & drift: lost full_core {verdicts['H5']['det_k2_lost_full_core']}/{verdicts['H5']['det_k1_full_core']} "
        f"({verdicts['H5']['h5a_lost_full_rate']:.4f}), drift {verdicts['H5']['det_mc_drift_k2']}/{verdicts['H5']['det_surviving_triads_k2']} "
        f"({verdicts['H5']['h5b_drift_rate']:.4f}) -> {'SUPPORTED' if verdicts['H5']['supported'] else 'REFUTED'}"
    )
    print(
        f"H6 CI violation (eps=0.05, k=2): {verdicts['H6']['noisy_k2_ci_violating']}/{verdicts['H6']['noisy_k2_total']} "
        f"({verdicts['H6']['ci_viol_rate']:.4f}), silent sbn={verdicts['H6']['sbn_silent_zero_warnings']}, "
        f"median TV={verdicts['H6']['median_tv_loss_k2']:.6f} -> {'SUPPORTED' if verdicts['H6']['supported'] else 'REFUTED'}"
    )
    print(
        f"H7 PyPhi tpm bugs: 2D CI crash {verdicts['H7']['h7a_2d_ci_crashed']}/{verdicts['H7']['h7a_2d_ci_tested']}, "
        f"spurious infer_cm edges={verdicts['H7']['h7b_total_spurious_edges']} across {verdicts['H7']['h7b_spurious_rows']} rows -> "
        f"{'SUPPORTED' if verdicts['H7']['supported'] else 'REFUTED'}"
    )
    print(f"TALLY: {tally}")

    if not args.quick:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        csv_path = RESULTS_DIR / "macro_timescale_results.csv"
        fieldnames = list(all_rows[0].keys())
        with csv_path.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(all_rows)

        summary = {
            "seed": SEED,
            "elapsed_s": total_s,
            "counts": {
                "n3_forms": len(panel_n3),
                "n4_forms": len(panel_n4),
                "total_rows": len(all_rows),
                "det_phi_rows": sum(1 for r in all_rows if r["eps"] == 0.0 and r["phi_computed"] == 1),
                "noisy_phi_rows": sum(1 for r in all_rows if r["eps"] == 0.05 and r["phi_computed"] == 1),
                "noisy_ci_only_rows": sum(1 for r in all_rows if r["eps"] == 0.05 and r["phi_computed"] == 0),
            },
            "controls": controls,
            "verdicts": verdicts,
            "tally": tally,
        }
        (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")


if __name__ == "__main__":
    main()
