# Pre-Registered Hypotheses — O06 Follow-Up: Exact Directional-Cut Screen & Zero-Retraining Scaling to n = 6

**Study:** `org_frontier/studies/dircut_exact_screen_n6/`
**Date locked:** 2026-12-17 (committed prior to running any study code)
**Ground-truth oracle:** Exact IIT-4.0 `pyphi.new_big_phi.sia` (PyPhi pinned at `b78d0e342`, Python 3.13.5 with single-file stub `graphillion`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`, `PHI_EPS = 1e-9`).

## Background & Scientific Questions

In Wave 1 (`proxy_cascade_failure_modes`), **1,529 / 1,529** unconstrained Boolean coordination forms across five `n = 4, 5` panels with `max_state_min_dircut_tv == 0.0` had exact IIT-4.0 `Φ = 0`, and that single zero-PyPhi feature alone reached AUC 0.9767 (`n = 4`), 0.9814 (`n = 5`), and 0.9836 (out-of-family).

This follow-up tests two sharp questions:
1. **Necessity / counterexample hunt:** Is `max_state_min_dircut_tv == 0.0 => exact Φ == 0` a universal exact necessary condition across (a) adversarial deterministic Boolean forms (`n = 3, 4, 5`, including strongly connected forms with zero-TV directional cuts and hand-crafted edge cases), (b) stochastic/noisy forms (`ε ∈ {0.01, 0.05}`, comparing Wave 1's deterministic formula against the stochastic-exact total variation `max_state_min_dircut_tv_exact`), and (c) fresh `n = 6` forms?
2. **Zero-retraining scaling to `n = 6`:** How well do `BASE` (10 features) and `BASE + CUT` (18 features) trained on `n = 4` (and `n = 4 + 5`) transfer with zero retraining to fresh exact IIT-4.0 `n = 6` forms, and how much exact PyPhi runtime does pre-screening `max_state_min_dircut_tv == 0.0` save?

## Panels & Instrument Controls

- **C1 (Positive control):** Canonical 3-node conjunctive triad (`A' = B ∧ C`, `B' = A ∧ C`, `C' = A ∧ B`): exact IIT-4.0 `max_phi == 2.000000`, `triadic == 1`, `max_state_min_dircut_tv > 0`.
- **C2 (Negative control):** Canonical 3-node factorized dyad + isolate (`A' = B`, `B' = A`, `C' = C`): exact IIT-4.0 `max_phi == 0.000000`, `triadic == 0`, `max_state_min_dircut_tv == 0.0`.
- **C3 (Formula equivalence control):** On all deterministic forms, `|max_state_min_dircut_tv - max_state_min_dircut_tv_exact| <= 1e-12`.
- **Panel A1 (`adv_det_n345`):** 92 adversarial deterministic Boolean forms: 80 mined strongly connected forms with `max_state_min_dircut_tv == 0.0` (30 at `n = 3`, 30 at `n = 4`, 20 at `n = 5`, seed `202612171`) plus 12 hand-crafted edge cases (absorber SC cycles, parity-locked SC forms, canalizing SC hubs). Every form evaluated across 100% of reachable states (zero early stopping).
- **Panel A2 (`noisy_n34`):** 40 base forms (20 at `n = 3`, 20 at `n = 4`, seed `202612172`: 20 deterministic zero-TV forms [10 SC + 10 non-SC], 10 forms with stochastic-exact `max_state_min_dircut_tv_exact <= 1e-12` across all `2^n` states, and 10 positive triadic controls) × 2 uniform bit-flip noise levels `ε ∈ {0.01, 0.05}` = 80 exact noisy IIT-4.0 evaluations across all `2^n` reachable states.
- **Panel B (`P6_n6_k2`):** 80 fresh unconstrained `n = 6, k = 2` Boolean coordination forms (seed `601`, identical `sample_form` generator to `P1` and `P2`). All `max_state_min_dircut_tv == 0.0` forms evaluated across 100% of reachable states (zero early stopping); `max_state_min_dircut_tv > 0` forms evaluated in descending `state_min_dircut_tv` order with exact binary early stopping on first irreducible state `phi > 1e-9`.
- **Training panels (reconstructed deterministically from `contrib`):** `P1_n4_bench` (`n = 4`, N = 1,000, seed `40`) and `P2_n5_bench` (`n = 5`, N = 500, seed `50`).

## Pre-Registered Hypotheses

- **H1 (Deterministic exact necessity):** Across all deterministic Boolean forms with `max_state_min_dircut_tv == 0.0` in Panel A1 (`adv_det_n345`) and Panel B (`P6_n6_k2`), the exact IIT-4.0 false-negative rate is **0.0%** (0 counterexamples; every screened form has `max_phi <= 1e-9` on every reachable state).
- **H2 (Stochastic necessity & deterministic-formula breakdown):** On Panel A2 (`noisy_n34`, `ε ∈ {0.01, 0.05}`):
  - **H2a:** Wave 1's deterministic `max_state_min_dircut_tv` screens **0 / 80 (0.0%)** noisy forms (never equals `0.0` under `ε > 0`).
  - **H2b:** The stochastic-exact generalization `max_state_min_dircut_tv_exact <= 1e-12` has **0.0% false-negative rate** on noisy IIT-4.0 (`exact Φ <= 1e-9` for every screened noisy form).
  - **H2c:** Adding bit-flip noise `ε ∈ {0.01, 0.05}` to deterministic `max_state_min_dircut_tv == 0.0` forms wakes up `exact Φ > 1e-9` on **>= 1** form (showing the deterministic reachable-state screen is not noise-invariant).
- **H3 (Single-feature scaling to `n = 6`):** On `P6_n6_k2` (N = 80), `max_state_min_dircut_tv` alone achieves **AUC >= 0.950** for exact IIT-4.0 `triadic` classification and screens out **>= 75%** of forms with **0** triadic false negatives.
- **H4 (Zero-retraining `n = 4 -> n = 6` transfer):** Random Forest (`n_estimators = 200, random_state = 42`) trained on `P1 (n = 4)` and evaluated zero-retraining on `P6 (n = 6)`: `BASE + CUT` beats `BASE` by **>= +0.025 AUC** and reduces `cascade@10%` miss rate by **>= 50% relative** (or to **<= 2.5%** absolute).
- **H5 (Zero-retraining `n = 4 + 5 -> n = 6` transfer):** Trained on `P1 + P2 (n = 4 + 5)` and evaluated zero-retraining on `P6 (n = 6)`: `BASE + CUT` achieves **AUC >= 0.960**, **miss rate <= 5.0%**, and **cascade@10% miss <= 2.5%**, outperforming `BASE`.
- **H6 (Exact PyPhi runtime savings at `n = 6`):** Pre-screening out `max_state_min_dircut_tv == 0.0` before calling PyPhi saves **>= 15%** of total exact PyPhi wall-clock time on `P6_n6_k2` and **>= 80%** of strongly-connected reducible-form PyPhi time, with **0** triadic false negatives.
