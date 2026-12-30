import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]
rng = np.random.default_rng(1300)

oneway_ws = []
for _ in range(25):
    w = np.zeros((5, 5), dtype=float)
    w[0,1] = rng.uniform(0.4, 0.8)
    for u in (2,3,4):
        w[0,u] = rng.uniform(0.2, 0.6)
        w[1,u] = rng.uniform(0.4, 0.8)
    for i in (2,3,4):
        for j in (2,3,4):
            if i != j:
                w[i,j] = rng.uniform(0.3, 0.8)
    oneway_ws.append(w)

recip_ws = []
for _ in range(25):
    w = np.zeros((5, 5), dtype=float)
    # Strongly connected random bidirectional cycle + random chords
    for i in range(5):
        w[i, (i+1)%5] = rng.uniform(0.4, 0.8)
        w[(i+1)%5, i] = rng.uniform(0.35, 0.75)
    for i in range(5):
        for j in range(5):
            if i != j and w[i,j] == 0 and rng.random() < 0.35:
                w[i,j] = rng.uniform(0.2, 0.6)
    recip_ws.append(w)

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for idx, w in enumerate(oneway_ws):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.95))
            wp = float(pyphi.System(sub, (0,)*5).sia().phi)
            mc = sub.maximal_complex((0,)*5)
            rows.append({"form": form, "group": "oneway_recurrent", "i": idx, "whole_phi": wp, "mc_phi": float(mc.phi)})
        for idx, w in enumerate(recip_ws):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.95))
            wp = float(pyphi.System(sub, (0,)*5).sia().phi)
            rows.append({"form": form, "group": "reciprocal", "i": idx, "whole_phi": wp, "mc_phi": wp})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f)
print(f"Study 130 done ({pyphi.__version__}): {len(rows)} random-ensemble evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
