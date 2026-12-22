# Findings: Human Verification Audits and Spot-Check Oversight in Triads (W, S, C)

Wave 182. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, noisy(x) = (1-2eps) x + eps on all nodes, exact minimal cm inferred from each TPM. 90 exact 3-node (W, S, C) systems: 3 regimes x 5 S gates (LITERACY, MAJORITY, XOR, OR, AND) x audit intensity a in {0, 0.2, 0.4, 0.6, 0.8, 1.0}. Row field x is a.

Baseline a = 0 is the Wave 179 50/50 hybrid: W' <- 0.5 C + 0.5 S, C' <- 0.5 W + 0.5 S, S' <- g(W, C). The a = 0 rows match Wave 179's r = 0 rows exactly for all 5 gates (phi_s and Phi identical). Write hw = 0.5 C + 0.5 S and hc = 0.5 W + 0.5 S.
- UNILATERAL_AUDIT: W' = (1-a) hw + a C; C' = hc.
- MUTUAL_SPOT_CHECK: W' = (1-a) hw + a C; C' = (1-a) hc + a W.
- DISAGREEMENT_TRIGGERED_AUDIT: W' = (1-a) hw + a C when S != C, else hw; C' = (1-a) hc + a W when S != W, else hc.
S' = g(W, C) in all regimes.

## Findings

**The disagreement-triggered audit is exactly the same system as the mutual spot check.** When S == C, hw = 0.5 C + 0.5 S = C, so auditing changes nothing; the trigger fires only in states where the hybrid and the direct check differ. The same holds for C when S == W. All 30 paired systems are identical in stationary distribution, phi_s, Phi, complexes, macro status and causal shares. Triggering audits only on disagreement does not change the result compared with auditing at the same rate regardless of disagreement, under this baseline.

**Unilateral audit (only W checks C directly): the triad stays a three-node complex, and causal share moves from S to C.** Mean {W, S, C} mass stays between 58.7% and 64.0% at every a. Mean alpha_S falls 34.6% -> 27.4%, alpha_C rises 32.7% -> 38.0%, alpha_W rises 32.7% -> 34.6%. Mean E_phi_s is roughly flat (0.1183 at a = 0, 0.1404 at a = 1). Mean E_Phi falls 9.55 -> 4.59. Mean P(W=C) falls 0.765 -> 0.673. Strict TRUE_MACRO rises from 21.4% to 100.0% (from a = 0.8).

**Mutual spot check (and the disagreement-triggered audit): auditing on both sides decouples S, and the complex becomes the {W, C} pair.** Mean {W, C} mass rises 28.1% -> 37.8% -> 40.5% -> 90.2% -> 100.0% -> 100.0%, while {W, S, C} falls 63.9% -> 0.0%. Mean alpha_S falls 34.6% -> 19.7%; alpha_W and alpha_C each rise 32.7% -> 40.1%. Mean E_phi_s of the whole triad falls 0.1183 -> 0.1173 -> 0.1143 -> 0.0783 -> 0.0339 -> 0.0000. Mean P(W=C) falls 0.765 -> 0.500. Mean E_Phi falls 9.55 -> 3.62. Strict TRUE_MACRO peaks at 79.6% (a = 0.4) and is 0% at a = 1. At a = 1 each human copies the other, so S has no effect on either human.

