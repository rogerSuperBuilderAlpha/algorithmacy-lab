# Findings: Constitutional Rate Limits and Cooldown Windows (W, S, C)

Wave 179. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, noisy(x) = (1-2eps) x + eps applied to the blended target, exact minimal cm inferred from each TPM. 90 exact 3-node (W, S, C) systems: 3 regimes x 5 S gates (LITERACY, MAJORITY, XOR, OR, AND) x r in {0, 0.2, 0.4, 0.6, 0.8, 1.0}. Row field x is r. Max stationary residual 1.6e-15. No exceptions, warnings or non-finite values.

Baseline r = 0: W' <- 0.5 C + 0.5 S; C' <- 0.5 W + 0.5 S; S' <- g(W, C). MAJORITY = MAJ(W, S, C); LITERACY = 0.5 W + 0.5 C. All regimes are identical at r = 0.
- AI_OUTPUT_RATE_LIMIT: S' target = (1-r) g + r S; W, C normal.
- HUMAN_DELIBERATION_COOLDOWN: W' target = (1-r)(0.5 C + 0.5 S) + r W; C' likewise with r C; S normal.
- SYNCHRONIZED_COOLING_PERIOD: all three retain their own previous state with weight r.

Complex mass counts states in which a set is one of the complexes; several complexes can coexist in one state (for example singleton {S} alongside {W, C}), so masses can sum to more than 100%.

## Findings

**AI_OUTPUT_RATE_LIMIT: rate-limiting S does not reduce alpha_S; it raises it, and locks S into a singleton {S} that coexists with {W, C}.** Mean alpha_S rises monotonically 34.6% -> 37.3% -> 39.9% -> 42.4% -> 45.2% -> 48.5%, while alpha_H falls 65.4% -> 51.5%. Mean singleton {S} mass jumps from 4.0% to 70.4% at r = 0.2 and reaches 100% from r = 0.8. At the same time mean {W, C} rises 28.1% -> 70.4% -> 72.4% -> 92.9% -> 100.0% -> 100.0%, and {W, S, C} falls 63.9% -> 0.0%. So the triad splits into a self-holding S and a human pair that both still copy S; S dominates causal share. At r = 1 all gates are identical, phi_s = 0, P(W=C) = 0.800, and strict TRUE_MACRO is 20.0%.

**HUMAN_DELIBERATION_COOLDOWN: slowing humans raises alpha_H and keeps {W, C} present at intermediate cooldown, but full cooldown fragments the humans into singletons {W} and {C}.** Mean alpha_H rises monotonically 65.4% -> 68.5% -> 71.2% -> 73.5% -> 76.6% -> 80.3%, and alpha_S falls 34.6% -> 19.7%. Mean {W, C} is 51.8%, 41.3%, 50.2% and 61.6% for r = 0.2 to 0.8 (XOR dips to 7.2% at r = 0.6), while {W, S, C} falls 63.9% -> 0.0%. Human singletons grow: mean {W} and {C} are 17.5%, 30.0%, 33.8%, 38.4% and then 100% at r = 1. At r = 1 {W, C} is 0.0%, P(W=C) = 0.500 and phi_s = 0. Mean P(W=C) peaks at 0.787 (r = 0.4). A moderate cooldown therefore shifts share to humans, but a full freeze breaks the human pair apart.

**SYNCHRONIZED_COOLING_PERIOD: uniform slowdown does not preserve {W, S, C}; it melts the triad into singletons, mostly {S} first.** Mean {W, S, C} drops from 63.9% to 27.6% at r = 0.2 and is 11.3% at r = 0.8. Singleton {S} rises 4.0% -> 64.0% -> 66.2% -> 70.6% -> 88.7% -> 100%, and {W}, {C} rise from 0% to 45.8% at r = 0.8 and 100% at r = 1. At r = 1 all three nodes are singleton complexes in 100% of states, for every gate. Shares stay near equal: mean alpha_S moves only 34.6% -> 33.3%, alpha_H 65.4% -> 66.7%. Mean P(W=C) ends at 0.500 and phi_s at 0.

**PyPhi 2.0 audit:** 90/90 systems completed; 0 exceptions, 0 warnings, 0 non-finite values; max stationary residual 1.55e-15. cm = ones vs minimal cm on all 90 systems: no differences in phi_s or Phi (0 flagged systems). No new PyPhi 2.0 bug appeared, so no new reproducer was written.

# Wave 179 means over 5 S gates

