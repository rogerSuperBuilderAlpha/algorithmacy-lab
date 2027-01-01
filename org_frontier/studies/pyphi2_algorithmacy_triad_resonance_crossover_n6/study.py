import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_triad_n6(regime, eps):
    hi, lo = 1.0 - eps, eps
    sbn = np.zeros((64, 6), dtype=float)
    for s in range(64):
        u = [(s >> i) & 1 for i in range(6)]
        if regime == "oracy":
            # Direct dyadic local ring (majority + XOR blend)
            vals = [u[(i-1)%6] ^ u[(i+1)%6] for i in range(6)]
        elif regime == "literacy":
            # Shared symbolic medium (unit 0 = text/archive mediating users 1..5)
            m = u[0]
            vals = [u[1]^u[2]^u[3]^u[4]^u[5], m^u[2], m^u[3], m^u[4], m^u[5], m^u[1]]
        elif regime == "algorithmacy_opaque":
            # One-way platform (0) -> mediators (1,2) -> users (3,4,5)
            vals = [u[0], u[0], u[0], u[1], u[1]|u[2], u[2]]
        elif regime == "algorithmacy_audited":
            # Reciprocal triadic platform (0) <-> mediators (1,2) <-> users (3,4,5)
            p, m0, m1, a, b, c = u
            vals = [m0^m1^a^b^c, p^m1^a^b, p^m0^b^c, m0^b, m0^m1^c, m1^a]
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

tracemalloc.start()
t0 = time.perf_counter()
regimes = ["oracy", "literacy", "algorithmacy_opaque", "algorithmacy_audited"]
eps_list = [0.01, 0.02, 0.04, 0.08, 0.12, 0.18, 0.25, 0.35]
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1)]
rows = []
for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for reg in regimes:
            for eps in eps_list:
                sub = pyphi.Substrate(build_triad_n6(reg, eps))
                for st in states:
                    sia = pyphi.System(sub, st).sia()
                    rows.append({"form": form_name, "regime": reg, "eps": eps, "state": list(st), "phi_s": float(sia.phi), "norm_phi": float(sia.normalized_phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 70 done ({pyphi.__version__}): {len(rows)} n=6 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
