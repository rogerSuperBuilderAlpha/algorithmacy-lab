import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_comp_n6(regime, eps):
    hi, lo = 1.0 - eps, eps
    sbn = np.zeros((64, 6), dtype=float)
    for s in range(64):
        b = [(s >> u) & 1 for u in range(6)]
        if regime == "speaking_hearing_oracy":
            vals = [b[(u - 1) % 6] ^ b[(u + 1) % 6] for u in range(6)]
        elif regime == "reading_writing_literacy":
            # Shared symbolic ledger (0,1) + 4 readers/writers (2..5) with bidirectional parity
            v0 = b[1] ^ b[2] ^ b[3]
            v1 = b[0] ^ b[4] ^ b[5]
            vals = [v0, v1, b[0] ^ b[3], b[0] ^ b[2], b[1] ^ b[5], b[1] ^ b[4]]
        elif regime == "opaque_algorithmacy":
            # Opaque hub (0,1) unilaterally drives users (2..5)
            vals = [b[0], b[0] | b[1], b[0], b[0], b[1], b[1]]
        elif regime == "idempotent_interface_algorithmacy":
            # Platform (0), Idempotent Spec/Verifier Interface (1), Users (2..5)
            # Users specify intent to interface (1), interface verifies platform (0) and enforces reciprocal feedback
            v0 = b[1] ^ b[2] ^ b[4]
            v1 = b[0] ^ b[3] ^ b[5]
            vals = [v0, v1, b[0] ^ b[1] ^ b[3], b[1] ^ b[2], b[0] ^ b[1] ^ b[5], b[1] ^ b[4]]
        else:
            raise ValueError(regime)
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

tracemalloc.start()
t0 = time.perf_counter()
regimes = ["speaking_hearing_oracy", "reading_writing_literacy", "opaque_algorithmacy", "idempotent_interface_algorithmacy"]
eps_list = [0.08, 0.12, 0.16]
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,0)]
rows = []

with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for reg in regimes:
        for eps in eps_list:
            sub = pyphi.Substrate(build_comp_n6(reg, eps))
            for st in states:
                sia = pyphi.System(sub, st).sia()
                rows.append({"regime": reg, "eps": eps, "state": list(st), "phi_s": float(sia.phi), "norm_phi": float(getattr(sia, "normalized_phi", 0.0))})

    perm = [1, 0, 4, 5, 2, 3]
    inv = []
    for reg in regimes:
        sbn = build_comp_n6(reg, 0.12)
        st = (1, 0, 1, 0, 0, 1)
        phi0 = float(pyphi.System(pyphi.Substrate(sbn), st).sia().phi)
        sbn6 = sbn.reshape((2,)*6 + (6,), order="F")
        sbnp = np.transpose(sbn6, perm + [6])[..., perm].reshape((64, 6), order="F")
        phip = float(pyphi.System(pyphi.Substrate(sbnp), tuple(st[p] for p in perm)).sia().phi)
        inv.append({"regime": reg, "diff": abs(phi0 - phip)})

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak / (1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 53 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
