import json, math, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_shift(n, eps):
    sbn = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        st = [(idx >> b) & 1 for b in range(n)]
        for u in range(n):
            tgt = st[(u - 1) % n]
            sbn[idx, u] = (1.0 - eps) if tgt == 1 else eps
    return pyphi.Substrate(sbn)

tracemalloc.start()
t0 = time.perf_counter()
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for n in (2, 3, 4):
        for k in (1, 2, 3, 4, 5, 6, 8):
            eps = 10.0 ** (-k)
            sub = build_shift(n, eps)
            phi = float(pyphi.System(sub, (0,)*n).sia().phi)
            exact = -n * math.log2(1.0 - eps)
            ratio = phi / exact if exact > 0 else 0.0
            rows.append({"n": n, "eps": eps, "phi": phi, "exact": exact, "ratio": ratio, "rel_err": abs(phi - exact) / exact})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 109 done ({pyphi.__version__}): {len(rows)} asymptotics evals in {elapsed:.2f}s, max_rel_err={max(r['rel_err'] for r in rows):.3e}")
