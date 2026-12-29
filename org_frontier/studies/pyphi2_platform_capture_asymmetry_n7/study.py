"""Study 23: Platform Capture and Regulatory Asymmetry (n = 7)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
import numpy as np
import pyphi


def build_tpm(regime: str, eps: float) -> np.ndarray:
    """Build 7-unit (128 x 7) state-by-unit TPM.

    Units: 0=P (platform), 1=R1, 2=R2 (regulators), 3..6=U1..U4 (users).
    """
    tpm = np.zeros((128, 7), dtype=float)
    hi, lo = 1.0 - eps, eps
    for s_idx in range(128):
        b = [(s_idx >> u) & 1 for u in range(7)]
        p, r1, r2, u1, u2, u3, u4 = b
        if regime == "symmetric_reason":
            tpm[s_idx, 0] = hi if (r1 ^ r2 ^ u1 ^ u3) else lo
            tpm[s_idx, 1] = hi if (p ^ u1 ^ u2) else lo
            tpm[s_idx, 2] = hi if (p ^ u3 ^ u4) else lo
            tpm[s_idx, 3] = hi if (p ^ r1 ^ u2) else lo
            tpm[s_idx, 4] = hi if (p ^ r1 ^ u3) else lo
            tpm[s_idx, 5] = hi if (p ^ r2 ^ u4) else lo
            tpm[s_idx, 6] = hi if (p ^ r2 ^ u1) else lo
        elif regime == "regulatory_capture":
            # Platform aggregates users; regulators mirror platform with weak user feedback
            tpm[s_idx, 0] = hi if (u1 ^ u2 ^ u3 ^ u4) else lo
            tpm[s_idx, 1] = 0.75 * (hi if p else lo) + 0.25 * (hi if (u1 ^ u2) else lo)
            tpm[s_idx, 2] = 0.75 * (hi if p else lo) + 0.25 * (hi if (u3 ^ u4) else lo)
            tpm[s_idx, 3] = hi if (p ^ r1 ^ u2) else lo
            tpm[s_idx, 4] = hi if (p ^ r1 ^ u3) else lo
            tpm[s_idx, 5] = hi if (p ^ r2 ^ u4) else lo
            tpm[s_idx, 6] = hi if (p ^ r2 ^ u1) else lo
        elif regime == "coercive_lockin":
            # Unilateral AND/threshold lock-in driven by platform
            tpm[s_idx, 0] = hi if (p or (r1 and r2)) else lo
            tpm[s_idx, 1] = hi if (p and (u1 or u2)) else lo
            tpm[s_idx, 2] = hi if (p and (u3 or u4)) else lo
            tpm[s_idx, 3] = hi if (p and r1) else lo
            tpm[s_idx, 4] = hi if (p and r1) else lo
            tpm[s_idx, 5] = hi if (p and r2) else lo
            tpm[s_idx, 6] = hi if (p and r2) else lo
        else:
            raise ValueError(f"Unknown regime: {regime}")
    return tpm


def flip_unit0(tpm: np.ndarray, state: tuple[int, ...]) -> tuple[np.ndarray, tuple[int, ...]]:
    sbn = pyphi.convert.to_multidimensional(tpm)
    flipped = np.flip(sbn, axis=0).copy()
    flipped[..., 0] = 1.0 - flipped[..., 0]
    return flipped, (1 - state[0],) + state[1:]


def main(out_path: str) -> None:
    regimes = ["symmetric_reason", "regulatory_capture", "coercive_lockin"]
    noises = [0.06, 0.14, 0.24]
    states = [
        (0, 0, 0, 0, 0, 0, 0),
        (1, 0, 1, 0, 1, 0, 1),
        (1, 1, 0, 1, 0, 0, 1),
        (1, 1, 1, 1, 1, 1, 1),
    ]

    tracemalloc.start()
    t0 = time.perf_counter()

    records = []
    inv_checks = []
    for reg in regimes:
        for eps in noises:
            tpm = build_tpm(reg, eps)
            sub = pyphi.Substrate(tpm)
            for st in states:
                sia = pyphi.System(sub, st).sia(formalism="IIT_4_0_2026")
                records.append({
                    "regime": reg,
                    "eps": eps,
                    "state": list(st),
                    "phi_s": float(sia.phi),
                    "normalized_phi": float(sia.normalized_phi),
                })
                if eps == 0.14 and st in states[:2]:
                    tpm_f, st_f = flip_unit0(tpm, st)
                    sia_f = pyphi.System(pyphi.Substrate(tpm_f), st_f).sia(formalism="IIT_4_0_2026")
                    inv_checks.append({
                        "regime": reg,
                        "state": list(st),
                        "diff_phi": abs(float(sia.phi) - float(sia_f.phi)),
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
    print(f"study23 done in {out['elapsed_s']}s, peak={out['peak_mem_mb']}MB, evals={out['n_evals']}, max_inv={out['max_inv_diff']:.2e}")


if __name__ == "__main__":
    main(sys.argv[1])
