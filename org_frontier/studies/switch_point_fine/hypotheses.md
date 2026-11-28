# Hypotheses: the quiet-state switch point to 0.001 (written before any new Φ was computed)

## What is being tested

`swap_switch_point` located the reading-noise level x at which the quiet state of an OR_n group stops being the strongest state to 0.005:
0.360 (n = 3), 0.325 (n = 4), 0.295 (n = 5), 0.270 (n = 6). So the switch lies in (0.355, 0.360], (0.320, 0.325], (0.290, 0.295] and (0.265, 0.270] respectively.
This study refines each to 0.001 and tests the post-hoc pattern found there (gaps 0.035, 0.030, 0.025 shrinking by 0.005). OR_n groups, reading noise x, no flip noise
(`dummy_party_noise.noisy_tpm((1,)*n, 1, x, 0)`), exact IIT 4.0 Φ (PyPhi pin `b78d0e342`). Switch = first x on the 0.001 grid at which the quiet state (all 0) is not a strongest state;
for n = 6 the two-state comparison quiet vs target (S = 0, all parties 1) is used, as in `swap_switch_point`, and n = 3 and 4 are also run with every reachable state.

## What I already saw (disclosed)

The previous study's results (every 0.005 grid point for n = 3 … 6; quiet Φ drops from +0.30 … +0.53 to about −0.18 within one step). I computed no Φ at any x between those grid points.
I have no model for where in a 0.005 step the switch falls: before the previous study the switch was only bracketed to 0.025, and the quiet state's Φ declines only slowly before the drop
(OR3 0.311846 at x = 0.350, 0.295737 at 0.355), so the boxes below are a hand-set guess toward the middle of each interval, not a calculation.

## Grid

New points only: OR3 x = 0.356, 0.357, 0.358, 0.359; OR4 0.321 … 0.324; OR5 0.291 … 0.294; OR6 0.266 … 0.269 (four new points each, 16 in all).
n = 3, 4, 5: every reachable state; n = 6: quiet and target only. The two known ends of each interval are taken from the previous study, not re-run.

## Predictions

- **H1 (boxes).** The 0.001 switch point lies in OR3 [0.357, 0.359], OR4 [0.322, 0.324], OR5 [0.292, 0.294], OR6 [0.267, 0.269]. Predicted: all four inside. (By chance alone about 13%.)
- **H2 (still a jump).** For every n the quiet-state Φ at the last grid point before the switch is above 0.1 and at the switch is below 0 (no intermediate values between). Predicted: 4 of 4.
- **H3 (gap pattern).** With fine switch points s3 > s4 > s5 > s6, the gaps g1 = s3 − s4, g2 = s4 − s5, g3 = s5 − s6 satisfy g1 − g2 and g2 − g3 both in [0.003, 0.007] (the earlier pattern was 0.005 each). Predicted: both inside.
- **H4 (order and shrinking gaps).** s3 > s4 > s5 > s6 and g1 > g2 > g3. Predicted: true.
- **H5 (no return).** At every new grid point above an n's switch the quiet state is not strongest, and at every one below it, it is (n = 3, 4, 5 full runs; n = 6 two-state). Predicted: no exceptions.
- **H6 (shortcut again).** For n = 3 and 4 the two-state switch point equals the full-state one. Predicted: equal.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; each hypothesis supported or refuted. Post-hoc findings after the run are labelled post-hoc and not scored.
