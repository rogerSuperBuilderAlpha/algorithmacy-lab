#!/usr/bin/env python3
"""Parallel Wave 8A Study: Hierarchical depth, span of control, and matrix links.

Five architectures x two mechanisms x three states at n = 7 (EXACT) and
n = 15 (UPPER_BOUND), under IIT_4_0_2026, with IIT_4_0_2023 controls.
"""

from __future__ import annotations

import gc
import inspect
import json
import os
import sys
import time
import warnings
from contextlib import contextmanager
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_var, "1")

import numpy as np
import pyphi
from pyphi.formalism import iit4

pyphi.config.progress_bars = False
pyphi.config.parallel = False

NS = (7, 15)
EPS = 0.05
PHI_TOL = 1e-9
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
ARCHITECTURES = (
    "deep_tree_one_way",
    "deep_tree_two_way",
    "wide_span_two_way",
    "matrix_tree_with_peer_ring",
    "pure_mobius_heterarchy",
)
MECHANISMS = ("deliberative_parity", "conformist_majority")
STATES = ("consensus", "root_dissent", "leaf_dissent")


def branch(u: int) -> int:
    if u == 0:
        return 0
    while u > 2:
        u = (u - 1) // 2
    return u


def wide_members(n: int, hub: int) -> list[int]:
    return [u for u in range(3, n) if branch(u) == hub]


def parents_for(n: int, arch: str) -> list[list[int]]:
    if n not in NS or arch not in ARCHITECTURES:
        raise ValueError((n, arch))
    first_leaf = (n - 1) // 2
    parents: list[list[int]] = []
    for u in range(n):
        parent = (u - 1) // 2
        if arch == "pure_mobius_heterarchy":
            ps = [u, (u + 1) % n, (u + n // 2) % n]
        elif arch == "deep_tree_one_way":
            ps = [0] if u == 0 else [parent, u]
        elif arch == "wide_span_two_way":
            if u == 0:
                ps = [0, 1, 2]
            elif u in (1, 2):
                ps = [0, u] + wide_members(n, u)[:2]
            else:
                ps = [branch(u), u]
        else:
            if u == 0:
                ps = [0, 1, 2]
            elif u < first_leaf:
                ps = [parent, u, 2 * u + 1, 2 * u + 2]
            else:
                ps = [parent, u]
                if arch == "matrix_tree_with_peer_ring":
                    nxt = first_leaf if u == n - 1 else u + 1
                    ps.append(nxt)
        assert len(ps) <= 4 and len(ps) == len(set(ps)) and u in ps
        parents.append(sorted(ps))
    return parents


def state_for(n: int, label: str) -> tuple[int, ...]:
    st = [1] * n
    if label == "root_dissent":
        st[0] = 0
    elif label == "leaf_dissent":
        st[n - 1] = 0
    elif label != "consensus":
        raise ValueError(label)
    return tuple(st)


def build_substrate(parents: list[list[int]], mechanism: str) -> pyphi.Substrate:
    factors = []
    for u, ps in enumerate(parents):
        shape = (2,) * len(ps)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for x in np.ndindex(shape):
            votes = sum(x)
            if mechanism == "deliberative_parity":
                bit = votes % 2
            elif mechanism == "conformist_majority":
                if 2 * votes > len(ps):
                    bit = 1
                elif 2 * votes < len(ps):
                    bit = 0
                else:
                    bit = x[ps.index(u)]
            else:
                raise ValueError(mechanism)
            p1 = 1.0 - EPS if bit else EPS
            arr[x] = (1.0 - p1, p1)
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))



class UnresolvedTie(RuntimeError):
    def __init__(self, candidates: list[dict[str, Any]]):
        super().__init__("Large-system specified-state tie requires composition")
        self.candidates = candidates


