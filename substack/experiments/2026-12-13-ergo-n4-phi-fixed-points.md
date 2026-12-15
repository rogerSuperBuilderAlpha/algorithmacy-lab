# Fixed points are not how tightness connects to settling patterns

*2026-12-13 · study: `org_frontier/studies/ergodic_n4_phi_fixed_points/`*

Last time we found that the number of "fixed points" in a four-person setup, states where nobody changes
their answer, tracks the number of settling patterns closely, and that this is expected: a fixed point is
itself a settling pattern. We wondered whether that was how tightness (how strongly a setup is bound
together) connects to settling. So we asked two questions, using setups we had already scored, and wrote
our guesses down first.

## What we found

- **Tightness says almost nothing about the number of fixed points.** The correlation is 0.03, and our
  uncertainty covers zero. We had guessed 0.12.
- **Simple rule properties do a bit better, one in particular.** The best clue is how many pairs of people
  push on each other in opposite directions (one wants to copy, the other wants to contradict). More such
  pairs means fewer fixed points, at 0.17. That is the textbook reason: a pair that chases each other never
  rests.
- **Fixed points are not the road from tightness to settling patterns.** If they were, holding fixed points
  steady would shrink tightness's link to the number of settling patterns. It did the opposite: the link
  grew from 0.15 to 0.18. For how evenly setups spread across patterns, it stayed at about 0.10.
- **So tightness's small link must come from the settling patterns that are cycles,** not from states that
  stay put.

## Why it matters

We now know where not to look. Tightness is not working through fixed points. The next step is to separate
settling patterns into "stay put" and "go round in a loop" and see which one tightness tracks.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/ergodic_n4_phi_fixed_points/FINDINGS.md).
