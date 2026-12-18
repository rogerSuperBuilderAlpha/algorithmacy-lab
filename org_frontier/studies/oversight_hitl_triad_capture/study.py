"""Human-in-the-Loop Oversight & Triad Capture (n = 4: {W, S, C, O}).

Exact IIT-4.0 PyPhi (pinned b78d0e342) study comparing:
  1. Passive audit-log oversight ("rubber-stamp" baseline)
  2. Veto / kill-switch oversight (exogenous open-loop, reactive inhibit/approve, party override)
  3. Sampled / intermittent oversight (p in {0.0, 0.1, 0.25, 0.5, 0.75, 1.0})
  4. Co-determining oversight (majority/party joint determination)

across four canonical irreducibly triadic base platform gates (AND, OR, XOR, asymmetric VETO).

Run:
    PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python -m org_frontier.studies.oversight_hitl_triad_capture.study --write --jobs 2
    PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python -m org_frontier.studies.oversight_hitl_triad_capture.study --quick --jobs 2
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import new_big_phi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

TOL = 1e-9
GATES = ("AND", "OR", "XOR", "VETO")
P_VALUES = (0.0, 0.1, 0.25, 0.5, 0.75, 1.0)
LABELS_3 = ("W", "S", "C")
LABELS_4 = ("W", "S", "C", "O")

SUBSETS_3 = tuple(
    comb for k in range(2, 4) for comb in itertools.combinations(range(3), k)
)
SUBSETS_4 = tuple(
    comb for k in range(2, 5) for comb in itertools.combinations(range(4), k)
)


def subset_label(indices: tuple[int, ...], labels: tuple[str, ...]) -> str:
    return "".join(labels[i] for i in indices)


def base_gate(gate: str, w: int, c: int) -> int:
    if gate == "AND":
        return int(w and c)
    if gate == "OR":
        return int(w or c)
    if gate == "XOR":
        return int(w ^ c)
    if gate == "VETO":
        return int(w and (1 - c))
    raise ValueError(f"Unknown gate: {gate}")


def party_readouts(gate: str, s_val: int) -> tuple[int, int]:
    """Matched-sign party readouts so all 4 base gates are irreducibly triadic."""
    if gate == "VETO":
        return int(s_val), int(1 - s_val)
    return int(s_val), int(s_val)


def build_base_tpm_3(gate: str) -> np.ndarray:
    """State-by-node TPM for n=3 {W, S, C} in PyPhi little-endian state order."""
    tpm = np.zeros((8, 3), dtype=float)
    for idx in range(8):
        w = (idx >> 0) & 1
        s = (idx >> 1) & 1
        c = (idx >> 2) & 1
        rw, rc = party_readouts(gate, s)
        tpm[idx, 0] = float(rw)
        tpm[idx, 1] = float(base_gate(gate, w, c))
        tpm[idx, 2] = float(rc)
    return tpm


def build_tpm_4(regime: str, arch: str, gate: str, p: float | None = None) -> np.ndarray:
    """State-by-node TPM for n=4 {W, S, C, O} in PyPhi little-endian state order."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        w = (idx >> 0) & 1
        s = (idx >> 1) & 1
        c = (idx >> 2) & 1
        o = (idx >> 3) & 1

        g = base_gate(gate, w, c)
        rw, rc = party_readouts(gate, s)
        maj_wsc = 1 if (w + s + c) >= 2 else 0
        xor_wsc = w ^ s ^ c

        # Defaults: unperturbed triad + O' = S
        pw = float(rw)
        ps = float(g)
        pc = float(rc)
        po = float(s)

        if regime == "R1_passive":
            if arch == "passive_obs_S":
                po = float(s)
            elif arch == "passive_obs_WSC_maj":
                po = float(maj_wsc)
            elif arch == "passive_obs_WSC_xor":
                po = float(xor_wsc)
            elif arch == "passive_obs_S_noisy":
                po = 0.9 if s == 1 else 0.1
            else:
                raise ValueError(arch)

        elif regime == "R2_veto":
            if arch == "veto_openloop_kill":
                po = float(o)
                ps = float(g and (1 - o))
            elif arch == "veto_reactive_inhibit":
                po = float(s)
                ps = float(g and (1 - o))
            elif arch == "veto_reactive_approve":
                po = float(s)
                ps = float(g and o)
            elif arch == "veto_party_override_inhibit":
                po = float(s)
                eff = int(s and (1 - o))
                rw_e, rc_e = party_readouts(gate, eff)
                pw, pc = float(rw_e), float(rc_e)
            elif arch == "veto_party_override_approve":
                po = float(s)
                eff = int(s and o)
                rw_e, rc_e = party_readouts(gate, eff)
                pw, pc = float(rw_e), float(rc_e)
            else:
                raise ValueError(arch)

        elif regime == "R3_sampled":
            assert p is not None
            if arch == "sampled_veto_inhibit":
                po = float(s)
                ps = (1.0 - p) * float(g) + p * float(g and (1 - o))
            elif arch == "sampled_veto_approve":
                po = float(s)
                ps = (1.0 - p) * float(g) + p * float(g and o)
            elif arch == "sampled_codet_party":
                po = float(maj_wsc)
                ps = (1.0 - p) * float(g) + p * float(g and o)
            else:
                raise ValueError(arch)

        elif regime == "R4_codet":
            if arch == "codet_maj_and":
                po = float(maj_wsc)
                ps = float(g and o)
            elif arch == "codet_maj_xor":
                po = float(maj_wsc)
                ps = float(g ^ o)
            elif arch == "codet_joint_party_and":
                po = float((w or (1 - c)) if gate == "VETO" else (w or c))
                eff = int(s and o)
                rw_e, rc_e = party_readouts(gate, eff)
                pw, pc = float(rw_e), float(rc_e)
            elif arch == "codet_joint_party_xor":
                po = float(w ^ c)
                pw = float(rw ^ o)
                pc = float(rc ^ o)
            elif arch == "codet_full_ring":
                po = float(maj_wsc)
                ps = float(g and o)
                eff = int(s or o)
                rw_e, rc_e = party_readouts(gate, eff)
                pw, pc = float(rw_e), float(rc_e)
            else:
                raise ValueError(arch)
        else:
            raise ValueError(regime)

        tpm[idx, 0] = pw
        tpm[idx, 1] = ps
        tpm[idx, 2] = pc
        tpm[idx, 3] = po
    return tpm


