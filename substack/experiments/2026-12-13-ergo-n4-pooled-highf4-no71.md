# The usual share is about 31%, and one batch sits at 40%

*We pooled the four ordinary batches of four-person setups to pin down the usual share of high-sensitivity setups that never settle on a fixed state. It is 0.31, and batch 71 is clearly above it.*

## The question

Earlier posts found that one batch of random setups (seed 71) has more high-sensitivity setups with no fixed state than the others. To say how far apart they are, we need the usual value. We pooled the four other batches (seeds 89, 107, 131 and 137) and put an interval around that value. We wrote our predictions down first. This used only scores already saved.

## What we found

**The usual share is 0.307 [0.290, 0.324]. Batch 71 is at 0.397 [0.347, 0.452].**

- Pooled, 897 of 2,922 high-sensitivity setups in the four ordinary batches have no fixed state.
- Batch 71 is 0.090 higher [0.038, 0.146]. Its interval does not overlap the pooled interval.
- The four ordinary batches agree with each other: their shares run from 0.281 to 0.317, and a test of whether they differ finds nothing (p = 0.48).

All eight predictions we wrote down were right.

## Why it matters

The difference is not just "batch 71 against a mix". The other batches form one steady group around 0.31, and batch 71 stands outside it. That gives a clear baseline for asking why batch 71 differs, which we still cannot answer.

## Limits

Five batches, one family of four-person setups. Batch 71's high-sensitivity group is 320 setups. This describes the share; it does not explain it.

*Study: [`org_frontier/studies/ergodic_n4_pooled_highf4_no71/`](../../org_frontier/studies/ergodic_n4_pooled_highf4_no71/). Numbers come from `results/analyze_output.txt` there.*
