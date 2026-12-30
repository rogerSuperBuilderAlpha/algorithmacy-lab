#!/usr/bin/env python3
"""Round 43 Track 3: Adversarial Edge-Case Audit of pyphi.macro and pyphi.actual on PR #187.

Checks:
  1. pyphi.macro:
     - Non-binary micro (ternary k=3, n=3) -> macro.complexes()
     - Degenerate/constant macro mappings: coarse_grain(2, ()) and coarse_grain(2, (0,1,2))
     - Combined spatial + temporal (max_update_grain=2, 2-step micro_history) macro search
     - SearchBounds boundary checks (max_micro_units=1, max_systems=5)
  2. pyphi.actual:
     - Non-binary ternary Transition (k=3, n=3) & actual.account()
     - Multi-step Transition via timescale.dense_time(sbs, 2)
     - Empty purview / empty occurrence (cause_indices=() or effect_indices=())
     - Direction.CAUSE & Direction.EFFECT vs Direction.BIDIRECTIONAL account consistency
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi
from pyphi import Direction, actual, convert, macro, timescale

pyphi.config.progress_bars = False


def run_check(name: str, fn) -> dict[str, Any]:
    try:
        return {"check": name, "ok": True, "detail": fn()}
    except Exception as exc:
        return {"check": name, "ok": False, "error": f"{type(exc).__name__}: {exc}"}


def main() -> None:
    t0 = time.perf_counter()
    checks: list[dict[str, Any]] = []

    # 1. Macro non-binary micro (k=3, n=3)
    def chk_macro_nonbinary() -> dict[str, Any]:
        rng = np.random.default_rng(4301)
        factors, parents = [], []
        for i in range(3):
            par = sorted({(i - 1) % 3, i, (i + 1) % 3})
            raw = rng.uniform(0.1, 1.0, size=(3, 3, 3, 3))
            raw /= raw.sum(axis=-1, keepdims=True)
            factors.append(raw)
            parents.append(par)
        sub3 = pyphi.Substrate.from_factors(factors, parents)
        # PR #187 macro.complexes() validates binary micro states and raises ValueError cleanly on ternary
        exc_msg = None
        try:
            macro.complexes(sub3, ((0, 1, 2),), bounds=macro.SearchBounds(max_micro_units=2, max_update_grain=1))
        except ValueError as e:
            exc_msg = str(e)
        assert exc_msg is not None and "binary" in exc_msg.lower()
        return {"expected_binary_validation_error": exc_msg}

    checks.append(run_check("macro_nonbinary_ternary_n3", chk_macro_nonbinary))

    # 2. Degenerate/constant macro mappings
    def chk_macro_degenerate() -> dict[str, Any]:
        m_zero = macro.coarse_grain(2, ())
        m_one = macro.coarse_grain(2, (0, 1, 2))
        assert all(v == 0 for v in m_zero) and all(v == 1 for v in m_one)
        return {"m_zero": list(m_zero), "m_one": list(m_one)}

    checks.append(run_check("macro_degenerate_constant_mappings", chk_macro_degenerate))

    # 3. Combined spatial + temporal (max_update_grain=2) macro search
    def chk_macro_spatiotemporal() -> dict[str, Any]:
        sub4 = pyphi.Substrate(np.array([
            [0.1, 0.1, 0.1, 0.1],
            [0.9, 0.1, 0.1, 0.1],
            [0.1, 0.9, 0.1, 0.1],
            [0.9, 0.9, 0.1, 0.1],
            [0.1, 0.1, 0.9, 0.1],
            [0.9, 0.1, 0.9, 0.1],
            [0.1, 0.9, 0.9, 0.1],
            [0.9, 0.9, 0.9, 0.1],
            [0.1, 0.1, 0.1, 0.9],
            [0.9, 0.1, 0.1, 0.9],
            [0.1, 0.9, 0.1, 0.9],
            [0.9, 0.9, 0.1, 0.9],
            [0.1, 0.1, 0.9, 0.9],
            [0.9, 0.1, 0.9, 0.9],
            [0.1, 0.9, 0.9, 0.9],
            [0.9, 0.9, 0.9, 0.9],
        ]))
        bounds = macro.SearchBounds(max_micro_units=2, max_update_grain=2, max_depth=1)
        res = macro.complexes(sub4, ((0, 0, 0, 0), (1, 1, 1, 1)), bounds=bounds)
        return {"n_records": len(res.records), "n_complexes": len(res.complexes), "max_phi": round(float(res.maximal_complex.phi), 6) if res.maximal_complex else 0.0}

    checks.append(run_check("macro_spatiotemporal_grain2", chk_macro_spatiotemporal))

    # 4. SearchBounds boundaries (max_micro_units=1, max_systems=5)
    def chk_macro_search_bounds() -> dict[str, Any]:
        sub = pyphi.Substrate(np.array([[0.1, 0.9], [0.8, 0.2], [0.3, 0.7], [0.6, 0.4]]))
        r1 = macro.complexes(sub, ((1, 1),), bounds=macro.SearchBounds(max_micro_units=1))
        r_cap = macro.complexes(sub, ((1, 1),), bounds=macro.SearchBounds(max_micro_units=2, max_systems=5))
        return {"r1_complexes": len(r1.complexes), "rcap_records": len(r_cap.records)}

    checks.append(run_check("macro_search_bounds", chk_macro_search_bounds))

    # 5. Actual causation: non-binary ternary Transition (k=3, n=3)
    def chk_actual_nonbinary() -> dict[str, Any]:
        rng = np.random.default_rng(4305)
        factors, parents = [], []
        for i in range(3):
            par = sorted({(i - 1) % 3, i})
            raw = rng.uniform(0.1, 1.0, size=(3, 3, 3))
            raw /= raw.sum(axis=-1, keepdims=True)
            factors.append(raw)
            parents.append(par)
        sub3 = pyphi.Substrate.from_factors(factors, parents)
        tr = actual.Transition(sub3, (0, 1, 2), (1, 2, 0), (0, 1, 2), (0, 1, 2))
        acc = actual.account(tr)
        return {"n_causes": len(acc.irreducible_causes), "n_effects": len(acc.irreducible_effects)}

    checks.append(run_check("actual_nonbinary_ternary_n3", chk_actual_nonbinary))

    # 6. Actual causation: multi-step deterministic Transition via timescale.run_tpm
    def chk_actual_multistep() -> dict[str, Any]:
        det_sbu = np.zeros((2, 2, 2, 3), dtype=np.float64)
        for u0, u1, u2 in np.ndindex(2, 2, 2):
            det_sbu[u0, u1, u2] = [u2, u0, u1]
        sbu2 = timescale.run_tpm(det_sbu, 2)
        sub2 = pyphi.Substrate(sbu2)
        tr = actual.Transition(sub2, (1, 0, 0), (0, 0, 1), (0, 1, 2), (0, 1, 2))
        acc = actual.account(tr)
        return {"n_causes": len(acc.irreducible_causes), "n_effects": len(acc.irreducible_effects)}

    checks.append(run_check("actual_multistep_transition", chk_actual_multistep))

    # 7. Actual causation: empty cause_indices / empty effect_indices
    def chk_actual_empty_indices() -> dict[str, Any]:
        sub = pyphi.Substrate(np.array([[0.1, 0.9], [0.8, 0.2], [0.3, 0.7], [0.6, 0.4]]))
        tr_ec = actual.Transition(sub, (1, 1), (1, 1), (), (0, 1))
        tr_ee = actual.Transition(sub, (1, 1), (1, 1), (0, 1), ())
        a_ec = actual.account(tr_ec)
        a_ee = actual.account(tr_ee)
        assert len(a_ec.irreducible_causes) == 0 and len(a_ec.irreducible_effects) == 0
        assert len(a_ee.irreducible_causes) == 0 and len(a_ee.irreducible_effects) == 0
        return {"empty_cause_links": len(a_ec.causal_links), "empty_effect_links": len(a_ee.causal_links)}

    checks.append(run_check("actual_empty_purview_occurrence", chk_actual_empty_indices))

    # 8. Actual causation: Direction.CAUSE & Direction.EFFECT vs Direction.BIDIRECTIONAL consistency
    def chk_actual_direction_consistency() -> dict[str, Any]:
        sub = pyphi.Substrate(np.array([[0.1, 0.9], [0.8, 0.2], [0.3, 0.7], [0.6, 0.4]]))
        tr = actual.Transition(sub, (1, 0), (0, 1), (0, 1), (0, 1))
        acc_bi = actual.account(tr, direction=Direction.BIDIRECTIONAL)
        acc_c = actual.account(tr, direction=Direction.CAUSE)
        acc_e = actual.account(tr, direction=Direction.EFFECT)
        c_diff = abs(
            sum(l.alpha for l in acc_bi.irreducible_causes)
            - sum(l.alpha for l in acc_c.irreducible_causes)
        )
        e_diff = abs(
            sum(l.alpha for l in acc_bi.irreducible_effects)
            - sum(l.alpha for l in acc_e.irreducible_effects)
        )
        assert c_diff < 1e-12 and e_diff < 1e-12
        assert len(acc_c.irreducible_effects) == 0 and len(acc_e.irreducible_causes) == 0
        return {"c_diff": c_diff, "e_diff": e_diff, "n_c": len(acc_c.irreducible_causes), "n_e": len(acc_e.irreducible_effects)}

    checks.append(run_check("actual_direction_consistency", chk_actual_direction_consistency))

    all_ok = all(c["ok"] for c in checks)
    out = {
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "all_ok": all_ok,
        "checks": checks,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    for c in checks:
        print(f"[{'PASS' if c['ok'] else 'FAIL'}] {c['check']}: {c.get('detail', c.get('error'))}")
    print(f"ALL_OK={all_ok} elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
