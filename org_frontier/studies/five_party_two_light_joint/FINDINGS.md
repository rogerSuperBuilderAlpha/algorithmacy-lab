# The all-on joint-cut formula held at four η: the jump is 5/2, later than the ones-class place

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of state 111111 on (2,2,2,1,1), quota 4. Hypotheses committed first (`ed13ecf6eafb28bf4798b5e03b1fc64979fa1b4e`), before any Phi for this rule.
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, MIP-type bisection, and scoring only). `derivation.py` was part of the hypotheses commit (table only; no sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

| case | η | predicted ε* | ones-class | bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|---|---|
| B10 | 0.10 | 0.4961527325 | 0.4950617284 | (0.4961524805, 0.4961530176] | 2.49980 |
| B15 | 0.15 | 0.4929425650 | 0.4911433927 | (0.4929423438, 0.4929431250] | 2.49978 |
| B20 | 0.20 | 0.4899275414 | 0.4876712329 | (0.4899270703, 0.4899280469] | 2.49985 |
| B30 | 0.30 | 0.4865390908 | 0.4844380403 | (0.4865390234, 0.4865400000] | 2.49981 |

- **H1 SUPPORTED.** B10: predicted place 0.4961527325 lies in (0.4961524805, 0.4961530176]; jump 2.49980 (5/2 within 2%). Values: 0.000600698 → 0.001501625.
- **H2 SUPPORTED.** B15: predicted place 0.4929425650 lies in (0.4929423438, 0.4929431250]; jump 2.49978. Values: 0.001117276 → 0.002792950.
- **H3 SUPPORTED.** B20: predicted place 0.4899275414 lies in (0.4899270703, 0.4899280469]; jump 2.49985. Values: 0.001595555 → 0.003988655.
- **H4 SUPPORTED.** B30: predicted place 0.4865390908 lies in (0.4865390234, 0.4865400000]; jump 2.49981. Values: 0.002004933 → 0.005011957.
- **H5 SUPPORTED.** In all four cases the MIP just below is a 3-part joint cut of the two light voters (rows 4 and 5) and just above is the 6-part full partition.

## Limits

- One rule, one state, four η.
- The formula was built from the table only; this rule had not been measured before.
