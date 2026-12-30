import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_asym_n5(eps_p, eps_u):
    # 5-unit cyclic XOR/copy ring: units 0,1 = platform/mediator (eps_p), units 2,3,4 = users (eps_u)
    sbn = np.zeros((32, 5), dtype=float)
    for idx in range(32):
        st = [(idx >> b) & 1 for b in range(5)]
        targets = [
            st[1] ^ st[4],
            st[0] ^ st[2],
            st[1] ^ st[3],
            st[2] ^ st[4],
            st[3] ^ st[0],
        ]
        for u in range(5):
            e = eps_p if u < 2 else eps_u
            sbn[idx, u] = (1.0 - e) if targets[u] == 1 else e
    return pyphi.Substrate(sbn)

tracemalloc.start()
t0 = time.perf_counter()
grid = [0.01, 0.06, 0.15]
states = [(0,0,0,0,0), (1,0,1,0,1), (0,1,0,1,0), (1,1,0,0,1)]
rows = []
for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for ep in grid:
            for eu in grid:
                sub = build_asym_n5(ep, eu)
                for st in states:
                    rows.append({"form": form_name, "ep": ep, "eu": eu, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 101 done ({pyphi.__version__}): {len(rows)} asymmetric-noise evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