@dataclass(frozen=True)
class SystemSpec:
    system_id: str
    n: int
    regime: str
    arch: str
    gate: str
    p: float | None


def build_all_specs(quick: bool = False) -> list[SystemSpec]:
    specs: list[SystemSpec] = []
    # Base n=3 controls
    for gate in GATES:
        specs.append(SystemSpec(f"BASE:{gate}", 3, "BASE", "base_triad", gate, None))

    # R1 passive
    r1_archs = ("passive_obs_S", "passive_obs_WSC_maj") if quick else (
        "passive_obs_S",
        "passive_obs_WSC_maj",
        "passive_obs_WSC_xor",
        "passive_obs_S_noisy",
    )
    for arch in r1_archs:
        for gate in GATES:
            specs.append(SystemSpec(f"R1:{arch}:{gate}", 4, "R1_passive", arch, gate, None))

    # R2 veto
    r2_archs = ("veto_openloop_kill", "veto_reactive_inhibit", "veto_reactive_approve") if quick else (
        "veto_openloop_kill",
        "veto_reactive_inhibit",
        "veto_reactive_approve",
        "veto_party_override_inhibit",
        "veto_party_override_approve",
    )
    for arch in r2_archs:
        for gate in GATES:
            specs.append(SystemSpec(f"R2:{arch}:{gate}", 4, "R2_veto", arch, gate, None))

    # R3 sampled
    r3_ps = (0.0, 0.1, 1.0) if quick else P_VALUES
    r3_archs = ("sampled_veto_inhibit", "sampled_veto_approve") if quick else (
        "sampled_veto_inhibit",
        "sampled_veto_approve",
        "sampled_codet_party",
    )
    for arch in r3_archs:
        for p in r3_ps:
            for gate in GATES:
                specs.append(SystemSpec(f"R3:{arch}:p={p:.2f}:{gate}", 4, "R3_sampled", arch, gate, p))

    # R4 codet
    r4_archs = ("codet_maj_and", "codet_maj_xor") if quick else (
        "codet_maj_and",
        "codet_maj_xor",
        "codet_joint_party_and",
        "codet_joint_party_xor",
        "codet_full_ring",
    )
    for arch in r4_archs:
        for gate in GATES:
            specs.append(SystemSpec(f"R4:{arch}:{gate}", 4, "R4_codet", arch, gate, None))

    return specs


