# Hypotheses: does the MAJ3 boundary ε* = 0.5 − 0.5·η + η² hold at η = 0.15, 0.25 and 0.30? (written before any new Φ was computed)

## What is being tested

`maj3_jump_location` found that the jump of whole Φ for MAJ3 (weights (1,1,1), quota 2, reading noise η, flip noise ε; `dummy_party_noise.noisy_tpm((1,1,1), 2, η, ε)`) is a crossing of a boundary in (η, ε), and located it to 10⁻⁷ at three places: ε* = 0.4411 (η = 0.19), 0.4400 (η = 0.20), 0.4391 (η = 0.21).
The closed form ε* = 0.5 − 0.5·η + η² was fitted to those three points (two fitted numbers, one check) and was never tested elsewhere. This study tests it prospectively. Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states.
The formula gives ε* = 0.4475 at η = 0.15, 0.4375 at η = 0.25 (its minimum) and 0.4400 at η = 0.30. It also says that at ε = 0.44 the boundary is crossed at η = 0.2 (seen) and again at η = 0.3 (never looked at: `maj3_jump_location` stopped at η = 0.30).

## What I already saw (disclosed)

The three bisections above and the whole `maj3_jump_location` grid (ε = 0.31, 0.34, 0.37, 0.40, 0.44, 0.48 at η = 0.10 … 0.30 in 0.01 steps: one jump only, at ε = 0.44, η = 0.19 → 0.20), plus the older `majority_eta_curve` values at ε = 0.44. At ε = 0.44 the grid already says Φ = 0.022776 at η = 0.15 (low side; consistent with the formula's 0.4475 > 0.44) and 0.064736 at η = 0.30 (high side). I computed nothing else.

## Method

For η in {0.15, 0.25, 0.30}: whole Φ at ε = 0.400, 0.405, … 0.480 (17 points); the step is the pair of neighbouring points where Φ changes by a factor of more than 1.5; then bisection in ε to 10⁻⁶ (as `maj3_jump_location/posthoc.py`: threshold = geometric mean of the two ends).
At ε = 0.44: whole Φ at η = 0.280, 0.285, … 0.340 (13 points); the first pair with a ratio below 1/1.5; bisection in η to 10⁻⁶.
At ε = 0.43: whole Φ at η = 0.10, 0.11, … 0.40 (31 points); count the neighbouring pairs with a ratio above 1.5 or below 1/1.5.

## Control (stop as written if it fails)

The control gate passes, and whole Φ at (η = 0.15, ε = 0.44) is 0.022776 and at (η = 0.20, ε = 0.44) is 0.073984, each within 10⁻⁶ of the stored `maj3_jump_location` values. If any of these fails the run stops and reports the failure; nothing else is scored.

## Predictions

- **H1 (η = 0.25).** The ε-step is within 0.0005 of 0.4375 (bisected midpoint in 0.4370 … 0.4380). Predicted: yes.
- **H2 (η = 0.15).** The ε-step is within 0.0005 of 0.4475. Predicted: yes.
- **H3 (η = 0.30).** The ε-step is within 0.0005 of 0.4400. Predicted: yes.
- **H4 (the formula is exact to 10⁻⁴).** At all three η the bisected midpoint differs from the formula by less than 0.0001. Predicted: yes (in-sample the fit was exact to 10⁻⁴ at three points).
- **H5 (one clean step each).** At each of the three η there is exactly one step on the ε grid, going up with ε, with a ratio between 2 and 4. Predicted: 3 of 3.
- **H6 (second crossing at ε = 0.44).** Whole Φ drops (ratio below 1/1.5) between neighbouring η points on the 0.280 … 0.340 grid, and the bisected drop is within 0.0001 of η = 0.3000. Predicted: yes.
- **H7 (no step below the minimum).** At ε = 0.43, no neighbouring pair on η = 0.10 … 0.40 has a ratio outside 1/1.5 … 1.5 (the formula's minimum 0.4375 is above 0.43). Predicted: 0 pairs.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; each hypothesis supported or refuted (not tested if the premise is missing, for example no step found on a grid). Post-hoc findings after the run are labelled post-hoc and not scored.
