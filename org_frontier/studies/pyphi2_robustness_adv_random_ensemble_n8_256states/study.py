import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]
rng = np.random.default_rng(1390)
graphs = []
for i in range(2):
    w = np.zeros((8, 8), dtype=float)
    w[0,1] = rng.uniform(0.5, 0.8)
    for u in range(2, 8): w[1,u] = rng.uniform(0.4, 0.7)
    for a in range(2, 8):
        for b in range(2, 8):
            if a != b and rng.random() < 0.45: w[a,b] = rng.uniform(0.3, 0.65)
    graphs.append(("oneway", i, w))
for i in range(2):
    w = np.zeros((8, 8), dtype=float)
    for u in range(8):
        w[u, (u+1)%8] = rng.uniform(0.48, 0.75)
        w[(u+1)%8, u] = rng.uniform(0.42, 0.70)
    for a in range(8):
        for b in range(8):
            if a != b and w[a,b] == 0 and rng.random() < 0.15: w[a,b] = rng.uniform(0.25, 0.48)
    graphs.append(("reciprocal", i, w))

all_states = [tuple((idx >> b) & 1 for b in range(8)) for idx in range(256)]
tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for grp, gi, w in graphs:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.95))
            vals = [float(pyphi.System(sub, st).sia().phi) for st in all_states]
            pos = sum(1 for v in vals if v > 1e-12)
            rows.append({"form": form, "group": grp, "i": gi, "pos": pos, "mean": float(np.mean(vals)), "max": float(np.max(vals))})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 139 done ({pyphi.__version__}): 2048 n=8 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
