import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_w_bm(L, U):
    # 0=Platform, 1,2=Mediators, 3,4,5=Users
    w = np.zeros((6, 6), dtype=float)
    w[0,1]=L; w[0,2]=L; w[1,3]=L; w[1,4]=L; w[2,4]=L; w[2,5]=L
    w[3,4]=0.35; w[4,5]=0.35; w[5,3]=0.35
    if U > 0:
        w[1,0]=U; w[2,0]=U; w[3,1]=U; w[4,1]=U; w[4,2]=U; w[5,2]=U
    return w

tracemalloc.start()
t0 = time.perf_counter()
Ls = [0.2, 0.4, 0.6, 0.8, 1.0]
Us = [0.0, 0.2, 0.4, 0.6, 0.8]
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for L in Ls:
        for U in Us:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_w_bm(L, U), temperature=1.15))
            for st in states:
                rows.append({"L": L, "U": U, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 87 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
