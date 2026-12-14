# Rebuilding the comparison groups does not change which batch is the odd one out

*We repeated the leave-one-batch-out check, this time rebuilding the analysis groups for each set of four batches. Again, only removing batch 71 makes the outlier disappear.*

## The question

In our last check we left out each of five batches of four-person setups in turn. Only removing batch 71 made the outlier go away. That check kept the analysis groups fixed as they were with all five batches. Here we rebuild those groups from scratch for each set of four batches, to see whether that choice mattered. We wrote our predictions down first. This used only scores already saved.

## What we found

**The answer is the same, though two of our predictions about the exact p values were wrong.**

- Without batch 71, the other four batches show no outlier: p = 0.42 for the share of high-sensitivity setups with no fixed state, and p = 0.35 for the link between sensitivity and having no fixed state.
- Without batch 89, 107, 131 or 137, batch 71 is still the outlier on both measures, with p between 0.0012 and 0.0067 for the share and between 0.0026 and 0.0220 for the link. Batch 71 has the largest gap in every one of these sets.
- We predicted that each rebuilt p value would be within 0.05 of the fixed-group value. That failed for the set without batch 71: the share p moved from 0.33 to 0.42, and the link p from 0.30 to 0.35. Both stay far above 0.05, so the conclusion does not change.

Six of the eight predictions we wrote down were right.

## Why it matters

The result that batch 71 alone carries the outlier does not depend on keeping the analysis groups fixed.

## Limits

Five batches, one family of four-person setups. When batch 89 is left out, batch 71's rebuilt group is small (511 setups). This shows which batch carries the difference, not why batch 71 differs.

*Study: [`org_frontier/studies/ergodic_n4_leave_one_seed_out_rebuilt/`](../../org_frontier/studies/ergodic_n4_leave_one_seed_out_rebuilt/). Numbers come from `results/analyze_output.txt` there.*
