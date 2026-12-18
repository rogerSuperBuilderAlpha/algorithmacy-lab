# Splitting the "other" rules into their finest kinds still doesn't explain the leftover link

*Algorithmacy lab, experiment notes — December 13, 2026*

A small link between togetherness (Φ) and long repeating loops is still left over (0.041) after accounting for loops in the rules, how each part is wired, and the broad kind of rule each part follows.
Last round most parts (77%) fell into a catch-all "other" kind. This round splits every part's rule into its finest standard kind: two rules are the same kind if one turns into the other by reordering inputs, flipping inputs, or flipping the output.
That gives 13 kinds in these systems. We used the same four batches (5,780 systems, no new calculations).

## What we found

- **The finer split does not explain the leftover.** Adding the counts of all 13 kinds changed the link by −0.006, that is, it got slightly larger, and that is within chance (range −0.021 to +0.009).
- **No single "other" kind does either.** Each of the seven kinds inside "other", added alone, changed the link by at most 0.003.
- **A fair comparison.** Twelve columns of random numbers changed the link by +0.003, so the real kinds were no better than random ones.
- **The link is still there.** After all of this, 0.046 is left (range 0.009 to 0.083).
- **Some kinds do relate to togetherness.** One "other" kind rises strongly with togetherness (0.30), but it barely relates to long loops, so it cannot explain the link between the two.

## A caution

The counts of 13 kinds are many controls for the size of the groups, so the estimate is less precise than for a single count. All six of our pre-registered predictions held.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_npn_classes/`](../../org_frontier/studies/ergodic_n4_npn_classes/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
