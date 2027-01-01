#!/usr/bin/env python3
"""Parallel Wave 6B Study: Algorithmic Platform Intermediation, Federated Co-governance & Peer Commons.

Node 0 is the platform P; nodes 1..m (m = n - 1) are peers.
  - n = 5, 6: EXACT, with maximal_complex() and complexes()
  - n = 17, 21: UPPER_BOUND

Architectures:
  1. extractive_hub_platform
  2. algorithmic_gatekeeper_two_way
  3. walled_garden_siloed_pods
  4. federated_protocol_co_governance
  5. peer_commons_no_platform

Mechanisms (epsilon = 0.05): deliberative_parity and conformist_majority.
States: consensus, peer_dissent_1, platform_capture_shock.
"""

from __future__ import annotations

import json
import os
import sys
import warnings
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False

NS: tuple[int, ...] = (5, 6, 17, 21)
EPS: float = 0.05
ARCHITECTURES: tuple[str, ...] = (
    "extractive_hub_platform",
    "algorithmic_gatekeeper_two_way",
    "walled_garden_siloed_pods",
    "federated_protocol_co_governance",
    "peer_commons_no_platform",
)
MECHANISMS: tuple[str, ...] = ("deliberative_parity", "conformist_majority")
STATE_NAMES: tuple[str, ...] = ("consensus", "peer_dissent_1", "platform_capture_shock")
PHI_TOL: float = 1e-9
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"


