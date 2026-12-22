# Findings: Human Exit Rights and Opt-Out Thresholds in Triads (W, S, C)

Wave 178. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, noisy(x) = (1-2eps) x + eps, exact minimal cm inferred from each TPM. 90 exact 3-node (W, S, C) systems: 3 opt-out regimes x 5 S gates (LITERACY, MAJORITY, XOR, OR, AND) x u in {0, 0.2, 0.4, 0.6, 0.8, 1.0}. Row field x is u. Max stationary residual 2.1e-15. No exceptions, warnings or non-finite values. No state has an empty complex in any system.

Baseline u = 0: W' <- 0.5 C + 0.5 S; C' <- 0.5 W + 0.5 S; S' <- g(W, C). MAJORITY = MAJ(W, S, C); LITERACY = 0.5 W + 0.5 C. Mixtures are of noisy channel values. All regimes are identical at u = 0.
- UNILATERAL_HUMAN_OPT_OUT: W' weights w_C = 0.5 + 0.5u, w_S = 0.5 - 0.5u; C' stays 0.5 W + 0.5 S.
- BILATERAL_SYMMETRIC_EXIT: both W', C' use w_peer = 0.5 + 0.5u, w_S = 0.5 - 0.5u.
- CONDITIONAL_DISAGREEMENT_EXIT: both use those weights only when W == C and S != W; otherwise 0.5/0.5.

## Findings

**UNILATERAL_HUMAN_OPT_OUT: one human opting out does not rescue {W, C}; {W, S, C} stays dominant, and the human who stays (C) gains the most share.** Mean {W, C} complex mass goes 28.1% -> 29.0% -> 34.5% -> 35.9% -> 38.5% -> 24.1%, while {W, S, C} stays between 58.7% and 64.0% (64.0% at u = 1). For LITERACY, MAJORITY, OR and AND, {W, C} never exceeds {W, S, C}; XOR starts with {W, C} already ahead (45.3% vs 39.3%) and ends at 39.7% vs 38.6%. {S, C} is small (mean 11.9% at u = 1, LITERACY 34.0%), so S does not concentrate onto C structurally. In causal share, mean alpha_C rises 32.7% -> 38.0%, alpha_W 32.7% -> 34.6%, and alpha_S falls 34.6% -> 27.4%; alpha_H rises 65.4% -> 72.6%. Mean P(W=C) falls 0.765 -> 0.673. Strict TRUE_MACRO reaches 100% at u = 0.8 and 1.0, so one-sided exit leaves a co-opted macro triad.

**BILATERAL_SYMMETRIC_EXIT: {W, C} overtakes {W, S, C} at u* = 0.6 for LITERACY, MAJORITY, OR and AND; XOR already has {W, C} ahead at u = 0. The un-consulted observer S keeps a mean alpha_S of 19.7% at u = 1.** Mean {W, C} goes 28.1% -> 37.8% -> 40.5% -> 90.2% -> 100.0% -> 100.0%, and {W, S, C} 63.9% -> 62.2% -> 59.5% -> 9.8% -> 0.0% -> 0.0%. Mean alpha_S falls 34.6% -> 31.8% -> 28.8% -> 25.7% -> 22.5% -> 19.7%; at u = 1 it is LITERACY 14.8%, OR/AND 15.8%, XOR 24.8%, MAJORITY 27.2%, because S still observes (W, C) and, for MAJORITY, reads its own state. Mean alpha_H rises 65.4% -> 80.3%. The cost: mean P(W=C) falls 0.765 -> 0.500, phi_s falls to 0 at u = 1, and strict TRUE_MACRO falls to 0%. Full bilateral exit gives the humans the complex but loses alignment and integration.

**CONDITIONAL_DISAGREEMENT_EXIT: targeted exit reaches the same {W, C} dominance (u* = 0.6, 100% at u >= 0.8) and raises alignment, but gives humans less causal share than blanket bilateral exit.** Mean {W, C} goes 28.1% -> 31.8% -> 33.4% -> 87.6% -> 100.0% -> 100.0%. Mean P(W=C) rises monotonically 0.765 -> 0.772 -> 0.782 -> 0.796 -> 0.814 -> 0.840, against the fall to 0.500 under bilateral exit. But at u = 1 mean alpha_H is 74.6% (bilateral 80.3%) and alpha_S is 25.4% (bilateral 19.7%). phi_s also falls to 0 at u = 1. So targeted exit is better for P(W=C) and equal for {W, C}, but worse for alpha_H.

**PyPhi 2.0 audit:** 90/90 systems completed; 0 exceptions, 0 warnings, 0 non-finite values; max stationary residual 2.07e-15. cm = ones vs minimal cm on all 90 systems: phi_s identical everywhere; Phi differs in 2 systems, CONDITIONAL_DISAGREEMENT_EXIT XOR u = 0.2 (0.49) and u = 0.4 (0.58). This is the known cm over-specification sensitivity already reproduced in repros/repro_wave107_cm_overspecification_changes_phi.py, so no new reproducer was written.

