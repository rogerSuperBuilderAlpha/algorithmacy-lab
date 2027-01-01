import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]
rng = np.random.default_rng(1450)
w_ow = np.zeros((10, 10), dtype=float)
w_ow[0,1] = 0.70
for u in range(2, 10): w_ow[1, u] = rng.uniform(0.45, 0.70)
for u in range(2, 10):
    v = 2 + ((u - 2 + 1) % 8)
    w_ow[u, v] = rng.uniform(0.45, 0.70); w_ow[v, u] = rng.uniform(0.40, 0.65)

w_rc = np.zeros((10, 10), dtype=float)
for u in range(10):
    w_rc[u, (u+1)%10] = rng.uniform(0.50, 0.75); w_rc[(u+1)%10, u] = rng.uniform(0.45, 0.70)

all_states = [tuple((idx >> b) & 1 for b in range(10)) for idx in range(1024)]
tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for grp, w in [("oneway", w_ow), ("reciprocal", w_rc)]:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.95))
            vals = [float(pyphi.System(sub, st).sia().phi) for st in all_states]
            pos = sum(1 for v in vals if v > 1e-12)
            rows.append({"form": form, "group": grp, "pos": pos, "mean": float(np.mean(vals)), "max": float(np.max(vals))})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 145 done ({pyphi.__version__}): 4096 n=10 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
for r in rows: print(f"  {r['form']} | {r['group']:10s} | pos={r['pos']}/1024 ({100*r['pos']/1024:.3f}%) | max={r['max']:.6f}")
