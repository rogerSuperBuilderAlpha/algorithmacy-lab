import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_ring6():
    w = np.zeros((6, 6), dtype=float)
    for i in range(6):
        w[i, (i+1)%6] = 0.70; w[(i+1)%6, i] = 0.55; w[i, (i+2)%6] = 0.35
    return w

def get_n_rel(res):
    v = getattr(res.relations, "num_relations", 0)
    return int(v() if callable(v) else v)

tracemalloc.start()
t0 = time.perf_counter()
w = build_ring6()
temps = [0.25, 0.40, 0.65, 1.00, 1.40, 2.00]
states = [(0,)*6, (1,0,1,0,1,0)]
rows = []
for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for temp in temps:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=temp))
            for st in states:
                res = pyphi.analyze(sub, st)
                rows.append({"form": form_name, "T": temp, "state": list(st), "phi_s": float(res.sia.phi), "big_phi": float(res.big_phi), "n_dist": len(res.distinctions), "n_rel": get_n_rel(res)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 94 done ({pyphi.__version__}): {len(rows)} n=6 analyze() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
