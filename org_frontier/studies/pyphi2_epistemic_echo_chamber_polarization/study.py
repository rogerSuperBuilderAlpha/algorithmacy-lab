#!/usr/bin/env python3
"""Parallel Wave 5A Study: Epistemic Echo Chambers, Inter-Bloc Polarization & Bridge Nodes.

Two blocs of equal size, Bloc A = {0 .. n/2 - 1} and Bloc B = {n/2 .. n - 1}:
  - n = 6 (EXACT, two blocs of 3), n = 16 and n = 20 (UPPER_BOUND, blocs of 8 and 10)

Five cross-bloc bridge architectures, every unit with constant fan-in = 3. Each
bloc is internally a 3-parent Mobius ring {i, (i + 1) mod m, (i + m/2) mod m}
(for m = 3 this is the full bloc {0, 1, 2}). A bridge replaces a unit's
intra-bloc antipodal parent (i + m/2) mod m with its cross-bloc partner:
  1. isolated_chambers          : no cross-bloc links
  2. one_way_propaganda_bridge  : b0 <- a0 and b_mid <- a_mid (Bloc A -> Bloc B only)
  3. single_reciprocal_bridge   : a0 <-> b0
  4. double_reciprocal_bridge   : a0 <-> b0 and a_mid <-> b_mid
  5. mobius_cross_woven         : full n-unit 3-parent Mobius {u, (u+1) mod n, (u+n/2) mod n}

Two mechanisms with calibrated noise epsilon = 0.05:
  - conformist_ising     : noisy majority of the 3 parents (echo-chamber reinforcement)
  - deliberative_parity  : noisy odd parity of the 3 parents (cross-cutting reason)

Three states:
  - consensus  : all-1
  - polarized  : Bloc A all-0, Bloc B all-1
  - dissent_1  : unit 0 flipped to 0, all others 1

Records whole-system phi_s, partition_score, cut connections, partition parts and
specified_state_certified. At n = 6 also records maximal_complex() and complexes()
for every architecture x mechanism x state, classified as split chambers, partial
bridge, unified public sphere, single chamber, fragments, or no complex.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False

NS: tuple[int, ...] = (6, 16, 20)
EPS: float = 0.05
ARCHITECTURES: tuple[str, ...] = (
    "isolated_chambers",
    "one_way_propaganda_bridge",
    "single_reciprocal_bridge",
    "double_reciprocal_bridge",
    "mobius_cross_woven",
)
MECHANISMS: tuple[str, ...] = ("conformist_ising", "deliberative_parity")
STATE_NAMES: tuple[str, ...] = ("consensus", "polarized", "dissent_1")
PHI_TOL: float = 1e-9


def bloc_parents(n: int) -> list[list[int]]:
    """Intra-bloc 3-parent Mobius ring for each of the two blocs."""
    h = n // 2
    m = h
    out: list[list[int]] = []
    for u in range(n):
        base = 0 if u < h else h
        i = u - base
        s = {i, (i + 1) % m, (i + m // 2) % m}
        k = 2
        while len(s) < min(3, m):
            s.add((i + k) % m)
            k += 1
        out.append(sorted(base + x for x in s))
    return out


def _replace_antipodal(n: int, parents: list[list[int]], u: int, new_parent: int) -> None:
    """Replace u's intra-bloc antipodal parent with a cross-bloc partner."""
    h = n // 2
    m = h
    base = 0 if u < h else h
    i = u - base
    pars = list(parents[u])
    cand = base + (i + m // 2) % m
    if cand == u or cand not in pars:
        fwd = base + (i + 1) % m
        if fwd != u and fwd in pars:
            cand = fwd
        else:
            cand = [p for p in pars if p != u][-1]
    pars.remove(cand)
    pars.append(new_parent)
    parents[u] = sorted(set(pars))
    if len(parents[u]) != 3:
        raise ValueError(f"fan-in changed at n={n}, u={u}: {parents[u]}")


def parents_for(n: int, arch: str) -> list[list[int]]:
    h = n // 2
    m = h
    if arch == "mobius_cross_woven":
        return [sorted({u, (u + 1) % n, (u + n // 2) % n}) for u in range(n)]
    parents = bloc_parents(n)
    a0, b0 = 0, h
    a_mid, b_mid = m // 2, h + m // 2
    if arch == "isolated_chambers":
        pass
    elif arch == "one_way_propaganda_bridge":
        _replace_antipodal(n, parents, b0, a0)
        _replace_antipodal(n, parents, b_mid, a_mid)
    elif arch == "single_reciprocal_bridge":
        _replace_antipodal(n, parents, a0, b0)
        _replace_antipodal(n, parents, b0, a0)
    elif arch == "double_reciprocal_bridge":
        _replace_antipodal(n, parents, a0, b0)
        _replace_antipodal(n, parents, b0, a0)
        _replace_antipodal(n, parents, a_mid, b_mid)
        _replace_antipodal(n, parents, b_mid, a_mid)
    else:
        raise ValueError(arch)
    return parents


def build_substrate(n: int, arch: str, mechanism: str) -> tuple[pyphi.Substrate, list[list[int]]]:
    parents = parents_for(n, arch)
    factors: list[np.ndarray] = []
    for pars in parents:
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for tup in np.ndindex(shape):
            if mechanism == "conformist_ising":
                bit = 1 if 2 * sum(tup) > len(pars) else 0
            elif mechanism == "deliberative_parity":
                bit = sum(tup) % 2
            else:
                raise ValueError(mechanism)
            p1 = (1.0 - EPS) if bit == 1 else EPS
            arr[tup + (0,)] = 1.0 - p1
            arr[tup + (1,)] = p1
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents)), parents


def states_for(n: int) -> dict[str, tuple[int, ...]]:
    h = n // 2
    return {
        "consensus": (1,) * n,
        "polarized": (0,) * h + (1,) * h,
        "dissent_1": (0,) + (1,) * (n - 1),
    }


def cross_bloc_links(n: int, parents: list[list[int]]) -> int:
    h = n // 2
    return sum(1 for u, ps in enumerate(parents) for p in ps if (u < h) != (p < h))


def sia_record(sia: Any) -> dict[str, Any]:
    part = sia.partition
    ps = sia.partition_score
    try:
        cut = int(part.num_connections_cut())
    except Exception:  # pragma: no cover - defensive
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
    }


def classify_complexes(n: int, complexes: list[dict[str, Any]]) -> str:
    h = n // 2
    a = set(range(h))
    b = set(range(h, n))
    sets = [set(c["units"]) for c in complexes]
    if not sets:
        return "no_complex"
    if any(s == a | b for s in sets):
        return "unified_public_sphere"
    spans = any((s & a) and (s & b) for s in sets)
    if spans:
        return "partial_bridge"
    if a in sets and b in sets:
        return "split_two_chambers"
    in_a = any(s <= a for s in sets)
    in_b = any(s <= b for s in sets)
    if in_a and in_b:
        return "split_fragmented_chambers"
    return "single_chamber_only"


def complex_record(sub: pyphi.Substrate, n: int, st: tuple[int, ...]) -> dict[str, Any]:
    h = n // 2
    mc = sub.maximal_complex(st)
    all_c = sub.complexes(st)
    comps = [
        {"units": [int(x) for x in c.unit_indices], "phi": round(float(c.phi), 8)}
        for c in all_c
        if float(c.phi) > PHI_TOL
    ]
    comps.sort(key=lambda c: (-c["phi"], c["units"]))
    mc_units = [int(x) for x in mc.unit_indices] if mc is not None else []
    mc_phi = round(float(mc.phi), 8) if mc is not None else 0.0
    spanning = [c for c in comps if any(u < h for u in c["units"]) and any(u >= h for u in c["units"])]
    return {
        "maximal_complex_units": mc_units,
        "maximal_complex_phi": mc_phi,
        "maximal_complex_spans_both_blocs": bool(
            any(u < h for u in mc_units) and any(u >= h for u in mc_units)
        ),
        "complexes": comps,
        "n_complexes": len(comps),
        "n_cross_bloc_complexes": len(spanning),
        "classification": classify_complexes(n, comps),
    }


def run() -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    architectures: list[dict[str, Any]] = []

    for n in NS:
        solver = "EXACT" if n <= 12 else "UPPER_BOUND"
        states = states_for(n)
        for arch in ARCHITECTURES:
            parents = parents_for(n, arch)
            architectures.append({
                "n": n,
                "architecture": arch,
                "parents": parents,
                "fan_in": sorted({len(p) for p in parents}),
                "cross_bloc_links": cross_bloc_links(n, parents),
            })
        with pyphi.config.override(pyphi.iit4_2026, mip_search=solver):
            for mech in MECHANISMS:
                for arch in ARCHITECTURES:
                    sub, _ = build_substrate(n, arch, mech)
                    for sname in STATE_NAMES:
                        st = states[sname]
                        sia = sub.sia(st)
                        row: dict[str, Any] = {
                            "n": n,
                            "solver": solver,
                            "mechanism": mech,
                            "architecture": arch,
                            "state": sname,
                            **sia_record(sia),
                        }
                        if n == 6:
                            row.update(complex_record(sub, n, st))
                        rows.append(row)

    def sel(n: int, mech: str, arch: str, sname: str) -> dict[str, Any]:
        return next(
            r for r in rows
            if r["n"] == n and r["mechanism"] == mech and r["architecture"] == arch and r["state"] == sname
        )

    phi_table: dict[str, Any] = {}
    for n in NS:
        for mech in MECHANISMS:
            for sname in STATE_NAMES:
                phi_table[f"n{n}_{mech}_{sname}"] = {
                    arch: sel(n, mech, arch, sname)["phi_s"] for arch in ARCHITECTURES
                }

    n6_classes: dict[str, Any] = {}
    for mech in MECHANISMS:
        for sname in STATE_NAMES:
            n6_classes[f"{mech}_{sname}"] = {
                arch: sel(6, mech, arch, sname)["classification"] for arch in ARCHITECTURES
            }

    large = [r for r in rows if r["n"] in (16, 20)]
    n6_rows = [r for r in rows if r["n"] == 6]

    def count_class(mech: str, label_prefixes: tuple[str, ...]) -> int:
        return sum(
            1 for r in n6_rows
            if r["mechanism"] == mech and r["classification"].startswith(label_prefixes)
        )

    headlines = {
        "n_evaluations": len(rows),
        "n_large_evaluations": len(large),
        "large_certified_or_exhaustive": sum(1 for r in large if r["certified_or_exhaustive"]),
        "large_specified_state_certified_values": sorted(
            {str(r["specified_state_certified"]) for r in large}
        ),
        "all_certified_or_exhaustive": all(r["certified_or_exhaustive"] for r in rows),
        "phi_s": phi_table,
        "n6_complex_classification": n6_classes,
        "n6_conformist_unified_count": sum(
            1 for r in n6_rows if r["mechanism"] == "conformist_ising" and r["classification"] == "unified_public_sphere"
        ),
        "n6_deliberative_unified_count": sum(
            1 for r in n6_rows if r["mechanism"] == "deliberative_parity" and r["classification"] == "unified_public_sphere"
        ),
        "n6_deliberative_split_count": count_class("deliberative_parity", ("split_",)),
        "n6_conformist_split_count": count_class("conformist_ising", ("split_",)),
    }

    return {
        "study": "pyphi2_epistemic_echo_chamber_polarization",
        "pyphi_version": pyphi.__version__,
        "formalism": "IIT_4_0_2026",
        "epsilon": EPS,
        "fan_in": 3,
        "architectures": list(ARCHITECTURES),
        "mechanisms": list(MECHANISMS),
        "states": list(STATE_NAMES),
        "headlines": headlines,
        "architecture_parents": architectures,
        "rows": rows,
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res["headlines"], indent=2))
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