| regime | r | aW | aS | aC | aH | P(W=C) | E_phi_s | E_Phi | TM strict | W | S | C | WC | WS | SC | WSC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI_OUTPUT_RATE_LIMIT | 0.0 | 32.7% | 34.6% | 32.7% | 65.4% | 0.765 | 0.11828 | 9.55 | 21.4% | 0.0% | 4.0% | 0.0% | 28.1% | 4.0% | 4.0% | 63.9% |
| AI_OUTPUT_RATE_LIMIT | 0.2 | 31.4% | 37.3% | 31.4% | 62.7% | 0.771 | 0.10681 | 10.95 | 26.1% | 0.0% | 70.4% | 0.0% | 70.4% | 2.2% | 2.2% | 25.3% |
| AI_OUTPUT_RATE_LIMIT | 0.4 | 30.0% | 39.9% | 30.0% | 60.1% | 0.776 | 0.09720 | 14.04 | 20.5% | 0.0% | 72.4% | 0.0% | 72.4% | 0.0% | 0.0% | 27.6% |
| AI_OUTPUT_RATE_LIMIT | 0.6 | 28.8% | 42.4% | 28.8% | 57.6% | 0.782 | 0.07148 | 16.01 | 17.5% | 0.0% | 92.9% | 0.0% | 92.9% | 0.0% | 0.0% | 7.1% |
| AI_OUTPUT_RATE_LIMIT | 0.8 | 27.4% | 45.2% | 27.4% | 54.8% | 0.789 | 0.03581 | 15.12 | 21.1% | 0.0% | 100.0% | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% |
| AI_OUTPUT_RATE_LIMIT | 1.0 | 25.8% | 48.5% | 25.8% | 51.5% | 0.800 | 0.00000 | 11.25 | 20.0% | 0.0% | 100.0% | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% |
| HUMAN_DELIBERATION_COOLDOWN | 0.0 | 32.7% | 34.6% | 32.7% | 65.4% | 0.765 | 0.11828 | 9.55 | 21.4% | 0.0% | 4.0% | 0.0% | 28.1% | 4.0% | 4.0% | 63.9% |
| HUMAN_DELIBERATION_COOLDOWN | 0.2 | 34.2% | 31.5% | 34.2% | 68.5% | 0.783 | 0.10507 | 13.95 | 34.9% | 17.5% | 3.8% | 17.5% | 51.8% | 4.2% | 4.2% | 26.4% |
| HUMAN_DELIBERATION_COOLDOWN | 0.4 | 35.6% | 28.8% | 35.6% | 71.2% | 0.787 | 0.09339 | 14.68 | 18.2% | 30.0% | 3.8% | 30.0% | 41.3% | 0.0% | 0.0% | 28.8% |
| HUMAN_DELIBERATION_COOLDOWN | 0.6 | 36.7% | 26.5% | 36.7% | 73.5% | 0.773 | 0.06447 | 10.39 | 66.2% | 33.8% | 4.1% | 33.8% | 50.2% | 0.0% | 0.0% | 16.0% |
| HUMAN_DELIBERATION_COOLDOWN | 0.8 | 38.3% | 23.4% | 38.3% | 76.6% | 0.724 | 0.02959 | 6.03 | 61.6% | 38.4% | 5.2% | 38.4% | 61.6% | 0.0% | 0.0% | 0.0% |
| HUMAN_DELIBERATION_COOLDOWN | 1.0 | 40.1% | 19.7% | 40.1% | 80.3% | 0.500 | 0.00000 | 3.62 | 0.0% | 100.0% | 10.0% | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| SYNCHRONIZED_COOLING_PERIOD | 0.0 | 32.7% | 34.6% | 32.7% | 65.4% | 0.765 | 0.11828 | 9.55 | 21.4% | 0.0% | 4.0% | 0.0% | 28.1% | 4.0% | 4.0% | 63.9% |
| SYNCHRONIZED_COOLING_PERIOD | 0.2 | 32.9% | 34.2% | 32.9% | 65.8% | 0.785 | 0.10771 | 14.36 | 22.6% | 17.3% | 64.0% | 17.3% | 50.9% | 4.2% | 4.2% | 27.6% |
| SYNCHRONIZED_COOLING_PERIOD | 0.4 | 33.1% | 33.8% | 33.1% | 66.2% | 0.785 | 0.09707 | 18.11 | 12.6% | 22.7% | 66.2% | 22.7% | 45.6% | 2.1% | 2.1% | 29.6% |
| SYNCHRONIZED_COOLING_PERIOD | 0.6 | 33.1% | 33.9% | 33.1% | 66.1% | 0.764 | 0.06713 | 7.86 | 47.9% | 36.6% | 70.6% | 36.6% | 34.0% | 0.0% | 0.0% | 29.4% |
| SYNCHRONIZED_COOLING_PERIOD | 0.8 | 33.2% | 33.7% | 33.2% | 66.3% | 0.704 | 0.03305 | 6.14 | 42.9% | 45.8% | 88.7% | 45.8% | 42.9% | 0.0% | 0.0% | 11.3% |
| SYNCHRONIZED_COOLING_PERIOD | 1.0 | 33.3% | 33.3% | 33.3% | 66.7% | 0.500 | 0.00000 | 5.28 | 0.0% | 100.0% | 100.0% | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% |
