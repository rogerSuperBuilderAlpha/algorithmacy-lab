# Findings: Stochastic Temperature and Exploration Noise (W, S, C)

Wave 153. PyPhi 2.0 main 929093f0, IIT_4_0_2026, exact minimal cm inferred from each TPM, 90 systems (3 sweeps x 5 S gates x 6 noise levels). Max stationary residual 9.2e-16. No exceptions, warnings or non-finite values. The eps = 0.05 point is identical across the three sweeps, as designed.

Model: W' <- S and C' <- S with human noise eps_H; S' <- gate(W, C) with AI noise eps_S (LITERACY = 0.5W+0.5C; MAJ = MAJ(W, S, C)). Noisy output p = (1-2eps) x + eps.
- ALGO_TEMPERATURE_SWEEP: eps_H = 0.05, eps_S in {0.01, 0.05, 0.10, 0.20, 0.35, 0.48}.
- HUMAN_NOISE_SWEEP: eps_S = 0.05, eps_H swept over the same grid.
- SYMMETRIC_TEMPERATURE_SWEEP: eps_H = eps_S = eps over the same grid.

# Wave 153 means over 5 S gates

| regime | eps | aW | aS | aC | P(W=C) | E[phi_s] | E[Phi] | TM strict | TM lenient | S singleton | S in complex | empty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ALGO_TEMPERATURE_SWEEP | 0.01 | 26.5% | 47.0% | 26.5% | 0.905 | 0.06008 | 6.204 | 25.7% | 29.2% | 0.0% | 44.3% | 55.7% |
| ALGO_TEMPERATURE_SWEEP | 0.05 | 26.5% | 46.9% | 26.5% | 0.905 | 0.09064 | 5.698 | 28.5% | 35.7% | 0.0% | 49.6% | 50.4% |
| ALGO_TEMPERATURE_SWEEP | 0.1 | 26.4% | 47.1% | 26.4% | 0.905 | 0.11801 | 4.941 | 23.8% | 32.2% | 1.9% | 53.3% | 46.7% |
| ALGO_TEMPERATURE_SWEEP | 0.2 | 26.2% | 47.6% | 26.2% | 0.905 | 0.14054 | 3.483 | 22.1% | 31.1% | 1.9% | 56.8% | 43.2% |
| ALGO_TEMPERATURE_SWEEP | 0.35 | 25.8% | 48.4% | 25.8% | 0.905 | 0.07243 | 1.576 | 23.8% | 32.8% | 1.9% | 59.0% | 41.0% |
| ALGO_TEMPERATURE_SWEEP | 0.48 | 25.5% | 49.0% | 25.5% | 0.905 | 0.00805 | 0.191 | 23.8% | 32.9% | 1.9% | 59.9% | 40.1% |
| HUMAN_NOISE_SWEEP | 0.01 | 26.4% | 47.1% | 26.4% | 0.980 | 0.05623 | 6.096 | 21.2% | 30.8% | 0.0% | 55.8% | 44.2% |
| HUMAN_NOISE_SWEEP | 0.05 | 26.5% | 46.9% | 26.5% | 0.905 | 0.09064 | 5.698 | 28.5% | 35.7% | 0.0% | 49.6% | 50.4% |
| HUMAN_NOISE_SWEEP | 0.1 | 26.7% | 46.6% | 26.7% | 0.820 | 0.10465 | 5.240 | 14.4% | 20.0% | 0.0% | 48.7% | 51.3% |
| HUMAN_NOISE_SWEEP | 0.2 | 27.0% | 46.0% | 27.0% | 0.680 | 0.09655 | 4.439 | 23.2% | 28.2% | 0.0% | 50.6% | 49.4% |
| HUMAN_NOISE_SWEEP | 0.35 | 27.1% | 45.7% | 27.1% | 0.545 | 0.07724 | 2.897 | 43.3% | 49.2% | 0.0% | 54.5% | 45.5% |
| HUMAN_NOISE_SWEEP | 0.48 | 26.9% | 46.2% | 26.9% | 0.501 | 0.00796 | 0.398 | 44.8% | 51.9% | 10.0% | 57.4% | 42.6% |
| SYMMETRIC_TEMPERATURE_SWEEP | 0.01 | 26.5% | 47.1% | 26.5% | 0.980 | 0.02033 | 6.721 | 21.2% | 28.6% | 0.0% | 47.9% | 52.1% |
| SYMMETRIC_TEMPERATURE_SWEEP | 0.05 | 26.5% | 46.9% | 26.5% | 0.905 | 0.09064 | 5.698 | 28.5% | 35.7% | 0.0% | 49.6% | 50.4% |
| SYMMETRIC_TEMPERATURE_SWEEP | 0.1 | 26.6% | 46.8% | 26.6% | 0.820 | 0.12403 | 4.592 | 10.8% | 17.8% | 3.6% | 51.6% | 48.4% |
| SYMMETRIC_TEMPERATURE_SWEEP | 0.2 | 26.8% | 46.4% | 26.8% | 0.680 | 0.10196 | 2.862 | 19.6% | 26.1% | 6.4% | 54.9% | 45.1% |
| SYMMETRIC_TEMPERATURE_SWEEP | 0.35 | 27.0% | 46.0% | 27.0% | 0.545 | 0.03082 | 1.132 | 43.2% | 48.9% | 9.1% | 58.4% | 41.6% |
| SYMMETRIC_TEMPERATURE_SWEEP | 0.48 | 27.0% | 46.0% | 27.0% | 0.501 | 0.00238 | 0.131 | 40.0% | 45.1% | 10.0% | 59.9% | 40.1% |

