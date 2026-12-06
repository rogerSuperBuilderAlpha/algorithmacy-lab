# The 4ε(1 − ε) formula holds for a six-cut family across rules and for the heavy-off state (5 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, `evaluate_partition` on the named family cuts, with `sia` reported only as context. Hypotheses committed first (`4b38a880975482f3d407c8112d0d47b44faf5cf8`), before any Phi at the new (η, ε), rules, or states. Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, family evaluation, and the contextual `sia` stop only). `derivation.py` was part of the hypotheses commit (the family positions and case list only; no sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

4ε(1 − ε) is 0.9936 at ε = 0.460 and 0.9996 at ε = 0.490.

| case | rule | state | η | ε | family ratios | family raw Φ (shared) | `sia` stop (post-hoc, not scored) |
|---|---|---|---|---|---|---|---|
| C20a | (3,1,1,1) q=4 | 11110 | 0.20 | 0.460 | 0.9936 | −0.000608553104 | 24, Φ = −0.000608553104 |
| C20b | (3,1,1,1) q=4 | 11110 | 0.20 | 0.490 | 0.9996 | −0.000034026845 | 24, Φ = −0.000034026845 |
| F20a | F1 (2,2,1,1) q=4 | 11110 | 0.20 | 0.460 | 0.9936 | −0.000755783694 | 23, Φ = −0.003461366035, r ≈ 1.17333 (not in the family) |
| W20a | (4,1,1,1) q=5 | 11110 | 0.20 | 0.460 | 0.9936 | −0.000608553104 | 24, Φ = −0.000608553104 |
| H20a | (3,1,1,1) q=4 | 10111 | 0.20 | 0.460 | 0.9936 | −0.000608553104 | 4, Φ = −0.002829452021, r ≈ 1.13371 (not in the family) |

- **H1 SUPPORTED.** In C20a and C20b, all six family cuts at positions 24, 171, 280, 203, 412, and 511 have cause-side ratio 4ε(1 − ε).
- **H2 SUPPORTED.** In F20a, the same six positions have cause-side ratio 4ε(1 − ε).
- **H3 SUPPORTED.** In W20a, the same six positions have cause-side ratio 4ε(1 − ε).
- **H4 SUPPORTED.** In H20a, the analogous six cuts at positions 26, 171, 282, 87, 203, and 343 have cause-side ratio 4ε(1 − ε).
- **H5 SUPPORTED.** In C20a, C20b, F20a, and W20a, the six family cuts all share the same raw φ at that case (to within 10^{-12}).

## Post-hoc (not scored)

On F1, `sia` still stops at position 23, which is not in the family; the family sits later in the list and was never reached, but its cause-side ratio is still 4ε(1 − ε). On the heavy-off state 10111, `sia` stops at position 4, also not in the family; the analogous family still has the formula. At η = 0.20, ε = 0.460, the shared raw φ of the family was the same on (3,1,1,1) 11110, on (4,1,1,1) 11110, and on (3,1,1,1) 10111 (−0.000608553104).

## Limits

- Five new points, three rules, two states.
- The formula is claimed only for the named family at these points.
- Where `sia` stops was not a scored test in this study.