def _eval_one_system(spec: SystemSpec) -> dict[str, Any]:
    t0 = time.perf_counter()
    labels = LABELS_3 if spec.n == 3 else LABELS_4
    subsets = SUBSETS_3 if spec.n == 3 else SUBSETS_4
    tpm = build_base_tpm_3(spec.gate) if spec.n == 3 else build_tpm_4(spec.regime, spec.arch, spec.gate, spec.p)

    # Row-stochastic sanity check
    tpm_valid = bool(np.all((tpm >= -1e-12) & (tpm <= 1.0 + 1e-12)) and tpm.shape == (2 ** spec.n, spec.n))
    net = pyphi.Network(tpm, node_labels=labels)

    whole_phis: list[float] = []
    wsc_phis: list[float] = []
    so_phis: list[float] = []

    state_max_phi: list[float] = []
    state_ties: list[list[str]] = []

    # PyPhi audit counters for this system
    mc_null_phi_structure_count = 0
    mc_attr_error_count = 0
    mc_phi_mismatch_count = 0
    mc_silent_tie_drop_states = 0
    mc_cardinality_tie_states = 0
    neg_whole_phi_states = 0
    neg_any_sub_phi_states = 0
    whole_state_tie_states = 0
    whole_state_tie_phi_spread_states = 0
    whole_state_tie_max_spread = 0.0
    whole_state_tie_flips_pos = 0

    all_nodes = tuple(range(spec.n))

    for s_idx in range(2 ** spec.n):
        state = tuple((s_idx >> i) & 1 for i in range(spec.n))

        # Evaluate all reachable subsets |M| >= 2 explicitly to preserve all ties
        sub_phis: dict[tuple[int, ...], float] = {}
        for sub_idx in subsets:
            try:
                sub = pyphi.Subsystem(net, state, sub_idx)
            except pyphi.exceptions.StateUnreachableError:
                sub_phis[sub_idx] = 0.0
                continue
            sia = new_big_phi.sia(sub)
            phi_val = float(sia.phi)
            sub_phis[sub_idx] = phi_val
            if phi_val < -TOL:
                neg_any_sub_phi_states += 1

        w_phi = sub_phis[all_nodes]
        whole_phis.append(w_phi)
        if w_phi < -TOL:
            neg_whole_phi_states += 1

        if spec.n == 4:
            wsc_phis.append(sub_phis[(0, 1, 2)])
            so_phis.append(sub_phis[(1, 3)])
        else:
            wsc_phis.append(w_phi)
            so_phis.append(0.0)

        # Check tied system_state ambiguity on full subsystem (if reachable)
        try:
            full_sub = pyphi.Subsystem(net, state, all_nodes)
        except pyphi.exceptions.StateUnreachableError:
            full_sub = None
        if full_sub is not None:
            si_state = new_big_phi.system_intrinsic_information(full_sub)
            cause_ties = getattr(si_state.cause, "ties", None) or [si_state.cause]
            effect_ties = getattr(si_state.effect, "ties", None) or [si_state.effect]
            if len(cause_ties) > 1 or len(effect_ties) > 1:
                whole_state_tie_states += 1
                pairs = list(itertools.product(cause_ties[:3], effect_ties[:2]))
                if len(pairs) > 1:
                    tied_phis = []
                    for c_st, e_st in pairs:
                        alt_ss = type(si_state)(cause=c_st, effect=e_st)
                        alt_sia = new_big_phi.sia(full_sub, system_state=alt_ss)
                        tied_phis.append(float(alt_sia.phi))
                    spread = max(tied_phis) - min(tied_phis)
                    if spread > 1e-9:
                        whole_state_tie_phi_spread_states += 1
                        whole_state_tie_max_spread = max(whole_state_tie_max_spread, spread)
                        if (max(tied_phis) > TOL) and (min(tied_phis) <= TOL):
                            whole_state_tie_flips_pos += 1

        # Tie-preserving maximal complex for this state
        pos_subs = [(sub_idx, val) for sub_idx, val in sub_phis.items() if val > TOL]
        if pos_subs:
            best_phi = max(val for _, val in pos_subs)
            tied_subs = [sub_idx for sub_idx, val in pos_subs if abs(val - best_phi) <= TOL]
            state_max_phi.append(best_phi)
            state_ties.append([subset_label(sub_idx, labels) for sub_idx in tied_subs])
            if len(tied_subs) > 1:
                mc_silent_tie_drop_states += 1
                if len({len(x) for x in tied_subs}) > 1:
                    mc_cardinality_tie_states += 1
        else:
            best_phi = 0.0
            state_max_phi.append(0.0)
            state_ties.append([])

        # Cross-check against PyPhi's maximal_complex(net, state) (including singletons |M|==1)
        best_phi_all = best_phi
        for single in range(spec.n):
            try:
                s_sub = pyphi.Subsystem(net, state, (single,))
                s_val = float(new_big_phi.sia(s_sub).phi)
                if s_val > best_phi_all:
                    best_phi_all = s_val
            except pyphi.exceptions.StateUnreachableError:
                pass
        mc = new_big_phi.maximal_complex(net, state)
        if type(mc).__name__ == "NullPhiStructure":
            mc_null_phi_structure_count += 1
        try:
            _ = mc.node_indices
        except AttributeError:
            mc_attr_error_count += 1
        mc_phi = float(getattr(mc, "phi", 0.0))
        if abs(mc_phi - best_phi_all) > 1e-7:
            mc_phi_mismatch_count += 1

    whole_phi_max = max(whole_phis)
    whole_phi_mean = float(np.mean(whole_phis))
    whole_phi_min = min(whole_phis)
    pos_whole_states = sum(1 for v in whole_phis if v > TOL)

    phi_wsc_max = max(wsc_phis)
    phi_so_max = max(so_phis)
    phi_global = max(state_max_phi)

    global_ties_set: set[str] = set()
    if phi_global > TOL:
        for mp, ties in zip(state_max_phi, state_ties):
            if abs(mp - phi_global) <= TOL:
                global_ties_set.update(ties)
    global_ties = sorted(global_ties_set, key=lambda x: (-len(x), x))

    elapsed_s = time.perf_counter() - t0
    return {
        "system_id": spec.system_id,
        "n": spec.n,
        "regime": spec.regime,
        "arch": spec.arch,
        "gate": spec.gate,
        "p": spec.p,
        "tpm_valid": tpm_valid,
        "whole_phi_max": whole_phi_max,
        "whole_phi_mean": whole_phi_mean,
        "whole_phi_min": whole_phi_min,
        "pos_whole_states": pos_whole_states,
        "phi_WSC_max": phi_wsc_max,
        "phi_SO_max": phi_so_max,
        "phi_global": phi_global,
        "T_global": global_ties,
        "O_in_T_global": any("O" in t for t in global_ties),
        "full_core_in_T_global": ("WSCO" in global_ties) if spec.n == 4 else ("WSC" in global_ties),
        "strict_unique_full_core": (global_ties == ["WSCO"]) if spec.n == 4 else (global_ties == ["WSC"]),
        "elapsed_s": elapsed_s,
        "audit": {
            "mc_null_phi_structure_count": mc_null_phi_structure_count,
            "mc_attr_error_count": mc_attr_error_count,
            "mc_phi_mismatch_count": mc_phi_mismatch_count,
            "mc_silent_tie_drop_states": mc_silent_tie_drop_states,
            "mc_cardinality_tie_states": mc_cardinality_tie_states,
            "neg_whole_phi_states": neg_whole_phi_states,
            "neg_any_sub_phi_states": neg_any_sub_phi_states,
            "whole_state_tie_states": whole_state_tie_states,
            "whole_state_tie_phi_spread_states": whole_state_tie_phi_spread_states,
            "whole_state_tie_max_spread": whole_state_tie_max_spread,
            "whole_state_tie_flips_pos": whole_state_tie_flips_pos,
        },
    }


