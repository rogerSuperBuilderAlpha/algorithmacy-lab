import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_n6(mode):
    w = np.zeros((6, 6), dtype=float)
    w[0,1]=0.65; w[1,2]=0.55; w[1,3]=0.55; w[2,3]=0.45; w[3,2]=0.45
    w[1,4]=0.55; w[1,5]=0.55; w[4,5]=0.45; w[5,4]=0.45
    if mode == "threat":
        w[0,2]=0.65; w[0,4]=0.65
    elif mode == "inspiration":
        w[1,0]=0.55; w[2,1]=0.45; w[3,1]=0.45; w[4,1]=0.45; w[5,1]=0.45
    elif mode == "reason":
        w[1,0]=0.65; w[2,1]=0.55; w[3,1]=0.55; w[4,1]=0.55; w[5,1]=0.55; w[3,4]=0.45; w[5,2]=0.45
    return pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.95))

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for mode in ("threat", "inspiration", "reason"):
        sub = build_n6(mode)
        cg_units = [
            pyphi.macro.MacroUnit((0, 1), 1, pyphi.macro.coarse_grain(2, (1, 2))),
            pyphi.macro.MacroUnit((2, 3), 1, pyphi.macro.coarse_grain(2, (1, 2))),
            pyphi.macro.MacroUnit((4, 5), 1, pyphi.macro.coarse_grain(2, (1, 2))),
        ]
        bb_units = [
            pyphi.macro.MacroUnit((0, 1), 1, pyphi.macro.blackbox(2, 1, (1,))),
            pyphi.macro.MacroUnit((2, 3), 1, pyphi.macro.blackbox(2, 1, (0,))),
            pyphi.macro.MacroUnit((4, 5), 1, pyphi.macro.blackbox(2, 1, (0,))),
        ]
        for scheme, units in [("coarse_grain", cg_units), ("blackbox", bb_units)]:
            for st in states:
                phi_m = float(pyphi.macro.MacroSystem.from_micro(sub, units, (st,)).sia().phi)
                rows.append({"mode": mode, "scheme": scheme, "state": list(st), "macro_phi": phi_m})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 102 done ({pyphi.__version__}): {len(rows)} macro evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
