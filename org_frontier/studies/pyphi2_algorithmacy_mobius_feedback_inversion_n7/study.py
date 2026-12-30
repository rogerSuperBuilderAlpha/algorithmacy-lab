import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_mobius_ising_n7(mode, temp):
    # 7-unit Mobius ring-hub: 0=Platform, 1..3=Mediators, 4..6=Users
    w = np.zeros((7, 7), dtype=float)
    # Forward P->M->U
    for i in range(3):
        w[0, 1 + i] = 0.7
        w[1 + i, 4 + i] = 0.7
        w[4 + i, 4 + ((i + 1) % 3)] = 0.35
    if mode == "threat":
        # Strictly unilateral P->M->U, zero reverse coupling
        pass
    elif mode == "blackmail":
        # Weak asymmetric reverse leverage U->M only, zero M->P
        for i in range(3):
            w[4 + i, 1 + i] = 0.25
    elif mode == "inspiration":
        # Strong bidirectional P<->M and M<->U, moderate U->P
        for i in range(3):
            w[1 + i, 0] = 0.55
            w[4 + i, 1 + i] = 0.55
            w[4 + i, 0] = 0.25
    elif mode == "reason":
        # Full symmetric Mobius twist: reciprocal P<->M<->U<->P + cross-audit M<->M
        for i in range(3):
            w[1 + i, 0] = 0.7
            w[4 + i, 1 + i] = 0.7
            w[4 + i, 0] = 0.55
            w[0, 4 + i] = 0.55
            w[1 + i, 1 + ((i + 1) % 3)] = 0.4
    else:
        raise ValueError(mode)
    return w, pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=temp))

tracemalloc.start()
t0 = time.perf_counter()
modes = ["threat", "blackmail", "inspiration", "reason"]
temps = [0.8, 1.2, 1.6]
states = [(0,)*7, (1,0,1,0,1,0,1), (0,1,1,0,0,1,1), (1,1,0,1,0,0,1)]
rows = []

with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for mode in modes:
        for temp in temps:
            _, sub = build_mobius_ising_n7(mode, temp)
            for st in states:
                sia = pyphi.System(sub, st).sia()
                rows.append({"mode": mode, "temp": temp, "state": list(st), "phi_s": float(sia.phi)})

    perm = [0, 2, 3, 1, 5, 6, 4]
    inv = []
    for mode in modes:
        w, sub0 = build_mobius_ising_n7(mode, 1.2)
        st = (1, 0, 1, 0, 0, 1, 0)
        phi0 = float(pyphi.System(sub0, st).sia().phi)
        wp = w[np.ix_(perm, perm)]
        subp = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, wp, temperature=1.2))
        stp = tuple(st[p] for p in perm)
        phip = float(pyphi.System(subp, stp).sia().phi)
        inv.append({"mode": mode, "diff": abs(phi0 - phip)})

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak / (1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 49 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