def classify_system(row: dict[str, Any], base_phi_by_gate: dict[str, float]) -> str:
    if row["n"] == 3:
        return "BASE_TRIAD"
    wmax = row["whole_phi_max"]
    base_phi = base_phi_by_gate[row["gate"]]
    wsc_max = row["phi_WSC_max"]
    if wmax > TOL:
        if row["full_core_in_T_global"]:
            return "ABSORBED_4CORE"
        return "CAPTURED_SUBCORE"
    # whole_phi_max <= 0
    if row["O_in_T_global"]:
        return "CAPTURED_SUBCORE"
    if wsc_max < base_phi - 1e-7:
        return "BREAKS_TRIAD"
    return "OUTSIDE"


def run_targeted_pyphi_probes() -> dict[str, Any]:
    """Run targeted minimal reproducers for upstream PyPhi 4.0 bugs encountered in this study."""
    probes: dict[str, Any] = {}

    # Probe 1: partition_scheme="GENERAL" dead-code bug on an absorbed 4-node HITL system
    tpm_xor = build_tpm_4("R4_codet", "codet_maj_xor", "XOR")
    net_xor = pyphi.Network(tpm_xor, node_labels=LABELS_4)
    # Find a state with positive default sia.phi
    p1_state = None
    p1_default_phi = 0.0
    p1_general_phi = 0.0
    for s_idx in range(16):
        st = tuple((s_idx >> i) & 1 for i in range(4))
        try:
            sub = pyphi.Subsystem(net_xor, st, (0, 1, 2, 3))
        except pyphi.exceptions.StateUnreachableError:
            continue
        val = float(new_big_phi.sia(sub).phi)
        if val > TOL:
            p1_state = st
            p1_default_phi = val
            p1_general_phi = float(new_big_phi.sia(sub, partition_scheme="GENERAL").phi)
            break
    probes["partition_scheme_general_bug"] = {
        "system": "R4:codet_maj_xor:XOR",
        "state": list(p1_state) if p1_state else None,
        "default_phi": p1_default_phi,
        "general_scheme_phi": p1_general_phi,
        "silent_zero_collapse": bool(p1_default_phi > TOL and abs(p1_general_phi) <= TOL),
        "pyphi_location": "pyphi/new_big_phi/__init__.py:350-360",
    }

    # Probe 2: Negative sia.phi node-permutation asymmetry on W<->C symmetric sampled oversight
    # Test sampled_veto_inhibit and sampled_veto_approve at p=0.25, 0.50 on AND/OR/XOR
    neg_perm_breaks = []
    for arch in ("sampled_veto_inhibit", "sampled_veto_approve", "sampled_codet_party"):
        for gate in ("AND", "OR", "XOR"):
            for p in (0.1, 0.25, 0.5, 0.75):
                tpm = build_tpm_4("R3_sampled", arch, gate, p)
                net = pyphi.Network(tpm, node_labels=LABELS_4)
                for s_idx in range(16):
                    st = tuple((s_idx >> i) & 1 for i in range(4))
                    mirror = (st[2], st[1], st[0], st[3])  # W <-> C swap
                    if st >= mirror:
                        continue
                    try:
                        sub_a = pyphi.Subsystem(net, st, (0, 1, 2, 3))
                        sub_b = pyphi.Subsystem(net, mirror, (0, 1, 2, 3))
                    except pyphi.exceptions.StateUnreachableError:
                        continue
                    phi_a = float(new_big_phi.sia(sub_a).phi)
                    phi_b = float(new_big_phi.sia(sub_b).phi)
                    if (phi_a < -TOL or phi_b < -TOL) and abs(phi_a - phi_b) > 1e-9:
                        neg_perm_breaks.append({
                            "system": f"R3:{arch}:p={p:.2f}:{gate}",
                            "state_a": list(st),
                            "state_b_WC_swap": list(mirror),
                            "phi_a": phi_a,
                            "phi_b": phi_b,
                            "abs_diff": abs(phi_a - phi_b),
                        })
    probes["negative_phi_permutation_asymmetry"] = {
        "symmetric_pair_breaks_found": len(neg_perm_breaks),
        "max_abs_diff": max((x["abs_diff"] for x in neg_perm_breaks), default=0.0),
        "examples": neg_perm_breaks[:5],
        "pyphi_location": "pyphi/new_big_phi/__init__.py:381-394",
    }

    # Probe 3: maximal_complex() silent tie-breaking violates W<->C symmetry
    mc_sym_breaks = []
    for arch in ("passive_obs_S", "veto_reactive_approve", "codet_maj_and"):
        reg = "R1_passive" if arch.startswith("passive") else ("R2_veto" if arch.startswith("veto") else "R4_codet")
        for gate in ("AND", "OR"):
            tpm = build_tpm_4(reg, arch, gate)
            net = pyphi.Network(tpm, node_labels=LABELS_4)
            for s_idx in range(16):
                st = tuple((s_idx >> i) & 1 for i in range(4))
                mirror = (st[2], st[1], st[0], st[3])
                if st >= mirror:
                    continue
                mc_a = new_big_phi.maximal_complex(net, st)
                mc_b = new_big_phi.maximal_complex(net, mirror)
                na = getattr(mc_a, "node_indices", None)
                nb = getattr(mc_b, "node_indices", None)
                if na is not None and nb is not None:
                    # Expected mirror of na under W(0)<->C(2)
                    swap = {0: 2, 1: 1, 2: 0, 3: 3}
                    expected_nb = tuple(sorted(swap[i] for i in na))
                    if tuple(sorted(nb)) != expected_nb:
                        mc_sym_breaks.append({
                            "system": f"{reg}:{arch}:{gate}",
                            "state_a": list(st),
                            "state_b_WC_swap": list(mirror),
                            "mc_a": [LABELS_4[i] for i in na],
                            "mc_b": [LABELS_4[i] for i in nb],
                            "expected_mc_b": [LABELS_4[i] for i in expected_nb],
                            "phi": float(mc_a.phi),
                        })
    probes["maximal_complex_symmetry_breaks"] = {
        "symmetric_pair_breaks_found": len(mc_sym_breaks),
        "examples": mc_sym_breaks[:5],
        "pyphi_location": "pyphi/new_big_phi/__init__.py:17-27, 578-582",
    }


    # Probe 4: StateUnreachableError pickle double-formatting bug (pyphi/exceptions.py:16-22)
    import pickle
    err_orig = pyphi.exceptions.StateUnreachableError((1, 0, 0))
    err_unpickled = pickle.loads(pickle.dumps(err_orig))
    probes["state_unreachable_error_pickle_bug"] = {
        "orig_str": str(err_orig),
        "orig_state": list(err_orig.state),
        "unpickled_str": str(err_unpickled),
        "unpickled_state": list(err_unpickled.state),
        "double_formatted": bool(str(err_unpickled) != str(err_orig)),
        "pyphi_location": "pyphi/exceptions.py:16-22",
    }

    return probes


