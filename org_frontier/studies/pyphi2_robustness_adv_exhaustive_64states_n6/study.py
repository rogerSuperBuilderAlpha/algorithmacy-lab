import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_coopt6(mode):
    w = np.zeros((6, 6), dtype=float)
    w[0,1]=0.65; w[1,2]=0.55; w[1,3]=0.55; w[1,4]=0.55; w[1,5]=0.55
    if mode == "threat":
        w[0,2]=0.65; w[0,3]=0.65; w[0,4]=0.65; w[0,5]=0.65
    elif mode == "blackmail":
        w[0,2]=0.55; w[0,3]=0.55; w[2,3]=0.35; w[3,2]=0.35
    elif mode == "inspiration":
        w[1,0]=0.55; w[2,1]=0.45; w[3,1]=0.45; w[4,1]=0.45; w[5,1]=0.45
    elif mode == "reason":
        w[1,0]=0.65; w[2,1]=0.55; w[3,1]=0.55; w[4,1]=0.55; w[5,1]=0.55
        w[2,3]=0.40; w[3,4]=0.40; w[4,5]=0.40; w[5,2]=0.40
    return w

tracemalloc.start()
t0 = time.perf_counter()
all_states = [tuple((idx >> b) & 1 for b in range(6)) for idx in range(64)]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for mode in ("threat", "blackmail", "inspiration", "reason"):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_coopt6(mode), temperature=0.95))
            for st in all_states:
                rows.append({"form": form, "mode": mode, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f)
print(f"Study 117 done ({pyphi.__version__}): {len(rows)} exhaustive 64-state evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
