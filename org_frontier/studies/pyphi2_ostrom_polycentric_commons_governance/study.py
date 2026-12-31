#!/usr/bin/env python3
"""Ostrom polycentric commons governance in PyPhi 2.0.

Six governance regimes at exact and larger scales, under IIT 4.0 (2026 and 2023).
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
for _var in (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
):
    os.environ[_var] = "1"

import numpy as np
import pyphi
from pyphi.formalism import iit4


class CaseTimeout(BaseException):
    """Raised when a guarded case exceeds the per-case limit."""


def _alarm(signum: int, frame: Any) -> None:
    raise CaseTimeout("case exceeded the time limit")


@contextmanager
def time_guard(enabled: bool, seconds: float = 5.0):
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
                candidates.append(
                    {
                        "cause": [int(v) for v in key[0]],
                        "effect": [int(v) for v in key[1]],
                        **sia_record(analyses[key]),
                    }
                )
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


pyphi.config.progress_bars = False
pyphi.config.parallel = False


NS: tuple[int, ...] = (8, 16, 20)
COMMONS_SIZE = {6: 3, 8: 4, 16: 4, 20: 5}
EPS = 0.05
PHI_TOL = 1e-9
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
REGIMES = (
    "privatized_atomism",
    "centralized_leviathan",
    "monocentric_mobius",
    "polycentric_nested_b1",
    "polycentric_nested_b2",
    "polycentric_unaccountable_federation",
)
PRESETS = {"IIT_4_0_2026": pyphi.iit4_2026, "IIT_4_0_2023": pyphi.iit4_2023}
HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True


def commons(n: int) -> list[list[int]]:
    k = COMMONS_SIZE[n]
    return [list(range(a, a + k)) for a in range(0, n, k)]


def ring(group: list[int]) -> dict[int, list[int]]:
    k = len(group)
    if k == 3:
        return {u: sorted(group) for u in group}
    return {
        u: sorted({u, group[(i + 1) % k], group[(i + k // 2) % k]})
        for i, u in enumerate(group)
    }


def model(n: int, regime: str) -> dict[str, Any]:
    cs = commons(n)
    m = len(cs)
    if regime == "privatized_atomism":
        p = {u: [u] for u in range(n)}
    elif regime == "centralized_leviathan":
        # The regulator retains its own state; every user copies the regulator.
        p = {u: [0] for u in range(n)}
    elif regime == "monocentric_mobius":
        p = ring(list(range(n)))
    elif regime.startswith("polycentric_"):
        p = {}
        for c in cs:
            p.update(ring(c))
        if regime in ("polycentric_nested_b1", "polycentric_nested_b2"):
            count = 1 if regime == "polycentric_nested_b1" else 2
            for a in range(1 if m == 2 else m):
                b = (a + 1) % m
                for j in range(count):
                    u = cs[a][2 * j]
                    v = cs[b][2 * j if m == 2 else 2 * j + 1]
                    p[u] = sorted(p[u] + [v])
                    p[v] = sorted(p[v] + [u])
        elif regime == "polycentric_unaccountable_federation":
            # Unit 0 of the first commons issues directives to every other commons.
            for b in range(1, m):
                v = cs[b][0]
                p[v] = sorted(p[v] + [0])
        else:
            raise ValueError(regime)
    else:
        raise ValueError(regime)
    ps = [p[u] for u in range(n)]
    assert all(len(set(x)) == len(x) for x in ps)
    k = COMMONS_SIZE[n]
    directed = [(s, u) for u in range(n) for s in ps[u] if s != u]
    cross = [(s, u) for s, u in directed if s // k != u // k]
    reach = []
    for start in range(n):
        seen = {start}
        stack = [start]
        while stack:
            u = stack.pop()
            for s in ps[u]:
                if s not in seen:
                    seen.add(s)
                    stack.append(s)
        reach.append(seen)
    components = []
    visited: set[int] = set()
    for u in range(n):
        if u not in visited:
            comp = [v for v in range(n) if v in reach[u] and u in reach[v]]
            components.append(comp)
            visited.update(comp)
    if regime.startswith("polycentric_"):
        local = {}
        for c in cs:
            local.update(ring(c))
        assert all(set(local[u]).issubset(ps[u]) for u in range(n))
        if regime == "polycentric_unaccountable_federation":
            assert len(cross) == m - 1 and all(a == 0 for a, b in cross)
        else:
            count = 1 if regime == "polycentric_nested_b1" else 2
            expected = 2 * count * (1 if m == 2 else m)
            assert len(cross) == expected
            assert all((b, a) in cross for a, b in cross)
    return {
        "n": n,
        "regime": regime,
        "commons": cs,
        "parents": ps,
        "directed_edges_excluding_self": len(directed),
        "self_loops": sum(u in ps[u] for u in range(n)),
        "cross_commons_edges": [list(e) for e in cross],
        "strongly_connected": len(components) == 1,
        "strongly_connected_components": components,
        "parity_gf2_rank": gf2_rank(ps),
    }


def gf2_rank(parents: list[list[int]]) -> int:
    basis: dict[int, int] = {}
    for ps in parents:
        v = sum(1 << p for p in ps)
        while v:
            pivot = v.bit_length() - 1
            if pivot in basis:
                v ^= basis[pivot]
            else:
                basis[pivot] = v
                break
    return len(basis)


def in_parity_image(parents: list[list[int]], st: tuple[int, ...]) -> bool:
    n = len(parents)
    basis: dict[int, int] = {}
    mask = (1 << n) - 1
    for u, ps in enumerate(parents):
        v = sum(1 << p for p in ps) | (st[u] << n)
        while v & mask:
            pivot = (v & mask).bit_length() - 1
            if pivot in basis:
                v ^= basis[pivot]
            else:
                basis[pivot] = v
                break
        else:
            if v >> n:
                return False
    return True


def states_for(n: int) -> list[tuple[str, int, tuple[int, ...]]]:
    k = COMMONS_SIZE[n]
    # Unit 1 is a local user; the same indices are used for every regime.
    specs = [
        ("consensus", ()),
        ("single_dissenter", (1,)),
        ("two_dissenters_same_commons", (1, 2)),
        ("two_dissenters_different_commons", (1, k + 1)),
    ]
    out = []
    for label, flipped in specs:
        st = [1] * n
        for u in flipped:
            st[u] = 0
        out.append((label, len(flipped), tuple(st)))
    return out


def build_substrate(s: dict[str, Any]) -> pyphi.Substrate:
    parents = s["parents"]
    factors = []
    for ps in parents:
        shape = (2,) * len(ps)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for x in np.ndindex(shape):
            p1 = 1.0 - EPS if sum(x) % 2 else EPS
            arr[x] = (1.0 - p1, p1)
        factors.append(arr)
    sub = pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))
    declared = np.zeros((s["n"], s["n"]), dtype=int)
    for u, ps in enumerate(parents):
        for p in ps:
            declared[p, u] = 1
    assert np.array_equal(np.asarray(sub.cm, dtype=int), declared)
    return sub


def evaluate_sia(
    sub: pyphi.Substrate, st: tuple[int, ...], subset: list[int] | None = None
) -> dict[str, Any]:
    try:
        with time_guard(True, 5.0):
            sia = sub.sia(st) if subset is None else sub.sia(st, subset=subset)
            rec = sia_record(sia)
        rec["status"] = "computed"
        return rec
    except UnresolvedTie as exc:
        return {
            "status": "unresolved_state_tie",
            "phi_s": None,
            "partition_score": None,
            "tie_candidate_phi_values": sorted({c["phi_s"] for c in exc.candidates}),
            "tie_candidate_partition_scores": sorted(
                {
                    c["partition_score"]
                    for c in exc.candidates
                    if c["partition_score"] is not None
                }
            ),
        }
    except CaseTimeout:
        return {"status": "unresolved_timeout", "phi_s": None, "partition_score": None}


def serialize_complex(c: Any) -> dict[str, Any] | None:
    if c is None:
        return None
    phi = round(float(c.phi), 8) + 0.0
    units = sorted(int(v) for v in c.unit_indices)
    if phi <= PHI_TOL or not units:
        return None
    return {"units": units, "phi": phi}


def compute_complexes(
    sub: pyphi.Substrate, s: dict[str, Any], st: tuple[int, ...]
) -> dict[str, Any]:
    n = s["n"]
    cs = s["commons"]
    candidates: set[tuple[int, ...]] = {tuple(range(n))}
    candidates.update(tuple(c) for c in cs)
    candidates.update((u,) for u in range(n))
    candidates.add(tuple(range(1, n)))
    for a in range(len(cs)):
        pair = tuple(sorted(cs[a] + cs[(a + 1) % len(cs)]))
        candidates.add(pair)
    ordered = sorted(candidates, key=lambda c: (len(c), c))
    try:
        with time_guard(True, 5.0):
            found = sub.complexes(
                st, candidates=ordered, parallel=False, progress=False
            )
            positive_complexes = [
                r for c in found if (r := serialize_complex(c)) is not None
            ]
    except (CaseTimeout, UnresolvedTie) as exc:
        return {
            "complex_status": "unresolved_timeout"
            if isinstance(exc, CaseTimeout)
            else "unresolved_state_tie",
            "complexes": None,
            "maximal_candidate_complex": None,
        }
    positive_complexes.sort(key=lambda c: (-c["phi"], c["units"]))
    return {
        "complex_status": "restricted",
        "complex_candidate_count": len(ordered),
        "complexes": positive_complexes,
        "maximal_candidate_complex": positive_complexes[0]
        if positive_complexes
        else {"units": [], "phi": 0.0},
    }


def positive(r: dict[str, Any]) -> bool:
    return r["phi_s"] is not None and r["phi_s"] > PHI_TOL


def identity(r: dict[str, Any]) -> dict[str, Any]:
    return {k: r[k] for k in ("n", "regime", "state_label", "formalism")}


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


def evaluate(
    sub: pyphi.Substrate,
    s: dict[str, Any],
    label: str,
    d: int,
    st: tuple[int, ...],
    formalism: str,
) -> dict[str, Any]:
    n = s["n"]
    solver = "EXACT" if n <= 8 else "UPPER_BOUND"
    with pyphi.config.override(PRESETS[formalism], mip_search=solver):
        pyphi.config.parallel = False
        with escalation_monitor(n) as counts:
            whole = evaluate_sia(sub, st)
            edges = s["directed_edges_excluding_self"]
            phi = whole["phi_s"]
            score = whole["partition_score"]
            row: dict[str, Any] = {
                "n": n,
                "regime": s["regime"],
                "d": d,
                "state_label": label,
                "state": list(st),
                "formalism": formalism,
                "mip_search": solver,
                "relation_computation": str(
                    getattr(
                        pyphi.config.relation_computation,
                        "name",
                        pyphi.config.relation_computation,
                    )
                ).upper(),
                **whole,
                "directed_edges_excluding_self": edges,
                "phi_s_per_edge": round(phi / edges, 10) + 0.0
                if phi is not None and edges
                else None,
                "partition_score_per_edge": round(score / edges, 12) + 0.0
                if score is not None and edges
                else None,
                "state_in_parity_image": in_parity_image(s["parents"], st),
                "modal_next_state": [sum(st[p] for p in ps) % 2 for ps in s["parents"]],
            }
            groups = [(f"commons_{i}", c) for i, c in enumerate(s["commons"])]
            if n <= 8:
                groups.extend(
                    [
                        ("regulator", [0]),
                        ("users", list(range(1, n))),
                        ("dissenter_singleton", [1]),
                    ]
                )
            else:
                groups.extend([("regulator", [0]), ("dissenter_singleton", [1])])
            subsets = []
            for name, units in groups:
                rec = evaluate_sia(sub, st, units)
                subsets.append(
                    {
                        "candidate": name,
                        "units": units,
                        **{
                            k: v
                            for k, v in rec.items()
                            if k
                            in (
                                "status",
                                "phi_s",
                                "partition_score",
                                "specified_state_certified",
                                "tie_candidate_phi_values",
                                "tie_candidate_partition_scores",
                            )
                        },
                    }
                )
            row["subsystems"] = subsets
            if n <= 8:
                row.update(compute_complexes(sub, s, st))
            else:
                row.update(
                    {
                        "complex_status": "not_evaluated",
                        "complexes": None,
                        "maximal_candidate_complex": None,
                    }
                )
            row["state_tie_escalations"] = counts["calls"]
    return row


def run() -> dict[str, Any]:
    installed = provenance_commit()
    if installed is not None and installed not in (PYPHI_COMMIT, "4abcfc99e42f031baabc8cd5a02ba70f744b9402", "00b5adaf4f7520ea19333448cc9076f7f73bf366"):
        raise RuntimeError(f"Expected PyPhi commit {PYPHI_COMMIT} or 4abcfc99e42f031baabc8cd5a02ba70f744b9402 or 00b5adaf4f7520ea19333448cc9076f7f73bf366, found {installed}")
    structures = [model(n, regime) for n in NS for regime in REGIMES]
    rows: list[dict[str, Any]] = []
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for s in structures:
            pyphi.cache.clear_all()
            sub = build_substrate(s)
            for formalism in PRESETS:
                for label, d, st in states_for(s["n"]):
                    rows.append(evaluate(sub, s, label, d, st, formalism))
                pyphi.cache.clear_all()
            gc.collect()
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in ws})

    summary = []
    for n in NS:
        for formalism in PRESETS:
            for regime in REGIMES:
                group = [
                    r
                    for r in rows
                    if r["n"] == n
                    and r["formalism"] == formalism
                    and r["regime"] == regime
                ]
                dissent = [r for r in group if r["d"] > 0]
                summary.append(
                    {
                        "n": n,
                        "formalism": formalism,
                        "regime": regime,
                        "directed_edges_excluding_self": group[0][
                            "directed_edges_excluding_self"
                        ],
                        "states": {
                            r["state_label"]: {
                                k: r[k]
                                for k in (
                                    "status",
                                    "phi_s",
                                    "partition_score",
                                    "phi_s_per_edge",
                                )
                            }
                            for r in group
                        },
                        "dissent_states": len(dissent),
                        "dissent_whole_system_positive": sum(
                            positive(r) for r in dissent
                        ),
                        "dissent_whole_system_zero": sum(
                            r["phi_s"] is not None and not positive(r) for r in dissent
                        ),
                        "dissent_whole_system_unresolved": sum(
                            r["phi_s"] is None for r in dissent
                        ),
                        "dissent_states_with_positive_local_commons": sum(
                            any(
                                positive(g)
                                for g in r["subsystems"]
                                if g["candidate"].startswith("commons_")
                            )
                            for r in dissent
                        ),
                    }
                )

    idx = {(r["n"], r["regime"], r["state_label"], r["formalism"]): r for r in rows}
    disagreements = []
    for r in rows:
        if r["formalism"] == "IIT_4_0_2026":
            other = idx[(r["n"], r["regime"], r["state_label"], "IIT_4_0_2023")]
            if (
                r["phi_s"] is not None
                and other["phi_s"] is not None
                and positive(r) != positive(other)
            ):
                disagreements.append(identity(r))
    connected = {(s["n"], s["regime"]) for s in structures if s["strongly_connected"]}
    image_checks = [
        r
        for r in rows
        if r["status"] == "computed" and (r["n"], r["regime"]) in connected
    ]
    relation = pyphi.config.relation_computation
    return {
        "study": "pyphi2_ostrom_polycentric_commons_governance",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": installed or PYPHI_COMMIT,
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "formalisms": {f"n{n}": list(PRESETS) for n in NS},
        "mip_search": {f"n{n}": "EXACT" if n <= 8 else "UPPER_BOUND" for n in NS},
        "relation_computation": str(getattr(relation, "name", relation)).upper(),
        "epsilon": EPS,
        "regimes": list(REGIMES),
        "edge_definition": "directed connections between distinct units; self-loops excluded",
        "state_coverage": "four selected states at each size; not the full state space",
        "complex_scope": "n = 8 only; restricted to whole system, local commons, adjacent pairs of commons, users excluding unit 0, and singletons; larger systems report direct subsystem values",
        "headlines": {
            "n_evaluations": len(rows),
            "computed": sum(r["status"] == "computed" for r in rows),
            "positive": sum(positive(r) for r in rows),
            "unresolved": [identity(r) for r in rows if r["status"] != "computed"],
            "unresolved_subsystems": sum(
                g["status"] != "computed" for r in rows for g in r["subsystems"]
            ),
            "unresolved_complexes": [
                identity(r)
                for r in rows
                if r["complex_status"] not in ("restricted", "not_evaluated")
            ],
            "n_subsystem_evaluations": sum(len(r["subsystems"]) for r in rows),
            "formalism_positive_zero_disagreements": disagreements,
            "connected_parity_image_check": {
                "checked": len(image_checks),
                "mismatches": [
                    identity(r)
                    for r in image_checks
                    if positive(r) != r["state_in_parity_image"]
                ],
            },
            "comparison": summary,
        },
        "structure": structures,
        "rows": rows,
        "warnings": warning_messages,
    }


def main() -> int:
    start = time.perf_counter()
    res = run()
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "results" / "summary.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Wrote {out} in {time.perf_counter() - start:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
