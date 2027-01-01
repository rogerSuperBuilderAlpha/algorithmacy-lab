"""6-Node Platform Oversight and Coalition Governance under PyPhi 2.0 (n = 6)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

REGIMES = ('captured_hub', 'split_blackmail', 'quorum_coalition', 'deliberative_parity')
NOISES = (0.0, 0.05, 0.10, 0.20)
FORMALISMS = ('IIT_4_0_2023', 'IIT_4_0_2026')
INPUTS = (
    (1, 4, 5),  # 0: P <- (M, W, C)
    (0, 2, 3),  # 1: M <- (P, A1, A2)
    (1, 3, 5),  # 2: A1 <- (M, A2, C)
    (1, 2, 4),  # 3: A2 <- (M, A1, W)
    (0, 1, 5),  # 4: W <- (P, M, C)
    (2, 3, 4),  # 5: C <- (A1, A2, W)
)


def gate_bit(regime: str, vals: tuple[int, int, int]) -> int:
    a, b, c = vals
    if regime == 'captured_hub':
        return int(a and b and c)
    if regime == 'split_blackmail':
        return int((a and (not c)) or (a and b))
    if regime == 'quorum_coalition':
        return int((a + b + c) >= 2)
    if regime == 'deliberative_parity':
        return int((a + b + c) % 2 == 1)
    raise ValueError(regime)


def build_tpm(regime: str, eps: float) -> np.ndarray:
    tpm = np.zeros((64, 6), dtype=float)
    for idx in range(64):
        s = pyphi.convert.le_index2state(idx, 6)
        for u in range(6):
            vals = (s[INPUTS[u][0]], s[INPUTS[u][1]], s[INPUTS[u][2]])
            b = gate_bit(regime, vals)
            tpm[idx, u] = (1.0 - eps) * b + eps * (1 - b)
    return tpm


def permute_tpm(tpm: np.ndarray, perm: tuple[int, ...]) -> np.ndarray:
    n = len(perm)
    inv = [0] * n
    for ni, oi in enumerate(perm):
        inv[oi] = ni
    out = np.zeros_like(tpm)
    for idx in range(2**n):
        st = pyphi.convert.le_index2state(idx, n)
        old_st = tuple(st[inv[k]] for k in range(n))
        old_idx = pyphi.convert.state2le_index(old_st)
        for nj in range(n):
            out[idx, nj] = tpm[old_idx, perm[nj]]
    return out


def flip_tpm(tpm: np.ndarray, unit: int) -> np.ndarray:
    n = tpm.shape[1]
    out = np.zeros_like(tpm)
    for idx in range(2**n):
        s = list(pyphi.convert.le_index2state(idx, n))
        s[unit] = 1 - s[unit]
        old_idx = pyphi.convert.state2le_index(tuple(s))
        row = tpm[old_idx].copy()
        row[unit] = 1.0 - row[unit]
        out[idx] = row
    return out


def safe_phi_s(sub: pyphi.Substrate, state: tuple[int, ...], formalism: str) -> tuple[float, bool]:
    try:
        sia = pyphi.analyze(sub, state, formalism=formalism, compute='sia', parallel=False, progress=False)
        return float(sia.phi), True
    except pyphi.exceptions.StateUnreachableForwardsError:
        return 0.0, False


def run_study(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()
    grid = []
    for regime in REGIMES:
        for eps in NOISES:
            tpm = build_tpm(regime, eps)
            sub = pyphi.Substrate(tpm)
            row = {'regime': regime, 'eps': eps}
            for form in FORMALISMS:
                ft0 = time.perf_counter()
                vals = []
                reachable = 0
                pos = 0
                for idx in range(64):
                    st = pyphi.convert.le_index2state(idx, 6)
                    phi_s, ok = safe_phi_s(sub, st, form)
                    if ok:
                        reachable += 1
                        vals.append(phi_s)
                        if phi_s > 1e-9:
                            pos += 1
                row[form] = {
                    'reachable_states': reachable,
                    'positive_states': pos,
                    'mean_phi_s': round(float(np.mean(vals)) if vals else 0.0, 8),
                    'max_phi_s': round(float(np.max(vals)) if vals else 0.0, 8),
                    'elapsed_s': round(time.perf_counter() - ft0, 3),
                }
            grid.append(row)

    # Invariance controls at eps=0.10: 4 regimes x 4 states x 2 formalisms = 32 perm + 32 relabel
    perm = (2, 0, 5, 1, 3, 4)
    test_states = ((0, 0, 0, 0, 0, 0), (1, 1, 1, 1, 1, 1), (1, 0, 1, 0, 1, 0), (0, 1, 1, 0, 0, 1))
    perm_fails = []
    relabel_fails = []
    for regime in REGIMES:
        tpm = build_tpm(regime, 0.10)
        sub = pyphi.Substrate(tpm)
        sub_p = pyphi.Substrate(permute_tpm(tpm, perm))
        sub_f = pyphi.Substrate(flip_tpm(tpm, 0))
        for st in test_states:
            st_p = tuple(st[perm[j]] for j in range(6))
            st_f = (1 - st[0], *st[1:])
            for form in FORMALISMS:
                p0, _ = safe_phi_s(sub, st, form)
                pp, _ = safe_phi_s(sub_p, st_p, form)
                pf, _ = safe_phi_s(sub_f, st_f, form)
                if abs(p0 - pp) > 1e-6:
                    perm_fails.append({'regime': regime, 'state': list(st), 'form': form, 'p0': p0, 'pp': pp})
                if abs(p0 - pf) > 1e-6:
                    relabel_fails.append({'regime': regime, 'state': list(st), 'form': form, 'p0': p0, 'pf': pf})

    elapsed = time.perf_counter() - t0
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    h1_pass = all(r['IIT_4_0_2026']['mean_phi_s'] == 0.0 for r in grid if r['eps'] == 0.0)
    e10 = {r['regime']: r['IIT_4_0_2026']['mean_phi_s'] for r in grid if r['eps'] == 0.10}
    h2_pass = e10['deliberative_parity'] > max(e10['captured_hub'], e10['split_blackmail'], e10['quorum_coalition'])
    h3_pass = all(r['IIT_4_0_2026']['mean_phi_s'] <= r['IIT_4_0_2023']['mean_phi_s'] + 1e-9 for r in grid)
    h4_pass = (len(perm_fails) == 0 and len(relabel_fails) == 0)

    summary = {
        'study': 'pyphi2_coalition_oversight_n6',
        'pyphi_version': getattr(pyphi, '__version__', 'unknown'),
        'n_units': 6,
        'elapsed_s': round(elapsed, 3),
        'peak_traced_mb': round(peak_bytes / 1e6, 2),
        'hypotheses': {'H1': h1_pass, 'H2': h2_pass, 'H3': h3_pass, 'H4': h4_pass},
        'eps_010_2026_means': e10,
        'invariance': {'perm_checked': 32, 'perm_fails': perm_fails, 'relabel_checked': 32, 'relabel_fails': relabel_fails},
        'grid': grid,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2))
    print(f'[pyphi2_coalition_oversight_n6] {summary["pyphi_version"]} elapsed={summary["elapsed_s"]}s peak={summary["peak_traced_mb"]}MB hyps={summary["hypotheses"]} e10={e10}')
    return summary


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / 'results' / 'summary.json'
    run_study(out)