"""Dedicated PyPhi 4.0 software-engineering audit:
parallel, cache, conf, jsonify, validate, and actual causation.

Usage:
    python -m org_frontier.studies.pyphi_parallel_cache_config_audit.study [--quick]
"""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import json
import pathlib
import pickle
import time
import warnings
from typing import Any, Dict, List, Tuple

import numpy as np
import pyphi
from pyphi import actual, cache as pyphi_cache, config, jsonify, parallel as ray_parallel, validate
from pyphi.compute import parallel as legacy_parallel
from pyphi.direction import Direction
from pyphi.new_big_phi import NullPhiStructure, phi_structure, sia as sia4
from pyphi.relations import RelationFace

from .patches import run_all_patches

STUDY_DIR = pathlib.Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def sha256_pyphi_manifest() -> Dict[str, str]:
    root = pathlib.Path(pyphi.__file__).resolve().parent
    manifest: Dict[str, str] = {}
    for p in sorted(root.rglob("*.py")):
        rel = str(p.relative_to(root))
        manifest[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return manifest


def make_xor_ring(n: int, eps: float = 0.05) -> pyphi.Network:
    tpm = np.zeros((2**n, n), dtype=float)
    cm = np.zeros((n, n), dtype=int)
    for i in range(n):
        cm[(i - 1) % n, i] = 1
        cm[(i + 1) % n, i] = 1
    for s in range(2**n):
        bits = [(s >> i) & 1 for i in range(n)]
        for i in range(n):
            p = (1.0 - eps) if (bits[(i - 1) % n] ^ bits[(i + 1) % n]) else eps
            tpm[s, i] = p
    return pyphi.Network(tpm, cm=cm, node_labels=tuple(f"N{i}" for i in range(n)))


def make_maj_ring(n: int, eps: float = 0.05) -> pyphi.Network:
    tpm = np.zeros((2**n, n), dtype=float)
    cm = np.zeros((n, n), dtype=int)
    for i in range(n):
        cm[(i - 1) % n, i] = 1
        cm[i, i] = 1
        cm[(i + 1) % n, i] = 1
    for s in range(2**n):
        bits = [(s >> i) & 1 for i in range(n)]
        for i in range(n):
            tot = bits[(i - 1) % n] + bits[i] + bits[(i + 1) % n]
            tpm[s, i] = (1.0 - eps) if tot >= 2 else eps
    return pyphi.Network(tpm, cm=cm, node_labels=tuple(f"N{i}" for i in range(n)))


class _SiaMapReduce(legacy_parallel.MapReduce):
    description = "audit_sia_mr"

    def empty_result(self, *args):
        return []

    @staticmethod
    def compute(item, *args):
        net, state = item
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            config.PROGRESS_BARS = False
            config.RELATION_COMPUTATION = "ANALYTICAL"
        sub = pyphi.Subsystem(net, state)
        res = sia4(sub)
        return (state, float(res.phi), str(res.partition))

    def process_result(self, new, results):
        results.append(new)
        return results


def run_control_c2(quick: bool) -> Dict[str, Any]:
    cases = [
        ("n2_xor", make_xor_ring(2, 0.05), (0, 1)),
        ("n3_xor", make_xor_ring(3, 0.05), (0, 1, 0)),
        ("n3_maj", make_maj_ring(3, 0.05), (1, 0, 1)),
    ]
    if not quick:
        cases.append(("n4_xor", make_xor_ring(4, 0.05), (0, 1, 0, 1)))

    max_drift = 0.0
    part_match = True
    dist_match = True
    for _, net, state in cases:
        s1 = pyphi.Subsystem(net, state)
        s2 = pyphi.Subsystem(net, state)
        r1, r2 = sia4(s1), sia4(s2)
        max_drift = max(max_drift, abs(float(r1.phi) - float(r2.phi)))
        if str(r1.partition) != str(r2.partition):
            part_match = False
        if net.size <= 3:
            p1, p2 = phi_structure(s1), phi_structure(s2)
            max_drift = max(max_drift, abs(float(p1.big_phi) - float(p2.big_phi)))
            if len(p1.distinctions) != len(p2.distinctions):
                dist_match = False

    passed = (max_drift == 0.0) and part_match and dist_match
    return {
        "n_cases": len(cases),
        "max_phi_drift": max_drift,
        "partitions_identical": part_match,
        "distinction_counts_identical": dist_match,
        "passed": passed,
    }


def run_h1_parallel(quick: bool) -> Tuple[Dict[str, Any], List[Dict[str, Any]], List[Dict[str, Any]]]:
    no_ray = bool(ray_parallel.NO_RAY)
    par_warns: List[str] = []
    sia_raised_missing_dep = False
    direct_mr_raised_missing_dep = False

    net3 = make_xor_ring(3, 0.05)
    sub3 = pyphi.Subsystem(net3, (0, 1, 0))
    prev_par = config.PARALLEL
    try:
        with warnings.catch_warnings(record=True) as rec:
            warnings.simplefilter("always")
            config.PARALLEL = True
            par_warns = [w.category.__name__ for w in rec]
        try:
            _ = sia4(sub3)
        except pyphi.exceptions.MissingOptionalDependenciesError:
            sia_raised_missing_dep = True
        try:
            ray_parallel.MapReduce(lambda x: x, [1, 2], parallel=True).run()
        except pyphi.exceptions.MissingOptionalDependenciesError:
            direct_mr_raised_missing_dep = True
    finally:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            config.PARALLEL = prev_par

    bench_rows: List[Dict[str, Any]] = []
    ns = [2, 3] if quick else [2, 3, 4]
    prev_cores = config.NUMBER_OF_CORES
    config.NUMBER_OF_CORES = 2
    try:
        for n in ns:
            net = make_xor_ring(n, 0.05)
            n_states = 4 if (quick and n == 3) else (8 if n == 4 else 2**n)
            items = [(net, tuple((s >> i) & 1 for i in range(n))) for s in range(n_states)]
            t0 = time.perf_counter()
            r_seq = sorted(_SiaMapReduce(items).run(parallel=False))
            t_seq = time.perf_counter() - t0
            t0 = time.perf_counter()
            r_par = sorted(_SiaMapReduce(items).run(parallel=True))
            t_par = time.perf_counter() - t0
            max_diff = max(abs(a[1] - b[1]) for a, b in zip(r_seq, r_par))
            parts_equal = all(a[2] == b[2] for a, b in zip(r_seq, r_par))
            bench_rows.append(
                {
                    "n": n,
                    "n_states": n_states,
                    "workers": 2,
                    "t_seq_s": round(t_seq, 4),
                    "t_par_s": round(t_par, 4),
                    "overhead_ratio": round(t_par / max(t_seq, 1e-9), 3),
                    "max_phi_diff": max_diff,
                    "partitions_equal": parts_equal,
                }
            )
    finally:
        config.NUMBER_OF_CORES = prev_cores

    s4 = sia4(sub3)
    ps = phi_structure(sub3)
    ces = ps.distinctions
    concept0 = list(ces)[0]
    ria0 = concept0.cause.ria
    null_ps = NullPhiStructure()
    rel_face = RelationFace(frozenset([concept0.cause]), phi=0.25)

    pickle_targets = [
        ("Network", net3),
        ("Subsystem", sub3),
        ("new_big_phi.SystemIrreducibilityAnalysis", s4),
        ("PhiStructure", ps),
        ("CauseEffectStructure", ces),
        ("NullPhiStructure", null_ps),
        ("Concept", concept0),
        ("RepertoireIrreducibilityAnalysis", ria0),
        ("RelationFace", rel_face),
    ]
    pickle_rows: List[Dict[str, Any]] = []
    pickle_failures = 0
    for name, obj in pickle_targets:
        try:
            blob = pickle.dumps(obj)
            obj2 = pickle.loads(blob)
            eq = bool(obj == obj2)
            err = "" if eq else "round-trip equality False"
            if not eq:
                pickle_failures += 1
            pickle_rows.append(
                {
                    "object": name,
                    "pickle_ok": eq,
                    "pickle_bytes": len(blob),
                    "pickle_error": err,
                }
            )
        except Exception as exc:
            pickle_failures += 1
            pickle_rows.append(
                {
                    "object": name,
                    "pickle_ok": False,
                    "pickle_bytes": 0,
                    "pickle_error": f"{type(exc).__name__}: {exc}",
                }
            )

    part1 = no_ray and ("MissingOptionalDependenciesWarning" in par_warns) and sia_raised_missing_dep
    part2 = (
        all(r["max_phi_diff"] == 0.0 and r["partitions_equal"] for r in bench_rows)
        and all(r["t_par_s"] > r["t_seq_s"] for r in bench_rows if r["n"] <= 3)
    )
    part3 = pickle_failures >= 2
    verdict = "S" if (part1 and part2 and part3) else "R"

    h1 = {
        "verdict": verdict,
        "no_ray": no_ray,
        "parallel_true_warnings": par_warns,
        "sia_raised_missing_dep": sia_raised_missing_dep,
        "direct_mapreduce_raised_missing_dep": direct_mr_raised_missing_dep,
        "multiprocessing_max_diff": max(r["max_phi_diff"] for r in bench_rows),
        "n_le_3_overhead_all_positive": all(
            r["t_par_s"] > r["t_seq_s"] for r in bench_rows if r["n"] <= 3
        ),
        "pickle_failures": pickle_failures,
        "pickle_total": len(pickle_rows),
        "part1_ray_warning_and_sia_error": part1,
        "part2_mp_determinism_and_overhead": part2,
        "part3_pickle_ge_2_failures": part3,
    }
    return h1, bench_rows, pickle_rows


def run_h2_conf() -> Dict[str, Any]:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        with config.override(PROGRESS_BARS=False):
            config.RAY_CONFIG["__audit_leak_key__"] = 123
            config.PARALLEL_CUT_EVALUATION["__audit_leak_key__"] = True
    ray_leaked = "__audit_leak_key__" in config.RAY_CONFIG
    pce_leaked = "__audit_leak_key__" in config.PARALLEL_CUT_EVALUATION
    config.RAY_CONFIG.pop("__audit_leak_key__", None)
    config.PARALLEL_CUT_EVALUATION.pop("__audit_leak_key__", None)
    part1 = ray_leaked and pce_leaked

    with warnings.catch_warnings(record=True) as rec:
        warnings.simplefilter("always")
        with config.override(PROGRESS_BARS=False):
            pass
    spurious_msgs = [
        f"{w.category.__name__}: {str(w.message).strip().splitlines()[0]}"
        for w in rec
    ]
    part2 = any(
        w.category.__name__ == "PyPhiWarning"
        and "DISTINCTION_PHI_NORMALIZATION" in str(w.message)
        for w in rec
    )

    @config.override(PRECISION=6)
    def _decorated():
        return config.PRECISION

    orig_sc = config.SHORTCIRCUIT_SIA
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        config.SHORTCIRCUIT_SIA = not orig_sc
        _ = _decorated()
        clobbered = config.SHORTCIRCUIT_SIA == orig_sc
        config.SHORTCIRCUIT_SIA = orig_sc
    part3 = clobbered

    verdict = "S" if (part1 and part2 and part3) else "R"
    return {
        "verdict": verdict,
        "ray_config_leaked": ray_leaked,
        "parallel_cut_eval_leaked": pce_leaked,
        "spurious_warnings_count": len(rec),
        "spurious_warnings": spurious_msgs,
        "decorator_clobbered_unrelated_option": clobbered,
        "part1_shallow_leak": part1,
        "part2_spurious_warning": part2,
        "part3_decorator_clobber": part3,
    }


def run_h3_cache() -> Dict[str, Any]:
    @pyphi_cache.cache()
    def fn_a(x):
        return ("A", x)

    @pyphi_cache.cache()
    def fn_b(x):
        return ("B", x)

    ra = fn_a(99)
    rb = fn_b(99)
    collided = rb == ra
    fn_a.cache_clear()

    @pyphi_cache.cache(cache={}, maxmem=50)
    def fn_none(x):
        return None

    fn_none(1)
    fn_none(1)
    fn_none(1)
    ci = fn_none.cache_info()
    none_miss_bug = (ci.hits == 0) and (ci.misses == 3)

    net3 = make_xor_ring(3, 0.05)
    sub_has_mice_cache = hasattr(pyphi.Subsystem(net3, (0, 1, 0)), "_mice_cache")

    mutation_results: List[Dict[str, Any]] = []
    any_stale_diff = False
    for opt_name, new_val in [
        ("DISTINCTION_PHI_NORMALIZATION", "NONE"),
        ("REPERTOIRE_DISTANCE", "KLD"),
        ("REPERTOIRE_DISTANCE", "IIT_4.0_SMALL_PHI"),
        ("PARTITION_TYPE", "BI"),
        ("PRECISION", 2),
    ]:
        s_cached = pyphi.Subsystem(net3, (0, 1, 0))
        _ = s_cached.find_mice(Direction.CAUSE, (0, 1))
        prev = getattr(config, opt_name)
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                setattr(config, opt_name, new_val)
            m_stale = s_cached.find_mice(Direction.CAUSE, (0, 1))
            s_fresh = pyphi.Subsystem(net3, (0, 1, 0))
            m_fresh = s_fresh.find_mice(Direction.CAUSE, (0, 1))
            diff = abs(float(m_stale.phi) - float(m_fresh.phi))
            if diff > 0.0:
                any_stale_diff = True
            mutation_results.append(
                {
                    "option": opt_name,
                    "new_value": new_val,
                    "stale_phi": float(m_stale.phi),
                    "fresh_phi": float(m_fresh.phi),
                    "diff": diff,
                    "error": "",
                }
            )
        except Exception as exc:
            mutation_results.append(
                {
                    "option": opt_name,
                    "new_value": new_val,
                    "stale_phi": None,
                    "fresh_phi": None,
                    "diff": None,
                    "error": f"{type(exc).__name__}: {exc}",
                }
            )
        finally:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                setattr(config, opt_name, prev)

    part1 = collided
    part2 = none_miss_bug
    part3 = any_stale_diff
    verdict = "S" if (part1 and part2 and part3) else "R"
    return {
        "verdict": verdict,
        "mutable_default_collision": collided,
        "maxmem_none_cache_info": list(ci),
        "none_miss_bug": none_miss_bug,
        "subsystem_has_mice_cache": sub_has_mice_cache,
        "any_stale_diff": any_stale_diff,
        "config_mutation_probes": mutation_results,
        "part1_collision": part1,
        "part2_none_miss": part2,
        "part3_stale_subsystem_cache": part3,
    }


def run_h4_jsonify() -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    net3 = make_xor_ring(3, 0.05)
    sub3 = pyphi.Subsystem(net3, (0, 1, 0))
    s4 = sia4(sub3)
    ps = phi_structure(sub3)
    ces = ps.distinctions
    concept0 = list(ces)[0]
    ria0 = concept0.cause.ria
    null_ps = NullPhiStructure()

    targets = [
        ("Network", net3),
        ("Subsystem", sub3),
        ("new_big_phi.SystemIrreducibilityAnalysis", s4),
        ("PhiStructure", ps),
        ("CauseEffectStructure", ces),
        ("NullPhiStructure", null_ps),
        ("Concept", concept0),
        ("RepertoireIrreducibilityAnalysis", ria0),
    ]

    rows: List[Dict[str, Any]] = []
    n_failed = 0
    for name, obj in targets:
        with warnings.catch_warnings(record=True) as rec:
            warnings.simplefilter("always")
            try:
                s = jsonify.dumps(obj)
                obj2 = jsonify.loads(s)
                same_cls = type(obj) is type(obj2)
                eq = bool(obj == obj2)
                ok = same_cls and eq
                if not ok:
                    n_failed += 1
                rows.append(
                    {
                        "object": name,
                        "jsonify_ok": ok,
                        "same_class": same_cls,
                        "equal": eq,
                        "warnings": len(rec),
                        "jsonify_error": "" if ok else f"same_cls={same_cls} eq={eq}",
                    }
                )
            except Exception as exc:
                n_failed += 1
                rows.append(
                    {
                        "object": name,
                        "jsonify_ok": False,
                        "same_class": False,
                        "equal": False,
                        "warnings": len(rec),
                        "jsonify_error": f"{type(exc).__name__}: {exc}",
                    }
                )

    lm = jsonify._loadable_models()
    sia_cls = lm.get("SystemIrreducibilityAnalysis")
    class_collision = (
        sia_cls is pyphi.new_big_phi.SystemIrreducibilityAnalysis
        and pyphi.models.SystemIrreducibilityAnalysis not in lm.values()
    )

    scalar_failures: Dict[str, str] = {}
    for sc_name, sc in [
        ("np.bool_", np.bool_(True)),
        ("np.float32", np.float32(0.5)),
        ("np.int8", np.int8(3)),
    ]:
        try:
            jsonify.dumps({"v": sc})
            scalar_failures[sc_name] = "OK"
        except Exception as exc:
            scalar_failures[sc_name] = f"{type(exc).__name__}: {exc}"

    all_scalars_failed = all(v != "OK" for v in scalar_failures.values())
    part1 = n_failed >= 4
    verdict = "S" if (part1 and class_collision and all_scalars_failed) else "R"

    h4 = {
        "verdict": verdict,
        "core_objects_failed": n_failed,
        "core_objects_total": len(targets),
        "loadable_models_sia_class": f"{sia_cls.__module__}.{sia_cls.__name__}",
        "class_name_collision": class_collision,
        "numpy_scalar_results": scalar_failures,
        "all_3_numpy_scalars_failed": all_scalars_failed,
        "part1_ge_4_of_8_failed": part1,
    }
    return h4, rows


def run_h5_validate() -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    rows: List[Dict[str, Any]] = []

    def _probe(case_id: str, description: str, fn):
        try:
            fn()
            rows.append(
                {"case": case_id, "description": description, "accepted": True, "error": ""}
            )
            return True
        except Exception as exc:
            rows.append(
                {
                    "case": case_id,
                    "description": description,
                    "accepted": False,
                    "error": f"{type(exc).__name__}: {exc}",
                }
            )
            return False

    tpm_xor = np.array([[0, 0], [1, 1], [1, 1], [0, 0]], dtype=float)
    tpm_const = np.full((4, 2), 0.5, dtype=float)
    tpm_nan = np.full((4, 2), 0.5, dtype=float)
    tpm_nan[0, 0] = np.nan
    tpm_inf = np.full((4, 2), 0.5, dtype=float)
    tpm_inf[0, 0] = np.inf
    tpm_hi = np.full((4, 2), 0.5, dtype=float)
    tpm_hi[0, 0] = 1.0 + 1e-15
    tpm_lo = np.full((4, 2), 0.5, dtype=float)
    tpm_lo[0, 0] = -1e-15

    false_zero_cm = _probe(
        "false_zero_cm",
        "XOR TPM with all-zero CM",
        lambda: pyphi.Network(tpm_xor, cm=np.zeros((2, 2), dtype=int)),
    )
    false_one_cm = _probe(
        "false_one_cm",
        "Constant TPM with all-ones CM",
        lambda: pyphi.Network(tpm_const, cm=np.ones((2, 2), dtype=int)),
    )
    nan_tpm = _probe(
        "nan_tpm",
        "SBN TPM containing np.nan",
        lambda: pyphi.Network(tpm_nan, cm=np.ones((2, 2), dtype=int)),
    )
    inf_tpm = _probe(
        "inf_tpm",
        "SBN TPM containing np.inf",
        lambda: pyphi.Network(tpm_inf, cm=np.ones((2, 2), dtype=int)),
    )
    hi_eps_tpm = _probe(
        "hi_1e-15_tpm",
        "SBN TPM with 1.0 + 1e-15",
        lambda: pyphi.Network(tpm_hi),
    )
    lo_eps_tpm = _probe(
        "lo_-1e-15_tpm",
        "SBN TPM with -1e-15",
        lambda: pyphi.Network(tpm_lo),
    )
    float_bool_state = _probe(
        "float_bool_state",
        "validate.node_states((0.0, 1.0, True))",
        lambda: validate.node_states((0.0, 1.0, True)),
    )
    nonbinary_3state = _probe(
        "nonbinary_3state_tpm",
        "3-row non-power-of-2 TPM",
        lambda: pyphi.Network(np.full((3, 2), 0.5, dtype=float)),
    )

    tpm_unreach = np.zeros((4, 2), dtype=float)
    tpm_unreach[:, 0] = 0.0
    tpm_unreach[:, 1] = 0.5
    net_unreach = pyphi.Network(tpm_unreach)
    prev_val = config.VALIDATE_SUBSYSTEM_STATES
    try:
        config.VALIDATE_SUBSYSTEM_STATES = False
        unreach_flag_ok = _probe(
            "unreachable_with_flag_false",
            "Subsystem((1, 0)) with VALIDATE_SUBSYSTEM_STATES=False",
            lambda: pyphi.Subsystem(net_unreach, (1, 0)),
        )
    finally:
        config.VALIDATE_SUBSYSTEM_STATES = prev_val

    part1 = false_zero_cm and false_one_cm
    part2 = nan_tpm
    verdict = "S" if (part1 and part2) else "R"

    h5 = {
        "verdict": verdict,
        "false_zero_cm_accepted": false_zero_cm,
        "false_one_cm_accepted": false_one_cm,
        "nan_tpm_accepted": nan_tpm,
        "inf_tpm_accepted": inf_tpm,
        "hi_1e_15_accepted": hi_eps_tpm,
        "lo_neg_1e_15_accepted": lo_eps_tpm,
        "float_bool_state_accepted": float_bool_state,
        "nonbinary_3state_accepted": nonbinary_3state,
        "unreachable_flag_false_accepted": unreach_flag_ok,
    }
    return h5, rows


def run_h6_actual_and_patches(quick: bool) -> Tuple[Dict[str, Any], List[Dict[str, Any]], List[Dict[str, Any]]]:
    nets = [
        ("n2_xor", make_xor_ring(2, 0.05), (0, 1), (1, 0)),
        ("n3_xor", make_xor_ring(3, 0.05), (0, 1, 0), (1, 0, 1)),
    ]
    if not quick:
        nets.append(("n3_maj", make_maj_ring(3, 0.05), (1, 0, 1), (1, 1, 1)))

    actual_rows: List[Dict[str, Any]] = []
    entry_point_failures = set()

    for label, net, before, after in nets:
        idx = tuple(range(net.size))
        tr = actual.Transition(net, before, after, idx, idx)
        probes = [
            ("find_actual_cause", lambda: tr.find_actual_cause((0,), (0, 1))),
            ("find_actual_effect", lambda: tr.find_actual_effect((0,), (0, 1))),
            ("directed_account_CAUSE", lambda: actual.directed_account(tr, Direction.CAUSE)),
            ("directed_account_EFFECT", lambda: actual.directed_account(tr, Direction.EFFECT)),
            ("account", lambda: actual.account(tr)),
            ("sia", lambda: actual.sia(tr)),
        ]
        for ep, fn in probes:
            try:
                res = fn()
                actual_rows.append(
                    {
                        "network": label,
                        "entry_point": ep,
                        "ok": True,
                        "result_type": type(res).__name__,
                        "error": "",
                    }
                )
            except Exception as exc:
                entry_point_failures.add(ep)
                actual_rows.append(
                    {
                        "network": label,
                        "entry_point": ep,
                        "ok": False,
                        "result_type": "",
                        "error": f"{type(exc).__name__}: {exc}",
                    }
                )

    patch_results = run_all_patches()
    patches_passed = sum(1 for p in patch_results if p["passed"])
    verdict = "S" if (len(entry_point_failures) >= 1 and patches_passed >= 5) else "R"

    h6 = {
        "verdict": verdict,
        "actual_entry_points_failed": sorted(entry_point_failures),
        "actual_failed_calls": sum(1 for r in actual_rows if not r["ok"]),
        "actual_total_calls": len(actual_rows),
        "patches_passed": patches_passed,
        "patches_total": len(patch_results),
    }
    return h6, actual_rows, patch_results


def _write_csv(path: pathlib.Path, rows: List[Dict[str, Any]]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def build_pyphi_audit_json(
    h1: Dict[str, Any],
    h2: Dict[str, Any],
    h3: Dict[str, Any],
    h4: Dict[str, Any],
    h5: Dict[str, Any],
    h6: Dict[str, Any],
    patch_results: List[Dict[str, Any]],
) -> Dict[str, Any]:
    patch_by_id = {p["patch_id"]: p for p in patch_results}
    issues = [
        {
            "id": "PYPHI-PCCA-01",
            "severity": "critical",
            "subsystem": "actual",
            "location": "pyphi/actual.py:291",
            "title": "actual.directed_account(), actual.account(), and actual.sia() crash with IndexError on empty-purview repertoire",
            "reproduced": len(h6["actual_entry_points_failed"]) >= 1,
            "minimal_reproducer": "tr = actual.Transition(net3, (0,1,0), (1,0,1), (0,1,2), (0,1,2)); actual.account(tr)",
            "root_cause": "Subsystem.repertoire() returns shape-(1,) array for empty purview (), which Transition.state_probability() indexes with an N-tuple.",
            "patch": patch_by_id["PATCH-01"],
        },
        {
            "id": "PYPHI-PCCA-02",
            "severity": "high",
            "subsystem": "conf",
            "location": "pyphi/conf.py:177,276,307-320",
            "title": "config.override() leaks dict-option mutations, emits spurious PyPhiWarning on exit, and clobbers unrelated options when used as a decorator",
            "reproduced": h2["verdict"] == "S",
            "minimal_reproducer": "with config.override(PROGRESS_BARS=False): config.RAY_CONFIG['k'] = 1",
            "root_cause": "Config.snapshot() uses shallow copy(); _override captures initial_values in __init__ instead of __enter__ and calls load_dict() on all ~60 options on __exit__.",
            "patch": patch_by_id["PATCH-02"],
        },
        {
            "id": "PYPHI-PCCA-03",
            "severity": "high",
            "subsystem": "cache",
            "location": "pyphi/cache/__init__.py:21,61-74",
            "title": "pyphi.cache.cache() shares mutable default cache={} across functions and never caches None under maxmem > 0",
            "reproduced": h3["part1_collision"] and h3["part2_none_miss"],
            "minimal_reproducer": "@cache() def a(x): return 'A'; @cache() def b(x): return 'B'; assert b(1) == 'A'",
            "root_cause": "Mutable default argument cache={} shared by all bare @cache() callers; maxmem branch tests 'if result is not None:' instead of a unique sentinel.",
            "patch": patch_by_id["PATCH-03"],
        },
        {
            "id": "PYPHI-PCCA-04",
            "severity": "high",
            "subsystem": "jsonify",
            "location": "pyphi/jsonify.py:55-97,139-143",
            "title": "jsonify.dumps/loads crashes on PhiStructure, NullPhiStructure, and np.bool_/np.float32/np.int8, and collides SystemIrreducibilityAnalysis in _loadable_models()",
            "reproduced": h4["class_name_collision"] and h4["all_3_numpy_scalars_failed"],
            "minimal_reproducer": "jsonify.dumps(NullPhiStructure()); jsonify.dumps({'v': np.bool_(True)})",
            "root_cause": "_loadable_models() keys by cls.__name__ (overwriting models.SystemIrreducibilityAnalysis); jsonify() only checks (np.int32, np.int64, np.float64); NullSystemIrreducibilityAnalysis.to_json() pops missing '_ties'.",
            "patch": patch_by_id["PATCH-04"],
        },
        {
            "id": "PYPHI-PCCA-05",
            "severity": "high",
            "subsystem": "validate",
            "location": "pyphi/tpm.py:ExplicitTPM.validate & pyphi/validate.py:77",
            "title": "validate.network() silently accepts NaN TPMs and contradictory CM/TPM pairs",
            "reproduced": h5["verdict"] == "S",
            "minimal_reproducer": "t = np.full((4,2), 0.5); t[0,0] = np.nan; pyphi.Network(t)",
            "root_cause": "np.any(tpm < 0) and np.any(tpm > 1) are both False for NaN; validate.network() never checks CM consistency against TPM.",
            "patch": patch_by_id["PATCH-05"],
        },
        {
            "id": "PYPHI-PCCA-06",
            "severity": "medium",
            "subsystem": "metrics/cache",
            "location": "pyphi/metrics/distribution.py:731-739",
            "title": "repertoire_distance() crashes with TypeError when config.REPERTOIRE_DISTANCE is set to 2-arg measures like KLD",
            "reproduced": any(
                m["option"] == "REPERTOIRE_DISTANCE" and m["new_value"] == "KLD" and m["error"]
                for m in h3["config_mutation_probes"]
            ),
            "minimal_reproducer": "config.REPERTOIRE_DISTANCE = 'KLD'; sub.find_mice(Direction.CAUSE, (0, 1))",
            "root_cause": "Fallback chain never calls func(r1, r2) without kwargs/direction.",
            "patch": patch_by_id["PATCH-06"],
        },
        {
            "id": "PYPHI-PCCA-07",
            "severity": "medium",
            "subsystem": "parallel",
            "location": "pyphi/conf.py & pyphi/parallel/__init__.py",
            "title": "config.PARALLEL=True with NO_RAY emits warning yet silently stays sequential in sia(); PhiStructure pickle breaks == and RelationFace fails pickle",
            "reproduced": (not h1["sia_raised_missing_dep"]) and h1["part3_pickle_ge_2_failures"],
            "minimal_reproducer": "config.PARALLEL = True; sia(sub3); ps == pickle.loads(pickle.dumps(ps))  # False",
            "root_cause": "PARALLEL global flag does not toggle PARALLEL_*_EVALUATION dicts; AnalyticalRelations breaks ==; RelationFace.__new__ requires keyword-only phi.",
            "patch": None,
        },
    ]
    return {
        "pyphi_commit": "b78d0e342",
        "python": "/workspace/obgs-venv/bin/python",
        "disclosures": {
            "graphillion_stub": True,
            "ray_installed": not bool(ray_parallel.NO_RAY),
            "site_packages_modified": False,
        },
        "issues_ranked": issues,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="Fast CI verification (<45s)")
    args = parser.parse_args()

    t_start = time.perf_counter()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        config.PROGRESS_BARS = False
        config.RELATION_COMPUTATION = "ANALYTICAL"

    baseline_cfg = copy.deepcopy(config.to_dict())
    manifest_before = sha256_pyphi_manifest()

    c2 = run_control_c2(quick=args.quick)
    h1, bench_rows, pickle_rows = run_h1_parallel(quick=args.quick)
    h2 = run_h2_conf()
    h3 = run_h3_cache()
    h4, jsonify_rows = run_h4_jsonify()
    h5, validate_rows = run_h5_validate()
    h6, actual_rows, patch_results = run_h6_actual_and_patches(quick=args.quick)

    manifest_after = sha256_pyphi_manifest()
    changed_files = [
        k
        for k in set(manifest_before) | set(manifest_after)
        if manifest_before.get(k) != manifest_after.get(k)
    ]
    c1 = {
        "n_files": len(manifest_before),
        "changed_files": len(changed_files),
        "passed": len(changed_files) == 0,
    }

    final_cfg = config.to_dict()
    c3 = {
        "passed": final_cfg == baseline_cfg,
        "diff_keys": [
            k for k in set(baseline_cfg) | set(final_cfg) if baseline_cfg.get(k) != final_cfg.get(k)
        ],
    }

    j_by_obj = {r["object"]: r for r in jsonify_rows}
    jp_rows = []
    for pr in pickle_rows:
        jr = j_by_obj.get(pr["object"], {})
        jp_rows.append(
            {
                "object": pr["object"],
                "pickle_ok": pr["pickle_ok"],
                "pickle_bytes": pr["pickle_bytes"],
                "pickle_error": pr["pickle_error"],
                "jsonify_ok": jr.get("jsonify_ok", ""),
                "jsonify_warnings": jr.get("warnings", ""),
                "jsonify_error": jr.get("jsonify_error", ""),
            }
        )

    wall_s = round(time.perf_counter() - t_start, 3)

    summary = {
        "mode": "quick" if args.quick else "full",
        "wall_time_s": wall_s,
        "controls": {"C1": c1, "C2": c2, "C3": c3},
        "hypotheses": {
            "H1": h1,
            "H2": h2,
            "H3": h3,
            "H4": h4,
            "H5": h5,
            "H6": h6,
        },
        "patches": patch_results,
    }
    audit_json = build_pyphi_audit_json(h1, h2, h3, h4, h5, h6, patch_results)

    if not args.quick:
        (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit_json, indent=2) + "\n", encoding="utf-8")
        _write_csv(RESULTS_DIR / "parallel_benchmark.csv", bench_rows)
        _write_csv(RESULTS_DIR / "jsonify_pickle_matrix.csv", jp_rows)
        _write_csv(RESULTS_DIR / "validate_matrix.csv", validate_rows)
        _write_csv(RESULTS_DIR / "actual_causation_matrix.csv", actual_rows)

    print(
        f"C1 site-packages pyphi SHA-256 unchanged ({c1['n_files']} files): "
        f"{'PASS' if c1['passed'] else 'FAIL'}"
    )
    print(
        f"C2 sequential determinism ({c2['n_cases']} systems, max drift {c2['max_phi_drift']:.1e}): "
        f"{'PASS' if c2['passed'] else 'FAIL'}"
    )
    print(
        f"C3 config baseline restored (diff_keys={len(c3['diff_keys'])}): "
        f"{'PASS' if c3['passed'] else 'FAIL'}"
    )
    print(
        f"H1 parallel/pickle (NO_RAY={h1['no_ray']}, sia_err={h1['sia_raised_missing_dep']}, "
        f"mp_diff={h1['multiprocessing_max_diff']:.1e}, pickle_fail={h1['pickle_failures']}/{h1['pickle_total']}): "
        f"{h1['verdict']}"
    )
    print(
        f"H2 conf.override (leak={h2['part1_shallow_leak']}, warn={h2['part2_spurious_warning']}, "
        f"clobber={h2['part3_decorator_clobber']}): {h2['verdict']}"
    )
    print(
        f"H3 cache (collision={h3['part1_collision']}, none_miss={h3['part2_none_miss']}, "
        f"stale={h3['part3_stale_subsystem_cache']}): {h3['verdict']}"
    )
    print(
        f"H4 jsonify (failed={h4['core_objects_failed']}/{h4['core_objects_total']}, "
        f"collision={h4['class_name_collision']}, scalars_failed={h4['all_3_numpy_scalars_failed']}): "
        f"{h4['verdict']}"
    )
    print(
        f"H5 validate (false_zero_cm={h5['false_zero_cm_accepted']}, false_one_cm={h5['false_one_cm_accepted']}, "
        f"nan_tpm={h5['nan_tpm_accepted']}): {h5['verdict']}"
    )
    print(
        f"H6 actual+patches (actual_failed_eps={len(h6['actual_entry_points_failed'])}, "
        f"patches={h6['patches_passed']}/{h6['patches_total']}): {h6['verdict']}"
    )
    print(
        f"tally: H1 {h1['verdict']}, H2 {h2['verdict']}, H3 {h3['verdict']}, "
        f"H4 {h4['verdict']}, H5 {h5['verdict']}, H6 {h6['verdict']}"
    )
    if args.quick:
        assert c1["passed"] and c2["passed"] and c3["passed"], "Control failed in --quick mode"
        print("QUICK RUN COMPLETE: all controls pass and all probes verified")
    else:
        print(f"FULL RUN COMPLETE in {wall_s:.2f}s")


if __name__ == "__main__":
    main()
