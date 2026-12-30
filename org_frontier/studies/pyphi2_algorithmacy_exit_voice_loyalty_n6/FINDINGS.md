# Study 36 Findings: Exit, Voice, and Loyalty Under Triadic Algorithmic Mediation (n=6)

## Execution Summary
- **Evaluations:** 192 SIA calls (4 regimes x 3 noise levels `0.04, 0.08, 0.14` x 8 states x 2 formalisms `IIT_4_0_2026`, `IIT_4_0_2023`) + 2 `Substrate.maximal_complex()` checks + 8 unit-permutation invariance checks.
- **Runtime & Memory:** PR #185 (`20f48af6b`) completed in `57.93 s` (peak `11.01 MB`); `main` (`bffcf18ea`) completed in `178.35 s` (peak `50.39 MB`). PR #185 is **3.08x faster** with **4.58x lower peak memory**.
- **Differential & Invariance:** 190/192 SIA calls matched identically; 0/8 invariance failures on both PR #185 and `main`; 2/2 `maximal_complex` checks matched identically. The 2 SIA differences both occur on `voice_deliberative` at `eps = 0.08`, state `(1,0,0,0,0,0)` (`IIT_4_0_2023`: PR #185 `1.004733` = exact `1.5x` `main` `0.669822`; `IIT_4_0_2026`: PR #185 `0.721765` vs `main` `0.669822`), another instance of `main`'s `normalized_phi` partition tie-break bug fixed in PR #185.

## Mean `phi_s` by Regime and Noise (PR #185)
| Formalism | Regime | eps=0.04 | eps=0.08 | eps=0.14 |
| --- | --- | ---: | ---: | ---: |
| IIT_4_0_2026 | `voice_deliberative` | 0.132511 | 0.270662 | 0.259315 |
| IIT_4_0_2026 | `loyalty_compliant` | 0.000000 | 0.000000 | 0.000000 |
| IIT_4_0_2026 | `exit_fragmented` | 0.000000 | 0.000000 | 0.000000 |
| IIT_4_0_2026 | `exit_threat_voice` | 0.088341 | 0.162484 | 0.119590 |
| IIT_4_0_2023 | `voice_deliberative` | 0.465928 | 0.376775 | 0.259315 |
| IIT_4_0_2023 | `loyalty_compliant` | 0.000000 | 0.000000 | 0.000000 |
| IIT_4_0_2023 | `exit_fragmented` | 0.000000 | 0.000000 | 0.000000 |
| IIT_4_0_2023 | `exit_threat_voice` | 0.194701 | 0.162484 | 0.119590 |

## Hypothesis Verdicts
- **H1 (Confirmed):** `voice_deliberative` beats `loyalty_compliant` (`0.000000`) at all three noise levels under `IIT_4_0_2026`.
- **H2 (Confirmed):** `exit_fragmented` has whole-system `phi_s = 0.0` on all 48 evaluations, and `maximal_complex` shifts to proper subsets: `[0, 1, 4, 5]` (`phi_s = 0.433276`) on `(0,0,0,0,0,0)` and `[2, 3]` (`phi_s = 0.240588`) on `(1,0,1,0,1,0)`.
- **H3 (Confirmed):** At `eps = 0.08` under `IIT_4_0_2026`, `exit_threat_voice` (`0.162484`) strictly exceeds `loyalty_compliant` (`0.000000`).
