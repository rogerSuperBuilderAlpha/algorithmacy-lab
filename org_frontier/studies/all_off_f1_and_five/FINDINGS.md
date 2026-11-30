# The all-off zeros-class formula held on both rules: the jump is 4 or 5, at the usual place (5 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of the all-off state of (2,2,1,1), quota 4, and of (2,2,2,1,1), quota 4. Hypotheses committed first (`348e5b8c7c1b691136305346b924d5063aa227fe`), before any Phi for these all-off states.
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, MIP-type bisection, and scoring only). `derivation.py` was part of the hypotheses commit (table only; no sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

| case | rule | η | predicted ε* | ones-class | two-light joint place | bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|---|---|---|---|
| F15 | (2,2,1,1) | 0.15 | 0.4930155211 | 0.4543478261 | 0.4843721371 | (0.4930151172, 0.4930160937] | 3.99964 |
| F30 | (2,2,1,1) | 0.30 | 0.4851239669 | 0.4538461538 | 0.4795486908 | (0.4851239063, 0.4851248828] | 3.99973 |
| G20 | (2,2,2,1,1) | 0.20 | 0.4865671642 | 0.4876712329 | 0.4754049181 | (0.4865670703, 0.4865680469] | 4.99963 |
| G30 | (2,2,2,1,1) | 0.30 | 0.4815699659 | 0.4844380403 | 0.4744699645 | (0.4815690234, 0.4815700000] | 4.99994 |

- **H1 SUPPORTED.** F15: predicted place 0.4930155211 lies in (0.4930151172, 0.4930160937]; ones-class 0.4543478261 does not; jump 3.99964 (4 within 2%). Values: 0.001026703 → 0.004106446.
- **H2 SUPPORTED.** F30: predicted place 0.4851239669 lies in (0.4851239063, 0.4851248828]; ones-class 0.4538461538 does not; jump 3.99973. Values: 0.002063127 → 0.008251950.
- **H3 SUPPORTED.** G20: predicted place 0.4865671642 lies in (0.4865670703, 0.4865680469]; ones-class 0.4876712329 does not; jump 4.99963 (5 within 2%). Values: 0.001201765 → 0.006008380.
- **H4 SUPPORTED.** G30: predicted place 0.4815699659 lies in (0.4815690234, 0.4815700000]; ones-class 0.4844380403 does not; jump 4.99994. Values: 0.001455645 → 0.007278143.
- **H5 SUPPORTED.** F15 and F30: MIP just below is a 2-part cut of one light voter (row 4) and just above is the 5-part full partition. G20 and G30: just below is a 2-part cut of one light voter (row 5) and just above is the 6-part full partition.

## Limits

- Two rules, one state each (all-off), four cases.
- The two-light joint-cut place sits earlier than the zeros-class place; it was not the observed jump.
