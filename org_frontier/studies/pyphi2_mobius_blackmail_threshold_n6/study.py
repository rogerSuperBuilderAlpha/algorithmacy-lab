"""Study 24: Mobius Blackmail-to-Reason Phase Transition (n = 6)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
import numpy as np
import pyphi


def build_tpm(lam: float, eps: float) -> np.ndarray:
    """Build 6-unit (64 x 6) Mobius interpolation TPM between blackmail (lam=0) and reason (lam=1)."""
    tpm = np.zeros((64, 6), dtype=float)
    hi, lo = 1.0 - eps, eps
    for s_idx in range(64):
        b = [(s_idx >> u) & 1 for u in range(6)]
        for u in range(6):
            # Reason component: Mobius parity with left, right, and opposite (antipodal) unit
            r_bit = b[(u - 1) % 6] ^ b[(u + 1) % 6] ^ b[(u + 3) % 6]
            p_reason = hi if r_bit else lo
            # Blackmail component: hub unit 0 asymmetrically dominates units 1..5 via threshold/AND
            if u == 0:
                bm_bit = 1 if (b[0] or (b[1] and b[4])) else 0
            elif u in (1, 2):
                bm_bit = 1 if (b[0] and b[(u + 1) % 6]) else 0
            else:
                bm_bit = 1 if (b[0] and (b[(u - 1) % 6] or b[u])) else 0
            p_bm = hi if bm_bit else lo
            tpm[s_idx, u] = lam * p_reason + (1.0 - lam) * p_bm
    return tpm


def flip_unit0(tpm: np.ndarray, state: tuple[int, ...]) -> tuple[np.ndarray, tuple[int, ...]]:
    sbn = pyphi.convert.to_multidimensional(tpm)
    flipped = np.flip(sbn, axis=0).copy()
    flipped[..., 0] = 1.0 - flipped[..., 0]
    return flipped, (1 - state[0],) + state[1:]


def main(out_path: str) -> None:
    lams = [0.0, 0.25, 0.5, 0.75, 1.0]
    noises = [0.05, 0.12, 0.22]
    states = [
        (0, 0, 0, 0, 0, 0),
        (1, 0, 1, 0, 1, 0),
        (1, 1, 0, 0, 1, 0),
        (1, 1, 1, 1, 1, 1),
    ]
    formalisms = ["IIT_4_0_2023", "IIT_4_0_2026"]

    tracemalloc.start()
    t0 = time.perf_counter()

    records = []
    inv_checks = []
    for lam in lams:
        for eps in noises:
            tpm = build_tpm(lam, eps)
            sub = pyphi.Substrate(tpm)
            for st in states:
                sys_obj = pyphi.System(sub, st)
                for form in formalisms:
                    try:
                        sia = sys_obj.sia(formalism=form)
                        records.append({
                            "lam": lam,
                            "eps": eps,
                            "state": list(st),
                            "formalism": form,
                            "status": "ok",
                            "phi_s": float(sia.phi),
                            "normalized_phi": float(sia.normalized_phi),
                        })
                        if eps == 0.12 and st == states[0]:
                            tpm_f, st_f = flip_unit0(tpm, st)
                            sia_f = pyphi.System(pyphi.Substrate(tpm_f), st_f).sia(formalism=form)
                            inv_checks.append({
                                "lam": lam,
                                "formalism": form,
                                "diff_phi": abs(float(sia.phi) - float(sia_f.phi)),
                            })
                    except pyphi.exceptions.UnresolvedCompositionError as exc:
                        records.append({
                            "lam": lam,
                            "eps": eps,
                            "state": list(st),
                            "formalism": form,
                            "status": "unresolved_composition",
                            "phi_s": None,
                            "normalized_phi": None,
                            "error": str(exc)[:180],
                        })

    elapsed = time.perf_counter() - t0
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    out = {
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "pyphi_file": pyphi.__file__,
        "elapsed_s": round(elapsed, 3),
        "peak_mem_mb": round(peak_bytes / (1024 * 1024), 3),
        "n_evals": len(records),
        "n_inv_checks": len(inv_checks),
        "max_inv_diff": max((c["diff_phi"] for c in inv_checks), default=0.0),
        "records": records,
        "inv_checks": inv_checks,
    }
    with open(out_path, "w") as f:
        json.dump(out, f, indent=2)
    print(f"study24 done in {out['elapsed_s']}s, peak={out['peak_mem_mb']}MB, evals={out['n_evals']}, max_inv={out['max_inv_diff']:.2e}")


if __name__ == "__main__":
    main(sys.argv[1])
