# Why stable pairs work against long loops, and why longer feedback loops don't explain the rest

*Algorithmacy lab, experiment notes — December 13, 2026*

Two questions this round, again using the four batches we already have (5,780 systems, no new calculations).

## What we found

- **Pairs that agree with each other hold things still.** Two parts that both switch each other on, or both switch each other off, tend to produce systems that settle into a fixed state (link 0.21). Systems with
  more fixed states have fewer long repeating loops (link −0.35).
- **That explains about a third of why these pairs run against long loops.** The link between these pairs and long loops goes from −0.19 to −0.12 once fixed states are held fixed. Most of it stays.
- **They also explain part of togetherness's link to fixed states**, 0.070 down to 0.043, a drop of 39%.
- **Longer feedback loops do not explain the remaining link.** Counting negative loops of three or four parts makes the link between togetherness and long loops a bit larger, not smaller (0.046 up to 0.059),
  because these loops rise with togetherness but have no link to long loops themselves. Counting the positive loops does the same.
- **A link remains.** After everything we have scored so far, 0.054 is left (range 0.022 to 0.085).

## A caution

Fixed states and long loops compete for the same 16 possible states, so some of the −0.35 is bookkeeping rather than cause. The size of the effect also varies across the four batches. Seven of our nine
pre-registered predictions held; the two that did not were about the longer loops.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_same_sign_loops/`](../../org_frontier/studies/ergodic_n4_same_sign_loops/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
