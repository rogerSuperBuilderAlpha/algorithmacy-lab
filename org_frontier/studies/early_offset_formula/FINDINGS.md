# The table formula for the early jump held at two new reading-noise values

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of states 01111 and 10000. Hypotheses committed first (`59e47787f97007991b9d5b3ed29c853138642249`).
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, bisection, and scoring only). `derivation.py` was part of the hypotheses commit (table only; no sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

| case | η | state | predicted ε* | ones-class | bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|---|---|---|
| A10 | 0.10 | 01111 | 0.4979098405 | 0.4979899497 | (0.4979094, 0.4979102] | 3.99937 |
| A20 | 0.20 | 01111 | 0.4938775510 | 0.4938775510 | (0.4938772, 0.4938781] | 3.99960 |
| B10 | 0.10 | 10000 | 0.4978770462 | 0.4979899497 | (0.4978766, 0.4978773] | 3.99942 |
| B20 | 0.20 | 10000 | 0.4938519571 | 0.4938775510 | (0.4938518, 0.4938526] | 3.99953 |

- **H1 SUPPORTED.** A10: predicted place 0.4979098405 lies in (0.4979094, 0.4979102]; ones-class 0.4979899497 does not; jump 3.99937. Values: 0.000330732 → 0.001322721.
- **H2 SUPPORTED.** A20: predicted place 0.4938775510 (the ones-class place) lies in (0.4938772, 0.4938781]; jump 3.99960. Values: 0.000914343 → 0.003657007.
- **H3 SUPPORTED.** B10: predicted place 0.4978770462 lies in (0.4978766, 0.4978773]; ones-class 0.4979899497 does not; jump 3.99942. Values: 0.000378037 → 0.001511929.
- **H4 SUPPORTED.** B20: predicted place 0.4938519571 lies in (0.4938518, 0.4938526]; ones-class 0.4938775510 does not; jump 3.99953. Values: 0.001044227 → 0.004176420.
- **H5 SUPPORTED.** In all four cases the MIP just below is a 2-part cut of one weight-1 party's outputs (row 2) and just above is the 5-part full partition.

## Already-measured recoveries (not scored)

The same solver, committed before this run, recovers the #1197/#1202 places: 01111 at η = 0.15 returns 0.4959698468, inside (0.4959693, 0.4959700]; 10000 at η = 0.15 returns 0.4959088670, inside (0.4959085, 0.4959090]; both states at η = 0.30 and 0.40 return the ones-class place.

## Limits

- One rule, two states, two new η.
- The formula was built from already-computed Φ at η = 0.15, 0.30 and 0.40 and from the table; those recoveries are not scored.
