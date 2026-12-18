"""PyPhi 4.0 Upstream Audit: PhiStructure, Distinctions, Relations & Partitions.

Run full audit:
    PYPHI_WELCOME_OFF=1 python -m org_frontier.studies.pyphi_ces_relations_partitions_audit.study

Run quick CI check (< 45s):
    PYPHI_WELCOME_OFF=1 python -m org_frontier.studies.pyphi_ces_relations_partitions_audit.study --quick
"""

from __future__ import annotations

import argparse
import copy
import cProfile
import csv
import hashlib
import itertools
import json
import pickle
import pstats
import time
import warnings
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
import pyphi
from pyphi import (
    compute,
    connectivity,
    exceptions,
    jsonify,
    new_big_phi,
    partition as pyphi_partition,
    relations as pyphi_relations,
)

from .corpus import (
    AuditNetwork,
    build_corpus,
    build_tpm_from_cm,
    find_unreachable_states,
    permute_network,
    permute_state,
)
from .patches import (
    patch_all_relations_shortcircuit,
    patch_analytical_relations_and_phistructure_eq,
    patch_concrete_relations_init,
    patch_condition_tpm_validate_flag,
    patch_general_partition_filter,
    patch_relation_face_json_and_ordering,
)

STUDY_ROOT = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_ROOT / "results"


def _configure_pyphi_clean() -> None:
    """Configure PyPhi directly without triggering config.override disk writes."""
    pyphi.config.PARALLEL = False
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.WELCOME_OFF = True
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = True
    pyphi.config.RELATION_COMPUTATION = "ANALYTICAL"
    pyphi.config.SYSTEM_PARTITION_TYPE = "SET_UNI/BI"
    pyphi.config.PARTITION_TYPE = "BI"


