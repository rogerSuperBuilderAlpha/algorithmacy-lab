# We predicted where the score would flip sign, and it did

*In the last experiment we explained why our measure went below zero. An explanation is worth more if it predicts something new, so we used it to say exactly where the score would cross zero, then checked.*

## The question

Last time we found that, for a five-person majority with three readings misheard together, the
score's sign depends on two chances that each change in a straight line as more mistakes are shared.
Where the lines cross, the score should cross zero. From the earlier numbers, that point is
about 49% sharing at the higher noise level and about 35% at the lower one.

We picked new sharing levels just below and just above each point, some only one percentage point
away. We predicted the score would be above zero below the point and below zero above it.

## What we found

**Every prediction held.**

- At the higher noise level, 45% and 48% sharing give small positive scores (0.0003 and 0.0001).
  50% and 53% give negative ones (−0.0014 and −0.0054).
- At the lower noise level, 31% and 34% give positive scores. 36% and 39% give negative ones.
- The two chances fell exactly on the predicted straight lines at every point.

One honest note: the 50% point had already been computed in an earlier experiment. The other seven
points were new.

## Why it matters

A strange result, a score below zero, now has an explanation that predicted new results correctly.
That makes it far more likely that the explanation is right, and that the below-zero values come
from the way the measure is defined, not from a bug.

## Limits

One kind of group, two noise levels, eight new settings.

*Study: [`org_frontier/studies/zero_crossing_prediction/`](../../org_frontier/studies/zero_crossing_prediction/). Every number above comes from `results/run_output.txt` there.*
