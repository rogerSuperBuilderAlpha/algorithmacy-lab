"""Study 34: Progressive Platform Capture Scaling in a 6-Unit Deliberative Ring (n = 6)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

KS = (0, 1, 2, 3, 4, 5, 6)
NOISES = (0.06, 0.12, 0.20)
STATES = (0, 21, 42, 63)
FORMALISMS = ("IIT_4_0_2023", "IIT_4_0_2026")


def _p(bit: int, eps: float) -> float:
    return (1.0 - eps) if bit == 1 else eps


def build_tpm(k: int, eps: float) -> np.ndarray:
    n = 6
    tpm = np.zeros((1 << n, n), dtype=float)
    for s in range(1 << n):
        b = [(s >> u) & 1 for u in range(n)]
        for u in range(n):
            if u < k:
                # Captured unit: coercive clamp toward 0 with weak broadcast from unit 0
                tpm[s, u] = 0.85 * eps + 0.15 * _p(b[(u - 1) % n], eps)
            else:
                # Deliberative parity unit (with asymmetric tie-breaker at u=5 -> also reads u=2)
                tgt = b[(u - 1) % n] ^ b[(u + 1) % n]
                if u == 5:
                    tgt ^= b[2]
                tpm[s, u] = _p(tgt, eps)
    return tpm


def bitflip_tpm(tpm: np.ndarray, unit: int) -> np.ndarray:
    n = tpm.shape[1]
    out = np.zeros_like(tpm)
    for s in range(1 << n):
        out[s ^ (1 << unit)] = tpm[s]
    out[:, unit] = 1.0 - out[:, unit]
    return out


def run(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()
    rows = []
    summary = {}
    for eps in NOISES:
        summary[str(eps)] = {}
        for k in KS:
            tpm = build_tpm(k, eps)
            sub = pyphi.Substrate(tpm)
            summary[str(eps)][str(k)] = {}
            for form in FORMALISMS:
                preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
                phis = []
                with pyphi.config.override(**preset):
                    for s_idx in STATES:
                        st = tuple((s_idx >> u) & 1 for u in range(6))
                        phi_s = float(pyphi.System(sub, st).sia().phi)
                        phis.append(phi_s)
                        rows.append({"eps": eps, "k": k, "formalism": form, "state_idx": s_idx, "phi_s": phi_s})
                summary[str(eps)][str(k)][form] = {
                    "mean_phi_s": float(np.mean(phis)),
                    "max_phi_s": float(np.max(phis)),
                }

    # 7 bit-flip invariance checks (one per k at eps=0.12, state=21, IIT_4_0_2026, flip unit 3)
    inv = []
    st = tuple((21 >> u) & 1 for u in range(6))
    st_f = tuple((b ^ 1 if u == 3 else b) for u, b in enumerate(st))
    with pyphi.config.override(**pyphi.iit4_2026):
        for k in KS:
            tpm = build_tpm(k, 0.12)
            tpm_f = bitflip_tpm(tpm, 3)
            p0 = float(pyphi.System(pyphi.Substrate(tpm), st).sia().phi)
            p1 = float(pyphi.System(pyphi.Substrate(tpm_f), st_f).sia().phi)
            inv.append({"k": k, "phi0": p0, "phi1": p1, "diff": abs(p0 - p1)})

    elapsed = round(time.perf_counter() - t0, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    res = {
        "study": "pyphi2_cooptation_coalition_scaling_n6",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": elapsed,
        "peak_memory_mb": round(peak / (1024 * 1024), 3),
        "n_evaluations": len(rows),
        "n_inv_checks": len(inv),
        "max_inv_diff": max(c["diff"] for c in inv),
        "summary": summary,
        "grid": rows,
        "invariance": inv,
    }
    out_path.write_text(json.dumps(res, indent=2))
    print(f"Study 34 ({out_path.name}): elapsed={elapsed}s peak={res['peak_memory_mb']}MB max_inv={res['max_inv_diff']:.2e}")
    return res


if __name__ == "__main__":
    run(Path(sys.argv[1]))
