import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_ising5(w_ret):
    w = np.zeros((5, 5), dtype=float)
    w[0,1]=0.65; w[1,2]=0.6; w[1,3]=0.6; w[1,4]=0.6; w[2,3]=0.4; w[3,4]=0.4; w[4,2]=0.4
    w[1,0]=w_ret; w[2,1]=w_ret; w[3,1]=w_ret; w[4,1]=w_ret
    return pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.90))

def build_bool5(alpha, eps=0.10):
    sbn = np.zeros((32, 5), dtype=float)
    for idx in range(32):
        st = [(idx >> b) & 1 for b in range(5)]
        p_self = (1.0 - eps) if st[0] else eps
        p_fb = (1.0 - eps) if (st[2]^st[3]^st[4]) else eps
        sbn[idx, 0] = (1.0 - alpha) * p_self + alpha * p_fb
        targets = [0, st[0], st[1]^st[3], st[1]^st[4], st[1]^st[2]]
        for u in range(1, 5):
            sbn[idx, u] = (1.0 - eps) if targets[u] else eps
    return pyphi.Substrate(sbn)

tracemalloc.start()
t0 = time.perf_counter()
vals = [0.0, 1e-4, 1e-3, 1e-2, 0.05, 0.10, 0.25, 0.50]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for v in vals:
            sub_i = build_ising5(v)
            sub_b = build_bool5(v)
            for st in [(0,0,0,0,0), (1,0,1,0,1)]:
                rows.append({"family": "ising", "form": form, "w_ret": v, "state": list(st), "phi_s": float(pyphi.System(sub_i, st).sia().phi)})
                rows.append({"family": "bool", "form": form, "w_ret": v, "state": list(st), "phi_s": float(pyphi.System(sub_b, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 120 done ({pyphi.__version__}): {len(rows)} weak-return threshold evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
