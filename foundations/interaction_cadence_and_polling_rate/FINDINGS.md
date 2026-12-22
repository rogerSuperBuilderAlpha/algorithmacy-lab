# Findings: Interaction Cadence, Batch vs Real-Time Polling and the Lazy-Chain Limit (W, S, C)

PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, exact minimal cm, 90 systems. Max stationary residual 1.5e-15 (8.3e-16 at f = 0.05). No exceptions, warnings or NaNs. At f = 1 the three regimes are identical, as designed.

## Means over the 5 gates

| Regime | f | alpha_S % | alpha_H % | P(W=C) | E[phi_s] | E[Phi] | TM strict % | TM lenient % | S in complex % |
|---|---|---|---|---|---|---|---|---|---|
| HUMAN_POLLING_CADENCE | 0.05 | 21.0 | 79.0 | 0.558 | 0.00757 | 4.261 | 0.0 | 0.0 | 8.6 |
| HUMAN_POLLING_CADENCE | 0.1 | 22.5 | 77.5 | 0.602 | 0.01574 | 4.737 | 10.4 | 10.4 | 17.9 |
| HUMAN_POLLING_CADENCE | 0.25 | 27.2 | 72.8 | 0.687 | 0.04527 | 7.034 | 21.9 | 21.9 | 49.5 |
| HUMAN_POLLING_CADENCE | 0.5 | 34.6 | 65.4 | 0.765 | 0.06150 | 9.533 | 22.0 | 22.0 | 46.4 |
| HUMAN_POLLING_CADENCE | 0.75 | 40.2 | 59.8 | 0.822 | 0.08753 | 7.741 | 14.6 | 14.6 | 50.7 |
| HUMAN_POLLING_CADENCE | 1.0 | 46.9 | 53.1 | 0.905 | 0.09064 | 5.698 | 28.5 | 35.7 | 49.6 |
| ALGO_INGESTION_CADENCE | 0.05 | 64.2 | 35.8 | 0.905 | 0.00410 | 2.139 | 0.0 | 0.0 | 100.0 |
| ALGO_INGESTION_CADENCE | 0.1 | 63.0 | 37.0 | 0.905 | 0.00861 | 3.152 | 0.0 | 0.0 | 100.0 |
| ALGO_INGESTION_CADENCE | 0.25 | 59.6 | 40.4 | 0.905 | 0.02821 | 6.132 | 15.8 | 15.8 | 100.0 |
| ALGO_INGESTION_CADENCE | 0.5 | 54.7 | 45.3 | 0.905 | 0.07144 | 9.898 | 20.8 | 20.8 | 100.0 |
| ALGO_INGESTION_CADENCE | 0.75 | 50.8 | 49.2 | 0.905 | 0.09070 | 7.579 | 23.9 | 23.9 | 100.0 |
| ALGO_INGESTION_CADENCE | 1.0 | 46.9 | 53.1 | 0.905 | 0.09064 | 5.698 | 28.5 | 35.7 | 49.6 |
| SYNCHRONIZED_SLOW_CADENCE | 0.05 | 34.3 | 65.7 | 0.533 | 0.00455 | 5.284 | 0.0 | 0.0 | 100.0 |
| SYNCHRONIZED_SLOW_CADENCE | 0.1 | 35.2 | 64.8 | 0.580 | 0.00964 | 5.396 | 6.9 | 6.9 | 100.0 |
| SYNCHRONIZED_SLOW_CADENCE | 0.25 | 37.7 | 62.3 | 0.685 | 0.02465 | 6.058 | 18.5 | 18.5 | 100.0 |
| SYNCHRONIZED_SLOW_CADENCE | 0.5 | 41.1 | 58.9 | 0.779 | 0.04803 | 15.224 | 4.0 | 4.0 | 100.0 |
| SYNCHRONIZED_SLOW_CADENCE | 0.75 | 43.6 | 56.4 | 0.835 | 0.08043 | 9.287 | 16.4 | 16.4 | 100.0 |
| SYNCHRONIZED_SLOW_CADENCE | 1.0 | 46.9 | 53.1 | 0.905 | 0.09064 | 5.698 | 28.5 | 35.7 | 49.6 |

