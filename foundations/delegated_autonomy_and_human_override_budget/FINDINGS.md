# Findings: Delegated Autonomy and Human Override Budget (W, S, C)

Wave 154. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, p = (1-2eps) x + eps, exact minimal cm inferred from each TPM, 90 systems (3 override regimes x 5 S gates x u in {0, 0.1, 0.25, 0.5, 0.75, 1.0}). Max stationary residual 2.0e-15. No exceptions, warnings or non-finite values. At u = 0 all three regimes are identical (pure algorithmic mediation: W' , C' <- S), as designed. The u = 0 baseline reproduces Wave 151 r = 0 exactly (mean aS 46.9%, E_phi_s 0.09064, TM strict 28.5%).

Override rules (S' <- gate(W, C); MAJ = MAJ(W, S, C)):
- HUMAN_ON_THE_LOOP_OVERRIDE: W' <- (1-u) S + u C; C' <- (1-u) S + u W (both humans rubber-stamp S with prob 1-u, else override and coordinate on each other)
- ASYMMETRIC_SINGLE_APPROVER: W' <- S; C' <- (1-u) S + u W (only C, the designated approver, overrides; W always follows S)
- VETO_ONLY_OVERRIDE: W', C' <- S (1-u) (S = 1 is vetoed down to 0 with prob u; S = 0 always accepted)

E_phi_WC is the pi-weighted phi of the human-only complex {W, C} as reported by Substrate.complexes (0 when {W, C} is not a complex).

## Answers

**Q1 (HUMAN_ON_THE_LOOP_OVERRIDE): u* = 1.0 on the tested grid.** Strict TRUE_MACRO is eliminated in every gate only at u = 1.0 (TM strict 0.0% in all 5 gates; mean 75.0% at u = 0.75). The human causal share condition is not binding: alpha_H > 0.5 at every u, including the u = 0 baseline (mean 53.1%, minimum 50.6% for XOR), and rises monotonically to a mean of 80.3% at u = 1.0 (LITERACY 85.2%, AND/OR 84.2%, XOR 75.2%, MAJ 72.8%). The strict macro mass is strongly non-monotone: mean 28.5% -> 78.3% -> 94.8% -> 21.4% -> 75.0% -> 0.0%. Partial override therefore *strengthens* macro co-option rather than weakening it; only a full override budget removes it. At u = 1.0, S loses all outgoing edges, the human-only complex {W, C} is present in 100% of stationary mass in every gate (E_phi_WC 0.148), and phi_s = 0: the triad splits into a human dyad plus a driven S. Caveat: the grid has no point between 0.75 and 1.0, so a threshold inside (0.75, 1.0] cannot be excluded.

**Q2 (ASYMMETRIC_SINGLE_APPROVER): it does not protect the triad, and it does not marginalize W either; it marginalizes the approver C.** The human-only complex {W, C} never appears (0.0% mass at every u and gate), and S stays in some complex in about half the stationary mass (mean 51-58% for u > 0). Strict TRUE_MACRO persists: mean 40.5% at u = 1.0, and 100% for LITERACY at every u >= 0.1; XOR 62.5% at u = 1.0 with WSC dominant in 100% of mass. Causal shares move the opposite way from the marginalization hypothesis: W, which only follows S, gains share because the approver C starts reading W (mean alpha_W 26.5% -> 41.1%), while the approver C stays flat or falls (mean alpha_C 26.5% -> 26.7%, dipping to 24.8% at u = 0.5). At u = 1.0 alpha_W > alpha_C in every gate (LITERACY 42.4/26.8, AND/OR 45.1/26.8, XOR 36.0/28.4, MAJ 37.2/24.4). Complex support shifts from {S, C} at low u (mean SC 21.5% at u = 0.1) to {W, S} at high u (mean WS 15.3% at u = 1.0): the single approver turns the triad into an S-mediated chain W -> S -> ... -> C -> W rather than a human dyad.

**Q3 (VETO_ONLY_OVERRIDE): co-option breaks only at u = 1.0, by collapse rather than by human coordination, and partial veto budgets diverge by gate.** For u < 1 the veto never produces a human-only complex (WC 0.0%), and mean strict TM stays between 25.5% and 39.9%. Gate divergence is clear: AND stays low (TM strict 9.9-12.2% for u in [0.1, 0.75]); OR rises from 16.4% to 77.8% at u = 0.75 (WSC dominant 65.2%); XOR stays high (69.0-90.5%) with WSC dominant; LITERACY spikes to 80.5% at u = 0.5; MAJ falls to 0.0% by u = 0.75. At u = 1.0 both humans are pinned to 0, so TM strict = 0 in all gates and 98.1% of stationary mass has no complex (MAJ keeps an S-only complex in 9.5%), with E_Phi falling to a mean of 0.110. Veto removes the macro but leaves the algorithm's causal share high: mean alpha_S 43.1% at u = 1.0, 50.0% for XOR and 50.9% for MAJ (alpha_H = 49.1% < 0.5 for MAJ). So a veto-only budget does not restore human causal share the way symmetric override does (HOTL mean alpha_S 19.7% at u = 1.0).

**Q4 (PyPhi 2.0 audit):** 90/90 systems completed; 0 exceptions, 0 warnings, 0 non-finite values; max stationary residual 2.04e-15. cm = ones vs minimal cm was checked on all 90 systems (not only a subset): phi_s is identical everywhere (max |delta phi_s| = 0). Phi differs in 4 systems, all MAJ: u = 0 in all three regimes (|delta Phi| = 2.035) and ASYMMETRIC_SINGLE_APPROVER MAJ u = 1.0 (|delta Phi| = 0.931). This is the known cm over-specification sensitivity already reproduced in repros/repro_wave107_cm_overspecification_changes_phi.py (declaring unused edges changes the Phi-structure), so no new reproducer was written.

# Wave 154 means over 5 S gates

| regime | u | aW | aS | aC | aH | P(W=C) | E_phi_s | E_Phi | E_phi_WC | TM strict | TM lenient | WC complex | SC complex | WS complex | WSC | S only | S in complex | empty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HUMAN_ON_THE_LOOP_OVERRIDE | 0.0 | 26.5% | 46.9% | 26.5% | 53.1% | 0.905 | 0.09064 | 5.698 | 0.00000 | 28.5% | 35.7% | 0.0% | 2.9% | 2.9% | 44.0% | 0.0% | 49.6% | 50.4% |
| HUMAN_ON_THE_LOOP_OVERRIDE | 0.1 | 27.9% | 44.2% | 27.9% | 55.8% | 0.862 | 0.10477 | 6.054 | 0.01536 | 78.3% | 78.3% | 41.3% | 5.6% | 5.6% | 43.2% | 2.5% | 57.0% | 4.2% |
| HUMAN_ON_THE_LOOP_OVERRIDE | 0.25 | 29.9% | 40.2% | 29.9% | 59.8% | 0.822 | 0.10911 | 7.758 | 0.06306 | 94.8% | 94.8% | 59.1% | 3.3% | 3.3% | 34.3% | 3.0% | 44.0% | 0.0% |
| HUMAN_ON_THE_LOOP_OVERRIDE | 0.5 | 32.7% | 34.6% | 32.7% | 65.4% | 0.765 | 0.11828 | 9.553 | 0.07112 | 21.4% | 21.4% | 28.1% | 4.0% | 4.0% | 63.9% | 4.0% | 75.9% | 0.0% |
| HUMAN_ON_THE_LOOP_OVERRIDE | 0.75 | 36.4% | 27.2% | 36.4% | 72.8% | 0.687 | 0.10293 | 7.043 | 0.19721 | 75.0% | 75.0% | 42.2% | 0.0% | 0.0% | 57.8% | 5.6% | 63.4% | 0.0% |
| HUMAN_ON_THE_LOOP_OVERRIDE | 1.0 | 40.1% | 19.7% | 40.1% | 80.3% | 0.500 | 0.00000 | 3.624 | 0.14800 | 0.0% | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% | 10.0% | 10.0% | 0.0% |
| ASYMMETRIC_SINGLE_APPROVER | 0.0 | 26.5% | 46.9% | 26.5% | 53.1% | 0.905 | 0.09064 | 5.698 | 0.00000 | 28.5% | 35.7% | 0.0% | 2.9% | 2.9% | 44.0% | 0.0% | 49.6% | 50.4% |
| ASYMMETRIC_SINGLE_APPROVER | 0.1 | 28.1% | 45.9% | 26.0% | 54.1% | 0.879 | 0.08966 | 5.134 | 0.00000 | 44.1% | 44.1% | 0.0% | 21.5% | 5.3% | 30.0% | 1.2% | 58.1% | 41.9% |
| ASYMMETRIC_SINGLE_APPROVER | 0.25 | 30.5% | 44.1% | 25.4% | 55.9% | 0.847 | 0.08765 | 5.078 | 0.00000 | 35.7% | 35.7% | 0.0% | 18.3% | 5.7% | 29.5% | 2.7% | 56.2% | 43.8% |
| ASYMMETRIC_SINGLE_APPROVER | 0.5 | 34.4% | 40.8% | 24.8% | 59.2% | 0.800 | 0.04817 | 4.879 | 0.00000 | 50.1% | 50.1% | 0.0% | 21.3% | 7.8% | 22.6% | 3.2% | 54.9% | 45.1% |
| ASYMMETRIC_SINGLE_APPROVER | 0.75 | 37.8% | 36.8% | 25.5% | 63.2% | 0.751 | 0.08715 | 4.695 | 0.00000 | 47.0% | 47.0% | 0.0% | 1.4% | 13.1% | 34.8% | 2.0% | 51.3% | 48.7% |
| ASYMMETRIC_SINGLE_APPROVER | 1.0 | 41.1% | 32.2% | 26.7% | 67.8% | 0.700 | 0.07394 | 3.278 | 0.00000 | 40.5% | 40.5% | 0.0% | 0.0% | 15.3% | 33.4% | 2.3% | 51.1% | 48.9% |
| VETO_ONLY_OVERRIDE | 0.0 | 26.5% | 46.9% | 26.5% | 53.1% | 0.905 | 0.09064 | 5.698 | 0.00000 | 28.5% | 35.7% | 0.0% | 2.9% | 2.9% | 44.0% | 0.0% | 49.6% | 50.4% |
| VETO_ONLY_OVERRIDE | 0.1 | 26.8% | 46.4% | 26.8% | 53.6% | 0.857 | 0.09073 | 5.476 | 0.00000 | 26.5% | 32.6% | 0.0% | 6.0% | 6.0% | 40.7% | 0.0% | 52.7% | 47.3% |
| VETO_ONLY_OVERRIDE | 0.25 | 27.3% | 45.4% | 27.3% | 54.6% | 0.830 | 0.09200 | 5.529 | 0.00000 | 25.5% | 31.4% | 0.0% | 6.0% | 6.0% | 40.4% | 2.1% | 54.4% | 45.6% |
| VETO_ONLY_OVERRIDE | 0.5 | 28.0% | 44.0% | 28.0% | 56.0% | 0.835 | 0.09581 | 4.570 | 0.00000 | 39.9% | 44.9% | 0.0% | 5.3% | 5.3% | 43.9% | 2.2% | 56.8% | 43.2% |
| VETO_ONLY_OVERRIDE | 0.75 | 28.4% | 43.2% | 28.4% | 56.8% | 0.866 | 0.05846 | 2.227 | 0.00000 | 33.8% | 37.1% | 0.0% | 3.5% | 3.5% | 42.3% | 2.3% | 51.5% | 48.5% |
| VETO_ONLY_OVERRIDE | 1.0 | 28.5% | 43.1% | 28.5% | 56.9% | 0.905 | 0.00000 | 0.110 | 0.00000 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 1.9% | 1.9% | 98.1% |

# Wave 154 compact table (all 90 systems)

| Regime | Gate | u | P(W=C) | E[phi_s] | E[Phi] | E[phi_WC] | TM strict % | TM lenient % | dominant complex | CG* | WC % | SC % | WS % | S-in % | aW | aS | aC | aH |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HUMAN_ON_THE_LOOP_OVERRIDE | LITERACY | 0.0 | 0.905 | 0.16717 | 4.388 | 0.00000 | 9.5 | 9.5 | WSC 90.5% | SC | 0.0 | 0.0 | 0.0 | 90.5 | 0.273 | 0.454 | 0.273 | 0.546 |
| HUMAN_ON_THE_LOOP_OVERRIDE | LITERACY | 0.1 | 0.849 | 0.16448 | 4.819 | 0.00000 | 70.2 | 70.2 | WSC 84.9% | WC|S | 0.0 | 7.5 | 7.5 | 100.0 | 0.286 | 0.429 | 0.286 | 0.571 |
| HUMAN_ON_THE_LOOP_OVERRIDE | LITERACY | 0.25 | 0.807 | 0.14986 | 5.532 | 0.02241 | 100.0 | 100.0 | WSC 61.1% | WC|S | 19.5 | 9.7 | 9.7 | 80.5 | 0.306 | 0.389 | 0.306 | 0.611 |
| HUMAN_ON_THE_LOOP_OVERRIDE | LITERACY | 0.5 | 0.758 | 0.14140 | 7.790 | 0.04228 | 0.0 | 0.0 | WSC 63.7% | none | 12.1 | 12.1 | 12.1 | 87.9 | 0.333 | 0.333 | 0.333 | 0.667 |
| HUMAN_ON_THE_LOOP_OVERRIDE | LITERACY | 0.75 | 0.694 | 0.11496 | 5.958 | 0.18933 | 91.7 | 91.7 | WSC 61.1% | WC | 38.9 | 0.0 | 0.0 | 61.1 | 0.374 | 0.253 | 0.374 | 0.747 |
| HUMAN_ON_THE_LOOP_OVERRIDE | LITERACY | 1.0 | 0.500 | 0.00000 | 2.199 | 0.14800 | 0.0 | 0.0 | WC 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.426 | 0.148 | 0.426 | 0.852 |
| HUMAN_ON_THE_LOOP_OVERRIDE | AND | 0.0 | 0.905 | 0.01482 | 4.123 | 0.00000 | 16.4 | 34.5 | none 83.6% | W|SC | 0.0 | 4.8 | 4.8 | 16.4 | 0.274 | 0.453 | 0.274 | 0.547 |
| HUMAN_ON_THE_LOOP_OVERRIDE | AND | 0.1 | 0.863 | 0.02813 | 3.767 | 0.02350 | 79.0 | 79.0 | WC 60.2% | WC|S | 60.2 | 6.8 | 6.8 | 29.3 | 0.287 | 0.425 | 0.287 | 0.575 |
| HUMAN_ON_THE_LOOP_OVERRIDE | AND | 0.25 | 0.833 | 0.06388 | 4.375 | 0.09356 | 94.8 | 94.8 | WC 85.2% | WC|S | 85.2 | 1.7 | 1.7 | 14.8 | 0.309 | 0.382 | 0.309 | 0.618 |
| HUMAN_ON_THE_LOOP_OVERRIDE | AND | 0.5 | 0.789 | 0.11991 | 5.733 | 0.06543 | 21.1 | 21.1 | WSC 71.4% | W|SC | 28.6 | 0.0 | 0.0 | 71.4 | 0.340 | 0.319 | 0.340 | 0.681 |
| HUMAN_ON_THE_LOOP_OVERRIDE | AND | 0.75 | 0.714 | 0.11216 | 4.068 | 0.16267 | 68.9 | 68.9 | WSC 65.7% | WC | 34.3 | 0.0 | 0.0 | 65.7 | 0.383 | 0.234 | 0.383 | 0.766 |
| HUMAN_ON_THE_LOOP_OVERRIDE | AND | 1.0 | 0.500 | 0.00000 | 3.128 | 0.14800 | 0.0 | 0.0 | WC 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.421 | 0.158 | 0.421 | 0.842 |
| HUMAN_ON_THE_LOOP_OVERRIDE | OR | 0.0 | 0.905 | 0.01482 | 4.053 | 0.00000 | 16.4 | 34.5 | none 83.6% | WS|C | 0.0 | 4.8 | 4.8 | 16.4 | 0.274 | 0.453 | 0.274 | 0.547 |
| HUMAN_ON_THE_LOOP_OVERRIDE | OR | 0.1 | 0.863 | 0.02813 | 3.691 | 0.02350 | 79.0 | 79.0 | WC 60.2% | WC|S | 60.2 | 6.8 | 6.8 | 29.3 | 0.287 | 0.425 | 0.287 | 0.575 |
| HUMAN_ON_THE_LOOP_OVERRIDE | OR | 0.25 | 0.833 | 0.06388 | 4.239 | 0.09356 | 94.8 | 94.8 | WC 85.2% | WC|S | 85.2 | 1.7 | 1.7 | 14.8 | 0.309 | 0.382 | 0.309 | 0.618 |
| HUMAN_ON_THE_LOOP_OVERRIDE | OR | 0.5 | 0.789 | 0.11991 | 5.650 | 0.06543 | 21.1 | 21.1 | WSC 71.4% | WS|C | 28.6 | 0.0 | 0.0 | 71.4 | 0.340 | 0.319 | 0.340 | 0.681 |
| HUMAN_ON_THE_LOOP_OVERRIDE | OR | 0.75 | 0.714 | 0.11216 | 4.068 | 0.16267 | 68.9 | 68.9 | WSC 65.7% | WC | 34.3 | 0.0 | 0.0 | 65.7 | 0.383 | 0.234 | 0.383 | 0.766 |
| HUMAN_ON_THE_LOOP_OVERRIDE | OR | 1.0 | 0.500 | 0.00000 | 3.128 | 0.14800 | 0.0 | 0.0 | WC 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.421 | 0.158 | 0.421 | 0.842 |
| HUMAN_ON_THE_LOOP_OVERRIDE | XOR | 0.0 | 0.905 | 0.20091 | 2.323 | 0.00000 | 90.5 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 0.0 | 90.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| HUMAN_ON_THE_LOOP_OVERRIDE | XOR | 0.1 | 0.860 | 0.24816 | 3.693 | 0.00000 | 77.0 | 77.0 | WSC 86.0% | WC|S | 0.0 | 7.0 | 7.0 | 100.0 | 0.269 | 0.461 | 0.269 | 0.539 |
| HUMAN_ON_THE_LOOP_OVERRIDE | XOR | 0.25 | 0.791 | 0.18325 | 5.473 | 0.00678 | 93.4 | 93.4 | WSC 79.1% | WC|S | 14.3 | 3.3 | 3.3 | 85.7 | 0.289 | 0.421 | 0.289 | 0.579 |
| HUMAN_ON_THE_LOOP_OVERRIDE | XOR | 0.5 | 0.691 | 0.08721 | 8.204 | 0.12239 | 38.8 | 38.8 | WC 45.3% | WC | 45.3 | 7.7 | 7.7 | 54.7 | 0.317 | 0.365 | 0.317 | 0.634 |
| HUMAN_ON_THE_LOOP_OVERRIDE | XOR | 0.75 | 0.592 | 0.06324 | 4.791 | 0.32095 | 78.6 | 78.6 | WC 70.4% | WC | 70.4 | 0.0 | 0.0 | 29.6 | 0.347 | 0.306 | 0.347 | 0.693 |
| HUMAN_ON_THE_LOOP_OVERRIDE | XOR | 1.0 | 0.500 | 0.00000 | 3.340 | 0.14800 | 0.0 | 0.0 | WC 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.376 | 0.248 | 0.376 | 0.752 |
| HUMAN_ON_THE_LOOP_OVERRIDE | MAJ | 0.0 | 0.905 | 0.05550 | 13.602 | 0.00000 | 9.5 | 9.5 | none 65.5% | W|SC | 0.0 | 4.8 | 4.8 | 34.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| HUMAN_ON_THE_LOOP_OVERRIDE | MAJ | 0.1 | 0.875 | 0.05496 | 14.300 | 0.02979 | 86.2 | 86.2 | WC 73.7% | WC|S | 86.2 | 0.0 | 0.0 | 26.3 | 0.264 | 0.472 | 0.264 | 0.528 |
| HUMAN_ON_THE_LOOP_OVERRIDE | MAJ | 0.25 | 0.848 | 0.08467 | 19.173 | 0.09901 | 91.3 | 91.3 | WC 76.0% | WC|S | 91.3 | 0.0 | 0.0 | 24.0 | 0.281 | 0.438 | 0.281 | 0.562 |
| HUMAN_ON_THE_LOOP_OVERRIDE | MAJ | 0.5 | 0.800 | 0.12297 | 20.388 | 0.06006 | 26.0 | 26.0 | WSC 74.0% | WC | 26.0 | 0.0 | 0.0 | 94.0 | 0.304 | 0.391 | 0.304 | 0.609 |
| HUMAN_ON_THE_LOOP_OVERRIDE | MAJ | 0.75 | 0.719 | 0.11215 | 16.328 | 0.15044 | 66.9 | 66.9 | WSC 66.9% | WC | 33.1 | 0.0 | 0.0 | 95.0 | 0.333 | 0.334 | 0.333 | 0.666 |
| HUMAN_ON_THE_LOOP_OVERRIDE | MAJ | 1.0 | 0.500 | 0.00000 | 6.323 | 0.14800 | 0.0 | 0.0 | WC 50.0% | none | 100.0 | 0.0 | 0.0 | 50.0 | 0.364 | 0.272 | 0.364 | 0.728 |
| ASYMMETRIC_SINGLE_APPROVER | LITERACY | 0.0 | 0.905 | 0.16717 | 4.388 | 0.00000 | 9.5 | 9.5 | WSC 90.5% | SC | 0.0 | 0.0 | 0.0 | 90.5 | 0.273 | 0.454 | 0.273 | 0.546 |
| ASYMMETRIC_SINGLE_APPROVER | LITERACY | 0.1 | 0.870 | 0.14869 | 4.312 | 0.00000 | 100.0 | 100.0 | WSC 51.1% | W|SC | 0.0 | 40.9 | 8.0 | 100.0 | 0.289 | 0.445 | 0.266 | 0.555 |
| ASYMMETRIC_SINGLE_APPROVER | LITERACY | 0.25 | 0.827 | 0.13039 | 4.393 | 0.00000 | 100.0 | 100.0 | WSC 55.7% | W|SC | 0.0 | 32.9 | 11.4 | 100.0 | 0.314 | 0.426 | 0.261 | 0.574 |
| ASYMMETRIC_SINGLE_APPROVER | LITERACY | 0.5 | 0.767 | 0.12098 | 4.019 | 0.00000 | 100.0 | 100.0 | WSC 58.2% | WS|C | 0.0 | 34.0 | 7.9 | 100.0 | 0.350 | 0.394 | 0.256 | 0.606 |
| ASYMMETRIC_SINGLE_APPROVER | LITERACY | 0.75 | 0.708 | 0.12700 | 3.517 | 0.00000 | 100.0 | 100.0 | WSC 57.2% | W|SC | 0.0 | 0.0 | 42.8 | 100.0 | 0.388 | 0.354 | 0.259 | 0.646 |
| ASYMMETRIC_SINGLE_APPROVER | LITERACY | 1.0 | 0.644 | 0.12009 | 2.132 | 0.00000 | 100.0 | 100.0 | WSC 54.1% | WS | 0.0 | 0.0 | 45.9 | 100.0 | 0.424 | 0.308 | 0.268 | 0.692 |
| ASYMMETRIC_SINGLE_APPROVER | AND | 0.0 | 0.905 | 0.01482 | 4.123 | 0.00000 | 16.4 | 34.5 | none 83.6% | W|SC | 0.0 | 4.8 | 4.8 | 16.4 | 0.274 | 0.453 | 0.274 | 0.547 |
| ASYMMETRIC_SINGLE_APPROVER | AND | 0.1 | 0.878 | 0.01449 | 3.264 | 0.00000 | 30.8 | 30.8 | none 69.2% | W|SC | 0.0 | 19.1 | 6.2 | 30.8 | 0.290 | 0.443 | 0.267 | 0.557 |
| ASYMMETRIC_SINGLE_APPROVER | AND | 0.25 | 0.851 | 0.01411 | 2.571 | 0.00000 | 27.7 | 27.7 | none 72.3% | SC | 0.0 | 15.8 | 7.8 | 27.7 | 0.316 | 0.423 | 0.261 | 0.577 |
| ASYMMETRIC_SINGLE_APPROVER | AND | 0.5 | 0.821 | 0.00473 | 2.170 | 0.00000 | 25.3 | 25.3 | none 74.7% | W|SC | 0.0 | 12.9 | 9.8 | 25.3 | 0.364 | 0.386 | 0.250 | 0.614 |
| ASYMMETRIC_SINGLE_APPROVER | AND | 0.75 | 0.798 | 0.00895 | 2.434 | 0.00000 | 14.0 | 14.0 | none 83.7% | WS | 0.0 | 0.5 | 11.5 | 16.3 | 0.406 | 0.338 | 0.257 | 0.662 |
| ASYMMETRIC_SINGLE_APPROVER | AND | 1.0 | 0.780 | 0.00426 | 2.386 | 0.00000 | 13.4 | 13.4 | none 84.9% | WS | 0.0 | 0.0 | 13.0 | 15.1 | 0.451 | 0.281 | 0.268 | 0.719 |
| ASYMMETRIC_SINGLE_APPROVER | OR | 0.0 | 0.905 | 0.01482 | 4.053 | 0.00000 | 16.4 | 34.5 | none 83.6% | WS|C | 0.0 | 4.8 | 4.8 | 16.4 | 0.274 | 0.453 | 0.274 | 0.547 |
| ASYMMETRIC_SINGLE_APPROVER | OR | 0.1 | 0.878 | 0.01449 | 3.264 | 0.00000 | 30.8 | 30.8 | none 69.2% | W|SC | 0.0 | 19.1 | 6.2 | 30.8 | 0.290 | 0.443 | 0.267 | 0.557 |
| ASYMMETRIC_SINGLE_APPROVER | OR | 0.25 | 0.851 | 0.01411 | 2.571 | 0.00000 | 27.7 | 27.7 | none 72.3% | SC | 0.0 | 15.8 | 7.8 | 27.7 | 0.316 | 0.423 | 0.261 | 0.577 |
| ASYMMETRIC_SINGLE_APPROVER | OR | 0.5 | 0.821 | 0.00473 | 2.170 | 0.00000 | 25.3 | 25.3 | none 74.7% | W|SC | 0.0 | 12.9 | 9.8 | 25.3 | 0.364 | 0.386 | 0.250 | 0.614 |
| ASYMMETRIC_SINGLE_APPROVER | OR | 0.75 | 0.798 | 0.00895 | 2.434 | 0.00000 | 14.0 | 14.0 | none 83.7% | WS | 0.0 | 0.5 | 11.5 | 16.3 | 0.406 | 0.338 | 0.257 | 0.662 |
| ASYMMETRIC_SINGLE_APPROVER | OR | 1.0 | 0.780 | 0.00426 | 2.422 | 0.00000 | 13.4 | 13.4 | none 84.9% | WS | 0.0 | 0.0 | 13.0 | 15.1 | 0.451 | 0.281 | 0.268 | 0.719 |
| ASYMMETRIC_SINGLE_APPROVER | XOR | 0.0 | 0.905 | 0.20091 | 2.323 | 0.00000 | 90.5 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 0.0 | 90.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| ASYMMETRIC_SINGLE_APPROVER | XOR | 0.1 | 0.882 | 0.22789 | 2.338 | 0.00000 | 36.4 | 36.4 | WSC 88.2% | WSC | 0.0 | 10.9 | 0.9 | 100.0 | 0.270 | 0.480 | 0.250 | 0.520 |
| ASYMMETRIC_SINGLE_APPROVER | XOR | 0.25 | 0.840 | 0.24510 | 2.341 | 0.00000 | 10.9 | 10.9 | WSC 84.0% | SC | 0.0 | 14.6 | 1.4 | 100.0 | 0.293 | 0.459 | 0.248 | 0.541 |
| ASYMMETRIC_SINGLE_APPROVER | XOR | 0.5 | 0.748 | 0.11040 | 2.266 | 0.00000 | 100.0 | 100.0 | WSC 49.7% | W|SC | 0.0 | 38.7 | 11.5 | 100.0 | 0.326 | 0.425 | 0.249 | 0.575 |
| ASYMMETRIC_SINGLE_APPROVER | XOR | 0.75 | 0.633 | 0.26698 | 1.925 | 0.00000 | 92.9 | 92.9 | WSC 100.0% | WSC | 0.0 | 0.0 | 0.0 | 100.0 | 0.346 | 0.391 | 0.263 | 0.609 |
| ASYMMETRIC_SINGLE_APPROVER | XOR | 1.0 | 0.500 | 0.22200 | 1.521 | 0.00000 | 62.5 | 62.5 | WSC 100.0% | WSC | 0.0 | 0.0 | 0.0 | 100.0 | 0.360 | 0.356 | 0.284 | 0.644 |
| ASYMMETRIC_SINGLE_APPROVER | MAJ | 0.0 | 0.905 | 0.05550 | 13.602 | 0.00000 | 9.5 | 9.5 | none 65.5% | W|SC | 0.0 | 4.8 | 4.8 | 34.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| ASYMMETRIC_SINGLE_APPROVER | MAJ | 0.1 | 0.886 | 0.04272 | 12.490 | 0.00000 | 22.8 | 22.8 | none 71.1% | WS|C | 0.0 | 17.5 | 5.2 | 28.9 | 0.267 | 0.486 | 0.247 | 0.514 |
| ASYMMETRIC_SINGLE_APPROVER | MAJ | 0.25 | 0.866 | 0.03455 | 13.516 | 0.00000 | 12.1 | 12.1 | none 74.5% | SC | 0.0 | 12.1 | 0.0 | 25.5 | 0.286 | 0.472 | 0.241 | 0.528 |
| ASYMMETRIC_SINGLE_APPROVER | MAJ | 0.5 | 0.840 | 0.00000 | 13.771 | 0.00000 | 0.0 | 0.0 | none 76.1% | none | 0.0 | 8.0 | 0.0 | 23.9 | 0.316 | 0.448 | 0.236 | 0.552 |
| ASYMMETRIC_SINGLE_APPROVER | MAJ | 0.75 | 0.818 | 0.02389 | 13.166 | 0.00000 | 14.3 | 14.3 | none 75.8% | WSC | 0.0 | 6.0 | 0.0 | 24.2 | 0.344 | 0.418 | 0.238 | 0.582 |
| ASYMMETRIC_SINGLE_APPROVER | MAJ | 1.0 | 0.797 | 0.01909 | 7.929 | 0.00000 | 13.3 | 13.3 | none 74.9% | WSC | 0.0 | 0.0 | 4.8 | 25.1 | 0.372 | 0.384 | 0.244 | 0.616 |
| VETO_ONLY_OVERRIDE | LITERACY | 0.0 | 0.905 | 0.16717 | 4.388 | 0.00000 | 9.5 | 9.5 | WSC 90.5% | SC | 0.0 | 0.0 | 0.0 | 90.5 | 0.273 | 0.454 | 0.273 | 0.546 |
| VETO_ONLY_OVERRIDE | LITERACY | 0.1 | 0.854 | 0.15566 | 4.121 | 0.00000 | 14.6 | 14.6 | WSC 85.4% | WS|C | 0.0 | 7.3 | 7.3 | 100.0 | 0.276 | 0.448 | 0.276 | 0.552 |
| VETO_ONLY_OVERRIDE | LITERACY | 0.25 | 0.831 | 0.14384 | 4.036 | 0.00000 | 16.9 | 16.9 | WSC 83.1% | WS | 0.0 | 8.4 | 8.4 | 100.0 | 0.282 | 0.436 | 0.282 | 0.564 |
| VETO_ONLY_OVERRIDE | LITERACY | 0.5 | 0.840 | 0.16783 | 3.260 | 0.00000 | 80.5 | 80.5 | WSC 84.0% | WSC | 0.0 | 8.0 | 8.0 | 100.0 | 0.291 | 0.417 | 0.291 | 0.583 |
| VETO_ONLY_OVERRIDE | LITERACY | 0.75 | 0.869 | 0.08466 | 1.760 | 0.00000 | 11.6 | 21.9 | WSC 76.5% | WS | 0.0 | 5.8 | 5.8 | 88.1 | 0.298 | 0.404 | 0.298 | 0.596 |
| VETO_ONLY_OVERRIDE | LITERACY | 1.0 | 0.905 | 0.00000 | 0.000 | 0.00000 | 0.0 | 0.0 | none 100.0% | none | 0.0 | 0.0 | 0.0 | 0.0 | 0.303 | 0.393 | 0.303 | 0.607 |
| VETO_ONLY_OVERRIDE | AND | 0.0 | 0.905 | 0.01482 | 4.123 | 0.00000 | 16.4 | 34.5 | none 83.6% | W|SC | 0.0 | 4.8 | 4.8 | 16.4 | 0.274 | 0.453 | 0.274 | 0.547 |
| VETO_ONLY_OVERRIDE | AND | 0.1 | 0.882 | 0.00393 | 2.964 | 0.00000 | 9.9 | 19.8 | none 86.4% | W|SC | 0.0 | 5.9 | 5.9 | 13.6 | 0.278 | 0.444 | 0.278 | 0.556 |
| VETO_ONLY_OVERRIDE | AND | 0.25 | 0.875 | 0.00117 | 2.424 | 0.00000 | 11.3 | 16.1 | none 87.0% | W|SC | 0.0 | 6.2 | 6.2 | 13.0 | 0.286 | 0.428 | 0.286 | 0.572 |
| VETO_ONLY_OVERRIDE | AND | 0.5 | 0.878 | 0.00029 | 1.643 | 0.00000 | 12.2 | 14.0 | none 87.6% | W|SC | 0.0 | 6.1 | 6.1 | 12.4 | 0.298 | 0.403 | 0.298 | 0.597 |
| VETO_ONLY_OVERRIDE | AND | 0.75 | 0.888 | 0.00000 | 0.876 | 0.00000 | 10.6 | 11.2 | none 89.4% | WS | 0.0 | 5.3 | 5.3 | 10.6 | 0.310 | 0.380 | 0.310 | 0.620 |
| VETO_ONLY_OVERRIDE | AND | 1.0 | 0.905 | 0.00000 | 0.000 | 0.00000 | 0.0 | 0.0 | none 100.0% | none | 0.0 | 0.0 | 0.0 | 0.0 | 0.327 | 0.346 | 0.327 | 0.654 |
| VETO_ONLY_OVERRIDE | OR | 0.0 | 0.905 | 0.01482 | 4.053 | 0.00000 | 16.4 | 34.5 | none 83.6% | WS|C | 0.0 | 4.8 | 4.8 | 16.4 | 0.274 | 0.453 | 0.274 | 0.547 |
| VETO_ONLY_OVERRIDE | OR | 0.1 | 0.807 | 0.02269 | 4.318 | 0.00000 | 19.3 | 40.1 | none 70.5% | WS|C | 0.0 | 9.6 | 9.6 | 29.5 | 0.275 | 0.450 | 0.275 | 0.550 |
| VETO_ONLY_OVERRIDE | OR | 0.25 | 0.741 | 0.04685 | 4.625 | 0.00000 | 25.9 | 50.5 | none 53.0% | W|SC | 0.0 | 12.9 | 12.9 | 47.0 | 0.280 | 0.440 | 0.280 | 0.560 |
| VETO_ONLY_OVERRIDE | OR | 0.5 | 0.770 | 0.10128 | 3.672 | 0.00000 | 23.0 | 45.9 | WSC 45.6% | W|SC | 0.0 | 11.5 | 11.5 | 68.6 | 0.289 | 0.423 | 0.289 | 0.577 |
| VETO_ONLY_OVERRIDE | OR | 0.75 | 0.842 | 0.12945 | 1.744 | 0.00000 | 77.8 | 77.8 | WSC 65.2% | WSC | 0.0 | 6.3 | 6.3 | 77.8 | 0.295 | 0.411 | 0.295 | 0.589 |
| VETO_ONLY_OVERRIDE | OR | 1.0 | 0.905 | 0.00000 | 0.000 | 0.00000 | 0.0 | 0.0 | none 100.0% | none | 0.0 | 0.0 | 0.0 | 0.0 | 0.298 | 0.405 | 0.298 | 0.595 |
| VETO_ONLY_OVERRIDE | XOR | 0.0 | 0.905 | 0.20091 | 2.323 | 0.00000 | 90.5 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 0.0 | 90.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| VETO_ONLY_OVERRIDE | XOR | 0.1 | 0.882 | 0.22470 | 2.283 | 0.00000 | 74.5 | 74.5 | WSC 88.2% | WSC | 0.0 | 0.0 | 0.0 | 88.2 | 0.257 | 0.486 | 0.257 | 0.514 |
| VETO_ONLY_OVERRIDE | XOR | 0.25 | 0.848 | 0.21802 | 2.230 | 0.00000 | 69.0 | 69.0 | WSC 84.8% | WSC | 0.0 | 0.0 | 0.0 | 84.8 | 0.261 | 0.478 | 0.261 | 0.522 |
| VETO_ONLY_OVERRIDE | XOR | 0.5 | 0.819 | 0.18138 | 1.811 | 0.00000 | 81.9 | 81.9 | WSC 81.9% | WSC | 0.0 | 0.0 | 0.0 | 81.9 | 0.264 | 0.473 | 0.264 | 0.527 |
| VETO_ONLY_OVERRIDE | XOR | 0.75 | 0.848 | 0.07682 | 0.989 | 0.00000 | 69.0 | 69.0 | WSC 69.0% | WSC | 0.0 | 0.0 | 0.0 | 69.0 | 0.261 | 0.477 | 0.261 | 0.523 |
| VETO_ONLY_OVERRIDE | XOR | 1.0 | 0.905 | 0.00000 | 0.000 | 0.00000 | 0.0 | 0.0 | none 100.0% | none | 0.0 | 0.0 | 0.0 | 0.0 | 0.250 | 0.500 | 0.250 | 0.500 |
| VETO_ONLY_OVERRIDE | MAJ | 0.0 | 0.905 | 0.05550 | 13.602 | 0.00000 | 9.5 | 9.5 | none 65.5% | W|SC | 0.0 | 4.8 | 4.8 | 34.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| VETO_ONLY_OVERRIDE | MAJ | 0.1 | 0.858 | 0.04666 | 13.696 | 0.00000 | 14.2 | 14.2 | none 67.9% | W|SC | 0.0 | 7.1 | 7.1 | 32.1 | 0.254 | 0.493 | 0.254 | 0.507 |
| VETO_ONLY_OVERRIDE | MAJ | 0.25 | 0.851 | 0.05015 | 14.332 | 0.00000 | 4.6 | 4.6 | none 72.6% | WS | 0.0 | 2.3 | 2.3 | 27.4 | 0.256 | 0.488 | 0.256 | 0.512 |
| VETO_ONLY_OVERRIDE | MAJ | 0.5 | 0.868 | 0.02829 | 12.463 | 0.00000 | 2.1 | 2.1 | none 78.8% | SC | 0.0 | 1.1 | 1.1 | 21.2 | 0.258 | 0.485 | 0.258 | 0.515 |
| VETO_ONLY_OVERRIDE | MAJ | 0.75 | 0.885 | 0.00137 | 5.767 | 0.00000 | 0.0 | 5.4 | none 87.9% | WS | 0.0 | 0.0 | 0.0 | 12.1 | 0.255 | 0.491 | 0.255 | 0.509 |
| VETO_ONLY_OVERRIDE | MAJ | 1.0 | 0.905 | 0.00000 | 0.552 | 0.00000 | 0.0 | 0.0 | none 90.5% | none | 0.0 | 0.0 | 0.0 | 9.5 | 0.246 | 0.509 | 0.246 | 0.491 |
