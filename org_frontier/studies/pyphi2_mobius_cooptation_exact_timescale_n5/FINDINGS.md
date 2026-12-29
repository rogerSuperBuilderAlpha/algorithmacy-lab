# Study 37 Findings: Exact Multi-Step Timescale Emergence on 5-Unit Mobius Cooptation Rings (n=5)

## Execution Summary
- **Evaluations:** 72 full `pyphi.analyze()` calls (3 regimes x 3 timescales `t=1..3` x 4 states x 2 formalisms `IIT_4_0_2026`, `IIT_4_0_2023`), with exact rational (`fractions.Fraction`) multi-step matrix powers and exact marginalization before `float64` conversion.
- **Runtime & Memory:** PR #185 (`20f48af6b`) completed in `41.64 s` (peak `15.93 MB`); `main` (`bffcf18ea`) completed in `80.84 s` (peak `39.02 MB`). PR #185 is **1.94x faster** with **2.45x lower peak memory**.
- **Differential Comparison (`main` vs PR #185):** 70/72 cells matched identically. The 2 differences both occur on `reason_parity_ring` at `t=3`, state `(1,0,1,0,0)` (`IIT_4_0_2026`: PR #185 `0.749293` vs `main` `0.305501`; `IIT_4_0_2023`: PR #185 `0.763752` vs `main` `0.305501`), where `main` misses the 5-part cut (`20` severed connections, tied `normalized_phi = 0.038188` under 2023 and strictly lower `0.037465` under 2026 due to intrinsic-information capping at `0.749293`), confirming a `main` search/tie-break bug already fixed in PR #185.

## Mean `phi_s` by Regime and Timescale (PR #185)
| Formalism | Regime | t=1 | t=2 | t=3 |
| --- | --- | ---: | ---: | ---: |
| IIT_4_0_2026 | `reason_parity_ring` | 0.223168 | 0.274566 | 0.374646 |
| IIT_4_0_2026 | `cooptive_asymmetric_ring` | 0.000000 | 0.000000 | 0.000000 |
| IIT_4_0_2026 | `threat_conjunctive_ring` | 0.007796 | 0.002533 | 0.000779 |
| IIT_4_0_2023 | `reason_parity_ring` | 0.437505 | 0.274566 | 0.381876 |
| IIT_4_0_2023 | `cooptive_asymmetric_ring` | 0.000000 | 0.000000 | 0.000000 |
| IIT_4_0_2023 | `threat_conjunctive_ring` | 0.641151 | 0.325793 | 0.596502 |

## Hypothesis Verdicts
- **H1 (Confirmed):** Under `IIT_4_0_2026`, `reason_parity_ring` maintains positive integration and actually *rises* monotonically across timescales (`0.223 -> 0.275 -> 0.375`), while `threat_conjunctive_ring` is suppressed **28.6x** at `t=1` (`0.007796`) and decays further at `t=2, 3` (`0.002533 -> 0.000779`).
- **H2 (Refuted):** `cooptive_asymmetric_ring` collapses to `phi_s = 0.0` at all timescales (`t=1, 2, 3`) under both formalisms rather than sitting between `reason_parity_ring` and `threat_conjunctive_ring`. Mixing XOR and AND gates asymmetrically creates a zero-loss cut.
- **H3 (Partially Confirmed):** Exact rational multi-step construction eliminates all PW-14 phantom distinctions on `reason_parity_ring` and `threat_conjunctive_ring` across `t=1, 2, 3` (`0` distinctions with `phi < 1e-12`), whereas float64 `dense_time + state_by_state2state_by_unit` on `reason_parity_ring t=2` creates 5 phantom distinctions inflating `n_dist` `16 -> 21` and `n_rel` `28,863 -> 141,503` (4.9x). On `cooptive_asymmetric_ring` at `t=3`, state `(1,1,1,1,1)`, 4 distinctions with `phi = 3.79e-18` still appear even after exact rational marginalization (rounded to float64).
