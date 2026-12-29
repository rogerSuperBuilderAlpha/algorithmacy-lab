import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_mode_n5(mode, eps):
    hi, lo = 1.0 - eps, eps
    sbn = np.zeros((32, 5), dtype=float)
    for s in range(32):
        p, m0, m1, u0, u1 = [(s >> u) & 1 for u in range(5)]
        if mode == "threat": vals = [p ^ m0, p | m0, p, m0, m1]
        elif mode == "blackmail": vals = [p ^ m0, p ^ m1, p | (m0 & u0), m0, m1]
        elif mode == "inspiration": vals = [p ^ m0, p ^ m1 ^ u0, p ^ m0 ^ u1, m0 ^ u1, m1 ^ u0]
        else: vals = [m0 ^ m1 ^ u0 ^ u1, p ^ m1 ^ u0, p ^ m0 ^ u1, p ^ m0 ^ u1, p ^ m1 ^ u0]
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for mode in ("threat", "blackmail", "inspiration", "reason"):
            for eps in (0.02, 0.14):
                sub = pyphi.Substrate(build_mode_n5(mode, eps))
                for st in ((0,0,0,0,0), (1,0,1,0,1)):
                    mc = sub.maximal_complex(st)
                    rows.append({"form": form_name, "mode": mode, "eps": eps, "state": list(st), "complex_size": len(getattr(mc, 'unit_indices', getattr(mc, 'node_indices', getattr(getattr(mc, 'system', None), 'units', ())))), "phi_s": float(mc.phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 83 done ({pyphi.__version__}): {len(rows)} maximal_complex evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
