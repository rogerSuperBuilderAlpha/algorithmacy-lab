# When the hub says yes to fewer than half of the voter patterns, the flip point can vanish, reverse, or split in two

*2026-12-13 · study: `org_frontier/studies/f_half_rules/`*

A hub listens to a few voters and decides, and the voters copy the hub. When the hub mishears the voters, the tightness of the setup (how strongly it is bound together) changes sign at a certain level of mishearing, the flip point.
Earlier studies looked at rules where the hub says yes to more than half of the possible voter patterns. There the flip point always exists, and as the voters' copying gets close to a coin flip it slides toward one half in a straight line, the slope law.
This time we asked what happens when the hub says yes to half of the patterns or fewer.

## What we found

- **Where the preferred outcome switches is predicted correctly.** In all 25 places where we predicted that the setup's preferred outcome switches, the exact calculation switched there. At all 162 test points the preferred outcome was the predicted one.
- **Rules where the hub says no when all voters say no, and yes to at most half the patterns, have no flip point.** In all 90 test points of five such rules, tightness stayed positive and the preferred outcome never changed. There is no slope law here because there is nothing to slide.
- **Rules where the hub says yes when all voters say no (NOR-type) have a reversed flip point.** The preferred outcome switches the other way, and tightness is positive before the switch and negative after it. The switch sits at the same place as the flip point of the opposite rule, and it slides toward one half with the same slope.
- **Some rules switch twice, and tightness can turn negative before the first switch.** One rule switches from one preferred outcome to the other and back. Another, with exactly half the patterns yes, switches once at a fixed point (about 0.293) that does not move when the other noises change, and tightness turns negative after it, which we had predicted wrongly.
- **The size of tightness is usually not the predicted one.** Our formula gives the tightness of one particular split, the hub against all voters. For these rules a split that isolates one voter is usually cheaper, so the true tightness is smaller. The formula matched only 22 of 162 points, almost all of them where tightness is negative.
- **At exactly 50% noise, tightness is zero** in all 54 cases, as before.

## Why it matters

The condition "the hub says yes to more than half the patterns" was doing real work in the earlier results. Without it the flip point can disappear, run backwards, or appear twice, and the simple formula for the size of tightness stops being the whole story.
We checked up to four voters and one starting state. Next we will work out which split is the cheapest when tightness is positive.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/f_half_rules/FINDINGS.md).
