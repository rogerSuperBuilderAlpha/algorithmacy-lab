#!/usr/bin/env python3
"""PyPhi 2.0 (PR #187) Study: Asymmetric Mixed-Grain Macro Governance & pyphi.macro Validation Audit.

Part A: On n = 6 tiered_reciprocal_cogov and coercive_capture (Controllers=(0,1),
Intermediaries=(2,3), Workers=(4,5)), compares asymmetric mixed-grain coarse-graining
under IIT_4_0_2023 and IIT_4_0_2026:
  - micro_all             : [(0), (1), (2), (3), (4), (5)]
  - workers_only_macro    : controllers & intermediaries micro; workers aggregated (4,5)
  - controllers_only_macro: controllers aggregated (0,1); intermediaries & workers micro
  - intermediaries_only   : intermediaries aggregated (2,3); controllers & workers micro
  - ctrl_and_inter_macro  : controllers (0,1) & intermediaries (2,3) macro; workers micro
  - inter_and_work_macro  : controllers micro; intermediaries (2,3) & workers (4,5) macro
  - full_3tier_symmetric  : [(0,1), (2,3), (4,5)] all three tiers aggregated
Tested with both transparent coarse_grain OR (1,2), coarse_grain AND (2,), and
opaque blackbox (output=1) mappings, plus is_intrinsic_unit() verdicts for every tier.

Part B: Systematic input-validation audit of pyphi.macro.blackbox, coarse_grain,
MacroUnit, and SearchBounds on PR #187 (404a74b81).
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
REGIMES: tuple[str, ...] = ("tiered_reciprocal_cogov", "coercive_capture")


def build_platform_n6(regime: str, eps: float = EPS) -> np.ndarray:
    """6-unit platform: Controllers=(0,1), Intermediaries=(2,3), Workers=(4,5)."""
    tpm = np.zeros((64, 6), dtype=float)
    for idx in range(64):
        c0, c1, a0, a1, w0, w1 = [(idx >> u) & 1 for u in range(6)]
        if regime == "coercive_capture":
            tgts = [c0 ^ c1, c0 | c1, c0 ^ a1, a0 | c1, a1, a1 & a0]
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


def make_units(
    ctrl_macro: bool,
    inter_macro: bool,
    work_macro: bool,
    mapping: tuple[int, ...],
) -> tuple[MacroUnit, ...]:
    units: list[MacroUnit] = []
    if ctrl_macro:
        units.append(MacroUnit((0, 1), 1, mapping))
    else:
        units.extend([micro_unit(0), micro_unit(1)])
    if inter_macro:
        units.append(MacroUnit((2, 3), 1, mapping))
    else:
        units.extend([micro_unit(2), micro_unit(3)])
    if work_macro:
        units.append(MacroUnit((4, 5), 1, mapping))
    else:
        units.extend([micro_unit(4), micro_unit(5)])
    return tuple(units)


GRAIN_PROFILES: tuple[tuple[str, bool, bool, bool], ...] = (
    ("micro_all", False, False, False),
    ("workers_only_macro", False, False, True),
    ("controllers_only_macro", True, False, False),
    ("intermediaries_only_macro", False, True, False),
    ("ctrl_and_inter_macro", True, True, False),
    ("inter_and_work_macro", False, True, True),
    ("full_3tier_symmetric", True, True, True),
)

MAPPINGS: tuple[tuple[str, tuple[int, ...]], ...] = (
    ("coarse_grain_or", coarse_grain(2, [1, 2])),
    ("coarse_grain_and", coarse_grain(2, [2])),
    ("blackbox_out1", blackbox(2, 1, [1])),
)


def run_validation_audit() -> list[dict[str, Any]]:
    """Audit pyphi.macro input validation edge cases on PR #187."""
    cases: list[tuple[str, str, Any]] = [
        ("blackbox_update_grain_0", "ValueError", lambda: blackbox(2, 0, [0])),
        ("blackbox_update_grain_neg1", "ValueError", lambda: blackbox(2, -1, [0])),
        ("blackbox_empty_outputs", "ValueError", lambda: blackbox(2, 1, [])),
        ("blackbox_duplicate_outputs", "ValueError", lambda: blackbox(2, 1, [0, 0])),
        ("blackbox_neg_output", "ValueError", lambda: blackbox(2, 1, [-1])),
        ("blackbox_oob_output", "ValueError", lambda: blackbox(2, 1, [2])),
        ("blackbox_bool_output", "ValueError_or_TypeError", lambda: blackbox(2, 1, [True])),
        ("coarse_grain_n_0", "ValueError", lambda: coarse_grain(0, [0])),
        ("coarse_grain_empty_counts_const0", "ValueError_or_nonconstant", lambda: coarse_grain(2, [])),
        ("coarse_grain_all_counts_const1", "ValueError_or_nonconstant", lambda: coarse_grain(2, [0, 1, 2])),
        ("coarse_grain_neg_count", "ValueError", lambda: coarse_grain(2, [-1])),
        ("coarse_grain_oob_count", "ValueError", lambda: coarse_grain(2, [3])),
        ("coarse_grain_float_count", "ValueError", lambda: coarse_grain(2, [1.5])),
        ("macro_unit_constant_zero_map", "ValueError", lambda: MacroUnit((0, 1), 1, (0, 0, 0, 0))),
        ("macro_unit_nonbinary_val2", "ValueError", lambda: MacroUnit((0, 1), 1, (0, 1, 2, 1))),
        ("macro_unit_wrong_len", "ValueError", lambda: MacroUnit((0, 1), 1, (0, 1))),
        ("macro_unit_grain_0", "ValueError", lambda: MacroUnit((0, 1), 0, (0, 1, 1, 1))),
        ("search_bounds_exhaustive_cap_0", "ValueError", lambda: SearchBounds(exhaustive_cap=0)),
    ]

    results: list[dict[str, Any]] = []
    for case_name, expected, fn in cases:
        try:
            val = fn()
            status = "silent_accept"
            actual = f"RETURNED {val!r}"
        except Exception as exc:  # noqa: BLE001
            exc_name = type(exc).__name__
            status = "expected_error" if exc_name == "ValueError" else "unexpected_error_type"
            actual = f"{exc_name}: {exc}"
        results.append(
            {
                "case": case_name,
                "expected": expected,
                "status": status,
                "actual": actual,
            }
        )
    return results


