# MAJ5 has one clean upward step in whole Φ at ε between 0.4687494 and 0.4687502 (η = 0.25), above MAJ3's 0.4375; all 7 predictions held

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `noisy_tpm`. Hypotheses committed first (`65077e5dce3283e1e53b0682610bab24aae16645`).
Results: `results/results.json` (pre-registered), `results/posthoc.json` (post-hoc). Control passed: MAJ3 at η = 0.25 gives 0.025077 (ε = 0.43) and 0.062869 (ε = 0.445), as stored.
Disclosure: I computed no MAJ5 whole Φ at these parameters before the hypotheses (I timed one MAJ5 point earlier and discarded the value). H5 (direction relative to MAJ3) was a low-confidence guess, written as such.

**Scores: H1–H7 all supported (7 of 7).**

- **H1 SUPPORTED.** One step in 0.400 … 0.480: ε = 0.465 → 0.470, whole Φ 0.003276 → 0.015210 (ratio 4.64).
- **H2 SUPPORTED.** Exactly one such step.
- **H3 SUPPORTED.** It goes up as ε rises.
- **H4 SUPPORTED.** Bisected bracket (0.4687494, 0.4687502], width 7.6×10⁻⁷, distance 0.03125 from MAJ3's 0.4375.
- **H5 SUPPORTED.** The bracket is above 0.4375 (and below 0.480).
- **H6 SUPPORTED.** Whole Φ is 0.004330 at ε = 0.400 and 0.002111 at ε = 0.495.
- **H7 SUPPORTED.** All 20 grid values are above 10⁻⁶. Below the step the curve falls slowly from 0.004330 (ε = 0.400) to 0.003276 (ε = 0.465); above it, 0.015210 at 0.470 falls to 0.002111 at 0.495.

## Post-hoc (after results.json; not scored)

- **A candidate pattern: ε* = 0.5 − η(1 − 2η)/(n − 1).** At η = 0.25 this gives 0.4375 for n = 3 (the value `maj3_boundary_test` bisected) and 0.46875 for n = 5, which lies inside the MAJ5 bracket. I noticed it after seeing the bracket; it is two numbers fitted by a rule with one choice (the divisor n − 1), not a prediction. It is not the (2,1,1) formula from `r3r4_formula_test`, whose divisor is 4 − 2η.
- The MAJ5 step is stronger than MAJ3's (ratio 4.64 on the 0.005 grid; MAJ3 2.8 to 2.9 on bisected pairs).

## Limits

One η (0.25), one rule, grid step 0.005 for finding the step, bisection of one step; MAJ5 only (no MAJ4 or MAJ7); no mechanism.

## Reproduce

`python org_frontier/studies/maj5_boundary_scan/run.py --quick`, then `run.py --write` (about 25 minutes) and `posthoc.py --write`.
