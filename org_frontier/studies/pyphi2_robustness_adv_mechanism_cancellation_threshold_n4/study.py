import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]
all_states = [tuple((idx >> b) & 1 for b in range(4)) for idx in range(16)]
alphas = [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5]
w0 = 0.75

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for alpha in alphas:
            w = np.zeros((4, 4), dtype=float)
            for u in range(4): w[u, (u+1)%4] = w0
            w[2, 0] = -alpha * w0
            w[0, 2] = -alpha * w0
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.85))
            vals = [float(pyphi.System(sub, st).sia().phi) for st in all_states]
            pos = sum(1 for v in vals if v > 1e-12)
            rows.append({"form": form, "alpha": alpha, "pos": pos, "mean": float(np.mean(vals)), "max": float(np.max(vals)), "phi_0000": vals[0], "phi_0101": vals[5]})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 140 done ({pyphi.__version__}): 224 n=4 cancellation-valley evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
