# Findings: Hierarchical Nested Triads and Middle Management (E, M, S, W)

Wave 156. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, p_noisy = (1-2eps) x + eps, exact minimal cm inferred from each TPM, 60 systems (3 layers x 5 S gates x p in {0, 0.33, 0.67, 1}). Max stationary residual 1.7e-15. No exceptions, warnings or non-finite values. Runtime 162 s with 6 worker processes.

## Model (design choice, stated explicitly)

The brief fixes the roles but not the update equations, so the model below was chosen and is used for every number here.
- Direct human chain: E' <- M, W' <- M, M' <- 0.5 E + 0.5 W (the middle manager averages the executive and the worker).
- S' <- gate of its two inputs; LITERACY = average of the two inputs; MAJ = MAJ(x, y, S).
- FRONTLINE_AI_SUPERVISOR: E' <- M; W' <- (1-p) M + p S; M' <- 0.5 E + 0.5 ((1-p) W + p S); S' <- gate(M, W).
- SKIP_LEVEL_AI_BYPASS: E' <- (1-p) M + p S; W' <- (1-p) M + p S; M' <- (1-p)(0.5 E + 0.5 W) + p M (M keeps its own state as its links attenuate); S' <- gate(E, W).
- EXECUTIVE_DASHBOARD_AI: W' <- M; E' <- (1-p) M + p S; M' <- 0.5 W + 0.5 ((1-p) E + p S); S' <- gate(E, M).
- At p = 0, S reads the humans but nothing reads S, so the 4-node system is reducible and E[phi_s] = 0 in all 15 p = 0 systems.

# Wave 156 means over 5 S gates

| regime | p | aE | aM | aS | aW | P(E=W) | E[phi_s] | E[Phi] | TM strict | TM lenient | ESW | EM | MW | M in complex | S in complex |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FRONTLINE_AI_SUPERVISOR | 0.0 | 20.5% | 37.8% | 15.4% | 26.3% | 0.905 | 0.00000 | 5.884 | 47.1% | 47.1% | 0.0% | 2.4% | 5.2% | 98.1% | 10.0% |
| FRONTLINE_AI_SUPERVISOR | 0.33 | 19.7% | 34.8% | 21.9% | 23.7% | 0.827 | 0.04866 | 54.710 | 95.3% | 95.3% | 0.0% | 65.6% | 16.5% | 100.0% | 46.7% |
| FRONTLINE_AI_SUPERVISOR | 0.67 | 19.8% | 31.7% | 27.3% | 21.3% | 0.746 | 0.04353 | 46.637 | 87.8% | 87.8% | 0.0% | 83.5% | 0.0% | 100.0% | 55.4% |
| FRONTLINE_AI_SUPERVISOR | 1.0 | 20.5% | 28.9% | 31.8% | 18.8% | 0.594 | 0.07463 | 10.506 | 99.8% | 99.8% | 0.0% | 55.4% | 0.0% | 100.0% | 59.9% |
| SKIP_LEVEL_AI_BYPASS | 0.0 | 26.6% | 32.9% | 13.9% | 26.6% | 0.905 | 0.00000 | 5.391 | 9.5% | 9.5% | 0.0% | 0.0% | 0.0% | 90.5% | 1.9% |
| SKIP_LEVEL_AI_BYPASS | 0.33 | 23.4% | 31.9% | 21.3% | 23.4% | 0.817 | 0.09439 | 42.356 | 41.2% | 41.2% | 1.8% | 4.5% | 4.5% | 100.0% | 49.2% |
| SKIP_LEVEL_AI_BYPASS | 0.67 | 21.6% | 29.0% | 27.9% | 21.6% | 0.803 | 0.03139 | 19.222 | 9.3% | 9.3% | 37.1% | 0.0% | 0.0% | 100.0% | 56.8% |
| SKIP_LEVEL_AI_BYPASS | 1.0 | 20.3% | 23.4% | 36.0% | 20.3% | 0.905 | 0.00000 | 7.457 | 28.5% | 28.5% | 43.9% | 0.0% | 0.0% | 100.0% | 49.6% |
| EXECUTIVE_DASHBOARD_AI | 0.0 | 26.3% | 37.8% | 15.4% | 20.5% | 0.905 | 0.00000 | 5.884 | 47.1% | 47.1% | 0.0% | 5.2% | 2.4% | 98.1% | 10.0% |
| EXECUTIVE_DASHBOARD_AI | 0.33 | 23.7% | 34.8% | 21.9% | 19.7% | 0.827 | 0.04866 | 54.710 | 95.3% | 95.3% | 0.0% | 16.5% | 65.6% | 100.0% | 46.7% |
| EXECUTIVE_DASHBOARD_AI | 0.67 | 21.3% | 31.7% | 27.3% | 19.8% | 0.746 | 0.04353 | 46.637 | 87.8% | 87.8% | 0.0% | 0.0% | 83.5% | 100.0% | 55.4% |
| EXECUTIVE_DASHBOARD_AI | 1.0 | 18.8% | 28.9% | 31.8% | 20.5% | 0.594 | 0.07463 | 10.506 | 99.8% | 99.8% | 0.0% | 0.0% | 55.4% | 100.0% | 59.9% |

