"""PyPhi 4.0 (b78d0e342) Upstream Audit: TPM Formats, Conditional Independence,
Repertoires, Cut Algebra, Distribution Metrics & PRECISION Sensitivity.

Strictly read-only with respect to site-packages/pyphi/ (SHA-256 verified before
and after every run). Discloses stub graphillion if present.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
os.environ.setdefault("PYPHI_PROGRESS_BARS", "false")

import numpy as np
import pyphi
from pyphi import config, convert, metrics, new_big_phi
config.PROGRESS_BARS = False
from pyphi.direction import Direction
from pyphi.models.cuts import (
    Cut,
    GeneralKCut,
    KCut,
    KPartition,
    NullCut,
    Part,
    SystemPartition,
)
from pyphi.tpm import ExplicitTPM

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def pyphi_sha256_manifest() -> dict[str, Any]:
    pyphi_root = Path(pyphi.__file__).resolve().parent
    py_files = sorted(pyphi_root.rglob("*.py"))
    h_all = hashlib.sha256()
    for p in py_files:
        rel = p.relative_to(pyphi_root).as_posix()
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        h_all.update(f"{digest}  {rel}\n".encode("utf-8"))
    return {
        "pyphi_root": str(pyphi_root),
        "file_count": len(py_files),
        "manifest_sha256": h_all.hexdigest(),
    }


def make_org_network_tpm(n: int, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Canonical n-node organizational coordination SBN TPM (2D, LE order) + exact CM."""
    n_states = 1 << n
    tpm_2d = np.zeros((n_states, n), dtype=np.float64)
    cm = np.ones((n, n), dtype=int) - np.eye(n, dtype=int)
    if n == 3 and rule == "MAJ":
        cm = np.ones((n, n), dtype=int)
    for s_idx in range(n_states):
        state = convert.le_index2state(s_idx, n)
        for j in range(n):
            parents = [state[i] for i in range(n) if cm[i, j]]
            if rule == "AND":
                det = 1 if all(parents) else 0
            elif rule == "XOR":
                det = sum(parents) % 2
            elif rule == "MAJ":
                det = 1 if sum(parents) >= (len(parents) // 2 + 1) else 0
            else:
                raise ValueError(f"Unknown rule: {rule}")
            tpm_2d[s_idx, j] = (1.0 - eps) if det == 1 else eps
    return tpm_2d, cm


def all_states_le(n: int) -> list[tuple[int, ...]]:
    return [convert.le_index2state(i, n) for i in range(1 << n)]


def run_pillar1_tpm_audit() -> dict[str, Any]:
    out: dict[str, Any] = {}
    tpm_2d_sbn, cm3 = make_org_network_tpm(3, "XOR", 0.05)
    tpm_md_sbn = convert.to_multidimensional(tpm_2d_sbn)
    tpm_2d_sbs = convert.state_by_node2state_by_state(tpm_2d_sbn)

    ci_results: dict[str, Any] = {}
    for label, arr in [("2d_sbn", tpm_2d_sbn), ("md_sbn", tpm_md_sbn), ("2d_sbs", tpm_2d_sbs)]:
        etpm = ExplicitTPM(arr)
        try:
            res = etpm.conditionally_independent()
            ci_results[label] = {"ok": True, "result": bool(res), "shape": list(arr.shape)}
        except Exception as exc:
            ci_results[label] = {"ok": False, "error_type": type(exc).__name__, "error": str(exc), "shape": list(arr.shape)}
    out["conditionally_independent_by_format"] = ci_results

    val_results: dict[str, Any] = {}
    for label, arr in [("2d_sbn", tpm_2d_sbn), ("md_sbn", tpm_md_sbn), ("2d_sbs", tpm_2d_sbs)]:
        try:
            etpm = ExplicitTPM(arr, validate=True)
            val_results[label] = {"ok": True, "post_shape": list(etpm.shape)}
        except Exception as exc:
            val_results[label] = {"ok": False, "error_type": type(exc).__name__, "error": str(exc)}
    out["validate_by_format"] = val_results

    conv_results: dict[str, Any] = {}
    for dtype_name, dt in [("float64", np.float64), ("float32", np.float32)]:
        a2d = tpm_2d_sbn.astype(dt)
        amd = convert.to_multidimensional(a2d)
        asbs = convert.state_by_node2state_by_state(a2d)
        back_md = convert.state_by_state2state_by_node(asbs)
        back_2d = convert.to_2dimensional(back_md)
        max_abs_err = float(np.max(np.abs(back_2d.astype(np.float64) - tpm_2d_sbn)))
        self_err = float(np.max(np.abs(back_2d - a2d)))
        sbs_row_err = float(np.max(np.abs(asbs.sum(axis=1) - 1.0)))
        try:
            ExplicitTPM(asbs, validate=True)
            sbs_val_ok = True
            sbs_val_err = ""
        except Exception as exc:
            sbs_val_ok = False
            sbs_val_err = f"{type(exc).__name__}: {exc}"
        conv_results[dtype_name] = {
            "in_dtype": str(a2d.dtype),
            "md_dtype": str(amd.dtype),
            "sbs_dtype": str(asbs.dtype),
            "back_md_dtype": str(back_md.dtype),
            "max_abs_err_vs_f64": max_abs_err,
            "self_roundtrip_err": self_err,
            "sbs_max_rowsum_err": sbs_row_err,
            "sbs_validate_ok": sbs_val_ok,
            "sbs_validate_err": sbs_val_err,
        }

    padded = np.zeros((16, 6), dtype=np.float64)
    padded[::2, ::2] = tpm_2d_sbn
    view_nc = padded[::2, ::2]
    assert not view_nc.flags["C_CONTIGUOUS"]
    nc_md = convert.to_multidimensional(view_nc)
    nc_sbs = convert.state_by_node2state_by_state(view_nc)
    nc_back = convert.to_2dimensional(convert.state_by_state2state_by_node(nc_sbs))
    try:
        hash(ExplicitTPM(view_nc))
        nc_hash_ok, nc_hash_err = True, ""
    except Exception as exc:
        nc_hash_ok, nc_hash_err = False, f"{type(exc).__name__}: {exc}"
    try:
        hash(ExplicitTPM(nc_md))
        nc_md_hash_ok, nc_md_hash_err = True, ""
    except Exception as exc:
        nc_md_hash_ok, nc_md_hash_err = False, f"{type(exc).__name__}: {exc}"
    conv_results["non_contiguous_view"] = {
        "c_contiguous": bool(view_nc.flags["C_CONTIGUOUS"]),
        "roundtrip_max_err": float(np.max(np.abs(nc_back - tpm_2d_sbn))),
        "explicit_tpm_2d_hash_ok": nc_hash_ok,
        "explicit_tpm_2d_hash_err": nc_hash_err,
        "explicit_tpm_md_hash_ok": nc_md_hash_ok,
        "explicit_tpm_md_hash_err": nc_md_hash_err,
    }
    out["conversions_and_dtypes"] = conv_results

    deltas = [1e-16, 1e-15, 1e-12, 1e-9, 1e-7, 1e-6, 1e-5]
    boundary_rows = []
    base_const = np.full((8, 3), 0.5, dtype=np.float64)
    base_det = np.zeros((8, 3), dtype=np.float64)
    base_det[:, 0] = 1.0
    for d in deltas:
        t_pert = base_const.copy()
        t_pert[1, 1] = 0.5 + d
        et = ExplicitTPM(convert.to_multidimensional(t_pert))
        cm_inf = et.infer_cm()
        td = base_det.copy()
        td[0, 1] = d
        is_det = bool(ExplicitTPM(td).is_deterministic())
        boundary_rows.append({
            "delta": d,
            "float64_distinct": bool((0.5 + d) != 0.5),
            "inferred_edge_0_to_1": int(cm_inf[0, 1]),
            "inferred_total_edges": int(cm_inf.sum()),
            "is_deterministic_with_delta": is_det,
        })
    out["near_boundary_infer_cm_and_det"] = boundary_rows

    et_md = ExplicitTPM(tpm_md_sbn)
    orig_to_md = ExplicitTPM.to_multidimensional_state_by_node
    call_count = 0
    def counting_to_md(self):
        nonlocal call_count
        call_count += 1
        return orig_to_md(self)
    ExplicitTPM.to_multidimensional_state_by_node = counting_to_md
    try:
        cm_inferred = et_md.infer_cm()
    finally:
        ExplicitTPM.to_multidimensional_state_by_node = orig_to_md
    out["infer_cm_redundant_to_md_calls"] = {
        "n": 3,
        "calls_for_single_infer_cm": call_count,
        "expected_minimal_calls": 1,
        "cm_matches_true": bool(np.array_equal(cm_inferred, cm3)),
    }

    et_sbs = ExplicitTPM(tpm_2d_sbs, validate=False)
    out["sbs_number_of_units_bug"] = {
        "true_n": 3,
        "sbs_shape": list(tpm_2d_sbs.shape),
        "reported_number_of_units": int(et_sbs.number_of_units),
        "bug_present": int(et_sbs.number_of_units) != 3,
    }
    return out


def run_pillar2_repertoire_audit(quick: bool = False) -> dict[str, Any]:
    out: dict[str, Any] = {}
    rules = ["AND", "XOR", "MAJ"]
    ns = [3] if quick else [3, 4]
    max_norm_err_f64 = 0.0
    max_marg_err_f64 = 0.0
    max_perm_err_f64 = 0.0
    max_f32_l1_drift = 0.0
    f32_repertoire_dtypes: set[str] = set()
    checked_repertoires = 0

    for n in ns:
        perm = tuple((i + 1) % n for i in range(n))
        inv_perm = tuple(perm.index(i) for i in range(n))
        for rule in rules:
            tpm64, cm = make_org_network_tpm(n, rule, 0.05)
            tpm32 = tpm64.astype(np.float32)
            net64 = pyphi.Network(tpm64, cm=cm)
            net32 = pyphi.Network(tpm32, cm=cm)
            n_states = 1 << n
            tpm64_perm = np.zeros_like(tpm64)
            cm_perm = np.zeros_like(cm)
            for i in range(n):
                for j in range(n):
                    cm_perm[perm[i], perm[j]] = cm[i, j]
            for s_new_idx in range(n_states):
                s_new = convert.le_index2state(s_new_idx, n)
                s_old = tuple(s_new[perm[i]] for i in range(n))
                s_old_idx = convert.state2le_index(s_old)
                for i in range(n):
                    tpm64_perm[s_new_idx, perm[i]] = tpm64[s_old_idx, i]
            net_perm = pyphi.Network(tpm64_perm, cm=cm_perm)

            sample_states = [(0,) * n, (1,) * n, tuple(i % 2 for i in range(n))]
            for st in sample_states:
                sub64 = pyphi.Subsystem(net64, st)
                sub32 = pyphi.Subsystem(net32, st)
                st_perm = tuple(st[inv_perm[k]] for k in range(n))
                sub_perm = pyphi.Subsystem(net_perm, st_perm)
                for fn_name in ["unconstrained_cause_repertoire", "unconstrained_effect_repertoire"]:
                    r64 = getattr(sub64, fn_name)(sub64.node_indices)
                    r32 = getattr(sub32, fn_name)(sub32.node_indices)
                    f32_repertoire_dtypes.add(str(r32.dtype))
                    max_norm_err_f64 = max(max_norm_err_f64, abs(float(r64.sum()) - 1.0))
                    max_f32_l1_drift = max(max_f32_l1_drift, float(np.sum(np.abs(r64 - r32.astype(np.float64)))))
                    checked_repertoires += 1
                mechs = [(0,), (0, 1)]
                purvs = [(1,), (0, 1), sub64.node_indices]
                for m in mechs:
                    for p in purvs:
                        for d_name, fn in [("cause", "cause_repertoire"), ("effect", "effect_repertoire")]:
                            r64 = getattr(sub64, fn)(m, p)
                            r32 = getattr(sub32, fn)(m, p)
                            f32_repertoire_dtypes.add(str(r32.dtype))
                            max_norm_err_f64 = max(max_norm_err_f64, abs(float(r64.sum()) - 1.0))
                            max_f32_l1_drift = max(max_f32_l1_drift, float(np.sum(np.abs(r64 - r32.astype(np.float64)))))
                            checked_repertoires += 1
                            exp_fn = "expand_cause_repertoire" if d_name == "cause" else "expand_effect_repertoire"
                            rexp = getattr(sub64, exp_fn)(r64)
                            max_norm_err_f64 = max(max_norm_err_f64, abs(float(rexp.sum()) - 1.0))
                            other_axes = tuple(i for i in range(n) if i not in p)
                            if other_axes:
                                marg = rexp.sum(axis=other_axes, keepdims=True)
                                max_marg_err_f64 = max(max_marg_err_f64, float(np.max(np.abs(marg - r64))))
                            m_p = tuple(sorted(perm[i] for i in m))
                            p_p = tuple(sorted(perm[i] for i in p))
                            r_perm = getattr(sub_perm, fn)(m_p, p_p)
                            r_back = np.transpose(r_perm, perm)
                            max_perm_err_f64 = max(max_perm_err_f64, float(np.max(np.abs(r_back - r64))))

    out["f64_max_norm_err"] = max_norm_err_f64
    out["f64_max_marg_err"] = max_marg_err_f64
    out["f64_max_perm_err"] = max_perm_err_f64
    out["f32_max_l1_drift"] = max_f32_l1_drift
    out["f32_repertoire_dtypes"] = sorted(f32_repertoire_dtypes)
    out["checked_repertoires"] = checked_repertoires

    tpm_det, cm_det = make_org_network_tpm(3, "AND", 0.0)
    net_det = pyphi.Network(tpm_det, cm=cm_det)
    sub_det = pyphi.Subsystem(net_det, (0, 0, 0))
    edge_cases: dict[str, Any] = {}
    for label, fn, args in [
        ("empty_mech_cause", sub_det.cause_repertoire, ((), (0, 1))),
        ("empty_mech_effect", sub_det.effect_repertoire, ((), (0, 1))),
        ("empty_purv_cause", sub_det.cause_repertoire, ((0,), ())),
        ("empty_purv_effect", sub_det.effect_repertoire, ((0,), ())),
        ("both_empty_cause", sub_det.cause_repertoire, ((), ())),
        ("both_empty_effect", sub_det.effect_repertoire, ((), ())),
    ]:
        try:
            r = fn(*args)
            edge_cases[label] = {"ok": True, "shape": list(r.shape), "sum": float(r.sum()), "has_nan": bool(np.isnan(r).any())}
        except Exception as exc:
            edge_cases[label] = {"ok": False, "error_type": type(exc).__name__, "error": str(exc)}

    try:
        sub_unreach = pyphi.Subsystem(net_det, (1, 1, 0))
        cr_unreach = sub_unreach.cause_repertoire((0, 1, 2), (0, 1, 2))
        edge_cases["unreachable_state_110_cause_repertoire"] = {
            "ok": True,
            "shape": list(cr_unreach.shape),
            "sum": float(cr_unreach.sum()),
            "has_nan": bool(np.isnan(cr_unreach).any()),
            "all_zero": bool(np.all(cr_unreach == 0)),
        }
    except Exception as exc:
        edge_cases["unreachable_state_110_cause_repertoire"] = {"ok": False, "error_type": type(exc).__name__, "error": str(exc)}

    # Also test unreachable mechanism state inside a VALID reachable state (1,0,0) with subset? No, check (1,1,0) with validate_state=False vs default
    out["edge_cases"] = edge_cases
    return out


def run_pillar3_cut_algebra_audit() -> dict[str, Any]:
    out: dict[str, Any] = {}
    sp_cause = SystemPartition(Direction.CAUSE, (0,), (1, 2))
    sp_effect = SystemPartition(Direction.EFFECT, (0,), (1, 2))
    sp_set = {sp_cause, sp_effect}
    out["system_partition_eq_hash_bug"] = {
        "sp_cause_repr": repr(sp_cause),
        "sp_effect_repr": repr(sp_effect),
        "eq_returns_true": bool(sp_cause == sp_effect),
        "hash_equal": bool(hash(sp_cause) == hash(sp_effect)),
        "set_len_collapsed_to_1": len(sp_set) == 1,
        "bug_present": bool(sp_cause == sp_effect and hash(sp_cause) == hash(sp_effect)),
    }

    c1 = Cut((0,), (1, 2))
    c1_rt = Cut.from_json(json.loads(json.dumps(c1.to_json())))
    try:
        hash(c1_rt)
        c1_rt_hashable, c1_rt_hash_err = True, ""
    except Exception as exc:
        c1_rt_hashable, c1_rt_hash_err = False, f"{type(exc).__name__}: {exc}"
    out["cut_json_roundtrip_bug"] = {
        "orig_types": [type(c1.from_nodes).__name__, type(c1.to_nodes).__name__],
        "roundtrip_types": [type(c1_rt.from_nodes).__name__, type(c1_rt.to_nodes).__name__],
        "eq_after_json_roundtrip": bool(c1 == c1_rt),
        "roundtrip_hashable": c1_rt_hashable,
        "roundtrip_hash_err": c1_rt_hash_err,
        "bug_present": (not bool(c1 == c1_rt)) or (not c1_rt_hashable),
    }

    zero_cm = np.zeros((3, 3), dtype=int)
    gkc_zero = GeneralKCut((0, 1, 2), zero_cm)
    try:
        nf = gkc_zero.normalization_factor()
        nf_val = float(nf)
        nf_err = ""
        nf_is_inf_or_nan = bool(math.isinf(nf_val) or math.isnan(nf_val))
    except Exception as exc:
        nf_val = None
        nf_err = f"{type(exc).__name__}: {exc}"
        nf_is_inf_or_nan = True
    out["general_kcut_zero_norm_bug"] = {
        "value": "inf" if (nf_val is not None and math.isinf(nf_val)) else nf_val,
        "error": nf_err,
        "bug_present": nf_is_inf_or_nan,
    }

    c_disjoint = Cut((0,), (1, 2))
    c_overlap = Cut((0, 1), (1, 2))
    out["splits_mechanism_checks"] = {
        "disjoint_splits_01": bool(c_disjoint.splits_mechanism((0, 1))),
        "disjoint_splits_12": bool(c_disjoint.splits_mechanism((1, 2))),
        "overlap_splits_single_node_1": bool(c_overlap.splits_mechanism((1,))),
        "overlap_cut_matrix_diag_11": float(c_overlap.cut_matrix(3)[1, 1]),
    }

    pA = Part((0,), (0,))
    pB = Part((1, 2), (1, 2))
    kc1 = KCut(Direction.CAUSE, KPartition(pA, pB))
    kc2 = KCut(Direction.CAUSE, KPartition(pB, pA))
    out["kcut_part_order_eq"] = {
        "cut_matrices_equal": bool(np.array_equal(kc1.cut_matrix(3), kc2.cut_matrix(3))),
        "kcut_eq": bool(kc1 == kc2),
        "kcut_hash_eq": bool(hash(kc1) == hash(kc2)),
    }

    tpm3, cm3 = make_org_network_tpm(3, "XOR", 0.05)
    net3 = pyphi.Network(tpm3, cm=cm3)
    sub3 = pyphi.Subsystem(net3, (0, 0, 0))
    t0 = time.perf_counter()
    s_cut1 = sub3.apply_cut(c_disjoint)
    s_cut2 = sub3.apply_cut(c_disjoint)
    t_apply = (time.perf_counter() - t0) * 1000.0
    out["apply_cut_checks"] = {
        "distinct_objects_same_cut": s_cut1 is not s_cut2,
        "equal_subsystems": bool(s_cut1 == s_cut2),
        "two_apply_cut_ms": round(t_apply, 4),
        "null_cut_preserves_cm": bool(np.array_equal(sub3.apply_cut(NullCut((0, 1, 2))).cm, sub3.cm)),
    }
    return out


def run_pillar4_metrics_audit() -> dict[str, Any]:
    dist = metrics.distribution
    out: dict[str, Any] = {}
    p_eq = np.array([0.25, 0.75], dtype=np.float64)
    out["baseline_identical"] = {
        "L1": float(dist.l1(p_eq, p_eq)),
        "KLD": float(dist.kld(p_eq, p_eq)),
        "ID": float(dist.intrinsic_difference(p_eq, p_eq)),
        "GID_sum": float(np.sum(dist.generalized_intrinsic_difference(p_eq, p_eq, p_eq))),
    }

    cases = {
        "p_pos_q_zero": (np.array([1.0, 0.0]), np.array([0.0, 1.0])),
        "p_zero_q_pos_at_0": (np.array([0.0, 1.0]), np.array([0.5, 0.5])),
        "both_zero_entry": (np.array([0.0, 1.0]), np.array([0.0, 1.0])),
        "neg_zero": (np.array([-0.0, 1.0]), np.array([0.0, 1.0])),
        "near_zero_1e-300": (np.array([1e-300, 1.0 - 1e-300]), np.array([0.0, 1.0])),
        "near_zero_1e-16": (np.array([0.5, 0.5]), np.array([1e-16, 1.0 - 1e-16])),
    }

    def safe_num(val: Any) -> Any:
        if isinstance(val, np.ndarray):
            return [safe_num(x) for x in val.ravel().tolist()]
        f = float(val)
        if math.isnan(f):
            return "nan"
        if math.isinf(f):
            return "inf" if f > 0 else "-inf"
        return f

    case_results: dict[str, Any] = {}
    for name, (p, q) in cases.items():
        pmi_scalar = [safe_num(dist.pointwise_mutual_information(float(pi), float(qi))) for pi, qi in zip(p, q)]
        pmi_vec = safe_num(dist.pointwise_mutual_information_vector(p, q))
        gid_vec = safe_num(dist.generalized_intrinsic_difference(p, q, p))
        apmi_0 = safe_num(dist.absolute_pointwise_mutual_information(p, q, 0))
        id_val = safe_num(dist.intrinsic_difference(p, q))
        kld_val = safe_num(dist.kld(p, q))
        l1_val = safe_num(dist.l1(p, q))
        case_results[name] = {
            "pmi_scalar": pmi_scalar,
            "pmi_vector": pmi_vec,
            "gid_vector": gid_vec,
            "apmi_state0": apmi_0,
            "ID": id_val,
            "KLD": kld_val,
            "L1": l1_val,
        }
    out["singular_cases"] = case_results

    p_s = np.array([0.5, 0.5])
    q_s = np.array([0.0, 1.0])
    pmi_v = dist.pointwise_mutual_information_vector(p_s, q_s)
    gid_v = dist.generalized_intrinsic_difference(p_s, q_s, p_s)
    gid_diff_sel = dist.generalized_intrinsic_difference(
        np.array([0.0, 1.0]), np.array([0.5, 0.5]), np.array([0.5, 0.5])
    )
    out["pmi_vector_float64_max_bug"] = {
        "pmi_vector_posinf_replaced_with": float(pmi_v[0]),
        "equals_finfo_max": bool(float(pmi_v[0]) == float(np.finfo(np.float64).max)),
        "pmi_scalar_same_input": float(dist.pointwise_mutual_information(0.5, 0.0)),
        "gid_with_p_pos_q_zero": float(gid_v[0]),
        "gid_with_p_zero_q_pos_distinct_selectivity": float(gid_diff_sel[0]),
        "bug_present": bool(float(pmi_v[0]) == float(np.finfo(np.float64).max)),
    }
    out["metric_disagreement_p10_q01"] = {
        "KLD": case_results["p_pos_q_zero"]["KLD"],
        "ID": case_results["p_pos_q_zero"]["ID"],
        "PMI_scalar_0": case_results["p_pos_q_zero"]["pmi_scalar"][0],
        "PMI_vector_0": case_results["p_pos_q_zero"]["pmi_vector"][0],
        "APMI_0": case_results["p_pos_q_zero"]["apmi_state0"],
    }
    return out


def _eval_precision_task(args: tuple[int, str, float, list[int], bool]) -> list[dict[str, Any]]:
    n, rule, eps, precisions, quick = args
    tpm, cm = make_org_network_tpm(n, rule, eps)
    net = pyphi.Network(tpm, cm=cm)
    states = all_states_le(n)
    if quick and n == 4:
        states = states[:4]
    rows: list[dict[str, Any]] = []
    for prec in precisions:
        with config.override(PRECISION=prec):
            for st in states:
                sub = pyphi.Subsystem(net, st)
                sia = new_big_phi.sia(sub)
                phi_val = float(sia.phi)
                part_str = repr(sia.partition)
                rows.append({
                    "n": n,
                    "rule": rule,
                    "eps": eps,
                    "state": "".join(str(b) for b in st),
                    "precision": prec,
                    "phi": phi_val,
                    "sign": 1 if phi_val > 0 else (-1 if phi_val < 0 else 0),
                    "partition": part_str,
                })
    return rows


def run_pillar5_precision_sweep(quick: bool = False, jobs: int = 2) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    precisions = [4, 6, 8, 10, 13, 16]
    rules = ["AND", "XOR", "MAJ"]
    epsilons = [0.05, 1e-3, 1e-6]
    ns = [3, 4]
    tasks = [(n, r, e, precisions, quick) for n in ns for r in rules for e in epsilons]
    all_rows: list[dict[str, Any]] = []
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=min(jobs, 2)) as ex:
            for chunk in ex.map(_eval_precision_task, tasks):
                all_rows.extend(chunk)
    else:
        for t in tasks:
            all_rows.extend(_eval_precision_task(t))

    by_key: dict[tuple[int, str, float, str], dict[int, dict[str, Any]]] = {}
    for row in all_rows:
        k = (row["n"], row["rule"], row["eps"], row["state"])
        by_key.setdefault(k, {})[row["precision"]] = row

    summary_by_prec_eps: dict[str, Any] = {}
    for prec in precisions:
        for eps in epsilons:
            total = 0
            mip_flips = 0
            sign_flips = 0
            max_abs_dphi = 0.0
            example_flip = None
            for k, pmap in by_key.items():
                if k[2] != eps:
                    continue
                ref = pmap[13]
                cur = pmap[prec]
                total += 1
                dphi = abs(cur["phi"] - ref["phi"])
                if dphi > max_abs_dphi:
                    max_abs_dphi = dphi
                m_flip = cur["partition"] != ref["partition"]
                s_flip = cur["sign"] != ref["sign"]
                if m_flip:
                    mip_flips += 1
                if s_flip:
                    sign_flips += 1
                if (m_flip or s_flip) and example_flip is None:
                    example_flip = {
                        "n": k[0],
                        "rule": k[1],
                        "eps": k[2],
                        "state": k[3],
                        "phi_cur": cur["phi"],
                        "phi_ref13": ref["phi"],
                        "part_cur": cur["partition"],
                        "part_ref13": ref["partition"],
                    }
            summary_by_prec_eps[f"P{prec}_eps{eps}"] = {
                "precision": prec,
                "eps": eps,
                "total_states": total,
                "mip_flips_vs_P13": mip_flips,
                "sign_flips_vs_P13": sign_flips,
                "max_abs_dphi_vs_P13": max_abs_dphi,
                "example_flip": example_flip,
            }
    out = {
        "total_sia_calls": len(all_rows),
        "unique_network_states": len(by_key),
        "precisions": precisions,
        "epsilons": epsilons,
        "summary_by_prec_eps": summary_by_prec_eps,
    }
    return out, all_rows


