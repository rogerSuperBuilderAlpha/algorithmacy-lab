# Findings: Platform Competition vs. Algorithmic Monopoly (W, S1, S2, C)

PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, exact minimal cm, 60 systems. Stationary residual max 1.3e-15. No exceptions, warnings or NaNs.

## Answers

1. 50/50 multi-homing does not reduce algorithmic dominance. Compared with monopoly (q = 1), at q = 0.5 the platform causal share alpha_AI rises in all 6 matchups (by 2.7 to 5.7 percentage points) and full-system E[phi_s] rises from 0 in all 6 matchups (to 0.006-0.232). At monopoly the unused platform has no outgoing edges, so the 4-node system is reducible (phi_s = 0) even though the triad containing the used platform is often a complex (XOR: 90.5% of pi). Splitting usage connects both platforms to both humans, so competition integrates the platforms rather than dissolving them. Human alignment P(W=C) falls at q = 0.5 (0.905 -> 0.743-0.867).

| Matchup | phi_s q=1 | phi_s q=0.5 | alpha_AI q=1 | alpha_AI q=0.5 |
|---|---|---|---|---|
| AND_vs_AND | 0.00000 | 0.00601 | 45.1% | 50.8% |
| XOR_vs_XOR | 0.00000 | 0.23213 | 50.0% | 54.5% |
| XOR_vs_AND | 0.00000 | 0.09354 | 51.1% | 53.9% |
| XOR_vs_PASSIVE | 0.00000 | 0.11688 | 51.4% | 54.1% |
| MAJ_vs_PASSIVE | 0.00000 | 0.12842 | 48.5% | 52.8% |
| AND_vs_OR | 0.00000 | 0.13480 | 43.8% | 48.0% |

2. Polarization depends on the platforms. At POLARIZED_SILOS q = 1 (W uses only S1, C only S2):
- XOR_vs_XOR keeps the organization together: P(W=C) = 0.828, full 4-node complex on 90.5% of pi, E[phi_s] = 0.268 (higher than any multi-homing XOR value). Both XOR platforms compute the same parity W xor C, so each human's platform carries the other human's information.
- AND_vs_OR does not couple them: P(W=C) = 0.500, dyads on 95.2% of pi, full complex 2.3%.
- AND_vs_AND: P(W=C) = 0.828 but the complex collapses (empty 78.1%, dyads 21.7%, full 0.2%).
- XOR_vs_AND: P(W=C) = 0.383 (below chance), dyads 90.7%.
- XOR_vs_PASSIVE: P(W=C) = 0.500, dyads 75.0%, full 25.0%.
- MAJ_vs_PASSIVE: P(W=C) = 0.744, dyads 92.0%, full 8.0%.
So only two identical co-optive (XOR) platforms keep a polarized organization integrated; asymmetric polarization fragments it into silos.

3. XOR_vs_PASSIVE, multi-homing: the XOR triad {W, S1, C} dominates while the passive challenger's share 1-q <= 0.27 (q >= 0.73: triad S1 on ~80.5-81.2% of pi, full complex 0). At q = 0.72 (passive share 0.28) the full 4-node complex takes over (46.6%, triad S1 33.6%). The critical passive-challenger market share is therefore between 0.27 and 0.28. Note the passive platform's triad {W, S2, C} is itself the complex when the passive platform holds the monopoly (q = 0: 90.5%), so "passive" is not causally inert.

Fine sweep (XOR_vs_PASSIVE, MULTI_HOMING):

| q (S1 share) | passive challenger share 1-q | full4 % | triad S1 % | triad S2 % |
|---|---|---|---|---|
| 0.5 | 0.5 | 39.5 | 36.6 | 0.0 |
| 0.55 | 0.45 | 40.4 | 26.7 | 9.4 |
| 0.6 | 0.4 | 41.7 | 26.4 | 9.2 |
| 0.625 | 0.375 | 42.5 | 35.2 | 0.0 |
| 0.65 | 0.35 | 43.4 | 34.8 | 0.0 |
| 0.7 | 0.3 | 45.6 | 34.0 | 0.0 |
| 0.71 | 0.29 | 46.1 | 33.8 | 0.0 |
| 0.72 | 0.28 | 46.6 | 33.6 | 0.0 |
| 0.73 | 0.27 | 0.0 | 80.5 | 0.0 |
| 0.74 | 0.26 | 0.0 | 80.8 | 0.0 |
| 0.745 | 0.255 | 0.0 | 81.0 | 0.0 |
| 0.75 | 0.25 | 0.0 | 81.2 | 0.0 |
## PyPhi 2.0 audit

