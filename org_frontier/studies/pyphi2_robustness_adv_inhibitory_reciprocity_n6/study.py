import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_signed(regime):
    # 0=Platform, 1=Mediator, 2,3,4,5=Users
    w = np.zeros((6, 6), dtype=float)
    if regime == "oneway_inhibitory":
        w[0,1]=-0.65
        for u in (2,3,4,5): w[1,u]=-0.55; w[u, 2+((u-1)%4)]=0.35
    elif regime == "recip_excitatory":
        w[0,1]=0.65; w[1,0]=0.60
        for u in (2,3,4,5): w[1,u]=0.55; w[u,1]=0.55; w[u, 2+((u-1)%4)]=0.35
    elif regime == "recip_antagonistic":
        # Platform pushes positive, users resist with negative return weights!
        w[0,1]=0.65; w[1,0]=-0.60
        for u in (2,3,4,5): w[1,u]=0.55; w[u,1]=-0.55; w[u, 2+((u-1)%4)]=0.35
    elif regime == "recip_frustrated_mixed":
        # Alternating positive/negative couplings (spin-glass frustration)
        w[0,1]=0.65; w[1,0]=-0.60
        for idx_u, u in enumerate((2,3,4,5)):
            sgn = 1.0 if idx_u % 2 == 0 else -1.0
            w[1,u]=0.55*sgn; w[u,1]=-0.55*sgn; w[u, 2+((u-1)%4)]=0.35*sgn
    return w

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1)]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for reg in ("oneway_inhibitory", "recip_excitatory", "recip_antagonistic", "recip_frustrated_mixed"):
            for temp in (0.85, 1.25):
                sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_signed(reg), temperature=temp))
                for st in states:
                    rows.append({"form": form, "regime": reg, "T": temp, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 116 done ({pyphi.__version__}): {len(rows)} signed-weight evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
