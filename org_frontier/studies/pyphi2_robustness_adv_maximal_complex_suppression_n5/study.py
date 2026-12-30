import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]
rng = np.random.default_rng(1430)
base_user_ws = []
for i in range(15):
    wu = np.zeros((3, 3), dtype=float)
    for a in range(3):
        wu[a, (a+1)%3] = rng.uniform(0.50, 0.80)
        wu[(a+1)%3, a] = rng.uniform(0.45, 0.75)
    base_user_ws.append(wu)

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for wd in [0.2, 1.0, 2.5]:
            for ps in [(0,0), (1,1)]:
                mc_phis = []; u_phis = []; whole_pos = 0; mc_sizes = []
                for gi, wu in enumerate(base_user_ws):
                    w = np.zeros((5, 5), dtype=float)
                    w[0,1] = 0.65
                    for u in range(2, 5): w[0,u] = wd*0.5; w[1,u] = wd*0.5
                    w[2:5, 2:5] = wu
                    sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.9))
                    st = ps + (0,0,0)
                    wp = float(pyphi.System(sub, st).sia().phi)
                    if wp > 1e-12: whole_pos += 1
                    mc = sub.maximal_complex(st)
                    mc_phis.append(float(mc.phi))
                    mc_sizes.append(len(getattr(mc, "unit_indices", getattr(mc, "units", getattr(mc, "node_indices", ())))))
                    u_phis.append(float(pyphi.System(sub, st, subset=(2,3,4)).sia().phi))
                rows.append({"form": form, "w_down": wd, "plat": "".join(map(str, ps)), "whole_pos": whole_pos, "mean_mc_phi": float(np.mean(mc_phis)), "mean_u_phi": float(np.mean(u_phis)), "u_pos": sum(1 for v in u_phis if v > 1e-12), "mean_mc_size": float(np.mean(mc_sizes))})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 143 done ({pyphi.__version__}): 180 maximal_complex() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
