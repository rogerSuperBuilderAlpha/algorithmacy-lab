import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_env_n6(reg, eps=0.12):
    hi, lo = 1.0 - eps, eps
    sbn = np.zeros((64, 6), dtype=float)
    for s in range(64):
        b = [(s >> u) & 1 for u in range(6)]
        if reg == "dyadic_oracy":
            vals = [b[(u - 1) % 6] ^ b[(u + 1) % 6] for u in range(6)]
        elif reg == "moderated_literacy":
            v0 = b[1] ^ b[2] ^ b[3]
            v1 = b[0] ^ b[4] ^ b[5]
            vals = [v0, v1, b[0] ^ b[3], b[0] ^ b[2], b[1] ^ b[5], b[1] ^ b[4]]
        elif reg == "opaque_algorithmacy":
            vals = [b[0], b[0] | b[1], b[0], b[0], b[1], b[1]]
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

tracemalloc.start()
t0 = time.perf_counter()
regimes = ["dyadic_oracy", "moderated_literacy", "opaque_algorithmacy"]
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,0)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for reg in regimes:
        sub = pyphi.Substrate(build_env_n6(reg))
        for st in states:
            res = pyphi.analyze(sub, st)
            rows.append({
                "regime": reg, "state": list(st),
                "phi_s": float(res.sia.phi), "big_phi": float(res.big_phi), "n_dist": len(res.distinctions),
            })
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 58 done ({pyphi.__version__}): {len(rows)} full n=6 analyze in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
