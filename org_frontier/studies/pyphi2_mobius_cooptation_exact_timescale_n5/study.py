"""Study 37: Exact multi-step timescale emergence on 5-unit Mobius cooptation rings (n=5)."""
from fractions import Fraction
import json
import sys
import time
import tracemalloc
import numpy as np
import pyphi

STATES = [(0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (1, 0, 1, 0, 0), (1, 1, 1, 1, 1)]
REGIMES = ["reason_parity_ring", "cooptive_asymmetric_ring", "threat_conjunctive_ring"]
EPS_FRAC = Fraction(6, 100)

def exact_step1_sbn(regime: str):
    n = 5
    hi, lo = Fraction(1) - EPS_FRAC, EPS_FRAC
    sbn = [[Fraction(0) for _ in range(n)] for _ in range(1 << n)]
    for s in range(1 << n):
        b = [(s >> u) & 1 for u in range(n)]
        for u in range(n):
            l, r = b[(u - 1) % n], b[(u + 1) % n]
            if regime == "reason_parity_ring":
                on = (l ^ r) == 1
            elif regime == "threat_conjunctive_ring":
                on = (l & r) == 1
            elif regime == "cooptive_asymmetric_ring":
                on = ((l ^ r) == 1) if (u in (0, 2, 4)) else ((l & r) == 1)
            else:
                raise ValueError(regime)
            sbn[s][u] = hi if on else lo
    return sbn

def exact_sbu_to_sbs(sbn_q):
    n = 5
    S = 32
    sbs = [[Fraction(0) for _ in range(S)] for _ in range(S)]
    for i in range(S):
        p = sbn_q[i]
        for j in range(S):
            prod = Fraction(1)
            for u in range(n):
                prod *= p[u] if ((j >> u) & 1) else (Fraction(1) - p[u])
            sbs[i][j] = prod
    return sbs

def matmul_q(A, B):
    S = len(A)
    C = [[Fraction(0) for _ in range(S)] for _ in range(S)]
    for i in range(S):
        Ai = A[i]
        Ci = C[i]
        for k in range(S):
            aik = Ai[k]
            if aik:
                Bk = B[k]
                for j in range(S):
                    Ci[j] += aik * Bk[j]
    return C

def exact_marginal_sbn(sbs_q) -> np.ndarray:
    n = 5
    S = 32
    out = np.zeros((S, n), dtype=float)
    for i in range(S):
        row = sbs_q[i]
        for u in range(n):
            mask = 1 << u
            total = sum(row[j] for j in range(S) if (j & mask))
            out[i, u] = float(total)
    return out

def main():
    out_path = sys.argv[1]
    tracemalloc.start()
    t0 = time.perf_counter()

    # Precompute exact multi-step marginal TPMs for t=1,2,3
    tpms = {}
    for regime in REGIMES:
        sbn1_q = exact_step1_sbn(regime)
        tpms[(regime, 1)] = np.array([[float(x) for x in row] for row in sbn1_q], dtype=float)
        sbs1_q = exact_sbu_to_sbs(sbn1_q)
        sbs2_q = matmul_q(sbs1_q, sbs1_q)
        tpms[(regime, 2)] = exact_marginal_sbn(sbs2_q)
        sbs3_q = matmul_q(sbs2_q, sbs1_q)
        tpms[(regime, 3)] = exact_marginal_sbn(sbs3_q)

    rows = []
    phantom_count = 0
    for formalism_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
        with pyphi.config.override(**preset, progress_bars=False):
            for regime in REGIMES:
                for t_step in (1, 2, 3):
                    sub = pyphi.Substrate(tpms[(regime, t_step)])
                    for st in STATES:
                        res = pyphi.analyze(sub, st)
                        min_d_phi = min((float(d.phi) for d in res.distinctions), default=None)
                        n_phantom = sum(1 for d in res.distinctions if 0 < float(d.phi) < 1e-12)
                        phantom_count += n_phantom
                        rows.append({
                            "formalism": formalism_name,
                            "regime": regime,
                            "t": t_step,
                            "state": list(st),
                            "phi_s": float(res.sia.phi),
                            "big_phi": float(res.phi),
                            "n_dist": len(res.distinctions),
                            "n_rel": int(res.relations.num_relations()),
                            "min_dist_phi": min_d_phi,
                            "n_phantom": n_phantom,
                        })

    # PW-14 control check: float64 dense_time + state_by_state2state_by_unit on reason_parity_ring t=2
    sbs1_f = np.asarray(pyphi.convert.state_by_unit2state_by_state(tpms[("reason_parity_ring", 1)]), dtype=float)
    sbs2_f = np.asarray(pyphi.timescale.dense_time(sbs1_f, 2), dtype=float)
    sbn2_f = np.asarray(pyphi.convert.state_by_state2state_by_unit(sbs2_f), dtype=float).reshape(32, 5, order="F")
    pw14_ctrl = {"cm_sum": int(pyphi.Substrate(sbn2_f).cm.sum()), "u0_unique": int(len(np.unique(sbn2_f[:, 0])))}
    if pw14_ctrl["cm_sum"] == 10:
        with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
            ces_f = pyphi.analyze(pyphi.Substrate(sbn2_f), (0, 0, 0, 0, 0))
            pw14_ctrl["n_dist"] = len(ces_f.distinctions)
            pw14_ctrl["n_rel"] = int(ces_f.relations.num_relations())
            pw14_ctrl["n_phantom"] = sum(1 for d in ces_f.distinctions if 0 < float(d.phi) < 1e-12)

    elapsed = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    out = {
        "study": "pyphi2_mobius_cooptation_exact_timescale_n5",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": elapsed,
        "peak_mem_mb": peak / (1024 * 1024),
        "n_analyze": len(rows),
        "total_phantom_exact": phantom_count,
        "pw14_ctrl": pw14_ctrl,
        "rows": rows,
    }
    with open(out_path, "w") as f:
        json.dump(out, f, indent=2)
    print(f"Done Study 37: {len(rows)} analyze, exact_phantoms={phantom_count}, pw14_ctrl={pw14_ctrl} in {elapsed:.2f}s, peak {peak/1e6:.2f}MB")

if __name__ == "__main__":
    main()
