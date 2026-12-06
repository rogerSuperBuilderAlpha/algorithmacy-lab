# The all-on joint-cut formula held at four η: the jump is 5/3, later than the ones-class place

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of state 111111 on (3,2,1,1,1), quota 5. Hypotheses committed first (`96dd419d7dfc6804166d89b6674c4787040d03e9`), before any Phi for this rule.
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, MIP-type bisection, and scoring only). `derivation.py` was part of the hypotheses commit (table only; no sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

| case | η | predicted ε* | ones-class | bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|---|---|
| A10 | 0.10 | 0.4820221210 | 0.4807860262 | (0.4820219531, 0.4820229297] | 1.66658 |
| A15 | 0.15 | 0.4765265370 | 0.4751287333 | (0.4765258496, 0.4765265820] | 1.66665 |
| A20 | 0.20 | 0.4732413779 | 0.4718750000 | (0.4732409766, 0.4732419531] | 1.66662 |
| A30 | 0.30 | 0.4731823936 | 0.4722419929 | (0.4731819531, 0.4731829297] | 1.66662 |

- **H1 SUPPORTED.** A10: predicted place 0.4820221210 lies in (0.4820219531, 0.4820229297]; ones-class 0.4807860262 does not; jump 1.66658 (5/3 within 2%). Values: 0.005490283 → 0.009149980.
- **H2 SUPPORTED.** A15: predicted place 0.4765265370 lies in (0.4765258496, 0.4765265820]; ones-class 0.4751287333 does not; jump 1.66665. Values: 0.007185031 → 0.011974945.
- **H3 SUPPORTED.** A20: predicted place 0.4732413779 lies in (0.4732409766, 0.4732419531]; ones-class 0.4718750000 does not; jump 1.66662. Values: 0.007918376 → 0.013196894.
- **H4 SUPPORTED.** A30: predicted place 0.4731823936 lies in (0.4731819531, 0.4731829297]; ones-class 0.4722419929 does not; jump 1.66662. Values: 0.006667941 → 0.011112915.
- **H5 SUPPORTED.** In all four cases the MIP just below is a 4-part joint cut of the three light voters (rows 3, 4 and 5) and just above is the 6-part full partition.

## Limits

- One rule, one state, four η.
- The formula was built from the table only; this rule had not been measured before.