def ring(nodes: list[int]) -> dict[int, list[int]]:
    """3-parent Mobius ring over an ordered group; smaller groups use all members."""
    k = len(nodes)
    out: dict[int, list[int]] = {}
    for i, u in enumerate(nodes):
        s = {i, (i + 1) % k, (i + k // 2) % k}
        j = 2
        while len(s) < min(3, k):
            s.add((i + j) % k)
            j += 1
        out[u] = sorted(nodes[x] for x in s)
    return out


def pods_for(n: int) -> tuple[list[int], list[int]]:
    m = n - 1
    return list(range(1, m // 2 + 1)), list(range(m // 2 + 1, m + 1))


def parents_for(n: int, arch: str) -> list[list[int]]:
    m = n - 1
    peers = list(range(1, n))
    reps = [1, 1 + m // 2]
    a, b = pods_for(n)
    if arch == "extractive_hub_platform":
        parents = [[0]] + [[0, u] for u in peers]
    elif arch == "algorithmic_gatekeeper_two_way":
        parents = [[0] + reps] + [[0, u] for u in peers]
    elif arch == "walled_garden_siloed_pods":
        mapping = {0: [0] + reps, **ring(a), **ring(b)}
        for u in reps:
            # The delegate of each pod listens to P and keeps at least one intra-pod link.
            pod = a if u in a else b
            ps = list(mapping[u])
            if len(ps) >= 3:
                k = len(pod)
                antipode = pod[(pod.index(u) + k // 2) % k]
                ps.remove(antipode)
            ps.append(0)
            mapping[u] = sorted(ps)
        parents = [mapping[u] for u in range(n)]
    elif arch == "federated_protocol_co_governance":
        mapping = {0: [0] + reps, **ring(peers)}
        for u in reps:
            i = u - 1
            antipode = 1 + (i + m // 2) % m
            ps = list(mapping[u])
            ps.remove(antipode)
            ps.append(0)
            mapping[u] = sorted(ps)
        parents = [mapping[u] for u in range(n)]
    elif arch == "peer_commons_no_platform":
        mapping = {0: [0], **ring(peers)}
        parents = [mapping[u] for u in range(n)]
    else:
        raise ValueError(arch)
    validate(n, arch, parents)
    return parents


def topology(n: int, parents: list[list[int]]) -> dict[str, Any]:
    a, b = pods_for(n)
    edges = [(p, u) for u, ps in enumerate(parents) for p in ps if p != u]
    adj = {u: [] for u in range(n)}
    radj = {u: [] for u in range(n)}
    for p, u in edges:
        adj[p].append(u)
        radj[u].append(p)

    def reach(graph: dict[int, list[int]], start: int) -> set[int]:
        seen = {start}
        stack = [start]
        while stack:
            for v in graph[stack.pop()]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        return seen

    remaining = set(range(n))
    sccs: list[list[int]] = []
    while remaining:
        s = min(remaining)
        comp = reach(adj, s) & reach(radj, s)
        sccs.append(sorted(comp))
        remaining -= comp

    return {
        "directed_links": len(edges),
        "platform_to_peer_links": sum(1 for p, u in edges if p == 0),
        "peer_to_platform_links": sum(1 for p, u in edges if u == 0),
        "peer_to_peer_links": sum(1 for p, u in edges if p != 0 and u != 0),
        "cross_pod_peer_links": sum(
            1 for p, u in edges if (p in a and u in b) or (p in b and u in a)
        ),
        "fan_in": sorted({len(ps) for ps in parents}),
        "strongly_connected_components": sccs,
    }


def validate(n: int, arch: str, parents: list[list[int]]) -> None:
    t = topology(n, parents)
    assert len(parents) == n
    for u, ps in enumerate(parents):
        assert u in ps and len(ps) == len(set(ps)) and len(ps) <= 3
    if arch in ("extractive_hub_platform", "algorithmic_gatekeeper_two_way"):
        assert t["peer_to_peer_links"] == 0
    if arch == "extractive_hub_platform":
        assert parents[0] == [0] and t["platform_to_peer_links"] == n - 1
    if arch == "walled_garden_siloed_pods":
        assert t["cross_pod_peer_links"] == 0
    if arch == "peer_commons_no_platform":
        assert t["platform_to_peer_links"] == 0 and t["peer_to_platform_links"] == 0
    if arch in (
        "walled_garden_siloed_pods",
        "federated_protocol_co_governance",
    ):
        assert t["strongly_connected_components"] == [list(range(n))]


def update(u: int, ps: list[int], tup: tuple[int, ...], mechanism: str) -> int:
    if mechanism == "deliberative_parity":
        return sum(tup) % 2
    if mechanism == "conformist_copy_control":
        # Control only: a star peer (0, u) copies P when the two votes disagree.
        if u != 0 and ps == [0, u]:
            return int(tup[0])
        mechanism = "conformist_majority"
    if mechanism == "conformist_majority":
        if 2 * sum(tup) > len(tup):
            return 1
        if 2 * sum(tup) < len(tup):
            return 0
        return int(tup[ps.index(u)])
    raise ValueError(mechanism)


def build_substrate(n: int, parents: list[list[int]], mechanism: str) -> pyphi.Substrate:
    factors: list[np.ndarray] = []
    for u, ps in enumerate(parents):
        shape = (2,) * len(ps)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for tup in np.ndindex(shape):
            bit = update(u, ps, tup, mechanism)
            p1 = (1.0 - EPS) if bit == 1 else EPS
            arr[tup + (0,)] = 1.0 - p1
            arr[tup + (1,)] = p1
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def states_for(n: int) -> dict[str, tuple[int, ...]]:
    dissent = [1] * n
    dissent[1] = 0
    return {
        "consensus": (1,) * n,
        "peer_dissent_1": tuple(dissent),
        "platform_capture_shock": (0,) + (1,) * (n - 1),
    }


def clean_float(x: Any, digits: int) -> float | None:
    if x is None:
        return None
    v = round(float(x), digits)
    return 0.0 if v == 0 else v


def sia_record(sia: Any) -> dict[str, Any]:
    part = sia.partition
    ps = sia.partition_score
    cut = None
    if ps is not None:
        try:
            cut = int(part.num_connections_cut())
        except Exception:
            cut = None
    parts = None if ps is None else getattr(part, "num_parts", None)
    cert = getattr(sia, "specified_state_certified", None)
    reasons = getattr(sia, "null_reasons", None)
    null_reasons = []
    if reasons:
        null_reasons = [str(getattr(r, "name", r)) for r in reasons]
    return {
        "phi_s": clean_float(sia.phi, 8),
        "partition_score": clean_float(ps, 10),
        "null_partition": ps is None,
        "cut_connections": cut,
        "partition_parts": None if parts is None else int(parts),
        "specified_state_certified": None if cert is None else bool(cert),
        "certified_or_exhaustive": cert is None or bool(cert),
        "null_reasons": null_reasons,
    }


def classify_complexes(n: int, complexes: list[dict[str, Any]]) -> str:
    sets = [set(c["units"]) for c in complexes]
    whole = set(range(n))
    peers = set(range(1, n))
    a, b = (set(x) for x in pods_for(n))
    if not sets:
        return "no_complex"
    if whole in sets:
        return "unified_whole"
    if any(0 in s and len(s) > 1 for s in sets):
        return "partial_platform_peer"
    covered = set().union(*sets)
    if covered == {0}:
        return "platform_only"
    if sets == [peers]:
        return "peer_commons_only"
    if 0 in covered:
        return "platform_and_separate_peers"
    if any(s <= a for s in sets) or any(s <= b for s in sets):
        return "peer_fragments_only"
    return "peer_subsets_only"


def complex_record(sub: pyphi.Substrate, n: int, st: tuple[int, ...]) -> dict[str, Any]:
    mc = sub.maximal_complex(st)
    all_c = sub.complexes(st)
    comps = [
        {"units": sorted(int(x) for x in c.unit_indices), "phi": clean_float(c.phi, 8)}
        for c in all_c
        if float(c.phi) > PHI_TOL
    ]
    comps.sort(key=lambda c: (-c["phi"], c["units"]))
    mc_units = sorted(int(x) for x in mc.unit_indices) if mc is not None else []
    mc_phi = clean_float(mc.phi, 8) if mc is not None else 0.0
    covered = sorted({u for c in comps for u in c["units"]})
    return {
        "maximal_complex_units": mc_units,
        "maximal_complex_phi": mc_phi,
        "maximal_complex_unified": mc_units == list(range(n)),
        "complexes": comps,
        "n_complexes": len(comps),
        "excluded_units": [u for u in range(n) if u not in covered],
        "classification": classify_complexes(n, comps),
    }


def gf2_rank(n: int, parents: list[list[int]]) -> int:
    rows = [sum(1 << p for p in ps) for ps in parents]
    rank = 0
    for col in range(n):
        pivot = next((i for i in range(rank, n) if (rows[i] >> col) & 1), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(n):
            if i != rank and (rows[i] >> col) & 1:
                rows[i] ^= rows[rank]
        rank += 1
    return rank


def in_gf2_image(n: int, parents: list[list[int]], st: tuple[int, ...]) -> bool:
    matrix = [sum(1 << p for p in ps) for ps in parents]
    aug = [row | (int(st[i]) << n) for i, row in enumerate(matrix)]

    def rank_of(rows: list[int]) -> int:
        basis: dict[int, int] = {}
        for row in rows:
            while row:
                bit = row.bit_length() - 1
                if bit in basis:
                    row ^= basis[bit]
                else:
                    basis[bit] = row
                    break
        return len(basis)

    return rank_of(matrix) == rank_of(aug)


def effective_dependencies(n: int, parents: list[list[int]], mechanism: str) -> dict[str, Any]:
    """Find declared input links that never change the deterministic update."""
    inert: list[list[int]] = []
    for u, ps in enumerate(parents):
        for k, p in enumerate(ps):
            depends = False
            for tup in np.ndindex((2,) * len(ps)):
                flipped = list(tup)
                flipped[k] ^= 1
                if update(u, ps, tuple(tup), mechanism) != update(u, ps, tuple(flipped), mechanism):
                    depends = True
                    break
            if not depends:
                inert.append([p, u])
    return {"inert_declared_links": inert}



def worker(task: tuple[str, int, str, str]) -> dict[str, Any]:
    kind, n, arch, mech = task
    solver = "EXACT" if n <= 6 else "UPPER_BOUND"
    parents = parents_for(n, arch)
    sub = build_substrate(n, parents, mech)
    states = states_for(n)
    rows: list[dict[str, Any]] = []
    captured: list[str] = []
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        preset = pyphi.iit4_2023 if kind == "formalism_2023" else pyphi.iit4_2026
        formalism = "IIT_4_0_2023" if kind == "formalism_2023" else "IIT_4_0_2026"
        with pyphi.config.override(preset, mip_search=solver):
            for sname in STATE_NAMES:
                st = states[sname]
                base = {
                    "n": n,
                    "solver": solver,
                    "formalism": formalism,
                    "mechanism": mech,
                    "architecture": arch,
                    "state": sname,
                }
                if kind == "peer_subset":
                    sia = sub.sia(st, subset=list(range(1, n)))
                    row = {**base, "units": list(range(1, n)), **sia_record(sia)}
                else:
                    sia = sub.sia(st)
                    row = {**base, **sia_record(sia)}
                if kind in ("primary", "copy_control"):
                    if mech == "deliberative_parity":
                        row["gf2_state_in_image"] = in_gf2_image(n, parents, st)
                    if n <= 6:
                        row.update(complex_record(sub, n, st))
                rows.append(row)
        for w in caught:
            captured.append(f"{w.category.__name__}: {w.message}")
    return {"kind": kind, "rows": rows, "warnings": captured}


def finite_results(rows: list[dict[str, Any]]) -> bool:
    return all(
        r["phi_s"] is not None and np.isfinite(r["phi_s"])
        for r in rows
    )


def run() -> dict[str, Any]:
    if not any(commit in str(pyphi.__version__) for commit in (PYPHI_COMMIT[:9], "+g4abcfc99e", "+g4abcfc99", "+g00b5adaf4", "+g00b5adaf")):
        raise RuntimeError(f"Expected PyPhi PR #187 {PYPHI_COMMIT}, got {pyphi.__version__}")

    architectures: list[dict[str, Any]] = []
    tasks: list[tuple[str, int, str, str]] = []
    for n in NS:
        a, b = pods_for(n)
        for arch in ARCHITECTURES:
            parents = parents_for(n, arch)
            rank = gf2_rank(n, parents)
            architectures.append({
                "n": n,
                "architecture": arch,
                "parents": parents,
                "delegates": [] if arch in (
                    "extractive_hub_platform", "peer_commons_no_platform"
                ) else [1, 1 + (n - 1) // 2],
                "pod_a": a,
                "pod_b": b,
                **topology(n, parents),
                "gf2_rank": rank,
                "gf2_nullity": n - rank,
                "inert_declared_links": {
                    mech: effective_dependencies(n, parents, mech)["inert_declared_links"]
                    for mech in MECHANISMS
                },
            })
            for mech in MECHANISMS:
                tasks.append(("primary", n, arch, mech))
                if n <= 6:
                    tasks.append(("formalism_2023", n, arch, mech))
            if arch in ("extractive_hub_platform", "algorithmic_gatekeeper_two_way"):
                tasks.append(("copy_control", n, arch, "conformist_copy_control"))
            if arch == "peer_commons_no_platform":
                for mech in MECHANISMS:
                    tasks.append(("peer_subset", n, arch, mech))

    results = []
    for task in tasks:
        results.append(worker(task))

    grouped: dict[str, list[dict[str, Any]]] = {
        k: [] for k in ("primary", "formalism_2023", "copy_control", "peer_subset")
    }
    warning_messages: list[str] = []
    for result in results:
        grouped[result["kind"]].extend(result["rows"])
        warning_messages.extend(result["warnings"])

    rows = grouped["primary"]
    comparison = grouped["formalism_2023"]
    copy_rows = grouped["copy_control"]
    peer_rows = grouped["peer_subset"]

    def key(r: dict[str, Any]) -> tuple[Any, ...]:
        return (r["n"], r["mechanism"], r["architecture"], r["state"])

    old = {key(r): r for r in comparison}
    formalism_changes = []
    for r in rows:
        if key(r) not in old:
            continue
        prev = old[key(r)]
        p26 = r["phi_s"] > PHI_TOL
        p23 = prev["phi_s"] > PHI_TOL
        if p26 != p23:
            formalism_changes.append({
                "n": r["n"],
                "architecture": r["architecture"],
                "mechanism": r["mechanism"],
                "state": r["state"],
                "phi_s_2023": prev["phi_s"],
                "phi_s_2026": r["phi_s"],
            })

    index = {key(r): r for r in rows}
    copy_index = {key(r): r for r in copy_rows}
    peer_index = {(r["n"], r["mechanism"], r["state"]): r for r in peer_rows}

    phi_table: dict[str, Any] = {}
    for n in NS:
        for mech in MECHANISMS:
            for sname in STATE_NAMES:
                phi_table[f"n{n}_{mech}_{sname}"] = {
                    arch: index[(n, mech, arch, sname)]["phi_s"] for arch in ARCHITECTURES
                }

    aggregates: list[dict[str, Any]] = []
    for arch in ARCHITECTURES:
        for mech in MECHANISMS:
            group = [r for r in rows if r["architecture"] == arch and r["mechanism"] == mech]
            small = [r for r in group if r["n"] <= 6]
            capture_changes = []
            for n in NS:
                c = index[(n, mech, arch, "consensus")]["phi_s"]
                p = index[(n, mech, arch, "platform_capture_shock")]["phi_s"]
                capture_changes.append(clean_float(p - c, 8))
            aggregates.append({
                "architecture": arch,
                "mechanism": mech,
                "n_evaluations": len(group),
                "n_positive_phi_s": sum(r["phi_s"] > PHI_TOL for r in group),
                "n_small_evaluations": len(small),
                "n_small_unified_maximal_complex": sum(r["maximal_complex_unified"] for r in small),
                "capture_minus_consensus_phi_s": dict(zip((str(n) for n in NS), capture_changes)),
            })

    small_all = [r for r in rows if r["n"] <= 6]
    ext = [r for r in small_all if r["architecture"] == "extractive_hub_platform"]
    commons = [r for r in small_all if r["architecture"] == "peer_commons_no_platform"]
    fed = [r for r in small_all if r["architecture"] == "federated_protocol_co_governance"]
    gate = [r for r in small_all if r["architecture"] == "algorithmic_gatekeeper_two_way"]
    ext_copy = [r for r in copy_rows if r["n"] <= 6 and r["architecture"] == "extractive_hub_platform"]

    def only_platform(r: dict[str, Any]) -> bool:
        return (
            r["maximal_complex_units"] == [0]
            and [c["units"] for c in r["complexes"]] == [[0]]
        )

    parity_rows = [r for r in rows if r["mechanism"] == "deliberative_parity"]
    arch_index = {(a["n"], a["architecture"]): a for a in architectures}
    parity_matches = sum(
        (r["phi_s"] > PHI_TOL)
        == (
            len(arch_index[(r["n"], r["architecture"])]["strongly_connected_components"]) == 1
            and r["gf2_state_in_image"]
        )
        for r in parity_rows
    )

    hypotheses = {
        "extractive_only_platform_complex": {
            "matches": sum(only_platform(r) for r in ext),
            "total": len(ext),
        },
        "extractive_copy_control_only_platform_complex": {
            "matches": sum(only_platform(r) for r in ext_copy),
            "total": len(ext_copy),
        },
        "gatekeeper_platform_two_representatives_maximal": {
            "matches": sum(
                r["maximal_complex_units"] == [0, 1, 1 + (r["n"] - 1) // 2] for r in gate
            ),
            "total": len(gate),
        },
        "commons_all_peers_maximal_platform_separate": {
            "matches": sum(
                r["maximal_complex_units"] == list(range(1, r["n"]))
                and not any(
                    0 in c["units"] and len(c["units"]) > 1 for c in r["complexes"]
                )
                for r in commons
            ),
            "total": len(commons),
        },
        "federated_unified": {
            "matches": sum(r["maximal_complex_unified"] for r in fed),
            "total": len(fed),
        },
        "federated_capture_unified": {
            "matches": sum(
                r["maximal_complex_unified"]
                for r in fed if r["state"] == "platform_capture_shock"
            ),
            "total": sum(r["state"] == "platform_capture_shock" for r in fed),
        },
        "parity_positive_iff_strongly_connected_and_in_gf2_image": {
            "matches": parity_matches,
            "total": len(parity_rows),
        },
    }

    large = [r for r in rows if r["n"] > 6]
    all_rows = rows + comparison + copy_rows + peer_rows
    assert len(rows) == len(NS) * len(ARCHITECTURES) * len(MECHANISMS) * len(STATE_NAMES)
    assert finite_results(all_rows)

    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        relation_computation = str(getattr(
            pyphi.config.relation_computation, "name", pyphi.config.relation_computation
        )).upper()

    return {
        "study": "pyphi2_algorithmic_platform_intermediation",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "mip_search": {str(n): ("EXACT" if n <= 6 else "UPPER_BOUND") for n in NS},
        "relation_computation": relation_computation,
        "epsilon": EPS,
        "n_values": list(NS),
        "architectures": list(ARCHITECTURES),
        "mechanisms": list(MECHANISMS),
        "states": list(STATE_NAMES),
        "state_definitions": {
            "consensus": "all units 1",
            "peer_dissent_1": "peer 1 is 0; platform and all other peers are 1",
            "platform_capture_shock": "platform 0 is 0; all peers are 1",
        },
        "notes": {
            "state_coverage": "Three selected states per architecture, mechanism and size; not an average over the full state space.",
            "partition_score": "Normalized partition score. IIT 4.0 selects the partition with the minimum normalized score; raw phi_s values alone do not establish bound violations.",
            "specified_state_certified": "Raw value preserved. None means exhaustive comparison of specified states or an early null analysis; True means certified.",
            "platform_capture_shock": "A one-bit initial-state perturbation of the platform, not a permanent change to its update rule.",
            "copy_control": "Supplementary conformist control: peers of the two star architectures copy the platform. All other units retain majority voting.",
            "complexes": "Only complexes with phi > 1e-9 are listed. Maximal complex is recorded as returned by PyPhi.",
        },
        "headlines": {
            "n_evaluations": len(rows),
            "n_supplementary_evaluations": len(all_rows) - len(rows),
            "n_large_evaluations": len(large),
            "large_certified_or_exhaustive": sum(r["certified_or_exhaustive"] for r in large),
            "all_certified_or_exhaustive": all(r["certified_or_exhaustive"] for r in all_rows),
            "n_positive_phi_s": sum(r["phi_s"] > PHI_TOL for r in rows),
            "warnings": sorted(set(warning_messages)),
            "phi_s": phi_table,
            "peer_commons_subset_phi_s": {
                f"n{n}_{mech}": {
                    sname: peer_index[(n, mech, sname)]["phi_s"] for sname in STATE_NAMES
                }
                for n in NS for mech in MECHANISMS
            },
            "copy_control_phi_s": {
                f"n{n}_{arch}": {
                    sname: copy_index[(n, "conformist_copy_control", arch, sname)]["phi_s"]
                    for sname in STATE_NAMES
                }
                for n in NS
                for arch in ("extractive_hub_platform", "algorithmic_gatekeeper_two_way")
            },
            "aggregates": aggregates,
            "hypotheses": hypotheses,
            "formalism_positive_zero_disagreements": formalism_changes,
        },
        "architecture_parents": architectures,
        "rows": rows,
        "formalism_comparison_2023": comparison,
        "conformist_copy_control": copy_rows,
        "peer_commons_subset": peer_rows,
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2, allow_nan=False) + "\n")
    print(json.dumps({
        "n_evaluations": res["headlines"]["n_evaluations"],
        "n_supplementary_evaluations": res["headlines"]["n_supplementary_evaluations"],
        "all_certified_or_exhaustive": res["headlines"]["all_certified_or_exhaustive"],
        "warnings": res["headlines"]["warnings"],
    }, indent=2))
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
