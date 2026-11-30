# How large the early-stop score error is on a two-and-ones rule

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/w2111_early_stop_error/`.*

Earlier censuses of the four-voter rule (3,1,1,1) and of the nearby rule F1 found that in 28 of 32 starting states, PyPhi's walk stops at the first slightly negative cut and never reaches a later, cheaper one, so the reported score is not the true cheapest cut. The size of that gap was then measured on (3,1,1,1) at a new misreading rate and a new noise rate. This study asks whether the same early-stop error appears on another nearby four-voter rule, (2,1,1,1) with quota 3, at that same point. The error is the reported score minus the true cheapest score from a full walk of all 1,061 cuts. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

Two of five predictions held. At misreading 0.25 and noise 0.470, this rule does not copy the 28-of-32 slightly-negative pattern. Only 20 of the 32 states stop at a slightly negative cut, and in every one of those 20 the reported score is higher than the true cheapest cut. The four named exceptions — all-on, all-off, only the background node off, and only the background node on — still have error zero: the reported score equals the true cheapest cut, and the walk goes through the whole list of 1,061 cuts.

The three states with one light voter off do not all behave the same way. In 11110 and 11101, the walk stops at cut 23 with score exactly zero, not a slightly negative score, though a later cut is still cheaper. In 11011, the walk does stop slightly negative, at cut 26. Those first two states share one error, 0.001317581457, but 11011 is slightly smaller, at 0.001266383389. The largest error in the census is 0.002252443359, a four-way tie, and that largest gap is not more than twice the smallest strictly positive error: the ratio is about 1.78.

- In 11110, the walk stops at cut 23 with score 0. The unique cheapest cut is position 152, at −0.001317581457. The error is 0.001317581457.
- In 11101, the walk stops at cut 23 with score 0. The unique cheapest cut is position 301, at −0.001317581457. The error is the same.
- In 11011, the walk stops at cut 26 with normalized score −0.000051198068. The unique cheapest cut is position 45, at −0.001317581457. The error is 0.001266383389.
- The largest error, 0.002252443359, is a tie among 00111, 01000, 10111, and 11000.
- The smallest strictly positive error, 0.001266383389, is a tie among 00100, 01011, 10100, and 11011.

## What we predicted, and what happened

- **In every state that stops at a slightly negative cut, the error is strictly positive: held.** This happened in 20 of 32 states, not 28.
- **In the four named exceptions the error is zero: held.** All-on, all-off, only the background node off, and only the background node on all have error zero.
- **In all three one-light-off states, the walk stops at a slightly negative cut, and a later cut is cheaper: did not hold.** A later cut is cheaper in all three, but 11110 and 11101 stop with score exactly zero, not a slightly negative score. Only 11011 stops slightly negative.
- **The three one-light-off states share one error: did not hold.** 11110 and 11101 share 0.001317581457, but 11011 is 0.001266383389.
- **The largest error is more than twice the smallest strictly positive error: did not hold.** The ratio is about 1.78.

Two of five predictions held.

## What it means

This nearby rule does show an early-stop score error, but it is not a copy of the (3,1,1,1) and F1 pattern. Fewer states stop slightly negative, two of the three missing-voter states stop at exactly zero rather than below it, those three states do not share one error, and the spread of the errors is narrower: the largest gap is less than twice the smallest. The four exceptions with error zero are the same four as before. The gap is still real, and it is still an over-estimate of the true cheapest cut whenever the walk stops early. Next: whether other nearby rules sit with F1 and (3,1,1,1), or with this two-and-ones rule.

*Reproduce:* `python org_frontier/studies/w2111_early_stop_error/derivation.py`, then `run.py --quick`, then `run.py --write`.
