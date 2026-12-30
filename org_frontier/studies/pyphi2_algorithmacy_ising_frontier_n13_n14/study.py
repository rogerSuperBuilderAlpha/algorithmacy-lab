import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_sparse(n, aud):
    w = np.zeros((n, n), dtype=float)
    w[0,1]=0.6; w[1,0]=0.6*aud
    for u in range(2, n):
        w[1,u]=0.45; w[u,1]=0.45*aud; w[u, 2 + ((u - 1) % (n - 2))]=0.35
    return w

tracemalloc.start()
t0 = time.perf_counter()
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for n in (13, 14):
        for aud in (0.0, 0.8):
            ts = time.perf_counter()
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_sparse(n, aud), temperature=1.3))
            sia = pyphi.System(sub, (0,)*n).sia()
            dt = time.perf_counter() - ts
            rows.append({"n": n, "aud": aud, "phi_s": float(sia.phi), "sec": round(dt, 3)})
            print(f"  n={n} aud={aud}: phi_s={float(sia.phi):.6f} in {dt:.3f}s", flush=True)
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 98 done ({pyphi.__version__}): {len(rows)} frontier evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
