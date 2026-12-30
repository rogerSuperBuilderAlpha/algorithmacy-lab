"""Macro Coarse-Graining and Timescale Emergence in Cooptation Regimes (n = 4)."""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import pyphi
from pyphi import macro, timescale

REGIMES = ("coercive_and", "blackmail_asym", "inspirational_maj", "reasoned_xor")
NOISES = (0.05, 0.15, 0.30)
STATES = ((1, 1, 1, 1), (1, 0, 1, 0))
INPUTS = (
    (1, 2),     # 0: P <- (A, M)
    (0, 2),     # 1: A <- (P, M)
    (0, 1, 3),  # 2: M <- (P, A, W)
    (0, 2),     # 3: W <- (P, M)
)


def gate_bit(regime: str, vals: tuple[int, ...]) -> int:
    if regime == "coercive_and":
        return int(all(vals))
    if regime == "blackmail_asym":
        if len(vals) == 2:
            return int(vals[0] == 1 and vals[1] == 0)
        return int((vals[0] == 1 and vals[1] == 1) or (vals[0] == 1 and vals[2] == 0))
    if regime == "inspirational_maj":
        return int(sum(vals) * 2 >= len(vals))
    if regime == "reasoned_xor":
        return int(sum(vals) % 2 == 1)
    raise ValueError(regime)


def build_tpm(regime: str, eps: float) -> np.ndarray:
    tpm = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        s = pyphi.convert.le_index2state(idx, 4)
        for u in range(4):
            vals = tuple(s[i] for i in INPUTS[u])
            b = gate_bit(regime, vals)
            tpm[idx, u] = (1.0 - eps) * b + eps * (1 - b)
    return tpm


def flip_tpm(tpm: np.ndarray, unit: int) -> np.ndarray:
    n = tpm.shape[1]
    out = np.zeros_like(tpm)
    for idx in range(2**n):
        s = list(pyphi.convert.le_index2state(idx, n))
        s[unit] = 1 - s[unit]
        old_idx = pyphi.convert.state2le_index(tuple(s))
        row = tpm[old_idx].copy()
        row[unit] = 1.0 - row[unit]
        out[idx] = row
    return out


def run(out_path: Path | None = None) -> dict:
    t0 = time.time()
    records = []
    t2_cond_dep = 0
    t2_stochastic_ok = 0
    families_relabel_diffs = 0
    exhaustive_relabel_diffs = 0

    import inspect
    sb_params = inspect.signature(macro.SearchBounds).parameters
    cap_kw = {"max_micro_units": 3} if "max_micro_units" in sb_params else {"max_constituents": 3}
    bounds_fam = macro.SearchBounds(mappings="FAMILIES", **cap_kw)
    bounds_ex = macro.SearchBounds(mappings="EXHAUSTIVE", **cap_kw)

    for regime in REGIMES:
        for eps in NOISES:
            tpm = build_tpm(regime, eps)
            sub = pyphi.Substrate(tpm)
            sbs = pyphi.convert.state_by_unit2state_by_state(tpm)
            sbs2 = timescale.dense_time(sbs, 2)
            stoch_ok = bool(np.all(sbs2 >= -1e-12) and np.all(sbs2 <= 1.0 + 1e-12) and np.allclose(sbs2.sum(axis=1), 1.0))
            if stoch_ok:
                t2_stochastic_ok += 1
            try:
                timescale.run_tpm(tpm, 2)
                ci_t2 = True
            except pyphi.exceptions.ConditionallyDependentError:
                ci_t2 = False
                t2_cond_dep += 1

            sub_f = pyphi.Substrate(flip_tpm(tpm, 0))
            for st in STATES:
                st_f = (1 - st[0],) + st[1:]
                micro_sia = pyphi.analyze(sub, st, formalism="IIT_4_0_2026", compute="sia", parallel=False, progress=False)
                micro_phi = float(micro_sia.phi)

                c_fam = macro.complexes(sub, st, bounds=bounds_fam, parallel=False, progress=False)
                c_fam_f = macro.complexes(sub_f, st_f, bounds=bounds_fam, parallel=False, progress=False)
                fam_phis = sorted(round(float(c.phi), 6) for c in c_fam.complexes)
                fam_phis_f = sorted(round(float(c.phi), 6) for c in c_fam_f.complexes)
                if fam_phis != fam_phis_f:
                    families_relabel_diffs += 1

                # Run EXHAUSTIVE on eps = 0.15 only to keep runtime compact
                ex_phis = None
                ex_phis_f = None
                if eps == 0.15:
                    c_ex = macro.complexes(sub, st, bounds=bounds_ex, parallel=False, progress=False)
                    c_ex_f = macro.complexes(sub_f, st_f, bounds=bounds_ex, parallel=False, progress=False)
                    ex_phis = sorted(round(float(c.phi), 6) for c in c_ex.complexes)
                    ex_phis_f = sorted(round(float(c.phi), 6) for c in c_ex_f.complexes)
                    if ex_phis != ex_phis_f:
                        exhaustive_relabel_diffs += 1

                records.append({
                    "regime": regime,
                    "eps": eps,
                    "state": list(st),
                    "ci_at_t2": ci_t2,
                    "stochastic_t2_ok": stoch_ok,
                    "micro_phi_2026": round(micro_phi, 6),
                    "fam_complex_phis": fam_phis,
                    "fam_relabel_match": fam_phis == fam_phis_f,
                    "ex_complex_phis": ex_phis,
                    "ex_relabel_match": None if ex_phis is None else (ex_phis == ex_phis_f),
                })

    summary = {
        "pyphi_version": pyphi.__version__,
        "elapsed_sec": round(time.time() - t0, 2),
        "n_networks": len(REGIMES) * len(NOISES),
        "t2_cond_dep": t2_cond_dep,
        "t2_stochastic_ok": t2_stochastic_ok,
        "families_relabel_diffs": families_relabel_diffs,
        "exhaustive_relabel_diffs": exhaustive_relabel_diffs,
        "records": records,
    }
    if out_path is None:
        out_path = Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2) + "\n")
    print(f"Done in {summary['elapsed_sec']}s ({summary['pyphi_version']}), {len(records)} state evaluations")
    print(f"t=2 cond_dep={t2_cond_dep}/{summary['n_networks']}, stochastic_ok={t2_stochastic_ok}/{summary['n_networks']}")
    print(f"relabel diffs: FAMILIES={families_relabel_diffs}/{len(records)}, EXHAUSTIVE={exhaustive_relabel_diffs}/8")
    return summary


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    run(out)
