# The (n−1) step formula fails for five-party majority: at η = 0.30 the step is at 0.466250, not 0.47, and at η = 0.15 it is at 0.481827, not 0.47375

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `noisy_tpm`. Hypotheses and method committed first (`2a88246ea116875c68fdf5ee83b72fc77fdf06da`).
Results: `results/results.json` (pre-registered), `results/posthoc.json` (post-hoc). Control passed: MAJ5 at η = 0.25 gives 0.0032757 at ε = 0.465 and 0.0152096 at ε = 0.470 (each within 10⁻⁶ of the stored values).
Disclosure: I computed no MAJ5 Φ at η = 0.15 or 0.30 before the hypotheses.

**Scores: H2 supported; H1, H3, H4, H5 refuted (1 of 5 supported).**

| η | predicted ε* | window ends (a, b), ratio | scored outcome |
|---|---|---|---|
| 0.15 | 0.47375 | 0.002027, 0.001910; 0.942 | no up-step in the window |
| 0.30 | 0.47000 | 0.003273, 0.011998; 3.666 | up-step in the window, bracket (0.4662500, 0.4662512] |

- **H1 REFUTED.** At η = 0.15 whole Φ declines slowly across the window (0.002027 → 0.001910): there is no up-step there.
- **H2 SUPPORTED.** At η = 0.30 the window ends show an up-step (ratio 3.666).
- **H3 REFUTED.** No bracket at η = 0.15 (follows from H1).
- **H4 REFUTED.** At η = 0.30 the bracket is (0.4662500, 0.4662512], 0.00375 below the predicted 0.47000.
- **H5 REFUTED.** The ratio is above 2 at η = 0.30 but not at η = 0.15.

So the (n−1) divisor fitted two points (MAJ3 and MAJ5 at η = 0.25) and fails when tested ahead of time.

## Post-hoc (after results.json; not scored)

- **Where the η = 0.15 step is.** A 20-point scan over ε = 0.400 … 0.495 (step 0.005) shows whole Φ declining from 0.0027688 (ε = 0.400) to 0.0018761 (ε = 0.480), then 0.0074518 at ε = 0.485 (ratio 3.972), then 0.0047783 (0.490) and 0.0022924 (0.495). The up-step bracket is (0.4818267, 0.4818275]: 0.0081 above the predicted 0.47375 and outside the pre-registered window. The window was narrow and centred on a wrong value; the step was not hidden by the method.
- **Implied divisors.** D = η(1−2η)/(0.5−ε) for the three MAJ5 steps: 5.778 (η = 0.15), 4.000 (η = 0.25), 3.556 (η = 0.30). The formula needed 4 at every η. D is not constant across η for MAJ5, so there is no (n−1) style divisor. No formula claimed.
- **First post-hoc version.** The first version of `posthoc.py` only looked at ε ≤ 0.480 and found no up-step; the range was wrong, not the data. The disclosed rerun is what `results/posthoc.json` holds.

## Limits

Only MAJ5, only η = 0.15 and 0.30 (plus the known 0.25), window width 0.008, no scan at η = 0.30 beyond the window (a second up-step there is untested); no mechanism for the step position.

## Reproduce

`python org_frontier/studies/maj5_formula_test/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
