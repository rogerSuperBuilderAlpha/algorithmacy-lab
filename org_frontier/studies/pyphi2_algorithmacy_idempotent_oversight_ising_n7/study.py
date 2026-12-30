import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_w_n7(gamma):
    # 0=Platform, 1=Idempotent Interface, 2..6=Users
    w = np.zeros((7, 7), dtype=float)
    w[0, 1] = 0.65
    w[1, 0] = 0.65 * gamma
    for u in range(2, 7):
        w[0, u] = 0.55 * (1.0 - 0.5 * gamma)
        w[1, u] = 0.50 * gamma
        w[u, 1] = 0.55 * gamma
        w[u, 0] = 0.35 * gamma
        w[u, 2 + ((u - 1) % 5)] = 0.35
    return w

tracemalloc.start()
t0 = time.perf_counter()
gammas = [0.0, 0.33, 0.67, 1.0]
temps = [0.9, 1.2, 1.5]
states = [(0,)*7, (1,0,1,0,1,0,1), (0,1,0,1,0,1,0), (1,1,0,0,1,1,0)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for g in gammas:
        w = build_w_n7(g)
        for temp in temps:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=temp))
            for st in states:
                rows.append({"gamma": g, "temp": temp, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
    perm = [0, 1, 3, 4, 5, 6, 2]
    inv = []
    for g in gammas:
        w = build_w_n7(g)
        st = (1,0,1,0,0,1,0)
        phi0 = float(pyphi.System(pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=1.2)), st).sia().phi)
        wp = w[np.ix_(perm, perm)]
        phip = float(pyphi.System(pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, wp, temperature=1.2)), tuple(st[p] for p in perm)).sia().phi)
        inv.append({"gamma": g, "diff": abs(phi0 - phip)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 57 done ({pyphi.__version__}): {len(rows)} n=7 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
