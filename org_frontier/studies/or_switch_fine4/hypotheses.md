# Hypotheses: the OR4, OR5 and OR6 switch points to 0.0001, and whether the steps of 1/x keep shrinking (written before any new Φ was computed)

## What is being tested

`switch_point_fine` located the quiet-state switch of OR_n groups (S plus n parties, any one yes is enough, `dummy_party_noise.noisy_tpm((1,)*n, 1, x, 0)`) to 0.001:
the switch lies in (0.320, 0.321] for n = 4, (0.291, 0.292] for n = 5, (0.267, 0.268] for n = 6. `or2_switch_test` (post-hoc part) found n = 2 at 0.409062 and n = 3 at 0.357990 by bisection,
and that the steps of 1/x per added voter (0.3488 from 2 to 3, then 0.3220, 0.3094, 0.3067 using only 0.001-grid upper ends, so those three carry grid errors of roughly ±0.007 to ±0.012) shrink.
This study narrows n = 4, 5, 6 to 0.0001 and tests the shape of the steps. Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`). The switch is the first grid point at which the target state (S = 0, all parties 1) has larger Φ than the quiet state (all 0); for n = 4 the two-state call is checked against a full run at the bracketing points.

## What I already saw (disclosed)

All of the above (including the n = 2 and n = 3 bisections) and nothing else: I computed no Φ for n = 4, 5, 6 inside the intervals above.

## Grid

x = 0.3200, 0.3201, …, 0.3210 for n = 4; 0.2910, …, 0.2920 for n = 5; 0.2670, …, 0.2680 for n = 6 (11 points each; the two ends are known from `switch_point_fine`, so they are controls).
n = 4, 5, 6: quiet and target states at every point. n = 4 also every reachable state at the two points that bracket the switch.

## Predictions

- **H1 (OR4 box).** The first switched OR4 grid point is in [0.3203, 0.3207]. Predicted: yes. (Chance by uniform guessing about 45%.)
- **H2 (still a single step, n = 4, 5, 6).** For each n, at the last point before the switch the quiet Φ is above 0.1 and at the switch it is below 0. Predicted: 3 of 3.
- **H3 (steps keep shrinking).** With the first switched grid point s_n for n = 4, 5, 6 and the bisected s2 = 0.409062, s3 = 0.357990, the steps d_n = 1/s_(n+1) − 1/s_n satisfy d2 > d3 > d4 > d5 (that is, 2→3, 3→4, 4→5, 5→6). Predicted: strictly decreasing.
- **H4 (the last step).** d5 (5→6) is between 0.295 and 0.315. Predicted: inside.
- **H5 (two-state = full, n = 4).** At the two bracketing points the full-state run agrees with the two-state call on whether the quiet state is strongest. Predicted: agree at both.
- **H6 (no return).** At every grid point above an n's first switched point the target beats the quiet state, and at every point below it the quiet state is not beaten. Predicted: no exceptions for n = 4, 5, 6.
- **H7 (known ends).** The first point of each grid is not switched and the last is switched, for n = 4, 5, 6. Predicted: yes.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; each hypothesis supported or refuted (not tested if the premise is missing, e.g. no switch on the grid). Post-hoc findings after the run are labelled post-hoc and not scored.
