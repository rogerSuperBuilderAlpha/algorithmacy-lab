# The cause-side ratio 4ε(1 − ε) holds for state 11101 of (3,1,1,1) and for position 24 of (2,1,1,1) (5 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of state 11101 on (3,1,1,1), quota 4, and of state 11110 on (2,1,1,1), quota 3. Hypotheses committed first (`c2af2705ecac713362a3202652db706e207cc264`), before any Phi at the new points.
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, ratio scoring, and the full-walk minimum only). `derivation.py` was part of the hypotheses commit (the formula and partition positions only; no sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

| case | rule | state | η | ε | predicted r | measured r | |diff| | stop | Φ of pos. 24 | true-min (nphi) |
|---|---|---|---|---|---|---|---|---|---|---|
| S15a | (3,1,1,1) q=4 | 11101 | 0.15 | 0.470 | 0.9964 | 0.9964 | 0 | 24 | −0.000352479 | 301 (−0.001511842) |
| S15b | (3,1,1,1) q=4 | 11101 | 0.15 | 0.490 | 0.9996 | 0.9996 | 0 | 24 | −0.000036322 | 301 (−0.000458536) |
| S25a | (3,1,1,1) q=4 | 11101 | 0.25 | 0.460 | 0.9936 | 0.9936 | 2.2×10⁻¹⁶ | 24 | −0.000566133 | 301 (−0.001838042) |
| S25b | (3,1,1,1) q=4 | 11101 | 0.25 | 0.485 | 0.9991 | 0.9991 | 0 | 24 | −0.000072609 | 301 (−0.000614060) |
| R15 | (2,1,1,1) q=3 | 11110 | 0.15 | 0.470 | 0.9964 | 0.9964 | 1.1×10⁻¹⁶ | 23 | −0.000341958 | (not scored) |
| R30 | (2,1,1,1) q=3 | 11110 | 0.30 | 0.476 | 0.997696 | 0.997696 | 0 | 23 | −0.000178680 | (not scored) |

- **H1 SUPPORTED.** In all four 11101 cases `sia` stops at position 24 and the cause-side ratio of that cut matches 4ε(1 − ε).
- **H2 SUPPORTED.** In all four 11101 cases the stop score is below zero.
- **H3 SUPPORTED.** In all four 11101 cases a walk of all 1,061 SET_UNI/BI cuts finds a unique minimum normalized score at position 301, the one-way isolate of the off light.
- **H4 SUPPORTED.** At R15, the cause-side ratio of position 24 matches 4ε(1 − ε).
- **H5 SUPPORTED.** At R30, the cause-side ratio of position 24 matches 4ε(1 − ε).

## Post-hoc (not scored)

On (2,1,1,1), quota 3, state 11110, `sia` did not stop at position 24. It stopped at position 23, a two-part cut of both lights (rows [3, 4]), with score 0 in both R15 and R30. Position 24 itself was slightly negative (Φ = −0.000341958 at R15; Φ = −0.000178680 at R30) and was never reached. The ratio claim was only about position 24, and it held.

## Limits

- Two rules, two states, six new points.
- The formula has not yet been derived from the TPM term by term.
- The stop-position and true-minimum claims were scored only for 11101 of (3,1,1,1).
