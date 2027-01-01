import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_w_n7(mode):
    # 0=Platform, 1,2=Mediators, 3,4,5,6=Users
    w = np.zeros((7, 7), dtype=float)
    w[0, 1] = 0.65; w[0, 2] = 0.65
    w[1, 3] = 0.60; w[1, 4] = 0.60; w[2, 5] = 0.60; w[2, 6] = 0.60
    if mode == "threat":
        pass  # strictly one-way top-down forcing
    elif mode == "blackmail":
        w[3, 1] = 0.20; w[5, 2] = 0.20  # weak asymmetric leverage, no feedback to platform
    elif mode == "inspiration":
        w[1, 0] = 0.45; w[2, 0] = 0.45
        w[3, 1] = 0.45; w[4, 1] = 0.45; w[5, 2] = 0.45; w[6, 2] = 0.45
        w[3, 4] = 0.40; w[4, 5] = 0.40; w[5, 6] = 0.40; w[6, 3] = 0.40
    elif mode == "reason":
        w[1, 0] = 0.65; w[2, 0] = 0.65; w[1, 2] = 0.50; w[2, 1] = 0.50
        w[3, 1] = 0.60; w[4, 1] = 0.60; w[5, 2] = 0.60; w[6, 2] = 0.60
        w[3, 0] = 0.45; w[6, 0] = 0.45
        w[3, 4] = 0.45; w[4, 5] = 0.45; w[5, 6] = 0.45; w[6, 3] = 0.45
    return w

tracemalloc.start()
t0 = time.perf_counter()
modes = ["threat", "blackmail", "inspiration", "reason"]
temps = [0.5, 0.9, 1.3, 1.8]
states = [(0,)*7, (1,0,1,0,1,0,1), (0,1,0,1,0,1,0), (1,1,0,0,1,1,0)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for mode in modes:
        w = build_w_n7(mode)
        for temp in temps:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=temp))
            for st in states:
                sia = pyphi.System(sub, st).sia()
                rows.append({"mode": mode, "T": temp, "state": list(st), "phi_s": float(sia.phi), "norm_phi": float(sia.normalized_phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 71 done ({pyphi.__version__}): {len(rows)} n=7 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