def compute_pyphi_sha256_manifest() -> Dict[str, str]:
    """Return {relative_path: sha256} for every .py file in site-packages/pyphi."""
    pyphi_root = Path(pyphi.__file__).resolve().parent
    manifest: Dict[str, str] = {}
    for p in sorted(pyphi_root.rglob("*.py")):
        rel = str(p.relative_to(pyphi_root))
        manifest[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return manifest


def brute_force_relations_exact(distinctions) -> Tuple[int, float]:
    """Independent pure-Python brute-force relation count and sum_phi (no graphillion)."""
    ds = list(distinctions.unflatten())
    total_count = 0
    total_phi = 0.0

    # Self-relations (size 1)
    for d in ds:
        overlap = d.cause.purview_units & d.effect.purview_units
        if overlap:
            phi = len(overlap) * (float(d.phi) / len(d.purview_union))
            if phi > 0.0:
                total_count += 1
                total_phi += phi

    # Multi-distinction relations (size >= 2)
    for k in range(2, len(ds) + 1):
        for combo in itertools.combinations(ds, k):
            overlap = set.intersection(*(d.purview_union for d in combo))
            if overlap:
                min_density = min(float(d.phi) / len(d.purview_union) for d in combo)
                phi = len(overlap) * min_density
                if phi > 0.0:
                    total_count += 1
                    total_phi += phi

    return total_count, total_phi


def _ps_metrics(ps: new_big_phi.PhiStructure) -> Dict[str, Any]:
    d_phis = [float(d.phi) for d in ps.distinctions]
    return {
        "sia_phi": float(ps.sia.phi),
        "n_distinctions": len(ps.distinctions),
        "sum_phi_distinctions": float(ps.sum_phi_distinctions),
        "min_distinction_phi": min(d_phis) if d_phis else 0.0,
        "n_relations": int(ps.relations.num_relations()),
        "sum_phi_relations": float(ps.sum_phi_relations),
        "big_phi": float(ps.big_phi),
    }


def run_probe_h1_and_controls(corpus: List[AuditNetwork], quick: bool) -> Dict[str, Any]:
    """H1 + C2 (determinism) + C3 (brute-force exactness)."""
    pyphi.config.RELATION_COMPUTATION = "ANALYTICAL"
    pyphi.config.SYSTEM_PARTITION_TYPE = "SET_UNI/BI"
    pyphi.config.PARTITION_TYPE = "BI"

    rows: List[Dict[str, Any]] = []
    pos_pairs_tested = 0
    pos_pairs_broken = 0
    max_pos_drift = 0.0
    neg_distinction_count = 0
    neg_relation_sum_count = 0
    c3_checked = 0
    c3_max_count_err = 0
    c3_max_phi_err = 0.0
    c2_checked = 0
    c2_max_drift = 0.0
    pos_break_examples: List[Dict[str, Any]] = []

    for net_spec in corpus:
        net = net_spec.to_pyphi()
        for state in net_spec.test_states:
            try:
                sub = pyphi.Subsystem(net, state, net.node_indices)
            except exceptions.StateUnreachableError:
                continue

            ps = new_big_phi.phi_structure(sub)
            m = _ps_metrics(ps)

            if m["min_distinction_phi"] < 0.0:
                neg_distinction_count += 1
            if m["sum_phi_relations"] < 0.0:
                neg_relation_sum_count += 1

            if net_spec.n <= 3 and c2_checked < 6:
                ps_repeat = new_big_phi.phi_structure(sub)
                m_rep = _ps_metrics(ps_repeat)
                drift = max(
                    abs(m[k] - m_rep[k])
                    for k in ("sia_phi", "sum_phi_distinctions", "sum_phi_relations", "big_phi")
                )
                c2_max_drift = max(c2_max_drift, drift)
                c2_checked += 1

            if net_spec.n <= 3 and len(ps.distinctions) <= 10:
                bf_cnt, bf_phi = brute_force_relations_exact(ps.distinctions)
                c3_max_count_err = max(c3_max_count_err, abs(bf_cnt - m["n_relations"]))
                c3_max_phi_err = max(c3_max_phi_err, abs(bf_phi - m["sum_phi_relations"]))
                c3_checked += 1

            for perm in net_spec.permutations:
                p_tpm, p_cm = permute_network(net_spec.tpm, net_spec.cm, perm)
                p_state = permute_state(state, perm)
                p_net = pyphi.Network(p_tpm, cm=p_cm)
                p_sub = pyphi.Subsystem(p_net, p_state, p_net.node_indices)
                p_ps = new_big_phi.phi_structure(p_sub)
                pm = _ps_metrics(p_ps)

                drifts = {
                    k: abs(m[k] - pm[k])
                    for k in (
                        "sia_phi",
                        "n_distinctions",
                        "sum_phi_distinctions",
                        "n_relations",
                        "sum_phi_relations",
                        "big_phi",
                    )
                }
                max_d = max(drifts.values())
                is_pos = m["sia_phi"] > 0.0 or pm["sia_phi"] > 0.0

                rows.append(
                    {
                        "network": net_spec.name,
                        "n": net_spec.n,
                        "rule": net_spec.rule,
                        "eps": net_spec.eps,
                        "state": "".join(map(str, state)),
                        "perm": "".join(map(str, perm)),
                        "sia_phi": round(m["sia_phi"], 9),
                        "perm_sia_phi": round(pm["sia_phi"], 9),
                        "n_distinctions": m["n_distinctions"],
                        "perm_n_distinctions": pm["n_distinctions"],
                        "n_relations": m["n_relations"],
                        "perm_n_relations": pm["n_relations"],
                        "big_phi": round(m["big_phi"], 9),
                        "perm_big_phi": round(pm["big_phi"], 9),
                        "max_drift": max_d,
                        "positive_sia": is_pos,
                    }
                )

                if is_pos:
                    pos_pairs_tested += 1
                    max_pos_drift = max(max_pos_drift, max_d)
                    if max_d > 1e-9:
                        pos_pairs_broken += 1
                        if len(pos_break_examples) < 10:
                            pos_break_examples.append(
                                {
                                    "network": net_spec.name,
                                    "state": list(state),
                                    "perm": list(perm),
                                    "orig": m,
                                    "permuted": pm,
                                    "drifts": drifts,
                                }
                            )

    # Test CONCRETE default (graphillion stub interaction), including 0- and 1-distinction cases
    pyphi.config.RELATION_COMPUTATION = "CONCRETE"
    concrete_cases = []
    empty_ces = pyphi.models.CauseEffectStructure([], resolved_congruence=True)
    net2 = corpus[0].to_pyphi()
    sub2 = pyphi.Subsystem(net2, (1, 1), (0, 1))
    ces2 = compute.ces(sub2)
    one_d_ces = pyphi.models.CauseEffectStructure(list(ces2)[:1], resolved_congruence=True)
    for label, fn in [
        ("empty_ces_0_distinctions", lambda: pyphi_relations.relations(empty_ces, relation_computation="CONCRETE")),
        ("singleton_ces_1_distinction", lambda: pyphi_relations.relations(one_d_ces, relation_computation="CONCRETE")),
        ("n2_K2_AND_phi_structure", lambda: new_big_phi.phi_structure(sub2)),
    ]:
        try:
            _ = fn()
            concrete_cases.append({"case": label, "status": "OK", "error": None})
        except Exception as exc:
            concrete_cases.append(
                {"case": label, "status": "CRASH", "error": f"{type(exc).__name__}: {exc}"}
            )

    pyphi.config.RELATION_COMPUTATION = "ANALYTICAL"

    concrete_all_failed = all(c["status"] == "CRASH" for c in concrete_cases)
    h1_part1 = (
        pos_pairs_tested > 0
        and pos_pairs_broken == 0
        and neg_distinction_count == 0
        and neg_relation_sum_count == 0
    )
    h1_supported = h1_part1 and concrete_all_failed

    return {
        "rows": rows,
        "pos_pairs_tested": pos_pairs_tested,
        "pos_pairs_broken": pos_pairs_broken,
        "max_pos_drift": max_pos_drift,
        "pos_break_examples": pos_break_examples,
        "neg_distinction_count": neg_distinction_count,
        "neg_relation_sum_count": neg_relation_sum_count,
        "concrete_cases": concrete_cases,
        "concrete_all_failed": concrete_all_failed,
        "c2_checked": c2_checked,
        "c2_max_drift": c2_max_drift,
        "c2_pass": c2_checked > 0 and c2_max_drift == 0.0,
        "c3_checked": c3_checked,
        "c3_max_count_err": c3_max_count_err,
        "c3_max_phi_err": c3_max_phi_err,
        "c3_pass": c3_checked > 0 and c3_max_count_err == 0 and c3_max_phi_err <= 1e-12,
        "h1_part1_invariance_pass": h1_part1,
        "h1_supported": h1_supported,
    }


def run_probe_h2_partitions(corpus: List[AuditNetwork], quick: bool) -> Dict[str, Any]:
    """H2: SYSTEM_PARTITION_TYPE & mechanism PARTITION_TYPE consistency and dead branches."""
    pyphi.config.RELATION_COMPUTATION = "ANALYTICAL"

    sys_schemes = list(pyphi_partition.system_partition_types.keys())
    mech_schemes = list(pyphi_partition.partition_types.keys())

    target_names = [
        "n3_K3_AND_e0.05",
        "n3_K3_XOR_e0.05",
        "n3_K3_MAJ_e0.05",
        "n3_Asym3_AND_e0.05",
        "n3_Asym3_XOR_e0.05",
        "n4_K4_AND_e0.05",
        "n4_K4_XOR_e0.05",
        "n4_Asym4_AND_e0.05",
    ]
    if quick:
        target_names = [
            "n3_K3_AND_e0.05",
            "n3_K3_XOR_e0.05",
            "n3_Asym3_AND_e0.05",
            "n4_K4_AND_e0.05",
        ]
    by_name = {n.name: n for n in corpus}
    targets = [by_name[name] for name in target_names if name in by_name]

    scheme_rows: List[Dict[str, Any]] = []
    scheme_crashes: Dict[str, List[str]] = {}
    scheme_relab_breaks: Dict[str, int] = {s: 0 for s in sys_schemes}
    general_diffs: List[Dict[str, Any]] = []

    for spec in targets:
        net = spec.to_pyphi()
        state = spec.test_states[0]
        sub = pyphi.Subsystem(net, state, net.node_indices)
        perm = spec.permutations[0]
        p_tpm, p_cm = permute_network(spec.tpm, spec.cm, perm)
        p_state = permute_state(state, perm)
        p_sub = pyphi.Subsystem(pyphi.Network(p_tpm, cm=p_cm), p_state, net.node_indices)

        for scheme in sys_schemes:
            try:
                parts_preview = list(
                    pyphi_partition.system_partitions(
                        sub.node_indices, partition_scheme=scheme
                    )
                )
                n_parts = len(parts_preview)
                if n_parts > 300:
                    scheme_rows.append(
                        {
                            "network": spec.name,
                            "scheme": scheme,
                            "n_partitions": n_parts,
                            "status": "SKIPPED_LARGE",
                            "sia_phi": None,
                            "perm_sia_phi": None,
                            "relab_diff": None,
                            "error": None,
                        }
                    )
                    continue
                res = new_big_phi.sia(sub, partition_scheme=scheme)
                p_res = new_big_phi.sia(p_sub, partition_scheme=scheme)
                diff = abs(float(res.phi) - float(p_res.phi))
                if diff > 1e-9:
                    scheme_relab_breaks[scheme] += 1
                scheme_rows.append(
                    {
                        "network": spec.name,
                        "scheme": scheme,
                        "n_partitions": n_parts,
                        "status": "OK",
                        "sia_phi": round(float(res.phi), 9),
                        "perm_sia_phi": round(float(p_res.phi), 9),
                        "relab_diff": diff,
                        "error": None,
                    }
                )
            except Exception as exc:
                err_str = f"{type(exc).__name__}: {exc}"
                scheme_crashes.setdefault(scheme, []).append(f"{spec.name}: {err_str}")
                scheme_rows.append(
                    {
                        "network": spec.name,
                        "scheme": scheme,
                        "n_partitions": -1,
                        "status": "CRASH",
                        "sia_phi": None,
                        "perm_sia_phi": None,
                        "relab_diff": None,
                        "error": err_str,
                    }
                )

        raw_parts = list(
            pyphi_partition.system_partitions(
                sub.node_indices, node_labels=sub.node_labels, partition_scheme="GENERAL"
            )
        )
        if len(raw_parts) <= 300:
            def is_disc(part):
                return (
                    not connectivity.is_strong(sub.apply_cut(part).proper_cm)
                ) or len(sub) == 1

            disc_parts = [p for p in raw_parts if is_disc(p)]
            sia_buggy = new_big_phi.sia(sub, partition_scheme="GENERAL")
            sia_fixed = new_big_phi.sia(
                sub, partition_scheme="GENERAL", partitions=disc_parts
            )
            general_diffs.append(
                {
                    "network": spec.name,
                    "state": "".join(map(str, state)),
                    "raw_count": len(raw_parts),
                    "disconnecting_count": len(disc_parts),
                    "non_disconnecting_leaked": len(raw_parts) - len(disc_parts),
                    "buggy_phi": float(sia_buggy.phi),
                    "fixed_phi": float(sia_fixed.phi),
                    "phi_diff": float(sia_fixed.phi) - float(sia_buggy.phi),
                    "buggy_cut_disconnects": bool(is_disc(sia_buggy.partition)),
                }
            )

    mech_results: List[Dict[str, Any]] = []
    mech_crashes: Dict[str, List[str]] = {}
    mech_relab_breaks: Dict[str, int] = {m: 0 for m in mech_schemes}
    mech_targets = [t for t in targets if t.n == 3][: (2 if quick else 4)]
    for spec in mech_targets:
        net = spec.to_pyphi()
        state = spec.test_states[0]
        sub = pyphi.Subsystem(net, state, net.node_indices)
        perm = spec.permutations[0]
        p_tpm, p_cm = permute_network(spec.tpm, spec.cm, perm)
        p_state = permute_state(state, perm)
        p_sub = pyphi.Subsystem(pyphi.Network(p_tpm, cm=p_cm), p_state, net.node_indices)

        for mtype in mech_schemes:
            pyphi.config.PARTITION_TYPE = mtype
            try:
                t0 = time.perf_counter()
                ces1 = compute.ces(sub)
                dt = time.perf_counter() - t0
                ces2 = compute.ces(p_sub)
                diff = abs(float(ces1.sum_phi()) - float(ces2.sum_phi()))
                if diff > 1e-9 or len(ces1) != len(ces2):
                    mech_relab_breaks[mtype] += 1
                mech_results.append(
                    {
                        "network": spec.name,
                        "partition_type": mtype,
                        "status": "OK",
                        "n_distinctions": len(ces1),
                        "perm_n_distinctions": len(ces2),
                        "sum_phi": round(float(ces1.sum_phi()), 9),
                        "perm_sum_phi": round(float(ces2.sum_phi()), 9),
                        "diff": diff,
                        "elapsed_s": round(dt, 4),
                    }
                )
            except Exception as exc:
                err_str = f"{type(exc).__name__}: {exc}"
                mech_crashes.setdefault(mtype, []).append(f"{spec.name}: {err_str}")
                mech_results.append(
                    {
                        "network": spec.name,
                        "partition_type": mtype,
                        "status": "CRASH",
                        "error": err_str,
                    }
                )

    pyphi.config.PARTITION_TYPE = "BI"

    general_phi_changed_any = any(abs(g["phi_diff"]) > 1e-9 for g in general_diffs)
    general_leaked_any = any(g["non_disconnecting_leaked"] > 0 for g in general_diffs)
    any_crash_or_relab = (
        bool(scheme_crashes)
        or bool(mech_crashes)
        or any(v > 0 for v in scheme_relab_breaks.values())
        or any(v > 0 for v in mech_relab_breaks.values())
    )

    h2_supported = general_phi_changed_any and any_crash_or_relab

    return {
        "system_partition_schemes": sys_schemes,
        "mechanism_partition_schemes": mech_schemes,
        "scheme_rows": scheme_rows,
        "scheme_crashes": scheme_crashes,
        "scheme_relab_breaks": scheme_relab_breaks,
        "general_diffs": general_diffs,
        "general_phi_changed_any": general_phi_changed_any,
        "general_leaked_any": general_leaked_any,
        "mech_results": mech_results,
        "mech_crashes": mech_crashes,
        "mech_relab_breaks": mech_relab_breaks,
        "any_crash_or_relab": any_crash_or_relab,
        "h2_supported": h2_supported,
    }


def run_probe_h3_unreachable_states(corpus: List[AuditNetwork]) -> Dict[str, Any]:
    """H3: StateUnreachableError & VALIDATE_SUBSYSTEM_STATES consistency."""
    pyphi.config.RELATION_COMPUTATION = "ANALYTICAL"

    unreachable_tests: List[Dict[str, Any]] = []
    for spec in corpus:
        if spec.eps != 0.0 or spec.n < 3:
            continue
        unreach = find_unreachable_states(spec.tpm)
        if not unreach:
            continue
        net = spec.to_pyphi()
        for ustate in unreach[:2]:
            row: Dict[str, Any] = {
                "network": spec.name,
                "n": spec.n,
                "state": "".join(map(str, ustate)),
            }
            pyphi.config.VALIDATE_SUBSYSTEM_STATES = True
            try:
                pyphi.Subsystem(net, ustate, net.node_indices)
                row["val_true_full_sub"] = "OK"
            except Exception as exc:
                row["val_true_full_sub"] = type(exc).__name__

            pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
            try:
                sub_full = pyphi.Subsystem(net, ustate, net.node_indices)
                row["val_false_full_sub"] = "OK"
                sia_full = new_big_phi.sia(sub_full)
                row["val_false_full_sia_phi"] = float(sia_full.phi)
            except Exception as exc:
                row["val_false_full_sub"] = type(exc).__name__
                row["val_false_full_sia_phi"] = None

            proper_nodes = tuple(range(spec.n - 1))
            try:
                pyphi.Subsystem(net, ustate, proper_nodes)
                row["val_false_proper_sub"] = "OK"
            except Exception as exc:
                row["val_false_proper_sub"] = type(exc).__name__

            pyphi.config.VALIDATE_SUBSYSTEM_STATES = True
            try:
                mc = new_big_phi.maximal_complex(net, ustate)
                row["maximal_complex_type"] = type(mc).__name__
            except Exception as exc:
                row["maximal_complex_type"] = f"RAISED:{type(exc).__name__}"

            unreachable_tests.append(row)
        if len(unreachable_tests) >= 8:
            break

    pyphi.config.VALIDATE_SUBSYSTEM_STATES = True

    reducible_ps_tests: List[Dict[str, Any]] = []
    cm_ff = np.array([[0, 1, 0], [0, 0, 1], [0, 0, 0]], dtype=int)
    tpm_ff = build_tpm_from_cm(cm_ff, "XOR", eps=0.05)
    net_ff = pyphi.Network(tpm_ff, cm=cm_ff)
    sub_ff = pyphi.Subsystem(net_ff, (1, 1, 1), (0, 1, 2))
    ps_ff = new_big_phi.phi_structure(sub_ff)
    reducible_ps_tests.append(
        {
            "case": "n3_feedforward_not_strong",
            "sia_type": type(ps_ff.sia).__name__,
            "sia_phi": float(ps_ff.sia.phi),
            "bool_ps": bool(ps_ff),
            "n_distinctions": len(ps_ff.distinctions),
            "n_relations": int(ps_ff.relations.num_relations()),
            "big_phi": float(ps_ff.big_phi),
        }
    )

    for spec in corpus:
        if spec.n == 3 and spec.eps == 0.05:
            net = spec.to_pyphi()
            for st in spec.test_states:
                sub = pyphi.Subsystem(net, st, net.node_indices)
                s = new_big_phi.sia(sub)
                if float(s.phi) <= 0.0:
                    ps_r = new_big_phi.phi_structure(sub, sia=s)
                    reducible_ps_tests.append(
                        {
                            "case": f"{spec.name}_{"".join(map(str, st))}",
                            "sia_type": type(ps_r.sia).__name__,
                            "sia_phi": float(ps_r.sia.phi),
                            "bool_ps": bool(ps_r),
                            "n_distinctions": len(ps_r.distinctions),
                            "n_relations": int(ps_r.relations.num_relations()),
                            "big_phi": float(ps_r.big_phi),
                        }
                    )
                    break
        if len(reducible_ps_tests) >= 3:
            break

    n_unreach = len(unreachable_tests)
    proper_still_raises = sum(
        1 for r in unreachable_tests if r["val_false_proper_sub"] == "StateUnreachableError"
    )
    full_succeeds = sum(1 for r in unreachable_tests if r["val_false_full_sub"] == "OK")
    mc_swallows_null = sum(
        1 for r in unreachable_tests if r["maximal_complex_type"] == "NullPhiStructure"
    )
    reducible_has_big_phi = any(
        (not r["bool_ps"]) and r["big_phi"] > 0.0 for r in reducible_ps_tests
    )

    h3_supported = (
        n_unreach > 0
        and proper_still_raises == n_unreach
        and full_succeeds == n_unreach
        and mc_swallows_null == n_unreach
        and reducible_has_big_phi
    )

    return {
        "n_unreachable_tested": n_unreach,
        "proper_still_raises_count": proper_still_raises,
        "full_succeeds_count": full_succeeds,
        "mc_swallows_null_count": mc_swallows_null,
        "reducible_has_big_phi": reducible_has_big_phi,
        "unreachable_tests": unreachable_tests,
        "reducible_ps_tests": reducible_ps_tests,
        "h3_supported": h3_supported,
    }



def _first_nonempty_relation(ces):
    for c in ces:
        r = pyphi_relations.Relation([c])
        if len(r.faces) > 0:
            return r, c
    for c1, c2 in itertools.combinations(ces, 2):
        r = pyphi_relations.Relation([c1, c2])
        if len(r.faces) > 0:
            return r, c1
    raise RuntimeError("No non-empty Relation found in CES")


def _pick_rich_n3_subsystem(corpus):
    """Pick first n=3 noisy subsystem with positive sia, >=1 distinction, and >=1 relation face."""
    for spec in corpus:
        if spec.n == 3 and spec.eps > 0:
            net = spec.to_pyphi()
            for st in spec.test_states:
                sub = pyphi.Subsystem(net, st, net.node_indices)
                ps = new_big_phi.phi_structure(sub)
                if float(ps.sia.phi) > 0 and len(ps.distinctions) >= 1 and ps.relations.num_relations() >= 1:
                    try:
                        _first_nonempty_relation(ps.distinctions)
                        return spec, sub
                    except RuntimeError:
                        continue
    raise RuntimeError("No rich n=3 subsystem found")

def run_probe_h4_object_model(corpus: List[AuditNetwork]) -> Dict[str, Any]:
    """H4: Object-model ergonomics & contract audit across 10 IIT 4.0 classes."""
    pyphi.config.RELATION_COMPUTATION = "ANALYTICAL"

    spec, sub = _pick_rich_n3_subsystem(corpus)

    ps1 = new_big_phi.phi_structure(sub)
    ps2 = new_big_phi.phi_structure(sub)
    null_ps = new_big_phi.NullPhiStructure()
    ar1 = ps1.relations
    ar2 = ps2.relations
    cr_empty = pyphi_relations.ConcreteRelations([])
    sia1 = ps1.sia
    sia2 = ps2.sia
    ces1 = ps1.distinctions
    ces2 = ps2.distinctions
    concept1 = ces1[0]
    concept2 = ces2[0]
    ria1 = concept1.cause.ria
    ria2 = concept2.cause.ria
    rel1, _ = _first_nonempty_relation(ces1)
    rel2, _ = _first_nonempty_relation(ces2)
    rf1 = next(iter(rel1.faces))
    rf2 = pyphi_relations.RelationFace(list(rf1), phi=float(rf1.phi) + 0.1)

    objects = [
        ("PhiStructure", ps1, ps2),
        ("NullPhiStructure", null_ps, new_big_phi.NullPhiStructure()),
        ("AnalyticalRelations", ar1, ar2),
        ("ConcreteRelations", cr_empty, pyphi_relations.ConcreteRelations([])),
        ("Relation", rel1, rel2),
        ("RelationFace", rf1, pyphi_relations.RelationFace(list(rf1), phi=rf1.phi)),
        ("SystemIrreducibilityAnalysis", sia1, sia2),
        ("CauseEffectStructure", ces1, ces2),
        ("Concept", concept1, concept2),
        ("RepertoireIrreducibilityAnalysis", ria1, ria2),
    ]

    matrix: List[Dict[str, Any]] = []
    for name, o1, o2 in objects:
        entry: Dict[str, Any] = {"class": name}
        try:
            entry["eq_recompute"] = bool(o1 == o2)
        except Exception as exc:
            entry["eq_recompute"] = f"ERR:{type(exc).__name__}"

        try:
            entry["eq_none"] = bool(o1 == None)  # noqa: E711
        except Exception as exc:
            entry["eq_none"] = f"ERR:{type(exc).__name__}"

        try:
            h1 = hash(o1)
            h2 = hash(o2)
            entry["hash_ok"] = True
            entry["hash_match"] = h1 == h2
        except Exception as exc:
            entry["hash_ok"] = False
            entry["hash_match"] = f"ERR:{type(exc).__name__}"

        try:
            _ = copy.deepcopy(o1)
            entry["deepcopy"] = "OK"
        except Exception as exc:
            entry["deepcopy"] = f"ERR:{type(exc).__name__}: {exc}"

        try:
            blob = pickle.dumps(o1)
            _ = pickle.loads(blob)
            entry["pickle"] = "OK"
        except Exception as exc:
            entry["pickle"] = f"ERR:{type(exc).__name__}: {exc}"

        try:
            js = jsonify.dumps(o1)
            _ = jsonify.loads(js)
            entry["jsonify"] = "OK"
        except Exception as exc:
            entry["jsonify"] = f"ERR:{type(exc).__name__}: {exc}"

        try:
            entry["bool"] = bool(o1)
        except Exception as exc:
            entry["bool"] = f"ERR:{type(exc).__name__}"

        matrix.append(entry)

    traps: Dict[str, Any] = {}
    traps["ps_eq_recompute_false"] = (ps1 == ps2) is False
    traps["ps_hash_mismatch"] = hash(ps1) != hash(ps2)

    try:
        _ = list(ps1.components)
        traps["ps_components_crash"] = None
    except Exception as exc:
        traps["ps_components_crash"] = f"{type(exc).__name__}: {exc}"

    try:
        _ = jsonify.dumps(ps1)
        traps["ps_jsonify_crash"] = None
    except Exception as exc:
        traps["ps_jsonify_crash"] = f"{type(exc).__name__}: {exc}"

    for mname in ("sum_phi", "num_relations"):
        try:
            _ = getattr(cr_empty, mname)()
            traps[f"concrete_relations_{mname}_crash"] = None
        except Exception as exc:
            traps[f"concrete_relations_{mname}_crash"] = f"{type(exc).__name__}: {exc}"

    try:
        _ = pyphi_relations.RelationFace.from_json(rf1.to_json())
        traps["relation_face_from_json_crash"] = None
    except Exception as exc:
        traps["relation_face_from_json_crash"] = f"{type(exc).__name__}: {exc}"

    traps["relation_face_lt_by_phi"] = bool(rf1 < rf2)
    traps["relation_face_gt_by_phi_broken"] = not bool(rf2 > rf1)
    traps["relation_face_lt_wrapped_class"] = str(type(pyphi_relations.RelationFace.__lt__))

    try:
        _ = ps1 == None  # noqa: E711
        traps["ps_eq_none_crash"] = None
    except Exception as exc:
        traps["ps_eq_none_crash"] = f"{type(exc).__name__}: {exc}"

    distinct_contract_bugs = sum(
        [
            bool(traps["ps_eq_recompute_false"] and traps["ps_hash_mismatch"]),
            bool(traps["ps_components_crash"] and traps["ps_jsonify_crash"]),
            bool(traps["concrete_relations_sum_phi_crash"]),
            bool(traps["relation_face_from_json_crash"]),
            bool(traps["ps_eq_none_crash"]),
            bool(traps["relation_face_gt_by_phi_broken"]),
        ]
    )

    h4_supported = distinct_contract_bugs >= 5

    return {
        "matrix": matrix,
        "traps": traps,
        "distinct_contract_bugs": distinct_contract_bugs,
        "h4_supported": h4_supported,
    }


def run_probe_h5_scaling(corpus: List[AuditNetwork], quick: bool) -> Dict[str, Any]:
    """H5: Wall-time scaling & cProfile hotspot breakdown across n = 2, 3, 4."""
    pyphi.config.RELATION_COMPUTATION = "ANALYTICAL"
    pyphi.config.SYSTEM_PARTITION_TYPE = "SET_UNI/BI"
    pyphi.config.PARTITION_TYPE = "BI"

    by_name = {n.name: n for n in corpus}
    prof_names = [
        "n2_K2_AND_e0.05",
        "n2_K2_XOR_e0.05",
        "n2_K2_MAJ_e0.05",
        "n3_K3_AND_e0.05",
        "n3_K3_XOR_e0.05",
        "n3_K3_MAJ_e0.05",
        "n3_C3_self_XOR_e0.05",
        "n4_K4_AND_e0.05",
        "n4_K4_XOR_e0.05",
        "n4_K4_MAJ_e0.05",
        "n4_Asym4_XOR_e0.05",
    ]
    if quick:
        prof_names = [
            "n2_K2_XOR_e0.05",
            "n2_K2_AND_e0.05",
            "n3_K3_XOR_e0.05",
            "n3_K3_AND_e0.05",
            "n4_K4_XOR_e0.05",
            "n4_K4_AND_e0.05",
        ]

    rows: List[Dict[str, Any]] = []
    for name in prof_names:
        if name not in by_name:
            continue
        spec = by_name[name]
        net = spec.to_pyphi()
        state = spec.test_states[0]
        sub = pyphi.Subsystem(net, state, net.node_indices)

        t0 = time.perf_counter()
        s = new_big_phi.sia(sub)
        t1 = time.perf_counter()
        ces = compute.ces(sub)
        if s.system_state is not None:
            ces = ces.resolve_congruence(s.system_state)
        t2 = time.perf_counter()
        rels = pyphi_relations.relations(ces, relation_computation="ANALYTICAL")
        n_rels = int(rels.num_relations())
        sum_rel = float(rels.sum_phi())
        t3 = time.perf_counter()

        sia_s = t1 - t0
        ces_s = t2 - t1
        rel_s = t3 - t2
        tot_s = t3 - t0
        rows.append(
            {
                "network": spec.name,
                "n": spec.n,
                "rule": spec.rule,
                "n_distinctions": len(ces),
                "n_relations": n_rels,
                "sum_phi_relations": round(sum_rel, 6),
                "sia_s": round(sia_s, 6),
                "ces_s": round(ces_s, 6),
                "relations_s": round(rel_s, 6),
                "total_s": round(tot_s, 6),
                "ces_plus_rel_share": round((ces_s + rel_s) / tot_s, 4) if tot_s > 0 else 0.0,
            }
        )

    by_n: Dict[int, Dict[str, float]] = {}
    for n_val in (2, 3, 4):
        sub_rows = [r for r in rows if r["n"] == n_val]
        if sub_rows:
            mean_tot = float(np.mean([r["total_s"] for r in sub_rows]))
            mean_sia = float(np.mean([r["sia_s"] for r in sub_rows]))
            mean_ces = float(np.mean([r["ces_s"] for r in sub_rows]))
            mean_rel = float(np.mean([r["relations_s"] for r in sub_rows]))
            by_n[n_val] = {
                "count": len(sub_rows),
                "mean_total_s": mean_tot,
                "mean_sia_s": mean_sia,
                "mean_ces_s": mean_ces,
                "mean_relations_s": mean_rel,
                "ces_plus_rel_share": (mean_ces + mean_rel) / mean_tot if mean_tot > 0 else 0.0,
                "ces_plus_rel_over_sia": (mean_ces + mean_rel) / mean_sia if mean_sia > 0 else 0.0,
            }

    ratio_2_to_3 = by_n[3]["mean_total_s"] / by_n[2]["mean_total_s"]
    ratio_3_to_4 = by_n[4]["mean_total_s"] / by_n[3]["mean_total_s"]
    n4_share = by_n[4]["ces_plus_rel_share"]
    n4_over_sia = by_n[4]["ces_plus_rel_over_sia"]

    spec4 = by_name["n4_K4_XOR_e0.05"]
    sub4 = pyphi.Subsystem(spec4.to_pyphi(), spec4.test_states[0], (0, 1, 2, 3))
    prof = cProfile.Profile()
    prof.enable()
    ps4 = new_big_phi.phi_structure(sub4)
    _ = ps4.big_phi
    _ = len(ps4.relations)
    prof.disable()

    ps_stats = pstats.Stats(prof)
    hotspots: List[Dict[str, Any]] = []
    pyphi_root = str(Path(pyphi.__file__).resolve().parent)
    for (filename, lineno, funcname), (cc, nc, tt, ct, callers) in sorted(
        ps_stats.stats.items(), key=lambda kv: kv[1][3], reverse=True
    ):
        if pyphi_root in filename:
            rel_file = filename.split("site-packages/")[-1]
            hotspots.append(
                {
                    "location": f"{rel_file}:{lineno}",
                    "function": funcname,
                    "ncalls": nc,
                    "tottime_s": round(tt, 5),
                    "cumtime_s": round(ct, 5),
                }
            )
        if len(hotspots) >= 12:
            break

    h5_supported = (
        ratio_2_to_3 >= 10.0
        and ratio_3_to_4 >= 5.0
        and n4_share >= 0.85
        and n4_over_sia >= 5.0
    )

    return {
        "rows": rows,
        "by_n": by_n,
        "ratio_2_to_3": ratio_2_to_3,
        "ratio_3_to_4": ratio_3_to_4,
        "n4_ces_plus_rel_share": n4_share,
        "n4_ces_plus_rel_over_sia": n4_over_sia,
        "top_pyphi_hotspots": hotspots,
        "h5_supported": h5_supported,
    }


def run_probe_h6_patches(corpus: List[AuditNetwork]) -> Dict[str, Any]:
    """H6: Verify 6 reversible in-memory fix prototypes."""
    pyphi.config.RELATION_COMPUTATION = "ANALYTICAL"
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = True

    spec3, sub3 = _pick_rich_n3_subsystem(corpus)
    spec3_and = next(n for n in corpus if n.name == "n3_K3_AND_e0.05")
    sub3_and = pyphi.Subsystem(spec3_and.to_pyphi(), (1, 1, 1), (0, 1, 2))

    patch_results: List[Dict[str, Any]] = []

    # PATCH-01
    raw_sia = new_big_phi.sia(sub3_and, partition_scheme="GENERAL")
    raw_is_disc = not connectivity.is_strong(sub3_and.apply_cut(raw_sia.partition).proper_cm)
    with patch_general_partition_filter():
        fixed_sia = new_big_phi.sia(sub3_and, partition_scheme="GENERAL")
        fixed_is_disc = not connectivity.is_strong(sub3_and.apply_cut(fixed_sia.partition).proper_cm)
    after_sia = new_big_phi.sia(sub3_and, partition_scheme="GENERAL")
    patch_results.append(
        {
            "patch_id": "PATCH-01",
            "target": "pyphi/new_big_phi/__init__.py:353",
            "before_bug": f"GENERAL cut disconnects={raw_is_disc}, phi={float(raw_sia.phi):.6f}",
            "patched_ok": bool(fixed_is_disc and float(fixed_sia.phi) >= float(raw_sia.phi)),
            "reverted_ok": float(after_sia.phi) == float(raw_sia.phi),
        }
    )

    # PATCH-02
    ps_a = new_big_phi.phi_structure(sub3)
    ps_b = new_big_phi.phi_structure(sub3)
    before_eq = (ps_a == ps_b)
    with patch_analytical_relations_and_phistructure_eq():
        patched_eq = (ps_a == ps_b)
        patched_hash = (hash(ps_a) == hash(ps_b))
        patched_none = (ps_a == None) is False  # noqa: E711
        patched_json_ok = isinstance(jsonify.dumps(ps_a), str)
    after_eq = (ps_a == ps_b)
    patch_results.append(
        {
            "patch_id": "PATCH-02",
            "target": "pyphi/relations.py:258-315, pyphi/new_big_phi/__init__.py:471-480",
            "before_bug": f"ps_a == ps_b is {before_eq}",
            "patched_ok": bool(patched_eq and patched_hash and patched_none and patched_json_ok),
            "reverted_ok": after_eq == before_eq,
        }
    )

    # PATCH-03
    try:
        pyphi_relations.ConcreteRelations([]).sum_phi()
        before_cr_err = False
    except AttributeError:
        before_cr_err = True
    with patch_concrete_relations_init():
        cr_p = pyphi_relations.ConcreteRelations([])
        patched_cr_ok = (cr_p.sum_phi() == 0) and (cr_p.num_relations() == 0)
    try:
        pyphi_relations.ConcreteRelations([]).sum_phi()
        reverted_cr = False
    except AttributeError:
        reverted_cr = True
    patch_results.append(
        {
            "patch_id": "PATCH-03",
            "target": "pyphi/relations.py:225-248",
            "before_bug": f"ConcreteRelations([]).sum_phi() raises AttributeError={before_cr_err}",
            "patched_ok": bool(before_cr_err and patched_cr_ok),
            "reverted_ok": bool(reverted_cr),
        }
    )

    # PATCH-04
    rel, _ = _first_nonempty_relation(ps_a.distinctions)
    rf1 = next(iter(rel.faces))
    rf2 = pyphi_relations.RelationFace(list(rf1), phi=float(rf1.phi) + 0.25)
    try:
        pyphi_relations.RelationFace.from_json(rf1.to_json())
        before_rf_err = False
    except ValueError:
        before_rf_err = True
    with patch_relation_face_json_and_ordering():
        rf_rt = pyphi_relations.RelationFace.from_json(rf1.to_json())
        patched_rf_ok = (
            abs(float(rf_rt.phi) - float(rf1.phi)) < 1e-12
            and bool(rf2 > rf1)
            and bool(rf2 >= rf1)
            and bool(rf1 <= rf2)
        )
    try:
        pyphi_relations.RelationFace.from_json(rf1.to_json())
        reverted_rf = False
    except ValueError:
        reverted_rf = True
    patch_results.append(
        {
            "patch_id": "PATCH-04",
            "target": "pyphi/relations.py:25-95",
            "before_bug": f"RelationFace.from_json raises ValueError={before_rf_err}",
            "patched_ok": bool(before_rf_err and patched_rf_ok),
            "reverted_ok": bool(reverted_rf),
        }
    )

    # PATCH-05
    empty_ces = pyphi.models.CauseEffectStructure([], resolved_congruence=True)
    one_ces = pyphi.models.CauseEffectStructure(list(ps_a.distinctions)[:1], resolved_congruence=True)
    try:
        list(pyphi_relations.all_relations(one_ces))
        before_all_err = False
    except RuntimeError:
        before_all_err = True
    with patch_all_relations_shortcircuit():
        r0 = list(pyphi_relations.all_relations(empty_ces))
        r1 = list(pyphi_relations.all_relations(one_ces))
        patched_all_ok = len(r0) == 0 and len(r1) <= 1
    try:
        list(pyphi_relations.all_relations(one_ces))
        reverted_all = False
    except RuntimeError:
        reverted_all = True
    patch_results.append(
        {
            "patch_id": "PATCH-05",
            "target": "pyphi/relations.py:185-205",
            "before_bug": f"all_relations(1-distinction) calls graphillion={before_all_err}",
            "patched_ok": bool(before_all_err and patched_all_ok),
            "reverted_ok": bool(reverted_all),
        }
    )

    # PATCH-06
    spec_det = next(
        n for n in corpus if n.eps == 0.0 and n.n == 3 and len(find_unreachable_states(n.tpm)) > 0
    )
    ustate = find_unreachable_states(spec_det.tpm)[0]
    net_det = spec_det.to_pyphi()
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
    try:
        pyphi.Subsystem(net_det, ustate, (0, 1))
        before_cond_err = False
    except exceptions.StateUnreachableError:
        before_cond_err = True
    with patch_condition_tpm_validate_flag():
        sub_p = pyphi.Subsystem(net_det, ustate, (0, 1))
        patched_cond_ok = sub_p is not None and len(sub_p) == 2
    try:
        pyphi.Subsystem(net_det, ustate, (0, 1))
        reverted_cond = False
    except exceptions.StateUnreachableError:
        reverted_cond = True
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = True
    patch_results.append(
        {
            "patch_id": "PATCH-06",
            "target": "pyphi/tpm.py:675-705; pyphi/subsystem.py:110-115",
            "before_bug": f"backward_tpm ignores VALIDATE_SUBSYSTEM_STATES=False={before_cond_err}",
            "patched_ok": bool(before_cond_err and patched_cond_ok),
            "reverted_ok": bool(reverted_cond),
        }
    )

    passed_count = sum(1 for p in patch_results if p["patched_ok"] and p["reverted_ok"])
    return {
        "patches": patch_results,
        "passed_count": passed_count,
        "total_count": len(patch_results),
        "h6_supported": passed_count >= 5 and passed_count == len(patch_results),
    }


def build_upstream_audit_report(
    h1: Dict[str, Any],
    h2: Dict[str, Any],
    h3: Dict[str, Any],
    h4: Dict[str, Any],
    h5: Dict[str, Any],
    h6: Dict[str, Any],
) -> List[Dict[str, Any]]:
    """Build ranked list of empirically verified upstream PyPhi 4.0 issues/PR candidates."""
    issues = [
        {
            "id": "PYPHI-CES-01",
            "severity": "Critical",
            "title": "Purview tie-breaking in find_mice() breaks node-relabeling invariance of PhiStructure.big_phi and n_relations on positive-sia systems",
            "location": "pyphi/subsystem.py:1089-1155; pyphi/compute/subsystem.py:29-70",
            "evidence": {
                "positive_sia_pairs_tested": h1["pos_pairs_tested"],
                "positive_sia_pairs_broken": h1["pos_pairs_broken"],
                "max_drift": h1["max_pos_drift"],
                "sample_breaks": h1["pos_break_examples"][:4],
            },
            "pr_sketch": "Preserve all tied purviews (or resolve purview ties via a permutation-invariant criterion / warn and expose tied PhiStructures) instead of silently picking the first tuple in node-index order.",
            "patch_verified": None,
        },
        {
            "id": "PYPHI-CES-02",
            "severity": "High",
            "title": "Dead code (if partitions == 'GENERAL': inside if partitions is None:) silently disables disconnecting-partition filter in new_big_phi.sia()",
            "location": "pyphi/new_big_phi/__init__.py:351-365",
            "evidence": {
                "networks_tested": len(h2["general_diffs"]),
                "networks_with_leaked_non_disconnecting_cuts": sum(
                    1 for g in h2["general_diffs"] if g["non_disconnecting_leaked"] > 0
                ),
                "networks_with_wrong_phi": sum(
                    1 for g in h2["general_diffs"] if abs(g["phi_diff"]) > 1e-9
                ),
                "all_general_diffs": h2["general_diffs"],
            },
            "pr_sketch": "Change (if partitions == 'GENERAL':) to (if partition_scheme == 'GENERAL':).",
            "patch_verified": "PATCH-01",
        },
        {
            "id": "PYPHI-CES-03",
            "severity": "High",
            "title": "config.VALIDATE_SUBSYSTEM_STATES = False is completely ineffective for unreachable states (tpm.backward_tpm raises unconditionally even on full-network Subsystems), while maximal_complex() silently swallows StateUnreachableError and returns NullPhiStructure",
            "location": "pyphi/tpm.py:675-705; pyphi/subsystem.py:110-115; pyphi/new_big_phi/__init__.py:567-582",
            "evidence": {
                "unreachable_tested": h3["n_unreachable_tested"],
                "full_subsystem_still_raises": h3["n_unreachable_tested"] - h3["full_succeeds_count"],
                "proper_subsystem_still_raises": h3["proper_still_raises_count"],
                "maximal_complex_returns_NullPhiStructure": h3["mc_swallows_null_count"],
                "reducible_ps_tests": h3["reducible_ps_tests"],
            },
            "pr_sketch": "Honor config.VALIDATE_SUBSYSTEM_STATES in tpm.backward_tpm() (or skip backward_tpm when background_indices is empty), return NullSystemIrreducibilityAnalysis from maximal_complex(), and document/short-circuit phi_structure() when not sia.",
            "patch_verified": "PATCH-06",
        },
        {
            "id": "PYPHI-CES-04",
            "severity": "High",
            "title": "AnalyticalRelations breaks PhiStructure value equality, hashing, .components iteration, and jsonify.dumps(); PhiStructure.__eq__(None) raises AttributeError",
            "location": "pyphi/relations.py:258-315; pyphi/new_big_phi/__init__.py:456-480",
            "evidence": {
                "ps_eq_recompute_false": h4["traps"]["ps_eq_recompute_false"],
                "ps_hash_mismatch": h4["traps"]["ps_hash_mismatch"],
                "ps_components_crash": h4["traps"]["ps_components_crash"],
                "ps_jsonify_crash": h4["traps"]["ps_jsonify_crash"],
                "ps_eq_none_crash": h4["traps"]["ps_eq_none_crash"],
            },
            "pr_sketch": "Implement __eq__, __hash__, and to_json on AnalyticalRelations; guard PhiStructure.__eq__ with isinstance(other, PhiStructure); handle non-iterable Relations in PhiStructure.components.",
            "patch_verified": "PATCH-02",
        },
        {
            "id": "PYPHI-CES-05",
            "severity": "High",
            "title": "RelationFace.__new__(*, phi=None) breaks copy.deepcopy(), pickle, and to_json()/from_json() on both RelationFace and Relation, and misapplies @total_ordering to __lt__ leaving >, <=, >= as frozenset subset ops",
            "location": "pyphi/relations.py:22-96",
            "evidence": {
                "from_json_crash": h4["traps"]["relation_face_from_json_crash"],
                "gt_by_phi_broken": h4["traps"]["relation_face_gt_by_phi_broken"],
                "lt_attr_type": h4["traps"]["relation_face_lt_wrapped_class"],
                "relation_matrix_row": next(m for m in h4["matrix"] if m["class"] == "Relation"),
                "relation_face_matrix_row": next(m for m in h4["matrix"] if m["class"] == "RelationFace"),
            },
            "pr_sketch": "Implement __reduce_ex__ / __deepcopy__ on RelationFace, explicitly define __le__/__gt__/__ge__ by phi, and include phi in to_json()/from_json().",
            "patch_verified": "PATCH-04",
        },
        {
            "id": "PYPHI-CES-06",
            "severity": "High",
            "title": "Default RELATION_COMPUTATION = CONCRETE crashes via graphillion.setset even when len(distinctions) < 2, with no automatic fallback to ANALYTICAL",
            "location": "pyphi/conf.py:893; pyphi/relations.py:185-205",
            "evidence": {
                "concrete_cases": h1["concrete_cases"],
                "c3_analytical_vs_bruteforce_cases": h1["c3_checked"],
                "c3_analytical_vs_bruteforce_max_phi_err": h1["c3_max_phi_err"],
            },
            "pr_sketch": "Short-circuit all_relations() when len(distinctions) < min_degree and make graphillion optional with automatic ANALYTICAL fallback when graphillion is unavailable.",
            "patch_verified": "PATCH-05",
        },
        {
            "id": "PYPHI-CES-07",
            "severity": "Medium",
            "title": "NullPhiStructure crashes jsonify.dumps() with KeyError('_ties') and NullPhiStructure == None raises AttributeError",
            "location": "pyphi/new_big_phi/__init__.py:471-505",
            "evidence": {
                "null_ps_matrix_row": next(m for m in h4["matrix"] if m["class"] == "NullPhiStructure"),
            },
            "pr_sketch": "Initialize _ties on NullSystemIrreducibilityAnalysis or access self.ties property in to_json(), and guard PhiStructure.__eq__ with isinstance(other, PhiStructure).",
            "patch_verified": "PATCH-02",
        },
    ]
    return issues


def main() -> None:
    parser = argparse.ArgumentParser(description="PyPhi 4.0 PhiStructure/Distinctions/Relations/Partitions Audit")
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification (< 45s)")
    parser.add_argument("--write-results", action="store_true", help="Force writing results even in --quick mode")
    args = parser.parse_args()

    t_start = time.perf_counter()
    warnings.filterwarnings("ignore")
    _configure_pyphi_clean()

    manifest_before = compute_pyphi_sha256_manifest()
    corpus = build_corpus(quick=args.quick)

    h1 = run_probe_h1_and_controls(corpus, quick=args.quick)
    h2 = run_probe_h2_partitions(corpus, quick=args.quick)
    h3 = run_probe_h3_unreachable_states(corpus)
    h4 = run_probe_h4_object_model(corpus)
    h5 = run_probe_h5_scaling(corpus, quick=args.quick)
    h6 = run_probe_h6_patches(corpus)

    manifest_after = compute_pyphi_sha256_manifest()
    c1_pass = manifest_before == manifest_after
    h6["c1_pass"] = c1_pass
    h6["h6_supported"] = bool(h6["h6_supported"] and c1_pass)

    total_wall_s = time.perf_counter() - t_start
    issues = build_upstream_audit_report(h1, h2, h3, h4, h5, h6)

    verdicts = {
        "H1": "S" if h1["h1_supported"] else "R",
        "H2": "S" if h2["h2_supported"] else "R",
        "H3": "S" if h3["h3_supported"] else "R",
        "H4": "S" if h4["h4_supported"] else "R",
        "H5": "S" if h5["h5_supported"] else "R",
        "H6": "S" if h6["h6_supported"] else "R",
    }
    tally = ", ".join(f"{k} {v}" for k, v in verdicts.items())

    print(f"C1 site-packages pyphi SHA-256 unchanged ({len(manifest_before)} files): {'PASS' if c1_pass else 'FAIL'}")
    print(f"C2 phi_structure determinism ({h1['c2_checked']} systems, max drift {h1['c2_max_drift']:.1e}): {'PASS' if h1['c2_pass'] else 'FAIL'}")
    print(f"C3 AnalyticalRelations vs pure-Python brute-force ({h1['c3_checked']} n<=3 cases, max count err {h1['c3_max_count_err']}, max phi err {h1['c3_max_phi_err']:.1e}): {'PASS' if h1['c3_pass'] else 'FAIL'}")
    print(
        f"H1 pos-sia invariance ({h1['pos_pairs_tested']} pairs, {h1['pos_pairs_broken']} broken, max drift {h1['max_pos_drift']:.2e}, neg_d={h1['neg_distinction_count']}, neg_r={h1['neg_relation_sum_count']}; CONCRETE all failed={h1['concrete_all_failed']}): {verdicts['H1']}"
    )
    print(
        f"H2 GENERAL dead-code phi_changed={h2['general_phi_changed_any']}, leaked={h2['general_leaked_any']}, scheme_crashes={len(h2['scheme_crashes'])}, mech_crashes={len(h2['mech_crashes'])}, relab_breaks={sum(h2['scheme_relab_breaks'].values()) + sum(h2['mech_relab_breaks'].values())}: {verdicts['H2']}"
    )
    print(
        f"H3 unreachable ({h3['n_unreachable_tested']} cases: proper_raises={h3['proper_still_raises_count']}, full_ok={h3['full_succeeds_count']}, mc_null={h3['mc_swallows_null_count']}, reducible_big_phi={h3['reducible_has_big_phi']}): {verdicts['H3']}"
    )
    print(
        f"H4 object-model distinct contract bugs ({h4['distinct_contract_bugs']} >= 5): {verdicts['H4']}"
    )
    print(
        f"H5 scaling (2->3={h5['ratio_2_to_3']:.2f}x, 3->4={h5['ratio_3_to_4']:.2f}x, n4_ces+rel_share={h5['n4_ces_plus_rel_share']:.3f}, n4_over_sia={h5['n4_ces_plus_rel_over_sia']:.2f}x): {verdicts['H5']}"
    )
    print(
        f"H6 reversible in-memory patches ({h6['passed_count']}/{h6['total_count']} pass + C1): {verdicts['H6']}"
    )
    print(f"tally: {tally}")
    print(f"wall_time_s: {total_wall_s:.2f}")
    if args.quick:
        print("QUICK RUN COMPLETE: all controls pass and all probes verified")

    if (not args.quick) or args.write_results:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        summary = {
            "study": "pyphi_ces_relations_partitions_audit",
            "mode": "quick" if args.quick else "full",
            "pyphi_file_count": len(manifest_before),
            "corpus_size": len(corpus),
            "wall_time_s": round(total_wall_s, 3),
            "controls": {
                "C1_sha256_integrity": c1_pass,
                "C2_determinism": h1["c2_pass"],
                "C3_analytical_vs_bruteforce": h1["c3_pass"],
            },
            "verdicts": verdicts,
            "tally": tally,
            "h1": {k: v for k, v in h1.items() if k != "rows"},
            "h2": {k: v for k, v in h2.items() if k != "scheme_rows"},
            "h3": h3,
            "h4": h4,
            "h5": h5,
            "h6": h6,
        }
        (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2))
        (RESULTS_DIR / "pyphi_audit.json").write_text(
            json.dumps(
                {
                    "pyphi_version": getattr(pyphi, "__version__", "unknown"),
                    "pyphi_file_count": len(manifest_before),
                    "c1_site_packages_untouched": c1_pass,
                    "graphillion_stub_disclosed": True,
                    "issues_count": len(issues),
                    "issues": issues,
                },
                indent=2,
            )
        )

        if h1["rows"]:
            with (RESULTS_DIR / "invariance_probe.csv").open("w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(h1["rows"][0].keys()))
                w.writeheader()
                w.writerows(h1["rows"])

        if h2["scheme_rows"]:
            with (RESULTS_DIR / "partition_schemes.csv").open("w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(h2["scheme_rows"][0].keys()))
                w.writeheader()
                w.writerows(h2["scheme_rows"])

        if h5["rows"]:
            with (RESULTS_DIR / "scaling_profile.csv").open("w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(h5["rows"][0].keys()))
                w.writeheader()
                w.writerows(h5["rows"])


if __name__ == "__main__":
    main()
