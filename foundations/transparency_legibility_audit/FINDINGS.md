# Findings: Transparency / Legibility Audit (W, S, E, C)

PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, exact minimal cm, 60 systems. Max stationary residual 1.4e-15. No exceptions, warnings or NaNs.

## Comparison across interventions (means over the 5 gates)

| Intervention | a | alpha_H % | alpha_S % | alpha_E % | alpha_S+E % | {W,C} % | full4 % | {W,S,C} % | {W,E,C} % | S in complex % | P(W=C) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PASSIVE_EXPLAINER | 0.0 | 40.6 | 46.8 | 12.5 | 59.4 | 0 | 0 | 44.0 | 0 | 49.6 | 0.905 |
| PASSIVE_EXPLAINER | 0.3 | 38.2 | 40.4 | 21.5 | 61.8 | 0 | 1.2 | 33.5 | 0 | 49.0 | 0.812 |
| PASSIVE_EXPLAINER | 0.7 | 38.1 | 31.6 | 30.3 | 61.9 | 0 | 34.4 | 1.2 | 0 | 51.0 | 0.802 |
| DISAGREEMENT_AUDITOR | 0.0 | 48.9 | 36.9 | 14.2 | 51.1 | 0 | 0 | 44.0 | 0 | 49.6 | 0.905 |
| DISAGREEMENT_AUDITOR | 0.3 | 51.7 | 32.8 | 15.5 | 48.3 | 0 | 20.2 | 32.8 | 0 | 64.8 | 0.882 |
| DISAGREEMENT_AUDITOR | 0.7 | 54.5 | 28.9 | 16.6 | 45.5 | 0 | 16.4 | 33.2 | 0 | 62.8 | 0.866 |
| OVERRIDE_ON_CONFLICT | 0.0 | 40.6 | 46.8 | 12.5 | 59.4 | 0 | 0 | 44.0 | 0 | 49.6 | 0.905 |
| OVERRIDE_ON_CONFLICT | 0.3 | 43.8 | 42.3 | 13.9 | 56.2 | 0 | 4.1 | 38.3 | 0 | 54.0 | 0.881 |
| OVERRIDE_ON_CONFLICT | 0.7 | 47.3 | 37.5 | 15.2 | 52.7 | 0 | 6.7 | 33.8 | 0 | 56.8 | 0.837 |
| PEER_TRANSPARENCY | 0.0 | 50.9 | 36.3 | 12.8 | 49.2 | 0 | 0 | 44.0 | 0 | 60.7 | 0.905 |
| PEER_TRANSPARENCY | 0.3 | 52.0 | 30.8 | 17.2 | 48.0 | 0 | 0 | 22.0 | 45.7 | 54.3 | 0.797 |
| PEER_TRANSPARENCY | 0.7 | 55.8 | 22.6 | 21.6 | 44.2 | 0 | 5.2 | 0.0 | 94.8 | 11.2 | 0.660 |

Baselines at a = 0 differ across interventions because E's own update differs (E copies S, W xor C, or W), so E receives different causal share as an effect even when unread.

## Answers

1. Legibility fallacy (PASSIVE_EXPLAINER): confirmed. Adding a faithful explainer that humans read does not reduce the algorithmic stack and does not expel S. Mean alpha_S+E rises from 59.4% (a = 0) to 61.8% (a = 0.3) and 61.9% (a = 0.7), above the single-mediator level. S's own share falls (46.8% -> 31.6%) but E absorbs it (12.5% -> 30.3%). Mean alpha_H falls from 40.6% to 38.1%. S stays in a complex (49.6% -> 51.0%); at a = 0.7 the mediator triad {W, S, C} is replaced by the full 4-node complex {W, S, E, C} (34.4% on average; 77.3% for LITERACY and 77.6% for XOR), so E is absorbed into the algorithmic complex rather than breaking it. Human alignment falls from 0.905 to 0.802.

