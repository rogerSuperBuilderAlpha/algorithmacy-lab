#!/usr/bin/env python3
"""PyPhi 2.0 (PR #187) Study: Black-Boxing vs Spatial Coarse-Graining of Opaque Intermediaries.

Compares three representations of algorithmic intermediaries in n = 4 and n = 6
platform governance networks under both IIT_4_0_2023 and IIT_4_0_2026:
  1. Micro-level analysis (all constituents exposed).
  2. Black-boxing intermediaries via pyphi.macro.blackbox() (exposing only output
     interface constituent(s), hiding internal intermediary state; tested at
     update_grain = 1 and update_grain = 2).
  3. Transparent spatial coarse-graining via pyphi.macro.coarse_grain()
     (OR and AND symmetric state aggregations over all intermediary constituents).
  4. Global exclusion across grains via pyphi.macro.complexes() and intrinsic-unit
     validity checks via pyphi.macro.is_intrinsic_unit().

Evaluates three governance regimes at both n = 4 and n = 6:
  - coercive_capture        (one-way top-down forcing; micro phi_s = 0)
  - reciprocal_cogov        (cross-tier Mobius co-governance without intra-tier self-loops)
  - tiered_reciprocal_cogov (internally integrated tiers + reciprocal cross-tier links)
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")

import numpy as np
import pyphi
from pyphi.macro import (
    MacroSystem,
    MacroUnit,
    SearchBounds,
    blackbox,
    coarse_grain,
    complexes,
    is_intrinsic_unit,
    micro_unit,
)

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_PATH = STUDY_DIR / "results" / "summary.json"

EPS: float = 0.05
FORMALISMS: tuple[tuple[str, Any], ...] = (
    ("IIT_4_0_2023", pyphi.iit4_2023),
    ("IIT_4_0_2026", pyphi.iit4_2026),
)
REGIMES: tuple[str, ...] = (
    "coercive_capture",
    "reciprocal_cogov",
    "tiered_reciprocal_cogov",
)


def build_platform_n4(regime: str, eps: float = EPS) -> np.ndarray:
    """4-unit platform: Controller=(0), Intermediary=(1=internal, 2=output), Worker=(3)."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        c, a0, a1, w = [(idx >> u) & 1 for u in range(4)]
        if regime == "coercive_capture":
            tgts = [c, c ^ a0, a0 | c, a1]
        elif regime == "reciprocal_cogov":
            tgts = [w ^ a1, c ^ w, a0 ^ c, a1 ^ a0]
        elif regime == "tiered_reciprocal_cogov":
            tgts = [w | a1, a1 ^ (c & w), a0 ^ (c | w), a1 & c]
        else:
            raise ValueError(f"Unknown regime: {regime}")
        for u, t in enumerate(tgts):
            tpm[idx, u] = (1.0 - eps) if t else eps
    return tpm


def build_platform_n6(regime: str, eps: float = EPS) -> np.ndarray:
    """6-unit platform: Controllers=(0,1), Intermediaries=(2=internal, 3=output), Workers=(4,5)."""
    tpm = np.zeros((64, 6), dtype=float)
    for idx in range(64):
        c0, c1, a0, a1, w0, w1 = [(idx >> u) & 1 for u in range(6)]
        if regime == "coercive_capture":
            tgts = [c0 ^ c1, c0 | c1, c0 ^ a1, a0 | c1, a1, a1 & a0]
        elif regime == "reciprocal_cogov":
            tgts = [w0 ^ a1, w1 ^ a0, c0 ^ w1, c1 ^ a0, a1 ^ c0, a0 ^ w0]
        elif regime == "tiered_reciprocal_cogov":
            tgts = [
                (c1 ^ w0) if (c0 == 0) else (c1 | w0),
                c0 | a1,
                (a1 ^ c0) if (a0 == 0) else (a1 | c0),
                a0 | w1,
                (w1 ^ a1) if (w0 == 0) else (w1 | a1),
                w0 | c1,
            ]
        else:
            raise ValueError(f"Unknown regime: {regime}")
        for u, t in enumerate(tgts):
            tpm[idx, u] = (1.0 - eps) if t else eps
    return tpm


def classify_mapping(mapping: tuple[int, ...]) -> str:
    """Label a 1-unit or 2-unit macro mapping for readable reporting."""
    if mapping == (0, 1):
        return "micro"
    if mapping == (0, 1, 0, 1):
        return "blackbox_out0"
    if mapping == (0, 0, 1, 1):
        return "blackbox_out1"
    if mapping == (0, 1, 1, 1):
        return "coarse_grain_or"
    if mapping == (0, 0, 0, 1):
        return "coarse_grain_and"
    if mapping == (0, 1, 1, 0):
        return "coarse_grain_xor"
    return f"map_{list(mapping)}"