@contextmanager
def escalation_monitor(n: int):
    """Record large-system ties before the expensive composition escalation."""
    original = iit4._escalate_state_tie_to_composition
    counts = {"calls": 0}

    def monitored(system: Any, states: dict, *args: Any, **kwargs: Any):
        counts["calls"] += 1
        if n <= 7:
            return original(system, states, *args, **kwargs)
        analyses = inspect.currentframe().f_back.f_locals.get("analyses", {})
        candidates = []
        for key in states:
            if key in analyses:
                candidates.append({
                    "cause": [int(v) for v in key[0]],
                    "effect": [int(v) for v in key[1]],
                    **sia_record(analyses[key]),
                })
        raise UnresolvedTie(candidates)

    iit4._escalate_state_tie_to_composition = monitored
    try:
        yield counts
    finally:
        iit4._escalate_state_tie_to_composition = original


def sia_record(sia: Any) -> dict[str, Any]:
    part = sia.partition
    ps = sia.partition_score
    try:
        cut = int(part.num_connections_cut())
    except Exception:
        cut = None
    parts = None if ps is None else getattr(part, "num_parts", None)
    cert = getattr(sia, "specified_state_certified", None)
    return {
        "phi_s": round(float(sia.phi), 8) + 0.0,
        "partition_score": None if ps is None else round(float(ps), 10) + 0.0,
        "null_partition": ps is None,
        "cut_connections": cut,
        "partition_parts": None if parts is None else int(parts),
        "specified_state_certified": cert,
        "certified_or_exhaustive": cert is not False,
        "specified_state_tie": getattr(sia, "state_tie", None) is not None,
        "null_reasons": [getattr(x, "name", str(x)) for x in (sia.reasons or [])],
    }



def evaluate(
    n: int, arch: str, mechanism: str, label: str,
    formalism: str = "IIT_4_0_2026", complexes: bool = False,
) -> dict[str, Any]:
    solver = "EXACT" if n == 7 else "UPPER_BOUND"
    preset = pyphi.iit4_2026 if formalism == "IIT_4_0_2026" else pyphi.iit4_2023
    parents = parents_for(n, arch)
    sub = build_substrate(parents, mechanism)
    st = state_for(n, label)
    row: dict[str, Any] = {
        "n": n,
        "architecture": arch,
        "mechanism": mechanism,
        "state_label": label,
        "state": list(st),
        "solver": solver,
        "formalism": formalism,
    }
    with pyphi.config.override(preset, mip_search=solver), escalation_monitor(n) as counts:
        pyphi.config.parallel = False
        try:
            sia = sub.sia(st)
        except UnresolvedTie as exc:
            candidates = exc.candidates
            row.update({
                "status": "unresolved_state_tie",
                "phi_s": None,
                "partition_score": None,
                "null_partition": None,
                "cut_connections": None,
                "partition_parts": None,
                "specified_state_certified": None,
                "certified_or_exhaustive": False,
                "specified_state_tie": True,
                "null_reasons": [],
                "pre_escalation_phi_values": sorted({c["phi_s"] for c in candidates}),
                "pre_escalation_partition_scores": sorted({
                    c["partition_score"] for c in candidates
                    if c["partition_score"] is not None
                }),
                "pre_escalation_candidates": candidates,
            })
        else:
            row["status"] = "computed"
            row.update(sia_record(sia))

        if complexes:
            mc = sub.maximal_complex(st, parallel=False, progress=False)
            units = sorted(int(v) for v in mc.unit_indices) if mc is not None else []
            phi = round(float(mc.phi), 8) + 0.0 if mc is not None else 0.0
            if phi <= PHI_TOL:
                units, phi = [], 0.0
            row.update({
                "maximal_complex_units": units,
                "maximal_complex_phi": phi,
                "maximal_complex_size": len(units),
            })
        row["state_tie_escalations"] = counts["calls"]
    pyphi.cache.clear_all()
    return row


def sccs(parents: list[list[int]]) -> list[list[int]]:
    n = len(parents)
    reach = []
    for start in range(n):
        seen = {start}
        stack = [start]
        while stack:
            u = stack.pop()
            for p in parents[u]:
                if p not in seen:
                    seen.add(p)
                    stack.append(p)
        reach.append(seen)
    comps = []
    visited = set()
    for u in range(n):
        if u not in visited:
            c = [v for v in range(n) if v in reach[u] and u in reach[v]]
            comps.append(c)
            visited.update(c)
    return comps



