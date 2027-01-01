"""Study 39: Triadic Mediation and Algorithmacy (n=5, full analyze)."""
import json, sys, time, tracemalloc
import numpy as np
import pyphi

def make_tpm(regime, eps):
    tpm = np.zeros((32, 5), dtype=float)
    hi, lo = 1.0 - eps, eps
    for s in range(32):
        b = [(s >> u) & 1 for u in range(5)]
        a0, a1, m, e0, e1 = b
        if regime == "dyadic_oracy":
            # Direct dyadic parity inside (A0,A1) and (E0,E1); M bridges weakly
            tpm[s, 0] = hi if (a1 ^ m) else lo
            tpm[s, 1] = hi if (a0 ^ e0) else lo
            tpm[s, 2] = hi if (a0 ^ e1) else lo
            tpm[s, 3] = hi if (e1 ^ m) else lo
            tpm[s, 4] = hi if (e0 ^ a1) else lo
        elif regime == "moderated_literacy":
            # Transparent symmetric mediator M relays parity of (A0,A1) and (E0,E1)
            tpm[s, 0] = hi if (m ^ a1) else lo
            tpm[s, 1] = hi if (m ^ e0) else lo
            tpm[s, 2] = hi if (a0 ^ a1 ^ e0 ^ e1) else lo
            tpm[s, 3] = hi if (m ^ e1) else lo
            tpm[s, 4] = hi if (m ^ a0) else lo
        elif regime == "cooptive_algorithmacy":
            # Asymmetric triadic capture: M overrides A0,A1,E0,E1 toward M's state when M=1;
            # no direct A0-A1 edge; M only reads majority of (A0,A1,E0) with strong self-inertia.
            tpm[s, 0] = (0.85 if m else (hi if e0 else lo))
            tpm[s, 1] = (0.85 if m else (hi if e1 else lo))
            maj = 1 if (a0 + a1 + m) >= 2 else 0
            tpm[s, 2] = hi if maj else lo
            tpm[s, 3] = (0.90 if m else (hi if a0 else lo))
            tpm[s, 4] = (0.90 if m else (hi if a1 else lo))
        else:
            raise ValueError(regime)
    return tpm

def permute_tpm(tpm, perm):
    # perm[new_u] = old_u
    n = tpm.shape[1]
    out = np.zeros_like(tpm)
    for s_new in range(1 << n):
        b_new = [(s_new >> u) & 1 for u in range(n)]
        s_old = 0
        for new_u, old_u in enumerate(perm):
            if b_new[new_u]:
                s_old |= (1 << old_u)
        for new_u, old_u in enumerate(perm):
            out[s_new, new_u] = tpm[s_old, old_u]
    return out

out_path = sys.argv[1]
regimes = ["dyadic_oracy", "moderated_literacy", "cooptive_algorithmacy"]
eps_grid = [0.05, 0.10, 0.15, 0.20]
states = [(0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (1, 0, 1, 0, 1), (1, 1, 1, 1, 1)]

tracemalloc.start()
t0 = time.monotonic()
rows = []
inv_checks = []
with pyphi.config.override(**pyphi.iit4_2026):
    for regime in regimes:
        for eps in eps_grid:
            tpm = make_tpm(regime, eps)
            sub = pyphi.Substrate(tpm)
            for st in states:
                ces = pyphi.analyze(sub, st)
                phi_s = float(ces.sia.phi)
                big_phi = float(ces.big_phi)
                n_dist = len(ces.distinctions)
                n_rel = int(ces.relations.num_relations())
                tot_d_phi = sum(float(d.phi) for d in ces.distinctions)
                m_d_phi = sum(float(d.phi) for d in ces.distinctions if 2 in d.mechanism)
                m_share = (m_d_phi / tot_d_phi) if tot_d_phi > 0 else 0.0
                rows.append({
                    "regime": regime, "eps": eps, "state": list(st),
                    "phi_s": phi_s, "big_phi": big_phi,
                    "n_dist": n_dist, "n_rel": n_rel,
                    "m_dist_share": m_share,
                })
    # 6 permutation invariance checks (2 per regime at eps=0.10)
    perms = [(2, 0, 4, 1, 3), (4, 3, 2, 1, 0)]
    for regime in regimes:
        tpm = make_tpm(regime, 0.10)
        st = (1, 0, 1, 0, 1)
        ref = pyphi.analyze(pyphi.Substrate(tpm), st)
        for perm in perms:
            ptpm = permute_tpm(tpm, perm)
            pst = tuple(st[old_u] for old_u in perm)
            got = pyphi.analyze(pyphi.Substrate(ptpm), pst)
            inv_checks.append({
                "regime": regime, "perm": list(perm),
                "phi_s_diff": abs(float(ref.sia.phi) - float(got.sia.phi)),
                "big_phi_diff": abs(float(ref.big_phi) - float(got.big_phi)),
                "n_dist_match": len(ref.distinctions) == len(got.distinctions),
            })

elapsed = time.monotonic() - t0
_, peak_bytes = tracemalloc.get_traced_memory()
tracemalloc.stop()

out = {
    "pyphi_version": pyphi.__version__,
    "elapsed_s": round(elapsed, 3),
    "peak_mem_mb": round(peak_bytes / (1024 * 1024), 3),
    "rows": rows,
    "inv_checks": inv_checks,
}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 39 done: {len(rows)} rows, {len(inv_checks)} inv, {elapsed:.2f}s, peak {peak_bytes/1e6:.2f}MB")