def evaluate_network(
    n: int,
    regime: str,
    builder: Any,
    tiers: dict[str, tuple[int, ...]],
    formalism: str,
    preset: Any,
) -> dict[str, Any]:
    sub = pyphi.Substrate(builder(regime))
    state = (0,) * n
    hist1 = (state,)
    hist2 = (state, state)
    bounds = SearchBounds(max_micro_units=2, max_update_grain=1)

    with pyphi.config.override(preset):
        micro_sia = pyphi.System(sub, state).sia()
        mc = sub.maximal_complex(state)

        inter = tiers["inter"]
        ctrl_units = tuple(micro_unit(i) for i in tiers["ctrl"])
        work_units = tuple(micro_unit(i) for i in tiers["work"])

        # Candidate intermediary macro units
        u_bb_out = MacroUnit(inter, 1, blackbox(2, 1, [1]))
        u_bb_in = MacroUnit(inter, 1, blackbox(2, 1, [0]))
        u_bb_t2 = MacroUnit(inter, 2, blackbox(2, 2, [1]))
        u_cg_or = MacroUnit(inter, 1, coarse_grain(2, [1, 2]))
        u_cg_and = MacroUnit(inter, 1, coarse_grain(2, [2]))

        # Hybrid systems: only the intermediary tier is aggregated
        phi_hyb_bb_out = float(MacroSystem.from_micro(sub, ctrl_units + (u_bb_out,) + work_units, hist1).sia().phi)
        phi_hyb_bb_in = float(MacroSystem.from_micro(sub, ctrl_units + (u_bb_in,) + work_units, hist1).sia().phi)
        phi_hyb_bb_t2 = float(MacroSystem.from_micro(sub, ctrl_units + (u_bb_t2,) + work_units, hist2).sia().phi)
        phi_hyb_cg_or = float(MacroSystem.from_micro(sub, ctrl_units + (u_cg_or,) + work_units, hist1).sia().phi)
        phi_hyb_cg_and = float(MacroSystem.from_micro(sub, ctrl_units + (u_cg_and,) + work_units, hist1).sia().phi)

        # Intrinsic-unit verdicts for intermediary macro units
        v_bb_out = is_intrinsic_unit(sub, u_bb_out, hist1, bounds=bounds)
        v_cg_or = is_intrinsic_unit(sub, u_cg_or, hist1, bounds=bounds)

        # Full 3-tier macro systems (n = 6 only)
        full_tier: dict[str, float] | None = None
        if n == 6:
            u_c_bb = MacroUnit(tiers["ctrl"], 1, blackbox(2, 1, [1]))
            u_w_bb = MacroUnit(tiers["work"], 1, blackbox(2, 1, [1]))
            phi_full_bb = float(MacroSystem.from_micro(sub, (u_c_bb, u_bb_out, u_w_bb), hist1).sia().phi)

            u_c_cg_or = MacroUnit(tiers["ctrl"], 1, coarse_grain(2, [1, 2]))
            u_w_cg_or = MacroUnit(tiers["work"], 1, coarse_grain(2, [1, 2]))
            phi_full_cg_or = float(MacroSystem.from_micro(sub, (u_c_cg_or, u_cg_or, u_w_cg_or), hist1).sia().phi)

            u_c_cg_and = MacroUnit(tiers["ctrl"], 1, coarse_grain(2, [2]))
            u_w_cg_and = MacroUnit(tiers["work"], 1, coarse_grain(2, [2]))
            phi_full_cg_and = float(MacroSystem.from_micro(sub, (u_c_cg_and, u_cg_and, u_w_cg_and), hist1).sia().phi)

            full_tier = {
                "full_blackbox_out1_phi_s": round(phi_full_bb, 10),
                "full_coarse_grain_or_phi_s": round(phi_full_cg_or, 10),
                "full_coarse_grain_and_phi_s": round(phi_full_cg_and, 10),
            }

        # Global exclusion search across grains
        cres = complexes(sub, hist1, bounds=bounds)
        global_winners = [
            {
                "phi_s": round(float(c.phi), 10),
                "constituents": [[int(x) for x in u.constituents] for u in c.macro_units],
                "mapping_types": [classify_mapping(tuple(u.mapping)) for u in c.macro_units],
            }
            for c in cres.complexes
        ]

    return {
        "n": n,
        "regime": regime,
        "formalism": formalism,
        "micro_whole_phi_s": round(float(micro_sia.phi), 10),
        "micro_maximal_complex_units": [int(i) for i in mc.unit_indices],
        "micro_maximal_complex_phi_s": round(float(mc.phi), 10),
        "hybrid_intermediary": {
            "blackbox_out1_t1_phi_s": round(phi_hyb_bb_out, 10),
            "blackbox_out0_t1_phi_s": round(phi_hyb_bb_in, 10),
            "blackbox_out1_t2_phi_s": round(phi_hyb_bb_t2, 10),
            "coarse_grain_or_phi_s": round(phi_hyb_cg_or, 10),
            "coarse_grain_and_phi_s": round(phi_hyb_cg_and, 10),
            "intermediary_bb_is_intrinsic_unit": bool(v_bb_out.valid),
            "intermediary_bb_reason": v_bb_out.reason.name,
            "intermediary_cg_or_is_intrinsic_unit": bool(v_cg_or.valid),
            "intermediary_cg_or_reason": v_cg_or.reason.name,
        },
        "full_tier_macro": full_tier,
        "global_macro_complexes_count": len(global_winners),
        "global_macro_winners": global_winners,
        "global_search_candidates_evaluated": len(cres.records),
    }


