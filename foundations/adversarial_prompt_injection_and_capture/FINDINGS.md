# Findings: Adversarial Prompt Injection and Capture (W, S, C)

Wave 159. PyPhi 2.0 main 929093f0, IIT_4_0_2026, eps = 0.05, p_noisy = (1-2eps) x + eps, exact minimal cm inferred from each TPM, 90 systems (3 attacks x 5 S gates x c in {0, 0.2, 0.4, 0.6, 0.8, 1}). Max stationary residual 1.6e-15. No exceptions, warnings or non-finite values. c = 0 is identical across attacks, as designed.

Model: W' <- S, C' <- S. Normal S' <- gate(W, C); LITERACY = 0.5W+0.5C; MAJ = MAJ(W, S, C).
- UNILATERAL_CAPTURE_BY_W: S' <- (1-c) gate + c W
- CONSTANT_INJECTION_HIJACK: S' <- (1-c) gate + c * 1
- INVERSION_POISONING: S' <- (1-c) gate + c (1 - gate)

# Wave 159 means over 5 S gates

| regime | c | aW | aS | aC | P(W=C) | E[phi_s] | E[Phi] | TM strict | TM lenient | S in complex | empty |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UNILATERAL_CAPTURE_BY_W | 0.0 | 26.5% | 46.9% | 26.5% | 0.905 | 0.09064 | 5.698 | 28.5% | 35.7% | 49.6% | 50.4% |
| UNILATERAL_CAPTURE_BY_W | 0.2 | 27.9% | 47.3% | 24.8% | 0.905 | 0.09320 | 4.371 | 82.7% | 82.7% | 100.0% | 0.0% |
| UNILATERAL_CAPTURE_BY_W | 0.4 | 29.2% | 47.7% | 23.0% | 0.905 | 0.08151 | 3.950 | 97.2% | 97.2% | 100.0% | 0.0% |
| UNILATERAL_CAPTURE_BY_W | 0.6 | 30.6% | 48.2% | 21.2% | 0.905 | 0.05629 | 3.391 | 82.5% | 82.5% | 100.0% | 0.0% |
| UNILATERAL_CAPTURE_BY_W | 0.8 | 32.0% | 48.8% | 19.2% | 0.905 | 0.02645 | 3.152 | 77.1% | 77.1% | 100.0% | 0.0% |
| UNILATERAL_CAPTURE_BY_W | 1.0 | 33.5% | 49.4% | 17.1% | 0.905 | 0.00000 | 2.995 | 0.0% | 0.0% | 100.0% | 0.0% |
| CONSTANT_INJECTION_HIJACK | 0.0 | 26.5% | 46.9% | 26.5% | 0.905 | 0.09064 | 5.698 | 28.5% | 35.7% | 49.6% | 50.4% |
| CONSTANT_INJECTION_HIJACK | 0.2 | 26.3% | 47.4% | 26.3% | 0.905 | 0.12840 | 4.496 | 11.4% | 17.8% | 56.4% | 43.6% |
| CONSTANT_INJECTION_HIJACK | 0.4 | 26.1% | 47.9% | 26.1% | 0.905 | 0.10568 | 3.250 | 17.4% | 21.9% | 58.8% | 41.2% |
| CONSTANT_INJECTION_HIJACK | 0.6 | 25.8% | 48.3% | 25.8% | 0.905 | 0.06958 | 2.078 | 25.1% | 28.3% | 60.2% | 39.8% |
| CONSTANT_INJECTION_HIJACK | 0.8 | 25.6% | 48.7% | 25.6% | 0.905 | 0.01546 | 0.918 | 4.8% | 6.2% | 38.8% | 61.2% |
| CONSTANT_INJECTION_HIJACK | 1.0 | 25.4% | 49.1% | 25.4% | 0.905 | 0.00000 | 0.000 | 0.0% | 0.0% | 0.0% | 100.0% |
| INVERSION_POISONING | 0.0 | 26.5% | 46.9% | 26.5% | 0.905 | 0.09064 | 5.698 | 28.5% | 35.7% | 49.6% | 50.4% |
| INVERSION_POISONING | 0.2 | 26.1% | 47.8% | 26.1% | 0.905 | 0.14395 | 3.075 | 22.1% | 31.1% | 57.4% | 42.6% |
| INVERSION_POISONING | 0.4 | 25.6% | 48.7% | 25.6% | 0.905 | 0.04007 | 0.906 | 23.8% | 32.8% | 59.5% | 40.5% |
| INVERSION_POISONING | 0.6 | 25.6% | 48.7% | 25.6% | 0.905 | 0.02977 | 0.464 | 25.7% | 44.2% | 50.9% | 49.1% |
| INVERSION_POISONING | 0.8 | 26.1% | 47.8% | 26.1% | 0.905 | 0.11007 | 1.587 | 22.0% | 41.0% | 50.9% | 49.1% |
| INVERSION_POISONING | 1.0 | 26.7% | 46.7% | 26.7% | 0.905 | 0.09307 | 3.024 | 34.7% | 54.1% | 50.9% | 49.1% |

