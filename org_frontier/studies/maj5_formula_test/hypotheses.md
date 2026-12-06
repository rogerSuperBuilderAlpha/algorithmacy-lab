# Hypotheses: does ε* = 0.5 − η(1−2η)/(n−1) predict the MAJ5 step at reading noise η = 0.15 and 0.30? (written before any new MAJ5 Φ was computed)

## What is being tested

`maj5_boundary_scan` found MAJ5 (weights (1,1,1,1,1), quota 3) whole Φ steps up in the flip noise ε at η = 0.25 inside (0.4687494, 0.4687502]. After seeing that bracket I noticed it fits ε* = 0.5 − η(1−2η)/(n−1) with n = 5 (0.46875), as MAJ3 does with n = 3 (0.4375). That was fitted after the fact from two points. This study tests it prospectively for MAJ5 at two reading noises never computed for MAJ5, η = 0.15 and η = 0.30.

Predictions written by hand now:
- η = 0.15: ε* = 0.5 − 0.15·0.70/4 = **0.47375**
- η = 0.30: ε* = 0.5 − 0.30·0.40/4 = **0.47000**

## Method (pre-registered; the method itself is the lesson of `r3r4_formula_test`)

For each η, an **up-step finder restricted to a window**: window = [ε* − 0.004, ε* + 0.004]. Compute whole Φ at both window ends (a at the low end, b at the high end). The finder requires b/a > 1.5 (an upward step inside the window); otherwise it reports "no up-step in the window" and every hypothesis for that η that needs a bracket is refuted. If it passes, bracket the crossing of the geometric mean √(a·b) by 8-point multi-section (8 equally spaced interior points per round, keep the sub-interval where whole Φ crosses the level), 4 rounds, final width 0.008/9⁴ ≈ 1.2×10⁻⁶. Because the window is narrow and the window ends must show a single upward change, a down-step of the decay near ε = 0.5 cannot be picked up (the decay steps start at ε ≈ 0.4935, outside both windows). "Contains" means bracket low − 2×10⁻⁶ ≤ ε* ≤ bracket high + 2×10⁻⁶.

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `dummy_party_noise.noisy_tpm`.

## What I already saw (disclosed)

All MAJ5 numbers from `maj5_boundary_scan` (η = 0.25 only: grid values 0.003276 at ε = 0.465 and 0.015210 at 0.470, bracket (0.4687494, 0.4687502]) and that its decay steps begin at ε ≈ 0.4935 (from the R3 scans). I computed no MAJ5 Φ at η = 0.15 or 0.30 before writing this.

## Predictions

- **H1.** At η = 0.15 the window ends show an up-step: b/a > 1.5. Predicted: yes.
- **H2.** At η = 0.30: b/a > 1.5. Predicted: yes.
- **H3.** At η = 0.15 the bracket contains 0.47375. Predicted: yes.
- **H4.** At η = 0.30 the bracket contains 0.47000. Predicted: yes.
- **H5.** At both η, b/a > 2. Predicted: yes (at η = 0.25 the 0.005-grid ratio was 4.64).

## Control (stop as written if it fails)

The control gate passes, and MAJ5 whole Φ at (η = 0.25, ε = 0.465) is 0.0032757 and at (η = 0.25, ε = 0.470) is 0.0152096, each within 10⁻⁶ of the `maj5_boundary_scan` values. If either fails the run stops and reports it; nothing else is scored.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; each hypothesis SUPPORTED or REFUTED (H3 and H4 count as refuted if H1 or H2 for that η fails). Anything found after the scores is post-hoc and labelled.
