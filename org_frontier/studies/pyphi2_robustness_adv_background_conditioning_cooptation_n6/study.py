import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]
w_downs = [0.0, 0.3, 0.6, 1.0, 1.5, 2.0, 3.0]
plat_states = [(0,0), (0,1), (1,0), (1,1)]
user_state = (0,0,0,0)

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for wd in w_downs:
            w = np.zeros((6, 6), dtype=float)
            w[0, 1] = 0.7
            for u in range(2, 6):
                w[0, u] = wd * 0.5
                w[1, u] = wd * 0.5
            # Internal user recurrence: 4-ring with chords
            for i, u in enumerate([2,3,4,5]):
                v = [2,3,4,5][(i+1)%4]
                w[u, v] = 0.65; w[v, u] = 0.60
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.9))
            for ps in plat_states:
                st = ps + user_state
                whole_phi = float(pyphi.System(sub, st).sia().phi)
                user_phi = float(pyphi.System(sub, st, subset=(2,3,4,5)).sia().phi)
                rows.append({"form": form, "w_down": wd, "plat_state": "".join(map(str, ps)), "whole_phi": whole_phi, "user_phi": user_phi})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 142 done ({pyphi.__version__}): 112 background-conditioning evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
