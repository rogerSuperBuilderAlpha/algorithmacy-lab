"""7-Node Federated Platform Governance and Scalability under PyPhi 2.0 (n = 7)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

REGIMES = ('conjunctive_federation', 'majority_federation', 'parity_federation')
NOISES = (0.05, 0.10, 0.20)
FORMALISMS = ('IIT_4_0_2023', 'IIT_4_0_2026')
INPUTS = (
    (1, 4, 6),  # 0: M <- (P1, P2, B2)
    (0, 2, 3),  # 1: P1 <- (M, A1, B1)
    (1, 3, 0),  # 2: A1 <- (P1, B1, M)
    (1, 2, 5),  # 3: B1 <- (P1, A1, A2)
    (0, 5, 6),  # 4: P2 <- (M, A2, B2)
    (4, 6, 0),  # 5: A2 <- (P2, B2, M)
    (4, 5, 2),  # 6: B2 <- (P2, A2, A1)
)
SAMPLE_INDICES = tuple(range(0, 128, 8))  # 16 stratified states across 0..127


def gate_bit(regime: str, vals: tuple[int, int, int]) -> int:
    a, b, c = vals
    if regime == 'conjunctive_federation':
        return int(a and b and c)
    if regime == 'majority_federation':
        return int((a + b + c) >= 2)
    if regime == 'parity_federation':
        return int((a + b + c) % 2 == 1)
    raise ValueError(regime)


def build_tpm(regime: str, eps: float) -> np.ndarray:
    tpm = np.zeros((128, 7), dtype=float)
    for idx in range(128):
        s = pyphi.convert.le_index2state(idx, 7)
        for u in range(7):
            vals = (s[INPUTS[u][0]], s[INPUTS[u][1]], s[INPUTS[u][2]])
            b = gate_bit(regime, vals)
            tpm[idx, u] = (1.0 - eps) * b + eps * (1 - b)
    return tpm


def run_study(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()
    grid = []
    for formalism in FORMALISMS:
        preset = pyphi.iit4_2023 if formalism == 'IIT_4_0_2023' else pyphi.iit4_2026
        with pyphi.config.override(**preset):
            for regime in REGIMES:
                for eps in NOISES:
                    tpm = build_tpm(regime, eps)
                    sub = pyphi.Substrate(tpm)
                    phis = []
                    for idx in SAMPLE_INDICES:
                        state = pyphi.convert.le_index2state(idx, 7)
                        phi = float(pyphi.System(sub, state).sia().phi)
                        phis.append(phi)
                    grid.append({
                        'formalism': formalism,
                        'regime': regime,
                        'eps': eps,
                        'n_states': len(phis),
                        'mean_phi_s': round(float(np.mean(phis)), 8),
                        'max_phi_s': round(float(np.max(phis)), 8),
                        'pos_frac': round(float(np.mean([p > 1e-9 for p in phis])), 6),
                    })

    elapsed_s = round(time.perf_counter() - t0, 3)
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    summary = {
        'study': 'pyphi2_federated_platform_n7',
        'pyphi_version': getattr(pyphi, '__version__', 'unknown'),
        'elapsed_s': elapsed_s,
        'peak_memory_mb': round(peak_bytes / (1024 * 1024), 2),
        'grid': grid,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2) + '\n')
    return summary


if __name__ == '__main__':
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / 'results' / 'summary.json'
    res = run_study(target)
    print(f"pyphi2_federated_platform_n7: {res['pyphi_version']} elapsed={res['elapsed_s']}s peak={res['peak_memory_mb']}MB")
