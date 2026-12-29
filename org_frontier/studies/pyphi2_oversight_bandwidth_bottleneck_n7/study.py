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

GAMMAS = [0.0, 0.25, 0.50, 0.75, 1.0]
NOISES = [0.10, 0.16, 0.24]
STATES = [(0, 0, 0, 0, 0, 0, 0), (1, 0, 1, 0, 1, 0, 1), (1, 1, 0, 1, 0, 1, 0), (1, 1, 1, 1, 1, 1, 1)]

def oversight_tpm(gamma, eps):
    tpm = np.empty((128, 7), dtype=float)
    for idx in range(128):
        b = [(idx >> k) & 1 for k in range(7)]
        a0, a1, a2, a3, a4, o0, o1 = b
        # Operational ring (A0..A4) modulated by oversight O0, O1 at strength gamma
        ring = [a0 ^ a1 ^ a4, a1 ^ a2 ^ a0, a2 ^ a3 ^ a1, a3 ^ a4 ^ a2, a4 ^ a0 ^ a3]
        guided = [ring[0] ^ o0, ring[1] ^ o0, ring[2] ^ o1, ring[3] ^ o1, ring[4] ^ (o0 ^ o1)]
        for k in range(5):
            p_on = (1.0 - gamma) * ring[k] + gamma * guided[k]
            tpm[idx, k] = (1.0 - eps) * p_on + eps * (1.0 - p_on)
        # Oversight units O0, O1: self-parity when decoupled, audit parity of operational agents when coupled
        o0_dec = o0 ^ o1
        o1_dec = o1 ^ o0
        o0_aud = (a0 ^ a1 ^ a2) ^ o1
        o1_aud = (a2 ^ a3 ^ a4) ^ o0
        p_o0 = (1.0 - gamma) * o0_dec + gamma * o0_aud
        p_o1 = (1.0 - gamma) * o1_dec + gamma * o1_aud
        tpm[idx, 5] = (1.0 - eps) * p_o0 + eps * (1.0 - p_o0)
        tpm[idx, 6] = (1.0 - eps) * p_o1 + eps * (1.0 - p_o1)
    return tpm

def flip_tpm_unit0(tpm):
    out = np.empty_like(tpm)
    for idx in range(128):
        fidx = idx ^ 1
        out[idx, :] = tpm[fidx, :]
        out[idx, 0] = 1.0 - tpm[fidx, 0]
    return out

def compute_phi(tpm, state):
    sub = pyphi.Substrate(tpm)
    sys_obj = pyphi.System(sub, state)
    try:
        return float(sys_obj.sia(formalism='IIT_4_0_2026').phi)
    except TypeError:
        old = getattr(pyphi.config, 'IIT_VERSION', None)
        pyphi.config.IIT_VERSION = 'IIT_4_0_2026'
        try:
            return float(sys_obj.sia().phi)
        finally:
            if old is not None: pyphi.config.IIT_VERSION = old

def main():
    out_path = sys.argv[1]
    tracemalloc.start()
    t0 = time.perf_counter()
    records = []
    for gamma in GAMMAS:
        for eps in NOISES:
            tpm = oversight_tpm(gamma, eps)
            for st in STATES:
                phi = compute_phi(tpm, st)
                records.append({'gamma': gamma, 'eps': eps, 'state': list(st), 'phi_s': phi})
    inv_checks = []
    for gamma in GAMMAS:
        tpm = oversight_tpm(gamma, 0.16)
        st = (1, 0, 1, 0, 1, 0, 1)
        p0 = compute_phi(tpm, st)
        p1 = compute_phi(flip_tpm_unit0(tpm), (0, 0, 1, 0, 1, 0, 1))
        inv_checks.append({'gamma': gamma, 'phi0': p0, 'phi_flip': p1, 'diff': abs(p0 - p1)})
    elapsed = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    out = {'study': 'pyphi2_oversight_bandwidth_bottleneck_n7', 'pyphi_file': pyphi.__file__, 'elapsed_s': elapsed, 'peak_mb': peak / (1024 * 1024), 'records': records, 'invariance': inv_checks}
    with open(out_path, 'w') as f:
        json.dump(out, f, indent=2)
    print(f'Study 26 done in {elapsed:.2f}s, peak={peak/(1024*1024):.2f}MB, records={len(records)}, max_inv={max(x["diff"] for x in inv_checks):.2e}')

if __name__ == '__main__':
    main()
