# A rule for where the vote formula breaks caught every case it named, and missed four

*We wrote down a rule for which weighted votes break our formula for the quiet-moment score, then tested it on every five-voter weighted vote we could build. The rule caught all eight votes it named. It missed four more.*

## The question

Our formula for the score of the quiet moment, when everyone says no, assumes the weakest link is one voter. Earlier tests showed it fails in a pattern: a few light voters who only count by joining a heavier voter. We wrote the rule down before running anything. It said the formula fails when there are at least two lightest voters, some winning group contains one of them, and no winning group contains two. We then tested it on every five-voter weighted vote with weights from 1 to 3 where every voter matters (48 votes), at two noise levels.

## What we found

**Two of three predictions held.**

- The rule named 8 votes. All 8 broke the formula, at both noise levels. The true score was 1.56 to 2.10 times the formula's.
- In all 8, the weakest link was the one we described: the heavier voters stay with the coordinator, and each light voter is cut off on their own.
- We said the other 40 votes would follow the formula. 36 did, to 16 decimal places. Four did not: the true score was 1.79 to 2.86 times the formula's, at both noise levels.

## Why it matters

Twelve of the 48 votes break the formula, and our rule found two thirds of them. Anyone using the formula should know it is safe on 36 of these 48 votes, and that the ones that break it all have the same weak spot: two or more light voters cut off one at a time. The four misses show our rule was too narrow, so the next step is to write down a better one and test it on votes we have not run.

## Limits

Five voters, weights 1 to 3, the quiet moment only, two noise levels. We have not yet tested a better rule, and we do not have a formula for the votes where it breaks.

*Study: [`org_frontier/studies/light_voter_predicate/`](../../org_frontier/studies/light_voter_predicate/). Numbers come from `results/eta0.1.log` and `results/eta0.2.log` there.*
