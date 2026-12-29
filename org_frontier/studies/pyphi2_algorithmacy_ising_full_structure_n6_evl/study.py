import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_evl6(regime):
    # 0=Platform, 1=Mediator, 2=ExitOption, 3,4,5=Users
    w = np.zeros((6, 6), dtype=float)
    w[0,1]=0.65; w[1,3]=0.55; w[1,4]=0.55; w[1,5]=0.55
    w[3,4]=0.35; w[4,5]=0.35; w[5,3]=0.35; w[0,2]=0.35; w[2,1]=0.35
    if regime in ("voice", "voice_and_exit"):
        w[1,0]=0.55; w[3,1]=0.50; w[4,1]=0.50; w[5,1]=0.50
    if regime in ("exit", "voice_and_exit"):
        w[3,2]=0.55; w[5,2]=0.55; w[2,0]=0.55; w[2,3]=0.40; w[2,5]=0.40
    return pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.95)

def get_n_rel(res):
    v = getattr(res.relations, "num_relations", 0)
    return int(v() if callable(v) else v)

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*6, (1,0,1,0,1,0)]
rows = []
for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for reg in ("loyalty_only", "voice", "exit", "voice_and_exit"):
            sub = pyphi.Substrate(build_evl6(reg))
            for st in states:
                res = pyphi.analyze(sub, st)
                rows.append({"form": form_name, "regime": reg, "state": list(st), "phi_s": float(res.sia.phi), "big_phi": float(res.big_phi), "n_dist": len(res.distinctions), "n_rel": get_n_rel(res)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 103 done ({pyphi.__version__}): {len(rows)} n=6 EVL analyze() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
