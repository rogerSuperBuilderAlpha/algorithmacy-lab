# One-light-off of F1 stops at position 23 with a slightly negative score; the unique minimum is not always 151 (4 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of state 11110 on F1, (2,2,1,1), quota 4. Hypotheses committed first (`7ef6f5623c95e0fdae912c22201017cce8198c75`), before any Phi at the new η or ε.
Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, stop-position scoring, later-cut comparisons, and the full-walk minimum only). `derivation.py` was part of the hypotheses commit (the partition positions only; no sia).

**Scores: H1, H2, H3, H5 supported; H4 refuted (4 of 5).**

| case | η | ε | stop | Φ | nphi | cause r (post-hoc) | isolate 151 nphi | true-min position (nphi) |
|---|---|---|---|---|---|---|---|---|
| F10a | 0.10 | 0.470 | 23 | −0.003222618 | −0.000537103 | 1.117894737 | −0.001775389 | 152 (−0.001990075) |
| F10b | 0.10 | 0.490 | 23 | −0.002763033 | −0.000460505 | 1.117894737 | −0.001522197 | 151 (−0.001522197) |
| F30a | 0.30 | 0.470 | 23 | −0.001885181 | −0.000314197 | 1.169411765 | −0.001593657 | 151 (−0.001593657) |
| F30b | 0.30 | 0.490 | 23 | −0.001616331 | −0.000269388 | 1.169411765 | −0.001366382 | 151 (−0.001366382) |

- **H1 SUPPORTED.** In all four cases `sia` stops at position 23, the 2-part `{0,1,2} | {3,4}` with cut-matrix rows [3, 4].
- **H2 SUPPORTED.** In all four cases the stop score is below zero.
- **H3 SUPPORTED.** In all four cases the later isolate of the off light at position 151 is cheaper than the reported cut.
- **H4 REFUTED.** The unique minimum normalized score was position 151 in F10b, F30a, and F30b, but at F10a (η = 0.10, ε = 0.470) the unique minimum was position 152 (nphi = −0.001990075), the opposite isolate of the off light. Position 151 was still cheaper than the reported cut, which is why H3 held.
- **H5 SUPPORTED.** In all four cases the reported cut is the same two-part cut of rows [3, 4]; the walk does not jump to a different MIP type across either η pair.

## Post-hoc (not scored)

The cause-side ratio of the stop cut is not 4ε(1 − ε). It was the same at both ε of a given η (1.117894737 at η = 0.10; 1.169411765 at η = 0.30), so it appears to depend on the misreading rate and not on the flip-noise rate in this window. No closed formula is claimed.

## Limits

- One rule, one state, four new points.
- The unique-minimum claim failed at one of the four points.
- No closed formula is claimed for the cause-side ratio of the stop cut.