## Answers

**Q1 AI sampling temperature (ALGO_TEMPERATURE_SWEEP): it dissolves triadic integration; it does not break co-option.**
- Mean E[phi_s]: 0.09064 (eps_S = 0.05) -> 0.14054 (0.20) -> 0.00805 (0.48), a 91% drop from baseline. Mean E[Phi]: 5.698 -> 0.191.
- Mean alpha_S does not fall; it rises slightly, 46.9% -> 49.0%. Per gate at eps_S = 0.48: LITERACY 48.9%, AND 48.9%, OR 48.9%, XOR 49.1%, MAJ 49.2%.
- Mean strict TRUE_MACRO barely moves: 28.5% -> 23.8%. Per gate it is flat for LITERACY (9.5%) and XOR (90.5%); AND/OR go 16.4% -> 9.5%; MAJ goes 9.5% -> 0% from eps_S = 0.10.
- So high AI temperature makes the triad weakly integrated while S keeps its causal share and the macro structure mostly persists at reduced phi.

**Q2 Confident AI vs noisy humans (HUMAN_NOISE_SWEEP, eps_S = 0.05, eps_H in [0.20, 0.48]): no mean surge in alpha_S; {S} detaches only for MAJ.**
- Mean alpha_S: 46.9% (eps_H = 0.05) -> 46.0% (0.20) -> 45.7% (0.35) -> 46.2% (0.48). It falls slightly on average.
- By gate, alpha_S falls for LITERACY (45.4% -> 42.5%), AND/OR (45.3% -> 41.7%) and is roughly flat for XOR (49.4% -> 49.6%). Only MAJ rises: 49.2% -> 50.3% -> 52.2% -> 55.6% (+6.4 points from baseline).
- Singleton {S}: 0% for LITERACY, AND, OR, XOR at every eps_H. For MAJ, {S} is the dominant complex on 49.9% of pi-mass at eps_H = 0.48 (0% at eps_H <= 0.35).
- Mean strict TRUE_MACRO rises with human noise: 28.5% -> 44.8% at eps_H = 0.48 (LITERACY 49.9%, AND/OR 49.9%, XOR 50.1%, MAJ 24.1%).

**Q3 Stochastic resonance: yes for E[phi_s], mostly no for E[Phi] and TRUE_MACRO.**
- E[phi_s] has interior peaks on every axis. AI sweep: LITERACY peak at 0.05 (0.16717), XOR at 0.10 (0.27150), AND/OR at 0.20 (0.08167), MAJ at 0.20 (0.18644); mean peak at 0.20 (0.14054). Human sweep: mean peak at 0.10 (0.10465); XOR at 0.10 (0.30997); AND/OR at 0.35 (0.01256); LITERACY peaks at 0.05 with a second local bump at 0.35 (0.15193). Symmetric: mean peak at 0.10 (0.12403); XOR at 0.10 (0.30910); AND/OR/MAJ at 0.20.
- E[Phi] is mostly monotone decreasing. Interior peaks only for AI sweep AND/OR at 0.05 and human sweep MAJ at 0.05.
- Strict TRUE_MACRO interior peaks: AI sweep AND/OR at 0.05 (16.4%); human sweep LITERACY (72.8%) and MAJ (64.3%) at 0.35; symmetric XOR at 0.35 (54.5%) and MAJ at 0.05. Mean strict TRUE_MACRO rises toward high noise on the human (44.8%) and symmetric (43.2% at 0.35) axes.

