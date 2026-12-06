# How large the early-stop score error is on F1 (5 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of all 32 states of F1, (2,2,1,1) quota 4, at η = 0.25, ε = 0.470. Hypotheses committed first (`0c743644245c404ab572307c0a29db731c248005`), before any Phi at this (η, ε) of F1. Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, the error = reported nphi minus true-minimum nphi, and the full-walk minimum only). No Phi was recomputed after that. `derivation.py` was part of the hypotheses commit (the already-measured F1 errors at η = 0.20, ε = 0.475 only; no new sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

The error is the reported normalized score minus the true minimum normalized score from a full walk of all 1,061 cuts.

| state | kind | stop | Φ | nphi | true-min position (nphi) | error |
|---|---|---|---|---|---|---|
| 11110 | one-light-off | 23 | −0.002619800591 | −0.000436633432 | 151 (−0.001897452718) | 0.001460819287 |
| 11101 | one-light-off | 23 | −0.002619800591 | −0.000436633432 | 302 (−0.001897452718) | 0.001460819287 |
| 01011 | largest error | 26 | −0.000266229955 | −0.000044371659 | 46 (−0.003017756786) | 0.002973385126 |
| 00001 | smallest positive error (tie) | 24 | −0.000266229955 | −0.000044371659 | 152 (−0.001141903930) | 0.001097532271 |
| 00010 | smallest positive error (tie) | 24 | −0.000266229955 | −0.000044371659 | 301 (−0.001141903930) | 0.001097532271 |
| 11111 | all-on | 1060 | 0.020521075289 | 0.001282567206 | 7 (0.001282567206) | 0 |
| 00000 | all-off | 1060 | 0.002116514224 | 0.000529128556 | 151 (0.000529128556) | 0 |
| 01111 | S off, voters on | 1060 | 0.002116514224 | 0.000529128556 | 151 (0.000529128556) | 0 |
| 10000 | S on, voters off | 1060 | 0.002702822951 | 0.000675705738 | 151 (0.000675705738) | 0 |

- **H1 SUPPORTED.** 28 of the 32 states stop with Φ < 0, and in every one of those 28 the error is strictly positive. In 00000, 11111, 01111, and 10000 the error is 0 (reported nphi equals the true minimum; the 11111 residual is 6.5 × 10^{-19}, within 10^{-15}).
- **H2 SUPPORTED.** The two one-light-off states share one error, 0.001460819287 (agreement to well within 10^{-12}).
- **H3 SUPPORTED.** In both one-light-off states, `sia` stops at position 23 with Φ = −0.002619800591, and a later cut is cheaper than the reported cut.
- **H4 SUPPORTED.** In both one-light-off states, the minimum normalized score is unique (`n_at_min` = 1): position 151 in 11110 and position 302 in 11101.
- **H5 SUPPORTED.** The largest error (0.002973385126, in state 01011) is more than twice the smallest strictly positive error (0.001097532271, a tie between 00001 and 00010); the ratio is about 2.71.

## Post-hoc (not scored)

The 28 strictly positive errors range from 0.001097532271 (states 00001 and 00010) to 0.002973385126 (state 01011). The median of those 28 is 0.001882217770. States 01101 and 01110 share the same error as the two one-light-off states, 0.001460819287. In the two one-light-off states, the stop cut's cause-side ratio is 1.17857…, not 4ε(1 − ε) = 0.9964.

The already-measured F1 errors at η = 0.20, ε = 0.475 (derivation only) had the same four zero-error states, the same state 01011 as the largest error, and the same tied pair 00001 and 00010 for the smallest positive error, with a different range (0.000932216875 to 0.003073040338).

## Limits

- One rule, one new (η, ε), 32 states.
- No closed formula is claimed for the size of the error.
- No ranking of which state has the largest error was pre-registered, because the already-measured F1 ranking differed from the (3,1,1,1) ranking.