## Answers

**Q1 Which layer gives the highest alpha_S and strongest macro co-option: different layers win.**
- Highest alpha_S: SKIP_LEVEL_AI_BYPASS at p = 1, mean 36.0% (LITERACY 34.8%, AND/OR 34.2%, XOR 37.2%, MAJ 39.5%). FRONTLINE_AI_SUPERVISOR and EXECUTIVE_DASHBOARD_AI tie at 31.8% at p = 1.
- Strongest macro co-option: FRONTLINE_AI_SUPERVISOR and EXECUTIVE_DASHBOARD_AI, mean strict TRUE_MACRO 99.8% at p = 1 (100% for LITERACY, AND, OR, XOR; 98.9% for MAJ), and 95.3% at p = 0.33. SKIP_LEVEL reaches only 28.5% at p = 1 (XOR 90.5%, AND/OR 16.4%, LITERACY 9.5%, MAJ 9.5%).
- Frontline and executive are mirror images (E <-> W swap): identical means for alpha_S, phi_s, Phi and TRUE_MACRO.
- E[Phi] peaks at intermediate penetration: frontline/executive mean 54.7 at p = 0.33 and 46.6 at p = 0.67; skip-level 42.4 at p = 0.33.

**Q2 SKIP_LEVEL_AI_BYPASS: M is separated from {E, S, W} but not silenced, and alpha_M does not go to 0.**
- At p = 1, M is a singleton complex {M} on 100% of pi-mass for all 5 gates, because M' <- M makes M an isolated self-loop.
- {E, S, W} is a complex on 90.5% for LITERACY and XOR, but only 6.9% for AND/OR and 25.0% for MAJ, where the dominant decomposition is {M} alone (83.6% AND/OR, 65.5% MAJ). Mean ESW mass at p = 1 is 43.9%.
- alpha_M falls from 32.9% (p = 0) to 23.4% (p = 1): LITERACY 23.5%, AND/OR 24.4%, XOR 24.8%, MAJ 19.8%. It stays well above 0 because M still causes its own next state.
- phi_s: mean 0 at p = 0, 0.09439 at p = 0.33, 0.03139 at p = 0.67, and 0 at p = 1 for every gate, because at full bypass the system splits into {E, S, W} plus isolated M.
- P(E=W): 0.905 (p = 0) -> 0.817 (0.33) -> 0.803 (0.67) -> 0.905 (p = 1). Full bypass restores the p = 0 alignment.

**Q3 Human-only dyads: yes.**
- FRONTLINE_AI_SUPERVISOR: the upper human dyad {E, M} is a complex on mean 65.6% (p = 0.33), 83.5% (p = 0.67) and 55.4% (p = 1) of pi-mass while S mediates M <-> W. At p = 0.67 it is the dominant complex for AND/OR (75.2%) and MAJ (72.7%); LITERACY and XOR show {E, M} alongside {S, W} (EM + SW on 52.0% and 75.6%).
- EXECUTIVE_DASHBOARD_AI: the lower human dyad {M, W} mirrors this: mean 65.6%, 83.5%, 55.4%; dominant for AND/OR and MAJ at p = 0.67.
- At p = 1 the dyad weakens for LITERACY and XOR, where the whole {E, M, S, W} becomes the dominant complex (70.6% and 52.8%).

