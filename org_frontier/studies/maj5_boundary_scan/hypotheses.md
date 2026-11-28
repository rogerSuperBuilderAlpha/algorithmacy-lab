# Hypotheses: does five-party majority (MAJ5) have the same kind of whole-Φ step in the flip noise ε? (written before any MAJ5 Φ was computed)

## What is being tested

For MAJ3 (weights (1,1,1), quota 2) whole Φ steps up as the flip noise ε rises, on ε* = 0.5 − 0.5η + η² (`maj3_boundary_test`: 7 of 7 predictions held). Other three-party rules have steps on other curves (`maj3_other_rules`, `r3r4_formula_test`). Is there such a step for the five-party majority MAJ5 = weights (1,1,1,1,1), quota 3, and where? MAJ5 whole Φ costs about 130 s per point under load (`votes_scratch`, measured earlier), so this is a one-η scan: η = 0.25, ε = 0.400, 0.405, …, 0.495 (20 points), then the first step in ε ∈ [0.400, 0.480] is bisected to a bracket of 10⁻⁶ by 8-point multi-section. Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `dummy_party_noise.noisy_tpm`.

A **step** is a pair of neighbouring grid points where whole Φ changes by a factor above 1.5 in either direction, or goes from at most 10⁻⁹ to at least 10⁻⁶ (the `maj3_other_rules` definition). Only steps with both points inside ε ∈ [0.400, 0.480] are scored (the decay towards ε = 0.5 is excluded in advance, since `maj3_other_rules` showed it for every rule).

## What I already saw (disclosed)

All MAJ3 and other-rule numbers from the earlier studies, and that OR4/OR5/OR6 switch in reading noise rather than flip noise (`or_switch_fine4`, `or6_bisect`). I computed no MAJ5 whole Φ for these parameters. I timed MAJ5 once (about 133 s for one point) and discarded the value.

## Predictions

- **H1.** MAJ5 whole Φ at η = 0.25 has at least one step in ε ∈ [0.400, 0.480]. Predicted: yes.
- **H2.** It has exactly one. Predicted: yes (1).
- **H3.** That step goes up as ε rises. Predicted: yes.
- **H4.** The bisected bracket of the first step is not on MAJ3's curve: |ε* − 0.4375| > 0.001, where 0.4375 is the MAJ3 value at η = 0.25. Predicted: yes.
- **H5.** The step lies above MAJ3's: ε* ∈ (0.4375, 0.480]. Predicted: yes. (A guess, low confidence: I have no mechanism for the direction.)
- **H6.** Whole Φ at ε = 0.495 is below whole Φ at ε = 0.400. Predicted: yes.
- **H7.** Whole Φ is above 10⁻⁶ at all 20 grid points. Predicted: yes.

## Control (stop as written if it fails)

The control gate passes, and MAJ3 whole Φ at (η = 0.25, ε = 0.43) is 0.025077 and at (η = 0.25, ε = 0.445) is 0.062869, each within 10⁻⁶ of the `maj3_boundary_test` values. If it fails the run stops and reports it; nothing else is scored.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; each hypothesis SUPPORTED or REFUTED. If there is no step (H1 refuted), H2 to H5 are scored NOT TESTED and counted as refuted-by-H1 only in the narrative, not in the count of tests. Anything found after the scores is post-hoc and labelled.
