import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_nb_coopt(spaces, gamma, eps=0.15):
    k0, k1, k2 = spaces
    m0 = np.full(spaces + (k0,), eps / (k0 - 1))
    m1 = np.full(spaces + (k1,), eps / (k1 - 1))
    m2 = np.full(spaces + (k2,), eps / (k2 - 1))
    for s0 in range(k0):
        for s1 in range(k1):
            for s2 in range(k2):
                # User (2) depends on Interface (1); Interface (1) depends on Platform (0) + gamma*User(2); Platform (0) depends on gamma*Interface(1)
                t2 = (s1 + (s2 if gamma > 0 else 0)) % k2
                m2[s0, s1, s2, t2] = 1.0 - eps
                if gamma == 0.0:
                    m0[s0, s1, s2, s0] = 1.0 - eps
                    m1[s0, s1, s2, s0 % k1] = 1.0 - eps
                else:
                    # Blend between self-hold and feedback target
                    p_fb = gamma * (1.0 - eps)
                    p_self = (1.0 - gamma) * (1.0 - eps)
                    m0[s0, s1, s2, :] = eps / (k0 - 1)
                    t0_fb = (s1 + s2) % k0
                    if t0_fb == s0:
                        m0[s0, s1, s2, s0] = 1.0 - eps
                    else:
                        m0[s0, s1, s2, s0] = p_self + (1.0 - gamma) * (eps / (k0 - 1)) if False else 0.0
                        # Exact normalized convex combination of deterministic feedback distribution & self-hold distribution
                        d_fb = np.full(k0, eps / (k0 - 1)); d_fb[t0_fb] = 1.0 - eps
                        d_sf = np.full(k0, eps / (k0 - 1)); d_sf[s0] = 1.0 - eps
                        m0[s0, s1, s2, :] = gamma * d_fb + (1.0 - gamma) * d_sf
                    t1_fb = (s0 + s2) % k1
                    d1_fb = np.full(k1, eps / (k1 - 1)); d1_fb[t1_fb] = 1.0 - eps
                    d1_sf = np.full(k1, eps / (k1 - 1)); d1_sf[s0 % k1] = 1.0 - eps
                    m1[s0, s1, s2, :] = gamma * d1_fb + (1.0 - gamma) * d1_sf
    return pyphi.Substrate(marginals=[m0, m1, m2])

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for spaces in ((3, 3, 3), (4, 3, 2)):
    states = [(0,0,0), (1,1,1), (2,0,1), (spaces[0]-1, spaces[1]-1, 0)]
    for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
        with pyphi.config.override(**preset, progress_bars=False):
            for g in (0.0, 0.3, 0.6, 1.0):
                sub = build_nb_coopt(spaces, g)
                for st in states:
                    sia = pyphi.System(sub, st).sia()
                    rows.append({"spaces": list(spaces), "form": form_name, "gamma": g, "state": list(st), "phi_s": float(sia.phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 81 done ({pyphi.__version__}): {len(rows)} mixed-arity evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
