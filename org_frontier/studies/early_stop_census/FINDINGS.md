# The early stop changes the reported score in 28 of 32 states (5 of 5)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `noisy_tpm`, per-state Φ of all 32 states of (3,1,1,1) quota 4 at η = 0.20, ε = 0.475. Hypotheses committed first (`29f714ca20c13c09ac5f07fb9b500400f174c172`), before any Phi at this (η, ε). Results: `results/results.json`. Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168.
`run.py` was written after the hypotheses commit (caching, stop-position scoring, later-cut comparisons, and the full-walk minimum only). `derivation.py` was part of the hypotheses commit (the case list only; no sia).

**Scores: H1, H2, H3, H4, H5 supported (5 of 5).**

| state | kind | stop | Φ | nphi | cause r | true-min position (nphi) | later cheaper? |
|---|---|---|---|---|---|---|---|
| 11110 | one-light-off | 24 | −0.000225126087 | −0.000037521014 | 0.9975000000000001 | 152 (−0.001153301830) | yes |
| 11101 | one-light-off | 24 | −0.000225126087 | −0.000037521014 | 0.9974999999999999 | 301 (−0.001153301830) | yes |
| 11011 | one-light-off | 26 | −0.000225126087 | −0.000037521014 | 0.9974999999999999 | 45 (−0.001153301830) | yes |
| 11111 | all-on | 1060 | 0.001058578584 | 0.000264644646 | 1.0122448979591838 | 46 (0.000264644646) | no |
| 00000 | all-off | 1060 | 0.007767093569 | 0.000647257797 | 1.093818181818182 | 686 (0.000647257797) | no |
| 01111 | S off, voters on | 1060 | 0.001058578584 | 0.000264644646 | 1.0444444444444447 | 46 (0.000264644646) | no |
| 10000 | S on, voters off | 1060 | 0.001191917878 | 0.000297979470 | 1.0122448979591838 | 46 (0.000297979470) | no |

4ε(1 − ε) at ε = 0.475 is 0.9975. The other 21 slightly-negative states are in `results/results.json`; all 28 slightly-negative states have a later cheaper cut.

- **H1 SUPPORTED.** 28 of the 32 states stop with Φ < 0, and in every one of those 28 a later cut has a strictly smaller normalized score. The early stop changes the reported score.
- **H2 SUPPORTED.** In all three one-light-off states, `sia` stops at a slightly negative cut and a later cut is cheaper.
- **H3 SUPPORTED.** In all three one-light-off states, the stop cut's cause-side ratio equals 4ε(1 − ε) to within 10^{-9}.
- **H4 SUPPORTED.** In the all-on state 11111, the reported score is not below zero (Φ = 0.001058578584). The walk does not stop early (stop position 1060).
- **H5 SUPPORTED.** In the all-off state 00000, the reported score is not below zero (Φ = 0.007767093569). The walk does not stop early (stop position 1060).

## Post-hoc (not scored)

The only four states that do not stop slightly negative are 00000, 11111, 01111 (S off, all voters on), and 10000 (S on, all voters off). In those four the walk goes through all 1,061 cuts and the reported normalized score equals the true minimum. In the other 28 states, the early stop changes the reported score.

## Limits

- One rule, one (η, ε), 32 states.
- No closed formula is claimed for the stop cuts of the 25 states that are not one-light-off, all-on, or all-off.
- The census was not run at other rules or other noise rates.
