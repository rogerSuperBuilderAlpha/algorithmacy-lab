# Some votes can't lose value to abstention. For the rest, the loss follows a curve we only spotted afterwards.

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/abstention_floor_rule/`.*

We have been studying voters who sometimes abstain: each party shows "no" instead of copying the coordinator with probability a. Earlier
studies found a "floor": the state where the coordinator says no and every party says yes has exactly the same Φ at every abstention rate. We said
that explains why some votes never lose value. We had only seen that on rules we had already run, so this time we tested it on 14 new voting rules with 4 or 5
voters, after checking by truth table that none repeated an earlier one. We wrote down predictions first, ran the zero-abstention classification
and committed it, then ran abstention rates 0.1 to 0.5. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- **The floor never moved.** At all 70 combinations of rule and abstention rate, the floor state's Φ matched its value at zero abstention to nine decimals.
- **It stopped the whole group's Φ from falling.** The five rules where the floor ties for strongest at zero abstention kept ratio exactly 1.000000 at
  every rate, up to 0.5. That is 25 of 25.
- **Our "all-yes" formula failed.** We predicted rules whose strongest state is all-yes would lose value as (1 − a)^n. That held only for the five-voter
  "all five must agree" rule (ratios 0.590490, 0.327680, 0.168070, 0.077760). The other four such rules were flat at 1.000000 first and then fell:
  one went 1.000000, 1.000000, 0.960400, 0.518400 where our formula said 0.6561, 0.4096, 0.2401, 0.1296. Hits: 4 of 20.
- **Our all-no formula failed too.** The one rule in that class had ratio 0.840552 at both 0.1 and 0.2, against our 0.9999. Below as predicted at 0.3 and 0.4, but far
  below.
- **Our guess about how many rules we could score was wrong.** We said at least 8 of 14. Only 6 had a classification we had a prediction for.
- No new rule had the floor as its single strongest state, so that prediction could not be tested.

Of six predictions, two were supported, three refuted and one untestable.

## What we saw only after the run (post-hoc)

The all-yes state stayed exactly flat, then fell, and the falls were clean multiples: 0.9604 is 4 times 0.2401, and 0.67228 is 4 times 0.16807.
The multiplier matches the number of groups of voters who cannot settle the vote, which an earlier study already counts. That suggests the all-yes state's Φ follows
min(1, R times (1 − a)^n), with R that count. It matched 52 of 56 points. The four misses were all in rules where the floor ties for strongest, at rate 0.4. With the floor included, the
whole group's Φ matched at 52 of 52 points where that state was in play. At abstention rate 0.5, whole Φ equalled the floor's Φ in all 14 rules. We have not tested this on a
fresh set of rules.

## What it means

The old pattern "ratio stays at 1" and the newer "(1 − a)^n" look like two ends of one curve: flat while R times (1 − a)^n is at least 1, then falling like it. The floor held on 14 more rules. The curve is a lead
that needs its own test.

*Reproduce:* `python org_frontier/studies/abstention_floor_rule/run.py --quick`, then phases A and B, then `posthoc.py --write`
