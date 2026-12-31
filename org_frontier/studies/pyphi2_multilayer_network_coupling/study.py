#!/usr/bin/env python3
"""Parallel Wave 7A Study: Coupling between institutional network layers.

Layer A (market / technical infrastructure) = {0 .. m - 1}.
Layer B (democratic oversight / governance) = {m .. 2m - 1}.
Five coupling architectures x three mechanism pairings x two states
at n = 6 (EXACT), n = 16 and n = 20 (UPPER_BOUND).
"""

from __future__ import annotations

import json
import os
import sys
import warnings
from contextlib import contextmanager
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi
from pyphi.formalism import iit4

pyphi.config.progress_bars = False
pyphi.config.parallel = False

NS: tuple[int, ...] = (6, 16, 20)
EPS = 0.05
PHI_TOL = 1e-9
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
ARCHITECTURES = (
    "decoupled_layers",
    "one_way_technocratic_capture",
    "one_way_regulatory_mandate",
    "sparse_reciprocal_oversight",
    "full_mobius_co_embedded",
)
PAIRINGS = {
    "both_deliberative": ("parity", "parity"),
    "both_conformist": ("majority", "majority"),
    "heterogeneous_market_oversight": ("majority", "parity"),
}
SUPPLEMENTARY = ("heterogeneous_and_oversight", ("and", "parity"))


