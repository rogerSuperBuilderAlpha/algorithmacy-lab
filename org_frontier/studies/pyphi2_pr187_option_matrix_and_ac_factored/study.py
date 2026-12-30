"""Round 36 Track 2: Option-matrix stress test and Actual Causation (pyphi.actual)
with FactoredTPM vs dense TPM parity (n = 5, 6, 7) on PR #187 (404a74b81).
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi
from pyphi import actual, substrate_generator as sg

pyphi.config.progress_bars = False


def option_matrix_stress() -> dict:
    w = np.array([
        [0.7, 1.1, 0.3, 0.2],
        [0.5, 0.6, 1.0, 0.4],
        [0.9, 0.3, 0.7, 1.1],
        [0.4, 0.8, 0.5, 0.6],
    ])
    sub = sg.build_substrate("ising", w)
    st = (1, 1, 1, 1)

    # Test valid non-default option overrides on IIT_4_0_2026 and IIT_4_0_2023
    cases = [
        ("2026_default", pyphi.iit4_2026, {}),
        ("2023_default", pyphi.iit4_2023, {}),
        ("2026_concrete_rel", pyphi.iit4_2026, {"relation_computation": "CONCRETE"}),
        ("2026_no_shortcircuit", pyphi.iit4_2026, {"shortcircuit_partitions": False, "shortcircuit_distinctions": False}),
        ("2026_include_total", pyphi.iit4_2026, {"system_partition_include_total": True}),
        ("2026_norm_none", pyphi.iit4_2026, {"distinction_phi_normalization": "NONE"}),
        ("2026_prec_8", pyphi.iit4_2026, {"precision": 8}),
        ("2026_prec_12", pyphi.iit4_2026, {"precision": 12}),
        ("2026_sys_part_bip", pyphi.iit4_2026, {"system_partition_scheme": "DIRECTED_BIPARTITION"}),
        ("2026_sys_part_edge", pyphi.iit4_2026, {"system_partition_scheme": "EDGE_CUT_ALL"}),
        ("2026_selfloop_false", pyphi.iit4_2026, {"single_micro_units_with_selfloops_have_phi": False}),
        ("2023_no_shortcircuit", pyphi.iit4_2023, {"shortcircuit_partitions": False}),
        ("2023_concrete_rel", pyphi.iit4_2023, {"relation_computation": "CONCRETE"}),
        ("2026_ub_n4", pyphi.iit4_2026, {"mip_search": "UPPER_BOUND"}),
    ]

    results = {}
    errors = []
    for name, preset, extra in cases:
        try:
            with pyphi.config.override(preset, **extra):
                a = pyphi.analyze(sub, st)
                results[name] = {
                    "phi": float(a.phi),
                    "big_phi": float(a.big_phi),
                    "n_distinctions": len(a.distinctions),
                    "n_relations": int(a.ces.relations.num_relations() if callable(getattr(a.ces.relations, "num_relations", None)) else len(a.ces.relations)),
                }
        except Exception as e:
            errors.append({"case": name, "exc": type(e).__name__, "msg": str(e)[:200]}); print("ERR", name, type(e).__name__, str(e)[:200], flush=True)

    # Key parity invariants:
    # 1. CONCRETE == ANALYTICAL relations on big_phi and n_relations
    rel_diff_26 = abs(results["2026_default"]["big_phi"] - results["2026_concrete_rel"]["big_phi"])
    rel_diff_23 = abs(results["2023_default"]["big_phi"] - results["2023_concrete_rel"]["big_phi"])
    # 2. shortcircuit=False == default
    sc_diff_26 = abs(results["2026_default"]["phi"] - results["2026_no_shortcircuit"]["phi"]) + abs(
        results["2026_default"]["big_phi"] - results["2026_no_shortcircuit"]["big_phi"]
    )
    sc_diff_23 = abs(results["2023_default"]["phi"] - results["2023_no_shortcircuit"]["phi"])
    # 3. single_micro_units_with_selfloops_have_phi actually changes 1-unit system with selfloop
    sub1 = pyphi.Substrate(np.array([[0.8, 0.2], [0.2, 0.8]]))
    with pyphi.config.override(pyphi.iit4_2026, single_micro_units_with_selfloops_have_phi=True):
        phi_1_true = float(pyphi.System(sub1, (1,)).sia().phi)
    with pyphi.config.override(pyphi.iit4_2026, single_micro_units_with_selfloops_have_phi=False):
        phi_1_false = float(pyphi.System(sub1, (1,)).sia().phi)

    return {
        "n_cases": len(cases),
        "n_errors": len(errors),
        "errors": errors,
        "rel_diff_26": rel_diff_26,
        "rel_diff_23": rel_diff_23,
        "sc_diff_26": sc_diff_26,
        "sc_diff_23": sc_diff_23,
        "selfloop_1unit": {"true": phi_1_true, "false": phi_1_false, "effective": phi_1_true > 0.0 and phi_1_false == 0.0},
        "results": results,
    }


def ac_factored_parity() -> dict:
    rows = []
    for n in (5, 6, 7):
        rng = np.random.default_rng(3600 + n)
        factors, parents = [], []
        for i in range(n):
            par = sorted({(i - 1) % n, i, (i + 1) % n})
            p_on = np.zeros((2, 2, 2), dtype=np.float64)
            ws = rng.uniform(0.6, 1.2, size=3)
            for idx in np.ndindex((2, 2, 2)):
                logit = -0.35 * float(ws.sum()) + sum(w * (1.0 if b else -0.3) for w, b in zip(ws, idx))
                p_on[idx] = 1.0 / (1.0 + np.exp(-logit))
            factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
            parents.append(par)

        sub_f = pyphi.Substrate.from_factors(factors, parents)
        jt = np.asarray(sub_f.joint_tpm())
        sub_d = pyphi.Substrate(jt)

        before = (1,) * n
        after = tuple(1 if i % 2 == 0 else 0 for i in range(n))
        # Subset of size 4 for n=6,7 to keep full account fast, full n=5 for n=5
        cause_idx = tuple(range(min(n, 4)))
        effect_idx = tuple(range(min(n, 4)))

        t0 = time.perf_counter()
        tr_f = actual.Transition(sub_f, before, after, cause_idx, effect_idx)
        acc_f = actual.account(tr_f)
        dt_f = time.perf_counter() - t0

        t1 = time.perf_counter()
        tr_d = actual.Transition(sub_d, before, after, cause_idx, effect_idx)
        acc_d = actual.account(tr_d)
        dt_d = time.perf_counter() - t1

        # Compare irreducible cause/effect link alphas
        def extract(acc):
            causes = sorted((tuple(l.mechanism), tuple(l.purview), float(l.alpha)) for l in acc.irreducible_causes)
            effects = sorted((tuple(l.mechanism), tuple(l.purview), float(l.alpha)) for l in acc.irreducible_effects)
            return causes, effects

        cf, ef = extract(acc_f)
        cd, ed = extract(acc_d)
        same_struct = len(cf) == len(cd) and len(ef) == len(ed) and all(
            a[:2] == b[:2] for a, b in zip(cf + ef, cd + ed)
        )
        max_alpha_diff = (
            max((abs(a[2] - b[2]) for a, b in zip(cf + ef, cd + ed)), default=0.0)
            if same_struct
            else float("inf")
        )
        rows.append({
            "n": n,
            "n_causes": len(cf),
            "n_effects": len(ef),
            "same_structure": same_struct,
            "max_alpha_diff": max_alpha_diff,
            "t_factored_s": round(dt_f, 4),
            "t_dense_s": round(dt_d, 4),
        })
        print(f"AC n={n}: causes={len(cf)} effects={len(ef)} same={same_struct} max_diff={max_alpha_diff:.2e} (fac={dt_f:.3f}s vs dense={dt_d:.3f}s)", flush=True)
    return {
        "rows": rows,
        "all_exact": all(r["same_structure"] and r["max_alpha_diff"] < 1e-13 for r in rows),
    }


def main() -> None:
    t0 = time.perf_counter()
    om = option_matrix_stress()
    ac = ac_factored_parity()
    out = {
        "study": "pyphi2_pr187_option_matrix_and_ac_factored",
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 2),
        "option_matrix": om,
        "actual_causation_factored": ac,
    }
    p = Path(__file__).parent / "results" / "summary.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(out, indent=2) + "\n")
    print("OPTION_MATRIX errors:", om["n_errors"], "rel_diff:", om["rel_diff_26"], om["rel_diff_23"], "sc_diff:", om["sc_diff_26"], om["sc_diff_23"], "selfloop:", om["selfloop_1unit"])
    print("AC_FACTORED all_exact:", ac["all_exact"], "elapsed_s:", out["elapsed_s"])


if __name__ == "__main__":
    main()
