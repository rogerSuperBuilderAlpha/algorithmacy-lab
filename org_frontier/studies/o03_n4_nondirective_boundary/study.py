"""O03 n=4 construct boundary: exact IIT-4.0 PyPhi test across two 4-node organizational architectures.

Tests whether the Wave 1 (n=3) construct boundary between exact IIT-4.0 algorithmacy
(whole-system Phi_MIP > 1e-9 and full 4-node core in top_ties) and directive algorithmic
management persists at n = 4 across:
  - Architecture A: 3 parties + 1 platform (P1, P2, P3, S) — 152 systems across 6 families
    (A-D3, A-D2, A-D1, A-ND-Auto, A-ND-Peer, A-ND-Cycle)
  - Architecture B: 2 parties + 2 coupled mediators (W, S1, S2, C) — 124 systems across 4 families
    (B-Dir-Facing, B-Dir-Broadcast, B-ND-Auto, B-ND-Peer)

Run full study:
    /workspace/obgs-venv/bin/python -m org_frontier.studies.o03_n4_nondirective_boundary.study --jobs 2
Run fast deterministic CI check:
    /workspace/obgs-venv/bin/python -m org_frontier.studies.o03_n4_nondirective_boundary.study --quick --jobs 2
"""

from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import os
import sys
import time
import warnings
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import exceptions, new_big_phi

from foundations.proxy_audit.exact_phi import reachable_states
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules
from org_frontier.classifier.validate import factoring_control, irreducible_control

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

LABELS_A = ("P1", "P2", "P3", "S")
LABELS_B = ("W", "S1", "S2", "C")
LABELS_N3 = ("W", "S", "C")
TIE_TOL = 1e-9

# ---------------------------------------------------------------------------
# Canonical Boolean rule batteries
# ---------------------------------------------------------------------------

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
    ("XOR3", "symmetric_parity", _f3_xor3),
    ("XNOR3", "symmetric_parity", _f3_xnor3),
    ("VETO_12_NOT3", "asymmetric_joint", _f3_veto_12_not3),
    ("WEIGHTED_211_Q2", "asymmetric_joint", _f3_weighted_211_q2),
]

F3_BY_NAME: Dict[str, Tuple[str, Callable[[int, int, int], int]]] = {
    name: (kind, fn) for name, kind, fn in F3_SPECS
}

JOINT3_NAMES: List[str] = [
    name for name, kind, _ in F3_SPECS
    if kind not in ("constant", "unilateral", "pairwise")
]
assert len(JOINT3_NAMES) == 8

def _g2_and(a: int, b: int) -> int: return a & b
def _g2_or(a: int, b: int) -> int: return a | b
def _g2_nand(a: int, b: int) -> int: return 1 - (a & b)
def _g2_xor(a: int, b: int) -> int: return a ^ b
def _g2_xnor(a: int, b: int) -> int: return 1 - (a ^ b)
def _g2_a_and_not_b(a: int, b: int) -> int: return a & (1 - b)

G2_SPECS: List[Tuple[str, Callable[[int, int], int]]] = [
    ("AND", _g2_and),
    ("OR", _g2_or),
    ("NAND", _g2_nand),
    ("XOR", _g2_xor),
    ("XNOR", _g2_xnor),
    ("A_AND_NOT_B", _g2_a_and_not_b),
]
G2_BY_NAME: Dict[str, Callable[[int, int], int]] = dict(G2_SPECS)
G2_NAMES: List[str] = [name for name, _ in G2_SPECS]
G2_SUBSET: List[str] = ["AND", "OR", "XOR", "A_AND_NOT_B"]


# ---------------------------------------------------------------------------
# System specification builder (serializable descriptors for multiprocessing)
# ---------------------------------------------------------------------------

