# How large the early-stop score error is (5 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of all 32 states of (3,1,1,1) quota 4 at η = 0.25, ε = 0.470. Hypotheses committed first (`2de4286b6e662f7cb9d2d4f13379c864223cfce7`), before any Phi at this (η, ε). Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, the error = reported nphi minus true-minimum nphi, and the full-walk minimum only). After the 32 walks had been cached, one scoring typo in `run.py` (a lookup of a non-state key `max_other`) was fixed; no Phi was recomputed. `derivation.py` was part of the hypotheses commit (the already-measured errors at η = 0.20, ε = 0.475 only; no new sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

The error is the reported normalized score minus the true minimum normalized score from a full walk of all 1,061 cuts.

| state | kind | stop | Φ | nphi | true-min position (nphi) | error |
|---|---|---|---|---|---|---|
| 11110 | one-light-off | 24 | −0.000307188410 | −0.000051198068 | 152 (−0.001317581457) | 0.001266383389 |
| 11101 | one-light-off | 24 | −0.000307188410 | −0.000051198068 | 301 (−0.001317581457) | 0.001266383389 |
| 11011 | one-light-off | 26 | −0.000307188410 | −0.000051198068 | 45 (−0.001317581457) | 0.001266383389 |
| 01000 | largest error | 6 | −0.010896904175 | −0.001362113022 | 8 (−0.003663479805) | 0.002301366783 |
| 11000 | largest error (tie) | 6 | −0.010896904175 | −0.001362113022 | 8 (−0.003663479805) | 0.002301366783 |
| 00111 | smallest positive error | 4 | −0.003057572617 | −0.000509595436 | 7 (−0.001187449955) | 0.000677854519 |
| 11111 | all-on | 1060 | 0.001344711454 | 0.000336177863 | 46 (0.000336177863) | 0 |
| 00000 | all-off | 1060 | 0.007689724222 | 0.000640810352 | 686 (0.000640810352) | 0 |
| 01111 | S off, voters on | 1060 | 0.001344711454 | 0.000336177863 | 46 (0.000336177863) | 0 |
| 10000 | S on, voters off | 1060 | 0.001504300699 | 0.000376075175 | 46 (0.000376075175) | 0 |

- **H1 SUPPORTED.** 28 of the 32 states stop with Φ < 0, and in every one of those 28 the error is strictly positive. In 00000, 11111, 01111, and 10000 the error is 0 (reported nphi equals the true minimum).
- **H2 SUPPORTED.** The three one-light-off states share one error, 0.001266383389 (agreement to well within 10^{-12}).
- **H3 SUPPORTED.** States 01000 and 11000 are tied for the strictly largest error, 0.002301366783, which is at least 10^{-12} above every other state's error (the next largest is 0.001431962018).
- **H4 SUPPORTED.** In all three one-light-off states, the unique minimum is the isolate of the off light (positions 152, 301, and 45; `n_at_min` = 1 in each).
- **H5 SUPPORTED.** The largest error (0.002301366783) is more than twice the smallest strictly positive error (0.000677854519); the ratio is about 3.40.

## Post-hoc (not scored)

The 28 strictly positive errors range from 0.000677854519 (state 00111) to 0.002301366783 (01000 and 11000). The median of those 28 is 0.001278458530. Several groups of states share an error, including the three one-light-off states at 0.001266383389, six states at 0.001290533671, and six at 0.001431962018. In the three one-light-off states, the stop cut's cause-side ratio equals 4ε(1 − ε) = 0.9964 exactly.

The already-measured errors at η = 0.20, ε = 0.475 (derivation only) had the same four zero-error states, the same tied pair for the largest error (01000 and 11000), and the same shared one-light-off error, with a different range (0.000598668912 to 0.002205045684).

## Limits

- One rule, one new (η, ε), 32 states.
- No closed formula is claimed for the size of the error.
