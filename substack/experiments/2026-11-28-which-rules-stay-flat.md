# A rule for which voting groups ignore missing votes: right for 22 of 24 checks on 12 fresh groups, wrong in a way that is still unexplained

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/flat_rule_holdout/`.*

Some small voting groups score exactly the same whether their members sometimes abstain (a vote that counts as "no") or sometimes get overridden into "yes". Earlier we noticed that, in eleven four-party groups, you could tell which ones stay flat just by looking at which states are strongest in the undisturbed group. But we found that rule by looking at the answers. A rule fitted to data proves nothing until it meets data it has not seen. So we wrote down predictions for twelve new groups first, and only then ran them. The score, Φ, is computed exactly with IIT 4.0 in PyPhi, with reading noise 0.2 and a missing-vote strength of 0.3.

## What we found

The rule got 22 of 24 flat-or-not calls right (12 groups, two kinds of disturbance), exactly the number we had set as the bar. The two misses are the same kind of group: ones with a single strongest state. Each is perfectly flat under one disturbance and about 0.24% lower under the other.

## What we predicted, and what happened

- **Abstention calls: refuted, 11 of 12.** The miss is a group with weights (1,2,2,2,3) and quota 7. We called it "not flat". It scored 0.0050216 with no abstention and 0.0050216 with it.
- **Forced-yes calls: refuted, 11 of 12.** The miss is a group with weights (1,1,1,3,4) and quota 4. We called it "not flat". It scored 0.010377435 both ways.
- **At least 22 of 24 calls right: held, exactly 22.**
- **The groups flat under both disturbances: held.** We named the exact set of ten ahead of time, and the measured set was those ten.
- **Groups we called not flat should drop under both disturbances: refuted.** Of four cases, two dropped: 0.010377435 to 0.010352279 and 0.0050216 to 0.005009427, both about 0.24%. The other two did not move at all.
- **Groups that score 0 stay 0: held, 8 of 8.** Four groups, two disturbances each.

Of six predictions, three held and three were refuted. The first two refutations are the same two groups seen from each side.

## Things to know before trusting this

- The rule was fitted on the earlier eleven groups, so only these twelve are a real test.
- We first tried a four-voter version and dropped it: 13 of 16 candidate groups turned out to be relabelled copies of earlier ones, and the other three scored 0.
- Four of the twelve groups score 0 anyway, which makes them flat for free.
- We tried one missing-vote strength (0.3) and one noise level (0.2).

## What we saw only after the run (post-hoc, not scored)

Both misses have exactly one strongest state in the undisturbed group. In the earlier data, groups like that were not flat at all, and one moved by 76%. So a single strongest state is not enough to say what happens. The groups with two or four tied states were all called correctly. Counting the fitted and the new groups together, the rule is right for 21 of 23 groups, but only the new twelve were a real test. We have no explanation of what decides the single-state cases.

## What it means

A rule found by looking at answers kept most of its accuracy on new data and failed in one specific, repeatable place. That is a better result than either "it works" or "it was luck", and it points at the next question.

*Reproduce:* `python org_frontier/studies/flat_rule_holdout/run.py --quick`.
