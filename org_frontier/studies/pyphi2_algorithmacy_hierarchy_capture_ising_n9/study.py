import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_w_n9(aud):
    # 0=Platform, 1,2=Mediators, 3=Auditor, 4..8=5 Users
    w = np.zeros((9, 9), dtype=float)
    w[0, 1] = 0.60; w[0, 2] = 0.60
    w[1, 4] = 0.55; w[1, 5] = 0.55; w[1, 6] = 0.50
    w[2, 6] = 0.50; w[2, 7] = 0.55; w[2, 8] = 0.55
    for u in range(4, 9):
        w[u, 4 + ((u - 3) % 5)] = 0.35
    if aud > 0:
        w[0, 3] = aud; w[3, 0] = aud
        w[1, 3] = 0.5 * aud; w[2, 3] = 0.5 * aud
        w[3, 1] = 0.5 * aud; w[3, 2] = 0.5 * aud
        w[4, 3] = aud; w[8, 3] = aud
        w[3, 5] = 0.5 * aud; w[3, 7] = 0.5 * aud
    return w

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*9, (1,0,1,0,1,0,1,0,1), (0,1,0,1,0,1,0,1,0), (1,1,0,0,1,1,0,0,1)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for aud in (0.0, 0.5, 0.9):
        sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_w_n9(aud), temperature=1.2))
        for st in states:
            sia = pyphi.System(sub, st).sia()
            rows.append({"aud": aud, "state": list(st), "phi_s": float(sia.phi), "norm_phi": float(sia.normalized_phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 73 done ({pyphi.__version__}): {len(rows)} n=9 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
