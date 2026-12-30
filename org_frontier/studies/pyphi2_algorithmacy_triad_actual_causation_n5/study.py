import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_n5(mode):
    w = np.zeros((5, 5), dtype=float)
    w[0,1]=0.7; w[1,2]=0.6; w[1,3]=0.6; w[1,4]=0.6
    if mode == "threat":
        w[0,2]=0.7; w[0,3]=0.7
    elif mode == "blackmail":
        w[0,2]=0.5; w[2,1]=0.5; w[3,0]=0.3
    elif mode == "inspiration":
        w[0,1]=0.5; w[1,0]=0.5; w[2,1]=0.45; w[3,1]=0.45; w[2,3]=0.3
    elif mode == "reason":
        w[0,1]=0.5; w[1,0]=0.55; w[2,1]=0.5; w[3,1]=0.5; w[4,1]=0.5; w[2,3]=0.4; w[3,4]=0.4; w[4,2]=0.4
    return pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.85)

tracemalloc.start()
t0 = time.perf_counter()
transitions = [((0,0,0,0,0), (1,0,1,0,1)), ((1,0,1,0,1), (0,1,0,1,0))]
rows = []
with pyphi.config.override(progress_bars=False):
    for mode in ("threat", "blackmail", "inspiration", "reason"):
        net = pyphi.Substrate(build_n5(mode))
        for b, a in transitions:
            tr = pyphi.actual.Transition(net, b, a, tuple(range(5)), tuple(range(5)))
            acc = pyphi.actual.account(tr)
            ac_sia = pyphi.actual.sia(tr)
            rows.append({"mode": mode, "alpha": float(ac_sia.alpha), "n_links": len(acc)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 95 done ({pyphi.__version__}): {len(rows)} n=5 AC transitions in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
