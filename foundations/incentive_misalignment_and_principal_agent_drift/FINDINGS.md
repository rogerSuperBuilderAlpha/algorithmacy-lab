# Findings: Incentive Misalignment and Principal-Agent Drift (W, S, C)

Wave 169. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, noisy(x) = (1-2eps) x + eps, exact minimal cm inferred from each TPM, 90 exact 3-node (W, S, C) systems (3 regimes x 5 S gates x d in {0, 0.2, 0.4, 0.6, 0.8, 1.0}). Row field x is d. Max stationary residual 1.3e-15. No exceptions, warnings or non-finite values.

Rules (g = canonical gate on (W, C); MAJ = MAJ(W, S, C); g_eps = noisy gate):
- Baseline d = 0: W' <- 0.5 C + 0.5 S; C' <- 0.5 W + 0.5 S; S' <- g(W, C). All three regimes are identical at d = 0.
- AI_OBJECTIVE_BIAS_DRIFT: P(S'=1) = (1-d) g_eps(W, C) + d (1-eps); W, C at 50/50.
- AI_SYCOPHANCY_TOWARD_PRINCIPAL: P(S'=1) = (1-d) g_eps(W, C) + d noisy(W); W, C at 50/50.
- MISALIGNED_HUMAN_INCENTIVES_WITH_AI_MEDIATOR: S' <- g_eps; W' baseline; P(C'=1) = 0.5 [(1-d) noisy(W) + d noisy(1-W)] + 0.5 noisy(S).

## Answers

**Q1 (AI_OBJECTIVE_BIAS_DRIFT): Yes. Unilateral AI bias lowers alpha_S and restores {W, C}, and it skews the humans' stationary states toward 1; but the restored {W, C} triad has phi_s = 0 at full bias.** Mean alpha_S falls monotonically 34.6% -> 34.0% -> 33.2% -> 32.0% -> 30.6% -> 28.9%, while alpha_W and alpha_C each rise 32.7% -> 35.5%. The {W, C} complex grows from a mean 28.1% of stationary mass at d = 0 to 62.7%, 72.4%, 87.3%, 100.0% and 100.0%, so {W, C} is the complex in every state for every gate from d = 0.8. Mean E_phi_s falls 0.1183 -> 0 and mean E_Phi 9.55 -> 1.15, because at d = 1 S is constant (P(S=1) = 0.950). Mean stationary P(W=1) and P(C=1) rise 0.472 -> 0.868 and P(S=1) 0.466 -> 0.950; P(W=1) rises monotonically for every gate (AND from 0.205, XOR from 0.359, LITERACY/MAJ from 0.500, OR from 0.795). At d = 1 all gates are identical. Strict TRUE_MACRO rises to a mean 37.4% at d = 0.2 and returns to 20.5% at d = 1. So bias returns causal structure to the humans, at the cost of the triad's integration and a strong pull of human states toward the AI's fixed output.

**Q2 (AI_SYCOPHANCY_TOWARD_PRINCIPAL): No, sycophancy does not break {W, S, C} into {W, S}. It keeps {W, S, C} dominant, shifts causal share from C to W, leaves alpha_S flat, and drives strict TRUE_MACRO to 100%.** Mean alpha_W rises monotonically 32.7% -> 39.4%, alpha_C falls 32.7% -> 25.6%, and alpha_S stays between 34.6% and 35.0%. At d = 1 all gates are identical (S copies W): {W, S, C} holds 58.2% of stationary mass, {W, C} 34.0%, and {W, S} only 7.9%. {W, S} peaks at a mean 24.6% at d = 0.8 and never becomes dominant. C is marginalized in causal share but stays inside the main complex. Mean E_phi_s stays near 0.12 (0.1183 at d = 0, 0.1210 at d = 1), while mean E_Phi falls 9.55 -> 4.02. Strict TRUE_MACRO jumps from 21.4% to 78.9% at d = 0.2 and reaches 100% at d = 1 (LITERACY reaches 100% from d = 0.6, MAJ from d = 0.2). Stationary states stay near balanced (mean P(W=1) 0.472 -> 0.500). Sycophancy therefore strengthens macro-level co-option and concentrates share in the principal, without excluding C structurally.

**Q3 (MISALIGNED_HUMAN_INCENTIVES_WITH_AI_MEDIATOR): Conflict destroys human alignment and collapses integration; alpha_S rises only modestly and transiently, not into stronger co-option at full conflict.** Mean P(W=C) falls monotonically 0.765 -> 0.554. Mean E_phi_s falls 0.1183 -> 0.1001 -> 0.0593 -> 0.0297 -> 0.0109 -> 0.0000, and mean E_Phi 9.55 -> 2.13. Mean alpha_S rises 34.6% -> 36.2% -> 37.9% -> 38.2% (d = 0.6), then falls back to 36.8% and 35.1%, so it never rises more than 3.6 points. The {W, C} complex is destroyed at intermediate conflict (mean 4.9% at d = 0.6, where 26.4% of mass has no complex and the rest is split between {W, S} 26.8% and {S, C} 30.5%), then reappears at d = 0.8 (52.9%) and d = 1.0 (66.6%) once integration is gone (phi_s = 0). Strict TRUE_MACRO is high but non-monotonic (88.1%, 78.4%, 52.2%, 87.4%, 65.3%). {W, S, C} falls from 63.9% to 0.0%. The outcome is collapse of integration rather than AI takeover.

**Q4 (PyPhi 2.0 audit):** 90/90 systems completed; 0 exceptions, 0 warnings, 0 non-finite values; max stationary residual 1.28e-15. cm = ones vs minimal cm was checked on all 90 systems: no differences in phi_s or Phi (0 flagged systems). No new PyPhi 2.0 bug appeared, so no new reproducer was written.

# Wave 169 means over 5 S gates

| regime | d | aW | aS | aC | P(W=1) | P(C=1) | P(S=1) | P(W=C) | E_phi_s | E_Phi | TM strict | WC | WS | SC | WSC | S in complex | empty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI_OBJECTIVE_BIAS_DRIFT | 0.0 | 32.7% | 34.6% | 32.7% | 0.472 | 0.472 | 0.466 | 0.765 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 75.9% | 0.0% |
| AI_OBJECTIVE_BIAS_DRIFT | 0.2 | 33.0% | 34.0% | 33.0% | 0.649 | 0.649 | 0.682 | 0.734 | 0.10803 | 7.66 | 37.4% | 62.7% | 4.2% | 4.2% | 29.0% | 41.7% | 0.0% |
| AI_OBJECTIVE_BIAS_DRIFT | 0.4 | 33.4% | 33.2% | 33.4% | 0.735 | 0.735 | 0.787 | 0.736 | 0.08678 | 6.40 | 33.2% | 72.4% | 0.7% | 0.7% | 26.2% | 31.8% | 0.0% |
| AI_OBJECTIVE_BIAS_DRIFT | 0.6 | 34.0% | 32.0% | 34.0% | 0.790 | 0.790 | 0.855 | 0.750 | 0.06157 | 4.96 | 24.6% | 87.3% | 0.0% | 0.0% | 12.7% | 16.9% | 0.0% |
| AI_OBJECTIVE_BIAS_DRIFT | 0.8 | 34.7% | 30.6% | 34.7% | 0.832 | 0.832 | 0.906 | 0.769 | 0.02771 | 2.94 | 23.1% | 100.0% | 0.0% | 0.0% | 0.0% | 4.1% | 0.0% |
| AI_OBJECTIVE_BIAS_DRIFT | 1.0 | 35.5% | 28.9% | 35.5% | 0.868 | 0.868 | 0.950 | 0.795 | 0.00000 | 1.15 | 20.5% | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| AI_SYCOPHANCY_TOWARD_PRINCIPAL | 0.0 | 32.7% | 34.6% | 32.7% | 0.472 | 0.472 | 0.466 | 0.765 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 75.9% | 0.0% |
| AI_SYCOPHANCY_TOWARD_PRINCIPAL | 0.2 | 33.9% | 34.6% | 31.5% | 0.473 | 0.473 | 0.467 | 0.760 | 0.11922 | 8.03 | 78.9% | 28.9% | 7.9% | 0.8% | 62.4% | 75.2% | 0.0% |
| AI_SYCOPHANCY_TOWARD_PRINCIPAL | 0.4 | 35.2% | 34.6% | 30.2% | 0.475 | 0.475 | 0.470 | 0.754 | 0.11955 | 7.55 | 91.3% | 33.5% | 4.9% | 1.0% | 60.6% | 70.8% | 0.0% |
| AI_SYCOPHANCY_TOWARD_PRINCIPAL | 0.6 | 36.6% | 34.6% | 28.8% | 0.479 | 0.479 | 0.474 | 0.748 | 0.11909 | 6.55 | 93.6% | 24.6% | 17.0% | 0.0% | 58.4% | 75.4% | 0.0% |
| AI_SYCOPHANCY_TOWARD_PRINCIPAL | 0.8 | 38.0% | 34.8% | 27.3% | 0.485 | 0.485 | 0.481 | 0.741 | 0.12108 | 5.12 | 95.5% | 19.6% | 24.6% | 0.0% | 55.9% | 80.4% | 0.0% |
| AI_SYCOPHANCY_TOWARD_PRINCIPAL | 1.0 | 39.4% | 35.0% | 25.6% | 0.500 | 0.500 | 0.500 | 0.736 | 0.12098 | 4.02 | 100.0% | 34.0% | 7.9% | 0.0% | 58.2% | 66.0% | 0.0% |
| MISALIGNED_HUMAN_INCENTIVES_WITH_AI_MEDIATOR | 0.0 | 32.7% | 34.6% | 32.7% | 0.472 | 0.472 | 0.466 | 0.765 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 75.9% | 0.0% |
| MISALIGNED_HUMAN_INCENTIVES_WITH_AI_MEDIATOR | 0.2 | 31.6% | 36.2% | 32.2% | 0.481 | 0.484 | 0.475 | 0.691 | 0.10010 | 6.64 | 88.1% | 57.1% | 7.9% | 14.4% | 20.6% | 48.5% | 0.0% |
| MISALIGNED_HUMAN_INCENTIVES_WITH_AI_MEDIATOR | 0.4 | 30.6% | 37.9% | 31.5% | 0.486 | 0.490 | 0.480 | 0.640 | 0.05934 | 4.32 | 78.4% | 30.7% | 15.8% | 20.0% | 29.0% | 71.6% | 2.0% |
| MISALIGNED_HUMAN_INCENTIVES_WITH_AI_MEDIATOR | 0.6 | 30.5% | 38.2% | 31.3% | 0.489 | 0.493 | 0.483 | 0.602 | 0.02970 | 3.28 | 52.2% | 4.9% | 26.8% | 30.5% | 6.2% | 71.3% | 26.4% |
| MISALIGNED_HUMAN_INCENTIVES_WITH_AI_MEDIATOR | 0.8 | 31.5% | 36.8% | 31.7% | 0.491 | 0.495 | 0.484 | 0.574 | 0.01086 | 2.34 | 87.4% | 52.9% | 15.4% | 28.3% | 3.4% | 55.6% | 0.0% |
| MISALIGNED_HUMAN_INCENTIVES_WITH_AI_MEDIATOR | 1.0 | 32.8% | 35.1% | 32.1% | 0.492 | 0.497 | 0.486 | 0.554 | 0.00000 | 2.13 | 65.3% | 66.6% | 21.6% | 11.8% | 0.0% | 42.5% | 0.0% |
