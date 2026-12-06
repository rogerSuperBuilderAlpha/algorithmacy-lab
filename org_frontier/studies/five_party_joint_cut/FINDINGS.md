# The all-on joint-cut formula held at four η: the jump is 5/3, later than the ones-class place

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of state 111111 on (3,1,1,1,1), quota 4. Hypotheses committed first (`5d5fde58cad29935e4a296d412e851333d591551`).
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, MIP-type bisection, and scoring only). `derivation.py` was part of the hypotheses commit (table only; no sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

| case | η | predicted ε* | ones-class | bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|---|---|
| A10 | 0.10 | 0.4881497427 | 0.4842307692 | (0.4881490234, 0.4881500000] | 1.66662 |
| A15 | 0.15 | 0.4851751467 | 0.4814192399 | (0.4851748828, 0.4851758594] | 1.66657 |
| A20 | 0.20 | 0.4837348477 | 0.4807547170 | (0.4837339063, 0.4837348828] | 1.66665 |
| A30 | 0.30 | 0.4846745388 | 0.4835849057 | (0.4846739062, 0.4846748828] | 1.66662 |

- **H1 SUPPORTED.** A10: predicted place 0.4881497427 lies in (0.4881490234, 0.4881500000]; jump 1.66662 (5/3 within 2%). Values: 0.003419814 → 0.005699519.
- **H2 SUPPORTED.** A15: predicted place 0.4851751467 lies in (0.4851748828, 0.4851758594]; jump 1.66657. Values: 0.004206676 → 0.007010736.
- **H3 SUPPORTED.** A20: predicted place 0.4837348477 lies in (0.4837339063, 0.4837348828]; jump 1.66665. Values: 0.004427982 → 0.007379893.
- **H4 SUPPORTED.** A30: predicted place 0.4846745388 lies in (0.4846739062, 0.4846748828]; jump 1.66662. Values: 0.003605349 → 0.006008732.
- **H5 SUPPORTED.** In all four cases the MIP just below is a 4-part joint cut of three light voters (rows 3, 4 and 5) and just above is the 6-part full partition.

## Limits

- One rule, one state, four η.
- The formula was built from the table and from already-measured ones-class window ends (plus full-partition evaluations at A15-lo and A30-lo); those checks are not scored.
