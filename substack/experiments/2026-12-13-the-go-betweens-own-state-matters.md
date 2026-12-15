# The go-between's own state matters more than the rule's shape

*Experiment post, 13 December 2026. Study: `org_frontier/studies/three_input_mediator/`.*

*We let the go-between remember its last answer and tried all 256 rules it could use. Rules that no weighted
vote can express can bind the group as tightly as the best simple rule. What caps the score is something else.*

## The question

Earlier tests gave the go-between two inputs: what each person said. A real go-between, like an app with a
pending decision, also carries its own last state forward. With three inputs there are 256 possible yes/no
rules. 104 of them are "weighted vote" rules: add up weighted inputs and compare with a cutoff. The other 152,
including "an odd number of yes votes", cannot be written that way. We predicted those 152 would never score
above 0.5, the score of the plain "exactly one of you" rule. We wrote five predictions down first. Both people
simply follow the go-between's answer.

## What we found

**Rules that are not weighted votes can score 2.0.** 32 of them reach 2.0, the same as the plain
"both of you" rule, and 16 more reach 1.0. Our prediction failed. With 10% errors those 32 all score 1.155,
exactly like the plain rule.

**Nothing beats 2.0.** Giving the go-between memory never raised the score above the plain rule.

**What actually caps the score (we found this after the fact).** Look at the rule twice: once when the
go-between's last answer was no, once when it was yes. If neither version is a "both of you" style rule, the
score never goes above 0.5 (36 rules). If either version is an "exactly one of you" rule, the score never
drops to 0 (60 rules).

**"An odd number of yes votes" scores 0.5, but the go-between alone is the tightest unit**, scoring 1.0
by itself. We predicted the three would hold together as one unit.

**A go-between that ignores either person never binds the group**, and errors never rescue a rule that
scores 0.

## What it means

Whether a go-between's rule is simple (a weighted vote) does not decide whether it binds the group. What
decides it is whether, in some state of its own, it combines the two people "both of you" style.

## Limits

Three parties, people who only follow the go-between, one error level.
