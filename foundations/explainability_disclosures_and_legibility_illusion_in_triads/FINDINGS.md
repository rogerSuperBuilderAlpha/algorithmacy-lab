# Findings: Explainability Disclosures and the Legibility Illusion in Triads (W, S, C)

Wave 183. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, noisy(x) = (1-2eps) x + eps on all nodes, exact minimal cm inferred from each TPM. 90 exact 3-node (W, S, C) systems: 3 regimes x 5 S gates (LITERACY, MAJORITY, XOR, OR, AND) x legibility l in {0, 0.2, 0.4, 0.6, 0.8, 1.0}. Row field x is l.

Baseline l = 0 is the Wave 179/182 50/50 hybrid: W' <- 0.5 C + 0.5 S, C' <- 0.5 W + 0.5 S, S' <- g(W, C). The l = 0 rows match Wave 182's a = 0 rows exactly for all 5 gates (phi_s and Phi identical).
- PERFORMATIVE_LEGIBILITY: S' = g(W, C); W' = 0.5(1-l) C + (0.5+0.5l) S; C' = 0.5(1-l) W + (0.5+0.5l) S. The humans rely more on S; S itself does not change.
- MECHANISM_SIMPLIFICATION: S' = (1-l) g + l (0.5 W + 0.5 C); W' and C' stay at the 50/50 hybrid.
- LEGIBILITY_PLUS_DIRECT_COUPLING: S as in regime 2; W' = (0.5+0.5l) C + 0.5(1-l) S; C' = (0.5+0.5l) W + 0.5(1-l) S.

## Findings

**Performative legibility lowers human agency.** When disclosures make the humans rely more on S while S stays the same, mean alpha_H falls steadily from 65.4% to 63.3%, 61.0%, 58.5%, 55.8% and 53.1%, and mean alpha_S rises 34.6% -> 46.9%. Mean {W, C} complex mass jumps from 28.1% to 68.2% at l = 0.2, then falls to 61.4%, 46.5%, 41.3% and 0.0% at l = 1. At l = 1 both humans copy only S, mean empty-complex mass is 50.4%, and mean E_phi_s falls 0.1183 -> 0.0906. Mean P(W=C) rises 0.765 -> 0.905 because both humans follow the same S. Mean E_Phi falls 9.55 -> 5.70.

**Simplifying S's mechanism barely changes human agency and makes all gates the same.** At l = 1, S is the LITERACY average for every gate, and all 5 gates give identical results (equal to the LITERACY baseline). The LITERACY gate is already that average, so it is unchanged for every l. Mean alpha_H rises only from 65.4% to 66.7% (each node 1/3). Mean {W, S, C} stays near 60-64% (63.9% -> 63.7%), while mean {W, C} falls 28.1% -> 12.1%. Mean E_phi_s rises 0.1183 -> 0.1414. Strict TRUE_MACRO is 0% at l = 1.

**Legibility plus direct coupling raises human agency share, but the triad stops being integrated.** Mean alpha_H rises steadily 65.4% -> 68.5% -> 71.9% -> 76.1% -> 80.5% -> 85.2%, and mean alpha_S falls 34.6% -> 14.8%. Mean {W, C} rises 28.1% -> 39.0% -> 42.1% -> 85.4% -> 100.0% -> 100.0%. But mean E_phi_s of the whole triad falls 0.1183 -> 0.1338 -> 0.1247 -> 0.0824 -> 0.0371 -> 0.0000, mean P(W=C) falls 0.765 -> 0.500, and mean E_Phi falls 9.55 -> 2.20. At l = 1 each human copies the other and S has no effect on them: {W, C} is the complex in 100% of states, but the three-node system has phi_s = 0 for every gate.

**Answer to the research question, from these runs.** Making S more relied on through disclosures (regime 1) reduces alpha_H and removes {W, C}. Making S's mechanism simpler and more transparent (regime 2) leaves alpha_H almost unchanged and does not build {W, C}. alpha_H and {W, C} rise only when the humans shift weight toward each other (regime 3), and in that case the whole triad's phi_s goes to 0. This supports the thesis that algorithmacy is not legibility: legibility alone does not preserve or raise human agency, and human-to-human coupling changes the structure rather than simply strengthening the mediated triad.

