#!/usr/bin/env python3
"""Parallel Wave 11C Study: Causal emergence gap between macro and micro grains.

Measures Delta_CE = phi_s(Macro) - phi_s(Micro) with the native PyPhi PR #187
macro API (pyphi.macro.MacroUnit, coarse_grain, MacroSystem.from_micro) under
IIT_4_0_2026 with mip_search EXACT. Micro substrates have n_micro = 4 or 6 units
grouped into pairs (2k, 2k+1). Each pair is coarse-grained by OR, AND, or XOR.
"""

from __future__ import annotations

import json
import os
import warnings
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_var, "1")

import numpy as np
import pyphi
from pyphi.macro import MacroSystem, MacroUnit, coarse_grain

pyphi.config.progress_bars = False
pyphi.config.parallel = False

N_MICROS = (4, 6)
EPSILONS = (0.05, 0.15, 0.25, 0.35)
FAMILIES = (
    "redundant_deliberative_pairs",
    "coercive_one_way_micro",
    "conformist_ising_micro",
)
# coarse_grain(2, on_counts): the macro unit is 1 when this many constituents are 1.
RULES = {
    "OR": (1, 2),
    "AND": (2,),
    "XOR": (1,),
}
STATES = (0, 1)
BLOCK_READOUT = "OR"
PHI_TOL = 1e-9
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"


