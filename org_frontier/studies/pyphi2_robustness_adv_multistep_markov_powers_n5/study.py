import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]
all_states = [tuple((idx >> b) & 1 for b in range(5)) for idx in range(32)]

def sbu_to_sbs(sbu):
    sbu = np.asarray(sbu, dtype=float)
    if sbu.ndim > 2: sbu = sbu.reshape((-1, sbu.shape[-1]), order="F")
    sbs = np.ones((32, 32), dtype=float)
    for col, st in enumerate(all_states):
        for u in range(5):
            sbs[:, col] *= sbu[:, u] if st[u] == 1 else (1.0 - sbu[:, u])
    return sbs

def sbs_to_sbu(sbs):
    sbu = np.zeros((32, 5), dtype=float)
    for u in range(5):
        mask = np.array([st[u] == 1 for st in all_states])
        sbu[:, u] = sbs[:, mask].sum(axis=1)
    return np.clip(sbu, 0.0, 1.0)

w_ow = np.zeros((5,5)); w_ow[0,1]=0.71; w_ow[1,2]=0.61; w_ow[1,3]=0.59; w_ow[1,4]=0.63; w_ow[2,3]=0.62; w_ow[3,4]=0.58; w_ow[4,2]=0.64
w_rc = np.zeros((5,5))
for u in range(5): w_rc[u,(u+1)%5]=0.62 + 0.02*u; w_rc[(u+1)%5,u]=0.53 + 0.015*u

sbu_ising_ow = pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w_ow, temperature=0.95)
sbu_ising_rc = pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w_rc, temperature=0.95)

def build_xor(parents, base_eps):
    tpm = np.zeros((32, 5), dtype=float)
    for idx, st in enumerate(all_states):
        for u in range(5):
            eps = base_eps + 0.002 * u
            ps = [st[p] for p in parents[u]]
            bit = (sum(ps) % 2) if ps else 0
            tpm[idx, u] = (1.0 - eps) if bit == 1 else eps
    return tpm

sbu_xor_ow = build_xor([[], [0], [1,3,4], [1,2,4], [1,2,3]], 0.02)
sbu_xor_rc = build_xor([[4,1], [0,2], [1,3], [2,4], [3,0,2]], 0.02)

models = [
    ("ising_oneway", sbu_ising_ow),
    ("ising_recip", sbu_ising_rc),
    ("xor_eps002_oneway", sbu_xor_ow),
    ("xor_eps002_recip", sbu_xor_rc),
]

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for mname, sbu0 in models:
            P = sbu_to_sbs(sbu0)
            for t in [1, 2, 3, 4, 8]:
                Pt = np.linalg.matrix_power(P, t)
                sub = pyphi.Substrate(sbs_to_sbu(Pt))
                sts = [(0,0,0,0,0), (1,1,1,1,1), (0,1,0,1,0), (1,1,0,0,0)]
                vals = [float(pyphi.System(sub, st).sia().phi) for st in sts]
                rows.append({"form": form, "model": mname, "t": t, "phi_0": vals[0], "mean_4": float(np.mean(vals)), "max_4": float(np.max(vals))})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 136 done ({pyphi.__version__}): Markov powers P^t in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
