import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_reg7(reg):
    # 0=Platform, 1=Mediator, 2=Regulator, 3..6=Users
    w = np.zeros((7, 7), dtype=float)
    w[0,1]=0.65
    for u in (3,4,5,6):
        w[1,u]=0.55; w[u, 3+((u-2)%4)]=0.35
    if reg > 0:
        w[2,0]=0.65*reg; w[0,2]=0.45*reg; w[2,1]=0.55*reg; w[1,2]=0.45*reg
        for u in (3,4,5,6):
            w[u,2]=0.50*reg; w[2,u]=0.35*reg
    return w

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*7, (1,0,1,0,1,0,1), (0,1,0,1,0,1,0), (1,1,0,0,1,1,0)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for reg in (0.0, 0.25, 0.5, 0.75, 1.0):
        for temp in (0.85, 1.15, 1.50):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_reg7(reg), temperature=temp))
            for st in states:
                rows.append({"reg": reg, "T": temp, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 112 done ({pyphi.__version__}): {len(rows)} regulator n=7 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
