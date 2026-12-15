# Close to a coin flip, the flip point follows a straight line, and at exactly a coin flip the cut that disappears is the one that cuts nothing

*2026-12-13 · study: `org_frontier/studies/slope_law_edge/`*

A hub listens to a few voters and decides, and the voters copy the hub. When the hub mishears the voters, tightness (how strongly the setup is bound together) goes negative once the mishearing passes a certain level, the flip point.
Last time we pushed both noises close to 50% (a pure coin flip) and found a rule: as the voters' copy noise nears 50%, the distance from the flip point to one half shrinks in proportion to the distance from 50%, with a slope we derived for each rule. We had only checked that rule against our own formula.
This time we ran the exact calculation much closer to 50%, and we asked a second question: at exactly 50%, which cut is the one that costs nothing?

## What we found

- **The straight-line rule holds in the exact calculation.** With copy noise at 49.9% and 49.99%, and hub noise at 10% and at 49.99%, the measured slope matched the formula to within 0.04% in all 24 cases, for six rules. At 49.99% copy noise the slope is within 0.4% of the derived value (1, 3, 7, 1, 0.6 and 1.6), and the gap shrinks about ten times for every ten times closer to 50%.
- **The calculation holds up at tiny numbers.** At 49.99% for both noises, tightness is only a few billionths. We checked the arithmetic against a 60-digit calculation beforehand and set the tolerance in advance; all 54 predicted flip points were inside the exact bracket.
- **Hub noise barely moves the slope.** Going from 10% to 49.99% hub noise changes it by at most 0.34% (at 49.9% copy noise), and by less than we can measure at 49.99% copy noise.
- **At exactly 50%, the exact calculation says the setup is reducible, and now we know which cut makes it so.** When the hub is a coin flip, nothing the voters say reaches it; when the voters are coin flips, nothing the hub says reaches them. Cutting only those missing links changes nothing, so tightness is zero. We switched off the shortcut that skips the search, and the exact calculation returned exactly that cut, in all 36 cases.
- **Every other cut costs something.** We evaluated all 7,010 cuts of the 12 systems at one noise level: each cut that severs a real link has positive tightness (at least 0.004), and each cut that severs only missing links has exactly zero.

## Why it matters

Near 50% noise the flip point moves in a predictable straight line. At exactly 50% the weakest cut is the one that cuts only links that are not there, which is why the setup falls apart.
We checked up to four voters, one starting state, and noise up to 49.99%. Next we will try rules where fewer than half of the voter patterns make the hub say yes.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/slope_law_edge/FINDINGS.md).
