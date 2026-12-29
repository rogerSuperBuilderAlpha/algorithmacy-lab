import json, os, sys, time, tracemalloc, warnings
import numpy as np
os.environ['PYPHI_WELCOME_OFF'] = '1'
warnings.filterwarnings('ignore')
import pyphi
if hasattr(pyphi.config, 'progress_bars'):
    pyphi.config.progress_bars = False
    pyphi.config.parallel = False
else:
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

MODES = {
    'threat': (1.0, 0.0, 0.0, 0.0),
    'blackmail': (0.0, 1.0, 0.0, 0.0),
    'inspiration': (0.0, 0.0, 1.0, 0.0),
    'reason': (0.0, 0.0, 0.0, 1.0),
    'threat+blackmail': (0.5, 0.5, 0.0, 0.0),
    'threat+inspiration': (0.5, 0.0, 0.5, 0.0),
    'blackmail+inspiration': (0.0, 0.5, 0.5, 0.0),
    'reason+threat': (0.5, 0.0, 0.0, 0.5),
    'reason+blackmail': (0.0, 0.5, 0.0, 0.5),
    'reason+inspiration': (0.0, 0.0, 0.5, 0.5),
    'all_four': (0.25, 0.25, 0.25, 0.25),
}
NOISES = [0.08, 0.14, 0.22]
STATES = [(0, 0, 0, 0, 0), (1, 0, 1, 0, 1), (1, 1, 0, 1, 0), (1, 1, 1, 1, 1)]
FORMALISMS = ['IIT_4_0_2023', 'IIT_4_0_2026']

def mode_tpm(weights, eps):
    w_t, w_b, w_i, w_r = weights
    tpm = np.empty((32, 5), dtype=float)
    for idx in range(32):
        u0, u1, u2, p0, p1 = [(idx >> k) & 1 for k in range(5)]
        # Threat: coercive AND-lock from platform
        t_out = [p0 & p1 & u0, p0 & p1 & u1, p0 & p1 & u2, u0 & u1 & u2, p0 & u0 & u1]
        # Blackmail: asymmetric leverage (P0 dominates U0/U1, P1 monitors U2/P0)
        b_out = [p0 & (u0 | u1), p0 & (u1 ^ p1), p1 & (u2 | u0), u0 & (u1 | u2), (p0 & u2) | (u0 & u1)]
        # Inspiration: broadcast OR-amplification
        i_out = [p0 | p1 | u1, p0 | p1 | u2, p0 | p1 | u0, u0 | u1 | u2, p0 | u1 | u2]
        # Reason: reciprocal parity / deliberation across agents and platform
        r_out = [u0 ^ u1 ^ p0, u1 ^ u2 ^ p1, u2 ^ u0 ^ p0, u0 ^ u1 ^ p1, u1 ^ u2 ^ p0]
        for k in range(5):
            p_on = w_t * t_out[k] + w_b * b_out[k] + w_i * i_out[k] + w_r * r_out[k]
            tpm[idx, k] = (1.0 - eps) * p_on + eps * (1.0 - p_on)
    return tpm

def flip_tpm_unit0(tpm):
    out = np.empty_like(tpm)
    for idx in range(32):
        fidx = idx ^ 1
        out[idx, :] = tpm[fidx, :]
        out[idx, 0] = 1.0 - tpm[fidx, 0]
    return out

def compute_phi(tpm, state, formalism):
    sub = pyphi.Substrate(tpm)
    sys_obj = pyphi.System(sub, state)
    try:
        return float(sys_obj.sia(formalism=formalism).phi)
    except TypeError:
        old = getattr(pyphi.config, 'IIT_VERSION', None)
        pyphi.config.IIT_VERSION = formalism
        try:
            return float(sys_obj.sia().phi)
        finally:
            if old is not None: pyphi.config.IIT_VERSION = old

def main():
    out_path = sys.argv[1]
    tracemalloc.start()
    t0 = time.perf_counter()
    records = []
    for mname, weights in MODES.items():
        for eps in NOISES:
            tpm = mode_tpm(weights, eps)
            for form in FORMALISMS:
                for st in STATES:
                    phi = compute_phi(tpm, st, form)
                    records.append({'mode': mname, 'eps': eps, 'formalism': form, 'state': list(st), 'phi_s': phi})
    inv_checks = []
    for mname, weights in MODES.items():
        tpm = mode_tpm(weights, 0.14)
        st = (1, 0, 1, 0, 1)
        p0 = compute_phi(tpm, st, 'IIT_4_0_2026')
        p1 = compute_phi(flip_tpm_unit0(tpm), (0, 0, 1, 0, 1), 'IIT_4_0_2026')
        inv_checks.append({'mode': mname, 'phi0': p0, 'phi_flip': p1, 'diff': abs(p0 - p1)})
    elapsed = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    out = {'study': 'pyphi2_cooptation_four_factor_ablation_n5', 'pyphi_file': pyphi.__file__, 'elapsed_s': elapsed, 'peak_mb': peak / (1024 * 1024), 'records': records, 'invariance': inv_checks}
    with open(out_path, 'w') as f:
        json.dump(out, f, indent=2)
    print(f'Study 25 done in {elapsed:.2f}s, peak={peak/(1024*1024):.2f}MB, records={len(records)}, max_inv={max(x["diff"] for x in inv_checks):.2e}')

if __name__ == '__main__':
    main()
