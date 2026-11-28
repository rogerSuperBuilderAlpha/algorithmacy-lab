# Other three-party rules do show steps; (2,1,1) steps sit on ε* = 0.5 − η(1 − 2η)/(4 − 2η), and quota 1 and 3 give identical numbers

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `noisy_tpm(w, q, η, ε)`. Hypotheses committed first (`4c65878c329e351485d5487bf8db7099e6d4aa6d`).
Results: `results/results.json` (pre-registered), `results/posthoc.json` (post-hoc). Control gate and stored-value control passed (MAJ3 at η = 0.25: 0.025077 at ε = 0.43, 0.062869 at ε = 0.445).
Disclosure: I computed no Φ for R1 to R4 before the hypotheses. The `--quick` branch was changed after the full run (no result affected).

**Scores: H5, H6 supported; H1, H2, H3, H4 refuted (2 of 6 supported).**

- **H1 REFUTED.** R1 (quota 1) has a step at all three η, but only in the end region: ε = 0.485 → 0.490 at every η (0.007372 → 0.004796 at η = 0.25), plus 0.490 → 0.495 at η = 0.15.
- **H2 REFUTED.** R2 (quota 3): the same, to 10⁻¹⁶ (see post-hoc).
- **H3 REFUTED.** R3 (weights (2,1,1), quota 2): steps at ε = 0.47 → 0.475 (η = 0.15) or 0.46 → 0.465 (η = 0.25 and 0.30), and in the end region.
- **H4 REFUTED.** R4: the same as R3.
- **H5 SUPPORTED.** Whole Φ is lower at ε = 0.495 than at 0.400 for all four rules at η = 0.25 (R1/R2 0.071907 → 0.005460; R3/R4 0.025480 → 0.004940).
- **H6 SUPPORTED.** All 240 values are above 10⁻⁶.

Why H1 and H2 failed: my step definition covered the whole range up to ε = 0.495, which includes the decay of Φ towards 0 near ε = 0.5. `maj3_boundary_test` had already shown that decay for MAJ3 (two down-steps at 0.485 … 0.495), and I did not exclude it from the prediction. The failure is real under the pre-registered rule, and it came from my definition, not from a surprise in the physics.

## Post-hoc (after seeing results.json; not scored)

- **R1 and R2 are identical** at all 60 grid points (largest difference 3×10⁻¹⁶), and **R3 and R4 are identical** (1.6×10⁻¹⁶). Quota q and quota 4 − q on the same weights give the same whole Φ here.
- **Away from the end region R1 and R2 have no step** on ε = 0.400 … 0.480 at the three η.
- **R3 and R4 step, upward in ε, on a curve** found to 10⁻⁶ at η = 0.10, 0.15, … 0.40 (brackets include the value below in all 14 cases): ε* = 0.4789474, 0.4716216, 0.4666667, 0.4642857, 0.4647059, 0.4681818, 0.4750000; step ratios between 1.54 and 1.77 (MAJ3: 2.8 to 2.9).
- **A closed form that fits all seven:** ε* = 0.5 − η(1 − 2η)/(4 − 2η) (for MAJ3 the corresponding form was 0.5 − η(1 − 2η)/2). I read the denominators 3.8, 3.7, 3.6, 3.5, 3.4, 3.3, 3.2 off the seven values, so it is a pattern fitted with two numbers to seven points (five checks), not a prediction. Not symmetric under η ↔ 0.5 − η (unlike MAJ3): the minimum of ε* is near η = 0.25 but the values at 0.20 and 0.30 differ.

## Limits

Four rules, three η in the pre-registered part, ε = 0.400 … 0.495; step defined by a ratio above 1.5 between neighbouring grid points; no mechanism.

## Reproduce

`python org_frontier/studies/maj3_other_rules/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