# Wave 178 means over 5 S gates

| regime | u | aW | aS | aC | aH | P(W=C) | E_phi_s | E_Phi | TM strict | WC | WS | SC | WSC | S alone |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNILATERAL_HUMAN_OPT_OUT | 0.0 | 32.7% | 34.6% | 32.7% | 65.4% | 0.765 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 4.0% |
| UNILATERAL_HUMAN_OPT_OUT | 0.2 | 32.9% | 33.3% | 33.7% | 66.7% | 0.752 | 0.11805 | 8.79 | 84.9% | 29.0% | 0.0% | 7.9% | 63.1% | 4.3% |
| UNILATERAL_HUMAN_OPT_OUT | 0.4 | 33.2% | 32.0% | 34.8% | 68.0% | 0.736 | 0.12046 | 8.04 | 97.5% | 34.5% | 0.0% | 3.6% | 61.9% | 4.5% |
| UNILATERAL_HUMAN_OPT_OUT | 0.6 | 33.6% | 30.6% | 35.8% | 69.4% | 0.718 | 0.12252 | 7.08 | 95.7% | 35.9% | 0.0% | 3.7% | 60.5% | 4.8% |
| UNILATERAL_HUMAN_OPT_OUT | 0.8 | 34.0% | 29.0% | 36.9% | 71.0% | 0.697 | 0.12418 | 5.77 | 100.0% | 38.5% | 0.0% | 2.8% | 58.7% | 5.2% |
| UNILATERAL_HUMAN_OPT_OUT | 1.0 | 34.6% | 27.4% | 38.0% | 72.6% | 0.673 | 0.14043 | 4.59 | 100.0% | 24.1% | 0.0% | 11.9% | 64.0% | 5.6% |
| BILATERAL_SYMMETRIC_EXIT | 0.0 | 32.7% | 34.6% | 32.7% | 65.4% | 0.765 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 4.0% |
| BILATERAL_SYMMETRIC_EXIT | 0.2 | 34.1% | 31.8% | 34.1% | 68.2% | 0.739 | 0.11731 | 8.69 | 67.2% | 37.8% | 0.0% | 0.0% | 62.2% | 4.5% |
| BILATERAL_SYMMETRIC_EXIT | 0.4 | 35.6% | 28.8% | 35.6% | 71.2% | 0.707 | 0.11431 | 7.60 | 79.6% | 40.5% | 0.0% | 0.0% | 59.5% | 5.2% |
| BILATERAL_SYMMETRIC_EXIT | 0.6 | 37.2% | 25.7% | 37.2% | 74.3% | 0.663 | 0.07825 | 6.41 | 73.7% | 90.2% | 0.0% | 0.0% | 9.8% | 6.1% |
| BILATERAL_SYMMETRIC_EXIT | 0.8 | 38.7% | 22.5% | 38.7% | 77.5% | 0.602 | 0.03393 | 4.74 | 70.9% | 100.0% | 0.0% | 0.0% | 0.0% | 7.5% |
| BILATERAL_SYMMETRIC_EXIT | 1.0 | 40.1% | 19.7% | 40.1% | 80.3% | 0.500 | 0.00000 | 3.62 | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% | 10.0% |
| CONDITIONAL_DISAGREEMENT_EXIT | 0.0 | 32.7% | 34.6% | 32.7% | 65.4% | 0.765 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 4.0% |
| CONDITIONAL_DISAGREEMENT_EXIT | 0.2 | 33.7% | 32.6% | 33.7% | 67.4% | 0.772 | 0.11794 | 9.47 | 25.5% | 31.8% | 1.5% | 1.5% | 65.1% | 3.9% |
| CONDITIONAL_DISAGREEMENT_EXIT | 0.4 | 34.7% | 30.7% | 34.7% | 69.3% | 0.782 | 0.11628 | 9.57 | 64.1% | 33.4% | 0.0% | 0.0% | 66.6% | 3.8% |
| CONDITIONAL_DISAGREEMENT_EXIT | 0.6 | 35.6% | 28.9% | 35.6% | 71.1% | 0.796 | 0.08182 | 11.73 | 88.9% | 87.6% | 0.0% | 0.0% | 12.4% | 3.6% |
| CONDITIONAL_DISAGREEMENT_EXIT | 0.8 | 36.4% | 27.1% | 36.4% | 72.9% | 0.814 | 0.03836 | 12.01 | 77.7% | 100.0% | 0.0% | 0.0% | 0.0% | 3.4% |
| CONDITIONAL_DISAGREEMENT_EXIT | 1.0 | 37.3% | 25.4% | 37.3% | 74.6% | 0.840 | 0.00000 | 7.50 | 15.2% | 100.0% | 0.0% | 0.0% | 0.0% | 3.2% |
