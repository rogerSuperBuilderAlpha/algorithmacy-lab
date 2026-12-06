# The MAJ3 boundary ε* = 0.5 − 0.5·η + η² held at every new η tested, to 10⁻⁶

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), MAJ3 (weights (1,1,1), quota 2), reading noise η, flip noise ε, whole Φ = largest Φ over reachable states. Hypotheses committed first (`9b2f0bdcc579df98f0cf8f494b89cd3778812445`).
Results: `results/results.json` (pre-registered), `results/posthoc.json` (post-hoc). Control gate and the stored-value control passed (Φ 0.022776 at η = 0.15, ε = 0.44; 0.073984 at η = 0.20).
Disclosure: before the hypotheses I had seen the three fitted points and the `maj3_jump_location` grid. After committing them I ran `--quick` once (two points at η = 0.25) before the full run; no prediction was changed.

**Scores: all seven hypotheses supported (7 of 7).**

- **H1 SUPPORTED.** At η = 0.25 the step in ε is between 0.4374994 and 0.4375 (formula 0.4375).
- **H2 SUPPORTED.** At η = 0.15, between 0.4474994 and 0.4475 (formula 0.4475).
- **H3 SUPPORTED.** At η = 0.30, between 0.4399994 and 0.4400 (formula 0.4400).
- **H4 SUPPORTED.** The three measured values differ from the formula by 3×10⁻⁷ (bisection midpoint), far below 10⁻⁴.
- **H5 SUPPORTED.** One upward step each on the ε grid, ratios 2.8041 (η = 0.15), 2.8308 (η = 0.25), 2.9421 (η = 0.30).
- **H6 SUPPORTED.** At ε = 0.44 the whole Φ falls from 0.064736 (η = 0.300) to 0.021227 (η = 0.305), ratio 0.3279; the bisected drop is between η = 0.3000000 and 0.3000006.
- **H7 SUPPORTED.** At ε = 0.43, none of the 30 neighbouring pairs on η = 0.10 … 0.40 changes by more than a factor of 1.5.

## Post-hoc (after seeing results.json; not scored)

- **Five more η values:** the step in ε is between 0.4774994 and 0.4775 (η = 0.05), 0.4599994 and 0.4600 (η = 0.10 and 0.40), 0.4399994 and 0.4400 (η = 0.20), 0.4474994 and 0.4475 (η = 0.35). In every case the upper end of the bracket is exactly the formula's value; the formula is exact to the 6×10⁻⁶ bracket at all eight new η values (three prospective, five post-hoc).
- **Mirror symmetry:** the same ε* appears at η and 0.5 − η (0.10 and 0.40 give 0.46; 0.15 and 0.35 give 0.4475; 0.20 and 0.30 give 0.44), and the step ratios match (2.942 at both η = 0.20 and 0.30).
- **Same formula, simpler:** 1 − 2ε* = η(1 − 2η). This is algebra on the tested formula, not a new measurement.
- **Falls near 0.5:** every η also shows two down-steps near ε = 0.485 … 0.495 (ratios 0.652 and 0.488 at η = 0.20; the same pair at every η tested); not examined.

## Limits

MAJ3 only; η from 0.05 to 0.40 and ε from 0.40 to 0.495; the step is located by whole Φ, with no mechanism for why the boundary has this form. The "step" rule is a ratio above 1.5 between neighbouring grid points.

## Reproduce

`python org_frontier/studies/maj3_boundary_test/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
