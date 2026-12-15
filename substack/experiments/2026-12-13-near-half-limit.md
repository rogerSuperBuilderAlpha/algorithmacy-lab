# One more term fixes the near-extreme-noise prediction, but the crossover formula only works close to the extreme

*2026-12-13 · study: `org_frontier/studies/near_half_limit/`*

A hub listens to a few voters and decides, and the voters copy the hub. When the voters' readings are almost pure noise, the number that sets the switch point, the noise level at which the cheapest way to break the group up changes, is nearly proportional to how far the noise is from its extreme. Last time that prediction was right about the direction, but its size was off by up to 30% for 12 of 38 rules. This time we wrote down the next term of the prediction first, then tested it on 29 decision rules and 4 noise levels that no earlier study used.

## What we found

- **One more term fixes the size.** With the new term, the prediction is within 5% of the exact number at all 750 settings tested, and within 1.9% at the worst. The old prediction was off by up to 19.7% at the same settings.
- **A part of the new term was needed.** It depends on how often the hub itself says yes or no. Without it, the prediction is off by up to 7.5% when the hub starts at no, and 22 settings fall outside the 5% band.
- **It decides the cases the old rule could not.** For 452 comparisons between a four-voter and a five-voter version of a rule, the new prediction gave the right direction every time, including all 140 where the old rule had a tie.
- **The switch point is predicted too.** It is within 0.002 of the exact switch point at all 750 settings (worst case 0.0002), against 0.004 for the old prediction. The software's weakest cut changed exactly at the predicted noise level at all 6 settings checked (largest error 4e-15).
- **A size bound we guessed was wrong in 28 places.** We predicted the error would be no bigger than the square of the correction itself. That held at 970 of 998 settings. The 28 misses are exactly the settings where the correction is small, below 1, so the bound shrinks while the error does not.
- **Our two formulas for the crossover were wrong too.** The crossover is the noise level at which a fifth voter stops raising the switch point and starts lowering it. The simple formula landed within 0.06 of the exact value at 26 of 42 cases, and the longer one within 0.005 at 31 of 42. Both work when the crossover is close to the extreme (it was right at all 11 cases above 0.40) and fail further out, where the longer one was off by as much as 0.045.
- **The software's own answer did not match the true weakest cut at any of 18 points.** It was higher by 0.0005 to 0.004. We report this but did not study why.

## Why it matters

Close to the extreme noise level, the switch point and the direction a fifth voter moves it can now be read from the rule's table of yes and no answers, without running the software. Further from the extreme, below noise 0.40, the crossover still needs the exact calculation. We tested rules with up to five voters and equally reliable others; the next test is a better formula for the crossover.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/near_half_limit/FINDINGS.md).
