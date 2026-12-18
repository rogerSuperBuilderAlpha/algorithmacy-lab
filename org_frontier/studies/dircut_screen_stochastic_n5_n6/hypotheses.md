# Pre-Registered Hypotheses — Stochastic Directional-Cut Screen & Partition Pre-Ordering (n = 4, 5, 6)

**Study:** `org_frontier/studies/dircut_screen_stochastic_n5_n6/`
**Follow-up to:** PR #1575 (`dircut_exact_screen_n6`, which established 0/1,683 deterministic FNs across `n = 3..6`, 0/44 stochastic FNs at `tv_exact <= 1e-12`, and 19.3x [`n = 4`] to 113.0x [`n = 5`] speedup from ascending-TV partition pre-ordering on deterministic TPMs).
**Date locked:** 2026-12-17 (committed prior to writing or running any study code)
**Ground-truth oracle:** Exact IIT-4.0 `pyphi.new_big_phi.sia` (PyPhi pinned at `b78d0e342`, Python 3.13.5 with single-file stub `graphillion`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`, `PHI_EPS = 1e-9`).

---

## Scientific Questions

1. **Joint distribution on continuous/stochastic TPMs (`n = 4, 5, 6`):** How does exact directional-cut total variation `min_dircut_tv` (`tv_exact`, computed via exact product-Bernoulli TV) relate to exact IIT-4.0 `whole_phi` (`sia.phi`) across three distinct stochastic families—noisy Boolean coordination forms, logistic/soft-threshold coordination forms, and weak-coupling perturbations of reducible forms—spanning `ε ∈ {1e-3, 1e-2, 0.05, 0.10, 0.20}`?
2. **Upper bound & calibrated safe screening threshold `τ(ε)`:** When `min_dircut_tv > 0` on noisy TPMs, does `min_dircut_tv` yield a tight empirical linear-in-`n` upper bound on exact `Φ_4` and a calibrated safe screening threshold `τ(ε)` (0% FN with strong ROC-AUC) for meaningful integration?
3. **Ascending-TV partition pre-ordering on noisy TPMs & negative-`Φ` short-circuiting:** Inside `pyphi.new_big_phi.sia`, does pre-ordering `SET_UNI/BI` partitions by ascending `dircut_tv_exact` still deliver wall-clock speedup on noisy `n = 4` and `n = 5` TPMs, or only on reducible / weakly-coupled (`Φ <= 0`) states? Does it preserve exact `Φ` on all strictly positive states, and how does it interact with PyPhi's `MapReduce(..., shortcircuit_func=utils.is_falsy)` on negative-`Φ` states?

---

## Experimental Panels & Stochastic Families

Three stochastic TPM families are evaluated at each system size `n ∈ {4, 5, 6}`, across noise / coupling levels `ε ∈ {1e-3, 1e-2, 0.05, 0.10, 0.20}`:

1. **`noisy_bool` (Noisy Boolean coordination forms):** Unconstrained `k = 2` Boolean coordination forms (`sample_form`) with uniform bit-flip noise `ε`: `P(X_j' = 1 | s) = (1 - ε) f_j(s) + ε (1 - f_j(s))`, stratified to include both deterministic-positive and deterministic-reducible base forms.
2. **`logistic` (Logistic / soft-threshold coordination forms):** Continuous-weight coordination networks `P(X_j' = 1 | s) = σ(β (∑_i W_{ij} (2 s_i - 1) + b_j))` with sparse signed weights (`k = 2` or `k = 3`) and inverse temperature `β = log((1 - ε) / ε)` (so single-input effective flip rate matches `ε`), stratified across strongly connected and weakly coupled topologies.
3. **`weak_coupling` (Weak-coupling perturbations of reducible forms):** Strictly factorized two-module base TPMs (`TPM_red`, `min_dircut_tv == 0` identically) perturbed by cross-module coupling `ε`: `TPM_ε = (1 - ε) TPM_red + ε TPM_coupled`.

**Panel Sizes & State Coverage:**
- **Panel S4 (`n = 4`):** 120 stochastic forms (40 per family × 5 `ε` levels, 8 forms per `(family, ε)`, seed `202612174`). **100% exhaustive** across all `2^4 = 16` states (**1,920** exact state evaluations).
- **Panel S5 (`n = 5`):** 60 stochastic forms (20 per family × 5 `ε` levels, 4 forms per `(family, ε)`, seed `202612175`). **100% exhaustive** across all `2^5 = 32` states (**1,920** exact state evaluations).
- **Panel S6 (`n = 6`):** 30 stochastic forms (10 per family × 5 `ε` levels, 2 forms per `(family, ε)`, seed `202612176`). **16 stratified states per form** (top-8, middle-4, bottom-4 by exact `state_min_dircut_tv`; **480** exact `n = 6` state evaluations).
- **Benchmark Panel B45 (Partition pre-ordering inside `new_big_phi.sia`):** Paired default-order vs ascending-TV-order `sia` wall-clock and partition-count benchmark on 320 stochastic states at `n = 4` (20 forms × 16 states) and 320 stochastic states at `n = 5` (10 forms × 32 states), stratified across all three families and `ε` levels, plus targeted negative-`Φ` probes.

---

## Instrument Controls

- **C1 (Positive control):** Canonical 3-node conjunctive triad (`A' = B ∧ C, B' = A ∧ C, C' = A ∧ B`): at `ε = 0`, `max_phi == 2.000000`, `max_state_min_dircut_tv == 0.750000`; at `ε = 0.05`, `max_phi > 1.0` and `max_state_min_dircut_tv > 0.5`.
- **C2 (Negative stochastic control):** Strictly factorized 4-node dyad-pair (`(0 ↔ 1)` + `(2 ↔ 3)`, zero cross-edges) under `ε = 0.10` bit-flip noise: `max_state_min_dircut_tv <= 1e-12` and `max_phi <= 1e-9` across all 16 states.
- **C3 (Positive-state order-invariance control):** Across all benchmarked states in Panel B45 where default `sia.phi > 1e-9`, ascending-TV partition pre-ordering produces `|phi_ordered - phi_default| <= 1e-9` (0 mismatches).

---

## Pre-Registered Hypotheses

- **H1 (Zero-TV exact necessity on stochastic `n = 4, 5, 6` TPMs):** Across all 4,320 exact stochastic `(form, state)` evaluations in Panels S4, S5, and S6, every state with `state_min_dircut_tv <= 1e-12` has exact IIT-4.0 `state_phi <= 1e-9` (**0.0% false-negative rate**, 0 counterexamples).
- **H2 (Linear-in-`n` empirical upper bound & monotone correlation):** Across all 4,320 stochastic `(form, state)` evaluations in Panels S4, S5, and S6, positive `state_phi` satisfies a finite linear-in-`n` envelope `state_phi <= C * n * state_min_dircut_tv` with `C <= 1.5`, and Spearman rank correlation `ρ(state_min_dircut_tv, state_phi) >= 0.70` holds at each system size `n = 4, 5, 6`.
- **H3 (Strong ROC-AUC & safe screening threshold `τ_safe` for meaningful integration `Φ_4 > 0.05`):** Restricting to stochastic states with `state_min_dircut_tv > 1e-12`, `state_min_dircut_tv` achieves ROC-AUC `>= 0.85` at each of `n = 4, 5, 6` for separating meaningful integration (`state_phi > 0.05` bits) from weak/reducible states (`state_phi <= 0.05`), and a leave-one-family-out calibrated 0%-FN threshold `τ_safe` screens out `>= 30%` of `state_phi <= 0.05` states while maintaining `<= 1.0%` out-of-family FN rate.
- **H4 (Weak-coupling `O(ε)` scaling without large spurious `Φ_4`):** On `weak_coupling` forms (`ε ∈ {1e-3, 1e-2, 0.05, 0.10, 0.20}`), `max_state_min_dircut_tv` increases monotonically with `ε` (Spearman `ρ >= 0.90`), while exact `max_phi < 0.05` bits on `>= 90%` of forms with `ε <= 1e-2`.
- **H5 (Ascending-TV partition pre-ordering speeds up stochastic `Φ <= 0` states but not strictly positive states):** In Panel B45, ascending-TV partition pre-ordering inside `new_big_phi.sia` achieves `>= 2.0x` median wall-clock speedup on reducible/weakly-coupled stochastic states (`state_phi <= 1e-9`) at `n = 5`, while yielding `< 1.1x` median speedup on strictly positive states (`state_phi > 1e-9`), with 0 mismatches on strictly positive states (Control C3).
- **H6 (Negative-`Φ` short-circuiting breaks partition-order invariance in PyPhi `new_big_phi.sia`):** Across stochastic `n = 4, 5` states in Panel B45 where either default or reordered `sia.phi < -1e-9`, ascending-TV partition pre-ordering changes the returned `sia.phi` value (`|phi_ordered - phi_default| > 1e-9`) on `>= 20%` of negative-`Φ` states, empirically quantifying the order-dependence bug in `MapReduce(..., shortcircuit_func=utils.is_falsy)`.