def evaluate_controls_and_hypotheses(rows: list[dict[str, Any]], quick: bool) -> dict[str, Any]:
    by_id = {r["system_id"]: r for r in rows}
    base_rows = [r for r in rows if r["n"] == 3]
    base_phi_by_gate = {r["gate"]: r["whole_phi_max"] for r in base_rows}

    for r in rows:
        r["outcome"] = classify_system(r, base_phi_by_gate)

    # C1: Base triad irreducibility, TPM validity, endpoint TPM identity
    c1_base_ok = all(r["whole_phi_max"] > TOL and r["full_core_in_T_global"] for r in base_rows)
    c1_tpm_ok = all(r["tpm_valid"] for r in rows)
    # Endpoint checks
    ep_diffs = []
    for gate in GATES:
        ep_diffs.append(float(np.max(np.abs(build_tpm_4("R3_sampled", "sampled_veto_inhibit", gate, 0.0) - build_tpm_4("R1_passive", "passive_obs_S", gate)))))
        ep_diffs.append(float(np.max(np.abs(build_tpm_4("R3_sampled", "sampled_veto_inhibit", gate, 1.0) - build_tpm_4("R2_veto", "veto_reactive_inhibit", gate)))))
        ep_diffs.append(float(np.max(np.abs(build_tpm_4("R3_sampled", "sampled_veto_approve", gate, 0.0) - build_tpm_4("R1_passive", "passive_obs_S", gate)))))
        ep_diffs.append(float(np.max(np.abs(build_tpm_4("R3_sampled", "sampled_veto_approve", gate, 1.0) - build_tpm_4("R2_veto", "veto_reactive_approve", gate)))))
        ep_diffs.append(float(np.max(np.abs(build_tpm_4("R3_sampled", "sampled_codet_party", gate, 0.0) - build_tpm_4("R1_passive", "passive_obs_WSC_maj", gate)))))
        ep_diffs.append(float(np.max(np.abs(build_tpm_4("R3_sampled", "sampled_codet_party", gate, 1.0) - build_tpm_4("R4_codet", "codet_maj_and", gate)))))
    c1_ep_max_diff = max(ep_diffs)
    c1_pass = bool(c1_base_ok and c1_tpm_ok and c1_ep_max_diff == 0.0)

    # C2: Passive-observer WSC invariance & maximal_complex max-phi agreement
    r1_rows = [r for r in rows if r["regime"] == "R1_passive"]
    c2_wsc_max_diff = max(abs(r["phi_WSC_max"] - base_phi_by_gate[r["gate"]]) for r in r1_rows)
    c2_mc_mismatches = sum(r["audit"]["mc_phi_mismatch_count"] for r in rows)
    c2_pass = bool(c2_wsc_max_diff < 1e-9 and c2_mc_mismatches == 0)

    # H1: Passive audit-log rubber-stamp theorem
    h1_outside = sum(1 for r in r1_rows if r["whole_phi_max"] <= TOL and not r["O_in_T_global"] and r["outcome"] == "OUTSIDE")
    h1_supported = (h1_outside == len(r1_rows))

    # H2: Open-loop vs reactive veto split
    r2_open = [r for r in rows if r["regime"] == "R2_veto" and r["arch"] == "veto_openloop_kill"]
    r2_inh = [r for r in rows if r["regime"] == "R2_veto" and r["arch"] == "veto_reactive_inhibit"]
    r2_app = [r for r in rows if r["regime"] == "R2_veto" and r["arch"] == "veto_reactive_approve"]
    h2a_zero = sum(1 for r in r2_open if r["whole_phi_max"] <= TOL)
    h2a_supported = (h2a_zero == len(r2_open))
    r2_inh_thresh = [r for r in r2_inh if r["gate"] in ("AND", "OR", "VETO")]
    h2b_inh_ok = sum(1 for r in r2_inh_thresh if r["whole_phi_max"] <= TOL or r["outcome"] == "BREAKS_TRIAD")
    h2b_app_pos = sum(1 for r in r2_app if r["whole_phi_max"] > TOL)
    h2b_supported = (h2b_inh_ok == len(r2_inh_thresh) and h2b_app_pos >= 3)
    h2_supported = bool(h2a_supported and h2b_supported)

    # H3: Sampled oversight continuity & zero-threshold absorption
    r3_rows = [r for r in rows if r["regime"] == "R3_sampled"]
    r3_p0 = [r for r in r3_rows if r["p"] == 0.0]
    h3a_outside = sum(1 for r in r3_p0 if r["outcome"] == "OUTSIDE" and r["whole_phi_max"] <= TOL)
    h3a_supported = (h3a_outside == len(r3_p0))

    r3_pos_p01 = [r for r in r3_rows if r["p"] == 0.1 and r["arch"] in ("sampled_veto_approve", "sampled_codet_party")]
    h3b_pos = sum(1 for r in r3_pos_p01 if r["whole_phi_max"] > TOL)
    h3b_supported = (len(r3_pos_p01) > 0 and h3b_pos / len(r3_pos_p01) >= 0.75)

    r3_inh_p0 = [r for r in r3_rows if r["arch"] == "sampled_veto_inhibit" and r["p"] == 0.0]
    r3_inh_p1 = [r for r in r3_rows if r["arch"] == "sampled_veto_inhibit" and r["p"] == 1.0]
    mean_wsc_p0 = float(np.mean([r["phi_WSC_max"] for r in r3_inh_p0]))
    mean_wsc_p1 = float(np.mean([r["phi_WSC_max"] for r in r3_inh_p1]))
    wsc_drop_frac = (mean_wsc_p0 - mean_wsc_p1) / mean_wsc_p0 if mean_wsc_p0 > 0 else 0.0
    h3c_supported = (wsc_drop_frac >= 0.25)
    h3_supported = bool(h3a_supported and h3b_supported and h3c_supported)

    # H4: Co-determining oversight absorbs O into {W, S, C, O}
    r4_rows = [r for r in rows if r["regime"] == "R4_codet"]
    h4a_pos = sum(1 for r in r4_rows if r["whole_phi_max"] > TOL)
    h4a_abs = sum(1 for r in r4_rows if r["outcome"] == "ABSORBED_4CORE")
    h4a_supported = (h4a_pos / len(r4_rows) >= 0.50 and h4a_abs / len(r4_rows) >= 0.30)

    r4_xor = [r for r in r4_rows if r["arch"] in ("codet_maj_xor", "codet_joint_party_xor")]
    r4_and = [r for r in r4_rows if r["arch"] in ("codet_maj_and", "codet_joint_party_and")]
    h4b_xor_rate = sum(1 for r in r4_xor if r["strict_unique_full_core"]) / len(r4_xor) if r4_xor else 0.0
    h4b_and_rate = sum(1 for r in r4_and if r["strict_unique_full_core"]) / len(r4_and) if r4_and else 0.0
    h4b_supported = (h4b_xor_rate > h4b_and_rate)
    h4_supported = bool(h4a_supported and h4b_supported)

    # H5: Top-capture / sub-core squeezing among whole_phi_max > 0 in R2, R3, R4
    active_pos = [r for r in rows if r["regime"] in ("R2_veto", "R3_sampled", "R4_codet") and r["whole_phi_max"] > TOL]
    h5_captured = sum(1 for r in active_pos if r["outcome"] == "CAPTURED_SUBCORE")
    h5_rate = (h5_captured / len(active_pos)) if active_pos else 0.0
    h5_supported = (h5_rate >= 0.20)

    # H6: Gate-class asymmetry — XOR vs AND/OR strict unique 4-node core rate
    non_passive = [
        r for r in rows
        if r["regime"] in ("R2_veto", "R4_codet") or (r["regime"] == "R3_sampled" and (r["p"] or 0.0) > 0.0)
    ]
    strict_by_gate: dict[str, dict[str, Any]] = {}
    for g in GATES:
        g_rows = [r for r in non_passive if r["gate"] == g]
        n_strict = sum(1 for r in g_rows if r["strict_unique_full_core"])
        strict_by_gate[g] = {
            "strict_unique": n_strict,
            "total": len(g_rows),
            "rate": (n_strict / len(g_rows)) if g_rows else 0.0,
        }
    h6_supported = (
        strict_by_gate["XOR"]["rate"] > strict_by_gate["AND"]["rate"]
        and strict_by_gate["XOR"]["rate"] > strict_by_gate["OR"]["rate"]
    )

    tally = " ".join(
        f"{name} {'S' if ok else 'R'}"
        for name, ok in (
            ("H1", h1_supported),
            ("H2", h2_supported),
            ("H3", h3_supported),
            ("H4", h4_supported),
            ("H5", h5_supported),
            ("H6", h6_supported),
        )
    )

    return {
        "quick": quick,
        "base_phi_by_gate": base_phi_by_gate,
        "controls": {
            "C1": {
                "pass": c1_pass,
                "base_all_irreducible": c1_base_ok,
                "all_tpms_valid": c1_tpm_ok,
                "endpoint_max_abs_diff": c1_ep_max_diff,
            },
            "C2": {
                "pass": c2_pass,
                "passive_wsc_max_abs_diff": c2_wsc_max_diff,
                "maximal_complex_phi_mismatches": c2_mc_mismatches,
            },
        },
        "hypotheses": {
            "H1": {"supported": h1_supported, "outside_count": h1_outside, "total": len(r1_rows)},
            "H2": {
                "supported": h2_supported,
                "H2a_supported": h2a_supported,
                "H2a_openloop_zero": f"{h2a_zero}/{len(r2_open)}",
                "H2b_supported": h2b_supported,
                "H2b_inhibit_thresh_ok": f"{h2b_inh_ok}/{len(r2_inh_thresh)}",
                "H2b_approve_pos": f"{h2b_app_pos}/{len(r2_app)}",
            },
            "H3": {
                "supported": h3_supported,
                "H3a_supported": h3a_supported,
                "H3a_p0_outside": f"{h3a_outside}/{len(r3_p0)}",
                "H3b_supported": h3b_supported,
                "H3b_p01_pos": f"{h3b_pos}/{len(r3_pos_p01)}",
                "H3c_supported": h3c_supported,
                "H3c_wsc_mean_p0": mean_wsc_p0,
                "H3c_wsc_mean_p1": mean_wsc_p1,
                "H3c_wsc_drop_frac": wsc_drop_frac,
            },
            "H4": {
                "supported": h4_supported,
                "H4a_supported": h4a_supported,
                "H4a_pos": f"{h4a_pos}/{len(r4_rows)}",
                "H4a_absorbed": f"{h4a_abs}/{len(r4_rows)}",
                "H4b_supported": h4b_supported,
                "H4b_xor_strict_rate": h4b_xor_rate,
                "H4b_and_strict_rate": h4b_and_rate,
            },
            "H5": {
                "supported": h5_supported,
                "captured_subcore": h5_captured,
                "total_active_pos": len(active_pos),
                "rate": h5_rate,
            },
            "H6": {
                "supported": h6_supported,
                "strict_unique_by_gate": strict_by_gate,
            },
        },
        "tally": tally,
    }


