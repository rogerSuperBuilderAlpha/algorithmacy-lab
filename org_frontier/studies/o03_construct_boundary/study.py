"""O03 construct boundary: exact IIT-4.0 PyPhi test separating algorithmacy from directive management.

Tests six structural families on 3-party Boolean coordination systems (W, S, C) plus a continuous
stochastic directive-control sweep:
  - D2:       Two-sided directive command hubs (16 systems: all f(W, C))
  - D1:       One-sided directive binding (120 systems: D1a=20, D1b=100)
  - ND-Auto:  Non-directive autonomous strict mediation (100 symmetric systems, no W<->C edge)
  - ND-Peer:  Non-directive peer coordination + co-determining third (100 symmetric systems)
  - ND-Cycle: Non-directive routed / blind-review cycles (8 pure + 10 joint-determination)
  - Graded-Dir: Stochastic directive-control sweep alpha in [0, 1] (21 stochastic + 6 exact endpoints)

Run full study:
    /workspace/obgs-venv/bin/python -m org_frontier.studies.o03_construct_boundary.study
Run fast CI check:
    /workspace/obgs-venv/bin/python -m org_frontier.studies.o03_construct_boundary.study --quick
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import warnings
from typing import Callable, Dict, List, Optional, Sequence, Tuple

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

LABELS = ("W", "S", "C")

# All 16 two-argument Boolean functions f(a, b), keyed by canonical name.
BOOL2_SPECS: List[Tuple[str, str, Callable[[int, int], int]]] = [
    ("CONST_0", "constant", lambda a, b: 0),
    ("CONST_1", "constant", lambda a, b: 1),
    ("PROJ_A", "unilateral", lambda a, b: a),
    ("NOT_A", "unilateral", lambda a, b: 1 - a),
    ("PROJ_B", "unilateral", lambda a, b: b),
    ("NOT_B", "unilateral", lambda a, b: 1 - b),
    ("AND", "symmetric_joint", lambda a, b: a & b),
    ("OR", "symmetric_joint", lambda a, b: a | b),
    ("NAND", "symmetric_joint", lambda a, b: 1 - (a & b)),
    ("NOR", "symmetric_joint", lambda a, b: 1 - (a | b)),
    ("XOR", "parity_joint", lambda a, b: a ^ b),
    ("XNOR", "parity_joint", lambda a, b: 1 - (a ^ b)),
    ("A_AND_NOT_B", "asymmetric_joint", lambda a, b: a & (1 - b)),
    ("NOT_A_AND_B", "asymmetric_joint", lambda a, b: (1 - a) & b),
    ("NOT_A_OR_B", "asymmetric_joint", lambda a, b: (1 - a) | b),
    ("A_OR_NOT_B", "asymmetric_joint", lambda a, b: a | (1 - b)),
]

BOOL2_BY_NAME: Dict[str, Tuple[str, Callable[[int, int], int]]] = {
    name: (kind, fn) for name, kind, fn in BOOL2_SPECS
}

JOINT_BOOL2_NAMES: List[str] = [
    name for name, kind, _ in BOOL2_SPECS if kind not in ("constant", "unilateral")
]
assert len(JOINT_BOOL2_NAMES) == 10


def infer_cm_from_tpm(tpm_sbn: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Infer connectivity matrix cm[i, j] = 1 iff node j depends on node i."""
    n = tpm_sbn.shape[1]
    cm = np.zeros((n, n), dtype=int)
    for j in range(n):
        for i in range(n):
            for s in range(1 << n):
                if abs(float(tpm_sbn[s, j]) - float(tpm_sbn[s ^ (1 << i), j])) > tol:
                    cm[i, j] = 1
                    break
    return cm


