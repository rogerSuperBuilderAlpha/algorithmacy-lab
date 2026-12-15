# The weakest cut is now a formula: the cost of cutting one voter, all voters, or the hub's own signal

*2026-12-13 · study: `org_frontier/studies/one_voter_cut/`*

A hub listens to a few voters and decides, and the voters copy the hub. Last time we could predict where the setup's preferred outcome flips, but not how tight the setup is (we call it tightness, Φ) at any given point: the formula matched 22 of 162 test points.
This time we found out why, wrote down the cost of each way of cutting the setup apart, and tested 180 new points.

## What we found

- **Two things were missing from the old formula.** The software measures tightness on two sides, how well the present state pins down the past and how well it pins down the future, and reports the smaller. The old formula only looked at the future side. The software also picks the weakest cut by cost per cut link, not by cost: cuts that sever more links get a discount.
- **The cost of each kind of cut is now an exact formula.** For the cut that isolates one voter, the hub treats that voter as a fair coin. The same holds for all voters together, and for cutting the hub's own signal to a voter. At all 180 test points the formulas match the software's value for each of these cuts, on both sides, and they predicted the preferred state of the setup at all 180.
- **The past side is usually the weaker one.** At 153 of the 155 points where tightness is positive, the past side is the smaller of the two; where both states are all-zero it is a fixed fraction of the future side.
- **"The smaller of the one-voter cut and the all-voters cut" is right where we said it would be.** It equals the true weakest cut at 123 of the 155 points where tightness is positive. The 32 misses are the 32 we predicted: 3 where a cut of two voters is cheaper, and 29 at voter noise 0.49 and 0.499, where cutting the hub's signal to the voters is cheapest.
- **Which cut wins depends on the rule.** For parity-style rules (XOR, XNOR, even-parity) the all-voters cut wins every time; for AND-style and NOR-style rules, the one-voter cut wins. In those parity-style rules, hiding one voter already hides everything.
- **The software's own answer, `sia`, matched the true weakest cut at all 180 points**, including the 25 where tightness is not positive.
- **Where we were wrong.** We registered the discount rule as "most links" for every cut. At the 25 points where tightness is not positive, the rule runs the other way (fewest links), and the prediction missed by up to a factor of two at 15 of them. With the rule fixed after the fact, the formula matches all 180 points; that is a repair, not a test, so it needs a fresh set of points.

## Why it matters

The size of tightness is no longer a mystery for these rules: it is the cheapest of a short list of cuts, and each cut's cost is a formula. We checked up to four voters, symmetric rules only, and one starting state. Next we will test the repaired rule on points it has not seen.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/one_voter_cut/FINDINGS.md).
