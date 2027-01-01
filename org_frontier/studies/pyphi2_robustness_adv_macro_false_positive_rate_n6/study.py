import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]
rng = np.random.default_rng(1310)
dags = []
for _ in range(25):
    w = np.zeros((6, 6), dtype=float)
    for i in range(5):
        w[i, i+1] = rng.uniform(0.55, 0.95)
    for i in range(6):
        for j in range(i+2, 6):
            if rng.random() < 0.45:
                w[i, j] = rng.uniform(0.25, 0.65)
    dags.append(w)

tier_units = [
    pyphi.macro.MacroUnit((0, 1), 1, pyphi.macro.coarse_grain(2, (1, 2))),
    pyphi.macro.MacroUnit((2, 3), 1, pyphi.macro.coarse_grain(2, (1, 2))),
    pyphi.macro.MacroUnit((4, 5), 1, pyphi.macro.coarse_grain(2, (1, 2))),
]
cross_units = [
    pyphi.macro.MacroUnit((0, 5), 1, pyphi.macro.coarse_grain(2, (1, 2))),
    pyphi.macro.MacroUnit((1, 2), 1, pyphi.macro.coarse_grain(2, (1, 2))),
    pyphi.macro.MacroUnit((3, 4), 1, pyphi.macro.coarse_grain(2, (1, 2))),
]

tracemalloc.start()
t0 = time.perf_counter()
st = (1, 1, 1, 1, 1, 1)
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for i, w in enumerate(dags):
        sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.80))
        mp = float(pyphi.System(sub, st).sia().phi)
        tp = float(pyphi.macro.MacroSystem.from_micro(sub, tier_units, (st,)).sia().phi)
        cp = float(pyphi.macro.MacroSystem.from_micro(sub, cross_units, (st,)).sia().phi)
        rows.append({"i": i, "micro": mp, "tier_macro": tp, "cross_macro": cp})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f)
print(f"Study 131 done ({pyphi.__version__}): {len(rows)} DAG macro-FPR evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