def build_pyphi_audit_specs(p1, p2, p3, p4, p5) -> list[dict[str, Any]]:
    specs: list[dict[str, Any]] = []
    if not p1["conditionally_independent_by_format"]["2d_sbn"]["ok"]:
        specs.append({
            "id": "PYPHI-MATH-01",
            "severity": "High",
            "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPMs",
            "location": "pyphi/tpm.py:329-341",
            "observed": p1["conditionally_independent_by_format"]["2d_sbn"],
            "expected": "Return True for any valid 2D state-by-node TPM (matching MD SBN and 2D SBS).",
            "minimal_reproducer": "ExplicitTPM(np.full((8, 3), 0.5)).conditionally_independent()",
            "proposed_fix": "Use self.to_multidimensional_state_by_node() before subtracting there_and_back_again.",
        })
    if p1["sbs_number_of_units_bug"]["bug_present"]:
        specs.append({
            "id": "PYPHI-MATH-02",
            "severity": "Medium",
            "title": "ExplicitTPM.number_of_units returns 2^n instead of n for unvalidated 2D state-by-state TPMs",
            "location": "pyphi/tpm.py:306-310",
            "observed": p1["sbs_number_of_units_bug"],
            "expected": "Return int(np.log2(self._tpm.shape[0])) when self.is_state_by_state() is True.",
            "minimal_reproducer": "ExplicitTPM(convert.sbn2sbs(np.full((8, 3), 0.5)), validate=False).number_of_units",
            "proposed_fix": "Branch on self.is_state_by_state() inside ExplicitTPM.number_of_units.",
        })
    if all(r["inferred_edge_0_to_1"] == 1 for r in p1["near_boundary_infer_cm_and_det"] if r["float64_distinct"]):
        specs.append({
            "id": "PYPHI-MATH-03",
            "severity": "High",
            "title": "ExplicitTPM.infer_edge() uses exact != with no tolerance, turning 1e-16 float noise into full CM edges",
            "location": "pyphi/tpm.py:470-476",
            "observed": {
                "min_delta_flagged_as_edge": min(r["delta"] for r in p1["near_boundary_infer_cm_and_det"] if r["inferred_edge_0_to_1"] == 1),
                "flagged_count": sum(r["inferred_edge_0_to_1"] for r in p1["near_boundary_infer_cm_and_det"]),
            },
            "expected": "Optional tolerance parameter (or utils.eq) so sub-PRECISION float noise does not create ghost edges.",
            "minimal_reproducer": "t = np.full((8, 3), 0.5); t[1, 1] += 1e-15; ExplicitTPM(convert.to_multidimensional(t)).infer_cm()[0, 1]",
            "proposed_fix": "Add optional atol parameter to infer_edge/infer_cm and vectorize context comparison.",
        })
    if p1["infer_cm_redundant_to_md_calls"]["calls_for_single_infer_cm"] > 1:
        specs.append({
            "id": "PYPHI-MATH-04",
            "severity": "Low",
            "title": "ExplicitTPM.infer_cm() redundantly invokes to_multidimensional_state_by_node() (n^2 + 1) times",
            "location": "pyphi/tpm.py:475,482-487",
            "observed": p1["infer_cm_redundant_to_md_calls"],
            "expected": "Convert once in infer_cm() and reuse the multidimensional array across all (a, b) pairs.",
            "minimal_reproducer": "Count ExplicitTPM.to_multidimensional_state_by_node calls during infer_cm() (10 calls for n=3).",
            "proposed_fix": "Factor out _infer_edge_md(tpm_md, a, b, contexts) called by both infer_edge and infer_cm.",
        })
    if p2["f32_max_l1_drift"] > 1e-7:
        specs.append({
            "id": "PYPHI-MATH-05",
            "severity": "Medium",
            "title": "float32 TPMs propagate float32 precision drift into Subsystem repertoires without upcasting or warning",
            "location": "pyphi/tpm.py:226-235, pyphi/subsystem.py:534-628",
            "observed": {
                "f32_max_l1_drift": p2["f32_max_l1_drift"],
                "f32_repertoire_dtypes": p2["f32_repertoire_dtypes"],
                "sbs_f32_max_rowsum_err": p1["conversions_and_dtypes"]["float32"]["sbs_max_rowsum_err"],
            },
            "expected": "Upcast floating TPMs to np.float64 in ExplicitTPM.__init__ or warn explicitly.",
            "minimal_reproducer": "pyphi.Subsystem(pyphi.Network(tpm.astype(np.float32), cm=cm), state).cause_repertoire((0,), (0, 1))",
            "proposed_fix": "Coerce floating TPM arrays to np.float64 in ExplicitTPM.__init__.",
        })
    if p3["system_partition_eq_hash_bug"]["bug_present"]:
        specs.append({
            "id": "PYPHI-MATH-06",
            "severity": "High",
            "title": "SystemPartition inherits Cut.__eq__ and Cut.__hash__, silently ignoring self.direction",
            "location": "pyphi/models/cuts.py:171-176,202-225",
            "observed": p3["system_partition_eq_hash_bug"],
            "expected": "SystemPartition(Direction.CAUSE, (0,), (1, 2)) != SystemPartition(Direction.EFFECT, (0,), (1, 2)) with distinct hashes.",
            "minimal_reproducer": "SystemPartition(Direction.CAUSE, (0,), (1, 2)) == SystemPartition(Direction.EFFECT, (0,), (1, 2))",
            "proposed_fix": "Override __eq__ and __hash__ on SystemPartition to include self.direction.",
        })
    if p3["cut_json_roundtrip_bug"]["bug_present"]:
        specs.append({
            "id": "PYPHI-MATH-07",
            "severity": "Medium",
            "title": "Cut.from_json() preserves JSON lists instead of tuples, breaking equality and raising TypeError on hash()",
            "location": "pyphi/models/cuts.py:192-199",
            "observed": p3["cut_json_roundtrip_bug"],
            "expected": "Cut.from_json(json.loads(json.dumps(cut.to_json()))) == cut and hashable.",
            "minimal_reproducer": "c = Cut((0,), (1, 2)); c2 = Cut.from_json(json.loads(json.dumps(c.to_json()))); hash(c2)",
            "proposed_fix": "Convert from_nodes and to_nodes to tuple(...) in Cut.from_json.",
        })
    if p3["general_kcut_zero_norm_bug"]["bug_present"]:
        specs.append({
            "id": "PYPHI-MATH-08",
            "severity": "Low",
            "title": "GeneralKCut.normalization_factor() divides by zero (returns inf) on an all-zero cut matrix",
            "location": "pyphi/models/cuts.py:293-295",
            "observed": p3["general_kcut_zero_norm_bug"],
            "expected": "Guard sum == 0 (return 0.0 or raise ValueError) instead of returning inf.",
            "minimal_reproducer": "GeneralKCut((0, 1, 2), np.zeros((3, 3), dtype=int)).normalization_factor()",
            "proposed_fix": "Check total = np.sum(self._cut_matrix); handle total == 0 explicitly.",
        })
    if p4["pmi_vector_float64_max_bug"]["bug_present"]:
        specs.append({
            "id": "PYPHI-MATH-09",
            "severity": "Critical",
            "title": "pointwise_mutual_information_vector() converts +-inf to +-1.7977e+308 via bare np.nan_to_num(), corrupting GID and APMI",
            "location": "pyphi/metrics/distribution.py:629-666",
            "observed": p4["pmi_vector_float64_max_bug"],
            "expected": "Consistent +-inf or 0.0 semantics (matching scalar PMI), never silent float64 max 1.7976931348623157e+308.",
            "minimal_reproducer": "pyphi.metrics.distribution.pointwise_mutual_information_vector(np.array([0.5, 0.5]), np.array([0.0, 1.0]))",
            "proposed_fix": "Pass posinf/neginf explicitly or use np.where((p == 0) | (q == 0), 0.0, np.log2(p / q)) in pointwise_mutual_information_vector and APMI.",
        })
    p6_e6 = p5["summary_by_prec_eps"]["P6_eps1e-06"]
    if p6_e6["mip_flips_vs_P13"] > 0 or p6_e6["sign_flips_vs_P13"] > 0 or p6_e6["max_abs_dphi_vs_P13"] > 1e-4:
        specs.append({
            "id": "PYPHI-MATH-10",
            "severity": "High",
            "title": "Default PRECISION=6 causes MIP flips, sign flips, and large |dPhi| errors at eps=1e-6 vs PRECISION=13",
            "location": "pyphi/conf.py:130, pyphi/metrics/distribution.py:739, pyphi/new_big_phi/__init__.py",
            "observed": p6_e6,
            "expected": "Consistent MIP selection and sign at eps=1e-6 without premature 6-decimal rounding.",
            "minimal_reproducer": "Compare new_big_phi.sia(sub) under PRECISION=6 vs PRECISION=13 on canonical n=3/4 org networks at eps=1e-6.",
            "proposed_fix": "Raise default PRECISION or avoid rounding intermediate partition comparisons before final output.",
        })
    unreach = p2["edge_cases"].get("unreachable_state_110_cause_repertoire", {})
    if unreach.get("ok") and (unreach.get("has_nan") or unreach.get("all_zero") or abs(unreach.get("sum", 1.0) - 1.0) > 1e-9):
        specs.append({
            "id": "PYPHI-MATH-11",
            "severity": "Medium",
            "title": "Subsystem.cause_repertoire() returns non-normalized zero/NaN array on unreachable deterministic state",
            "location": "pyphi/subsystem.py (cause_repertoire)",
            "observed": unreach,
            "expected": "Raise StateUnreachableError or clearly document unnormalized zero repertoire.",
            "minimal_reproducer": "pyphi.Subsystem(pyphi.Network(and3_det_tpm, cm=cm), (1, 1, 0)).cause_repertoire((0, 1, 2), (0, 1, 2))",
            "proposed_fix": "Validate reachability or raise descriptive error on zero total probability mass.",
        })
    if not p1["conversions_and_dtypes"]["non_contiguous_view"]["explicit_tpm_2d_hash_ok"]:
        specs.append({
            "id": "PYPHI-MATH-12",
            "severity": "Medium",
            "title": "hash(ExplicitTPM(non_contiguous_view)) fails on non-C-contiguous numpy views",
            "location": "pyphi/tpm.py:532-534, pyphi/utils.py (np_hash)",
            "observed": p1["conversions_and_dtypes"]["non_contiguous_view"],
            "expected": "Hash any valid numpy array view regardless of memory layout.",
            "minimal_reproducer": "a = np.zeros((16, 6)); a[::2, ::2] = 0.5; hash(ExplicitTPM(a[::2, ::2]))",
            "proposed_fix": "Use np.ascontiguousarray(a) inside utils.np_hash before hashing bytes.",
        })
    return specs


