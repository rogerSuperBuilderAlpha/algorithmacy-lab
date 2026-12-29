import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_adv_oneway(w_int):
    # 0=Platform, 1=Mediator -> 2,3,4,5=Users (ZERO return edges to 0 or 1!)
    w = np.zeros((6, 6), dtype=float)
    w[0, 1] = 0.75
    for u in (2, 3, 4, 5):
        w[0, u] = 0.45
        w[1, u] = 0.65
    # Rich bidirectional internal recurrence among users 2,3,4,5
    if w_int > 0:
        for i in (2, 3, 4, 5):
            for j in (2, 3, 4, 5):
                if i != j:
                    w[i, j] = w_int
    return w

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1)]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for w_int in (0.0, 0.35, 0.65, 0.95):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_adv_oneway(w_int), temperature=0.90))
            for st in states:
                whole_phi = float(pyphi.System(sub, st).sia().phi)
                mc = sub.maximal_complex(st)
                rows.append({
                    "form": form, "w_int": w_int, "state": list(st),
                    "whole_phi_s": whole_phi,
                    "mc_units": list(getattr(mc, 'unit_indices', getattr(mc, 'node_indices', getattr(getattr(mc, 'system', None), 'units', ())))),
                    "mc_size": len(getattr(mc, 'unit_indices', getattr(mc, 'node_indices', getattr(getattr(mc, 'system', None), 'units', ())))),
                    "mc_phi_s": float(mc.phi),
                })
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 114 done ({pyphi.__version__}): {len(rows)} adversarial one-way+recurrence evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
