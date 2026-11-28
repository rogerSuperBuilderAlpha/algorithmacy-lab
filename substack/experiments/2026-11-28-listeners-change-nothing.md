# Private listeners cut one kind of group to a sixth and left another exactly alone

*Matching rules lost most of their score when platforms got private listeners. We guessed the mismatched rules would drop too, and that a third listener would lift them. Neither happened.*

## The question

Three platforms that all watch each other and one shared member score 12.0 when every member follows the same kind of
rule. Give a platform a private listener, a member only that platform talks to, and the whole falls to 2.0. With a
listener on every platform it is 3.0 ([post](2026-11-28-a-listener-for-everyone.md)). We never tried the mixed case,
where the platforms use "anyone can say yes" and the shared member uses "everyone must say yes", or the other way
round. That group scores only 0.192645 on its own. We guessed listeners could not raise it, that the three platforms
would stay the strongest part at 6.0, that the two mixed versions would match, and that three listeners would lift
the score above two, as they do for matching rules.

## What we ran

Both mixed versions with one, two and three private listeners, five to seven members, six setups, plus the bare group
as a control. The score is integrated information Φ (IIT 4.0, computed exactly with PyPhi): how far a group fails to
split into independent parts. It is not a claim that anything is alive or aware. The predictions were written down
before the run, and the control matched the earlier numbers exactly.

## What we found

Four of five predictions held. The one that failed was the guess that three listeners would lift the score.

- The whole group scores **0.192645 in all six setups**, the same as with no listeners at all. The values agree to
  the last digit.
- The three platforms alone still score 6.0 and are still the strongest part.
- The two mixed versions give identical numbers at every listener count.

| private listeners | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| matching rules | 12.0 | 2.0 | 2.0 | 3.0 |
| mixed rules | 0.192645 | 0.192645 | 0.192645 | 0.192645 |

## What it means

Listeners reshape the matching-rule group and do nothing to the mixed one. Added after the fact: whatever sets the
mixed group's score does not involve the listeners at all, so the matching-rule drop is not a general effect of adding
a listener. We tried two rule families and one group size, and we have no mechanism yet. The next step is to look at
which way of splitting the mixed group costs the least, and to say what we expect before looking.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/listeners_mismatch/`](../../org_frontier/studies/listeners_mismatch/), with the predictions in
`hypotheses.md` and every number in `results/results.json`.
