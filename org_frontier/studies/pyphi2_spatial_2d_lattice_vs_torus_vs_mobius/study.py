#!/usr/bin/env python3
"""Parallel Wave 11B Study: Spatial 2D lattices, tori, and Möbius heterarchies.

Five architectures x two mechanisms x three states on 2x3 and 3x3 grids (EXACT)
and a 4x4 grid (UPPER_BOUND), under IIT_4_0_2026 and IIT_4_0_2023.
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
    os.environ.setdefault(_var, "1")

import numpy as np
import pyphi
from pyphi.formalism import iit4

pyphi.config.progress_bars = False
pyphi.config.parallel = False

GRIDS = {6: (2, 3), 9: (3, 3), 16: (4, 4)}
NS = tuple(GRIDS)
EPS = 0.05
PHI_TOL = 1e-9
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
ARCHITECTURES = (
    "open_2d_grid",
    "periodic_2d_torus",
    "grid_with_one_way_capital",
    "twisted_2d_mobius_torus",
    "1d_mobius_benchmark",
)
MECHANISMS = ("deliberative_parity", "conformist_majority")
STATES = ("consensus", "corner_dissent", "interior_dissent")
PRESETS = {"IIT_4_0_2026": pyphi.iit4_2026, "IIT_4_0_2023": pyphi.iit4_2023}


def parents_for(n: int, arch: str, directed: bool = False) -> list[list[int]]:
    if n not in NS or arch not in ARCHITECTURES:
        raise ValueError((n, arch))
    rows, cols = GRIDS[n]

    def idx(r: int, c: int) -> int:
        return r * cols + c

    if arch == "1d_mobius_benchmark":
        parents = [[u, (u + 1) % n, (u + n // 2) % n] for u in range(n)]
    else:
        parents = []
        for u in range(n):
            r, c = divmod(u, cols)
            ps = [u]
            if directed:
                # Downward neighbor, with vertical wrap on periodic surfaces.
                if r + 1 < rows or arch in (
                    "periodic_2d_torus",
                    "twisted_2d_mobius_torus",
                ):
                    ps.append(idx((r + 1) % rows, c))
                if c + 1 < cols:
                    ps.append(idx(r, c + 1))
                elif arch == "periodic_2d_torus":
                    ps.append(idx(r, 0))
                elif arch == "twisted_2d_mobius_torus":
                    ps.append(idx(rows - 1 - r, 0))
            else:
                if arch in ("open_2d_grid", "grid_with_one_way_capital"):
                    for rr, cc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                        if 0 <= rr < rows and 0 <= cc < cols:
                            ps.append(idx(rr, cc))
                else:
                    ps.extend([idx((r + 1) % rows, c), idx((r - 1) % rows, c)])
                    for cc in (c + 1, c - 1):
                        rr = r
                        if arch == "twisted_2d_mobius_torus" and (cc < 0 or cc >= cols):
                            rr = rows - 1 - r
                        ps.append(idx(rr, cc % cols))
            parents.append(ps)
        if arch == "grid_with_one_way_capital":
            parents[0] = [0]
    parents = [sorted(set(ps)) for ps in parents]
    assert all(
        u in ps and len(ps) <= (3 if directed else 5) for u, ps in enumerate(parents)
    )
    return parents


def state_for(n: int, label: str) -> tuple[int, ...]:
    rows, cols = GRIDS[n]
    st = [1] * n
    if label == "corner_dissent":
        st[0] = 0
    elif label == "interior_dissent":
        st[(rows // 2) * cols + cols // 2] = 0
    elif label != "consensus":
        raise ValueError(label)
    return tuple(st)


def next_bit(u: int, ps: list[int], x: tuple[int, ...], mechanism: str) -> int:
    votes = sum(x)
    if mechanism == "deliberative_parity":
        return votes % 2
    if mechanism == "conformist_majority":
        if 2 * votes == len(ps):
            return x[ps.index(u)]
        return int(2 * votes > len(ps))
    raise ValueError(mechanism)


def build_substrate(parents: list[list[int]], mechanism: str) -> pyphi.Substrate:
    factors = []
    for u, ps in enumerate(parents):
        shape = (2,) * len(ps)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for x in np.ndindex(shape):
            bit = next_bit(u, ps, x, mechanism)
            p1 = 1.0 - EPS if bit else EPS
            arr[x] = (1.0 - p1, p1)
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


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


def undirected_bipartite(parents: list[list[int]]) -> bool:
    n = len(parents)
    adj: list[set[int]] = [set() for _ in range(n)]
    for u, ps in enumerate(parents):
        for p in ps:
            if p != u:
                adj[u].add(p)
                adj[p].add(u)
    color: dict[int, int] = {}
    for start in range(n):
        if start in color:
            continue
        color[start] = 0
        stack = [start]
        while stack:
            u = stack.pop()
            for v in sorted(adj[u]):
                if v not in color:
                    color[v] = 1 - color[u]
                    stack.append(v)
                elif color[v] == color[u]:
                    return False
    return True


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
        if n <= 9:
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
        "pre_escalation_partition_scores": sorted(
            {
                c["partition_score"]
                for c in candidates
                if c["partition_score"] is not None
            }
        ),
        "pre_escalation_candidates": candidates,
    }


def structural_record(n: int, arch: str, directed: bool = False) -> dict[str, Any]:
    parents = parents_for(n, arch, directed)
    comps = sccs(parents)
    rank = gf2_rank(parents)
    out = [sum(u in ps for v, ps in enumerate(parents) if v != u) for u in range(n)]
    reciprocal = all((u in parents[p]) for u, ps in enumerate(parents) for p in ps)
    return {
        "n": n,
        "grid": list(GRIDS[n]),
        "architecture": arch,
        "variant": "directed_3parent" if directed else "von_neumann",
        "parents": parents,
        "fan_in_by_unit": [len(ps) for ps in parents],
        "fan_out_excluding_self_by_unit": out,
        "directed_edges_excluding_self": sum(len(ps) - 1 for ps in parents),
        "self_loops": sum(u in ps for u, ps in enumerate(parents)),
        "reciprocal": reciprocal,
        "strongly_connected": len(comps) == 1,
        "strongly_connected_components": comps,
        "bipartite_excluding_self_loops": undirected_bipartite(parents),
        "parity_gf2_rank": rank,
        "parity_gf2_nullity": n - rank,
    }


_clears = 0


def clear_cache() -> None:
    global _clears
    pyphi.cache.clear_all()
    _clears += 1
    if _clears % 10 == 0:
        gc.collect()


def serialize_complex(c: Any) -> dict[str, Any] | None:
    if c is None:
        return None
    phi = round(float(c.phi), 8) + 0.0
    units = sorted(int(v) for v in c.unit_indices)
    if phi <= PHI_TOL or not units:
        return None
    return {"units": units, "phi": phi}


def complex_record(sub: pyphi.Substrate, n: int, st: tuple[int, ...]) -> dict[str, Any]:
    with case_guard(n, 10.0):
        try:
            mc = serialize_complex(
                sub.maximal_complex(st, parallel=False, progress=False)
            )
            comps = [
                serialize_complex(c)
                for c in sub.complexes(st, parallel=False, progress=False)
            ]
        except (CaseTimeout, UnresolvedTie):
            return {
                "complex_status": "unresolved",
                "maximal_complex_units": None,
                "maximal_complex_phi": None,
                "maximal_complex_size": None,
                "complexes": None,
            }
    positive = [c for c in comps if c is not None]
    positive.sort(key=lambda c: (-c["phi"], c["units"]))
    units = mc["units"] if mc else []
    return {
        "complex_status": "computed",
        "maximal_complex_units": units,
        "maximal_complex_phi": mc["phi"] if mc else 0.0,
        "maximal_complex_size": len(units),
        "complexes": positive,
    }


def evaluate(
    n: int,
    arch: str,
    mechanism: str,
    label: str,
    formalism: str = "IIT_4_0_2026",
    complexes: bool = False,
    directed: bool = False,
) -> dict[str, Any]:
    solver = "EXACT" if n in (6, 9) else "UPPER_BOUND"
    parents = parents_for(n, arch, directed)
    st = state_for(n, label)
    nxt = [
        next_bit(u, ps, tuple(st[p] for p in ps), mechanism)
        for u, ps in enumerate(parents)
    ]
    row: dict[str, Any] = {
        "n": n,
        "architecture": arch,
        "variant": "directed_3parent" if directed else "von_neumann",
        "mechanism": mechanism,
        "state_label": label,
        "state": list(st),
        "solver": solver,
        "mip_search": solver,
        "formalism": formalism,
        "modal_next_state": nxt,
    }
    clear_cache()
    sub = build_substrate(parents, mechanism)
    with pyphi.config.override(PRESETS[formalism], mip_search=solver):
        pyphi.config.parallel = False
        with case_guard(n, 6.0) as counts:
            try:
                sia = sub.sia(st)
            except UnresolvedTie as exc:
                row.update(unresolved_record("unresolved_state_tie", exc.candidates))
            except CaseTimeout:
                row.update(unresolved_record("unresolved_timeout", []))
            else:
                row["status"] = "computed"
                row.update(sia_record(sia))
            row["state_tie_escalations"] = counts["calls"]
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


def in_parity_image(parents: list[list[int]], st: tuple[int, ...]) -> bool:
    basis: dict[int, int] = {}
    for u, ps in enumerate(parents):
        v = sum(1 << p for p in ps)
        if st[u]:
            v |= 1 << len(parents)
        while v & ((1 << len(parents)) - 1):
            pivot = (v & ((1 << len(parents)) - 1)).bit_length() - 1
            if pivot in basis:
                v ^= basis[pivot]
            else:
                basis[pivot] = v
                break
        else:
            if v:
                return False
    return True


def positive(r: dict[str, Any]) -> bool:
    return r["phi_s"] is not None and r["phi_s"] > PHI_TOL


def key_of(r: dict[str, Any]) -> tuple:
    return (r["n"], r["architecture"], r["mechanism"], r["state_label"])


def identity(r: dict[str, Any]) -> dict[str, Any]:
    return {
        k: r[k]
        for k in (
            "n",
            "architecture",
            "variant",
            "mechanism",
            "state_label",
            "formalism",
            "status",
        )
    }


def center_capital_control(
    n: int, mechanism: str, label: str, formalism: str
) -> dict[str, Any]:
    """Open grid with the capital moved to the selected center cell."""
    rows, cols = GRIDS[n]
    center = (rows // 2) * cols + cols // 2
    parents = parents_for(n, "open_2d_grid")
    parents[center] = [center]
    solver = "EXACT" if n in (6, 9) else "UPPER_BOUND"
    st = state_for(n, label)
    row: dict[str, Any] = {
        "n": n,
        "architecture": "grid_with_one_way_center_capital",
        "variant": "von_neumann",
        "capital_unit": center,
        "parents": parents,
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
        with case_guard(n, 6.0) as counts:
            try:
                sia = sub.sia(st)
            except UnresolvedTie as exc:
                row.update(unresolved_record("unresolved_state_tie", exc.candidates))
            except CaseTimeout:
                row.update(unresolved_record("unresolved_timeout", []))
            else:
                row["status"] = "computed"
                row.update(sia_record(sia))
            row["state_tie_escalations"] = counts["calls"]
        if n == 6 and formalism == "IIT_4_0_2026":
            row.update(complex_record(sub, n, st))
    clear_cache()
    return row


def run() -> dict[str, Any]:
    installed = provenance_commit()
    if installed is not None and installed not in (PYPHI_COMMIT, "4abcfc99e42f031baabc8cd5a02ba70f744b9402", "00b5adaf4f7520ea19333448cc9076f7f73bf366"):
        raise RuntimeError(f"Expected PyPhi commit {PYPHI_COMMIT} or 4abcfc99e42f031baabc8cd5a02ba70f744b9402 or 00b5adaf4f7520ea19333448cc9076f7f73bf366, found {installed}")

    structures = [structural_record(n, a) for n in NS for a in ARCHITECTURES]
    directed_structures = [
        structural_record(n, a, True) for n in NS for a in ARCHITECTURES[:4]
    ]
    for n in NS:
        for a in ("open_2d_grid", "periodic_2d_torus", "twisted_2d_mobius_torus"):
            p = parents_for(n, a)
            assert all(u in p[q] for u, ps in enumerate(p) for q in ps)
        p = parents_for(n, "periodic_2d_torus")
        q = parents_for(n, "twisted_2d_mobius_torus")
        assert list(map(len, p)) == list(map(len, q))
        for a in ARCHITECTURES:
            ps = parents_for(n, a)
            sub = build_substrate(ps, "deliberative_parity")
            declared = np.zeros((n, n), dtype=int)
            for u, sources in enumerate(ps):
                for source in sources:
                    declared[source, u] = 1
            assert np.array_equal(np.asarray(sub.cm, dtype=int), declared)
        clear_cache()

    primary: list[dict[str, Any]] = []
    comparison: list[dict[str, Any]] = []
    directed: list[dict[str, Any]] = []
    central: list[dict[str, Any]] = []
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for formalism, dest in (
            ("IIT_4_0_2026", primary),
            ("IIT_4_0_2023", comparison),
        ):
            for n in NS:
                for mechanism in MECHANISMS:
                    for a in ARCHITECTURES:
                        for label in STATES:
                            row = evaluate(
                                n,
                                a,
                                mechanism,
                                label,
                                formalism=formalism,
                                complexes=(n == 6 and formalism == "IIT_4_0_2026"),
                            )
                            if mechanism == "deliberative_parity":
                                row["state_in_parity_image"] = in_parity_image(
                                    parents_for(n, a), state_for(n, label)
                                )
                            dest.append(row)
            for n in NS:
                for mechanism in MECHANISMS:
                    for a in ARCHITECTURES[:4]:
                        for label in STATES:
                            row = evaluate(
                                n,
                                a,
                                mechanism,
                                label,
                                formalism=formalism,
                                directed=True,
                            )
                            if mechanism == "deliberative_parity":
                                row["state_in_parity_image"] = in_parity_image(
                                    parents_for(n, a, True), state_for(n, label)
                                )
                            directed.append(row)
                    for label in STATES:
                        central.append(
                            center_capital_control(n, mechanism, label, formalism)
                        )
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in ws})

    index = {key_of(r): r for r in primary}
    old = {key_of(r): r for r in comparison}
    assert len(primary) == len(comparison) == 90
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
                        a: source[(n, a, mechanism, label)][field]
                        for a in ARCHITECTURES
                    }

    shocks = []
    for formalism, data in (("IIT_4_0_2026", primary), ("IIT_4_0_2023", comparison)):
        idx = {key_of(r): r for r in data}
        for n in NS:
            for mechanism in MECHANISMS:
                for a in ARCHITECTURES:
                    c, corner, interior = [
                        idx[(n, a, mechanism, label)] for label in STATES
                    ]
                    shocks.append(
                        {
                            "n": n,
                            "architecture": a,
                            "mechanism": mechanism,
                            "formalism": formalism,
                            "consensus_phi_s": c["phi_s"],
                            "corner_dissent_phi_s": corner["phi_s"],
                            "interior_dissent_phi_s": interior["phi_s"],
                            "corner_dissent_positive": None
                            if corner["phi_s"] is None
                            else positive(corner),
                            "interior_dissent_positive": None
                            if interior["phi_s"] is None
                            else positive(interior),
                            "corner_interior_phi_equal": (
                                None
                                if corner["phi_s"] is None or interior["phi_s"] is None
                                else abs(corner["phi_s"] - interior["phi_s"]) <= PHI_TOL
                            ),
                        }
                    )

    disagreements = []
    for r in primary:
        other = old[key_of(r)]
        if r["phi_s"] is not None and other["phi_s"] is not None:
            if positive(r) != positive(other):
                disagreements.append(
                    {
                        **{
                            k: r[k]
                            for k in ("n", "architecture", "mechanism", "state_label")
                        },
                        "phi_s_2026": r["phi_s"],
                        "phi_s_2023": other["phi_s"],
                    }
                )

    image_checks = [
        r
        for r in primary
        if r["mechanism"] == "deliberative_parity" and r["status"] == "computed"
    ]
    connected = {
        (x["n"], x["architecture"]) for x in structures if x["strongly_connected"]
    }
    connected_checks = [
        r for r in image_checks if (r["n"], r["architecture"]) in connected
    ]
    mismatches = [
        identity(r)
        for r in connected_checks
        if positive(r) != r["state_in_parity_image"]
    ]
    reducible_mismatches = [
        identity(r)
        for r in image_checks
        if (r["n"], r["architecture"]) not in connected
        and positive(r) != r["state_in_parity_image"]
    ]
    all_rows = primary + comparison + directed + central
    large = [r for r in all_rows if r["solver"] == "UPPER_BOUND"]
    relation = pyphi.config.relation_computation
    return {
        "study": "pyphi2_spatial_2d_lattice_vs_torus_vs_mobius",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": installed or PYPHI_COMMIT,
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "mip_search": {f"n{n}": "EXACT" if n in (6, 9) else "UPPER_BOUND" for n in NS},
        "relation_computation": str(getattr(relation, "name", relation)).upper(),
        "epsilon": EPS,
        "grids": {f"n{n}": {"rows": GRIDS[n][0], "columns": GRIDS[n][1]} for n in NS},
        "indexing": "unit = row * columns + column; zero-based",
        "architectures": list(ARCHITECTURES),
        "mechanisms": {
            "deliberative_parity": "XOR of all distinct parent states, including self",
            "conformist_majority": "strict majority of all distinct parent states, including self; ties keep own state",
        },
        "states": {
            "consensus": "all units 1",
            "corner_dissent": "unit (0, 0) is 0; all other units are 1",
            "interior_dissent": "unit (rows // 2, columns // 2) is 0; all other units are 1",
        },
        "state_coverage": "three selected states at each size; not the full state space",
        "capital_unit": 0,
        "complex_scope": "n = 6, IIT_4_0_2026, all primary conditions and center-capital controls",
        "headlines": {
            "n_evaluations": len(primary),
            "n_comparison_2023_evaluations": len(comparison),
            "n_directed_control_evaluations": len(directed),
            "n_center_capital_control_evaluations": len(central),
            "positive_primary": sum(positive(r) for r in primary),
            "n_upper_bound_evaluations": len(large),
            "upper_bound_completed": sum(r["status"] == "computed" for r in large),
            "upper_bound_certified_or_exhaustive": sum(
                r["status"] == "computed" and r["certified_or_exhaustive"]
                for r in large
            ),
            "n_maximal_complex_evaluations": sum(
                r.get("complex_status") is not None for r in all_rows
            ),
            "unresolved": [identity(r) for r in all_rows if r["status"] != "computed"],
            "unresolved_complexes": [
                identity(r)
                for r in all_rows
                if r.get("complex_status", "computed") != "computed"
            ],
            "formalism_positive_zero_disagreements": disagreements,
            "primary_2026_parity_image_check": {
                "checked_strongly_connected": len(connected_checks),
                "mismatches": mismatches,
                "checked_reducible": len(image_checks) - len(connected_checks),
                "reducible_in_image_with_zero_phi": reducible_mismatches,
            },
            **tables,
            "shock_changes": shocks,
            "warnings": warning_messages,
        },
        "architecture_structure": structures,
        "directed_control_structure": directed_structures,
        "rows": primary,
        "comparison_2023_rows": comparison,
        "directed_control_rows": directed,
        "center_capital_control_rows": central,
    }


def main() -> int:
    t0 = time.perf_counter()
    res = run()
    out_path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parent / "results" / "summary.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(res, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )
    print(f"Wrote {out_path} in {time.perf_counter() - t0:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
