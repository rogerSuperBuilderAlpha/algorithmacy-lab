import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_p2p6(p2p):
    # 0=Platform, 1=Mediator, 2..5=Users
    w = np.zeros((6, 6), dtype=float)
    med = 1.0 - p2p
    w[0,1]=0.65*med; w[1,0]=0.55*med*p2p*2.0  # reciprocal only at intermediate p2p
    for u in range(2, 6):
        w[1,u]=0.60*med; w[u,1]=0.50*med*(1.0 if p2p > 0 else 0.0)
        w[u, 2+((u-1)%4)] = 0.20 + 0.55*p2p
        w[2+((u-1)%4), u] = 0.20 + 0.55*p2p
    return w

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for p2p in (0.0, 0.25, 0.50, 0.75, 1.0):
        for temp in (0.85, 1.15, 1.50):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_p2p6(p2p), temperature=temp))
            for st in states:
                rows.append({"p2p": p2p, "T": temp, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 113 done ({pyphi.__version__}): {len(rows)} p2p evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
