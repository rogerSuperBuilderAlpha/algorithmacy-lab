# Seed 71 is not an outlier on the low-touchiness side, and the earlier calibration holds up

*Algorithmacy lab, experiment notes — December 13, 2026*

Last time we checked that seed 71's unusual link between touchiness and resting points is not just chance. Two follow-ups were left.
First, seed 71 also seemed to have fewer systems with no resting point at low touchiness: is any seed an outlier there?
Second, the earlier check grouped the systems once and kept those groups fixed while reshuffling. What if the grouping is redone inside every reshuffle?
We wrote the predictions down first and reused existing scores only.

## What we found

- **No outlier at low touchiness.** At touchiness 5.75 or below, the share of systems with no resting point is 0.217 in seed 71, 0.266 in seed 89 and 0.281 in seed 107.
  Seed 71 is the most extreme, 0.056 below the other two together (range −0.115 to +0.006). But in the calibration, where any seed could be the odd one,
  a gap this large came up in about 10% of random splits (p = 0.0986; 0.1053 when the touchiness mix is kept fixed). That is not below 0.05.
- **The earlier result holds when the grouping is redone.** Rebuilding the grouping inside each of 10,000 splits gives p = 0.0073, against 0.0074 before. Seed 71's difference is still not chance.
- **The low-touchiness answer is also unchanged** by rebuilding the grouping (p = 0.1008).

## Why it matters

Seed 71's difference is established across the whole touchiness range, and it does not depend on how the groups were fixed. On the low-touchiness side alone, no seed stands out beyond chance.
All eight checks came out as predicted.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_seed_outlier_lowf4_rebuilt_units/`](../../org_frontier/studies/ergodic_n4_seed_outlier_lowf4_rebuilt_units/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
