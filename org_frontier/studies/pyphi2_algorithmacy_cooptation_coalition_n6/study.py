import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_w(k):
    # 0=Platform, 1..5=Users; first k users form an active feedback coalition
    w = np.zeros((6, 6), dtype=float)
    for u in range(1, 6):
        w[0, u] = 0.65
        w[u, 1 + (u % 5)] = 0.35
    for u in range(1, 1 + k):
        w[u, 0] = 0.60
        for v in range(1, 1 + k):
            if u != v:
                w[u, v] = 0.35
    return w

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1), (0,0,1,1,0,0), (1,1,1,1,1,1)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for k in range(6):
        sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_w(k), temperature=1.15))
        for st in states:
            rows.append({"coalition_k": k, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
    perm = [0, 2, 1, 4, 3, 5]
    inv = []
    for k in [0, 2, 5]:
        w = build_w(k); st = (1,0,1,0,0,1)
        phi0 = float(pyphi.System(pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=1.15)), st).sia().phi)
        wp = w[np.ix_(perm, perm)]
        phip = float(pyphi.System(pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, wp, temperature=1.15)), tuple(st[p] for p in perm)).sia().phi)
        inv.append({"k": k, "diff": abs(phi0 - phip)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 64 done ({pyphi.__version__}): {len(rows)} n=6 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
