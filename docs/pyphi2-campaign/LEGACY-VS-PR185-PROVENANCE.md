# Archived Lab Reproduction Provenance: Legacy `feature/iit-4.0` vs PR #185

- **Legacy pin:** `wmayner/pyphi` `feature/iit-4.0` (`b78d0e342`) + `third_party/pyphi_iit4_mv`
- **PR #185 target:** `wmayner/pyphi` `review/package-2.0` (`20f48af6b`)
- **Models tested:** All 7 binary models in `org_frontier.classifier.validate` / `forms.FORMS` across all 8 states (56 state evaluations) plus the 2 ternary controls in `third_party/pyphi_iit4_mv/smoke_m2.py` (`ternary_swap` and `independent_sticky` at `(1, 2)`).

## Quantitative Comparison
1. **Under `IIT_4_0_2023`:** **0 differences across all 58 evaluations** (56 binary + 2 ternary, exact to machine precision):
   - `ats_triad_mediator` at `(1,1,1)`: `2.0` vs `2.0`
   - `gig_false_dyad` at `(1,1,1)`: `2.0` vs `2.0`
   - `irreducible_control` max `phi_s`: `0.8300749985576875` vs `0.8300749985576875`
   - `ternary_swap` at `(1,2)`: `3.169925001442312` (`2 * log2(3)`) vs `3.169925001442312` (passed via `Substrate(marginals=..., alphabet=(3, 3))`; 2D state-by-state TPMs in `Substrate(tpm=...)` are binary-only by design in PR #185).
   - `independent_sticky` at `(1,2)`: `0.0` vs `0.0`.
2. **Under `IIT_4_0_2026` (PyPhi 2.0 default):** All 7 deterministic non-zero binary states and `ternary_swap` drop to `phi_s = 0.0`.
   - **Root cause (verified via `sia.explain()`):** `Intrinsic-information requirement binds: differentiation (CAUSE, EFFECT)`. Under IIT 4.0 (2026), purely deterministic transitions (`p in {0, 1}`) fail the differentiation requirement, yielding `phi_s = 0.0` even when `cause.phi > 0` and `effect.phi > 0`.
   - **Implication for `algorithmacy-lab`:** Archived deterministic reproduction in `requirements.txt` must remain pinned to legacy `feature/iit-4.0` (or specify `formalism='IIT_4_0_2023'` if ported to PyPhi 2.0), while new `IIT_4_0_2026` studies should use stochastic TPMs (`0 < eps < 0.5`).
