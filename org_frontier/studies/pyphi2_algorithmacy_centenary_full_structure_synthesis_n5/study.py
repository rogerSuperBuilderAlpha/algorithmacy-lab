import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_arch(name):
    w = np.zeros((5, 5), dtype=float)
    if name == "oracy_dyadic":
        for i in range(5): w[i,(i+1)%5]=0.65; w[(i+1)%5,i]=0.65
    elif name == "literacy_moderated":
        # 0=Text/Medium mediates 1..4 symmetrically
        for u in (1,2,3,4): w[0,u]=0.60; w[u,0]=0.60
        w[1,2]=0.35; w[3,4]=0.35
    elif name == "alg_threat":
        w[0,1]=0.7; w[1,2]=0.6; w[1,3]=0.6; w[1,4]=0.6; w[0,2]=0.7; w[0,3]=0.7
    elif name == "alg_blackmail":
        w[0,1]=0.7; w[1,2]=0.6; w[1,3]=0.6; w[1,4]=0.6; w[2,0]=0.25
    elif name == "alg_inspiration":
        w[0,1]=0.6; w[1,0]=0.55; w[1,2]=0.55; w[1,3]=0.55; w[1,4]=0.55; w[2,1]=0.5; w[3,1]=0.5; w[4,1]=0.5
    elif name == "alg_reason":
        w[0,1]=0.6; w[1,0]=0.6; w[1,2]=0.55; w[1,3]=0.55; w[1,4]=0.55; w[2,1]=0.55; w[3,1]=0.55; w[4,1]=0.55
        w[2,3]=0.45; w[3,4]=0.45; w[4,2]=0.45; w[2,0]=0.40; w[0,4]=0.40
    return pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.85)

def get_n_rel(res):
    v = getattr(res.relations, "num_relations", 0)
    return int(v() if callable(v) else v)

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,0,0,0,0), (1,0,1,0,1), (0,1,0,1,0), (1,1,0,0,1)]
rows = []
for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for arch in ("oracy_dyadic", "literacy_moderated", "alg_threat", "alg_blackmail", "alg_inspiration", "alg_reason"):
            sub = pyphi.Substrate(build_arch(arch))
            for st in states:
                res = pyphi.analyze(sub, st)
                rows.append({"form": form_name, "arch": arch, "state": list(st), "phi_s": float(res.sia.phi), "big_phi": float(res.big_phi), "n_dist": len(res.distinctions), "n_rel": get_n_rel(res)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 100 done ({pyphi.__version__}): {len(rows)} n=5 analyze() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
