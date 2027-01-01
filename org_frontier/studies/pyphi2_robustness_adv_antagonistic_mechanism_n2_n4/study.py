import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def eval_all_states(sub, n, label, form):
    pos = 0; vals = []
    for idx in range(1 << n):
        st = tuple((idx >> b) & 1 for b in range(n))
        v = float(pyphi.System(sub, st).sia().phi)
        vals.append(v)
        if v > 1e-12: pos += 1
    return {"label": label, "n": n, "form": form, "pos": pos, "total": 1 << n, "mean": float(np.mean(vals)), "max": float(np.max(vals))}

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        # n=2 Ising: excitatory (+,+), antagonistic (+,-), antiferro (-,-)
        for name, w in [
            ("n2_ising_excit", np.array([[0, 0.8], [0.8, 0]])),
            ("n2_ising_antag", np.array([[0, 0.8], [-0.8, 0]])),
            ("n2_ising_antiferro", np.array([[0, -0.8], [-0.8, 0]])),
        ]:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.85))
            rows.append(eval_all_states(sub, 2, name, form))

        # n=2 Boolean NOT-oscillator (u0 = NOT u1, u1 = u0, eps=0.10)
        e = 0.10
        sbn2 = np.array([[1-e, e], [1-e, 1-e], [e, e], [e, 1-e]], dtype=float)
        rows.append(eval_all_states(pyphi.Substrate(sbn2), 2, "n2_bool_antag_osc", form))

        # n=3 Ising ring: excitatory, antagonistic (+,+,-), antiferro (-,-,-)
        for name, w in [
            ("n3_ising_excit", np.array([[0,0.7,0],[0,0,0.7],[0.7,0,0]])),
            ("n3_ising_antag_cycle", np.array([[0,0.7,0],[0,0,0.7],[-0.7,0,0]])),
            ("n3_ising_antag_bidir", np.array([[0,0.7,-0.7],[-0.7,0,0.7],[0.7,-0.7,0]])),
            ("n3_ising_antiferro", np.array([[0,-0.7,-0.7],[-0.7,0,-0.7],[-0.7,-0.7,0]])),
        ]:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.85))
            rows.append(eval_all_states(sub, 3, name, form))

        # n=4 Ising triad (0=Plat, 1=Med, 2,3=Users): antagonistic with strong vs balanced weights
        w4_antag = np.array([[0,0.75,0,0],[-0.75,0,0.65,0.65],[0,-0.65,0,0.4],[0,-0.65,0.4,0]], dtype=float)
        sub4a = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w4_antag, temperature=0.85))
        rows.append(eval_all_states(sub4a, 4, "n4_ising_triad_antag", form))

        w4_af = np.array([[0,-0.75,0,0],[-0.75,0,-0.65,-0.65],[0,-0.65,0,-0.4],[0,-0.65,-0.4,0]], dtype=float)
        sub4f = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w4_af, temperature=0.85))
        rows.append(eval_all_states(sub4f, 4, "n4_ising_triad_antiferro", form))

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 121 done ({pyphi.__version__}): {len(rows)} exhaustive family summaries in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
