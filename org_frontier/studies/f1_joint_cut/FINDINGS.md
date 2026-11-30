# The all-on joint-cut formula held at four η: the jump is 2, later than the ones-class place

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of state 11111 on (2,2,1,1), quota 4. Hypotheses committed first (`d555d559ef4cd8b6ff020d6e3f86aecca7db273e`).
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, MIP-type bisection, and scoring only). `derivation.py` was part of the hypotheses commit (table only; no sia). The already-measured F1 window-end partition evaluations are derivation checks, not scored.

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

| case | η | predicted ε* | ones-class | bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|---|---|
| A10 | 0.10 | 0.4713472934 | 0.4636363636 | (0.4713470703, 0.4713480469] | 1.99993 |
| A15 | 0.15 | 0.4630541826 | 0.4543478261 | (0.4630539062, 0.4630548828] | 1.99995 |
| A20 | 0.20 | 0.4583974397 | 0.4500000000 | (0.4583970703, 0.4583980469] | 1.99996 |
| A30 | 0.30 | 0.4593032817 | 0.4538461538 | (0.4593029297, 0.4593039062] | 1.99996 |

- **H1 SUPPORTED.** A10: predicted place 0.4713472934 lies in (0.4713470703, 0.4713480469]; jump 1.99993 (2 within 2%). Values: 0.012003098 → 0.024005405.
- **H2 SUPPORTED.** A15: predicted place 0.4630541826 lies in (0.4630539062, 0.4630548828]; jump 1.99995. Values: 0.015503578 → 0.031006364.
- **H3 SUPPORTED.** A20: predicted place 0.4583974397 lies in (0.4583970703, 0.4583980469]; jump 1.99996. Values: 0.016763379 → 0.033526047.
- **H4 SUPPORTED.** A30: predicted place 0.4593032817 lies in (0.4593029297, 0.4593039062]; jump 1.99996. Values: 0.013427395 → 0.026854199.
- **H5 SUPPORTED.** In all four cases the MIP just below is a 3-part joint cut of the two light voters (rows 3 and 4) and just above is the 5-part full partition.

## Limits

- One rule, one state, four η.
- The formula was built from the table and from already-measured F1 ones-class window ends (plus joint-cut and full-partition evaluations at those ends); those checks are not scored.
