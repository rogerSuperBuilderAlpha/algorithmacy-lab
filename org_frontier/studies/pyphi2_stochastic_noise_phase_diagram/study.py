#!/usr/bin/env python3
"""Parallel Wave 5B: Stochastic Noise and Temperature Phase Diagram.

Sweeps independent flip probability epsilon from deterministic (0) to independent
coin flips (0.5) across four topologies, two mechanisms, two states, and n = 5, 16
under IIT_4_0_2026. Supplementary controls compare IIT_4_0_2023 at low noise and a
Glauber temperature formulation of the conformist Ising mechanism.
"""

from __future__ import annotations

import json
import math
import os
import sys
import time
import warnings
from collections import Counter
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi
from pyphi.exceptions import StateUnreachableForwardsError

pyphi.config.progress_bars = False

PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
EPSILONS = (0.0, 0.001, 0.01, 0.02, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50)
LIMIT_EPSILONS = (0.000001,)
BIG_PHI_EPSILONS = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
TOPOLOGIES = ("coercive_one_way", "flat_ring", "mobius_heterarchy", "complete_graph")
MECHANISMS = ("conformist_ising", "deliberative_parity")
TOL = 1e-12


def topology_parents(n: int, topology: str) -> list[list[int]]:
    """Return the parent units of each unit."""
    parents: list[list[int]] = []
    for u in range(n):
        if topology == "coercive_one_way":
            # Controller 0 retains its state. Subordinates only hear from lower
            # indices and themselves, so every subordinate is downstream.
            p = [0] if u == 0 else [0, u - 1, u]
        elif topology == "flat_ring":
            p = [u, (u - 1) % n, (u + 1) % n]
        elif topology == "mobius_heterarchy":
            p = [u, (u + 1) % n, (u + n // 2) % n]
        elif topology == "complete_graph":
            # n = 16 uses a four-parent dense ring to keep fan-in tractable.
            p = list(range(n)) if n == 5 else [u, (u - 1) % n, (u + 1) % n, (u + n // 2) % n]
        else:
            raise ValueError(f"Unknown topology: {topology}")
        parents.append(sorted(set(p)))
    return parents


def state_for(n: int, d: int) -> tuple[int, ...]:
    return (1,) * n if d == 0 else (1,) * (n - 1) + (0,)


def build_substrate(n: int, topology: str, mechanism: str, epsilon: float) -> pyphi.Substrate:
    parents = topology_parents(n, topology)
    factors: list[np.ndarray] = []
    for u, p in enumerate(parents):
        shape = (2,) * len(p)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for x in np.ndindex(shape):
            if mechanism == "deliberative_parity":
                bit = sum(x) % 2
            else:
                if 2 * sum(x) > len(x):
                    bit = 1
                elif 2 * sum(x) < len(x):
                    bit = 0
                else:
                    bit = x[p.index(u)]  # Even-sized vote tie: retain own state.
            if mechanism == "glauber_ising" and 0.0 < epsilon < 0.5:
                # A unanimous neighborhood of 3 flips with probability epsilon.
                # For other sizes this remains a monotone temperature control.
                beta = math.log((1.0 - epsilon) / epsilon) / 6.0
                z = sum(2 * v - 1 for v in x)
                arg = 2.0 * beta * z
                prob1 = 1.0 / (1.0 + math.exp(-arg)) if arg >= 0 else (
                    math.exp(arg) / (1.0 + math.exp(arg))
                )
            else:
                prob1 = (1.0 - epsilon) if bit else epsilon
            arr[x + (0,)] = 1.0 - prob1
            arr[x + (1,)] = prob1
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def preset_for(formalism: str) -> Any:
    return pyphi.iit4_2026 if formalism == "IIT_4_0_2026" else pyphi.iit4_2023


def evaluate(
    sub: pyphi.Substrate, n: int, topology: str, mechanism: str, epsilon: float, d: int
) -> dict[str, Any]:
    row: dict[str, Any] = {
        "n": n,
        "topology": topology,
        "mechanism": mechanism,
        "epsilon": epsilon,
        "d": d,
        "mip_search": "EXACT" if n == 5 else "UPPER_BOUND",
    }
    try:
        sia = sub.sia(state_for(n, d))
    except StateUnreachableForwardsError:
        row.update({
            "status": "unreachable_state",
            "phi_s": None,
            "partition_score": None,
            "partition_score_raw": None,
            "normalized_phi": None,
            "pre_specificity_phi": None,
            "specified_state_certified": None,
            "certification_status": "unreachable_state",
            "null_reasons": [],
            "effective_mip_search": None,
            "num_parts": None,
            "cut_connections": None,
        })
        return row

    reasons = [getattr(r, "name", str(r)) for r in (sia.reasons or [])]
    raw_score = sia.partition_score
    if raw_score is None and float(sia.phi) != 0.0:
        raise ValueError("Missing partition score for nonzero phi_s")
    cert = sia.specified_state_certified
    if cert is True:
        cert_status = "certified"
    elif cert is False:
        cert_status = "uncertified"
    elif raw_score is None:
        cert_status = "null_analysis"
    else:
        cert_status = "exhaustive_comparison"
    row.update({
        "status": "ok",
        "phi_s": float(sia.phi),
        # Null analyses have no partition score; record their value as zero and
        # preserve the original null separately.
        "partition_score": 0.0 if raw_score is None else float(raw_score),
        "partition_score_raw": None if raw_score is None else float(raw_score),
        "normalized_phi": float(sia.normalized_phi),
        "pre_specificity_phi": (
            None if sia.pre_specificity_phi is None else float(sia.pre_specificity_phi)
        ),
        "specified_state_certified": cert,
        "certification_status": cert_status,
        "null_reasons": reasons,
        "effective_mip_search": None if sia.mip_search is None else str(sia.mip_search),
        "num_parts": None if raw_score is None else int(sia.partition.num_parts),
        "cut_connections": (
            None if raw_score is None else int(sia.partition.num_connections_cut())
        ),
    })
    return row


def diff(a: float | None, b: float | None) -> float | None:
    return None if a is None or b is None else b - a


def ratio(a: float | None, b: float | None) -> float | None:
    if a is None or b is None or b <= 0.0:
        return None
    return a / b


def compare(
    left: dict[str, Any], right: dict[str, Any]
) -> dict[str, Any]:
    a, b = left["phi_s"], right["phi_s"]
    if a is None or b is None:
        outcome = "undefined"
    elif a > b + TOL:
        outcome = "mobius_parity_higher"
    elif a < b - TOL:
        outcome = "mobius_parity_lower"
    else:
        outcome = "tie"
    return {
        "mobius_parity_phi_s": a,
        "comparison_phi_s": b,
        "difference": diff(b, a),
        "ratio": ratio(a, b),
        "outcome": outcome,
        "mobius_parity_partition_score": left["partition_score"],
        "comparison_partition_score": right["partition_score"],
        "partition_score_ratio": ratio(left["partition_score"], right["partition_score"]),
    }


def run() -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    legacy: list[dict[str, Any]] = []
    glauber: list[dict[str, Any]] = []
    limits: list[dict[str, Any]] = []
    big: list[dict[str, Any]] = []
    big_limit: list[dict[str, Any]] = []
    boundary: list[dict[str, Any]] = []
    captured: set[str] = set()

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        for n in (5, 16):
            solver = "EXACT" if n == 5 else "UPPER_BOUND"
            for topology in TOPOLOGIES:
                for mechanism in MECHANISMS:
                    for epsilon in EPSILONS:
                        sub = build_substrate(n, topology, mechanism, epsilon)
                        for d in (0, 1):
                            with pyphi.config.override(pyphi.iit4_2026, mip_search=solver):
                                rows.append(evaluate(sub, n, topology, mechanism, epsilon, d))
                            if epsilon < 0.10:
                                with pyphi.config.override(pyphi.iit4_2023, mip_search=solver):
                                    legacy.append(evaluate(sub, n, topology, mechanism, epsilon, d))
                            if (
                                n == 5
                                and d == 0
                                and topology in ("mobius_heterarchy", "flat_ring")
                                and epsilon in BIG_PHI_EPSILONS
                            ):
                                with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
                                    analysis = pyphi.analyze(sub, state_for(n, d), formalism="IIT_4_0_2026")
                                    phi_s = float(analysis.phi)
                                    big_phi = float(analysis.big_phi)
                                    big.append({
                                        "n": n,
                                        "topology": topology,
                                        "mechanism": mechanism,
                                        "epsilon": epsilon,
                                        "d": d,
                                        "phi_s": phi_s,
                                        "partition_score": rows[-1]["partition_score"],
                                        "big_phi": big_phi,
                                        "big_phi_gated_on_positive_phi_s": big_phi if phi_s > 0 else 0.0,
                                        "n_distinctions": int(len(analysis.distinctions)),
                                        "n_relations": int(analysis.relations.num_relations()),
                                        "relation_computation": str(pyphi.config.relation_computation),
                                    })

                for epsilon in EPSILONS:
                    sub = build_substrate(n, topology, "glauber_ising", epsilon)
                    with pyphi.config.override(pyphi.iit4_2026, mip_search=solver):
                        for d in (0, 1):
                            glauber.append(
                                evaluate(sub, n, topology, "glauber_ising", epsilon, d)
                            )

                for mechanism in MECHANISMS:
                    for epsilon in LIMIT_EPSILONS:
                        sub = build_substrate(n, topology, mechanism, epsilon)
                        with pyphi.config.override(pyphi.iit4_2026, mip_search=solver):
                            for d in (0, 1):
                                limits.append(evaluate(sub, n, topology, mechanism, epsilon, d))
        # Follow-up checks for boundaries observed in the primary grid.
        with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
            for topology in ("flat_ring", "mobius_heterarchy"):
                for mechanism in MECHANISMS:
                    pair: dict[str, Any] = {
                        "n": 5, "topology": topology, "mechanism": mechanism, "d": 0,
                        "epsilon": 0.000001,
                    }
                    sub = build_substrate(5, topology, mechanism, 0.000001)
                    a = pyphi.analyze(sub, state_for(5, 0), formalism="IIT_4_0_2026")
                    base = next(
                        b for b in big if b["topology"] == topology
                        and b["mechanism"] == mechanism and b["epsilon"] == 0.0
                    )
                    a0 = pyphi.analyze(
                        build_substrate(5, topology, mechanism, 0.0),
                        state_for(5, 0), formalism="IIT_4_0_2026",
                    )

                    def effect_purviews(analysis: Any) -> dict[str, list[int]]:
                        return {
                            ",".join(str(int(u)) for u in d.mechanism): (
                                [] if d.effect is None else [int(u) for u in d.effect.purview]
                            )
                            for d in analysis.distinctions
                        }

                    e0, e1 = effect_purviews(a0), effect_purviews(a)
                    pair.update({
                        "big_phi_epsilon_0": base["big_phi"],
                        "big_phi_epsilon_0_000001": float(a.big_phi),
                        "n_distinctions_epsilon_0": base["n_distinctions"],
                        "n_distinctions_epsilon_0_000001": int(len(a.distinctions)),
                        "n_relations_epsilon_0": base["n_relations"],
                        "n_relations_epsilon_0_000001": int(a.relations.num_relations()),
                        "n_changed_effect_purviews": sum(
                            e0.get(k) != e1.get(k) for k in sorted(set(e0) | set(e1))
                        ),
                    })
                    big_limit.append(pair)
            for epsilon in (0.25, 0.26):
                sub = build_substrate(5, "complete_graph", "deliberative_parity", epsilon)
                boundary.append(evaluate(
                    sub, 5, "complete_graph", "deliberative_parity", epsilon, 0
                ))
        for w in caught:
            captured.add(f"{w.category.__name__}: {w.message}")

    index = {
        (r["n"], r["topology"], r["mechanism"], r["epsilon"], r["d"]): r
        for r in rows + glauber + limits
    }

    def get(n: int, t: str, m: str, e: float, d: int) -> dict[str, Any]:
        return index[n, t, m, e, d]

    continuity: list[dict[str, Any]] = []
    curves: list[dict[str, Any]] = []
    comparisons: list[dict[str, Any]] = []
    agreement: list[dict[str, Any]] = []

    for n in (5, 16):
        for t in TOPOLOGIES:
            for m in MECHANISMS + ("glauber_ising",):
                for d in (0, 1):
                    a = get(n, t, m, 0.0, d)
                    b = get(n, t, m, 0.001, d)
                    continuity.append({
                        "n": n, "topology": t, "mechanism": m, "d": d,
                        "status_epsilon_0": a["status"],
                        "phi_s_epsilon_0": a["phi_s"],
                        "phi_s_epsilon_0_001": b["phi_s"],
                        "delta_phi_s": diff(a["phi_s"], b["phi_s"]),
                        "partition_score_epsilon_0": a["partition_score"],
                        "partition_score_epsilon_0_001": b["partition_score"],
                        "delta_partition_score": diff(a["partition_score"], b["partition_score"]),
                    })
                    curve = [get(n, t, m, e, d) for e in EPSILONS]
                    defined = [r for r in curve if r["phi_s"] is not None]
                    peak = max(defined, key=lambda r: r["phi_s"])
                    increases = []
                    score_increases = []
                    for left, right in zip(curve, curve[1:]):
                        if left["phi_s"] is not None and right["phi_s"] is not None:
                            if right["phi_s"] > left["phi_s"] + TOL:
                                increases.append([left["epsilon"], right["epsilon"]])
                            if right["partition_score"] > left["partition_score"] + TOL:
                                score_increases.append([left["epsilon"], right["epsilon"]])
                    curves.append({
                        "n": n, "topology": t, "mechanism": m, "d": d,
                        "phi_s": [r["phi_s"] for r in curve],
                        "partition_score": [r["partition_score"] for r in curve],
                        "peak_phi_s": peak["phi_s"],
                        "peak_epsilon": peak["epsilon"] if peak["phi_s"] > 0 else None,
                        "phi_s_fraction_of_peak": [
                            ratio(r["phi_s"], peak["phi_s"]) for r in curve
                        ],
                        "increasing_phi_s_intervals": increases,
                        "increasing_partition_score_intervals": score_increases,
                        "positive_interior_epsilons": [
                            r["epsilon"] for r in curve
                            if 0 < r["epsilon"] < 0.5 and r["phi_s"] is not None and r["phi_s"] > 0
                        ],
                    })
            for d in (0, 1):
                for e in EPSILONS:
                    mob = get(n, "mobius_heterarchy", "deliberative_parity", e, d)
                    comparisons.append({
                        "n": n, "comparison_topology": t, "d": d, "epsilon": e,
                        "against_majority": compare(mob, get(n, t, "conformist_ising", e, d)),
                        "against_glauber_ising": compare(mob, get(n, t, "glauber_ising", e, d)),
                        "against_parity": compare(mob, get(n, t, "deliberative_parity", e, d)),
                    })

    for r in legacy:
        p = get(r["n"], r["topology"], r["mechanism"], r["epsilon"], r["d"])
        agreement.append({
            "n": r["n"], "topology": r["topology"], "mechanism": r["mechanism"],
            "epsilon": r["epsilon"], "d": r["d"],
            "phi_s_2023": r["phi_s"], "phi_s_2026": p["phi_s"],
            "partition_score_2023": r["partition_score"],
            "partition_score_2026": p["partition_score"],
        })

    interior = [c for c in comparisons if 0.0 < c["epsilon"] < 0.5]
    dominance: dict[str, Any] = {}
    for key in ("against_majority", "against_glauber_ising", "against_parity"):
        same = [c for c in interior if c["comparison_topology"] == "mobius_heterarchy"]
        all_counts = dict(sorted(Counter(c[key]["outcome"] for c in interior).items()))
        same_counts = dict(sorted(Counter(c[key]["outcome"] for c in same).items()))
        dominance[key] = {
            "same_topology": same_counts,
            "all_topologies": all_counts,
            "mobius_parity_strictly_higher_on_same_topology": all(
                c[key]["outcome"] == "mobius_parity_higher" for c in same
            ),
            "lower_cases": [
                {"n": c["n"], "comparison_topology": c["comparison_topology"],
                 "d": c["d"], "epsilon": c["epsilon"],
                 "difference": c[key]["difference"]}
                for c in interior if c[key]["outcome"] == "mobius_parity_lower"
            ],
        }

    random_rows = [r for r in rows + glauber if r["epsilon"] == 0.5]
    large = [r for r in rows if r["n"] == 16]
    numerical: list[dict[str, Any]] = []
    for r in rows + legacy + glauber + limits:
        for key in ("phi_s", "partition_score"):
            v = r[key]
            if v is not None and (not math.isfinite(v) or v < 0.0):
                numerical.append({k: r[k] for k in (
                    "n", "topology", "mechanism", "epsilon", "d"
                )} | {"field": key, "value": str(v)})

    primary_continuity = [
        c for c in continuity if c["mechanism"] in MECHANISMS
    ]
    defined_cont = [c for c in primary_continuity if c["delta_phi_s"] is not None]
    headlines = {
        "n_primary_evaluations": len(rows),
        "n_primary_defined": sum(r["status"] == "ok" for r in rows),
        "unreachable_primary_cases": [
            {k: r[k] for k in ("n", "topology", "mechanism", "epsilon", "d")}
            for r in rows if r["status"] != "ok"
        ],
        "continuity_n_defined": len(defined_cont),
        "max_abs_continuity_delta_phi_s": max(abs(c["delta_phi_s"]) for c in defined_cont),
        "max_abs_continuity_delta_partition_score": max(
            abs(c["delta_partition_score"]) for c in defined_cont
        ),
        "epsilon_0_50_primary_count": sum(r["epsilon"] == 0.5 for r in rows),
        "epsilon_0_50_primary_exact_zero_count": sum(
            r["epsilon"] == 0.5 and r["phi_s"] == 0.0 and r["partition_score"] == 0.0
            for r in rows
        ),
        "epsilon_0_50_all_exact_zero": all(
            r["phi_s"] == 0.0 and r["partition_score"] == 0.0 for r in random_rows
        ),
        "n16_primary_count": len(large),
        "n16_certification_counts": dict(sorted(Counter(
            r["certification_status"] for r in large
        ).items())),
        "n16_no_uncertified_flag_count": sum(
            r["status"] == "ok" and r["specified_state_certified"] is not False
            for r in large
        ),
        "n16_glauber_certification_counts": dict(sorted(Counter(
            r["certification_status"] for r in glauber if r["n"] == 16
        ).items())),
        "dominance": dominance,
        "numerical_violations": numerical,
        "warnings": sorted(captured),
        "n_big_phi_evaluations": len(big),
    }

    return {
        "study": "pyphi2_stochastic_noise_phase_diagram",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "mip_search": {"5": "EXACT", "16": "UPPER_BOUND"},
        "relation_computation": "ANALYTICAL",
        "epsilon_grid": list(EPSILONS),
        "state_definitions": {
            "d0": "all units 1",
            "d1": "last unit (n - 1) flipped to 0; all other units 1",
        },
        "topology_definitions": {
            str(n): {
                t: {
                    "description": (
                        ("all-to-all complete graph" if n == 5 else
                         "four-parent dense ring; not all-to-all")
                        if t == "complete_graph" else t
                    ),
                    "parents_of_unit_0": topology_parents(n, t)[0],
                    "fan_in_values": sorted({len(p) for p in topology_parents(n, t)}),
                    "parents": topology_parents(n, t),
                }
                for t in TOPOLOGIES
            }
            for n in (5, 16)
        },
        "notes": {
            "partition_score": (
                "Normalized partition score before the intrinsic-information requirement. "
                "Null analyses are recorded as partition_score = 0; partition_score_raw "
                "preserves the original null."
            ),
            "unreachable_state": (
                "A deterministic state with no predecessor is undefined in PyPhi and is "
                "stored as null, not as zero."
            ),
            "specified_state_certified": (
                "Raw value preserved. On PR #187, None means specified states were compared "
                "exhaustively for a non-null analysis (n = 16 has fewer than 2^20 states), "
                "or the analysis returned early as a null analysis. Certification concerns "
                "specified states, not optimality of the UPPER_BOUND partition."
            ),
            "glauber_ising": (
                "Supplementary control: P(1) = sigmoid((log((1-epsilon)/epsilon) / 3) * "
                "sum over parents of (2*x_p - 1)), with deterministic majority at epsilon=0 "
                "and independent coin flips at epsilon=0.5."
            ),
            "temperature": (
                "A binary symmetric flip probability corresponds to "
                "T = 2 / log((1-epsilon)/epsilon) for a single aligned spin, "
                "ranging from 0 at epsilon=0 to infinity at epsilon=0.5."
            ),
            "relations": "n_relations is an analytical combinatorial count.",
        },
        "headlines": headlines,
        "curves": curves,
        "continuity": continuity,
        "comparisons": comparisons,
        "rows": rows,
        "limit_probe_rows": limits,
        "formalism_comparison_low_noise": agreement,
        "glauber_ising_rows": glauber,
        "big_phi_rows": big,
        "big_phi_limit_probes": big_limit,
        "complete_graph_boundary_probes": boundary,
    }


def main() -> int:
    started = time.perf_counter()
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2, allow_nan=False) + '\n')
    print(json.dumps(res["headlines"], indent=2))
    print(f"Wrote {out_path} in {time.perf_counter() - started:.2f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
