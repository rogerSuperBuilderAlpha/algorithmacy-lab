#!/usr/bin/env python3
"""Parallel Wave 9A Study: Coalition governments and federal bicameralism.

Five constitutional architectures x two mechanisms x three states at n = 6
(EXACT, with maximal complexes) and n = 15, 18 (UPPER_BOUND), under
IIT_4_0_2026, with whole-system IIT_4_0_2023 controls.
"""

from __future__ import annotations

import gc
import inspect
import json
import os
import signal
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

NS = (6, 15, 18)
EPS = 0.05
PHI_TOL = 1e-9
LARGE_CASE_TIMEOUT_S = 5
SMALL_CASE_TIMEOUT_S = 15
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
ARCHITECTURES = (
    "unitary_executive_autocracy",
    "unicameral_mobius_assembly",
    "bicameral_conference_committee",
    "tripartite_directed_check_cycle",
    "tripartite_reciprocal_checks",
)
MECHANISMS = ("deliberative_parity", "conformist_majority")
STATES = ("consensus", "dissent_1", "inter_branch_deadlock")


def tripartite_groups(n: int) -> dict[str, list[int]]:
    m = n // 3
    return {name: list(range(k * m, (k + 1) * m)) for k, name in enumerate(("E", "L", "J"))}


def groups_for(n: int, arch: str) -> dict[str, list[int]]:
    """Institutional division; autocracy and unicameral assembly use the tripartite reference."""
    if arch == "bicameral_conference_committee":
        h = n // 2
        return {"A": list(range(h)), "B": list(range(h, n))}
    return tripartite_groups(n)


