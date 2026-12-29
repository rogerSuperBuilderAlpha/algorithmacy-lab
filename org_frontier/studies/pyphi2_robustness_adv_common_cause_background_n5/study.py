import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_env5(close_loop):
    # 0=Env, 1=Platform, 2=Mediator, 3,4=Users
    w = np.zeros((5, 5), dtype=float)
    w[0,1]=0.65; w[0,3]=0.55; w[0,4]=0.55  # Common cause Env -> Plat & Users
    w[1,2]=0.65; w[2,3]=0.60; w[2,4]=0.60; w[3,4]=0.40; w[4,3]=0.40
    if close_loop:
        w[3,0]=0.65; w[4,0]=0.65  # Indirect Users -> Env -> Platform loop!
    return pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.85))

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,0,0,0,0), (1,1,1,1,1), (1,0,1,0,1), (0,1,0,1,0)]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for cl in (False, True):
            sub = build_env5(cl)
            for st in states:
                whole = float(pyphi.System(sub, st).sia().phi)
                cond = float(pyphi.System(sub, st, subset=(1,2,3,4)).sia().phi)
                rows.append({"form": form, "close_loop": cl, "state": list(st), "whole_phi": whole, "cond_phi_no_env": cond})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 123 done ({pyphi.__version__}): {len(rows)} common-cause evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
