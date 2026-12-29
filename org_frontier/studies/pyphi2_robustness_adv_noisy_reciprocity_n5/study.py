import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_adv_recip(regime, eps=0.10):
    # 5 binary units: 0=Platform, 1=Mediator, 2,3,4=Users
    sbn = np.zeros((32, 5), dtype=float)
    for idx in range(32):
        st = [(idx >> b) & 1 for b in range(5)]
        # Forward: Mediator copies Platform; Users depend on Mediator + neighbor
        t1 = st[0]
        t2 = st[1] ^ st[3]
        t3 = st[1] ^ st[4]
        t4 = st[1] ^ st[2]
        sbn[idx, 1] = (1.0 - eps) if t1 else eps
        sbn[idx, 2] = (1.0 - eps) if t2 else eps
        sbn[idx, 3] = (1.0 - eps) if t3 else eps
        sbn[idx, 4] = (1.0 - eps) if t4 else eps
        # Platform (u0) return channel under 5 adversarial regimes:
        if regime == "oneway_none":
            # Self-hold only (no return from users)
            sbn[idx, 0] = (1.0 - eps) if st[0] else eps
        elif regime == "return_pure_noise":
            # Structural return channel carrying pure 50/50 noise
            sbn[idx, 0] = 0.5
        elif regime == "return_clamped_bias":
            # Clamped constant ON regardless of user state (bias saturation)
            sbn[idx, 0] = 0.999
        elif regime == "return_redundant_self":
            # Platform reads Mediator, which only copied Platform (zero new user info)
            sbn[idx, 0] = (1.0 - eps) if st[1] else eps
        elif regime == "return_effective_users":
            # Genuine informative return from user majority/XOR
            t0 = 1 if (st[2] + st[3] + st[4]) >= 2 else 0
            sbn[idx, 0] = (1.0 - eps) if t0 else eps
    return pyphi.Substrate(sbn)

tracemalloc.start()
t0 = time.perf_counter()
states = [(0,0,0,0,0), (1,0,1,0,1), (0,1,0,1,0), (1,1,0,0,1)]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for reg in ("oneway_none", "return_pure_noise", "return_clamped_bias", "return_redundant_self", "return_effective_users"):
            sub = build_adv_recip(reg)
            for st in states:
                rows.append({"form": form, "regime": reg, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 115 done ({pyphi.__version__}): {len(rows)} adversarial noisy-reciprocity evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
