"""PR #187 (404a74b81) Round 24 deep audit:
1. Macro analysis under flattened options (independent coarse-graining TPM oracle, macro.complexes, impossible micro-history error, depth-2 is_intrinsic_unit)
2. IIT_4_0_2026 relations at n=6 (ANALYTICAL vs CONCRETE vs independent zero-PyPhi brute-force relation oracle)
3. Non-binary mixed-arity (3, 2) and (3, 2, 2) IIT 3.0 under EMD and SUM_SMALL_PHI (unit-permutation invariance, ternary state-relabeling invariance, independent min_cut |Delta| oracle)
"""
from __future__ import annotations

import json
import math
import time
from pathlib import Path

import numpy as np
import pyphi
from pyphi.core.tpm import FactoredTPM
from pyphi.partition import directed_bipartitions


def make_ising_ring(n: int, beta: float, h: float, w_self: float, w_nn: float) -> np.ndarray:
    N = 1 << n
    sbn = np.zeros((N, n), dtype=float)
    for s in range(N):
        spins = [1.0 if ((s >> i) & 1) else -1.0 for i in range(n)]
        for i in range(n):
            field = h + w_self * spins[i] + w_nn * (spins[(i - 1) % n] + spins[(i + 1) % n])
            sbn[s, i] = 1.0 / (1.0 + math.exp(-2.0 * beta * field))
    return sbn


def make_sparse_asym_n6(rng: np.random.Generator) -> np.ndarray:
    n = 6
    W = np.zeros((n, n))
    for i in range(n):
        W[i, i] = rng.uniform(0.3, 0.9)
        W[i, (i + 1) % n] = rng.uniform(0.4, 1.1) * rng.choice([-1.0, 1.0])
        if rng.random() < 0.5:
            W[i, (i + 2) % n] = rng.uniform(0.2, 0.6) * rng.choice([-1.0, 1.0])
    h = rng.uniform(-0.3, 0.3, size=n)
    N = 1 << n
    sbn = np.zeros((N, n), dtype=float)
    for s in range(N):
        spins = np.array([1.0 if ((s >> i) & 1) else -1.0 for i in range(n)])
        sbn[s] = 1.0 / (1.0 + np.exp(-2.0 * (h + W @ spins)))
    return sbn


def sbn_to_sbs(sbn: np.ndarray) -> np.ndarray:
    N, n = sbn.shape
    sbs = np.ones((N, N), dtype=float)
    for s in range(N):
        for t in range(N):
            p = 1.0
            for i in range(n):
                p *= sbn[s, i] if ((t >> i) & 1) else (1.0 - sbn[s, i])
            sbs[s, t] = p
    return sbs


def get_state_tuple(side) -> tuple[int, ...]:
    st_obj = side.specified_state
    if hasattr(st_obj, "ties"):
        return tuple(int(x) for x in st_obj.ties[0].state)
    if hasattr(st_obj, "state"):
        return tuple(int(x) for x in st_obj.state)
    return tuple(int(x) for x in st_obj[0])


def brute_force_iit4_relations(distinctions) -> dict:
    dists = []
    for d in distinctions:
        c_set = set(zip(d.cause.purview, get_state_tuple(d.cause)))
        e_set = set(zip(d.effect.purview, get_state_tuple(d.effect)))
        u_set = c_set | e_set
        unique_units = len(set(d.cause.purview) | set(d.effect.purview))
        dists.append((c_set, e_set, u_set, float(d.phi) / unique_units))
    if len(dists) > 16:
        return {"skipped": True, "n_dist": len(dists)}
    total_count = 0
    total_phi = 0.0
    for c_set, e_set, _, rate in dists:
        ov = c_set & e_set
        if ov:
            total_count += 1
            total_phi += len(ov) * rate

    def dfs(start: int, ov_set: set, min_rate: float, size: int) -> None:
        nonlocal total_count, total_phi
        if size >= 2:
            total_count += 1
            total_phi += len(ov_set) * min_rate
        for i in range(start, len(dists)):
            _, _, u_set, rate = dists[i]
            new_ov = u_set if size == 0 else (ov_set & u_set)
            if not new_ov:
                continue
            dfs(i + 1, new_ov, rate if size == 0 else min(min_rate, rate), size + 1)

    dfs(0, set(), float("inf"), 0)
    return {"skipped": False, "n_dist": len(dists), "bf_count": total_count, "bf_sum_phi": total_phi}


def permute_factors(factors, perm):
    axes = tuple(perm) + (len(perm),)
    return tuple(np.transpose(factors[perm[i]], axes) for i in range(len(perm)))


def relabel_unit_states(factors, unit_idx: int, state_perm: list[int]):
    inv = np.argsort(state_perm)
    out = []
    for u, f in enumerate(factors):
        f2 = np.take(f, inv, axis=unit_idx)
        if u == unit_idx:
            f2 = np.take(f2, inv, axis=-1)
        out.append(f2)
    return tuple(out)