Using cm = ones instead of the minimal cm changes E[Phi] in 8 systems, all POLARIZED_SILOS at q in {0, 1}, where the minimal cm splits into two disjoint dyads; phi_s is unchanged (0). The ones matrix adds connections absent from the TPM, so the minimal-cm values are correct. This is the known cm over-specification behaviour (Bug #28); no new bug, no reproducer written. Large Phi in MAJ_vs_PASSIVE (up to 28.5) comes from many relations (E|R| up to 166) and is not an error.

## Full table

| Matchup | Market | q | P(W=C) | E[phi_s] | E[Phi] | E|D| | E|R| | full4 % | triad S1 % | triad S2 % | dyad % | empty % | aW | aS1 | aS2 | aC | aAI % | top complexes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AND_vs_AND | MULTI_HOMING | 0.0 | 0.9050 | 0.00000 | 4.4801 | 3.11 | 4.76 | 0.0 | 0.0 | 6.9 | 9.5 | 83.6 | 0.275 | 0.108 | 0.342 | 0.275 | 45.1 | none 83.6%; WS2C 6.9%; S2C 4.8% |
| AND_vs_AND | MULTI_HOMING | 0.25 | 0.8761 | 0.00599 | 5.1039 | 4.81 | 9.83 | 0.0 | 0.0 | 3.6 | 12.4 | 84.0 | 0.259 | 0.184 | 0.298 | 0.259 | 48.2 | none 84.0%; S2C 6.2%; WS2 6.2% |
| AND_vs_AND | MULTI_HOMING | 0.5 | 0.8665 | 0.00600 | 5.1864 | 4.60 | 9.53 | 2.0 | 0.7 | 0.7 | 1.3 | 83.2 | 0.246 | 0.254 | 0.254 | 0.246 | 50.8 | none 83.2%; WS1S2 6.0%; S1S2C 6.0% |
| AND_vs_AND | MULTI_HOMING | 0.75 | 0.8761 | 0.00599 | 5.1039 | 4.81 | 9.83 | 0.0 | 3.6 | 0.0 | 12.4 | 84.0 | 0.259 | 0.298 | 0.184 | 0.259 | 48.2 | none 84.0%; S1C 6.2%; WS1 6.2% |
| AND_vs_AND | MULTI_HOMING | 1.0 | 0.9050 | 0.00000 | 4.4801 | 3.11 | 4.76 | 0.0 | 6.9 | 0.0 | 9.5 | 83.6 | 0.275 | 0.342 | 0.108 | 0.275 | 45.1 | none 83.6%; WS1C 6.9%; WS1 4.8% |
| AND_vs_AND | POLARIZED_SILOS | 0.0 | 0.8280 | 0.00034 | 3.5474 | 3.73 | 4.61 | 0.2 | 0.0 | 0.0 | 21.7 | 78.1 | 0.267 | 0.233 | 0.233 | 0.267 | 46.5 | none 78.1%; WS2 8.6%; S1C 8.6% |
| AND_vs_AND | POLARIZED_SILOS | 0.25 | 0.8569 | 0.00415 | 4.4410 | 4.79 | 8.05 | 1.4 | 0.0 | 0.0 | 25.3 | 73.3 | 0.253 | 0.247 | 0.247 | 0.253 | 49.3 | none 73.3%; S1C + WS2 10.9%; WS2 7.2% |
| AND_vs_AND | POLARIZED_SILOS | 0.5 | 0.8665 | 0.00600 | 5.1864 | 4.60 | 9.53 | 2.0 | 0.7 | 0.7 | 1.3 | 83.2 | 0.246 | 0.254 | 0.254 | 0.246 | 50.8 | none 83.2%; WS1S2 6.0%; S1S2C 6.0% |
| AND_vs_AND | POLARIZED_SILOS | 0.75 | 0.8569 | 0.00415 | 4.4410 | 4.79 | 8.05 | 1.4 | 0.0 | 0.0 | 25.3 | 73.3 | 0.253 | 0.247 | 0.247 | 0.253 | 49.3 | none 73.3%; S2C + WS1 10.9%; WS1 7.2% |
| AND_vs_AND | POLARIZED_SILOS | 1.0 | 0.8280 | 0.00034 | 3.5474 | 3.73 | 4.61 | 0.2 | 0.0 | 0.0 | 21.7 | 78.1 | 0.267 | 0.233 | 0.233 | 0.267 | 46.5 | none 78.1%; WS1 8.6%; S2C 8.6% |
| XOR_vs_XOR | MULTI_HOMING | 0.0 | 0.9050 | 0.00000 | 2.9771 | 1.86 | 1.73 | 0.0 | 0.0 | 90.5 | 0.0 | 9.5 | 0.250 | 0.127 | 0.373 | 0.250 | 50.0 | WS2C 90.5%; none 9.5% |
| XOR_vs_XOR | MULTI_HOMING | 0.25 | 0.8761 | 0.08615 | 4.4374 | 3.64 | 7.13 | 0.0 | 0.0 | 87.6 | 0.0 | 12.4 | 0.238 | 0.206 | 0.318 | 0.238 | 52.4 | WS2C 87.6%; none 12.4% |
| XOR_vs_XOR | MULTI_HOMING | 0.5 | 0.8665 | 0.23213 | 5.4834 | 3.58 | 7.07 | 78.4 | 4.1 | 4.1 | 0.0 | 13.3 | 0.227 | 0.273 | 0.273 | 0.227 | 54.5 | WS1S2C 78.4%; none 13.3%; WS2C 4.1% |
| XOR_vs_XOR | MULTI_HOMING | 0.75 | 0.8761 | 0.08615 | 4.4374 | 3.64 | 7.13 | 0.0 | 87.6 | 0.0 | 0.0 | 12.4 | 0.238 | 0.318 | 0.206 | 0.238 | 52.4 | WS1C 87.6%; none 12.4% |
| XOR_vs_XOR | MULTI_HOMING | 1.0 | 0.9050 | 0.00000 | 2.9771 | 1.86 | 1.73 | 0.0 | 90.5 | 0.0 | 0.0 | 9.5 | 0.250 | 0.373 | 0.127 | 0.250 | 50.0 | WS1C 90.5%; none 9.5% |
| XOR_vs_XOR | POLARIZED_SILOS | 0.0 | 0.8280 | 0.26788 | 1.5973 | 1.91 | 2.65 | 90.5 | 0.0 | 0.0 | 0.0 | 9.5 | 0.248 | 0.252 | 0.252 | 0.248 | 50.4 | WS1S2C 90.5%; none 9.5% |
| XOR_vs_XOR | POLARIZED_SILOS | 0.25 | 0.8569 | 0.23458 | 3.3516 | 3.67 | 7.02 | 79.3 | 0.0 | 0.0 | 0.0 | 20.7 | 0.234 | 0.266 | 0.266 | 0.234 | 53.2 | WS1S2C 79.3%; none 20.7% |
| XOR_vs_XOR | POLARIZED_SILOS | 0.5 | 0.8665 | 0.23213 | 5.4834 | 3.58 | 7.07 | 78.4 | 4.1 | 4.1 | 0.0 | 13.3 | 0.227 | 0.273 | 0.273 | 0.227 | 54.5 | WS1S2C 78.4%; none 13.3%; WS2C 4.1% |
| XOR_vs_XOR | POLARIZED_SILOS | 0.75 | 0.8569 | 0.23458 | 3.3516 | 3.67 | 7.02 | 79.3 | 0.0 | 0.0 | 0.0 | 20.7 | 0.234 | 0.266 | 0.266 | 0.234 | 53.2 | WS1S2C 79.3%; none 20.7% |
| XOR_vs_XOR | POLARIZED_SILOS | 1.0 | 0.8280 | 0.26788 | 1.5973 | 1.91 | 2.65 | 90.5 | 0.0 | 0.0 | 0.0 | 9.5 | 0.248 | 0.252 | 0.252 | 0.248 | 50.4 | WS1S2C 90.5%; none 9.5% |
| XOR_vs_AND | MULTI_HOMING | 0.0 | 0.9050 | 0.00000 | 5.3715 | 3.79 | 6.76 | 0.0 | 0.0 | 6.9 | 9.5 | 83.6 | 0.249 | 0.149 | 0.353 | 0.249 | 50.2 | none 83.6%; WS2C 6.9%; WS2 4.8% |
| XOR_vs_AND | MULTI_HOMING | 0.25 | 0.8050 | 0.04963 | 5.3738 | 4.92 | 10.05 | 0.0 | 53.8 | 1.3 | 19.5 | 25.4 | 0.236 | 0.231 | 0.298 | 0.236 | 52.9 | WS1C 53.8%; none 25.4%; S2C + WS1 6.5% |
| XOR_vs_AND | MULTI_HOMING | 0.5 | 0.7434 | 0.09354 | 4.6554 | 3.99 | 9.29 | 0.0 | 72.5 | 1.9 | 25.7 | 0.0 | 0.231 | 0.292 | 0.247 | 0.231 | 53.9 | WS1C 72.5%; S1C + WS2 12.8%; S2C + WS1 12.8% |
| XOR_vs_AND | MULTI_HOMING | 0.75 | 0.7875 | 0.08810 | 4.7748 | 4.76 | 8.19 | 0.0 | 78.8 | 0.0 | 21.2 | 0.0 | 0.239 | 0.341 | 0.181 | 0.239 | 52.2 | WS1C 78.8%; S2C + WS1 6.5%; S1C + WS2 6.5% |
| XOR_vs_AND | MULTI_HOMING | 1.0 | 0.9050 | 0.00000 | 4.0173 | 3.81 | 5.25 | 0.0 | 90.5 | 0.0 | 9.5 | 0.0 | 0.244 | 0.397 | 0.115 | 0.244 | 51.1 | WS1C 90.5%; WS1 4.8%; S1C 4.8% |
| XOR_vs_AND | POLARIZED_SILOS | 0.0 | 0.3833 | 0.01655 | 2.0183 | 3.35 | 2.98 | 9.3 | 0.0 | 0.0 | 90.7 | 0.0 | 0.257 | 0.284 | 0.224 | 0.235 | 50.8 | S1C + WS2 55.5%; S1C 35.2%; WS1S2C 9.3% |
| XOR_vs_AND | POLARIZED_SILOS | 0.25 | 0.6818 | 0.06602 | 3.7550 | 4.88 | 8.56 | 6.5 | 0.0 | 0.2 | 93.2 | 0.0 | 0.238 | 0.289 | 0.239 | 0.234 | 52.8 | S1C 63.8%; S1C + WS2 29.4%; WS1S2C 6.5% |
| XOR_vs_AND | POLARIZED_SILOS | 0.5 | 0.7434 | 0.09354 | 4.6554 | 3.99 | 9.29 | 0.0 | 72.5 | 1.9 | 25.7 | 0.0 | 0.231 | 0.292 | 0.247 | 0.231 | 53.9 | WS1C 72.5%; S1C + WS2 12.8%; S2C + WS1 12.8% |
| XOR_vs_AND | POLARIZED_SILOS | 0.75 | 0.6818 | 0.06602 | 3.7550 | 4.88 | 8.56 | 6.5 | 0.0 | 0.2 | 93.2 | 0.0 | 0.234 | 0.289 | 0.239 | 0.238 | 52.8 | WS1 63.8%; S2C + WS1 29.4%; WS1S2C 6.5% |
| XOR_vs_AND | POLARIZED_SILOS | 1.0 | 0.3833 | 0.01655 | 2.0183 | 3.35 | 2.98 | 9.3 | 0.0 | 0.0 | 90.7 | 0.0 | 0.235 | 0.284 | 0.224 | 0.257 | 50.8 | S2C + WS1 55.5%; WS1 35.2%; WS1S2C 9.3% |
| XOR_vs_PASSIVE | MULTI_HOMING | 0.0 | 0.9050 | 0.00000 | 5.2603 | 3.67 | 7.29 | 0.0 | 0.0 | 90.5 | 0.0 | 9.5 | 0.243 | 0.152 | 0.362 | 0.243 | 51.4 | WS2C 90.5%; none 9.5% |
| XOR_vs_PASSIVE | MULTI_HOMING | 0.25 | 0.7899 | 0.07897 | 5.7878 | 4.47 | 9.66 | 40.2 | 0.0 | 38.8 | 13.0 | 8.0 | 0.237 | 0.213 | 0.313 | 0.237 | 52.7 | WS1S2C 40.2%; WS2C 38.8%; none 8.0% |
| XOR_vs_PASSIVE | MULTI_HOMING | 0.5 | 0.7607 | 0.11688 | 5.6741 | 3.96 | 8.88 | 39.5 | 36.6 | 0.0 | 11.5 | 0.0 | 0.229 | 0.276 | 0.266 | 0.229 | 54.1 | WS1S2C 39.5%; WS1C 36.6%; WS1S2 6.2% |
| XOR_vs_PASSIVE | MULTI_HOMING | 0.75 | 0.8115 | 0.09465 | 5.2062 | 4.62 | 8.26 | 0.0 | 81.2 | 0.0 | 18.8 | 0.0 | 0.236 | 0.321 | 0.207 | 0.236 | 52.9 | WS1C 81.2%; S2C + WS1 5.6%; S1C + WS2 5.6% |
| XOR_vs_PASSIVE | MULTI_HOMING | 1.0 | 0.9050 | 0.00000 | 4.4588 | 3.81 | 5.25 | 0.0 | 90.5 | 0.0 | 9.5 | 0.0 | 0.243 | 0.366 | 0.148 | 0.243 | 51.4 | WS1C 90.5%; WS1 4.8%; S1C 4.8% |
| XOR_vs_PASSIVE | POLARIZED_SILOS | 0.0 | 0.5000 | 0.07400 | 1.9796 | 3.00 | 2.50 | 25.0 | 0.0 | 0.0 | 75.0 | 0.0 | 0.244 | 0.267 | 0.244 | 0.244 | 51.1 | S1C + WS2 75.0%; WS1S2C 25.0% |
| XOR_vs_PASSIVE | POLARIZED_SILOS | 0.25 | 0.7107 | 0.11195 | 3.8548 | 4.58 | 8.42 | 33.2 | 0.0 | 0.0 | 66.8 | 0.0 | 0.234 | 0.272 | 0.259 | 0.234 | 53.1 | S1C + WS2 66.8%; WS1S2C 33.2% |
| XOR_vs_PASSIVE | POLARIZED_SILOS | 0.5 | 0.7607 | 0.11688 | 5.6741 | 3.96 | 8.88 | 39.5 | 36.6 | 0.0 | 11.5 | 0.0 | 0.229 | 0.276 | 0.266 | 0.229 | 54.1 | WS1S2C 39.5%; WS1C 36.6%; WS1S2 6.2% |
| XOR_vs_PASSIVE | POLARIZED_SILOS | 0.75 | 0.7107 | 0.11195 | 3.8548 | 4.58 | 8.42 | 33.2 | 0.0 | 0.0 | 66.8 | 0.0 | 0.234 | 0.272 | 0.259 | 0.234 | 53.1 | S2C + WS1 66.8%; WS1S2C 33.2% |
| XOR_vs_PASSIVE | POLARIZED_SILOS | 1.0 | 0.5000 | 0.07400 | 1.9796 | 3.00 | 2.50 | 25.0 | 0.0 | 0.0 | 75.0 | 0.0 | 0.244 | 0.267 | 0.244 | 0.244 | 51.1 | S2C + WS1 75.0%; WS1S2C 25.0% |
| MAJ_vs_PASSIVE | MULTI_HOMING | 0.0 | 0.9050 | 0.00000 | 6.2484 | 4.16 | 11.39 | 0.0 | 0.0 | 90.5 | 0.0 | 0.0 | 0.261 | 0.171 | 0.308 | 0.261 | 47.9 | WS2C 90.5%; S1 9.5% |
| MAJ_vs_PASSIVE | MULTI_HOMING | 0.25 | 0.8588 | 0.10098 | 21.3635 | 6.98 | 131.11 | 0.0 | 0.0 | 85.9 | 14.1 | 0.0 | 0.245 | 0.252 | 0.258 | 0.245 | 51.0 | WS2C 85.9%; S1 + WS2 7.1%; S1 + S2C 7.1% |
| MAJ_vs_PASSIVE | MULTI_HOMING | 0.5 | 0.8403 | 0.12842 | 28.3585 | 7.08 | 145.24 | 21.0 | 4.0 | 59.0 | 16.0 | 0.0 | 0.236 | 0.309 | 0.219 | 0.236 | 52.8 | WS2C 59.0%; WS1S2C 21.0%; S1 + S2C 6.7% |
| MAJ_vs_PASSIVE | MULTI_HOMING | 0.75 | 0.8588 | 0.06353 | 28.4959 | 7.81 | 166.13 | 0.0 | 20.8 | 55.9 | 14.1 | 9.2 | 0.243 | 0.344 | 0.170 | 0.243 | 51.3 | WS2C 55.9%; WS1C 20.8%; none 9.2% |
| MAJ_vs_PASSIVE | MULTI_HOMING | 1.0 | 0.9050 | 0.00000 | 13.4368 | 5.06 | 43.41 | 0.0 | 25.0 | 0.0 | 1.3 | 65.5 | 0.257 | 0.381 | 0.104 | 0.257 | 48.5 | none 65.5%; WS1C 25.0%; S1 8.2% |
| MAJ_vs_PASSIVE | POLARIZED_SILOS | 0.0 | 0.7441 | 0.02356 | 5.2376 | 4.01 | 11.98 | 8.0 | 0.0 | 0.0 | 92.0 | 0.0 | 0.241 | 0.301 | 0.202 | 0.256 | 50.3 | WS2 63.2%; S1C + WS2 21.5%; WS1S2C 8.0% |
| MAJ_vs_PASSIVE | POLARIZED_SILOS | 0.25 | 0.8200 | 0.08689 | 22.0226 | 7.28 | 150.12 | 18.2 | 0.0 | 0.0 | 81.8 | 0.0 | 0.236 | 0.306 | 0.216 | 0.242 | 52.2 | WS2 60.0%; WS1S2C 18.2%; S1C + WS2 14.7% |
| MAJ_vs_PASSIVE | POLARIZED_SILOS | 0.5 | 0.8403 | 0.12842 | 28.3585 | 7.08 | 145.24 | 21.0 | 4.0 | 59.0 | 16.0 | 0.0 | 0.236 | 0.309 | 0.219 | 0.236 | 52.8 | WS2C 59.0%; WS1S2C 21.0%; S1 + S2C 6.7% |
| MAJ_vs_PASSIVE | POLARIZED_SILOS | 0.75 | 0.8200 | 0.08689 | 22.0226 | 7.28 | 150.12 | 18.2 | 0.0 | 0.0 | 81.8 | 0.0 | 0.242 | 0.306 | 0.216 | 0.236 | 52.2 | S2C 60.0%; WS1S2C 18.2%; S2C + WS1 14.7% |
| MAJ_vs_PASSIVE | POLARIZED_SILOS | 1.0 | 0.7441 | 0.02356 | 5.2376 | 4.01 | 11.98 | 8.0 | 0.0 | 0.0 | 92.0 | 0.0 | 0.256 | 0.301 | 0.202 | 0.241 | 50.3 | S2C 63.2%; S2C + WS1 21.5%; WS1S2C 8.0% |
| AND_vs_OR | MULTI_HOMING | 0.0 | 0.9050 | 0.00000 | 6.6355 | 3.71 | 6.68 | 0.0 | 0.0 | 6.9 | 9.5 | 83.6 | 0.281 | 0.148 | 0.290 | 0.281 | 43.8 | none 83.6%; WS2C 6.9%; WS2 4.8% |
| AND_vs_OR | MULTI_HOMING | 0.25 | 0.8357 | 0.07563 | 7.0682 | 5.05 | 10.89 | 26.7 | 32.2 | 6.5 | 16.4 | 18.1 | 0.270 | 0.207 | 0.254 | 0.270 | 46.1 | WS1C 32.2%; WS1S2C 26.7%; none 18.1% |
| AND_vs_OR | MULTI_HOMING | 0.5 | 0.8014 | 0.13480 | 6.1765 | 4.64 | 10.82 | 59.6 | 1.5 | 1.5 | 19.9 | 17.4 | 0.260 | 0.240 | 0.240 | 0.260 | 48.0 | WS1S2C 59.6%; none 17.4%; S2C + WS1 9.9% |
| AND_vs_OR | MULTI_HOMING | 0.75 | 0.8357 | 0.07563 | 6.9844 | 5.01 | 10.85 | 26.7 | 6.5 | 32.2 | 16.4 | 18.1 | 0.270 | 0.254 | 0.207 | 0.270 | 46.1 | WS2C 32.2%; WS1S2C 26.7%; none 18.1% |
| AND_vs_OR | MULTI_HOMING | 1.0 | 0.9050 | 0.00000 | 6.5019 | 3.67 | 6.64 | 0.0 | 6.9 | 0.0 | 9.5 | 83.6 | 0.281 | 0.290 | 0.148 | 0.281 | 43.8 | none 83.6%; WS1C 6.9%; S1C 4.8% |
| AND_vs_OR | POLARIZED_SILOS | 0.0 | 0.5000 | 0.00668 | 2.5085 | 2.98 | 3.02 | 2.3 | 0.0 | 0.0 | 95.2 | 2.5 | 0.268 | 0.233 | 0.233 | 0.268 | 46.5 | S1C + WS2 45.2%; WS2 25.0%; S1C 25.0% |
| AND_vs_OR | POLARIZED_SILOS | 0.25 | 0.7574 | 0.06570 | 5.0947 | 4.94 | 10.77 | 28.7 | 13.4 | 13.4 | 44.2 | 0.3 | 0.266 | 0.234 | 0.234 | 0.266 | 46.9 | WS1S2C 28.7%; S1C + WS2 17.0%; WS2C 13.4% |
| AND_vs_OR | POLARIZED_SILOS | 0.5 | 0.8014 | 0.13480 | 6.1765 | 4.64 | 10.82 | 59.6 | 1.5 | 1.5 | 19.9 | 17.4 | 0.260 | 0.240 | 0.240 | 0.260 | 48.0 | WS1S2C 59.6%; none 17.4%; S2C + WS1 9.9% |
| AND_vs_OR | POLARIZED_SILOS | 0.75 | 0.7574 | 0.06570 | 5.0947 | 4.94 | 10.77 | 28.7 | 13.4 | 13.4 | 44.2 | 0.3 | 0.266 | 0.234 | 0.234 | 0.266 | 46.9 | WS1S2C 28.7%; S2C + WS1 17.0%; WS1C 13.4% |
| AND_vs_OR | POLARIZED_SILOS | 1.0 | 0.5000 | 0.00668 | 2.5085 | 2.98 | 3.02 | 2.3 | 0.0 | 0.0 | 95.2 | 2.5 | 0.268 | 0.233 | 0.233 | 0.268 | 46.5 | S2C + WS1 45.2%; S2C 25.0%; WS1 25.0% |
