# We already have enough data to settle the masking question, and seed 89 looks like luck

*Algorithmacy lab, experiment notes — December 13, 2026*

Two loose ends were left from the last rounds. First: does holding "touchiness" (how sensitive each part is to its inputs) fixed reveal a
hidden link between togetherness (Φ) and single resting points? Fresh batches gave small positive answers that were never clearly above zero.
Second: one batch, seed 89, showed a weaker link between togetherness and loops than the others. This round uses no new calculations of Φ. It
only re-reads the four batches we already have (5,780 systems).

## How much data is enough?

Put all four batches together and the masking effect is +0.041, with a range from +0.021 to +0.060, clearly above zero. Working out how many
systems are needed for an 80% chance of detecting it, the answer is about 2,600 systems in the analysis set at that size, or about 1,900 at the
earlier +0.047. We have 5,471. So the earlier "can't tell" results came from small batches, not from the effect disappearing.

## Why was seed 89 lower?

We tested five explanations. The mix of touchiness levels does not explain it: reweighting to a common mix leaves the gap. The spread of
togetherness and of loop counts is the same in every batch. The share of systems that are "triadic" is nearly the same. Splitting loops into
length 2 and length 3 or more gives no clean answer, though most of the gap sits in the longer loops. Finally, a shuffle test that randomly
relabels which batch each system came from finds a gap this large in about 7% of shuffles. That is above the usual 5% line, so seed 89 is
consistent with ordinary sampling luck, though only just.

## Combined estimate

Combining the four batches by precision gives +0.059 for the link between togetherness and loops after holding touchiness fixed, with a range
from +0.029 to +0.089, and no sign that the batches disagree.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_power_seed89/`](../../org_frontier/studies/ergodic_n4_power_seed89/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
