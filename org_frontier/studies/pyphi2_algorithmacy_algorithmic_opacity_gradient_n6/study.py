import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_op6(op):
    vis = 1.0 - op
    w = np.zeros((6, 6), dtype=float)
    w[0,1]=0.65; w[1,0]=0.60*vis
    for u in range(2, 6):
        w[1,u]=0.55; w[u,1]=0.55*vis; w[u, 2+((u-1)%4)]=0.35
    return pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.95))

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1)]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for op in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0):
            sub = build_op6(op)
            for st in states:
                rows.append({"form": form, "op": op, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 111 done ({pyphi.__version__}): {len(rows)} opacity evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
