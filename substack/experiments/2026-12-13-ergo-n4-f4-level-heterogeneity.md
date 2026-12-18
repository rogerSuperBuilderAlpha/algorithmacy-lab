# The link comes and goes between groups, and the ups and downs look like chance

*Algorithmacy lab, experiment notes — December 13, 2026*

In an earlier round we sorted about 3,000 small four-part systems into groups that react about equally strongly to a small
change in their inputs, and then asked how a "togetherness" score (Φ, from integrated information theory) lines up with how many
resting points a system has. Within some groups the link looked strong (one group at +0.18), within others it looked absent or even
slightly backwards (one at −0.08). A new batch of 1,800 systems then did not show the same pattern. So the natural question: what
makes the link strong in some groups and weak in others?

We wrote down five guesses in advance, plus the group's own touchiness level: how much togetherness varies inside the group, how
many systems in it settle into loops rather than resting points, how many hold pairs of parts against each other, how touchy the
third most sensitive part is, and how little the number of resting points varies. We also wrote down the rules for what would
count as a yes. Then we looked across 25 groups from both batches.

## What we found

- **The ups and downs are about the size chance would give.** Across the 25 groups the differences in the link are no bigger than
  you would get if the same weak link were at work everywhere (p = 0.39). When we shuffled the data so that there was no link at
  all, the shuffled groups varied even more than the real ones did.
- **None of the guesses explains them.** Not one of the six lines we checked (the five guesses and the touchiness level) moved the link by a clear
  amount, and where the two batches could be compared separately, they did not agree on a direction.
- **The two batches sit at the same level.** The average link inside a group differs by 0.014 between the old and new batch.

## Why it matters

A strong link in one group and a missing one in the next is easy to turn into a story. Here the honest reading is plainer: with
groups of 30 to 360 systems, a weak link will look strong in some and absent in others. We predicted this beforehand and it held on
all eleven checks. The limit: with only 25 groups, a modest real effect of a guess could still hide, and the next step is to say
how big a hidden effect could be.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_f4_level_heterogeneity/`](../../org_frontier/studies/ergodic_n4_f4_level_heterogeneity/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
