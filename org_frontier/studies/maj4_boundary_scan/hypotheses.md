# Hypotheses: where is the whole-Φ step of four-party majority (MAJ4, quota 3), and does it sit between MAJ3's and MAJ5's? (written before any MAJ4 Φ was computed)

## What is being tested

Known MAJ steps in the flip noise ε (η = reading noise): MAJ3 (weights (1,1,1), quota 2) ε* = 0.5 − η(1−2η)/2, i.e. 0.4375 at η = 0.25 and 0.44 at η = 0.30; MAJ5 (quota 3) ε* ∈ (0.4687494, 0.4687502] at η = 0.25 (`maj5_boundary_scan`) and ε* ∈ (0.4662500, 0.4662512] at η = 0.30 (`maj5_formula_test`, whose prospective formula ε* = 0.5 − η(1−2η)/(n−1) was refuted at η = 0.30). So there is no formula that predicts MAJ5. Question: for MAJ4 with weights (1,1,1,1) and quota 3 (three of four, a strict majority) is there an up-step, and does ε* fall between the MAJ3 and MAJ5 values at each η? Also a check of the bit-flip duality (`dual_quota_symmetry`) for the four-party majority: quota 2 is the dual of quota 3 (W = 4, q′ = 4 − 3 + 1 = 2).

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `dummy_party_noise.noisy_tpm`. MAJ4 costs about 8 s per point.

## Method (pre-registered; the up-step-only finder of `r3r4_upstep_finder`)

For η = 0.25 and η = 0.30: whole Φ for quota 3 on ε = 0.4000, 0.4025, …, 0.4975 (40 points). An **up-step** is a neighbouring pair with Φ(next)/Φ(prev) > 1.05 and Φ(prev) > 0; only up-steps are looked for. Each up-step is bisected to width ≤ 10⁻⁶ on the geometric mean of its pair. Only up-steps with both grid points in ε ≤ 0.480 are scored. At η = 0.25 whole Φ for quota 2 is computed on the same 40 points and at the ends of each bracket.

## What I already saw (disclosed)

All MAJ3, MAJ5, R3/R4 numbers in earlier studies, including that other rules have second up-steps near ε ≈ 0.4765 to 0.4976. I computed no MAJ4 Φ at these parameters, and I timed MAJ4-type Φ once (7.7 s) and discarded the value.

## Predictions

- **H1.** Quota 3 has at least one up-step with ε ≤ 0.480 at both η. Predicted: yes (2 of 2).
- **H2.** Exactly one up-step with ε ≤ 0.480 at each η. Predicted: yes (2 of 2), low confidence (second up-steps appear in other rules near 0.4765 to 0.4976).
- **H3.** At η = 0.25 the first up-step bracket lies strictly between MAJ3's 0.4375 and MAJ5's 0.46875: 0.4375 < ε* < 0.46875. Predicted: yes.
- **H4.** At η = 0.30 the first up-step bracket lies strictly between MAJ3's 0.44 and MAJ5's 0.46625. Predicted: yes.
- **H5.** Whole Φ for quota 2 equals quota 3 (to 10⁻⁹) at every compared point (40 grid points plus bracket ends at η = 0.25). Predicted: yes.
- **H6.** Whole Φ at ε = 0.4975 is below whole Φ at ε = 0.4000 at both η. Predicted: yes.

## Control (stop as written if it fails)

The control gate passes, and MAJ3 whole Φ at (η = 0.25, ε = 0.43) is 0.025077 within 10⁻⁶ of the stored value. If it fails the run stops and reports it; nothing else is scored.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; each hypothesis SUPPORTED or REFUTED (H3 and H4 are refuted if H1 fails for that η). Anything found after the scores is post-hoc and labelled.
