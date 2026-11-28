# The cause formula works for any group of people, not just one or all of them

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/cause_subset_cuts/`.*

Last time I worked out, on paper, how the cause side of integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) behaves when the links of one person, or of all the people, are cut. The setting is a coordinator who says yes when at least k of m people said yes. This time I extended the same derivation to every possible group of people, wrote the predictions down, committed them, and then ran all 612 groups across 28 cases in PyPhi.

## What happened

All six predictions held.

- **Groups with at least one person who was on in the past.** The formula matched all 524 groups. The largest difference from PyPhi was 4.4e-16, which is rounding. Example: four people needing two, errors 0.08 on the coordinator and 0.15 on the people. Person 1 alone gives 0.076858, people 1 and 2 together give 0.145518, and people 1, 3 and 4 together give 0.015275.
- **Groups of only people who were off in the past.** Cutting them changes nothing, so the value is exactly 0. All 88 such groups were 0.
- **The coordinator's cut.** The formula I had fitted last time, without explaining it, held again on a new set of 28 cases. It is still a fit; I cannot yet say why it works.
- **Every group with an on person has a positive value** (524 of 524).
- **More on people raise the value and more off people never raise it.** I checked every pair of groups that differ by one person, 1348 pairs, and none broke the rule.
- **The biggest group value is the group of exactly the on people** (28 of 28).

## What I noticed afterwards (not tested)

In 23 of the 28 cases the coordinator's cut was larger than every group's cut. I did not predict this and did not look into the five exceptions.

## Limits

Four or five people, the all-yes present state, two settings of each error rate. Cuts that include the coordinator together with people are not covered, and neither is the effect side.