def build_system_specs(quick: bool = False) -> List[Dict[str, Any]]:
    """Build deterministic list of system specs for Architecture A and Architecture B."""
    specs: List[Dict[str, Any]] = []

    if quick:
        # Fast deterministic slice covering all 10 families (14 systems, ~15-20s)
        for fname in ["CONST_0", "AND3", "MAJ3"]:
            specs.append({"id": f"A-D3:{fname}", "arch": "A", "family": "A-D3", "params": {"f": fname}})
        specs.append({"id": "A-D2:XOR3:g=XOR", "arch": "A", "family": "A-D2", "params": {"f": "XOR3", "g": "XOR"}})
        specs.append({"id": "A-D1:XOR3:g=XOR", "arch": "A", "family": "A-D1", "params": {"f": "XOR3", "g": "XOR"}})
        specs.append({"id": "A-ND-Auto:AND3:g=AND", "arch": "A", "family": "A-ND-Auto", "params": {"f": "AND3", "g": "AND"}})
        specs.append({"id": "A-ND-Peer:AND3:g=XOR", "arch": "A", "family": "A-ND-Peer", "params": {"f": "AND3", "g": "XOR"}})
        specs.append({"id": "A-ND-Cycle-Pure:neg=0", "arch": "A", "family": "A-ND-Cycle-Pure", "params": {"n_neg": 0}})
        specs.append({"id": "A-ND-Cycle-Joint:AND3", "arch": "A", "family": "A-ND-Cycle-Joint", "params": {"f": "AND3"}})
        specs.append({"id": "B-Dir-Facing:AND:AND", "arch": "B", "family": "B-Dir-Facing", "params": {"f1": "AND", "f2": "AND"}})
        specs.append({"id": "B-Dir-Facing:AND:A_AND_NOT_B", "arch": "B", "family": "B-Dir-Facing", "params": {"f1": "AND", "f2": "A_AND_NOT_B"}})
        specs.append({"id": "B-Dir-Broadcast:AND:AND", "arch": "B", "family": "B-Dir-Broadcast", "params": {"f1": "AND", "f2": "AND"}})
        specs.append({"id": "B-ND-Auto:f=AND:g=AND", "arch": "B", "family": "B-ND-Auto", "params": {"f": "AND", "g": "AND"}})
        specs.append({"id": "B-ND-Peer:f=XOR:g=XOR", "arch": "B", "family": "B-ND-Peer", "params": {"f": "XOR", "g": "XOR"}})
        return specs

    # --- Architecture A (152 systems) ---
    # 1. A-D3 (12 systems)
    for fname, _, _ in F3_SPECS:
        specs.append({"id": f"A-D3:{fname}", "arch": "A", "family": "A-D3", "params": {"f": fname}})

    # 2. A-D2 (16 systems)
    for fname in JOINT3_NAMES:
        for gname in ("AND", "XOR"):
            specs.append({"id": f"A-D2:{fname}:g={gname}", "arch": "A", "family": "A-D2", "params": {"f": fname, "g": gname}})

    # 3. A-D1 (16 systems)
    for fname in JOINT3_NAMES:
        for gname in ("AND", "XOR"):
            specs.append({"id": f"A-D1:{fname}:g={gname}", "arch": "A", "family": "A-D1", "params": {"f": fname, "g": gname}})

    # 4. A-ND-Auto (48 systems)
    for fname in JOINT3_NAMES:
        for gname in G2_NAMES:
            specs.append({"id": f"A-ND-Auto:{fname}:g={gname}", "arch": "A", "family": "A-ND-Auto", "params": {"f": fname, "g": gname}})

    # 5. A-ND-Peer (48 systems)
    for fname in JOINT3_NAMES:
        for gname in G2_NAMES:
            specs.append({"id": f"A-ND-Peer:{fname}:g={gname}", "arch": "A", "family": "A-ND-Peer", "params": {"f": fname, "g": gname}})

    # 6. A-ND-Cycle (4 pure + 8 joint = 12 systems)
    for n_neg in range(4):
        specs.append({"id": f"A-ND-Cycle-Pure:neg={n_neg}", "arch": "A", "family": "A-ND-Cycle-Pure", "params": {"n_neg": n_neg}})
    for fname in JOINT3_NAMES:
        specs.append({"id": f"A-ND-Cycle-Joint:{fname}", "arch": "A", "family": "A-ND-Cycle-Joint", "params": {"f": fname}})

    # --- Architecture B (124 systems) ---
    # 7. B-Dir-Facing (36 systems)
    for f1 in G2_NAMES:
        for f2 in G2_NAMES:
            specs.append({"id": f"B-Dir-Facing:{f1}:{f2}", "arch": "B", "family": "B-Dir-Facing", "params": {"f1": f1, "f2": f2}})

    # 8. B-Dir-Broadcast (16 systems)
    for f1 in G2_SUBSET:
        for f2 in G2_SUBSET:
            specs.append({"id": f"B-Dir-Broadcast:{f1}:{f2}", "arch": "B", "family": "B-Dir-Broadcast", "params": {"f1": f1, "f2": f2}})

    # 9. B-ND-Auto (36 systems)
    for fname in G2_NAMES:
        for gname in G2_NAMES:
            specs.append({"id": f"B-ND-Auto:f={fname}:g={gname}", "arch": "B", "family": "B-ND-Auto", "params": {"f": fname, "g": gname}})

    # 10. B-ND-Peer (36 systems)
    for fname in G2_NAMES:
        for gname in G2_NAMES:
            specs.append({"id": f"B-ND-Peer:f={fname}:g={gname}", "arch": "B", "family": "B-ND-Peer", "params": {"f": fname, "g": gname}})

    assert len(specs) == 276, f"Expected 276 systems, got {len(specs)}"
    return specs


