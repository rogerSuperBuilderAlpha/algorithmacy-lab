import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def base_w(mode):
    w = np.zeros((6, 6), dtype=float)
    w[0,1]=0.6; w[1,2]=0.5; w[1,3]=0.5; w[1,4]=0.5; w[1,5]=0.5
    if mode == "threat":
        w[0,2]=0.7; w[0,3]=0.7; w[0,4]=0.7; w[0,5]=0.7
    elif mode == "blackmail":
        w[0,2]=0.6; w[0,3]=0.6; w[2,0]=0.2; w[3,0]=0.2
    elif mode == "inspiration":
        w[1,0]=0.5; w[2,1]=0.4; w[3,1]=0.4; w[4,1]=0.4; w[5,1]=0.4
    elif mode == "reason":
        w[1,0]=0.65; w[2,1]=0.55; w[3,1]=0.55; w[4,1]=0.55; w[5,1]=0.55
        w[2,3]=0.4; w[3,4]=0.4; w[4,5]=0.4; w[5,2]=0.4
    return w

W = {m: base_w(m) for m in ("threat", "blackmail", "inspiration", "reason")}
# 15 simplex points: 4 vertices + 6 edge midpoints + 4 face centroids + 1 grand centroid
pts = [
    ("threat_100", (1,0,0,0)), ("blackmail_100", (0,1,0,0)), ("insp_100", (0,0,1,0)), ("reason_100", (0,0,0,1)),
    ("thr_blk", (0.5,0.5,0,0)), ("thr_ins", (0.5,0,0.5,0)), ("thr_rea", (0.5,0,0,0.5)),
    ("blk_ins", (0,0.5,0.5,0)), ("blk_rea", (0,0.5,0,0.5)), ("ins_rea", (0,0,0.5,0.5)),
    ("no_rea", (1/3,1/3,1/3,0)), ("no_ins", (1/3,1/3,0,1/3)), ("no_blk", (1/3,0,1/3,1/3)), ("no_thr", (0,1/3,1/3,1/3)),
    ("equal_4", (0.25,0.25,0.25,0.25)),
]

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for label, (a,b,c,d) in pts:
        w = a*W["threat"] + b*W["blackmail"] + c*W["inspiration"] + d*W["reason"]
        sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=1.0))
        for st in states:
            rows.append({"pt": label, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 97 done ({pyphi.__version__}): {len(rows)} simplex evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
