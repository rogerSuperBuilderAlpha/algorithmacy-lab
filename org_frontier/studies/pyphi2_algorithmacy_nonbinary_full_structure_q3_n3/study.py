import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_nb3(gamma, eps=0.15):
    qt = (3, 3, 3)
    m0 = np.full(qt + (3,), eps / 2.0)
    m1 = np.full(qt + (3,), eps / 2.0)
    m2 = np.full(qt + (3,), eps / 2.0)
    for s0 in range(3):
        for s1 in range(3):
            for s2 in range(3):
                t2 = (s1 + (s2 if gamma > 0 else 0)) % 3
                m2[s0, s1, s2, t2] = 1.0 - eps
                d0_fb = np.full(3, eps/2); d0_fb[(s1 + s2) % 3] = 1.0 - eps
                d0_sf = np.full(3, eps/2); d0_sf[s0] = 1.0 - eps
                m0[s0, s1, s2, :] = gamma * d0_fb + (1.0 - gamma) * d0_sf
                d1_fb = np.full(3, eps/2); d1_fb[(s0 + s2) % 3] = 1.0 - eps
                d1_sf = np.full(3, eps/2); d1_sf[s0] = 1.0 - eps
                m1[s0, s1, s2, :] = gamma * d1_fb + (1.0 - gamma) * d1_sf
    return pyphi.Substrate(marginals=[m0, m1, m2])

def get_n_rel(res):
    v = getattr(res.relations, "num_relations", 0)
    return int(v() if callable(v) else v)

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for g in (0.0, 0.3, 0.6, 1.0):
            sub = build_nb3(g)
            for st in [(0,0,0), (1,2,0)]:
                res = pyphi.analyze(sub, st)
                rows.append({"form": form_name, "gamma": g, "state": list(st), "phi_s": float(res.sia.phi), "big_phi": float(res.big_phi), "n_dist": len(res.distinctions), "n_rel": get_n_rel(res)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 108 done ({pyphi.__version__}): {len(rows)} non-binary analyze() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
