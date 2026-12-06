# The early jump stops at the predicted switches: 5 of 5

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of states 01111 and 10000 on (3,1,1,1), quota 4. Hypotheses committed first (`c55832c1d58e3fd3a3118d61734814e19485a5bc`), before any Phi at the four new η.
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, MIP-type bisection, and scoring only). `derivation.py` was part of the hypotheses commit (table-only wrappers around the already-committed `early_offset_formula` solvers; no sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

| case | η | state | predicted ε* | ones-class | bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|---|---|---|
| A17 | 0.17 | 01111 | 0.4951485623 | 0.4951615849 | (0.4951481299, 0.4951491113] | 3.99952 |
| A18 | 0.18 | 01111 | 0.4947306363 | 0.4947306363 | (0.4947300000, 0.4947309766] | 3.99971 |
| B206 | 0.206 | 10000 | 0.4936159522 | 0.4936266789 | (0.4936151855, 0.4936161670] | 3.99984 |
| B212 | 0.212 | 10000 | 0.4933792833 | 0.4933792833 | (0.4933790234, 0.4933800000] | 3.99954 |

- **H1 SUPPORTED.** A17: predicted place 0.4951485623 lies in (0.4951481299, 0.4951491113]; ones-class 0.4951615849 does not; jump 3.99952. Values: 0.000745435 → 0.002981382.
- **H2 SUPPORTED.** A18: predicted place 0.4947306363 (the ones-class place) lies in (0.4947300000, 0.4947309766]; jump 3.99971. Values: 0.000803622 → 0.003214257.
- **H3 SUPPORTED.** B206: predicted place 0.4936159522 lies in (0.4936151855, 0.4936161670]; ones-class 0.4936266789 does not; jump 3.99984. Values: 0.001079728 → 0.004318734.
- **H4 SUPPORTED.** B212: predicted place 0.4933792833 (the ones-class place) lies in (0.4933790234, 0.4933800000]; jump 3.99954. Values: 0.001114003 → 0.004455498.
- **H5 SUPPORTED.** In all four cases the MIP just below is a 2-part cut of one weight-1 party's outputs (row 2) and just above is the 5-part full partition.

## Limits

- One rule, two states, four new η around the two derived switches.
- The solvers themselves were already committed in `early_offset_formula`. This study only checks the change from an early jump to the ones-class place.
