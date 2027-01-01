import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_fed6(port):
    # 0=PlatA, 1=PlatB, 2,3=UsersA, 4,5=UsersB
    w = np.zeros((6, 6), dtype=float)
    w[0,2]=0.6; w[2,0]=0.5; w[0,3]=0.6; w[3,0]=0.5; w[2,3]=0.4; w[3,2]=0.4
    w[1,4]=0.6; w[4,1]=0.5; w[1,5]=0.6; w[5,1]=0.5; w[4,5]=0.4; w[5,4]=0.4
    if port > 0:
        w[0,1]=0.4*port; w[1,0]=0.4*port
        w[2,1]=port; w[1,2]=port; w[4,0]=port; w[0,4]=port
    return pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=1.05)

def get_n_rel(res):
    v = getattr(res.relations, "num_relations", 0)
    return int(v() if callable(v) else v)

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for port in (0.0, 0.3, 0.6, 0.9):
            sub = pyphi.Substrate(build_fed6(port))
            for st in [(0,)*6, (1,0,1,0,1,0)]:
                res = pyphi.analyze(sub, st)
                rows.append({"form": form_name, "port": port, "state": list(st), "phi_s": float(res.sia.phi), "big_phi": float(res.big_phi), "n_dist": len(res.distinctions), "n_rel": get_n_rel(res)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 110 done ({pyphi.__version__}): {len(rows)} n=6 federated analyze() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
