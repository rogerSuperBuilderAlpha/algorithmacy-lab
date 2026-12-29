"""PyPhi 2.0 study: Cross-scale cooptation integration (n = 5, 6, 7)."""

from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

SCALES = [5, 6, 7]
REGIMES = ["reason_parity", "blackmail_asym", "threat_and"]
FORMALISMS = ["IIT_4_0_2023", "IIT_4_0_2026"]


def stratified_states(n: int) -> list[tuple[int, ...]]:
    step = max(1, (1 << n) // 8)
    return [tuple((s >> u) & 1 for u in range(n)) for s in range(0, 1 << n, step)][:8]


def build_ring_tpm(n: int, regime: str) -> np.ndarray:
    tpm = np.zeros((1 << n, n), dtype=float)
    for s in range(1 << n):
        b = [(s >> u) & 1 for u in range(n)]
        for u in range(n):
            a = b[(u - 1) % n]
            c = b[(u + 1) % n]
            if regime == "reason_parity":
                tgt = (a + b[u] + c) % 2
            elif regime == "blackmail_asym":
                tgt = a & (b[u] | c)
            elif regime == "threat_and":
                tgt = a & b[u] & c
            else:
                raise ValueError(regime)
            eps = 0.08 + 0.004 * u
            tpm[s, u] = (1.0 - eps) if tgt == 1 else eps
    return tpm


def permute_tpm(tpm: np.ndarray, perm: tuple[int, ...]) -> np.ndarray:
    n = len(perm)
    out = np.zeros_like(tpm)
    for s_new in range(1 << n):
        bits_new = [(s_new >> i) & 1 for i in range(n)]
        bits_old = [0] * n
        for i, p in enumerate(perm):
            bits_old[p] = bits_new[i]
        s_old = sum(bits_old[i] << i for i in range(n))
        for i, p in enumerate(perm):
            out[s_new, i] = tpm[s_old, p]
    return out


def relabel_tpm(tpm: np.ndarray, mask: tuple[int, ...]) -> np.ndarray:
    n = len(mask)
    out = np.zeros_like(tpm)
    flip = sum(mask[i] << i for i in range(n))
    for s_new in range(1 << n):
        s_old = s_new ^ flip
        for i in range(n):
            p = tpm[s_old, i]
            out[s_new, i] = (1.0 - p) if mask[i] else p
    return out


def run_study(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()

    grid = []
    summary = {}
    scale_timings = {}

    for n in SCALES:
        tn0 = time.perf_counter()
        states = stratified_states(n)
        summary[str(n)] = {}
        for regime in REGIMES:
            tpm = build_ring_tpm(n, regime)
            sub = pyphi.Substrate(tpm)
            summary[str(n)][regime] = {}
            for form in FORMALISMS:
                preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
                phis = []
                with pyphi.config.override(**preset, progress_bars=False):
                    for st in states:
                        phi_s = float(pyphi.System(sub, st).sia().phi)
                        phis.append(phi_s)
                        grid.append(
                            {
                                "n": n,
                                "regime": regime,
                                "formalism": form,
                                "state": list(st),
                                "phi_s": phi_s,
                            }
                        )
                summary[str(n)][regime][form] = {
                    "mean_phi_s": float(np.mean(phis)),
                    "max_phi_s": float(np.max(phis)),
                    "n_positive": int(sum(1 for x in phis if x > 1e-12)),
                }
        scale_timings[str(n)] = round(time.perf_counter() - tn0, 3)

    # 12 invariance checks (4 per scale)
    inv_errors = []
    for n in SCALES:
        tpm = build_ring_tpm(n, "reason_parity")
        st = tuple(i % 2 for i in range(n))
        perm = tuple((i + 2) % n for i in range(n))
        mask = tuple(1 if i % 2 == 0 else 0 for i in range(n))
        sub = pyphi.Substrate(tpm)
        sub_p = pyphi.Substrate(permute_tpm(tpm, perm))
        st_p = tuple(st[p] for p in perm)
        sub_r = pyphi.Substrate(relabel_tpm(tpm, mask))
        st_r = tuple(st[i] ^ mask[i] for i in range(n))
        for form in FORMALISMS:
            preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
            with pyphi.config.override(**preset, progress_bars=False):
                p0 = float(pyphi.System(sub, st).sia().phi)
                pp = float(pyphi.System(sub_p, st_p).sia().phi)
                pr = float(pyphi.System(sub_r, st_r).sia().phi)
            inv_errors.append(abs(p0 - pp))
            inv_errors.append(abs(p0 - pr))

    elapsed = round(time.perf_counter() - t0, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    result = {
        "study": "pyphi2_coalition_scaling_n5_n6_n7",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": elapsed,
        "scale_timings_s": scale_timings,
        "peak_memory_mb": round(peak / (1024 * 1024), 3),
        "n_evaluations": len(grid),
        "n_invariance": len(inv_errors),
        "max_invariance_err": float(max(inv_errors)) if inv_errors else 0.0,
        "n_invariance_failures": int(sum(1 for e in inv_errors if e > 1e-12)),
        "summary": summary,
        "grid": grid,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2) + "\n")
    return result


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("results/summary.json")
    res = run_study(out)
    print(
        f"Study 19 ({res['pyphi_version']}): {res['n_evaluations']} evals + "
        f"{res['n_invariance']} inv in {res['elapsed_s']}s ({res['scale_timings_s']}), "
        f"peak {res['peak_memory_mb']} MB, inv_fail={res['n_invariance_failures']} "
        f"(max_err={res['max_invariance_err']:.3e})"
    )
