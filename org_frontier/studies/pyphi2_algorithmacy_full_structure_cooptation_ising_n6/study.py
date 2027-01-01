import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_w_n6(mode):
    w = np.zeros((6, 6), dtype=float)
    w[0,1]=0.5; w[1,0]=0.5; w[2,3]=0.5; w[3,2]=0.5; w[4,5]=0.5; w[5,4]=0.5
    w[0,2]=0.6; w[1,3]=0.6; w[2,4]=0.6; w[3,5]=0.6
    if mode == "blackmail": w[4,2]=0.25; w[5,3]=0.25
    elif mode == "inspiration": w[2,0]=0.45; w[3,1]=0.45; w[4,2]=0.45; w[5,3]=0.45
    elif mode == "reason": w[2,0]=0.60; w[3,1]=0.60; w[4,2]=0.60; w[5,3]=0.60; w[4,0]=0.45; w[5,1]=0.45
    return w

def get_n_rel(res):
    v = getattr(res.relations, "num_relations", 0)
    return int(v() if callable(v) else v)

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1)]
rows = []
for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for mode in ("threat", "blackmail", "inspiration", "reason"):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_w_n6(mode), temperature=1.1))
            for st in states:
                res = pyphi.analyze(sub, st)
                rows.append({"form": form_name, "mode": mode, "state": list(st), "phi_s": float(res.sia.phi), "big_phi": float(res.big_phi), "n_dist": len(res.distinctions), "n_rel": get_n_rel(res)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 89 done ({pyphi.__version__}): {len(rows)} n=6 analyze() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
