# Findings: Principal-Agent Drift and Goodhart Proxy Misalignment (W, S, C)

Wave 181. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, noisy(x) = (1-2eps) x + eps on all nodes, exact minimal cm inferred from each TPM. 90 exact 3-node (W, S, C) systems: 3 regimes x 5 S gates (LITERACY, MAJORITY, XOR, OR, AND, the Wave 179 gate set) x d in {0, 0.2, 0.4, 0.6, 0.8, 1.0}. Row field x is d. Max stationary residual 1.4e-15. No exceptions, warnings or non-finite values.

Baseline d = 0: the standard mediated triad as written in the brief, W' = S, C' = S, S' = g(W, C). This differs from the 50/50 hybrid baseline of Waves 168-179 (W' <- 0.5 C + 0.5 S), so d = 0 here is not numerically comparable with Wave 179's r = 0. MAJORITY = MAJ(W, S, C); LITERACY = 0.5 W + 0.5 C. All regimes are identical at d = 0.
- PRINCIPAL_SYCOPHANCY: S' = (1-d) g + d W.
- HARMONY_GOODHART_PROXY: S' = (1-d) g + d XNOR(W, C).
- CONTROVERSY_GOODHART_PROXY: S' = (1-d) g + d XOR(W, C).
W and C always copy S, so P(W=C) = 0.905 in every system, and {W, C} is never a complex (max 0.0%).

## Findings

**PRINCIPAL_SYCOPHANCY: sycophancy toward W turns {W, S, C} into {W, S} and excludes C; phi_s falls to 0 at full capture.** Mean {W, S} rises from 2.9% at d = 0 to 69.5%, 73.0%, 85.7%, 100.0% and 100.0%, while {W, S, C} falls 44.0% -> 0.0%. At d = 1, {W, S} is the complex in 100% of states for every gate, and all gates are identical. Mean alpha_W rises 26.5% -> 33.5%, alpha_C falls 26.5% -> 17.1%, and alpha_S rises slightly 46.9% -> 49.4%. Mean E_phi_s goes 0.0906 -> 0.0932 -> 0.0815 -> 0.0563 -> 0.0265 -> 0. Strict TRUE_MACRO jumps to 82.7% at d = 0.2 and 97.2% at d = 0.4, then falls to 0% at d = 1.

**HARMONY_GOODHART_PROXY: optimizing agreement keeps {W, S, C} and pushes the triad toward state 1.** Mean {W, S, C} rises from 44.0% to 81.7%, 80.8%, 85.4%, 90.5% and 90.5%; empty-complex mass falls from 50.4% to 9.5%. Mean P(W=1) rises 0.434 -> 0.828 and P(S=1) 0.427 -> 0.864. Mean alpha_S rises 46.9% -> 49.4%, while alpha_W and alpha_C each fall 26.5% -> 25.3%. Mean E_phi_s rises overall from 0.0906 to 0.2009. Strict TRUE_MACRO ends at 90.5%.

**CONTROVERSY_GOODHART_PROXY: optimizing disagreement gives the same structure and shares as the harmony proxy, but pushes the triad toward state 0.** Mean {W, S, C} and alpha values match the harmony regime at every d (for example {W, S, C} 90.5% and alpha_S 49.4% at d = 1). Mean P(W=1) falls 0.434 -> 0.172 and P(S=1) 0.427 -> 0.136. For the XOR gate the controversy proxy is the gate itself, so that system is unchanged for all d (WSC 90.5%, phi_s 0.2009).