def effective_parents(parents: list[list[int]], mechanism: str) -> list[list[int]]:
    """Remove declared inputs that never change a unit's deterministic output."""
    if mechanism == "deliberative_parity":
        return [list(ps) for ps in parents]
    result = []
    for u, ps in enumerate(parents):
        def output(x: tuple[int, ...]) -> int:
            votes = sum(x)
            if 2 * votes > len(ps):
                return 1
            if 2 * votes < len(ps):
                return 0
            return x[ps.index(u)]

        effective = []
        for j, p in enumerate(ps):
            relevant = False
            for x in np.ndindex((2,) * len(ps)):
                y = list(x)
                y[j] = 1 - y[j]
                if output(x) != output(tuple(y)):
                    relevant = True
                    break
            if relevant:
                effective.append(p)
        result.append(effective)
    return result


def structural_record(n: int, arch: str) -> dict[str, Any]:
    parents = parents_for(n, arch)
    edges = [(p, u) for u, ps in enumerate(parents) for p in ps if p != u]
    levels = {
        "deep_tree_one_way": (n + 1).bit_length() - 1,
        "deep_tree_two_way": (n + 1).bit_length() - 1,
        "wide_span_two_way": 3,
        "matrix_tree_with_peer_ring": (n + 1).bit_length() - 1,
        "pure_mobius_heterarchy": 1,
    }

    def level(u: int) -> int:
        if arch == "pure_mobius_heterarchy":
            return 0
        if arch == "wide_span_two_way":
            return 0 if u == 0 else (1 if u <= 2 else 2)
        return (u + 1).bit_length() - 1

    return {
        "n": n,
        "architecture": arch,
        "parents": parents,
        "hierarchical_levels": levels[arch],
        "fan_in_by_unit": [len(ps) for ps in parents],
        "max_fan_in": max(len(ps) for ps in parents),
        "directed_edges_including_self": sum(len(ps) for ps in parents),
        "directed_edges_between_units": len(edges),
        "downward_edges": sum(level(p) < level(u) for p, u in edges),
        "upward_edges": sum(level(p) > level(u) for p, u in edges),
        "horizontal_edges": sum(level(p) == level(u) for p, u in edges),
        "declared_strongly_connected_components": sccs(parents),
        "majority_effective_parents": effective_parents(parents, "conformist_majority"),
        "majority_effective_strongly_connected_components": sccs(
            effective_parents(parents, "conformist_majority")
        ),
    }


def wide_core_controls() -> list[dict[str, Any]]:
    """Inspect the seven-unit reciprocal core of the 15-unit wide hierarchy."""
    n = 15
    core = (0, 1, 2, 3, 4, 5, 6)
    parents = parents_for(n, "wide_span_two_way")
    assert all(set(parents[u]) <= set(core) for u in core)
    rows = []
    for mechanism in MECHANISMS:
        for label in STATES:
            sub = build_substrate(parents, mechanism)
            st = state_for(n, label)
            with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"), escalation_monitor(7):
                pyphi.config.parallel = False
                sia = sub.sia(st, subset=core)
                rows.append({
                    "n": n,
                    "architecture": "wide_span_two_way",
                    "mechanism": mechanism,
                    "state_label": label,
                    "state": list(st),
                    "subset": list(core),
                    "solver": "EXACT",
                    "formalism": "IIT_4_0_2026",
                    **sia_record(sia),
                })
            pyphi.cache.clear_all()
    return rows


def delegate_dissent_controls() -> list[dict[str, Any]]:
    """Compare last-leaf dissent with dissent by a delegate in the same branch."""
    rows = []
    n = 15
    for mechanism in MECHANISMS:
        sub = build_substrate(parents_for(n, "wide_span_two_way"), mechanism)
        st = list(state_for(n, "consensus"))
        st[6] = 0
        with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"), escalation_monitor(n):
            pyphi.config.parallel = False
            sia = sub.sia(tuple(st))
            rows.append({
                "n": n,
                "architecture": "wide_span_two_way",
                "mechanism": mechanism,
                "state_label": "delegate_dissent",
                "state": st,
                "solver": "UPPER_BOUND",
                "formalism": "IIT_4_0_2026",
                **sia_record(sia),
            })
        pyphi.cache.clear_all()
    return rows