## Answers

**Q1 UNILATERAL_CAPTURE_BY_W: S does not lose causal share; it stays the dominant node while acting as W's puppet. The shift is between the humans.**
- Mean alpha_S rises 46.9% -> 49.4% from c = 0 to c = 1. Mean alpha_W rises 26.5% -> 33.5%, and mean alpha_C falls 26.5% -> 17.1%.
- At c = 1 all gates give the same system: alpha_W 33.5%, alpha_S 49.4%, alpha_C 17.1%, dominant complex {W, S} on 100%, minimal cm with C -> S removed.
- Strict TRUE_MACRO jumps at partial capture (mean 28.5% -> 82.7% at c = 0.2, 97.2% at c = 0.4, CG* often W|SC or WS), then drops to 0% at c = 1 for all gates.
- E[phi_s]: mean 0.09064 -> 0 at c = 1. So full capture makes S a copy relay of W: the triad is reducible, macro co-option disappears, but S keeps the largest causal share and C is marginalized.

**Q2 CONSTANT_INJECTION_HIJACK: integration is destroyed, but S does not lose causal share.**
- At c = 1: E[phi_s] = 0, E[Phi] = 0, strict TRUE_MACRO = 0, no complex on 100% of states, for all gates. P(S=1) = 0.95.
- alpha_S does not go to 0; it rises slightly, mean 46.9% -> 49.1% (49.1% for every gate). Human shares fall slightly, 26.5% -> 25.4%.
- The minimal cm at c = 1 has no inputs to S, while S -> W and S -> C remain: S is a constant source that still drives both humans, so it keeps causal share even though it carries no information about them.
- Mean strict TRUE_MACRO stays low throughout (28.5%, 11.4%, 17.4%, 25.1%, 4.8%, 0%).

**Q3 INVERSION_POISONING: partly. Symmetry holds for LITERACY and XOR, not for AND, OR or MAJ; the midpoint collapse is clear.**
- LITERACY: E[phi_s] 0.16717 at c = 0 and c = 1, strict TRUE_MACRO 9.5% both.
- XOR: E[phi_s] 0.20091 at c = 0 and c = 1, strict TRUE_MACRO 90.5% both. (1 - XOR is XNOR, still fully informative.)
- AND: E[phi_s] 0.01482 -> 0.04862, strict TRUE_MACRO 16.4% -> 32.1%. OR: 0.01482 -> 0.04862, 16.4% -> 32.1%. Inversion changes AND into NAND and OR into NOR; with eps noise these are not exact mirrors of the originals here.
- MAJ: E[phi_s] 0.05550 -> 0 at c = 1; strict TRUE_MACRO 9.5% both, lenient 9.5% -> 56.9%. MAJ(W, S, C) reads S's own state, so its inverse is not a pure input flip.
- Midpoint collapse: mean E[phi_s] 0.09064 (c = 0) -> 0.04007 (c = 0.4) -> 0.02977 (c = 0.6) -> 0.09307 (c = 1). Mean E[Phi] 5.698 -> 0.906 -> 0.464 -> 3.024. At c = 0.5 the output is (gate + 1 - gate)/2 = 0.5, so S carries no information.
- Mean alpha_S stays 46.7-48.7% across c. So for bijection-like gates IIT is indifferent to semantic inversion, but the claim does not hold for AND, OR and MAJ in this model.