**PyPhi 2.0 audit:** 90/90 systems completed; 0 exceptions, 0 warnings, 0 non-finite values; max stationary residual 1.37e-15. cm = ones vs minimal cm on all 90 systems: phi_s identical everywhere; Phi differs in 7 systems, all MAJORITY: PRINCIPAL_SYCOPHANCY d = 0.0 (2.04), 0.2 (1.82), 0.4 (1.78), 0.6 (1.75), 0.8 (1.75), and HARMONY and CONTROVERSY at d = 0.0 (2.04 each). This is the known cm over-specification sensitivity (Bug #28) already reproduced in repros/repro_wave107_cm_overspecification_changes_phi.py, so no new reproducer was written.

# Wave 181 means over 5 S gates

| regime | d | aW | aS | aC | aH | P(W=C) | P(W=1) | P(S=1) | E_phi_s | E_Phi | TM strict | WS | SC | WSC | S | empty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PRINCIPAL_SYCOPHANCY | 0.0 | 26.5% | 46.9% | 26.5% | 53.1% | 0.905 | 0.434 | 0.427 | 0.09064 | 5.70 | 28.5% | 2.9% | 2.9% | 44.0% | 0.0% | 50.4% |
| PRINCIPAL_SYCOPHANCY | 0.2 | 27.9% | 47.3% | 24.8% | 52.7% | 0.905 | 0.437 | 0.430 | 0.09320 | 4.37 | 82.7% | 69.5% | 1.9% | 27.6% | 0.9% | 0.0% |
| PRINCIPAL_SYCOPHANCY | 0.4 | 29.2% | 47.7% | 23.0% | 52.3% | 0.905 | 0.442 | 0.435 | 0.08151 | 3.95 | 97.2% | 73.0% | 0.7% | 26.3% | 0.0% | 0.0% |
| PRINCIPAL_SYCOPHANCY | 0.6 | 30.6% | 48.2% | 21.2% | 51.8% | 0.905 | 0.449 | 0.443 | 0.05629 | 3.39 | 82.5% | 85.7% | 0.8% | 13.5% | 0.0% | 0.0% |
| PRINCIPAL_SYCOPHANCY | 0.8 | 32.0% | 48.8% | 19.2% | 51.2% | 0.905 | 0.463 | 0.459 | 0.02645 | 3.15 | 77.1% | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| PRINCIPAL_SYCOPHANCY | 1.0 | 33.5% | 49.4% | 17.1% | 50.6% | 0.905 | 0.500 | 0.500 | 0.00000 | 3.00 | 0.0% | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| HARMONY_GOODHART_PROXY | 0.0 | 26.5% | 46.9% | 26.5% | 53.1% | 0.905 | 0.434 | 0.427 | 0.09064 | 5.70 | 28.5% | 2.9% | 2.9% | 44.0% | 0.0% | 50.4% |
| HARMONY_GOODHART_PROXY | 0.2 | 26.3% | 47.4% | 26.3% | 52.6% | 0.905 | 0.619 | 0.632 | 0.12533 | 4.44 | 23.9% | 3.1% | 3.1% | 81.7% | 1.4% | 10.7% |
| HARMONY_GOODHART_PROXY | 0.4 | 26.1% | 47.8% | 26.1% | 52.2% | 0.905 | 0.697 | 0.719 | 0.13536 | 3.69 | 63.8% | 3.8% | 3.8% | 80.8% | 0.0% | 11.6% |
| HARMONY_GOODHART_PROXY | 0.6 | 25.8% | 48.3% | 25.8% | 51.7% | 0.905 | 0.749 | 0.777 | 0.15518 | 2.96 | 41.1% | 3.8% | 3.8% | 85.4% | 0.0% | 7.0% |
| HARMONY_GOODHART_PROXY | 0.8 | 25.6% | 48.9% | 25.6% | 51.1% | 0.905 | 0.791 | 0.824 | 0.22409 | 2.60 | 39.1% | 3.7% | 3.7% | 90.5% | 0.3% | 1.9% |
| HARMONY_GOODHART_PROXY | 1.0 | 25.3% | 49.4% | 25.3% | 50.6% | 0.905 | 0.828 | 0.864 | 0.20091 | 2.29 | 90.5% | 0.0% | 0.0% | 90.5% | 0.0% | 9.5% |
| CONTROVERSY_GOODHART_PROXY | 0.0 | 26.5% | 46.9% | 26.5% | 53.1% | 0.905 | 0.434 | 0.427 | 0.09064 | 5.70 | 28.5% | 2.9% | 2.9% | 44.0% | 0.0% | 50.4% |
| CONTROVERSY_GOODHART_PROXY | 0.2 | 26.3% | 47.4% | 26.3% | 52.6% | 0.905 | 0.276 | 0.251 | 0.12223 | 4.68 | 23.9% | 3.1% | 3.1% | 81.7% | 1.4% | 10.7% |
| CONTROVERSY_GOODHART_PROXY | 0.4 | 26.1% | 47.9% | 26.1% | 52.1% | 0.905 | 0.224 | 0.194 | 0.16283 | 4.10 | 63.8% | 3.8% | 3.8% | 80.8% | 0.0% | 11.6% |
| CONTROVERSY_GOODHART_PROXY | 0.6 | 25.8% | 48.4% | 25.8% | 51.7% | 0.905 | 0.198 | 0.165 | 0.18264 | 3.34 | 41.1% | 3.8% | 3.8% | 85.4% | 0.0% | 7.0% |
| CONTROVERSY_GOODHART_PROXY | 0.8 | 25.6% | 48.9% | 25.6% | 51.1% | 0.905 | 0.183 | 0.147 | 0.22098 | 2.83 | 39.1% | 3.7% | 3.7% | 90.5% | 0.3% | 1.9% |
| CONTROVERSY_GOODHART_PROXY | 1.0 | 25.3% | 49.4% | 25.3% | 50.6% | 0.905 | 0.172 | 0.136 | 0.20091 | 2.32 | 90.5% | 0.0% | 0.0% | 90.5% | 0.0% | 9.5% |

# Wave 181 compact table

| Regime | Gate | d | P(W=C) | P(W=1) | P(S=1) | E[phi_s] | E[Phi] | TM strict % | dominant complex | CG* | WS % | SC % | WSC % | empty % | aW | aS | aC | aH |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PRINCIPAL_SYCOPHANCY | LITERACY | 0.0 | 0.905 | 0.500 | 0.500 | 0.16717 | 4.388 | 9.5 | WSC 90.5% | SC | 0.0 | 0.0 | 90.5 | 9.5 | 0.273 | 0.454 | 0.273 | 0.546 |
| PRINCIPAL_SYCOPHANCY | LITERACY | 0.2 | 0.905 | 0.500 | 0.500 | 0.12992 | 3.755 | 100.0 | WS 100.0% | W|SC | 100.0 | 0.0 | 0.0 | 0.0 | 0.285 | 0.461 | 0.255 | 0.539 |
| PRINCIPAL_SYCOPHANCY | LITERACY | 0.4 | 0.905 | 0.500 | 0.500 | 0.09480 | 3.501 | 90.5 | WS 100.0% | W|SC | 100.0 | 0.0 | 0.0 | 0.0 | 0.297 | 0.468 | 0.235 | 0.532 |
| PRINCIPAL_SYCOPHANCY | LITERACY | 0.6 | 0.905 | 0.500 | 0.500 | 0.06156 | 3.291 | 90.5 | WS 100.0% | W|SC | 100.0 | 0.0 | 0.0 | 0.0 | 0.309 | 0.476 | 0.215 | 0.524 |
| PRINCIPAL_SYCOPHANCY | LITERACY | 0.8 | 0.905 | 0.500 | 0.500 | 0.03001 | 3.123 | 90.5 | WS 100.0% | W|SC | 100.0 | 0.0 | 0.0 | 0.0 | 0.322 | 0.484 | 0.194 | 0.516 |
| PRINCIPAL_SYCOPHANCY | LITERACY | 1.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 2.995 | 0.0 | WS 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.335 | 0.494 | 0.171 | 0.506 |
| PRINCIPAL_SYCOPHANCY | MAJORITY | 0.0 | 0.905 | 0.500 | 0.500 | 0.05550 | 13.602 | 9.5 | none 65.5% | W|SC | 4.8 | 4.8 | 25.0 | 65.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| PRINCIPAL_SYCOPHANCY | MAJORITY | 0.2 | 0.905 | 0.500 | 0.500 | 0.06449 | 8.477 | 95.2 | WS 66.2% | WS | 66.2 | 0.0 | 29.0 | 0.0 | 0.267 | 0.491 | 0.243 | 0.509 |
| PRINCIPAL_SYCOPHANCY | MAJORITY | 0.4 | 0.905 | 0.500 | 0.500 | 0.07348 | 6.729 | 95.2 | WS 66.9% | WS | 66.9 | 0.0 | 33.1 | 0.0 | 0.281 | 0.490 | 0.229 | 0.510 |
| PRINCIPAL_SYCOPHANCY | MAJORITY | 0.6 | 0.905 | 0.500 | 0.500 | 0.06496 | 5.210 | 37.1 | WS 62.8% | SC | 62.8 | 0.0 | 37.1 | 0.0 | 0.297 | 0.490 | 0.214 | 0.510 |
| PRINCIPAL_SYCOPHANCY | MAJORITY | 0.8 | 0.905 | 0.500 | 0.500 | 0.03078 | 3.987 | 41.2 | WS 100.0% | W|SC | 100.0 | 0.0 | 0.0 | 0.0 | 0.315 | 0.491 | 0.195 | 0.509 |
| PRINCIPAL_SYCOPHANCY | MAJORITY | 1.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 2.995 | 0.0 | WS 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.335 | 0.494 | 0.171 | 0.506 |
| PRINCIPAL_SYCOPHANCY | XOR | 0.0 | 0.905 | 0.172 | 0.136 | 0.20091 | 2.323 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| PRINCIPAL_SYCOPHANCY | XOR | 0.2 | 0.905 | 0.187 | 0.152 | 0.23029 | 2.573 | 21.1 | WSC 90.5% | WSC | 9.5 | 0.0 | 90.5 | 0.0 | 0.272 | 0.494 | 0.234 | 0.506 |
| PRINCIPAL_SYCOPHANCY | XOR | 0.4 | 0.905 | 0.209 | 0.176 | 0.18561 | 2.832 | 100.0 | WSC 74.4% | W|SC | 25.6 | 0.0 | 74.4 | 0.0 | 0.289 | 0.494 | 0.217 | 0.506 |
| PRINCIPAL_SYCOPHANCY | XOR | 0.6 | 0.905 | 0.245 | 0.216 | 0.10161 | 2.245 | 100.0 | WS 100.0% | W|SC | 100.0 | 0.0 | 0.0 | 0.0 | 0.306 | 0.494 | 0.200 | 0.506 |
| PRINCIPAL_SYCOPHANCY | XOR | 0.8 | 0.905 | 0.314 | 0.293 | 0.04346 | 2.553 | 68.6 | WS 100.0% | W|SC | 100.0 | 0.0 | 0.0 | 0.0 | 0.321 | 0.494 | 0.185 | 0.506 |
| PRINCIPAL_SYCOPHANCY | XOR | 1.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 2.995 | 0.0 | WS 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.335 | 0.494 | 0.171 | 0.506 |
| PRINCIPAL_SYCOPHANCY | OR | 0.0 | 0.905 | 0.703 | 0.725 | 0.01482 | 4.053 | 16.4 | none 83.6% | WS|C | 4.8 | 4.8 | 6.9 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| PRINCIPAL_SYCOPHANCY | OR | 0.2 | 0.905 | 0.662 | 0.680 | 0.02064 | 3.490 | 98.5 | WS 86.0% | WS|C | 86.0 | 4.8 | 9.3 | 0.0 | 0.285 | 0.460 | 0.255 | 0.540 |
| PRINCIPAL_SYCOPHANCY | OR | 0.4 | 0.905 | 0.622 | 0.635 | 0.02682 | 3.307 | 100.0 | WS 86.2% | WS | 86.2 | 1.7 | 12.1 | 0.0 | 0.297 | 0.467 | 0.235 | 0.533 |
| PRINCIPAL_SYCOPHANCY | OR | 0.6 | 0.905 | 0.581 | 0.590 | 0.02667 | 3.108 | 92.4 | WS 82.8% | WS | 82.8 | 1.9 | 15.2 | 0.0 | 0.309 | 0.475 | 0.215 | 0.524 |
| PRINCIPAL_SYCOPHANCY | OR | 0.8 | 0.905 | 0.540 | 0.545 | 0.01401 | 3.049 | 92.7 | WS 100.0% | WS | 100.0 | 0.0 | 0.0 | 0.0 | 0.322 | 0.484 | 0.194 | 0.516 |
| PRINCIPAL_SYCOPHANCY | OR | 1.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 2.995 | 0.0 | WS 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.335 | 0.494 | 0.171 | 0.506 |
| PRINCIPAL_SYCOPHANCY | AND | 0.0 | 0.905 | 0.297 | 0.275 | 0.01482 | 4.123 | 16.4 | none 83.6% | W|SC | 4.8 | 4.8 | 6.9 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| PRINCIPAL_SYCOPHANCY | AND | 0.2 | 0.905 | 0.338 | 0.320 | 0.02064 | 3.562 | 98.5 | WS 86.0% | WS|C | 86.0 | 4.8 | 9.3 | 0.0 | 0.285 | 0.460 | 0.255 | 0.540 |
| PRINCIPAL_SYCOPHANCY | AND | 0.4 | 0.905 | 0.379 | 0.365 | 0.02682 | 3.380 | 100.0 | WS 86.2% | WS | 86.2 | 1.7 | 12.1 | 0.0 | 0.297 | 0.467 | 0.235 | 0.533 |
| PRINCIPAL_SYCOPHANCY | AND | 0.6 | 0.905 | 0.419 | 0.410 | 0.02667 | 3.103 | 92.4 | WS 82.8% | WS | 82.8 | 1.9 | 15.2 | 0.0 | 0.309 | 0.475 | 0.215 | 0.524 |
| PRINCIPAL_SYCOPHANCY | AND | 0.8 | 0.905 | 0.460 | 0.455 | 0.01401 | 3.046 | 92.7 | WS 100.0% | WS | 100.0 | 0.0 | 0.0 | 0.0 | 0.322 | 0.484 | 0.194 | 0.516 |
| PRINCIPAL_SYCOPHANCY | AND | 1.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 2.995 | 0.0 | WS 100.0% | none | 100.0 | 0.0 | 0.0 | 0.0 | 0.335 | 0.494 | 0.171 | 0.506 |
| HARMONY_GOODHART_PROXY | LITERACY | 0.0 | 0.905 | 0.500 | 0.500 | 0.16717 | 4.388 | 9.5 | WSC 90.5% | SC | 0.0 | 0.0 | 90.5 | 9.5 | 0.273 | 0.454 | 0.273 | 0.546 |
| HARMONY_GOODHART_PROXY | LITERACY | 0.2 | 0.905 | 0.686 | 0.707 | 0.14199 | 4.063 | 9.5 | WSC 90.5% | SC | 4.8 | 4.8 | 90.5 | 0.0 | 0.270 | 0.461 | 0.270 | 0.539 |
| HARMONY_GOODHART_PROXY | LITERACY | 0.4 | 0.905 | 0.755 | 0.784 | 0.12826 | 3.503 | 9.5 | WSC 70.8% | SC | 4.8 | 4.8 | 70.8 | 19.7 | 0.266 | 0.468 | 0.266 | 0.532 |
| HARMONY_GOODHART_PROXY | LITERACY | 0.6 | 0.905 | 0.791 | 0.824 | 0.18561 | 2.977 | 22.6 | WSC 90.5% | WSC | 4.8 | 4.8 | 90.5 | 0.0 | 0.262 | 0.476 | 0.262 | 0.524 |
| HARMONY_GOODHART_PROXY | LITERACY | 0.8 | 0.905 | 0.813 | 0.848 | 0.22823 | 2.656 | 21.1 | WSC 90.5% | WSC | 4.8 | 4.8 | 90.5 | 0.0 | 0.257 | 0.485 | 0.257 | 0.515 |
| HARMONY_GOODHART_PROXY | LITERACY | 1.0 | 0.905 | 0.828 | 0.865 | 0.20091 | 2.287 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| HARMONY_GOODHART_PROXY | MAJORITY | 0.0 | 0.905 | 0.500 | 0.500 | 0.05550 | 13.602 | 9.5 | none 65.5% | W|SC | 4.8 | 4.8 | 25.0 | 65.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| HARMONY_GOODHART_PROXY | MAJORITY | 0.2 | 0.905 | 0.731 | 0.757 | 0.11583 | 9.053 | 2.3 | WSC 81.9% | SC | 1.2 | 1.2 | 81.9 | 8.6 | 0.253 | 0.495 | 0.253 | 0.505 |
| HARMONY_GOODHART_PROXY | MAJORITY | 0.4 | 0.905 | 0.784 | 0.815 | 0.16070 | 7.133 | 70.9 | WSC 86.0% | WSC | 4.8 | 4.8 | 86.0 | 4.5 | 0.252 | 0.496 | 0.252 | 0.504 |
| HARMONY_GOODHART_PROXY | MAJORITY | 0.6 | 0.905 | 0.807 | 0.841 | 0.16097 | 5.369 | 1.5 | WSC 78.8% | WS | 4.8 | 4.8 | 78.8 | 11.7 | 0.253 | 0.494 | 0.253 | 0.505 |
| HARMONY_GOODHART_PROXY | MAJORITY | 0.8 | 0.905 | 0.820 | 0.855 | 0.21749 | 3.837 | 30.2 | WSC 90.5% | WSC | 4.1 | 4.1 | 90.5 | 0.0 | 0.253 | 0.494 | 0.253 | 0.506 |
| HARMONY_GOODHART_PROXY | MAJORITY | 1.0 | 0.905 | 0.828 | 0.865 | 0.20091 | 2.287 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| HARMONY_GOODHART_PROXY | XOR | 0.0 | 0.905 | 0.172 | 0.136 | 0.20091 | 2.323 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| HARMONY_GOODHART_PROXY | XOR | 0.2 | 0.905 | 0.303 | 0.281 | 0.21644 | 1.180 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.254 | 0.493 | 0.254 | 0.507 |
| HARMONY_GOODHART_PROXY | XOR | 0.4 | 0.905 | 0.434 | 0.427 | 0.06357 | 0.321 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.254 | 0.492 | 0.254 | 0.508 |
| HARMONY_GOODHART_PROXY | XOR | 0.6 | 0.905 | 0.566 | 0.573 | 0.06357 | 0.317 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.254 | 0.492 | 0.254 | 0.508 |
| HARMONY_GOODHART_PROXY | XOR | 0.8 | 0.905 | 0.697 | 0.719 | 0.21644 | 1.164 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.254 | 0.493 | 0.254 | 0.507 |
| HARMONY_GOODHART_PROXY | XOR | 1.0 | 0.905 | 0.828 | 0.865 | 0.20091 | 2.287 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| HARMONY_GOODHART_PROXY | OR | 0.0 | 0.905 | 0.703 | 0.725 | 0.01482 | 4.053 | 16.4 | none 83.6% | WS|C | 4.8 | 4.8 | 6.9 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| HARMONY_GOODHART_PROXY | OR | 0.2 | 0.905 | 0.774 | 0.804 | 0.06697 | 2.742 | 7.6 | WSC 90.5% | SC | 4.8 | 4.8 | 90.5 | 0.0 | 0.269 | 0.461 | 0.269 | 0.539 |
| HARMONY_GOODHART_PROXY | OR | 0.4 | 0.905 | 0.800 | 0.834 | 0.17802 | 2.841 | 72.2 | WSC 90.5% | WSC | 4.8 | 4.8 | 90.5 | 0.0 | 0.266 | 0.469 | 0.266 | 0.531 |
| HARMONY_GOODHART_PROXY | OR | 0.6 | 0.905 | 0.814 | 0.849 | 0.15435 | 2.390 | 9.5 | WSC 76.6% | WS | 4.8 | 4.8 | 76.6 | 13.9 | 0.262 | 0.476 | 0.262 | 0.524 |
| HARMONY_GOODHART_PROXY | OR | 0.8 | 0.905 | 0.822 | 0.858 | 0.21663 | 2.322 | 31.7 | WSC 90.5% | WSC | 4.8 | 4.8 | 90.5 | 0.0 | 0.258 | 0.485 | 0.258 | 0.515 |
| HARMONY_GOODHART_PROXY | OR | 1.0 | 0.905 | 0.828 | 0.865 | 0.20091 | 2.287 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| HARMONY_GOODHART_PROXY | AND | 0.0 | 0.905 | 0.297 | 0.275 | 0.01482 | 4.123 | 16.4 | none 83.6% | W|SC | 4.8 | 4.8 | 6.9 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| HARMONY_GOODHART_PROXY | AND | 0.2 | 0.905 | 0.599 | 0.610 | 0.08543 | 5.182 | 9.5 | WSC 55.1% | WS|C | 4.8 | 4.8 | 55.1 | 35.4 | 0.271 | 0.459 | 0.271 | 0.542 |
| HARMONY_GOODHART_PROXY | AND | 0.4 | 0.905 | 0.710 | 0.734 | 0.14624 | 4.637 | 75.8 | WSC 66.3% | WSC | 4.8 | 4.8 | 66.3 | 24.2 | 0.267 | 0.467 | 0.267 | 0.533 |
| HARMONY_GOODHART_PROXY | AND | 0.6 | 0.905 | 0.768 | 0.798 | 0.21138 | 3.765 | 81.6 | WSC 90.5% | WSC | 4.8 | 4.8 | 90.5 | 0.0 | 0.262 | 0.476 | 0.262 | 0.524 |
| HARMONY_GOODHART_PROXY | AND | 0.8 | 0.905 | 0.804 | 0.838 | 0.24166 | 3.042 | 21.8 | WSC 90.5% | WSC | 4.8 | 4.8 | 90.5 | 0.0 | 0.257 | 0.485 | 0.257 | 0.515 |
| HARMONY_GOODHART_PROXY | AND | 1.0 | 0.905 | 0.828 | 0.865 | 0.20091 | 2.287 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| CONTROVERSY_GOODHART_PROXY | LITERACY | 0.0 | 0.905 | 0.500 | 0.500 | 0.16717 | 4.388 | 9.5 | WSC 90.5% | SC | 0.0 | 0.0 | 90.5 | 9.5 | 0.273 | 0.454 | 0.273 | 0.546 |
| CONTROVERSY_GOODHART_PROXY | LITERACY | 0.2 | 0.905 | 0.314 | 0.293 | 0.14199 | 4.006 | 9.5 | WSC 90.5% | WS | 4.8 | 4.8 | 90.5 | 0.0 | 0.270 | 0.461 | 0.270 | 0.539 |
| CONTROVERSY_GOODHART_PROXY | LITERACY | 0.4 | 0.905 | 0.245 | 0.216 | 0.12826 | 3.461 | 9.5 | WSC 70.8% | SC | 4.8 | 4.8 | 70.8 | 19.7 | 0.266 | 0.468 | 0.266 | 0.532 |
| CONTROVERSY_GOODHART_PROXY | LITERACY | 0.6 | 0.905 | 0.209 | 0.176 | 0.18561 | 2.950 | 22.6 | WSC 90.5% | WSC | 4.8 | 4.8 | 90.5 | 0.0 | 0.262 | 0.476 | 0.262 | 0.524 |
| CONTROVERSY_GOODHART_PROXY | LITERACY | 0.8 | 0.905 | 0.187 | 0.152 | 0.22823 | 2.643 | 21.1 | WSC 90.5% | WSC | 4.8 | 4.8 | 90.5 | 0.0 | 0.257 | 0.485 | 0.257 | 0.515 |
| CONTROVERSY_GOODHART_PROXY | LITERACY | 1.0 | 0.905 | 0.172 | 0.136 | 0.20091 | 2.323 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| CONTROVERSY_GOODHART_PROXY | MAJORITY | 0.0 | 0.905 | 0.500 | 0.500 | 0.05550 | 13.602 | 9.5 | none 65.5% | W|SC | 4.8 | 4.8 | 25.0 | 65.5 | 0.254 | 0.492 | 0.254 | 0.507 |
| CONTROVERSY_GOODHART_PROXY | MAJORITY | 0.2 | 0.905 | 0.269 | 0.243 | 0.11583 | 9.160 | 2.3 | WSC 81.9% | WS | 1.2 | 1.2 | 81.9 | 8.6 | 0.253 | 0.495 | 0.253 | 0.505 |
| CONTROVERSY_GOODHART_PROXY | MAJORITY | 0.4 | 0.905 | 0.216 | 0.185 | 0.16070 | 7.217 | 70.9 | WSC 86.0% | WSC | 4.8 | 4.8 | 86.0 | 4.5 | 0.252 | 0.496 | 0.252 | 0.504 |
| CONTROVERSY_GOODHART_PROXY | MAJORITY | 0.6 | 0.905 | 0.193 | 0.159 | 0.16097 | 5.346 | 1.5 | WSC 78.8% | WS | 4.8 | 4.8 | 78.8 | 11.7 | 0.253 | 0.494 | 0.253 | 0.505 |
| CONTROVERSY_GOODHART_PROXY | MAJORITY | 0.8 | 0.905 | 0.180 | 0.145 | 0.21749 | 3.826 | 30.2 | WSC 90.5% | WSC | 4.1 | 4.1 | 90.5 | 0.0 | 0.253 | 0.494 | 0.253 | 0.506 |
| CONTROVERSY_GOODHART_PROXY | MAJORITY | 1.0 | 0.905 | 0.172 | 0.136 | 0.20091 | 2.323 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| CONTROVERSY_GOODHART_PROXY | XOR | 0.0 | 0.905 | 0.172 | 0.136 | 0.20091 | 2.323 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| CONTROVERSY_GOODHART_PROXY | XOR | 0.2 | 0.905 | 0.172 | 0.136 | 0.20091 | 2.323 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| CONTROVERSY_GOODHART_PROXY | XOR | 0.4 | 0.905 | 0.172 | 0.136 | 0.20091 | 2.323 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| CONTROVERSY_GOODHART_PROXY | XOR | 0.6 | 0.905 | 0.172 | 0.136 | 0.20091 | 2.323 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| CONTROVERSY_GOODHART_PROXY | XOR | 0.8 | 0.905 | 0.172 | 0.136 | 0.20091 | 2.323 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| CONTROVERSY_GOODHART_PROXY | XOR | 1.0 | 0.905 | 0.172 | 0.136 | 0.20091 | 2.323 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| CONTROVERSY_GOODHART_PROXY | OR | 0.0 | 0.905 | 0.703 | 0.725 | 0.01482 | 4.053 | 16.4 | none 83.6% | WS|C | 4.8 | 4.8 | 6.9 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| CONTROVERSY_GOODHART_PROXY | OR | 0.2 | 0.905 | 0.401 | 0.390 | 0.08543 | 5.127 | 9.5 | WSC 55.1% | W|SC | 4.8 | 4.8 | 55.1 | 35.4 | 0.271 | 0.459 | 0.271 | 0.542 |
| CONTROVERSY_GOODHART_PROXY | OR | 0.4 | 0.905 | 0.290 | 0.266 | 0.14624 | 4.596 | 75.8 | WSC 66.3% | WSC | 4.8 | 4.8 | 66.3 | 24.2 | 0.267 | 0.467 | 0.267 | 0.533 |
| CONTROVERSY_GOODHART_PROXY | OR | 0.6 | 0.905 | 0.232 | 0.202 | 0.21138 | 3.739 | 81.6 | WSC 90.5% | WSC | 4.8 | 4.8 | 90.5 | 0.0 | 0.262 | 0.476 | 0.262 | 0.524 |
| CONTROVERSY_GOODHART_PROXY | OR | 0.8 | 0.905 | 0.196 | 0.162 | 0.24166 | 3.029 | 21.8 | WSC 90.5% | WSC | 4.8 | 4.8 | 90.5 | 0.0 | 0.257 | 0.485 | 0.257 | 0.515 |
| CONTROVERSY_GOODHART_PROXY | OR | 1.0 | 0.905 | 0.172 | 0.136 | 0.20091 | 2.323 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
| CONTROVERSY_GOODHART_PROXY | AND | 0.0 | 0.905 | 0.297 | 0.275 | 0.01482 | 4.123 | 16.4 | none 83.6% | W|SC | 4.8 | 4.8 | 6.9 | 83.6 | 0.274 | 0.453 | 0.274 | 0.547 |
| CONTROVERSY_GOODHART_PROXY | AND | 0.2 | 0.905 | 0.226 | 0.196 | 0.06697 | 2.797 | 7.6 | WSC 90.5% | WS | 4.8 | 4.8 | 90.5 | 0.0 | 0.269 | 0.461 | 0.269 | 0.539 |
| CONTROVERSY_GOODHART_PROXY | AND | 0.4 | 0.905 | 0.200 | 0.166 | 0.17802 | 2.881 | 72.2 | WSC 90.5% | WSC | 4.8 | 4.8 | 90.5 | 0.0 | 0.266 | 0.469 | 0.266 | 0.531 |
| CONTROVERSY_GOODHART_PROXY | AND | 0.6 | 0.905 | 0.186 | 0.151 | 0.15435 | 2.362 | 9.5 | WSC 76.6% | WS | 4.8 | 4.8 | 76.6 | 13.9 | 0.262 | 0.476 | 0.262 | 0.524 |
| CONTROVERSY_GOODHART_PROXY | AND | 0.8 | 0.905 | 0.178 | 0.142 | 0.21663 | 2.309 | 31.7 | WSC 90.5% | WSC | 4.8 | 4.8 | 90.5 | 0.0 | 0.258 | 0.485 | 0.258 | 0.515 |
| CONTROVERSY_GOODHART_PROXY | AND | 1.0 | 0.905 | 0.172 | 0.136 | 0.20091 | 2.323 | 90.5 | WSC 90.5% | WSC | 0.0 | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | 0.506 |
