import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_het5(tp, tu):
    w = np.zeros((5, 5), dtype=float)
    w[0,1]=0.65; w[1,0]=0.65
    for u in (2,3,4):
        w[1,u]=0.60; w[u,1]=0.60; w[u, 2+((u-1)%3)]=0.45
    temps = np.array([tp, tp, tu, tu, tu])
    sbn = np.zeros((32, 5), dtype=float)
    for idx in range(32):
        spins = np.array([1.0 if ((idx >> b) & 1) else -1.0 for b in range(5)])
        fields = spins @ w
        sbn[idx, :] = 1.0 / (1.0 + np.exp(-2.0 * fields / temps))
    return pyphi.Substrate(sbn)

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*5, (1,)*5, (1,0,1,0,1), (0,1,0,1,0)]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for tp, tu in [(0.25, 0.25), (1.20, 0.25), (0.25, 1.20), (1.20, 1.20)]:
            sub = build_het5(tp, tu)
            for st in states:
                rows.append({"form": form, "tp": tp, "tu": tu, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 126 done ({pyphi.__version__}): {len(rows)} het-temp evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
