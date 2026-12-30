import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_fed_n8(port):
    # 0=PlatformA, 1=PlatformB, 2,3,4=UsersA, 5,6,7=UsersB
    w = np.zeros((8, 8), dtype=float)
    for u in (2, 3, 4):
        w[0, u] = 0.60; w[u, 0] = 0.50
    for u in (5, 6, 7):
        w[1, u] = 0.60; w[u, 1] = 0.50
    w[2,3]=0.4; w[3,4]=0.4; w[4,2]=0.4
    w[5,6]=0.4; w[6,7]=0.4; w[7,5]=0.4
    if port > 0:
        w[0, 1] = 0.4 * port; w[1, 0] = 0.4 * port
        w[2, 1] = port; w[1, 2] = port
        w[5, 0] = port; w[0, 5] = port
        w[4, 5] = 0.5 * port; w[7, 2] = 0.5 * port
    return w

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*8, (1,0,1,0,1,0,1,0), (0,1,0,1,0,1,0,1), (1,1,0,0,1,1,0,0)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for port in (0.0, 0.3, 0.6, 0.9):
        for temp in (1.0, 1.4):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_fed_n8(port), temperature=temp))
            for st in states:
                rows.append({"port": port, "T": temp, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 92 done ({pyphi.__version__}): {len(rows)} n=8 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