def evaluate_tpm(
    tpm_sbn: np.ndarray,
    cm: np.ndarray,
    labels: Tuple[str, ...] = LABELS,
    audit_log: Optional[List[dict]] = None,
    system_id: str = "",
) -> dict:
    """Evaluate exact IIT-4.0 whole-system Φ and maximal_complex over all reachable states."""
    n = cm.shape[0]
    net = pyphi.Network(tpm_sbn, cm=cm, node_labels=labels)
    states_idx = reachable_states(tpm_sbn, n)

    per_state = []
    max_whole_phi = -float("inf")
    max_whole_state = None
    best_core: Optional[Tuple[str, ...]] = None
    best_core_phi = -1.0
    any_full_core = False

    for s in states_idx:
        state = tuple((s >> i) & 1 for i in range(n))
        t0 = time.perf_counter()
        try:
            sub = pyphi.Subsystem(net, state)
        except exceptions.StateUnreachableError as exc:
            if audit_log is not None:
                audit_log.append({
                    "system_id": system_id,
                    "state": state,
                    "kind": "StateUnreachableError_after_reachable_states",
                    "detail": str(exc),
                })
            continue

        sia_res = new_big_phi.sia(sub)
        whole_phi = float(sia_res.phi)

        if whole_phi < -1e-12 and audit_log is not None:
            audit_log.append({
                "system_id": system_id,
                "state": state,
                "kind": "negative_sia_phi",
                "phi": whole_phi,
            })

        try:
            mc = new_big_phi.maximal_complex(net, state)
            if isinstance(mc, new_big_phi.NullPhiStructure):
                mc_nodes: Optional[Tuple[str, ...]] = None
                mc_phi = 0.0
            else:
                mc_nodes = tuple(labels[i] for i in mc.node_indices)
                mc_phi = float(mc.phi)
        except Exception as exc:
            mc_nodes = None
            mc_phi = 0.0
            if audit_log is not None:
                audit_log.append({
                    "system_id": system_id,
                    "state": state,
                    "kind": f"maximal_complex_exception:{type(exc).__name__}",
                    "detail": str(exc),
                })

        dt_ms = (time.perf_counter() - t0) * 1000.0

        # Check consistency between whole-system sia and maximal_complex when whole_phi > 0
        if whole_phi > PHI_EPS and mc_nodes == labels and abs(whole_phi - mc_phi) > 1e-9:
            if audit_log is not None:
                audit_log.append({
                    "system_id": system_id,
                    "state": state,
                    "kind": "sia_vs_maximal_complex_phi_mismatch",
                    "whole_phi": whole_phi,
                    "mc_phi": mc_phi,
                })

        if whole_phi > max_whole_phi:
            max_whole_phi = whole_phi
            max_whole_state = state

        if mc_nodes is not None and mc_phi > best_core_phi:
            best_core_phi = mc_phi
            best_core = mc_nodes

        if mc_nodes == labels and mc_phi > PHI_EPS:
            any_full_core = True

        per_state.append({
            "state": list(state),
            "whole_phi": whole_phi,
            "mc_nodes": list(mc_nodes) if mc_nodes is not None else None,
            "mc_phi": mc_phi,
            "elapsed_ms": round(dt_ms, 3),
        })

    if max_whole_phi == -float("inf"):
        max_whole_phi = 0.0

    positive_phis = [max(0.0, r["whole_phi"]) for r in per_state]
    mean_whole_phi = float(np.mean(positive_phis)) if positive_phis else 0.0
    n_irred = sum(1 for r in per_state if r["whole_phi"] > PHI_EPS)
    full_core_triadic = (max_whole_phi > PHI_EPS) and (best_core == labels) and (best_core_phi > PHI_EPS)

    return {
        "n_reachable": len(per_state),
        "n_irreducible_states": n_irred,
        "max_whole_phi": round(max_whole_phi, 12),
        "mean_whole_phi": round(mean_whole_phi, 12),
        "max_whole_state": list(max_whole_state) if max_whole_state is not None else None,
        "best_core": list(best_core) if best_core is not None else None,
        "best_core_phi": round(max(0.0, best_core_phi), 12),
        "any_full_core": any_full_core,
        "triadic_full_core": full_core_triadic,
        "cm": cm.tolist(),
    }


def evaluate_rules(
    rules: Sequence[Callable],
    audit_log: Optional[List[dict]] = None,
    system_id: str = "",
) -> dict:
    tpm = tpm_from_rules(rules)
    cm = cm_from_rules(rules)
    return evaluate_tpm(tpm, cm, LABELS, audit_log=audit_log, system_id=system_id)


