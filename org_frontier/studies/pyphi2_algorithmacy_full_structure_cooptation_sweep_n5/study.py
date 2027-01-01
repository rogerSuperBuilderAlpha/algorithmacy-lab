import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_mode_n5(mode, eps):
    hi, lo = 1.0 - eps, eps
    sbn = np.zeros((32, 5), dtype=float)
    for s in range(32):
        p, m0, m1, u0, u1 = [(s >> u) & 1 for u in range(5)]
        if mode == "threat": vals = [p, p, p, m0, m1]
        elif mode == "blackmail": vals = [p, p | (m0 & u0), p | (m1 & u1), m0, m1]
        elif mode == "inspiration": vals = [p ^ m0, p ^ m1 ^ u0, p ^ m0 ^ u1, m0 ^ u1, m1 ^ u0]
        else: vals = [m0 ^ m1 ^ u0 ^ u1, p ^ m1 ^ u0, p ^ m0 ^ u1, p ^ m0 ^ u1, p ^ m1 ^ u0]
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

def get_n_rel(res):
    v = getattr(res.relations, "num_relations", 0)
    return int(v() if callable(v) else v)

tracemalloc.start()
t0 = time.perf_counter()
eps_list = [0.02, 0.06, 0.12, 0.20, 0.30]
states = [(0,)*5, (1,0,1,0,1), (0,1,0,1,0), (1,1,0,0,1)]
rows = []
for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for mode in ("threat", "blackmail", "inspiration", "reason"):
            for eps in eps_list:
                sub = pyphi.Substrate(build_mode_n5(mode, eps))
                for st in states:
                    res = pyphi.analyze(sub, st)
                    rows.append({
                        "form": form_name, "mode": mode, "eps": eps, "state": list(st),
                        "phi_s": float(res.sia.phi), "big_phi": float(res.big_phi),
                        "n_dist": len(res.distinctions), "n_rel": get_n_rel(res),
                    })
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 84 done ({pyphi.__version__}): {len(rows)} n=5 analyze() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
