# Hubs that need only some of their people

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/threshold_below_m/`.*

Every formula in this series so far is for a hub that needs all of its people to say yes before it fires. What about a hub that needs only some of them: a majority, say, or just any one? Does PyPhi give those a score as well?

## The idea, in plain words

Flip every yes to a no and every no to a yes. A hub that fires when at least one person says yes turns into a hub that fires only when everyone says no, which is the same hub I already have formulas for, just seen from the other side. If the noise treats yes and no alike, the score cannot change. So I predicted that the hub that needs any one yes, with everyone currently at no, scores exactly what the all-must-say-yes hub scores with everyone at yes, in every part as well as the whole.

For the hubs in between (a two-out-of-three hub, say) I predicted the opposite: a score of exactly zero, for the whole and for every smaller group inside it, in both of the two states where everyone agrees.

## The test

I wrote the predictions down before running anything, on 20 new combinations of noise levels. I ran the whole network for hubs with two to five people and every possible rule, in both states (28 cases per combination), and every group of two or more nodes for the hubs with three and four people.

The three checks I set up in advance passed: the all-must-say-yes formulas match PyPhi (20 of 20 for each size), people alone score zero (300 of 300), and the pieces of that hub match the earlier piece-formulas (440 of 440).

All five predictions held:
- The mirror image of the all-must-say-yes hub, with everyone at no, scores exactly the same, for two, three, four and five people, and in all 740 groups I checked inside the three- and four-person ones.
- Every in-between hub scores zero as a whole (240 of 240), in both states.
- The two extreme hubs in the wrong state score zero (160 of 160).
- Every group inside every other hub scores zero (4000 of 4000).

Every number matched to better than one part in a hundred trillion. The smallest positive score anywhere is 0.0317, so the zeros are not tiny positive numbers.

## What it means

Out of the 28 hub-and-state cases, only 8 score above zero: the hubs that need everyone, with everyone on, and their mirror images. A majority-style hub with everyone agreeing has no group inside it that scores anything. In the language of the earlier posts, it has no complex at all in these states.

## Limits

Only the two states where everyone agrees were tested. In an earlier look at all sixteen states of the three-person hub, I saw negative scores for states where people disagree; those are states the network cannot be in after one step, and this study neither tests nor explains them. The mirror argument needs the noise to be the same for yes and no. I looked at a handful of cases before writing the predictions down (same pattern), but no group inside a hub that needs only some of its people and no cell of the new grid.

Everything is in the study folder. The predictions were committed in `2b04ed50` before the new cells ran.