**Q4 PyPhi 2.0 audit.**
- 0 issues, 0 warnings, 0 non-finite values; max stationary residual 1.7e-15.
- cm = ones((4,4)) vs minimal cm checked on the 30 systems at p = 0 and p = 1. They differ in 3 systems, only in Phi: FRONTLINE/MAJ p = 0 and EXECUTIVE/MAJ p = 0 (|dPhi| 0.426), SKIP_LEVEL/MAJ p = 1 (|dPhi| 2.035). dphi_s = 0 in all 3. This is the known cm over-specification behaviour (Bug #28). No new bug; no reproducer added.

# Wave 156 full table (60 systems)

| Regime | Gate | p | P(E=W) | P(E=M) | P(M=W) | E[phi_s] | E[Phi] | TM strict % | TM lenient % | CG* | dominant complex | ESW % | EM % | MW % | M in complex % | S in complex % | aE | aM | aS | aW |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FRONTLINE_AI_SUPERVISOR | LITERACY | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 3.998 | 45.2 | 45.2 | EM | EMW 90.5% | 0.0 | 3.0 | 6.5 | 100.0 | 0.0 | 0.210 | 0.406 | 0.113 | 0.271 |
| FRONTLINE_AI_SUPERVISOR | LITERACY | 0.33 | 0.828 | 0.620 | 0.660 | 0.06341 | 75.391 | 92.9 | 92.9 | E|MW | MSW 49.7% | 0.0 | 33.3 | 17.0 | 100.0 | 83.0 | 0.193 | 0.362 | 0.199 | 0.246 |
| FRONTLINE_AI_SUPERVISOR | LITERACY | 0.67 | 0.727 | 0.630 | 0.732 | 0.07527 | 40.358 | 93.1 | 93.1 | EM | EM + SW 52.0% | 0.0 | 52.0 | 0.0 | 100.0 | 100.0 | 0.192 | 0.330 | 0.256 | 0.221 |
| FRONTLINE_AI_SUPERVISOR | LITERACY | 1.0 | 0.500 | 0.500 | 0.840 | 0.20903 | 6.010 | 100.0 | 100.0 | EM|SW | EMSW 70.6% | 0.0 | 26.8 | 0.0 | 100.0 | 100.0 | 0.197 | 0.303 | 0.303 | 0.197 |
| FRONTLINE_AI_SUPERVISOR | AND | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 3.727 | 45.2 | 45.2 | MW | EMW 90.5% | 0.0 | 3.0 | 6.5 | 100.0 | 0.0 | 0.208 | 0.399 | 0.122 | 0.271 |
| FRONTLINE_AI_SUPERVISOR | AND | 0.33 | 0.839 | 0.635 | 0.673 | 0.04924 | 30.249 | 95.4 | 95.4 | E|MW | EM 66.8% | 0.0 | 74.5 | 16.2 | 100.0 | 17.0 | 0.203 | 0.367 | 0.189 | 0.241 |
| FRONTLINE_AI_SUPERVISOR | AND | 0.67 | 0.771 | 0.672 | 0.752 | 0.02969 | 15.940 | 92.0 | 92.0 | EM | EM 75.2% | 0.0 | 94.8 | 0.0 | 100.0 | 24.8 | 0.204 | 0.331 | 0.247 | 0.218 |
| FRONTLINE_AI_SUPERVISOR | AND | 1.0 | 0.608 | 0.591 | 0.832 | 0.00645 | 4.528 | 100.0 | 100.0 | EM | EM 67.3% | 0.0 | 80.2 | 0.0 | 100.0 | 32.7 | 0.211 | 0.303 | 0.293 | 0.193 |
| FRONTLINE_AI_SUPERVISOR | OR | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 3.743 | 45.2 | 45.2 | MW | EMW 90.5% | 0.0 | 3.0 | 6.5 | 100.0 | 0.0 | 0.208 | 0.399 | 0.122 | 0.271 |
| FRONTLINE_AI_SUPERVISOR | OR | 0.33 | 0.839 | 0.635 | 0.673 | 0.04924 | 30.249 | 95.4 | 95.4 | E|MW | EM 66.8% | 0.0 | 74.5 | 16.2 | 100.0 | 17.0 | 0.203 | 0.367 | 0.189 | 0.241 |
| FRONTLINE_AI_SUPERVISOR | OR | 0.67 | 0.771 | 0.672 | 0.752 | 0.02969 | 15.940 | 92.0 | 92.0 | EM | EM 75.2% | 0.0 | 94.8 | 0.0 | 100.0 | 24.8 | 0.204 | 0.331 | 0.247 | 0.218 |
| FRONTLINE_AI_SUPERVISOR | OR | 1.0 | 0.608 | 0.591 | 0.832 | 0.00645 | 4.495 | 100.0 | 100.0 | EM | EM 67.3% | 0.0 | 80.2 | 0.0 | 100.0 | 32.7 | 0.211 | 0.303 | 0.293 | 0.193 |
| FRONTLINE_AI_SUPERVISOR | XOR | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 4.244 | 54.8 | 54.8 | MW | EMW 90.5% | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 0.210 | 0.338 | 0.199 | 0.253 |
| FRONTLINE_AI_SUPERVISOR | XOR | 0.33 | 0.786 | 0.538 | 0.557 | 0.04032 | 63.351 | 94.3 | 94.3 | E|MW | EM + SW 61.5% | 0.0 | 61.5 | 17.2 | 100.0 | 82.8 | 0.212 | 0.316 | 0.248 | 0.224 |
| FRONTLINE_AI_SUPERVISOR | XOR | 0.67 | 0.671 | 0.563 | 0.641 | 0.05863 | 65.625 | 67.0 | 67.0 | SW | EM + SW 75.6% | 0.0 | 75.6 | 0.0 | 100.0 | 100.0 | 0.218 | 0.291 | 0.294 | 0.196 |
| FRONTLINE_AI_SUPERVISOR | XOR | 1.0 | 0.575 | 0.563 | 0.776 | 0.11942 | 3.747 | 100.0 | 100.0 | EM|S|W | EMSW 52.8% | 0.0 | 7.2 | 0.0 | 100.0 | 100.0 | 0.230 | 0.263 | 0.339 | 0.168 |
| FRONTLINE_AI_SUPERVISOR | MAJ | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 13.706 | 45.2 | 45.2 | EM | EMW 45.2% | 0.0 | 2.9 | 6.6 | 100.0 | 50.0 | 0.187 | 0.350 | 0.214 | 0.249 |
| FRONTLINE_AI_SUPERVISOR | MAJ | 0.33 | 0.844 | 0.643 | 0.680 | 0.04108 | 74.308 | 98.5 | 98.5 | EM | EM 66.1% | 0.0 | 84.2 | 15.8 | 100.0 | 33.9 | 0.173 | 0.325 | 0.271 | 0.232 |
| FRONTLINE_AI_SUPERVISOR | MAJ | 0.67 | 0.790 | 0.691 | 0.763 | 0.02435 | 95.323 | 94.9 | 94.9 | EM | EM 72.7% | 0.0 | 100.0 | 0.0 | 100.0 | 27.3 | 0.171 | 0.299 | 0.319 | 0.211 |
| FRONTLINE_AI_SUPERVISOR | MAJ | 1.0 | 0.679 | 0.650 | 0.832 | 0.03179 | 33.752 | 98.9 | 98.9 | EM | EM 65.9% | 0.0 | 82.7 | 0.0 | 100.0 | 34.1 | 0.176 | 0.274 | 0.359 | 0.191 |
| SKIP_LEVEL_AI_BYPASS | LITERACY | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 5.288 | 9.5 | 9.5 | MW | EMW 90.5% | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 0.273 | 0.336 | 0.119 | 0.273 |
| SKIP_LEVEL_AI_BYPASS | LITERACY | 0.33 | 0.828 | 0.728 | 0.728 | 0.12595 | 42.518 | 78.6 | 78.6 | ESW|M | EMSW 65.3% | 0.0 | 6.6 | 6.6 | 100.0 | 82.4 | 0.238 | 0.325 | 0.200 | 0.238 |
| SKIP_LEVEL_AI_BYPASS | LITERACY | 0.67 | 0.805 | 0.711 | 0.711 | 0.04580 | 12.300 | 19.5 | 19.5 | SW | ESW + M 80.5% | 80.5 | 0.0 | 0.0 | 100.0 | 100.0 | 0.222 | 0.290 | 0.267 | 0.222 |
| SKIP_LEVEL_AI_BYPASS | LITERACY | 1.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 6.148 | 9.5 | 9.5 | ES | ESW + M 90.5% | 90.5 | 0.0 | 0.0 | 100.0 | 90.5 | 0.209 | 0.235 | 0.348 | 0.209 |
| SKIP_LEVEL_AI_BYPASS | AND | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 5.099 | 9.5 | 9.5 | E|MW | EMW 90.5% | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 0.277 | 0.320 | 0.125 | 0.277 |
| SKIP_LEVEL_AI_BYPASS | AND | 0.33 | 0.829 | 0.733 | 0.733 | 0.09035 | 42.321 | 25.1 | 25.1 | ESW | EMW 48.6% | 0.0 | 2.5 | 2.5 | 100.0 | 33.3 | 0.241 | 0.325 | 0.194 | 0.241 |
| SKIP_LEVEL_AI_BYPASS | AND | 0.67 | 0.811 | 0.730 | 0.730 | 0.02592 | 11.741 | 8.9 | 8.9 | ES | M 74.0% | 7.1 | 0.0 | 0.0 | 100.0 | 26.0 | 0.219 | 0.304 | 0.257 | 0.219 |
| SKIP_LEVEL_AI_BYPASS | AND | 1.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 5.882 | 16.4 | 16.4 | ESW | M 83.6% | 6.9 | 0.0 | 0.0 | 100.0 | 16.4 | 0.207 | 0.244 | 0.342 | 0.207 |
| SKIP_LEVEL_AI_BYPASS | OR | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 5.059 | 9.5 | 9.5 | E|MW | EMW 90.5% | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 0.277 | 0.320 | 0.125 | 0.277 |
| SKIP_LEVEL_AI_BYPASS | OR | 0.33 | 0.829 | 0.733 | 0.733 | 0.09035 | 42.321 | 25.1 | 25.1 | ESW | EMW 48.6% | 0.0 | 2.5 | 2.5 | 100.0 | 33.3 | 0.241 | 0.325 | 0.194 | 0.241 |
| SKIP_LEVEL_AI_BYPASS | OR | 0.67 | 0.811 | 0.730 | 0.730 | 0.02592 | 11.741 | 8.9 | 8.9 | ES | M 74.0% | 7.1 | 0.0 | 0.0 | 100.0 | 26.0 | 0.219 | 0.304 | 0.257 | 0.219 |
| SKIP_LEVEL_AI_BYPASS | OR | 1.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 5.812 | 16.4 | 16.4 | ESW | M 83.6% | 6.9 | 0.0 | 0.0 | 100.0 | 16.4 | 0.207 | 0.244 | 0.342 | 0.207 |
| SKIP_LEVEL_AI_BYPASS | XOR | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 5.260 | 9.5 | 9.5 | EM|W | EMW 90.5% | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 0.243 | 0.362 | 0.152 | 0.243 |
| SKIP_LEVEL_AI_BYPASS | XOR | 0.33 | 0.765 | 0.683 | 0.683 | 0.09297 | 22.474 | 64.9 | 64.9 | ESW | EMSW 39.2% | 8.8 | 4.7 | 4.7 | 100.0 | 71.5 | 0.224 | 0.338 | 0.215 | 0.224 |
| SKIP_LEVEL_AI_BYPASS | XOR | 0.67 | 0.768 | 0.667 | 0.667 | 0.03804 | 12.163 | 2.8 | 2.8 | SW | ESW + M 76.8% | 76.8 | 0.0 | 0.0 | 100.0 | 100.0 | 0.206 | 0.299 | 0.288 | 0.206 |
| SKIP_LEVEL_AI_BYPASS | XOR | 1.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 4.082 | 90.5 | 90.5 | ESW | ESW + M 90.5% | 90.5 | 0.0 | 0.0 | 100.0 | 90.5 | 0.190 | 0.248 | 0.372 | 0.190 |
| SKIP_LEVEL_AI_BYPASS | MAJ | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 6.248 | 9.5 | 9.5 | EM | EMW 90.5% | 0.0 | 0.0 | 0.0 | 90.5 | 9.5 | 0.261 | 0.308 | 0.171 | 0.261 |
| SKIP_LEVEL_AI_BYPASS | MAJ | 0.33 | 0.835 | 0.753 | 0.753 | 0.07233 | 62.149 | 12.5 | 12.5 | EM | EMW 67.1% | 0.0 | 6.2 | 6.2 | 100.0 | 25.4 | 0.226 | 0.285 | 0.264 | 0.226 |
| SKIP_LEVEL_AI_BYPASS | MAJ | 0.67 | 0.820 | 0.756 | 0.756 | 0.02124 | 48.168 | 6.5 | 6.5 | SW | M 68.1% | 13.8 | 0.0 | 0.0 | 100.0 | 31.9 | 0.212 | 0.253 | 0.324 | 0.212 |
| SKIP_LEVEL_AI_BYPASS | MAJ | 1.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 15.361 | 9.5 | 9.5 | ES|W | M 65.5% | 25.0 | 0.0 | 0.0 | 100.0 | 34.5 | 0.203 | 0.198 | 0.395 | 0.203 |
| EXECUTIVE_DASHBOARD_AI | LITERACY | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 3.998 | 45.2 | 45.2 | MW | EMW 90.5% | 0.0 | 6.5 | 3.0 | 100.0 | 0.0 | 0.271 | 0.406 | 0.113 | 0.210 |
| EXECUTIVE_DASHBOARD_AI | LITERACY | 0.33 | 0.828 | 0.660 | 0.620 | 0.06341 | 75.391 | 92.9 | 92.9 | EM|W | EMS 49.7% | 0.0 | 17.0 | 33.3 | 100.0 | 83.0 | 0.246 | 0.362 | 0.199 | 0.193 |
| EXECUTIVE_DASHBOARD_AI | LITERACY | 0.67 | 0.727 | 0.732 | 0.630 | 0.07527 | 40.358 | 93.1 | 93.1 | MW | ES + MW 52.0% | 0.0 | 0.0 | 52.0 | 100.0 | 100.0 | 0.221 | 0.330 | 0.256 | 0.192 |
| EXECUTIVE_DASHBOARD_AI | LITERACY | 1.0 | 0.500 | 0.840 | 0.500 | 0.20903 | 6.010 | 100.0 | 100.0 | ES|MW | EMSW 70.6% | 0.0 | 0.0 | 26.8 | 100.0 | 100.0 | 0.197 | 0.303 | 0.303 | 0.197 |
| EXECUTIVE_DASHBOARD_AI | AND | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 3.727 | 45.2 | 45.2 | EM | EMW 90.5% | 0.0 | 6.5 | 3.0 | 100.0 | 0.0 | 0.271 | 0.399 | 0.122 | 0.208 |
| EXECUTIVE_DASHBOARD_AI | AND | 0.33 | 0.839 | 0.673 | 0.635 | 0.04924 | 30.249 | 95.4 | 95.4 | EM|W | MW 66.8% | 0.0 | 16.2 | 74.5 | 100.0 | 17.0 | 0.241 | 0.367 | 0.189 | 0.203 |
| EXECUTIVE_DASHBOARD_AI | AND | 0.67 | 0.771 | 0.752 | 0.672 | 0.02969 | 15.940 | 92.0 | 92.0 | MW | MW 75.2% | 0.0 | 0.0 | 94.8 | 100.0 | 24.8 | 0.218 | 0.331 | 0.247 | 0.204 |
| EXECUTIVE_DASHBOARD_AI | AND | 1.0 | 0.608 | 0.832 | 0.591 | 0.00645 | 4.528 | 100.0 | 100.0 | MW | MW 67.3% | 0.0 | 0.0 | 80.2 | 100.0 | 32.7 | 0.193 | 0.303 | 0.293 | 0.211 |
| EXECUTIVE_DASHBOARD_AI | OR | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 3.743 | 45.2 | 45.2 | EM | EMW 90.5% | 0.0 | 6.5 | 3.0 | 100.0 | 0.0 | 0.271 | 0.399 | 0.122 | 0.208 |
| EXECUTIVE_DASHBOARD_AI | OR | 0.33 | 0.839 | 0.673 | 0.635 | 0.04924 | 30.249 | 95.4 | 95.4 | EM|W | MW 66.8% | 0.0 | 16.2 | 74.5 | 100.0 | 17.0 | 0.241 | 0.367 | 0.189 | 0.203 |
| EXECUTIVE_DASHBOARD_AI | OR | 0.67 | 0.771 | 0.752 | 0.672 | 0.02969 | 15.940 | 92.0 | 92.0 | MW | MW 75.2% | 0.0 | 0.0 | 94.8 | 100.0 | 24.8 | 0.218 | 0.331 | 0.247 | 0.204 |
| EXECUTIVE_DASHBOARD_AI | OR | 1.0 | 0.608 | 0.832 | 0.591 | 0.00645 | 4.495 | 100.0 | 100.0 | MW | MW 67.3% | 0.0 | 0.0 | 80.2 | 100.0 | 32.7 | 0.193 | 0.303 | 0.293 | 0.211 |
| EXECUTIVE_DASHBOARD_AI | XOR | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 4.244 | 54.8 | 54.8 | EM | EMW 90.5% | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 0.253 | 0.338 | 0.199 | 0.210 |
| EXECUTIVE_DASHBOARD_AI | XOR | 0.33 | 0.786 | 0.557 | 0.538 | 0.04032 | 63.351 | 94.3 | 94.3 | EM|W | ES + MW 61.5% | 0.0 | 17.2 | 61.5 | 100.0 | 82.8 | 0.224 | 0.316 | 0.248 | 0.212 |
| EXECUTIVE_DASHBOARD_AI | XOR | 0.67 | 0.671 | 0.641 | 0.563 | 0.05863 | 65.625 | 67.0 | 67.0 | ES | ES + MW 75.6% | 0.0 | 0.0 | 75.6 | 100.0 | 100.0 | 0.196 | 0.291 | 0.294 | 0.218 |
| EXECUTIVE_DASHBOARD_AI | XOR | 1.0 | 0.575 | 0.776 | 0.563 | 0.11942 | 3.747 | 100.0 | 100.0 | E|MW|S | EMSW 52.8% | 0.0 | 0.0 | 7.2 | 100.0 | 100.0 | 0.168 | 0.263 | 0.339 | 0.230 |
| EXECUTIVE_DASHBOARD_AI | MAJ | 0.0 | 0.905 | 0.500 | 0.500 | 0.00000 | 13.706 | 45.2 | 45.2 | MW | EMW + S 45.2% | 0.0 | 6.6 | 2.9 | 100.0 | 50.0 | 0.249 | 0.350 | 0.214 | 0.187 |
| EXECUTIVE_DASHBOARD_AI | MAJ | 0.33 | 0.844 | 0.680 | 0.643 | 0.04108 | 74.308 | 98.5 | 98.5 | MW | MW 66.1% | 0.0 | 15.8 | 84.2 | 100.0 | 33.9 | 0.232 | 0.325 | 0.271 | 0.173 |
| EXECUTIVE_DASHBOARD_AI | MAJ | 0.67 | 0.790 | 0.763 | 0.691 | 0.02435 | 95.323 | 94.9 | 94.9 | MW | MW 72.7% | 0.0 | 0.0 | 100.0 | 100.0 | 27.3 | 0.211 | 0.299 | 0.319 | 0.171 |
| EXECUTIVE_DASHBOARD_AI | MAJ | 1.0 | 0.679 | 0.832 | 0.650 | 0.03179 | 33.752 | 98.9 | 98.9 | MW | MW 65.9% | 0.0 | 0.0 | 82.7 | 100.0 | 34.1 | 0.191 | 0.274 | 0.359 | 0.176 |
