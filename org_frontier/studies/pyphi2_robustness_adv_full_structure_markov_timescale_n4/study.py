import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]
all_states = [tuple((idx >> b) & 1 for b in range(4)) for idx in range(16)]

def sbu_to_sbs(sbu):
    sbu = np.asarray(sbu, dtype=float)
    if sbu.ndim > 2: sbu = sbu.reshape((-1, sbu.shape[-1]), order="F")
    sbs = np.ones((16, 16), dtype=float)
    for col, st in enumerate(all_states):
        for u in range(4):
            sbs[:, col] *= sbu[:, u] if st[u] == 1 else (1.0 - sbu[:, u])
    return sbs

def sbs_to_sbu(sbs):
    sbu = np.zeros((16, 4), dtype=float)
    for u in range(4):
        mask = np.array([st[u] == 1 for st in all_states])
        sbu[:, u] = sbs[:, mask].sum(axis=1)
    return np.clip(sbu, 0.0, 1.0)

def build_xor(parents, base_eps):
    tpm = np.zeros((16, 4), dtype=float)
    for idx, st in enumerate(all_states):
        for u in range(4):
            eps = base_eps + 0.002 * u
            ps = [st[p] for p in parents[u]]
            bit = (sum(ps) % 2) if ps else 0
            tpm[idx, u] = (1.0 - eps) if bit == 1 else eps
    return tpm

sbu_xor_ow = build_xor([[], [0], [1,3], [1,2]], 0.02)
sbu_xor_rc = build_xor([[3,1], [0,2], [1,3], [2,0,1]], 0.02)
w_rc = np.zeros((4,4))
for u in range(4): w_rc[u,(u+1)%4] = 0.65 + 0.02*u; w_rc[(u+1)%4,u] = 0.55 + 0.015*u
sbu_ising_rc = pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w_rc, temperature=0.95)

models = [("xor_oneway", sbu_xor_ow), ("xor_recip", sbu_xor_rc), ("ising_recip", sbu_ising_rc)]

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for mname, sbu0 in models:
            P = sbu_to_sbs(sbu0)
            for t in [1, 2, 3, 4]:
                Pt = np.linalg.matrix_power(P, t)
                sub = pyphi.Substrate(sbs_to_sbu(Pt))
                an = pyphi.analyze(sub, (0,0,0,0))
                rows.append({"form": form, "model": mname, "t": t, "phi_s": float(an.sia.phi), "n_dist": len(an.distinctions), "n_rel": int(an.relations.num_relations()), "big_phi": float(an.big_phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 137 done ({pyphi.__version__}): 24 full n=4 Markov-power analyze() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
