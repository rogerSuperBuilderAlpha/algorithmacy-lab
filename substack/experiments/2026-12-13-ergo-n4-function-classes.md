# What kind of rule each part follows doesn't explain the leftover link

*Algorithmacy lab, experiment notes — December 13, 2026*

A small link between togetherness (Φ) and long repeating loops is still left over after accounting for loops in the rules and for how each part is wired (0.043). This round asks whether the **kind of rule** each part follows explains it.
We sorted every part's rule into one of seven kinds: constant, copy, AND-like, OR-like, XOR-like, majority-like, or other. We used the same four batches (5,780 systems, no new calculations).

## What we found

- **The mix of rule kinds does not explain the leftover.** Adding the counts of each kind removed 0.002 of the 0.043, and that is within chance (range −0.007 to +0.011).
- **No single kind does either.** Each kind on its own changed the link by less than 0.001.
- **A fair comparison.** Six columns of random numbers changed the link by 0.001, so the real rule kinds were no better than random ones.
- **The link is still there.** After all of this, 0.041 is left (range 0.006 to 0.075).
- **Rule kinds do relate to togetherness.** Systems with more AND-like or OR-like parts have lower togetherness, and systems with more "other" parts have higher togetherness. But these kinds barely relate to long loops, which is why they cannot explain the link.

## A caution

Most parts (77%) fall into the "other" kind, so this sorting is coarse for them. A finer split of "other" is the next step. All ten of our pre-registered predictions held.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_function_classes/`](../../org_frontier/studies/ergodic_n4_function_classes/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
