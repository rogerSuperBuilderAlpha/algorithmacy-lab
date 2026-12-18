# However we slice touchiness, the lift shows up in the first batch of setups and not in the new one

*2026-12-13 · study: `org_frontier/studies/ergodic_n4_sorted_sensitivity/`*

Two rounds ago we found that holding touchiness steady (how often a small change flips an outcome) lifted the link between
tightness (how strongly a four-person setup is bound together) and the number of resting points, from 0.04 to 0.09. Then we
tried 1,800 brand new setups and the lift was gone. So was the lift a feature of the first batch, or did we just measure it
the wrong way? This time we tried nine other ways of slicing touchiness, all written down before we looked. We line the four
people up from most to least touchy, then hold steady the two most touchy together and the two least touchy together, the most
and the least, the middle two, and how many people are touchy under three different cut-offs. We ran every one on both batches.

## What we found

- **No slicing worked on both batches.** Not one gave a clear lift in the first batch and in the new one.
- **In the first batch, four slicings did lift the link.** They were the sum of the two most touchy together with the sum of the
  two least touchy, the sum of the two least touchy alone, the outer pair against the inner pair, and the middle two. Their
  lifts were 0.04 to 0.06, about the same as touchiness as a whole (0.05). None clearly beat touchiness as a whole.
- **In the new batch, all of them gave about nothing.** Every slicing, and touchiness as a whole, landed between −0.02 and
  +0.03, with ranges that include zero.
- **The two least touchy people carried it, not the two most touchy.** In the first batch the two least touchy together lifted
  the link by 0.05. The two most touchy together lifted it by 0.00.
- **Counting touchy people is not steady.** Counting people above the average touchiness gave a small clear lift in the first
  batch (0.03). A lower cut-off gave 0.02 and a higher one 0.00, neither clear, and in the new batch none of the three did.
- **We cannot tell the two batches apart yet.** For touchiness as a whole the first batch's lift is 0.05 and the new batch's is
  0.00, a gap of 0.05, but the plausible range for that gap runs from just below zero to 0.09. So the first batch could be
  luck, or the new batch could be too small to show a real lift.
- **What differs is the starting point.** With nothing held steady the link was 0.04 in the first batch and 0.07 in the
  new one. Holding touchiness as a whole steady gave 0.09 in the first batch and 0.07 in the new one.

## Why it matters

The idea that touchiness hides the link rested on the first batch, and slicing it differently does not rescue it in the second.
We are treating it as unproven. Next we will make a second new batch of setups, which will tell us whether the first-batch
lift was real.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/ergodic_n4_sorted_sensitivity/FINDINGS.md).
