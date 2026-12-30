"""Full Phi-Structure (big_phi, distinctions, relations) of 5-Node Möbius Cooptation under PyPhi 2.0 (n = 5)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

REGIMES = ('threat_and', 'blackmail_asym', 'inspiration_maj', 'reason_xor')
NOISES = (0.05, 0.10, 0.20)
FORMALISMS = ('IIT_4_0_2023', 'IIT_4_0_2026')
INPUTS = ((2, 3), (0, 2), (0, 1, 4), (1, 2, 4), (0, 3))
STATES = (
    (0, 0, 0, 0, 0),
    (1, 1, 1, 1, 1),
    (1, 0, 1, 0, 1),
    (0, 0, 1, 0, 0),
    (0, 1, 0, 1, 1),
    (1, 1, 0, 1, 0),
)


def gate_bit(regime: str, vals: tuple[int, ...]) -> int:
    if regime == 'threat_and':
        return int(all(vals))
    if regime == 'blackmail_asym':
        if len(vals) == 2:
            return int(vals[0] == 1 and vals[1] == 0)
        return int((vals[0] == 1 and vals[1] == 1) or (vals[0] == 1 and vals[2] == 0))
    if regime == 'inspiration_maj':
        return int(sum(vals) * 2 >= len(vals))
    if regime == 'reason_xor':
        return int(sum(vals) % 2 == 1)
    raise ValueError(regime)


def build_tpm(regime: str, eps: float) -> np.ndarray:
    tpm = np.zeros((32, 5), dtype=float)
    for idx in range(32):
        s = pyphi.convert.le_index2state(idx, 5)
        for u in range(5):
            vals = tuple(s[i] for i in INPUTS[u])
            b = gate_bit(regime, vals)
            tpm[idx, u] = (1.0 - eps) * b + eps * (1 - b)
    return tpm


def run_study(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()
    grid = []
    rel_gt_dist_checked = 0
    rel_gt_dist_pass = 0
    for regime in REGIMES:
        for eps in NOISES:
            sub = pyphi.Substrate(build_tpm(regime, eps))
            row = {'regime': regime, 'eps': eps}
            for form in FORMALISMS:
                ft0 = time.perf_counter()
                st_rows = []
                for st in STATES:
                    res = pyphi.analyze(sub, st, formalism=form, compute='full', parallel=False, progress=False)
                    phi_s = float(res.sia.phi)
                    big_phi = float(res.phi)
                    nd = len(res.distinctions)
                    sum_d = float(sum(float(d.phi) for d in res.distinctions))
                    sum_r = float(res.relations.sum_phi()) if hasattr(res.relations, 'sum_phi') else float(big_phi - sum_d)
                    if nd >= 4:
                        rel_gt_dist_checked += 1
                        if sum_r > sum_d:
                            rel_gt_dist_pass += 1
                    st_rows.append({
                        'state': list(st), 'phi_s': round(phi_s, 8), 'big_phi': round(big_phi, 8),
                        'n_dist': nd, 'sum_phi_d': round(sum_d, 8), 'sum_phi_r': round(sum_r, 8),
                    })
                row[form] = {
                    'mean_phi_s': round(float(np.mean([x['phi_s'] for x in st_rows])), 8),
                    'mean_big_phi': round(float(np.mean([x['big_phi'] for x in st_rows])), 8),
                    'max_big_phi': round(float(np.max([x['big_phi'] for x in st_rows])), 8),
                    'mean_n_dist': round(float(np.mean([x['n_dist'] for x in st_rows])), 4),
                    'elapsed_s': round(time.perf_counter() - ft0, 3),
                    'states': st_rows,
                }
            grid.append(row)

    elapsed = time.perf_counter() - t0
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    e10 = {r['regime']: r['IIT_4_0_2026']['mean_big_phi'] for r in grid if r['eps'] == 0.10}
    h1_pass = e10['reason_xor'] > max(e10['threat_and'], e10['blackmail_asym'], e10['inspiration_maj'])
    h2_pass = (rel_gt_dist_checked > 0 and rel_gt_dist_pass == rel_gt_dist_checked)
    h3_pass = all(r['IIT_4_0_2026']['mean_big_phi'] <= r['IIT_4_0_2023']['mean_big_phi'] + 1e-6 for r in grid)

    summary = {
        'study': 'pyphi2_full_structure_cooptation_n5',
        'pyphi_version': getattr(pyphi, '__version__', 'unknown'),
        'n_units': 5,
        'elapsed_s': round(elapsed, 3),
        'peak_traced_mb': round(peak_bytes / 1e6, 2),
        'hypotheses': {'H1': h1_pass, 'H2': h2_pass, 'H3': h3_pass},
        'rel_gt_dist': {'checked': rel_gt_dist_checked, 'passed': rel_gt_dist_pass},
        'eps_010_2026_mean_big_phi': e10,
        'grid': grid,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2))
    print(f'[pyphi2_full_structure_cooptation_n5] {summary["pyphi_version"]} elapsed={summary["elapsed_s"]}s peak={summary["peak_traced_mb"]}MB hyps={summary["hypotheses"]} e10={e10}')
    return summary


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / 'results' / 'summary.json'
    run_study(out)