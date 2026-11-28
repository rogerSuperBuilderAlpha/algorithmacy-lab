# The cause side of an "all yes" coordinator follows the same two-cut rule, found after the fact and then tested on 54 new cases

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/conjunctive_cause_law/`.*

Integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) has two sides, called cause and effect. Last time I could predict only the effect side of an "all yes" coordinator with errors at two places: the coordinator's own report (rate p) and each person's copy of it (rate q). The cause side was left open, and in some cases it is the smaller of the two, so it sets the group's overall value.

## What I did, and what is a fit

I looked at the stored cause values, probed seven cases, and worked out a formula. Part of it is a derivation and part of it is a fit, and I want to be clear which.

- Cutting the people's outgoing links: I worked this out by hand and it matched PyPhi at the one case I checked by hand (1.18823 against 1.188227).
- Cutting the coordinator's outgoing links: my hand derivation failed (0.728 against 1.256). What I have is a **fit**: this cut's cause value is the effect-side value divided by the same factor D as the other cut, where D = 2^m · h0 · (a + q^m), with m people, a = (1 − q)^m and h0 the chance the coordinator says yes by luck or error.

The formula matched all 57 stored cases, but I had those in view when I shaped it, so that does not count. I wrote down the formula and a predicted number for each of 54 new cases, committed that, and then ran them.

## What happened

All six predictions held, with three to six nodes, coordinator error 0.03 to 0.25 and people error 0.01 to 0.371.

- Cause φ matched in 54 of 54 cases, to within 1e-15. The people-cut was the cheaper one in 31 and the coordinator-cut in 23.
- The two sides switch at exactly the same people-error rate. In 12 of 12 cases tested a hundredth either side of the predicted rate, both sides picked the cut I named. For four nodes and coordinator error 0.25 the rate is 0.330567. At 0.320567 the two cause values are 0.342896 and 0.360318, and the answer is 0.342896. At 0.340567 they are 0.333034 and 0.315858, and the answer is 0.315858.
- Each cut's own cause value matched its formula in 24 of 24 evaluations.
- The group's overall value is the smaller of cause and effect, and it was below the effect in exactly the 20 cases where D is above 1. For five nodes, coordinator error 0.25 and people error 0.01, D is 4.322682: cause 0.235840, effect 1.019460, overall 0.235840. For three nodes, coordinator error 0.03 and people error 0.35, D is 0.5777: cause 0.537038, effect 0.310247, overall 0.310247 (the effect is the smaller).
- The effect formula from last time also held in all 54 new cases, and the likely cause and effect states were all-yes in every one.

## Limits

This is a fit that survived a test, not a derivation: I do not know why the coordinator-cut has the same factor D as the people-cut. All-yes coordinator only, up to six nodes, all-yes state.
