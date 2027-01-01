#!/usr/bin/env python3
"""Parallel Wave 7B Study: Institutional Memory and Delayed Feedback.

Compares a memoryless Mobius decision ring with write-only compliance logs,
closed-loop self-memory, and cross-peer institutional memory under IIT_4_0_2026.
Each memory register m + j stores the previous state of active unit idx_j, so a
decision that reads the register depends on a state two transitions earlier.

Primary placement: idx_j = j. closed_loop_delayed_feedback lets unit idx_j read
its own register; cross_peer_institutional_memory lets unit (idx_j + m//2) % m
read that register. In both feedback regimes the register replaces the reader's
antipodal current-peer parent.

Controls: IIT_4_0_2023 whole-system sia() at m = 4, and evenly spaced registers
idx_j = j * (m // r) for the two feedback regimes at m = 4, r = 2, under
deliberative parity.
"""

from __future__ import annotations

import gc
import json
import os
import sys
import time
import warnings
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_var, "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False
pyphi.config.parallel = False

EPS: float = 0.05
SCALES: tuple[tuple[int, tuple[int, ...]], ...] = ((4, (0, 1, 2, 4)), (8, (0, 1, 2, 4, 8)))
REGIMES: tuple[str, ...] = (
    "write_only_audit_log",
    "closed_loop_delayed_feedback",
    "cross_peer_institutional_memory",
)
MECHANISMS: tuple[str, ...] = ("deliberative_parity", "conformist_majority")
PHI_TOL: float = 1e-9
PYPHI_COMMIT: str = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"