def main() -> None:
    rows: list[dict[str, Any]] = []
    tier_validity: list[dict[str, Any]] = []
    by_key: dict[tuple[str, str, str, str], float] = {}

    state = (0,) * 6
    hist1 = (state,)
    bounds = SearchBounds(max_micro_units=2, max_update_grain=1)

    for regime in REGIMES:
        sub = pyphi.Substrate(build_platform_n6(regime))
        for formalism, preset in FORMALISMS:
            with pyphi.config.override(preset):
                # Check intrinsic-unit validity of each tier under CG-OR
                for tier_name, pair in (("controllers", (0, 1)), ("intermediaries", (2, 3)), ("workers", (4, 5))):
                    v_or = is_intrinsic_unit(sub, MacroUnit(pair, 1, coarse_grain(2, [1, 2])), hist1, bounds=bounds)
                    v_bb = is_intrinsic_unit(sub, MacroUnit(pair, 1, blackbox(2, 1, [1])), hist1, bounds=bounds)
                    tier_validity.append(
                        {
                            "regime": regime,
                            "formalism": formalism,
                            "tier": tier_name,
                            "constituents": list(pair),
                            "cg_or_valid": bool(v_or.valid),
                            "cg_or_reason": v_or.reason.name,
                            "cg_or_internal_phi": round(float(v_or.phi), 10),
                            "bb_out1_valid": bool(v_bb.valid),
                            "bb_out1_reason": v_bb.reason.name,
                        }
                    )

                micro_phi = float(pyphi.System(sub, state).sia().phi)
                for map_name, mapping in MAPPINGS:
                    for prof_name, c_m, i_m, w_m in GRAIN_PROFILES:
                        if prof_name == "micro_all":
                            phi_val = micro_phi
                            n_units = 6
                        else:
                            units = make_units(c_m, i_m, w_m, mapping)
                            ms = MacroSystem.from_micro(sub, units, hist1)
                            phi_val = float(ms.sia().phi)
                            n_units = len(units)
                        rows.append(
                            {
                                "regime": regime,
                                "formalism": formalism,
                                "mapping": map_name,
                                "grain_profile": prof_name,
                                "n_macro_units": n_units,
                                "phi_s": round(phi_val, 10),
                                "ratio_vs_micro": round(phi_val / micro_phi, 6) if micro_phi > 1e-12 else None,
                            }
                        )
                        by_key[(regime, formalism, map_name, prof_name)] = round(phi_val, 10)

    audit = run_validation_audit()
    quirks = [a for a in audit if a["status"] != "expected_error"]

    summary = {
        "study": "pyphi2_macro_asymmetric_grain_and_audit",
        "parameters": {
            "n": 6,
            "eps": EPS,
            "regimes": list(REGIMES),
            "formalisms": [f for f, _ in FORMALISMS],
            "mappings": [m for m, _ in MAPPINGS],
            "grain_profiles": [p[0] for p in GRAIN_PROFILES],
        },
        "headline": {
            "tiered_2023_cg_or": {
                prof[0]: by_key[("tiered_reciprocal_cogov", "IIT_4_0_2023", "coarse_grain_or", prof[0])]
                for prof in GRAIN_PROFILES
            },
            "tiered_2026_cg_or": {
                prof[0]: by_key[("tiered_reciprocal_cogov", "IIT_4_0_2026", "coarse_grain_or", prof[0])]
                for prof in GRAIN_PROFILES
            },
            "tiered_2023_blackbox": {
                prof[0]: by_key[("tiered_reciprocal_cogov", "IIT_4_0_2023", "blackbox_out1", prof[0])]
                for prof in GRAIN_PROFILES
            },
            "coercive_capture_max_phi_any_grain": max(
                r["phi_s"] for r in rows if r["regime"] == "coercive_capture"
            ),
            "validation_audit_total": len(audit),
            "validation_quirks_count": len(quirks),
            "validation_quirks": [q["case"] for q in quirks],
        },
        "tier_validity": tier_validity,
        "rows": rows,
        "validation_audit": audit,
    }

    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {RESULTS_PATH} ({len(rows)} grain rows, {len(audit)} audit cases, {len(quirks)} quirks)")


if __name__ == "__main__":
    main()
