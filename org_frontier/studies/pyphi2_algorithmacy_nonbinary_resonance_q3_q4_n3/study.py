import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_nb_triad(qt, eps):
    mats = []
    for u in range(3):
        qu = qt[u]
        mat = np.full(qt + (qu,), eps / (qu - 1), dtype=float)
        for st in np.ndindex(*qt):
            target = (st[(u - 1) % 3] + st[(u + 1) % 3]) % qu
            mat[st + (target,)] = 1.0 - eps
        mats.append(mat)
    return pyphi.Substrate(marginals=mats)

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for name, qt in [("q333", (3,3,3)), ("q432", (4,3,2))]:
    for eps in (0.0, 0.02, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40):
        sub = build_nb_triad(qt, eps)
        for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
            with pyphi.config.override(**preset, progress_bars=False):
                for st in [(0,0,0), (1,0,1)]:
                    rows.append({"arch": name, "eps": eps, "form": form, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 96 done ({pyphi.__version__}): {len(rows)} non-binary resonance evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
