# Study 38 Findings: Platform Capture Phase Transition in a 7-Unit Triadic System (n=7)

## Execution Summary
- **Evaluations:** 80 SIA calls (5 capture levels `alpha in (0.0, 0.25, 0.50, 0.75, 1.0)` x 8 states x 2 formalisms `IIT_4_0_2026`, `IIT_4_0_2023`) + 5 unit-permutation invariance checks at `eps = 0.08`.
- **Runtime & Memory:** PR #185 (`20f48af6b`) completed in `112.24 s` (peak `17.73 MB`), `0/5` invariance failures. `main` (`bffcf18ea`) run still executing in background (shell 989273, >740 s vs PR #185's 112.24 s, >6.6x slower).

## Mean `phi_s` by Capture Intensity `alpha` (PR #185)
| Formalism | alpha=0.00 | alpha=0.25 | alpha=0.50 | alpha=0.75 | alpha=1.00 |
| --- | ---: | ---: | ---: | ---: | ---: |
| IIT_4_0_2026 | 0.526287 | 0.355108 | 0.054287 | 0.011649 | 0.000000 |
| IIT_4_0_2023 | 0.680930 | 0.355108 | 0.054287 | 0.011649 | 0.000000 |

## Hypothesis Verdicts
- **H1 (Confirmed):** Under `IIT_4_0_2026`, mean `phi_s` declines monotonically from `0.526287` (`alpha=0.00`) to `0.000000` (`alpha=1.00`).
- **H2 (Confirmed):** By `alpha = 0.50`, mean `phi_s` drops **89.7%** (`0.526287 -> 0.054287`), well beyond the 50% threshold.
- **H3 (Confirmed):** At `alpha = 1.00`, whole-system `phi_s` collapses completely to `0.000000` (`< 0.05`), whereas `alpha = 0.00` maintains `0.526287` (`> 0.20`).