## Answers

Q1 HUMAN_POLLING_CADENCE: lowering human consultation cadence lowers alpha_S and eventually removes TRUE_MACRO. Mean alpha_S falls monotonically from 46.9% (f = 1) to 21.0% (f = 0.05). Strict TRUE_MACRO is 0.0% for all 5 gates at f = 0.05, and the dominant decomposition is the pair of human singletons {W} + {C} (S excluded). At f = 0.10 strict TRUE_MACRO returns to 10.4% on average (AND/OR 14.3%, XOR 23.3%, LITERACY and MAJ 0%). So the threshold lies between f = 0.05 and f = 0.10 on this grid; it is not sharp in the same place for every gate, and TRUE_MACRO is non-monotonic above it (XOR reaches 90.5% at f = 1 but 0% at f = 0.25). Human alignment falls from 0.905 to 0.558.

Q2 ALGO_INGESTION_CADENCE: slow batch caching increases alpha_S but not Phi. Mean alpha_S rises from 46.9% (f = 1) to 64.2% (f = 0.05), monotonically. Mean E[Phi] falls from 5.698 to 2.139, and E[phi_s] falls from 0.0906 to 0.0041. Strict TRUE_MACRO is 0 at f = 0.05 and 0.10. The dominant complex becomes the singleton {S} on 100% of pi for f <= 0.5 (LITERACY) and on 64-100% for the other gates, i.e. S becomes a self-memory store that the humans copy, not a more integrated triad. P(W=C) stays 0.905 at every f because both humans copy S.

Q3 SYNCHRONIZED_SLOW_CADENCE: as f falls to 0.05, strict TRUE_MACRO goes to 0 (0% at f = 0.05 for all gates), E[phi_s] falls from 0.0906 to 0.0046, E[Phi] stays near 5.3 (peak 15.2 at f = 0.5), and alpha_S falls from 46.9% to 34.3%, close to an equal split of 33.3%. The dominant decomposition at f = 0.05 is three singletons {W} + {S} + {C} on 100% of pi, with S a singleton complex because of its self-loop. Alignment falls to 0.533. So macroscopic co-option (TRUE_MACRO, integration) vanishes in the lazy limit, while S keeps a near-equal causal share and remains a singleton complex.

