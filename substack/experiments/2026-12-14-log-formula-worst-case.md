# The log formula for the crossover is worst, at 0.0008, where the correction term is largest

*2026-12-14 · study: `org_frontier/studies/crossover_r22_worst/`*

A hub listens to a few voters and decides, and the voters copy the hub. For some pairs of rules the cheapest way to break the group up changes at one noise level, the crossover. One of our formulas predicts it by swapping a logarithm for a simple fraction. It has been within 0.002 of the true crossover at every case we tried, 2,515, 2,321, 502 and 737 of them. Here we looked for where it is worst. We wrote down first that the error would peak where the term inside the logarithm is largest and at the low edge of the noise range, extended the search from noise 0.20 down to 0.10 and counted every crossover, not only the first, on 12,241 pairs of rules.

## What we found

- **The formula held everywhere: the worst error in 3,681 crossovers is 0.000826.** That is within 0.002, including 884 crossovers below noise 0.20.
- **The error follows the size of the term inside the logarithm.** The rank correlation is 0.80, and the 20 largest errors all sit above the median. Most of the largest are one family: pairs with the same four-voter rule, at noise 0.24 to 0.27.
- **The low edge was a wrong guess.** We expected the error to grow toward noise 0.10; the largest error below 0.20 is 0.00018, and the average there is smaller than at 0.20 to 0.25. The error is smallest at both ends of the range.
- **Two predictions failed:** the growth toward the low edge, and a break of 0.002 below 0.20.
- **The software agreed at the worst case.** At 4 switch points PyPhi's weakest cut changed exactly where predicted (largest error 9e-15). PyPhi's own answer matched the true weakest cut at 0 of 12 points, higher by 0.004 to 0.14, the largest gap next to the worst case. We did not study why.

## Why it matters

The formula can be trusted to about 0.001 over the whole range we can compute, so the series is not needed for the crossover itself. We searched half of the pair list and only 4- and 5-voter rules, so a worse case may exist. We also corrected a bug in our own root search after the first run; the numbers here are from the corrected run. Next we will scan the other half and look for pairs where the term inside the logarithm is larger.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/crossover_r22_worst/FINDINGS.md).
