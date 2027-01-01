import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_q3(regime, eps=0.12):
    qt = (3, 3, 3)
    m0 = np.full(qt + (3,), eps / 2.0)
    m1 = np.full(qt + (3,), eps / 2.0)
    m2 = np.full(qt + (3,), eps / 2.0)
    for s0 in range(3):
        for s1 in range(3):
            for s2 in range(3):
                m1[s0, s1, s2, s0] = 1.0 - eps
                m2[s0, s1, s2, (s1 + s2) % 3] = 1.0 - eps
                if regime == "oneway":
                    m0[s0, s1, s2, s0] = 1.0 - eps
                elif regime == "noise_return":
                    m0[s0, s1, s2, :] = 1.0 / 3.0
                elif regime == "coop_add_return":
                    m0[s0, s1, s2, (s1 + s2) % 3] = 1.0 - eps
                elif regime == "antag_sub_return":
                    m0[s0, s1, s2, (s1 - s2) % 3] = 1.0 - eps
    return pyphi.Substrate(marginals=[m0, m1, m2])

tracemalloc.start()
t0 = time.perf_counter()
states = [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for reg in ("oneway", "noise_return", "coop_add_return", "antag_sub_return"):
            sub = build_q3(reg)
            for st in states:
                rows.append({"form": form, "regime": reg, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f)
print(f"Study 129 done ({pyphi.__version__}): {len(rows)} ternary exhaustive evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
