import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_drop_n6(drop):
    up = 1.0 - drop
    w = np.zeros((6, 6), dtype=float)
    w[0,1]=0.65; w[1,0]=0.65*up
    for u in range(2, 6):
        w[0,u]=0.45; w[1,u]=0.45*up; w[u,1]=0.55*up; w[u,2+((u-1)%4)]=0.35
    return w

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for drop in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0):
        for temp in (0.9, 1.3):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_drop_n6(drop), temperature=temp))
            for st in states:
                rows.append({"drop": drop, "T": temp, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 93 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
