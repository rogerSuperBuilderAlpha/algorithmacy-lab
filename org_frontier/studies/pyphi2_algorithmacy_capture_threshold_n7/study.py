"""Study 38: Platform capture phase transition in a 7-unit triadic system (n=7)."""
import json
import sys
import time
import tracemalloc
import numpy as np
import pyphi

STATES = [
    (0, 0, 0, 0, 0, 0, 0),
    (1, 0, 0, 0, 0, 0, 0),
    (0, 1, 0, 0, 0, 0, 0),
    (1, 1, 0, 1, 0, 1, 0),
    (0, 1, 1, 0, 1, 1, 0),
    (1, 0, 1, 1, 0, 0, 1),
    (0, 0, 1, 1, 1, 0, 1),
    (1, 1, 1, 1, 1, 1, 1),
]
ALPHAS = [0.0, 0.25, 0.50, 0.75, 1.0]
EPS = 0.08

def build_tpm(alpha: float) -> np.ndarray:
    n = 7
    sbn = np.zeros((1 << n, n), dtype=float)
    hi, lo = 1.0 - EPS, EPS
    for s in range(1 << n):
        b = [(s >> u) & 1 for u in range(n)]
        p = b[0]
        agents = b[1:]
        # Platform P = noisy XOR(a0, a2, a4)
        sbn[s, 0] = hi if (agents[0] ^ agents[2] ^ agents[4]) else lo
        for i in range(6):
            p_reason = hi if (p ^ agents[(i - 1) % 6] ^ agents[(i + 1) % 6]) else lo
            p_capture = hi if p else lo
            sbn[s, 1 + i] = (1.0 - alpha) * p_reason + alpha * p_capture
    return sbn

def permute_sbn(sbn: np.ndarray, perm: list[int]) -> np.ndarray:
    n = len(perm)
    out = np.zeros_like(sbn)
    for s_new in range(1 << n):
        b_new = [(s_new >> u) & 1 for u in range(n)]
        s_old = 0
        for k, old_u in enumerate(perm):
            if b_new[k]:
                s_old |= (1 << old_u)
        for k, old_u in enumerate(perm):
            out[s_new, k] = sbn[s_old, old_u]
    return out

def main():
    out_path = sys.argv[1]
    tracemalloc.start()
    t0 = time.perf_counter()
    rows = []
    for formalism_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
        with pyphi.config.override(**preset, progress_bars=False):
            for alpha in ALPHAS:
                sub = pyphi.Substrate(build_tpm(alpha))
                for st in STATES:
                    sia = pyphi.System(sub, st).sia()
                    rows.append({
                        "formalism": formalism_name,
                        "alpha": alpha,
                        "state": list(st),
                        "phi_s": float(sia.phi),
                    })

    rng = np.random.default_rng(3800)
    inv_checks = []
    with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
        for idx, alpha in enumerate(ALPHAS):
            sbn = build_tpm(alpha)
            st = STATES[idx]
            perm = rng.permutation(7).tolist()
            st_p = tuple(st[old_u] for old_u in perm)
            phi0 = float(pyphi.System(pyphi.Substrate(sbn), st).sia().phi)
            phi1 = float(pyphi.System(pyphi.Substrate(permute_sbn(sbn, perm)), st_p).sia().phi)
            inv_checks.append({
                "alpha": alpha,
                "state": list(st),
                "perm": perm,
                "phi0": phi0,
                "phi1": phi1,
                "abs_diff": abs(phi0 - phi1),
            })

    elapsed = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    out = {
        "study": "pyphi2_algorithmacy_capture_threshold_n7",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": elapsed,
        "peak_mem_mb": peak / (1024 * 1024),
        "n_sia": len(rows),
        "rows": rows,
        "inv_checks": inv_checks,
    }
    with open(out_path, "w") as f:
        json.dump(out, f, indent=2)
    print(f"Done Study 38: {len(rows)} SIA, {len(inv_checks)} inv in {elapsed:.2f}s, peak {peak/1e6:.2f}MB")

if __name__ == "__main__":
    main()