def parents_for(n: int, arch: str) -> list[list[int]]:
    if arch not in ARCHITECTURES:
        raise ValueError(arch)
    m = n // 2
    parents: list[list[int]] = []
    for u in range(n):
        base = (u // m) * m
        i = u % m
        # For m = 3, m // 2 coincides with the forward offset 1.
        third = (i + 2) % m if m == 3 else (i + m // 2) % m
        parents.append([u, base + (i + 1) % m, base + third])
    reps = (0, m // 2)
    for i in range(m):
        a_to_b = arch == "full_mobius_co_embedded" or (
            i in reps and arch in ("one_way_technocratic_capture", "sparse_reciprocal_oversight")
        )
        b_to_a = arch == "full_mobius_co_embedded" or (
            i in reps and arch in ("one_way_regulatory_mandate", "sparse_reciprocal_oversight")
        )
        if a_to_b:
            parents[m + i][2] = i
        if b_to_a:
            parents[i][2] = m + i
    parents = [sorted(ps) for ps in parents]
    assert all(len(ps) == 3 and len(set(ps)) == 3 and u in ps for u, ps in enumerate(parents))
    ab = sum(p < m <= u for u, ps in enumerate(parents) for p in ps)
    ba = sum(u < m <= p for u, ps in enumerate(parents) for p in ps)
    expected = {
        "decoupled_layers": (0, 0),
        "one_way_technocratic_capture": (2, 0),
        "one_way_regulatory_mandate": (0, 2),
        "sparse_reciprocal_oversight": (2, 2),
        "full_mobius_co_embedded": (m, m),
    }
    assert (ab, ba) == expected[arch]
    return parents


def build_substrate(
    n: int, arch: str, rules: tuple[str, str]
) -> tuple[pyphi.Substrate, list[list[int]]]:
    parents = parents_for(n, arch)
    factors = []
    for u, ps in enumerate(parents):
        rule = rules[0] if u < n // 2 else rules[1]
        arr = np.empty((2, 2, 2, 2), dtype=np.float64)
        for tup in np.ndindex((2, 2, 2)):
            if rule == "parity":
                bit = sum(tup) % 2
            elif rule == "majority":
                bit = int(sum(tup) >= 2)
            elif rule == "and":
                bit = int(sum(tup) == 3)
            else:
                raise ValueError(rule)
            p1 = 1.0 - EPS if bit else EPS
            arr[tup] = (1.0 - p1, p1)
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents)), parents


def state_for(n: int, d: int) -> tuple[int, ...]:
    return (0,) + (1,) * (n - 1) if d == 1 else (1,) * n


class LargeTieEscalation(RuntimeError):
    pass


@contextmanager
def escalation_monitor(n: int):
    """Count tie escalations and fail before an expensive large-system escalation."""
    original = iit4._escalate_state_tie_to_composition
    counts = {"calls": 0}

    def monitored(*args: Any, **kwargs: Any):
        counts["calls"] += 1
        if n > 6:
            raise LargeTieEscalation("Large-system state tie escalated to composition")
        return original(*args, **kwargs)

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
    except Exception:  # pragma: no cover
        cut = None
    parts = None if ps is None else getattr(part, "num_parts", None)
    cert = getattr(sia, "specified_state_certified", None)
    return {
        "phi_s": round(float(sia.phi), 8),
        "partition_score": None if ps is None else round(float(ps), 10),
        "null_partition": ps is None,
        "cut_connections": cut,
        "partition_parts": None if parts is None else int(parts),
        "specified_state_certified": cert,
        "certified_or_exhaustive": cert is not False,
        "null_reasons": [getattr(r, "name", str(r)) for r in (sia.reasons or [])],
    }


def classify(n: int, comps: list[dict[str, Any]]) -> str:
    m = n // 2
    a, b = set(range(m)), set(range(m, n))
    sets = [set(c["units"]) for c in comps]
    if not sets:
        return "no_complex"
    if a | b in sets:
        return "unified"
    if any((s & a) and (s & b) for s in sets):
        return "partial_cross_layer"
    if a in sets and b in sets:
        return "split_two_layers"
    has_a = any(s <= a for s in sets)
    has_b = any(s <= b for s in sets)
    if has_a and has_b:
        return "split_fragments"
    return "layer_a_only" if has_a else "layer_b_only"


def complex_record(sub: pyphi.Substrate, n: int, st: tuple[int, ...]) -> dict[str, Any]:
    m = n // 2
    mc = sub.maximal_complex(st, parallel=False, progress=False)
    all_c = sub.complexes(st, parallel=False, progress=False)
    comps = [
        {"units": [int(x) for x in c.unit_indices], "phi": round(float(c.phi), 8)}
        for c in all_c
        if float(c.phi) > PHI_TOL
    ]
    comps.sort(key=lambda c: (-c["phi"], c["units"]))
    units = [int(x) for x in mc.unit_indices] if mc is not None else []
    phi = round(float(mc.phi), 8) if mc is not None else 0.0
    if phi <= PHI_TOL:
        units, phi = [], 0.0
    covered = {u for c in comps for u in c["units"]}
    return {
        "maximal_complex_units": units,
        "maximal_complex_phi": phi,
        "maximal_complex_size": len(units),
        "maximal_complex_spans_both_layers": any(u < m for u in units) and any(u >= m for u in units),
        "complexes": comps,
        "n_complexes": len(comps),
        "classification": classify(n, comps),
        "layer_a_units_in_complexes": sorted(u for u in covered if u < m),
        "layer_b_units_in_complexes": sorted(u for u in covered if u >= m),
        "excluded_units": sorted(set(range(n)) - covered),
    }


def structural_record(n: int, arch: str) -> dict[str, Any]:
    m = n // 2
    parents = parents_for(n, arch)
    reach = np.eye(n, dtype=bool)
    adj = np.zeros((n, n), dtype=bool)
    for u, ps in enumerate(parents):
        for p in ps:
            if p != u:
                adj[p, u] = True
    for _ in range(n):
        reach |= (reach.astype(np.int32) @ adj.astype(np.int32)) > 0
    sccs: list[list[int]] = []
    seen: set[int] = set()
    for u in range(n):
        if u not in seen:
            comp = [v for v in range(n) if reach[u, v] and reach[v, u]]
            sccs.append(comp)
            seen.update(comp)
    return {
        "n": n,
        "architecture": arch,
        "parents": parents,
        "fan_in": sorted({len(ps) for ps in parents}),
        "directed_edges": sum(len(ps) for ps in parents),
        "links_a_to_b": sum(p < m <= u for u, ps in enumerate(parents) for p in ps),
        "links_b_to_a": sum(u < m <= p for u, ps in enumerate(parents) for p in ps),
        "declared_strongly_connected_components": sccs,
    }


def evaluate(
    n: int, arch: str, pairing: str, rules: tuple[str, str], d: int,
    formalism: str = "IIT_4_0_2026", details: bool = True,
) -> dict[str, Any]:
    solver = "EXACT" if n == 6 else "UPPER_BOUND"
    preset = pyphi.iit4_2026 if formalism == "IIT_4_0_2026" else pyphi.iit4_2023
    sub, _ = build_substrate(n, arch, rules)
    st = state_for(n, d)
    m = n // 2
    with pyphi.config.override(preset, mip_search=solver), escalation_monitor(n) as counts:
        row: dict[str, Any] = {
            "n": n,
            "solver": solver,
            "formalism": formalism,
            "pairing": pairing,
            "layer_a_rule": rules[0],
            "layer_b_rule": rules[1],
            "architecture": arch,
            "d": d,
            "state": list(st),
            **sia_record(sub.sia(st)),
        }
        if n == 6 and details:
            row.update(complex_record(sub, n, st))
            row["layer_a_subset"] = sia_record(sub.sia(st, subset=tuple(range(m))))
            row["layer_b_subset"] = sia_record(sub.sia(st, subset=tuple(range(m, n))))
        row["state_tie_escalations"] = counts["calls"]
    return row


def run() -> dict[str, Any]:
    primary: list[dict[str, Any]] = []
    and_rows: list[dict[str, Any]] = []
    comparison: list[dict[str, Any]] = []
    architectures = [structural_record(n, arch) for n in NS for arch in ARCHITECTURES]

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        for n in NS:
            for pairing, rules in PAIRINGS.items():
                for arch in ARCHITECTURES:
                    for d in (0, 1):
                        primary.append(evaluate(n, arch, pairing, rules, d))
            for arch in ARCHITECTURES:
                for d in (0, 1):
                    and_rows.append(evaluate(n, arch, SUPPLEMENTARY[0], SUPPLEMENTARY[1], d, details=n == 6))
        for pairing, rules in list(PAIRINGS.items()) + [SUPPLEMENTARY]:
            for arch in ARCHITECTURES:
                for d in (0, 1):
                    comparison.append(evaluate(
                        6, arch, pairing, rules, d,
                        formalism="IIT_4_0_2023", details=False,
                    ))
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in caught})

    rows = primary + and_rows
    index = {(r["n"], r["pairing"], r["architecture"], r["d"]): r for r in rows}
    all_pairings = list(PAIRINGS) + [SUPPLEMENTARY[0]]
    phi_table: dict[str, Any] = {}
    score_table: dict[str, Any] = {}
    for n in NS:
        for pairing in all_pairings:
            for d in (0, 1):
                key = f"n{n}_{pairing}_d{d}"
                phi_table[key] = {
                    arch: index[(n, pairing, arch, d)]["phi_s"] for arch in ARCHITECTURES
                }
                score_table[key] = {
                    arch: index[(n, pairing, arch, d)]["partition_score"] for arch in ARCHITECTURES
                }

    large = [r for r in rows if r["n"] > 6]
    large_primary = [r for r in primary if r["n"] > 6]
    n6 = [r for r in rows if r["n"] == 6]
    differences = []
    disagreements = []
    for r in comparison:
        base = index[(r["n"], r["pairing"], r["architecture"], r["d"])]
        item = {
            "n": r["n"],
            "pairing": r["pairing"],
            "architecture": r["architecture"],
            "d": r["d"],
            "phi_s_2023": r["phi_s"],
            "phi_s_2026": base["phi_s"],
        }
        differences.append(item)
        if (r["phi_s"] > PHI_TOL) != (base["phi_s"] > PHI_TOL):
            disagreements.append(item)

    nonreciprocal = [
        r for r in rows
        if r["architecture"] in ARCHITECTURES[:3]
    ]
    assert len(primary) == len(NS) * len(ARCHITECTURES) * len(PAIRINGS) * 2
    assert len(and_rows) == len(NS) * len(ARCHITECTURES) * 2
    assert all(r["phi_s"] <= PHI_TOL for r in nonreciprocal)

    unified = {
        pairing: sum(
            r["pairing"] == pairing and r["classification"] == "unified" for r in n6
        )
        for pairing in all_pairings
    }
    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        relation_computation = str(getattr(
            pyphi.config.relation_computation, "name", pyphi.config.relation_computation
        )).upper()

    return {
        "study": "pyphi2_multilayer_network_coupling",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "mip_search": {str(n): ("EXACT" if n == 6 else "UPPER_BOUND") for n in NS},
        "relation_computation": relation_computation,
        "epsilon": EPS,
        "fan_in": 3,
        "n_values": list(NS),
        "architectures": list(ARCHITECTURES),
        "pairings": {k: {"layer_a": v[0], "layer_b": v[1]} for k, v in PAIRINGS.items()},
        "supplementary_pairing": {
            SUPPLEMENTARY[0]: {"layer_a": "and", "layer_b": "parity"}
        },
        "state_definitions": {
            "d0": "all units 1",
            "d1": "unit 0 in Layer A is 0; all other units are 1",
        },
        "notes": {
            "state_coverage": "Two selected states per architecture, pairing and size; not an average over the full state space.",
            "heterogeneous_choice": "Layer A retains majority in the primary heterogeneous pairing at every size. The initial n = 16 and n = 20 probes found no state-tie escalation for either majority or AND.",
            "m3_topology": "At m = 3, offset m // 2 equals the forward offset 1. The third parent is offset 2, which is replaced by a cross-layer counterpart. Coupled units retain self and forward neighbor at every size.",
            "partition_score": "Normalized partition score. IIT 4.0 selects the partition with the minimum normalized score.",
            "specified_state_certified": "Raw value preserved. None means exhaustive comparison of specified states or an early null analysis; True means certified.",
            "layer_subsets": "Layer subset analyses at n = 6 condition on the other layer as background; they describe a candidate subsystem and do not imply that it survives complex exclusion.",
            "complexes": "Only complexes with phi > 1e-9 are listed. An excluded unit belongs to no listed complex.",
            "state_tie_escalations": "Number of calls to _escalate_state_tie_to_composition. At n = 16 and 20 the study raises an error if escalation occurs.",
        },
        "headlines": {
            "n_evaluations": len(primary),
            "n_supplementary_evaluations": len(and_rows) + len(comparison),
            "n_large_primary_evaluations": len(large_primary),
            "large_primary_certified_or_exhaustive": sum(r["certified_or_exhaustive"] for r in large_primary),
            "n_large_evaluations_including_and": len(large),
            "large_certified_or_exhaustive_including_and": sum(r["certified_or_exhaustive"] for r in large),
            "all_certified_or_exhaustive": all(r["certified_or_exhaustive"] for r in rows + comparison),
            "specified_state_certified_values": sorted({str(r["specified_state_certified"]) for r in rows + comparison}),
            "large_state_tie_escalations": sum(r["state_tie_escalations"] for r in large),
            "warnings": warning_messages,
            "phi_s": phi_table,
            "partition_score": score_table,
            "n6_unified_counts": unified,
            "nonreciprocal_zero_count": sum(r["phi_s"] <= PHI_TOL for r in nonreciprocal),
            "nonreciprocal_total": len(nonreciprocal),
            "formalism_positive_zero_disagreements": disagreements,
        },
        "architecture_parents": architectures,
        "rows": primary,
        "and_comparison": and_rows,
        "formalism_comparison_2023": comparison,
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2, allow_nan=False) + '\n')
    print(json.dumps({
        k: v for k, v in res["headlines"].items()
        if k not in ("phi_s", "partition_score")
    }, indent=2))
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
