# Hypotheses: the OR6 switch to 10⁻⁶ (written before any new Φ was computed)

## What is being tested

`or_switch_fine4` found that the quiet-state switch of OR_n groups (S plus n parties, any one yes is enough, `dummy_party_noise.noisy_tpm((1,)*n, 1, x, 0)`) is at 0.3208297 … 0.3208305 for n = 4 and 0.2916477 … 0.2916484 for n = 5, and, only on a 0.0001 grid, in (0.2679, 0.2680] for n = 6 (quiet Φ 0.508189 at 0.2679, −0.184697 at 0.2680). This study bisects OR6 to 10⁻⁶ or better. Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`).
The switch is where the quiet state (all 0) stops having at least the target state's Φ (target = S 0, all six parties 1; target Φ is about 0.00046 across this cell). Because quiet Φ jumps from about 0.5 to about −0.18, only the quiet state is needed in the bisection: "before the switch" = quiet Φ above 0.1, "after" = below 0. Parallel sectioning: three rounds of 7 interior points each (the bracket is cut in 8 parts per round, so the final width is 10⁻⁴ / 8³ ≈ 2×10⁻⁷).

## What I already saw (disclosed)

The grid values of `or_switch_fine4` (OR6 at 0.2670 … 0.2680 in steps of 0.0001: first switched point 0.2680, quiet Φ 0.508189 at 0.2679), the bisected switches for n = 2, 3, 4, 5 (0.4090622, 0.357990, 0.3208300, 0.2916480) and the steps of 1/x they give: 0.348758 (2→3), 0.323537 (3→4), 0.311875 (4→5), ratios 0.928 and 0.964. I computed no OR6 Φ inside (0.2679, 0.2680) and no OR7. Several predictions below are therefore partly implied by the grid bracket; they are marked.

## Predictions

- **H1 (where in the cell).** The OR6 switch is in the upper half of the cell, (0.26795, 0.2680]. Predicted: yes. (For n = 4 and n = 5 the switch sat at 30% and 48% of its 0.0001 cell, measured from the lower end; the trend suggests the next one is higher. Chance by uniform guessing: 50%.)
- **H2 (one clean collapse).** Quiet Φ is above 0.1 at every probed point below the switch and below 0 at every probed point above it, with no probed point in between (no second step). Predicted: yes.
- **H3 (the same collapse size).** Quiet Φ at the last probed point below the switch is within 0.003 of 0.508189 (the value at 0.2679) and at the first probed point above the switch within 0.003 of −0.184697 (the value at 0.2680). Predicted: yes.
- **H4 (the 5→6 step; implied by the grid bracket).** With the bisected s6 and s5 = 0.2916480, d5 = 1/s6 − 1/s5 is between 0.3025 and 0.3040. Predicted: yes.
- **H5 (the ratio of steps keeps rising; implied by the grid bracket).** d5/d4 (d4 = 0.311875) is above d4/d3 = 0.964 and below 1. Predicted: yes.
- **H6 (the ratio rises by less than last time).** d5/d4 − d4/d3 is smaller than d4/d3 − d3/d2 = 0.036. Predicted: yes (implied by H4 given d4/d3 = 0.964: d5/d4 ≤ 0.9746).
- **H7 (resolution).** The final bracket is narrower than 10⁻⁶. Predicted: yes.

## Control (stop as written if it fails)

The control gate passes, and quiet Φ for OR6 at x = 0.2679 is 0.508189 and at x = 0.2680 is −0.184697, each within 10⁻⁶ of the stored `or_switch_fine4` values. If any of these fails the run stops and reports the failure; nothing else is scored.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; each hypothesis supported or refuted (not tested if the premise is missing). Post-hoc findings after the run are labelled post-hoc and not scored.
