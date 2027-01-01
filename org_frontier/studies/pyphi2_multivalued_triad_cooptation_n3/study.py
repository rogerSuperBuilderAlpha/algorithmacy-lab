"""Multivalued (Ternary) Cooptation Triad under PyPhi 2.0 (n = 3, alphabet = (3, 3, 3))."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

REGIMES = ('threat_clamp', 'blackmail_asymmetry', 'inspiration_consensus', 'reason_mod3')
NOISES = (0.0, 0.05, 0.10, 0.20)
FORMALISMS = ('IIT_4_0_2023', 'IIT_4_0_2026')
ARITIES = (3, 3, 3)
INPUTS = ((1, 2), (0, 2), (0, 1))
FULL_STATES = ((0,0,0), (1,1,1), (2,2,2), (0,1,2), (2,1,0), (1,2,0), (0,2,1), (1,0,2), (2,0,1))


def gate_val(regime: str, a: int, b: int) -> int:
    if regime == 'threat_clamp':
        return min(a, b)
    if regime == 'blackmail_asymmetry':
        if a == 2 and b == 0:
            return 2
        return 1 if a >= 1 else 0
    if regime == 'inspiration_consensus':
        return (a + b + 1) // 2
    if regime == 'reason_mod3':
        return (a + b) % 3
    raise ValueError(regime)


def build_marginals(regime: str, eps: float) -> list[np.ndarray]:
    marginals = []
    for u in range(3):
        p = np.full((3, 3, 3, 3), eps / 2.0, dtype=float)
        i0, i1 = INPUTS[u]
        for st in np.ndindex(ARITIES):
            target = gate_val(regime, st[i0], st[i1])
            p[(*st, target)] = 1.0 - eps
        marginals.append(p)
    return marginals


def relabel_unit(marginals: list[np.ndarray], unit: int, perm: tuple[int, ...]) -> list[np.ndarray]:
    inv = [0] * len(perm)
    for o, n in enumerate(perm):
        inv[n] = o
    out = []
    for u, m in enumerate(marginals):
        m2 = np.take(m, inv, axis=unit)
        if u == unit:
            m2 = np.take(m2, inv, axis=-1)
        out.append(m2)
    return out


def permute_units(marginals: list[np.ndarray], uperm: tuple[int, ...]) -> list[np.ndarray]:
    return [np.transpose(marginals[uperm[nu]], (*uperm, 3)).copy() for nu in range(3)]


def safe_sia(sub: pyphi.Substrate, st: tuple[int, ...], form: str) -> tuple[float, bool]:
    try:
        r = pyphi.analyze(sub, st, formalism=form, compute='sia', parallel=False, progress=False)
        return float(r.phi), True
    except pyphi.exceptions.StateUnreachableForwardsError:
        return 0.0, False


def run_study(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()
    grid = []
    all_states = list(np.ndindex(ARITIES))
    for regime in REGIMES:
        for eps in NOISES:
            sub = pyphi.Substrate(marginals=build_marginals(regime, eps))
            row = {'regime': regime, 'eps': eps}
            for form in FORMALISMS:
                ft0 = time.perf_counter()
                vals = []
                reach = 0
                for st in all_states:
                    p, ok = safe_sia(sub, st, form)
                    if ok:
                        reach += 1
                        vals.append(p)
                bp_vals = []
                for st in FULL_STATES:
                    try:
                        rf = pyphi.analyze(sub, st, formalism=form, compute='full', parallel=False, progress=False)
                        bp_vals.append(float(rf.phi))
                    except pyphi.exceptions.StateUnreachableForwardsError:
                        pass
                row[form] = {
                    'reachable_states': reach,
                    'mean_phi_s': round(float(np.mean(vals)) if vals else 0.0, 8),
                    'max_phi_s': round(float(np.max(vals)) if vals else 0.0, 8),
                    'mean_big_phi_sample': round(float(np.mean(bp_vals)) if bp_vals else 0.0, 8),
                    'elapsed_s': round(time.perf_counter() - ft0, 3),
                }
            grid.append(row)

    # Invariance controls at eps=0.10: 4 regimes x 4 states x 2 formalisms = 32 relabel + 32 perm
    sperm = (1, 2, 0)
    uperm = (1, 2, 0)
    ctrl_states = ((0, 0, 0), (1, 2, 0), (2, 1, 2), (0, 2, 1))
    rel_fails, perm_fails = [], []
    for regime in REGIMES:
        ms = build_marginals(regime, 0.10)
        sub0 = pyphi.Substrate(marginals=ms)
        sub_r = pyphi.Substrate(marginals=relabel_unit(ms, 0, sperm))
        sub_p = pyphi.Substrate(marginals=permute_units(ms, uperm))
        for st in ctrl_states:
            st_r = (sperm[st[0]], st[1], st[2])
            st_p = tuple(st[i] for i in uperm)
            for form in FORMALISMS:
                p0, _ = safe_sia(sub0, st, form)
                pr, _ = safe_sia(sub_r, st_r, form)
                pp, _ = safe_sia(sub_p, st_p, form)
                if abs(p0 - pr) > 1e-6:
                    rel_fails.append({'regime': regime, 'st': list(st), 'form': form, 'p0': p0, 'pr': pr})
                if abs(p0 - pp) > 1e-6:
                    perm_fails.append({'regime': regime, 'st': list(st), 'form': form, 'p0': p0, 'pp': pp})

    elapsed = time.perf_counter() - t0
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    h1_pass = all(r['IIT_4_0_2026']['mean_phi_s'] == 0.0 for r in grid if r['eps'] == 0.0)
    e10 = {r['regime']: r['IIT_4_0_2026']['mean_phi_s'] for r in grid if r['eps'] == 0.10}
    h2_pass = e10['reason_mod3'] > max(e10['threat_clamp'], e10['blackmail_asymmetry'], e10['inspiration_consensus'])
    h3_pass = all(r['IIT_4_0_2026']['mean_phi_s'] <= r['IIT_4_0_2023']['mean_phi_s'] + 1e-9 for r in grid)
    h4_pass = (len(rel_fails) == 0 and len(perm_fails) == 0)

    summary = {
        'study': 'pyphi2_multivalued_triad_cooptation_n3',
        'pyphi_version': getattr(pyphi, '__version__', 'unknown'),
        'n_units': 3,
        'alphabet': [3, 3, 3],
        'elapsed_s': round(elapsed, 3),
        'peak_traced_mb': round(peak_bytes / 1e6, 2),
        'hypotheses': {'H1': h1_pass, 'H2': h2_pass, 'H3': h3_pass, 'H4': h4_pass},
        'eps_010_2026_means': e10,
        'invariance': {'relabel_checked': 32, 'relabel_fails': rel_fails, 'perm_checked': 32, 'perm_fails': perm_fails},
        'grid': grid,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2))
    print(f'[pyphi2_multivalued_triad_cooptation_n3] {summary["pyphi_version"]} elapsed={summary["elapsed_s"]}s peak={summary["peak_traced_mb"]}MB hyps={summary["hypotheses"]} e10={e10}')
    return summary


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / 'results' / 'summary.json'
    run_study(out)