def register_sources(m: int, r: int, placement: str = "contiguous") -> list[int]:
    """Nested recording sites; unit 0 is always recorded first."""
    if placement == "contiguous":
        return list(range(r))
    if placement == "spaced":
        return [j * (m // r) for j in range(r)]
    raise ValueError(placement)


def wiring(
    m: int, r: int, regime: str, placement: str = "contiguous"
) -> tuple[list[list[int]], list[int], list[int]]:
    h = m // 2
    parents = [[u, (u + 1) % m, (u + h) % m] for u in range(m)]
    sources = register_sources(m, r, placement)
    readers: list[int] = []
    for j, idx in enumerate(sources):
        parents.append([idx])
        reg = m + j
        if regime == "write_only_audit_log":
            continue
        if regime == "closed_loop_delayed_feedback":
            reader = idx
        elif regime == "cross_peer_institutional_memory":
            reader = (idx + h) % m
        else:
            raise ValueError(regime)
        parents[reader][2] = reg
        readers.append(reader)
    return parents, sources, readers


def build_substrate(m: int, parents: list[list[int]], mechanism: str) -> pyphi.Substrate:
    factors: list[np.ndarray] = []
    for u, pars in enumerate(parents):
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for x in np.ndindex(shape):
            if u >= m:
                bit = x[0]
            elif mechanism == "deliberative_parity":
                bit = sum(x) % 2
            elif mechanism == "conformist_majority":
                bit = 1 if 2 * sum(x) > len(pars) else 0
            else:
                raise ValueError(mechanism)
            p1 = (1.0 - EPS) if bit else EPS
            arr[x + (0,)] = 1.0 - p1
            arr[x + (1,)] = p1
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def is_strongly_connected(parents: list[list[int]]) -> bool:
    n = len(parents)
    for start in range(n):
        seen = {start}
        stack = [start]
        while stack:
            u = stack.pop()
            for p in parents[u]:
                if p not in seen:
                    seen.add(p)
                    stack.append(p)
        if len(seen) != n:
            return False
    return True


def state_for(n: int, d: int) -> tuple[int, ...]:
    st = [1] * n
    if d == 1:
        st[0] = 0
    return tuple(st)


def solver_for(m: int, n: int) -> str:
    return "EXACT" if m == 4 or n <= 8 else "UPPER_BOUND"


def sia_record(sia: Any) -> dict[str, Any]:
    part = sia.partition
    ps = sia.partition_score
    try:
        cut = int(part.num_connections_cut())
    except Exception:  # reducible systems have no cut
        cut = None
    parts = None if ps is None else getattr(part, "num_parts", None)
    cert = getattr(sia, "specified_state_certified", None)
    return {
        "phi_s": round(float(sia.phi), 8) + 0.0,
        "partition_score": None if ps is None else round(float(ps), 10),
        "null_partition": ps is None,
        "cut_connections": cut,
        "partition_parts": None if parts is None else int(parts),
        "specified_state_certified": cert,
        "certified_or_exhaustive": cert is not False,
        "specified_state_tie": getattr(sia, "state_tie", None) is not None,
        "null_reasons": [getattr(x, "name", str(x)) for x in (sia.reasons or [])],
    }


_cleared = 0


def clear_cache() -> None:
    global _cleared
    pyphi.cache.clear_all()
    _cleared += 1
    if _cleared % 10 == 0:
        gc.collect()


def evaluate(
    m: int,
    r: int,
    regime: str,
    mechanism: str,
    d: int,
    formalism: str = "IIT_4_0_2026",
    placement: str = "contiguous",
) -> dict[str, Any]:
    n = m + r
    parents, sources, readers = wiring(m, r, regime, placement)
    solver = solver_for(m, n)
    st = state_for(n, d)
    sub = build_substrate(m, parents, mechanism)
    primary = formalism == "IIT_4_0_2026" and placement == "contiguous"
    with_complex = primary and m == 4 and n <= 6
    row: dict[str, Any] = {
        "m": m,
        "r": r,
        "n": n,
        "solver": solver,
        "regime": regime,
        "mechanism": mechanism,
        "state_label": f"d{d}",
        "state": list(st),
        "recorded_units": sources,
        "memory_reader_units": readers,
        "n_edges": sum(len(p) for p in parents),
        "strongly_connected": is_strongly_connected(parents),
        "parents": parents,
        "formalism": formalism,
        "placement": placement,
    }
    preset = pyphi.iit4_2026 if formalism == "IIT_4_0_2026" else pyphi.iit4_2023
    with pyphi.config.override(preset, mip_search=solver):
        pyphi.config.parallel = False
        sia = sub.sia(st)
        row.update(sia_record(sia))
        pre = getattr(sia, "pre_specificity_phi", None)
        row["pre_specificity_phi"] = None if pre is None else round(float(pre), 8)
        if with_complex:
            mc = sub.maximal_complex(st)
            units = sorted(int(x) for x in mc.unit_indices) if mc is not None else []
            phi = round(float(mc.phi), 8) + 0.0 if mc is not None else 0.0
            if phi <= PHI_TOL:
                units, phi = [], 0.0
            row.update({
                "maximal_complex_units": units,
                "maximal_complex_size": len(units),
                "maximal_complex_phi": phi,
                "maximal_complex_active_units": [u for u in units if u < m],
                "maximal_complex_memory_units": [u for u in units if u >= m],
            })
            all_c = [
                {"units": sorted(int(x) for x in c.unit_indices), "phi": round(float(c.phi), 8)}
                for c in sub.complexes(st)
                if float(c.phi) > PHI_TOL
            ]
            all_c.sort(key=lambda c: (-c["phi"], c["units"]))
            row["complexes"] = all_c
            row["memory_in_any_complex"] = any(u >= m for c in all_c for u in c["units"])
    return row


def conditions(mechanisms: tuple[str, ...] = MECHANISMS):
    for m, rs in SCALES:
        for r in rs:
            regimes = ("memoryless_baseline",) if r == 0 else REGIMES
            for mech in mechanisms:
                for regime in regimes:
                    for d in (0, 1):
                        yield m, r, regime, mech, d


def summarize(rows: list[dict[str, Any]]) -> dict[str, Any]:
    tables: dict[str, Any] = {}
    for row in rows:
        key = f"m{row['m']}_{row['mechanism']}_{row['state_label']}"
        tables.setdefault(key, {}).setdefault(row["regime"], {})[f"r{row['r']}"] = {
            "n": row["n"],
            "solver": row["solver"],
            "phi_s": row["phi_s"],
            "partition_score": row["partition_score"],
        }
    return tables


def run() -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    comparison: list[dict[str, Any]] = []
    placement_rows: list[dict[str, Any]] = []
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")

        def run_one(cnd: tuple[Any, ...], **kw: Any) -> dict[str, Any]:
            row = evaluate(*cnd, **kw)
            clear_cache()
            return row

        for cnd in conditions():
            m, r, regime, mech, d = cnd
            rows.append(run_one(cnd))
            if m == 4:
                comparison.append(run_one(cnd, formalism="IIT_4_0_2023"))
            if m == 4 and mech == "deliberative_parity" and regime != "write_only_audit_log" and r >= 2 and r < m:
                placement_rows.append(run_one(cnd, placement="spaced"))
        caught = sorted({f"{w.category.__name__}: {w.message}" for w in ws})

    def key(x: dict[str, Any]) -> tuple[Any, ...]:
        return (x["m"], x["r"], x["regime"], x["mechanism"], x["state_label"])

    lookup = {key(x): x for x in rows}
    core_diffs: list[float] = []
    for row in rows:
        if row["regime"] == "write_only_audit_log":
            b = lookup[(row["m"], 0, "memoryless_baseline", row["mechanism"], row["state_label"])]
            assert row["parents"][: row["m"]] == b["parents"]
            if row["mechanism"] == "deliberative_parity" and "maximal_complex_phi" in row:
                core_diffs.append(abs(row["maximal_complex_phi"] - b["maximal_complex_phi"]))

    checks: dict[str, Any] = {}
    for mech in MECHANISMS:
        for regime in REGIMES:
            sub = [x for x in rows if x["mechanism"] == mech and x["regime"] == regime]
            comps = [x for x in sub if "maximal_complex_units" in x]
            checks[f"{mech}__{regime}"] = {
                "evaluations": len(sub),
                "positive_phi_s": sum(x["phi_s"] > PHI_TOL for x in sub),
                "no_strong_connectivity": sum("NO_STRONG_CONNECTIVITY" in x["null_reasons"] for x in sub),
                "complex_evaluations": len(comps),
                "unified_maximal_complexes": sum(
                    x["maximal_complex_units"] == list(range(x["n"])) for x in comps
                ),
                "maximal_complexes_containing_memory": sum(
                    bool(x["maximal_complex_memory_units"]) for x in comps
                ),
                "any_complex_containing_memory": sum(x["memory_in_any_complex"] for x in comps),
            }

    state_changes = []
    for x in rows:
        if x["mechanism"] == "deliberative_parity" and x["state_label"] == "d0":
            y = lookup[(x["m"], x["r"], x["regime"], x["mechanism"], "d1")]
            if abs(x["phi_s"] - y["phi_s"]) > PHI_TOL or x["partition_score"] != y["partition_score"]:
                state_changes.append({
                    "m": x["m"], "r": x["r"], "regime": x["regime"],
                    "d0_phi_s": x["phi_s"], "d1_phi_s": y["phi_s"],
                    "d0_partition_score": x["partition_score"],
                    "d1_partition_score": y["partition_score"],
                })

    placement_changes = []
    for p in placement_rows:
        a = lookup[key(p)]
        if abs(a["phi_s"] - p["phi_s"]) > PHI_TOL:
            placement_changes.append({
                "m": p["m"], "r": p["r"], "regime": p["regime"], "state_label": p["state_label"],
                "contiguous_phi_s": a["phi_s"], "spaced_phi_s": p["phi_s"],
            })

    all_rows = rows + comparison + placement_rows
    large = [x for x in rows if x["solver"] == "UPPER_BOUND"]
    headlines = {
        "n_evaluations": len(rows),
        "n_comparison_2023_evaluations": len(comparison),
        "n_placement_control_evaluations": len(placement_rows),
        "n_upper_bound_evaluations": len(large),
        "upper_bound_certified_or_exhaustive": sum(x["certified_or_exhaustive"] for x in large),
        "all_certified_or_exhaustive": all(x["certified_or_exhaustive"] for x in all_rows),
        "specified_state_certified_values": sorted({str(x["specified_state_certified"]) for x in rows}),
        "n_specified_state_ties": sum(x["specified_state_tie"] for x in rows),
        "n_upper_bound_specified_state_ties": sum(x["specified_state_tie"] for x in large),
        "write_only_parity_core_complex_max_abs_diff": round(max(core_diffs), 8),
        "parity_state_dependent_cases": state_changes,
        "regime_checks": checks,
        "placement_changes": placement_changes,
        "tables": summarize(rows),
        "tables_2023_m4": summarize(comparison),
        "tables_spaced_parity": summarize(placement_rows),
        "warnings": caught,
    }
    return {
        "study": "pyphi2_temporal_delay_memory_integration",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "mip_search": {"m4": "EXACT", "m8_n8": "EXACT", "m8_n9_to_n16": "UPPER_BOUND"},
        "relation_computation": str(
            getattr(pyphi.config.relation_computation, "name", pyphi.config.relation_computation)
        ),
        "epsilon": EPS,
        "delay_transitions": 2,
        "regimes": ["memoryless_baseline", *REGIMES],
        "mechanisms": list(MECHANISMS),
        "states": {
            "d0": "all-1",
            "d1": "active unit 0 flipped to 0; all other active units and memory registers remain 1",
        },
        "primary_placement": "contiguous: register m + j records active unit j",
        "complex_scope": "m = 4, n = 4, 5, 6; skipped at n >= 8",
        "headlines": headlines,
        "rows": rows,
        "comparison_2023_rows": comparison,
        "placement_control_rows": placement_rows,
    }


def main() -> int:
    t0 = time.perf_counter()
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    print(f"Wrote {out_path} in {time.perf_counter() - t0:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
