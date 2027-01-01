import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_bool6(mode, eps=0.10):
    sbn = np.zeros((64, 6), dtype=float)
    for idx in range(64):
        st = [(idx >> b) & 1 for b in range(6)]
        if mode == "threat":
            targets = [st[0], st[0], st[1]^st[3], st[1]^st[4], st[1]^st[5], st[1]^st[2]]
        elif mode == "reason":
            targets = [st[1]^st[5], st[0]^st[2], st[1]^st[3], st[2]^st[4], st[3]^st[5], st[4]^st[0]]
        for u in range(6):
            sbn[idx, u] = (1.0 - eps) if targets[u] else eps
    return pyphi.Substrate(sbn)

tracemalloc.start()
t0 = time.perf_counter()
all_states = [tuple((idx >> b) & 1 for b in range(6)) for idx in range(64)]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for mode in ("threat", "reason"):
            sub = build_bool6(mode)
            for st in all_states:
                rows.append({"form": form, "mode": mode, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f)
print(f"Study 119 done ({pyphi.__version__}): {len(rows)} boolean 64-state evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