def rules_from_spec(spec: Dict[str, Any]) -> Tuple[Tuple[str, ...], List[Callable]]:
    """Construct (labels, rules) for a system spec. Each rule takes state tuple x."""
    fam = spec["family"]
    p = spec["params"]

    if fam == "A-D3":
        _, f = F3_BY_NAME[p["f"]]
        return LABELS_A, [
            lambda x: x[3],
            lambda x: x[3],
            lambda x: x[3],
            lambda x, _f=f: _f(x[0], x[1], x[2]),
        ]
    if fam == "A-D2":
        _, f = F3_BY_NAME[p["f"]]
        g = G2_BY_NAME[p["g"]]
        return LABELS_A, [
            lambda x: x[3],
            lambda x: x[3],
            lambda x, _g=g: _g(x[2], x[3]),
            lambda x, _f=f: _f(x[0], x[1], x[2]),
        ]
    if fam == "A-D1":
        _, f = F3_BY_NAME[p["f"]]
        g = G2_BY_NAME[p["g"]]
        return LABELS_A, [
            lambda x: x[3],
            lambda x, _g=g: _g(x[1], x[3]),
            lambda x, _g=g: _g(x[2], x[3]),
            lambda x, _f=f: _f(x[0], x[1], x[2]),
        ]
    if fam == "A-ND-Auto":
        _, f = F3_BY_NAME[p["f"]]
        g = G2_BY_NAME[p["g"]]
        return LABELS_A, [
            lambda x, _g=g: _g(x[0], x[3]),
            lambda x, _g=g: _g(x[1], x[3]),
            lambda x, _g=g: _g(x[2], x[3]),
            lambda x, _f=f: _f(x[0], x[1], x[2]),
        ]
    if fam == "A-ND-Peer":
        _, f = F3_BY_NAME[p["f"]]
        g = G2_BY_NAME[p["g"]]
        return LABELS_A, [
            lambda x, _g=g: _g(x[2], x[3]),
            lambda x, _g=g: _g(x[0], x[3]),
            lambda x, _g=g: _g(x[1], x[3]),
            lambda x, _f=f: _f(x[0], x[1], x[2]),
        ]
    if fam == "A-ND-Cycle-Pure":
        n_neg = p["n_neg"]
        flips = [1 if i < n_neg else 0 for i in range(4)]
        return LABELS_A, [
            lambda x, fl=flips[0]: x[1] ^ fl,
            lambda x, fl=flips[1]: x[2] ^ fl,
            lambda x, fl=flips[2]: x[3] ^ fl,
            lambda x, fl=flips[3]: x[0] ^ fl,
        ]
    if fam == "A-ND-Cycle-Joint":
        _, f = F3_BY_NAME[p["f"]]
        return LABELS_A, [
            lambda x: x[1],
            lambda x: x[2],
            lambda x: x[3],
            lambda x, _f=f: _f(x[0], x[1], x[2]),
        ]
    if fam == "B-Dir-Facing":
        f1 = G2_BY_NAME[p["f1"]]
        f2 = G2_BY_NAME[p["f2"]]
        return LABELS_B, [
            lambda x: x[1],
            lambda x, _f1=f1: _f1(x[0], x[2]),
            lambda x, _f2=f2: _f2(x[3], x[1]),
            lambda x: x[2],
        ]
    if fam == "B-Dir-Broadcast":
        f1 = G2_BY_NAME[p["f1"]]
        f2 = G2_BY_NAME[p["f2"]]
        return LABELS_B, [
            lambda x: x[2],
            lambda x, _f1=f1: _f1(x[0], x[2]),
            lambda x, _f2=f2: _f2(x[3], x[1]),
            lambda x: x[2],
        ]
    if fam == "B-ND-Auto":
        f = G2_BY_NAME[p["f"]]
        g = G2_BY_NAME[p["g"]]
        return LABELS_B, [
            lambda x, _g=g: _g(x[0], x[1]),
            lambda x, _f=f: _f(x[0], x[2]),
            lambda x, _f=f: _f(x[3], x[1]),
            lambda x, _g=g: _g(x[3], x[2]),
        ]
    if fam == "B-ND-Peer":
        f = G2_BY_NAME[p["f"]]
        g = G2_BY_NAME[p["g"]]
        return LABELS_B, [
            lambda x, _g=g: _g(x[3], x[1]),
            lambda x, _f=f: _f(x[0], x[2]),
            lambda x, _f=f: _f(x[3], x[1]),
            lambda x, _g=g: _g(x[0], x[2]),
        ]
    raise ValueError(f"Unknown family: {fam}")


# ---------------------------------------------------------------------------
# Exact IIT-4.0 evaluation
# ---------------------------------------------------------------------------

def _init_worker() -> None:
    os.environ["PYPHI_WELCOME_OFF"] = "true"
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False