**PyPhi 2.0 audit:** 90/90 systems completed; 0 exceptions, 0 warnings, 0 non-finite values; max stationary residual 1.56e-15. cm = ones vs minimal cm on all 90 systems: no difference in phi_s or Phi (max delta 0.0), so the known cm over-specification sensitivity (Bug #28) did not appear here. No new PyPhi bug; no reproducer written.

# Wave 182 means over 5 S gates

| regime | a | aW | aS | aC | aH | P(W=C) | P(S=1) | E_phi_s | E_Phi | TM strict | WC | WS | SC | WSC | S | empty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNILATERAL_AUDIT | 0.0 | 32.7% | 34.6% | 32.7% | 65.4% | 0.765 | 0.466 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 4.0% | 0.0% |
| UNILATERAL_AUDIT | 0.2 | 32.9% | 33.3% | 33.7% | 66.7% | 0.752 | 0.469 | 0.11805 | 8.79 | 84.9% | 29.0% | 0.0% | 7.9% | 63.1% | 4.3% | 0.0% |
| UNILATERAL_AUDIT | 0.4 | 33.2% | 32.0% | 34.8% | 68.0% | 0.736 | 0.473 | 0.12046 | 8.04 | 97.5% | 34.5% | 0.0% | 3.6% | 61.9% | 4.5% | 0.0% |
| UNILATERAL_AUDIT | 0.6 | 33.6% | 30.6% | 35.8% | 69.4% | 0.718 | 0.478 | 0.12252 | 7.08 | 95.7% | 35.9% | 0.0% | 3.7% | 60.5% | 4.8% | 0.0% |
| UNILATERAL_AUDIT | 0.8 | 34.0% | 29.0% | 36.9% | 71.0% | 0.697 | 0.483 | 0.12418 | 5.77 | 100.0% | 38.5% | 0.0% | 2.8% | 58.7% | 5.2% | 0.0% |
| UNILATERAL_AUDIT | 1.0 | 34.6% | 27.4% | 38.0% | 72.6% | 0.673 | 0.488 | 0.14043 | 4.59 | 100.0% | 24.1% | 0.0% | 11.9% | 64.0% | 5.6% | 0.0% |
| MUTUAL_SPOT_CHECK | 0.0 | 32.7% | 34.6% | 32.7% | 65.4% | 0.765 | 0.466 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 4.0% | 0.0% |
| MUTUAL_SPOT_CHECK | 0.2 | 34.1% | 31.8% | 34.1% | 68.2% | 0.739 | 0.472 | 0.11731 | 8.69 | 67.2% | 37.8% | 0.0% | 0.0% | 62.2% | 4.5% | 0.0% |
| MUTUAL_SPOT_CHECK | 0.4 | 35.6% | 28.8% | 35.6% | 71.2% | 0.707 | 0.480 | 0.11431 | 7.60 | 79.6% | 40.5% | 0.0% | 0.0% | 59.5% | 5.2% | 0.0% |
| MUTUAL_SPOT_CHECK | 0.6 | 37.2% | 25.7% | 37.2% | 74.3% | 0.663 | 0.487 | 0.07825 | 6.41 | 73.7% | 90.2% | 0.0% | 0.0% | 9.8% | 6.1% | 0.0% |
| MUTUAL_SPOT_CHECK | 0.8 | 38.7% | 22.5% | 38.7% | 77.5% | 0.602 | 0.495 | 0.03393 | 4.74 | 70.9% | 100.0% | 0.0% | 0.0% | 0.0% | 7.5% | 0.0% |
| MUTUAL_SPOT_CHECK | 1.0 | 40.1% | 19.7% | 40.1% | 80.3% | 0.500 | 0.500 | 0.00000 | 3.62 | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% | 10.0% | 0.0% |
| DISAGREEMENT_TRIGGERED_AUDIT | 0.0 | 32.7% | 34.6% | 32.7% | 65.4% | 0.765 | 0.466 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 4.0% | 0.0% |
| DISAGREEMENT_TRIGGERED_AUDIT | 0.2 | 34.1% | 31.8% | 34.1% | 68.2% | 0.739 | 0.472 | 0.11731 | 8.69 | 67.2% | 37.8% | 0.0% | 0.0% | 62.2% | 4.5% | 0.0% |
| DISAGREEMENT_TRIGGERED_AUDIT | 0.4 | 35.6% | 28.8% | 35.6% | 71.2% | 0.707 | 0.480 | 0.11431 | 7.60 | 79.6% | 40.5% | 0.0% | 0.0% | 59.5% | 5.2% | 0.0% |
| DISAGREEMENT_TRIGGERED_AUDIT | 0.6 | 37.2% | 25.7% | 37.2% | 74.3% | 0.663 | 0.487 | 0.07825 | 6.41 | 73.7% | 90.2% | 0.0% | 0.0% | 9.8% | 6.1% | 0.0% |
| DISAGREEMENT_TRIGGERED_AUDIT | 0.8 | 38.7% | 22.5% | 38.7% | 77.5% | 0.602 | 0.495 | 0.03393 | 4.74 | 70.9% | 100.0% | 0.0% | 0.0% | 0.0% | 7.5% | 0.0% |
| DISAGREEMENT_TRIGGERED_AUDIT | 1.0 | 40.1% | 19.7% | 40.1% | 80.3% | 0.500 | 0.500 | 0.00000 | 3.62 | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% | 10.0% | 0.0% |

# Wave 182 per-system table

| Regime | Gate | a | P(W=C) | E[phi_s] | E[Phi] | TM strict % | CG* | dominant complex | WC % | WS % | SC % | WSC % | aW | aS | aC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNILATERAL_AUDIT | LITERACY | 0.0 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.333 | 0.333 | 0.333 |
| UNILATERAL_AUDIT | LITERACY | 0.2 | 0.747 | 0.14095 | 7.070 | 24.3 | WS|C | WSC 63.5% | 24.3 | 0.0 | 12.2 | 63.5 | 0.335 | 0.320 | 0.345 |
| UNILATERAL_AUDIT | LITERACY | 0.4 | 0.732 | 0.13958 | 6.568 | 87.4 | WS|C | WSC 62.9% | 24.5 | 0.0 | 12.6 | 62.9 | 0.338 | 0.306 | 0.357 |
| UNILATERAL_AUDIT | LITERACY | 0.6 | 0.713 | 0.13723 | 5.754 | 100.0 | WS|C | WSC 61.8% | 25.0 | 0.0 | 13.2 | 61.8 | 0.341 | 0.290 | 0.369 |
| UNILATERAL_AUDIT | LITERACY | 0.8 | 0.689 | 0.13381 | 5.054 | 100.0 | WS|C | WSC 60.3% | 25.6 | 0.0 | 14.1 | 60.3 | 0.345 | 0.274 | 0.381 |
| UNILATERAL_AUDIT | LITERACY | 1.0 | 0.660 | 0.12098 | 4.019 | 100.0 | WC|S | WSC 58.2% | 7.9 | 0.0 | 34.0 | 58.2 | 0.350 | 0.256 | 0.394 |
| UNILATERAL_AUDIT | MAJORITY | 0.0 | 0.800 | 0.12297 | 20.388 | 26.0 | WC | WSC 74.0% | 26.0 | 0.0 | 0.0 | 74.0 | 0.304 | 0.391 | 0.304 |
| UNILATERAL_AUDIT | MAJORITY | 0.2 | 0.787 | 0.12390 | 19.608 | 100.0 | WC|S | WSC 73.1% | 21.3 | 0.0 | 5.7 | 73.1 | 0.304 | 0.382 | 0.313 |
| UNILATERAL_AUDIT | MAJORITY | 0.4 | 0.774 | 0.12454 | 17.977 | 100.0 | WC|S | WSC 72.0% | 22.6 | 0.0 | 5.4 | 72.0 | 0.305 | 0.372 | 0.322 |
| UNILATERAL_AUDIT | MAJORITY | 0.6 | 0.758 | 0.12487 | 15.319 | 100.0 | WC | WSC 70.6% | 24.2 | 0.0 | 5.2 | 70.6 | 0.307 | 0.362 | 0.331 |
| UNILATERAL_AUDIT | MAJORITY | 0.8 | 0.741 | 0.12484 | 11.465 | 100.0 | WC | WSC 69.1% | 30.9 | 0.0 | 0.0 | 69.1 | 0.308 | 0.351 | 0.340 |
| UNILATERAL_AUDIT | MAJORITY | 1.0 | 0.721 | 0.14950 | 8.194 | 100.0 | WC | WSC 67.3% | 32.7 | 0.0 | 0.0 | 67.3 | 0.311 | 0.339 | 0.350 |
| UNILATERAL_AUDIT | XOR | 0.0 | 0.691 | 0.08721 | 8.204 | 38.8 | WC | WC 45.3% | 45.3 | 7.7 | 7.7 | 39.3 | 0.317 | 0.365 | 0.317 |
| UNILATERAL_AUDIT | XOR | 0.2 | 0.671 | 0.08302 | 6.637 | 100.0 | WS|C | WC 40.9% | 40.9 | 0.0 | 21.8 | 37.3 | 0.321 | 0.355 | 0.324 |
| UNILATERAL_AUDIT | XOR | 0.4 | 0.649 | 0.08426 | 5.570 | 100.0 | WS|C | WC 65.1% | 65.1 | 0.0 | 0.0 | 34.9 | 0.326 | 0.344 | 0.330 |
| UNILATERAL_AUDIT | XOR | 0.6 | 0.623 | 0.08564 | 4.987 | 100.0 | WC | WC 67.8% | 67.8 | 0.0 | 0.0 | 32.2 | 0.332 | 0.333 | 0.335 |
| UNILATERAL_AUDIT | XOR | 0.8 | 0.596 | 0.08709 | 4.080 | 100.0 | W|SC | WC 70.9% | 70.9 | 0.0 | 0.0 | 29.1 | 0.338 | 0.321 | 0.341 |
| UNILATERAL_AUDIT | XOR | 1.0 | 0.566 | 0.08566 | 3.261 | 100.0 | W|SC | WC 39.7% | 39.7 | 0.0 | 21.7 | 38.6 | 0.346 | 0.309 | 0.345 |
| UNILATERAL_AUDIT | OR | 0.0 | 0.789 | 0.11991 | 5.650 | 21.1 | WS|C | WSC 71.4% | 28.6 | 0.0 | 0.0 | 71.4 | 0.340 | 0.319 | 0.340 |
| UNILATERAL_AUDIT | OR | 0.2 | 0.778 | 0.12120 | 5.319 | 100.0 | WC|S | WSC 70.8% | 29.2 | 0.0 | 0.0 | 70.8 | 0.343 | 0.305 | 0.352 |
| UNILATERAL_AUDIT | OR | 0.4 | 0.764 | 0.12696 | 5.035 | 100.0 | WC | WSC 69.9% | 30.1 | 0.0 | 0.0 | 69.9 | 0.346 | 0.289 | 0.365 |
| UNILATERAL_AUDIT | OR | 0.6 | 0.748 | 0.13242 | 4.669 | 89.3 | WC | WSC 68.8% | 31.2 | 0.0 | 0.0 | 68.8 | 0.350 | 0.272 | 0.378 |
| UNILATERAL_AUDIT | OR | 0.8 | 0.730 | 0.13758 | 4.133 | 100.0 | WC | WSC 67.5% | 32.5 | 0.0 | 0.0 | 67.5 | 0.355 | 0.253 | 0.392 |
| UNILATERAL_AUDIT | OR | 1.0 | 0.709 | 0.17299 | 3.732 | 100.0 | WC | WSC 77.9% | 20.1 | 0.0 | 1.9 | 77.9 | 0.361 | 0.232 | 0.407 |
| UNILATERAL_AUDIT | AND | 0.0 | 0.789 | 0.11991 | 5.733 | 21.1 | W|SC | WSC 71.4% | 28.6 | 0.0 | 0.0 | 71.4 | 0.340 | 0.319 | 0.340 |
| UNILATERAL_AUDIT | AND | 0.2 | 0.778 | 0.12120 | 5.319 | 100.0 | WC|S | WSC 70.8% | 29.2 | 0.0 | 0.0 | 70.8 | 0.343 | 0.305 | 0.352 |
| UNILATERAL_AUDIT | AND | 0.4 | 0.764 | 0.12696 | 5.035 | 100.0 | WC | WSC 69.9% | 30.1 | 0.0 | 0.0 | 69.9 | 0.346 | 0.289 | 0.365 |
| UNILATERAL_AUDIT | AND | 0.6 | 0.748 | 0.13242 | 4.669 | 89.3 | WC | WSC 68.8% | 31.2 | 0.0 | 0.0 | 68.8 | 0.350 | 0.272 | 0.378 |
| UNILATERAL_AUDIT | AND | 0.8 | 0.730 | 0.13758 | 4.133 | 100.0 | WC | WSC 67.5% | 32.5 | 0.0 | 0.0 | 67.5 | 0.355 | 0.253 | 0.392 |
| UNILATERAL_AUDIT | AND | 1.0 | 0.709 | 0.17299 | 3.724 | 100.0 | WC | WSC 77.9% | 20.1 | 0.0 | 1.9 | 77.9 | 0.361 | 0.232 | 0.407 |
| MUTUAL_SPOT_CHECK | LITERACY | 0.0 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.333 | 0.333 | 0.333 |
| MUTUAL_SPOT_CHECK | LITERACY | 0.2 | 0.737 | 0.14059 | 6.965 | 26.3 | W|SC | WSC 63.3% | 36.7 | 0.0 | 0.0 | 63.3 | 0.348 | 0.304 | 0.348 |
| MUTUAL_SPOT_CHECK | LITERACY | 0.4 | 0.711 | 0.13795 | 6.249 | 62.1 | WC | WSC 62.1% | 37.9 | 0.0 | 0.0 | 62.1 | 0.365 | 0.271 | 0.365 |
| MUTUAL_SPOT_CHECK | LITERACY | 0.6 | 0.674 | 0.08754 | 5.221 | 92.4 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.383 | 0.234 | 0.383 |
| MUTUAL_SPOT_CHECK | LITERACY | 0.8 | 0.615 | 0.03812 | 3.497 | 93.6 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.403 | 0.193 | 0.403 |
| MUTUAL_SPOT_CHECK | LITERACY | 1.0 | 0.500 | 0.00000 | 2.199 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.426 | 0.148 | 0.426 |
| MUTUAL_SPOT_CHECK | MAJORITY | 0.0 | 0.800 | 0.12297 | 20.388 | 26.0 | WC | WSC 74.0% | 26.0 | 0.0 | 0.0 | 74.0 | 0.304 | 0.391 | 0.304 |
| MUTUAL_SPOT_CHECK | MAJORITY | 0.2 | 0.774 | 0.12399 | 19.408 | 94.5 | WC | WSC 71.9% | 28.1 | 0.0 | 0.0 | 71.9 | 0.316 | 0.369 | 0.316 |
| MUTUAL_SPOT_CHECK | MAJORITY | 0.4 | 0.740 | 0.12236 | 17.494 | 68.9 | WC | WSC 68.9% | 31.1 | 0.0 | 0.0 | 68.9 | 0.327 | 0.346 | 0.327 |
| MUTUAL_SPOT_CHECK | MAJORITY | 0.6 | 0.694 | 0.08618 | 15.213 | 64.5 | WC | WC 69.4% | 100.0 | 0.0 | 0.0 | 0.0 | 0.339 | 0.322 | 0.339 |
| MUTUAL_SPOT_CHECK | MAJORITY | 0.8 | 0.624 | 0.03802 | 10.752 | 62.4 | WC | WC 62.4% | 100.0 | 0.0 | 0.0 | 0.0 | 0.352 | 0.297 | 0.352 |
| MUTUAL_SPOT_CHECK | MAJORITY | 1.0 | 0.500 | 0.00000 | 6.323 | 0.0 | none | WC 50.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.364 | 0.272 | 0.364 |
| MUTUAL_SPOT_CHECK | XOR | 0.0 | 0.691 | 0.08721 | 8.204 | 38.8 | WC | WC 45.3% | 45.3 | 7.7 | 7.7 | 39.3 | 0.317 | 0.365 | 0.317 |
| MUTUAL_SPOT_CHECK | XOR | 0.2 | 0.654 | 0.07918 | 6.917 | 43.0 | WC | WC 64.3% | 64.3 | 0.0 | 0.0 | 35.7 | 0.329 | 0.342 | 0.329 |
| MUTUAL_SPOT_CHECK | XOR | 0.4 | 0.614 | 0.07049 | 5.353 | 78.8 | WC | WC 68.2% | 68.2 | 0.0 | 0.0 | 31.8 | 0.341 | 0.319 | 0.341 |
| MUTUAL_SPOT_CHECK | XOR | 0.6 | 0.570 | 0.04505 | 4.314 | 78.2 | WC | WC 72.6% | 72.6 | 0.0 | 0.0 | 27.4 | 0.353 | 0.294 | 0.353 |
| MUTUAL_SPOT_CHECK | XOR | 0.8 | 0.525 | 0.01753 | 3.630 | 76.9 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.365 | 0.271 | 0.365 |
| MUTUAL_SPOT_CHECK | XOR | 1.0 | 0.500 | 0.00000 | 3.340 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.376 | 0.248 | 0.376 |
| MUTUAL_SPOT_CHECK | OR | 0.0 | 0.789 | 0.11991 | 5.650 | 21.1 | WS|C | WSC 71.4% | 28.6 | 0.0 | 0.0 | 71.4 | 0.340 | 0.319 | 0.340 |
| MUTUAL_SPOT_CHECK | OR | 0.2 | 0.765 | 0.12140 | 5.080 | 85.9 | WC | WSC 69.9% | 30.1 | 0.0 | 0.0 | 69.9 | 0.357 | 0.287 | 0.357 |
| MUTUAL_SPOT_CHECK | OR | 0.4 | 0.734 | 0.12038 | 4.441 | 94.1 | WC | WSC 67.5% | 32.5 | 0.0 | 0.0 | 67.5 | 0.374 | 0.252 | 0.374 |
| MUTUAL_SPOT_CHECK | OR | 0.6 | 0.690 | 0.08623 | 3.664 | 66.8 | WC | WC 89.3% | 89.3 | 0.0 | 0.0 | 10.7 | 0.392 | 0.217 | 0.392 |
| MUTUAL_SPOT_CHECK | OR | 0.8 | 0.622 | 0.03799 | 2.911 | 60.8 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.409 | 0.183 | 0.409 |
| MUTUAL_SPOT_CHECK | OR | 1.0 | 0.500 | 0.00000 | 3.128 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.421 | 0.158 | 0.421 |
| MUTUAL_SPOT_CHECK | AND | 0.0 | 0.789 | 0.11991 | 5.733 | 21.1 | W|SC | WSC 71.4% | 28.6 | 0.0 | 0.0 | 71.4 | 0.340 | 0.319 | 0.340 |
| MUTUAL_SPOT_CHECK | AND | 0.2 | 0.765 | 0.12140 | 5.080 | 85.9 | WC | WSC 69.9% | 30.1 | 0.0 | 0.0 | 69.9 | 0.357 | 0.287 | 0.357 |
| MUTUAL_SPOT_CHECK | AND | 0.4 | 0.734 | 0.12038 | 4.441 | 94.1 | WC | WSC 67.5% | 32.5 | 0.0 | 0.0 | 67.5 | 0.374 | 0.252 | 0.374 |
| MUTUAL_SPOT_CHECK | AND | 0.6 | 0.690 | 0.08623 | 3.664 | 66.8 | WC | WC 89.3% | 89.3 | 0.0 | 0.0 | 10.7 | 0.392 | 0.217 | 0.392 |
| MUTUAL_SPOT_CHECK | AND | 0.8 | 0.622 | 0.03799 | 2.911 | 60.8 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.409 | 0.183 | 0.409 |
| MUTUAL_SPOT_CHECK | AND | 1.0 | 0.500 | 0.00000 | 3.128 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.421 | 0.158 | 0.421 |
| DISAGREEMENT_TRIGGERED_AUDIT | LITERACY | 0.0 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.333 | 0.333 | 0.333 |
| DISAGREEMENT_TRIGGERED_AUDIT | LITERACY | 0.2 | 0.737 | 0.14059 | 6.965 | 26.3 | W|SC | WSC 63.3% | 36.7 | 0.0 | 0.0 | 63.3 | 0.348 | 0.304 | 0.348 |
| DISAGREEMENT_TRIGGERED_AUDIT | LITERACY | 0.4 | 0.711 | 0.13795 | 6.249 | 62.1 | WC | WSC 62.1% | 37.9 | 0.0 | 0.0 | 62.1 | 0.365 | 0.271 | 0.365 |
| DISAGREEMENT_TRIGGERED_AUDIT | LITERACY | 0.6 | 0.674 | 0.08754 | 5.221 | 92.4 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.383 | 0.234 | 0.383 |
| DISAGREEMENT_TRIGGERED_AUDIT | LITERACY | 0.8 | 0.615 | 0.03812 | 3.497 | 93.6 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.403 | 0.193 | 0.403 |
| DISAGREEMENT_TRIGGERED_AUDIT | LITERACY | 1.0 | 0.500 | 0.00000 | 2.199 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.426 | 0.148 | 0.426 |
| DISAGREEMENT_TRIGGERED_AUDIT | MAJORITY | 0.0 | 0.800 | 0.12297 | 20.388 | 26.0 | WC | WSC 74.0% | 26.0 | 0.0 | 0.0 | 74.0 | 0.304 | 0.391 | 0.304 |
| DISAGREEMENT_TRIGGERED_AUDIT | MAJORITY | 0.2 | 0.774 | 0.12399 | 19.408 | 94.5 | WC | WSC 71.9% | 28.1 | 0.0 | 0.0 | 71.9 | 0.316 | 0.369 | 0.316 |
| DISAGREEMENT_TRIGGERED_AUDIT | MAJORITY | 0.4 | 0.740 | 0.12236 | 17.494 | 68.9 | WC | WSC 68.9% | 31.1 | 0.0 | 0.0 | 68.9 | 0.327 | 0.346 | 0.327 |
| DISAGREEMENT_TRIGGERED_AUDIT | MAJORITY | 0.6 | 0.694 | 0.08618 | 15.213 | 64.5 | WC | WC 69.4% | 100.0 | 0.0 | 0.0 | 0.0 | 0.339 | 0.322 | 0.339 |
| DISAGREEMENT_TRIGGERED_AUDIT | MAJORITY | 0.8 | 0.624 | 0.03802 | 10.752 | 62.4 | WC | WC 62.4% | 100.0 | 0.0 | 0.0 | 0.0 | 0.352 | 0.297 | 0.352 |
| DISAGREEMENT_TRIGGERED_AUDIT | MAJORITY | 1.0 | 0.500 | 0.00000 | 6.323 | 0.0 | none | WC 50.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.364 | 0.272 | 0.364 |
| DISAGREEMENT_TRIGGERED_AUDIT | XOR | 0.0 | 0.691 | 0.08721 | 8.204 | 38.8 | WC | WC 45.3% | 45.3 | 7.7 | 7.7 | 39.3 | 0.317 | 0.365 | 0.317 |
| DISAGREEMENT_TRIGGERED_AUDIT | XOR | 0.2 | 0.654 | 0.07918 | 6.917 | 43.0 | WC | WC 64.3% | 64.3 | 0.0 | 0.0 | 35.7 | 0.329 | 0.342 | 0.329 |
| DISAGREEMENT_TRIGGERED_AUDIT | XOR | 0.4 | 0.614 | 0.07049 | 5.353 | 78.8 | WC | WC 68.2% | 68.2 | 0.0 | 0.0 | 31.8 | 0.341 | 0.319 | 0.341 |
| DISAGREEMENT_TRIGGERED_AUDIT | XOR | 0.6 | 0.570 | 0.04505 | 4.314 | 78.2 | WC | WC 72.6% | 72.6 | 0.0 | 0.0 | 27.4 | 0.353 | 0.294 | 0.353 |
| DISAGREEMENT_TRIGGERED_AUDIT | XOR | 0.8 | 0.525 | 0.01753 | 3.630 | 76.9 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.365 | 0.271 | 0.365 |
| DISAGREEMENT_TRIGGERED_AUDIT | XOR | 1.0 | 0.500 | 0.00000 | 3.340 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.376 | 0.248 | 0.376 |
| DISAGREEMENT_TRIGGERED_AUDIT | OR | 0.0 | 0.789 | 0.11991 | 5.650 | 21.1 | WS|C | WSC 71.4% | 28.6 | 0.0 | 0.0 | 71.4 | 0.340 | 0.319 | 0.340 |
| DISAGREEMENT_TRIGGERED_AUDIT | OR | 0.2 | 0.765 | 0.12140 | 5.080 | 85.9 | WC | WSC 69.9% | 30.1 | 0.0 | 0.0 | 69.9 | 0.357 | 0.287 | 0.357 |
| DISAGREEMENT_TRIGGERED_AUDIT | OR | 0.4 | 0.734 | 0.12038 | 4.441 | 94.1 | WC | WSC 67.5% | 32.5 | 0.0 | 0.0 | 67.5 | 0.374 | 0.252 | 0.374 |
| DISAGREEMENT_TRIGGERED_AUDIT | OR | 0.6 | 0.690 | 0.08623 | 3.664 | 66.8 | WC | WC 89.3% | 89.3 | 0.0 | 0.0 | 10.7 | 0.392 | 0.217 | 0.392 |
| DISAGREEMENT_TRIGGERED_AUDIT | OR | 0.8 | 0.622 | 0.03799 | 2.911 | 60.8 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.409 | 0.183 | 0.409 |
| DISAGREEMENT_TRIGGERED_AUDIT | OR | 1.0 | 0.500 | 0.00000 | 3.128 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.421 | 0.158 | 0.421 |
| DISAGREEMENT_TRIGGERED_AUDIT | AND | 0.0 | 0.789 | 0.11991 | 5.733 | 21.1 | W|SC | WSC 71.4% | 28.6 | 0.0 | 0.0 | 71.4 | 0.340 | 0.319 | 0.340 |
| DISAGREEMENT_TRIGGERED_AUDIT | AND | 0.2 | 0.765 | 0.12140 | 5.080 | 85.9 | WC | WSC 69.9% | 30.1 | 0.0 | 0.0 | 69.9 | 0.357 | 0.287 | 0.357 |
| DISAGREEMENT_TRIGGERED_AUDIT | AND | 0.4 | 0.734 | 0.12038 | 4.441 | 94.1 | WC | WSC 67.5% | 32.5 | 0.0 | 0.0 | 67.5 | 0.374 | 0.252 | 0.374 |
| DISAGREEMENT_TRIGGERED_AUDIT | AND | 0.6 | 0.690 | 0.08623 | 3.664 | 66.8 | WC | WC 89.3% | 89.3 | 0.0 | 0.0 | 10.7 | 0.392 | 0.217 | 0.392 |
| DISAGREEMENT_TRIGGERED_AUDIT | AND | 0.8 | 0.622 | 0.03799 | 2.911 | 60.8 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.409 | 0.183 | 0.409 |
| DISAGREEMENT_TRIGGERED_AUDIT | AND | 1.0 | 0.500 | 0.00000 | 3.128 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.421 | 0.158 | 0.421 |