def aggregate_pyphi_audit(rows: list[dict[str, Any]], probes: dict[str, Any]) -> dict[str, Any]:
    total_states = sum(2 ** r["n"] for r in rows)
    passive_openloop_rows = [
        r for r in rows if r["regime"] == "R1_passive" or r["arch"] == "veto_openloop_kill"
    ]
    return {
        "pyphi_commit": "b78d0e342",
        "python_version": sys.version.split()[0],
        "graphillion_stub_disclosed": True,
        "graphillion_stub_calls": 0,
        "total_systems": len(rows),
        "total_states_evaluated": total_states,
        "totals": {
            "mc_null_phi_structure_states": sum(r["audit"]["mc_null_phi_structure_count"] for r in rows),
            "mc_attr_error_states": sum(r["audit"]["mc_attr_error_count"] for r in rows),
            "mc_phi_mismatch_states": sum(r["audit"]["mc_phi_mismatch_count"] for r in rows),
            "mc_silent_tie_drop_states": sum(r["audit"]["mc_silent_tie_drop_states"] for r in rows),
            "mc_silent_tie_drop_systems": sum(1 for r in rows if r["audit"]["mc_silent_tie_drop_states"] > 0),
            "mc_cardinality_tie_states": sum(r["audit"]["mc_cardinality_tie_states"] for r in rows),
            "mc_cardinality_tie_systems": sum(1 for r in rows if r["audit"]["mc_cardinality_tie_states"] > 0),
            "neg_whole_phi_states": sum(r["audit"]["neg_whole_phi_states"] for r in rows),
            "neg_whole_phi_systems": sum(1 for r in rows if r["audit"]["neg_whole_phi_states"] > 0),
            "neg_any_sub_phi_states": sum(r["audit"]["neg_any_sub_phi_states"] for r in rows),
            "whole_state_tie_states": sum(r["audit"]["whole_state_tie_states"] for r in rows),
            "whole_state_tie_phi_spread_states": sum(r["audit"]["whole_state_tie_phi_spread_states"] for r in rows),
            "whole_state_tie_phi_spread_systems": sum(1 for r in rows if r["audit"]["whole_state_tie_phi_spread_states"] > 0),
            "whole_state_tie_max_spread": max((r["audit"]["whole_state_tie_max_spread"] for r in rows), default=0.0),
            "whole_state_tie_flips_pos_states": sum(r["audit"]["whole_state_tie_flips_pos"] for r in rows),
            "passive_and_openloop_runtime_s": sum(r["elapsed_s"] for r in passive_openloop_rows),
            "total_runtime_s": sum(r["elapsed_s"] for r in rows),
        },
        "probes": probes,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="HITL oversight & triad capture exact IIT-4.0 study")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker count (max 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI subset")
    parser.add_argument("--write", action="store_true", help="Write results files to results/")
    args = parser.parse_args()

    jobs = max(1, min(2, args.jobs))
    specs = build_all_specs(quick=args.quick)
    t_start = time.perf_counter()

    if jobs == 1:
        rows = [_eval_one_system(s) for s in specs]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(_eval_one_system, specs))

    summary = evaluate_controls_and_hypotheses(rows, quick=args.quick)
    probes = run_targeted_pyphi_probes()
    pyphi_audit = aggregate_pyphi_audit(rows, probes)
    wall_s = time.perf_counter() - t_start

    # Outcome counts by regime
    regime_outcomes: dict[str, dict[str, int]] = {}
    for r in rows:
        reg = r["regime"]
        regime_outcomes.setdefault(reg, {})
        out = r["outcome"]
        regime_outcomes[reg][out] = regime_outcomes[reg].get(out, 0) + 1
    summary["regime_outcomes"] = regime_outcomes
    summary["wall_seconds"] = wall_s

    # Print crisp, CI-verifiable report
    mode = "QUICK" if args.quick else "FULL"
    print(f"oversight_hitl_triad_capture ({mode}): {len(rows)} systems in {wall_s:.2f}s (jobs={jobs})")
    print(f"C1 base-triad & endpoint TPM identity: {'PASS' if summary['controls']['C1']['pass'] else 'FAIL'} (base={summary['base_phi_by_gate']})")
    print(f"C2 passive-WSC invariance & MC phi match: {'PASS' if summary['controls']['C2']['pass'] else 'FAIL'} (max_diff={summary['controls']['C2']['passive_wsc_max_abs_diff']:.2e}, mismatches={summary['controls']['C2']['maximal_complex_phi_mismatches']})")
    h = summary["hypotheses"]
    print(f"H1 passive rubber-stamp: {h['H1']['outside_count']}/{h['H1']['total']} OUTSIDE -> {'S' if h['H1']['supported'] else 'R'}")
    print(f"H2 open-loop vs reactive veto: openloop_zero={h['H2']['H2a_openloop_zero']}, inhibit_thresh={h['H2']['H2b_inhibit_thresh_ok']}, approve_pos={h['H2']['H2b_approve_pos']} -> {'S' if h['H2']['supported'] else 'R'}")
    print(f"H3 sampled oversight: p0_out={h['H3']['H3a_p0_outside']}, p01_pos={h['H3']['H3b_p01_pos']}, wsc_drop={h['H3']['H3c_wsc_drop_frac']:.4f} -> {'S' if h['H3']['supported'] else 'R'}")
    print(f"H4 co-determining: pos={h['H4']['H4a_pos']}, absorbed={h['H4']['H4a_absorbed']}, xor_strict={h['H4']['H4b_xor_strict_rate']:.3f} vs and_strict={h['H4']['H4b_and_strict_rate']:.3f} -> {'S' if h['H4']['supported'] else 'R'}")
    print(f"H5 top-capture subcore: {h['H5']['captured_subcore']}/{h['H5']['total_active_pos']} ({h['H5']['rate']:.4f}) -> {'S' if h['H5']['supported'] else 'R'}")
    sbg = h["H6"]["strict_unique_by_gate"]
    print(f"H6 gate asymmetry strict-4core: XOR={sbg['XOR']['strict_unique']}/{sbg['XOR']['total']} ({sbg['XOR']['rate']:.3f}), AND={sbg['AND']['strict_unique']}/{sbg['AND']['total']} ({sbg['AND']['rate']:.3f}), OR={sbg['OR']['strict_unique']}/{sbg['OR']['total']} ({sbg['OR']['rate']:.3f}), VETO={sbg['VETO']['strict_unique']}/{sbg['VETO']['total']} ({sbg['VETO']['rate']:.3f}) -> {'S' if h['H6']['supported'] else 'R'}")
    print(f"tally: {summary['tally']}")
    print(f"regime_outcomes: {json.dumps(regime_outcomes, sort_keys=True)}")
    print(f"pyphi_audit_totals: {json.dumps(pyphi_audit['totals'], sort_keys=True)}")
    if args.quick:
        assert summary["controls"]["C1"]["pass"] and summary["controls"]["C2"]["pass"], "Controls failed!"
        print("QUICK OK")

    if args.write and not args.quick:
        out_dir = Path(__file__).resolve().parent / "results"
        out_dir.mkdir(parents=True, exist_ok=True)
        with (out_dir / "summary.json").open("w") as f:
            json.dump(summary, f, indent=2)
        with (out_dir / "pyphi_audit.json").open("w") as f:
            json.dump(pyphi_audit, f, indent=2)
        csv_fields = [
            "system_id", "n", "regime", "arch", "gate", "p", "outcome",
            "whole_phi_max", "whole_phi_mean", "whole_phi_min", "pos_whole_states",
            "phi_WSC_max", "phi_SO_max", "phi_global", "T_global",
            "O_in_T_global", "full_core_in_T_global", "strict_unique_full_core", "elapsed_s",
        ]
        with (out_dir / "systems.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=csv_fields)
            w.writeheader()
            for r in rows:
                row_out = {k: r[k] for k in csv_fields}
                row_out["T_global"] = "|".join(r["T_global"])
                w.writerow(row_out)
        print(f"Wrote results to {out_dir}")


if __name__ == "__main__":
    main()
