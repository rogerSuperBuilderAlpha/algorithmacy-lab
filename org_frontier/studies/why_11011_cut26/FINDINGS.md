# The 11011 walk stops at position 26, whose cause-side ratio is 4ε(1 − ε); the unique minimum is the later isolate at 45 (5 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of state 11011 on (3,1,1,1), quota 4. Hypotheses committed first (`c831efd503020834a42d71730c877100b51a2e35`), before any Phi at the new η or ε.
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, stop-position scoring, later-cut comparisons, and the full-walk minimum only). `derivation.py` was part of the hypotheses commit (the formula and partition positions only; no sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

| case | η | ε | predicted r | measured r | |diff| | stop | Φ | pos 24 Φ | pos 25 Φ | true-min position (nphi) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A15a | 0.15 | 0.470 | 0.9964 | 0.9964 | 1.1×10⁻¹⁶ | 26 | −0.000352479 | 0.011060569 | 0.052283587 | 45 (−0.001511842) |
| A15b | 0.15 | 0.490 | 0.9996 | 0.9996 | 2.2×10⁻¹⁶ | 26 | −0.000036322 | 0.003222854 | 0.045751704 | 45 (−0.000458536) |
| A25a | 0.25 | 0.460 | 0.9936 | 0.9936 | 3.3×10⁻¹⁶ | 26 | −0.000566133 | 0.013497758 | 0.036596562 | 45 (−0.001838042) |
| A25b | 0.25 | 0.485 | 0.9991 | 0.9991 | 1.1×10⁻¹⁶ | 26 | −0.000072609 | 0.004288757 | 0.032524065 | 45 (−0.000614060) |

- **H1 SUPPORTED.** In all four cases `sia` stops at position 26, the one-way 2-part `{0,3,4} → {1,2}`.
- **H2 SUPPORTED.** In all four cases the cause-side ratio of that cut matches 4ε(1 − ε) to machine precision, and the stop score is below zero.
- **H3 SUPPORTED.** In all four cases positions 24 and 25 are both strictly positive, which is why the walk reaches 26.
- **H4 SUPPORTED.** In all four cases the later isolate-off cut at position 45 is cheaper than the reported cut.
- **H5 SUPPORTED.** In all four cases a walk of all 1,061 SET_UNI/BI cuts finds a unique minimum normalized score at position 45, the one-way isolate of the off light.

## Limits

- One rule, one state, four new points.
- The formula was read off already-measured ratios and is now confirmed at four new points; a term-by-term TPM derivation is still open.
