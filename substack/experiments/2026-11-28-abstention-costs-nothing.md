# When voters can abstain, the group is usually just as tightly bound as before

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/abstention_factor/`.*

The last two posts found that when the copies people make of a coordinator's result get flipped, the whole group's
integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) follows the lower of two simple curves. This
study asked whether abstention, a one-sided version of the same error, follows a one-sided version of those
curves. Abstention here means that with probability a a person shows "no" instead of copying the coordinator.
We wrote down every predicted number first. The prediction for the first curve was 1 / (1 + a^n) for n people,
and for votes with few "small groups" it was the lower of that and a counting number times (1 − a)^n.

## What we found

The predictions mostly failed, because abstention did almost nothing. Six votes, error rates a from 0.1 to 0.5:

- In 24 of 30 cases the whole group's Φ was exactly the same as with no abstention. For example, a three-person
  majority had 0.036624 at every a we tried, where we had predicted 0.999001 of that at a = 0.1 and 0.888889 at 0.5.
- "2 of 4" and the weighted vote (1,1,2,2) passing at 3 were predicted to drop at a = 0.4 (to 0.648 and 0.7776 of
  their values). They stayed at exactly 1.
- Only one vote declined at all: (1,1,1,2) passing at 2, where the heavy person can pass the vote alone. Its values
  were 0.999900, 0.998403, 0.991965 and 0.975039 of the no-abstention value at a = 0.1, 0.2, 0.3 and 0.4. Those are
  exactly 1 / (1 + a^4), the first curve, but at 0.3 and 0.4 we had predicted the lower, counting curve.
- At a = 1, where everyone abstains, Φ was 0 for all six votes, as predicted. And for a up to 0.4, abstention never
  hurt more than flipping errors at the same rate did, as predicted.
- Of the 30 numbers we predicted for a > 0, 2 were right.

## What we saw only after the run (post-hoc)

In 26 of the 30 cases the state that gives the whole group its highest Φ is one where every person shows "yes",
and in 24 of those the ratio was exactly 1. If everyone shows "yes", the coordinator must have said "yes", because
abstainers only ever show "no". So that state cannot be faked, and abstention does not touch it. The one vote that
declines is the one whose best state is "everyone shows no", a state abstainers can fake. This explanation was found
after the numbers and has not been tested on other votes yet.

## What it means

Whether an error matters depends on whether it can reach the state where the group is most tightly bound. Errors that
only push toward "no" cannot reach the "everyone yes" state; errors that go both ways can. We have not tested
abstention counted as "yes", or abstention that removes the person from the count.

*Reproduce:* `python org_frontier/studies/abstention_factor/run.py --write`, then
`python org_frontier/studies/abstention_factor/posthoc.py --write`
