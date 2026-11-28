# We tested our own after-the-fact rule on new votes. It failed, but it pointed to something simpler.

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/abstention_prospective/`.*

Last time, abstention (a person shows "no" instead of copying the coordinator, with probability a) cost the group
nothing in 24 of 30 cases. We then noticed, after the numbers were in, a pattern: the cost depended on the state
where the group is most tightly bound. If everyone shows "yes" in that state, nothing is lost; if everyone shows "no",
the loss is 1/(1 + a^n) for n people. A pattern found after the fact proves little, so this time we wrote the
predictions down first and tried it on nine votes it had never seen. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- **Only four of the nine votes could be tested.** For four of the other five (including 3 of 4 and 3 of 5) the best
  state was tied between a "yes" state and a mixed or "no" state, so the rule said nothing. The fifth, (1,2,2,2)
  needing 4, had Φ = 0 everywhere, so there was nothing to compare.
- **My guess for which votes land in which group was right for 4 of 9.** I needed 7.
- **Every "everyone says yes" prediction was wrong.** We predicted no loss. The three-person "all must agree" vote
  kept 0.729, 0.512, 0.343 and 0.216 of its Φ at a = 0.1, 0.2, 0.3 and 0.4. The four-person version kept 0.6561,
  0.4096, 0.2401 and 0.1296. Eight of eight predictions missed.
- **The "everyone says no" prediction held at the start and then failed.** For "any one of 3" and "any one of 4",
  the predicted 0.999001, 0.992063 (three people) and 0.999900, 0.998403 (four people) came out exactly at a = 0.1
  and 0.2. At a = 0.3 and 0.4 the three-person vote kept 0.892456 and 0.713230, where we predicted 0.973710 and 0.939850.
- **Overall 4 of 16 predicted numbers hit.** At a = 0.5, all four tested votes missed, as we predicted they might.

## What we saw only after the run (post-hoc)

The "all must agree" votes follow a simple curve, (1 − a) to the power n, exactly at all 8 points. That is the
second curve from the earlier error-rate posts, with its counting number equal to 1. The "any one" votes follow 1/(1 + a^n)
only up to a = 0.2 and we do not yet know what replaces it. We also saw that the state with the coordinator at "no" and
everyone else at "yes" never changed at all with abstention, at any of 45 points; our old rule probably confused that
state with "everyone says yes". That is a new guess, not a result.

## What it means

The earlier rule was a story that fit six votes. On nine new ones it did not survive, and the pieces that did
survive were the ones already known from the flip-error studies. This is what a prospective test is for.

*Reproduce:* `python org_frontier/studies/abstention_prospective/run.py --phase B --write`, then
`python org_frontier/studies/abstention_prospective/posthoc.py --write`
