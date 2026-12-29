"""PyPhi 2.0 study: Stochastic resonance and noise curves across cooptation regimes (n = 5)."""

from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

REGIMES = ["reason_xor", "inspiration_maj", "blackmail_asym", "threat_and"]
NOISES = [0.005, 0.02, 0.05, 0.10, 0.15, 0.25, 0.35, 0.45]
STATES = [
    (0, 0, 0, 0, 0),
    (1, 0, 0, 0, 0),
    (1, 0, 1, 0, 0),
    (0, 1, 0, 1, 0),
    (1, 1, 0, 1, 0),
    (0, 1, 1, 0, 1),
    (1, 1, 1, 0, 1),
    (1, 1, 1, 1, 1),
]
FORMALISMS = ["IIT_4_0_2023", "IIT_4_0_2026"]


def build_ring_tpm(regime: str, eps: float) -> np.ndarray:
    n = 5
    tpm = np.zeros((1 << n, n), dtype=float)
    for s in range(1 << n):
        b = [(s >> u) & 1 for u in range(n)]
        for u in range(n):
            a = b[(u - 1) % n]
            c = b[(u + 1) % n]
            self_b = b[u]
            if regime == "reason_xor":
                tgt = a ^ c
            elif regime == "inspiration_maj":
                tgt = 1 if (a + self_b + c) >= 2 else 0
            elif regime == "blackmail_asym":
                tgt = 1 if (a and (self_b or c)) else 0
            elif regime == "threat_and":
                tgt = a & c
            else:
                raise ValueError(regime)
            tpm[s, u] = (1.0 - eps) if tgt == 1 else eps
    return tpm


def run_study(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()

    grid = []
    summary = {}
    for regime in REGIMES:
        summary[regime] = {}
        for eps in NOISES:
            tpm = build_ring_tpm(regime, eps)
            sub = pyphi.Substrate(tpm)
            summary[regime][str(eps)] = {}
            for form in FORMALISMS:
                preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
                phis = []
                with pyphi.config.override(**preset):
                    for st in STATES:
                        phi_s = float(pyphi.System(sub, st).sia().phi)
                        phis.append(phi_s)
                        grid.append({
                            "regime": regime,
                            "eps": eps,
                            "formalism": form,
                            "state": list(st),
                            "phi_s": phi_s,
                        })
                summary[regime][str(eps)][form] = {
                    "mean_phi_s": float(np.mean(phis)),
                    "max_phi_s": float(np.max(phis)),
                    "n_positive": int(sum(1 for v in phis if v > 0.0)),
                }

    # Invariance: 8 unit permutations + 8 binary relabelings at eps=0.10 under IIT_4_0_2026
    rng = np.random.default_rng(2026122816)
    inv_checked = 0
    inv_fails = 0
    inv_max_err = 0.0
    for regime in REGIMES:
        tpm = build_ring_tpm(regime, 0.10)
        sub = pyphi.Substrate(tpm)
        with pyphi.config.override(**pyphi.iit4_2026):
            for idx in range(2):
                st = STATES[idx + 2]
                base_phi = float(pyphi.System(sub, st).sia().phi)

                perm = tuple(int(x) for x in rng.permutation(5))
                tpm_p = np.zeros_like(tpm)
                for s_new in range(32):
                    b_new = [(s_new >> i) & 1 for i in range(5)]
                    b_old = [0] * 5
                    for i, p in enumerate(perm):
                        b_old[p] = b_new[i]
                    s_old = sum(b_old[i] << i for i in range(5))
                    for i, p in enumerate(perm):
                        tpm_p[s_new, i] = tpm[s_old, p]
                st_p = tuple(st[p] for p in perm)
                phi_p = float(pyphi.System(pyphi.Substrate(tpm_p), st_p).sia().phi)
                err_p = abs(base_phi - phi_p)
                inv_checked += 1
                inv_max_err = max(inv_max_err, err_p)
                if err_p > 1e-12:
                    inv_fails += 1

                mask = tuple(int(x) for x in rng.integers(0, 2, size=5))
                tpm_r = np.zeros_like(tpm)
                for s_new in range(32):
                    s_old = s_new ^ sum(mask[i] << i for i in range(5))
                    for i in range(5):
                        p = tpm[s_old, i]
                        tpm_r[s_new, i] = (1.0 - p) if mask[i] else p
                st_r = tuple(st[i] ^ mask[i] for i in range(5))
                phi_r = float(pyphi.System(pyphi.Substrate(tpm_r), st_r).sia().phi)
                err_r = abs(base_phi - phi_r)
                inv_checked += 1
                inv_max_err = max(inv_max_err, err_r)
                if err_r > 1e-12:
                    inv_fails += 1

    elapsed = round(time.perf_counter() - t0, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    result = {
        "study": "pyphi2_noise_resonance_cooptation_n5",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": elapsed,
        "peak_memory_mb": round(peak / (1024 * 1024), 3),
        "n_evaluations": len(grid),
        "invariance": {"checked": inv_checked, "fails": inv_fails, "max_err": inv_max_err},
        "summary": summary,
        "grid": grid,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    res = run_study(target)
    print(f"pyphi2_noise_resonance_cooptation_n5: {res['pyphi_version']} elapsed={res['elapsed_s']}s peak={res['peak_memory_mb']}MB inv_fails={res['invariance']['fails']}")
