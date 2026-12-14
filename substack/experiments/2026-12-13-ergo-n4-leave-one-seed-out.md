# Take away one batch, and only one removal makes the odd one out disappear

*We left out each of our five batches of four-person setups in turn and repeated the check. Only removing batch 71 makes the difference go away. Removing any other batch leaves it.*

## The question

Earlier posts found that batch 71 stands apart from the other batches: among high-sensitivity setups, more of them never settle on a fixed state, and the link between sensitivity and having no fixed state is stronger. With five batches, the chance of a gap that large was about 1 in 770. But does that depend on batch 71 alone, or does some other batch help create it? We left out each batch in turn and reran the check on the remaining four. We wrote our predictions down first. This used only scores already saved.

## What we found

**Only removing batch 71 removes the outlier.**

- Without batch 71, the other four batches show no outlier. The chance of a gap like the largest one is about 1 in 3 (0.33) for the share, and 0.30 for the link.
- Without batch 89, 107, 131 or 137, batch 71 is still the outlier. For the share, the chance ranges from 0.0006 to 0.0029. For the link, it ranges from 0.0028 to 0.0168. In every one of these sets, batch 71 has the largest gap.
- Checking within sensitivity levels gives the same picture.

All eight predictions we wrote down were right.

## Why it matters

The odd-one-out result is carried by batch 71, not by a quirk of the other batches. The other four batches look like one group when batch 71 is gone.

## Limits

Five batches, one family of four-person setups. Each check on four batches is a small set. This shows which batch carries the difference, not why batch 71 differs.

*Study: [`org_frontier/studies/ergodic_n4_leave_one_seed_out/`](../../org_frontier/studies/ergodic_n4_leave_one_seed_out/). Numbers come from `results/analyze_output.txt` there.*
