#!/usr/bin/env python3
"""Parallel Wave 10A Study: Human oversight of AI agents.

AI agents are units {0 .. m - 1}; human overseers are units {m .. n - 1}, m = n / 2.
Five governance architectures x two mechanisms x three states at n = 6 (EXACT),
n = 16 and n = 20 (UPPER_BOUND), under IIT_4_0_2026 and IIT_4_0_2023.
"""
from __future__ import annotations

import gc
import inspect
import json
import os
import signal
import subprocess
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

NS = (6, 16, 20)
EPS = 0.05
PHI_TOL = 1e-9
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
ARCHITECTURES = (
    "autonomous_ai_rubber_stamp",
    "ai_coerced_human_operators",
    "human_override_kill_switch",
    "human_on_the_loop_audit_pair",
    "co_deliberative_human_ai_mobius",
)
MECHANISMS = ("deliberative_parity", "conformist_majority")
STATES = ("consensus", "ai_hallucination_shock", "human_whistleblower_dissent")
PRESETS = {"IIT_4_0_2026": pyphi.iit4_2026, "IIT_4_0_2023": pyphi.iit4_2023}


def antipode(i: int, m: int) -> int:
    # At m = 3 the antipode m // 2 coincides with the successor, so use the other peer.
    return (i + (2 if m == 3 else m // 2)) % m


def parents_for(n: int, arch: str) -> list[list[int]]:
    if n not in NS or arch not in ARCHITECTURES:
        raise ValueError((n, arch))
    m = n // 2
    if arch == "co_deliberative_human_ai_mobius":
        parents = [[u, (u + 1) % n, (u + m) % n] for u in range(n)]
    else:
        parents = []
        for u in range(n):
            base = (u // m) * m
            i = u % m
            parents.append([u, base + (i + 1) % m, base + antipode(i, m)])
        reps = (0, m // 2)
        for i in range(m):
            a, h = i, m + i
            if arch == "autonomous_ai_rubber_stamp" and i in reps:
                parents[h][2] = a
            elif arch == "ai_coerced_human_operators":
                parents[h] = [i, (i + 1) % m, h]
            elif arch == "human_override_kill_switch":
                parents[a] = [m + i, m + (i + 1) % m, a]
            elif arch == "human_on_the_loop_audit_pair" and i in reps:
                parents[a][2] = h
                parents[h][2] = a
    parents = [sorted(ps) for ps in parents]
    assert all(len(ps) == 3 and len(set(ps)) == 3 and u in ps for u, ps in enumerate(parents))
    ab = sum(p < m <= u for u, ps in enumerate(parents) for p in ps)
    ba = sum(u < m <= p for u, ps in enumerate(parents) for p in ps)
    expected = {
        "autonomous_ai_rubber_stamp": (2, 0),
        "ai_coerced_human_operators": (2 * m, 0),
        "human_override_kill_switch": (0, 2 * m),
        "human_on_the_loop_audit_pair": (2, 2),
        "co_deliberative_human_ai_mobius": (m + 1, m + 1),
    }
    assert (ab, ba) == expected[arch], (n, arch, ab, ba)
    return parents


def state_for(n: int, label: str) -> tuple[int, ...]:
    st = [1] * n
    if label == "ai_hallucination_shock":
        st[0] = 0
    elif label == "human_whistleblower_dissent":
        st[n // 2] = 0
    elif label != "consensus":
        raise ValueError(label)
    return tuple(st)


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
                bit = int(votes >= 2)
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
    """Interrupt a slow case within the single process."""


@contextmanager
def case_guard(n: int, seconds: float = 4.0):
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
    signal.setitimer(signal.ITIMER_REAL, seconds)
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


def membership(units: list[int], n: int) -> str:
    m = n // 2
    ai = [u for u in units if u < m]
    hu = [u for u in units if u >= m]
    if not units:
        return "no_complex"
    if len(units) == n:
        return "unified_all_ai_and_humans"
    if ai and hu:
        return "partial_human_ai_complex"
    if ai:
        return "ai_only"
    return "human_only"


def serialize_complex(c: Any, n: int) -> dict[str, Any] | None:
    if c is None:
        return None
    phi = round(float(c.phi), 8) + 0.0
    units = sorted(int(v) for v in c.unit_indices)
    if phi <= PHI_TOL or not units:
        return None
    m = n // 2
    return {
        "units": units,
        "phi": phi,
        "ai_units": [u for u in units if u < m],
        "human_units": [u for u in units if u >= m],
        "membership": membership(units, n),
    }


def complex_record(sub: pyphi.Substrate, n: int, st: tuple[int, ...]) -> dict[str, Any]:
    with case_guard(n, 15.0):
        try:
            mc = serialize_complex(sub.maximal_complex(st, parallel=False, progress=False), n)
            comps = [
                serialize_complex(c, n)
                for c in sub.complexes(st, parallel=False, progress=False)
            ]
        except CaseTimeout:
            result = {
                "complex_status": "timeout",
                "maximal_complex_units": None,
                "maximal_complex_phi": None,
                "maximal_complex_size": None,
                "maximal_complex_membership": None,
                "maximal_complex_ai_excluded": None,
                "maximal_complex_human_excluded": None,
                "complexes": None,
                "n_complexes": None,
            }
        else:
            positive = [c for c in comps if c is not None]
            positive.sort(key=lambda c: (-c["phi"], c["units"]))
            units = mc["units"] if mc else []
            m = n // 2
            result = {
                "complex_status": "computed",
                "maximal_complex_units": units,
                "maximal_complex_phi": mc["phi"] if mc else 0.0,
                "maximal_complex_size": len(units),
                "maximal_complex_membership": membership(units, n),
                "maximal_complex_ai_excluded": [u for u in range(m) if u not in units],
                "maximal_complex_human_excluded": [u for u in range(m, n) if u not in units],
                "complexes": positive,
                "n_complexes": len(positive),
            }
    return result


_clears = 0


def clear_cache() -> None:
    global _clears
    pyphi.cache.clear_all()
    _clears += 1
    if _clears % 10 == 0:
        gc.collect()


def evaluate_sia(sub: pyphi.Substrate, n: int, st: tuple[int, ...], subset=None) -> dict[str, Any]:
    row: dict[str, Any] = {}
    with case_guard(n) as counts:
        try:
            sia = sub.sia(st) if subset is None else sub.sia(st, subset=subset)
        except UnresolvedTie as exc:
            row.update(unresolved_record("unresolved_state_tie", exc.candidates))
        except CaseTimeout:
            row.update(unresolved_record("timeout", []))
        else:
            row["status"] = "computed"
            row.update(sia_record(sia))
        row["state_tie_escalations"] = counts["calls"]
    return row


def evaluate(
    n: int, arch: str, mechanism: str, label: str,
    formalism: str = "IIT_4_0_2026", complexes: bool = False,
) -> dict[str, Any]:
    solver = "EXACT" if n == 6 else "UPPER_BOUND"
    parents = parents_for(n, arch)
    st = state_for(n, label)
    row: dict[str, Any] = {
        "n": n,
        "architecture": arch,
        "mechanism": mechanism,
        "state_label": label,
        "state": list(st),
        "solver": solver,
        "mip_search": solver,
        "formalism": formalism,
    }
    clear_cache()
    sub = build_substrate(parents, mechanism)
    with pyphi.config.override(PRESETS[formalism], mip_search=solver):
        pyphi.config.parallel = False
        row.update(evaluate_sia(sub, n, st))
        if complexes:
            row.update(complex_record(sub, n, st))
    clear_cache()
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
            comps.append([v for v in range(n) if v in reach[u] and u in reach[v]])
            visited.update(comps[-1])
    return comps


def structural_record(n: int, arch: str) -> dict[str, Any]:
    parents = parents_for(n, arch)
    m = n // 2
    ai_to_human = [[p, u] for u, ps in enumerate(parents) for p in ps if p < m <= u]
    human_to_ai = [[p, u] for u, ps in enumerate(parents) for p in ps if u < m <= p]
    comps = sccs(parents)
    return {
        "n": n,
        "architecture": arch,
        "parents": parents,
        "fan_in_by_unit": [len(ps) for ps in parents],
        "directed_edges_including_self": sum(len(ps) for ps in parents),
        "ai_to_human_edges": ai_to_human,
        "human_to_ai_edges": human_to_ai,
        "n_ai_to_human": len(ai_to_human),
        "n_human_to_ai": len(human_to_ai),
        "ai_0_outgoing_edges_to_other_units": sum(0 in ps for ps in parents[1:]),
        "strongly_connected": len(comps) == 1,
        "strongly_connected_components": comps,
    }


def subgroup_controls() -> list[dict[str, Any]]:
    """System integration restricted separately to the AI and human groups."""
    rows = []
    for n in NS:
        m = n // 2
        solver = "EXACT" if n == 6 else "UPPER_BOUND"
        for mechanism in MECHANISMS:
            for arch in ARCHITECTURES:
                for label in STATES:
                    clear_cache()
                    sub = build_substrate(parents_for(n, arch), mechanism)
                    st = state_for(n, label)
                    with pyphi.config.override(pyphi.iit4_2026, mip_search=solver):
                        pyphi.config.parallel = False
                        for group, subset in (
                            ("ai", tuple(range(m))),
                            ("human", tuple(range(m, n))),
                        ):
                            rows.append({
                                "n": n,
                                "architecture": arch,
                                "mechanism": mechanism,
                                "state_label": label,
                                "state": list(st),
                                "group": group,
                                "subset": list(subset),
                                "mip_search": solver,
                                "formalism": "IIT_4_0_2026",
                                **evaluate_sia(sub, n, st, subset=subset),
                            })
                    clear_cache()
    return rows


def nonrepresentative_controls() -> list[dict[str, Any]]:
    """Flip a unit outside the two designated audit pairs at n = 6."""
    n = 6
    m = 3
    rows = []
    for mechanism in MECHANISMS:
        for arch in ARCHITECTURES:
            for label, flipped in (
                ("ai_nonrepresentative_shock", 2),
                ("human_nonrepresentative_dissent", m + 2),
            ):
                st_list = [1] * n
                st_list[flipped] = 0
                st = tuple(st_list)
                for formalism in ("IIT_4_0_2026", "IIT_4_0_2023"):
                    clear_cache()
                    sub = build_substrate(parents_for(n, arch), mechanism)
                    with pyphi.config.override(PRESETS[formalism], mip_search="EXACT"):
                        pyphi.config.parallel = False
                        row = {
                            "n": n,
                            "architecture": arch,
                            "mechanism": mechanism,
                            "state_label": label,
                            "flipped_unit": flipped,
                            "state": list(st),
                            "mip_search": "EXACT",
                            "formalism": formalism,
                            **evaluate_sia(sub, n, st),
                        }
                        if formalism == "IIT_4_0_2026":
                            row.update(complex_record(sub, n, st))
                    rows.append(row)
                    clear_cache()
    return rows


def provenance_commit() -> str | None:
    # Non-editable pip installs have no PyPhi Git checkout.
    if str(pyphi.__version__) in (
        "2.0.0rc5.dev1415+g00b5adaf4",
        "2.0.0rc5.dev1415+g00b5adaf",
    ):
        return "00b5adaf4f7520ea19333448cc9076f7f73bf366"
    if str(pyphi.__version__) in (
        "2.0.0rc5.dev1400+g4abcfc99e",
        "2.0.0rc5.dev1400+g4abcfc99",
    ):
        return "4abcfc99e42f031baabc8cd5a02ba70f744b9402"
    root = Path(pyphi.__file__).resolve().parents[1]
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=False,
        )
    except OSError:
        return None
    return proc.stdout.strip() if proc.returncode == 0 else None


def key_of(row: dict[str, Any]) -> tuple:
    return (row["n"], row["architecture"], row["mechanism"], row["state_label"])


def identity(r: dict[str, Any]) -> dict[str, Any]:
    return {k: r[k] for k in ("n", "architecture", "mechanism", "state_label", "formalism")} | {
        "status": r["status"]
    }


def run() -> dict[str, Any]:
    installed = provenance_commit()
    if installed is not None and installed not in (PYPHI_COMMIT, "4abcfc99e42f031baabc8cd5a02ba70f744b9402", "00b5adaf4f7520ea19333448cc9076f7f73bf366"):
        raise RuntimeError(f"Expected PyPhi commit {PYPHI_COMMIT} or 4abcfc99e42f031baabc8cd5a02ba70f744b9402 or 00b5adaf4f7520ea19333448cc9076f7f73bf366, found {installed}")
    structures = [structural_record(n, a) for n in NS for a in ARCHITECTURES]
    for n in NS:
        m = n // 2
        coerced = parents_for(n, "ai_coerced_human_operators")
        override = parents_for(n, "human_override_kill_switch")
        swap = lambda u: (u + m) % n
        assert all(sorted(swap(p) for p in coerced[u]) == override[swap(u)] for u in range(n))

    primary: list[dict[str, Any]] = []
    comparison: list[dict[str, Any]] = []
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for n in NS:
            for mechanism in MECHANISMS:
                for arch in ARCHITECTURES:
                    for label in STATES:
                        primary.append(evaluate(n, arch, mechanism, label, complexes=n == 6))
        for n in NS:
            for mechanism in MECHANISMS:
                for arch in ARCHITECTURES:
                    for label in STATES:
                        comparison.append(
                            evaluate(n, arch, mechanism, label, formalism="IIT_4_0_2023")
                        )
        subgroups = subgroup_controls()
        nonrepresentative = nonrepresentative_controls()
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in ws})

    index = {key_of(r): r for r in primary}
    old = {key_of(r): r for r in comparison}
    tables: dict[str, dict[str, Any]] = {
        "phi_s": {},
        "partition_score": {},
        "phi_s_2023": {},
        "partition_score_2023": {},
    }
    for n in NS:
        for mechanism in MECHANISMS:
            for label in STATES:
                k = f"n{n}_{mechanism}_{label}"
                for name, source, field in (
                    ("phi_s", index, "phi_s"),
                    ("partition_score", index, "partition_score"),
                    ("phi_s_2023", old, "phi_s"),
                    ("partition_score_2023", old, "partition_score"),
                ):
                    tables[name][k] = {
                        a: source[(n, a, mechanism, label)][field] for a in ARCHITECTURES
                    }

    def positive(r: dict[str, Any]) -> bool:
        return r["phi_s"] is not None and r["phi_s"] > PHI_TOL

    def diff(a: float | None, b: float | None) -> float | None:
        return None if a is None or b is None else round(a - b, 10) + 0.0

    summaries = []
    shocks = []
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
                })
                c, ai, hu = selected
                shocks.append({
                    "n": n,
                    "architecture": arch,
                    "mechanism": mechanism,
                    "consensus_phi_s": c["phi_s"],
                    "ai_hallucination_phi_s": ai["phi_s"],
                    "human_whistleblower_phi_s": hu["phi_s"],
                    "ai_hallucination_minus_consensus": diff(ai["phi_s"], c["phi_s"]),
                    "human_whistleblower_minus_consensus": diff(hu["phi_s"], c["phi_s"]),
                })

    disagreements = []
    for r in comparison:
        p = index[key_of(r)]
        if r["phi_s"] is not None and p["phi_s"] is not None and positive(r) != positive(p):
            disagreements.append({
                **{k: r[k] for k in ("n", "architecture", "mechanism", "state_label")},
                "phi_s_2026": p["phi_s"],
                "phi_s_2023": r["phi_s"],
            })

    symmetry_mismatches = []
    for source in (index, old):
        for n in NS:
            m = n // 2
            for mechanism in MECHANISMS:
                for s1, s2 in (
                    ("consensus", "consensus"),
                    ("ai_hallucination_shock", "human_whistleblower_dissent"),
                    ("human_whistleblower_dissent", "ai_hallucination_shock"),
                ):
                    a = source[(n, "ai_coerced_human_operators", mechanism, s1)]
                    b = source[(n, "human_override_kill_switch", mechanism, s2)]
                    match = (a["phi_s"], a["partition_score"]) == (b["phi_s"], b["partition_score"])
                    if "maximal_complex_units" in a:
                        au, bu = a["maximal_complex_units"], b["maximal_complex_units"]
                        if au is None or bu is None:
                            match = False
                        else:
                            match = match and sorted((u + m) % n for u in au) == bu
                            match = match and a["maximal_complex_phi"] == b["maximal_complex_phi"]
                    if not match:
                        symmetry_mismatches.append({
                            "n": n, "mechanism": mechanism, "formalism": a["formalism"],
                            "coerced_state": s1, "override_state": s2,
                        })

    assert len(primary) == len(comparison) == 90
    all_rows = primary + comparison + subgroups + nonrepresentative
    small = [r for r in primary if r["n"] == 6]
    large = [r for r in primary if r["n"] > 6]
    membership_counts: dict[str, int] = {}
    for r in small:
        label = r["maximal_complex_membership"] or "unresolved"
        membership_counts[label] = membership_counts.get(label, 0) + 1

    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        relation = pyphi.config.relation_computation
        relation_computation = str(getattr(relation, "name", relation)).upper()

    return {
        "study": "pyphi2_ai_human_hybrid_oversight_loop",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": installed or PYPHI_COMMIT,
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "mip_search": {"n6": "EXACT", "n16": "UPPER_BOUND", "n20": "UPPER_BOUND"},
        "relation_computation": relation_computation,
        "epsilon": EPS,
        "groups": {
            f"n{n}": {"ai": list(range(n // 2)), "human": list(range(n // 2, n))}
            for n in NS
        },
        "architectures": list(ARCHITECTURES),
        "mechanisms": list(MECHANISMS),
        "states": {
            "consensus": "all units 1",
            "ai_hallucination_shock": "AI unit 0 is 0; all other units are 1",
            "human_whistleblower_dissent": "human unit m is 0; all other units are 1",
        },
        "state_coverage": (
            "three selected primary states at each size, plus two supplementary "
            "shock locations at n = 6; not the full state space"
        ),
        "complex_scope": (
            "n = 6, IIT_4_0_2026, all primary conditions and nonrepresentative controls"
        ),
        "headlines": {
            "n_evaluations": len(primary),
            "n_comparison_2023_evaluations": len(comparison),
            "n_subgroup_evaluations": len(subgroups),
            "n_nonrepresentative_evaluations": len(nonrepresentative),
            "positive_primary": sum(positive(r) for r in primary),
            "n_upper_bound_evaluations": len(large),
            "upper_bound_completed": sum(r["status"] == "computed" for r in large),
            "upper_bound_certified_or_exhaustive": sum(
                r["status"] == "computed" and r["certified_or_exhaustive"] for r in large
            ),
            "unresolved": [identity(r) for r in all_rows if r["status"] != "computed"],
            "unresolved_complexes": [
                identity(r) for r in primary + nonrepresentative
                if r.get("complex_status", "computed") != "computed"
            ],
            "n_maximal_complex_evaluations": len(small),
            "n_complexes_evaluations": len(small),
            "n6_maximal_complex_membership_counts": membership_counts,
            "formalism_positive_zero_disagreements": disagreements,
            "coerced_override_mirror_mismatches": symmetry_mismatches,
            **tables,
            "condition_summaries": summaries,
            "shock_changes": shocks,
            "warnings": warning_messages,
        },
        "architecture_structure": structures,
        "rows": primary,
        "comparison_2023_rows": comparison,
        "subgroup_controls": subgroups,
        "nonrepresentative_controls": nonrepresentative,
    }


def main() -> int:
    t0 = time.perf_counter()
    res = run()
    out_path = (
        Path(sys.argv[1]) if len(sys.argv) > 1
        else Path(__file__).resolve().parent / "results" / "summary.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(res, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path} in {time.perf_counter() - t0:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
