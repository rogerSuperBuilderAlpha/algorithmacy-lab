import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_grid5(wf, wr):
    # 0=Platform, 1=Mediator, 2,3,4=Users
    w = np.zeros((5, 5), dtype=float)
    w[0,1]=wf; w[1,2]=wf; w[1,3]=wf; w[1,4]=wf
    w[1,0]=wr; w[2,1]=wr; w[3,1]=wr; w[4,1]=wr
    w[2,3]=0.35; w[3,4]=0.35; w[4,2]=0.35
    return pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.95))

tracemalloc.start()
t0 = time.perf_counter()
vals = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for wf in vals:
            for wr in vals:
                sub = build_grid5(wf, wr)
                for st in [(0,)*5, (1,)*5]:
                    rows.append({"form": form, "wf": wf, "wr": wr, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 128 done ({pyphi.__version__}): {len(rows)} 2D bottleneck-grid evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
