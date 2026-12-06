# We wrote down seven predictions about abstention before running them. All seven held, with a catch.

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/abstention_state_rule/`.*

In the last post, our after-the-fact rule about abstention (a person shows "no" instead of copying the coordinator,
with probability a) failed its first test, but it left a lead. One particular state, where the coordinator S shows
"no" and every other party shows "yes", never changed its Φ no matter how often people abstained: 45 of 45 times. Votes
whose best state was that one never lost anything. This time we wrote seven predictions down first, then tried them on
14 votes. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- **That state never changed.** Its Φ was the same at every abstention rate, at all 60 points where it exists (two
  votes with Φ = 0 everywhere were set aside).
- **It acts as a floor.** The whole group's Φ never fell below that state's Φ, at 60 of 60 points.
- **Votes that tie with it stay put.** Five votes had that state tied for the best one, and each kept exactly 100% of
  its Φ at every abstention rate from 0.1 to 0.5 (25 of 25 points).
- **"Everyone says yes" votes keep all of their Φ or follow one curve.** The 4-of-5 vote kept exactly 100% at a = 0.1,
  0.2 and 0.3, then 46.7% (0.466560) at a = 0.4. That is the curve R (1 − a)^n with R = 6 and n = 5. At a = 0.5 it sat
  on the floor, 0.000428. Only one new vote was of this kind, so this is thin evidence.
- **"Everyone says no" votes follow 1/(1 + a^n) at a = 0.1 and 0.2.** Six of six points hit, again including two
  versions of "any one" and the 2-of-5 vote.
- **Ratios above 1 are rare.** Two of 60 points, both from one vote, (1,1,3) needing 4, where abstention raised Φ.

All seven predictions were supported.

## The catch

We called the 14 votes new, and by their weights and quotas they are. But eight of them are old votes in disguise.
For example, weights (1,2,2) needing 3 is the same vote as three people needing two, and a weight-3 voter in a vote
that needs 1 changes nothing. Eight votes gave exactly the same numbers as votes from earlier studies, to the last
digit. Only six votes were truly new. On those six alone every check still holds: 30 of 30 for the invariance and the
floor, 5 of 5 for the ties, 4 of 4 for the "yes" case and 4 of 4 for the "no" case, and none of the 30 points above 1.
We should have removed the duplicates before choosing the rules; that is the first item on the backlog.

## What we saw only after the run (post-hoc)

Three votes have a best state that is tied between "S says yes, everyone yes" and "S says yes, everyone no". They stay
at exactly 1 and then drop onto the same curve, for example 0.777600 at a = 0.4 for (1,1,2,2) needing 4. That held at
10 of 12 points, and the two misses are the disguised old vote with ratios above 1. The "any one of n" votes leave
1/(1 + a^n) at a = 0.3, but 2-of-5 stays on it through 0.5 (5 of 5). We do not know why. These are observations,
not results.

## What it means

The floor looks real: a state whose Φ abstention cannot touch keeps the whole group from falling, and votes that tie
with it lose nothing. It held up on votes the rule was not built from, though not on very many truly new ones.

*Reproduce:* `python org_frontier/studies/abstention_state_rule/run.py --write`, then
`python org_frontier/studies/abstention_state_rule/posthoc.py --write`
