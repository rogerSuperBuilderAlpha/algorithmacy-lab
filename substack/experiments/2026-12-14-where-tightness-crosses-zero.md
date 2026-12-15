# Where tightness crosses zero

*2026-12-14 · study: `org_frontier/studies/four_voter_phi_crossing/`*

A hub listens to four voters through a rule, and the voters copy the hub back, with some noise. We measure how tightly the setup holds together with one number, Φ (tightness). Tightness turns negative when cutting some voters off would move the hub's own reading towards its next move. Last time we found, for each kind of setup in which only all four voters together do that, the exact range of hearing noise where it happens. Just before the start of a range tightness was positive; just after it, negative. This time we ask where it changes sign, and whether that is exactly the start of the range.

## What we found

- **It is exactly the start of the range.** In all 12 ranges the hub can match, we narrowed the noise to a window under two ten-millionths wide with the exact PyPhi software. Tightness changes sign inside that window, and the start of the range (the noise at which the hub's chance of saying 1 with every voter reading 0 equals its average chance) lies in it, every time. The crossing is within 0.00000004 of the start at the worst of 36 cases.
- **It does not depend on how often the hub's output flips, or on which way round we write the rule.** We repeated each range with the hub's flip chance at 0.05 and at 0.3, and with the rule written the other way round. The sign change was in the same place in all 24 comparisons. How big tightness is does change: at 0.3 it is about 0.44 times its size at 0.05.
- **Away from the ranges, the same rule holds.** At 144 more settings, spread from noise 0.04 to 0.48, tightness was negative exactly when the formula said some group of voters moves the hub's reading (66 settings) and positive when none does (78 settings). The software found the same list of groups as the formula at every one.
- **The software's quick answer is not always the weakest cut.** At 760 of 792 settings it matched the weakest cut, at 30 it was less negative, and at 2 it was more negative (both in one range, at noise 0.28 and 0.32), the first time we have seen that. The weakest cut here is the one with the smallest tightness per cut link. We report this but did not study why.

## Why it matters

The sign of tightness is now tied to a formula we can solve exactly: it turns negative at the noise where "all four voters move the hub" starts, and not before. We tested it with one voter reliability per range, so the next question is whether that holds when the voters' reliability changes.

Numbers, the formula and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/four_voter_phi_crossing/FINDINGS.md).