def cross_links_for(n: int, arch: str) -> list[tuple[int, int]]:
    """Directed cross-group links as (source, target)."""
    g = list(groups_for(n, arch).values())
    links: list[tuple[int, int]] = []
    if arch == "bicameral_conference_committee":
        a, b = g
        for pa, pb in ((a[0], b[0]), (a[len(a) // 2], b[len(b) // 2])):
            links.extend([(pa, pb), (pb, pa)])
    elif arch == "tripartite_directed_check_cycle":
        for k in range(3):
            src, dst = g[k], g[(k + 1) % 3]
            for i in (0, len(src) // 2):
                links.append((src[i], dst[i]))
    elif arch == "tripartite_reciprocal_checks":
        for k in range(3):
            src, dst = g[k], g[(k + 1) % 3]
            p, q = src[0], dst[len(dst) // 2]
            links.extend([(p, q), (q, p)])
    return links


def parents_for(n: int, arch: str) -> list[list[int]]:
    if n not in NS or arch not in ARCHITECTURES:
        raise ValueError((n, arch))
    if arch == "unitary_executive_autocracy":
        return [[0]] + [sorted({0, u, u - 1}) for u in range(1, n)]
    if arch == "unicameral_mobius_assembly":
        return [sorted({u, (u + 1) % n, (u + n // 2) % n}) for u in range(n)]

    groups = groups_for(n, arch)
    parents: list[list[int]] = [[] for _ in range(n)]
    owner: dict[int, list[int]] = {}
    for members in groups.values():
        m = len(members)
        for i, u in enumerate(members):
            ps = [u]
            for offset in [1, m // 2] + list(range(2, m)):
                cand = members[(i + offset) % m]
                if cand not in ps and len(ps) < 3:
                    ps.append(cand)
            parents[u] = sorted(ps)
            owner[u] = members

    for source, target in cross_links_for(n, arch):
        members = owner[target]
        m = len(members)
        i = members.index(target)
        if m > 2:
            # Keep the internal successor cycle, so every branch remains internally connected.
            parents[target].remove(members[(i + m // 2) % m])
        # A two-unit branch (n = 6) has only two internal parents. Adding the external
        # parent fills its third slot without breaking the internal connection.
        parents[target].append(source)
        parents[target] = sorted(set(parents[target]))
    assert all(len(ps) == 3 and u in ps for u, ps in enumerate(parents))
    return parents


def state_for(n: int, arch: str, label: str) -> tuple[int, ...]:
    st = [1] * n
    if label == "dissent_1":
        st[0] = 0
    elif label == "inter_branch_deadlock":
        first = next(iter(groups_for(n, arch).values()))
        for u in first:
            st[u] = 0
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


class CaseTimeout(BaseException):
    """Interrupt a slow case without spawning another process."""


@contextmanager
def case_guard(n: int):
    """Stop large tie escalations and cap the time spent on any evaluation."""
    original = iit4._escalate_state_tie_to_composition
    counts = {"calls": 0}

    def monitored(system: Any, states: dict, *args: Any, **kwargs: Any):
        counts["calls"] += 1
        if n <= 6:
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

    def on_alarm(signum: int, frame: Any) -> None:
        raise CaseTimeout()

    old_handler = signal.signal(signal.SIGALRM, on_alarm)
    iit4._escalate_state_tie_to_composition = monitored
    signal.setitimer(signal.ITIMER_REAL, SMALL_CASE_TIMEOUT_S if n <= 6 else LARGE_CASE_TIMEOUT_S)
    try:
        yield counts
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old_handler)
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


def unresolved_record(status: str, candidates: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "status": status,
        "phi_s": None,
        "partition_score": None,
        "null_partition": None,
        "cut_connections": None,
        "partition_parts": None,
        "specified_state_certified": None,
        "certified_or_exhaustive": False,
        "specified_state_tie": True if status == "unresolved_state_tie" else None,
        "null_reasons": [],
        "pre_escalation_phi_values": sorted({c["phi_s"] for c in candidates}),
        "pre_escalation_partition_scores": sorted({
            c["partition_score"] for c in candidates if c["partition_score"] is not None
        }),
        "pre_escalation_candidates": candidates,
    }


def serialize_complex(c: Any, n: int, arch: str) -> dict[str, Any] | None:
    if c is None:
        return None
    phi = round(float(c.phi), 8) + 0.0
    units = sorted(int(v) for v in c.unit_indices)
    if phi <= PHI_TOL or not units:
        return None
    spanned = [
        name for name, members in groups_for(n, arch).items()
        if set(units) & set(members)
    ]
    return {"units": units, "phi": phi, "groups_spanned": spanned}


def complex_record(sub: pyphi.Substrate, n: int, arch: str, st: tuple[int, ...]) -> dict[str, Any]:
    empty = {
        "complex_status": "timeout",
        "maximal_complex_units": None,
        "maximal_complex_phi": None,
        "maximal_complex_size": None,
        "complexes": None,
        "n_complexes": None,
    }
    with case_guard(n):
        try:
            mc = serialize_complex(sub.maximal_complex(st, parallel=False, progress=False), n, arch)
            comps = [
                serialize_complex(c, n, arch)
                for c in sub.complexes(st, parallel=False, progress=False)
            ]
        except CaseTimeout:
            result = empty
        else:
            positive = [c for c in comps if c is not None]
            positive.sort(key=lambda c: (-c["phi"], c["units"]))
            units = mc["units"] if mc else []
            result = {
                "complex_status": "computed",
                "maximal_complex_units": units,
                "maximal_complex_phi": mc["phi"] if mc else 0.0,
                "maximal_complex_size": len(units),
                "complexes": positive,
                "n_complexes": len(positive),
            }
    pyphi.cache.clear_all()
    return result


def evaluate(
    n: int,
    arch: str,
    mechanism: str,
    label: str,
    formalism: str = "IIT_4_0_2026",
    complexes: bool = False,
    state_override: tuple[int, ...] | None = None,
) -> dict[str, Any]:
    solver = "EXACT" if n == 6 else "UPPER_BOUND"
    preset = pyphi.iit4_2026 if formalism == "IIT_4_0_2026" else pyphi.iit4_2023
    parents = parents_for(n, arch)
    st = state_for(n, arch, label) if state_override is None else state_override
    row: dict[str, Any] = {
        "n": n,
        "architecture": arch,
        "mechanism": mechanism,
        "state_label": label,
        "state": list(st),
        "solver": solver,
        "formalism": formalism,
    }
    t0 = time.perf_counter()
    pyphi.cache.clear_all()
    sub = build_substrate(parents, mechanism)
    with pyphi.config.override(preset, mip_search=solver):
        pyphi.config.parallel = False
        with case_guard(n) as counts:
            try:
                sia = sub.sia(st)
            except UnresolvedTie as exc:
                row.update(unresolved_record("unresolved_state_tie", exc.candidates))
            except CaseTimeout:
                row.update(unresolved_record("timeout", []))
            else:
                row["status"] = "computed"
                row.update(sia_record(sia))
        row["state_tie_escalations"] = counts["calls"]
        if complexes:
            row.update(complex_record(sub, n, arch, st))
    pyphi.cache.clear_all()
    if os.environ.get("PYPHI_STUDY_TIMING"):
        print(
            f"{formalism} n={n} {arch} {mechanism} {label}: "
            f"{row['status']} phi_s={row['phi_s']} score={row['partition_score']} "
            f"mc={row.get('maximal_complex_units')} {time.perf_counter() - t0:.3f}s",
            file=sys.stderr,
            flush=True,
        )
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


def structural_record(n: int, arch: str) -> dict[str, Any]:
    parents = parents_for(n, arch)
    groups = groups_for(n, arch)
    owner = {u: name for name, members in groups.items() for u in members}
    cross = sorted(
        (p, u) for u, ps in enumerate(parents) for p in ps if owner[p] != owner[u]
    )
    expected = cross_links_for(n, arch)
    if arch not in ("unitary_executive_autocracy", "unicameral_mobius_assembly"):
        assert cross == sorted(expected)
    if arch.startswith("tripartite"):
        assert len(cross) == 6
    if arch == "tripartite_directed_check_cycle":
        assert not any((u, p) in cross for p, u in cross)
        assert {(owner[p], owner[u]) for p, u in cross} == {("E", "L"), ("L", "J"), ("J", "E")}
    if arch == "tripartite_reciprocal_checks":
        assert all((u, p) in cross for p, u in cross)

    internal_components = {}
    for name, members in groups.items():
        local = {u: i for i, u in enumerate(members)}
        induced = [[local[p] for p in parents[u] if p in local] for u in members]
        internal_components[name] = [[members[i] for i in comp] for comp in sccs(induced)]

    pair_counts = {
        f"{a}->{b}": sum(owner[p] == a and owner[u] == b for p, u in cross)
        for a in groups for b in groups if a != b
    }
    return {
        "n": n,
        "architecture": arch,
        "groups": groups,
        "reference_partition": arch in ("unitary_executive_autocracy", "unicameral_mobius_assembly"),
        "parents": parents,
        "fan_in_by_unit": [len(ps) for ps in parents],
        "directed_edges_including_self": sum(len(ps) for ps in parents),
        "cross_group_links": [list(edge) for edge in cross],
        "n_cross_group_links": len(cross),
        "cross_group_link_counts": pair_counts,
        "internal_strongly_connected_components": internal_components,
        "strongly_connected_components": sccs(parents),
    }


def key_of(row: dict[str, Any]) -> tuple:
    return (row["n"], row["architecture"], row["mechanism"], row["state_label"])


def diff(a: float | None, b: float | None) -> float | None:
    return None if a is None or b is None else round(a - b, 10) + 0.0


def positive(v: float | None) -> bool:
    return v is not None and v > PHI_TOL


def outcome(lower: float | None, higher: float | None, first: str, second: str) -> str:
    """Name the architecture with the larger integration value, or record equality."""
    if lower is None or higher is None:
        return "unresolved"
    if abs(lower - higher) <= PHI_TOL:
        return "tie"
    return first if lower > higher else second


def effective_score(row: dict[str, Any]) -> float | None:
    if row["phi_s"] is None:
        return None
    if row["phi_s"] <= PHI_TOL:
        return 0.0
    return row["partition_score"]


def gf2_rank(rows: list[int]) -> int:
    basis: dict[int, int] = {}
    for v in rows:
        while v:
            k = v.bit_length() - 1
            if k in basis:
                v ^= basis[k]
            else:
                basis[k] = v
                break
    return len(basis)


def parity_diagnostics(primary: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Test whether each state is reachable under deterministic deliberative parity."""
    result = []
    index = {key_of(r): r for r in primary}
    for n in NS:
        for arch in ARCHITECTURES:
            parents = parents_for(n, arch)
            rows = [sum(1 << p for p in ps) for ps in parents]
            rank = gf2_rank(rows)
            states = {}
            for label in STATES:
                st = state_for(n, arch, label)
                augmented = [v | (st[u] << n) for u, v in enumerate(rows)]
                reachable = gf2_rank(augmented) == rank
                r = index[(n, arch, "deliberative_parity", label)]
                states[label] = {
                    "in_deterministic_image": reachable,
                    "phi_s": r["phi_s"],
                    "consistent": None if r["phi_s"] is None
                    else reachable == positive(r["phi_s"]),
                }
            result.append({
                "n": n,
                "architecture": arch,
                "gf2_rank": rank,
                "gf2_nullity": n - rank,
                "states": states,
            })
    return result


def run() -> dict[str, Any]:
    architecture_data = [structural_record(n, a) for n in NS for a in ARCHITECTURES]
    primary: list[dict[str, Any]] = []
    comparison: list[dict[str, Any]] = []
    common_state: list[dict[str, Any]] = []
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for n in NS:
            for mechanism in MECHANISMS:
                for label in STATES:
                    for arch in ARCHITECTURES:
                        primary.append(evaluate(n, arch, mechanism, label, complexes=n == 6))
                        comparison.append(evaluate(
                            n, arch, mechanism, label, formalism="IIT_4_0_2023"
                        ))
            # Compare every architecture on the identical tripartite deadlock state.
            common = state_for(n, "tripartite_directed_check_cycle", "inter_branch_deadlock")
            for formalism in ("IIT_4_0_2026", "IIT_4_0_2023"):
                for mechanism in MECHANISMS:
                    r = evaluate(
                        n, "bicameral_conference_committee", mechanism,
                        "inter_branch_deadlock", formalism=formalism,
                        complexes=n == 6 and formalism == "IIT_4_0_2026",
                        state_override=common,
                    )
                    r["state_label"] = "common_first_third_deadlock"
                    common_state.append(r)
            gc.collect()
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in ws})

    index = {key_of(r): r for r in primary}
    index_2023 = {key_of(r): r for r in comparison}

    def table(data: dict, field: str) -> dict[str, Any]:
        return {
            f"n{n}_{mechanism}_{label}": {
                a: data[(n, a, mechanism, label)][field] for a in ARCHITECTURES
            }
            for n in NS for mechanism in MECHANISMS for label in STATES
        }

    directed = "tripartite_directed_check_cycle"
    reciprocal = "tripartite_reciprocal_checks"
    paired = []
    for formalism, data in (("IIT_4_0_2026", index), ("IIT_4_0_2023", index_2023)):
        for n in NS:
            for mechanism in MECHANISMS:
                for label in STATES:
                    d = data[(n, directed, mechanism, label)]
                    r = data[(n, reciprocal, mechanism, label)]
                    assert d["state"] == r["state"]
                    # IIT minimizes the normalized partition score across cuts.
                    # A higher minimal score means greater integration.
                    ds, rs = effective_score(d), effective_score(r)
                    paired.append({
                        "n": n,
                        "formalism": formalism,
                        "mechanism": mechanism,
                        "state_label": label,
                        "directed_phi_s": d["phi_s"],
                        "reciprocal_phi_s": r["phi_s"],
                        "reciprocal_minus_directed_phi_s": diff(r["phi_s"], d["phi_s"]),
                        "directed_partition_score": d["partition_score"],
                        "reciprocal_partition_score": r["partition_score"],
                        "reciprocal_minus_directed_partition_score": diff(rs, ds),
                        "higher_phi_s": outcome(d["phi_s"], r["phi_s"], "directed", "reciprocal"),
                        "higher_partition_score": outcome(ds, rs, "directed", "reciprocal"),
                    })

    paired_summary = []
    for formalism in ("IIT_4_0_2026", "IIT_4_0_2023"):
        for mechanism in MECHANISMS:
            selected = [
                p for p in paired if p["formalism"] == formalism and p["mechanism"] == mechanism
            ]
            entry: dict[str, Any] = {
                "formalism": formalism, "mechanism": mechanism, "pairs": len(selected)
            }
            for field in ("higher_phi_s", "higher_partition_score"):
                entry[field] = {
                    k: sum(p[field] == k for p in selected)
                    for k in ("directed", "reciprocal", "tie", "unresolved")
                }
            paired_summary.append(entry)

    disagreements = []
    for r in comparison:
        p = index[key_of(r)]
        if r["phi_s"] is not None and p["phi_s"] is not None:
            if positive(r["phi_s"]) != positive(p["phi_s"]):
                disagreements.append({
                    "n": r["n"],
                    "architecture": r["architecture"],
                    "mechanism": r["mechanism"],
                    "state_label": r["state_label"],
                    "phi_s_2026": p["phi_s"],
                    "phi_s_2023": r["phi_s"],
                })

    def identity(r: dict[str, Any]) -> dict[str, Any]:
        return {
            k: r[k]
            for k in ("n", "architecture", "mechanism", "state_label", "formalism", "status")
        }

    summaries = []
    for mechanism in MECHANISMS:
        for arch in ARCHITECTURES:
            selected = [r for r in primary if r["architecture"] == arch and r["mechanism"] == mechanism]
            small = [r for r in selected if r["n"] == 6]
            computed = [r["phi_s"] for r in selected if r["phi_s"] is not None]
            summaries.append({
                "architecture": arch,
                "mechanism": mechanism,
                "evaluations": len(selected),
                "computed": len(computed),
                "positive": sum(positive(v) for v in computed),
                "zero": sum(v <= PHI_TOL for v in computed),
                "unresolved": len(selected) - len(computed),
                "mean_phi_s": round(sum(computed) / len(computed), 8)
                if len(computed) == len(selected) else None,
                "n6_unified_maximal_complexes": sum(
                    r["maximal_complex_units"] == list(range(6)) for r in small
                ),
            })

    all_rows = primary + comparison + common_state
    large = [r for r in primary if r["n"] > 6]
    small = [r for r in primary if r["n"] == 6]
    assert len(primary) == len(comparison) == 90
    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        relation = pyphi.config.relation_computation
        relation_computation = str(getattr(relation, "name", relation)).upper()

    return {
        "study": "pyphi2_coalition_and_federal_bicameralism",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "mip_search": {"n6": "EXACT", "n15": "UPPER_BOUND", "n18": "UPPER_BOUND"},
        "relation_computation": relation_computation,
        "epsilon": EPS,
        "architectures": list(ARCHITECTURES),
        "mechanisms": list(MECHANISMS),
        "majority_tie_rule": "retain own current state",
        "states": {
            "consensus": "all units 1",
            "dissent_1": "unit 0 is 0; all other units are 1",
            "inter_branch_deadlock": (
                "bicameral: Chamber A is 0; all other architectures: first third (E) is 0; "
                "remaining units are 1"
            ),
        },
        "state_coverage": "three selected states at each size; not the full state space",
        "complex_scope": "n = 6, all architectures, both mechanisms, all three states, IIT_4_0_2026",
        "headlines": {
            "n_evaluations": len(primary),
            "n_comparison_2023_evaluations": len(comparison),
            "n_common_state_control_evaluations": len(common_state),
            "positive_primary": sum(positive(r["phi_s"]) for r in primary),
            "n_upper_bound_evaluations": len(large),
            "upper_bound_completed": sum(r["status"] == "computed" for r in large),
            "upper_bound_certified_or_exhaustive": sum(r["certified_or_exhaustive"] for r in large),
            "upper_bound_explicitly_certified": sum(
                r["specified_state_certified"] is True for r in large
            ),
            "unresolved": [
                identity(r) for r in all_rows
                if r["status"] != "computed" or r.get("complex_status", "computed") != "computed"
            ],
            "n_maximal_complex_evaluations": len(small),
            "n6_unified_maximal_complexes": sum(
                r["maximal_complex_units"] == list(range(6)) for r in small
            ),
            "formalism_positive_zero_disagreements": disagreements,
            "phi_s": table(index, "phi_s"),
            "partition_score": table(index, "partition_score"),
            "phi_s_2023": table(index_2023, "phi_s"),
            "partition_score_2023": table(index_2023, "partition_score"),
            "condition_summaries": summaries,
            "directed_vs_reciprocal": paired,
            "directed_vs_reciprocal_summary": paired_summary,
            "warnings": warning_messages,
        },
        "parity_reachability": parity_diagnostics(primary),
        "architecture_structure": architecture_data,
        "rows": primary,
        "comparison_2023_rows": comparison,
        "common_state_controls": common_state,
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
