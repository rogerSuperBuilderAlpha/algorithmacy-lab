# Hypotheses: does the MAJ3 boundary step show up for other three-party rules? (written before any new Φ was computed)

## What is being tested

`maj3_boundary_test` showed that the whole-Φ step of MAJ3 (weights (1,1,1), quota 2, `dummy_party_noise.noisy_tpm`) sits exactly on ε* = 0.5 − 0.5·η + η² (tested at 8 values of η). Does any other three-party rule have a step in whole Φ as the flip noise ε runs from 0.400 to 0.495, at reading noise η = 0.15, 0.25 and 0.30? Rules: R1 = weights (1,1,1) quota 1 (any one yes is enough); R2 = weights (1,1,1) quota 3 (all three needed); R3 = weights (2,1,1) quota 2; R4 = weights (2,1,1) quota 3. Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states.

A **step** is a pair of neighbouring ε grid points (0.005 apart, 0.400 … 0.495) where whole Φ changes by a factor above 1.5 in either direction, or goes from at most 10⁻⁹ to at least 10⁻⁶ (or the reverse).

## What I already saw (disclosed)

Everything in `maj3_jump_location` and `maj3_boundary_test` (MAJ3 only). I computed no Φ for R1 to R4 before writing this. I know from `majority_eta_curve` that a rule with quota 2 on weights (1,1,1) behaves as above; nothing else.

## Predictions

- **H1.** R1 (quota 1) has no step at any of the three η. Predicted: 0 steps of 3.
- **H2.** R2 (quota 3) has no step at any of the three η. Predicted: 0 of 3.
- **H3.** R3 (weights (2,1,1), quota 2) has no step at any of the three η. Predicted: 0 of 3.
- **H4.** R4 (weights (2,1,1), quota 3) has no step at any of the three η. Predicted: 0 of 3. (H1 to H4 together say the boundary is particular to the symmetric quota-2 majority.)
- **H5.** For each rule at η = 0.25, whole Φ at ε = 0.495 is below whole Φ at ε = 0.400. Predicted: 4 of 4.
- **H6.** Whole Φ is above 10⁻⁶ at every one of the 240 grid points (4 rules × 3 η × 20 ε). Predicted: yes.

## Control (stop as written if it fails)

The control gate passes, and MAJ3 whole Φ at (η = 0.25, ε = 0.43) is 0.025077 and at (η = 0.25, ε = 0.445) is 0.062869, each within 10⁻⁶ of the `maj3_boundary_test` values. If any fails the run stops and reports it; nothing else is scored.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; each hypothesis supported or refuted. Any step found is bisected post-hoc (labelled) and compared with the MAJ3 formula; not scored.
