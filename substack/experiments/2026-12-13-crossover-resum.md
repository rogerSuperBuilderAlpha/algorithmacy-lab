# Where a fifth voter flips the switch point can now be predicted from a table, even far from the extreme noise level

*2026-12-13 · study: `org_frontier/studies/crossover_resum/`*

A hub listens to a few voters and decides, and the voters copy the hub. Adding one more voter can raise or lower the noise level at which the cheapest way to break the group up changes. For some rules the effect flips sign at a particular noise level, the crossover. Last time we could predict the crossover only when it was close to the extreme noise level; below noise 0.40, our formula missed by more than 0.005 for 11 of 31 crossovers. This time we wrote down fixes first and tested them on 9 new decision rules and 38 new pairs of rules, none of them used before.

## What we found

- **The crossover is predicted to within 0.002 at all 10 new cases**, which lie between noise 0.20 and 0.41. The best fix keeps every exact part of the calculation and replaces only one logarithm by a simple fraction that is accurate when its argument is not small. The largest miss was 0.00015.
- **A second fix gives the same answer from the series.** Extending last time's series to nine terms and writing it as a ratio of two polynomials was also within 0.002 everywhere (largest miss 0.00065). Stopping at seven terms was not enough: it missed by more than 0.005 at 6 of the 10 cases, and found no crossover at 3 of them.
- **The direction is right everywhere we looked.** On a grid of noise levels from 0.275 to 0.455, both fixes gave the correct direction at all 362 comparisons.
- **The software confirmed it.** At 20 switch points, PyPhi's weakest cut changed exactly where predicted (largest error 4e-15). For the 5 pairs of rules we checked, the order of the four-voter and five-voter switch points reversed just across the predicted crossover. We had planned to check crossovers above 0.30 with five-voter rules, but there were none among the new ones, so we used the lower ones and two three-voter pairs above 0.30. We wrote that change down before running the software.
- **One more term makes the near-extreme prediction sharper.** Write the gap from the extreme as 1 minus twice the noise. The earlier prediction was off by at most 80 times the square of the gap, and the new one by at most 260 times its cube, at all 1268 settings. On the 9 new rules the largest values were 10 and 18, so the limits had a wide margin. The new prediction was within 0.24% at worst, and the error of the earlier one matched the new third term to within 3% at the closest noise level.
- **The software's own answer matched the true weakest cut at only 4 of 60 points.** It was higher by up to 0.068. We report this but did not study why.

## Why it matters

The noise level at which adding a voter changes direction can be computed from a rule's table of yes and no answers, without running the software and without needing the noise to be extreme. Only 10 new crossovers existed among the rules we could build, and none had a tie, so the next test is more and harder rules.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/crossover_resum/FINDINGS.md).
