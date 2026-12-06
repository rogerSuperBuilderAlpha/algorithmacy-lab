# The early stop also changes the score on F1 and on (2,2,2,1,1) (5 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of all 32 states of F1, (2,2,1,1) quota 4, and of eight class representatives of (2,2,2,1,1) quota 4, at η = 0.20, ε = 0.475. Hypotheses committed first (`75ce56ce28ffc6828d7757955b3f24f758edcee9`), before any Phi at this (η, ε) of these rules. Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, stop-position scoring, later-cut comparisons, and the full-walk minimum only). `derivation.py` was part of the hypotheses commit (the case list only; no sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

F1 has 1,061 configured cuts. (2,2,2,1,1) has 7,896.

| rule | state | kind | stop | Φ | nphi | true-min position (nphi) | later cheaper? |
|---|---|---|---|---|---|---|---|
| F1 | 11110 | one-light-off | 23 | −0.003092499956 | −0.000515416659 | 151 (−0.001995415669) | yes |
| F1 | 11101 | one-light-off | 23 | −0.003092499956 | −0.000515416659 | 302 (−0.001995415669) | yes |
| F1 | 11111 | all-on | 1060 | 0.018069990678 | 0.001129374417 | 7 (0.001129374417) | no |
| F1 | 00000 | all-off | 1060 | 0.001675612223 | 0.000418903056 | 151 (0.000418903056) | no |
| (2,2,2,1,1) | 111110 | one-light-off | 151 | −0.000494805200 | −0.000061850650 | 1063 (−0.000428465582) | yes |
| (2,2,2,1,1) | 111101 | one-light-off | 151 | −0.000494805200 | −0.000061850650 | 2123 (−0.000428465582) | yes |
| (2,2,2,1,1) | 111111 | all-on | 7895 | 0.001805382587 | 0.000180538259 | 2886 (0.000180538259) | no |
| (2,2,2,1,1) | 000000 | all-off | 7895 | 0.001343376139 | 0.000268675228 | 1062 (0.000268675228) | no |

- **H1 SUPPORTED.** 28 of the 32 F1 states stop with Φ < 0, and in every one of those 28 a later cut has a strictly smaller normalized score. The early stop changes the reported score on F1.
- **H2 SUPPORTED.** In both F1 one-light-off states, `sia` stops at a slightly negative cut (position 23, Φ = −0.003092499956) and a later cut is cheaper.
- **H3 SUPPORTED.** In F1 all-on, the reported score is not below zero (Φ = 0.018069990678). In F1 all-off, the reported score is not below zero (Φ = 0.001675612223). Both walks go through all 1,061 cuts (stop position 1060).
- **H4 SUPPORTED.** In both (2,2,2,1,1) one-light-off states, `sia` stops at a slightly negative cut (position 151, Φ = −0.000494805200) and a later cut is cheaper.
- **H5 SUPPORTED.** In (2,2,2,1,1) all-on, the reported score is not below zero (Φ = 0.001805382587). In all-off, the reported score is not below zero (Φ = 0.001343376139). Both walks go through all 7,896 cuts (stop position 7895).

## Post-hoc (not scored)

On F1, the only four states that do not stop slightly negative are the same four as in the (3,1,1,1) census: 00000, 11111, 01111 (S off, all voters on), and 10000 (S on, all voters off). In those four the walk goes through all 1,061 cuts and the reported normalized score equals the true minimum.

On (2,2,2,1,1), the other two "exception-shaped" representatives also stay non-negative and walk all 7,896 cuts: 011111 (Φ = 0.002197556114) and 100000 (Φ = 0.001805382587). The two weight-2-off representatives also stop slightly negative with a later cheaper cut: 111011 stops at position 173 (Φ = −0.000104546331) and 101111 stops at position 6 (Φ = −0.000257817099). In 111011, the stop cut's cause-side ratio equals 4ε(1 − ε) = 0.9975. The F1 one-light-off stops, at position 23, do not have that ratio (their cause-side ratio is 1.173333333333).

A full 64-state census of (2,2,2,1,1) was not run.

## Limits

- Two rules, one (η, ε). The (2,2,2,1,1) census is only the eight named class representatives, not all 64 states.
- No closed formula is claimed for every stop cut.
