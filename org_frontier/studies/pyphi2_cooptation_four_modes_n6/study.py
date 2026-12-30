"""Four-Mode Cooptation Triad under PyPhi 2.0 (n = 6)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

REGIMES = ('threat', 'blackmail', 'inspiration', 'reason', 'hybrid_cooptation')
NOISES = (0.05, 0.10, 0.20)
FORMALISMS = ('IIT_4_0_2023', 'IIT_4_0_2026')
INPUTS = (
    (1, 2, 4),  # 0: P1 <- (P2, E1, A1)
    (0, 3, 5),  # 1: P2 <- (P1, E2, A2)
    (0, 3, 4),  # 2: E1 <- (P1, E2, A1)
    (1, 2, 5),  # 3: E2 <- (P2, E1, A2)
    (2, 5, 0),  # 4: A1 <- (E1, A2, P1)
    (3, 4, 1),  # 5: A2 <- (E2, A1, P2)
)
SAMPLE_INDICES = tuple(range(0, 64, 4))  # 16 stratified states


def gate_bit(regime: str, unit: int, vals: tuple[int, int, int]) -> int:
    a, b, c = vals
    eff = regime
    if regime == 'hybrid_cooptation':
        eff = 'threat' if unit < 2 else ('inspiration' if unit < 4 else 'reason')
    if eff == 'threat':
        return int(a and b and c)
    if eff == 'blackmail':
        return int(a and (b or c))
    if eff == 'inspiration':
        return int((a + b + c) >= 2)
    if eff == 'reason':
        return int((a + b + c) % 2 == 1)
    raise ValueError(regime)


def build_tpm(regime: str, eps: float) -> np.ndarray:
    tpm = np.zeros((64, 6), dtype=float)
    for x in range(64):
        bits = [(x >> u) & 1 for u in range(6)]
        for u in range(6):
            i0, i1, i2 = INPUTS[u]
            g = gate_bit(regime, u, (bits[i0], bits[i1], bits[i2]))
            tpm[x, u] = (1.0 - eps) if g == 1 else eps
    return tpm


def permute_tpm_state(tpm: np.ndarray, state: tuple[int, ...], perm: list[int]) -> tuple[np.ndarray, tuple[int, ...]]:
    n = len(state)
    out = np.zeros_like(tpm)
    for nx in range(1 << n):
        nb = [(nx >> i) & 1 for i in range(n)]
        ob = [0] * n
        for i in range(n):
            ob[perm[i]] = nb[i]
        ox = sum(ob[j] << j for j in range(n))
        for i in range(n):
            out[nx, i] = tpm[ox, perm[i]]
    return out, tuple(state[perm[i]] for i in range(n))


def relabel_tpm_state(tpm: np.ndarray, state: tuple[int, ...], mask: list[int]) -> tuple[np.ndarray, tuple[int, ...]]:
    n = len(state)
    m_int = sum(mask[i] << i for i in range(n))
    out = np.zeros_like(tpm)
    for nx in range(1 << n):
        ox = nx ^ m_int
        for i in range(n):
            out[nx, i] = (1.0 - tpm[ox, i]) if mask[i] else tpm[ox, i]
    return out, tuple(state[i] ^ mask[i] for i in range(n))


def run_study(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()

    grid = []
    summary = {}
    for regime in REGIMES:
        summary[regime] = {}
        for eps in NOISES:
            tpm = build_tpm(regime, eps)
            sub = pyphi.Substrate(tpm)
            summary[regime][str(eps)] = {}
            for form in FORMALISMS:
                preset = pyphi.iit4_2023 if form == 'IIT_4_0_2023' else pyphi.iit4_2026
                phis = []
                with pyphi.config.override(**preset):
                    for s_idx in SAMPLE_INDICES:
                        state = tuple((s_idx >> u) & 1 for u in range(6))
                        phi_val = float(pyphi.System(sub, state).sia().phi)
                        phis.append(phi_val)
                        grid.append({
                            'regime': regime,
                            'eps': eps,
                            'formalism': form,
                            'state_idx': s_idx,
                            'phi_s': phi_val,
                        })
                summary[regime][str(eps)][form] = {
                    'mean_phi_s': float(np.mean(phis)),
                    'max_phi_s': float(np.max(phis)),
                    'min_phi_s': float(np.min(phis)),
                    'n_positive': int(sum(1 for v in phis if v > 0.0)),
                }

    # 20 invariance checks (10 perm + 10 relabel across all 5 regimes at eps=0.10)
    rng = np.random.default_rng(2026122811)
    inv_checked = 0
    inv_failed = 0
    max_inv_diff = 0.0
    with pyphi.config.override(**pyphi.iit4_2026):
        for regime in REGIMES:
            tpm = build_tpm(regime, 0.10)
            for s_idx in (0, 21):
                state = tuple((s_idx >> u) & 1 for u in range(6))
                base_phi = float(pyphi.System(pyphi.Substrate(tpm), state).sia().phi)
                perm = list(rng.permutation(6))
                tp, sp = permute_tpm_state(tpm, state, perm)
                p_phi = float(pyphi.System(pyphi.Substrate(tp), sp).sia().phi)
                d1 = abs(base_phi - p_phi)
                max_inv_diff = max(max_inv_diff, d1)
                inv_checked += 1
                if d1 > 1e-9:
                    inv_failed += 1

                mask = [int(b) for b in rng.integers(0, 2, size=6)]
                if not any(mask):
                    mask[0] = 1
                tr, sr = relabel_tpm_state(tpm, state, mask)
                r_phi = float(pyphi.System(pyphi.Substrate(tr), sr).sia().phi)
                d2 = abs(base_phi - r_phi)
                max_inv_diff = max(max_inv_diff, d2)
                inv_checked += 1
                if d2 > 1e-9:
                    inv_failed += 1

    elapsed = round(time.perf_counter() - t0, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    result = {
        'study': 'pyphi2_cooptation_four_modes_n6',
        'pyphi_version': getattr(pyphi, '__version__', 'unknown'),
        'elapsed_s': elapsed,
        'peak_memory_mb': round(peak / (1024 * 1024), 3),
        'n_evaluations': len(grid),
        'invariance': {
            'checked': inv_checked,
            'failed': inv_failed,
            'max_diff': max_inv_diff,
        },
        'summary': summary,
        'grid': grid,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2))
    return result


if __name__ == '__main__':
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / 'results' / 'summary.json'
    res = run_study(target)
    print(f"pyphi2_cooptation_four_modes_n6: {res['pyphi_version']} elapsed={res['elapsed_s']}s peak={res['peak_memory_mb']}MB inv_fail={res['invariance']['failed']}/{res['invariance']['checked']}")
