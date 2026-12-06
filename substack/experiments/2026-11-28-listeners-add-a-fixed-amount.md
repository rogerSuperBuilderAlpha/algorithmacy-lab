# Listeners with their own rule: each one adds a fixed amount

*Four of our five predictions were wrong. The one that held says the core group does not change.*

## The question

When everyone in a three-platform group needs all the others to say yes, private listeners that simply copy a platform drop the
whole system's score from 12 to 2, 2 and 3 (for one, two and three listeners). Is that because they copy, or would a listener that
applies its own rule do the same? Last time, for the mismatched group, a listener's rule made no difference at all.

## What we ran

We added one, two or three listeners, each applying either "needs both" or "needs either" to the platform it listens to and the
shared party, and measured the whole system over every state it can reach. The score is integrated information Φ (IIT 4.0,
computed exactly with PyPhi). It is not a claim that anything is alive or aware. The predictions were written down first. We also
ran a quick check before the full run that showed the first listener's score, so one prediction was already known to be wrong.

## What we found

- Four predictions were wrong: here the listener's rule does matter, and it does not match the copy listeners.
- "Needs both" listeners give a whole-system score of exactly 1, 2 and 3 for one, two and three listeners.
- "Needs either" listeners give 0.415, 0.830 and 1.245.
- The three-platform core group still scores 12, and it is still the strongest part of the system in every case. Only the whole
  system's score changes.

| listeners | "needs both" | "needs either" | copy listener (earlier) |
|---|---|---|---|
| 1 | 1.000 | 0.415 | 2.0 |
| 2 | 2.000 | 0.830 | 2.0 |
| 3 | 3.000 | 1.245 | 3.0 |

Added after the fact: dividing by the number of listeners gives exactly 1 for "needs both", and exactly 0.415037, the logarithm
base 2 of 4/3, for "needs either", in all six cases. We noticed the second number from the results and then checked it; we did not
predict it, and we cannot explain either increment.

## What it means

Unlike the mismatched group, the whole-system score here depends on what rule the listeners follow, and it grows by a fixed step per
listener. We did not try other rules, listeners that read each other, or more than three listeners.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/listeners_matching_own_rule/`](../../org_frontier/studies/listeners_matching_own_rule/), with the predictions in
`hypotheses.md` and every number in `results/results.json`.

## Note added 2026-11-28 (wiring clarification)

In these systems each platform also reads its own listener, so a listener is part of its platform's rule, not just a watcher. The same is true of the
copy listeners in the earlier comparison. The post above did not say so. The numbers are unchanged. Text-only note; found while running the
[fourth-listener study](2026-11-28-a-fourth-listener.md).
