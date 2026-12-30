"""6-Node Asymmetric Cooptation Spectrum under PyPhi 2.0 (n = 6)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

REGIMES = (
    'pure_threat',
    'threat_blackmail_blend',
    'inspiration_reason_blend',
    'pure_reason_parity',
)
NOISES = (0.0, 0.05, 0.10, 0.20)
FORMALISMS = ('IIT_4_0_2023', 'IIT_4_0_2026')
INPUTS = (
    (1, 2, 5),  # 0: P <- (M, I, O)
    (0, 3, 4),  # 1: M <- (P, A1, A2)
    (0, 1, 5),  # 2: I <- (P, M, O)
    (1, 2, 4),  # 3: A1 <- (M, I, A2)
    (1, 3, 5),  # 4: A2 <- (M, A1, O)
    (2, 3, 4),  # 5: O <- (I, A1, A2)
)


def gate_bit(regime: str, unit: int, vals: tuple[int, int, int]) -> int:
    a, b, c = vals
    if regime == 'pure_threat':
        return int(a and b and c)
    if regime == 'threat_blackmail_blend':
        if unit < 3:
            return int((a and (not c)) or (a and b))
        return int(a and b and c)
    if regime == 'inspiration_reason_blend':
        if unit < 3:
            return int((a + b + c) >= 2)
        return int((a + b + c) % 2 == 1)
    if regime == 'pure_reason_parity':
        return int((a + b + c) % 2 == 1)
    raise ValueError(regime)


def build_tpm(regime: str, eps: float) -> np.ndarray:
    tpm = np.zeros((64, 6), dtype=float)
    for idx in range(64):
        s = pyphi.convert.le_index2state(idx, 6)
        for u in range(6):
            vals = (s[INPUTS[u][0]], s[INPUTS[u][1]], s[INPUTS[u][2]])
            b = gate_bit(regime, u, vals)
            tpm[idx, u] = (1.0 - eps) * b + eps * (1 - b)
    return tpm


def permute_tpm(tpm: np.ndarray, perm: tuple[int, ...]) -> np.ndarray:
    n = len(perm)
    out = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        nb = pyphi.convert.le_index2state(new_idx, n)
        ob = [0] * n
        for i, p in enumerate(perm):
            ob[p] = nb[i]
        old_idx = pyphi.convert.state2le_index(tuple(ob))
        for i, p in enumerate(perm):
            out[new_idx, i] = tpm[old_idx, p]
    return out


def relabel_tpm(tpm: np.ndarray, flip_mask: tuple[int, ...]) -> np.ndarray:
    n = len(flip_mask)
    out = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        nb = pyphi.convert.le_index2state(new_idx, n)
        ob = tuple(nb[i] ^ flip_mask[i] for i in range(n))
        old_idx = pyphi.convert.state2le_index(ob)
        for i in range(n):
            p = tpm[old_idx, i]
            out[new_idx, i] = (1.0 - p) if flip_mask[i] else p
    return out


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
                    unreachable = 0
                    for idx in range(64):
                        state = pyphi.convert.le_index2state(idx, 6)
                        try:
                            phi = float(pyphi.System(sub, state).sia().phi)
                            phis.append(phi)
                        except pyphi.exceptions.StateUnreachableError:
                            unreachable += 1
                    grid.append({
                        'formalism': formalism,
                        'regime': regime,
                        'eps': eps,
                        'n_reachable': len(phis),
                        'n_unreachable': unreachable,
                        'mean_phi_s': round(float(np.mean(phis)) if phis else 0.0, 8),
                        'max_phi_s': round(float(np.max(phis)) if phis else 0.0, 8),
                        'pos_frac': round(float(np.mean([p > 1e-9 for p in phis])) if phis else 0.0, 6),
                    })

    # Invariance checks at eps = 0.10 (24 perm + 24 relabel)
    rng = np.random.default_rng(2026122809)
    perm_fails = 0
    relabel_fails = 0
    for formalism in FORMALISMS:
        preset = pyphi.iit4_2023 if formalism == 'IIT_4_0_2023' else pyphi.iit4_2026
        with pyphi.config.override(**preset):
            for regime in REGIMES:
                tpm = build_tpm(regime, 0.10)
                sub = pyphi.Substrate(tpm)
                for _ in range(3):
                    state = tuple(int(b) for b in rng.integers(0, 2, size=6))
                    base = float(pyphi.System(sub, state).sia().phi)
                    perm = tuple(int(x) for x in rng.permutation(6))
                    p_tpm = permute_tpm(tpm, perm)
                    p_state = tuple(state[i] for i in perm)
                    p_phi = float(pyphi.System(pyphi.Substrate(p_tpm), p_state).sia().phi)
                    if abs(base - p_phi) > 1e-6:
                        perm_fails += 1
                    mask = tuple(int(b) for b in rng.integers(0, 2, size=6))
                    r_tpm = relabel_tpm(tpm, mask)
                    r_state = tuple(state[i] ^ mask[i] for i in range(6))
                    r_phi = float(pyphi.System(pyphi.Substrate(r_tpm), r_state).sia().phi)
                    if abs(base - r_phi) > 1e-6:
                        relabel_fails += 1

    elapsed_s = round(time.perf_counter() - t0, 3)
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    summary = {
        'study': 'pyphi2_cooptation_asymmetry_n6',
        'pyphi_version': getattr(pyphi, '__version__', 'unknown'),
        'elapsed_s': elapsed_s,
        'peak_memory_mb': round(peak_bytes / (1024 * 1024), 2),
        'invariance': {
            'perm_checked': 24,
            'perm_fails': perm_fails,
            'relabel_checked': 24,
            'relabel_fails': relabel_fails,
        },
        'grid': grid,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2) + '\n')
    return summary


if __name__ == '__main__':
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / 'results' / 'summary.json'
    res = run_study(target)
    print(f"pyphi2_cooptation_asymmetry_n6: {res['pyphi_version']} elapsed={res['elapsed_s']}s peak={res['peak_memory_mb']}MB inv={res['invariance']}")
