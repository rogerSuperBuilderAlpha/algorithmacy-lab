# The all-off joint-cut formula held at four η: the jump is 4/3, later than the zeros-class place

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of state 00000. Hypotheses committed first (`829f9662d1667b634eeffe7d5261b57b08affbc8`).
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, MIP-type bisection, and scoring only). `derivation.py` was part of the hypotheses commit (table only; no sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

| case | η | predicted ε* | zeros-class | ones-class | bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|---|---|---|
| C10 | 0.10 | 0.4892028708 | 0.4827751196 | 0.4979899497 | (0.4892022, 0.4892029] | 1.33332 |
| C15 | 0.15 | 0.4863030969 | 0.4790246769 | 0.4960176991 | (0.4863029, 0.4863037] | 1.33327 |
| C20 | 0.20 | 0.4848286331 | 0.4777777778 | 0.4938775510 | (0.4848286, 0.4848293] | 1.33327 |
| C40 | 0.40 | 0.4908356630 | 0.4892857143 | 0.4913043478 | (0.4908352, 0.4908359] | 1.33329 |

- **H1 SUPPORTED.** C10: predicted place 0.4892028708 lies in (0.4892022, 0.4892029]; jump 1.33332 (4/3 within 2%). Values: 0.005428561 → 0.007238003.
- **H2 SUPPORTED.** C15: predicted place 0.4863030969 lies in (0.4863029, 0.4863037]; jump 1.33327. Values: 0.006790420 → 0.009053478.
- **H3 SUPPORTED.** C20: predicted place 0.4848286331 lies in (0.4848286, 0.4848293]; jump 1.33327. Values: 0.007269496 → 0.009692193.
- **H4 SUPPORTED.** C40: predicted place 0.4908356630 lies in (0.4908352, 0.4908359]; jump 1.33329. Values: 0.003217071 → 0.004289276.
- **H5 SUPPORTED.** In all four cases the MIP just below is a 4-part joint cut of the three weight-1 parties (rows 2, 3, 4) and just above is the 5-part full partition.

## Limits

- One rule, one state, four η.
- The formula was built from the table and from already-measured zeros-class window ends (plus one full-partition evaluation at C15-lo); those checks are not scored.
