# The one-fraction crossover prediction held on 1,173 new cases, ties included; the series version failed on 70

*2026-12-13 · study: `org_frontier/studies/crossover_forms/`*

A hub listens to a few voters and decides, and the voters copy the hub. Adding one voter can raise or lower the noise level at which the cheapest way to break the group up changes, and for some rules the effect flips at one noise level, the crossover. Last time one formula, which replaces one logarithm by a simple fraction, predicted the crossover for 10 new cases. This time we wrote down the tests first and ran it on 1,173 crossovers, including pairs where the two rules start out exactly tied.

## What we found

- **The formula was within 0.002 of the true crossover at all 1,173 cases**, which lie between noise 0.20 and 0.49. The largest miss was 0.00083, and the middle case was off by 0.000003. This covers 79 cases with rules that cannot be written as weighted votes, 951 pairs of unrelated rules, and 143 tied pairs.
- **There are fewer independent cases than 1,173.** Many pairs describe the same two functions, and the cases have 414 different crossover values.
- **The software agreed.** At 20 switch points PyPhi's weakest cut changed exactly where predicted (largest error 8e-15), and at 5 of 5 pairs the order of the two switch points reversed across the crossover.
- **Two of our predictions failed.** The simpler fraction was within 0.005 at 1,158 of 1,173 cases, not all of them. A test of the sign on a grid of noise levels passed at 548,496 of 548,498 points. The two misses are one grid point that lies between the true crossover (0.2599) and the predicted one (0.2607).
- **The series version missed at 70 cases, and our explanation was wrong.** We had expected a gap in the fraction right next to the crossover. That was true at 4 of the 70. At 26 a spurious root is cancelled by a spurious pole and the prediction lands on the spurious root, at 21 the fraction has no gap at all, and the other 19 vary. A different split of the same nine terms was within 0.002 at 69 of the 70.
- **The software's own answer matched the true weakest cut at 0 of 60 points,** higher by up to 0.025. We report this but did not study why.

## Why it matters

The noise level where adding a voter changes direction can now be computed from a rule's table for every kind of rule we could build with 4 or 5 voters, and the simple fraction is the one to use. Dropping each cancelled root of the series version would, by a check we ran after seeing the results, repair 24 of its 26 cancelled-root misses. We have not tested that on fresh cases.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/crossover_forms/FINDINGS.md).
