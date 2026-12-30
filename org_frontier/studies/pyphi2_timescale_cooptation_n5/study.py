"""Multi-Timescale Cooptation and Full Phi-Structure Persistence (n = 5)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

REGIMES = ('parity_ring', 'mixed_cooptation', 'threshold_loop')
NOISES = (0.06, 0.14)
TIMESCALES = (1, 2, 3)
FORMALISMS = ('IIT_4_0_2023', 'IIT_4_0_2026')
SAMPLE_INDICES = tuple(range(0, 32, 4))  # 8 stratified states


def build_base_sbn(regime: str, eps: float) -> np.ndarray:
    tpm = np.zeros((32, 5), dtype=float)
    for x in range(32):
        b = [(x >> u) & 1 for u in range(5)]
        for u in range(5):
            p1, p2, p3 = (u - 1) % 5, (u + 1) % 5, (u + 2) % 5
            if regime == 'parity_ring':
                g = (b[p1] ^ b[p2])
            elif regime == 'mixed_cooptation':
                if u in (0, 1):
                    g = int(b[p1] or b[p2])
                elif u == 2:
                    g = int(b[p1] ^ b[p2])
                else:
                    g = int(b[p1] and b[p2])
            elif regime == 'threshold_loop':
                g = int((b[p1] + b[p2] + b[p3]) >= 2)
            else:
                raise ValueError(regime)
            tpm[x, u] = (1.0 - eps) if g == 1 else eps
    return tpm


def sbn_at_timescale(base_sbn: np.ndarray, t: int) -> tuple[np.ndarray, float]:
    """Compute t-step state-by-unit marginal TPM via timescale.dense_time and return (sbn_t, max_ci_gap)."""
    if t == 1:
        return base_sbn, 0.0
    sbs1 = np.asarray(pyphi.convert.state_by_unit2state_by_state(base_sbn), dtype=float)
    sbst = np.asarray(pyphi.timescale.dense_time(sbs1, t), dtype=float)
    # Extract unit marginals (state-by-unit)
    sbn_t = np.asarray(pyphi.convert.state_by_state2state_by_unit(sbst), dtype=float).reshape(32, 5, order='F')
    # Measure conditional-independence gap: max |sbst - prod_u sbn_t|
    sbs_reconst = np.asarray(pyphi.convert.state_by_unit2state_by_state(sbn_t), dtype=float)
    ci_gap = float(np.max(np.abs(sbst - sbs_reconst)))
    return sbn_t, ci_gap


def run_study(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()

    grid = []
    summary = {}
    for regime in REGIMES:
        summary[regime] = {}
        for eps in NOISES:
            base_sbn = build_base_sbn(regime, eps)
            summary[regime][str(eps)] = {}
            for ts in TIMESCALES:
                sbn_t, ci_gap = sbn_at_timescale(base_sbn, ts)
                sub = pyphi.Substrate(sbn_t)
                summary[regime][str(eps)][str(ts)] = {'ci_gap': round(ci_gap, 6)}
                for form in FORMALISMS:
                    preset = pyphi.iit4_2023 if form == 'IIT_4_0_2023' else pyphi.iit4_2026
                    phis, bphis, ndists, nrels = [], [], [], []
                    with pyphi.config.override(**preset):
                        for s_idx in SAMPLE_INDICES:
                            state = tuple((s_idx >> u) & 1 for u in range(5))
                            ss = pyphi.System(sub, state)
                            phi_s = float(ss.sia().phi)
                            if phi_s > 0.0:
                                ps = ss.ces()
                                bp = float(ps.big_phi)
                                nd = len(ps.distinctions)
                                nr = int(ps.relations.num_relations())
                            else:
                                bp, nd, nr = 0.0, 0, 0
                            phis.append(phi_s)
                            bphis.append(bp)
                            ndists.append(nd)
                            nrels.append(nr)
                            grid.append({
                                'regime': regime,
                                'eps': eps,
                                't': ts,
                                'formalism': form,
                                'state_idx': s_idx,
                                'phi_s': phi_s,
                                'big_phi': bp,
                                'n_dist': nd,
                                'n_rel': nr,
                            })
                    summary[regime][str(eps)][str(ts)][form] = {
                        'mean_phi_s': float(np.mean(phis)),
                        'mean_big_phi': float(np.mean(bphis)),
                        'mean_n_dist': float(np.mean(ndists)),
                        'mean_n_rel': float(np.mean(nrels)),
                        'n_positive': int(sum(1 for v in phis if v > 0.0)),
                    }

    elapsed = round(time.perf_counter() - t0, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    result = {
        'study': 'pyphi2_timescale_cooptation_n5',
        'pyphi_version': getattr(pyphi, '__version__', 'unknown'),
        'elapsed_s': elapsed,
        'peak_memory_mb': round(peak / (1024 * 1024), 3),
        'n_evaluations': len(grid),
        'summary': summary,
        'grid': grid,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2))
    return result


if __name__ == '__main__':
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / 'results' / 'summary.json'
    res = run_study(target)
    print(f"pyphi2_timescale_cooptation_n5: {res['pyphi_version']} elapsed={res['elapsed_s']}s peak={res['peak_memory_mb']}MB")
