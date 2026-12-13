# The way the individual parts are wired doesn't explain the leftover link either

*Algorithmacy lab, experiment notes — December 13, 2026*

After accounting for the loops in the rules, a small link between togetherness (Φ) and long repeating loops was still left over (0.054). This round asks whether the way each part is built, one at a time, explains it:
how sensitive each part is to its inputs, how many inputs each part uses, how many other parts read it, how lopsided each part's rule is, and which parts sit in two-way pairs. We used the same four batches (5,780 systems, no new calculations).

## What we found

- **None of them explains the leftover.** Each group removed between 0.0003 and 0.013 of the 0.054, and every one of those changes is small enough to be chance. All of them together removed 0.008 (range −0.014 to +0.030).
- **A fair comparison.** We also added 15 columns of random numbers. They changed the link by −0.001, so adding many controls does not by itself shrink it. The real features were not clearly better than random ones.
- **The link is still there.** After all of this, 0.043 is left (range 0.009 to 0.076).
- **The most promising lead is how lopsided each part's rule is.** It removed 0.013, a quarter of the link, but not by enough to rule out chance.

## A caution

With four batches and this sample size, we cannot see changes smaller than about 0.02, so small contributions could be hiding. Eight of our ten pre-registered predictions held; the two that did not were that all
the features together would clearly carry part of the link, and that random columns would shift it.
We also found, before looking at any result, that every system has every part read by another part, so one planned check (parts nobody reads) could not be run.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_node_structure/`](../../org_frontier/studies/ergodic_n4_node_structure/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
