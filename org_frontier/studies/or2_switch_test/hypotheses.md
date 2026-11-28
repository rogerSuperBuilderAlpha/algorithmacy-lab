# Hypotheses: a prospective test of the straight line in 1/x at n = 2 (and n = 1), written before any n < 3 Φ was computed

## What is being tested

`switch_point_fine` found the reading-noise level x at which the quiet state of an OR_n group (S plus n parties, any one yes is enough, no flip noise,
`dummy_party_noise.noisy_tpm((1,)*n, 1, x, 0)`) stops being the strongest state, to 0.001: 0.358 (n = 3), 0.321 (n = 4), 0.292 (n = 5), 0.268 (n = 6).
In its **post-hoc** part (not pre-registered) it found that a straight line 1/x = b + c·n fits all four intervals, with slope c between 0.3145 and 0.3150, and
that the line predicts the n = 2 switch at about 0.4022 to 0.4024 and the n = 7 switch at 0.2463 to 0.2464. This study tests the n = 2 prediction on data that did not exist
when the line was fitted, and the one-step extrapolation to n = 1 (one party; 2 nodes). I did not run n = 7 (hours per point).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`). Switch = first x on the 0.001 grid at which the quiet state (all nodes 0) is not a strongest state; the true switch then lies in (x − 0.001, x].

## What I already saw (disclosed)

The n = 3 … 6 results only. I computed no Φ for n = 1 or n = 2 at any reading noise before writing this file, in this study or any other that I recall.
The predicted values below come from the line fitted to n = 3 … 6: 1/x(2) = 1/x(3) + 0.3145…0.3150 gives x(2) in about (0.4022, 0.4024); the same line one more step gives 1/x(1) about 2.171 and x(1) about 0.4606, with a range of about 0.4600 to 0.4612.

## Grid

n = 2: x = 0.398, 0.399, …, 0.408 (11 points), every reachable state. n = 1: x = 0.455, 0.456, …, 0.467 (13 points), every reachable state.

## Predictions

- **H1 (the line, n = 2).** The first grid point at which the quiet state is not strongest for n = 2 is exactly **0.403** (the line puts the switch in (0.4022, 0.4024)). Predicted: 0.403. (A uniformly guessed point in 0.398 to 0.408 would hit by chance about 9% of the time.)
- **H2 (still a jump, n = 2).** The quiet state's Φ is above 0.1 at the last grid point before the switch and between −0.21 and −0.16 at the switch, with no intermediate value. (For n = 3 … 6 it fell to −0.184 … −0.198.) Predicted: yes.
- **H3 (gap n = 2 to 3).** The gap s2 − s3 (using the first grid points, s3 = 0.358) is in [0.040, 0.048]. Predicted: inside (the line gives about 0.044).
- **H4 (gaps keep shrinking).** s2 − s3 > s3 − s4 = 0.037. Predicted: true.
- **H5 (no return).** At every n = 2 grid point above the switch the quiet state is not strongest, and at every one below it it is. Same for n = 1. Predicted: no exceptions.
- **H6 (shortcut).** For n = 2 the two-state switch (quiet vs target S = 0, all parties 1) equals the full-state switch. Predicted: equal.
- **H7 (extrapolation, n = 1).** The first grid point for n = 1 lies in [0.459, 0.463] (the line gives about 0.4606). A one-party group may behave differently from the larger ones; if there is no switch on the grid, H7 is refuted. Predicted: inside.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; each hypothesis supported or refuted. If H1 is refuted the line in 1/x is refuted as a law for small n and I will say so. Post-hoc findings after the run are labelled post-hoc and not scored.
