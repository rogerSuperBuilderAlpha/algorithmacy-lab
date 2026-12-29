import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_ternary_triad(regime, eps):
    # Units: 0=UserA (3), 1=PlatformMediator (3: 0=coop,1=nudge,2=coerce), 2=UserB (3)
    spaces = (3, 3, 3)
    m = [np.full(spaces + (3,), eps / 2.0) for _ in range(3)]
    for s0, s1, s2 in np.ndindex(spaces):
        if regime == "dyadic_oracy":
            # Direct mutual coupling between UserA and UserB, light mediator echo
            t0 = (s0 + s2) % 3
            t1 = (s0 + s1 + s2) % 3
            t2 = (s0 + s2 + 1) % 3 if s1 == 2 else (s0 + s2) % 3
        elif regime == "moderated_literacy":
            # Balanced reciprocal triadic mediation: all three units inform each other
            t0 = (s1 + s2) % 3
            t1 = (s0 + s2) % 3
            t2 = (s0 + s1) % 3
        elif regime == "opaque_algorithmacy":
            # Platform mediator ignores users and locks toward coerce (2); users only react to mediator
            t1 = 2 if s1 != 0 else 1
            t0 = s1
            t2 = s1
        else:
            raise ValueError(regime)
        m[0][s0, s1, s2, t0] = 1.0 - eps
        m[1][s0, s1, s2, t1] = 1.0 - eps
        m[2][s0, s1, s2, t2] = 1.0 - eps
    return m

def build_mixed_n4(regime, eps):
    # Units: 0=UserA (2), 1=Mediator (3), 2=UserB (2), 3=Auditor (2)
    spaces = (2, 3, 2, 2)
    m = [np.full(spaces + (k,), eps / (k - 1)) for k in spaces]
    for s0, s1, s2, s3 in np.ndindex(spaces):
        if regime == "dyadic_oracy":
            t0 = s0 ^ s2
            t1 = (s0 + s2 + s3) % 3
            t2 = s0 ^ s3
            t3 = s2 ^ s3
        elif regime == "moderated_literacy":
            t0 = (s1 % 2) ^ s2
            t1 = (s0 + s2 + s3) % 3
            t2 = (s1 % 2) ^ s0
            t3 = (1 if s1 == 2 else 0) ^ s0 ^ s2
        elif regime == "opaque_algorithmacy":
            t1 = 2 if s1 >= 1 else 1
            t0 = 1 if s1 == 2 else 0
            t2 = 1 if s1 == 2 else 0
            t3 = 0  # auditor decoupled
        else:
            raise ValueError(regime)
        m[0][s0, s1, s2, s3, t0] = 1.0 - eps
        m[1][s0, s1, s2, s3, t1] = 1.0 - eps
        m[2][s0, s1, s2, s3, t2] = 1.0 - eps
        m[3][s0, s1, s2, s3, t3] = 1.0 - eps
    return m

tracemalloc.start()
t_start = time.perf_counter()

regimes = ["dyadic_oracy", "moderated_literacy", "opaque_algorithmacy"]
eps_list = [0.08, 0.16]
rows = []

for regime in regimes:
    for eps in eps_list:
        # Ternary n=3 (3 transitions each = 18 evals)
        m3 = build_ternary_triad(regime, eps)
        sub3 = pyphi.Substrate(marginals=m3)
        for before, after in [((0,0,0), (0,0,0)), ((1,1,0), (1,2,1)), ((0,2,1), (2,2,2))]:
            phi_s = float(pyphi.System(sub3, before).sia().phi)
            tr = pyphi.actual.Transition(sub3, before, after, (0,1,2), (0,1,2))
            acc = pyphi.actual.account(tr)
            sia = pyphi.actual.sia(tr)
            rows.append({
                "arch": "ternary_n3", "regime": regime, "eps": eps,
                "before": list(before), "after": list(after),
                "phi_s": phi_s, "ac_alpha": float(sia.alpha),
                "sum_cause": float(sum(l.alpha for l in acc.irreducible_causes)),
                "sum_effect": float(sum(l.alpha for l in acc.irreducible_effects)),
            })
        # Mixed n=4 (3 transitions each = 18 evals)
        m4 = build_mixed_n4(regime, eps)
        sub4 = pyphi.Substrate(marginals=m4)
        for before, after in [((0,0,0,0), (0,0,0,0)), ((1,1,0,1), (1,2,1,0)), ((0,2,1,0), (1,2,1,0))]:
            phi_s = float(pyphi.System(sub4, before).sia().phi)
            tr = pyphi.actual.Transition(sub4, before, after, (0,1,2,3), (0,1,2,3))
            acc = pyphi.actual.account(tr)
            sia = pyphi.actual.sia(tr)
            rows.append({
                "arch": "mixed_n4", "regime": regime, "eps": eps,
                "before": list(before), "after": list(after),
                "phi_s": phi_s, "ac_alpha": float(sia.alpha),
                "sum_cause": float(sum(l.alpha for l in acc.irreducible_causes)),
                "sum_effect": float(sum(l.alpha for l in acc.irreducible_effects)),
            })

# 6 cyclic state-relabeling invariance checks on ternary mediator (unit 1: 0->1->2->0)
inv_rows = []
for regime in regimes:
    m3 = build_ternary_triad(regime, 0.12)
    for before, after in [((0,0,1), (1,1,0)), ((1,2,0), (2,2,1))]:
        sub0 = pyphi.Substrate(marginals=m3)
        phi0 = float(pyphi.System(sub0, before).sia().phi)
        ac0 = float(pyphi.actual.sia(pyphi.actual.Transition(sub0, before, after, (0,1,2), (0,1,2))).alpha)
        m3_r = [np.roll(arr, shift=1, axis=1) for arr in m3]
        m3_r[1] = np.roll(m3_r[1], shift=1, axis=-1)
        b_r = (before[0], (before[1] + 1) % 3, before[2])
        a_r = (after[0], (after[1] + 1) % 3, after[2])
        sub_r = pyphi.Substrate(marginals=m3_r)
        phir = float(pyphi.System(sub_r, b_r).sia().phi)
        acr = float(pyphi.actual.sia(pyphi.actual.Transition(sub_r, b_r, a_r, (0,1,2), (0,1,2))).alpha)
        inv_rows.append({
            "regime": regime, "before": list(before),
            "diff_phi": abs(phi0 - phir), "diff_ac": abs(ac0 - acr),
        })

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
print(f"Study 45 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
