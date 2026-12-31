#!/usr/bin/env python3
"""Parallel Wave 10B Study: Community modularity, bridges, and integrated information.

Fixed partitions into contiguous communities, constant fan-in 3, and five bridge
architectures. Primary formalism IIT_4_0_2026 with IIT_4_0_2023 controls.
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
from fractions import Fraction
from pathlib import Path
from typing import Any, Iterator

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_var, "1")

import numpy as np
import pyphi
from pyphi.direction import Direction
from pyphi.formalism import iit4
from pyphi.formalism.iit4 import _upper_bound_mip

pyphi.config.progress_bars = False
pyphi.config.parallel = False

NS = (6, 8, 16, 20)
COMMUNITY_COUNT = {6: 2, 8: 2, 16: 4, 20: 4}
EPS = 0.05
PHI_TOL = 1e-9
CASE_LIMIT_S = 10
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
ARCHITECTURES = (
    "b0_isolated",
    "b1_minimal_ring_bridges",
    "b2_double_ring_bridges",
    "b3_all_pairs_bridges",
    "b4_full_mobius",
)
MECHANISMS = ("deliberative_parity", "conformist_majority")
STATES = (0, 1)


def communities(n: int) -> list[list[int]]:
    c = COMMUNITY_COUNT[n]
    m = n // c
    return [list(range(a * m, (a + 1) * m)) for a in range(c)]


def bridge_pairs(n: int, arch: str) -> list[tuple[int, int]]:
    """Reciprocal bridge pairs, each endpoint replacing one intra-community parent."""
    cs = communities(n)
    c = len(cs)

    def ring(boundary_offset: int) -> list[tuple[int, int]]:
        # Under the forward end, local index 2 * offset; under the backward end,
        # local index 2 * offset + 1. Each community's endpoints are distinct.
        if c == 2:
            return [(cs[0][2 * boundary_offset], cs[1][2 * boundary_offset])]
        return [
            (cs[a][2 * boundary_offset], cs[(a + 1) % c][2 * boundary_offset + 1])
            for a in range(c)
        ]

    first = ring(0)
    if arch in ("b0_isolated", "b4_full_mobius"):
        return []
    if arch == "b1_minimal_ring_bridges":
        return first
    if arch == "b2_double_ring_bridges":
        return first + ring(1)
    if arch == "b3_all_pairs_bridges":
        if c == 2:
            return first
        return first + [(cs[0][2], cs[2][2]), (cs[1][2], cs[3][2])]
    raise ValueError(arch)


def parents_for(n: int, arch: str) -> list[list[int]]:
    if n not in NS or arch not in ARCHITECTURES:
        raise ValueError((n, arch))
    if arch == "b4_full_mobius":
        return [sorted({u, (u + 1) % n, (u + n // 2) % n}) for u in range(n)]
    c = COMMUNITY_COUNT[n]
    m = n // c
    parents = []
    removed = {}
    for u in range(n):
        base, i = (u // m) * m, u % m
        offsets = [0, 1, m // 2]
        if len({o % m for o in offsets}) < 3:
            # A three-unit community has no distinct antipode; its third
            # input is the remaining community member.
            offsets = [0, 1, 2]
        parents.append(sorted(base + (i + o) % m for o in offsets))
        # Remove the antipodal input. For m = 3 this would coincide with the
        # forward neighbor, so remove the backward neighbor instead.
        cut_offset = m // 2 if m > 3 else 2
        removed[u] = base + (i + cut_offset) % m

    used: set[int] = set()
    for a, b in bridge_pairs(n, arch):
        for u, v in ((a, b), (b, a)):
            if u in used:
                raise ValueError(f"unit {u} reused in bridge construction")
            used.add(u)
            parents[u].remove(removed[u])
            parents[u].append(v)
            parents[u].sort()

    assert all(len(ps) == 3 and len(set(ps)) == 3 and u in ps for u, ps in enumerate(parents))
    return parents


def modularity(n: int, parents: list[list[int]], include_self: bool = False) -> Fraction:
    """Exact directed Newman modularity of the fixed community partition."""
    m_size = n // COMMUNITY_COUNT[n]
    a = [[0] * n for _ in range(n)]
    for target, ps in enumerate(parents):
        for source in ps:
            if include_self or source != target:
                a[source][target] = 1
    out_deg = [sum(a[i]) for i in range(n)]
    in_deg = [sum(a[i][j] for i in range(n)) for j in range(n)]
    edges = sum(out_deg)
    return sum(
        (
            Fraction(a[i][j], edges) - Fraction(out_deg[i] * in_deg[j], edges * edges)
            for i in range(n)
            for j in range(n)
            if i // m_size == j // m_size
        ),
        Fraction(0),
    )


def build_substrate(parents: list[list[int]], mechanism: str) -> pyphi.Substrate:
    factors = []
    for ps in parents:
        shape = (2,) * len(ps)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for x in np.ndindex(shape):
            votes = sum(x)
            if mechanism == "deliberative_parity":
                bit = votes % 2
            elif mechanism == "conformist_majority":
                bit = int(2 * votes > len(ps))
            else:
                raise ValueError(mechanism)
            p1 = 1.0 - EPS if bit else EPS
            arr[x] = (1.0 - p1, p1)
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def state_for(n: int, d: int) -> tuple[int, ...]:
    return (0,) + (1,) * (n - 1) if d == 1 else (1,) * n


class CaseTimeout(BaseException):
    """Raised when a guarded case exceeds the per-case limit."""


def _alarm(signum: int, frame: Any) -> None:
    raise CaseTimeout("case exceeded the time limit")


@contextmanager
def time_guard(enabled: bool, seconds: float = CASE_LIMIT_S):
    if not enabled:
        yield
        return
    previous = signal.signal(signal.SIGALRM, _alarm)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)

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
        if n <= 8:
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


class CertificateComplete(Exception):
    def __init__(self, record: dict[str, Any]):
        self.record = record


class CertificateFailed(Exception):
    pass


def witness_candidates(system: Any) -> Iterator[tuple[str, Any]]:
    """Directional cuts between one unit and all remaining units."""
    n = len(system)
    for v in range(n):
        for a, b in ((0, 1), (1, 0), (2, 2)):
            row = np.full(n, 3 + b, dtype=np.int16)
            row[v] = a
            yield (
                f"unit {v}; cut modes {a}, {b}",
                _upper_bound_mip._partition(system, row),
            )


def certified_or_zero(sub: pyphi.Substrate, st: tuple[int, ...]) -> dict[str, Any]:
    """Certify zero without relabeling thousands of tied specified states.

    The minimum partition minimizes phi = min(phi_cause, phi_effect), normalized
    by a positive factor. If one valid partition has phi_effect = 0 for every
    specified effect, that minimum and the resulting phi_s are both zero.
    """
    original = iit4._search_sia

    def certify(system: Any, **kw: Any) -> Any:
        upper = _upper_bound_mip.applies(
            len(system),
            kw.get("partition_scheme") or pyphi.config.system_partition_scheme,
            kw["system_measure"],
        )
        specified, certain = iit4._specify_states(
            system,
            specification_measure=kw["specification_measure"],
            directions=kw["directions"],
            accept_uncertain=upper,
        )
        causes = iit4._spec_candidates(specified.cause)
        effects = iit4._spec_candidates(specified.effect)
        if not causes or not effects:
            raise CertificateFailed("No specified cause or effect")
        pm = kw["system_measure"].partition_measure or kw["system_measure"]
        cache: dict[tuple[int, ...], float] = {}
        chosen = None
        # Find a single partition that disconnects the system and gives zero
        # effect integration under every specified effect.
        for label, part in witness_candidates(system):
            cut = system.apply_partition(part)
            cache = {}
            for effect_spec in effects:
                pair = iit4._build_untied_system_state(causes[0], effect_spec)
                effect = iit4.integration_value(
                    Direction.EFFECT,
                    system,
                    part,
                    pair,
                    system_measure=pm,
                    cut_system=cut,
                )
                value = float(effect.phi)
                cache[tuple(int(x) for x in effect_spec.state)] = value
                if value != 0.0 or float(effect.signed_phi) > 0.0:
                    break
            else:
                chosen = part
                break
        if chosen is None:
            raise CertificateFailed(
                "No witness partition covers every specified effect"
            )
        assert iit4._disconnects(system, chosen)
        removed = sorted(
            [int(a), int(b)]
            for a, b in chosen.removed_edges()
            if int(np.asarray(system.cm)[int(a), int(b)])
        )
        raise CertificateComplete(
            {
                "evaluation_method": "witness_partition_certificate",
                "phi_s": 0.0,
                "partition_score": 0.0,
                "null_partition": False,
                "cut_connections": int(chosen.num_connections_cut()),
                "partition_parts": int(chosen.num_parts),
                "specified_state_certified": certain,
                "certified_or_exhaustive": certain is not False,
                "specified_state_tie": len(causes) * len(effects) > 1,
                "pre_specificity_phi": 0.0,
                "null_reasons": [],
                "certificate": {
                    "direction": "EFFECT",
                    "removed_effective_connections": removed,
                    "specified_cause_states": len(causes),
                    "specified_effect_states": [list(e) for e in cache],
                    "effect_phi_values": list(cache.values()),
                    "specified_state_pairs": len(causes) * len(effects),
                },
            }
        )

    iit4._search_sia = certify
    try:
        sub.sia(st)
    except CertificateComplete as done:
        return done.record
    except CertificateFailed:
        pass
    finally:
        iit4._search_sia = original
    return sia_record(sub.sia(st))


def structural_record(n: int, arch: str) -> dict[str, Any]:
    parents = parents_for(n, arch)
    ccount = COMMUNITY_COUNT[n]
    m = n // ccount
    block = [[0] * ccount for _ in range(ccount)]
    for target, ps in enumerate(parents):
        for source in ps:
            if source != target:
                block[source // m][target // m] += 1
    edges = sum(map(sum, block))
    internal = sum(block[i][i] for i in range(ccount))
    q = modularity(n, parents)
    qself = modularity(n, parents, True)
    out_degree = [0] * n
    for ps in parents:
        for p in ps:
            out_degree[p] += 1

    reach = []
    for start in range(n):
        seen = {start}
        stack = [start]
        while stack:
            for child in range(n):
                if stack[-1] in parents[child] and child not in seen:
                    seen.add(child)
                    stack.append(child)
                    break
            else:
                stack.pop()
        reach.append(seen)
    strongly_connected = all(len(r) == n for r in reach)

    duplicates = [
        previous for previous in ARCHITECTURES[:ARCHITECTURES.index(arch)]
        if parents_for(n, previous) == parents
    ]
    return {
        "n": n,
        "architecture": arch,
        "parents": parents,
        "communities": communities(n),
        "reciprocal_bridge_pairs": [list(pair) for pair in bridge_pairs(n, arch)],
        "fan_in_by_unit": [len(ps) for ps in parents],
        "fan_out_by_unit": out_degree,
        "directed_edges_excluding_self": edges,
        "self_loops": sum(u in ps for u, ps in enumerate(parents)),
        "internal_directed_edges_excluding_self": internal,
        "cross_community_directed_edges": edges - internal,
        "community_edge_counts": block,
        "modularity_q": round(float(q), 10) + 0.0,
        "modularity_q_exact": str(q),
        "modularity_q_including_self": round(float(qself), 10) + 0.0,
        "strongly_connected": strongly_connected,
        "duplicate_of": duplicates[0] if duplicates else None,
    }


EMPTY = {
    "phi_s": None,
    "partition_score": None,
    "null_partition": None,
    "cut_connections": None,
    "partition_parts": None,
    "specified_state_certified": None,
    "certified_or_exhaustive": False,
    "specified_state_tie": None,
    "null_reasons": [],
}


def evaluate(
    n: int, arch: str, mechanism: str, d: int,
    structure: dict[str, Any],
    formalism: str = "IIT_4_0_2026",
) -> dict[str, Any]:
    solver = "EXACT" if n <= 8 else "UPPER_BOUND"
    preset = pyphi.iit4_2026 if formalism == "IIT_4_0_2026" else pyphi.iit4_2023
    parents = structure["parents"]
    sub = build_substrate(parents, mechanism)
    st = state_for(n, d)
    cm = np.asarray(sub.cm, dtype=int)
    declared = np.zeros((n, n), dtype=int)
    for target, ps in enumerate(parents):
        for source in ps:
            declared[source, target] = 1
    assert np.array_equal(cm, declared), "PyPhi connectivity does not match declared parents"

    row: dict[str, Any] = {
        "n": n,
        "architecture": arch,
        "mechanism": mechanism,
        "d": d,
        "state": list(st),
        "solver": solver,
        "formalism": formalism,
        "modularity_q": structure["modularity_q"],
        "cross_community_directed_edges": structure["cross_community_directed_edges"],
        "evaluation_method": "direct_sia",
    }
    with pyphi.config.override(preset, mip_search=solver), escalation_monitor(n) as counts:
        pyphi.config.parallel = False
        try:
            with time_guard(n >= 16, CASE_LIMIT_S):
                if n == 20 and mechanism == "conformist_majority" and structure["strongly_connected"]:
                    row.update(certified_or_zero(sub, st))
                    row.setdefault("evaluation_method", "direct_sia")
                else:
                    row.update(sia_record(sub.sia(st)))
            row["status"] = "computed"
        except UnresolvedTie as exc:
            row.update(EMPTY)
            row.update({
                "status": "unresolved_state_tie",
                "specified_state_tie": True,
                "pre_escalation_candidates": exc.candidates,
            })
        except CaseTimeout:
            row.update(EMPTY)
            row["status"] = "unresolved_timeout"

        if n == 6 and formalism == "IIT_4_0_2026":
            try:
                with time_guard(True, 2.0):
                    mc = sub.maximal_complex(st, parallel=False, progress=False)
                    all_c = sub.complexes(st, parallel=False, progress=False)
            except (CaseTimeout, UnresolvedTie):
                row.update({
                    "complex_status": "unresolved",
                    "maximal_complex_units": None,
                    "maximal_complex_phi": None,
                    "complexes": None,
                })
            else:
                units = sorted(int(v) for v in mc.unit_indices) if mc is not None else []
                phi = round(float(mc.phi), 8) + 0.0 if mc is not None else 0.0
                if phi <= PHI_TOL:
                    units, phi = [], 0.0
                comps = [
                    {
                        "units": sorted(int(v) for v in comp.unit_indices),
                        "phi": round(float(comp.phi), 8) + 0.0,
                    }
                    for comp in all_c if float(comp.phi) > PHI_TOL
                ]
                comps.sort(key=lambda comp: (-comp["phi"], comp["units"]))
                row.update({
                    "complex_status": "computed",
                    "maximal_complex_units": units,
                    "maximal_complex_phi": phi,
                    "maximal_complex_spans_communities": len({
                        u // (n // COMMUNITY_COUNT[n]) for u in units
                    }) > 1,
                    "complexes": comps,
                })

        if formalism == "IIT_4_0_2026":
            community_results = []
            for members in communities(n):
                try:
                    with time_guard(True, CASE_LIMIT_S):
                        cs = sub.sia(st, subset=members)
                    cscore = cs.partition_score
                    community_results.append({
                        "units": members,
                        "status": "computed",
                        "phi_s": round(float(cs.phi), 8) + 0.0,
                        "partition_score": None if cscore is None else round(float(cscore), 10) + 0.0,
                    })
                except (UnresolvedTie, CaseTimeout):
                    community_results.append({
                        "units": members,
                        "status": "unresolved",
                        "phi_s": None,
                        "partition_score": None,
                    })
            row["community_subsystems"] = community_results
        row["state_tie_escalations"] = counts["calls"]
    pyphi.cache.clear_all()
    return row


def pearson(x: list[float], y: list[float]) -> float | None:
    if len(x) < 2:
        return None
    ax, ay = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    ax, ay = ax - ax.mean(), ay - ay.mean()
    dx, dy = float(np.linalg.norm(ax)), float(np.linalg.norm(ay))
    if dx < 1e-12 or dy < 1e-12:
        return None
    return round(float(np.dot(ax, ay) / (dx * dy)), 8) + 0.0


def average_ranks(values: list[float]) -> list[float]:
    order = sorted(range(len(values)), key=lambda i: values[i])
    ranks = [0.0] * len(values)
    start = 0
    while start < len(order):
        end = start + 1
        while end < len(order) and abs(values[order[end]] - values[order[start]]) <= 1e-12:
            end += 1
        rank = (start + 1 + end) / 2
        for j in range(start, end):
            ranks[order[j]] = rank
        start = end
    return ranks


def correlation(rows: list[dict[str, Any]], metric: str, null_score_as_zero: bool = False) -> dict[str, Any]:
    x, y = [], []
    excluded = 0
    for r in rows:
        value = r[metric]
        if value is None and null_score_as_zero and metric == "partition_score" and r["phi_s"] == 0.0:
            value = 0.0
        if value is None:
            excluded += 1
            continue
        x.append(float(r["modularity_q"]))
        y.append(float(value))
    return {
        "n_observations": len(x),
        "excluded": excluded,
        "pearson": pearson(x, y),
        "spearman": pearson(average_ranks(x), average_ranks(y)) if len(x) > 1 else None,
    }


def run() -> dict[str, Any]:
    structures = [structural_record(n, a) for n in NS for a in ARCHITECTURES]
    smap = {(s["n"], s["architecture"]): s for s in structures}
    for n in NS:
        c = COMMUNITY_COUNT[n]
        expected = (
            [0, 2, 4, 2] if c == 2 else [0, 8, 16, 12]
        )
        actual = [smap[(n, a)]["cross_community_directed_edges"] for a in ARCHITECTURES]
        assert actual[:4] == expected, (n, actual)
        full_q = smap[(n, "b4_full_mobius")]["modularity_q"]
        assert all(full_q < smap[(n, a)]["modularity_q"] for a in ARCHITECTURES[:-1])

    primary: list[dict[str, Any]] = []
    comparison: list[dict[str, Any]] = []
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for formalism, dest in (
            ("IIT_4_0_2026", primary),
            ("IIT_4_0_2023", comparison),
        ):
            for n in NS:
                for mechanism in MECHANISMS:
                    for arch in ARCHITECTURES:
                        for d in STATES:
                            dest.append(evaluate(n, arch, mechanism, d, smap[(n, arch)], formalism))
                gc.collect()
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in ws})

    def key(r: dict[str, Any]) -> tuple:
        return (r["n"], r["architecture"], r["mechanism"], r["d"])

    index = {key(r): r for r in primary}
    previous = {key(r): r for r in comparison}
    correlations = []
    for formalism, data in (("IIT_4_0_2026", primary), ("IIT_4_0_2023", comparison)):
        for mechanism in MECHANISMS:
            groups: list[tuple[int | None, int | None, list[dict[str, Any]]]] = []
            for n in NS:
                for d in STATES:
                    groups.append((n, d, [
                        r for r in data
                        if (r["n"], r["mechanism"], r["d"]) == (n, mechanism, d)
                    ]))
            groups.append((None, None, [
                r for r in data if r["mechanism"] == mechanism
            ]))
            for n, d, selected in groups:
                distinct = [
                    r for r in selected
                    if smap[(r["n"], r["architecture"])]["duplicate_of"] is None
                ]
                entry: dict[str, Any] = {
                    "formalism": formalism,
                    "mechanism": mechanism,
                    "n": n,
                    "d": d,
                    "phi_s": correlation(selected, "phi_s"),
                    "phi_s_unique_graphs": correlation(distinct, "phi_s"),
                    "partition_score": correlation(selected, "partition_score"),
                    "partition_score_reducible_as_zero": correlation(
                        selected, "partition_score", null_score_as_zero=True
                    ),
                }
                if formalism == "IIT_4_0_2026":
                    local = []
                    for r in selected:
                        vals = [v["phi_s"] for v in r["community_subsystems"]]
                        local.append({
                            **r,
                            "mean_community_phi_s": (
                                sum(vals) / len(vals) if all(v is not None for v in vals) else None
                            ),
                        })
                    entry["mean_community_phi_s"] = correlation(local, "mean_community_phi_s")
                correlations.append(entry)

    disagreements = []
    for r in primary:
        other = previous[key(r)]
        a, z = r["phi_s"], other["phi_s"]
        if a is not None and z is not None and (a > PHI_TOL) != (z > PHI_TOL):
            disagreements.append({
                "n": r["n"], "architecture": r["architecture"],
                "mechanism": r["mechanism"], "d": r["d"],
                "phi_s_2026": a, "phi_s_2023": z,
            })

    all_rows = primary + comparison
    large = [r for r in primary if r["n"] >= 16]
    assert len(primary) == len(comparison) == len(NS) * len(ARCHITECTURES) * len(MECHANISMS) * len(STATES)
    for n in (6, 8):
        for mechanism in MECHANISMS:
            for d in STATES:
                a = index[(n, "b1_minimal_ring_bridges", mechanism, d)]
                b = index[(n, "b3_all_pairs_bridges", mechanism, d)]
                assert a["phi_s"] == b["phi_s"] and a["partition_score"] == b["partition_score"]

    return {
        "study": "pyphi2_modular_community_density_vs_bridges",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "mip_search": {f"n{n}": "EXACT" if n <= 8 else "UPPER_BOUND" for n in NS},
        "epsilon": EPS,
        "fan_in": 3,
        "architectures": list(ARCHITECTURES),
        "mechanisms": list(MECHANISMS),
        "states": {
            "d0": "all units 1",
            "d1": "unit 0 is 0; all other units are 1",
        },
        "state_coverage": "two selected states at each size; not the full state space",
        "modularity_definition": {
            "direction": "A[i,j] = 1 when unit j reads unit i, otherwise 0; i != j",
            "formula": "Q = (1/E) * sum_i sum_j (A[i,j] - out[i]*in[j]/E) * delta(c_i,c_j)",
            "edges": "E = sum_i sum_j A[i,j]",
            "self_loops": "excluded from primary Q and from all degrees and edge counts",
            "partition": "fixed contiguous communities",
        },
        "complex_scope": "n = 6, primary formalism, all conditions; n = 8 skipped because a probe exceeded 2 seconds per call",
        "headlines": {
            "n_evaluations": len(primary),
            "n_comparison_2023_evaluations": len(comparison),
            "positive_primary": sum(r["phi_s"] is not None and r["phi_s"] > PHI_TOL for r in primary),
            "n_upper_bound_evaluations": len(large),
            "upper_bound_completed": sum(r["status"] == "computed" for r in large),
            "upper_bound_certified_or_exhaustive": sum(r["certified_or_exhaustive"] for r in large),
            "unresolved": [
                {k: r[k] for k in ("n", "architecture", "mechanism", "d", "formalism", "status")}
                for r in all_rows if r["status"] != "computed"
            ],
            "formalism_positive_zero_disagreements": disagreements,
            "warnings": warning_messages,
        },
        "architecture_structure": structures,
        "correlations": correlations,
        "rows": primary,
        "comparison_2023_rows": comparison,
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
