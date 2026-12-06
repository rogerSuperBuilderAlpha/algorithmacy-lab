# The OR6 switch is at x = 0.2679965 to 0.2679967; the steps of 1/x per added voter are 0.3488, 0.3235, 0.3119, 0.3026

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), OR6 = S plus six parties, any one yes is enough, reading noise x (`noisy_tpm((1,)*6, 1, x, 0)`). Hypotheses committed first (`6f6a2e80e5712dfcb0e8c03fde0b835a3c07f997`).
Results: `results/results.json`. Control gate and stored-value control passed (quiet Φ 0.508189055 at 0.2679 and −0.184696508 at 0.2680).
Disclosure: before the hypotheses I had seen the `or_switch_fine4` grid (OR6 bracket (0.2679, 0.2680]) and the n = 2 … 5 bisections; H4 to H6 are partly implied by that bracket. I ran `--quick` once before the full run (OR5 only).

**Scores: all seven hypotheses supported (7 of 7).**

- **H1 SUPPORTED.** The switch is between 0.267996484 and 0.267996680, at 97% of the way up its 0.0001 cell (box: upper half).
- **H2 SUPPORTED.** All 21 probed points are either above 0.1 (before) or below 0 (after), one transition in each round; no point in between.
- **H3 SUPPORTED.** Quiet Φ at the last point before the switch is 0.507612 (the value at 0.2679 was 0.508189), at the first point after it −0.184702 (at 0.2680: −0.184697).
- **H4 SUPPORTED (implied by the bracket).** d5 = 1/s6 − 1/s5 = 0.302599 (box 0.3025 to 0.3040), using s5 = 0.2916480.
- **H5 SUPPORTED (implied).** d5/d4 = 0.970256, above d4/d3 = 0.964 and below 1.
- **H6 SUPPORTED (implied).** d5/d4 − d4/d3 = 0.0063, smaller than the previous rise of 0.036.
- **H7 SUPPORTED.** The final bracket is 1.95×10⁻⁷ wide.

## Post-hoc (after seeing results.json; not scored)

- **Steps of 1/x:** 0.348758 (2→3), 0.323537 (3→4), 0.311875 (4→5), 0.302599 (5→6). Differences between steps: −0.02522, −0.01166, −0.00928. The ratios of successive steps: 0.928, 0.964, 0.970 (rising, with the rise itself shrinking from 0.036 to 0.006). I did not fit a law.
- **Switch sequence (n = 2 … 6):** 0.4090622, 0.357990, 0.3208300, 0.2916480, 0.2679966 (bisected values).

## Limits

OR6 only, quiet state only in the bisection (target Φ about 0.00046, never near the quiet values here); the switch is where quiet Φ collapses, taken as quiet Φ above 0.1 versus below 0. No OR7. No mechanism.

## Reproduce

`python org_frontier/studies/or6_bisect/run.py --quick`, then `run.py --write`.
