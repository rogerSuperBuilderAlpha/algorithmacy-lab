# Dropping the cancelled roots fixed 60 of 81 series misses and harmed none, but the fix was weaker than we had fitted

*2026-12-14 · study: `org_frontier/studies/crossover_cancel/`*

A hub listens to a few voters and decides, and the voters copy the hub. Adding a voter can raise or lower the noise level at which the cheapest way to break the group up changes, and for some pairs of rules the effect flips at one noise level, the crossover. Last time the series version of our prediction missed 70 of 1,173 crossovers, and in 26 of them a false answer was cancelled by a matching gap in the fraction. After seeing those results we found that dropping each cancelled answer repaired 24 of the 26. This time we wrote the rule and the tolerances down first and tested it on 2,515 crossovers of pairs nobody had used: pairs of rules with the same number of voters, and three-voter against five-voter pairs.

## What we found

- **The rule harmed nothing.** All 2,299 crossovers the plain series version got right (within 0.002) were still right.
- **It repaired 60 of the 81 cancelled-root misses within 0.002**, 70 within 0.004. We had written down "every one within 0.004" and "at least 80% within 0.002", so both predictions failed. The worst remaining error is 0.0125.
- **It works where the series is accurate.** At noise levels from 0.30 up, the plain version missed 53 of 1,508 crossovers and the repaired version 3. Below 0.30 it repaired only 10 of 30 cancelled-root misses: there the series is itself off by more than 0.002 even after the false answer is removed. 146 of the 216 plain misses are below noise 0.25.
- **Cancelled pairs are not as exact as we thought.** We predicted every cancelled pair would match to within 1e-5. 64 of 81 did; the others differ by up to 5.1e-5, and over all 91 such pairs by up to 7.8e-5, close to the 1e-4 cutoff the rule uses.
- **The fraction-based formula held again:** within 0.002 at 2,515 of 2,515 crossovers (largest error 0.00022). Its sign test passed at 1,292,436 of 1,292,438 grid points, which we counted as a failed prediction. The two misses are one pair of functions where the true difference is 2e-6.
- **The software agreed.** At 16 switch points PyPhi's weakest cut changed exactly where predicted (largest error 3e-15), and the order of the two switch points reversed across the crossover at 4 of 4 pairs. PyPhi's own answer matched the true weakest cut at 24 of 48 points, higher by up to 0.013. We did not study why.
- **A surprise:** 180 (pair, hub) cases are two different rules with exactly the same curve, so there is no crossover. We removed them and report them as a deviation from our plan.

## Why it matters

The cancelled-root fix is real, and above noise 0.30 it leaves 3 misses in 1,508, but it does not fix the series version below 0.25, where the fraction-based formula is the one to use. Next we will test a longer series with the same rule.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/crossover_cancel/FINDINGS.md).
