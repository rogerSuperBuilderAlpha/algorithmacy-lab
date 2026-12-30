import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_w_2d(c, r):
    # 0=Platform, 1,2=Mediators, 3,4,5=Users
    w = np.zeros((6, 6), dtype=float)
    top = 0.20 + 0.60 * c
    bot = 0.70 * r
    w[0, 1] = top; w[0, 2] = top
    w[1, 3] = top; w[1, 4] = top; w[2, 4] = top; w[2, 5] = top
    w[3, 4] = 0.35; w[4, 5] = 0.35; w[5, 3] = 0.35
    if bot > 0:
        w[1, 0] = bot; w[2, 0] = bot
        w[3, 1] = bot; w[4, 1] = bot; w[4, 2] = bot; w[5, 2] = bot
        w[3, 0] = 0.5 * bot; w[5, 0] = 0.5 * bot
    return w

tracemalloc.start()
t0 = time.perf_counter()
grid = [0.0, 0.25, 0.50, 0.75, 1.0]
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for c in grid:
        for r in grid:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_w_2d(c, r), temperature=1.15))
            for st in states:
                sia = pyphi.System(sub, st).sia()
                rows.append({"c": c, "r": r, "state": list(st), "phi_s": float(sia.phi), "norm_phi": float(sia.normalized_phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 77 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