def key_of(row: dict[str, Any]) -> tuple:
    return (row["n"], row["architecture"], row["mechanism"], row["state_label"])


def run() -> dict[str, Any]:
    architecture_data = [structural_record(n, a) for n in NS for a in ARCHITECTURES]
    assert parents_for(7, "deep_tree_two_way") == parents_for(7, "wide_span_two_way")
    primary: list[dict[str, Any]] = []
    comparison: list[dict[str, Any]] = []
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for n in NS:
            for mechanism in MECHANISMS:
                for arch in ARCHITECTURES:
                    for label in STATES:
                        primary.append(evaluate(n, arch, mechanism, label, complexes=n == 7))
            gc.collect()
        for n in NS:
            for mechanism in MECHANISMS:
                for arch in ARCHITECTURES:
                    for label in STATES:
                        comparison.append(evaluate(
                            n, arch, mechanism, label, formalism="IIT_4_0_2023"
                        ))
            gc.collect()
        core = wide_core_controls()
        delegates = delegate_dissent_controls()
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in ws})

    index = {key_of(r): r for r in primary}
    phi_table: dict[str, Any] = {}
    score_table: dict[str, Any] = {}
    phi_2023: dict[str, Any] = {}
    for n in NS:
        for mechanism in MECHANISMS:
            for label in STATES:
                k = f"n{n}_{mechanism}_{label}"
                phi_table[k] = {a: index[(n, a, mechanism, label)]["phi_s"] for a in ARCHITECTURES}
                score_table[k] = {
                    a: index[(n, a, mechanism, label)]["partition_score"] for a in ARCHITECTURES
                }
                phi_2023[k] = {
                    r["architecture"]: r["phi_s"] for r in comparison
                    if (r["n"], r["mechanism"], r["state_label"]) == (n, mechanism, label)
                }

    def diff(a: float | None, b: float | None) -> float | None:
        return None if a is None or b is None else round(a - b, 10) + 0.0

    asymmetries = []
    matrix_changes = []
    for n in NS:
        for mechanism in MECHANISMS:
            for arch in ARCHITECTURES:
                c, r, l = [index[(n, arch, mechanism, s)] for s in STATES]
                asymmetries.append({
                    "n": n,
                    "architecture": arch,
                    "mechanism": mechanism,
                    "consensus_phi_s": c["phi_s"],
                    "root_dissent_phi_s": r["phi_s"],
                    "leaf_dissent_phi_s": l["phi_s"],
                    "root_minus_consensus": diff(r["phi_s"], c["phi_s"]),
                    "leaf_minus_consensus": diff(l["phi_s"], c["phi_s"]),
                    "root_minus_leaf": diff(r["phi_s"], l["phi_s"]),
                })
            for label in STATES:
                deep = index[(n, "deep_tree_two_way", mechanism, label)]
                matrix = index[(n, "matrix_tree_with_peer_ring", mechanism, label)]
                wide = index[(n, "wide_span_two_way", mechanism, label)]
                matrix_changes.append({
                    "n": n,
                    "mechanism": mechanism,
                    "state_label": label,
                    "matrix_minus_deep_two_way_phi_s": diff(matrix["phi_s"], deep["phi_s"]),
                    "matrix_minus_deep_two_way_partition_score": diff(
                        matrix["partition_score"], deep["partition_score"]
                    ),
                    "wide_minus_deep_two_way_phi_s": diff(wide["phi_s"], deep["phi_s"]),
                })
                if n == 7:
                    assert deep["phi_s"] == wide["phi_s"]
                    assert deep["partition_score"] == wide["partition_score"]

    disagreements = []
    for r in comparison:
        p = index[key_of(r)]
        if r["phi_s"] is not None and p["phi_s"] is not None:
            if (r["phi_s"] > PHI_TOL) != (p["phi_s"] > PHI_TOL):
                disagreements.append({
                    "n": r["n"],
                    "architecture": r["architecture"],
                    "mechanism": r["mechanism"],
                    "state_label": r["state_label"],
                    "phi_s_2026": p["phi_s"],
                    "phi_s_2023": r["phi_s"],
                })

    def identity(r: dict[str, Any]) -> dict[str, Any]:
        return {k: r[k] for k in ("n", "architecture", "mechanism", "state_label", "formalism")}

    summaries = []
    for n in NS:
        for mechanism in MECHANISMS:
            for arch in ARCHITECTURES:
                selected = [index[(n, arch, mechanism, s)] for s in STATES]
                computed = [r["phi_s"] for r in selected if r["phi_s"] is not None]
                summaries.append({
                    "n": n,
                    "architecture": arch,
                    "mechanism": mechanism,
                    "evaluations": len(selected),
                    "computed": len(computed),
                    "positive": sum(v > PHI_TOL for v in computed),
                    "zero": sum(v <= PHI_TOL for v in computed),
                    "unresolved": len(selected) - len(computed),
                    "mean_computed_phi_s": round(sum(computed) / len(computed), 8)
                    if len(computed) == len(selected) else None,
                })

    all_rows = primary + comparison
    large = [r for r in primary if r["n"] == 15]
    small = [r for r in primary if r["n"] == 7]
    assert len(primary) == len(comparison) == 60
    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        relation = pyphi.config.relation_computation
        relation_computation = str(getattr(relation, "name", relation)).upper()

    return {
        "study": "pyphi2_hierarchical_depth_vs_span_of_control",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "mip_search": {"n7": "EXACT", "n15": "UPPER_BOUND"},
        "relation_computation": relation_computation,
        "epsilon": EPS,
        "architectures": list(ARCHITECTURES),
        "mechanisms": list(MECHANISMS),
        "majority_tie_rule": "retain own current state",
        "states": {
            "consensus": "all units 1",
            "root_dissent": "unit 0 is 0; all other units are 1",
            "leaf_dissent": "unit n - 1 is 0; all other units are 1",
        },
        "state_coverage": "three selected states at each size; not the full state space",
        "complex_scope": "n = 7, all architectures, both mechanisms, all three states, IIT_4_0_2026",
        "headlines": {
            "n_evaluations": len(primary),
            "n_comparison_2023_evaluations": len(comparison),
            "n_supplementary_evaluations": len(core) + len(delegates),
            "positive_primary": sum(r["phi_s"] is not None and r["phi_s"] > PHI_TOL for r in primary),
            "n_upper_bound_evaluations": len(large),
            "upper_bound_completed": sum(r["status"] == "computed" for r in large),
            "upper_bound_certified_or_exhaustive": sum(r["certified_or_exhaustive"] for r in large),
            "unresolved": [identity(r) for r in all_rows if r["status"] != "computed"],
            "n_maximal_complex_evaluations": sum("maximal_complex_units" in r for r in small),
            "n7_unified_maximal_complexes": sum(
                r["maximal_complex_units"] == list(range(7)) for r in small
            ),
            "n7_no_maximal_complex": sum(not r["maximal_complex_units"] for r in small),
            "n7_singleton_maximal_complexes": sum(r["maximal_complex_size"] == 1 for r in small),
            "formalism_positive_zero_disagreements": disagreements,
            "phi_s": phi_table,
            "partition_score": score_table,
            "phi_s_2023": phi_2023,
            "condition_summaries": summaries,
            "dissent_asymmetry": asymmetries,
            "architecture_changes": matrix_changes,
            "warnings": warning_messages,
        },
        "architecture_structure": architecture_data,
        "rows": primary,
        "comparison_2023_rows": comparison,
        "wide_core_controls": core,
        "delegate_dissent_controls": delegates,
    }


def main() -> int:
    t0 = time.perf_counter()
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path} in {time.perf_counter() - t0:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