def main() -> None:
    rows: list[dict[str, Any]] = []
    by_key: dict[tuple[int, str, str], dict[str, Any]] = {}

    specs = (
        (4, build_platform_n4, {"ctrl": (0,), "inter": (1, 2), "work": (3,)}),
        (6, build_platform_n6, {"ctrl": (0, 1), "inter": (2, 3), "work": (4, 5)}),
    )

    for n, builder, tiers in specs:
        for regime in REGIMES:
            for formalism, preset in FORMALISMS:
                row = evaluate_network(n, regime, builder, tiers, formalism, preset)
                rows.append(row)
                by_key[(n, regime, formalism)] = row

    # Check PR #187 pyphi.macro edge-case validation behavior
    grain0_error_type = None
    try:
        blackbox(2, 0, [0])
    except Exception as exc:  # noqa: BLE001
        grain0_error_type = type(exc).__name__

    # Compute headline contrasts
    n6_tiered_23 = by_key[(6, "tiered_reciprocal_cogov", "IIT_4_0_2023")]
    n6_tiered_26 = by_key[(6, "tiered_reciprocal_cogov", "IIT_4_0_2026")]
    n6_recip_23 = by_key[(6, "reciprocal_cogov", "IIT_4_0_2023")]
    n4_tiered_23 = by_key[(4, "tiered_reciprocal_cogov", "IIT_4_0_2023")]

    summary = {
        "study": "pyphi2_macro_blackbox_vs_coarse_grain",
        "parameters": {
            "sizes": [4, 6],
            "regimes": list(REGIMES),
            "formalisms": [f for f, _ in FORMALISMS],
            "eps": EPS,
            "search_bounds": {"max_micro_units": 2, "max_update_grain": 1},
        },
        "headline": {
            "total_configurations": len(rows),
            "coercive_capture_rescued_by_any_macro": any(
                (
                    r["hybrid_intermediary"]["blackbox_out1_t1_phi_s"] > 0
                    or r["hybrid_intermediary"]["coarse_grain_or_phi_s"] > 0
                )
                for r in rows
                if r["regime"] == "coercive_capture"
            ),
            "n4_tiered_2023_micro_vs_bb_vs_cg_or": {
                "micro": n4_tiered_23["micro_whole_phi_s"],
                "blackbox_out1": n4_tiered_23["hybrid_intermediary"]["blackbox_out1_t1_phi_s"],
                "coarse_grain_or": n4_tiered_23["hybrid_intermediary"]["coarse_grain_or_phi_s"],
                "coarse_grain_and": n4_tiered_23["hybrid_intermediary"]["coarse_grain_and_phi_s"],
            },
            "n6_reciprocal_2023_raw_full_cg_or_vs_full_bb": {
                "micro": n6_recip_23["micro_whole_phi_s"],
                "full_blackbox": n6_recip_23["full_tier_macro"]["full_blackbox_out1_phi_s"],
                "full_coarse_grain_or": n6_recip_23["full_tier_macro"]["full_coarse_grain_or_phi_s"],
                "intermediary_is_intrinsic_unit": n6_recip_23["hybrid_intermediary"]["intermediary_cg_or_is_intrinsic_unit"],
            },
            "n6_tiered_2023_emergence_winner": {
                "micro": n6_tiered_23["micro_whole_phi_s"],
                "hybrid_blackbox_out1": n6_tiered_23["hybrid_intermediary"]["blackbox_out1_t1_phi_s"],
                "hybrid_coarse_grain_or": n6_tiered_23["hybrid_intermediary"]["coarse_grain_or_phi_s"],
                "global_winner": n6_tiered_23["global_macro_winners"][0],
                "cg_or_over_bb_ratio": round(
                    n6_tiered_23["hybrid_intermediary"]["coarse_grain_or_phi_s"]
                    / n6_tiered_23["hybrid_intermediary"]["blackbox_out1_t1_phi_s"],
                    4,
                ),
                "winner_over_micro_ratio": round(
                    n6_tiered_23["global_macro_winners"][0]["phi_s"] / n6_tiered_23["micro_whole_phi_s"],
                    4,
                ),
            },
            "n6_tiered_2026_global_winner": n6_tiered_26["global_macro_winners"][0],
            "pr187_macro_validation_note": {
                "blackbox_update_grain_0_raises": grain0_error_type,
                "expected_validation_error": "ValueError",
            },
        },
        "rows": rows,
    }

    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {RESULTS_PATH} ({len(rows)} configurations)")


if __name__ == "__main__":
    main()
