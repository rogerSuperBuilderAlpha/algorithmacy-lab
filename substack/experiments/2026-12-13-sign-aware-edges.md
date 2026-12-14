# The cost rule we fixed after the fact held up on 351 new points

*2026-12-13 · study: `org_frontier/studies/sign_aware_edges/`*

A hub listens to a few voters and decides, and the voters copy the hub. We measure how tightly the setup holds together with one number, Φ (tightness). The software finds Φ by trying every way of cutting the setup apart and keeping the weakest cut. Last time we could write down the cost of each cut as a formula, but the rule for picking the weakest cut was wrong at 15 points, and we repaired it after seeing the results. A repair that has only been checked on the data it was fitted to is not a result.
So we wrote the repaired rule down first, then tested it on 351 points that nothing earlier had used.

## What we found

- **The repaired rule was right at all 351 points.** The software ranks cuts by cost per cut link. When a cut's cost is positive, the cut with more links looks cheaper per link, so the most links is what counts. When a cut's cost is negative, the cut with fewer links looks cheaper, so the fewest links counts. With that rule, our formulas gave the software's answer at 154 points where tightness is positive and 197 where it is negative.
- **The old rule fails where we said it would.** The rule we registered last time (always count the most links) was wrong at exactly the 39 points we predicted, all of them with negative tightness. At those points it missed by up to 70%.
- **The cost of every kind of cut is an exact formula.** Last time we checked one-voter cuts and the cut that separates the hub from all voters. This time we checked every kind of cut the software tries: 13 kinds at two voters, 45 at three, 145 at four. At all 351 points the formulas matched the software's value for each one, on both its past side and its future side.
- **It works on lopsided setups too.** 13 of the 21 decision rules we tried treat the voters differently (for example, "voter 0 says yes and voter 1 says no"). The formulas picked out the right cut, down to which voters it isolates, at all 223 points on those rules. It also held at all 215 points on rules where the all-zero input gives "yes", the case that caused the trouble last time.
- **The "one voter or all voters" shortcut is not enough.** It matched the weakest cut at 270 of 351 points. In three rules a cut of two voters is the weakest cut at nearly every point, and near the point where voters are pure noise, cutting the hub's signal to the voters wins at 13 points.
- **The software's own answer did not always match the true weakest cut.** At all 154 points where tightness is positive, the software's answer equals the weakest cut. At 58 of the 197 points where tightness is negative, it returned a value that is higher than the weakest cut (4% to 94% higher). We only report that here; we did not study why.
- **Negative tightness is common.** It showed up at 197 of 351 points, and at 74 of them on rules where the all-zero input gives "no", so that is not what causes it.

## Why it matters

For these setups the tightness of the whole system is now a short list of formulas plus one cost-per-link rule, and that rule has survived a fair test. We tested up to four voters, one starting state, and equally reliable voters. Next we will try to predict which cut wins from the decision rule alone, and when tightness turns negative.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/sign_aware_edges/FINDINGS.md).
