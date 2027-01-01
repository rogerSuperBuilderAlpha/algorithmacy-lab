import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_topo(name):
    w = np.zeros((7, 7), dtype=float)
    if name == "chain":
        for i in range(6): w[i, i+1] = 0.7
    elif name == "star_coopted":
        for i in range(1, 7): w[0, i] = 0.7
    elif name == "star_reciprocal":
        for i in range(1, 7): w[0, i] = 0.6; w[i, 0] = 0.6
    elif name == "ring":
        for i in range(7): w[i, (i+1)%7] = 0.65; w[(i+1)%7, i] = 0.55
    elif name == "mobius_triad":
        # 0=Platform, 1=Interface, 2..6=Users with cross-feedback
        w[0,1]=0.65; w[1,0]=0.65
        for u in range(2, 7):
            w[1,u]=0.55; w[u,1]=0.55; w[u, 2+((u-1)%5)]=0.40
        w[2,0]=0.45; w[0,4]=0.45
    elif name == "complete":
        w[:] = 0.35; np.fill_diagonal(w, 0.0)
    return w

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*7, (1,0,1,0,1,0,1), (0,1,0,1,0,1,0), (1,1,0,0,1,1,0)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for topo in ("chain", "star_coopted", "star_reciprocal", "ring", "mobius_triad", "complete"):
        for temp in (0.8, 1.1, 1.5):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_topo(topo), temperature=temp))
            for st in states:
                rows.append({"topo": topo, "T": temp, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 99 done ({pyphi.__version__}): {len(rows)} n=7 topology evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
