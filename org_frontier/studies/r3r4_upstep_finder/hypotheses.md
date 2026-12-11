# Hypotheses: an up-step-only finder for R3 and R4 at four more reading noises (written before any new Φ was computed)

## What is being tested

In `r3r4_formula_test` the formula ε* = 0.5 − η(1−2η)/(4−2η) for the step of R3 = weights (2,1,1) quota 2 and R4 = quota 3 held post-hoc at η = 0.05, 0.12 and 0.45, but my pre-registered bisection (geometric-mean crossing between ε* ± 0.01) was caught by the down-steps of the decay near ε = 0.5 at two of three. This study pre-registers a finder that cannot be caught that way, and uses it prospectively at four η not computed for R3 or R4 before: **η = 0.03, 0.07, 0.33, 0.49**. (The backlog said η = 0.35; η = 0.35 was one of the seven points the formula was fitted on, so I replaced it by 0.33. This replacement is the only change to the list.)

Predicted ε* from the formula (arithmetic, written before any Φ):
- η = 0.03: **0.4928426**
- η = 0.07: **0.4844041**
- η = 0.33: **0.4664072**
- η = 0.49: **0.4967550**

## Method (pre-registered): the up-step-only finder

1. **Grid:** whole Φ for R3 at ε = 0.4000, 0.4005, 0.4010, …, 0.4995 (200 points).
2. **Up-step:** a neighbouring grid pair (ε_i, ε_{i+1}) with Φ(ε_{i+1}) / Φ(ε_i) > 1.05 and Φ(ε_i) > 0. Only upward changes count; down-steps are ignored by construction.
3. **Bracket:** bisect each up-step pair to width ≤ 10⁻⁶ on the geometric mean of the pair's two grid values (as in `posthoc.py` of `maj3_other_rules`).
4. **Contains:** the formula's ε* lies in an up-step's bracket if bracket low − 2×10⁻⁶ ≤ ε* ≤ bracket high + 2×10⁻⁶.
5. **R4:** whole Φ for R4 is computed on every 10th grid point (20 points per η) and at the two ends of each bracket; compared with R3.

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `dummy_party_noise.noisy_tpm`.

## What I already saw (disclosed)

All R3/R4 numbers in `maj3_other_rules` and `r3r4_formula_test` (η = 0.05 … 0.45 only), including that η = 0.45 has an extra up-step at ε = 0.4896025 (ratio 1.205), and that the decay down-steps start at ε ≈ 0.4935 at every η. I computed no R3 or R4 Φ at η = 0.03, 0.07, 0.33 or 0.49.

## Predictions

- **H1.** η = 0.03: the formula's ε* lies in the bracket of one of the finder's up-steps. Predicted: yes.
- **H2.** η = 0.07: same. Predicted: yes.
- **H3.** η = 0.33: same. Predicted: yes.
- **H4.** η = 0.49: same. Predicted: yes (low confidence: ε* = 0.496755 lies in the region of the decay steps and the up-step may be too small to detect at ratio 1.05; if the finder sees none, H4 is refuted).
- **H5.** At η = 0.03, 0.07 and 0.33 the finder finds exactly one up-step. Predicted: yes (3 of 3).
- **H6.** R3 and R4 agree to 10⁻⁹ at every compared point. Predicted: yes.

## Control (stop as written if it fails)

The control gate passes, and the finder run on R3 at η = 0.25 finds an up-step whose bracket lies within 2×10⁻⁶ of the stored (0.4642856, 0.4642862) bracket of `r3r4_formula_test` (both ends within 2×10⁻⁶). If it fails the run stops and reports it; nothing else is scored. (The η = 0.25 result on uniqueness is recorded but not scored.)

## Scoring rules

Computed from `results/results.json` by `run.py --write`; each hypothesis SUPPORTED or REFUTED. Anything found after the scores is post-hoc and labelled.