def evaluate_tpm(
    tpm: np.ndarray,
    cm: np.ndarray,
    labels: Tuple[str, ...],
    system_id: str,
) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    """Evaluate exact IIT-4.0 whole-system Phi and tie-aware maximal complexes over reachable states."""
    t_sys0 = time.perf_counter()
    audit_events: List[Dict[str, Any]] = []
    n = len(labels)
    states = [tuple((int(s) >> i) & 1 for i in range(n)) for s in reachable_states(tpm, n)]
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)

    per_state: List[Dict[str, Any]] = []
    max_whole_phi = -float("inf")
    min_whole_phi = float("inf")
    max_whole_state: Optional[Tuple[int, ...]] = None
    best_core_phi = 0.0
    best_raw_core: Optional[Tuple[str, ...]] = None
    any_full_in_ties = False
    any_state_tie_drops_full = False
    n_tie_states = 0
    n_neg_whole_states = 0

    for state in states:
        t0 = time.perf_counter()
        whole_phi = 0.0
        try:
            sub = pyphi.Subsystem(net, state, range(n))
            sia_whole = new_big_phi.sia(sub)
            whole_phi = float(sia_whole.phi)
        except exceptions.StateUnreachableError as exc:
            audit_events.append({
                "system_id": system_id,
                "state": list(state),
                "kind": "unexpected_unreachable_on_reachable_state",
                "detail": str(exc),
            })
        except Exception as exc:
            audit_events.append({
                "system_id": system_id,
                "state": list(state),
                "kind": f"sia_exception:{type(exc).__name__}",
                "detail": str(exc),
            })

        if whole_phi < -1e-12:
            n_neg_whole_states += 1
            audit_events.append({
                "system_id": system_id,
                "state": list(state),
                "kind": "negative_whole_phi",
                "whole_phi": round(whole_phi, 12),
            })

        raw_mc_nodes: Optional[Tuple[str, ...]] = None
        raw_mc_phi = 0.0
        state_top_ties: List[Tuple[str, ...]] = []
        try:
            irred = list(new_big_phi.irreducible_complexes(net, state))
            if irred:
                raw_mc = max(irred)
                raw_mc_nodes = tuple(labels[i] for i in raw_mc.node_indices)
                raw_mc_phi = float(raw_mc.phi)
                state_top_ties = [
                    tuple(labels[i] for i in s.node_indices)
                    for s in irred
                    if abs(float(s.phi) - raw_mc_phi) <= TIE_TOL
                ]
                # Cross-check whole-system sia vs full-node entry in irreducible_complexes
                full_entries = [s for s in irred if len(s.node_indices) == n]
                if whole_phi > PHI_EPS:
                    if not full_entries:
                        audit_events.append({
                            "system_id": system_id,
                            "state": list(state),
                            "kind": "whole_phi_positive_missing_from_irreducible_complexes",
                            "whole_phi": round(whole_phi, 12),
                        })
                    elif abs(float(full_entries[0].phi) - whole_phi) > 1e-9:
                        audit_events.append({
                            "system_id": system_id,
                            "state": list(state),
                            "kind": "sia_vs_irreducible_complexes_mismatch",
                            "whole_phi": round(whole_phi, 12),
                            "ic_phi": round(float(full_entries[0].phi), 12),
                        })
        except Exception as exc:
            audit_events.append({
                "system_id": system_id,
                "state": list(state),
                "kind": f"irreducible_complexes_exception:{type(exc).__name__}",
                "detail": str(exc),
            })

        if len(state_top_ties) > 1:
            n_tie_states += 1
            if labels in state_top_ties and raw_mc_nodes != labels:
                any_state_tie_drops_full = True

        if labels in state_top_ties and raw_mc_phi > PHI_EPS:
            any_full_in_ties = True

        if whole_phi > max_whole_phi:
            max_whole_phi = whole_phi
            max_whole_state = state
        if whole_phi < min_whole_phi:
            min_whole_phi = whole_phi
        if raw_mc_nodes is not None and raw_mc_phi > best_core_phi + TIE_TOL:
            best_core_phi = raw_mc_phi
            best_raw_core = raw_mc_nodes

        per_state.append({
            "state": list(state),
            "whole_phi": round(whole_phi, 12),
            "raw_mc_nodes": list(raw_mc_nodes) if raw_mc_nodes is not None else None,
            "raw_mc_phi": round(raw_mc_phi, 12),
            "top_ties": [list(t) for t in state_top_ties],
            "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        })

    if max_whole_phi == -float("inf"):
        max_whole_phi = 0.0
    if min_whole_phi == float("inf"):
        min_whole_phi = 0.0

    # Aggregate best_top_ties across all reachable states hitting best_core_phi
    best_top_ties_set: List[Tuple[str, ...]] = []
    if best_core_phi > PHI_EPS:
        for ps in per_state:
            if abs(ps["raw_mc_phi"] - best_core_phi) <= TIE_TOL:
                for t in ps["top_ties"]:
                    tt = tuple(t)
                    if tt not in best_top_ties_set:
                        best_top_ties_set.append(tt)

    positive_phis = [max(0.0, r["whole_phi"]) for r in per_state]
    mean_whole_phi = float(np.mean(positive_phis)) if positive_phis else 0.0
    n_irred_states = sum(1 for r in per_state if r["whole_phi"] > PHI_EPS)

    full_in_best_top_ties = (max_whole_phi > PHI_EPS) and (labels in best_top_ties_set)
    full_unique_best_core = (max_whole_phi > PHI_EPS) and (best_top_ties_set == [labels])
    raw_mc_is_full = (max_whole_phi > PHI_EPS) and (best_raw_core == labels) and (best_core_phi > PHI_EPS)

    s1s2_in_best_top_ties = (max_whole_phi > PHI_EPS) and (("S1", "S2") in best_top_ties_set)
    s1s2_strict_capture = s1s2_in_best_top_ties and (labels not in best_top_ties_set)

    elapsed_ms = round((time.perf_counter() - t_sys0) * 1000.0, 2)

    rec = {
        "n_reachable": len(per_state),
        "n_irreducible_states": n_irred_states,
        "max_whole_phi": round(max_whole_phi, 12),
        "min_whole_phi": round(min_whole_phi, 12),
        "mean_whole_phi": round(mean_whole_phi, 12),
        "max_whole_state": list(max_whole_state) if max_whole_state is not None else None,
        "best_core_phi": round(best_core_phi, 12),
        "best_raw_core": list(best_raw_core) if best_raw_core is not None else None,
        "best_top_ties": [list(t) for t in best_top_ties_set],
        "full_in_best_top_ties": full_in_best_top_ties,
        "full_unique_best_core": full_unique_best_core,
        "raw_mc_is_full": raw_mc_is_full,
        "any_full_in_ties": any_full_in_ties,
        "any_state_tie_drops_full": any_state_tie_drops_full,
        "n_tie_states": n_tie_states,
        "n_negative_whole_phi_states": n_neg_whole_states,
        "s1s2_in_best_top_ties": s1s2_in_best_top_ties,
        "s1s2_strict_capture": s1s2_strict_capture,
        "elapsed_ms": elapsed_ms,
        "cm": cm.tolist(),
    }
    return rec, audit_events


def _worker_eval(spec: Dict[str, Any]) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    labels, rules = rules_from_spec(spec)
    tpm = tpm_from_rules(rules)
    cm = cm_from_rules(rules)
    rec, events = evaluate_tpm(tpm, cm, labels, system_id=spec["id"])
    rec["id"] = spec["id"]
    rec["arch"] = spec["arch"]
    rec["family"] = spec["family"]
    rec["params"] = spec["params"]
    return rec, events


# ---------------------------------------------------------------------------
# Controls and targeted PyPhi upstream audit probes
# ---------------------------------------------------------------------------

def run_controls() -> Dict[str, Any]:
    """Run C1 (built-in n=3 classifier controls) and C2 (Wave 1 n=3 anchors)."""
    r_fact = factoring_control()
    r_irred = irreducible_control()
    rec_fact, _ = evaluate_tpm(tpm_from_rules(r_fact), cm_from_rules(r_fact), LABELS_N3, "C1:factoring")
    rec_irred, _ = evaluate_tpm(tpm_from_rules(r_irred), cm_from_rules(r_irred), LABELS_N3, "C1:irreducible")
    c1_fact_ok = (rec_fact["max_whole_phi"] < PHI_EPS) and (not rec_fact["any_full_in_ties"])
    c1_irred_ok = (rec_irred["max_whole_phi"] > PHI_EPS) and rec_irred["any_full_in_ties"]
    c1_pass = bool(c1_fact_ok and c1_irred_ok)

    # C2a: Directive conjunctive hub W'=S, S'=W&C, C'=S -> Phi = 2.0, core {W, S, C}
    rules_dir = [lambda x: x[1], lambda x: x[0] & x[2], lambda x: x[1]]
    rec_dir, _ = evaluate_tpm(tpm_from_rules(rules_dir), cm_from_rules(rules_dir), LABELS_N3, "C2:directive_AND")

    # C2b: Transparent CMC convey W'=C, S'=W, C'=W -> Phi = 0.0
    rules_cmc = [lambda x: x[2], lambda x: x[0], lambda x: x[0]]
    rec_cmc, _ = evaluate_tpm(tpm_from_rules(rules_cmc), cm_from_rules(rules_cmc), LABELS_N3, "C2:transparent_CMC")

    c2_pass = (
        abs(rec_dir["max_whole_phi"] - 2.0) < 1e-9
        and rec_dir["full_in_best_top_ties"]
        and rec_cmc["max_whole_phi"] < PHI_EPS
    )
    return {
        "C1": {
            "pass": c1_pass,
            "factoring_control_passed": c1_fact_ok,
            "irreducible_control_passed": c1_irred_ok,
        },
        "C2": {
            "pass": c2_pass,
            "directive_AND_phi": rec_dir["max_whole_phi"],
            "directive_AND_top_ties": rec_dir["best_top_ties"],
            "transparent_CMC_phi": rec_cmc["max_whole_phi"],
        },
    }


def run_pyphi_upstream_probes(records: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Targeted minimal reproducers for PyPhi upstream issues encountered at n = 4."""
    probes: Dict[str, Any] = {}

    # Probe 1: partitions == "GENERAL" dead-code bug on n=4 A-D3:AND3
    spec_and3 = {"id": "A-D3:AND3", "arch": "A", "family": "A-D3", "params": {"f": "AND3"}}
    labels, rules = rules_from_spec(spec_and3)
    tpm = tpm_from_rules(rules)
    cm = cm_from_rules(rules)
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    state_test = (1, 1, 1, 1)
    sub = pyphi.Subsystem(net, state_test, range(4))
    sia_default = new_big_phi.sia(sub)
    sia_general = new_big_phi.sia(sub, partition_scheme="GENERAL")
    probes["general_partition_scheme_bug_n4"] = {
        "pyphi_location": "pyphi/new_big_phi/__init__.py:350-360",
        "system": "A-D3:AND3",
        "state": list(state_test),
        "default_sia_phi": round(float(sia_default.phi), 12),
        "general_scheme_sia_phi": round(float(sia_general.phi), 12),
        "bug_triggered": (float(sia_default.phi) > PHI_EPS and float(sia_general.phi) <= PHI_EPS),
        "note": "Inside 'if partitions is None:', line 352 checks 'if partitions == GENERAL:' instead of 'if partition_scheme == GENERAL:', leaking the all-zeros no-op cut into shortcircuit_func=is_falsy.",
    }

    # Probe 2: maximal_complex() default=NullPhiStructure() AttributeError on reducible n=4 state
    spec_c0 = {"id": "A-D3:CONST_0", "arch": "A", "family": "A-D3", "params": {"f": "CONST_0"}}
    l0, r0 = rules_from_spec(spec_c0)
    net0 = pyphi.Network(tpm_from_rules(r0), cm=cm_from_rules(r0), node_labels=l0)
    mc_null = new_big_phi.maximal_complex(net0, (0, 0, 0, 0))
    has_node_indices = hasattr(mc_null, "node_indices")
    probes["maximal_complex_null_return_type"] = {
        "pyphi_location": "pyphi/new_big_phi/__init__.py:578-582",
        "system": "A-D3:CONST_0",
        "state": [0, 0, 0, 0],
        "returned_type": type(mc_null).__name__,
        "has_node_indices": has_node_indices,
        "bug_triggered": not has_node_indices,
        "note": "irreducible_complexes() yields SystemIrreducibilityAnalysis objects with .node_indices, but maximal_complex() uses default=NullPhiStructure() which lacks .node_indices.",
    }

    # Probe 3: Silent tie-dropping & node-order dependence in maximal_complex()
    tie_drop_examples = [
        {
            "id": r["id"],
            "family": r["family"],
            "best_core_phi": r["best_core_phi"],
            "best_raw_core": r["best_raw_core"],
            "best_top_ties": r["best_top_ties"],
        }
        for r in records
        if r["any_state_tie_drops_full"]
    ]
    probes["silent_tie_dropping_n4"] = {
        "pyphi_location": "pyphi/new_big_phi/__init__.py:578-582",
        "n_systems_with_any_tie": sum(1 for r in records if r["n_tie_states"] > 0),
        "n_systems_where_raw_mc_drops_full_core": len(tie_drop_examples),
        "sample_examples": tie_drop_examples[:10],
    }

    # Probe 4: Runtime distribution & slowest systems (cache-clearing / non-strong subset overhead)
    sorted_by_time = sorted(records, key=lambda r: r["elapsed_ms"], reverse=True)
    probes["runtime_outliers"] = {
        "total_systems": len(records),
        "median_ms": round(float(np.median([r["elapsed_ms"] for r in records])), 2) if records else 0.0,
        "p95_ms": round(float(np.percentile([r["elapsed_ms"] for r in records], 95)), 2) if records else 0.0,
        "top_5_slowest": [
            {
                "id": r["id"],
                "n_reachable": r["n_reachable"],
                "max_whole_phi": r["max_whole_phi"],
                "elapsed_ms": r["elapsed_ms"],
            }
            for r in sorted_by_time[:5]
        ],
    }

    return probes


# ---------------------------------------------------------------------------
# Hypothesis evaluation & summary
# ---------------------------------------------------------------------------

def evaluate_hypotheses(records: List[Dict[str, Any]]) -> Dict[str, Any]:
    by_fam: Dict[str, List[Dict[str, Any]]] = {}
    for r in records:
        by_fam.setdefault(r["family"], []).append(r)

    # H1: A-D3 collapse >= 6/12 and positive <= 6/12
    ad3 = by_fam.get("A-D3", [])
    ad3_zero = sum(1 for r in ad3 if r["max_whole_phi"] <= PHI_EPS)
    ad3_pos = sum(1 for r in ad3 if r["max_whole_phi"] > PHI_EPS)
    h1_pass = (ad3_zero >= 6) and (ad3_pos <= 6)

    # H2: A-D2 >= 4/16 and A-D1 >= 4/16 with full_in_best_top_ties
    ad2 = by_fam.get("A-D2", [])
    ad1 = by_fam.get("A-D1", [])
    ad2_full = sum(1 for r in ad2 if r["full_in_best_top_ties"])
    ad1_full = sum(1 for r in ad1 if r["full_in_best_top_ties"])
    h2_pass = (ad2_full >= 4) and (ad1_full >= 4)

    # H3: A-ND-Auto >= 8/48 with full_in_best_top_ties
    and_auto = by_fam.get("A-ND-Auto", [])
    and_auto_full = sum(1 for r in and_auto if r["full_in_best_top_ties"])
    h3_pass = and_auto_full >= 8

    # H4: A-ND-Peer >= 24/48 whole_phi > 0, and < 50% of those have full_unique_best_core
    and_peer = by_fam.get("A-ND-Peer", [])
    and_peer_pos = sum(1 for r in and_peer if r["max_whole_phi"] > PHI_EPS)
    and_peer_uniq = sum(1 for r in and_peer if r["full_unique_best_core"])
    h4_frac = (and_peer_uniq / and_peer_pos) if and_peer_pos > 0 else 0.0
    h4_pass = (and_peer_pos >= 24) and (h4_frac < 0.50)

    # H5: Arch B {S1, S2} strict capture >= 15% of Arch B whole_phi > 0 systems
    arch_b = [r for r in records if r["arch"] == "B"]
    arch_b_pos = [r for r in arch_b if r["max_whole_phi"] > PHI_EPS]
    arch_b_s1s2_strict = sum(1 for r in arch_b_pos if r["s1s2_strict_capture"])
    arch_b_s1s2_any = sum(1 for r in arch_b_pos if r["s1s2_in_best_top_ties"])
    h5_frac = (arch_b_s1s2_strict / len(arch_b_pos)) if arch_b_pos else 0.0
    h5_pass = h5_frac >= 0.15

    # H6: Arch B ND >= 10 full_in_best_top_ties AND Arch B Dir >= 10 collapse (max_whole_phi == 0)
    b_nd = by_fam.get("B-ND-Auto", []) + by_fam.get("B-ND-Peer", [])
    b_dir = by_fam.get("B-Dir-Facing", []) + by_fam.get("B-Dir-Broadcast", [])
    b_nd_full = sum(1 for r in b_nd if r["full_in_best_top_ties"])
    b_dir_zero = sum(1 for r in b_dir if r["max_whole_phi"] <= PHI_EPS)
    h6_pass = (b_nd_full >= 10) and (b_dir_zero >= 10)

    # H7: >= 10 systems across all 276 where raw maximal_complex drops full core while full core is in top_ties
    n_tie_drop = sum(1 for r in records if r["any_state_tie_drops_full"])
    h7_pass = n_tie_drop >= 10

    return {
        "H1": {"verdict": "SUPPORTED" if h1_pass else "REFUTED", "ad3_zero": ad3_zero, "ad3_pos": ad3_pos, "n": len(ad3)},
        "H2": {"verdict": "SUPPORTED" if h2_pass else "REFUTED", "ad2_full": ad2_full, "ad2_n": len(ad2), "ad1_full": ad1_full, "ad1_n": len(ad1)},
        "H3": {"verdict": "SUPPORTED" if h3_pass else "REFUTED", "and_auto_full": and_auto_full, "n": len(and_auto)},
        "H4": {"verdict": "SUPPORTED" if h4_pass else "REFUTED", "and_peer_pos": and_peer_pos, "and_peer_uniq_full": and_peer_uniq, "uniq_frac": round(h4_frac, 4), "n": len(and_peer)},
        "H5": {"verdict": "SUPPORTED" if h5_pass else "REFUTED", "arch_b_pos": len(arch_b_pos), "s1s2_strict_capture": arch_b_s1s2_strict, "s1s2_in_best_top_ties": arch_b_s1s2_any, "strict_frac": round(h5_frac, 4)},
        "H6": {"verdict": "SUPPORTED" if h6_pass else "REFUTED", "b_nd_full": b_nd_full, "b_nd_n": len(b_nd), "b_dir_zero": b_dir_zero, "b_dir_n": len(b_dir)},
        "H7": {"verdict": "SUPPORTED" if h7_pass else "REFUTED", "n_systems_tie_drops_full": n_tie_drop, "n": len(records)},
    }


def summarize_by_family(records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    order = [
        "A-D3", "A-D2", "A-D1", "A-ND-Auto", "A-ND-Peer", "A-ND-Cycle-Pure", "A-ND-Cycle-Joint",
        "B-Dir-Facing", "B-Dir-Broadcast", "B-ND-Auto", "B-ND-Peer",
    ]
    rows = []
    for fam in order:
        grp = [r for r in records if r["family"] == fam]
        if not grp:
            continue
        rows.append({
            "family": fam,
            "arch": grp[0]["arch"],
            "n": len(grp),
            "pos_whole_phi": sum(1 for r in grp if r["max_whole_phi"] > PHI_EPS),
            "full_in_best_top_ties": sum(1 for r in grp if r["full_in_best_top_ties"]),
            "full_unique_best_core": sum(1 for r in grp if r["full_unique_best_core"]),
            "raw_mc_is_full": sum(1 for r in grp if r["raw_mc_is_full"]),
            "any_state_tie_drops_full": sum(1 for r in grp if r["any_state_tie_drops_full"]),
            "s1s2_strict_capture": sum(1 for r in grp if r["s1s2_strict_capture"]),
            "s1s2_in_best_top_ties": sum(1 for r in grp if r["s1s2_in_best_top_ties"]),
            "max_phi": round(max(r["max_whole_phi"] for r in grp), 6),
        })
    return rows


def run_study(quick: bool = False, jobs: int = 2) -> Tuple[Dict[str, Any], Dict[str, Any], List[str]]:
    t_start = time.perf_counter()
    jobs = max(1, min(2, int(jobs)))
    lines: List[str] = []

    with warnings.catch_warnings(record=True) as caught_warnings:
        warnings.simplefilter("always")
        controls = run_controls()
        specs = build_system_specs(quick=quick)

        if jobs > 1 and len(specs) > 1:
            ctx = mp.get_context("spawn")
            with ctx.Pool(processes=jobs, initializer=_init_worker) as pool:
                out = pool.map(_worker_eval, specs)
        else:
            out = [_worker_eval(s) for s in specs]

        records = [rec for rec, _ in out]
        audit_events = [ev for _, evs in out for ev in evs]
        probes = run_pyphi_upstream_probes(records)

    elapsed_s = round(time.perf_counter() - t_start, 2)
    fam_summary = summarize_by_family(records)
    hypotheses = evaluate_hypotheses(records)

    warning_msgs = sorted({f"{w.category.__name__}: {w.message}" for w in caught_warnings})

    lines.append(f"O03 n=4 construct boundary ({'QUICK' if quick else 'FULL'}, jobs={jobs})")
    lines.append(f"C1={('PASS' if controls['C1']['pass'] else 'FAIL')} C2={('PASS' if controls['C2']['pass'] else 'FAIL')} directive_AND_phi={controls['C2']['directive_AND_phi']:.6f} transparent_CMC_phi={controls['C2']['transparent_CMC_phi']:.6f}")
    lines.append("")
    lines.append(f"{'Family':<18} {'N':>3} {'Phi>0':>5} {'FullTie':>7} {'FullUnq':>7} {'RawMC':>5} {'TieDrop':>7} {'S1S2Cap':>7} {'MaxPhi':>9}")
    for row in fam_summary:
        lines.append(
            f"{row['family']:<18} {row['n']:>3} {row['pos_whole_phi']:>5} "
            f"{row['full_in_best_top_ties']:>7} {row['full_unique_best_core']:>7} "
            f"{row['raw_mc_is_full']:>5} {row['any_state_tie_drops_full']:>7} "
            f"{row['s1s2_strict_capture']:>7} {row['max_phi']:>9.6f}"
        )

    lines.append("")
    if not quick:
        tally = ", ".join(f"{k} {'S' if v['verdict'] == 'SUPPORTED' else 'R'}" for k, v in hypotheses.items())
        lines.append(f"Hypotheses tally: {tally}")
        for k, v in hypotheses.items():
            lines.append(f"  {k}: {v}")
    lines.append(
        f"PyPhi probes: general_bug={probes['general_partition_scheme_bug_n4']['bug_triggered']} "
        f"(default={probes['general_partition_scheme_bug_n4']['default_sia_phi']:.6f}, "
        f"general={probes['general_partition_scheme_bug_n4']['general_scheme_sia_phi']:.6f}) "
        f"null_mc_bug={probes['maximal_complex_null_return_type']['bug_triggered']} "
        f"tie_drops={probes['silent_tie_dropping_n4']['n_systems_where_raw_mc_drops_full_core']}"
    )
    lines.append(f"Elapsed: {elapsed_s:.2f}s | systems={len(records)} | audit_events={len(audit_events)} | warnings={len(warning_msgs)}")

    results_payload = {
        "meta": {
            "study": "o03_n4_nondirective_boundary",
            "mode": "quick" if quick else "full",
            "jobs": jobs,
            "pyphi_commit": "b78d0e342",
            "graphillion_stub": True,
            "n_systems": len(records),
            "elapsed_s": elapsed_s,
        },
        "controls": controls,
        "family_summary": fam_summary,
        "hypotheses": hypotheses,
        "records": records,
    }

    pyphi_audit_payload = {
        "pyphi_commit": "b78d0e342",
        "pyphi_path": pyphi.__file__,
        "graphillion_stub": True,
        "n_systems_evaluated": len(records),
        "n_audit_events": len(audit_events),
        "event_counts_by_kind": {
            k: sum(1 for e in audit_events if e["kind"] == k)
            for k in sorted({e["kind"] for e in audit_events})
        },
        "warnings": warning_msgs,
        "probes": probes,
        "sample_events": audit_events[:50],
    }

    return results_payload, pyphi_audit_payload, lines


def main() -> None:
    parser = argparse.ArgumentParser(description="O03 n=4 construct boundary exact IIT-4.0 study")
    parser.add_argument("--quick", action="store_true", help="Run fast deterministic CI slice")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    parser.add_argument("--write", action="store_true", help="Write results JSON and run_output.txt")
    args = parser.parse_args()

    results_payload, pyphi_audit_payload, lines = run_study(quick=args.quick, jobs=args.jobs)
    for line in lines:
        print(line)

    if args.write and not args.quick:
        out_dir = os.path.join(os.path.dirname(__file__), "results")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "results.json"), "w", encoding="utf-8") as f:
            json.dump(results_payload, f, indent=2)
        with open(os.path.join(out_dir, "pyphi_audit.json"), "w", encoding="utf-8") as f:
            json.dump(pyphi_audit_payload, f, indent=2)
        with open(os.path.join(out_dir, "run_output.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