def run() -> dict:
    t0 = time.time()
    rng_m = np.random.default_rng(202612293)
    rng_r = np.random.default_rng(202612291)
    rng_i3 = np.random.default_rng(202612292)

    # 1. Macro analysis
    or_map = pyphi.macro.coarse_grain(2, (1, 2))
    tpm_checked = 0
    tpm_mismatches = 0
    tpm_max_err = 0.0
    for _ in range(10):
        sbn = rng_m.uniform(0.08, 0.92, size=(16, 4))
        sub = pyphi.Substrate(sbn)
        m0 = pyphi.macro.MacroUnit(constituents=(0, 1), update_grain=1, mapping=or_map)
        m1 = pyphi.macro.MacroUnit(constituents=(2, 3), update_grain=1, mapping=or_map)
        msys = pyphi.macro.MacroSystem.from_micro(sub, macro_units=(m0, m1), micro_history=((1, 0, 1, 0),))
        sbs = sbn_to_sbs(sbn)

        def m2m(s: int) -> tuple[int, int]:
            return (1 if ((s & 1) + ((s >> 1) & 1)) >= 1 else 0, 1 if (((s >> 2) & 1) + ((s >> 3) & 1)) >= 1 else 0)

        oracle_sbn = np.zeros((4, 2), dtype=float)
        for mi, ms in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
            src = [s for s in range(16) if m2m(s) == ms]
            oracle_sbn[mi, 0] = sum(sbs[s, t] for s in src for t in range(16) if m2m(t)[0] == 1) / len(src)
            oracle_sbn[mi, 1] = sum(sbs[s, t] for s in src for t in range(16) if m2m(t)[1] == 1) / len(src)
        py_sbn = np.stack([np.asarray(f[..., 1], dtype=float).reshape((4,), order="F") for f in msys.substrate.tpm.factors], axis=-1)
        err = float(np.max(np.abs(py_sbn - oracle_sbn)))
        tpm_checked += 1
        tpm_max_err = max(tpm_max_err, err)
        if err > 1e-9:
            tpm_mismatches += 1

    # Impossible micro-state history check
    det_sbn = np.ones((4, 2), dtype=float)
    u0 = pyphi.macro.MacroUnit(constituents=(0,), update_grain=2, mapping=(0, 1, 1, 1))
    u1 = pyphi.macro.MacroUnit(constituents=(1,), update_grain=2, mapping=(0, 1, 1, 1))
    try:
        pyphi.macro.MacroSystem.from_micro(pyphi.Substrate(det_sbn), macro_units=(u0, u1), micro_history=((0, 0), (0, 0)))
        impossible_history_raised = False
    except Exception as e:
        impossible_history_raised = type(e).__name__ == "TransitionUnreachableError"

    # Depth-2 is_intrinsic_unit check
    sub4 = pyphi.Substrate(np.random.default_rng(42).uniform(0.1, 0.9, size=(16, 4)))
    m_top = pyphi.macro.MacroUnit(
        constituents=(
            pyphi.macro.MacroUnit(constituents=(0, 1), update_grain=1, mapping=(0, 1, 1, 1)),
            pyphi.macro.MacroUnit(constituents=(2, 3), update_grain=1, mapping=(0, 1, 1, 1)),
        ),
        update_grain=1,
        mapping=(0, 1, 1, 1),
    )
    depth2_verdict = pyphi.macro.is_intrinsic_unit(sub4, m_top, ((1, 0, 1, 0),))

    # 2. IIT_4_0_2026 relations at n=6
    rel_cases = [
        ("ising6_sym_1", make_ising_ring(6, 0.9, 0.0, 0.3, 0.7), (1, 0, 1, 0, 1, 0)),
        ("ising6_sym_2", make_ising_ring(6, 0.8, 0.1, 0.4, 0.5), (1, 1, 0, 0, 1, 0)),
    ] + [(f"asym6_{k}", make_sparse_asym_n6(rng_r), tuple(int(x) for x in rng_r.integers(0, 2, size=6))) for k in range(6)]
    rel_ac_checked = 0
    rel_ac_mismatches = 0
    rel_ac_max_err = 0.0
    rel_bf_checked = 0
    rel_bf_mismatches = 0
    rel_bf_max_err = 0.0
    rel_max_analytical_count = 0
    for _, sbn, st in rel_cases:
        sub = pyphi.Substrate(sbn)
        with pyphi.config.override(pyphi.iit4_2026, progress_bars=False, relation_computation="ANALYTICAL"):
            an_a = pyphi.analyze(sub, st)
        n_rel_a = int(an_a.relations.num_relations())
        sum_rel_a = float(an_a.relations.sum_phi())
        rel_max_analytical_count = max(rel_max_analytical_count, n_rel_a)
        if n_rel_a <= 50000:
            with pyphi.config.override(pyphi.iit4_2026, progress_bars=False, relation_computation="CONCRETE"):
                an_c = pyphi.analyze(sub, st)
            err_ac = abs(sum_rel_a - float(an_c.relations.sum_phi()))
            rel_ac_checked += 1
            rel_ac_max_err = max(rel_ac_max_err, err_ac)
            if n_rel_a != len(an_c.relations) or err_ac > 1e-9:
                rel_ac_mismatches += 1
        bf = brute_force_iit4_relations(an_a.distinctions)
        if not bf["skipped"]:
            err_bf = abs(sum_rel_a - bf["bf_sum_phi"])
            rel_bf_checked += 1
            rel_bf_max_err = max(rel_bf_max_err, err_bf)
            if n_rel_a != bf["bf_count"] or err_bf > 1e-9:
                rel_bf_mismatches += 1

    # 3. Non-binary IIT 3.0 ((3, 2) and (3, 2, 2))
    nb_tested = 0
    nb_emd_perm_fails = 0
    nb_emd_relabel_fails = 0
    nb_sum_oracle_fails = 0
    nb_sum_perm_fails = 0
    nb_sum_relabel_fails = 0
    for arities, count in (((3, 2), 12), ((3, 2, 2), 8)):
        for _ in range(count):
            factors = tuple((lambda f: f / f.sum(axis=-1, keepdims=True))(rng_i3.uniform(0.06, 0.94, size=arities + (a,))) for a in arities)
            st = tuple(int(rng_i3.integers(0, a)) for a in arities)
            sub = pyphi.Substrate(FactoredTPM(factors))
            perm = tuple(reversed(range(len(arities))))
            sub_p = pyphi.Substrate(FactoredTPM(permute_factors(factors, perm)))
            st_p = tuple(st[i] for i in perm)
            sp = [2, 0, 1]
            sub_r = pyphi.Substrate(FactoredTPM(relabel_unit_states(factors, 0, sp)))
            st_r = (sp[st[0]],) + st[1:]
            with pyphi.config.override(pyphi.iit3, progress_bars=False, ces_measure="EMD"):
                phi_e = float(pyphi.System(sub, st).sia().phi)
                phi_ep = float(pyphi.System(sub_p, st_p).sia().phi)
                phi_er = float(pyphi.System(sub_r, st_r).sia().phi)
            if abs(phi_e - phi_ep) > 1e-8:
                nb_emd_perm_fails += 1
            if abs(phi_e - phi_er) > 1e-8:
                nb_emd_relabel_fails += 1
            with pyphi.config.override(pyphi.iit3, progress_bars=False, ces_measure="SUM_SMALL_PHI"):
                sys_obj = pyphi.System(sub, st)
                phi_s = float(sys_obj.sia().phi)
                un_sum = sum(float(c.phi) for c in sys_obj.ces())
                cuts = list(directed_bipartitions(sys_obj.unit_indices, unit_labels=sys_obj.unit_labels))
                min_abs = min(abs(un_sum - sum(float(c.phi) for c in sys_obj.apply_partition(c).ces())) for c in cuts)
                phi_sp = float(pyphi.System(sub_p, st_p).sia().phi)
                phi_sr = float(pyphi.System(sub_r, st_r).sia().phi)
            if abs(phi_s - min_abs) > 1e-8:
                nb_sum_oracle_fails += 1
            if abs(phi_s - phi_sp) > 1e-8:
                nb_sum_perm_fails += 1
            if abs(phi_s - phi_sr) > 1e-8:
                nb_sum_relabel_fails += 1
            nb_tested += 1

    summary = {
        "study": "pyphi2_pr187_macro_rel6_nonbin_iit3_audit",
        "pyphi_version": pyphi.__version__,
        "macro": {
            "tpm_oracle_checked": tpm_checked,
            "tpm_oracle_mismatches": tpm_mismatches,
            "tpm_oracle_max_err": tpm_max_err,
            "impossible_history_raised_TransitionUnreachableError": impossible_history_raised,
            "depth2_is_intrinsic_unit_reason": str(depth2_verdict.reason.name),
        },
        "n6_relations_iit4_2026": {
            "cases_tested": len(rel_cases),
            "analytical_vs_concrete_checked": rel_ac_checked,
            "analytical_vs_concrete_mismatches": rel_ac_mismatches,
            "analytical_vs_concrete_max_err": rel_ac_max_err,
            "brute_force_oracle_checked": rel_bf_checked,
            "brute_force_oracle_mismatches": rel_bf_mismatches,
            "brute_force_oracle_max_err": rel_bf_max_err,
            "max_analytical_relations_computed": rel_max_analytical_count,
        },
        "nonbinary_iit3": {
            "tested": nb_tested,
            "emd_perm_fails": nb_emd_perm_fails,
            "emd_relabel_fails": nb_emd_relabel_fails,
            "sum_oracle_fails": nb_sum_oracle_fails,
            "sum_perm_fails": nb_sum_perm_fails,
            "sum_relabel_fails": nb_sum_relabel_fails,
        },
        "elapsed_s": round(time.time() - t0, 2),
    }
    res_dir = Path(__file__).resolve().parent / "results"
    res_dir.mkdir(parents=True, exist_ok=True)
    (res_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    run()