def blocks(n: int) -> list[tuple[int, int]]:
    return [(2 * k, 2 * k + 1) for k in range(n // 2)]


def build_substrate(n: int, family: str, eps: float) -> pyphi.Substrate:
    """Factored micro substrate. Each micro unit flips its intended bit with probability eps."""
    M = n // 2
    factors = []
    parents = []
    for u in range(n):
        k = u // 2
        if family == "redundant_deliberative_pairs":
            # Every micro unit reads all micro units. Its intended bit is the parity
            # of the block readouts OR(2j, 2j+1) over all M macro blocks.
            ps = list(range(n))

            def f(x: tuple[int, ...]) -> int:
                return sum(int(x[2 * j] or x[2 * j + 1]) for j in range(M)) % 2

        elif family == "coercive_one_way_micro":
            # Block 0 is the controller. Every micro unit, controller copies included,
            # takes the controller block readout OR(0, 1). Blocks 1..M-1 never feed back.
            ps = [0, 1]

            def f(x: tuple[int, ...]) -> int:
                return int(x[0] or x[1])

        elif family == "conformist_ising_micro":
            # Strict majority of all micro units (ties go to 0), symmetric.
            ps = list(range(n))

            def f(x: tuple[int, ...]) -> int:
                return int(2 * sum(x) > len(x))

        else:
            raise ValueError(family)
        parents.append(ps)
        shape = (2,) * len(ps)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for x in np.ndindex(shape):
            bit = f(tuple(int(v) for v in x))
            p1 = 1.0 - eps if bit else eps
            arr[x] = (1.0 - p1, p1)
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def micro_state(n: int, d: int) -> tuple[int, ...]:
    return (1,) * n if d == 0 else (0, 0) + (1,) * (n - 2)


def macro_units(n: int, rule: str) -> list[MacroUnit]:
    mapping = coarse_grain(2, list(RULES[rule]))
    return [MacroUnit(pair, update_grain=1, mapping=mapping) for pair in blocks(n)]


def reverse_links_to_controller(substrate: pyphi.Substrate) -> int:
    cm = np.asarray(substrate.cm)
    # cm[i, j] = 1 means i influences j.
    return int(sum(cm[i, j] for i in range(2, cm.shape[0]) for j in (0, 1)))


def sia_values(system: Any) -> dict[str, Any]:
    sia = system.sia()
    score = sia.partition_score
    reasons = [str(r).split(".")[-1].split(":")[0] for r in (getattr(sia, "reasons", None) or [])]
    return {
        "phi_s": round(float(sia.phi), 10),
        "partition_score": None if score is None else round(float(score), 10),
        "null_reasons": reasons,
    }


def score_or_zero(v: float | None) -> float:
    return 0.0 if v is None else float(v)


def run() -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    warning_messages: set[str] = set()
    structures = []
    for n in N_MICROS:
        for family in FAMILIES:
            sub = build_substrate(n, family, EPSILONS[0])
            structures.append(
                {
                    "n_micro": n,
                    "family": family,
                    "blocks": [list(b) for b in blocks(n)],
                    "cm": np.asarray(sub.cm).astype(int).tolist(),
                    "reverse_links_from_blocks_1_to_block_0": reverse_links_to_controller(sub),
                }
            )
    for n in N_MICROS:
        for family in FAMILIES:
            for eps in EPSILONS:
                sub = build_substrate(n, family, eps)
                for d in STATES:
                    st = micro_state(n, d)
                    with warnings.catch_warnings(record=True) as caught:
                        warnings.simplefilter("always")
                        micro = sia_values(pyphi.System(sub, st))
                    warning_messages.update(str(w.message) for w in caught)
                    for rule in RULES:
                        units = macro_units(n, rule)
                        with warnings.catch_warnings(record=True) as caught:
                            warnings.simplefilter("always")
                            ms = MacroSystem.from_micro(sub, units, st)
                            macro = sia_values(ms)
                        warning_messages.update(str(w.message) for w in caught)
                        delta = round(macro["phi_s"] - micro["phi_s"], 10)
                        ratio = (
                            round(macro["phi_s"] / micro["phi_s"], 10)
                            if micro["phi_s"] > PHI_TOL
                            else None
                        )
                        rows.append(
                            {
                                "n_micro": n,
                                "n_macro": n // 2,
                                "family": family,
                                "coarse_grain_rule": rule,
                                "eps": eps,
                                "d": d,
                                "micro_state": list(st),
                                "macro_state": [int(v) for v in ms.state],
                                "phi_s_micro": micro["phi_s"],
                                "partition_score_micro": micro["partition_score"],
                                "micro_null_reasons": micro["null_reasons"],
                                "phi_s_macro": macro["phi_s"],
                                "partition_score_macro": macro["partition_score"],
                                "macro_null_reasons": macro["null_reasons"],
                                "delta_ce_phi_s": delta,
                                "delta_ce_score": round(
                                    score_or_zero(macro["partition_score"])
                                    - score_or_zero(micro["partition_score"]),
                                    10,
                                ),
                                "phi_s_macro_over_micro": ratio,
                                "causal_emergence": bool(macro["phi_s"] > micro["phi_s"] + PHI_TOL),
                            }
                        )

    def subset(**kw: Any) -> list[dict[str, Any]]:
        return [r for r in rows if all(r[k] == v for k, v in kw.items())]

    redundant = subset(family="redundant_deliberative_pairs")
    best = max(redundant, key=lambda r: r["delta_ce_phi_s"])
    by_eps = []
    for eps in EPSILONS:
        sel = [r for r in redundant if r["eps"] == eps]
        b = max(sel, key=lambda r: r["delta_ce_phi_s"])
        finite = [r["phi_s_macro_over_micro"] for r in sel if r["phi_s_macro_over_micro"] is not None]
        by_eps.append(
            {
                "eps": eps,
                "max_delta_ce_phi_s": b["delta_ce_phi_s"],
                "max_at": {k: b[k] for k in ("n_micro", "coarse_grain_rule", "d")},
                "max_finite_ratio": max(finite) if finite else None,
                "micro_phi_s_positive_cases": sum(r["phi_s_micro"] > PHI_TOL for r in sel),
                "causal_emergence_cases": sum(r["causal_emergence"] for r in sel),
                "cases": len(sel),
            }
        )
    by_rule = []
    for rule in RULES:
        sel = [r for r in redundant if r["coarse_grain_rule"] == rule]
        by_rule.append(
            {
                "coarse_grain_rule": rule,
                "max_delta_ce_phi_s": max(r["delta_ce_phi_s"] for r in sel),
                "causal_emergence_cases": sum(r["causal_emergence"] for r in sel),
                "cases": len(sel),
            }
        )

    coercive = subset(family="coercive_one_way_micro")
    conformist = subset(family="conformist_ising_micro")

    def family_summary(sel: list[dict[str, Any]]) -> dict[str, Any]:
        b = max(sel, key=lambda r: r["delta_ce_phi_s"])
        return {
            "cases": len(sel),
            "micro_phi_s_positive_cases": sum(r["phi_s_micro"] > PHI_TOL for r in sel),
            "macro_phi_s_positive_cases": sum(r["phi_s_macro"] > PHI_TOL for r in sel),
            "causal_emergence_cases": sum(r["causal_emergence"] for r in sel),
            "max_delta_ce_phi_s": b["delta_ce_phi_s"],
            "max_at": {k: b[k] for k in ("n_micro", "coarse_grain_rule", "eps", "d")},
            "by_rule": {
                rule: {
                    "macro_phi_s_positive_cases": sum(
                        r["phi_s_macro"] > PHI_TOL for r in sel if r["coarse_grain_rule"] == rule
                    ),
                    "max_phi_s_macro": max(
                        r["phi_s_macro"] for r in sel if r["coarse_grain_rule"] == rule
                    ),
                }
                for rule in RULES
            },
        }

    return {
        "study": "pyphi2_causal_emergence_macro_vs_micro_gap",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": pyphi.config.iit_version,
        "mip_search": pyphi.config.mip_search,
        "background_conditioning": pyphi.config.background_conditioning,
        "macro_api": "pyphi.macro.MacroUnit(pair, update_grain=1, mapping=coarse_grain(2, on_counts)); pyphi.macro.MacroSystem.from_micro(substrate, units, micro_state)",
        "design": {
            "n_micro": list(N_MICROS),
            "blocks": {str(n): [list(b) for b in blocks(n)] for n in N_MICROS},
            "eps": list(EPSILONS),
            "families": list(FAMILIES),
            "coarse_grain_on_counts": {k: list(v) for k, v in RULES.items()},
            "block_readout_inside_micro_rules": BLOCK_READOUT,
            "states": {
                "0": "all micro units 1",
                "1": "macro block 0 flipped to (0, 0), all other micro units 1",
            },
            "partition_score_none_handling": "partition_score is None when PyPhi returns a null analysis without a partition; delta_ce_score treats None as 0.0",
            "ratio_handling": "phi_s_macro_over_micro is null when phi_s_micro is 0",
        },
        "summary": {
            "rows": len(rows),
            "redundant_deliberative_pairs": {
                **family_summary(redundant),
                "by_eps": by_eps,
                "by_rule_detail": by_rule,
            },
            "coercive_one_way_micro": {
                **family_summary(coercive),
                "no_coercive_emergence_holds": not any(r["phi_s_macro"] > PHI_TOL for r in coercive),
            },
            "conformist_ising_micro": family_summary(conformist),
            "warnings": sorted(warning_messages),
        },
        "structures": structures,
        "rows": rows,
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
