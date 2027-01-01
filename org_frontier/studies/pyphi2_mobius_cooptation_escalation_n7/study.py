"""Study 32: Möbius Cooptation Escalation and Platform Absorption vs Splintering (n = 7)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

KAPPAS = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISES = (0.06, 0.12, 0.20)
STATES = (0, 42, 85, 127)


def _prob(bit: int, eps: float) -> float:
    return (1.0 - eps) if bit == 1 else eps


def build_tpm(kappa: float, eps: float) -> np.ndarray:
    n = 7
    tpm = np.zeros((1 << n, n), dtype=float)
    for s in range(1 << n):
        b = [(s >> u) & 1 for u in range(n)]
        for u in range(6):
            p_ring = _prob(b[(u - 1) % 6] ^ b[(u + 1) % 6], eps)
            p_delib = _prob(b[(u - 1) % 6] ^ b[(u + 1) % 6] ^ b[6], eps)
            p_coerce = eps if b[6] == 1 else p_ring  # when platform fires, clamps org unit toward 0
            p_med = (1.0 - kappa) * p_delib + kappa * p_coerce
            tpm[s, u] = 0.5 * p_ring + 0.5 * p_med
        # Unit 6 (platform mediator): deliberative parity of (0,2,4) at kappa=0 -> coercive self-lock at kappa=1
        p6_delib = _prob(b[0] ^ b[2] ^ b[4], eps)
        p6_coerce = (1.0 - eps) if b[6] == 1 else eps
        tpm[s, 6] = (1.0 - kappa) * p6_delib + kappa * p6_coerce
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
    with pyphi.config.override(**pyphi.iit4_2026):
        for eps in NOISES:
            summary[str(eps)] = {}
            for kappa in KAPPAS:
                tpm = build_tpm(kappa, eps)
                sub = pyphi.Substrate(tpm)
                p7s, p6s = [], []
                for s_idx in STATES:
                    st = tuple((s_idx >> u) & 1 for u in range(7))
                    p7 = float(pyphi.System(sub, st).sia().phi)
                    p6 = float(pyphi.System(sub, st, subset=(0, 1, 2, 3, 4, 5)).sia().phi)
                    p7s.append(p7)
                    p6s.append(p6)
                    rows.append({"eps": eps, "kappa": kappa, "state_idx": s_idx, "phi_s_7": p7, "phi_s_6": p6})
                summary[str(eps)][str(kappa)] = {
                    "mean_phi_s_7": float(np.mean(p7s)),
                    "mean_phi_s_6": float(np.mean(p6s)),
                    "frac_7_gt_6": float(np.mean([a > b for a, b in zip(p7s, p6s)])),
                }

        # 5 bit-flip invariance checks (one per kappa at eps=0.12, state=42, flip unit 6)
        inv = []
        st = tuple((42 >> u) & 1 for u in range(7))
        st_f = tuple((b ^ 1 if u == 6 else b) for u, b in enumerate(st))
        for kappa in KAPPAS:
            tpm = build_tpm(kappa, 0.12)
            tpm_f = bitflip_tpm(tpm, 6)
            p0 = float(pyphi.System(pyphi.Substrate(tpm), st).sia().phi)
            p1 = float(pyphi.System(pyphi.Substrate(tpm_f), st_f).sia().phi)
            inv.append({"kappa": kappa, "phi0": p0, "phi1": p1, "diff": abs(p0 - p1)})

    elapsed = round(time.perf_counter() - t0, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    res = {
        "study": "pyphi2_mobius_cooptation_escalation_n7",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": elapsed,
        "peak_memory_mb": round(peak / (1024 * 1024), 3),
        "n_evaluations": len(rows) * 2,
        "n_inv_checks": len(inv),
        "max_inv_diff": max(c["diff"] for c in inv),
        "summary": summary,
        "grid": rows,
        "invariance": inv,
    }
    out_path.write_text(json.dumps(res, indent=2))
    print(f"Study 32 ({out_path.name}): elapsed={elapsed}s peak={res['peak_memory_mb']}MB max_inv={res['max_inv_diff']:.2e}")
    return res


if __name__ == "__main__":
    run(Path(sys.argv[1]))
