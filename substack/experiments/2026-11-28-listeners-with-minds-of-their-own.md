# Listeners with minds of their own still change nothing

*We guessed that giving each private listener a rule of its own would finally move a mismatched group's score. It didn't.*

## The question

For a three-platform group whose rules are mismatched, attaching private listeners that simply copy their platform leaves the
score exactly where it was, at 0.192645. Maybe that is only because the copies carry no new information. So we gave each
listener a job of its own: it watches both its platform and the shared party and says yes only if both do (one version), or if
either does (the other version).

## What we ran

One, two and three listeners, each version, six groups of five to seven members. The score is integrated information Φ (IIT 4.0,
computed exactly with PyPhi): how far a group fails to split into independent parts. It is not a claim that anything is alive or
aware. The predictions were written down first and the control (copy listeners) matched our earlier number. One honest note: our
first full run crashed while printing, before we saw any result, and we reran it unchanged.

## What we found

Four of five predictions held. The one that failed was our headline guess, that at least one group would score differently. All
six scored exactly 0.19264507794239583, the same as with copy listeners and with no listeners at all. The three platforms were
the strongest part in every group, scoring 6.0, and the two versions of the listener rule matched each other at every size.

The listeners did change something: the number of situations the group can actually reach differs (for example, 9 with
one "either" listener against 8 with one "both" listener). It just didn't change the score.

## What it means

Across three-platform groups with copy listeners and with two kinds of own-rule listeners, and four-platform groups with copy
listeners, listeners have never moved a mismatched group's score. Added after the fact: whatever sets that score does not seem to
involve the listeners at all. We tested only one rule combination here, so we don't claim more.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/listeners_own_rule/`](../../org_frontier/studies/listeners_own_rule/), with the predictions in
`hypotheses.md` and every number in `results/results.json`.