2. Human causal share at a = 0.7: PEER_TRANSPARENCY 55.8% > DISAGREEMENT_AUDITOR 54.5% > OVERRIDE_ON_CONFLICT 47.3% > PASSIVE_EXPLAINER 38.1%. The human-only complex {W, C} never appears in any of the 60 systems (mass 0). What peer visibility does instead is replace S with the peer channel E: at a = 0.7 the complex {W, E, C} holds 94.8% of pi on average (100% for LITERACY and MAJ) and S is in a complex on only 11.2%. Because E copies W, {W, E, C} is a peer-mediated human triad, not an unmediated one. The disagreement auditor raises alpha_H (48.9% -> 54.5%) while keeping S in the complex (62.8%) and keeping alignment high (0.866). Override raises alpha_H less (40.6% -> 47.3%). So unmediated-looking peer visibility and the actionable conflict alert restore human causal share; pure explanation does not; and no intervention produces a human-only complex.

Caveat: PEER_TRANSPARENCY is asymmetric as specified (E relays W to C, W reads C directly), so alpha_W > alpha_C.

## PyPhi 2.0 audit

cm = ones versus minimal cm changes Phi (not phi_s) in 3 systems: DISAGREEMENT_AUDITOR XOR a = 0.3 (0.717) and a = 0.7 (1.142), PEER_TRANSPARENCY MAJ a = 0.0 (2.578). phi_s is unchanged. This is the known cm over-specification behaviour (Bug #28); the minimal-cm values are reported. No new bug; no reproducer.

## Full table

| Intervention | Gate | a | P(W=C) | E[phi_s] | E[Phi] | full4 % | {W,C} % | {S,E} % | {W,S,C} % | {W,E,C} % | empty % | S in complex % | E in complex % | aW | aS | aE | aC | aH % | aS+E % | top complexes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PASSIVE_EXPLAINER | LITERACY | 0.0 | 0.905 | 0.00000 | 4.205 | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 9.5 | 90.5 | 0.0 | 0.209 | 0.457 | 0.124 | 0.209 | 41.9 | 58.1 | WSC 90.5%; none 9.5% |
| PASSIVE_EXPLAINER | LITERACY | 0.3 | 0.784 | 0.06343 | 4.073 | 0.0 | 0.0 | 0.0 | 78.4 | 0.0 | 0.0 | 100.0 | 0.0 | 0.198 | 0.395 | 0.208 | 0.198 | 39.7 | 60.3 | WSC 78.4%; SC 10.8%; WS 10.8% |
| PASSIVE_EXPLAINER | LITERACY | 0.7 | 0.773 | 0.12585 | 4.894 | 77.3 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 100.0 | 0.198 | 0.305 | 0.300 | 0.198 | 39.5 | 60.5 | WSEC 77.3%; WSE 11.3%; SEC 11.3% |
| PASSIVE_EXPLAINER | AND | 0.0 | 0.905 | 0.00000 | 3.930 | 0.0 | 0.0 | 0.0 | 6.9 | 0.0 | 83.6 | 16.4 | 0.0 | 0.207 | 0.456 | 0.129 | 0.207 | 41.5 | 58.5 | none 83.6%; WSC 6.9%; SC 4.8% |
| PASSIVE_EXPLAINER | AND | 0.3 | 0.828 | 0.00751 | 2.780 | 3.0 | 0.0 | 0.0 | 0.7 | 0.0 | 79.1 | 20.9 | 3.0 | 0.191 | 0.387 | 0.231 | 0.191 | 38.2 | 61.8 | none 79.1%; WS 8.6%; SC 8.6% |
| PASSIVE_EXPLAINER | AND | 0.7 | 0.815 | 0.00957 | 3.361 | 4.0 | 0.0 | 0.0 | 0.0 | 0.0 | 77.5 | 22.5 | 22.5 | 0.192 | 0.294 | 0.323 | 0.192 | 38.3 | 61.7 | none 77.5%; WSE 9.2%; SEC 9.2% |
| PASSIVE_EXPLAINER | OR | 0.0 | 0.905 | 0.00000 | 3.930 | 0.0 | 0.0 | 0.0 | 6.9 | 0.0 | 83.6 | 16.4 | 0.0 | 0.207 | 0.456 | 0.129 | 0.207 | 41.5 | 58.5 | none 83.6%; WSC 6.9%; SC 4.8% |
| PASSIVE_EXPLAINER | OR | 0.3 | 0.828 | 0.00751 | 2.780 | 3.0 | 0.0 | 0.0 | 0.7 | 0.0 | 79.1 | 20.9 | 3.0 | 0.191 | 0.387 | 0.231 | 0.191 | 38.2 | 61.8 | none 79.1%; SC 8.6%; WS 8.6% |
| PASSIVE_EXPLAINER | OR | 0.7 | 0.815 | 0.00957 | 3.361 | 4.0 | 0.0 | 0.0 | 0.0 | 0.0 | 77.5 | 22.5 | 22.5 | 0.192 | 0.294 | 0.323 | 0.192 | 38.3 | 61.7 | none 77.5%; WSE 9.2%; SEC 9.2% |
| PASSIVE_EXPLAINER | XOR | 0.0 | 0.905 | 0.00000 | 2.191 | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 9.5 | 90.5 | 0.0 | 0.191 | 0.487 | 0.131 | 0.191 | 38.3 | 61.7 | WSC 90.5%; none 9.5% |
| PASSIVE_EXPLAINER | XOR | 0.3 | 0.776 | 0.06498 | 2.125 | 0.0 | 0.0 | 0.0 | 77.6 | 0.0 | 22.4 | 77.6 | 0.0 | 0.183 | 0.419 | 0.215 | 0.183 | 36.6 | 63.4 | WSC 77.6%; none 22.4% |
| PASSIVE_EXPLAINER | XOR | 0.7 | 0.776 | 0.30098 | 2.488 | 77.6 | 0.0 | 0.0 | 0.0 | 0.0 | 22.4 | 77.6 | 77.6 | 0.182 | 0.326 | 0.310 | 0.182 | 36.5 | 63.5 | WSEC 77.6%; none 22.4% |
| PASSIVE_EXPLAINER | MAJ | 0.0 | 0.905 | 0.00000 | 12.725 | 0.0 | 0.0 | 0.0 | 25.0 | 0.0 | 65.5 | 34.5 | 0.0 | 0.200 | 0.486 | 0.115 | 0.200 | 39.9 | 60.1 | none 65.5%; WSC 25.0%; SC 3.3% |
| PASSIVE_EXPLAINER | MAJ | 0.3 | 0.845 | 0.00000 | 86.663 | 0.0 | 0.0 | 0.0 | 10.0 | 0.0 | 74.5 | 25.5 | 0.0 | 0.191 | 0.430 | 0.189 | 0.191 | 38.1 | 61.9 | none 74.5%; WSC 10.0%; SC 5.5% |
| PASSIVE_EXPLAINER | MAJ | 0.7 | 0.830 | 0.01567 | 83.760 | 9.3 | 0.0 | 0.0 | 6.1 | 0.0 | 67.6 | 32.4 | 14.7 | 0.190 | 0.362 | 0.259 | 0.190 | 37.9 | 62.1 | none 67.6%; WSEC 9.3%; WSC 6.1% |
| DISAGREEMENT_AUDITOR | LITERACY | 0.0 | 0.905 | 0.00000 | 5.260 | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 9.5 | 90.5 | 0.0 | 0.243 | 0.362 | 0.152 | 0.243 | 48.6 | 51.4 | WSC 90.5%; none 9.5% |
| DISAGREEMENT_AUDITOR | LITERACY | 0.3 | 0.878 | 0.07434 | 5.642 | 29.0 | 0.0 | 0.0 | 58.8 | 0.0 | 0.0 | 100.0 | 39.1 | 0.256 | 0.323 | 0.164 | 0.256 | 51.3 | 48.7 | WSC 58.8%; WSEC 29.0%; EC + WS 5.1% |
| DISAGREEMENT_AUDITOR | LITERACY | 0.7 | 0.864 | 0.05854 | 5.982 | 19.8 | 0.0 | 0.0 | 60.7 | 0.0 | 0.0 | 94.1 | 29.6 | 0.271 | 0.284 | 0.175 | 0.271 | 54.1 | 45.9 | WSC 60.7%; WSEC 19.8%; C + W 5.9% |
| DISAGREEMENT_AUDITOR | AND | 0.0 | 0.905 | 0.00000 | 5.371 | 0.0 | 0.0 | 0.0 | 6.9 | 0.0 | 83.6 | 16.4 | 0.0 | 0.249 | 0.353 | 0.149 | 0.249 | 49.8 | 50.2 | none 83.6%; WSC 6.9%; WS 4.8% |
| DISAGREEMENT_AUDITOR | AND | 0.3 | 0.884 | 0.03942 | 5.774 | 25.8 | 0.0 | 0.0 | 8.4 | 0.0 | 41.3 | 45.9 | 31.9 | 0.262 | 0.314 | 0.161 | 0.262 | 52.5 | 47.5 | none 41.3%; WSEC 25.8%; C + W 12.9% |
| DISAGREEMENT_AUDITOR | AND | 0.7 | 0.868 | 0.05571 | 8.256 | 19.4 | 0.0 | 0.0 | 17.4 | 0.0 | 37.8 | 49.7 | 28.9 | 0.277 | 0.277 | 0.169 | 0.277 | 55.4 | 44.6 | none 37.8%; WSEC 19.4%; WSC 17.4% |
| DISAGREEMENT_AUDITOR | OR | 0.0 | 0.905 | 0.00000 | 5.357 | 0.0 | 0.0 | 0.0 | 6.9 | 0.0 | 83.6 | 16.4 | 0.0 | 0.249 | 0.353 | 0.149 | 0.249 | 49.8 | 50.2 | none 83.6%; WSC 6.9%; SC 4.8% |
| DISAGREEMENT_AUDITOR | OR | 0.3 | 0.884 | 0.03942 | 5.800 | 25.8 | 0.0 | 0.0 | 8.4 | 0.0 | 41.3 | 45.9 | 31.9 | 0.262 | 0.314 | 0.161 | 0.262 | 52.5 | 47.5 | none 41.3%; WSEC 25.8%; C + W 12.9% |
| DISAGREEMENT_AUDITOR | OR | 0.7 | 0.868 | 0.05571 | 8.127 | 19.4 | 0.0 | 0.0 | 17.4 | 0.0 | 37.8 | 49.7 | 28.9 | 0.277 | 0.277 | 0.169 | 0.277 | 55.4 | 44.6 | none 37.8%; WSEC 19.4%; WSC 17.4% |
| DISAGREEMENT_AUDITOR | XOR | 0.0 | 0.905 | 0.00000 | 2.977 | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 9.5 | 90.5 | 0.0 | 0.250 | 0.373 | 0.127 | 0.250 | 50.0 | 50.0 | WSC 90.5%; none 9.5% |
| DISAGREEMENT_AUDITOR | XOR | 0.3 | 0.867 | 0.01042 | 3.710 | 0.0 | 0.0 | 0.0 | 86.7 | 0.0 | 0.0 | 100.0 | 11.0 | 0.266 | 0.326 | 0.142 | 0.266 | 53.2 | 46.8 | WSC 86.7%; SEC 5.2%; WSE 5.2% |
| DISAGREEMENT_AUDITOR | XOR | 0.7 | 0.851 | 0.01687 | 5.140 | 5.7 | 0.0 | 0.0 | 70.3 | 0.0 | 0.0 | 90.9 | 16.5 | 0.281 | 0.284 | 0.154 | 0.281 | 56.2 | 43.8 | WSC 70.3%; C + W 9.1%; WSEC 5.7% |
| DISAGREEMENT_AUDITOR | MAJ | 0.0 | 0.905 | 0.00000 | 14.502 | 0.0 | 0.0 | 0.0 | 25.0 | 0.0 | 65.5 | 34.5 | 0.0 | 0.233 | 0.403 | 0.132 | 0.233 | 46.5 | 53.5 | none 65.5%; WSC 25.0%; SC 4.8% |
| DISAGREEMENT_AUDITOR | MAJ | 0.3 | 0.895 | 0.05428 | 16.785 | 20.1 | 0.0 | 0.0 | 1.5 | 0.0 | 56.8 | 32.1 | 28.8 | 0.246 | 0.361 | 0.148 | 0.246 | 49.1 | 50.9 | none 56.8%; WSEC 20.1%; C + W 11.1% |
| DISAGREEMENT_AUDITOR | MAJ | 0.7 | 0.881 | 0.05275 | 22.754 | 17.8 | 0.0 | 0.0 | 0.0 | 0.0 | 57.9 | 29.7 | 29.7 | 0.257 | 0.325 | 0.162 | 0.257 | 51.4 | 48.6 | none 57.9%; WSEC 17.8%; C + W 12.4% |
| OVERRIDE_ON_CONFLICT | LITERACY | 0.0 | 0.905 | 0.00000 | 4.205 | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 9.5 | 90.5 | 0.0 | 0.209 | 0.457 | 0.124 | 0.209 | 41.9 | 58.1 | WSC 90.5%; none 9.5% |
| OVERRIDE_ON_CONFLICT | LITERACY | 0.3 | 0.883 | 0.04450 | 5.003 | 0.0 | 0.0 | 0.0 | 88.3 | 0.0 | 0.0 | 100.0 | 0.0 | 0.222 | 0.412 | 0.144 | 0.222 | 44.4 | 55.6 | WSC 88.3%; SC 3.0%; WS 3.0% |
| OVERRIDE_ON_CONFLICT | LITERACY | 0.7 | 0.856 | 0.05105 | 4.290 | 0.0 | 0.0 | 0.0 | 83.5 | 0.0 | 0.0 | 97.9 | 7.0 | 0.237 | 0.365 | 0.161 | 0.237 | 47.4 | 52.6 | WSC 83.5%; C + WS 3.7%; SC + W 3.7% |
| OVERRIDE_ON_CONFLICT | AND | 0.0 | 0.905 | 0.00000 | 3.930 | 0.0 | 0.0 | 0.0 | 6.9 | 0.0 | 83.6 | 16.4 | 0.0 | 0.207 | 0.456 | 0.129 | 0.207 | 41.5 | 58.5 | none 83.6%; WSC 6.9%; SC 4.8% |
| OVERRIDE_ON_CONFLICT | AND | 0.3 | 0.881 | 0.00000 | 4.149 | 0.0 | 0.0 | 0.0 | 6.8 | 0.0 | 33.0 | 17.9 | 0.0 | 0.222 | 0.410 | 0.145 | 0.222 | 44.4 | 55.5 | C + W 49.1%; none 33.0%; WSC 6.8% |
| OVERRIDE_ON_CONFLICT | AND | 0.7 | 0.831 | 0.00000 | 4.637 | 0.0 | 0.0 | 0.0 | 9.0 | 0.0 | 29.0 | 25.8 | 2.2 | 0.239 | 0.361 | 0.160 | 0.239 | 47.9 | 52.1 | C + W 45.1%; none 29.0%; WSC 9.0% |
| OVERRIDE_ON_CONFLICT | OR | 0.0 | 0.905 | 0.00000 | 3.930 | 0.0 | 0.0 | 0.0 | 6.9 | 0.0 | 83.6 | 16.4 | 0.0 | 0.207 | 0.456 | 0.129 | 0.207 | 41.5 | 58.5 | none 83.6%; WSC 6.9%; SC 4.8% |
| OVERRIDE_ON_CONFLICT | OR | 0.3 | 0.881 | 0.00000 | 4.105 | 0.0 | 0.0 | 0.0 | 6.8 | 0.0 | 33.0 | 17.9 | 0.0 | 0.222 | 0.410 | 0.145 | 0.222 | 44.4 | 55.5 | C + W 49.1%; none 33.0%; WSC 6.8% |
| OVERRIDE_ON_CONFLICT | OR | 0.7 | 0.831 | 0.00000 | 4.609 | 0.0 | 0.0 | 0.0 | 9.0 | 0.0 | 29.0 | 25.8 | 2.2 | 0.239 | 0.361 | 0.160 | 0.239 | 47.9 | 52.1 | C + W 45.1%; none 29.0%; WSC 9.0% |
| OVERRIDE_ON_CONFLICT | XOR | 0.0 | 0.905 | 0.00000 | 2.191 | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 9.5 | 90.5 | 0.0 | 0.191 | 0.487 | 0.131 | 0.191 | 38.3 | 61.7 | WSC 90.5%; none 9.5% |
| OVERRIDE_ON_CONFLICT | XOR | 0.3 | 0.882 | 0.01720 | 4.595 | 0.0 | 0.0 | 0.0 | 88.2 | 0.0 | 0.0 | 100.0 | 0.0 | 0.214 | 0.435 | 0.136 | 0.214 | 42.9 | 57.1 | WSC 88.2%; SC + W 3.8%; C + WS 3.8% |
| OVERRIDE_ON_CONFLICT | XOR | 0.7 | 0.850 | 0.04888 | 8.024 | 16.0 | 0.0 | 0.0 | 67.4 | 0.0 | 0.0 | 98.4 | 17.6 | 0.236 | 0.385 | 0.143 | 0.236 | 47.2 | 52.8 | WSC 67.4%; WSEC 16.0%; SC + W 4.3% |
| OVERRIDE_ON_CONFLICT | MAJ | 0.0 | 0.905 | 0.00000 | 12.725 | 0.0 | 0.0 | 0.0 | 25.0 | 0.0 | 65.5 | 34.5 | 0.0 | 0.200 | 0.486 | 0.115 | 0.200 | 39.9 | 60.1 | none 65.5%; WSC 25.0%; SC 3.3% |
| OVERRIDE_ON_CONFLICT | MAJ | 0.3 | 0.879 | 0.05065 | 13.066 | 20.6 | 0.0 | 0.0 | 1.4 | 0.0 | 3.5 | 34.1 | 20.6 | 0.215 | 0.446 | 0.125 | 0.215 | 43.0 | 57.0 | C + W 62.4%; WSEC 20.6%; SC + W 4.5% |
| OVERRIDE_ON_CONFLICT | MAJ | 0.7 | 0.816 | 0.05156 | 12.009 | 17.4 | 0.0 | 0.0 | 0.0 | 0.0 | 3.8 | 35.8 | 17.4 | 0.232 | 0.401 | 0.136 | 0.232 | 46.3 | 53.7 | C + W 60.4%; WSEC 17.4%; C + WS 7.4% |
| PEER_TRANSPARENCY | LITERACY | 0.0 | 0.905 | 0.00000 | 4.725 | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 0.0 | 100.0 | 0.0 | 0.324 | 0.349 | 0.120 | 0.207 | 53.1 | 46.9 | WSC 90.5%; WS 8.2%; SC 1.3% |
| PEER_TRANSPARENCY | LITERACY | 0.3 | 0.785 | 0.04833 | 6.818 | 0.0 | 0.0 | 0.0 | 48.1 | 0.0 | 0.0 | 100.0 | 0.0 | 0.304 | 0.293 | 0.165 | 0.238 | 54.2 | 45.8 | WSC 48.1%; WS 33.7%; SC 18.2% |
| PEER_TRANSPARENCY | LITERACY | 0.7 | 0.657 | 0.08417 | 6.653 | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 100.0 | 0.304 | 0.206 | 0.211 | 0.278 | 58.2 | 41.8 | WEC 100.0% |
| PEER_TRANSPARENCY | AND | 0.0 | 0.905 | 0.00000 | 4.396 | 0.0 | 0.0 | 0.0 | 6.9 | 0.0 | 65.5 | 34.5 | 0.0 | 0.326 | 0.344 | 0.126 | 0.205 | 53.0 | 47.0 | none 65.5%; WS 20.7%; SC 7.0% |
| PEER_TRANSPARENCY | AND | 0.3 | 0.813 | 0.04532 | 4.092 | 0.0 | 0.0 | 0.0 | 3.1 | 73.4 | 3.1 | 23.5 | 73.4 | 0.306 | 0.282 | 0.177 | 0.234 | 54.1 | 45.9 | WEC 73.4%; WS 14.8%; SC 5.6% |
| PEER_TRANSPARENCY | AND | 0.7 | 0.688 | 0.07863 | 4.209 | 4.8 | 0.0 | 0.0 | 0.0 | 95.2 | 0.0 | 4.8 | 100.0 | 0.305 | 0.191 | 0.227 | 0.277 | 58.2 | 41.8 | WEC 95.2%; WSEC 4.8% |
| PEER_TRANSPARENCY | OR | 0.0 | 0.905 | 0.00000 | 4.480 | 0.0 | 0.0 | 0.0 | 6.9 | 0.0 | 65.5 | 34.5 | 0.0 | 0.326 | 0.344 | 0.126 | 0.205 | 53.0 | 47.0 | none 65.5%; WS 20.7%; SC 7.0% |
| PEER_TRANSPARENCY | OR | 0.3 | 0.813 | 0.04532 | 3.996 | 0.0 | 0.0 | 0.0 | 3.1 | 73.4 | 3.1 | 23.5 | 73.4 | 0.306 | 0.282 | 0.177 | 0.234 | 54.1 | 45.9 | WEC 73.4%; WS 14.8%; SC 5.6% |
| PEER_TRANSPARENCY | OR | 0.7 | 0.688 | 0.07863 | 4.201 | 4.8 | 0.0 | 0.0 | 0.0 | 95.2 | 0.0 | 4.8 | 100.0 | 0.305 | 0.191 | 0.227 | 0.277 | 58.2 | 41.8 | WEC 95.2%; WSEC 4.8% |
| PEER_TRANSPARENCY | XOR | 0.0 | 0.905 | 0.00000 | 3.492 | 0.0 | 0.0 | 0.0 | 90.5 | 0.0 | 0.0 | 100.0 | 0.0 | 0.281 | 0.385 | 0.164 | 0.170 | 45.1 | 54.9 | WSC 90.5%; WS 4.8%; SC 4.8% |
| PEER_TRANSPARENCY | XOR | 0.3 | 0.750 | 0.05635 | 5.708 | 0.0 | 0.0 | 0.0 | 55.4 | 2.4 | 0.0 | 97.6 | 2.4 | 0.275 | 0.332 | 0.195 | 0.198 | 47.3 | 52.7 | WSC 55.4%; SC 22.7%; WS 19.5% |
| PEER_TRANSPARENCY | XOR | 0.7 | 0.562 | 0.03762 | 4.159 | 16.5 | 0.0 | 0.0 | 0.0 | 83.5 | 0.0 | 16.5 | 100.0 | 0.286 | 0.259 | 0.229 | 0.225 | 51.2 | 48.9 | WEC 83.5%; WSEC 16.5% |
| PEER_TRANSPARENCY | MAJ | 0.0 | 0.905 | 0.00000 | 14.100 | 0.0 | 0.0 | 0.0 | 25.0 | 0.0 | 65.5 | 34.5 | 0.0 | 0.298 | 0.395 | 0.106 | 0.202 | 50.0 | 50.0 | none 65.5%; WSC 25.0%; S 4.8% |
| PEER_TRANSPARENCY | MAJ | 0.3 | 0.827 | 0.05072 | 31.044 | 0.0 | 0.0 | 0.0 | 0.0 | 79.5 | 0.0 | 27.1 | 79.5 | 0.278 | 0.351 | 0.144 | 0.227 | 50.5 | 49.5 | WEC 72.9%; WS 18.1%; S + WEC 6.5% |
| PEER_TRANSPARENCY | MAJ | 0.7 | 0.702 | 0.08144 | 27.018 | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 29.8 | 100.0 | 0.278 | 0.284 | 0.183 | 0.255 | 53.3 | 46.7 | WEC 70.2%; S + WEC 29.8% |
