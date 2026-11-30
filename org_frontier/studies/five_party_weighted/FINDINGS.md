# The ones-class formula held for two of three new five-party rules; a heavier-voter rule had no jump in the window

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of the all-on state 111111. Hypotheses committed first (`3ae7a50e9e3003104c5616c16c6629666f66e0d7`).
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, geometric-mean bisection when the window ratio is above 2, and scoring only). `derivation.py` was part of the hypotheses commit (table only; no sia).

**Scores: H3, H4 supported; H1, H2, H5 refuted (2 of 5).**

| case | rule | η | predicted ε* | zeros-class | bracket or window | jump factor |
|---|---|---|---|---|---|---|
| A15 | (3,1,1,1,1) q=4 | 0.15 | 0.4814192399 | 0.4814192399 (table identity) | no up-step in (0.4813192, 0.4815192] | ratio 0.99837 |
| A30 | (3,1,1,1,1) q=4 | 0.30 | 0.4835849057 | 0.4835849057 (table identity) | no up-step in (0.4834849, 0.4836849] | ratio 0.99833 |
| B15 | (2,2,1,1,1) q=4 | 0.15 | 0.4878846154 | 0.4878846154 (table identity) | (0.4878846000, 0.4878853813] | 4.99965 |
| C15 | (2,1,1,1,1) q=3 | 0.15 | 0.4906363536 | 0.4716216216 | (0.4906356187, 0.4906364000] | 4.99994 |

- **H1 REFUTED.** A15 has no up-step in its starting window. Φ goes from 0.004344300 to 0.004337204 (ratio 0.99837). At both ends of the window the MIP is a 4-part cut of rows 3, 4 and 5 (three of the four weight-1 parties).
- **H2 REFUTED.** A30 has no up-step in its starting window. Φ goes from 0.003641665 to 0.003635565 (ratio 0.99833). Same 4-part MIP of rows 3, 4 and 5 at both ends.
- **H3 SUPPORTED.** B15: predicted place 0.4878846154 lies in (0.4878846000, 0.4878853813]; jump 4.99965 (5 within 2%). Values: 0.001163610 → 0.005817647.
- **H4 SUPPORTED.** C15: predicted place 0.4906363536 lies in (0.4906356187, 0.4906364000]; jump 4.99994. The zeros-class place 0.4716216216 does not lie in the bracket. Values: 0.000719354 → 0.003596725.
- **H5 REFUTED.** The named MIP pattern (2-part cut of one weight-1 party's outputs below, 6-part full partition above) held for B15 (row 3, then 6-part) and C15 (row 3, then 6-part), but A15 and A30 had no up-step, so the hypothesis as written is refuted.

## Limits

- Three new rules, all-on state only, two η on one rule and one η on the other two.
- I did not search outside each case's starting window. The 4-part joint cut on (3,1,1,1,1) is an observation inside the pre-registered windows, not a derived crossing, and is not scored as a new claim.
- A15 and A30 cannot tell ones-class from zeros-class (table identity). C15 can, and landed on ones-class.
