import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_ternary_ring(mode, eps):
    # 3 ternary units (0, 1, 2); target state gets 1 - eps, other two get eps / 2
    marginals = [np.full((3, 3, 3, 3), eps / 2.0, dtype=float) for _ in range(3)]
    for s0 in range(3):
        for s1 in range(3):
            for s2 in range(3):
                if mode == "reason":
                    targets = [(s1 + s2) % 3, (s0 + s2) % 3, (s0 + s1) % 3]
                else:
                    targets = [(s0 + s1) % 3, (s1 + s2) % 3, (s2 + s0) % 3]
                for u, t in enumerate(targets):
                    marginals[u][s0, s1, s2, t] = 1.0 - eps
    return pyphi.Substrate(marginals=marginals)

tracemalloc.start()
t0 = time.perf_counter()
eps_list = [0.01, 0.02, 0.04, 0.06, 0.08, 0.12, 0.18, 0.25, 0.35]
states = [(0,0,0), (1,0,2), (2,1,0), (1,1,1)]
rows = []
for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for mode in ("reason", "inspiration"):
            for eps in eps_list:
                sub = build_ternary_ring(mode, eps)
                for st in states:
                    sia = pyphi.System(sub, st).sia()
                    rows.append({"form": form_name, "mode": mode, "eps": eps, "state": list(st), "phi_s": float(sia.phi), "norm_phi": float(sia.normalized_phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 69 done ({pyphi.__version__}): {len(rows)} ternary evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
