# Why a two-and-ones rule stops at exactly zero (5 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of nine states of (2,1,1,1) quota 3 at η = 0.20, ε = 0.465. Hypotheses committed first (`cd0390c71729f23788fc4d1d1ed5b849f007f82b`), before any Phi at this (η, ε) of this rule. Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, the exact-zero test, the stop-cut identity, and the full-walk minimum only). No Phi was recomputed after that. `derivation.py` was part of the hypotheses commit (already-measured stops at quota 3 only; no new sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

The eight "opposite-light" states are those in which lights 3 and 4 are in opposite states: 00001, 00010, 01101, 01110, 10001, 10010, 11101, and 11110. The contrast state is 11011, in which lights 3 and 4 are both on.

| state | kind | stop | Φ | nphi | stop cut (rows / parts) | true-min position (nphi) | later cheaper |
|---|---|---|---|---|---|---|---|
| 11110 | one-light-off | 23 | 0 | 0 | [3, 4] / [[0, 1, 2], [3, 4]] | 152 (−0.001669969553) | yes |
| 11101 | one-light-off | 23 | 0 | 0 | [3, 4] / [[0, 1, 2], [3, 4]] | 301 (−0.001669969553) | yes |
| 00001 | opposite-light | 23 | 0 | 0 | [3, 4] / [[0, 1, 2], [3, 4]] | 152 (−0.001669969553) | yes |
| 00010 | opposite-light | 23 | 0 | 0 | [3, 4] / [[0, 1, 2], [3, 4]] | 301 (−0.001669969553) | yes |
| 01101 | opposite-light | 23 | 0 | 0 | [3, 4] / [[0, 1, 2], [3, 4]] | 301 (−0.001669969553) | yes |
| 01110 | opposite-light | 23 | 0 | 0 | [3, 4] / [[0, 1, 2], [3, 4]] | 152 (−0.001669969553) | yes |
| 10001 | opposite-light | 23 | 0 | 0 | [3, 4] / [[0, 1, 2], [3, 4]] | 152 (−0.001669969553) | yes |
| 10010 | opposite-light | 23 | 0 | 0 | [3, 4] / [[0, 1, 2], [3, 4]] | 301 (−0.001669969553) | yes |
| 11011 | contrast | 26 | −0.000452136487 | −0.000075356081 | [0, 3, 4] / [[1, 2], [0, 3, 4]] | 45 (−0.001669969553) | yes |

- **H1 SUPPORTED.** In both 11110 and 11101, `sia` stops at a cut with Φ = 0 (exactly, well within 10^{-15}).
- **H2 SUPPORTED.** In both of those states, the stop is at position 23, and the stop cut has rows [3, 4] and parts [[0, 1, 2], [3, 4]].
- **H3 SUPPORTED.** Each of the other six opposite-light states also stops at Φ = 0 at that same position and the same cut.
- **H4 SUPPORTED.** In 11011, `sia` does not stop at Φ = 0: it stops at position 26 with Φ = −0.000452136487.
- **H5 SUPPORTED.** In both 11110 and 11101, a later cut is cheaper than the reported cut. The unique minima are at positions 152 and 301 (`n_at_min` = 1 in each).

## Post-hoc (not scored)

In all eight opposite-light states, the stop cut's cause-side ratio is 1.12. That ratio is not a constant across already-measured points (it was 1.105, 1.12, and 1.125 at the three earlier quota-3 points), and no formula for it is claimed. In 11011, the stop cut's cause-side ratio equals 4ε(1 − ε) = 0.9951 exactly. In every one of the nine states, including 11011, a later cut is cheaper, and the unique minimum normalized score is −0.001669969553.

## Limits

- One rule, one quota, one new (η, ε), nine states.
- No closed formula is claimed for the cause-side ratio of the stop cut, or for why the score is exactly zero.
