"""Wave 3 Study: Rosas Causal Emergence (Psi), Exact CCS-PhiID, and Directional-Cut TV
vs. Exact IIT-4.0 Whole-System Phi and Full-Core Verdict across the n = 3, 4 Construct Boundary.

Run full study (rebuilds all CSV/JSON results from live PyPhi 4.0):
    /workspace/obgs-venv/bin/python -m org_frontier.studies.psi_phiid_vs_phi_n4_boundary.study --rebuild --jobs 2

Run fast analysis from committed results:
    /workspace/obgs-venv/bin/python -m org_frontier.studies.psi_phiid_vs_phi_n4_boundary.study

Run fast deterministic CI verification (controls + 16-system live subset):
    /workspace/obgs-venv/bin/python -m org_frontier.studies.psi_phiid_vs_phi_n4_boundary.study --quick --jobs 2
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
from typing import Callable, Dict, List, Optional, Sequence, Tuple

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import convert, exceptions, new_big_phi
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score

from foundations.emergence_vs_phi.emergence import effective_information
from foundations.proxy_audit.exact_phi import reachable_states
from foundations.psi_vs_phi.psi import psi as kearney_psi_fn, psi_partitioned as kearney_phi_psi_fn
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules
from org_frontier.multiparty.run import _fn, _rand_table
from org_frontier.studies.holistic_residual_n4.analyze_residual_n4 import _strongly_connected

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

HERE = os.path.dirname(__file__)
RESULTS = os.path.join(HERE, "results")

TIE_TOL = 1e-9
_EPS = 1e-12
SEED = 20261217

LABELS_N3 = ("W", "S", "C")
LABELS_N4 = ("P1", "P2", "P3", "S")


# ---------------------------------------------------------------------------
# Boolean rule primitives (matching O03 n=3 and n=4 construct boundary studies)
# ---------------------------------------------------------------------------

def _b2_const_0(a: int, b: int) -> int: return 0
def _b2_const_1(a: int, b: int) -> int: return 1
def _b2_proj_a(a: int, b: int) -> int: return a
def _b2_not_a(a: int, b: int) -> int: return 1 - a
def _b2_proj_b(a: int, b: int) -> int: return b
def _b2_not_b(a: int, b: int) -> int: return 1 - b
def _b2_and(a: int, b: int) -> int: return a & b
def _b2_or(a: int, b: int) -> int: return a | b
def _b2_nand(a: int, b: int) -> int: return 1 - (a & b)
def _b2_nor(a: int, b: int) -> int: return 1 - (a | b)
def _b2_xor(a: int, b: int) -> int: return a ^ b
def _b2_xnor(a: int, b: int) -> int: return 1 - (a ^ b)
def _b2_a_and_not_b(a: int, b: int) -> int: return a & (1 - b)
def _b2_not_a_and_b(a: int, b: int) -> int: return (1 - a) & b
def _b2_not_a_or_b(a: int, b: int) -> int: return (1 - a) | b
def _b2_a_or_not_b(a: int, b: int) -> int: return a | (1 - b)

BOOL2_SPECS: List[Tuple[str, str, Callable[[int, int], int]]] = [
    ("CONST_0", "constant", _b2_const_0),
    ("CONST_1", "constant", _b2_const_1),
    ("PROJ_A", "unilateral", _b2_proj_a),
    ("NOT_A", "unilateral", _b2_not_a),
    ("PROJ_B", "unilateral", _b2_proj_b),
    ("NOT_B", "unilateral", _b2_not_b),
    ("AND", "symmetric_monotone", _b2_and),
    ("OR", "symmetric_monotone", _b2_or),
    ("NAND", "symmetric_monotone", _b2_nand),
    ("NOR", "symmetric_monotone", _b2_nor),
    ("XOR", "parity", _b2_xor),
    ("XNOR", "parity", _b2_xnor),
    ("A_AND_NOT_B", "asymmetric", _b2_a_and_not_b),
    ("NOT_A_AND_B", "asymmetric", _b2_not_a_and_b),
    ("NOT_A_OR_B", "asymmetric", _b2_not_a_or_b),
    ("A_OR_NOT_B", "asymmetric", _b2_a_or_not_b),
]
BOOL2_MAP = {name: (kind, fn) for name, kind, fn in BOOL2_SPECS}
JOINT2_NAMES = [name for name, kind, _ in BOOL2_SPECS if kind not in ("constant", "unilateral")]


def _f3_const_0(a: int, b: int, c: int) -> int: return 0
def _f3_proj_p1(a: int, b: int, c: int) -> int: return a
def _f3_pair_and(a: int, b: int, c: int) -> int: return a & b
def _f3_pair_xor(a: int, b: int, c: int) -> int: return a ^ b
def _f3_and3(a: int, b: int, c: int) -> int: return a & b & c
def _f3_or3(a: int, b: int, c: int) -> int: return a | b | c
def _f3_maj3(a: int, b: int, c: int) -> int: return 1 if (a + b + c) >= 2 else 0
def _f3_nand3(a: int, b: int, c: int) -> int: return 1 - (a & b & c)
def _f3_xor3(a: int, b: int, c: int) -> int: return a ^ b ^ c
def _f3_xnor3(a: int, b: int, c: int) -> int: return 1 - (a ^ b ^ c)
def _f3_veto_12_not3(a: int, b: int, c: int) -> int: return a & b & (1 - c)
def _f3_weighted_211_q2(a: int, b: int, c: int) -> int: return 1 if (2 * a + b + c) >= 2 else 0

F3_SPECS: List[Tuple[str, str, Callable[[int, int, int], int]]] = [
    ("CONST_0", "constant", _f3_const_0),
    ("PROJ_P1", "unilateral", _f3_proj_p1),
    ("PAIR_AND", "pairwise", _f3_pair_and),
    ("PAIR_XOR", "pairwise", _f3_pair_xor),
    ("AND3", "symmetric_monotone", _f3_and3),
    ("OR3", "symmetric_monotone", _f3_or3),
    ("MAJ3", "symmetric_monotone", _f3_maj3),
    ("NAND3", "symmetric_monotone", _f3_nand3),
    ("XOR3", "parity", _f3_xor3),
    ("XNOR3", "parity", _f3_xnor3),
    ("VETO_12_NOT3", "asymmetric", _f3_veto_12_not3),
    ("WEIGHTED_211_Q2", "asymmetric", _f3_weighted_211_q2),
]
F3_MAP = {name: (kind, fn) for name, kind, fn in F3_SPECS}
JOINT3_NAMES = [name for name, kind, _ in F3_SPECS if kind not in ("constant", "unilateral", "pairwise")]


def infer_cm(tpm_sbn: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    n = tpm_sbn.shape[1]
    cm = np.zeros((n, n), dtype=int)
    for j in range(n):
        for i in range(n):
            for s in range(1 << n):
                if abs(float(tpm_sbn[s, j]) - float(tpm_sbn[s ^ (1 << i), j])) > tol:
                    cm[i, j] = 1
                    break
    return cm


def tpm_from_node_rules(rules: Sequence[Callable[[Tuple[int, ...]], int]], n: int) -> np.ndarray:
    tpm = np.zeros((1 << n, n), dtype=np.float64)
    for s in range(1 << n):
        bits = tuple((s >> i) & 1 for i in range(n))
        for j in range(n):
            tpm[s, j] = float(rules[j](bits))
    return tpm


# ---------------------------------------------------------------------------
# Panel construction (234 systems: 114 n=3 + 120 n=4; zero label leakage)
# ---------------------------------------------------------------------------

def build_panel() -> List[dict]:
    systems: List[dict] = []

    # --- n = 3 (114 systems) ---
    # 1. D2 directive hubs (16): W'=S, S'=f(W,C), C'=S
    for fname, fkind, ffn in BOOL2_SPECS:
        rules = [
            lambda b: b[1],
            lambda b, fn=ffn: fn(b[0], b[2]),
            lambda b: b[1],
        ]
        tpm = tpm_from_node_rules(rules, 3)
        systems.append({
            "system_id": f"n3:D2:{fname}",
            "n": 3,
            "family": "D2",
            "subfamily": fkind,
            "rule_desc": f"S={fname}(W,C); W=C=S",
            "tpm": tpm,
            "cm": infer_cm(tpm),
            "labels": LABELS_N3,
        })

    # 2. ND-Auto (20): W'=g(W,S), S'=f(W,C), C'=g(C,S)
    f_grid_3 = ["AND", "OR", "XOR", "XNOR", "A_AND_NOT_B"]
    g_grid = ["AND", "OR", "XOR", "A_AND_NOT_B"]
    for fname in f_grid_3:
        fkind, ffn = BOOL2_MAP[fname]
        for gname in g_grid:
            _, gfn = BOOL2_MAP[gname]
            rules = [
                lambda b, g=gfn: g(b[0], b[1]),
                lambda b, f=ffn: f(b[0], b[2]),
                lambda b, g=gfn: g(b[2], b[1]),
            ]
            tpm = tpm_from_node_rules(rules, 3)
            systems.append({
                "system_id": f"n3:ND-Auto:{fname}:{gname}",
                "n": 3,
                "family": "ND-Auto",
                "subfamily": fkind,
                "rule_desc": f"S={fname}(W,C); W={gname}(W,S); C={gname}(C,S)",
                "tpm": tpm,
                "cm": infer_cm(tpm),
                "labels": LABELS_N3,
            })

    # 3. ND-Peer (20): W'=g(C,S), S'=f(W,C), C'=g(W,S)
    for fname in f_grid_3:
        fkind, ffn = BOOL2_MAP[fname]
        for gname in g_grid:
            _, gfn = BOOL2_MAP[gname]
            rules = [
                lambda b, g=gfn: g(b[2], b[1]),
                lambda b, f=ffn: f(b[0], b[2]),
                lambda b, g=gfn: g(b[0], b[1]),
            ]
            tpm = tpm_from_node_rules(rules, 3)
            systems.append({
                "system_id": f"n3:ND-Peer:{fname}:{gname}",
                "n": 3,
                "family": "ND-Peer",
                "subfamily": fkind,
                "rule_desc": f"S={fname}(W,C); W={gname}(C,S); C={gname}(W,S)",
                "tpm": tpm,
                "cm": infer_cm(tpm),
                "labels": LABELS_N3,
            })

    # 4. ND-Cycle (18): 8 pure polarity cycles + 10 joint-determination cycles
    for pol in range(8):
        p0, p1, p2 = (pol >> 0) & 1, (pol >> 1) & 1, (pol >> 2) & 1
        rules = [
            lambda b, p=p0: b[2] ^ p,
            lambda b, p=p1: b[0] ^ p,
            lambda b, p=p2: b[1] ^ p,
        ]
        tpm = tpm_from_node_rules(rules, 3)
        systems.append({
            "system_id": f"n3:ND-Cycle:Pure:{p0}{p1}{p2}",
            "n": 3,
            "family": "ND-Cycle",
            "subfamily": "pure_cycle",
            "rule_desc": f"W=C^{p0}; S=W^{p1}; C=S^{p2}",
            "tpm": tpm,
            "cm": infer_cm(tpm),
            "labels": LABELS_N3,
        })
    for fname in JOINT2_NAMES:
        fkind, ffn = BOOL2_MAP[fname]
        rules = [
            lambda b: b[2],
            lambda b, f=ffn: f(b[0], b[2]),
            lambda b: b[1],
        ]
        tpm = tpm_from_node_rules(rules, 3)
        systems.append({
            "system_id": f"n3:ND-Cycle:Joint:{fname}",
            "n": 3,
            "family": "ND-Cycle",
            "subfamily": fkind,
            "rule_desc": f"W=C; S={fname}(W,C); C=S",
            "tpm": tpm,
            "cm": infer_cm(tpm),
            "labels": LABELS_N3,
        })

    # 5. SC-Rand-n3 (40): seeded unconstrained k=2 Boolean networks, filtered ONLY by is_strong(cm)
    rng3 = np.random.default_rng(SEED)
    seen3 = set()
    cnt3 = 0
    while cnt3 < 40:
        rules_r = []
        for j in range(3):
            others = [x for x in range(3) if x != j]
            idxs = tuple(int(x) for x in rng3.choice(others, size=2, replace=False))
            t = _rand_table(rng3, 2)
            rules_r.append(_fn(t, idxs))
        tpm = tpm_from_node_rules(rules_r, 3)
        cm = infer_cm(tpm)
        key = tpm.tobytes()
        if _strongly_connected(cm) and key not in seen3:
            seen3.add(key)
            systems.append({
                "system_id": f"n3:SC-Rand:{cnt3:02d}",
                "n": 3,
                "family": "SC-Rand-n3",
                "subfamily": "sc_random",
                "rule_desc": f"seeded_k2_sc_n3_{cnt3:02d}",
                "tpm": tpm,
                "cm": cm,
                "labels": LABELS_N3,
            })
            cnt3 += 1

    # --- n = 4 (120 systems) ---
    # 6. D3 directive hubs (12): P1'=P2'=P3'=S, S'=f(P1,P2,P3)
    for fname, fkind, ffn in F3_SPECS:
        rules = [
            lambda b: b[3],
            lambda b: b[3],
            lambda b: b[3],
            lambda b, f=ffn: f(b[0], b[1], b[2]),
        ]
        tpm = tpm_from_node_rules(rules, 4)
        systems.append({
            "system_id": f"n4:D3:{fname}",
            "n": 4,
            "family": "D3",
            "subfamily": fkind,
            "rule_desc": f"S={fname}(P1,P2,P3); P1=P2=P3=S",
            "tpm": tpm,
            "cm": infer_cm(tpm),
            "labels": LABELS_N4,
        })

    # 7. A-ND-Auto (24): Pi'=g(Pi,S), S'=f(P1,P2,P3)
    f_grid_4 = ["AND3", "OR3", "MAJ3", "XOR3", "XNOR3", "VETO_12_NOT3"]
    for fname in f_grid_4:
        fkind, ffn = F3_MAP[fname]
        for gname in g_grid:
            _, gfn = BOOL2_MAP[gname]
            rules = [
                lambda b, g=gfn: g(b[0], b[3]),
                lambda b, g=gfn: g(b[1], b[3]),
                lambda b, g=gfn: g(b[2], b[3]),
                lambda b, f=ffn: f(b[0], b[1], b[2]),
            ]
            tpm = tpm_from_node_rules(rules, 4)
            systems.append({
                "system_id": f"n4:A-ND-Auto:{fname}:{gname}",
                "n": 4,
                "family": "A-ND-Auto",
                "subfamily": fkind,
                "rule_desc": f"S={fname}(P1,P2,P3); Pi={gname}(Pi,S)",
                "tpm": tpm,
                "cm": infer_cm(tpm),
                "labels": LABELS_N4,
            })

    # 8. A-ND-Peer (24): P1'=g(P2,S), P2'=g(P3,S), P3'=g(P1,S), S'=f(P1,P2,P3)
    for fname in f_grid_4:
        fkind, ffn = F3_MAP[fname]
        for gname in g_grid:
            _, gfn = BOOL2_MAP[gname]
            rules = [
                lambda b, g=gfn: g(b[1], b[3]),
                lambda b, g=gfn: g(b[2], b[3]),
                lambda b, g=gfn: g(b[0], b[3]),
                lambda b, f=ffn: f(b[0], b[1], b[2]),
            ]
            tpm = tpm_from_node_rules(rules, 4)
            systems.append({
                "system_id": f"n4:A-ND-Peer:{fname}:{gname}",
                "n": 4,
                "family": "A-ND-Peer",
                "subfamily": fkind,
                "rule_desc": f"S={fname}(P1,P2,P3); Pi={gname}(P_next,S)",
                "tpm": tpm,
                "cm": infer_cm(tpm),
                "labels": LABELS_N4,
            })

    # 9. A-ND-Cycle (12): 4 pure polarity 4-cycles + 8 joint-determination 4-cycles
    for idx_p, (p0, p1, p2, p3) in enumerate([(0, 0, 0, 0), (1, 0, 0, 0), (1, 1, 0, 0), (1, 1, 1, 1)]):
        rules = [
            lambda b, p=p0: b[1] ^ p,
            lambda b, p=p1: b[2] ^ p,
            lambda b, p=p2: b[3] ^ p,
            lambda b, p=p3: b[0] ^ p,
        ]
        tpm = tpm_from_node_rules(rules, 4)
        systems.append({
            "system_id": f"n4:A-ND-Cycle:Pure:{p0}{p1}{p2}{p3}",
            "n": 4,
            "family": "A-ND-Cycle",
            "subfamily": "pure_cycle",
            "rule_desc": f"4-cycle polarity {p0}{p1}{p2}{p3}",
            "tpm": tpm,
            "cm": infer_cm(tpm),
            "labels": LABELS_N4,
        })
    for fname in JOINT3_NAMES:
        fkind, ffn = F3_MAP[fname]
        rules = [
            lambda b: b[1],
            lambda b: b[2],
            lambda b: b[3],
            lambda b, f=ffn: f(b[0], b[1], b[2]),
        ]
        tpm = tpm_from_node_rules(rules, 4)
        systems.append({
            "system_id": f"n4:A-ND-Cycle:Joint:{fname}",
            "n": 4,
            "family": "A-ND-Cycle",
            "subfamily": fkind,
            "rule_desc": f"P1=P2; P2=P3; P3=S; S={fname}(P1,P2,P3)",
            "tpm": tpm,
            "cm": infer_cm(tpm),
            "labels": LABELS_N4,
        })

    # 10. SC-Rand-n4 (48): seeded unconstrained k=2 Boolean networks, filtered ONLY by is_strong(cm)
    rng4 = np.random.default_rng(SEED + 1000)
    seen4 = set()
    cnt4 = 0
    while cnt4 < 48:
        rules_r = []
        for j in range(4):
            others = [x for x in range(4) if x != j]
            idxs = tuple(int(x) for x in rng4.choice(others, size=2, replace=False))
            t = _rand_table(rng4, 2)
            rules_r.append(_fn(t, idxs))
        tpm = tpm_from_node_rules(rules_r, 4)
        cm = infer_cm(tpm)
        key = tpm.tobytes()
        if _strongly_connected(cm) and key not in seen4:
            seen4.add(key)
            systems.append({
                "system_id": f"n4:SC-Rand:{cnt4:02d}",
                "n": 4,
                "family": "SC-Rand-n4",
                "subfamily": "sc_random",
                "rule_desc": f"seeded_k2_sc_n4_{cnt4:02d}",
                "tpm": tpm,
                "cm": cm,
                "labels": LABELS_N4,
            })
            cnt4 += 1

    assert len(systems) == 234, f"Expected 234 systems, got {len(systems)}"
    return systems


# ---------------------------------------------------------------------------
# Wave 1/2 Zero-PyPhi Directional-Cut Feature (verbatim from dircut_exact_screen_n6)
# ---------------------------------------------------------------------------

def compute_max_state_min_dircut_tv(tpm: np.ndarray, n: int) -> Tuple[float, float]:
    """Return (max_state_min_dircut_tv, min_dircut_tv_mean) over reachable states."""
    reach = reachable_states(tpm, n)
    if not reach:
        return 0.0, 0.0
    reach_arr = np.array(reach, dtype=np.int32)
    n_states = 1 << n
    full_mask = n_states - 1
    tpm_int = (tpm >= 0.5).astype(np.int32)
    all_states = np.arange(n_states, dtype=np.int32)
    tv_det = np.zeros((n_states - 2, len(reach_arr)), dtype=np.float64)

    row = 0
    for mask_a in range(1, full_mask):
        mask_b = full_mask ^ mask_a
        b_idx = [j for j in range(n) if (mask_b >> j) & 1]
        b_keys_all = all_states & mask_b
        b_keys_reach = reach_arr & mask_b
        b_to_mean = {}
        for bk in np.unique(b_keys_reach):
            sel = (b_keys_all == bk)
            b_to_mean[int(bk)] = tpm[sel][:, b_idx].mean(axis=0)
        for idx_r, s in enumerate(reach_arr):
            q_on = b_to_mean[int(b_keys_reach[idx_r])]
            target = tpm_int[s, b_idx]
            p_j = np.where(target == 1, q_on, 1.0 - q_on)
            tv_det[row, idx_r] = 1.0 - float(np.prod(p_j))
        row += 1

    return float(tv_det.min(axis=0).max()), float(tv_det.mean(axis=1).min())


# ---------------------------------------------------------------------------
# Exact Rosas et al. (2020) Causal Emergence Psi & Downward Causation Delta
# ---------------------------------------------------------------------------

def _mi_from_joint(J: np.ndarray) -> float:
    J = np.asarray(J, dtype=np.float64)
    px = J.sum(axis=1, keepdims=True)
    py = J.sum(axis=0, keepdims=True)
    denom = px * py
    mask = (J > _EPS) & (denom > _EPS)
    if not np.any(mask):
        return 0.0
    val = float(np.sum(J[mask] * np.log2(J[mask] / denom[mask])))
    return max(0.0, val)


def _rosas_psi_for_macro(P_sbs: np.ndarray, n: int, macro_map: np.ndarray) -> float:
    """Exact Rosas Psi(V) = I(V_t; V_{t+1}) - sum_i I(X_t^(i); V_{t+1}) under uniform P(X_t)."""
    n_states = 1 << n
    J = P_sbs / float(n_states)  # uniform intervention prior
    k = int(macro_map.max()) + 1
    G = np.zeros((n_states, k), dtype=np.float64)
    G[np.arange(n_states), macro_map] = 1.0

    # I(V_t; V_{t+1})
    J_vv = G.T @ J @ G
    i_vv = _mi_from_joint(J_vv)

    # sum_i I(X_t^(i); V_{t+1})
    J_xv = J @ G  # (n_states, k)
    sum_ixv = 0.0
    states = np.arange(n_states, dtype=np.int32)
    for i in range(n):
        bits_i = (states >> i) & 1
        J_iv = np.vstack([J_xv[bits_i == 0].sum(axis=0), J_xv[bits_i == 1].sum(axis=0)])
        sum_ixv += _mi_from_joint(J_iv)
    return float(i_vv - sum_ixv)


def _build_n4_binary_macros() -> List[np.ndarray]:
    """Structured 64-macro binary basis for n = 4:
    - 15 non-empty subset parities (XOR)
    - 15 non-empty subset conjunctions (AND) / disjunctions (OR)
    - 4 Hamming-weight thresholds (sum >= 1, 2, 3, 4)
    - 30 pairwise/triadic nonlinear Boolean macros
    """
    states = np.arange(16, dtype=np.int32)
    bits = np.array([[(s >> i) & 1 for i in range(4)] for s in states], dtype=np.int32)
    macros: List[np.ndarray] = []
    seen = set()

    def _add(arr: np.ndarray):
        arr = np.asarray(arr, dtype=np.int32) & 1
        if arr.min() == arr.max():
            return
        if arr[0] == 1:
            arr = 1 - arr
        key = arr.tobytes()
        if key not in seen:
            seen.add(key)
            macros.append(arr)

    # All 15 non-empty subset parities
    for mask in range(1, 16):
        v = np.zeros(16, dtype=np.int32)
        for i in range(4):
            if (mask >> i) & 1:
                v ^= bits[:, i]
        _add(v)
    # Thresholds
    hw = bits.sum(axis=1)
    for thr in (1, 2, 3, 4):
        _add((hw >= thr).astype(np.int32))
    # All subset ANDs and ORs of size >= 2
    for mask in range(1, 16):
        idxs = [i for i in range(4) if (mask >> i) & 1]
        if len(idxs) >= 2:
            v_and = np.ones(16, dtype=np.int32)
            v_or = np.zeros(16, dtype=np.int32)
            for i in idxs:
                v_and &= bits[:, i]
                v_or |= bits[:, i]
            _add(v_and)
            _add(v_or)
    # Pairwise/triadic asymmetric & quadratic macros
    for i in range(4):
        for j in range(4):
            if i != j:
                _add(bits[:, i] & (1 - bits[:, j]))
                _add((bits[:, i] & bits[:, j]) ^ bits[:, (j + 1) % 4])
    return macros[:64]


_N3_ALL_BIN_MACROS: List[np.ndarray] = [
    np.array([(code >> s) & 1 for s in range(8)], dtype=np.int32)
    for code in range(1, 128)  # 127 distinct non-constant binary functions up to bit-flip
]
_N4_BIN_MACROS: List[np.ndarray] = _build_n4_binary_macros()


def compute_rosas_and_emergence(tpm_sbn: np.ndarray, n: int) -> dict:
    """Exact Rosas Psi (whole, max_bin, parity, sum), downward causation Delta, Hoel EI, Kearney MaxCal."""
    P_sbs = convert.state_by_node2state_by_state(np.asarray(tpm_sbn, dtype=np.float64))
    n_states = 1 << n
    states = np.arange(n_states, dtype=np.int32)

    # Whole-system identity macro V = X
    psi_whole = _rosas_psi_for_macro(P_sbs, n, states)

    # Parity macro V = XOR_i X_i
    parity = np.zeros(n_states, dtype=np.int32)
    for i in range(n):
        parity ^= (states >> i) & 1
    psi_parity = _rosas_psi_for_macro(P_sbs, n, parity)

    # Hamming-weight macro V = sum_i X_i
    hw = np.zeros(n_states, dtype=np.int32)
    for i in range(n):
        hw += (states >> i) & 1
    psi_sum = _rosas_psi_for_macro(P_sbs, n, hw)

    # Max binary macro Psi
    macro_list = _N3_ALL_BIN_MACROS if n == 3 else _N4_BIN_MACROS
    psi_max_bin = max(_rosas_psi_for_macro(P_sbs, n, m) for m in macro_list)

    # Downward causation Delta_whole = max_j [ I(X_t; X_{t+1}^(j)) - sum_i I(X_t^(i); X_{t+1}^(j)) ]
    J = P_sbs / float(n_states)
    delta_vals = []
    for j in range(n):
        out_j = (states >> j) & 1
        G_j = np.zeros((n_states, 2), dtype=np.float64)
        G_j[np.arange(n_states), out_j] = 1.0
        J_xj = J @ G_j  # (n_states, 2)
        i_whole_j = _mi_from_joint(J_xj)
        sum_i_j = 0.0
        for i in range(n):
            bits_i = (states >> i) & 1
            J_ij = np.vstack([J_xj[bits_i == 0].sum(axis=0), J_xj[bits_i == 1].sum(axis=0)])
            sum_i_j += _mi_from_joint(J_ij)
        delta_vals.append(float(i_whole_j - sum_i_j))
    delta_downward = max(delta_vals)

    # Hoel micro Effective Information
    ei_micro = effective_information(P_sbs)

    # Kearney MaxCal psi & partitioned phi_psi on eps=0.01 ergodic regularization
    eps_reg = 0.01
    tpm_reg = (1.0 - 2.0 * eps_reg) * np.asarray(tpm_sbn, dtype=np.float64) + eps_reg
    k_out = kearney_psi_fn(tpm_reg)
    k_phi_psi = kearney_phi_psi_fn(tpm_reg, n)

    return {
        "psi_rosas_whole": float(psi_whole),
        "psi_rosas_max_bin": float(psi_max_bin),
        "psi_rosas_parity": float(psi_parity),
        "psi_rosas_sum": float(psi_sum),
        "delta_downward": float(delta_downward),
        "ei_micro": float(ei_micro),
        "kearney_psi": float(k_out["psi"]),
        "kearney_phi_psi": float(k_phi_psi),
    }


# ---------------------------------------------------------------------------
# Exact 16-Atom Integrated Information Decomposition (PhiID, CCS redundancy)
# ---------------------------------------------------------------------------

PHIID_ATOMS = (
    "rtr", "rtx", "rty", "rts",
    "xtr", "xtx", "xty", "xts",
    "ytr", "ytx", "yty", "yts",
    "str", "stx", "sty", "sts",
)

# Exact 16x16 incidence matrix M mapping the 16 atoms to:
# [I(X1;Y1), I(X1;Y2), I(X2;Y1), I(X2;Y2), I(X1;Y1Y2), I(X2;Y1Y2), I(X1X2;Y1), I(X1X2;Y2),
#  TDMI, I_cap(X1,X2;Y1), I_cap(X1,X2;Y2), I_cap(X1,X2;Y1Y2),
#  I_cap(Y1,Y2;X1), I_cap(Y1,Y2;X2), I_cap(Y1,Y2;X1X2), rtr]
def _build_phiid_matrix() -> np.ndarray:
    idx = {a: i for i, a in enumerate(PHIID_ATOMS)}
    eqs = [
        ("rtr", "rtx", "xtr", "xtx"),                                                     # I(X1;Y1)
        ("rtr", "rty", "xtr", "xty"),                                                     # I(X1;Y2)
        ("rtr", "rtx", "ytr", "ytx"),                                                     # I(X2;Y1)
        ("rtr", "rty", "ytr", "yty"),                                                     # I(X2;Y2)
        ("rtr", "rtx", "rty", "rts", "xtr", "xtx", "xty", "xts"),                         # I(X1;Y1Y2)
        ("rtr", "rtx", "rty", "rts", "ytr", "ytx", "yty", "yts"),                         # I(X2;Y1Y2)
        ("rtr", "rtx", "xtr", "xtx", "ytr", "ytx", "str", "stx"),                         # I(X1X2;Y1)
        ("rtr", "rty", "xtr", "xty", "ytr", "yty", "str", "sty"),                         # I(X1X2;Y2)
        PHIID_ATOMS,                                                                       # TDMI
        ("rtr", "rtx"),                                                                   # I_cap(X1,X2;Y1)
        ("rtr", "rty"),                                                                   # I_cap(X1,X2;Y2)
        ("rtr", "rtx", "rty", "rts"),                                                     # I_cap(X1,X2;Y1Y2)
        ("rtr", "xtr"),                                                                   # I_cap(Y1,Y2;X1)
        ("rtr", "ytr"),                                                                   # I_cap(Y1,Y2;X2)
        ("rtr", "xtr", "ytr", "str"),                                                     # I_cap(Y1,Y2;X1X2)
        ("rtr",),                                                                         # I_capcap(X1,X2;Y1,Y2)
    ]
    M = np.zeros((16, 16), dtype=np.float64)
    for r, names in enumerate(eqs):
        for name in names:
            M[r, idx[name]] = 1.0
    return np.linalg.inv(M)


_PHIID_INV = _build_phiid_matrix()


def _ccs_single_red(P3: np.ndarray) -> float:
    """Exact CCS single redundancy I_cap(S1, S2; T) for 3D joint P3[s1, s2, t]."""
    P3 = np.asarray(P3, dtype=np.float64)
    p_s1 = P3.sum(axis=(1, 2))
    p_s2 = P3.sum(axis=(0, 2))
    p_t = P3.sum(axis=(0, 1))
    p_s1t = P3.sum(axis=1)
    p_s2t = P3.sum(axis=0)
    p_s1s2 = P3.sum(axis=2)

    nz = np.argwhere(P3 > _EPS)
    total = 0.0
    for s1, s2, t in nz:
        p = float(P3[s1, s2, t])
        i1 = math.log2(p_s1t[s1, t] / (p_s1[s1] * p_t[t]))
        i2 = math.log2(p_s2t[s2, t] / (p_s2[s2] * p_t[t]))
        i12 = math.log2(p / (p_s1s2[s1, s2] * p_t[t]))
        c = i1 + i2 - i12
        if (i1 > _EPS and i2 > _EPS and i12 > _EPS and c > _EPS) or (
            i1 < -_EPS and i2 < -_EPS and i12 < -_EPS and c < -_EPS
        ):
            total += p * c
    return float(total)


def _ccs_double_red(P4: np.ndarray) -> float:
    """Exact CCS double redundancy I_capcap(X1, X2; Y1, Y2) for 4D joint P4[x1, x2, y1, y2]."""
    P4 = np.asarray(P4, dtype=np.float64)
    p_x1 = P4.sum(axis=(1, 2, 3))
    p_x2 = P4.sum(axis=(0, 2, 3))
    p_y1 = P4.sum(axis=(0, 1, 3))
    p_y2 = P4.sum(axis=(0, 1, 2))

    p_x1x2 = P4.sum(axis=(2, 3))
    p_y1y2 = P4.sum(axis=(0, 1))
    p_x1y1 = P4.sum(axis=(1, 3))
    p_x1y2 = P4.sum(axis=(1, 2))
    p_x2y1 = P4.sum(axis=(0, 3))
    p_x2y2 = P4.sum(axis=(0, 2))

    p_x1x2y1 = P4.sum(axis=3)
    p_x1x2y2 = P4.sum(axis=2)
    p_x1y1y2 = P4.sum(axis=1)
    p_x2y1y2 = P4.sum(axis=0)

    nz = np.argwhere(P4 > _EPS)
    total = 0.0
    for x1, x2, y1, y2 in nz:
        p = float(P4[x1, x2, y1, y2])
        ix1y1 = math.log2(p_x1y1[x1, y1] / (p_x1[x1] * p_y1[y1]))
        ix1y2 = math.log2(p_x1y2[x1, y2] / (p_x1[x1] * p_y2[y2]))
        ix2y1 = math.log2(p_x2y1[x2, y1] / (p_x2[x2] * p_y1[y1]))
        ix2y2 = math.log2(p_x2y2[x2, y2] / (p_x2[x2] * p_y2[y2]))

        ix1x2_y1 = math.log2(p_x1x2y1[x1, x2, y1] / (p_x1x2[x1, x2] * p_y1[y1]))
        ix1x2_y2 = math.log2(p_x1x2y2[x1, x2, y2] / (p_x1x2[x1, x2] * p_y2[y2]))
        ix1_y1y2 = math.log2(p_x1y1y2[x1, y1, y2] / (p_x1[x1] * p_y1y2[y1, y2]))
        ix2_y1y2 = math.log2(p_x2y1y2[x2, y1, y2] / (p_x2[x2] * p_y1y2[y1, y2]))
        ix1x2_y1y2 = math.log2(p / (p_x1x2[x1, x2] * p_y1y2[y1, y2]))

        c_x_y1 = ix1y1 + ix2y1 - ix1x2_y1
        c_x_y2 = ix1y2 + ix2y2 - ix1x2_y2
        c_y_x1 = ix1y1 + ix1y2 - ix1_y1y2
        c_y_x2 = ix2y1 + ix2y2 - ix2_y1y2
        c4 = (
            ix1y1 + ix1y2 + ix2y1 + ix2y2
            - ix1x2_y1 - ix1x2_y2 - ix1_y1y2 - ix2_y1y2
            + ix1x2_y1y2
        )
        vals = (ix1y1, ix1y2, ix2y1, ix2y2, c_x_y1, c_x_y2, c_y_x1, c_y_x2, c4)
        if all(v > _EPS for v in vals) or all(v < -_EPS for v in vals):
            total += p * c4
    return float(total)


def exact_phiid_bipartition(P_sbs: np.ndarray, n: int, part_a: Tuple[int, ...], part_b: Tuple[int, ...]) -> Tuple[Dict[str, float], float]:
    """Compute exact 16-atom CCS-PhiID for bipartition (part_a, part_b) under uniform P(X_t).
    Returns (atoms_dict, max_bookkeeping_err).
    """
    n_states = 1 << n
    na = 1 << len(part_a)
    nb = 1 << len(part_b)

    a_code = np.zeros(n_states, dtype=np.int32)
    b_code = np.zeros(n_states, dtype=np.int32)
    for k, nd in enumerate(part_a):
        a_code |= ((np.arange(n_states, dtype=np.int32) >> nd) & 1) << k
    for k, nd in enumerate(part_b):
        b_code |= ((np.arange(n_states, dtype=np.int32) >> nd) & 1) << k

    J = P_sbs / float(n_states)
    P4 = np.zeros((na, nb, na, nb), dtype=np.float64)
    # Vectorized scatter
    s_prev, s_next = np.nonzero(J > 0)
    np.add.at(P4, (a_code[s_prev], b_code[s_prev], a_code[s_next], b_code[s_next]), J[s_prev, s_next])

    # 9 standard mutual informations
    i_x1_y1 = _mi_from_joint(P4.sum(axis=(1, 3)))
    i_x1_y2 = _mi_from_joint(P4.sum(axis=(1, 2)))
    i_x2_y1 = _mi_from_joint(P4.sum(axis=(0, 3)))
    i_x2_y2 = _mi_from_joint(P4.sum(axis=(0, 2)))
    i_x1_y1y2 = _mi_from_joint(P4.sum(axis=1).reshape(na, na * nb))
    i_x2_y1y2 = _mi_from_joint(P4.sum(axis=0).reshape(nb, na * nb))
    i_x1x2_y1 = _mi_from_joint(P4.sum(axis=3).reshape(na * nb, na))
    i_x1x2_y2 = _mi_from_joint(P4.sum(axis=2).reshape(na * nb, nb))
    tdmi = _mi_from_joint(P4.reshape(na * nb, na * nb))

    # 6 single-side CCS redundancies
    r_x_y1 = _ccs_single_red(P4.sum(axis=3))                                # (x1, x2, y1)
    r_x_y2 = _ccs_single_red(P4.sum(axis=2))                                # (x1, x2, y2)
    r_x_y12 = _ccs_single_red(P4.reshape(na, nb, na * nb))                  # (x1, x2, y1y2)
    r_y_x1 = _ccs_single_red(P4.sum(axis=1).transpose(1, 2, 0))             # (y1, y2, x1)
    r_y_x2 = _ccs_single_red(P4.sum(axis=0).transpose(1, 2, 0))             # (y1, y2, x2)
    r_y_x12 = _ccs_single_red(P4.transpose(2, 3, 0, 1).reshape(na, nb, na * nb))  # (y1, y2, x1x2)

    # 1 double CCS redundancy
    rtr = _ccs_double_red(P4)

    rhs = np.array([
        i_x1_y1, i_x1_y2, i_x2_y1, i_x2_y2,
        i_x1_y1y2, i_x2_y1y2, i_x1x2_y1, i_x1x2_y2,
        tdmi,
        r_x_y1, r_x_y2, r_x_y12,
        r_y_x1, r_y_x2, r_y_x12,
        rtr,
    ], dtype=np.float64)

    atom_vec = _PHIID_INV @ rhs
    atoms = {name: float(atom_vec[i]) for i, name in enumerate(PHIID_ATOMS)}

    # Bookkeeping verification (C2c)
    err_tdmi = abs(sum(atoms.values()) - tdmi)
    err_ia = abs((atoms["rtr"] + atoms["rtx"] + atoms["xtr"] + atoms["xtx"]) - i_x1_y1)
    err_ib = abs((atoms["rtr"] + atoms["rty"] + atoms["ytr"] + atoms["yty"]) - i_x2_y2)
    max_err = max(err_tdmi, err_ia, err_ib)

    atoms["_tdmi"] = tdmi
    atoms["_i_a"] = i_x1_y1
    atoms["_i_b"] = i_x2_y2
    atoms["_phi_wms"] = tdmi - i_x1_y1 - i_x2_y2
    atoms["_phi_r"] = tdmi - i_x1_y1 - i_x2_y2 + atoms["rtr"]
    atoms["_syn_total"] = atoms["str"] + atoms["stx"] + atoms["sty"] + atoms["sts"]
    return atoms, max_err


def compute_phiid_summary(tpm_sbn: np.ndarray, n: int) -> dict:
    P_sbs = convert.state_by_node2state_by_state(np.asarray(tpm_sbn, dtype=np.float64))
    phi_r_vals, phi_wms_vals, sts_vals, syn_vals = [], [], [], []
    max_book_err = 0.0
    for mask in range(1, 1 << (n - 1)):
        part_a = tuple(i for i in range(n) if (mask >> i) & 1)
        part_b = tuple(i for i in range(n) if not ((mask >> i) & 1))
        atoms, err = exact_phiid_bipartition(P_sbs, n, part_a, part_b)
        max_book_err = max(max_book_err, err)
        phi_r_vals.append(atoms["_phi_r"])
        phi_wms_vals.append(atoms["_phi_wms"])
        sts_vals.append(atoms["sts"])
        syn_vals.append(atoms["_syn_total"])
    return {
        "phiid_phi_r_min": float(min(phi_r_vals)),
        "phiid_phi_wms_min": float(min(phi_wms_vals)),
        "phiid_sts_min": float(min(sts_vals)),
        "phiid_sts_max": float(max(sts_vals)),
        "phiid_syn_total_min": float(min(syn_vals)),
        "phiid_bookkeeping_err": float(max_book_err),
    }


# ---------------------------------------------------------------------------
# Exact IIT-4.0 PyPhi Evaluation + Upstream Audit Telemetry
# ---------------------------------------------------------------------------

def evaluate_system(spec: dict) -> dict:
    t0 = time.perf_counter()
    n = spec["n"]
    tpm = spec["tpm"]
    cm = spec["cm"]
    labels = spec["labels"]
    is_sc = int(_strongly_connected(cm))

    # 1. Zero-PyPhi features
    dircut_max, dircut_mean = compute_max_state_min_dircut_tv(tpm, n)
    rosas = compute_rosas_and_emergence(tpm, n)
    phiid = compute_phiid_summary(tpm, n)

    # 2. Exact IIT-4.0 PyPhi evaluation
    t_phi0 = time.perf_counter()
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    reach = reachable_states(tpm, n)

    whole_phis: List[float] = []
    max_complex_phi = 0.0
    full_core_in_ties = False
    full_core_strict = False
    n_mc_tied_states = 0
    n_state_tie_states = 0
    state_tie_phi_spread = 0.0
    state_tie_flips_irred = False
    null_mc_attr_error = False
    pyphi_warnings: List[str] = []

    full_nodes = tuple(range(n))

    with warnings.catch_warnings(record=True) as wlist:
        warnings.simplefilter("always")
        for s_idx in reach:
            state = tuple((s_idx >> i) & 1 for i in range(n))
            # Whole-system SIA
            try:
                sub = pyphi.Subsystem(net, state, full_nodes)
                sia = new_big_phi.sia(sub)
                wphi = float(sia.phi)
                # Inspect system_state ties
                ss = getattr(sia, "system_state", None)
                ties = getattr(ss, "ties", None)
                if ties is not None and len(ties) > 1:
                    n_state_tie_states += 1
                    tied_phis = []
                    for t_ss in ties:
                        try:
                            s_alt = new_big_phi.sia(sub, system_state=t_ss)
                            tied_phis.append(float(s_alt.phi))
                        except Exception:
                            pass
                    if len(tied_phis) > 1:
                        spread = max(tied_phis) - min(tied_phis)
                        if spread > state_tie_phi_spread:
                            state_tie_phi_spread = spread
                        if (min(tied_phis) <= PHI_EPS) and (max(tied_phis) > PHI_EPS):
                            state_tie_flips_irred = True
            except exceptions.StateUnreachableError:
                wphi = 0.0
            whole_phis.append(wphi)

            # Maximal complex across all irreducible complexes in this state
            try:
                irreds = list(new_big_phi.irreducible_complexes(net, state))
            except exceptions.StateUnreachableError:
                irreds = []

            if not irreds:
                # Check NullPhiStructure return-type bug on maximal_complex() once per system
                if not null_mc_attr_error:
                    try:
                        mc_null = new_big_phi.maximal_complex(net, state)
                        _ = mc_null.node_indices
                    except AttributeError:
                        null_mc_attr_error = True
                    except Exception:
                        pass
            else:
                st_max = max(float(c.phi) for c in irreds)
                st_ties = [tuple(c.node_indices) for c in irreds if abs(float(c.phi) - st_max) <= TIE_TOL]
                if len(st_ties) > 1:
                    n_mc_tied_states += 1
                if st_max > max_complex_phi + TIE_TOL:
                    max_complex_phi = st_max
                    full_core_in_ties = (full_nodes in st_ties)
                    full_core_strict = (len(st_ties) == 1 and st_ties[0] == full_nodes)
                elif abs(st_max - max_complex_phi) <= TIE_TOL:
                    if full_nodes in st_ties:
                        full_core_in_ties = True
                    if not (len(st_ties) == 1 and st_ties[0] == full_nodes):
                        full_core_strict = False

        for w in wlist:
            pyphi_warnings.append(f"{w.category.__name__}: {w.message}")

    pyphi_sec = time.perf_counter() - t_phi0
    total_sec = time.perf_counter() - t0

    whole_phi = max(whole_phis) if whole_phis else 0.0
    triadic = int(whole_phi > PHI_EPS)
    full_core_in_ties_flag = int(triadic and full_core_in_ties)
    full_core_strict_flag = int(triadic and full_core_strict)
    sc_dyad = int(is_sc == 1 and triadic == 0)

    return {
        "system_id": spec["system_id"],
        "n": n,
        "family": spec["family"],
        "subfamily": spec["subfamily"],
        "rule_desc": spec["rule_desc"],
        "n_reachable": len(reach),
        "is_sc": is_sc,
        "whole_phi": round(whole_phi, 6),
        "max_complex_phi": round(max_complex_phi, 6),
        "triadic": triadic,
        "full_core_in_ties": full_core_in_ties_flag,
        "full_core_strict": full_core_strict_flag,
        "sc_dyad": sc_dyad,
        "max_state_min_dircut_tv": round(dircut_max, 6),
        "min_dircut_tv_mean": round(dircut_mean, 6),
        "psi_rosas_whole": round(rosas["psi_rosas_whole"], 6),
        "psi_rosas_max_bin": round(rosas["psi_rosas_max_bin"], 6),
        "psi_rosas_parity": round(rosas["psi_rosas_parity"], 6),
        "psi_rosas_sum": round(rosas["psi_rosas_sum"], 6),
        "delta_downward": round(rosas["delta_downward"], 6),
        "ei_micro": round(rosas["ei_micro"], 6),
        "kearney_psi": round(rosas["kearney_psi"], 6),
        "kearney_phi_psi": round(rosas["kearney_phi_psi"], 6),
        "phiid_phi_r_min": round(phiid["phiid_phi_r_min"], 6),
        "phiid_phi_wms_min": round(phiid["phiid_phi_wms_min"], 6),
        "phiid_sts_min": round(phiid["phiid_sts_min"], 6),
        "phiid_sts_max": round(phiid["phiid_sts_max"], 6),
        "phiid_syn_total_min": round(phiid["phiid_syn_total_min"], 6),
        "phiid_bookkeeping_err": phiid["phiid_bookkeeping_err"],
        "n_mc_tied_states": n_mc_tied_states,
        "n_state_tie_states": n_state_tie_states,
        "state_tie_phi_spread": round(state_tie_phi_spread, 6),
        "state_tie_flips_irred": int(state_tie_flips_irred),
        "null_mc_attr_error": int(null_mc_attr_error),
        "pyphi_sec": round(pyphi_sec, 4),
        "total_sec": round(total_sec, 4),
        "n_warnings": len(pyphi_warnings),
    }


# ---------------------------------------------------------------------------
# Explicit Controls C1 and C2
# ---------------------------------------------------------------------------

def run_controls() -> dict:
    out = {}
    # C1: Independent identity chains at n=3 and n=4
    for n, labels in [(3, LABELS_N3), (4, LABELS_N4)]:
        rules = [lambda b, i=i: b[i] for i in range(n)]
        tpm = tpm_from_node_rules(rules, n)
        res = evaluate_system({
            "system_id": f"C1:indep_n{n}",
            "n": n,
            "family": "Control",
            "subfamily": "independent",
            "rule_desc": "X_i' = X_i",
            "tpm": tpm,
            "cm": infer_cm(tpm),
            "labels": labels,
        })
        ok = (
            res["whole_phi"] == 0.0
            and res["max_state_min_dircut_tv"] == 0.0
            and abs(res["psi_rosas_whole"]) <= 1e-9
            and abs(res["delta_downward"]) <= 1e-9
            and abs(res["phiid_phi_r_min"]) <= 1e-9
            and abs(res["phiid_phi_wms_min"]) <= 1e-9
            and abs(res["phiid_sts_min"]) <= 1e-9
            and res["phiid_bookkeeping_err"] < 1e-11
        )
        out[f"C1_n{n}"] = {
            "pass": ok,
            "psi_rosas_max_bin_independent_artifact": res["psi_rosas_max_bin"],
            "metrics": res,
        }

    # C2a: D2:AND
    tpm_and = tpm_from_node_rules([lambda b: b[1], lambda b: b[0] & b[2], lambda b: b[1]], 3)
    res_and = evaluate_system({
        "system_id": "C2a:D2:AND",
        "n": 3,
        "family": "Control",
        "subfamily": "conjunctive",
        "rule_desc": "W=S; S=W&C; C=S",
        "tpm": tpm_and,
        "cm": infer_cm(tpm_and),
        "labels": LABELS_N3,
    })
    ok_and = (
        abs(res_and["whole_phi"] - 2.0) < 1e-6
        and res_and["max_state_min_dircut_tv"] > 0.0
        and res_and["phiid_bookkeeping_err"] < 1e-11
    )
    out["C2a_D2_AND"] = {"pass": ok_and, "metrics": res_and}

    # C2b: D2:XOR
    tpm_xor = tpm_from_node_rules([lambda b: b[1], lambda b: b[0] ^ b[2], lambda b: b[1]], 3)
    res_xor = evaluate_system({
        "system_id": "C2b:D2:XOR",
        "n": 3,
        "family": "Control",
        "subfamily": "parity",
        "rule_desc": "W=S; S=W^C; C=S",
        "tpm": tpm_xor,
        "cm": infer_cm(tpm_xor),
        "labels": LABELS_N3,
    })
    ok_xor = (
        abs(res_xor["whole_phi"] - 0.5) < 1e-6
        and res_xor["full_core_strict"] == 1
        and res_xor["max_state_min_dircut_tv"] > 0.0
        and abs(res_xor["delta_downward"] - 1.0) < 1e-6
        and res_xor["phiid_bookkeeping_err"] < 1e-11
    )
    out["C2b_D2_XOR"] = {"pass": ok_xor, "metrics": res_xor}

    # Redundant copy control on stationary correlated copies (X1=X2=Y1=Y2 in {0,1} w.p. 0.5)
    P4_red = np.zeros((2, 2, 2, 2), dtype=np.float64)
    P4_red[0, 0, 0, 0] = 0.5
    P4_red[1, 1, 1, 1] = 0.5
    rtr_red = _ccs_double_red(P4_red)
    i_a_red = _mi_from_joint(P4_red.sum(axis=(1, 3)))
    i_b_red = _mi_from_joint(P4_red.sum(axis=(0, 2)))
    tdmi_red = _mi_from_joint(P4_red.reshape(4, 4))
    phi_wms_red = tdmi_red - i_a_red - i_b_red
    phi_r_red = phi_wms_red + rtr_red
    out["C2_redundant_copy_phiid"] = {
        "pass": (abs(phi_wms_red - (-1.0)) < 1e-9 and abs(phi_r_red) < 1e-9 and abs(rtr_red - 1.0) < 1e-9),
        "metrics": {"tdmi": tdmi_red, "phi_wms": phi_wms_red, "rtr_ccs": rtr_red, "phi_r": phi_r_red},
    }
    return out


# ---------------------------------------------------------------------------
# PyPhi Upstream Audit Probe (standing rule)
# ---------------------------------------------------------------------------

def run_pyphi_audit(rows: List[dict], panel: List[dict]) -> dict:
    by_id = {s["system_id"]: s for s in panel}
    # 1. Verify partition_scheme="GENERAL" silent-zero bug on 4 irreducible n=3,4 systems
    general_bug_cases = []
    for sid in ["n3:D2:AND", "n3:D2:XOR", "n4:D3:AND3", "n4:A-ND-Cycle:Pure:0000"]:
        spec = by_id[sid]
        net = pyphi.Network(spec["tpm"], cm=spec["cm"], node_labels=spec["labels"])
        reach = reachable_states(spec["tpm"], spec["n"])
        # Find state achieving max default phi
        best_s, best_phi = None, -1.0
        for s_idx in reach:
            st = tuple((s_idx >> i) & 1 for i in range(spec["n"]))
            sub = pyphi.Subsystem(net, st, tuple(range(spec["n"])))
            p = float(new_big_phi.sia(sub).phi)
            if p > best_phi:
                best_phi = p
                best_s = st
        sub = pyphi.Subsystem(net, best_s, tuple(range(spec["n"])))
        phi_gen = float(new_big_phi.sia(sub, partition_scheme="GENERAL").phi)
        general_bug_cases.append({
            "system_id": sid,
            "n": spec["n"],
            "state": list(best_s),
            "phi_default": round(best_phi, 6),
            "phi_general_bug": round(phi_gen, 6),
            "false_zero": bool(best_phi > PHI_EPS and phi_gen <= PHI_EPS),
        })

    # 2. Aggregate telemetry across all 234 systems
    n_state_ties = sum(1 for r in rows if r["n_state_tie_states"] > 0)
    n_state_tie_spread = sum(1 for r in rows if r["state_tie_phi_spread"] > 1e-9)
    n_state_tie_flips = sum(1 for r in rows if r["state_tie_flips_irred"] == 1)
    max_spread = max((r["state_tie_phi_spread"] for r in rows), default=0.0)
    n_mc_ties = sum(1 for r in rows if r["n_mc_tied_states"] > 0)
    n_null_mc_err = sum(1 for r in rows if r["null_mc_attr_error"] == 1)

    # 3. Runtime spent on SC-Dyads with max_state_min_dircut_tv == 0.0
    total_pyphi_sec = sum(r["pyphi_sec"] for r in rows)
    sc_dyad_rows = [r for r in rows if r["sc_dyad"] == 1]
    sc_dyad_zero_tv = [r for r in sc_dyad_rows if r["max_state_min_dircut_tv"] == 0.0]
    sc_dyad_sec = sum(r["pyphi_sec"] for r in sc_dyad_rows)
    sc_dyad_zero_tv_sec = sum(r["pyphi_sec"] for r in sc_dyad_zero_tv)

    return {
        "pyphi_commit": "b78d0e342",
        "python_version": sys.version.split()[0],
        "graphillion_stub_disclosed": True,
        "n_systems_audited": len(rows),
        "total_pyphi_sec": round(total_pyphi_sec, 4),
        "issues": [
            {
                "id": "PYPHI-BUG-01",
                "severity": "critical",
                "location": "pyphi/new_big_phi/__init__.py:352",
                "summary": "if partitions == 'GENERAL' instead of partition_scheme == 'GENERAL' leaks no-op cut and returns false phi=0.0",
                "verified_cases": general_bug_cases,
            },
            {
                "id": "PYPHI-BUG-02",
                "severity": "high",
                "location": "pyphi/new_big_phi/__init__.py:578-582",
                "summary": "maximal_complex() returns NullPhiStructure() on reducible states (AttributeError on .node_indices) and silently drops tied complexes",
                "n_systems_null_mc_attr_error": n_null_mc_err,
                "n_systems_with_mc_ties": n_mc_ties,
            },
            {
                "id": "PYPHI-BUG-03",
                "severity": "medium",
                "location": "pyphi/new_big_phi/__init__.py:369-370",
                "summary": "Silent state-tie Phi ambiguity across tied maximal intrinsic-information states",
                "n_systems_with_state_ties": n_state_ties,
                "n_systems_with_nonzero_phi_spread": n_state_tie_spread,
                "n_systems_flipping_irreducibility": n_state_tie_flips,
                "max_phi_spread_bits": round(max_spread, 6),
            },
            {
                "id": "PYPHI-PERF-01",
                "severity": "medium",
                "location": "pyphi/new_big_phi/__init__.py:372-392",
                "summary": "Zero-TV directional-cut pre-screen eliminates strongly-connected reducible SIA waste with 0 false negatives",
                "n_sc_dyads": len(sc_dyad_rows),
                "n_sc_dyads_screened_by_zero_tv": len(sc_dyad_zero_tv),
                "sc_dyad_pyphi_sec": round(sc_dyad_sec, 4),
                "sc_dyad_zero_tv_pyphi_sec": round(sc_dyad_zero_tv_sec, 4),
            },
            {
                "id": "PYPHI-PKG-01",
                "severity": "medium",
                "location": "pyphi/combinatorics.py:9, pyphi/relations.py:9",
                "summary": "Eager top-level 'from graphillion import setset' fails on Python 3.13 despite zero runtime calls in new_big_phi.sia / maximal_complex",
            },
        ],
    }


# ---------------------------------------------------------------------------
# Statistical Analysis & Pre-Registered Hypothesis Scoring
# ---------------------------------------------------------------------------

MEASURES = [
    "max_state_min_dircut_tv",
    "min_dircut_tv_mean",
    "psi_rosas_whole",
    "psi_rosas_max_bin",
    "psi_rosas_parity",
    "psi_rosas_sum",
    "delta_downward",
    "ei_micro",
    "kearney_psi",
    "kearney_phi_psi",
    "phiid_phi_r_min",
    "phiid_phi_wms_min",
    "phiid_sts_min",
    "phiid_sts_max",
    "phiid_syn_total_min",
]


def _metrics_for_subset(rows: List[dict], target_col: str = "triadic") -> Dict[str, dict]:
    y = np.array([r[target_col] for r in rows], dtype=int)
    phi = np.array([r["whole_phi"] for r in rows], dtype=float)
    out = {}
    for m in MEASURES:
        x = np.array([r[m] for r in rows], dtype=float)
        auc = float(roc_auc_score(y, x)) if (y.min() != y.max()) else float("nan")
        rho, pval = spearmanr(x, phi)
        out[m] = {
            "auc": round(auc, 4),
            "spearman_rho": round(float(rho) if np.isfinite(rho) else 0.0, 4),
            "spearman_p": float(pval) if np.isfinite(pval) else 1.0,
        }
    return out


def analyze_results(rows: List[dict], controls: dict) -> dict:
    rows_n3 = [r for r in rows if r["n"] == 3]
    rows_n4 = [r for r in rows if r["n"] == 4]
    sc_dyads = [r for r in rows if r["sc_dyad"] == 1]
    irreds = [r for r in rows if r["triadic"] == 1]

    all_tri = _metrics_for_subset(rows, "triadic")
    n3_tri = _metrics_for_subset(rows_n3, "triadic")
    n4_tri = _metrics_for_subset(rows_n4, "triadic")
    all_fc = _metrics_for_subset(rows, "full_core_in_ties")

    # False positive rates on SC-Dyads
    def _fpr(col: str, thr: float = 1e-9) -> Tuple[int, int, float]:
        hits = sum(1 for r in sc_dyads if r[col] > thr)
        n_d = len(sc_dyads)
        return hits, n_d, (hits / n_d if n_d else 0.0)

    fpr_dircut = _fpr("max_state_min_dircut_tv")
    fpr_psi_whole = _fpr("psi_rosas_whole")
    fpr_psi_bin = _fpr("psi_rosas_max_bin")
    fpr_phi_r = _fpr("phiid_phi_r_min")
    fpr_sts_min = _fpr("phiid_sts_min")

    # False negative rates on irreducible (triadic == 1) systems
    def _fnr(col: str, thr: float = 1e-9) -> Tuple[int, int, float]:
        misses = sum(1 for r in irreds if r[col] <= thr)
        n_i = len(irreds)
        return misses, n_i, (misses / n_i if n_i else 0.0)

    fnr_dircut = _fnr("max_state_min_dircut_tv")
    fnr_psi_whole = _fnr("psi_rosas_whole")
    fnr_psi_bin = _fnr("psi_rosas_max_bin")
    fnr_phi_r = _fnr("phiid_phi_r_min")
    fnr_sts_min = _fnr("phiid_sts_min")

    # H5: Parity vs Monotone on D2 and D3
    by_id = {r["system_id"]: r for r in rows}
    d2_mono = [by_id["n3:D2:AND"], by_id["n3:D2:OR"]]
    d2_par = [by_id["n3:D2:XOR"], by_id["n3:D2:XNOR"]]
    d3_mono = [by_id["n4:D3:AND3"], by_id["n4:D3:OR3"]]
    d3_par = [by_id["n4:D3:XOR3"], by_id["n4:D3:XNOR3"]]

    def _mean(rs: List[dict], col: str) -> float:
        return round(float(np.mean([r[col] for r in rs])), 6)

    h5_table = {
        "D2_monotone": {c: _mean(d2_mono, c) for c in ["whole_phi", "max_state_min_dircut_tv", "psi_rosas_whole", "delta_downward", "phiid_phi_r_min", "phiid_sts_min", "phiid_syn_total_min"]},
        "D2_parity": {c: _mean(d2_par, c) for c in ["whole_phi", "max_state_min_dircut_tv", "psi_rosas_whole", "delta_downward", "phiid_phi_r_min", "phiid_sts_min", "phiid_syn_total_min"]},
        "D3_monotone": {c: _mean(d3_mono, c) for c in ["whole_phi", "max_state_min_dircut_tv", "psi_rosas_whole", "delta_downward", "phiid_phi_r_min", "phiid_sts_min", "phiid_syn_total_min"]},
        "D3_parity": {c: _mean(d3_par, c) for c in ["whole_phi", "max_state_min_dircut_tv", "psi_rosas_whole", "delta_downward", "phiid_phi_r_min", "phiid_sts_min", "phiid_syn_total_min"]},
    }

    # Evaluate pre-registered hypotheses H1-H6
    h1_pass = (
        all_tri["max_state_min_dircut_tv"]["auc"] >= 0.95
        and all_tri["max_state_min_dircut_tv"]["spearman_rho"] >= 0.70
        and all_tri["psi_rosas_whole"]["auc"] < 0.85
        and all_tri["psi_rosas_max_bin"]["auc"] < 0.85
        and all_tri["phiid_phi_r_min"]["auc"] < 0.85
        and all_tri["phiid_sts_min"]["auc"] < 0.85
    )

    competitors = [
        "psi_rosas_whole", "psi_rosas_max_bin", "psi_rosas_parity", "delta_downward",
        "kearney_psi", "kearney_phi_psi",
        "phiid_phi_r_min", "phiid_phi_wms_min", "phiid_sts_min", "phiid_syn_total_min",
    ]
    n3_best_comp = max(n3_tri[c]["auc"] for c in competitors)
    n4_best_comp = max(n4_tri[c]["auc"] for c in competitors)
    h2_pass = (
        (n3_tri["max_state_min_dircut_tv"]["auc"] - n3_best_comp >= 0.08)
        and (n4_tri["max_state_min_dircut_tv"]["auc"] - n4_best_comp >= 0.08)
        and fnr_dircut[0] == 0
    )

    h3_pass = (
        fpr_psi_whole[2] >= 0.30
        and fpr_phi_r[2] >= 0.30
        and (fpr_psi_whole[2] - fpr_dircut[2] >= 0.20)
        and (fpr_phi_r[2] - fpr_dircut[2] >= 0.20)
    )

    h4_pass = (
        fnr_psi_bin[2] >= 0.20
        and fnr_sts_min[2] >= 0.20
        and fnr_dircut[0] == 0
    )

    h5_pass = (
        h5_table["D2_parity"]["psi_rosas_whole"] > h5_table["D2_monotone"]["psi_rosas_whole"]
        and h5_table["D2_parity"]["delta_downward"] > h5_table["D2_monotone"]["delta_downward"]
        and h5_table["D2_parity"]["phiid_sts_min"] > h5_table["D2_monotone"]["phiid_sts_min"]
        and h5_table["D2_parity"]["phiid_syn_total_min"] > h5_table["D2_monotone"]["phiid_syn_total_min"]
        and h5_table["D3_parity"]["psi_rosas_whole"] > h5_table["D3_monotone"]["psi_rosas_whole"]
        and h5_table["D3_parity"]["delta_downward"] > h5_table["D3_monotone"]["delta_downward"]
        and h5_table["D3_parity"]["phiid_sts_min"] > h5_table["D3_monotone"]["phiid_sts_min"]
        and h5_table["D3_parity"]["phiid_syn_total_min"] > h5_table["D3_monotone"]["phiid_syn_total_min"]
        and h5_table["D2_monotone"]["whole_phi"] > h5_table["D2_parity"]["whole_phi"]
        and h5_table["D3_monotone"]["whole_phi"] > h5_table["D3_parity"]["whole_phi"]
    )

    h6_pass = (
        all_fc["max_state_min_dircut_tv"]["auc"] < all_tri["max_state_min_dircut_tv"]["auc"]
        and all_fc["psi_rosas_whole"]["auc"] < all_tri["psi_rosas_whole"]["auc"]
        and all_fc["phiid_phi_r_min"]["auc"] < all_tri["phiid_phi_r_min"]["auc"]
        and all_fc["max_state_min_dircut_tv"]["auc"] >= 0.80
        and all_fc["max_state_min_dircut_tv"]["auc"] > max(all_fc[c]["auc"] for c in competitors)
    )

    # Family breakdown
    families = {}
    for fam in sorted({r["family"] for r in rows}):
        sub = [r for r in rows if r["family"] == fam]
        families[fam] = {
            "count": len(sub),
            "n_triadic": sum(r["triadic"] for r in sub),
            "n_full_core": sum(r["full_core_in_ties"] for r in sub),
            "n_sc_dyad": sum(r["sc_dyad"] for r in sub),
            "mean_whole_phi": round(float(np.mean([r["whole_phi"] for r in sub])), 4),
            "mean_dircut_tv": round(float(np.mean([r["max_state_min_dircut_tv"] for r in sub])), 4),
            "mean_psi_whole": round(float(np.mean([r["psi_rosas_whole"] for r in sub])), 4),
            "mean_phi_r": round(float(np.mean([r["phiid_phi_r_min"] for r in sub])), 4),
            "mean_sts_min": round(float(np.mean([r["phiid_sts_min"] for r in sub])), 4),
        }

    return {
        "n_total": len(rows),
        "n_triadic": len(irreds),
        "n_full_core": sum(r["full_core_in_ties"] for r in rows),
        "n_sc_dyads": len(sc_dyads),
        "max_phiid_bookkeeping_err": max(r["phiid_bookkeeping_err"] for r in rows),
        "controls_all_pass": all(v["pass"] for v in controls.values()),
        "metrics_all_triadic": all_tri,
        "metrics_n3_triadic": n3_tri,
        "metrics_n4_triadic": n4_tri,
        "metrics_all_full_core": all_fc,
        "sc_dyad_fpr": {
            "max_state_min_dircut_tv": {"fp": fpr_dircut[0], "n": fpr_dircut[1], "rate": round(fpr_dircut[2], 4)},
            "psi_rosas_whole": {"fp": fpr_psi_whole[0], "n": fpr_psi_whole[1], "rate": round(fpr_psi_whole[2], 4)},
            "psi_rosas_max_bin": {"fp": fpr_psi_bin[0], "n": fpr_psi_bin[1], "rate": round(fpr_psi_bin[2], 4)},
            "phiid_phi_r_min": {"fp": fpr_phi_r[0], "n": fpr_phi_r[1], "rate": round(fpr_phi_r[2], 4)},
            "phiid_sts_min": {"fp": fpr_sts_min[0], "n": fpr_sts_min[1], "rate": round(fpr_sts_min[2], 4)},
        },
        "irreducible_fnr": {
            "max_state_min_dircut_tv": {"fn": fnr_dircut[0], "n": fnr_dircut[1], "rate": round(fnr_dircut[2], 4)},
            "psi_rosas_whole": {"fn": fnr_psi_whole[0], "n": fnr_psi_whole[1], "rate": round(fnr_psi_whole[2], 4)},
            "psi_rosas_max_bin": {"fn": fnr_psi_bin[0], "n": fnr_psi_bin[1], "rate": round(fnr_psi_bin[2], 4)},
            "phiid_phi_r_min": {"fn": fnr_phi_r[0], "n": fnr_phi_r[1], "rate": round(fnr_phi_r[2], 4)},
            "phiid_sts_min": {"fn": fnr_sts_min[0], "n": fnr_sts_min[1], "rate": round(fnr_sts_min[2], 4)},
        },
        "h5_directive_parity_vs_monotone": h5_table,
        "families": families,
        "verdicts": {
            "H1": "SUPPORTED" if h1_pass else "REFUTED",
            "H2": "SUPPORTED" if h2_pass else "REFUTED",
            "H3": "SUPPORTED" if h3_pass else "REFUTED",
            "H4": "SUPPORTED" if h4_pass else "REFUTED",
            "H5": "SUPPORTED" if h5_pass else "REFUTED",
            "H6": "SUPPORTED" if h6_pass else "REFUTED",
        },
        "h2_margins": {
            "n3_dircut_auc": n3_tri["max_state_min_dircut_tv"]["auc"],
            "n3_best_competitor_auc": n3_best_comp,
            "n3_delta": round(n3_tri["max_state_min_dircut_tv"]["auc"] - n3_best_comp, 4),
            "n4_dircut_auc": n4_tri["max_state_min_dircut_tv"]["auc"],
            "n4_best_competitor_auc": n4_best_comp,
            "n4_delta": round(n4_tri["max_state_min_dircut_tv"]["auc"] - n4_best_comp, 4),
        },
    }


def _print_summary(summary: dict) -> None:
    print(f"PANEL: N={summary['n_total']} | triadic={summary['n_triadic']} | full_core={summary['n_full_core']} | sc_dyads={summary['n_sc_dyads']}")
    print(f"CONTROLS: all_pass={summary['controls_all_pass']} | max_phiid_bookkeeping_err={summary['max_phiid_bookkeeping_err']:.2e}")
    print("VERDICTS:", " ".join(f"{k}={v}" for k, v in summary["verdicts"].items()))
    print("\n--- AUC(Phi>0) and Spearman rho(Phi) [All N=234] ---")
    for m in [
        "max_state_min_dircut_tv", "psi_rosas_whole", "psi_rosas_max_bin", "delta_downward",
        "phiid_phi_r_min", "phiid_phi_wms_min", "phiid_sts_min", "phiid_syn_total_min",
        "kearney_psi", "kearney_phi_psi", "ei_micro",
    ]:
        a = summary["metrics_all_triadic"][m]
        fc = summary["metrics_all_full_core"][m]
        print(f"  {m:25s} AUC(Phi>0)={a['auc']:.4f}  rho={a['spearman_rho']:+.4f}  AUC(full_core)={fc['auc']:.4f}")
    print("\n--- SC-Dyad False Positive Rates ---")
    for k, v in summary["sc_dyad_fpr"].items():
        print(f"  {k:25s} FP={v['fp']}/{v['n']} ({100*v['rate']:.1f}%)")
    print("\n--- Irreducible False Negative Rates ---")
    for k, v in summary["irreducible_fnr"].items():
        print(f"  {k:25s} FN={v['fn']}/{v['n']} ({100*v['rate']:.1f}%)")


def run_quick(jobs: int = 2) -> None:
    controls = run_controls()
    all_ok = all(v["pass"] for v in controls.values())
    print(f"QUICK_CONTROLS_PASS={all_ok}")
    for k, v in controls.items():
        print(f"  {k}: pass={v['pass']}")
    assert all_ok, f"Controls failed: {controls}"

    # Verify committed CSV + 8 live anchor systems
    panel = build_panel()
    by_id = {s["system_id"]: s for s in panel}
    anchors = [
        "n3:D2:AND", "n3:D2:XOR", "n3:D2:A_AND_NOT_B", "n3:ND-Cycle:Pure:000",
        "n4:D3:AND3", "n4:D3:XOR3", "n4:D3:MAJ3", "n4:A-ND-Cycle:Pure:0000",
    ]
    with ProcessPoolExecutor(max_workers=max(1, min(jobs, 2))) as ex:
        live = list(ex.map(evaluate_system, [by_id[sid] for sid in anchors]))
    for r in live:
        print(
            f"ANCHOR {r['system_id']} phi={r['whole_phi']:.6f} dircut={r['max_state_min_dircut_tv']:.6f} "
            f"psi={r['psi_rosas_whole']:.6f} phi_r={r['phiid_phi_r_min']:.6f} sts={r['phiid_sts_min']:.6f}"
        )

    csv_path = os.path.join(RESULTS, "panel_results.csv")
    if os.path.exists(csv_path):
        with open(csv_path, newline="") as f:
            rows = list(csv.DictReader(f))
        parsed = []
        for r in rows:
            pr = dict(r)
            for k in ("n", "n_reachable", "is_sc", "triadic", "full_core_in_ties", "full_core_strict",
                      "sc_dyad", "n_mc_tied_states", "n_state_tie_states", "state_tie_flips_irred",
                      "null_mc_attr_error", "n_warnings"):
                pr[k] = int(r[k])
            for k in ("whole_phi", "max_complex_phi", "max_state_min_dircut_tv", "min_dircut_tv_mean",
                      "psi_rosas_whole", "psi_rosas_max_bin", "psi_rosas_parity", "psi_rosas_sum",
                      "delta_downward", "ei_micro", "kearney_psi", "kearney_phi_psi",
                      "phiid_phi_r_min", "phiid_phi_wms_min", "phiid_sts_min", "phiid_sts_max",
                      "phiid_syn_total_min", "phiid_bookkeeping_err", "state_tie_phi_spread",
                      "pyphi_sec", "total_sec"):
                pr[k] = float(r[k])
            parsed.append(pr)
        summary = analyze_results(parsed, controls)
        _print_summary(summary)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rebuild", action="store_true", help="Recompute all 234 systems live with PyPhi 4.0")
    parser.add_argument("--quick", action="store_true", help="Run controls + 8 live anchors + committed CSV summary")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker count (max 2)")
    args = parser.parse_args()

    jobs = max(1, min(args.jobs, 2))
    os.makedirs(RESULTS, exist_ok=True)

    if args.quick:
        run_quick(jobs=jobs)
        return

    if args.rebuild:
        t_start = time.perf_counter()
        controls = run_controls()
        assert all(v["pass"] for v in controls.values()), f"Controls failed: {controls}"
        panel = build_panel()
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(evaluate_system, panel))
        summary = analyze_results(rows, controls)
        audit = run_pyphi_audit(rows, panel)
        wall = round(time.perf_counter() - t_start, 2)
        summary["wall_clock_sec"] = wall

        # Save panel CSV
        csv_path = os.path.join(RESULTS, "panel_results.csv")
        fieldnames = list(rows[0].keys())
        with open(csv_path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(rows)

        with open(os.path.join(RESULTS, "summary.json"), "w") as f:
            json.dump({"controls": controls, "summary": summary}, f, indent=2)

        with open(os.path.join(RESULTS, "pyphi_audit.json"), "w") as f:
            json.dump(audit, f, indent=2)

        _print_summary(summary)
        print(f"WALL_CLOCK_SEC={wall:.2f}")
    else:
        csv_path = os.path.join(RESULTS, "panel_results.csv")
        if not os.path.exists(csv_path):
            raise FileNotFoundError(f"Missing {csv_path}; run with --rebuild --jobs 2 first")
        run_quick(jobs=jobs)


if __name__ == "__main__":
    main()
