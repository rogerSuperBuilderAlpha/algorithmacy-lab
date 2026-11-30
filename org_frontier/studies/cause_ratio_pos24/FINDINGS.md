# The cause-side ratio of position 24 is 4ε(1 − ε), and position 152 is the unique minimum (5 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of state 11110 on (3,1,1,1), quota 4. Hypotheses committed first (`14d79364487ce17976ebfbcc643b21401b6e1b00`), before any Phi at the new η or ε.
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, ratio scoring, and the full-walk minimum only). `derivation.py` was part of the hypotheses commit (the formula and partition positions only; no sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

| case | η | ε | predicted r | measured r | |diff| | stop | Φ | true-min position (nphi) |
|---|---|---|---|---|---|---|---|---|
| C15a | 0.15 | 0.470 | 0.9964 | 0.9964 | 1.1×10⁻¹⁶ | 24 | −0.000352479 | 152 (−0.001511842) |
| C15b | 0.15 | 0.490 | 0.9996 | 0.9996 | 0 | 24 | −0.000036322 | 152 (−0.000458536) |
| C25a | 0.25 | 0.460 | 0.9936 | 0.9936 | 2.2×10⁻¹⁶ | 24 | −0.000566133 | 152 (−0.001838042) |
| C25b | 0.25 | 0.485 | 0.9991 | 0.9991 | 0 | 24 | −0.000072609 | 152 (−0.000614060) |

- **H1 SUPPORTED.** C15a: stop position 24, cause-side ratio matches 4ε(1 − ε), Φ = −0.000352479.
- **H2 SUPPORTED.** C15b: stop position 24, ratio matches, Φ = −0.000036322.
- **H3 SUPPORTED.** C25a: stop position 24, ratio matches, Φ = −0.000566133.
- **H4 SUPPORTED.** C25b: stop position 24, ratio matches, Φ = −0.000072609.
- **H5 SUPPORTED.** In all four cases a walk of all 1,061 SET_UNI/BI cuts finds a unique minimum normalized score at position 152, the one-way isolate of the off light.

## Limits

- One rule, one state, four new points.
- The formula was read off already-measured ratios and is now confirmed at four new points; a term-by-term TPM derivation is still open.
