import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_w_n6(mode):
    # (0,1)=Platform tier, (2,3)=Mediator tier, (4,5)=User tier
    w = np.zeros((6, 6), dtype=float)
    w[0,1]=0.5; w[1,0]=0.5; w[2,3]=0.5; w[3,2]=0.5; w[4,5]=0.5; w[5,4]=0.5
    w[0,2]=0.6; w[1,3]=0.6; w[2,4]=0.6; w[3,5]=0.6
    if mode == "blackmail":
        w[4,2]=0.25; w[5,3]=0.25
    elif mode == "inspiration":
        w[2,0]=0.45; w[3,1]=0.45; w[4,2]=0.45; w[5,3]=0.45
    elif mode == "reason":
        w[2,0]=0.60; w[3,1]=0.60; w[4,2]=0.60; w[5,3]=0.60; w[4,0]=0.45; w[5,1]=0.45
    return w

tracemalloc.start()
t0 = time.perf_counter()
cg_units = [
    pyphi.macro.MacroUnit((0, 1), 1, pyphi.macro.coarse_grain(2, (1, 2))),
    pyphi.macro.MacroUnit((2, 3), 1, pyphi.macro.coarse_grain(2, (1, 2))),
    pyphi.macro.MacroUnit((4, 5), 1, pyphi.macro.coarse_grain(2, (1, 2))),
]
bb_units = [
    pyphi.macro.MacroUnit((0, 1), 1, pyphi.macro.blackbox(2, 1, (0,))),
    pyphi.macro.MacroUnit((2, 3), 1, pyphi.macro.blackbox(2, 1, (0,))),
    pyphi.macro.MacroUnit((4, 5), 1, pyphi.macro.blackbox(2, 1, (0,))),
]
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for mode in ("threat", "blackmail", "inspiration", "reason"):
        for temp in (0.9, 1.3):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_w_n6(mode), temperature=temp))
            for st in states:
                micro_phi = float(pyphi.System(sub, st).sia().phi)
                cg_phi = float(pyphi.macro.MacroSystem.from_micro(sub, cg_units, (st,)).sia().phi)
                bb_phi = float(pyphi.macro.MacroSystem.from_micro(sub, bb_units, (st,)).sia().phi)
                rows.append({"mode": mode, "T": temp, "state": list(st), "micro_phi": micro_phi, "cg_phi": cg_phi, "bb_phi": bb_phi})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 74 done ({pyphi.__version__}): {len(rows)} micro+macro evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