def evaluate_hypotheses(p1, p2, p3, p4, p5, specs, c1_pass) -> dict[str, Any]:
    h1_a = (not p1["conditionally_independent_by_format"]["2d_sbn"]["ok"]) and p1["conditionally_independent_by_format"]["md_sbn"]["ok"] and p1["conditionally_independent_by_format"]["2d_sbs"]["ok"]
    distinct_rows = [r for r in p1["near_boundary_infer_cm_and_det"] if r["float64_distinct"]]
    h1_b = len(distinct_rows) > 0 and all(r["inferred_edge_0_to_1"] == 1 for r in distinct_rows)
    h1_c = p1["conversions_and_dtypes"]["float32"]["max_abs_err_vs_f64"] > 1e-7
    h1 = (int(h1_a) + int(h1_b) + int(h1_c)) >= 3

    h2_f64_ok = p2["f64_max_norm_err"] <= 1e-12 and p2["f64_max_marg_err"] <= 1e-12 and p2["f64_max_perm_err"] <= 1e-12
    h2_f32_drift = p2["f32_max_l1_drift"] > 1e-7
    unreach = p2["edge_cases"].get("unreachable_state_110_cause_repertoire", {})
    h2_edge_anom = (not unreach.get("ok", True)) or unreach.get("has_nan", False) or unreach.get("all_zero", False) or (abs(unreach.get("sum", 1.0) - 1.0) > 1e-9)
    h2 = h2_f64_ok and h2_f32_drift and h2_edge_anom

    h3_a = p3["system_partition_eq_hash_bug"]["bug_present"]
    h3_b = p3["cut_json_roundtrip_bug"]["bug_present"]
    h3_c = p3["general_kcut_zero_norm_bug"]["bug_present"]
    h3 = (int(h3_a) + int(h3_b) + int(h3_c)) >= 3

    h4_a = p4["pmi_vector_float64_max_bug"]["bug_present"]
    md = p4["metric_disagreement_p10_q01"]
    distinct_vals = {str(md["KLD"]), str(md["ID"]), str(md["PMI_scalar_0"]), str(md["PMI_vector_0"])}
    h4_b = len(distinct_vals) >= 2
    h4 = h4_a and h4_b

    p6_e6 = p5["summary_by_prec_eps"]["P6_eps1e-06"]
    p4_e3 = p5["summary_by_prec_eps"]["P4_eps0.001"]
    h5 = (
        p6_e6["mip_flips_vs_P13"] >= 1
        and p6_e6["sign_flips_vs_P13"] >= 1
        and p6_e6["max_abs_dphi_vs_P13"] > 1e-4
        and (p4_e3["mip_flips_vs_P13"] >= 1 or p4_e3["sign_flips_vs_P13"] >= 1)
    )

    h6 = len(specs) >= 8 and c1_pass
    return {
        "H1": {"supported": h1, "details": {"a_2d_sbn_ci_err": h1_a, "b_boundary_edges": h1_b, "c_f32_drift": h1_c}},
        "H2": {"supported": h2, "details": {"f64_ok": h2_f64_ok, "f32_drift": h2_f32_drift, "edge_anom": h2_edge_anom}},
        "H3": {"supported": h3, "details": {"a_sp_eq_hash": h3_a, "b_json_rt": h3_b, "c_zero_norm": h3_c}},
        "H4": {"supported": h4, "details": {"a_pmi_vec_max": h4_a, "b_metric_disagreement": h4_b, "distinct_vals": sorted(distinct_vals)}},
        "H5": {
            "supported": h5,
            "details": {
                "P6_eps1e-6_mip_flips": p6_e6["mip_flips_vs_P13"],
                "P6_eps1e-6_sign_flips": p6_e6["sign_flips_vs_P13"],
                "P6_eps1e-6_max_dphi": p6_e6["max_abs_dphi_vs_P13"],
                "P4_eps1e-3_mip_flips": p4_e3["mip_flips_vs_P13"],
                "P4_eps1e-3_sign_flips": p4_e3["sign_flips_vs_P13"],
            },
        },
        "H6": {"supported": h6, "details": {"spec_count": len(specs), "c1_immutable": c1_pass}},
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="PyPhi 4.0 mathematical primitives upstream audit")
    parser.add_argument("--quick", action="store_true", help="Run fast CI subset (<30s)")
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (<=2)")
    parser.add_argument("--no-write", action="store_true", help="Do not overwrite results/ files")
    args = parser.parse_args()

    t_start = time.perf_counter()
    manifest_before = pyphi_sha256_manifest()
    p1 = run_pillar1_tpm_audit()
    p2 = run_pillar2_repertoire_audit(quick=args.quick)
    p3 = run_pillar3_cut_algebra_audit()
    p4 = run_pillar4_metrics_audit()
    p5, sweep_rows = run_pillar5_precision_sweep(quick=args.quick, jobs=min(args.jobs, 2))

    p1_b = run_pillar1_tpm_audit()
    p4_b = run_pillar4_metrics_audit()
    c2_pass = (
        json.dumps(p1, sort_keys=True) == json.dumps(p1_b, sort_keys=True)
        and json.dumps(p4, sort_keys=True) == json.dumps(p4_b, sort_keys=True)
    )
    c3_pass = (
        p1["validate_by_format"]["md_sbn"]["ok"]
        and p1["conversions_and_dtypes"]["float64"]["max_abs_err_vs_f64"] <= 1e-12
        and p2["f64_max_norm_err"] <= 1e-12
        and p4["baseline_identical"]["L1"] == 0.0
        and p4["baseline_identical"]["KLD"] == 0.0
        and p4["baseline_identical"]["ID"] == 0.0
    )
    manifest_after = pyphi_sha256_manifest()
    c1_pass = manifest_before["manifest_sha256"] == manifest_after["manifest_sha256"]

    specs = build_pyphi_audit_specs(p1, p2, p3, p4, p5)
    verdicts = evaluate_hypotheses(p1, p2, p3, p4, p5, specs, c1_pass)
    wall_s = time.perf_counter() - t_start

    try:
        import graphillion
        graphillion_info = getattr(graphillion, "__file__", "built-in/stub")
    except Exception as exc:
        graphillion_info = f"not-importable ({type(exc).__name__})"

    summary = {
        "study": "pyphi_tpm_repertoire_cut_math_audit",
        "mode": "quick" if args.quick else "full",
        "wall_seconds": round(wall_s, 3),
        "environment": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "pyphi_file": pyphi.__file__,
            "graphillion": graphillion_info,
        },
        "controls": {
            "C1_site_packages_immutable": c1_pass,
            "C1_file_count": manifest_before["file_count"],
            "C1_sha256": manifest_before["manifest_sha256"],
            "C2_deterministic": c2_pass,
            "C3_baseline_sanity": c3_pass,
        },
        "verdicts": verdicts,
        "pillar1_tpm": p1,
        "pillar2_repertoires": p2,
        "pillar3_cuts": p3,
        "pillar4_metrics": p4,
        "pillar5_precision": p5,
        "upstream_spec_count": len(specs),
    }

    if not args.no_write and not args.quick:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        (RESULTS_DIR / "audit_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (RESULTS_DIR / "pyphi_audit.json").write_text(
            json.dumps({
                "pyphi_commit_pin": "b78d0e342",
                "site_packages_sha256_manifest": manifest_before["manifest_sha256"],
                "site_packages_file_count": manifest_before["file_count"],
                "site_packages_immutable": c1_pass,
                "bug_count": len(specs),
                "issues": specs,
            }, indent=2) + "\n"
        )
        with (RESULTS_DIR / "precision_sweep.csv").open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["n", "rule", "eps", "state", "precision", "phi", "sign", "partition"])
            writer.writeheader()
            writer.writerows(sweep_rows)

    print(f"C1 site-packages immutable ({manifest_before['file_count']} files): {'PASS' if c1_pass else 'FAIL'}")
    print(f"C2 deterministic probe digest: {'PASS' if c2_pass else 'FAIL'}")
    print(f"C3 valid float64 baseline sanity: {'PASS' if c3_pass else 'FAIL'}")
    tally_parts = []
    for hk in ["H1", "H2", "H3", "H4", "H5", "H6"]:
        sup = verdicts[hk]["supported"]
        tally_parts.append(f"{hk} {'S' if sup else 'R'}")
        print(f"{hk}: {'SUPPORTED' if sup else 'REFUTED'} | {json.dumps(verdicts[hk]['details'], sort_keys=True)}")
    print("tally: " + ", ".join(tally_parts))
    print(f"upstream specs logged: {len(specs)} | total sia calls: {p5['total_sia_calls']} | wall: {wall_s:.2f}s")
    if args.quick:
        print("QUICK OK")
    return 0 if (c1_pass and c2_pass and c3_pass) else 1


if __name__ == "__main__":
    raise SystemExit(main())