Q4 Audit: no exceptions, warnings or non-finite values; stationary residuals <= 1.5e-15 everywhere including f = 0.05. cm = ones vs minimal cm changes Phi (phi_s unchanged) in 8 systems: HUMAN_POLLING XOR at f = 0.05..0.75 (0.066 to 0.597) and MAJ at f = 1 in all three regimes (2.035). Known cm over-specification behaviour (Bug #28); minimal-cm values reported. No new bug, no reproducer.

## Full table

| Regime | Gate | f | P(W=C) | E[phi_s] | E[Phi] | TM strict % | TM lenient % | CG* | dominant complex | S in complex % | aW | aS | aC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HUMAN_POLLING_CADENCE | LITERACY | 0.05 | 0.569 | 0.01716 | 2.806 | 0.0 | 0.0 | none | C + W 100.0% | 0.0 | 0.414 | 0.171 | 0.414 |
| HUMAN_POLLING_CADENCE | LITERACY | 0.1 | 0.615 | 0.03812 | 3.497 | 0.0 | 0.0 | none | C + W 100.0% | 0.0 | 0.403 | 0.193 | 0.403 |
| HUMAN_POLLING_CADENCE | LITERACY | 0.25 | 0.694 | 0.11496 | 5.958 | 30.6 | 30.6 | WS | WSC 61.1% | 91.7 | 0.374 | 0.253 | 0.374 |
| HUMAN_POLLING_CADENCE | LITERACY | 0.5 | 0.758 | 0.15261 | 7.777 | 24.2 | 24.2 | WS | WSC 63.7% | 87.9 | 0.333 | 0.333 | 0.333 |
| HUMAN_POLLING_CADENCE | LITERACY | 0.75 | 0.807 | 0.15359 | 5.532 | 19.3 | 19.3 | WS | WSC 80.7% | 100.0 | 0.306 | 0.389 | 0.306 |
| HUMAN_POLLING_CADENCE | LITERACY | 1.0 | 0.905 | 0.16717 | 4.388 | 9.5 | 9.5 | SC | WSC 90.5% | 90.5 | 0.273 | 0.454 | 0.273 |
| HUMAN_POLLING_CADENCE | AND | 0.05 | 0.571 | 0.00620 | 3.243 | 0.0 | 0.0 | none | C + W 100.0% | 0.0 | 0.416 | 0.168 | 0.416 |
| HUMAN_POLLING_CADENCE | AND | 0.1 | 0.622 | 0.01088 | 2.911 | 14.3 | 14.3 | WSC | C + W 85.7% | 14.3 | 0.409 | 0.183 | 0.409 |
| HUMAN_POLLING_CADENCE | AND | 0.25 | 0.714 | 0.02121 | 4.068 | 25.4 | 25.4 | WS | C + W 65.0% | 35.0 | 0.383 | 0.234 | 0.383 |
| HUMAN_POLLING_CADENCE | AND | 0.5 | 0.789 | 0.01477 | 5.733 | 21.1 | 21.1 | WS | C + W 72.2% | 27.8 | 0.340 | 0.319 | 0.340 |
| HUMAN_POLLING_CADENCE | AND | 0.75 | 0.833 | 0.01162 | 4.375 | 16.7 | 16.7 | W|SC | C + W 78.1% | 21.9 | 0.309 | 0.382 | 0.309 |
| HUMAN_POLLING_CADENCE | AND | 1.0 | 0.905 | 0.01482 | 4.123 | 16.4 | 34.5 | W|SC | none 83.6% | 16.4 | 0.274 | 0.453 | 0.274 |
| HUMAN_POLLING_CADENCE | OR | 0.05 | 0.571 | 0.00620 | 3.243 | 0.0 | 0.0 | none | C + W 100.0% | 0.0 | 0.416 | 0.168 | 0.416 |
| HUMAN_POLLING_CADENCE | OR | 0.1 | 0.622 | 0.01088 | 2.911 | 14.3 | 14.3 | WSC | C + W 85.7% | 14.3 | 0.409 | 0.183 | 0.409 |
| HUMAN_POLLING_CADENCE | OR | 0.25 | 0.714 | 0.02121 | 4.068 | 25.4 | 25.4 | WS | C + W 65.0% | 35.0 | 0.383 | 0.234 | 0.383 |
| HUMAN_POLLING_CADENCE | OR | 0.5 | 0.789 | 0.01477 | 5.650 | 21.1 | 21.1 | WS | C + W 72.2% | 27.8 | 0.340 | 0.319 | 0.340 |
| HUMAN_POLLING_CADENCE | OR | 0.75 | 0.833 | 0.01162 | 4.239 | 16.7 | 16.7 | WS|C | C + W 78.1% | 21.9 | 0.309 | 0.382 | 0.309 |
| HUMAN_POLLING_CADENCE | OR | 1.0 | 0.905 | 0.01482 | 4.053 | 16.4 | 34.5 | WS|C | none 83.6% | 16.4 | 0.274 | 0.453 | 0.274 |
| HUMAN_POLLING_CADENCE | XOR | 0.05 | 0.508 | 0.00828 | 3.416 | 0.0 | 0.0 | none | C + W 100.0% | 0.0 | 0.370 | 0.259 | 0.370 |
| HUMAN_POLLING_CADENCE | XOR | 0.1 | 0.525 | 0.01884 | 3.616 | 23.3 | 23.3 | WSC | C + W 76.7% | 23.3 | 0.365 | 0.271 | 0.365 |
| HUMAN_POLLING_CADENCE | XOR | 0.25 | 0.592 | 0.06898 | 4.746 | 0.0 | 0.0 | none | C + W 42.5% | 57.5 | 0.347 | 0.306 | 0.347 |
| HUMAN_POLLING_CADENCE | XOR | 0.5 | 0.691 | 0.10095 | 8.118 | 23.4 | 23.4 | WSC | WSC 47.3% | 62.7 | 0.317 | 0.365 | 0.317 |
| HUMAN_POLLING_CADENCE | XOR | 0.75 | 0.791 | 0.22848 | 5.388 | 5.1 | 5.1 | WSC | WSC 79.1% | 85.7 | 0.289 | 0.421 | 0.289 |
| HUMAN_POLLING_CADENCE | XOR | 1.0 | 0.905 | 0.20091 | 2.323 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 0.253 | 0.494 | 0.253 |
| HUMAN_POLLING_CADENCE | MAJ | 0.05 | 0.572 | 0.00000 | 8.596 | 0.0 | 0.0 | none | C + W 57.2% | 42.8 | 0.358 | 0.284 | 0.358 |
| HUMAN_POLLING_CADENCE | MAJ | 0.1 | 0.624 | 0.00000 | 10.752 | 0.0 | 0.0 | none | C + W 62.4% | 37.6 | 0.352 | 0.297 | 0.352 |
| HUMAN_POLLING_CADENCE | MAJ | 0.25 | 0.719 | 0.00000 | 16.328 | 28.1 | 28.1 | WS | C + W 71.9% | 28.1 | 0.333 | 0.334 | 0.333 |
| HUMAN_POLLING_CADENCE | MAJ | 0.5 | 0.800 | 0.02440 | 20.388 | 20.0 | 20.0 | WS | C + W 74.0% | 26.0 | 0.304 | 0.391 | 0.304 |
| HUMAN_POLLING_CADENCE | MAJ | 0.75 | 0.848 | 0.03234 | 19.173 | 15.2 | 15.2 | SC | C + W 76.0% | 24.0 | 0.281 | 0.438 | 0.281 |
| HUMAN_POLLING_CADENCE | MAJ | 1.0 | 0.905 | 0.05550 | 13.602 | 9.5 | 9.5 | W|SC | none 65.5% | 34.5 | 0.254 | 0.492 | 0.254 |
| ALGO_INGESTION_CADENCE | LITERACY | 0.05 | 0.905 | 0.00376 | 2.899 | 0.0 | 0.0 | none | S 100.0% | 100.0 | 0.179 | 0.641 | 0.179 |
| ALGO_INGESTION_CADENCE | LITERACY | 0.1 | 0.905 | 0.00770 | 4.687 | 0.0 | 0.0 | none | S 100.0% | 100.0 | 0.186 | 0.628 | 0.186 |
| ALGO_INGESTION_CADENCE | LITERACY | 0.25 | 0.905 | 0.02080 | 10.069 | 0.0 | 0.0 | none | S 100.0% | 100.0 | 0.204 | 0.591 | 0.204 |
| ALGO_INGESTION_CADENCE | LITERACY | 0.5 | 0.905 | 0.06579 | 16.658 | 0.0 | 0.0 | none | S 100.0% | 100.0 | 0.231 | 0.539 | 0.231 |
| ALGO_INGESTION_CADENCE | LITERACY | 0.75 | 0.905 | 0.11222 | 10.514 | 9.5 | 9.5 | SC | WSC 90.5% | 100.0 | 0.253 | 0.494 | 0.253 |
| ALGO_INGESTION_CADENCE | LITERACY | 1.0 | 0.905 | 0.16717 | 4.388 | 9.5 | 9.5 | SC | WSC 90.5% | 90.5 | 0.273 | 0.454 | 0.273 |
| ALGO_INGESTION_CADENCE | AND | 0.05 | 0.905 | 0.00552 | 2.296 | 0.0 | 0.0 | none | S 100.0% | 100.0 | 0.179 | 0.641 | 0.179 |
| ALGO_INGESTION_CADENCE | AND | 0.1 | 0.905 | 0.01114 | 3.422 | 0.0 | 0.0 | none | S 100.0% | 100.0 | 0.186 | 0.628 | 0.186 |
| ALGO_INGESTION_CADENCE | AND | 0.25 | 0.905 | 0.02907 | 6.552 | 33.9 | 33.9 | WSC | S 66.1% | 100.0 | 0.204 | 0.592 | 0.204 |
| ALGO_INGESTION_CADENCE | AND | 0.5 | 0.905 | 0.05953 | 10.081 | 6.2 | 6.2 | WS | S 63.7% | 100.0 | 0.230 | 0.541 | 0.230 |
| ALGO_INGESTION_CADENCE | AND | 0.75 | 0.905 | 0.04363 | 6.294 | 9.5 | 9.5 | WS|C | S 70.8% | 100.0 | 0.251 | 0.497 | 0.251 |
| ALGO_INGESTION_CADENCE | AND | 1.0 | 0.905 | 0.01482 | 4.123 | 16.4 | 34.5 | W|SC | none 83.6% | 16.4 | 0.274 | 0.453 | 0.274 |
| ALGO_INGESTION_CADENCE | OR | 0.05 | 0.905 | 0.00552 | 2.296 | 0.0 | 0.0 | none | S 100.0% | 100.0 | 0.179 | 0.641 | 0.179 |
| ALGO_INGESTION_CADENCE | OR | 0.1 | 0.905 | 0.01114 | 3.422 | 0.0 | 0.0 | none | S 100.0% | 100.0 | 0.186 | 0.628 | 0.186 |
| ALGO_INGESTION_CADENCE | OR | 0.25 | 0.905 | 0.02907 | 6.552 | 33.9 | 33.9 | WSC | S 66.1% | 100.0 | 0.204 | 0.592 | 0.204 |
| ALGO_INGESTION_CADENCE | OR | 0.5 | 0.905 | 0.05953 | 10.081 | 6.2 | 6.2 | WS | S 63.7% | 100.0 | 0.230 | 0.541 | 0.230 |
| ALGO_INGESTION_CADENCE | OR | 0.75 | 0.905 | 0.04363 | 6.294 | 9.5 | 9.5 | W|SC | S 70.8% | 100.0 | 0.251 | 0.497 | 0.251 |
| ALGO_INGESTION_CADENCE | OR | 1.0 | 0.905 | 0.01482 | 4.053 | 16.4 | 34.5 | WS|C | none 83.6% | 16.4 | 0.274 | 0.453 | 0.274 |
| ALGO_INGESTION_CADENCE | XOR | 0.05 | 0.905 | 0.00568 | 1.174 | 0.0 | 0.0 | none | S 100.0% | 100.0 | 0.178 | 0.644 | 0.178 |
| ALGO_INGESTION_CADENCE | XOR | 0.1 | 0.905 | 0.01309 | 1.273 | 0.0 | 0.0 | none | S 100.0% | 100.0 | 0.183 | 0.633 | 0.183 |
| ALGO_INGESTION_CADENCE | XOR | 0.25 | 0.905 | 0.04183 | 1.672 | 5.2 | 5.2 | WSC | S 94.8% | 100.0 | 0.199 | 0.602 | 0.199 |
| ALGO_INGESTION_CADENCE | XOR | 0.5 | 0.905 | 0.14050 | 2.009 | 82.2 | 82.2 | WSC | WSC 82.2% | 100.0 | 0.222 | 0.556 | 0.222 |
| ALGO_INGESTION_CADENCE | XOR | 0.75 | 0.905 | 0.21945 | 1.990 | 81.7 | 81.7 | WSC | WSC 90.5% | 100.0 | 0.238 | 0.525 | 0.238 |
| ALGO_INGESTION_CADENCE | XOR | 1.0 | 0.905 | 0.20091 | 2.323 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 0.253 | 0.494 | 0.253 |
| ALGO_INGESTION_CADENCE | MAJ | 0.05 | 0.905 | 0.00000 | 2.031 | 0.0 | 0.0 | none | S 100.0% | 100.0 | 0.178 | 0.643 | 0.178 |
| ALGO_INGESTION_CADENCE | MAJ | 0.1 | 0.905 | 0.00000 | 2.953 | 0.0 | 0.0 | none | S 100.0% | 100.0 | 0.184 | 0.632 | 0.184 |
| ALGO_INGESTION_CADENCE | MAJ | 0.25 | 0.905 | 0.02028 | 5.817 | 6.0 | 6.0 | WSC | S 94.0% | 100.0 | 0.199 | 0.602 | 0.199 |
| ALGO_INGESTION_CADENCE | MAJ | 0.5 | 0.905 | 0.03185 | 10.661 | 9.5 | 9.5 | SC | S 82.5% | 100.0 | 0.220 | 0.560 | 0.220 |
| ALGO_INGESTION_CADENCE | MAJ | 0.75 | 0.905 | 0.03455 | 12.805 | 9.5 | 9.5 | WS | S 78.4% | 100.0 | 0.237 | 0.525 | 0.237 |
| ALGO_INGESTION_CADENCE | MAJ | 1.0 | 0.905 | 0.05550 | 13.602 | 9.5 | 9.5 | W|SC | none 65.5% | 34.5 | 0.254 | 0.492 | 0.254 |
| SYNCHRONIZED_SLOW_CADENCE | LITERACY | 0.05 | 0.535 | 0.00499 | 5.316 | 0.0 | 0.0 | none | C + S + W 100.0% | 100.0 | 0.329 | 0.341 | 0.329 |
| SYNCHRONIZED_SLOW_CADENCE | LITERACY | 0.1 | 0.585 | 0.01122 | 5.489 | 0.0 | 0.0 | none | C + S + W 100.0% | 100.0 | 0.325 | 0.350 | 0.325 |
| SYNCHRONIZED_SLOW_CADENCE | LITERACY | 0.25 | 0.692 | 0.03037 | 6.404 | 0.0 | 0.0 | none | C + S + W 100.0% | 100.0 | 0.314 | 0.373 | 0.314 |
| SYNCHRONIZED_SLOW_CADENCE | LITERACY | 0.5 | 0.781 | 0.05973 | 17.993 | 0.0 | 0.0 | none | WSC 69.3% | 100.0 | 0.296 | 0.407 | 0.296 |
| SYNCHRONIZED_SLOW_CADENCE | LITERACY | 0.75 | 0.830 | 0.10760 | 8.714 | 17.0 | 17.0 | WS | WSC 83.0% | 100.0 | 0.287 | 0.427 | 0.287 |
| SYNCHRONIZED_SLOW_CADENCE | LITERACY | 1.0 | 0.905 | 0.16717 | 4.388 | 9.5 | 9.5 | SC | WSC 90.5% | 90.5 | 0.273 | 0.454 | 0.273 |
| SYNCHRONIZED_SLOW_CADENCE | AND | 0.05 | 0.536 | 0.00646 | 5.260 | 0.0 | 0.0 | none | C + S + W 100.0% | 100.0 | 0.329 | 0.342 | 0.329 |
| SYNCHRONIZED_SLOW_CADENCE | AND | 0.1 | 0.585 | 0.01290 | 5.333 | 17.1 | 17.1 | WSC | C + S + W 82.9% | 100.0 | 0.325 | 0.350 | 0.325 |
| SYNCHRONIZED_SLOW_CADENCE | AND | 0.25 | 0.696 | 0.02863 | 5.799 | 21.9 | 21.9 | SC | C + S + W 61.0% | 100.0 | 0.314 | 0.372 | 0.314 |
| SYNCHRONIZED_SLOW_CADENCE | AND | 0.5 | 0.791 | 0.03345 | 12.629 | 0.0 | 0.0 | none | C + S + W 69.1% | 100.0 | 0.298 | 0.404 | 0.298 |
| SYNCHRONIZED_SLOW_CADENCE | AND | 0.75 | 0.842 | 0.02765 | 6.658 | 11.9 | 11.9 | SC | C + S + W 71.8% | 100.0 | 0.287 | 0.425 | 0.287 |
| SYNCHRONIZED_SLOW_CADENCE | AND | 1.0 | 0.905 | 0.01482 | 4.123 | 16.4 | 34.5 | W|SC | none 83.6% | 16.4 | 0.274 | 0.453 | 0.274 |
| SYNCHRONIZED_SLOW_CADENCE | OR | 0.05 | 0.536 | 0.00646 | 5.260 | 0.0 | 0.0 | none | C + S + W 100.0% | 100.0 | 0.329 | 0.342 | 0.329 |
| SYNCHRONIZED_SLOW_CADENCE | OR | 0.1 | 0.585 | 0.01290 | 5.333 | 17.1 | 17.1 | WSC | C + S + W 82.9% | 100.0 | 0.325 | 0.350 | 0.325 |
| SYNCHRONIZED_SLOW_CADENCE | OR | 0.25 | 0.696 | 0.02863 | 5.799 | 21.9 | 21.9 | SC | C + S + W 61.0% | 100.0 | 0.314 | 0.372 | 0.314 |
| SYNCHRONIZED_SLOW_CADENCE | OR | 0.5 | 0.791 | 0.03345 | 12.629 | 0.0 | 0.0 | none | C + S + W 69.1% | 100.0 | 0.298 | 0.404 | 0.298 |
| SYNCHRONIZED_SLOW_CADENCE | OR | 0.75 | 0.842 | 0.02765 | 6.658 | 11.9 | 11.9 | SC | C + S + W 71.8% | 100.0 | 0.287 | 0.425 | 0.287 |
| SYNCHRONIZED_SLOW_CADENCE | OR | 1.0 | 0.905 | 0.01482 | 4.053 | 16.4 | 34.5 | WS|C | none 83.6% | 16.4 | 0.274 | 0.453 | 0.274 |
| SYNCHRONIZED_SLOW_CADENCE | XOR | 0.05 | 0.524 | 0.00484 | 5.261 | 0.0 | 0.0 | none | C + S + W 100.0% | 100.0 | 0.329 | 0.342 | 0.329 |
| SYNCHRONIZED_SLOW_CADENCE | XOR | 0.1 | 0.559 | 0.01118 | 5.330 | 0.0 | 0.0 | none | C + S + W 100.0% | 100.0 | 0.324 | 0.351 | 0.324 |
| SYNCHRONIZED_SLOW_CADENCE | XOR | 0.25 | 0.641 | 0.03559 | 5.893 | 19.0 | 19.0 | WS | C + S + W 47.8% | 100.0 | 0.311 | 0.378 | 0.311 |
| SYNCHRONIZED_SLOW_CADENCE | XOR | 0.5 | 0.733 | 0.10345 | 13.679 | 0.0 | 0.0 | none | WSC 45.5% | 100.0 | 0.292 | 0.415 | 0.292 |
| SYNCHRONIZED_SLOW_CADENCE | XOR | 0.75 | 0.809 | 0.20141 | 6.763 | 26.5 | 26.5 | WSC | WSC 80.9% | 100.0 | 0.277 | 0.446 | 0.277 |
| SYNCHRONIZED_SLOW_CADENCE | XOR | 1.0 | 0.905 | 0.20091 | 2.323 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 0.253 | 0.494 | 0.253 |
| SYNCHRONIZED_SLOW_CADENCE | MAJ | 0.05 | 0.536 | 0.00000 | 5.325 | 0.0 | 0.0 | none | C + S + W 100.0% | 100.0 | 0.327 | 0.347 | 0.327 |
| SYNCHRONIZED_SLOW_CADENCE | MAJ | 0.1 | 0.587 | 0.00000 | 5.495 | 0.0 | 0.0 | none | C + S + W 100.0% | 100.0 | 0.320 | 0.360 | 0.320 |
| SYNCHRONIZED_SLOW_CADENCE | MAJ | 0.25 | 0.701 | 0.00000 | 6.394 | 29.9 | 29.9 | SC | C + S + W 70.1% | 100.0 | 0.305 | 0.390 | 0.305 |
| SYNCHRONIZED_SLOW_CADENCE | MAJ | 0.5 | 0.800 | 0.01005 | 19.189 | 20.0 | 20.0 | WS | C + S + W 80.0% | 100.0 | 0.286 | 0.427 | 0.286 |
| SYNCHRONIZED_SLOW_CADENCE | MAJ | 0.75 | 0.853 | 0.03785 | 17.642 | 14.7 | 14.7 | SC | C + S + W 77.9% | 100.0 | 0.271 | 0.459 | 0.271 |
| SYNCHRONIZED_SLOW_CADENCE | MAJ | 1.0 | 0.905 | 0.05550 | 13.602 | 9.5 | 9.5 | W|SC | none 65.5% | 34.5 | 0.254 | 0.492 | 0.254 |
