import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_w_n8_coal(k, indep_med):
    # 0=Platform, 1=Mediator, 2..7=6 Users
    w = np.zeros((8, 8), dtype=float)
    w[0, 1] = 0.65
    if indep_med and k > 0:
        w[1, 0] = 0.60
    for u in range(2, 8):
        w[1, u] = 0.55
        w[u, 2 + ((u - 1) % 6)] = 0.35
    for u in range(2, 2 + k):
        w[u, 1] = 0.55
        if indep_med:
            w[u, 0] = 0.30
    return w

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*8, (1,0,1,0,1,0,1,0), (0,1,0,1,0,1,0,1), (1,1,0,0,1,1,0,0)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for mode, indep in [("independent_mediator", True), ("coopted_mediator", False)]:
        for k in range(7):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_w_n8_coal(k, indep), temperature=1.15))
            for st in states:
                sia = pyphi.System(sub, st).sia()
                rows.append({"mode": mode, "k": k, "state": list(st), "phi_s": float(sia.phi), "norm_phi": float(sia.normalized_phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 80 done ({pyphi.__version__}): {len(rows)} n=8 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