**PyPhi 2.0 audit:** 90/90 systems completed; 0 exceptions, 0 warnings, 0 non-finite values; max stationary residual 1.34e-15. cm = ones vs minimal cm on all 90 systems: phi_s identical everywhere; Phi differs in 1 system, PERFORMATIVE_LEGIBILITY MAJORITY l = 1.0 (delta Phi 2.035). This is the known cm over-specification sensitivity (Bug #28), already reproduced in repros/repro_wave107_cm_overspecification_changes_phi.py, so no new reproducer was written.

# Wave 183 means over 5 S gates

| regime | l | aW | aS | aC | aH | P(W=C) | P(S=1) | E_phi_s | E_Phi | TM strict | WC | WS | SC | WSC | S | empty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PERFORMATIVE_LEGIBILITY | 0.0 | 32.7% | 34.6% | 32.7% | 65.4% | 0.765 | 0.466 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 4.0% | 0.0% |
| PERFORMATIVE_LEGIBILITY | 0.2 | 31.6% | 36.7% | 31.6% | 63.3% | 0.789 | 0.459 | 0.10874 | 9.30 | 93.6% | 68.2% | 4.0% | 4.0% | 23.7% | 3.6% | 0.0% |
| PERFORMATIVE_LEGIBILITY | 0.4 | 30.5% | 39.0% | 30.5% | 61.0% | 0.811 | 0.452 | 0.11035 | 8.31 | 94.1% | 61.4% | 3.5% | 3.5% | 31.6% | 3.2% | 0.0% |
| PERFORMATIVE_LEGIBILITY | 0.6 | 29.2% | 41.5% | 29.2% | 58.5% | 0.834 | 0.444 | 0.10652 | 7.15 | 84.7% | 46.5% | 5.5% | 5.5% | 39.5% | 2.9% | 3.0% |
| PERFORMATIVE_LEGIBILITY | 0.8 | 27.9% | 44.2% | 27.9% | 55.8% | 0.862 | 0.435 | 0.10477 | 6.05 | 78.3% | 41.3% | 5.6% | 5.6% | 43.2% | 2.5% | 4.2% |
| PERFORMATIVE_LEGIBILITY | 1.0 | 26.5% | 46.9% | 26.5% | 53.1% | 0.905 | 0.427 | 0.09064 | 5.70 | 28.5% | 0.0% | 2.9% | 2.9% | 44.0% | 0.0% | 50.4% |
| MECHANISM_SIMPLIFICATION | 0.0 | 32.7% | 34.6% | 32.7% | 65.4% | 0.765 | 0.466 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 4.0% | 0.0% |
| MECHANISM_SIMPLIFICATION | 0.2 | 32.8% | 34.3% | 32.8% | 65.7% | 0.761 | 0.467 | 0.13123 | 8.65 | 22.3% | 27.7% | 4.9% | 4.9% | 62.6% | 4.1% | 0.0% |
| MECHANISM_SIMPLIFICATION | 0.4 | 33.0% | 34.0% | 33.0% | 66.0% | 0.757 | 0.469 | 0.13602 | 8.69 | 34.4% | 28.3% | 5.2% | 5.2% | 61.3% | 4.3% | 0.0% |
| MECHANISM_SIMPLIFICATION | 0.6 | 33.2% | 33.7% | 33.2% | 66.3% | 0.755 | 0.473 | 0.13595 | 8.53 | 24.3% | 31.7% | 4.1% | 4.1% | 60.1% | 4.5% | 0.0% |
| MECHANISM_SIMPLIFICATION | 0.8 | 33.3% | 33.5% | 33.3% | 66.5% | 0.754 | 0.480 | 0.14091 | 7.40 | 21.9% | 25.5% | 5.9% | 5.9% | 62.7% | 4.6% | 0.0% |
| MECHANISM_SIMPLIFICATION | 1.0 | 33.3% | 33.3% | 33.3% | 66.7% | 0.758 | 0.500 | 0.14140 | 7.79 | 0.0% | 12.1% | 12.1% | 12.1% | 63.7% | 0.0% | 0.0% |
| LEGIBILITY_PLUS_DIRECT_COUPLING | 0.0 | 32.7% | 34.6% | 32.7% | 65.4% | 0.765 | 0.466 | 0.11828 | 9.55 | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 4.0% | 0.0% |
| LEGIBILITY_PLUS_DIRECT_COUPLING | 0.2 | 34.2% | 31.5% | 34.2% | 68.5% | 0.735 | 0.473 | 0.13382 | 8.66 | 28.4% | 39.0% | 0.0% | 0.0% | 61.0% | 4.7% | 0.0% |
| LEGIBILITY_PLUS_DIRECT_COUPLING | 0.4 | 36.0% | 28.1% | 36.0% | 71.9% | 0.703 | 0.480 | 0.12468 | 7.33 | 84.3% | 42.1% | 0.0% | 0.0% | 57.9% | 5.4% | 0.0% |
| LEGIBILITY_PLUS_DIRECT_COUPLING | 0.6 | 38.0% | 23.9% | 38.0% | 76.1% | 0.665 | 0.487 | 0.08241 | 6.06 | 81.7% | 85.4% | 0.0% | 0.0% | 14.6% | 6.4% | 0.0% |
| LEGIBILITY_PLUS_DIRECT_COUPLING | 0.8 | 40.3% | 19.5% | 40.3% | 80.5% | 0.611 | 0.495 | 0.03710 | 3.87 | 85.2% | 100.0% | 0.0% | 0.0% | 0.0% | 7.7% | 0.0% |
| LEGIBILITY_PLUS_DIRECT_COUPLING | 1.0 | 42.6% | 14.8% | 42.6% | 85.2% | 0.500 | 0.500 | 0.00000 | 2.20 | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

# Wave 183 per-system table

| Regime | Gate | l | P(W=C) | E[phi_s] | E[Phi] | TM strict % | CG* | dominant complex | WC % | WS % | SC % | WSC % | S % | empty % | aW | aS | aC | aH |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PERFORMATIVE_LEGIBILITY | LITERACY | 0.0 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| PERFORMATIVE_LEGIBILITY | LITERACY | 0.2 | 0.777 | 0.14087 | 6.786 | 100.0 | WC|S | WSC 63.3% | 14.4 | 11.2 | 11.2 | 63.3 | 0.0 | 0.0 | 0.323 | 0.354 | 0.323 | 0.646 |
| PERFORMATIVE_LEGIBILITY | LITERACY | 0.4 | 0.796 | 0.14650 | 5.741 | 100.0 | WC|S | WSC 62.1% | 17.5 | 10.2 | 10.2 | 62.1 | 0.0 | 0.0 | 0.312 | 0.377 | 0.312 | 0.624 |
| PERFORMATIVE_LEGIBILITY | LITERACY | 0.6 | 0.818 | 0.15378 | 5.464 | 77.9 | WC|S | WSC 81.8% | 0.0 | 9.1 | 9.1 | 81.8 | 0.0 | 0.0 | 0.299 | 0.402 | 0.299 | 0.598 |
| PERFORMATIVE_LEGIBILITY | LITERACY | 0.8 | 0.849 | 0.16448 | 4.819 | 70.2 | WC|S | WSC 84.9% | 0.0 | 7.5 | 7.5 | 84.9 | 0.0 | 0.0 | 0.286 | 0.429 | 0.286 | 0.571 |
| PERFORMATIVE_LEGIBILITY | LITERACY | 1.0 | 0.905 | 0.16717 | 4.388 | 9.5 | SC | WSC 90.5% | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 9.5 | 0.273 | 0.454 | 0.273 | 0.546 |
| PERFORMATIVE_LEGIBILITY | MAJORITY | 0.0 | 0.800 | 0.12297 | 20.388 | 26.0 | WC | WSC 74.0% | 26.0 | 0.0 | 0.0 | 74.0 | 20.0 | 0.0 | 0.304 | 0.391 | 0.304 | 0.609 |
| PERFORMATIVE_LEGIBILITY | MAJORITY | 0.2 | 0.821 | 0.10380 | 22.466 | 100.0 | WC|S | WC 82.1% | 100.0 | 0.0 | 0.0 | 0.0 | 17.9 | 0.0 | 0.296 | 0.408 | 0.296 | 0.592 |
| PERFORMATIVE_LEGIBILITY | MAJORITY | 0.4 | 0.839 | 0.09602 | 20.440 | 92.1 | WC|S | WC 76.0% | 92.1 | 0.0 | 0.0 | 7.9 | 16.1 | 0.0 | 0.286 | 0.427 | 0.286 | 0.573 |
| PERFORMATIVE_LEGIBILITY | MAJORITY | 0.6 | 0.856 | 0.07268 | 17.683 | 90.1 | WC|S | WC 75.7% | 90.1 | 0.0 | 0.0 | 9.9 | 14.4 | 0.0 | 0.276 | 0.449 | 0.276 | 0.551 |
| PERFORMATIVE_LEGIBILITY | MAJORITY | 0.8 | 0.875 | 0.05496 | 14.300 | 86.2 | WC|S | WC 73.7% | 86.2 | 0.0 | 0.0 | 13.8 | 12.5 | 0.0 | 0.264 | 0.472 | 0.264 | 0.528 |
| PERFORMATIVE_LEGIBILITY | MAJORITY | 1.0 | 0.905 | 0.05550 | 13.602 | 9.5 | W|SC | none 65.5% | 0.0 | 4.8 | 4.8 | 25.0 | 0.0 | 65.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| PERFORMATIVE_LEGIBILITY | XOR | 0.0 | 0.691 | 0.08721 | 8.204 | 38.8 | WC | WC 45.3% | 45.3 | 7.7 | 7.7 | 39.3 | 0.0 | 0.0 | 0.317 | 0.365 | 0.317 | 0.634 |
| PERFORMATIVE_LEGIBILITY | XOR | 0.2 | 0.729 | 0.10328 | 6.975 | 88.4 | WC|S | WC 45.3% | 45.3 | 5.8 | 5.8 | 43.1 | 0.0 | 0.0 | 0.307 | 0.386 | 0.307 | 0.614 |
| PERFORMATIVE_LEGIBILITY | XOR | 0.4 | 0.769 | 0.16023 | 6.007 | 100.0 | WC|S | WSC 76.9% | 14.9 | 4.1 | 4.1 | 76.9 | 0.0 | 0.0 | 0.295 | 0.409 | 0.295 | 0.591 |
| PERFORMATIVE_LEGIBILITY | XOR | 0.6 | 0.813 | 0.20897 | 4.916 | 94.8 | WC|S | WSC 81.3% | 13.4 | 2.6 | 2.6 | 81.3 | 0.0 | 0.0 | 0.283 | 0.434 | 0.283 | 0.566 |
| PERFORMATIVE_LEGIBILITY | XOR | 0.8 | 0.860 | 0.24816 | 3.693 | 77.0 | WC|S | WSC 86.0% | 0.0 | 7.0 | 7.0 | 86.0 | 0.0 | 0.0 | 0.269 | 0.461 | 0.269 | 0.539 |
| PERFORMATIVE_LEGIBILITY | XOR | 1.0 | 0.905 | 0.20091 | 2.323 | 90.5 | WSC | WSC 90.5% | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| PERFORMATIVE_LEGIBILITY | OR | 0.0 | 0.789 | 0.11991 | 5.650 | 21.1 | WS|C | WSC 71.4% | 28.6 | 0.0 | 0.0 | 71.4 | 0.0 | 0.0 | 0.340 | 0.319 | 0.340 | 0.681 |
| PERFORMATIVE_LEGIBILITY | OR | 0.2 | 0.808 | 0.09788 | 5.054 | 89.9 | WC|S | WC 90.7% | 90.7 | 1.6 | 1.6 | 6.0 | 0.0 | 0.0 | 0.328 | 0.344 | 0.328 | 0.656 |
| PERFORMATIVE_LEGIBILITY | OR | 0.4 | 0.825 | 0.07451 | 4.595 | 89.3 | WC|S | WC 91.1% | 91.1 | 1.7 | 1.7 | 5.5 | 0.0 | 0.0 | 0.316 | 0.369 | 0.316 | 0.631 |
| PERFORMATIVE_LEGIBILITY | OR | 0.6 | 0.842 | 0.04859 | 3.806 | 80.3 | WC|S | WC 64.5% | 64.5 | 7.9 | 7.9 | 12.2 | 0.0 | 7.4 | 0.302 | 0.396 | 0.302 | 0.604 |
| PERFORMATIVE_LEGIBILITY | OR | 0.8 | 0.863 | 0.02813 | 3.691 | 79.0 | WC|S | WC 60.2% | 60.2 | 6.8 | 6.8 | 15.6 | 0.0 | 10.5 | 0.287 | 0.425 | 0.287 | 0.575 |
| PERFORMATIVE_LEGIBILITY | OR | 1.0 | 0.905 | 0.01482 | 4.053 | 16.4 | WS|C | none 83.6% | 0.0 | 4.8 | 4.8 | 6.9 | 0.0 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| PERFORMATIVE_LEGIBILITY | AND | 0.0 | 0.789 | 0.11991 | 5.733 | 21.1 | W|SC | WSC 71.4% | 28.6 | 0.0 | 0.0 | 71.4 | 0.0 | 0.0 | 0.340 | 0.319 | 0.340 | 0.681 |
| PERFORMATIVE_LEGIBILITY | AND | 0.2 | 0.808 | 0.09788 | 5.207 | 89.9 | WC|S | WC 90.7% | 90.7 | 1.6 | 1.6 | 6.0 | 0.0 | 0.0 | 0.328 | 0.344 | 0.328 | 0.656 |
| PERFORMATIVE_LEGIBILITY | AND | 0.4 | 0.825 | 0.07451 | 4.755 | 89.3 | WC|S | WC 91.1% | 91.1 | 1.7 | 1.7 | 5.5 | 0.0 | 0.0 | 0.316 | 0.369 | 0.316 | 0.631 |
| PERFORMATIVE_LEGIBILITY | AND | 0.6 | 0.842 | 0.04859 | 3.897 | 80.3 | WC|S | WC 64.5% | 64.5 | 7.9 | 7.9 | 12.2 | 0.0 | 7.4 | 0.302 | 0.396 | 0.302 | 0.604 |
| PERFORMATIVE_LEGIBILITY | AND | 0.8 | 0.863 | 0.02813 | 3.767 | 79.0 | WC|S | WC 60.2% | 60.2 | 6.8 | 6.8 | 15.6 | 0.0 | 10.5 | 0.287 | 0.425 | 0.287 | 0.575 |
| PERFORMATIVE_LEGIBILITY | AND | 1.0 | 0.905 | 0.01482 | 4.123 | 16.4 | W|SC | none 83.6% | 0.0 | 4.8 | 4.8 | 6.9 | 0.0 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| MECHANISM_SIMPLIFICATION | LITERACY | 0.0 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| MECHANISM_SIMPLIFICATION | LITERACY | 0.2 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| MECHANISM_SIMPLIFICATION | LITERACY | 0.4 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| MECHANISM_SIMPLIFICATION | LITERACY | 0.6 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| MECHANISM_SIMPLIFICATION | LITERACY | 0.8 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| MECHANISM_SIMPLIFICATION | LITERACY | 1.0 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| MECHANISM_SIMPLIFICATION | MAJORITY | 0.0 | 0.800 | 0.12297 | 20.388 | 26.0 | WC | WSC 74.0% | 26.0 | 0.0 | 0.0 | 74.0 | 20.0 | 0.0 | 0.304 | 0.391 | 0.304 | 0.609 |
| MECHANISM_SIMPLIFICATION | MAJORITY | 0.2 | 0.793 | 0.14752 | 14.740 | 27.7 | WC | WSC 72.3% | 27.7 | 0.0 | 0.0 | 72.3 | 20.7 | 0.0 | 0.310 | 0.381 | 0.310 | 0.619 |
| MECHANISM_SIMPLIFICATION | MAJORITY | 0.4 | 0.785 | 0.15618 | 14.795 | 100.0 | WC|S | WSC 70.4% | 29.6 | 0.0 | 0.0 | 70.4 | 21.5 | 0.0 | 0.315 | 0.370 | 0.315 | 0.630 |
| MECHANISM_SIMPLIFICATION | MAJORITY | 0.6 | 0.777 | 0.15164 | 13.380 | 31.7 | WC|S | WSC 68.3% | 31.7 | 0.0 | 0.0 | 68.3 | 22.3 | 0.0 | 0.321 | 0.358 | 0.321 | 0.642 |
| MECHANISM_SIMPLIFICATION | MAJORITY | 0.8 | 0.768 | 0.14672 | 7.914 | 33.9 | W|SC | WSC 66.1% | 33.9 | 0.0 | 0.0 | 66.1 | 23.2 | 0.0 | 0.327 | 0.346 | 0.327 | 0.654 |
| MECHANISM_SIMPLIFICATION | MAJORITY | 1.0 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| MECHANISM_SIMPLIFICATION | XOR | 0.0 | 0.691 | 0.08721 | 8.204 | 38.8 | WC | WC 45.3% | 45.3 | 7.7 | 7.7 | 39.3 | 0.0 | 0.0 | 0.317 | 0.365 | 0.317 | 0.634 |
| MECHANISM_SIMPLIFICATION | XOR | 0.2 | 0.696 | 0.08695 | 7.968 | 39.6 | WC | WC 45.8% | 45.8 | 7.5 | 7.5 | 39.2 | 0.0 | 0.0 | 0.322 | 0.355 | 0.322 | 0.645 |
| MECHANISM_SIMPLIFICATION | XOR | 0.4 | 0.702 | 0.08635 | 7.458 | 26.2 | WC|S | WC 46.5% | 46.5 | 7.3 | 7.3 | 38.9 | 0.0 | 0.0 | 0.328 | 0.343 | 0.328 | 0.657 |
| MECHANISM_SIMPLIFICATION | XOR | 0.6 | 0.711 | 0.09779 | 7.436 | 42.7 | WC | WC 61.7% | 61.7 | 0.0 | 0.0 | 38.3 | 0.0 | 0.0 | 0.334 | 0.332 | 0.334 | 0.668 |
| MECHANISM_SIMPLIFICATION | XOR | 0.8 | 0.726 | 0.13207 | 6.564 | 27.4 | W|SC | WSC 55.8% | 30.2 | 7.0 | 7.0 | 55.8 | 0.0 | 0.0 | 0.335 | 0.329 | 0.335 | 0.671 |
| MECHANISM_SIMPLIFICATION | XOR | 1.0 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| MECHANISM_SIMPLIFICATION | OR | 0.0 | 0.789 | 0.11991 | 5.650 | 21.1 | WS|C | WSC 71.4% | 28.6 | 0.0 | 0.0 | 71.4 | 0.0 | 0.0 | 0.340 | 0.319 | 0.340 | 0.681 |
| MECHANISM_SIMPLIFICATION | OR | 0.2 | 0.779 | 0.14014 | 6.348 | 22.1 | WS|C | WSC 68.8% | 26.3 | 2.4 | 2.4 | 68.8 | 0.0 | 0.0 | 0.338 | 0.324 | 0.338 | 0.676 |
| MECHANISM_SIMPLIFICATION | OR | 0.4 | 0.770 | 0.14808 | 6.696 | 23.0 | WS|C | WSC 66.7% | 26.7 | 3.3 | 3.3 | 66.7 | 0.0 | 0.0 | 0.336 | 0.327 | 0.336 | 0.673 |
| MECHANISM_SIMPLIFICATION | OR | 0.6 | 0.764 | 0.14445 | 7.052 | 23.6 | W|SC | WSC 65.1% | 26.4 | 4.2 | 4.2 | 65.1 | 0.0 | 0.0 | 0.335 | 0.330 | 0.335 | 0.670 |
| MECHANISM_SIMPLIFICATION | OR | 0.8 | 0.759 | 0.14218 | 7.401 | 24.1 | W|SC | WSC 64.0% | 25.6 | 5.2 | 5.2 | 64.0 | 0.0 | 0.0 | 0.334 | 0.332 | 0.334 | 0.668 |
| MECHANISM_SIMPLIFICATION | OR | 1.0 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| MECHANISM_SIMPLIFICATION | AND | 0.0 | 0.789 | 0.11991 | 5.733 | 21.1 | W|SC | WSC 71.4% | 28.6 | 0.0 | 0.0 | 71.4 | 0.0 | 0.0 | 0.340 | 0.319 | 0.340 | 0.681 |
| MECHANISM_SIMPLIFICATION | AND | 0.2 | 0.779 | 0.14014 | 6.387 | 22.1 | W|SC | WSC 68.8% | 26.3 | 2.4 | 2.4 | 68.8 | 0.0 | 0.0 | 0.338 | 0.324 | 0.338 | 0.676 |
| MECHANISM_SIMPLIFICATION | AND | 0.4 | 0.770 | 0.14808 | 6.689 | 23.0 | WS|C | WSC 66.7% | 26.7 | 3.3 | 3.3 | 66.7 | 0.0 | 0.0 | 0.336 | 0.327 | 0.336 | 0.673 |
| MECHANISM_SIMPLIFICATION | AND | 0.6 | 0.764 | 0.14445 | 7.000 | 23.6 | W|SC | WSC 65.1% | 26.4 | 4.2 | 4.2 | 65.1 | 0.0 | 0.0 | 0.335 | 0.330 | 0.335 | 0.670 |
| MECHANISM_SIMPLIFICATION | AND | 0.8 | 0.759 | 0.14218 | 7.308 | 24.1 | WS|C | WSC 64.0% | 25.6 | 5.2 | 5.2 | 64.0 | 0.0 | 0.0 | 0.334 | 0.332 | 0.334 | 0.668 |
| MECHANISM_SIMPLIFICATION | AND | 1.0 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | LITERACY | 0.0 | 0.758 | 0.14140 | 7.790 | 0.0 | none | WSC 63.7% | 12.1 | 12.1 | 12.1 | 63.7 | 0.0 | 0.0 | 0.333 | 0.333 | 0.333 | 0.667 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | LITERACY | 0.2 | 0.737 | 0.14059 | 6.965 | 26.3 | WS|C | WSC 63.3% | 36.7 | 0.0 | 0.0 | 63.3 | 0.0 | 0.0 | 0.348 | 0.304 | 0.348 | 0.696 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | LITERACY | 0.4 | 0.711 | 0.13795 | 6.249 | 62.1 | WC | WSC 62.1% | 37.9 | 0.0 | 0.0 | 62.1 | 0.0 | 0.0 | 0.365 | 0.271 | 0.365 | 0.729 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | LITERACY | 0.6 | 0.674 | 0.08754 | 5.221 | 92.4 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.383 | 0.234 | 0.383 | 0.766 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | LITERACY | 0.8 | 0.615 | 0.03812 | 3.497 | 93.6 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.403 | 0.193 | 0.403 | 0.807 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | LITERACY | 1.0 | 0.500 | 0.00000 | 2.199 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.426 | 0.148 | 0.426 | 0.852 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | MAJORITY | 0.0 | 0.800 | 0.12297 | 20.388 | 26.0 | WC | WSC 74.0% | 26.0 | 0.0 | 0.0 | 74.0 | 20.0 | 0.0 | 0.304 | 0.391 | 0.304 | 0.609 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | MAJORITY | 0.2 | 0.767 | 0.15533 | 18.192 | 23.3 | WC | WSC 70.4% | 29.6 | 0.0 | 0.0 | 70.4 | 23.3 | 0.0 | 0.321 | 0.358 | 0.321 | 0.642 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | MAJORITY | 0.4 | 0.729 | 0.14094 | 14.562 | 93.5 | WC | WSC 66.4% | 33.6 | 0.0 | 0.0 | 66.4 | 27.1 | 0.0 | 0.340 | 0.321 | 0.340 | 0.679 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | MAJORITY | 0.6 | 0.682 | 0.08707 | 10.736 | 61.7 | WC | WC 68.2% | 100.0 | 0.0 | 0.0 | 0.0 | 31.8 | 0.0 | 0.363 | 0.275 | 0.363 | 0.725 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | MAJORITY | 0.8 | 0.617 | 0.03811 | 5.572 | 55.7 | WC | WC 61.7% | 100.0 | 0.0 | 0.0 | 0.0 | 38.3 | 0.0 | 0.391 | 0.217 | 0.391 | 0.783 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | MAJORITY | 1.0 | 0.500 | 0.00000 | 2.199 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.426 | 0.148 | 0.426 | 0.852 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | XOR | 0.0 | 0.691 | 0.08721 | 8.204 | 38.8 | WC | WC 45.3% | 45.3 | 7.7 | 7.7 | 39.3 | 0.0 | 0.0 | 0.317 | 0.365 | 0.317 | 0.634 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | XOR | 0.2 | 0.661 | 0.07959 | 6.856 | 43.8 | WC | WC 64.1% | 64.1 | 0.0 | 0.0 | 35.9 | 0.0 | 0.0 | 0.335 | 0.330 | 0.335 | 0.670 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | XOR | 0.4 | 0.636 | 0.07298 | 5.323 | 81.6 | WC | WC 67.1% | 67.1 | 0.0 | 0.0 | 32.9 | 0.0 | 0.0 | 0.358 | 0.283 | 0.358 | 0.717 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | XOR | 0.6 | 0.617 | 0.06281 | 4.794 | 69.0 | WC | WC 69.8% | 69.8 | 0.0 | 0.0 | 30.2 | 0.0 | 0.0 | 0.389 | 0.223 | 0.389 | 0.777 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | XOR | 0.8 | 0.591 | 0.03305 | 3.322 | 89.2 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.411 | 0.177 | 0.411 | 0.823 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | XOR | 1.0 | 0.500 | 0.00000 | 2.199 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.426 | 0.148 | 0.426 | 0.852 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | OR | 0.0 | 0.789 | 0.11991 | 5.650 | 21.1 | WS|C | WSC 71.4% | 28.6 | 0.0 | 0.0 | 71.4 | 0.0 | 0.0 | 0.340 | 0.319 | 0.340 | 0.681 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | OR | 0.2 | 0.756 | 0.14680 | 5.651 | 24.4 | WS|C | WSC 67.7% | 32.3 | 0.0 | 0.0 | 67.7 | 0.0 | 0.0 | 0.354 | 0.292 | 0.354 | 0.708 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | OR | 0.4 | 0.719 | 0.13576 | 5.261 | 92.2 | WC | WSC 64.2% | 35.8 | 0.0 | 0.0 | 64.2 | 0.0 | 0.0 | 0.367 | 0.265 | 0.367 | 0.735 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | OR | 0.6 | 0.677 | 0.08732 | 4.776 | 92.7 | WC | WC 78.6% | 78.6 | 0.0 | 0.0 | 21.4 | 0.0 | 0.0 | 0.384 | 0.233 | 0.384 | 0.768 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | OR | 0.8 | 0.616 | 0.03812 | 3.491 | 93.7 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.404 | 0.193 | 0.404 | 0.807 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | OR | 1.0 | 0.500 | 0.00000 | 2.199 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.426 | 0.148 | 0.426 | 0.852 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | AND | 0.0 | 0.789 | 0.11991 | 5.733 | 21.1 | W|SC | WSC 71.4% | 28.6 | 0.0 | 0.0 | 71.4 | 0.0 | 0.0 | 0.340 | 0.319 | 0.340 | 0.681 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | AND | 0.2 | 0.756 | 0.14680 | 5.651 | 24.4 | WS|C | WSC 67.7% | 32.3 | 0.0 | 0.0 | 67.7 | 0.0 | 0.0 | 0.354 | 0.292 | 0.354 | 0.708 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | AND | 0.4 | 0.719 | 0.13576 | 5.261 | 92.2 | WC | WSC 64.2% | 35.8 | 0.0 | 0.0 | 64.2 | 0.0 | 0.0 | 0.367 | 0.265 | 0.367 | 0.735 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | AND | 0.6 | 0.677 | 0.08732 | 4.776 | 92.7 | WC | WC 78.6% | 78.6 | 0.0 | 0.0 | 21.4 | 0.0 | 0.0 | 0.384 | 0.233 | 0.384 | 0.768 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | AND | 0.8 | 0.616 | 0.03812 | 3.491 | 93.7 | WC | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.404 | 0.193 | 0.404 | 0.807 |
| LEGIBILITY_PLUS_DIRECT_COUPLING | AND | 1.0 | 0.500 | 0.00000 | 2.199 | 0.0 | none | WC 100.0% | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.426 | 0.148 | 0.426 | 0.852 |