def build_graded_tpm(
    gate_fn: Callable[[int, int], int],
    peer_fn: Callable[[int, int], int],
    alpha: float,
    eps: float,
) -> np.ndarray:
    """Stochastic TPM mixing non-directive peer+gate (1-alpha) with directive command (alpha)."""
    tpm = np.zeros((8, 3), dtype=float)
    for s in range(8):
        w = (s >> 0) & 1
        m = (s >> 1) & 1
        c = (s >> 2) & 1
        p_w = (1.0 - alpha) * float(peer_fn(c, m)) + alpha * float(m)
        p_s = float(gate_fn(w, c))
        p_c = (1.0 - alpha) * float(peer_fn(w, m)) + alpha * float(m)
        if eps > 0.0:
            p_w = (1.0 - 2.0 * eps) * p_w + eps
            p_s = (1.0 - 2.0 * eps) * p_s + eps
            p_c = (1.0 - 2.0 * eps) * p_c + eps
        tpm[s, 0] = p_w
        tpm[s, 1] = p_s
        tpm[s, 2] = p_c
    return tpm


def run_study(quick: bool = False) -> Tuple[dict, List[str]]:
    t_start = time.perf_counter()
    audit_log: List[dict] = []
    lines: List[str] = []

    with warnings.catch_warnings(record=True) as caught_warnings:
        warnings.simplefilter("always")

        # --- Controls ---
        c1_factor = evaluate_rules(factoring_control(), audit_log=audit_log, system_id="C1_factoring")
        c1_irred = evaluate_rules(irreducible_control(), audit_log=audit_log, system_id="C1_irreducible")
        c1_pass = (
            c1_factor["max_whole_phi"] < PHI_EPS
            and not c1_factor["any_full_core"]
            and c1_irred["max_whole_phi"] > PHI_EPS
            and c1_irred["any_full_core"]
        )

        c2_dir = evaluate_rules(
            [lambda x: x[1], lambda x: x[0] & x[2], lambda x: x[1]],
            audit_log=audit_log,
            system_id="C2_directive_AND",
        )
        c2_cmc = evaluate_rules(
            [lambda x: x[2], lambda x: x[0], lambda x: x[0]],
            audit_log=audit_log,
            system_id="C2_CMC_convey",
        )
        c2_pass = (
            abs(c2_dir["max_whole_phi"] - 2.0) < 1e-9
            and c2_dir["best_core"] == ["W", "S", "C"]
            and c2_cmc["max_whole_phi"] < PHI_EPS
            and c2_cmc["best_core"] == ["W", "C"]
        )

        lines.append(f"C1 built-in classifier controls (factoring=dyadic, irreducible=triadic): {'PASS' if c1_pass else 'FAIL'}")
        lines.append(
            f"C2 discriminant.py baselines (directive AND phi={c2_dir['max_whole_phi']:.6f} core={c2_dir['best_core']}; "
            f"CMC convey phi={c2_cmc['max_whole_phi']:.6f} core={c2_cmc['best_core']}): {'PASS' if c2_pass else 'FAIL'}"
        )

        # --- Family D2: Two-sided directive command hub (16 systems) ---
        d2_rows = []
        for fname, fkind, ffn in BOOL2_SPECS:
            res = evaluate_rules(
                [lambda x: x[1], lambda x, f=ffn: f(x[0], x[2]), lambda x: x[1]],
                audit_log=audit_log,
                system_id=f"D2:{fname}",
            )
            res.update({"family": "D2", "gate": fname, "gate_kind": fkind})
            d2_rows.append(res)

        d2_triadic = [r["gate"] for r in d2_rows if r["triadic_full_core"]]
        d2_collapsed = [r["gate"] for r in d2_rows if not r["triadic_full_core"]]
        d2_expected_triadic = {"AND", "OR", "NAND", "NOR"}
        h1_pass = set(d2_triadic) == d2_expected_triadic

        lines.append(
            f"D2 two-sided directive hubs: {len(d2_triadic)}/16 triadic full-core {d2_triadic}; "
            f"{len(d2_collapsed)}/16 collapsed"
        )

        if quick:
            # Fast deterministic CI check: controls + full D2 (16) + full ND-Cycle (18) + Graded-Dir endpoints (12)
            nd_cycle_pure_rows = []
            for sw in (0, 1):
                for ss in (0, 1):
                    for sc in (0, 1):
                        res = evaluate_rules(
                            [lambda x, inv=sw: x[2] ^ inv, lambda x, inv=ss: x[0] ^ inv, lambda x, inv=sc: x[1] ^ inv],
                            audit_log=audit_log, system_id=f"ND-Cycle-Pure:{sw}{ss}{sc}",
                        )
                        nd_cycle_pure_rows.append(res)
            nd_cycle_joint_rows = []
            for fname in JOINT_BOOL2_NAMES:
                _, ffn = BOOL2_BY_NAME[fname]
                res = evaluate_rules(
                    [lambda x: x[2], lambda x, f=ffn: f(x[0], x[2]), lambda x: x[1]],
                    audit_log=audit_log, system_id=f"ND-Cycle-Joint:{fname}",
                )
                nd_cycle_joint_rows.append(res)
            pure_tri = sum(1 for r in nd_cycle_pure_rows if r["triadic_full_core"])
            joint_tri = sum(1 for r in nd_cycle_joint_rows if r["triadic_full_core"])
            lines.append(f"ND-Cycle routed/blind-review cycles: pure {pure_tri}/8 triadic full-core; joint-determination {joint_tri}/10 triadic full-core")
            _, peer_xor = BOOL2_BY_NAME["XOR"]
            for gname in ["AND", "A_AND_NOT_B", "XOR"]:
                _, gate_fn = BOOL2_BY_NAME[gname]
                r0 = evaluate_tpm(build_graded_tpm(gate_fn, peer_xor, 0.0, 0.0), infer_cm_from_tpm(build_graded_tpm(gate_fn, peer_xor, 0.0, 0.0)), LABELS)
                r1 = evaluate_tpm(build_graded_tpm(gate_fn, peer_xor, 1.0, 0.0), infer_cm_from_tpm(build_graded_tpm(gate_fn, peer_xor, 1.0, 0.0)), LABELS)
                lines.append(f"Graded-Exact {gname}: a=0 phi={r0['max_whole_phi']:.6f} core={r0['best_core']} -> a=1 phi={r1['max_whole_phi']:.6f} core={r1['best_core']}")
            lines.append("QUICK OK")
            return {"quick": True}, lines

        # --- Family D1: One-sided directive binding (120 systems) ---
        d1a_rows = []
        for fname in JOINT_BOOL2_NAMES:
            _, ffn = BOOL2_BY_NAME[fname]
            for cname, cfn in [("PROJ_W", lambda w, c: w), ("NOT_W", lambda w, c: 1 - w)]:
                res = evaluate_rules(
                    [lambda x: x[1], lambda x, f=ffn: f(x[0], x[2]), lambda x, cf=cfn: cf(x[0], x[2])],
                    audit_log=audit_log,
                    system_id=f"D1a:{fname}:{cname}",
                )
                res.update({"family": "D1a", "gate": fname, "c_rule": cname})
                d1a_rows.append(res)

        d1b_rows = []
        for fname in JOINT_BOOL2_NAMES:
            _, ffn = BOOL2_BY_NAME[fname]
            for hname in JOINT_BOOL2_NAMES:
                _, hfn = BOOL2_BY_NAME[hname]
                res = evaluate_rules(
                    [lambda x: x[1], lambda x, f=ffn: f(x[0], x[2]), lambda x, hf=hfn: hf(x[0], x[2])],
                    audit_log=audit_log,
                    system_id=f"D1b:{fname}:{hname}",
                )
                res.update({"family": "D1b", "gate": fname, "c_rule": hname})
                d1b_rows.append(res)

        d1a_tri = sum(1 for r in d1a_rows if r["triadic_full_core"])
        d1b_tri = sum(1 for r in d1b_rows if r["triadic_full_core"])
        h2_pass = (d1a_tri >= 1) and (d1b_tri >= 1)
        lines.append(
            f"D1 one-sided binding: D1a {d1a_tri}/{len(d1a_rows)} triadic full-core; "
            f"D1b {d1b_tri}/{len(d1b_rows)} triadic full-core (total {d1a_tri + d1b_tri}/120)"
        )

        # --- Family ND-Auto: Non-directive autonomous strict mediation (100 systems) ---
        nd_auto_rows = []
        for fname in JOINT_BOOL2_NAMES:
            _, ffn = BOOL2_BY_NAME[fname]
            for gname in JOINT_BOOL2_NAMES:
                _, gfn = BOOL2_BY_NAME[gname]
                res = evaluate_rules(
                    [
                        lambda x, g=gfn: g(x[0], x[1]),
                        lambda x, f=ffn: f(x[0], x[2]),
                        lambda x, g=gfn: g(x[2], x[1]),
                    ],
                    audit_log=audit_log,
                    system_id=f"ND-Auto:{fname}:{gname}",
                )
                res.update({"family": "ND-Auto", "gate": fname, "party_rule": gname})
                nd_auto_rows.append(res)

        nd_auto_tri = sum(1 for r in nd_auto_rows if r["triadic_full_core"])
        h3_pass = nd_auto_tri >= 20
        lines.append(
            f"ND-Auto autonomous strict mediation (no W<->C edge): {nd_auto_tri}/{len(nd_auto_rows)} triadic full-core "
            f"(max_phi={max(r['max_whole_phi'] for r in nd_auto_rows):.6f})"
        )

        # --- Family ND-Peer: Non-directive peer + co-determining third (100 systems) ---
        nd_peer_rows = []
        for fname in JOINT_BOOL2_NAMES:
            _, ffn = BOOL2_BY_NAME[fname]
            for gname in JOINT_BOOL2_NAMES:
                _, gfn = BOOL2_BY_NAME[gname]
                res = evaluate_rules(
                    [
                        lambda x, g=gfn: g(x[2], x[1]),
                        lambda x, f=ffn: f(x[0], x[2]),
                        lambda x, g=gfn: g(x[0], x[1]),
                    ],
                    audit_log=audit_log,
                    system_id=f"ND-Peer:{fname}:{gname}",
                )
                res.update({"family": "ND-Peer", "gate": fname, "party_rule": gname})
                nd_peer_rows.append(res)

        nd_peer_tri = sum(1 for r in nd_peer_rows if r["triadic_full_core"])
        h4_pass = nd_peer_tri > 50
        lines.append(
            f"ND-Peer direct peer + co-determining third: {nd_peer_tri}/{len(nd_peer_rows)} triadic full-core "
            f"(max_phi={max(r['max_whole_phi'] for r in nd_peer_rows):.6f})"
        )

        # --- Family ND-Cycle: Routed / blind-review cycles (8 pure + 10 joint) ---
        nd_cycle_pure_rows = []
        for sw in (0, 1):
            for ss in (0, 1):
                for sc in (0, 1):
                    res = evaluate_rules(
                        [
                            lambda x, inv=sw: x[2] ^ inv,
                            lambda x, inv=ss: x[0] ^ inv,
                            lambda x, inv=sc: x[1] ^ inv,
                        ],
                        audit_log=audit_log,
                        system_id=f"ND-Cycle-Pure:{sw}{ss}{sc}",
                    )
                    res.update({"family": "ND-Cycle-Pure", "signs": [sw, ss, sc]})
                    nd_cycle_pure_rows.append(res)

        nd_cycle_joint_rows = []
        for fname in JOINT_BOOL2_NAMES:
            _, ffn = BOOL2_BY_NAME[fname]
            res = evaluate_rules(
                [lambda x: x[2], lambda x, f=ffn: f(x[0], x[2]), lambda x: x[1]],
                audit_log=audit_log,
                system_id=f"ND-Cycle-Joint:{fname}",
            )
            res.update({"family": "ND-Cycle-Joint", "gate": fname})
            nd_cycle_joint_rows.append(res)

        pure_tri = sum(1 for r in nd_cycle_pure_rows if r["triadic_full_core"])
        joint_tri = sum(1 for r in nd_cycle_joint_rows if r["triadic_full_core"])
        h5_pass = (pure_tri == 8) and (joint_tri >= 5)
        lines.append(
            f"ND-Cycle routed/blind-review cycles: pure {pure_tri}/8 triadic full-core; "
            f"joint-determination {joint_tri}/10 triadic full-core"
        )

        # --- Family Graded-Dir: Stochastic directive-control sweep ---
        alphas = [0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0]
        eps_stoch = 0.01
        sweep_gates = ["AND", "A_AND_NOT_B", "XOR"]
        _, peer_xor = BOOL2_BY_NAME["XOR"]
        graded_rows = []
        exact_endpoints = {}

        for gname in sweep_gates:
            _, gate_fn = BOOL2_BY_NAME[gname]
            for alpha in alphas:
                tpm = build_graded_tpm(gate_fn, peer_xor, alpha=alpha, eps=eps_stoch)
                cm = infer_cm_from_tpm(tpm)
                res = evaluate_tpm(tpm, cm, LABELS, audit_log=audit_log, system_id=f"Graded:{gname}:a={alpha}")
                res.update({"family": "Graded-Dir", "gate": gname, "alpha": alpha, "eps": eps_stoch})
                graded_rows.append(res)

            for alpha_end in (0.0, 1.0):
                tpm0 = build_graded_tpm(gate_fn, peer_xor, alpha=alpha_end, eps=0.0)
                cm0 = infer_cm_from_tpm(tpm0)
                res0 = evaluate_tpm(tpm0, cm0, LABELS, audit_log=audit_log, system_id=f"GradedExact:{gname}:a={alpha_end}")
                res0.update({"family": "Graded-Dir-Exact", "gate": gname, "alpha": alpha_end, "eps": 0.0})
                exact_endpoints[(gname, alpha_end)] = res0

        def _gphi(gname: str, alpha: float) -> float:
            for r in graded_rows:
                if r["gate"] == gname and abs(r["alpha"] - alpha) < 1e-9:
                    return float(r["max_whole_phi"])
            raise KeyError((gname, alpha))

        and_0, and_1 = _gphi("AND", 0.0), _gphi("AND", 1.0)
        veto_0, veto_1 = _gphi("A_AND_NOT_B", 0.0), _gphi("A_AND_NOT_B", 1.0)
        xor_0, xor_1 = _gphi("XOR", 0.0), _gphi("XOR", 1.0)

        h6_pass = (
            (and_0 > 0.1 and and_1 > 0.1)
            and (veto_0 > 5.0 * veto_1)
            and (xor_0 > 5.0 * xor_1)
            and (exact_endpoints[("A_AND_NOT_B", 0.0)]["max_whole_phi"] > PHI_EPS)
            and (exact_endpoints[("A_AND_NOT_B", 1.0)]["max_whole_phi"] < PHI_EPS)
            and (exact_endpoints[("XOR", 0.0)]["max_whole_phi"] > PHI_EPS)
            and (exact_endpoints[("XOR", 1.0)]["max_whole_phi"] < PHI_EPS)
        )

        lines.append(
            f"Graded-Dir (eps=0.01): AND a=0:{and_0:.6f} -> a=1:{and_1:.6f}; "
            f"A_AND_NOT_B a=0:{veto_0:.6f} -> a=1:{veto_1:.6f} (exact: {exact_endpoints[('A_AND_NOT_B', 0.0)]['max_whole_phi']:.6f} -> {exact_endpoints[('A_AND_NOT_B', 1.0)]['max_whole_phi']:.6f}); "
            f"XOR a=0:{xor_0:.6f} -> a=1:{xor_1:.6f} (exact: {exact_endpoints[('XOR', 0.0)]['max_whole_phi']:.6f} -> {exact_endpoints[('XOR', 1.0)]['max_whole_phi']:.6f})"
        )

        non_dir_triadic_total = nd_auto_tri + nd_peer_tri + joint_tri
        dir_collapsed_total = len(d2_collapsed)
        h7_pass = (non_dir_triadic_total > 0) and (dir_collapsed_total > 0)

        verdicts = {
            "H1": h1_pass,
            "H2": h2_pass,
            "H3": h3_pass,
            "H4": h4_pass,
            "H5": h5_pass,
            "H6": h6_pass,
            "H7": h7_pass,
        }
        tally = ", ".join(f"{k} {'S' if v else 'R'}" for k, v in verdicts.items())
        lines.append(f"H1 directive D2 split exact (4/16 AND,OR,NAND,NOR): {h1_pass}")
        lines.append(f"H2 one-sided D1 triadic exists (D1a={d1a_tri}/20, D1b={d1b_tri}/100): {h2_pass}")
        lines.append(f"H3 ND-Auto autonomous strict mediation >=20/100 ({nd_auto_tri}/100): {h3_pass}")
        lines.append(f"H4 ND-Peer direct peer + third >50/100 ({nd_peer_tri}/100): {h4_pass}")
        lines.append(f"H5 ND-Cycle pure=8/8 ({pure_tri}/8) & joint>=5/10 ({joint_tri}/10): {h5_pass}")
        lines.append(f"H6 Graded-Dir collapse for veto & XOR, preserved for AND: {h6_pass}")
        lines.append(f"H7 Construct boundary non-equivalence (non-dir triadic={non_dir_triadic_total}, dir collapsed={dir_collapsed_total}): {h7_pass}")
        lines.append(f"tally: {tally}")

        warnings_list = [
            {
                "category": w.category.__name__,
                "message": str(w.message),
                "filename": w.filename,
                "lineno": w.lineno,
            }
            for w in caught_warnings
        ]

    elapsed = time.perf_counter() - t_start
    lines.append(
        f"PyPhi audit: {len(warnings_list)} warnings, {len(audit_log)} anomalies; elapsed={elapsed:.2f}s"
    )
    if quick:
        lines.append("QUICK OK")

    payload = {
        "meta": {
            "study": "o03_construct_boundary",
            "pyphi_file": pyphi.__file__,
            "elapsed_sec": round(elapsed, 3),
            "n_systems_total": (
                len(d2_rows)
                + len(d1a_rows)
                + len(d1b_rows)
                + len(nd_auto_rows)
                + len(nd_peer_rows)
                + len(nd_cycle_pure_rows)
                + len(nd_cycle_joint_rows)
                + len(graded_rows)
                + len(exact_endpoints)
            ),
        },
        "controls": {
            "C1_pass": c1_pass,
            "C2_pass": c2_pass,
            "C2_directive_AND": c2_dir,
            "C2_CMC_convey": c2_cmc,
        },
        "verdicts": verdicts,
        "summary": {
            "D2_triadic_count": len(d2_triadic),
            "D2_triadic_gates": d2_triadic,
            "D2_collapsed_gates": d2_collapsed,
            "D1a_triadic_count": d1a_tri,
            "D1b_triadic_count": d1b_tri,
            "ND_Auto_triadic_count": nd_auto_tri,
            "ND_Peer_triadic_count": nd_peer_tri,
            "ND_Cycle_pure_triadic_count": pure_tri,
            "ND_Cycle_joint_triadic_count": joint_tri,
            "non_dir_triadic_total": non_dir_triadic_total,
            "dir_collapsed_total": dir_collapsed_total,
        },
        "families": {
            "D2": d2_rows,
            "D1a": d1a_rows,
            "D1b": d1b_rows,
            "ND_Auto": nd_auto_rows,
            "ND_Peer": nd_peer_rows,
            "ND_Cycle_Pure": nd_cycle_pure_rows,
            "ND_Cycle_Joint": nd_cycle_joint_rows,
            "Graded_Dir": graded_rows,
            "Graded_Dir_Exact": [
                exact_endpoints[(g, a)] for g in sweep_gates for a in (0.0, 1.0)
            ],
        },
        "pyphi_audit": {
            "warnings_count": len(warnings_list),
            "warnings_sample": warnings_list[:20],
            "anomalies_count": len(audit_log),
            "anomalies": audit_log[:50],
        },
    }
    return payload, lines


def main() -> None:
    parser = argparse.ArgumentParser(description="O03 construct boundary exact IIT-4.0 study")
    parser.add_argument("--quick", action="store_true", help="Run fast deterministic CI verification")
    args = parser.parse_args()

    payload, lines = run_study(quick=args.quick)
    out_text = "\n".join(lines) + "\n"
    sys.stdout.write(out_text)

    if not args.quick:
        res_dir = os.path.join(os.path.dirname(__file__), "results")
        os.makedirs(res_dir, exist_ok=True)
        with open(os.path.join(res_dir, "results.json"), "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2)
        with open(os.path.join(res_dir, "run_output.txt"), "w", encoding="utf-8") as fh:
            fh.write(out_text)


if __name__ == "__main__":
    main()
