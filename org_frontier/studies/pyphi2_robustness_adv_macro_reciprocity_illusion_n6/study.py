import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_oneway_chain6():
    # Strictly feedforward: 0 -> 1 -> 2 -> 3 -> 4 -> 5 (micro whole phi_s = 0.0!)
    w = np.zeros((6, 6), dtype=float)
    for i in range(5):
        w[i, i+1] = 0.85
    w[0, 2] = 0.45; w[2, 4] = 0.45
    return pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.80))

tracemalloc.start()
t0 = time.perf_counter()
sub = build_oneway_chain6()
states = [(0,)*6, (1,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1)]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        tier_units = [
            pyphi.macro.MacroUnit((0, 1), 1, pyphi.macro.coarse_grain(2, (1, 2))),
            pyphi.macro.MacroUnit((2, 3), 1, pyphi.macro.coarse_grain(2, (1, 2))),
            pyphi.macro.MacroUnit((4, 5), 1, pyphi.macro.coarse_grain(2, (1, 2))),
        ]
        cross_units = [
            pyphi.macro.MacroUnit((0, 5), 1, pyphi.macro.coarse_grain(2, (1, 2))),
            pyphi.macro.MacroUnit((1, 2), 1, pyphi.macro.coarse_grain(2, (1, 2))),
            pyphi.macro.MacroUnit((3, 4), 1, pyphi.macro.coarse_grain(2, (1, 2))),
        ]
        for st in states:
            micro_phi = float(pyphi.System(sub, st).sia().phi)
            tier_phi = float(pyphi.macro.MacroSystem.from_micro(sub, tier_units, (st,)).sia().phi)
            cross_phi = float(pyphi.macro.MacroSystem.from_micro(sub, cross_units, (st,)).sia().phi)
            rows.append({"form": form, "state": list(st), "micro_phi": micro_phi, "tier_macro_phi": tier_phi, "cross_tier_macro_phi": cross_phi})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 124 done ({pyphi.__version__}): {len(rows)} macro-illusion evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