**Q4 PyPhi 2.0 audit.**
- 0 issues, 0 warnings, 0 non-finite values.
- Near-deterministic eps = 0.01: max residual 8.1e-16. Near-uniform eps = 0.48: max residual 6.0e-16. Overall max 9.2e-16.
- cm = ones vs minimal cm was checked on all 90 systems. They differ in 9 systems, all MAJ, and only in Phi (max |dPhi| 2.328; dphi_s = 0 in all 9). This is the known cm over-specification behaviour (Bug #28). No new bug; no reproducer added.

# Wave 153 full table (90 systems)

| Regime | Gate | eps | eps_H | eps_S | P(W=C) | E[phi_s] | E[Phi] | TM strict % | TM lenient % | CG* | dominant complex | S singleton % | S in complex % | empty % | aW | aS | aC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ALGO_TEMPERATURE_SWEEP | LITERACY | 0.01 | 0.05 | 0.01 | 0.905 | 0.14706 | 4.834 | 9.5 | 9.5 | WS | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.274 | 0.452 | 0.274 |
| ALGO_TEMPERATURE_SWEEP | LITERACY | 0.05 | 0.05 | 0.05 | 0.905 | 0.16717 | 4.388 | 9.5 | 9.5 | SC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.273 | 0.454 | 0.273 |
| ALGO_TEMPERATURE_SWEEP | LITERACY | 0.1 | 0.05 | 0.1 | 0.905 | 0.14725 | 3.842 | 9.5 | 9.5 | SC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.271 | 0.458 | 0.271 |
| ALGO_TEMPERATURE_SWEEP | LITERACY | 0.2 | 0.05 | 0.2 | 0.905 | 0.10814 | 2.787 | 9.5 | 9.5 | WS | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.267 | 0.466 | 0.267 |
| ALGO_TEMPERATURE_SWEEP | LITERACY | 0.35 | 0.05 | 0.35 | 0.905 | 0.05188 | 1.313 | 9.5 | 9.5 | SC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.261 | 0.478 | 0.261 |
| ALGO_TEMPERATURE_SWEEP | LITERACY | 0.48 | 0.05 | 0.48 | 0.905 | 0.00657 | 0.164 | 9.5 | 9.5 | SC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.255 | 0.489 | 0.255 |
| ALGO_TEMPERATURE_SWEEP | AND | 0.01 | 0.05 | 0.01 | 0.905 | 0.00048 | 3.174 | 9.5 | 18.2 | W|SC | none 89.5% | 0.0 | 10.5 | 89.5 | 0.274 | 0.453 | 0.274 |
| ALGO_TEMPERATURE_SWEEP | AND | 0.05 | 0.05 | 0.05 | 0.905 | 0.01482 | 4.123 | 16.4 | 34.5 | W|SC | none 83.6% | 0.0 | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 |
| ALGO_TEMPERATURE_SWEEP | AND | 0.1 | 0.05 | 0.1 | 0.905 | 0.03610 | 4.004 | 9.5 | 30.5 | W|SC | none 78.5% | 0.0 | 21.5 | 78.5 | 0.272 | 0.456 | 0.272 |
| ALGO_TEMPERATURE_SWEEP | AND | 0.2 | 0.05 | 0.2 | 0.905 | 0.08167 | 2.981 | 5.3 | 27.6 | W|SC | none 73.1% | 0.0 | 26.9 | 73.1 | 0.268 | 0.465 | 0.268 |
| ALGO_TEMPERATURE_SWEEP | AND | 0.35 | 0.05 | 0.35 | 0.905 | 0.04884 | 1.350 | 9.5 | 32.1 | WS | none 69.6% | 0.0 | 30.4 | 69.6 | 0.261 | 0.478 | 0.261 |
| ALGO_TEMPERATURE_SWEEP | AND | 0.48 | 0.05 | 0.48 | 0.905 | 0.00509 | 0.162 | 9.5 | 32.1 | WS | none 68.1% | 0.0 | 31.9 | 68.1 | 0.255 | 0.489 | 0.255 |
| ALGO_TEMPERATURE_SWEEP | OR | 0.01 | 0.05 | 0.01 | 0.905 | 0.00048 | 3.097 | 9.5 | 18.2 | W|SC | none 89.5% | 0.0 | 10.5 | 89.5 | 0.274 | 0.453 | 0.274 |
| ALGO_TEMPERATURE_SWEEP | OR | 0.05 | 0.05 | 0.05 | 0.905 | 0.01482 | 4.053 | 16.4 | 34.5 | WS|C | none 83.6% | 0.0 | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 |
| ALGO_TEMPERATURE_SWEEP | OR | 0.1 | 0.05 | 0.1 | 0.905 | 0.03610 | 3.942 | 9.5 | 30.5 | W|SC | none 78.5% | 0.0 | 21.5 | 78.5 | 0.272 | 0.456 | 0.272 |
| ALGO_TEMPERATURE_SWEEP | OR | 0.2 | 0.05 | 0.2 | 0.905 | 0.08167 | 2.935 | 5.3 | 27.6 | W|SC | none 73.1% | 0.0 | 26.9 | 73.1 | 0.268 | 0.465 | 0.268 |
| ALGO_TEMPERATURE_SWEEP | OR | 0.35 | 0.05 | 0.35 | 0.905 | 0.04884 | 1.328 | 9.5 | 32.1 | WS | none 69.6% | 0.0 | 30.4 | 69.6 | 0.261 | 0.478 | 0.261 |
| ALGO_TEMPERATURE_SWEEP | OR | 0.48 | 0.05 | 0.48 | 0.905 | 0.00509 | 0.159 | 9.5 | 32.1 | WS | none 68.1% | 0.0 | 31.9 | 68.1 | 0.255 | 0.489 | 0.255 |
| ALGO_TEMPERATURE_SWEEP | XOR | 0.01 | 0.05 | 0.01 | 0.905 | 0.14706 | 2.615 | 90.5 | 90.5 | WSC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 |
| ALGO_TEMPERATURE_SWEEP | XOR | 0.05 | 0.05 | 0.05 | 0.905 | 0.20091 | 2.323 | 90.5 | 90.5 | WSC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 |
| ALGO_TEMPERATURE_SWEEP | XOR | 0.1 | 0.05 | 0.1 | 0.905 | 0.27150 | 1.977 | 90.5 | 90.5 | WSC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 |
| ALGO_TEMPERATURE_SWEEP | XOR | 0.2 | 0.05 | 0.2 | 0.905 | 0.24478 | 1.351 | 90.5 | 90.5 | WSC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.253 | 0.493 | 0.253 |
| ALGO_TEMPERATURE_SWEEP | XOR | 0.35 | 0.05 | 0.35 | 0.905 | 0.11102 | 0.576 | 90.5 | 90.5 | WSC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.254 | 0.492 | 0.254 |
| ALGO_TEMPERATURE_SWEEP | XOR | 0.48 | 0.05 | 0.48 | 0.905 | 0.01328 | 0.065 | 90.5 | 90.5 | WSC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.254 | 0.491 | 0.254 |
| ALGO_TEMPERATURE_SWEEP | MAJ | 0.01 | 0.05 | 0.01 | 0.905 | 0.00533 | 17.300 | 9.5 | 9.5 | SC | none 80.8% | 0.0 | 19.2 | 80.8 | 0.251 | 0.498 | 0.251 |
| ALGO_TEMPERATURE_SWEEP | MAJ | 0.05 | 0.05 | 0.05 | 0.905 | 0.05550 | 13.602 | 9.5 | 9.5 | W|SC | none 65.5% | 0.0 | 34.5 | 65.5 | 0.254 | 0.492 | 0.254 |
| ALGO_TEMPERATURE_SWEEP | MAJ | 0.1 | 0.05 | 0.1 | 0.905 | 0.09911 | 10.942 | 0.0 | 0.0 | none | none 57.5% | 9.5 | 42.5 | 57.5 | 0.254 | 0.491 | 0.254 |
| ALGO_TEMPERATURE_SWEEP | MAJ | 0.2 | 0.05 | 0.2 | 0.905 | 0.18644 | 7.363 | 0.0 | 0.0 | none | none 50.8% | 9.5 | 49.2 | 50.8 | 0.254 | 0.493 | 0.254 |
| ALGO_TEMPERATURE_SWEEP | MAJ | 0.35 | 0.05 | 0.35 | 0.905 | 0.10156 | 3.314 | 0.0 | 0.0 | none | none 47.0% | 9.5 | 53.0 | 47.0 | 0.252 | 0.495 | 0.252 |
| ALGO_TEMPERATURE_SWEEP | MAJ | 0.48 | 0.05 | 0.48 | 0.905 | 0.01022 | 0.405 | 0.0 | 0.0 | none | none 45.4% | 9.5 | 54.6 | 45.4 | 0.254 | 0.492 | 0.254 |
| HUMAN_NOISE_SWEEP | LITERACY | 0.01 | 0.01 | 0.05 | 0.980 | 0.10096 | 4.615 | 2.0 | 2.0 | WS|C | WSC 98.0% | 0.0 | 98.0 | 2.0 | 0.271 | 0.458 | 0.271 |
| HUMAN_NOISE_SWEEP | LITERACY | 0.05 | 0.05 | 0.05 | 0.905 | 0.16717 | 4.388 | 9.5 | 9.5 | SC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.273 | 0.454 | 0.273 |
| HUMAN_NOISE_SWEEP | LITERACY | 0.1 | 0.1 | 0.05 | 0.820 | 0.15003 | 4.132 | 18.0 | 18.0 | WS | WSC 82.0% | 0.0 | 82.0 | 18.0 | 0.275 | 0.450 | 0.275 |
| HUMAN_NOISE_SWEEP | LITERACY | 0.2 | 0.2 | 0.05 | 0.680 | 0.11854 | 3.709 | 32.0 | 32.0 | WS | WSC 68.0% | 0.0 | 68.0 | 32.0 | 0.280 | 0.441 | 0.280 |
| HUMAN_NOISE_SWEEP | LITERACY | 0.35 | 0.35 | 0.05 | 0.545 | 0.15193 | 2.340 | 72.8 | 72.8 | WSC | WSC 54.5% | 0.0 | 54.5 | 45.5 | 0.284 | 0.432 | 0.284 |
| HUMAN_NOISE_SWEEP | LITERACY | 0.48 | 0.48 | 0.05 | 0.501 | 0.01453 | 0.270 | 49.9 | 49.9 | SC | WSC 50.1% | 0.0 | 50.1 | 49.9 | 0.287 | 0.425 | 0.287 |
| HUMAN_NOISE_SWEEP | AND | 0.01 | 0.01 | 0.05 | 0.980 | 0.01819 | 5.441 | 2.0 | 25.9 | W|SC | none 80.4% | 0.0 | 19.6 | 80.4 | 0.272 | 0.455 | 0.272 |
| HUMAN_NOISE_SWEEP | AND | 0.05 | 0.05 | 0.05 | 0.905 | 0.01482 | 4.123 | 16.4 | 34.5 | W|SC | none 83.6% | 0.0 | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 |
| HUMAN_NOISE_SWEEP | AND | 0.1 | 0.1 | 0.05 | 0.820 | 0.00862 | 3.417 | 18.0 | 32.1 | W|SC | none 78.2% | 0.0 | 21.8 | 78.2 | 0.276 | 0.448 | 0.276 |
| HUMAN_NOISE_SWEEP | AND | 0.2 | 0.2 | 0.05 | 0.680 | 0.00851 | 2.764 | 26.0 | 38.4 | SC | none 65.2% | 0.0 | 34.8 | 65.2 | 0.281 | 0.438 | 0.281 |
| HUMAN_NOISE_SWEEP | AND | 0.35 | 0.35 | 0.05 | 0.545 | 0.01256 | 1.694 | 39.6 | 54.3 | WS | none 50.4% | 0.0 | 49.6 | 50.4 | 0.287 | 0.426 | 0.287 |
| HUMAN_NOISE_SWEEP | AND | 0.48 | 0.48 | 0.05 | 0.501 | 0.00187 | 0.204 | 49.9 | 67.6 | WS | none 43.6% | 0.0 | 56.4 | 43.6 | 0.292 | 0.417 | 0.292 |
| HUMAN_NOISE_SWEEP | OR | 0.01 | 0.01 | 0.05 | 0.980 | 0.01819 | 5.426 | 2.0 | 25.9 | W|SC | none 80.4% | 0.0 | 19.6 | 80.4 | 0.272 | 0.455 | 0.272 |
| HUMAN_NOISE_SWEEP | OR | 0.05 | 0.05 | 0.05 | 0.905 | 0.01482 | 4.053 | 16.4 | 34.5 | WS|C | none 83.6% | 0.0 | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 |
| HUMAN_NOISE_SWEEP | OR | 0.1 | 0.1 | 0.05 | 0.820 | 0.00862 | 3.284 | 18.0 | 32.1 | W|SC | none 78.2% | 0.0 | 21.8 | 78.2 | 0.276 | 0.448 | 0.276 |
| HUMAN_NOISE_SWEEP | OR | 0.2 | 0.2 | 0.05 | 0.680 | 0.00851 | 2.527 | 26.0 | 38.4 | SC | none 65.2% | 0.0 | 34.8 | 65.2 | 0.281 | 0.438 | 0.281 |
| HUMAN_NOISE_SWEEP | OR | 0.35 | 0.35 | 0.05 | 0.545 | 0.01256 | 1.470 | 39.6 | 54.3 | WS | none 50.4% | 0.0 | 49.6 | 50.4 | 0.287 | 0.426 | 0.287 |
| HUMAN_NOISE_SWEEP | OR | 0.48 | 0.48 | 0.05 | 0.501 | 0.00187 | 0.174 | 49.9 | 67.6 | WS | none 43.6% | 0.0 | 56.4 | 43.6 | 0.292 | 0.417 | 0.292 |
| HUMAN_NOISE_SWEEP | XOR | 0.01 | 0.01 | 0.05 | 0.980 | 0.10096 | 2.526 | 98.0 | 98.0 | WSC | WSC 98.0% | 0.0 | 98.0 | 2.0 | 0.251 | 0.499 | 0.251 |
| HUMAN_NOISE_SWEEP | XOR | 0.05 | 0.05 | 0.05 | 0.905 | 0.20091 | 2.323 | 90.5 | 90.5 | WSC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 |
| HUMAN_NOISE_SWEEP | XOR | 0.1 | 0.1 | 0.05 | 0.820 | 0.30997 | 2.102 | 0.0 | 0.0 | none | WSC 82.0% | 0.0 | 82.0 | 18.0 | 0.256 | 0.489 | 0.256 |
| HUMAN_NOISE_SWEEP | XOR | 0.2 | 0.2 | 0.05 | 0.680 | 0.28150 | 1.763 | 0.0 | 0.0 | none | WSC 68.0% | 0.0 | 68.0 | 32.0 | 0.259 | 0.482 | 0.259 |
| HUMAN_NOISE_SWEEP | XOR | 0.35 | 0.35 | 0.05 | 0.545 | 0.15193 | 1.029 | 0.0 | 0.0 | none | WSC 54.5% | 0.0 | 54.5 | 45.5 | 0.259 | 0.481 | 0.259 |
| HUMAN_NOISE_SWEEP | XOR | 0.48 | 0.48 | 0.05 | 0.501 | 0.01453 | 0.097 | 50.1 | 50.1 | WSC | WSC 50.1% | 0.0 | 50.1 | 49.9 | 0.252 | 0.496 | 0.252 |
| HUMAN_NOISE_SWEEP | MAJ | 0.01 | 0.01 | 0.05 | 0.980 | 0.04286 | 12.472 | 2.0 | 2.0 | SC | none 56.4% | 0.0 | 43.6 | 56.4 | 0.256 | 0.487 | 0.256 |
| HUMAN_NOISE_SWEEP | MAJ | 0.05 | 0.05 | 0.05 | 0.905 | 0.05550 | 13.602 | 9.5 | 9.5 | W|SC | none 65.5% | 0.0 | 34.5 | 65.5 | 0.254 | 0.492 | 0.254 |
| HUMAN_NOISE_SWEEP | MAJ | 0.1 | 0.1 | 0.05 | 0.820 | 0.04602 | 13.264 | 18.0 | 18.0 | W|SC | none 64.1% | 0.0 | 35.9 | 64.1 | 0.252 | 0.496 | 0.252 |
| HUMAN_NOISE_SWEEP | MAJ | 0.2 | 0.2 | 0.05 | 0.680 | 0.06567 | 11.430 | 32.0 | 32.0 | SC | none 52.8% | 0.0 | 47.2 | 52.8 | 0.248 | 0.503 | 0.248 |
| HUMAN_NOISE_SWEEP | MAJ | 0.35 | 0.35 | 0.05 | 0.545 | 0.05723 | 7.951 | 64.3 | 64.3 | SC | none 35.7% | 0.0 | 64.3 | 35.7 | 0.239 | 0.522 | 0.239 |
| HUMAN_NOISE_SWEEP | MAJ | 0.48 | 0.48 | 0.05 | 0.501 | 0.00701 | 1.247 | 24.1 | 24.1 | WSC | S 49.9% | 49.9 | 74.0 | 26.0 | 0.222 | 0.556 | 0.222 |
| SYMMETRIC_TEMPERATURE_SWEEP | LITERACY | 0.01 | 0.01 | 0.01 | 0.980 | 0.04264 | 5.083 | 2.0 | 2.0 | SC | WSC 98.0% | 0.0 | 98.0 | 2.0 | 0.272 | 0.455 | 0.272 |
| SYMMETRIC_TEMPERATURE_SWEEP | LITERACY | 0.05 | 0.05 | 0.05 | 0.905 | 0.16717 | 4.388 | 9.5 | 9.5 | SC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.273 | 0.454 | 0.273 |
| SYMMETRIC_TEMPERATURE_SWEEP | LITERACY | 0.1 | 0.1 | 0.1 | 0.820 | 0.13216 | 3.617 | 18.0 | 18.0 | WS | WSC 82.0% | 0.0 | 82.0 | 18.0 | 0.274 | 0.453 | 0.274 |
| SYMMETRIC_TEMPERATURE_SWEEP | LITERACY | 0.2 | 0.2 | 0.2 | 0.680 | 0.07669 | 2.351 | 32.0 | 32.0 | SC | WSC 68.0% | 0.0 | 68.0 | 32.0 | 0.275 | 0.449 | 0.275 |
| SYMMETRIC_TEMPERATURE_SWEEP | LITERACY | 0.35 | 0.35 | 0.35 | 0.545 | 0.02429 | 0.981 | 45.5 | 45.5 | WS | WSC 54.5% | 0.0 | 54.5 | 45.5 | 0.278 | 0.445 | 0.278 |
| SYMMETRIC_TEMPERATURE_SWEEP | LITERACY | 0.48 | 0.48 | 0.48 | 0.501 | 0.00197 | 0.117 | 49.9 | 49.9 | SC | WSC 50.1% | 0.0 | 50.1 | 49.9 | 0.278 | 0.444 | 0.278 |
| SYMMETRIC_TEMPERATURE_SWEEP | AND | 0.01 | 0.01 | 0.01 | 0.980 | 0.00276 | 4.712 | 2.0 | 20.6 | W|SC | none 91.6% | 0.0 | 8.4 | 91.6 | 0.273 | 0.454 | 0.273 |
| SYMMETRIC_TEMPERATURE_SWEEP | AND | 0.05 | 0.05 | 0.05 | 0.905 | 0.01482 | 4.123 | 16.4 | 34.5 | W|SC | none 83.6% | 0.0 | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 |
| SYMMETRIC_TEMPERATURE_SWEEP | AND | 0.1 | 0.1 | 0.1 | 0.820 | 0.03245 | 3.456 | 18.0 | 35.5 | W|SC | none 74.5% | 0.0 | 25.5 | 74.5 | 0.274 | 0.451 | 0.274 |
| SYMMETRIC_TEMPERATURE_SWEEP | AND | 0.2 | 0.2 | 0.2 | 0.680 | 0.05343 | 2.317 | 20.8 | 37.0 | WS | none 59.2% | 0.0 | 40.8 | 59.2 | 0.276 | 0.448 | 0.276 |
| SYMMETRIC_TEMPERATURE_SWEEP | AND | 0.35 | 0.35 | 0.35 | 0.545 | 0.01789 | 0.993 | 45.5 | 59.9 | WS | none 43.9% | 0.0 | 56.1 | 43.9 | 0.278 | 0.444 | 0.278 |
| SYMMETRIC_TEMPERATURE_SWEEP | AND | 0.48 | 0.48 | 0.48 | 0.501 | 0.00148 | 0.117 | 49.9 | 62.7 | WS | none 37.8% | 0.0 | 62.2 | 37.8 | 0.278 | 0.444 | 0.278 |
| SYMMETRIC_TEMPERATURE_SWEEP | OR | 0.01 | 0.01 | 0.01 | 0.980 | 0.00276 | 4.696 | 2.0 | 20.6 | WS|C | none 91.6% | 0.0 | 8.4 | 91.6 | 0.273 | 0.454 | 0.273 |
| SYMMETRIC_TEMPERATURE_SWEEP | OR | 0.05 | 0.05 | 0.05 | 0.905 | 0.01482 | 4.053 | 16.4 | 34.5 | WS|C | none 83.6% | 0.0 | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 |
| SYMMETRIC_TEMPERATURE_SWEEP | OR | 0.1 | 0.1 | 0.1 | 0.820 | 0.03245 | 3.338 | 18.0 | 35.5 | W|SC | none 74.5% | 0.0 | 25.5 | 74.5 | 0.274 | 0.451 | 0.274 |
| SYMMETRIC_TEMPERATURE_SWEEP | OR | 0.2 | 0.2 | 0.2 | 0.680 | 0.05343 | 2.164 | 20.8 | 37.0 | WS | none 59.2% | 0.0 | 40.8 | 59.2 | 0.276 | 0.448 | 0.276 |
| SYMMETRIC_TEMPERATURE_SWEEP | OR | 0.35 | 0.35 | 0.35 | 0.545 | 0.01789 | 0.889 | 45.5 | 59.9 | WS | none 43.9% | 0.0 | 56.1 | 43.9 | 0.278 | 0.444 | 0.278 |
| SYMMETRIC_TEMPERATURE_SWEEP | OR | 0.48 | 0.48 | 0.48 | 0.501 | 0.00148 | 0.103 | 49.9 | 62.7 | WS | none 37.8% | 0.0 | 62.2 | 37.8 | 0.278 | 0.444 | 0.278 |
| SYMMETRIC_TEMPERATURE_SWEEP | XOR | 0.01 | 0.01 | 0.01 | 0.980 | 0.04264 | 2.851 | 98.0 | 98.0 | WSC | WSC 98.0% | 0.0 | 98.0 | 2.0 | 0.251 | 0.499 | 0.251 |
| SYMMETRIC_TEMPERATURE_SWEEP | XOR | 0.05 | 0.05 | 0.05 | 0.905 | 0.20091 | 2.323 | 90.5 | 90.5 | WSC | WSC 90.5% | 0.0 | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 |
| SYMMETRIC_TEMPERATURE_SWEEP | XOR | 0.1 | 0.1 | 0.1 | 0.820 | 0.30910 | 1.796 | 0.0 | 0.0 | none | WSC 82.0% | 0.0 | 82.0 | 18.0 | 0.256 | 0.488 | 0.256 |
| SYMMETRIC_TEMPERATURE_SWEEP | XOR | 0.2 | 0.2 | 0.2 | 0.680 | 0.17359 | 1.060 | 24.6 | 24.6 | WSC | WSC 68.0% | 0.0 | 68.0 | 32.0 | 0.261 | 0.478 | 0.261 |
| SYMMETRIC_TEMPERATURE_SWEEP | XOR | 0.35 | 0.35 | 0.35 | 0.545 | 0.05197 | 0.408 | 54.5 | 54.5 | WSC | WSC 54.5% | 0.0 | 54.5 | 45.5 | 0.267 | 0.466 | 0.267 |
| SYMMETRIC_TEMPERATURE_SWEEP | XOR | 0.48 | 0.48 | 0.48 | 0.501 | 0.00398 | 0.047 | 50.1 | 50.1 | WSC | WSC 50.1% | 0.0 | 50.1 | 49.9 | 0.269 | 0.462 | 0.269 |
| SYMMETRIC_TEMPERATURE_SWEEP | MAJ | 0.01 | 0.01 | 0.01 | 0.980 | 0.01087 | 16.264 | 2.0 | 2.0 | WS | none 73.0% | 0.0 | 27.0 | 73.0 | 0.254 | 0.491 | 0.254 |
| SYMMETRIC_TEMPERATURE_SWEEP | MAJ | 0.05 | 0.05 | 0.05 | 0.905 | 0.05550 | 13.602 | 9.5 | 9.5 | W|SC | none 65.5% | 0.0 | 34.5 | 65.5 | 0.254 | 0.492 | 0.254 |
| SYMMETRIC_TEMPERATURE_SWEEP | MAJ | 0.1 | 0.1 | 0.1 | 0.820 | 0.11400 | 10.754 | 0.0 | 0.0 | none | none 57.0% | 18.0 | 43.0 | 57.0 | 0.253 | 0.494 | 0.253 |
| SYMMETRIC_TEMPERATURE_SWEEP | MAJ | 0.2 | 0.2 | 0.2 | 0.680 | 0.15266 | 6.417 | 0.0 | 0.0 | none | none 43.0% | 32.0 | 57.0 | 43.0 | 0.252 | 0.496 | 0.252 |
| SYMMETRIC_TEMPERATURE_SWEEP | MAJ | 0.35 | 0.35 | 0.35 | 0.545 | 0.04208 | 2.389 | 25.0 | 25.0 | WSC | S 45.5% | 45.5 | 70.5 | 29.5 | 0.250 | 0.499 | 0.250 |
| SYMMETRIC_TEMPERATURE_SWEEP | MAJ | 0.48 | 0.48 | 0.48 | 0.501 | 0.00301 | 0.272 | 0.0 | 0.0 | none | S 49.9% | 49.9 | 74.9 | 25.1 | 0.248 | 0.504 | 0.248 |
