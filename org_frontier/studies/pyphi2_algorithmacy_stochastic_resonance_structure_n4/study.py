import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_n4(name, eps):
    hi, lo = 1.0 - eps, eps
    sbn = np.zeros((16, 4), dtype=float)
    for s in range(16):
        u = [(s >> i) & 1 for i in range(4)]
        if name == "parity_ring":
            vals = [u[(i-1)%4] ^ u[(i+1)%4] for i in range(4)]
        else:
            p, m, u0, u1 = u
            vals = [m ^ u0 ^ u1, p ^ u0 ^ u1, p ^ m ^ u1, p ^ m ^ u0]
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

def get_n_rel(res):
    v = getattr(res.relations, "num_relations", 0)
    return int(v() if callable(v) else v)

tracemalloc.start()
t0 = time.perf_counter()
eps_list = [0.01, 0.02, 0.04, 0.08, 0.12, 0.18, 0.25, 0.35]
states = [(0,0,0,0), (1,0,1,0)]
rows = []
for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for name in ("parity_ring", "mobius_reason"):
            for eps in eps_list:
                sub = pyphi.Substrate(build_n4(name, eps))
                for st in states:
                    res = pyphi.analyze(sub, st)
                    rows.append({
                        "form": form_name, "topo": name, "eps": eps, "state": list(st),
                        "phi_s": float(res.sia.phi), "big_phi": float(res.big_phi),
                        "n_dist": len(res.distinctions), "n_rel": get_n_rel(res),
                    })
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 68 done ({pyphi.__version__}): {len(rows)} analyze() evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
