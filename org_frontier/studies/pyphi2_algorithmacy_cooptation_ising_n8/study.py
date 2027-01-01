import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_w_n8(mode):
    # 0=Platform, 1..3=Mediators, 4..7=Users
    w = np.zeros((8, 8), dtype=float)
    for m in range(1, 4):
        w[0, m] = 0.65
    for u in range(4, 8):
        w[1 + (u % 3), u] = 0.65
        w[u, 4 + ((u - 3) % 4)] = 0.35
    if mode == "threat":
        pass
    elif mode == "blackmail":
        for u in range(4, 8):
            w[u, 1 + (u % 3)] = 0.25
    elif mode == "inspiration":
        for m in range(1, 4):
            w[m, 0] = 0.50
        for u in range(4, 8):
            w[u, 1 + (u % 3)] = 0.50
            w[u, 0] = 0.25
    elif mode == "reason":
        for m in range(1, 4):
            w[m, 0] = 0.65
            w[m, 1 + (m % 3)] = 0.40
        for u in range(4, 8):
            w[u, 1 + (u % 3)] = 0.65
            w[u, 0] = 0.50
            w[0, u] = 0.50
    return w

tracemalloc.start()
t0 = time.perf_counter()
modes = ["threat", "blackmail", "inspiration", "reason"]
temps = [0.9, 1.2, 1.5]
states = [(0,)*8, (1,0,1,0,1,0,1,0), (0,1,1,0,0,1,1,0), (1,1,0,0,1,1,0,0)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for mode in modes:
        w = build_w_n8(mode)
        for temp in temps:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=temp))
            for st in states:
                rows.append({"mode": mode, "temp": temp, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
    perm = [0, 2, 3, 1, 5, 6, 7, 4]
    inv = []
    for mode in modes:
        w = build_w_n8(mode)
        st = (1,0,1,0,0,1,0,1)
        phi0 = float(pyphi.System(pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=1.2)), st).sia().phi)
        wp = w[np.ix_(perm, perm)]
        phip = float(pyphi.System(pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, wp, temperature=1.2)), tuple(st[p] for p in perm)).sia().phi)
        inv.append({"mode": mode, "diff": abs(phi0 - phip)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 56 done ({pyphi.__version__}): {len(rows)} n=8 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
