# Adding a fifth voter raises the switch point when one voter says no among yeses, and lowers it above a crossover

*2026-12-13 · study: `org_frontier/studies/fifth_voter_sign/`*

A hub listens to a few voters and decides, and the voters copy the hub. Last time we found that one voter who disagrees with the rest makes the switch point, the noise level at which the cheapest way to break the group up changes, depend on a single number. This time we asked when adding a fifth voter moves that switch point down, and when it moves it up. We wrote the predictions down first, then tested them on 19 decision rules and 20 noise levels that no earlier study used.

## What we found

- **The sign comes from one comparison.** Adding a voter lowers the switch point exactly when that single number is larger with five voters than with four. That held at all 366 comparisons we could make.
- **When the lone voter says no among yeses, a fifth voter first raises the switch point.** At small noise levels the number shrinks by a factor of 8 to 49 with each added voter, at all 16 cases tested.
- **Then it flips, once.** For the rule "two of four" against "two of five", the flip comes at noise 0.4239 when the hub starts at no and 0.3369 when it starts at yes. In all 20 cases we followed across noise levels, the sign changed at most once, from raises to lowers.
- **When the lone voter says yes among noes, a fifth voter always lowers it.** The measured ratios (1.56 and 1.53, 3.07 and 3.00) were near the small-noise predictions of 1.6 and 3.15.
- **Near the extreme noise level the sign follows a count, but the size does not.** The sign matched a simple count of voter patterns at 28 of 28 comparisons. Our prediction for the size was within 15% at only 26 of 38 rules, and at all 12 misses the measured value fell short of the prediction. That prediction is refuted.
- **The software confirmed the switch.** At all 12 switch points, PyPhi's weakest cut changed exactly where predicted (largest error 9e-15), and the order of the four-voter and five-voter switch points followed the sign at all 6 comparisons.
- **The two slips from last time are fixed.** The two-voter formula now matches at 1840 of 1840 settings, and the scan that reaches the top of the range matches at 344 of 344 families, 27 of them with switch points above 0.499.
- **The software's own answer did not match the true weakest cut at any of 36 points.** It was higher by 0.0009 to 0.154. We report this but did not study why.

## Why it matters

Whether a larger group is more fragile to one dissenter depends on which way the dissenter goes and on how noisy the voters are, so no single rule such as "more voters lowers the switch point" is safe. We tested four and five voters and equally reliable others; the next test is the size of the near-extreme-noise prediction.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/fifth_voter_sign/FINDINGS.md).
