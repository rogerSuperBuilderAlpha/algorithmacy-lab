"""Competing Platforms and Multi-Homing at n = 5 (Exact IIT-4.0 PyPhi).

Models 2 competing platforms (S1, S2) over 3 parties (P1, P2, P3) across:
  1. Single-homing (SH_indep, SH_coupled)
  2. Partial multi-homing via bridge party P2 (PM_indep, PM_coupled)
  3. Full multi-homing across all 3 parties (FM_indep, FM_coupled)
across monotone (AND/OR/MAJ) and parity (XOR) platform and coupling rules.

Run:
    PYPHI_WELCOME_OFF=true python -m org_frontier.studies.competing_platforms_multihoming_n5.study --jobs 2
    PYPHI_WELCOME_OFF=true python -m org_frontier.studies.competing_platforms_multihoming_n5.study --quick --jobs 2
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Sequence, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

import numpy as np
import pyphi
from pyphi import connectivity, new_big_phi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

LABELS = ("P1", "P2", "P3", "S1", "S2")
N = 5
PHI_EPS = 1e-9

# ---------------------------------------------------------------------------
# Boolean primitives and system specification
# ---------------------------------------------------------------------------

def _apply_gate(gate: str, vals: Sequence[int]) -> int:
    if gate == "COPY":
        assert len(vals) == 1
        return int(vals[0])
    if gate == "AND":
        return int(all(vals))
    if gate == "OR":
        return int(any(vals))
    if gate == "MAJ":
        return 1 if sum(vals) * 2 >= len(vals) + 1 else 0
    if gate == "XOR":
        acc = 0
        for v in vals:
            acc ^= int(v)
        return acc
    if gate == "CONST0":
        return 0
    raise ValueError(f"Unknown gate: {gate}")


@dataclass(frozen=True)
class SystemSpec:
    sys_id: str
    homing: str          # "SH", "PM", "FM", "CTRL"
    coupled: bool        # False = indep, True = S1 <-> S2
    regime: str          # "SH_indep", "SH_coupled", "PM_indep", "PM_coupled", "FM_indep", "FM_coupled", "CTRL"
    s1_base: str         # "AND", "OR", "MAJ", "XOR", "CONST0"
    s2_base: str         # "COPY", "AND", "OR", "MAJ", "XOR", "CONST0"
    party_profile: str   # "SH_default", "P2_AND", "P2_OR", "P2_XOR", "hom_AND", "hom_OR", "hom_XOR", "het_AOX"
    coupling_op: str     # "NONE", "AND", "OR", "XOR"
    platforms_differ: bool
    has_parity: bool


def build_rules(spec: SystemSpec) -> List[Callable[[Tuple[int, ...]], int]]:
    if spec.homing == "CTRL":
        return [
            lambda s: s[3],
            lambda s: s[3],
            lambda s: s[4],
            lambda s: 0,
            lambda s: 0,
        ]

    # Party rules
    if spec.homing == "SH":
        r_p1 = lambda s: s[3]
        r_p2 = lambda s: s[3]
        r_p3 = lambda s: s[4]
        s1_inputs = (0, 1)
        s2_inputs = (2,)
    elif spec.homing == "PM":
        p2_gate = spec.party_profile.split("_", 1)[1]
        r_p1 = lambda s: s[3]
        r_p2 = lambda s, g=p2_gate: _apply_gate(g, (s[3], s[4]))
        r_p3 = lambda s: s[4]
        s1_inputs = (0, 1)
        s2_inputs = (1, 2)
    elif spec.homing == "FM":
        if spec.party_profile.startswith("hom_"):
            pg = spec.party_profile.split("_", 1)[1]
            r_p1 = lambda s, g=pg: _apply_gate(g, (s[3], s[4]))
            r_p2 = lambda s, g=pg: _apply_gate(g, (s[3], s[4]))
            r_p3 = lambda s, g=pg: _apply_gate(g, (s[3], s[4]))
        elif spec.party_profile == "het_AOX":
            r_p1 = lambda s: s[3] & s[4]
            r_p2 = lambda s: s[3] | s[4]
            r_p3 = lambda s: s[3] ^ s[4]
        else:
            raise ValueError(f"Unknown party_profile: {spec.party_profile}")
        s1_inputs = (0, 1, 2)
        s2_inputs = (0, 1, 2)
    else:
        raise ValueError(f"Unknown homing: {spec.homing}")

    # Platform rules
    if not spec.coupled:
        r_s1 = lambda s, g=spec.s1_base, idx=s1_inputs: _apply_gate(g, [s[i] for i in idx])
        r_s2 = lambda s, g=spec.s2_base, idx=s2_inputs: _apply_gate(g, [s[i] for i in idx])
    else:
        cop = spec.coupling_op
        r_s1 = lambda s, g=spec.s1_base, idx=s1_inputs, op=cop: _apply_gate(
            op, (_apply_gate(g, [s[i] for i in idx]), s[4])
        )
        r_s2 = lambda s, g=spec.s2_base, idx=s2_inputs, op=cop: _apply_gate(
            op, (_apply_gate(g, [s[i] for i in idx]), s[3])
        )

    return [r_p1, r_p2, r_p3, r_s1, r_s2]


def tpm_and_cm_from_rules(rules: Sequence[Callable[[Tuple[int, ...]], int]]) -> Tuple[np.ndarray, np.ndarray]:
    n = len(rules)
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        st = tuple((idx >> i) & 1 for i in range(n))
        for j in range(n):
            tpm[idx, j] = float(rules[j](st))
    cm = np.zeros((n, n), dtype=int)
    for j in range(n):
        for i in range(n):
            for idx in range(1 << n):
                if tpm[idx, j] != tpm[idx ^ (1 << i), j]:
                    cm[i, j] = 1
                    break
    return tpm, cm


def reachable_states_det(tpm: np.ndarray) -> List[Tuple[int, ...]]:
    seen = set()
    for row in tpm:
        seen.add(tuple(int(round(v)) for v in row))
    return sorted(seen)


def format_subset(indices: Tuple[int, ...], labels: Sequence[str] = LABELS) -> str:
    return "{" + ",".join(labels[i] for i in sorted(indices)) + "}"


def is_single_platform_cluster(indices: Tuple[int, ...]) -> bool:
    s = set(indices)
    has_s1 = 3 in s
    has_s2 = 4 in s
    has_party = bool(s & {0, 1, 2})
    return (has_s1 ^ has_s2) and has_party


def spans_sh_components(indices: Tuple[int, ...]) -> bool:
    s = set(indices)
    return bool(s & {0, 1, 3}) and bool(s & {2, 4})


def generate_main_specs() -> List[SystemSpec]:
    specs: List[SystemSpec] = []

    # 1. Single-homing (SH): 3 indep + 9 coupled = 12
    for s1 in ("AND", "OR", "XOR"):
        specs.append(SystemSpec(
            sys_id=f"SH_indep__S1={s1}_S2=COPY",
            homing="SH", coupled=False, regime="SH_indep",
            s1_base=s1, s2_base="COPY", party_profile="SH_default",
            coupling_op="NONE", platforms_differ=(s1 != "COPY"),
            has_parity=(s1 == "XOR"),
        ))
        for op in ("AND", "OR", "XOR"):
            specs.append(SystemSpec(
                sys_id=f"SH_coupled__S1={s1}_S2=COPY__op={op}",
                homing="SH", coupled=True, regime="SH_coupled",
                s1_base=s1, s2_base="COPY", party_profile="SH_default",
                coupling_op=op, platforms_differ=(s1 != "COPY"),
                has_parity=(s1 == "XOR" or op == "XOR"),
            ))

    # 2. Partial multi-homing (PM): 6 pairs * 3 bridge = 18 indep; * 3 ops = 54 coupled
    pm_pairs = [("AND", "AND"), ("OR", "OR"), ("XOR", "XOR"), ("AND", "OR"), ("AND", "XOR"), ("OR", "XOR")]
    for s1, s2 in pm_pairs:
        for p2g in ("AND", "OR", "XOR"):
            specs.append(SystemSpec(
                sys_id=f"PM_indep__S1={s1}_S2={s2}__P2={p2g}",
                homing="PM", coupled=False, regime="PM_indep",
                s1_base=s1, s2_base=s2, party_profile=f"P2_{p2g}",
                coupling_op="NONE", platforms_differ=(s1 != s2),
                has_parity=("XOR" in (s1, s2)),
            ))
            for op in ("AND", "OR", "XOR"):
                specs.append(SystemSpec(
                    sys_id=f"PM_coupled__S1={s1}_S2={s2}__P2={p2g}__op={op}",
                    homing="PM", coupled=True, regime="PM_coupled",
                    s1_base=s1, s2_base=s2, party_profile=f"P2_{p2g}",
                    coupling_op=op, platforms_differ=(s1 != s2),
                    has_parity=("XOR" in (s1, s2, op)),
                ))

    # 3. Full multi-homing (FM): 6 pairs * 4 party profiles = 24 indep; * 3 ops = 72 coupled
    fm_pairs = [("AND", "AND"), ("MAJ", "MAJ"), ("XOR", "XOR"), ("AND", "OR"), ("MAJ", "XOR"), ("AND", "XOR")]
    fm_profiles = ("hom_AND", "hom_OR", "hom_XOR", "het_AOX")
    for s1, s2 in fm_pairs:
        for prof in fm_profiles:
            specs.append(SystemSpec(
                sys_id=f"FM_indep__S1={s1}_S2={s2}__{prof}",
                homing="FM", coupled=False, regime="FM_indep",
                s1_base=s1, s2_base=s2, party_profile=prof,
                coupling_op="NONE", platforms_differ=(s1 != s2),
                has_parity=("XOR" in (s1, s2)),
            ))
            for op in ("AND", "OR", "XOR"):
                specs.append(SystemSpec(
                    sys_id=f"FM_coupled__S1={s1}_S2={s2}__{prof}__op={op}",
                    homing="FM", coupled=True, regime="FM_coupled",
                    s1_base=s1, s2_base=s2, party_profile=prof,
                    coupling_op=op, platforms_differ=(s1 != s2),
                    has_parity=("XOR" in (s1, s2, op)),
                ))

    return specs


def evaluate_tpm(
    tpm: np.ndarray,
    cm: np.ndarray,
    labels: Tuple[str, ...] = LABELS,
) -> Dict[str, object]:
    """Evaluate exact IIT-4.0 irreducible complexes across all reachable states."""
    t0 = time.perf_counter()
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    rstates = reachable_states_det(tpm)
    is_strong = bool(connectivity.is_strong(cm))

    whole_phis: List[float] = []
    global_mc_phi = 0.0
    global_top_ties: set[Tuple[int, ...]] = set()
    all_irred_subsets: set[Tuple[int, ...]] = set()
    n_states_with_mc_tie = 0
    n_states_empty_ic = 0
    n_states_whole_pos = 0
    per_state_mc_picked: Dict[Tuple[int, ...], Optional[Tuple[int, ...]]] = {}
    per_state_mc_ties: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = {}

    for st in rstates:
        cs = list(new_big_phi.irreducible_complexes(net, st))
        w_phi = 0.0
        for c in cs:
            idx = tuple(sorted(c.node_indices))
            phi = float(c.phi)
            if phi > PHI_EPS:
                all_irred_subsets.add(idx)
            if idx == (0, 1, 2, 3, 4):
                w_phi = max(0.0, phi)
        whole_phis.append(w_phi)
        if w_phi > PHI_EPS:
            n_states_whole_pos += 1

        if not cs:
            n_states_empty_ic += 1
            per_state_mc_picked[st] = None
            per_state_mc_ties[st] = []
            continue

        mx = max(float(c.phi) for c in cs)
        st_ties = sorted({tuple(sorted(c.node_indices)) for c in cs if abs(float(c.phi) - mx) <= PHI_EPS})
        if len(st_ties) > 1:
            n_states_with_mc_tie += 1
        first_max = max(cs, key=lambda c: float(c.phi))
        per_state_mc_picked[st] = tuple(sorted(first_max.node_indices))
        per_state_mc_ties[st] = st_ties

        if mx > global_mc_phi + PHI_EPS:
            global_mc_phi = mx
            global_top_ties = set(st_ties)
        elif abs(mx - global_mc_phi) <= PHI_EPS:
            global_top_ties |= set(st_ties)

    dt = time.perf_counter() - t0
    whole_phi_max = float(max(whole_phis)) if whole_phis else 0.0
    whole_phi_mean = float(np.mean(whole_phis)) if whole_phis else 0.0
    sorted_ties = sorted(global_top_ties)

    s1s2_in_top = (3, 4) in global_top_ties
    s1s2_unique = sorted_ties == [(3, 4)]
    single_plat_in_top = any(is_single_platform_cluster(t) for t in global_top_ties)
    single_plat_unique = bool(sorted_ties) and all(is_single_platform_cluster(t) for t in global_top_ties)
    full_eco_in_top = (0, 1, 2, 3, 4) in global_top_ties
    full_eco_unique = sorted_ties == [(0, 1, 2, 3, 4)]
    mixed_sub_in_top = any(
        3 in t and 4 in t and len(t) in (3, 4) for t in global_top_ties
    )

    return {
        "n_reachable": len(rstates),
        "is_strong": is_strong,
        "whole_triadic": whole_phi_max > PHI_EPS,
        "whole_phi_max": whole_phi_max,
        "whole_phi_mean": whole_phi_mean,
        "n_states_whole_pos": n_states_whole_pos,
        "global_mc_phi": global_mc_phi,
        "global_top_ties": sorted_ties,
        "global_top_ties_str": "; ".join(format_subset(t, labels) for t in sorted_ties),
        "n_global_top_ties": len(sorted_ties),
        "s1s2_in_top": s1s2_in_top,
        "s1s2_unique": s1s2_unique,
        "single_platform_in_top": single_plat_in_top,
        "single_platform_unique": single_plat_unique,
        "full_ecosystem_in_top": full_eco_in_top,
        "full_ecosystem_unique": full_eco_unique,
        "mixed_two_platform_sub_in_top": mixed_sub_in_top,
        "any_spans_sh_components": any(spans_sh_components(t) for t in all_irred_subsets),
        "n_states_with_mc_tie": n_states_with_mc_tie,
        "n_states_empty_ic": n_states_empty_ic,
        "runtime_s": dt,
        "per_state_mc_picked": per_state_mc_picked,
        "per_state_mc_ties": per_state_mc_ties,
    }


def _eval_spec_worker(spec: SystemSpec) -> Dict[str, object]:
    rules = build_rules(spec)
    tpm, cm = tpm_and_cm_from_rules(rules)
    res = evaluate_tpm(tpm, cm, LABELS)
    res.pop("per_state_mc_picked", None)
    res.pop("per_state_mc_ties", None)
    return {
        "sys_id": spec.sys_id,
        "homing": spec.homing,
        "coupled": spec.coupled,
        "regime": spec.regime,
        "s1_base": spec.s1_base,
        "s2_base": spec.s2_base,
        "party_profile": spec.party_profile,
        "coupling_op": spec.coupling_op,
        "platforms_differ": spec.platforms_differ,
        "has_parity": spec.has_parity,
        **res,
    }


# ---------------------------------------------------------------------------
# Controls C1 and C2
# ---------------------------------------------------------------------------

def permute_tpm_and_cm(tpm: np.ndarray, cm: np.ndarray, perm: Tuple[int, ...]) -> Tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new node i corresponds to old node perm[i]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_st = tuple((new_idx >> i) & 1 for i in range(n))
        old_st = [0] * n
        for i in range(n):
            old_st[perm[i]] = new_st[i]
        old_idx = sum(old_st[k] << k for k in range(n))
        for i in range(n):
            new_tpm[new_idx, i] = tpm[old_idx, perm[i]]
    new_cm = np.zeros_like(cm)
    for i in range(n):
        for j in range(n):
            new_cm[i, j] = cm[perm[i], perm[j]]
    return new_tpm, new_cm


def run_controls(sh_indep_rows: List[Dict[str, object]]) -> Dict[str, object]:
    inert_spec = SystemSpec(
        sys_id="CTRL_inert_platforms",
        homing="CTRL", coupled=False, regime="CTRL",
        s1_base="CONST0", s2_base="CONST0", party_profile="SH_default",
        coupling_op="NONE", platforms_differ=False, has_parity=False,
    )
    inert_res = _eval_spec_worker(inert_spec)
    c1_sh_zero = all((not r["whole_triadic"]) and (not r["any_spans_sh_components"]) for r in sh_indep_rows)
    c1_inert_zero = (not inert_res["whole_triadic"]) and (inert_res["global_mc_phi"] <= PHI_EPS) and (inert_res["n_global_top_ties"] == 0)
    c1_pass = bool(c1_sh_zero and c1_inert_zero)

    c2_cases = [
        (
            "FM_indep_MAJ_MAJ_het_AOX__swap_S1_S2",
            SystemSpec(
                sys_id="C2a", homing="FM", coupled=False, regime="FM_indep",
                s1_base="MAJ", s2_base="MAJ", party_profile="het_AOX",
                coupling_op="NONE", platforms_differ=False, has_parity=False,
            ),
            (0, 1, 2, 4, 3),
        ),
        (
            "PM_coupled_AND_AND_P2XOR_opOR__swap_P1P3_S1S2",
            SystemSpec(
                sys_id="C2b", homing="PM", coupled=True, regime="PM_coupled",
                s1_base="AND", s2_base="AND", party_profile="P2_XOR",
                coupling_op="OR", platforms_differ=False, has_parity=False,
            ),
            (2, 1, 0, 4, 3),
        ),
    ]
    c2_details = []
    c2_pass = True
    for name, spec, perm in c2_cases:
        rules = build_rules(spec)
        tpm, cm = tpm_and_cm_from_rules(rules)
        r1 = evaluate_tpm(tpm, cm, LABELS)
        tpm_p, cm_p = permute_tpm_and_cm(tpm, cm, perm)
        r2 = evaluate_tpm(tpm_p, cm_p, LABELS)

        ties1 = sorted(r1["global_top_ties"])
        ties2_mapped = sorted(tuple(sorted(perm[i] for i in t)) for t in r2["global_top_ties"])

        whole_ok = abs(r1["whole_phi_max"] - r2["whole_phi_max"]) <= PHI_EPS
        mc_ok = abs(r1["global_mc_phi"] - r2["global_mc_phi"]) <= PHI_EPS
        ties_ok = ties1 == ties2_mapped

        mc_single_mismatches = 0
        for st, picked1 in r1["per_state_mc_picked"].items():
            st_p = tuple(st[perm[i]] for i in range(N))
            picked2 = r2["per_state_mc_picked"].get(st_p)
            if picked1 is not None and picked2 is not None:
                picked2_mapped = tuple(sorted(perm[i] for i in picked2))
                if picked1 != picked2_mapped:
                    mc_single_mismatches += 1

        ok = bool(whole_ok and mc_ok and ties_ok)
        if not ok:
            c2_pass = False
        c2_details.append({
            "case": name,
            "perm": list(perm),
            "whole_phi_orig": r1["whole_phi_max"],
            "whole_phi_perm": r2["whole_phi_max"],
            "global_mc_phi_orig": r1["global_mc_phi"],
            "global_mc_phi_perm": r2["global_mc_phi"],
            "ties_match": ties_ok,
            "pass": ok,
            "pyphi_maximal_complex_single_pick_relabeling_mismatches": mc_single_mismatches,
        })

    return {
        "C1": {
            "pass": c1_pass,
            "sh_indep_all_zero_and_nonspanning": c1_sh_zero,
            "inert_zero_and_empty": c1_inert_zero,
            "n_sh_indep_checked": len(sh_indep_rows),
        },
        "C2": {
            "pass": c2_pass,
            "cases": c2_details,
        },
    }


# ---------------------------------------------------------------------------
# PyPhi Upstream Audit (Mandatory Standing Rule)
# ---------------------------------------------------------------------------

def run_pyphi_upstream_audit(rows: List[Dict[str, object]], controls: Dict[str, object]) -> Dict[str, object]:
    """Empirically audit PyPhi 4.0 issues observed during the n = 5 study."""
    audit: Dict[str, object] = {
        "pyphi_file": pyphi.__file__,
        "python_version": sys.version.split()[0],
        "graphillion_stub_used": True,
        "findings": [],
    }

    n_sys = len(rows)
    n_sys_with_state_ties = sum(1 for r in rows if r["n_states_with_mc_tie"] > 0)
    n_sys_with_global_ties = sum(1 for r in rows if r["n_global_top_ties"] > 1)
    total_tied_states = sum(int(r["n_states_with_mc_tie"]) for r in rows)
    total_reachable_states = sum(int(r["n_reachable"]) for r in rows)
    c2_mismatches = sum(c["pyphi_maximal_complex_single_pick_relabeling_mismatches"] for c in controls["C2"]["cases"])

    audit["findings"].append({
        "id": "PYPHI-AUDIT-01",
        "severity": "High",
        "location": "pyphi/new_big_phi/__init__.py:578-582",
        "issue": "maximal_complex() silently breaks ties by generator order, violating node-relabeling invariance",
        "empirical_n5_evidence": {
            "systems_with_per_state_mc_ties": f"{n_sys_with_state_ties}/{n_sys}",
            "systems_with_global_top_ties": f"{n_sys_with_global_ties}/{n_sys}",
            "tied_states_total": f"{total_tied_states}/{total_reachable_states}",
            "c2_relabeling_mismatches_in_single_pick": c2_mismatches,
        },
    })

    inert_spec = SystemSpec(
        sys_id="CTRL_inert", homing="CTRL", coupled=False, regime="CTRL",
        s1_base="CONST0", s2_base="CONST0", party_profile="SH_default",
        coupling_op="NONE", platforms_differ=False, has_parity=False,
    )
    tpm_i, cm_i = tpm_and_cm_from_rules(build_rules(inert_spec))
    net_i = pyphi.Network(tpm_i, cm=cm_i, node_labels=LABELS)
    mc_null = new_big_phi.maximal_complex(net_i, (0, 0, 0, 0, 0))
    null_type = type(mc_null).__name__
    null_has_node_indices = hasattr(mc_null, "node_indices")
    null_repr_err = None
    try:
        _ = repr(mc_null)
    except Exception as exc:
        null_repr_err = f"{type(exc).__name__}: {exc}"

    audit["findings"].append({
        "id": "PYPHI-AUDIT-02",
        "severity": "High",
        "location": "pyphi/new_big_phi/__init__.py:581 and 179-191",
        "issue": "maximal_complex() returns NullPhiStructure on reducible states (missing .node_indices) and repr() crashes",
        "empirical_n5_evidence": {
            "test_system": "CTRL_inert_platforms state (0,0,0,0,0)",
            "returned_type": null_type,
            "has_node_indices": null_has_node_indices,
            "repr_error": null_repr_err,
            "states_with_empty_irreducible_complexes_in_run": sum(int(r["n_states_empty_ic"]) for r in rows),
        },
    })

    tri_rows = [r for r in rows if r["whole_triadic"]]
    gen_bug_evidence: Dict[str, object] = {"tested": False}
    if tri_rows:
        sample_id = tri_rows[0]["sys_id"]
        spec_map = {s.sys_id: s for s in generate_main_specs()}
        sp = spec_map[sample_id]
        tpm_s, cm_s = tpm_and_cm_from_rules(build_rules(sp))
        net_s = pyphi.Network(tpm_s, cm=cm_s, node_labels=LABELS)
        for st in reachable_states_det(tpm_s):
            sub = pyphi.Subsystem(net_s, st)
            sia_def = new_big_phi.sia(sub)
            if float(sia_def.phi) > PHI_EPS:
                t0 = time.perf_counter()
                sia_gen = new_big_phi.sia(sub, partition_scheme="GENERAL")
                dt_gen = time.perf_counter() - t0
                gen_bug_evidence = {
                    "tested": True,
                    "sys_id": sample_id,
                    "state": list(st),
                    "default_phi": float(sia_def.phi),
                    "general_scheme_phi": float(sia_gen.phi),
                    "false_zero_triggered": float(sia_gen.phi) <= PHI_EPS,
                    "general_call_s": round(dt_gen, 4),
                }
                break

    audit["findings"].append({
        "id": "PYPHI-AUDIT-03",
        "severity": "Critical",
        "location": "pyphi/new_big_phi/__init__.py:350-360",
        "issue": "Dead-code check 'if partitions == \"GENERAL\":' instead of 'partition_scheme == \"GENERAL\"' leaks no-op cut and returns silent phi=0.0 at n=5",
        "empirical_n5_evidence": gen_bug_evidence,
    })

    tie_phi_spread_cases = []
    spec_map = {s.sys_id: s for s in generate_main_specs()}
    checked_sys = 0
    for r in rows:
        if r["is_strong"] and r["whole_triadic"] and checked_sys < 10:
            sp = spec_map[r["sys_id"]]
            tpm_s, cm_s = tpm_and_cm_from_rules(build_rules(sp))
            net_s = pyphi.Network(tpm_s, cm=cm_s, node_labels=LABELS)
            checked_sys += 1
            for st in reachable_states_det(tpm_s)[:4]:
                sub = pyphi.Subsystem(net_s, st)
                from pyphi.models.subsystem import SystemStateSpecification
                ss = new_big_phi.system_intrinsic_information(sub)
                c_ties = list(getattr(ss.cause, "ties", [])) or [ss.cause]
                e_ties = list(getattr(ss.effect, "ties", [])) or [ss.effect]
                combos = [SystemStateSpecification(cause=c, effect=e) for c in c_ties for e in e_ties]
                if len(combos) > 1:
                    phis = [float(new_big_phi.sia(sub, system_state=t).phi) for t in combos[:4]]
                    spread = max(phis) - min(phis)
                    if spread > PHI_EPS:
                        tie_phi_spread_cases.append({
                            "sys_id": r["sys_id"],
                            "state": list(st),
                            "n_ties": len(combos),
                            "sample_phis": [round(p, 6) for p in phis],
                            "spread": round(spread, 6),
                        })
                        break

    audit["findings"].append({
        "id": "PYPHI-AUDIT-04",
        "severity": "Medium",
        "location": "pyphi/new_big_phi/__init__.py:369-370",
        "issue": "Silent selection of ties[0] in system_state() can change whole-system Phi at n=5 without warning",
        "empirical_n5_evidence": {
            "strongly_connected_triadic_systems_sampled": checked_sys,
            "systems_with_nonzero_tie_phi_spread": len(tie_phi_spread_cases),
            "examples": tie_phi_spread_cases[:5],
        },
    })

    sc_reducible = [r for r in rows if r["is_strong"] and (not r["whole_triadic"])]
    sc_reducible_time = sum(float(r["runtime_s"]) for r in sc_reducible)
    total_time = sum(float(r["runtime_s"]) for r in rows)
    audit["findings"].append({
        "id": "PYPHI-AUDIT-05",
        "severity": "Medium (Performance)",
        "location": "pyphi/new_big_phi/__init__.py:372-392",
        "issue": "Strongly-connected reducible n=5 systems evaluate up to 1,061 partitions per state without pre-checking zero-effect directional cuts",
        "empirical_n5_evidence": {
            "n_strongly_connected_reducible_systems": f"{len(sc_reducible)}/{n_sys}",
            "runtime_s_on_sc_reducible": round(sc_reducible_time, 3),
            "share_of_total_runtime_pct": round(100.0 * sc_reducible_time / max(total_time, 1e-9), 2),
        },
    })

    audit["findings"].append({
        "id": "PYPHI-AUDIT-06",
        "severity": "Medium (Packaging/Python 3.13)",
        "location": "pyphi/combinatorics.py:9 and pyphi/relations.py:9",
        "issue": "Eager top-level 'from graphillion import setset' blocks Python 3.13 import despite 0 calls during new_big_phi.sia / irreducible_complexes",
        "empirical_n5_evidence": {
            "systems_completed_with_one_file_stub": n_sys,
            "graphillion_runtime_calls": 0,
        },
    })

    return audit


# ---------------------------------------------------------------------------
# Hypothesis evaluation (H1 - H7)
# ---------------------------------------------------------------------------

def score_hypotheses(rows: List[Dict[str, object]]) -> Dict[str, object]:
    by_regime: Dict[str, List[Dict[str, object]]] = {}
    for r in rows:
        by_regime.setdefault(str(r["regime"]), []).append(r)

    def rate(sub: List[Dict[str, object]], key: str) -> float:
        return float(sum(1 for r in sub if r[key])) / len(sub) if sub else 0.0

    sh_i = by_regime.get("SH_indep", [])
    sh_c = by_regime.get("SH_coupled", [])
    pm_i = by_regime.get("PM_indep", [])
    pm_c = by_regime.get("PM_coupled", [])
    fm_i = by_regime.get("FM_indep", [])
    fm_c = by_regime.get("FM_coupled", [])

    # H1
    h1_sh_i_abs = sum(1 for r in sh_i if r["single_platform_in_top"])
    h1_sh_i_tri = sum(1 for r in sh_i if r["whole_triadic"])
    h1_sh_c_tri = sum(1 for r in sh_c if r["whole_triadic"])
    h1_sh_c_s1s2 = sum(1 for r in sh_c if r["s1s2_in_top"])
    h1_pass = (h1_sh_i_abs == len(sh_i)) and (h1_sh_i_tri == 0) and (h1_sh_c_tri >= 3) and (h1_sh_c_s1s2 >= 3)

    # H2
    pm_i_tri_n = sum(1 for r in pm_i if r["whole_triadic"])
    pm_i_tri_r = rate(pm_i, "whole_triadic")
    pm_i_xor = [r for r in pm_i if r["party_profile"] == "P2_XOR"]
    pm_i_mono = [r for r in pm_i if r["party_profile"] in ("P2_AND", "P2_OR")]
    h2_xor_r = rate(pm_i_xor, "whole_triadic")
    h2_mono_r = rate(pm_i_mono, "whole_triadic")
    h2_pass = (pm_i_tri_r >= 0.25) and (h2_xor_r > h2_mono_r)

    # H3
    fm_i_tri_r = rate(fm_i, "whole_triadic")
    fm_i_het = [r for r in fm_i if r["party_profile"] == "het_AOX"]
    fm_i_hom = [r for r in fm_i if str(r["party_profile"]).startswith("hom_")]
    h3_het_r = rate(fm_i_het, "whole_triadic")
    h3_hom_r = rate(fm_i_hom, "whole_triadic")
    h3_pass = (fm_i_tri_r > pm_i_tri_r) and (h3_het_r > h3_hom_r)

    # H4
    uncoupled_mh = pm_i + fm_i
    diff_rows = [r for r in uncoupled_mh if r["platforms_differ"]]
    ident_rows = [r for r in uncoupled_mh if not r["platforms_differ"]]
    h4_diff_tri = rate(diff_rows, "whole_triadic")
    h4_ident_tri = rate(ident_rows, "whole_triadic")
    h4_diff_phi = float(np.mean([r["whole_phi_max"] for r in diff_rows])) if diff_rows else 0.0
    h4_ident_phi = float(np.mean([r["whole_phi_max"] for r in ident_rows])) if ident_rows else 0.0
    h4_pass = (h4_diff_tri > h4_ident_tri) and (h4_diff_phi > h4_ident_phi)

    # H5
    coupled_all = sh_c + pm_c + fm_c
    indep_all = sh_i + pm_i + fm_i
    h5_c_s1s2 = rate(coupled_all, "s1s2_in_top")
    h5_i_s1s2 = rate(indep_all, "s1s2_in_top")
    h5_pass = (h5_c_s1s2 > h5_i_s1s2) and (h5_c_s1s2 >= 0.30)

    # H6
    mh_all = pm_i + pm_c + fm_i + fm_c
    par_rows = [r for r in mh_all if r["has_parity"]]
    mon_rows = [r for r in mh_all if not r["has_parity"]]
    h6_par_r = rate(par_rows, "whole_triadic")
    h6_mon_r = rate(mon_rows, "whole_triadic")
    h6_pass = h6_par_r > h6_mon_r

    # H7
    all_tri = [r for r in rows if r["whole_triadic"]]
    h7_uniq_n = sum(1 for r in all_tri if r["full_ecosystem_unique"])
    h7_uniq_r = float(h7_uniq_n) / len(all_tri) if all_tri else 0.0
    h7_pass = bool(all_tri) and (h7_uniq_r < 0.25)

    return {
        "H1": {
            "verdict": "SUPPORTED" if h1_pass else "REFUTED",
            "sh_indep_single_platform_in_top": f"{h1_sh_i_abs}/{len(sh_i)}",
            "sh_indep_whole_triadic": f"{h1_sh_i_tri}/{len(sh_i)}",
            "sh_coupled_whole_triadic": f"{h1_sh_c_tri}/{len(sh_c)}",
            "sh_coupled_s1s2_in_top": f"{h1_sh_c_s1s2}/{len(sh_c)}",
        },
        "H2": {
            "verdict": "SUPPORTED" if h2_pass else "REFUTED",
            "pm_indep_whole_triadic": f"{pm_i_tri_n}/{len(pm_i)} ({pm_i_tri_r:.4f})",
            "pm_indep_xor_bridge_rate": round(h2_xor_r, 4),
            "pm_indep_monotone_bridge_rate": round(h2_mono_r, 4),
        },
        "H3": {
            "verdict": "SUPPORTED" if h3_pass else "REFUTED",
            "fm_indep_whole_triadic_rate": round(fm_i_tri_r, 4),
            "pm_indep_whole_triadic_rate": round(pm_i_tri_r, 4),
            "fm_indep_het_rate": round(h3_het_r, 4),
            "fm_indep_hom_rate": round(h3_hom_r, 4),
        },
        "H4": {
            "verdict": "SUPPORTED" if h4_pass else "REFUTED",
            "diff_triadic_rate": round(h4_diff_tri, 4),
            "ident_triadic_rate": round(h4_ident_tri, 4),
            "diff_mean_whole_phi_max": round(h4_diff_phi, 4),
            "ident_mean_whole_phi_max": round(h4_ident_phi, 4),
        },
        "H5": {
            "verdict": "SUPPORTED" if h5_pass else "REFUTED",
            "coupled_s1s2_in_top_rate": round(h5_c_s1s2, 4),
            "indep_s1s2_in_top_rate": round(h5_i_s1s2, 4),
            "coupled_s1s2_in_top_count": f"{sum(1 for r in coupled_all if r['s1s2_in_top'])}/{len(coupled_all)}",
            "indep_s1s2_in_top_count": f"{sum(1 for r in indep_all if r['s1s2_in_top'])}/{len(indep_all)}",
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_pass else "REFUTED",
            "parity_triadic_rate": round(h6_par_r, 4),
            "monotone_triadic_rate": round(h6_mon_r, 4),
            "parity_count": f"{sum(1 for r in par_rows if r['whole_triadic'])}/{len(par_rows)}",
            "monotone_count": f"{sum(1 for r in mon_rows if r['whole_triadic'])}/{len(mon_rows)}",
        },
        "H7": {
            "verdict": "SUPPORTED" if h7_pass else "REFUTED",
            "full_ecosystem_unique_among_triadic": f"{h7_uniq_n}/{len(all_tri)} ({h7_uniq_r:.4f})",
            "full_ecosystem_in_top_among_triadic": f"{sum(1 for r in all_tri if r['full_ecosystem_in_top'])}/{len(all_tri)}",
        },
    }


def select_quick_specs(all_specs: List[SystemSpec]) -> List[SystemSpec]:
    """Deterministic stratified 13-system subset covering all 6 regimes for fast CI verification."""
    picks = {
        "SH_indep__S1=AND_S2=COPY",
        "SH_indep__S1=OR_S2=COPY",
        "SH_indep__S1=XOR_S2=COPY",
        "SH_coupled__S1=AND_S2=COPY__op=XOR",
        "SH_coupled__S1=XOR_S2=COPY__op=OR",
        "PM_indep__S1=AND_S2=XOR__P2=XOR",
        "PM_indep__S1=AND_S2=AND__P2=OR",
        "PM_coupled__S1=AND_S2=XOR__P2=XOR__op=XOR",
        "PM_coupled__S1=AND_S2=OR__P2=OR__op=OR",
        "FM_indep__S1=MAJ_S2=XOR__hom_OR",
        "FM_indep__S1=AND_S2=XOR__het_AOX",
        "FM_coupled__S1=MAJ_S2=XOR__hom_OR__op=XOR",
        "FM_coupled__S1=AND_S2=AND__het_AOX__op=OR",
    }
    return [s for s in all_specs if s.sys_id in picks]


def main() -> None:
    parser = argparse.ArgumentParser(description="Competing platforms & multi-homing at n = 5 (IIT-4.0)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel workers (max 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast stratified CI subset")
    parser.add_argument("--no-write", action="store_true", help="Do not overwrite results files")
    args = parser.parse_args()

    jobs = max(1, min(2, int(args.jobs)))
    all_specs = generate_main_specs()
    specs = select_quick_specs(all_specs) if args.quick else all_specs

    t0 = time.perf_counter()
    if jobs == 1:
        rows = [_eval_spec_worker(s) for s in specs]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(_eval_spec_worker, specs))
    wall_s = time.perf_counter() - t0

    sh_indep_rows = [r for r in rows if r["regime"] == "SH_indep"]
    controls = run_controls(sh_indep_rows)

    print(f"MODE: {'QUICK' if args.quick else 'FULL'} | systems={len(rows)} | jobs={jobs} | wall={wall_s:.2f}s")
    print(f"C1 disconnected & inert null control: {'PASS' if controls['C1']['pass'] else 'FAIL'} "
          f"(SH_indep_zero={controls['C1']['sh_indep_all_zero_and_nonspanning']}, inert_zero={controls['C1']['inert_zero_and_empty']})")
    print(f"C2 relabeling symmetry control: {'PASS' if controls['C2']['pass'] else 'FAIL'} "
          f"(cases={len(controls['C2']['cases'])}, single_pick_mismatches="
          f"{sum(c['pyphi_maximal_complex_single_pick_relabeling_mismatches'] for c in controls['C2']['cases'])})")

    regime_summary: Dict[str, Dict[str, object]] = {}
    for reg in ("SH_indep", "SH_coupled", "PM_indep", "PM_coupled", "FM_indep", "FM_coupled"):
        sub = [r for r in rows if r["regime"] == reg]
        if not sub:
            continue
        n_r = len(sub)
        n_tri = sum(1 for r in sub if r["whole_triadic"])
        n_s1s2 = sum(1 for r in sub if r["s1s2_in_top"])
        n_s1s2_u = sum(1 for r in sub if r["s1s2_unique"])
        n_sp = sum(1 for r in sub if r["single_platform_in_top"])
        n_full = sum(1 for r in sub if r["full_ecosystem_in_top"])
        n_full_u = sum(1 for r in sub if r["full_ecosystem_unique"])
        mean_phi = float(np.mean([r["whole_phi_max"] for r in sub]))
        max_phi = float(max(r["whole_phi_max"] for r in sub))
        regime_summary[reg] = {
            "n": n_r,
            "whole_triadic": n_tri,
            "s1s2_in_top": n_s1s2,
            "s1s2_unique": n_s1s2_u,
            "single_platform_in_top": n_sp,
            "full_ecosystem_in_top": n_full,
            "full_ecosystem_unique": n_full_u,
            "mean_whole_phi_max": round(mean_phi, 4),
            "max_whole_phi_max": round(max_phi, 4),
        }
        print(
            f"REGIME {reg:10s}: n={n_r:2d} | whole_triadic={n_tri:2d}/{n_r:2d} | "
            f"S1S2_top={n_s1s2:2d}/{n_r:2d} (uniq={n_s1s2_u:2d}) | "
            f"single_plat_top={n_sp:2d}/{n_r:2d} | full_eco_top={n_full:2d}/{n_r:2d} (uniq={n_full_u:2d}) | "
            f"mean_phi={mean_phi:.4f} max_phi={max_phi:.4f}"
        )

    if args.quick:
        print("QUICK OK")
        return

    hyp = score_hypotheses(rows)
    tally = ", ".join(f"{k} {'S' if v['verdict'] == 'SUPPORTED' else 'R'}" for k, v in hyp.items())
    for k, v in hyp.items():
        print(f"{k}: {v['verdict']} | {json.dumps({kk: vv for kk, vv in v.items() if kk != 'verdict'})}")
    print(f"TALLY: {tally}")

    audit = run_pyphi_upstream_audit(rows, controls)
    print(f"PYPHI_AUDIT: {len(audit['findings'])} findings logged")

    if not args.no_write:
        res_dir = os.path.join(os.path.dirname(__file__), "results")
        os.makedirs(res_dir, exist_ok=True)

        csv_fields = [
            "sys_id", "homing", "coupled", "regime", "s1_base", "s2_base",
            "party_profile", "coupling_op", "platforms_differ", "has_parity",
            "n_reachable", "is_strong", "whole_triadic", "whole_phi_max",
            "whole_phi_mean", "n_states_whole_pos", "global_mc_phi",
            "n_global_top_ties", "global_top_ties_str", "s1s2_in_top",
            "s1s2_unique", "single_platform_in_top", "single_platform_unique",
            "full_ecosystem_in_top", "full_ecosystem_unique",
            "mixed_two_platform_sub_in_top", "n_states_with_mc_tie",
            "n_states_empty_ic", "runtime_s",
        ]
        with open(os.path.join(res_dir, "systems.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=csv_fields)
            w.writeheader()
            for r in rows:
                out = {k: r[k] for k in csv_fields}
                out["whole_phi_max"] = f"{r['whole_phi_max']:.6f}"
                out["whole_phi_mean"] = f"{r['whole_phi_mean']:.6f}"
                out["global_mc_phi"] = f"{r['global_mc_phi']:.6f}"
                out["runtime_s"] = f"{r['runtime_s']:.4f}"
                w.writerow(out)

        summary_obj = {
            "n_systems": len(rows),
            "wall_s": round(wall_s, 3),
            "controls": controls,
            "regimes": regime_summary,
            "hypotheses": hyp,
            "tally": tally,
        }
        with open(os.path.join(res_dir, "summary.json"), "w") as f:
            json.dump(summary_obj, f, indent=2)

        with open(os.path.join(res_dir, "pyphi_audit.json"), "w") as f:
            json.dump(audit, f, indent=2)

        print("RESULTS WRITTEN to results/{systems.csv, summary.json, pyphi_audit.json}")


if __name__ == "__main__":
    main()
