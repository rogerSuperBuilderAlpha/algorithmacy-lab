import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_delay(mode):
    # 0=Platform, 1=Interface, 2,3=Users, 4,5=Feedback buffers
    w = np.zeros((6, 6), dtype=float)
    w[0,1]=0.65; w[1,2]=0.60; w[1,3]=0.60; w[2,3]=0.40; w[3,2]=0.40
    if mode == "no_feedback":
        w[2,4]=0.55; w[4,5]=0.55
    elif mode == "buffered_2step":
        w[2,4]=0.65; w[3,4]=0.55; w[4,5]=0.70; w[5,1]=0.65; w[5,0]=0.65
    elif mode == "immediate_plus_buffer":
        w[2,1]=0.55; w[3,1]=0.55; w[1,0]=0.55; w[2,4]=0.55; w[4,5]=0.60; w[5,0]=0.55
    return w

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for mode in ("no_feedback", "buffered_2step", "immediate_plus_buffer"):
        for temp in (0.8, 1.0, 1.3, 1.6):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_delay(mode), temperature=temp))
            for st in states:
                rows.append({"mode": mode, "T": temp, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 106 done ({pyphi.__version__}): {len(rows)} delay evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
