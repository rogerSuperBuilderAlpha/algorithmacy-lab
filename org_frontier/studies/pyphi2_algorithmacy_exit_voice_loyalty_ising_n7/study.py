import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_evl_n7(regime):
    # 0=Platform, 1=Mediator, 2=Exit/Outside Option, 3..6=Users
    w = np.zeros((7, 7), dtype=float)
    w[0,1]=0.65; w[1,3]=0.55; w[1,4]=0.55; w[1,5]=0.55; w[1,6]=0.55
    w[3,4]=0.35; w[4,5]=0.35; w[5,6]=0.35; w[6,3]=0.35
    w[0,2]=0.35; w[2,1]=0.35
    if regime in ("voice", "voice_and_exit"):
        w[1,0]=0.55; w[3,1]=0.50; w[4,1]=0.50; w[5,1]=0.50; w[6,1]=0.50
    if regime in ("exit", "voice_and_exit"):
        w[3,2]=0.55; w[5,2]=0.55; w[2,0]=0.55; w[2,3]=0.40; w[2,5]=0.40
    return w

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*7, (1,0,1,0,1,0,1), (0,1,0,1,0,1,0), (1,1,0,0,1,1,0)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for reg in ("loyalty_only", "voice", "exit", "voice_and_exit"):
        for temp in (0.7, 1.0, 1.3, 1.7):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_evl_n7(reg), temperature=temp))
            for st in states:
                rows.append({"regime": reg, "T": temp, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 91 done ({pyphi.__version__}): {len(rows)} n=7 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
