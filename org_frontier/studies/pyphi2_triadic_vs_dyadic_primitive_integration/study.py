#!/usr/bin/env python3
"""Parallel Wave 6A Study: Triadic vs Dyadic vs Tetradic Relational Primitives.

Tests whether triadic (k = 3) Mobius relational primitives maximize irreducible
integrated information (phi_s, partition_score, phi_s per relational link, and
exact big_phi / |R|) compared with dyadic (k = 2) and tetradic (k = 4)
architectures under IIT_4_0_2026 (epsilon = 0.05).

Scales:
  - n = 4, 5, 6: mip_search = "EXACT"; phi_s, partition_score, phi_s_per_edge,
    and exact big_phi, n_distinctions, n_relations at d = 0 (all-1).
  - n = 16, 20: mip_search = "UPPER_BOUND"; phi_s, partition_score,
    phi_s_per_edge, specified_state_certified. At n = 20 the tetradic (k = 4)
    architecture is scoped out because one UPPER_BOUND sia() call did not
    finish within 200 s in a timing probe (see n20_scope in the output).

Architectures (parents of unit u):
  1. dyadic_ring (k = 2)               : (u, (u + 1) mod n)
  2. dyadic_mobius_alternating (k = 2) : primary rule even u -> (u, (u + 1) mod n),
     odd u -> (u, (u + n//2) mod n). The primary rule is not strongly connected
     for n = 4, 5, 16, 20, so the fallback odd-u rule ((u + 1) mod n,
     (u + n//2) mod n) is used at every n.
  3. triadic_ring (k = 3)              : (u, (u - 1) mod n, (u + 1) mod n)
  4. triadic_mobius (k = 3)            : (u, (u + 1) mod n, (u + n//2) mod n)
  5. tetradic_mobius (k = 4)           : (u, (u - 1) mod n, (u + 1) mod n, (u + n//2) mod n)

Mechanisms: deliberative_parity (parity of the parents) and conformist_majority
(majority of the parents; even k ties go to the unit's own state u; when the
fallback wiring leaves an odd unit without itself as a parent, the tie cannot
read u and the tie output is unbiased, P(1) = 0.5).
States: d = 0 (all-1) and d = 1 (unit 0 flipped to 0).

Bonus at n = 5, EXACT, triadic_mobius wiring: 3-way parity a XOR b XOR c vs
majority(a, b, c) vs AND(a, b) XOR c, with a = u, b = (u + 1) mod n,
c = (u + n//2) mod n.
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

EXACT_NS: tuple[int, ...] = (4, 5, 6)
UB_NS: tuple[int, ...] = (16, 20)
NS: tuple[int, ...] = EXACT_NS + UB_NS
EPS: float = 0.05
ARCHITECTURES: tuple[str, ...] = (
    "dyadic_ring",
    "dyadic_mobius_alternating",
    "triadic_ring",
    "triadic_mobius",
    "tetradic_mobius",
)
FAN_IN: dict[str, int] = {
    "dyadic_ring": 2,
    "dyadic_mobius_alternating": 2,
    "triadic_ring": 3,
    "triadic_mobius": 3,
    "tetradic_mobius": 4,
}
MECHANISMS: tuple[str, ...] = ("deliberative_parity", "conformist_majority")
STATES: tuple[str, ...] = ("d0", "d1")
N20_EXCLUDED: tuple[str, ...] = ("tetradic_mobius",)
RULE = {"deliberative_parity": "parity", "conformist_majority": "majority"}


def primary_alternating(n: int) -> list[list[int]]:
    h = n // 2
    return [sorted({u, (u + 1) % n}) if u % 2 == 0 else sorted({u, (u + h) % n}) for u in range(n)]


def fallback_alternating(n: int) -> list[list[int]]:
    h = n // 2
    return [sorted({u, (u + 1) % n}) if u % 2 == 0 else sorted({(u + 1) % n, (u + h) % n}) for u in range(n)]


def parents_for(n: int, arch: str) -> list[list[int]]:
    h = n // 2
    if arch == "dyadic_ring":
        return [sorted({u, (u + 1) % n}) for u in range(n)]
    if arch == "dyadic_mobius_alternating":
        return fallback_alternating(n)
    if arch == "triadic_ring":
        return [sorted({u, (u - 1) % n, (u + 1) % n}) for u in range(n)]
    if arch == "triadic_mobius":
        return [sorted({u, (u + 1) % n, (u + h) % n}) for u in range(n)]
    if arch == "tetradic_mobius":
        return [sorted({u, (u - 1) % n, (u + 1) % n, (u + h) % n}) for u in range(n)]
    raise ValueError(arch)


def is_strongly_connected(n: int, parents: list[list[int]]) -> bool:
    """Edge p -> u whenever p is a parent of u."""
    adj: list[list[int]] = [[] for _ in range(n)]
    radj: list[list[int]] = [[] for _ in range(n)]
    for u, ps in enumerate(parents):
        for p in ps:
            adj[p].append(u)
            radj[u].append(p)

    def reach(g: list[list[int]]) -> bool:
        seen = {0}
        stack = [0]
        while stack:
            x = stack.pop()
            for y in g[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        return len(seen) == n

    return reach(adj) and reach(radj)


def build(n: int, parents: list[list[int]], rule: str) -> pyphi.Substrate:
    """rule: parity, majority, or and_xor (AND(u, u+1) XOR (u + n//2))."""
    h = n // 2
    factors: list[np.ndarray] = []
    for u, ps in enumerate(parents):
        shape = (2,) * len(ps)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for tup in np.ndindex(shape):
            vals = {p: tup[i] for i, p in enumerate(ps)}
            bit: int | None
            if rule == "parity":
                bit = sum(tup) % 2
            elif rule == "majority":
                s, k = sum(tup), len(ps)
                if 2 * s > k:
                    bit = 1
                elif 2 * s < k:
                    bit = 0
                else:
                    bit = vals[u] if u in vals else None
            elif rule == "and_xor":
                bit = (vals[u] & vals[(u + 1) % n]) ^ vals[(u + h) % n]
            else:
                raise ValueError(rule)
            if bit is None:
                arr[tup + (0,)] = 0.5
                arr[tup + (1,)] = 0.5
            else:
                p1 = (1.0 - EPS) if bit == 1 else EPS
                arr[tup + (0,)] = 1.0 - p1
                arr[tup + (1,)] = p1
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def state_for(n: int, sname: str) -> tuple[int, ...]:
    return (1,) * n if sname == "d0" else (0,) + (1,) * (n - 1)


def sia_record(sia: Any, n_edges: int) -> dict[str, Any]:
    part = sia.partition
    ps = sia.partition_score
    try:
        cut = int(part.num_connections_cut())
    except Exception:  # pragma: no cover - defensive
        cut = None
    parts = None if ps is None else getattr(part, "num_parts", None)
    cert = getattr(sia, "specified_state_certified", None)
    phi = round(float(sia.phi), 8)
    return {
        "phi_s": phi,
        "phi_s_per_edge": round(phi / n_edges, 10),
        "partition_score": None if ps is None else round(float(ps), 10),
        "null_partition": ps is None,
        "cut_connections": cut,
        "partition_parts": None if parts is None else int(parts),
        "specified_state_certified": cert,
        "certified_or_exhaustive": cert is not False,
    }


def structure_record(sub: pyphi.Substrate, st: tuple[int, ...], n_edges: int) -> dict[str, Any]:
    an = pyphi.analyze(sub, st, formalism="IIT_4_0_2026")
    big = float(an.big_phi)
    return {
        "big_phi": round(big, 6),
        "n_distinctions": int(len(an.distinctions)),
        "n_relations": int(an.relations.num_relations()),
        "big_phi_per_edge": round(big / n_edges, 6),
    }


def run() -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    big_rows: list[dict[str, Any]] = []
    arch_records: list[dict[str, Any]] = []

    for n in NS:
        for arch in ARCHITECTURES:
            primary = primary_alternating(n) if arch == "dyadic_mobius_alternating" else None
            parents = parents_for(n, arch)
            rec: dict[str, Any] = {
                "n": n,
                "architecture": arch,
                "fan_in_k": FAN_IN[arch],
                "parents": parents,
                "fan_in_per_unit": [len(p) for p in parents],
                "n_edges": sum(len(p) for p in parents),
                "is_strongly_connected": is_strongly_connected(n, parents),
                "units_without_self_parent": [u for u, p in enumerate(parents) if u not in p],
                "evaluated": not (n == 20 and arch in N20_EXCLUDED),
            }
            if primary is not None:
                rec["primary_rule_parents"] = primary
                rec["primary_rule_is_strongly_connected"] = is_strongly_connected(n, primary)
                rec["wiring_rule_used"] = "fallback_odd_u_forward_and_antipodal"
            arch_records.append(rec)

    for n in NS:
        solver = "EXACT" if n in EXACT_NS else "UPPER_BOUND"
        with pyphi.config.override(pyphi.iit4_2026, mip_search=solver):
            for arch in ARCHITECTURES:
                if n == 20 and arch in N20_EXCLUDED:
                    continue
                parents = parents_for(n, arch)
                n_edges = sum(len(p) for p in parents)
                for mech in MECHANISMS:
                    sub = build(n, parents, RULE[mech])
                    for sname in STATES:
                        st = state_for(n, sname)
                        sia = sub.sia(st)
                        rows.append({
                            "n": n,
                            "solver": solver,
                            "architecture": arch,
                            "fan_in_k": FAN_IN[arch],
                            "n_edges": n_edges,
                            "mechanism": mech,
                            "state": sname,
                            **sia_record(sia, n_edges),
                        })
                        if n in EXACT_NS and sname == "d0":
                            big_rows.append({
                                "n": n,
                                "architecture": arch,
                                "fan_in_k": FAN_IN[arch],
                                "n_edges": n_edges,
                                "mechanism": mech,
                                "state": sname,
                                "phi_s": round(float(sia.phi), 8),
                                **structure_record(sub, st, n_edges),
                            })

    bonus: list[dict[str, Any]] = []
    n = 5
    parents = parents_for(n, "triadic_mobius")
    n_edges = sum(len(p) for p in parents)
    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        for label, rule in (
            ("parity_3way", "parity"),
            ("majority_3way", "majority"),
            ("and_xor", "and_xor"),
        ):
            sub = build(n, parents, rule)
            for sname in STATES:
                st = state_for(n, sname)
                sia = sub.sia(st)
                bonus.append({
                    "n": n,
                    "architecture": "triadic_mobius",
                    "function": label,
                    "state": sname,
                    **sia_record(sia, n_edges),
                    **structure_record(sub, st, n_edges),
                })

    def sel(n: int, arch: str, mech: str, sname: str) -> dict[str, Any] | None:
        for r in rows:
            if r["n"] == n and r["architecture"] == arch and r["mechanism"] == mech and r["state"] == sname:
                return r
        return None

    tables: dict[str, Any] = {}
    for mech in MECHANISMS:
        for sname in STATES:
            for field in ("phi_s", "phi_s_per_edge", "partition_score"):
                tables[f"{field}__{mech}__{sname}"] = {
                    f"n{n}": {
                        arch: (None if sel(n, arch, mech, sname) is None else sel(n, arch, mech, sname)[field])
                        for arch in ARCHITECTURES
                    }
                    for n in NS
                }
    big_tables: dict[str, Any] = {}
    for mech in MECHANISMS:
        for field in ("big_phi", "n_distinctions", "n_relations"):
            big_tables[f"{field}__{mech}__d0"] = {
                f"n{n}": {
                    b["architecture"]: b[field]
                    for b in big_rows
                    if b["n"] == n and b["mechanism"] == mech
                }
                for n in EXACT_NS
            }

    winners: dict[str, Any] = {}
    for mech in MECHANISMS:
        for sname in STATES:
            for n in NS:
                cand = [r for r in rows if r["n"] == n and r["mechanism"] == mech and r["state"] == sname]
                best = max(r["phi_s"] for r in cand)
                best_pe = max(r["phi_s_per_edge"] for r in cand)
                winners[f"n{n}__{mech}__{sname}"] = {
                    "max_phi_s": best,
                    "argmax_phi_s": [r["architecture"] for r in cand if r["phi_s"] == best] if best > 0 else [],
                    "max_phi_s_per_edge": best_pe,
                    "argmax_phi_s_per_edge": [r["architecture"] for r in cand if r["phi_s_per_edge"] == best_pe] if best_pe > 0 else [],
                }

    large = [r for r in rows if r["n"] in UB_NS]
    headlines = {
        "n_sia_evaluations": len(rows),
        "n_big_phi_evaluations": len(big_rows),
        "n_bonus_evaluations": len(bonus),
        "large_n_certified_or_exhaustive": sum(1 for r in large if r["certified_or_exhaustive"]),
        "large_n_evaluations": len(large),
        "all_evaluated_architectures_strongly_connected": all(a["is_strongly_connected"] for a in arch_records),
        "alternating_primary_rule_strongly_connected": {
            f"n{n}": is_strongly_connected(n, primary_alternating(n)) for n in NS
        },
        "n20_scope": {
            "excluded_architectures": list(N20_EXCLUDED),
            "reason": "n = 20 tetradic_mobius (k = 4) UPPER_BOUND sia() did not finish within a 200 s timing probe; n = 20 is scoped to k <= 3.",
        },
        "tables": tables,
        "big_phi_tables": big_tables,
        "winners": winners,
        "bonus_n5_triadic_mobius": {
            f"{b['function']}__{b['state']}": {
                "phi_s": b["phi_s"],
                "partition_score": b["partition_score"],
                "big_phi": b["big_phi"],
                "n_distinctions": b["n_distinctions"],
                "n_relations": b["n_relations"],
            }
            for b in bonus
        },
    }

    return {
        "study": "pyphi2_triadic_vs_dyadic_primitive_integration",
        "pyphi_version": pyphi.__version__,
        "formalism": "IIT_4_0_2026",
        "epsilon": EPS,
        "architectures": list(ARCHITECTURES),
        "mechanisms": list(MECHANISMS),
        "states": {"d0": "all-1", "d1": "unit 0 flipped to 0"},
        "tie_rule_self_absent": "P(next = 1) = 0.5 on an even-k majority tie when u is not a parent of itself",
        "headlines": headlines,
        "architecture_records": arch_records,
        "rows": rows,
        "big_phi_rows": big_rows,
        "bonus_rows": bonus,
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res["headlines"]["bonus_n5_triadic_mobius"], indent=2))
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
