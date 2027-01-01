import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_ising_n7(j_aud, symmetric, temp):
    # 7 units: 0=Platform, 1..4=Users, 5..6=Auditors
    w = np.zeros((7, 7), dtype=float)
    # Platform-user star + user ring
    for u in range(1, 5):
        w[0, u] = 0.6
        w[u, 0] = 0.4
        w[u, 1 + (u % 4)] = 0.35
    # Auditors monitor users & platform
    for a in (5, 6):
        w[1, a] = 0.4; w[2, a] = 0.4; w[3, a] = 0.4; w[4, a] = 0.4
        w[0, a] = j_aud
        w[a, 0] = j_aud if symmetric else 0.0
        w[a, 1 if a == 5 else 3] = 0.3 if symmetric else 0.0
    w[5, 6] = 0.3; w[6, 5] = 0.3
    return pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=temp))

tracemalloc.start()
t_start = time.perf_counter()

rows = []
states = [(0,0,0,0,0,0,0), (1,0,1,0,1,0,1)]
for regime, symmetric in [("symmetric_oversight", True), ("captured_auditors", False)]:
    for j_aud in [0.0, 0.4, 0.8]:
        for temp in [1.0, 1.5]:
            sub = build_ising_n7(j_aud, symmetric, temp)
            for st in states:
                sia = pyphi.System(sub, st).sia()
                rows.append({
                    "regime": regime, "j_aud": j_aud, "temp": temp, "state": list(st),
                    "phi_s": float(sia.phi),
                    "norm_phi": float(getattr(sia, "normalized_phi", 0.0)),
                })

# 2 permutation invariance checks (swap auditors 5 <-> 6 and users 1 <-> 3)
perm = [0, 3, 2, 1, 4, 6, 5]
inv_rows = []
for symmetric in [True, False]:
    sub0 = build_ising_n7(0.6, symmetric, 1.2)
    st = (1, 0, 1, 0, 0, 1, 0)
    phi0 = float(pyphi.System(sub0, st).sia().phi)
    # Permute weights directly
    w = np.zeros((7, 7), dtype=float)
    for u in range(1, 5):
        w[0, u] = 0.6; w[u, 0] = 0.4; w[u, 1 + (u % 4)] = 0.35
    for a in (5, 6):
        w[1, a] = 0.4; w[2, a] = 0.4; w[3, a] = 0.4; w[4, a] = 0.4
        w[0, a] = 0.6; w[a, 0] = 0.6 if symmetric else 0.0
        w[a, 1 if a == 5 else 3] = 0.3 if symmetric else 0.0
    w[5, 6] = 0.3; w[6, 5] = 0.3
    wp = w[np.ix_(perm, perm)]
    subp = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, wp, temperature=1.2))
    stp = tuple(st[p] for p in perm)
    phip = float(pyphi.System(subp, stp).sia().phi)
    inv_rows.append({"symmetric": symmetric, "phi0": phi0, "phip": phip, "diff": abs(phi0 - phip)})

elapsed = time.perf_counter() - t_start
_, peak_mem = tracemalloc.get_traced_memory()
tracemalloc.stop()

out = {
    "version": pyphi.__version__,
    "elapsed_sec": round(elapsed, 3),
    "peak_mem_mb": round(peak_mem / (1024 * 1024), 3),
    "rows": rows,
    "invariance": inv_rows,
}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 46 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
