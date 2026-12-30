#!/usr/bin/env python3
"""Round 39 Track 2: PR #187 audit of pyphi.validate, pyphi.utils, pyphi.convert/FactoredTPM,
and pyphi.timescale (run_tpm, sparse_time, dense_time, run_cm) across binary & non-binary TPMs.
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
from pyphi import convert, timescale, utils, validate

pyphi.config.progress_bars = False


def run_check(name: str, fn) -> dict[str, Any]:
    try:
        detail = fn()
        return {"check": name, "ok": True, "detail": detail}
    except Exception as exc:
        return {"check": name, "ok": False, "error": f"{type(exc).__name__}: {exc}"}


def main() -> None:
    t0 = time.perf_counter()
    checks: list[dict[str, Any]] = []

    # --- 1. pyphi.validate ---
    def chk_validate() -> dict[str, Any]:
        sub = pyphi.Substrate(np.array([[0.1, 0.9], [0.8, 0.2], [0.3, 0.7], [0.6, 0.4]]))
        validate.is_substrate(sub)
        validate.state_length((0, 1), 2)
        assert validate.state_index(0) == 0
        assert validate.state_index(np.bool_(True)) == 1
        assert validate.state_indices((0, True)) == (0, 1)
        validate.unit_labels(("A", "B"), (0, 1))
        from types import SimpleNamespace
        validate.non_overlapping((SimpleNamespace(unit_indices=(0,)), SimpleNamespace(unit_indices=(1,))))
        validate.connectivity_matrix(np.ones((2, 2), dtype=int))

        errs = {}
        for label, call in [
            ("bad_state_len", lambda: validate.state_length((0, 1, 0), 2)),
            ("bad_state_type", lambda: validate.state_length("01", 2)),
            ("bad_state_idx", lambda: validate.state_index(1.5)),
            ("bad_overlap", lambda: validate.non_overlapping((SimpleNamespace(unit_indices=(0, 1)), SimpleNamespace(unit_indices=(1, 2))))),
            ("bad_cm_shape", lambda: validate.connectivity_matrix(np.ones((2, 3), dtype=int))),
            ("bad_cm_vals", lambda: validate.connectivity_matrix(np.array([[0, 2], [1, 0]]))),
            ("bad_not_sub", lambda: validate.is_substrate("not_a_substrate")),
        ]:
            try:
                call()
                errs[label] = "NO_RAISE"
            except Exception as e:
                errs[label] = type(e).__name__
        assert all(v != "NO_RAISE" for v in errs.values()), f"Unexpected pass: {errs}"
        return {"raised": errs}

    checks.append(run_check("validate_valid_and_invalid", chk_validate))

    # --- 2. pyphi.utils ---
    def chk_utils() -> dict[str, Any]:
        st3 = list(utils.all_states(3))
        assert len(st3) == 8 and st3[0] == (0, 0, 0) and st3[-1] == (1, 1, 1)
        ps = list(utils.powerset((0, 1, 2)))
        assert len(ps) == 8
        assert utils.substate((0, 1, 2), (1, 0, 1), (0, 2)) == (1, 1)
        assert utils.positive_part(-3.5) == 0.0 and utils.positive_part(2.25) == 2.25
        arr = utils.np_immutable(np.array([1.0, 2.0]))
        h1 = utils.np_hash(arr)
        h2 = utils.np_hash(np.array([1.0, 2.0]))
        assert h1 == h2 and not arr.flags.writeable
        assert utils.assume_integer(3.0) == 3
        return {"n_states_3": len(st3), "powerset_3": len(ps), "hash_match": h1 == h2}

    checks.append(run_check("utils_core_helpers", chk_utils))

    # --- 3. pyphi.convert & Substrate conditional independence / invalid TPM checks ---
    def chk_convert_roundtrip() -> dict[str, Any]:
        rng = np.random.default_rng(3910)
        sbu = rng.uniform(0.05, 0.95, size=(2, 2, 2, 3))
        sbs = convert.state_by_unit2state_by_state(sbu)
        sbu2 = convert.state_by_state2state_by_unit(sbs)
        diff_sbu = float(np.max(np.abs(sbu - sbu2)))

        sbs_2d = convert.to_2dimensional(sbs)
        sbs_md = convert.to_multidimensional(sbs_2d)
        sbs_back = convert.to_2dimensional(sbs_md)
        diff_dim = float(np.max(np.abs(sbs_2d - sbs_back)))

        be = convert.le2be_state_by_state(sbs_2d)
        le = convert.be2le_state_by_state(be)
        diff_endian = float(np.max(np.abs(sbs_2d - le)))

        # Conditionally dependent SBS (correlated pair: 00->0.5, 11->0.5) must raise on Substrate()
        corr_sbs = np.array([
            [0.5, 0.0, 0.0, 0.5],
            [0.25, 0.25, 0.25, 0.25],
            [0.25, 0.25, 0.25, 0.25],
            [0.25, 0.25, 0.25, 0.25],
        ])
        cd_exc = None
        try:
            pyphi.Substrate(corr_sbs)
        except Exception as e:
            cd_exc = type(e).__name__

        # Invalid probabilities (negative / >1 / NaN / bad row sum)
        bad_excs = {}
        for lbl, bad in [
            ("neg", np.array([[-0.1, 0.5], [0.5, 0.5], [0.5, 0.5], [0.5, 0.5]])),
            ("gt1", np.array([[1.2, 0.5], [0.5, 0.5], [0.5, 0.5], [0.5, 0.5]])),
            ("nan", np.array([[np.nan, 0.5], [0.5, 0.5], [0.5, 0.5], [0.5, 0.5]])),
            ("bad_sbs_sum", np.array([[0.5, 0.5, 0.5, 0.0], [0.25]*4, [0.25]*4, [0.25]*4])),
        ]:
            try:
                if lbl == "bad_sbs_sum":
                    convert.checked_state_by_state(bad)
                else:
                    convert.checked_on_probabilities(bad)
                bad_excs[lbl] = "NO_RAISE"
            except Exception as e:
                bad_excs[lbl] = type(e).__name__

        assert diff_sbu < 1e-14 and diff_dim == 0.0 and diff_endian == 0.0
        assert cd_exc == "ConditionallyDependentError", cd_exc
        assert all(v != "NO_RAISE" for v in bad_excs.values()), bad_excs
        return {
            "diff_sbu": diff_sbu,
            "diff_dim": diff_dim,
            "diff_endian": diff_endian,
            "cd_exc": cd_exc,
            "bad_excs": bad_excs,
        }

    checks.append(run_check("convert_roundtrip_and_errors", chk_convert_roundtrip))

    # --- 4. pyphi.timescale (binary SBU, binary FactoredTPM, sparse_time, dense_time, invalid scales) ---
    def chk_timescale_binary() -> dict[str, Any]:
        rng = np.random.default_rng(3920)
        factors, parents = [], []
        for i in range(3):
            par = sorted({(i - 1) % 3, i, (i + 1) % 3})
            p_on = rng.uniform(0.1, 0.9, size=(2, 2, 2))
            factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
            parents.append(par)
        sub_f = pyphi.Substrate.from_factors(factors, parents)
        ftpm = sub_f.tpm

        sbu = np.empty((2, 2, 2, 3), dtype=np.float64)
        for st in np.ndindex(2, 2, 2):
            for i in range(3):
                p_idx = tuple(st[j] for j in parents[i])
                sbu[st + (i,)] = factors[i][p_idx + (1,)]
        sbs = convert.to_2dimensional(convert.state_by_unit2state_by_state(sbu))

        diffs = {}
        # Stochastic SBU & FactoredTPM match at t=0,1 and raise ConditionallyDependentError at t=2
        for t in (0, 1):
            rt_sbu = timescale.run_tpm(sbu, t)
            rt_fact = timescale.run_tpm(ftpm, t)
            expected_sbu = convert.state_by_state2state_by_unit(np.linalg.matrix_power(sbs, t))
            diffs[f"stoch_t{t}_sbu"] = float(np.max(np.abs(rt_sbu - expected_sbu)))
            diffs[f"stoch_t{t}_fact"] = float(np.max(np.abs(rt_fact - expected_sbu)))
        cd_t2 = None
        try:
            timescale.run_tpm(sbu, 2)
        except Exception as e:
            cd_t2 = type(e).__name__
        assert cd_t2 == "ConditionallyDependentError", cd_t2

        # Deterministic 3-unit shift register stays conditionally independent for all t=0,1,2,3
        det_factors = [np.array([[1.0, 0.0], [0.0, 1.0]]) for _ in range(3)]
        det_parents = [[2], [0], [1]]
        det_ftpm = pyphi.Substrate.from_factors(det_factors, det_parents).tpm
        det_sbu = np.zeros((2, 2, 2, 3), dtype=np.float64)
        for u0, u1, u2 in np.ndindex(2, 2, 2):
            det_sbu[u0, u1, u2] = [u2, u0, u1]
        det_sbs = convert.to_2dimensional(convert.state_by_unit2state_by_state(det_sbu))
        for t in (0, 1, 2, 3):
            expected_det = convert.state_by_state2state_by_unit(np.linalg.matrix_power(det_sbs, t))
            diffs[f"det_t{t}_sbu"] = float(np.max(np.abs(timescale.run_tpm(det_sbu, t) - expected_det)))
            diffs[f"det_t{t}_fact"] = float(np.max(np.abs(timescale.run_tpm(det_ftpm, t) - expected_det)))

        st2 = timescale.sparse_time(sbs, 2)
        dt2 = timescale.dense_time(sbs, 2)
        diffs["sparse_vs_dense_t2"] = float(np.max(np.abs(st2 - dt2)))

        # Invalid time scales must raise ValueError
        bad_scales = {}
        for lbl, bad_t in (("neg", -1), ("bool_true", True), ("float", 1.5)):
            try:
                timescale.run_tpm(sbu, bad_t)
                bad_scales[lbl] = "NO_RAISE"
            except Exception as e:
                bad_scales[lbl] = type(e).__name__

        assert all(v < 1e-13 for v in diffs.values()), diffs
        assert all(v == "ValueError" for v in bad_scales.values()), bad_scales
        return {"diffs": diffs, "bad_scales": bad_scales}

    checks.append(run_check("timescale_binary_sbu_factored_sparse_dense", chk_timescale_binary))

    # --- 5. pyphi.timescale with non-binary (ternary) SBS and FactoredTPM + run_cm ---
    def chk_timescale_nonbinary() -> dict[str, Any]:
        rng = np.random.default_rng(3930)
        factors, parents = [], [[0, 1], [0, 1]]
        for _ in range(2):
            raw = rng.uniform(0.1, 1.0, size=(3, 3, 3))
            raw /= raw.sum(axis=-1, keepdims=True)
            factors.append(raw)
        ftpm3 = pyphi.Substrate.from_factors(factors, parents).tpm
        sbs9 = np.zeros((9, 9), dtype=np.float64)
        for s_in in range(9):
            u0, u1 = s_in % 3, s_in // 3
            for s_out in range(9):
                v0, v1 = s_out % 3, s_out // 3
                sbs9[s_in, s_out] = factors[0][u0, u1, v0] * factors[1][u0, u1, v1]
        expected_t2 = np.linalg.matrix_power(sbs9, 2)

        st9 = timescale.sparse_time(sbs9, 2)
        dt9 = timescale.dense_time(sbs9, 2)
        diff_st9 = float(np.max(np.abs(st9 - expected_t2)))
        diff_dt9 = float(np.max(np.abs(dt9 - expected_t2)))

        # Non-binary FactoredTPM passed to run_tpm (binary-only function) should raise cleanly
        ftpm3_exc = None
        try:
            timescale.run_tpm(ftpm3, 2)
            ftpm3_exc = "NO_RAISE"
        except Exception as e:
            ftpm3_exc = f"{type(e).__name__}: {e}"

        cm = np.array([[1, 1, 0], [0, 1, 1], [1, 0, 1]], dtype=int)
        cm2 = timescale.run_cm(cm, 2)
        assert diff_st9 < 1e-13 and diff_dt9 < 1e-13
        assert ftpm3_exc != "NO_RAISE"
        return {
            "ternary_sparse_t2_diff": diff_st9,
            "ternary_dense_t2_diff": diff_dt9,
            "ternary_ftpm_run_tpm_behavior": ftpm3_exc,
            "run_cm_t2_sum": int(cm2.sum()),
        }

    checks.append(run_check("timescale_nonbinary_and_run_cm", chk_timescale_nonbinary))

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
        print(f"[{ 'PASS' if c['ok'] else 'FAIL' }] {c['check']}: {c.get('detail', c.get('error'))}")
    print(f"ALL_OK={all_ok} elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