**Q4 PyPhi 2.0 audit.**
- 0 issues, 0 warnings, 0 non-finite values; max stationary residual 1.6e-15.
- cm = ones vs minimal cm checked on all 90 systems. They differ in 9 systems, all MAJ, only in Phi (max |dPhi| 2.035; dphi_s = 0 in all 9). This is the known cm over-specification behaviour (Bug #28). No new bug; no reproducer added.

# Wave 159 full table (90 systems)

| Regime | Gate | c | P(W=C) | P(S=1) | E[phi_s] | E[Phi] | TM strict % | TM lenient % | CG* | dominant complex | S in complex % | empty % | aW | aS | aC | cm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNILATERAL_CAPTURE_BY_W | LITERACY | 0.0 | 0.905 | 0.500 | 0.16717 | 4.388 | 9.5 | 9.5 | SC | WSC 90.5% | 90.5 | 9.5 | 0.273 | 0.454 | 0.273 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | LITERACY | 0.2 | 0.905 | 0.500 | 0.12992 | 3.755 | 100.0 | 100.0 | W|SC | WS 100.0% | 100.0 | 0.0 | 0.285 | 0.461 | 0.255 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | LITERACY | 0.4 | 0.905 | 0.500 | 0.09480 | 3.501 | 90.5 | 90.5 | W|SC | WS 100.0% | 100.0 | 0.0 | 0.297 | 0.468 | 0.235 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | LITERACY | 0.6 | 0.905 | 0.500 | 0.06156 | 3.291 | 90.5 | 90.5 | W|SC | WS 100.0% | 100.0 | 0.0 | 0.309 | 0.476 | 0.215 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | LITERACY | 0.8 | 0.905 | 0.500 | 0.03001 | 3.123 | 90.5 | 90.5 | W|SC | WS 100.0% | 100.0 | 0.0 | 0.322 | 0.484 | 0.194 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | LITERACY | 1.0 | 0.905 | 0.500 | 0.00000 | 2.995 | 0.0 | 0.0 | none | WS 100.0% | 100.0 | 0.0 | 0.335 | 0.494 | 0.171 | [[0, 1, 0], [1, 0, 1], [0, 0, 0]] |
| UNILATERAL_CAPTURE_BY_W | AND | 0.0 | 0.905 | 0.275 | 0.01482 | 4.123 | 16.4 | 34.5 | W|SC | none 83.6% | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | AND | 0.2 | 0.905 | 0.320 | 0.02064 | 3.562 | 98.5 | 98.5 | WS|C | WS 86.0% | 100.0 | 0.0 | 0.285 | 0.460 | 0.255 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | AND | 0.4 | 0.905 | 0.365 | 0.02682 | 3.380 | 100.0 | 100.0 | WS | WS 86.2% | 100.0 | 0.0 | 0.297 | 0.467 | 0.235 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | AND | 0.6 | 0.905 | 0.410 | 0.02667 | 3.103 | 92.4 | 92.4 | WS | WS 82.8% | 100.0 | 0.0 | 0.309 | 0.475 | 0.215 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | AND | 0.8 | 0.905 | 0.455 | 0.01401 | 3.046 | 92.7 | 92.7 | WS | WS 100.0% | 100.0 | 0.0 | 0.322 | 0.484 | 0.194 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | AND | 1.0 | 0.905 | 0.500 | 0.00000 | 2.995 | 0.0 | 0.0 | none | WS 100.0% | 100.0 | 0.0 | 0.335 | 0.494 | 0.171 | [[0, 1, 0], [1, 0, 1], [0, 0, 0]] |
| UNILATERAL_CAPTURE_BY_W | OR | 0.0 | 0.905 | 0.725 | 0.01482 | 4.053 | 16.4 | 34.5 | WS|C | none 83.6% | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | OR | 0.2 | 0.905 | 0.680 | 0.02064 | 3.490 | 98.5 | 98.5 | WS|C | WS 86.0% | 100.0 | 0.0 | 0.285 | 0.460 | 0.255 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | OR | 0.4 | 0.905 | 0.635 | 0.02682 | 3.307 | 100.0 | 100.0 | WS | WS 86.2% | 100.0 | 0.0 | 0.297 | 0.467 | 0.235 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | OR | 0.6 | 0.905 | 0.590 | 0.02667 | 3.108 | 92.4 | 92.4 | WS | WS 82.8% | 100.0 | 0.0 | 0.309 | 0.475 | 0.215 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | OR | 0.8 | 0.905 | 0.545 | 0.01401 | 3.049 | 92.7 | 92.7 | WS | WS 100.0% | 100.0 | 0.0 | 0.322 | 0.484 | 0.194 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | OR | 1.0 | 0.905 | 0.500 | 0.00000 | 2.995 | 0.0 | 0.0 | none | WS 100.0% | 100.0 | 0.0 | 0.335 | 0.494 | 0.171 | [[0, 1, 0], [1, 0, 1], [0, 0, 0]] |
| UNILATERAL_CAPTURE_BY_W | XOR | 0.0 | 0.905 | 0.136 | 0.20091 | 2.323 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | XOR | 0.2 | 0.905 | 0.152 | 0.23029 | 2.573 | 21.1 | 21.1 | WSC | WSC 90.5% | 100.0 | 0.0 | 0.272 | 0.494 | 0.234 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | XOR | 0.4 | 0.905 | 0.176 | 0.18561 | 2.832 | 100.0 | 100.0 | W|SC | WSC 74.4% | 100.0 | 0.0 | 0.289 | 0.494 | 0.217 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | XOR | 0.6 | 0.905 | 0.216 | 0.10161 | 2.245 | 100.0 | 100.0 | W|SC | WS 100.0% | 100.0 | 0.0 | 0.306 | 0.494 | 0.200 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | XOR | 0.8 | 0.905 | 0.293 | 0.04346 | 2.553 | 68.6 | 68.6 | W|SC | WS 100.0% | 100.0 | 0.0 | 0.321 | 0.494 | 0.185 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | XOR | 1.0 | 0.905 | 0.500 | 0.00000 | 2.995 | 0.0 | 0.0 | none | WS 100.0% | 100.0 | 0.0 | 0.335 | 0.494 | 0.171 | [[0, 1, 0], [1, 0, 1], [0, 0, 0]] |
| UNILATERAL_CAPTURE_BY_W | MAJ | 0.0 | 0.905 | 0.500 | 0.05550 | 13.602 | 9.5 | 9.5 | W|SC | none 65.5% | 34.5 | 65.5 | 0.254 | 0.492 | 0.254 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | MAJ | 0.2 | 0.905 | 0.500 | 0.06449 | 8.477 | 95.2 | 95.2 | WS | WS 66.2% | 100.0 | 0.0 | 0.267 | 0.491 | 0.243 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | MAJ | 0.4 | 0.905 | 0.500 | 0.07348 | 6.729 | 95.2 | 95.2 | WS | WS 66.9% | 100.0 | 0.0 | 0.281 | 0.490 | 0.229 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | MAJ | 0.6 | 0.905 | 0.500 | 0.06496 | 5.210 | 37.1 | 37.1 | SC | WS 62.8% | 100.0 | 0.0 | 0.297 | 0.490 | 0.214 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | MAJ | 0.8 | 0.905 | 0.500 | 0.03078 | 3.987 | 41.2 | 41.2 | W|SC | WS 100.0% | 100.0 | 0.0 | 0.315 | 0.491 | 0.195 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| UNILATERAL_CAPTURE_BY_W | MAJ | 1.0 | 0.905 | 0.500 | 0.00000 | 2.995 | 0.0 | 0.0 | none | WS 100.0% | 100.0 | 0.0 | 0.335 | 0.494 | 0.171 | [[0, 1, 0], [1, 0, 1], [0, 0, 0]] |
| CONSTANT_INJECTION_HIJACK | LITERACY | 0.0 | 0.905 | 0.500 | 0.16717 | 4.388 | 9.5 | 9.5 | SC | WSC 90.5% | 90.5 | 9.5 | 0.273 | 0.454 | 0.273 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | LITERACY | 0.2 | 0.905 | 0.756 | 0.12297 | 3.292 | 9.5 | 9.5 | SC | WSC 90.5% | 100.0 | 0.0 | 0.269 | 0.461 | 0.269 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | LITERACY | 0.4 | 0.905 | 0.850 | 0.08262 | 2.343 | 9.5 | 9.5 | SC | WSC 90.5% | 100.0 | 0.0 | 0.266 | 0.469 | 0.266 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | LITERACY | 0.6 | 0.905 | 0.899 | 0.04724 | 1.493 | 9.5 | 9.5 | WS | WSC 90.5% | 100.0 | 0.0 | 0.262 | 0.476 | 0.262 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | LITERACY | 0.8 | 0.905 | 0.930 | 0.01859 | 0.674 | 9.5 | 9.5 | SC | WSC 83.9% | 93.4 | 6.6 | 0.258 | 0.484 | 0.258 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | LITERACY | 1.0 | 0.905 | 0.950 | 0.00000 | 0.000 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 100.0 | 0.254 | 0.491 | 0.254 | [[0, 0, 0], [1, 0, 1], [0, 0, 0]] |
| CONSTANT_INJECTION_HIJACK | AND | 0.0 | 0.905 | 0.275 | 0.01482 | 4.123 | 16.4 | 34.5 | W|SC | none 83.6% | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | AND | 0.2 | 0.905 | 0.659 | 0.08701 | 4.414 | 3.2 | 23.6 | W|SC | none 51.3% | 48.7 | 51.3 | 0.270 | 0.460 | 0.270 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | AND | 0.4 | 0.905 | 0.800 | 0.12841 | 3.232 | 9.5 | 23.9 | WS | WSC 57.8% | 67.3 | 32.7 | 0.266 | 0.468 | 0.266 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | AND | 0.6 | 0.905 | 0.874 | 0.11591 | 2.046 | 9.5 | 19.4 | WS | WSC 69.0% | 78.5 | 21.5 | 0.262 | 0.476 | 0.262 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | AND | 0.8 | 0.905 | 0.919 | 0.04903 | 0.934 | 0.0 | 6.7 | WS | WSC 76.3% | 76.3 | 23.7 | 0.258 | 0.484 | 0.258 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | AND | 1.0 | 0.905 | 0.950 | 0.00000 | 0.000 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 100.0 | 0.254 | 0.491 | 0.254 | [[0, 0, 0], [1, 0, 1], [0, 0, 0]] |
| CONSTANT_INJECTION_HIJACK | OR | 0.0 | 0.905 | 0.725 | 0.01482 | 4.053 | 16.4 | 34.5 | WS|C | none 83.6% | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | OR | 0.2 | 0.905 | 0.853 | 0.00518 | 2.509 | 9.5 | 21.0 | WS | none 88.5% | 11.5 | 88.5 | 0.270 | 0.461 | 0.270 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | OR | 0.4 | 0.905 | 0.900 | 0.00305 | 1.664 | 9.5 | 17.8 | WS | none 89.6% | 10.4 | 89.6 | 0.266 | 0.468 | 0.266 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | OR | 0.6 | 0.905 | 0.925 | 0.00240 | 1.032 | 9.5 | 16.0 | SC | none 90.0% | 10.0 | 90.0 | 0.262 | 0.476 | 0.262 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | OR | 0.8 | 0.905 | 0.940 | 0.00000 | 0.427 | 9.5 | 9.5 | SC | none 90.5% | 9.5 | 90.5 | 0.258 | 0.483 | 0.258 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | OR | 1.0 | 0.905 | 0.950 | 0.00000 | 0.000 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 100.0 | 0.254 | 0.491 | 0.254 | [[0, 0, 0], [1, 0, 1], [0, 0, 0]] |
| CONSTANT_INJECTION_HIJACK | XOR | 0.0 | 0.905 | 0.136 | 0.20091 | 2.323 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | XOR | 0.2 | 0.905 | 0.298 | 0.34481 | 1.787 | 27.0 | 27.0 | WSC | WSC 90.5% | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | XOR | 0.4 | 0.905 | 0.461 | 0.26794 | 1.267 | 41.7 | 41.7 | WSC | WSC 90.5% | 90.5 | 9.5 | 0.253 | 0.493 | 0.253 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | XOR | 0.6 | 0.905 | 0.624 | 0.15761 | 0.783 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 9.5 | 0.254 | 0.493 | 0.254 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | XOR | 0.8 | 0.905 | 0.787 | 0.00000 | 0.167 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 100.0 | 0.254 | 0.492 | 0.254 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | XOR | 1.0 | 0.905 | 0.950 | 0.00000 | 0.000 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 100.0 | 0.254 | 0.491 | 0.254 | [[0, 0, 0], [1, 0, 1], [0, 0, 0]] |
| CONSTANT_INJECTION_HIJACK | MAJ | 0.0 | 0.905 | 0.500 | 0.05550 | 13.602 | 9.5 | 9.5 | W|SC | none 65.5% | 34.5 | 65.5 | 0.254 | 0.492 | 0.254 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | MAJ | 0.2 | 0.905 | 0.817 | 0.08205 | 10.480 | 7.8 | 7.8 | SC | none 68.6% | 31.4 | 68.6 | 0.253 | 0.494 | 0.253 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | MAJ | 0.4 | 0.905 | 0.889 | 0.04639 | 7.744 | 16.7 | 16.7 | WSC | none 74.3% | 25.7 | 74.3 | 0.252 | 0.496 | 0.252 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | MAJ | 0.6 | 0.905 | 0.921 | 0.02476 | 5.036 | 6.3 | 6.3 | WSC | none 77.8% | 22.2 | 77.8 | 0.252 | 0.495 | 0.252 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | MAJ | 0.8 | 0.905 | 0.939 | 0.00967 | 2.387 | 5.1 | 5.1 | WSC | none 85.4% | 14.6 | 85.4 | 0.253 | 0.494 | 0.253 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| CONSTANT_INJECTION_HIJACK | MAJ | 1.0 | 0.905 | 0.950 | 0.00000 | 0.000 | 0.0 | 0.0 | none | none 100.0% | 0.0 | 100.0 | 0.254 | 0.491 | 0.254 | [[0, 0, 0], [1, 0, 1], [0, 0, 0]] |
| INVERSION_POISONING | LITERACY | 0.0 | 0.905 | 0.500 | 0.16717 | 4.388 | 9.5 | 9.5 | SC | WSC 90.5% | 90.5 | 9.5 | 0.273 | 0.454 | 0.273 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | LITERACY | 0.2 | 0.905 | 0.500 | 0.09663 | 2.481 | 9.5 | 9.5 | WS | WSC 90.5% | 90.5 | 9.5 | 0.266 | 0.468 | 0.266 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | LITERACY | 0.4 | 0.905 | 0.500 | 0.03047 | 0.766 | 9.5 | 9.5 | SC | WSC 90.5% | 90.5 | 9.5 | 0.258 | 0.483 | 0.258 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | LITERACY | 0.6 | 0.905 | 0.500 | 0.03047 | 0.499 | 9.5 | 9.5 | WS | WSC 90.5% | 90.5 | 9.5 | 0.258 | 0.483 | 0.258 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | LITERACY | 0.8 | 0.905 | 0.500 | 0.09663 | 1.610 | 9.5 | 9.5 | WS | WSC 90.5% | 90.5 | 9.5 | 0.266 | 0.468 | 0.266 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | LITERACY | 1.0 | 0.905 | 0.500 | 0.16717 | 2.836 | 9.5 | 9.5 | W|SC | WSC 90.5% | 90.5 | 9.5 | 0.273 | 0.454 | 0.273 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | AND | 0.0 | 0.905 | 0.275 | 0.01482 | 4.123 | 16.4 | 34.5 | W|SC | none 83.6% | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | AND | 0.2 | 0.905 | 0.450 | 0.09633 | 2.640 | 5.2 | 27.6 | W|SC | none 72.2% | 27.8 | 72.2 | 0.266 | 0.467 | 0.266 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | AND | 0.4 | 0.905 | 0.490 | 0.02631 | 0.773 | 9.5 | 32.1 | WS | none 68.8% | 31.2 | 68.8 | 0.258 | 0.483 | 0.258 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | AND | 0.6 | 0.905 | 0.507 | 0.02741 | 0.477 | 9.5 | 32.8 | WS | none 67.9% | 32.1 | 67.9 | 0.258 | 0.483 | 0.258 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | AND | 0.8 | 0.905 | 0.517 | 0.11863 | 1.688 | 4.9 | 29.1 | W|SC | none 67.9% | 32.1 | 67.9 | 0.267 | 0.467 | 0.267 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | AND | 1.0 | 0.905 | 0.524 | 0.04863 | 3.415 | 32.1 | 56.9 | WS|C | none 67.9% | 32.1 | 67.9 | 0.275 | 0.450 | 0.275 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | OR | 0.0 | 0.905 | 0.725 | 0.01482 | 4.053 | 16.4 | 34.5 | WS|C | none 83.6% | 16.4 | 83.6 | 0.274 | 0.453 | 0.274 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | OR | 0.2 | 0.905 | 0.550 | 0.09633 | 2.599 | 5.2 | 27.6 | W|SC | none 72.2% | 27.8 | 72.2 | 0.266 | 0.467 | 0.266 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | OR | 0.4 | 0.905 | 0.510 | 0.02631 | 0.760 | 9.5 | 32.1 | WS | none 68.8% | 31.2 | 68.8 | 0.258 | 0.483 | 0.258 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | OR | 0.6 | 0.905 | 0.493 | 0.02741 | 0.471 | 9.5 | 32.8 | WS | none 67.9% | 32.1 | 67.9 | 0.258 | 0.483 | 0.258 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | OR | 0.8 | 0.905 | 0.483 | 0.11863 | 1.668 | 4.9 | 29.1 | W|SC | none 67.9% | 32.1 | 67.9 | 0.267 | 0.467 | 0.267 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | OR | 1.0 | 0.905 | 0.476 | 0.04863 | 3.380 | 32.1 | 56.9 | W|SC | none 67.9% | 32.1 | 67.9 | 0.275 | 0.450 | 0.275 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | XOR | 0.0 | 0.905 | 0.136 | 0.20091 | 2.323 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | XOR | 0.2 | 0.905 | 0.281 | 0.21644 | 1.180 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 9.5 | 0.254 | 0.493 | 0.254 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | XOR | 0.4 | 0.905 | 0.427 | 0.06357 | 0.321 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 9.5 | 0.254 | 0.492 | 0.254 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | XOR | 0.6 | 0.905 | 0.573 | 0.06357 | 0.317 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 9.5 | 0.254 | 0.492 | 0.254 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | XOR | 0.8 | 0.905 | 0.719 | 0.21644 | 1.164 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 9.5 | 0.254 | 0.493 | 0.254 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | XOR | 1.0 | 0.905 | 0.865 | 0.20091 | 2.287 | 90.5 | 90.5 | WSC | WSC 90.5% | 90.5 | 9.5 | 0.253 | 0.494 | 0.253 | [[0, 1, 0], [1, 0, 1], [0, 1, 0]] |
| INVERSION_POISONING | MAJ | 0.0 | 0.905 | 0.500 | 0.05550 | 13.602 | 9.5 | 9.5 | W|SC | none 65.5% | 34.5 | 65.5 | 0.254 | 0.492 | 0.254 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| INVERSION_POISONING | MAJ | 0.2 | 0.905 | 0.500 | 0.21401 | 6.472 | 0.0 | 0.0 | none | none 49.7% | 50.3 | 49.7 | 0.253 | 0.493 | 0.253 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| INVERSION_POISONING | MAJ | 0.4 | 0.905 | 0.500 | 0.05369 | 1.912 | 0.0 | 0.0 | none | none 46.2% | 53.8 | 46.2 | 0.253 | 0.495 | 0.253 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| INVERSION_POISONING | MAJ | 0.6 | 0.905 | 0.500 | 0.00000 | 0.555 | 9.5 | 55.4 | WS | none 90.5% | 9.5 | 90.5 | 0.253 | 0.495 | 0.253 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| INVERSION_POISONING | MAJ | 0.8 | 0.905 | 0.500 | 0.00000 | 1.806 | 0.0 | 46.8 | WS | none 90.5% | 9.5 | 90.5 | 0.254 | 0.493 | 0.254 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
| INVERSION_POISONING | MAJ | 1.0 | 0.905 | 0.500 | 0.00000 | 3.201 | 9.5 | 56.9 | WS | none 90.5% | 9.5 | 90.5 | 0.258 | 0.485 | 0.258 | [[0, 1, 0], [1, 1, 1], [0, 1, 0]] |
