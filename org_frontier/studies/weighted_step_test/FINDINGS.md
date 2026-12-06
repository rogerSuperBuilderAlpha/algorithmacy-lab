# The table-derived step position holds for two of four weighted ones-class cases and both exploratory zeros-class cases; the other two ones-class cases show no step in whole Φ

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `noisy_tpm`, four parties. Hypotheses and the derivation committed first (`1cc1919aa7450f04b645f72dd50f5f82914151ab`).
Results: `results/results.json` (pre-registered), `results/posthoc.json` (post-hoc). Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.

**Scores: H1 and H5 supported; H2, H3, H4 refuted as pre-registered (2 of 5 supported).**

| case | weights, quota, η | class | predicted ε* | bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|---|---|
| E1 | (2,1,1,1), 3, 0.15 | ones | 0.4750594 | (0.4750586, 0.4750594] | 3.99998 |
| E2 | (2,1,1,1), 4, 0.30 | ones | 0.4400000 | (0.4399992, 0.4400000] | 3.99998 |
| F1 | (2,2,1,1), 4, 0.15 | ones | 0.4543478 | none (window ratio 0.999) | |
| F2 | (3,1,1,1), 4, 0.30 | ones | 0.4905759 | none (window ratio 1.066, below 2.0) | |
| Z1 | (2,1,1,1), 4, 0.30 | zeros | 0.4861538 | (0.4861531, 0.4861538] | 1.7040 |
| Z2 | (2,2,1,1), 4, 0.15 | zeros | 0.4930155 | (0.4930147, 0.4930155] | 1.0716 |

- **H1 SUPPORTED.** E1 and E2 step exactly at the predicted ε, with the jump factor 4 (n) as for equal weights.
- **H2 REFUTED.** F1 and F2 show no up-step in whole Φ inside the window.
- **H3 REFUTED.** The jump factor is 4 at E1 and E2 (3.99998 each) but there is no step to measure at F1 and F2.
- **H4 REFUTED.** At E1 and E2 the partition below the step is a single weight-1 party's output cut (a least-pivotal party) and above it is the full 5-part partition, but F1 and F2 have no step, so the "all four" test fails.
- **H5 SUPPORTED (exploratory, 30% beforehand).** Both zeros-class steps are at the predicted ε to seven digits.

## Post-hoc (not scored, written after seeing F1 and F2 fail)
- **F2 does step, but whole Φ does not show it.** Per-state Φ across the window (0.4904759 to 0.4906759): the all-on parties state (S on, all parties on) goes 0.001237 → 0.004887 (ratio 3.95) and its partition goes from a 2-part single-party cut to the full 5-part partition, as derived. Whole Φ below the window is set by a different state (all off, 0.005226), which falls slightly, so the maximum rises only from 0.005226 to 0.005573 (ratio 1.066). The formula's step is there; whole Φ's maximum hides it. I did not bisect this per-state step, so the 3.95 is the ratio across the ±10⁻⁴ window, not the jump factor.
- **F1 does not step.** At F1 the all-on state's minimum-information partition is a 3-part cut of both weight-1 parties together (cut-matrix rows 3 and 4), below and above the window alike; no state with positive Φ changes by more than 0.2% across the window (the states with negative Φ move by by up to about 1.3%, none changes sign). The single-party generalization assumes a one-party cut is cheapest; with two equally non-pivotal parties a joint cut can be. This explanation is from the partitions seen, not derived.

## Limits
- Four parties; six cases; one η per rule.
- Whole Φ's maximum can hide a step in a state that does not set it (F2).
- The weighted formula was written from one equal-weight analysis and a look at earlier R3/R4 brackets (retrodiction); the six predictions here are its first prospective test.
- Exploratory H5 passing at both cases is a small sample.
