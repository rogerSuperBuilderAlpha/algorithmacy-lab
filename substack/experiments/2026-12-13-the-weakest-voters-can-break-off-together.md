# The weakest voters can break off together

*We checked every way to weight four voters. Only "anyone" and "everyone" inflate the score. But
our guess about the weak link was wrong in 14 of 30 cases.*

## The question

A coordinator acts when the weighted yes votes reach a quota, and it misreads each vote 10% or 20% of
the time. There are 25 different rules for four voters. We asked three things. Which rules make the
scorer report a multiple of the cheapest break? Is the weakest link always one of the least
influential voters? Do mirror-image rules score the same?

## What we found

**Four of five predictions held.**

- "Anyone" and "everyone" report four times the cheapest break, as earlier runs found with three and
  five voters. No other rule does this.
- A voter who can never change the outcome makes the score exactly zero.
- Every rule scores the same as its mirror image (yes and no swapped).
- **Failed:** in 14 of 30 cases, the weakest link is not any one weak voter. It is a split that
  separates *all* the weakest voters at once. Examples are one heavy voter worth 3 with three voters
  worth 1, and two voters worth 2 with two worth 1.

## Why it matters

"Find the least influential voter" is not a reliable guide to where a weighted group is most
fragile. Often the weak point is the low-weight voters as a group.

## Limits

Four voters, two noise levels, one state per rule. We do not yet know what decides which kind of weak
link appears.

*Study: [`org_frontier/studies/four_party_tie_census/`](../../org_frontier/studies/four_party_tie_census/). Numbers come from `results/run_output.txt` there.*
