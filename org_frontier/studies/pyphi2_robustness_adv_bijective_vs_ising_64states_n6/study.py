import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_bijective6(eps=0.10):
    sbn = np.zeros((64, 6), dtype=float)
    for idx in range(64):
        st = [(idx >> b) & 1 for b in range(6)]
        for u in range(6):
            tgt = st[(u - 1) % 6]
            sbn[idx, u] = (1.0 - eps) if tgt else eps
    return pyphi.Substrate(sbn)

def build_majority6(eps=0.10):
    sbn = np.zeros((64, 6), dtype=float)
    for idx in range(64):
        st = [(idx >> b) & 1 for b in range(6)]
        for u in range(6):
            tgt = 1 if (st[(u-1)%6] + st[u] + st[(u+1)%6]) >= 2 else 0
            sbn[idx, u] = (1.0 - eps) if tgt else eps
    return pyphi.Substrate(sbn)

tracemalloc.start()
t0 = time.perf_counter()
all_states = [tuple((idx >> b) & 1 for b in range(6)) for idx in range(64)]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for fam, sub in [("bijective_shift", build_bijective6()), ("majority_ring", build_majority6())]:
            for st in all_states:
                rows.append({"form": form, "family": fam, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f)
print(f"Study 122 done ({pyphi.__version__}): {len(rows)} 64-state coverage evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
