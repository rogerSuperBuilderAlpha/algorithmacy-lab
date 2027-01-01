import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_biased_ising6(h, temp=0.95):
    w = np.zeros((6, 6), dtype=float)
    w[0,1]=0.65; w[1,0]=0.65
    for u in (2,3,4,5):
        w[1,u]=0.55; w[u,1]=0.55; w[u, 2+((u-1)%4)]=0.40
    # Build SBN TPM with external field h: p(s_i'=1|s) = 1 / (1 + exp(-2*(sum_j w_{ji}*(2s_j-1) + h)/T))
    sbn = np.zeros((64, 6), dtype=float)
    for idx in range(64):
        spins = np.array([1.0 if ((idx >> b) & 1) else -1.0 for b in range(6)])
        fields = spins @ w + h
        sbn[idx, :] = 1.0 / (1.0 + np.exp(-2.0 * fields / temp))
    return pyphi.Substrate(sbn)

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*6, (1,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1)]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for h in (0.0, 0.3, 0.7, 1.2, 2.0):
            sub = build_biased_ising6(h)
            for st in states:
                rows.append({"form": form, "h": h, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 125 done ({pyphi.__version__}): {len(rows)} biased-field evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
