"""7-Unit Hierarchical Oversight and Regulator Cooptation under PyPhi 2.0 (n = 7)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

FAMILIES = ('majority', 'parity')
ALPHAS = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISES = (0.08, 0.16)
FORMALISMS = ('IIT_4_0_2023', 'IIT_4_0_2026')
SAMPLE_INDICES = tuple(range(0, 128, 8))  # 16 stratified states

BASE_INPUTS = (
    (1, 2, 4),  # 0: P1
    (0, 3, 5),  # 1: P2
    (0, 3, 4),  # 2: M1
    (1, 2, 5),  # 3: M2
    (2, 5, 0),  # 4: A1
    (3, 4, 1),  # 5: A2
)


def gate_prob(family: str, vals: tuple[int, ...], eps: float) -> float:
    if family == 'majority':
        g = int(sum(vals) >= (len(vals) + 1) // 2)
    elif family == 'parity':
        g = int(sum(vals) % 2 == 1)
    else:
        raise ValueError(family)
    return (1.0 - eps) if g == 1 else eps


def build_tpm(family: str, alpha: float, eps: float) -> np.ndarray:
    tpm = np.zeros((128, 7), dtype=float)
    for x in range(128):
        bits = [(x >> u) & 1 for u in range(7)]
        for u in range(6):
            i0, i1, i2 = BASE_INPUTS[u]
            p_base = gate_prob(family, (bits[i0], bits[i1], bits[i2]), eps)
            if u in (0, 1):
                # Platform core units P1, P2 couple to regulator R (unit 6) with weight alpha
                p_coup = gate_prob(family, (bits[i0], bits[i1], bits[6]), eps)
                tpm[x, u] = (1.0 - alpha) * p_base + alpha * p_coup
            else:
                tpm[x, u] = p_base
        # Unit 6 (Regulator R): autonomous self-loop at alpha=0, reads (P1, M1, A1) at alpha=1
        p_auto = (1.0 - eps) if bits[6] == 1 else eps
        p_reg = gate_prob(family, (bits[0], bits[2], bits[4]), eps)
        tpm[x, 6] = (1.0 - alpha) * p_auto + alpha * p_reg
    return tpm


def run_study(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()

    grid = []
    summary = {}
    for family in FAMILIES:
        summary[family] = {}
        for eps in NOISES:
            summary[family][str(eps)] = {}
            for alpha in ALPHAS:
                tpm = build_tpm(family, alpha, eps)
                sub = pyphi.Substrate(tpm)
                summary[family][str(eps)][str(alpha)] = {}
                for form in FORMALISMS:
                    preset = pyphi.iit4_2023 if form == 'IIT_4_0_2023' else pyphi.iit4_2026
                    phi7s = []
                    phi6s = []
                    with pyphi.config.override(**preset):
                        for s_idx in SAMPLE_INDICES:
                            state = tuple((s_idx >> u) & 1 for u in range(7))
                            p7 = float(pyphi.System(sub, state).sia().phi)
                            p6 = float(pyphi.System(sub, state, subset=(0, 1, 2, 3, 4, 5)).sia().phi)
                            phi7s.append(p7)
                            phi6s.append(p6)
                            grid.append({
                                'family': family,
                                'eps': eps,
                                'alpha': alpha,
                                'formalism': form,
                                'state_idx': s_idx,
                                'phi_s_7': p7,
                                'phi_s_6': p6,
                            })
                    summary[family][str(eps)][str(alpha)][form] = {
                        'mean_phi_s_7': float(np.mean(phi7s)),
                        'max_phi_s_7': float(np.max(phi7s)),
                        'mean_phi_s_6': float(np.mean(phi6s)),
                        'frac_7_gt_6': float(np.mean([a > b for a, b in zip(phi7s, phi6s)])),
                    }

    elapsed = round(time.perf_counter() - t0, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    result = {
        'study': 'pyphi2_hierarchical_oversight_n7',
        'pyphi_version': getattr(pyphi, '__version__', 'unknown'),
        'elapsed_s': elapsed,
        'peak_memory_mb': round(peak / (1024 * 1024), 3),
        'n_evaluations': len(grid) * 2,
        'summary': summary,
        'grid': grid,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2))
    return result


if __name__ == '__main__':
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / 'results' / 'summary.json'
    res = run_study(target)
    print(f"pyphi2_hierarchical_oversight_n7: {res['pyphi_version']} elapsed={res['elapsed_s']}s peak={res['peak_memory_mb']}MB")
